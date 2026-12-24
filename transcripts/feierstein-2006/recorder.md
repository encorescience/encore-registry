# feierstein-2006 · recorder · run 51087134443

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -5; python tools/readme_row.py feierstein-2006; ls -la transcripts/feierstein-2006 summaries | head -40; wc attempts/feierstein-2006-01.yaml claims/feierstein-2006.yaml transcripts/feierstein-2006/*report.md; grep -n -i -B3 -A25 'ofc-1' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/feierstein-2006.yaml
```

**Agent calls Bash**

```bash
cat attempts/feierstein-2006-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/feierstein-2006/author-report.md
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bevv2mzrr.txt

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
Output too large (57.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bv3skeok3.txt

Preview (first 2KB):
# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/ofc-1.data-description.txt) was read.
#
# Text read: the version of record with its Supplemental Data (16 pages, Figures S1 to S5), as a
# text extraction of the PDFs. The extraction garbles some symbols ("+/-" prints as "6", a minus
# sign as "2", chi as "c", micrometres as "mm"); they were read from the PDF or from context, and
# quotes are cut around them. Figures 1, 3 to 9, S1 and S4 were also read from the rendered PDF.
# A value read off a figure is said to be so where it is used.
#
# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
#
# Data the paper used. Five male Long-Evans rats, tetrode drives (six tetrodes) in left
# orbitofrontal cortex (VLO, LO and AI), 7 to 22 recording sessions per rat, 62 to 452 trials per
# session. 598 well isolated single units (at least 100 spikes, less than 0.5% refractory
[... 10 more lines not kept]
```

```
The attempt is finished and handed over, not verified. Of 39 claims, 24 are reproduced, 8 partially reproduced, 3 not reproduced and 4 blocked. The entry passes its check with 0 errors, and the locked run took 78 s. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption. (S) means it is not the same under all five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| recorded-units | blocked, data_missing | 522 units in the files (598 recorded, 544 analysed); no spike widths |
| tetrode-yield | partial | mean 2.58 (2.8), most 13 (10) |
| fig2a-recording-sites | blocked, data_missing | no histology |
| sessions-and-trials | partial | 7 to 22 sessions match; trial counts do not |
| accuracy-improves | reproduced (A) | 82.8% to 89.8% (82 to 89) |
| odor-sampling-and-movement-times | reproduced | 260 and 394 ms (255 and 386) |
| fig1bcd-example-rat | reproduced | P9 and T5 both match; no rat has 15 sessions |
| figs3-equal-water | blocked, data_missing | no calibration weights |
| mean-firing-rate | reproduced | 3.26 Hz (3.54) |
| epoch-modulation | partial (S) | 84.8, 58.5, 61.9, 70.4% (87, 57, 56, 75) |
| modulation-across-epochs | reproduced (S) | 22.1, 25.8, 36.0% (24, 27, 36) |
| figs1-balanced-rate-changes | reproduced | 41 to 47% increases among modulated units |
[... 75 more lines not kept]
```

```
<persisted-output>
Output too large (79.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bhbyg13lq.txt

Preview (first 2KB):
schema_version: 3
id: feierstein-2006-01
datasets:
- archive: crcns
  id: ofc-1
  version: unversioned
  doi: 10.6080/K0QC01D2
  relation: primary
paper: doi:10.1016/j.neuron.2006.06.032
date: 2026-12-22
entry: feierstein-2006
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bevv2mzrr.txt"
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
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bv3skeok3.txt"
}
```

```
1	# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
4	# only its description on crcns.org (paper/ofc-1.data-description.txt) was read.
5	#
6	# Text read: the version of record with its Supplemental Data (16 pages, Figures S1 to S5), as a
7	# text extraction of the PDFs. The extraction garbles some symbols ("+/-" prints as "6", a minus
8	# sign as "2", chi as "c", micrometres as "mm"); they were read from the PDF or from context, and
9	# quotes are cut around them. Figures 1, 3 to 9, S1 and S4 were also read from the rendered PDF.
10	# A value read off a figure is said to be so where it is used.
11	#
12	# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
13	#
14	# Data the paper used. Five male Long-Evans rats, tetrode drives (six tetrodes) in left
15	# orbitofrontal cortex (VLO, LO and AI), 7 to 22 recording sessions per rat, 62 to 452 trials per
16	# session. 598 well isolated single units (at least 100 spikes, less than 0.5% refractory
17	# violations, isolation distance of 20 or more), of which 544 wide-spiking units (spike width of
18	# 260 microseconds or more) are analysed.
19	# Task: the rat pokes into a central odor port, an odor comes on after 0.2 to 0.5 s, the rat
20	# leaves the port and goes to the left or right goal port, 57 mm away. Water comes 0.2 to 0.5 s
[... 850 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c913b6f2-adb9-4588-9760-717162b94c37/tool-results/bhbyg13lq.txt"
}
```

```
1	schema_version: 3
2	id: feierstein-2006-01
3	datasets:
4	- archive: crcns
5	  id: ofc-1
6	  version: unversioned
7	  doi: 10.6080/K0QC01D2
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2006.06.032
10	date: 2026-12-22
11	entry: feierstein-2006
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1366 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/feierstein-2006 summaries
```

```
summaries:
README.md
adams-2017-01.md
aimon-2019-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
andreassen-2022-01.md
andrews-2024-01.md
arbabi-2023-02.md
armstrong-2026-01.md
arsenault-2019-01.md
asari-2009-01.md
asari-2009-02.md
ashworth-2025-01.md
athalye-2023-01.md
azcorra-2023-01.md
[... 560 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/feierstein-2006; cat author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md
```

```
I've answered every point in the round-1 report, and no outcome changed. The entry checks give 0 errors and the notebook runs clean in 216 s. The tally is still 24 reproduced, 8 partially reproduced, 3 not reproduced and 4 blocked.

**Disagreements kept (2 of 39 claims)**
- **`modulation-across-epochs`:** the verifier would give partially reproduced; I kept reproduced. The protocol judges a claim under its own seed, and the criterion is met there. It is marked seed sensitive, and the text says it holds in one seed of five.
- **`fig3b-stimulus-selective`:** the verifier would give not reproduced; I kept partially reproduced. There are 60 selective units against about 5 expected by chance, so the effect is present but weaker.

**What I added**
- **Error-trial window:** `fig9b-location-cells-with-outcome` still fails with the 0.5 s the claims file fixes (40.0%), but this depends on the window:

  | Start of the error-trial window | Result (paper: 30%) |
  |---|---|
  | File's own delay | 30.4%, matches |
  | 95th percentile of each session's delays (my addition) | 32.8%, matches |
  | Longest observed delay, as the verifier asked | 43.2%, fails |

  Single late trials of up to 4.27 s set the longest delay.
- **Trials after a goal port entry only:**
  - `epoch-modulation` would match under all five seeds.
  - `fig3b-stimulus-selective` would match under two of five.
  - `fig5b-location-selective` would just miss at its own seed.
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feierstein-2006/verifier-1-report.md
```

```
Exit code 1
cat: transcripts/feierstein-2006/verifier-1-report.md: No such file or directory
```

**Agent calls Bash**

```bash
cat transcripts/feierstein-2006/verifier-2-report.md
```

```
Exit code 1
cat: transcripts/feierstein-2006/verifier-2-report.md: No such file or directory
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ofc-1' in v for v in o.values()) or 'crcns:ofc-1' in str(list(o)).lower(): print(json.dumps(o if len(str(o))<6000 else {k:v for k,v in o.items() if 'ofc-1' in str(k)+str(v)[:2000]},indent=1)[:4000])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat summaries/README.md summaries/asari-2009-01.md summaries/kepecs-2008-01.md; grep -h -i "converted by CatalystNeuro" docs/pilot-notes/*.md | head -4; git status --short | head
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
cat: summaries/README.md: No such file or directory
cat: summaries/asari-2009-01.md: No such file or directory
cat: summaries/kepecs-2008-01.md: No such file or directory
grep: docs/pilot-notes/*.md: No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
?? ../../.zprofile
?? ../../.zshrc
```

**Agent calls Bash**

```bash
cd  && cat transcripts/feierstein-2006/verifier-1-report.md
```

```
## A. Outcomes

My tally over the 39 claims is 23 reproduced, 8 partially reproduced, 4 not reproduced and 4 blocked. "Seeds" means the notebook's five seeds.

| Claim | Outcome | Reason |
|---|---|---|
| recorded-units | blocked (data_missing) | There are no spike widths or isolation distances (cell 9). The one checkable count, 522 units, matches neither 598 nor 544. |
| tetrode-yield | partially_reproduced | Mean 2.58 is within 2.8 ± 0.28. The maximum is 13, not 10 (cell 19). |
| fig2a-recording-sites | blocked (data_missing) | The archive has no histology. |
| sessions-and-trials | partially_reproduced | Sessions per rat, 7 and 22, match. No trial count matches under any reading: choices are 74 to 502, mean 290 or 272 (cell 21). |
| accuracy-improves | reproduced (weak) | The two-odor-block reading gives 82.8% and 89.8%. This depends on how T5's last session is treated (B5). |
| odor-sampling-and-movement-times | reproduced | 260 and 394 ms, or 258 and 389 ms; both readings pass (cell 25). |
| fig1bcd-example-rat | reproduced (weak) | No rat has 15 sessions. P9 and T5 both match both times, so the rat is not identified. First-to-last accuracy falls in both, unlike Figure 1B (cell 27). |
| figs3-equal-water | blocked (data_missing) | There are no calibration weights. |
| mean-firing-rate | reproduced | 3.26 Hz under reading (a). Reading (b), 3.12 Hz, fails. |
| epoch-modulation | partially_reproduced | No combination passes at the claim seed; one passes at each of two other seeds. Outcome is the most common epoch and the total exceeds half in all 12 combinations. |
| modulation-across-epochs | partially_reproduced | All three values fit only for windows (c) with a type baseline, and only at the claim seed (0 combinations at the other four). Units in two or three epochs always outnumber those in one. |
| figs1-balanced-rate-changes | reproduced | Reading (b) passes in 12 of 12 combinations at every seed. Reading (a) fails for outcome (37.0% increases), and median r
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feierstein-2006/verifier-2-report.md
```

```
# Verifier report, round 2

I read the printed outputs, the code and the record; I re-ran nothing. The record has 39 outcomes for 39 claims: 24 reproduced, 8 partially reproduced, 3 not reproduced and 4 blocked. The README table and the Summary table are identical and match the record, flags included.

## 1. Outcomes and assumptions

**I agree with all 39 outcomes.** Two of these were disagreements in round 1:

- **modulation-across-epochs (reproduced).** I now accept the label, on the record's statement that the claim's own seed decides. I was not given the protocol to check that rule. The same rule counts against the author in epoch-modulation, so it is applied evenly. The evidence is weak: 2 of 12 combinations match at one seed, and none at the other four (cell 45).
- **fig3b-stimulus-selective (partially reproduced).** I accept this on the protocol definition the record quotes, "present but weaker". There are 60 selective units against about 5 expected, and the best main reading is 12.8% against a bound of 13.05% (cell 52). The claims file defines no partial result here.

**The assumptions marked `assumed: true` (10 outcomes)** are all stated. My view of each:

| Claim | Reasonable? |
|---|---|
| mean-firing-rate, figs1-balanced-rate-changes, fig4d-direction-during-return, choice-probability-few, modulation-across-epochs | Yes. Each is a reading the criterion names. |
| fig3c-stimulus-time-course | Yes, from the Results text. The claims file says the figure favours the other scaling, and the record says so. |
| fig7bc-current-choice-only | The intercept is well supported by the negative R2 without one (cell 112). The SEM over 10 is weaker, but the criterion names it. |
| accuracy-improves | Weak. It uses a mixed reading, and three other treatments of one session fail. This is fully disclosed. |
| fig6b-example-speed-cell, example-cells | Yes. The exact six-count match for 9A and the eight-count near match for S2 support it (cell 132). |
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 'ofc-1"' targets/dandisets.json | cut -c1-600 | head -90; cat summaries/README.md summaries/asari-2009-01.md summaries/kepecs-2008-01.md; grep -h -i -A1 "converted by$\|converted by CatalystNeuro" docs/pilot-notes/*.md | head -8; head -1 docs/pilot-notes/fujisawa-2008-0*.md docs/pilot-notes/asari*.md
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's central finding held in this data: A1 responses depend on the preceding sounds for seconds, while in the thalamus (MGB) the effect fades fast. Its timescale did not match, as the context-dependent power decays with a time constant of 1.74 to 1.78 s against the paper's 1.04 s; the predictability bound missed on its time constant too, and the STRF result failed because a longer window gave a small significant gain. Amplitude and frequency changes outlasted modulation and higher-order changes, but gave smaller effects than natural sounds, on property sets rebuilt because the paper does not list them. The synaptic conductance findings could not be tested, as the data set holds no voltage-clamp recordings.
The paper's central finding, that orbitofrontal neurons carry a decision confidence signal before the outcome is known, held up in this data. Neurons that fire more before errors followed the pattern of the confidence model across stimulus difficulty and outcome, and choice accuracy fell toward chance as their rates rose. Fewer neurons were selective than reported (17.8% against 23.6% for this group), most likely because the paper does not say how it set the anticipation window or whether its test was one-sided. That rats abort and restart uncertain trials could not be tested, as that task's behaviour is not in the dataset. The decision models reproduced in simulation, and the analyses of past outcomes only in part.
The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
of CatalystNeuro are listed as contributors). In sub-01_ses-7 and sub-04_ses-3
--
The dandiset was converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb,
the same conversion as 002014), and many findings are the same: each event
--
The dataset was co
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'ofc-1' in str(k).lower() or (isinstance(v,str) and v.lower() in('ofc-1','crcns:ofc-1')): print(k, json.dumps(v if isinstance(v,dict) else o,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -n -i -c catalystneuro targets/dandisets.json; grep -n -i 'ofc-1' targets/dandisets.json | cut -c1-300; grep -c 'assumed: true' attempts/feierstein-2006-01.yaml; grep -n 'assumed: true\|seed_sensitive\|^- claim' attempts/feierstein-2006-01.yaml | grep -B1 'assumed\|seed'; ls docs/pilot-notes | grep feier; grep -c . docs/pilot-notes/kepecs-2008-01.md
```

```
464
15
31:- claim: tetrode-yield
51:  assumed: true
--
74:- claim: accuracy-improves
97:  assumed: true
--
130:- claim: mean-firing-rate
147:  assumed: true
148:- claim: epoch-modulation
175:  seed_sensitive: true
176:- claim: modulation-across-epochs
200:  assumed: true
201:  seed_sensitive: true
202:- claim: figs1-balanced-rate-changes
220:  assumed: true
--
243:- claim: multiodor-category-selective
266:  assumed: true
[... 28 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no direct match for `ofc-1`. I'll check how CRCNS datasets are listed there before I decide on the conversion sentence.

**Agent calls Bash**

```bash
ls targets; grep -rn -i 'ofc-1\|feierstein' targets | cut -c1-400 | head; grep -n -i 'crcns' targets/dandisets.json | cut -c1-200 | head -8; head -c 900 targets/dandisets.json; grep -n -i 'catalystneuro\|targets/' docs/agents/recorder.md | head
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
targets/crcns.json:2623:   "id": "ofc-1",
targets/crcns.json:2625:   "url": "http://crcns.org/data-sets/ofc/ofc-1",
{
 "schema_version": 1,
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Twenty-four claims reproduced on the dataset, eight partially reproduced, three not reproduced and four blocked, all four for missing data. Fifteen outcomes rest on an assumption, most of them on one reading of a detail the paper leaves open where another reading fails, and three (`epoch-modulation`, `modulation-across-epochs` and `choice-probability-few`) change with the random seed. The first verification round agreed with 37 of the 39 outcomes and gave `modulation-across-epochs` as partially reproduced where the record had reproduced, and `fig3b-stimulus-selective` as not reproduced where it had partially reproduced; the author kept both. The second round agreed with all 39, those two included, and nothing was proposed after it, so there was no third round. CRCNS gives the dataset no version, and it is recorded as `unversioned`. The paper, Feierstein, Quirk, Uchida, Sosulski and Mainen (Neuron 51:495-507), records single units with tetrodes in the left orbitofrontal cortex of five rats that sample an odor at a central port and go to a left or right goal port for water, and reports that few units are selective for the odor, that 41% are selective for the direction of movement and 35% for the goal port, more than for any other task variable, that this selectivity follows the choice and not the odor, and that units combine the goal with the outcome of the trial. The claims were written from the version of record and its supplement; the paper links no code. The direction claims reproduce: 41.7% of units are selective for direction under every reading and seed, evenly for left and right (51.2% left), 54.0% are tuned in the response or the outcome epoch, and 48 of 49 units significant on both correct and error trials reverse their odor preference between them. Speed tuning (31.6% against 34.4%), the lack of a relation to choice bias and the selectivity on the return movement (17.9% against 19%, only in the 250 ms before the poke) reproduce too, and location selectivity does at 31.5% against 35%, inside the tolerance by less than one unit. That past choices add nothing (2.83% of units against 3.6%) holds only with an intercept, which the printed equations lack, and an SEM over ten. Stimulus selectivity is present but weaker, 11.5% against 14.5%. In multiple-odor sessions 22.7% of units separate odors of one side where the paper has 3.5%; nearly all come from P9 (25 of 75), while T5 gives 2 of 44, and the files hold 119 such units where the paper has 57. Outcome selectivity reproduces at 30.3% against 29%, and more units prefer omission than water (94 against 55), but the mean preference is -0.083 against -0.21. Location and outcome are combined more often than reported: 40.0% of location-selective units are selective for the outcome against 30%, and 46.2% of outcome-selective units for location against 34%. The first depends on where the outcome epoch of error trials starts: with the 0.5 s the claims file fixes it fails, with the files' own delay it is 30.4%, though in the sessions where 0.5 s fits it is still 35.5%; the second fails with the files' delay as well. Four of the seven example panels were found. The unit counts and narrow-spiking share, the recording sites, the depth claim and the water calibration are blocked, as the files hold no spike widths, histology, depths or calibration weights. Round 1 found that the error-trial window and a selection of trials that follow a goal port entry had not been run on every claim they bear on, that the mean choice probability had no chance level and that the accuracy claim rests on a mixed reading; in reply these variants were run, the chance level came out at 0.543 against the observed 0.562, and the test of odor modulation within a side was corrected from 3 of 15 to 4 of 15 units. Round 2 found sentences the outputs did not support, among them that five example panels were found and that the short water delays explain the weaker omission preference, which were corrected, and three missing assumption flags, which were added with two more. No outcome changed in either round, and no question went to a reader. The author's run took from 12:37 to 13:14 UTC, and the notebook ran in 78 s at first and 161 s at the end. One draft cell failed because P5/08_23_04b was misclassified, which was fixed, and an early `pip install` failed on a read-only path, so a separate environment was used.""",
"""Two pairs of units recorded in the same session share most of their spikes, and nothing in the files says so (critical): in T5/07_16_03b, 94% of the 40138 spikes of Sc2_2 lie within 0.5 ms of a spike of Sc2_1, and in N1/040706, 87% of the 36383 spikes of Sc4_1 lie within 0.5 ms of a spike of Sc5_1, on another tetrode. The smaller unit of each pair was left out, which leaves 520. The files hold 522 units where the paper recorded 598 and analysed 544, with no spike width, waveform, isolation distance or electrode depth, so the missing units cannot be named and the narrow-spiking ones cannot be left out (major). In 24 of 66 sessions the odor and the water came about 0.1 s after port entry, where the paper gives a random delay of 0.2 to 0.5 s, and MaxWaterDelay is 0; neither the description nor the paper mentions it, and it decides where the outcome epoch of an error trial starts (major). P5/08_23_04b (6 units, 52 trials) has no port events and no choices (major). The 119 analysed units from sessions with four or six odors compare with 57 in the paper, and the six-odor sessions of T5 present all six odors from the start, where the paper describes an opening block of two (major). The description says that P5 had a second pair of odors later in each session, but no variable marks those trials, and they may have been removed already (major). Five mixture sessions of W1 use 80/20 mixtures and N1/040701c a 50/50 mixture, neither of which the paper lists; N1/040701c has no error trial in 149 choices, where the other 21 sessions of N1 have 6.4 to 16.1% errors; TrialStart is out of order for 11 trials in nine sessions; and the units and reference of the times are not described (all minor). In the paper, the trial counts printed in Figures 3A and 9A match a session exactly only when trials that do not follow a trial with a goal port entry are left out, a selection it does not describe. It also disagrees with itself in four places: 8 of 221 units with past choices in the best model against about 18 in Figure 7B, 40 against 36 units selective for both location and outcome, 598 units less 8% giving about 550 and not 544, and 62 to 452 trials per session in the Results against 250 to 400 in the Experimental Procedures. The questions put to the paper's authors are whether that selection of trials was used in every analysis, which maximum delay was used for error trials in the sessions with short delays, how accuracy was scored in six-odor sessions, whether the regression had an intercept and how its SEM was computed, which units make up the 57, 39, 36 and 463 and which window measures the return movement, and which denominators, trials, blocks and sides were used for five more outcomes.""",
"""The author's points on the protocol: it does not say when a value outside the tolerance is partially and when not reproduced if the criterion is silent; a named reading can have no meaning in some sessions, as the two-odor block has none in sessions without one, and the choice was treated as an assumption; no rule covers a criterion that the files contradict, as with the 0.5 s delay in 24 sessions, and the criterion was kept with the files' value as a variant; when any reading may match, different readings can match under different seeds, and each seed was judged over all readings; `measured` is not defined when no reading matches, and the first one listed was recorded; several claims share a selection, and the seed of the claim that defines it was used; an unversioned dataset has no most recent published version, and `unversioned`, the DOI and the MD5 were recorded; the rule on duplicated recordings does not cover two units that share spikes within a session, and it was applied to them; and it does not say whether findings about the paper need a cell."""]
w=lambda p: textwrap.fill(p,80,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/feierstein-2006-01.md','w').write("# feierstein-2006, Feierstein et al. 2006\n\n"+"\n\n".join(map(w,P))+"\n")
S="""The paper's central finding held up in this data: many orbitofrontal neurons signal the direction of the rat's choice (41.7% against the paper's 41%), and they follow the choice and not the odor. Selectivity for the goal port and for the trial's outcome also reproduced, and few neurons were selective for the odor, somewhat fewer than reported. Neurons combined goal location with outcome more often than the paper reports, perhaps partly because it does not say which delay it used to time error trials. The preference for reward omission was present but weaker. Whether selectivity varies with recording depth could not be tested, as the dataset holds no electrode depths."""
open('summaries/feierstein-2006-01.md','w').write(S+"\n"); print(len(S.split()))
E
python $TMPDIR/n.py; cat docs/pilot-notes/feierstein-2006-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/feierstein-2006-01.md summaries/feierstein-2006-01.md; git status --short docs summaries entries attempts claims; tail -c 50 summaries/kepecs-2008-01.md | xxd | tail -1
```

```
110
# feierstein-2006, Feierstein et al. 2006

Twenty-four claims reproduced on the dataset, eight partially reproduced, three
not reproduced and four blocked, all four for missing data. Fifteen outcomes
rest on an assumption, most of them on one reading of a detail the paper leaves
open where another reading fails, and three (`epoch-modulation`,
`modulation-across-epochs` and `choice-probability-few`) change with the random
seed. The first verification round agreed with 37 of the 39 outcomes and gave
`modulation-across-epochs` as partially reproduced where the record had
reproduced, and `fig3b-stimulus-selective` as not reproduced where it had
partially reproduced; the author kept both. The second round agreed with all 39,
those two included, and nothing was proposed after it, so there was no third
round. CRCNS gives the dataset no version, and it is recorded as `unversioned`.
The paper, Feierstein, Quirk, Uchida, Sosulski and Mainen (Neuron 51:495-507),
records single units with tetrodes in the left orbitofrontal cortex of five rats
that sample an odor at a central port and go to a left or right goal port for
water, and reports that few units are selective for the odor, that 41% are
selective for the direction of movement and 35% for the goal port, more than for
any other task variable, that this selectivity follows the choice and not the
[... 94 more lines not kept]
```

**Agent**

Checking the draft against the record, three phrasings are looser than what it states, so I'm tightening them.

**Agent calls Bash**

```bash
python - <<'E'
import os,re
p=os.environ['TMPDIR']+'/n.py'; s=open(p).read()
for a,b in [("41.7% of units are selective for direction under every reading and seed, evenly","41.7% of units are selective for direction, with every reading and seed inside the tolerance, evenly"),
("that 41% are selective for the direction of movement and 35% for the goal port, more than for any other task variable, that","that 41% are selective for the direction of movement, more than for the odor or the outcome, and 35% for the goal port, that"),
("has no error trial in 149 choices,","has no error trial, all 149 choices with a right side being correct,")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/n.py; cat docs/pilot-notes/feierstein-2006-01.md summaries/feierstein-2006-01.md; git status --short docs summaries entries attempts claims
```

```
110
# feierstein-2006, Feierstein et al. 2006

Twenty-four claims reproduced on the dataset, eight partially reproduced, three
not reproduced and four blocked, all four for missing data. Fifteen outcomes
rest on an assumption, most of them on one reading of a detail the paper leaves
open where another reading fails, and three (`epoch-modulation`,
`modulation-across-epochs` and `choice-probability-few`) change with the random
seed. The first verification round agreed with 37 of the 39 outcomes and gave
`modulation-across-epochs` as partially reproduced where the record had
reproduced, and `fig3b-stimulus-selective` as not reproduced where it had
partially reproduced; the author kept both. The second round agreed with all 39,
those two included, and nothing was proposed after it, so there was no third
round. CRCNS gives the dataset no version, and it is recorded as `unversioned`.
The paper, Feierstein, Quirk, Uchida, Sosulski and Mainen (Neuron 51:495-507),
records single units with tetrodes in the left orbitofrontal cortex of five rats
that sample an odor at a central port and go to a left or right goal port for
water, and reports that few units are selective for the odor, that 41% are
selective for the direction of movement, more than for the odor or the outcome,
and 35% for the goal port, that this selectivity follows the choice and not the
[... 96 more lines not kept]
```

**Agent**

I wrote the notes and the summary; no other file in the repository changed. `targets/dandisets.json` has no entry for `ofc-1` (CRCNS datasets are in `targets/crcns.json`). With no `catalystneuro` field to read, I left out the CatalystNeuro sentence.

**`docs/pilot-notes/feierstein-2006-01.md`**

# feierstein-2006, Feierstein et al. 2006

Twenty-four claims reproduced on the dataset, eight partially reproduced, three not reproduced and four blocked, all four for missing data. Fifteen outcomes rest on an assumption, most of them on one reading of a detail the paper leaves open where another reading fails, and three (`epoch-modulation`, `modulation-across-epochs` and `choice-probability-few`) change with the random seed. The first verification round agreed with 37 of the 39 outcomes and gave `modulation-across-epochs` as partially reproduced where the record had reproduced, and `fig3b-stimulus-selective` as not reproduced where it had partially reproduced; the author kept both. The second round agreed with all 39, those two included, and nothing was proposed after it, so there was no third round. CRCNS gives the dataset no version, and it is recorded as `unversioned`. The paper, Feierstein, Quirk, Uchida, Sosulski and Mainen (Neuron 51:495-507), records single units with tetrodes in the left orbitofrontal cortex of five rats that sample an odor at a central port and go to a left or right goal port for water, and reports that few units are selective for the odor, that 41% are selective for the direction of movement, more than for the odor or the outcome, and 35% for the goal port, that this selectivity follows the choice and not the odor, and that units combine the goal with the outcome of the trial. The claims were written from the version of record and its supplement; the paper links no code. The direction claims reproduce: 41.7% of units are selective for direction, with every reading and seed inside the tolerance, evenly for left and right (51.2% left), 54.0% are tuned in the response or the outcome epoch, and 48 of 49 units significant on both correct and error trials reverse their odor preference between them. Speed tuning (31.6% against 34.4%), the lack of a relation to choice bias and the selectivity on the return movement (17.9% against 19%, only in the 250 ms before the poke) reproduce too, and location selectivity does at 31.5% against 35%, inside the tolerance by less than one unit. That past choices add nothing (2.83% of units against 3.6%) holds only with an intercept, which the printed equations lack, and an SEM over ten. Stimulus selectivity is present but weaker, 11.5% against 14.5%. In multiple-odor sessions 22.7% of units separate odors of one side where the paper has 3.5%; nearly all come from P9 (25 of 75), while T5 gives 2 of 44, and the files hold 119 such units where the paper has 57. Outcome selectivity reproduces at 30.3% against 29%, and more units prefer omission than water (94 against 55), but the mean preference is -0.083 against -0.21. Location and outcome are combined more often than reported: 40.0% of location-selective units are selective for the outcome against 30%, and 46.2% of outcome-selective units for location against 34%. The first depends on where the outcome epoch of error trials starts: with the 0.5 s the claims file fixes it fails, with the files' own delay it is 30.4%, though in the sessions where 0.5 s fits it is still 35.5%; the second fails with the files' delay as well. Four of the seven example panels were found. The unit counts and narrow-spiking share, the recording sites, the depth claim and the water calibration are blocked, as the files hold no spike widths, histology, depths or calibration weights. Round 1 found that the error-trial window and a selection of trials that follow a goal port entry had not been run on every claim they bear on, that the mean choice probability had no chance level and that the accuracy claim rests on a mixed reading; in reply these variants were run, the chance level came out at 0.543 against the observed 0.562, and the test of odor modulation within a side was corrected from 3 of 15 to 4 of 15 units. Round 2 found sentences the outputs did not support, among them that five example panels were found and that the short water delays explain the weaker omission preference, which were corrected, and three missing assumption flags, which were added with two more. No outcome changed in either round, and no question went to a reader. The author's run took from 12:37 to 13:14 UTC, and the notebook ran in 78 s at first and 161 s at the end. One draft cell failed because P5/08_23_04b was misclassified, which was fixed, and an early `pip install` failed on a read-only path, so a separate environment was used.

Two pairs of units recorded in the same session share most of their spikes, and nothing in the files says so (critical): in T5/07_16_03b, 94% of the 40138 spikes of Sc2_2 lie within 0.5 ms of a spike of Sc2_1, and in N1/040706, 87% of the 36383 spikes of Sc4_1 lie within 0.5 ms of a spike of Sc5_1, on another tetrode. The smaller unit of each pair was left out, which leaves 520. The files hold 522 units where the paper recorded 598 and analysed 544, with no spike width, waveform, isolation distance or electrode depth, so the missing units cannot be named and the narrow-spiking ones cannot be left out (major). In 24 of 66 sessions the odor and the water came about 0.1 s after port entry, where the paper gives a random delay of 0.2 to 0.5 s, and MaxWaterDelay is 0; neither the description nor the paper mentions it, and it decides where the outcome epoch of an error trial starts (major). P5/08_23_04b (6 units, 52 trials) has no port events and no choices (major). The 119 analysed units from sessions with four or six odors compare with 57 in the paper, and the six-odor sessions of T5 present all six odors from the start, where the paper describes an opening block of two (major). The description says that P5 had a second pair of odors later in each session, but no variable marks those trials, and they may have been removed already (major). Five mixture sessions of W1 use 80/20 mixtures and N1/040701c a 50/50 mixture, neither of which the paper lists; N1/040701c has no error trial, all 149 choices with a right side being correct, where the other 21 sessions of N1 have 6.4 to 16.1% errors; TrialStart is out of order for 11 trials in nine sessions; and the units and reference of the times are not described (all minor). In the paper, the trial counts printed in Figures 3A and 9A match a session exactly only when trials that do not follow a trial with a goal port entry are left out, a selection it does not describe. It also disagrees with itself in four places: 8 of 221 units with past choices in the best model against about 18 in Figure 7B, 40 against 36 units selective for both location and outcome, 598 units less 8% giving about 550 and not 544, and 62 to 452 trials per session in the Results against 250 to 400 in the Experimental Procedures. The questions put to the paper's authors are whether that selection of trials was used in every analysis, which maximum delay was used for error trials in the sessions with short delays, how accuracy was scored in six-odor sessions, whether the regression had an intercept and how its SEM was computed, which units make up the 57, 39, 36 and 463 and which window measures the return movement, and which denominators, trials, blocks and sides were used for five more outcomes.

The author's points on the protocol: it does not say when a value outside the tolerance is partially and when not reproduced if the criterion is silent; a named reading can have no meaning in some sessions, as the two-odor block has none in sessions without one, and the choice was treated as an assumption; no rule covers a criterion that the files contradict, as with the 0.5 s delay in 24 sessions, and the criterion was kept with the files' value as a variant; when any reading may match, different readings can match under different seeds, and each seed was judged over all readings; `measured` is not defined when no reading matches, and the first one listed was recorded; several claims share a selection, and the seed of the claim that defines it was used; an unversioned dataset has no most recent published version, and `unversioned`, the DOI and the MD5 were recorded; the rule on duplicated recordings does not cover two units that share spikes within a session, and it was applied to them; and it does not say whether findings about the paper need a cell.

**`summaries/feierstein-2006-01.md`**

The paper's central finding held up in this data: many orbitofrontal neurons signal the direction of the rat's choice (41.7% against the paper's 41%), and they follow the choice and not the odor. Selectivity for the goal port and for the trial's outcome also reproduced, and few neurons were selective for the odor, somewhat fewer than reported. Neurons combined goal location with outcome more often than the paper reports, perhaps partly because it does not say which delay it used to time error trials. The preference for reward omission was present but weaker. Whether selectivity varies with recording depth could not be tested, as the dataset holds no electrode depths.

## End of run

20 turns, 1 minutes, $1.33 at API prices, result: success.
