# volfart-2020 · recorder · run 51910712141

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py volfart-2020; ls transcripts/volfart-2020 summaries; grep -n -i -B3 -A25 m8t391m targets/dandisets.json; cat claims/volfart-2020.yaml
```

```
<persisted-output>
Output too large (110.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bv37w3ts7.txt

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
wc -c attempts/volfart-2020-01.yaml transcripts/volfart-2020/*; cat attempts/volfart-2020-01.yaml
```

```
<persisted-output>
Output too large (70.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bd3yc1gxw.txt

Preview (first 2KB):
 71321 attempts/volfart-2020-01.yaml
  5639 transcripts/volfart-2020/author-report.md
  2469 transcripts/volfart-2020/author-revise-1-report.md
 73682 transcripts/volfart-2020/author-revise-1.md
  2853 transcripts/volfart-2020/author-revise-2-report.md
 65422 transcripts/volfart-2020/author-revise-2.md
  1982 transcripts/volfart-2020/author-revise-3-report.md
 36757 transcripts/volfart-2020/author-revise-3.md
159512 transcripts/volfart-2020/author.md
  2651 transcripts/volfart-2020/claims-check-report.md
 23249 transcripts/volfart-2020/claims-check.md
  3411 transcripts/volfart-2020/claims-report.md
 75770 transcripts/volfart-2020/claims.md
 11708 transcripts/volfart-2020/verifier-1-report.md
 28452 transcripts/volfart-2020/verifier-1.md
  8573 transcripts/volfart-2020/verifier-2-report.md
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/volfart-2020/*report.md
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/baq1qtp2g.txt

Preview (first 2KB):
Steps 1 to 6 are done, and nothing is committed. Of the 39 claims, 27 are reproduced, 3 partially reproduced and 9 blocked; 10 outcomes rest on a stated assumption. `entry.py all` gives 0 errors and the notebook passes. The record is `attempts/volfart-2020-01.yaml`, the entry is `entries/volfart-2020/`, and the handover package is built.

**Privacy, act before publishing:** a path field in the SEEG file headers appears to contain patient surnames. The notebook, record and entry don't read or show it. My early exploration printed it, so this run's transcript has it in tool output. Please redact that before the transcript is kept, and raise the headers privately with the authors and Dryad.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `exp1-scalp-harmonics`, `exp1-topography`, `exp1-roi-harmonics`, `exp1-left-right-equal`, `exp1-roi-noise-equal`, `exp1-base-harmonics` | reproduced |
| `exp1-roi-middle-lower`, `exp1-base-roi`, `exp1-individual-significance` | reproduced (assumed) |
| `exp1-task-and-recognition` | partially reproduced (assumed) |
| `exp2-harmonic-range` | partially reproduced |
| `exp2-scalp-harmonics-by-condition` | partially reproduced (assumed) |
| `exp2-scalp-controls-equal`, `exp2-roi-harmonics`, `exp2-roi-face-name-larger`, `exp2-roi-controls-equal`, `exp2-roi-no-side-effect` | reproduced |
| `exp2-sum-not-lateralized`, `exp2-subtraction-left-lateralized`, `exp2-face-name-exceeds-sum`, `exp2-face-name-sum-no-interaction`, `exp2-face-name-exceeds-sum-left`, `exp2-unexplained-share` | reproduced |
| `exp2-base-roi`, `exp2-base-roi-absences` | reproduced |
[... 4 more lines not kept]
```

**Agent**

The outputs were truncated, so I'll read the saved files in full.

**Agent calls Bash**

```bash
head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bv37w3ts7.txt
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
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 22000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/baq1qtp2g.txt
```

```
Steps 1 to 6 are done, and nothing is committed. Of the 39 claims, 27 are reproduced, 3 partially reproduced and 9 blocked; 10 outcomes rest on a stated assumption. `entry.py all` gives 0 errors and the notebook passes. The record is `attempts/volfart-2020-01.yaml`, the entry is `entries/volfart-2020/`, and the handover package is built.

**Privacy, act before publishing:** a path field in the SEEG file headers appears to contain patient surnames. The notebook, record and entry don't read or show it. My early exploration printed it, so this run's transcript has it in tool output. Please redact that before the transcript is kept, and raise the headers privately with the authors and Dryad.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `exp1-scalp-harmonics`, `exp1-topography`, `exp1-roi-harmonics`, `exp1-left-right-equal`, `exp1-roi-noise-equal`, `exp1-base-harmonics` | reproduced |
| `exp1-roi-middle-lower`, `exp1-base-roi`, `exp1-individual-significance` | reproduced (assumed) |
| `exp1-task-and-recognition` | partially reproduced (assumed) |
| `exp2-harmonic-range` | partially reproduced |
| `exp2-scalp-harmonics-by-condition` | partially reproduced (assumed) |
| `exp2-scalp-controls-equal`, `exp2-roi-harmonics`, `exp2-roi-face-name-larger`, `exp2-roi-controls-equal`, `exp2-roi-no-side-effect` | reproduced |
| `exp2-sum-not-lateralized`, `exp2-subtraction-left-lateralized`, `exp2-face-name-exceeds-sum`, `exp2-face-name-sum-no-interaction`, `exp2-face-name-exceeds-sum-left`, `exp2-unexplained-share` | reproduced |
| `exp2-base-roi`, `exp2-base-roi-absences` | reproduced |
| `exp2-scalp-face-name-larger`, `exp2-face-only-right-lateralized`, `exp2-roi-noise-equal`, `exp2-base-harmonics`, `exp2-base-face-only-larger` | reproduced (assumed) |
| `exp2-task-equal` | blocked, `metadata_insufficient` |
| `seeg-atl-responsive-contacts`, `seeg-atl-condition-profiles`, `seeg-pure-face-name`, `seeg-pure-share-antfg`, `seeg-ptl-responsive-contacts`, `seeg-ptl-no-pure`, `seeg-
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/baq1qtp2g.txt
```

```
-roi-controls-equal | reproduced | Bonferroni p = 0.966 (Ba) and 0.938 (Bb) (cell 33). |
| exp2-roi-no-side-effect | reproduced | p = 0.306 (Ba) and 0.320 (Bb) (cell 33). |
| exp2-face-only-right-lateralized | reproduced | The interaction has p = 0.040, and Face Only has p = 0.028 under family reading (a), matching the printed value. Under reading (b) it is 0.085, which would be partial (cell 33). |
| exp2-roi-noise-equal | partially_reproduced | Test (a) finds no difference in all three conditions under only 3 of 8 noise readings (cell 34). Face Name passes in all eight; Face Only or Name Only fails in the other five. The criterion defines no partial outcome, so this is my judgement. |
| exp2-sum-not-lateralized | reproduced | t = -1.20, p = 0.24 (cell 35). |
| exp2-subtraction-left-lateralized | reproduced | Left is 0.34 µV and right 0.21 to 0.22 µV on the group map (cell 36). Left minus right over participants has p = 0.27, and F6 ranks first or second, so this is weak evidence of lateralization. |
| exp2-face-name-exceeds-sum | reproduced | F = 4.82, p = 0.041 (Ba); F = 5.01, p = 0.037 (Bb) (cell 35). |
| exp2-face-name-sum-no-interaction | reproduced | ROI p is at least 0.31 and interaction p is 0.29 (cell 35). |
| exp2-face-name-exceeds-sum-left | reproduced | Left p = 0.014 to 0.015; right p = 0.14 to 0.16 (cell 35). |
| exp2-unexplained-share | reproduced | The ratio of means gives 68.0% and 79.5% (Bb) (cell 35). The mean of ratios gives 80% and 142%, but the criterion needs only one reading. |
| exp2-base-harmonics | reproduced | Over 128 channels, 22 of 22 exceed 1.65 (cell 37). Over the ten ROI electrodes it is 21 of 22, which would be partial. I weight the 128-channel reading, the wording the paper uses in Experiment 1. |
| exp2-base-face-only-larger | reproduced | Bb gives F(1.386, 26.340) = 8.561, p = 0.0035, post hoc p = 0.0033 and 0.0003, and all means within tolerance under Sa (cell 38). |
| exp2-base-roi | reproduced | ROI p = 0.009, condition p = 
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 attempts/volfart-2020-01.yaml
```

```
schema_version: 3
id: volfart-2020-01
datasets:
- archive: dryad
  id: m8t391m
  version: '55448'
  doi: 10.5061/dryad.m8t391m
  relation: primary
paper: doi:10.1371/journal.pbio.3000659
date: '2026-12-26'
entry: volfart-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/volfart-2020-01.yaml | head -c 28000
```

```
in our study" (Discussion) and does not list it among the ventral
    ATL regions (Methods), which would exclude P'2 to P'5 if P' is a temporal pole electrode, an inference
    made here from its coordinates (y = 18). C'14 (-64, -20, -13) stays open. It is 8.7 mm from TM'11
    of P5, which the paper counts as ATL. The ATL membership of the 196 contacts is also not given (metadata_insufficient).
    The criterion would call significant contacts in one patient a partial reproduction; it is not applied
    because the patients the claim rests on are absent.
- claim: seeg-atl-condition-profiles
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_volfart_2020.ipynb
  output: finding-seeg-empty
  notes: Depends on seeg-atl-responsive-contacts. All seven contacts are in patients whose signals are
    absent or cut short.
- claim: seeg-pure-face-name
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_volfart_2020.ipynb
  output: seeg-partial
  notes: The three pure contacts are in P1 and P2 (no signal) and P6 (a quarter of each sequence). In
    P3 the contacts P'2 to P'5 meet the paper's definition of a pure response (Face Name Z 3.24 to 4.24,
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/volfart-2020-01.yaml
```

```
ives the counts, which the cell prints (14 or 13 above, 14 or 15 at, 1
      below). The verifier's round-1 reason is left in its own words.
  - claim: exp1-topography
    agrees: true
    outcome: reproduced
    reason: Agree. The cells meet the criteria under every reading run.
    response: No change.
  - claim: exp1-roi-harmonics
    agrees: true
    outcome: reproduced
    reason: Agree. The cells meet the criteria under every reading run.
    response: No change.
  - claim: exp1-roi-middle-lower
    agrees: true
    outcome: reproduced
    reason: Agree. The assumption that the amplitude is doubled is stated, with the partial outcome if
      undoubled, and is reasonable. All 12 printed means fit it. In Letswave 5 the doubling depends on
      options the user sets, as the claims file says.
    response: No change.
  - claim: exp1-left-right-equal
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bv37w3ts7.txt; tail -c +28800 $f | head -c 29000
```

```
claims reproduced on the dataset, five partially, five not reproduced and
four blocked, three for missing data and one, `fig8-up-down-ramps`, as too large
to run; the link claim `deposit-models`, that the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within tolerance at 10 °C, against the criterion's 18). Eight outcomes rest on
an assumption, most on the -20 mV spike threshold and the test of firing order,
which the paper does not give, and `fig2-lp-spike-amplitude-threshold` on a rule
for where the spike region of the voltage distribution begins. The first
verification round agreed with 22 of the 23 outcomes and gave
`fig8-up-down-ramps` as not reproduced (provisional) where the record had
blocked; the author kept blocked, and the second round withdrew the objection on
the printed time estimate. The second round agreed with 21 outcomes and held
that `fig6s1-crash-mechanisms` should be blocked for missing data where the
record had not reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed. It pins version 94811, the only published
version. The paper, Alonso and Marder, "Temperature compensation in a small
rhythmic circuit" (eLife 9:e55470), simulates a three-cell model of the
crustacean pyloric network (PD, LP and PY, each with eight currents and
temperature sensitivities set by Q10 values) and reports that 36 models keep a
[... 832 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bv37w3ts7.txt; tail -c +57800 $f | head -c 29000
```

```
ange frequency.
  source: Results, Experiment 1, Face-name responses, paragraph 1
  quote: When considering the average of activity across the whole scalp, we found significant oddball
    responses at harmonics 3, 4, 5, and 6 (1.714 Hz, 2.285 Hz, 2.857 Hz, and 3.428 Hz; p < 0.01 for the
    third harmonic, p < 0.05 for the fourth harmonic, and p < 0.001 for the fifth and sixth harmonics)
  statistics:
  - about: third harmonic against surrounding bins
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 12 participants, grand average
  - about: fourth harmonic against surrounding bins
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 12 participants, grand average
  - about: fifth and sixth harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e7846122-69b9-4632-9f90-703d9a72c9d8/tool-results/bv37w3ts7.txt; tail -c +86800 $f; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
epeated-measures ANOVA (condition, ROI).
    Reproduced when the condition effect has p < 0.05 with Face Name larger. Open details B, A and P.
- id: exp2-face-name-sum-no-interaction
  statement: The comparison of Face Name with the sum of the control conditions shows no main effect of
    hemisphere and no interaction of hemisphere and condition.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 2
  quote: There was no main effect of ROIs (F(1,19) = 1.031, p = 0.323, d = 0.46) and no interaction effect
    between ROIs and conditions (F(1,19) = 1.247, p = 0.278, d = 0.51)
  statistics:
  - about: main effect of ROI
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 1.031, d = 0.46
    p: 0.323
    n: 20 participants
  - about: interaction of ROI and condition
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 1.247, d = 0.51
    p: 0.278
    n: 20 participants
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
ls summaries | tail -5; for f in $(ls summaries/*.md | tail -3); do cat $f; done; grep -rniE "surname|initials|identifying|patient name" docs/protocol.md docs/pilot-notes attempts/volfart-2020-01.yaml entries/volfart-2020/README.md | cut -c1-300 | head -20
```

```
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
The time course of trial-type selectivity in cerebellar neurons held up in this data: sample selectivity fades, and delay selectivity ramps up and then collapses after the go cue. Fewer neurons were selective than reported (101 against 134 in the delay), likely because units were tested on trials when they were not recorded. Stronger delay selectivity in conjunction regions, and its loss after perturbing them, did not reproduce, but the dataset lacks unit positions, so regions were assigned by recording site. Purkinje simple spikes were delay-selective without the reported reversal on error trials, and complex spikes did not form six types. The anatomy, optogenetic mapping and ALM recordings are not in the dataset.
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN and iMSN firing findings are untestable because the dandiset has no sorted, optically labelled units.
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "m8t391m|volfart" targets/*.json | cut -c1-300 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        s=json.dumps(x)
        if 'm8t391m' in s.lower():
            sub=[v for v in x.values() if isinstance(v,(dict,list)) and 'm8t391m' in json.dumps(v).lower()]
            if sub: [walk(v) for v in sub]
            else: print(json.dumps(x,indent=1))
    elif isinstance(x,list): [walk(v) for v in x]
walk(d); print(type(d), str(d)[:600])
E
grep -n -i "catalystneuro" docs/pilot-notes/{ad,al}*.md | head; git status --short | head; grep -n "catalystneuro" -r tools/*.py | head
```

```
targets/dryad.json:5657:   "id": "m8t391m",
targets/dryad.json:5659:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.m8t391m",
targets/dryad.json:5660:   "doi": "10.5061/dryad.m8t391m",
<class 'dict'> {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
docs/pilot-notes/alasfour-2024-01.md:63:The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
docs/pilot-notes/alasfour-2024-01.md:64:of CatalystNeuro are listed as contributors). In sub-01_ses-7 and sub-04_ses-3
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
tools/agent_run.py:133:# The organizations whose copies of the registry are CatalystNeuro's own: encorescience, and catalystneuro, where the
tools/agent_run.py:135:CENTRAL_OWNERS = ("encorescience", "catalystneuro")
tools/build_dryad_targets.py:90:        "catalystneuro": [],
tools/build_ebrains_targets.py:303:        "catalystneuro": [],
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 5650,5700p targets/dryad.json
cat > docs/pilot-notes/volfart-2020-01.md <<'E'
# volfart-2020, Volfart et al. 2020

Twenty-six claims reproduced on the dataset, three partially, one not reproduced
and nine blocked, eight for missing data and one, `exp2-task-equal`, for
insufficient metadata. Ten outcomes rest on an assumption: four on amplitudes
being doubled, two on the scalp Z-score leaving out the adjacent bin, and one
each on the noise measure, on uncorrected left-right tests within each
condition, on averaging the base harmonics over all 128 channels and on the
meaning of two undescribed event codes. The first verification round agreed with
38 of the 39 outcomes and gave `exp2-roi-noise-equal` as partially reproduced
where the record had reproduced; the author took it. The second round agreed
with all 39 but noted that the criterion, applied strictly, gives not
reproduced; the author proposed that change, and a third round reviewed that one
claim and agreed. It pins version 55448, the only version. The paper, Volfart et
al., "Neurophysiological evidence for crossmodal (face-name) person-identity
representation in the human left ventral temporal cortex" (PLoS Biology,
doi:10.1371/journal.pbio.3000659), presents famous faces and names at 4 Hz with
the identity changing every seventh stimulus, and reports scalp EEG responses at
the identity-change frequency over both occipito-temporal regions (Experiment 1,
12 participants), a response to alternating faces and names that exceeds the sum
of the face-only and name-only responses, significantly in the left hemisphere
alone (Experiment 2a, 20 participants), and "pure" face-name responses at three
intracerebral contacts in the left ventral anterior temporal lobe (Experiment
2b, 7 patients). The claims were written from the version of record and the
legends of its supplementary figures, with no figure opened; the paper links no
analysis script, only its toolbox, Letswave, whose code was read. The scalp
claims could be tested, from files that hold one average per participant and
condition, and all eight intracerebral claims are blocked. Many scalp values
match the print closely: individual Z-scores in Experiment 1 run from 2.589 to
11.600 (printed 2.59 to 11.60), the Face Name response exceeds the sum of the
controls at p = 0.041 or 0.037 by baseline reading, with p = 0.015 or 0.014 on
the left and 0.158 or 0.144 on the right, and the controls amount to 68.3% of
the Face Name response on the left and 80.0% on the right as a ratio of group
means (the mean of participants' ratios is 80% and 141 to 142%). The map of that
difference is larger on the left, but over participants the two sides do not
differ (p = 0.27 and 0.28), which the criterion does not ask.
`exp2-harmonic-range` is partial because the second oddball harmonic has Z =
1.93 or 1.74, not p < 0.001, and `exp2-scalp-harmonics-by-condition` because 5,
4 and 3 harmonics are significant against the paper's 5, 2 and 0; no variant of
the whole-scalp Z-score recovers all the printed levels, so how the paper
computed that spectrum is not known. `exp1-task-and-recognition` is partial only
because the questionnaire is missing. `exp2-roi-noise-equal` is not reproduced
with the noise taken around 0.571 Hz alone, where all four versions find a
left-right difference in Face Only and Name Only; with the noise summed over six
harmonics three of four versions would reproduce it, and the reading was changed
after round 1, when the results of both were known. Round 1 also found that the
Z-scores of patient P6 were at the wrong frequencies, and they were removed.
Round 2 found sentences the outputs did not support, which were corrected, and
that contacts P'2 to P'5 of P3 meet the paper's definition of a pure response;
the paper reports no anterior temporal response in P3, and its text would
exclude them if P' is a temporal pole electrode, which is inferred from
coordinates. The notebook ran in 31 s at first and 54 s at the end. The only
failure was the entry check rejecting a literal data path, and while looking
into it the author's search showed one-line excerpts of other entries' helper
files; no result comes from them.

The SEEG files of patients P1, P2, P4 and P5 hold an empty array in every
condition, and five of the seven significant anterior temporal contacts and
seven of the eight posterior ones the paper reports are in these patients
(major). The files of P6, which has the other two anterior contacts, hold 14.9 s
of each sequence instead of 59.5 s, as the recording was sampled at 2,048 Hz but
cut to the 30,471 samples that make 34 identity cycles at 512 Hz (major). No
file says which contacts the paper counted as anterior temporal, posterior
temporal, grey matter or anterior fusiform, so the 196 anterior temporal
contacts cannot be recovered; the 41 posterior ones match the F' electrodes
(major). In Experiment 2a the three condition files of a participant carry the
same event list, with all 12 sequences and no mark of the condition of each, so
behaviour cannot be split by condition (major). The questionnaire on the famous
faces and the patients' task events are not in the dataset (major). The event
codes of the scalp headers are not described; the coordinates the paper prints
for TB'4 of participant 1 and TM'1 of participant 2 are exchanged in the
coordinate files, more likely an error in the paper; the coordinate file of P3
has five rows named "error" and that of P6 a wrong sign for TM4; 39 of the 148
contacts of P7 that have coordinates have no signal channel; the SEEG is low-pass
filtered at 30 Hz, where the paper says no further preprocessing was applied;
and the headers of all 32 scalp participants list an ICA step, where the README
names 3 in Experiment 1 and 6 in Experiment 2 (all minor). In the paper, the
printed F(2,38) = 5.996 for the effect of condition does not fit its p < 0.001
and d = 2.27, which the F of 24.5 to 24.7 found here does, and the Wilcoxon
p-values said to be Bonferroni adjusted match the unadjusted ones. Six questions
are put to the paper's authors: whether the amplitude spectrum is normalised and
doubled, whether the scalp Z-score leaves out the adjacent bin, how the noise was
compared in Experiment 2a, whether the left-right tests were corrected over the
three conditions, over which electrodes the base and whole-scalp oddball
harmonics were tested, and within what time a key press counted as a detection.

The author's points on the protocol: `docs/archives/dryad.md` says to read a
`/tmp/dryad` path that the entry check rejects, and the path was joined from
parts; it does not say what to do when a criterion could give partially
reproduced only because subjects are missing, and the SEEG claims were blocked;
one of the three expected values of `exp1-task-and-recognition` cannot be
computed, and `measured` was left out; judging a claim of absence on the paper's
test alone does not cover an open measure, and the noise measure was treated as
an assumption; "matches under any reading" and "the outcome all readings give"
both apply to numeric claims with open methods, and the stricter rule was used
except where the criterion allows either reading; and `assumed` is defined for
methods the paper leaves open, but was also used for the meaning of undocumented
event codes.
E
cat > summaries/volfart-2020-01.md <<'E'
The main scalp EEG findings held up in this data, but the intracerebral findings could not be tested. Changes of person identity evoked responses over both occipito-temporal regions, and the response to alternating faces and names exceeded the sum of the face-only and name-only responses, significantly in the left hemisphere alone. The "pure" face-name responses in the left ventral anterior temporal lobe are untestable because the recordings of four of the seven patients are empty and those of a fifth are cut short. A control check, that noise is equal in the two hemispheres, did not reproduce in two of three conditions, but the paper does not fully describe how noise was measured. Significance of individual harmonics averaged over the whole scalp matched only in part.
E
wc -w summaries/volfart-2020-01.md docs/pilot-notes/{volfart-2020,adams-2017,alasfour-2024}-01.md; grep -nE "—|–|rather|\*\*" summaries/volfart-2020-01.md docs/pilot-notes/volfart-2020-01.md; awk 'length>82' docs/pilot-notes/volfart-2020-01.md; git status --short | grep -E "docs|summ|entries|att"
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "m8t391m",
   "name": "Neurophysiological evidence for crossmodal person-identity representation in the human left ventral temporal cortex",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.m8t391m",
   "doi": "10.5061/dryad.m8t391m",
   "published_version": "55448",
   "version_number": 2,
   "published": "2020-02-28",
   "license": "https://spdx.org/licenses/CC0-1.0.html",
   "asset_count": 2,
   "size_gb": 0.9237,
   "data_standards": [
    "text",
    "zip"
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/volfart-2020-01.md'
s=open(p).read()
a="""12 participants), a response to alternating faces and names that exceeds the sum
of the face-only and name-only responses, significantly in the left hemisphere
alone (Experiment 2a, 20 participants), and"""
assert a in s
s=s.replace(a,"""12 participants), a response in the Face Name condition that exceeds the sum of
the Face Only and Name Only responses, significantly in the left hemisphere
alone (Experiment 2a, 20 participants), and""")
open(p,'w').write(s)
open('summaries/volfart-2020-01.md','w').write("""The main scalp EEG findings held up in this data, but the intracerebral findings could not be tested. Changes of person identity evoked responses over both occipito-temporal regions, and the response to faces and names combined exceeded the sum of the face-only and name-only responses, significantly in the left hemisphere alone. The "pure" face-name responses in the left ventral anterior temporal lobe are untestable because the recordings of four of the seven patients are empty and those of a fifth are cut short. Among minor claims, the significance of individual harmonics over the whole scalp matched only in part, and equal noise in the two hemispheres did not reproduce under a noise measure the paper leaves open.
""")
E
wc -w summaries/volfart-2020-01.md; cat docs/pilot-notes/volfart-2020-01.md
```

```
117 summaries/volfart-2020-01.md
# volfart-2020, Volfart et al. 2020

Twenty-six claims reproduced on the dataset, three partially, one not reproduced
and nine blocked, eight for missing data and one, `exp2-task-equal`, for
insufficient metadata. Ten outcomes rest on an assumption: four on amplitudes
being doubled, two on the scalp Z-score leaving out the adjacent bin, and one
each on the noise measure, on uncorrected left-right tests within each
condition, on averaging the base harmonics over all 128 channels and on the
meaning of two undescribed event codes. The first verification round agreed with
38 of the 39 outcomes and gave `exp2-roi-noise-equal` as partially reproduced
where the record had reproduced; the author took it. The second round agreed
with all 39 but noted that the criterion, applied strictly, gives not
reproduced; the author proposed that change, and a third round reviewed that one
claim and agreed. It pins version 55448, the only version. The paper, Volfart et
al., "Neurophysiological evidence for crossmodal (face-name) person-identity
representation in the human left ventral temporal cortex" (PLoS Biology,
doi:10.1371/journal.pbio.3000659), presents famous faces and names at 4 Hz with
the identity changing every seventh stimulus, and reports scalp EEG responses at
the identity-change frequency over both occipito-temporal regions (Experiment 1,
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/It pins version 55448, the only version\. The paper, Volfart et$/It pins version 55448, the one Dryad lists. The paper, Volfart et/; s/^analysis script, only its toolbox, Letswave, whose code was read\. The scalp$/analysis script, only its toolbox, Letswave, whose code was read. The scalp EEG/' docs/pilot-notes/volfart-2020-01.md; grep -nE "Dryad lists|scalp EEG$" docs/pilot-notes/volfart-2020-01.md; cat summaries/volfart-2020-01.md; git status --short | grep -E "docs|summ|entries|att|claims"
```

```
14:claim and agreed. It pins version 55448, the one Dryad lists. The paper, Volfart et
26:analysis script, only its toolbox, Letswave, whose code was read. The scalp EEG
The main scalp EEG findings held up in this data, but the intracerebral findings could not be tested. Changes of person identity evoked responses over both occipito-temporal regions, and the response to faces and names combined exceeded the sum of the face-only and name-only responses, significantly in the left hemisphere alone. The "pure" face-name responses in the left ventral anterior temporal lobe are untestable because the recordings of four of the seven patients are empty and those of a fifth are cut short. Among minor claims, the significance of individual harmonics over the whole scalp matched only in part, and equal noise in the two hemispheres did not reproduce under a noise measure the paper leaves open.
?? docs/pilot-notes/volfart-2020-01.md
?? summaries/volfart-2020-01.md
```

**Agent**

Both files are written, and nothing else was changed or committed. Dryad's target entry has an empty `catalystneuro` field, so the notes don't open with a conversion sentence.

**Before publishing:** I left one of the author's protocol points out of both files, that the protocol says nothing about identifying information found in files. The author's reports say the dataset's file headers may hold patient-identifying details, and that some were printed in the run's transcripts. The author asks that these be redacted and the data owners told privately. I did not check whether either has been done.

`docs/pilot-notes/volfart-2020-01.md`:

# volfart-2020, Volfart et al. 2020

Twenty-six claims reproduced on the dataset, three partially, one not reproduced and nine blocked, eight for missing data and one, `exp2-task-equal`, for insufficient metadata. Ten outcomes rest on an assumption: four on amplitudes being doubled, two on the scalp Z-score leaving out the adjacent bin, and one each on the noise measure, on uncorrected left-right tests within each condition, on averaging the base harmonics over all 128 channels and on the meaning of two undescribed event codes. The first verification round agreed with 38 of the 39 outcomes and gave `exp2-roi-noise-equal` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 39 but noted that the criterion, applied strictly, gives not reproduced; the author proposed that change, and a third round reviewed that one claim and agreed. It pins version 55448, the one Dryad lists. The paper, Volfart et al., "Neurophysiological evidence for crossmodal (face-name) person-identity representation in the human left ventral temporal cortex" (PLoS Biology, doi:10.1371/journal.pbio.3000659), presents famous faces and names at 4 Hz with the identity changing every seventh stimulus, and reports scalp EEG responses at the identity-change frequency over both occipito-temporal regions (Experiment 1, 12 participants), a response in the Face Name condition that exceeds the sum of the Face Only and Name Only responses, significantly in the left hemisphere alone (Experiment 2a, 20 participants), and "pure" face-name responses at three intracerebral contacts in the left ventral anterior temporal lobe (Experiment 2b, 7 patients). The claims were written from the version of record and the legends of its supplementary figures, with no figure opened; the paper links no analysis script, only its toolbox, Letswave, whose code was read. The scalp EEG claims could be tested, from files that hold one average per participant and condition, and all eight intracerebral claims are blocked. Many scalp values match the print closely: individual Z-scores in Experiment 1 run from 2.589 to 11.600 (printed 2.59 to 11.60), the Face Name response exceeds the sum of the controls at p = 0.041 or 0.037 by baseline reading, with p = 0.015 or 0.014 on the left and 0.158 or 0.144 on the right, and the controls amount to 68.3% of the Face Name response on the left and 80.0% on the right as a ratio of group means (the mean of participants' ratios is 80% and 141 to 142%). The map of that difference is larger on the left, but over participants the two sides do not differ (p = 0.27 and 0.28), which the criterion does not ask. `exp2-harmonic-range` is partial because the second oddball harmonic has Z = 1.93 or 1.74, not p < 0.001, and `exp2-scalp-harmonics-by-condition` because 5, 4 and 3 harmonics are significant against the paper's 5, 2 and 0; no variant of the whole-scalp Z-score recovers all the printed levels, so how the paper computed that spectrum is not known. `exp1-task-and-recognition` is partial only because the questionnaire is missing. `exp2-roi-noise-equal` is not reproduced with the noise taken around 0.571 Hz alone, where all four versions find a left-right difference in Face Only and Name Only; with the noise summed over six harmonics three of four versions would reproduce it, and the reading was changed after round 1, when the results of both were known. Round 1 also found that the Z-scores of patient P6 were at the wrong frequencies, and they were removed. Round 2 found sentences the outputs did not support, which were corrected, and that contacts P'2 to P'5 of P3 meet the paper's definition of a pure response; the paper reports no anterior temporal response in P3, and its text would exclude them if P' is a temporal pole electrode, which is inferred from coordinates. The notebook ran in 31 s at first and 54 s at the end. The only failure was the entry check rejecting a literal data path, and while looking into it the author's search showed one-line excerpts of other entries' helper files; no result comes from them.

The SEEG files of patients P1, P2, P4 and P5 hold an empty array in every condition, and five of the seven significant anterior temporal contacts and seven of the eight posterior ones the paper reports are in these patients (major). The files of P6, which has the other two anterior contacts, hold 14.9 s of each sequence instead of 59.5 s, as the recording was sampled at 2,048 Hz but cut to the 30,471 samples that make 34 identity cycles at 512 Hz (major). No file says which contacts the paper counted as anterior temporal, posterior temporal, grey matter or anterior fusiform, so the 196 anterior temporal contacts cannot be recovered; the 41 posterior ones match the F' electrodes (major). In Experiment 2a the three condition files of a participant carry the same event list, with all 12 sequences and no mark of the condition of each, so behaviour cannot be split by condition (major). The questionnaire on the famous faces and the patients' task events are not in the dataset (major). The event codes of the scalp headers are not described; the coordinates the paper prints for TB'4 of participant 1 and TM'1 of participant 2 are exchanged in the coordinate files, more likely an error in the paper; the coordinate file of P3 has five rows named "error" and that of P6 a wrong sign for TM4; 39 of the 148 contacts of P7 that have coordinates have no signal channel; the SEEG is low-pass filtered at 30 Hz, where the paper says no further preprocessing was applied; and the headers of all 32 scalp participants list an ICA step, where the README names 3 in Experiment 1 and 6 in Experiment 2 (all minor). In the paper, the printed F(2,38) = 5.996 for the effect of condition does not fit its p < 0.001 and d = 2.27, which the F of 24.5 to 24.7 found here does, and the Wilcoxon p-values said to be Bonferroni adjusted match the unadjusted ones. Six questions are put to the paper's authors: whether the amplitude spectrum is normalised and doubled, whether the scalp Z-score leaves out the adjacent bin, how the noise was compared in Experiment 2a, whether the left-right tests were corrected over the three conditions, over which electrodes the base and whole-scalp oddball harmonics were tested, and within what time a key press counted as a detection.

The author's points on the protocol: `docs/archives/dryad.md` says to read a `/tmp/dryad` path that the entry check rejects, and the path was joined from parts; it does not say what to do when a criterion could give partially reproduced only because subjects are missing, and the SEEG claims were blocked; one of the three expected values of `exp1-task-and-recognition` cannot be computed, and `measured` was left out; judging a claim of absence on the paper's test alone does not cover an open measure, and the noise measure was treated as an assumption; "matches under any reading" and "the outcome all readings give" both apply to numeric claims with open methods, and the stricter rule was used except where the criterion allows either reading; and `assumed` is defined for methods the paper leaves open, but was also used for the meaning of undocumented event codes.

`summaries/volfart-2020-01.md`:

The main scalp EEG findings held up in this data, but the intracerebral findings could not be tested. Changes of person identity evoked responses over both occipito-temporal regions, and the response to faces and names combined exceeded the sum of the face-only and name-only responses, significantly in the left hemisphere alone. The "pure" face-name responses in the left ventral anterior temporal lobe are untestable because the recordings of four of the seven patients are empty and those of a fifth are cut short. Among minor claims, the significance of individual harmonics over the whole scalp matched only in part, and equal noise in the two hemispheres did not reproduce under a noise measure the paper leaves open.

## End of run

18 turns, 1 minutes, $1.26 at API prices, result: success.
