# bender-2026 · recorder · run 52013664108

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; python tools/readme_row.py bender-2026; ls -la transcripts/bender-2026 summaries | head -60; wc attempts/bender-2026-01.yaml claims/bender-2026.yaml transcripts/bender-2026/*.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'catalystneuro' in o and ('655' in json.dumps(o)): print(json.dumps(o,indent=1)[:5000])
        else:
            for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/bender-2026.yaml
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bpjjrjq86.txt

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

```
<persisted-output>
Output too large (35.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/b6t3idajw.txt

Preview (first 2KB):
# Claims for Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural
# Syst Rehabil Eng, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
# Modulation in Rat Model". Its data are in SPARC dataset 655 (doi:10.26275/5cwo-mkpz).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access full text in Europe PMC (PMC13021142, JATS flattened,
# paper/10.1109-tnsre.2026.3663907.txt), with Methods, Results, Discussion and figure legends.
# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
# on the text and the legends. The displayed equations (heart rate error, controller output) are
# missing from the text; no criterion needs them.
#
# Code: the paper links no analysis code. Metrics were calculated in Spike2 v10 (CED) and
# statistics in JMP Pro 18; the controller was custom LabVIEW 2024 software. The paper names
# COSMIIC.org as the source of the stimulator; its public repositories
# (github.com/COSMIIC-Community), listed by name and description on 2026-12-26, show hardware,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bender-2026-01.yaml
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bjedu72r3.txt

Preview (first 2KB):
schema_version: 3
id: bender-2026-01
datasets:
- archive: sparc
  id: '655'
  version: '1'
  doi: 10.26275/5cwo-mkpz
  relation: primary
paper: doi:10.1109/tnsre.2026.3663907
date: 2026-12-26
entry: bender-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/bender-2026/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (34.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bchwz9t98.txt

Preview (first 2KB):
=== transcripts/bender-2026/author-report.md
The attempt on bender-2026 is recorded and handed over. Of 20 claims, 9 are reproduced, 5 partially reproduced and 6 blocked. The entry's checks give 0 errors, the notebook runs from a clean environment, and nothing was committed.

## 1. Outcomes

| Claim | Outcome | Result (paper's value in brackets) |
|---|---|---|
| fig5b-gain2-too-slow | reproduced | 298.5 s under 40%, mean 50.75%, SD 16.98% (same) |
| fig5c-gain5-near-setpoint | reproduced | mean 51.05%, SD 9.53% (51.05, 9.52); peak at 722.5 s |
| fig5d-gain10-near-setpoint-ringing | reproduced | mean 50.60%, SD 8.02% (same); 3 trials oscillate |
| fig7-time-to-setpoint | reproduced | all six values match |
| fig7-two-gain2-trials-after-perturbation | reproduced | 2 (2) |
| fig7-gain2-slower-than-5-and-10 | reproduced | p = 0.0040 and 0.0011 (same) |
| fig7-gain5-gain10-similar | reproduced | p = 0.0631 (same) |
| fig8-time-in-zone | reproduced | all six values match |
| fig8-no-significant-differences | reproduced | p = 0.0273, 0.0521 and 0.7239 (same) |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bpjjrjq86.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
[... 623 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/b6t3idajw.txt",
 "allow_large": true
}
```

```
1	# Claims for Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural
2	# Syst Rehabil Eng, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
3	# Modulation in Rat Model". Its data are in SPARC dataset 655 (doi:10.26275/5cwo-mkpz).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the open access full text in Europe PMC (PMC13021142, JATS flattened,
8	# paper/10.1109-tnsre.2026.3663907.txt), with Methods, Results, Discussion and figure legends.
9	# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
10	# on the text and the legends. The displayed equations (heart rate error, controller output) are
11	# missing from the text; no criterion needs them.
12	#
13	# Code: the paper links no analysis code. Metrics were calculated in Spike2 v10 (CED) and
14	# statistics in JMP Pro 18; the controller was custom LabVIEW 2024 software. The paper names
15	# COSMIIC.org as the source of the stimulator; its public repositories
16	# (github.com/COSMIIC-Community), listed by name and description on 2026-12-26, show hardware,
17	# firmware and documentation, and none described as this controller or this analysis. No
18	# criterion takes a detail from code. The archive's record also names a protocol
19	# (doi:10.17504/protocols.io.8epv5yo56l1b/v1). The paper does not cite it and it was not read.
20	#
[... 548 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bjedu72r3.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: bender-2026-01
3	datasets:
4	- archive: sparc
5	  id: '655'
6	  version: '1'
7	  doi: 10.26275/5cwo-mkpz
8	  relation: primary
9	paper: doi:10.1109/tnsre.2026.3663907
10	date: 2026-12-26
11	entry: bender-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 585 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da4adc5-66a5-4844-bf14-6b83e3f5543d/tool-results/bchwz9t98.txt",
 "allow_large": true
}
```

```
1	=== transcripts/bender-2026/author-report.md
2	The attempt on bender-2026 is recorded and handed over. Of 20 claims, 9 are reproduced, 5 partially reproduced and 6 blocked. The entry's checks give 0 errors, the notebook runs from a clean environment, and nothing was committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Result (paper's value in brackets) |
7	|---|---|---|
8	| fig5b-gain2-too-slow | reproduced | 298.5 s under 40%, mean 50.75%, SD 16.98% (same) |
9	| fig5c-gain5-near-setpoint | reproduced | mean 51.05%, SD 9.53% (51.05, 9.52); peak at 722.5 s |
10	| fig5d-gain10-near-setpoint-ringing | reproduced | mean 50.60%, SD 8.02% (same); 3 trials oscillate |
11	| fig7-time-to-setpoint | reproduced | all six values match |
12	| fig7-two-gain2-trials-after-perturbation | reproduced | 2 (2) |
13	| fig7-gain2-slower-than-5-and-10 | reproduced | p = 0.0040 and 0.0011 (same) |
14	| fig7-gain5-gain10-similar | reproduced | p = 0.0631 (same) |
15	| fig8-time-in-zone | reproduced | all six values match |
16	| fig8-no-significant-differences | reproduced | p = 0.0273, 0.0521 and 0.7239 (same) |
17	| fig6-gain2-slow | partial, assumed | 6 slow, 3 stable (8, 1) |
18	| fig6-gain5-stable | partial | 5 to 7 stable (9) |
19	| fig6-gain10-oscillations | partial, assumed | 5 stable, 3 oscillating, 1 slow (6, 3, 0) |
20	| fig4-block-starting-amplitude | partial | mean 1.86 mA, SD 0.994 (1.8, 0.9; SD limit 0.99), on 8 of 9 sets |
[... 367 more lines not kept]
```

**Agent**

The JSON lookup only hit false matches on "655", so I'll find the SPARC entry and look at some example summaries and the repeat-attempt and SPARC notes.

**Agent calls Bash**

```bash
cd  ls targets; grep -n -i -A45 -E 'sparc[:/]?655|5cwo-mkpz|3663907|"655"' targets/*.json | cut -c1-400 | head -90; cat summaries/README.md; for s in adams-2017-01 alasfour-2024-01 allen-2026-01 bech-2026-01 blackwell-2020-01; do echo "== $s"; cat summaries/$s.md; done; grep -l SPARC docs/pilot-notes/*.md | head; git status --short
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
targets/sparc.json:18447:   "id": "655",
targets/sparc.json-18448-   "name": "Single-electrode bidirectional control of heart rate via vagus nerve modulation in rat model",
targets/sparc.json-18449-   "url": "https://sparc.science/datasets/655?type=dataset",
targets/sparc.json:18450:   "doi": "10.26275/5cwo-mkpz",
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > docs/pilot-notes/bender-2026-01.md <<'E'
# bender-2026, Bender et al. 2026

Nine claims reproduced on the dataset, five partially, none not reproduced and
six blocked, four for missing data and two for underspecified methods. Three
outcomes, all partial, rest on an assumption: `fig4-block-starting-amplitude`,
that the current channel labelled "mAp" holds mA peak-to-peak,
`fig6-gain2-slow`, that the deposited code shows how the categories were meant,
and `fig6-gain10-oscillations`, on the Discussion's wording of the oscillation
rule. Both verification rounds agreed with all 20 outcomes, and nothing was
proposed for change, so there was no third round; the round 1 verifier noted
that the outcome table had been left in the notebook it was given, so its review
was not blind. The attempt pins version 1, the only version. The paper, Bender,
Green, Thakkar, Zimmerman, Elazab, Kilgore and Vrabec, "Single-Electrode,
Bidirectional Control of Heart Rate via Vagus Nerve Modulation in Rat Model"
(IEEE Trans Neural Syst Rehabil Eng), holds the heart rate of six anesthetized
rats at a setpoint against a synthetic vagal tone, with a fuzzy logic controller
that gives 1 to 30 Hz stimulation or 10 kHz block through one vagus nerve
electrode, and compares controller gains 2, 5 and 10 in nine trials each. The
claims were written from the open access full text without its figures; the paper
cites no supplement and links no analysis code. The claims of Figures 5, 7 and 8
on the controlled trials reproduce from the authors' deposited normalized
traces, nearly all to the printed digits: at gain 2 the average heart rate is
under 40% for 298.5 s, and gain 2 reaches the target zone later than gains 5 and
10 (p = 0.0040 and 0.0011). Recomputed from the raw beat times with the authors'
smoothing and saved 0% and 100% levels, the values stay within tolerance. With
0% at the lowest heart rate of the test stimulation, as the Methods say, the
values of these figures are not recovered and gain 2 is no longer significantly
slower (p = 0.0074 to 0.23 against the 0.005 level), while the two findings of
no difference hold under every reading. The three Figure 6 claims are partial,
as no reading gives the paper's counts: 6 slow and 3 stable trials at gain 2
against 8 and 1, 5 to 7 stable at gain 5 against 9, and 5 stable, 3 oscillating
and 1 slow at gain 10 against 6, 3 and 0. `fig3-bidirectional-single-electrode`
is partial because all 27 trials switch to block but only 5 return to
stimulation on the ramp down, 18 returning after 720 s and 4 never; the
comparison with trials without control could not be made, though heart rate
under block at the 30 Hz step is above the saved 0% level in 25 of 26 trials.
The block starting amplitude has a mean of 1.863 mA over eight of nine sets and
an SD of 0.994 against a limit of 0.99, which the missing set could bring within
tolerance; if "mAp" means peak, the claim would not be reproduced. The
stimulation and block sensitivities, the calibration fits and the trials without
control are blocked for missing data, and the slow return from block to
stimulation and the lack of impact of the onset response are blocked because the
paper gives no measure for either. Round 1 found that the unit of the block
current was assumed without saying so, that the partial outcome on it rests on
the missing ninth set, and that the matches depend on the authors' own
normalization; in reply the assumption was stated, the rank-sum tests were shown
under every reading and plots of all 27 recordings were added. Round 2 found
sentences the outputs did not support, among them that all 18 late returns to
stimulation followed the end of the sweep, when one came a second before it,
and these were corrected. The author asked a reader no questions. The notebook
ran in 24 s at first and the entry in 28 s at the end. Early errors in finding
when the controller was turned on were fixed before the final run.

The 0% level used to normalize heart rate is not the lowest rate of the 30 Hz
test stimulation, as the Methods say, but above it by more than 10 bpm in 10 of
26 trials and by up to 73 bpm; the levels are saved only as cursors in the .s2rx
files, no file explains how they were set, and they lie within 5 bpm of the mean
of the stimulation's last 30 s in 25 of 26 trials (major). The calibration
recordings, the slopes of Figure 4 and the four trials without control of Figure
5A are not in the dataset, whose readme calls it complete, and the only
calibration file lists R2 values of 11 calibrations, two more than the nine
sets, without saying which belongs to which set (major). In performances.xlsx,
12 of 27 rows (all trials of sub-Bimodal02, 03 and 04) give the start time and
internal trial number of another trial of the same rat (major). The second trial
of 5x_combined_file.csv is a gain 10 trial in place of a gain 5 one, and a sheet
of All_Trials_Combined.xlsx has the same swap (463 s for 411 s in the zone),
though the paper's Figure 7 and 8 values come from the right trial (major). The
control amplitude of sub-Bimodal01 is in Vpp with no conversion to current, and
nothing says whether the "mAp" of the other five rats is peak or peak-to-peak, a
factor of two (both major). The minor findings are that two saved 100% cursors
are about 15 bpm below the level that gives back the deposited traces, that the
CSV exports leave out the frequency envelopes and beat times, that the readme's
ages of 3 to 6 months differ from the paper's 7 to 11 weeks and one rat weighed
337 g against 400 to 600 g, and that six recordings hold earlier output of the
control electrode that no sheet mentions. In the paper, the counts of Figure 6
do not fit the times of Figure 8, as three gain 2 trials spend more than 420 s
in the zone where Figure 6 allows one, and two gain 5 trials spend less where it
has none. The deposited trialClassify.m counts oscillations from 35 and 66%
limits, not 40 and 60%, and does not give the Figure 6 counts either. The test
stimulation is on the perturbation electrode in all 26 recordings that hold one
and lasts 44 to 314 s, where the Methods give the control electrode and less
than 30 s. The questions put to the paper's authors are how the 0% level was
chosen, which traces, thresholds and rule order gave the Figure 6 counts, what
counts as a slow transition and in how many trials it was seen, what measures of
onset response and efficacy were used, whether "mAp" is peak or peak-to-peak,
and which calibrations are in Figure 4, with the first rat's starting block
current in mA.

The author's points on the protocol: a claim that depends on a blocked claim is
to be blocked, but in fig3 a part that can be tested already fails and settles
the outcome, so it was recorded as partially reproduced with the deviation
stated; it does not say whether the authors' processed data in the dataset can
decide an outcome, and the deposited traces were used with the raw recomputation
beside them; it does not cover paper code found only inside the dataset, which
the reader never saw, and it was run as a variant and used to support one
assumption; "reproduced under any reading" and "adopt one reading as an
assumption" pull apart when readings split between partial and not reproduced,
and those outcomes were marked `assumed`; it does not say what to do with a
deposited results table, here the R2 values, when the data behind it are
missing, and the claim was kept blocked though the values match the paper; the
file checksums are asked for in the notebook header, and with this many files
the first code cell prints them from the manifest; and the Spike2 library opens
only file paths while downloads to disk are not allowed, so the files were
opened from memory.
E
cat > summaries/bender-2026-01.md <<'E'
The paper's main comparison of controller gains held up in this data: gain 2 was too slow, while gains 5 and 10 reached the target heart rate sooner and kept the average near it. These matches rest on the authors' own 0% heart rate levels, which differ from the definition in the Methods. Control through a single electrode held only in part, because all 27 trials switched from stimulation to block but only 5 switched back as the vagal tone ramped down. The counts of stable, slow and oscillating trials also held in part, as they do not fit the paper's own times in the target zone. The calibration sensitivities and the course without control could not be tested because those recordings are not in the dataset.
E
wc -w summaries/bender-2026-01.md; grep -nE '—|rather|\*\*' summaries/bender-2026-01.md docs/pilot-notes/bender-2026-01.md; awk 'length>80' docs/pilot-notes/bender-2026-01.md; git status --short docs summaries attempts claims entries
```

```
127 summaries/bender-2026-01.md
claims were written from the open access full text without its figures; the paper
?? docs/pilot-notes/bender-2026-01.md
?? summaries/bender-2026-01.md
```

**Agent calls Bash**

```bash
cd 
cat > summaries/bender-2026-01.md <<'E'
The paper's main comparison of controller gains held up in this data: gain 2 was too slow, while gains 5 and 10 reached the target heart rate sooner and kept the average near it. These matches rest on the authors' own 0% heart rate levels, which differ from the Methods' definition. Bidirectional control through a single electrode held only in part: all 27 trials switched to block, but only 5 switched back to stimulation as the vagal tone ramped down. The counts of stable, slow and oscillating trials held in part, as they do not fit the paper's own times in the target zone. Calibration sensitivities and the course without control could not be tested because those recordings are not in the dataset.
E
python - <<'E'
p='docs/pilot-notes/bender-2026-01.md'
s=open(p).read()
for a,b in [("""Nine claims reproduced on the dataset, five partially, none not reproduced and
six blocked, four for""","""Nine claims reproduced on the dataset, five partially and six blocked, four for"""),
("control electrode that no sheet mentions.","control electrode that performances.xlsx does not mention.")]:
    assert s.count(a)==1; s=s.replace(a,b)
import textwrap
h,*ps=s.strip().split("\n\n")
s="\n\n".join([h]+[textwrap.fill(" ".join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in ps])+"\n"
open(p,'w').write(s)
E
wc -w summaries/bender-2026-01.md; cat docs/pilot-notes/bender-2026-01.md
```

```
123 summaries/bender-2026-01.md
# bender-2026, Bender et al. 2026

Nine claims reproduced on the dataset, five partially and six blocked, four for
missing data and two for underspecified methods. Three outcomes, all partial,
rest on an assumption: `fig4-block-starting-amplitude`, that the current
channel labelled "mAp" holds mA peak-to-peak, `fig6-gain2-slow`, that the
deposited code shows how the categories were meant, and
`fig6-gain10-oscillations`, on the Discussion's wording of the oscillation
rule. Both verification rounds agreed with all 20 outcomes, and nothing was
proposed for change, so there was no third round; the round 1 verifier noted
that the outcome table had been left in the notebook it was given, so its
review was not blind. The attempt pins version 1, the only version. The paper,
Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore and Vrabec,
"Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
Modulation in Rat Model" (IEEE Trans Neural Syst Rehabil Eng), holds the heart
rate of six anesthetized rats at a setpoint against a synthetic vagal tone,
with a fuzzy logic controller that gives 1 to 30 Hz stimulation or 10 kHz block
through one vagus nerve electrode, and compares controller gains 2, 5 and 10 in
nine trials each. The claims were written from the open access full text
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > summaries/bender-2026-01.md <<'E'
The paper's main comparison of controller gains held up in this data: gain 2 was too slow, while gains 5 and 10 reached the target heart rate sooner and kept the average near it. These matches rest on the authors' own 0% heart rate levels, which differ from the Methods' definition. Bidirectional control through one electrode held only in part: all 27 trials switched to block, but only 5 switched back to stimulation as the vagal tone ramped down. The counts of stable, slow and oscillating trials held in part, as they do not fit the paper's own times in the target zone. Calibration sensitivities and the course without control could not be tested because those recordings are missing.
E
wc -w summaries/bender-2026-01.md; git status --short docs summaries attempts claims entries
```

```
119 summaries/bender-2026-01.md
?? docs/pilot-notes/bender-2026-01.md
?? summaries/bender-2026-01.md
```

**Agent**

# bender-2026, Bender et al. 2026

Nine claims reproduced on the dataset, five partially and six blocked, four for missing data and two for underspecified methods. Three outcomes, all partial, rest on an assumption: `fig4-block-starting-amplitude`, that the current channel labelled "mAp" holds mA peak-to-peak, `fig6-gain2-slow`, that the deposited code shows how the categories were meant, and `fig6-gain10-oscillations`, on the Discussion's wording of the oscillation rule. Both verification rounds agreed with all 20 outcomes, and nothing was proposed for change, so there was no third round; the round 1 verifier noted that the outcome table had been left in the notebook it was given, so its review was not blind. The attempt pins version 1, the only version. The paper, Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore and Vrabec, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve Modulation in Rat Model" (IEEE Trans Neural Syst Rehabil Eng), holds the heart rate of six anesthetized rats at a setpoint against a synthetic vagal tone, with a fuzzy logic controller that gives 1 to 30 Hz stimulation or 10 kHz block through one vagus nerve electrode, and compares controller gains 2, 5 and 10 in nine trials each. The claims were written from the open access full text without its figures; the paper cites no supplement and links no analysis code. The claims of Figures 5, 7 and 8 on the controlled trials reproduce from the authors' deposited normalized traces, nearly all to the printed digits: at gain 2 the average heart rate is under 40% for 298.5 s, and gain 2 reaches the target zone later than gains 5 and 10 (p = 0.0040 and 0.0011). Recomputed from the raw beat times with the authors' smoothing and saved 0% and 100% levels, the values stay within tolerance. With 0% at the lowest heart rate of the test stimulation, as the Methods say, the values of these figures are not recovered and gain 2 is no longer significantly slower (p = 0.0074 to 0.23 against the 0.005 level), while the two findings of no difference hold under every reading. The three Figure 6 claims are partial, as no reading gives the paper's counts: 6 slow and 3 stable trials at gain 2 against 8 and 1, 5 to 7 stable at gain 5 against 9, and 5 stable, 3 oscillating and 1 slow at gain 10 against 6, 3 and 0. `fig3-bidirectional-single-electrode` is partial because all 27 trials switch to block but only 5 return to stimulation on the ramp down, 18 returning after 720 s and 4 never; the comparison with trials without control could not be made, though heart rate under block at the 30 Hz step is above the saved 0% level in 25 of 26 trials. The block starting amplitude has a mean of 1.863 mA over eight of nine sets and an SD of 0.994 against a limit of 0.99, which the missing set could bring within tolerance; if "mAp" means peak, the claim would not be reproduced. The stimulation and block sensitivities, the calibration fits and the trials without control are blocked for missing data, and the slow return from block to stimulation and the lack of impact of the onset response are blocked because the paper gives no measure for either. Round 1 found that the unit of the block current was assumed without saying so, that the partial outcome on it rests on the missing ninth set, and that the matches depend on the authors' own normalization; in reply the assumption was stated, the rank-sum tests were shown under every reading and plots of all 27 recordings were added. Round 2 found sentences the outputs did not support, among them that all 18 late returns to stimulation followed the end of the sweep, when one came a second before it, and these were corrected. The author asked a reader no questions. The notebook ran in 24 s at first and the entry in 28 s at the end. Early errors in finding when the controller was turned on were fixed before the final run.

The 0% level used to normalize heart rate is not the lowest rate of the 30 Hz test stimulation, as the Methods say, but above it by more than 10 bpm in 10 of 26 trials and by up to 73 bpm; the levels are saved only as cursors in the .s2rx files, no file explains how they were set, and they lie within 5 bpm of the mean of the stimulation's last 30 s in 25 of 26 trials (major). The calibration recordings, the slopes of Figure 4 and the four trials without control of Figure 5A are not in the dataset, whose readme calls it complete, and the only calibration file lists R2 values of 11 calibrations, two more than the nine sets, without saying which belongs to which set (major). In performances.xlsx, 12 of 27 rows (all trials of sub-Bimodal02, 03 and 04) give the start time and internal trial number of another trial of the same rat (major). The second trial of 5x_combined_file.csv is a gain 10 trial in place of a gain 5 one, and a sheet of All_Trials_Combined.xlsx has the same swap (463 s for 411 s in the zone), though the paper's Figure 7 and 8 values come from the right trial (major). The control amplitude of sub-Bimodal01 is in Vpp with no conversion to current, and nothing says whether the "mAp" of the other five rats is peak or peak-to-peak, a factor of two (both major). The minor findings are that two saved 100% cursors are about 15 bpm below the level that gives back the deposited traces, that the CSV exports leave out the frequency envelopes and beat times, that the readme's ages of 3 to 6 months differ from the paper's 7 to 11 weeks and one rat weighed 337 g against 400 to 600 g, and that six recordings hold earlier output of the control electrode that performances.xlsx does not mention. In the paper, the counts of Figure 6 do not fit the times of Figure 8, as three gain 2 trials spend more than 420 s in the zone where Figure 6 allows one, and two gain 5 trials spend less where it has none. The deposited trialClassify.m counts oscillations from 35 and 66% limits, not 40 and 60%, and does not give the Figure 6 counts either. The test stimulation is on the perturbation electrode in all 26 recordings that hold one and lasts 44 to 314 s, where the Methods give the control electrode and less than 30 s. The questions put to the paper's authors are how the 0% level was chosen, which traces, thresholds and rule order gave the Figure 6 counts, what counts as a slow transition and in how many trials it was seen, what measures of onset response and efficacy were used, whether "mAp" is peak or peak-to-peak, and which calibrations are in Figure 4, with the first rat's starting block current in mA.

The author's points on the protocol: a claim that depends on a blocked claim is to be blocked, but in fig3 a part that can be tested already fails and settles the outcome, so it was recorded as partially reproduced with the deviation stated; it does not say whether the authors' processed data in the dataset can decide an outcome, and the deposited traces were used with the raw recomputation beside them; it does not cover paper code found only inside the dataset, which the reader never saw, and it was run as a variant and used to support one assumption; "reproduced under any reading" and "adopt one reading as an assumption" pull apart when readings split between partial and not reproduced, and those outcomes were marked `assumed`; it does not say what to do with a deposited results table, here the R2 values, when the data behind it are missing, and the claim was kept blocked though the values match the paper; the file checksums are asked for in the notebook header, and with this many files the first code cell prints them from the manifest; and the Spike2 library opens only file paths while downloads to disk are not allowed, so the files were opened from memory.

---

The paper's main comparison of controller gains held up in this data: gain 2 was too slow, while gains 5 and 10 reached the target heart rate sooner and kept the average near it. These matches rest on the authors' own 0% heart rate levels, which differ from the Methods' definition. Bidirectional control through one electrode held only in part: all 27 trials switched to block, but only 5 switched back to stimulation as the vagal tone ramped down. The counts of stable, slow and oscillating trials held in part, as they do not fit the paper's own times in the target zone. Calibration sensitivities and the course without control could not be tested because those recordings are missing.

---

SPARC:655 is not in `targets/dandisets.json`. I used its entry in `targets/sparc.json`, where `catalystneuro` is empty, so the notes do not credit CatalystNeuro with a conversion.

## End of run

13 turns, 1 minutes, $1.02 at API prices, result: success.
