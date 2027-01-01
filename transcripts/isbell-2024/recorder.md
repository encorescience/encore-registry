# isbell-2024 · recorder · run 52854235788

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls transcripts/isbell-2024 summaries | head -40; python tools/readme_row.py isbell-2024; wc attempts/isbell-2024-01.yaml claims/isbell-2024.yaml transcripts/isbell-2024/*.md
```

**Agent calls Bash**

```bash
cat claims/isbell-2024.yaml; grep -n -B12 -A25 'ds005863' targets/dandisets.json | head -90
```

**Agent calls Bash**

```bash
cat attempts/isbell-2024-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/isbell-2024/*-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/bar828bag.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/bnn405mnw.txt

Preview (first 2KB):
# Claims for Isbell, Rodas De Leon & Richardson (2024), "Childhood family socioeconomic status is
# linked to adult brain electrophysiology", PLOS ONE, doi:10.1371/journal.pone.0307406.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11335154, JATS flattened), main
# text with Methods and Tables 1 to 3, and the supplement S1 Text (docx: Tables A to C, legends of
# Figs A to I, Appendix A with the education coding). No PDF was supplied, so the images of Figs 1
# to 4 were not seen; no claim rests on something visible only there.
#
# Code read: OSF project https://osf.io/43h75/ (OSF storage has no commits; script files dated
# 2024-02-16, read 2026-12-30). It holds the MATLAB scripts of the MMN pipeline (IDEA_MMN_01 to 10)
# and the P3b pipeline (IDEA_P3b_01 to 10), a README for each, a data dictionary
# (ChildhoodSESAdultERPs_DataDictionary.csv, dated 2024-07-23), averaged .erp files and the derived
# analysis table (ChildhoodSESAdultERPs_FinalDataset.csv). The scripts, READMEs and dictionary were
# read. The .erp files and the derived table were NOT opened, since they are data. The project does
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (87.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/bdh9tw13b.txt

Preview (first 2KB):
schema_version: 3
id: isbell-2024-01
datasets:
  - archive: openneuro
    id: ds005863
    version: 2.0.0
    doi: 10.18112/openneuro.ds005863.v2.0.0
    relation: primary
paper: doi:10.1371/journal.pone.0307406
date: '2026-12-30'
entry: isbell-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/b5h2z8lnd.txt

Preview (first 2KB):
=== transcripts/isbell-2024/author-report.md
# Reproduction attempt isbell-2024-01: report

I tested all 26 claims: 21 are reproduced, 4 partially reproduced, 1 not reproduced and none blocked. The attempt record is written, `entry.py check` gives 0 errors, and the handover package is built. Nothing was committed or pushed.

**I edited conclusion text after the clean run.** The code cells are identical to the executed copies. The header, six conclusions and the summary differ in the main notebook, so the run stamp no longer matches. A re-run takes about 87 minutes, which does not fit before 11:17.

## 1. Outcomes

(A) marks an outcome recorded as resting on an assumption. No outcome changes over the five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| osf-participants-link (added by me) | partial | 86 of 86 matched; 1 of 75 visual recordings missing |
| sample-characteristics | reproduced | n 86; 21.67, 12.64, 4.86 (21.84, 12.52, 4.89) |
| one-task-vs-both-tasks | reproduced | all p ≥ .145 |
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results; head -c 29000 $D/bar828bag.txt
```

```
=== docs/pilot-notes/abramson-2023-01.md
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results; tail -c +29001 $D/bar828bag.txt
```

```
for column, so that the README's
band order applies, is counted apart and reproduced. One outcome,
`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
iteration of the MUA model the same 90 surrogates and weights serve every
sample size. Two are marked seed sensitive. The first verification round
agreed with all 19 outcomes, as did the second; after the second the author
proposed changing `lfp-delta-exceeds-chance` from not reproduced to
reproduced, and a third round reviewed that one claim and agreed. It pins
version 0.251225.2239, the version the paper cites and the only published
one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
and LFP in 43 ten-minute resting state experiments in the barrel cortex of
11 awake rabbits, tests rolling window correlations with PO2 against AAFT
surrogate experiments and a Bayesian estimate of the chance rate, and
reports that 15 of 43 experiments have a Bonferroni-correlated neuron
against about 5 by chance (p_null 0.124), that of seven LFP bands only delta
exceeds chance, that surrogates correlate in every band, that bulk activity
does not track PO2, that a model of MUA needs about 30% or 50% of units
synchronized, and that clusters of participating neurons predict PO2 better
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results; head -c 28000 $D/b5h2z8lnd.txt
```

```
=== transcripts/isbell-2024/author-report.md
# Reproduction attempt isbell-2024-01: report

I tested all 26 claims: 21 are reproduced, 4 partially reproduced, 1 not reproduced and none blocked. The attempt record is written, `entry.py check` gives 0 errors, and the handover package is built. Nothing was committed or pushed.

**I edited conclusion text after the clean run.** The code cells are identical to the executed copies. The header, six conclusions and the summary differ in the main notebook, so the run stamp no longer matches. A re-run takes about 87 minutes, which does not fit before 11:17.

## 1. Outcomes

(A) marks an outcome recorded as resting on an assumption. No outcome changes over the five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| osf-participants-link (added by me) | partial | 86 of 86 matched; 1 of 75 visual recordings missing |
| sample-characteristics | reproduced | n 86; 21.67, 12.64, 4.86 (21.84, 12.52, 4.89) |
| one-task-vs-both-tasks | reproduced | all p ≥ .145 |
| mmn-amplitude | reproduced | -2.25 uV (-2.18) |
| mmn-condition-amplitudes (A) | reproduced | 0.70, -1.55 uV |
| p3b-amplitude | reproduced | 5.92 uV (5.94) |
| p3b-condition-amplitudes | reproduced | 6.13, 12.05 uV |
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results; tail -c +28001 $D/b5h2z8lnd.txt
```

```
written.

**`assumed: true` is set on six outcomes.** Each assumption is stated.

| Claim | Assumption | Reasonable? |
|---|---|---|
| mmn-condition-amplitudes, p3b-parent-education-step2, age-gender-null | Sample S1 | Yes, the claims file directs it |
| p3b-parent-education-correlation, p3b-parent-education-step1 | S1, and artifact channels b1 (all 26) | S1 yes. b1 is allowed by the claims file but is contradicted by the paper's own files (below) |
| mmn-p3b-data-quality-correlation | Assumed eye and mastoid positions for ICLabel | Yes. With scalp-only maps r = .294, which is within tolerance |

Dropping the assumption from `artifact-free-trial-counts` is justified, because the .erp bin label settles a1 (cell 17).

**Where the claims file departs from the paper (reported, not corrected)**
- **Artifact channels.** The Methods say "scalp channels of analytic interest" and "scalp channels of interest". The claims file calls "all scalp channels" the better supported reading.
  - The .erp histories record 19 of 26 channels (cell 17). The claims file's own argument, that z = 3.29 needs at least 13 channels, fits 19 equally well.
  - If b3 were adopted, `p3b-parent-education-correlation` would be not reproduced and `p3b-parent-education-step1` partially reproduced (cells 59 and 62).
  - This is the most consequential open point, and it is right to put it to a reader.
- **20 ms visual shift.** The claims file follows the Methods, but the paper's files show the visual codes were not shifted (cell 17). No outcome changes under `noshift` except `mmn-p3b-data-quality-correlation`, which becomes reproduced (cell 83).

### 2. Sentences the outputs do not support
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/isbell-2024-01.yaml
```

```
schema_version: 3
id: isbell-2024-01
datasets:
  - archive: openneuro
    id: ds005863
    version: 2.0.0
    doi: 10.18112/openneuro.ds005863.v2.0.0
    relation: primary
paper: doi:10.1371/journal.pone.0307406
date: '2026-12-30'
entry: isbell-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/isbell-2024-01.yaml | head -c 29000
```

```
ition file is not deposited. For ICLabel the mastoids are put at TP9 and TP10, the lateral
        eye electrodes at AF9 and AF10 and the lower one below the right eye; with maps from the scalp channels
        alone (variant topo) the outcome is the same.
      - Artifact channels are the 26 recorded scalp channels (reading b1, the better supported by the claims file);
        the cluster only (b2) gives the same outcome. The history in the paper's .erp files on OSF (pop_artextval,
        'Channel') records 19 channels (b3), and with those the outcome is the same. A reader is asked about it
        in questions/isbell-2024.yaml.
      - The visual codes are shifted by 20 ms, as the Methods state (EEG signal processing, "the stimulus event
        codes were shifted in time for 20 ms"). The paper's .erp files show that its visual codes were not shifted.
        Without the shift (variant noshift), and with the paper's processing as its files record it (as run),
        the outcome is the same.
      - The rule for bad channels leaves O1 of COCOA_072 out of the visual task, as the paper's .erp file of that
        participant does, though the Methods say no visual channel was excluded. Without it (variant not visual)
        the participant has too few trials and is lost, and the outcome is the same.
  - claim: p3b-subjective-ses-null
    outcome: reproduced
    notebook: reproduce_isbell_2024.ipynb
    output: claim:p3b-subjective-ses-null
    notes: B = -0.18, SE 0.21, p = .39, beta -.11, R2 change .010. Same under every reading and variant. Over
      the five seeds (ICA and bootstrap), p 0.325 to 0.392, with the same outcome.
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/isbell-2024-01.yaml
```

**Agent calls Bash**

```bash
head -c 29000 claims/isbell-2024.yaml
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/bdk49erc1.txt

Preview (first 2KB):
out it (variant not visual)
        the participant has too few trials and is lost, and the outcome is the same.
findings:
  - kind: data_missing
    severity: minor
    statement: The visual oddball recording of sub-072 (COCOA_085) is not in the dataset, though participants.tsv
      lists the task as completed and the paper's table counts it as usable. It is 1 of the paper's 75 P3b participants.
    versions:
      - 1.0.0
      - 2.0.0
    notebook: reproduce_isbell_2024.ipynb
    output: finding-missing-visual
  - kind: format_error
    severity: minor
    statement: The BrainVision headers of all 212 oddball recordings still name their data file as it was before
      the BIDS renaming (DataFile=COCOA_024_TONE.eeg beside sub-012_task-auditoryoddball_eeg.eeg), so a reader
[... 23 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +29001 claims/isbell-2024.yaml; grep -n -B12 -A25 'ds005863' targets/dandisets.json | head -90
```

```
ith one predictor added, the F test of the change in R2 is the
    same test). Reproduced when it is not significant, not reproduced when it is. B, its SE and the
    change in R2 are reported either way (paper, -.26, .20, and .07 to .09).
- id: mmn-parent-education-null
  statement: Childhood parent education was not associated with adult MMN amplitude, alone or with
    subjective SES in the model.
  source: Results, paragraph on the first hierarchical regression; Table 3, MMN, Steps 1 and 2; Fig 2a
  quote: There was no link between childhood parent educational attainment and MMN mean amplitude.
  statistics:
  - about: parent education, Step 1
    test: hierarchical linear regression
    statistic: B = -.05, SE B = .04, beta = -.13, R2 = .02
    p: 0.27
    n: 73 participants
  - about: parent education, Step 2
    test: hierarchical linear regression
    statistic: B = -.07, SE B = .05, beta = -.20, R2 = .03
    p: 0.13
    n: 73 participants
  depends_on:
[... 284 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29b6430c-209c-45c3-b6cd-a5ed153f6b4a/tool-results/bdk49erc1.txt"
}
```

```
1	out it (variant not visual)
2	        the participant has too few trials and is lost, and the outcome is the same.
3	findings:
4	  - kind: data_missing
5	    severity: minor
6	    statement: The visual oddball recording of sub-072 (COCOA_085) is not in the dataset, though participants.tsv
7	      lists the task as completed and the paper's table counts it as usable. It is 1 of the paper's 75 P3b participants.
8	    versions:
9	      - 1.0.0
10	      - 2.0.0
11	    notebook: reproduce_isbell_2024.ipynb
12	    output: finding-missing-visual
13	  - kind: format_error
14	    severity: minor
15	    statement: The BrainVision headers of all 212 oddball recordings still name their data file as it was before
16	      the BIDS renaming (DataFile=COCOA_024_TONE.eeg beside sub-012_task-auditoryoddball_eeg.eeg), so a reader
17	      that follows the header does not find the data. The header of sub-084 names EP_PILA_TONE_001 where
18	      participants.tsv gives COCOA_098, so whose recording it is is not confirmed by the header. The start time
19	      in its marker file, 2024-02-22 18:23, agrees with that participant's session, the only one on that day.
20	    notebook: reproduce_isbell_2024.ipynb
[... 483 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 22000 claims/isbell-2024.yaml
```

```
# Claims for Isbell, Rodas De Leon & Richardson (2024), "Childhood family socioeconomic status is
# linked to adult brain electrophysiology", PLOS ONE, doi:10.1371/journal.pone.0307406.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11335154, JATS flattened), main
# text with Methods and Tables 1 to 3, and the supplement S1 Text (docx: Tables A to C, legends of
# Figs A to I, Appendix A with the education coding). No PDF was supplied, so the images of Figs 1
# to 4 were not seen; no claim rests on something visible only there.
#
# Code read: OSF project https://osf.io/43h75/ (OSF storage has no commits; script files dated
# 2024-02-16, read 2026-12-30). It holds the MATLAB scripts of the MMN pipeline (IDEA_MMN_01 to 10)
# and the P3b pipeline (IDEA_P3b_01 to 10), a README for each, a data dictionary
# (ChildhoodSESAdultERPs_DataDictionary.csv, dated 2024-07-23), averaged .erp files and the derived
# analysis table (ChildhoodSESAdultERPs_FinalDataset.csv). The scripts, READMEs and dictionary were
# read. The .erp files and the derived table were NOT opened, since they are data. The project does
# not hold the bin descriptor files (SAS_Tone_Binlist.txt, VisualOddball_Bins_AllTrialTypes.txt),
# the channel list for artifact rejection (sheet "ARchans" of IDEA_BV_channellocations.xlsx), or a
# script for the regressions, which were run in Jamovi 2.3.28.
#
[... 356 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "ds005863",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "-B": 10,
 "-A": 25
}
```

```
No matches found
```

**Agent calls Bash**

```bash
cat summaries/README.md summaries/abramson-2023-01.md summaries/adams-2017-01.md summaries/alasfour-2024-01.md; ls docs/pilot-notes | grep -i isbell
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode,
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22000 claims/isbell-2024.yaml | head -c 7600; ls targets; grep -c . targets/dandisets.json; grep -il 005863 targets/* ; head -c 600 targets/dandisets.json
```

```
d' in the visual oddball task was 3.42 (n = 75).
  source: Table 1, row d'
  inferred: The value is only in Table 1 (mean 3.42, SD .70, range 1.89 to 5.15, n = 75). No
    sentence states it or describes the level of performance.
  expected:
    quantity: mean d'
    value: 3.42
    tolerance: 0.34
  depends_on:
  - osf-participants-link
  criterion: d' = Z(hit rate) - Z(false alarm rate) per participant (Methods, Behavioral performance).
    Hits are correct responses to rare stimuli, false alarms incorrect responses to frequent stimuli
    (OSF data dictionary, Rare_pracc and Freq_error), without practice trials. Rates of 1 are replaced
    with 0.995. For rates of 0 the dictionary prints 0.0005, but the maximum d' of Table 1 (5.15) is
    what 0.995 and 0.005 give, so both 0.005 and 0.0005 are readings, 0.005 the better supported. Also open, (b) a trial with no
    response, counted as an error or left out, and (c) responses outside 200 to 1000 ms, counted as
    given or left out as in the ERP analysis. The paper favours neither side of (b) or (c). Reproduced
    when the mean is within tolerance (10%) under the adopted reading; for (b) and (c) the author states
    the choice as an assumption when the outcomes differ. The sample is the P3b sample of p3b-amplitude.
- id: ses-measures-correlated
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/isbell-2024-01.md <<'E'
# isbell-2024, Isbell et al. 2024

Twenty-one claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the link claim `osf-participants-link`, which
the author added to match the paper's analysis table on OSF to the dataset's
participants, is counted apart and partially reproduced, as all 86 are matched
but one of the 75 visual recordings the table calls usable is missing. Six
outcomes rest on an assumption: five on the paper's own sample (S1, by the
exclusion flags of the OSF table), two of these also on testing all 26 scalp
channels for artifacts, and `mmn-p3b-data-quality-correlation` on the eye and
mastoid positions given to ICLabel. Both verification rounds agreed with all
26 outcomes and no change was proposed after the second, so there was no third
round. It pins version 2.0.0. The paper, Isbell, Rodas De Leon and Richardson,
"Childhood family socioeconomic status is linked to adult brain
electrophysiology" (PLOS ONE, doi:10.1371/journal.pone.0307406), records EEG
from 86 adults aged 18 to 30 in a passive auditory oddball (MMN, 73
participants) and an active visual oddball (P3b, 75), and reports that higher
childhood parent education goes with a larger P3b but not with the MMN, and
that subjective childhood SES is related to neither. The claims were written
from the version of record, its supplement and the OSF scripts, without the
figure images. Every claim could be tested, those on the P3b with 74 of the
paper's 75 participants. The amplitudes are close to the paper's, -2.25 uV
against -2.18 for the MMN and 5.92 against 5.94 for the P3b. Parent education
correlates with the P3b at r = .25, p = .032 (paper .26), and predicts it in
both regression steps (B = 0.21, p = .032, and 0.25, p = .022), but this
depends on two choices. Among everyone in the dataset who passes the stated
rules (S2, n = 86) r = .18 and p = .095. With the 19 artifact channels that the
paper's averaged .erp files record, p = .057, which would make the correlation
not reproduced and Step 1 partial, with p from .043 to .062 under four further
ICA seeds; with those channels and the rest of the paper's processing as its
files record it, p = .036. The null results for the MMN and for subjective SES
hold. `mmn-p3b-correlation` is not reproduced, with r = -.229, p = .075, n = 61
against -.26, and the record calls it a borderline miss with one recording
missing, not a contradiction: the power to find .26 is 0.53, the paper's own
amplitudes without the missing participant give p = .0505, and the processing
of the paper's scripts gives r = -.255, p = .047. `erp-data-quality` is partial
because the visual aSME values, 0.71 and 1.41 uV against 0.87 and 1.75, are too
low, likely because the paper's column is that of Pz alone, where all six
values are within tolerance. `mmn-p3b-data-quality-correlation` is significant
but just above tolerance (r = .345 against .31), and `robust-to-dprime-outlier`
is partial because no d' has z below -3.29, though the results hold without the
lowest scorer. Round 1 found that the miss on the MMN and P3b correlation was
weak evidence, that the dependence of the main result on the sample had to be
stated, and that the low visual aSME and the lost trials of sub-114 were
unexplained; in reply the author read the paper's 162 .erp files, which exposed
the 19 channels and an unapplied 20 ms shift and settled which frequent tones
were averaged. Round 2 found sentences the outputs did not support, among them
that three outcomes change under the scripts' own processing where four do, and
nine wrong seed ranges, which were corrected, and called the choice between 26
and 19 channels the most consequential open point. The author asked a reader no
questions at first; after the rounds `questions/isbell-2024.yaml` asks about
the artifact channels, the visual aSME and the 20 ms shift. The first
development run timed out after an hour with nothing saved, as the Python ICA
was slow, and a compiled version replaced it. The first clean run took 49 min
for the main notebook and 38 for the seeds notebook, and the one after round 1
took 59 and 48. After round 2 the full clean re-run did not finish, as one cell
passed the 60-minute limit on a slower machine: the main notebook was run alone
in 79 min, over the protocol's 60, with the same outcomes, and the seeds
notebook keeps its earlier run.

`Highest_Adult_Edu` is described as the highest level of the parents or legal
guardians but counts siblings and cousins, which puts it above every parent or
guardian listed for 5 participants, 2 of them in the paper's sample (major).
The other findings on the data are minor. The visual oddball recording of
sub-072 (COCOA_085) is not in the dataset, though `participants.tsv` lists the
task as completed. Nothing says which of the 127 participants are the paper's
86, or which recordings it left out and why; they can be told only from the OSF
table through the IDEAID column. 86 of the 98 visual recordings begin with 10
practice trials that carry the same codes as the task trials, which neither the
event tables nor the JSON files say, and sub-055 and sub-127 have 177 and 182
task trials in place of 200. The headers of all 212 oddball recordings name
their data file as it was before the BIDS renaming, and that of sub-084 names
EP_PILA_TONE_001 where `participants.tsv` gives COCOA_098, though its start time
agrees with that participant's session. There is no `channels.tsv` or
`electrodes.tsv`, so nothing says which channels are eye electrodes or mastoids.
Age is lower than in the paper's table for 85 of the 86, by up to 0.42 years,
own education differs for 3 and subjective SES for one. The paper's Methods do
not list the channels tested for artifacts or say that only frequent tones
preceded by a frequent tone are averaged, which its .erp files show. The
Methods say the stimulus codes were shifted by 20 ms, but the waveforms of all
74 visual recordings match the paper's only without the shift. The scripts
leave the mastoids out of the ICA, remove more components than the Methods say
and pass 0.1 and 40 Hz as passband edges where the Methods give the -6 dB
points. In the paper, Table 3 prints a beta of .87 that should equal the
correlation of .26, the d' outlier with z below -3.29 is not in its own table,
where the lowest z is -2.2, the OSF table excludes 4 participants for poor
visual data where the Methods give 2, and 4 more for accuracy, a rule the
Methods do not state, ten participants were assessed before the stated start of
23 February 2023, the bad channels in the .erp files do not match those the
Methods count, and two aSME values in the OSF table are negative, which a
standard error cannot be. Two questions are put to the paper's authors: whether
the visual aSME of Table C is that of Pz, and whether the 19 channels are the
channels of interest.

The author's points on the protocol: it is unclear whether `with_labels` covers
an outside list of participants, and it was treated as such with a link claim
added; it is unclear whether an author may add `depends_on` to existing claims,
which was done for four; a link criterion can only be written after seeing the
data, which was disclosed as a deviation; it is unclear whether using the
paper's own sample counts as an assumption, and it was marked where the wider
sample changes the outcome, except for `sample-characteristics`, whose
criterion fixes the sample; it does not say what to do when a variant, as
opposed to a listed reading, changes an outcome, and the Methods' version was
kept with the variants reported; assumptions that no reading covers, such as
electrode positions, were marked where they change the outcome; five seeds with
ICA nearly double the run time, so four went in a second notebook; conclusions
are to be checked after the run, but any correction to the text then needs a
full re-run, and the text was edited and the edit disclosed; and the wider
sample needs someone to look for a visible evoked potential, for which the aSME
outlier rule and the accuracy rule were used.
E
cat > summaries/isbell-2024-01.md <<'E'
The paper's main finding held up in this data, but only narrowly: adults whose parents had more education showed a larger P3b in a visual oddball task (r = .25 against the reported .26). It was not significant in the wider sample of everyone in the dataset who passes the stated rules, and it depends on which channels are checked for artifacts, which the paper does not list. Parent education was unrelated to the auditory MMN, and subjective childhood status to either response, as reported. The reported link between MMN and P3b size narrowly missed significance, with one participant's recording missing from the dataset. Average amplitudes and most minor claims reproduced, while some data-quality values and a reported performance outlier did not match.
E
wc -w summaries/isbell-2024-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/isbell-2024-01.md summaries/isbell-2024-01.md; grep -c . docs/pilot-notes/isbell-2024-01.md; git status --short 2>&1 | head
grep -n 'id:\|ask\|question' questions/isbell-2024.yaml | head -20
```

```
123 summaries/isbell-2024-01.md
107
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
6:questions:
8:  asked: 2026-12-30
9:  question: Steps 6 and 7 of mmn-amplitude, and p3b-amplitude after it, leave open which scalp channels are
26:  asked: 2026-12-30
27:  question: The criterion takes the visual aSME of Table C as that of the averaged cluster channel (a) or the
39:  asked: 2026-12-30
40:  question: The criterion shifts the visual stimulus codes by 20 ms, as the Methods say. The paper's own .erp files show
44:    The visual script on OSF asks to shift the numeric codes 11 to 55, while the recordings hold them as text (S 11).
[... 1 more lines not kept]
```

**Agent**

The notes are written. The summary is 123 words, over the limit of 120, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/isbell-2024-01.md <<'E'
The paper's main finding held up in this data, but narrowly: adults whose parents had more education showed a larger P3b in a visual oddball task (r = .25 against the reported .26). It was not significant among everyone in the dataset who passes the stated rules, and it depends on which channels are checked for artifacts, which the paper does not list. As reported, parent education was unrelated to the auditory MMN, and subjective childhood status to either response. The reported link between MMN and P3b size narrowly missed significance, with one participant's recording missing from the dataset. Average amplitudes and most minor claims reproduced, while some data-quality values and a reported performance outlier did not match.
E
wc -w summaries/isbell-2024-01.md; git status --short docs summaries attempts claims entries; cat docs/pilot-notes/isbell-2024-01.md
```

```
118 summaries/isbell-2024-01.md
?? docs/pilot-notes/isbell-2024-01.md
?? summaries/isbell-2024-01.md
# isbell-2024, Isbell et al. 2024

Twenty-one claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the link claim `osf-participants-link`, which
the author added to match the paper's analysis table on OSF to the dataset's
participants, is counted apart and partially reproduced, as all 86 are matched
but one of the 75 visual recordings the table calls usable is missing. Six
outcomes rest on an assumption: five on the paper's own sample (S1, by the
exclusion flags of the OSF table), two of these also on testing all 26 scalp
channels for artifacts, and `mmn-p3b-data-quality-correlation` on the eye and
mastoid positions given to ICLabel. Both verification rounds agreed with all
26 outcomes and no change was proposed after the second, so there was no third
round. It pins version 2.0.0. The paper, Isbell, Rodas De Leon and Richardson,
"Childhood family socioeconomic status is linked to adult brain
electrophysiology" (PLOS ONE, doi:10.1371/journal.pone.0307406), records EEG
from 86 adults aged 18 to 30 in a passive auditory oddball (MMN, 73
participants) and an active visual oddball (P3b, 75), and reports that higher
[... 93 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. `targets/dandisets.json` has no entry for ds005863, which is an OpenNeuro dataset, so the notes have no CatalystNeuro sentence.

`docs/pilot-notes/isbell-2024-01.md`:

# isbell-2024, Isbell et al. 2024

Twenty-one claims reproduced on the dataset, three partially and one not reproduced, and none blocked; the link claim `osf-participants-link`, which the author added to match the paper's analysis table on OSF to the dataset's participants, is counted apart and partially reproduced, as all 86 are matched but one of the 75 visual recordings the table calls usable is missing. Six outcomes rest on an assumption: five on the paper's own sample (S1, by the exclusion flags of the OSF table), two of these also on testing all 26 scalp channels for artifacts, and `mmn-p3b-data-quality-correlation` on the eye and mastoid positions given to ICLabel. Both verification rounds agreed with all 26 outcomes and no change was proposed after the second, so there was no third round. It pins version 2.0.0. The paper, Isbell, Rodas De Leon and Richardson, "Childhood family socioeconomic status is linked to adult brain electrophysiology" (PLOS ONE, doi:10.1371/journal.pone.0307406), records EEG from 86 adults aged 18 to 30 in a passive auditory oddball (MMN, 73 participants) and an active visual oddball (P3b, 75), and reports that higher childhood parent education goes with a larger P3b but not with the MMN, and that subjective childhood SES is related to neither. The claims were written from the version of record, its supplement and the OSF scripts, without the figure images. Every claim could be tested, those on the P3b with 74 of the paper's 75 participants. The amplitudes are close to the paper's, -2.25 uV against -2.18 for the MMN and 5.92 against 5.94 for the P3b. Parent education correlates with the P3b at r = .25, p = .032 (paper .26), and predicts it in both regression steps (B = 0.21, p = .032, and 0.25, p = .022), but this depends on two choices. Among everyone in the dataset who passes the stated rules (S2, n = 86) r = .18 and p = .095. With the 19 artifact channels that the paper's averaged .erp files record, p = .057, which would make the correlation not reproduced and Step 1 partial, with p from .043 to .062 under four further ICA seeds; with those channels and the rest of the paper's processing as its files record it, p = .036. The null results for the MMN and for subjective SES hold. `mmn-p3b-correlation` is not reproduced, with r = -.229, p = .075, n = 61 against -.26, and the record calls it a borderline miss with one recording missing, not a contradiction: the power to find .26 is 0.53, the paper's own amplitudes without the missing participant give p = .0505, and the processing of the paper's scripts gives r = -.255, p = .047. `erp-data-quality` is partial because the visual aSME values, 0.71 and 1.41 uV against 0.87 and 1.75, are too low, likely because the paper's column is that of Pz alone, where all six values are within tolerance. `mmn-p3b-data-quality-correlation` is significant but just above tolerance (r = .345 against .31), and `robust-to-dprime-outlier` is partial because no d' has z below -3.29, though the results hold without the lowest scorer. Round 1 found that the miss on the MMN and P3b correlation was weak evidence, that the dependence of the main result on the sample had to be stated, and that the low visual aSME and the lost trials of sub-114 were unexplained; in reply the author read the paper's 162 .erp files, which exposed the 19 channels and an unapplied 20 ms shift and settled which frequent tones were averaged. Round 2 found sentences the outputs did not support, among them that three outcomes change under the scripts' own processing where four do, and nine wrong seed ranges, which were corrected, and called the choice between 26 and 19 channels the most consequential open point. The author asked a reader no questions at first; after the rounds `questions/isbell-2024.yaml` asks about the artifact channels, the visual aSME and the 20 ms shift. The first development run timed out after an hour with nothing saved, as the Python ICA was slow, and a compiled version replaced it. The first clean run took 49 min for the main notebook and 38 for the seeds notebook, and the one after round 1 took 59 and 48. After round 2 the full clean re-run did not finish, as one cell passed the 60-minute limit on a slower machine: the main notebook was run alone in 79 min, over the protocol's 60, with the same outcomes, and the seeds notebook keeps its earlier run.

`Highest_Adult_Edu` is described as the highest level of the parents or legal guardians but counts siblings and cousins, which puts it above every parent or guardian listed for 5 participants, 2 of them in the paper's sample (major). The other findings on the data are minor. The visual oddball recording of sub-072 (COCOA_085) is not in the dataset, though `participants.tsv` lists the task as completed. Nothing says which of the 127 participants are the paper's 86, or which recordings it left out and why; they can be told only from the OSF table through the IDEAID column. 86 of the 98 visual recordings begin with 10 practice trials that carry the same codes as the task trials, which neither the event tables nor the JSON files say, and sub-055 and sub-127 have 177 and 182 task trials in place of 200. The headers of all 212 oddball recordings name their data file as it was before the BIDS renaming, and that of sub-084 names EP_PILA_TONE_001 where `participants.tsv` gives COCOA_098, though its start time agrees with that participant's session. There is no `channels.tsv` or `electrodes.tsv`, so nothing says which channels are eye electrodes or mastoids. Age is lower than in the paper's table for 85 of the 86, by up to 0.42 years, own education differs for 3 and subjective SES for one. The paper's Methods do not list the channels tested for artifacts or say that only frequent tones preceded by a frequent tone are averaged, which its .erp files show. The Methods say the stimulus codes were shifted by 20 ms, but the waveforms of all 74 visual recordings match the paper's only without the shift. The scripts leave the mastoids out of the ICA, remove more components than the Methods say and pass 0.1 and 40 Hz as passband edges where the Methods give the -6 dB points. In the paper, Table 3 prints a beta of .87 that should equal the correlation of .26, the d' outlier with z below -3.29 is not in its own table, where the lowest z is -2.2, the OSF table excludes 4 participants for poor visual data where the Methods give 2, and 4 more for accuracy, a rule the Methods do not state, ten participants were assessed before the stated start of 23 February 2023, the bad channels in the .erp files do not match those the Methods count, and two aSME values in the OSF table are negative, which a standard error cannot be. Two questions are put to the paper's authors: whether the visual aSME of Table C is that of Pz, and whether the 19 channels are the channels of interest.

The author's points on the protocol: it is unclear whether `with_labels` covers an outside list of participants, and it was treated as such with a link claim added; it is unclear whether an author may add `depends_on` to existing claims, which was done for four; a link criterion can only be written after seeing the data, which was disclosed as a deviation; it is unclear whether using the paper's own sample counts as an assumption, and it was marked where the wider sample changes the outcome, except for `sample-characteristics`, whose criterion fixes the sample; it does not say what to do when a variant, as opposed to a listed reading, changes an outcome, and the Methods' version was kept with the variants reported; assumptions that no reading covers, such as electrode positions, were marked where they change the outcome; five seeds with ICA nearly double the run time, so four went in a second notebook; conclusions are to be checked after the run, but any correction to the text then needs a full re-run, and the text was edited and the edit disclosed; and the wider sample needs someone to look for a visible evoked potential, for which the aSME outlier rule and the accuracy rule were used.

`summaries/isbell-2024-01.md`:

The paper's main finding held up in this data, but narrowly: adults whose parents had more education showed a larger P3b in a visual oddball task (r = .25 against the reported .26). It was not significant among everyone in the dataset who passes the stated rules, and it depends on which channels are checked for artifacts, which the paper does not list. As reported, parent education was unrelated to the auditory MMN, and subjective childhood status to either response. The reported link between MMN and P3b size narrowly missed significance, with one participant's recording missing from the dataset. Average amplitudes and most minor claims reproduced, while some data-quality values and a reported performance outlier did not match.

## End of run

21 turns, 1 minutes, $1.11 at API prices, result: success.
