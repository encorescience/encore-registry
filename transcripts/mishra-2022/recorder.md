# mishra-2022 · recorder · run 52780876991

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py mishra-2022; ls -la transcripts/mishra-2022 attempts/mishra-2022* summaries | head -60; wc attempts/mishra-2022-01.yaml claims/mishra-2022.yaml transcripts/mishra-2022/*.md; grep -n -B5 -A40 'ds003751' targets/dandisets.json | head -120
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mishra-2022-01.yaml"
}
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdd76b08-581e-49fc-b851-1cc8adf0ac33/tool-results/b3quaec1z.txt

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
1	schema_version: 3
2	id: mishra-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds003751
6	  version: 1.0.6
7	  doi: 10.18112/openneuro.ds003751.v1.0.6
8	  relation: primary
9	paper: doi:10.3390/brainsci12060702
10	date: 2026-12-30
11	entry: mishra-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 621 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mishra-2022.yaml"
}
```

```
1	# Claims for Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, "Cardiac-Brain
2	# Dynamics Depend on Context Familiarity and Their Interaction Predicts Experience of Emotional
3	# Arousal". The paper names OPENNEURO:ds003751 (v1.0.3) as its data.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
6	# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data or files of the dataset
7	# were looked at.
8	#
9	# Text read: the version of record as served by PubMed Central (PMC9220998, JATS flattened to
10	# text), with its Methods, figure legends and Appendix A. The paper has no supplement. No PDF was
11	# supplied and the figure images could not be fetched, so Figures 3 to 6 were read from their
12	# legends and the text only. The paper links no analysis code. Its reference 47, cited for the
13	# manual rejection sheet, is the dataset itself, and reference 45 (osf.io/tgcj8) is the film clips.
14	#
15	# Data the paper used (Methods 2.1 to 2.5, 2.8): 43 participants recorded, 3 excluded for excessive
16	# movement, 40 analysed (3 female, mean age 23.3). Each saw nine emotional clips of 60 s out of a
17	# set of 15 (Table A1) and two non-emotional clips, which were not analysed. While watching they
18	# clicked the mouse when they felt an emotion. After each clip they rated valence, arousal and
19	# dominance (1 to 9) and liking, familiarity and relevance (1 to 5), and labelled each click with
20	# an emotion. EEG: 128-channel EGI HCGSN, 250 Hz, referenced to Cz. ECG: EGI physio box, two
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdd76b08-581e-49fc-b851-1cc8adf0ac33/tool-results/b3quaec1z.txt; head -c 24000 $f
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
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdd76b08-581e-49fc-b851-1cc8adf0ac33/tool-results/b3quaec1z.txt; tail -c +24001 $f; ls summaries | tail -5; for s in $(ls -t summaries/*.md | head -3); do echo "== $s"; cat $s; done; head -3 docs/pilot-notes/knierim-2000-02.md
```

```
st 68 ms; the paper has six pairs,
over all six coloured pairs the mean is 93.5 ms, outside, and with the labels
swapped the claw-like component would lead. Photobleaching after 30 s is 14.5%
for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s
means, both inside, but ArcLight is inside under one reading of four, at about
half the paper's value. Every claim that needs a brain region (Figure 2, the
component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the
ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4
and TH and DDC claims lack their flies or their behaviour. The author's work
ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took
11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development
runs failed on bugs in the notebook, both fixed. In the first revision a run of
all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim
stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over
the 60-minute limit, and the run kept with the record 13.2 min, as the read time
depends on the download speed from the archive; at the end the main notebook ran
in 625 s and `photobleaching.ipynb` in 794 s.

The TemplateAlignment folders hold the landmark coordinates in each fly's
background volume and that volume, but not the template's landmarks, the
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mishra-2022/author-report.md; ls transcripts/mishra-2022
```

```
The entry is written, locked, checked and run from a clean environment, and the handover package is built. One claim was tested; the other 14 are blocked because most of the EEG and ECG samples they need are missing from the dataset. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `trials-with-clicks` | Partially reproduced: 40 participants (paper 40), 264 trials (paper 235, accepted up to 258.5) |
| `stimulus-variance-zero` | Blocked, `data_missing` |
| `ecg-main-effect-right-po-alpha` | Blocked, `data_missing` |
| `fig4a`, `fig4b`, `fig4c`, `fig4d` (four interaction claims) | Blocked, `data_missing` |
| `fig4-coupling-stronger-with-familiarity` | Blocked, `data_missing` |
| `arousal-right-pf-gamma-three-way` | Blocked, `data_missing` |
| `fig5-arousal-pattern-by-familiarity` | Blocked, `data_missing` |
| `fig6-arousal-right-fc-lower-beta-by-familiarity` | Blocked, `data_missing` |
| `arousal-left-fc-alpha`, `arousal-left-po-lower-beta` | Blocked, `data_missing` |
| `arousal-left-po-no-familiarity-interaction`, `arousal-po-no-three-way` | Blocked, `data_missing` |

**Why they are blocked:** only 85 trials from 24 participants still have both a click segment and ratings (84 after flat ECG is removed). With the paper's own effect sizes, that would give a significant result 21% to 46% of the time. I set the rule to block below 50% before modelling any EEG power.

**What the remaining trials show:** I ran the paper's preprocessing and models on them for information only.
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/mishra-2022; for r in $(ls *-report.md | grep -v '^author-report'); do echo "=== $r"; cat $r; done
```

```
=== author-revise-1-report.md
The round 1 revision of `mishra-2022-01` is done. One outcome changed, so the record now has 1 claim reproduced and 14 blocked. The entry re-ran cleanly in 44 minutes, its checks pass, the handover package is built and nothing is committed.

## Outcomes
- **`trials-with-clicks` changed from partially reproduced to reproduced, resting on an assumption.**
  - The paper deleted "three ECG recordings"; I take these as three participants. Every possible choice of three then leaves 237 to 255 trials and 37 participants, all within tolerance.
  - This is a range, not a count. If three single trials were deleted instead, 261 are left, which is just outside the tolerance.
- **The other 14 claims stay blocked (`data_missing`)**, as the verifier agreed. I dropped my 50% power rule. They are blocked because 150 of 235 observations and 16 of 40 participants are missing.

## Corrected
- **Channel rejection:** it now follows EEGLAB's own calculation. Automatic rejections rose from 23 to 167, which changed every EEG number.
- **Right parieto-occipital theta:** this test went from p = 0.042 to 0.293 in the main reading, and runs from 0.040 to 0.316 across readings. The text states this openly.
- **A problem the verifier did not report:** my earlier conclusions did not match the executed copy, because the ICA result depends on the processor. I fixed the linear algebra setting, and three full runs on this machine gave the same numbers.

## Added
- **Stimulus variance:** now run under all 16 readings.
- **ICA checks:** convergence, band power before and after cleaning, rejected electrodes and random restarts. The cleaning is unstable: restarting it shifts power by a median of 9% to 96% per participant.
- **Robustness:** runs leaving out single participants, sets of three ECG deletions, or the four participants whose clock match is unproven, plus residual checks.
- **Data checks:** a table of clips by label, and click times for the participants without rati
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -rlE 'ds003751|mishra-2022' targets; grep -n -i 'ds003751' -B8 -A25 targets/*.json | cut -c1-600 | head -80; cat summaries/README.md; python tools/readme_row.py mishra-2022; cat summaries/agarwal-2018-01.md; grep -L 'catalyst' $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); grep -rlE '^# .*(again|second|repeat)' docs/pilot-notes | head -3; git status --short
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
targets/openneuro.json
targets/openneuro.json-26570-     "preprint": false,
targets/openneuro.json-26571-     "pmid": "34785702",
targets/openneuro.json-26572-     "pmcid": "PMC8595363"
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds003751': print(o.get('catalystneuro'))
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
cat > docs/pilot-notes/mishra-2022-01.md <<'E'
# mishra-2022, Mishra et al. 2022

One claim reproduced on the dataset, none partially, none not reproduced and
14 blocked, all for missing data. The one reproduced, `trials-with-clicks`,
rests on an assumption, that the "three ECG recordings" the paper deleted are
those of three participants. The first verification round agreed with 14 of the
15 outcomes and gave `trials-with-clicks` as reproduced where the record had
partially reproduced; the author took it. The second round agreed with all 15
and nothing was proposed after it, so there was no third round. It pins version
1.0.6, not the 1.0.3 the paper cites; the events and ratings files are identical
in the two. The paper, Mishra, Srinivasan and Tiwary, "Cardiac-Brain Dynamics
Depend on Context Familiarity and Their Interaction Predicts Experience of
Emotional Arousal" (Brain Sciences 12(6), 702), records 128-channel EEG and ECG
in 40 analysed participants who clicked a mouse when they felt an emotion during
film clips, and reports that ECG power at 25-40 Hz is related to EEG power, more
strongly for familiar clips, and that ECG power, right prefrontal gamma power
and familiarity together predict high arousal. The claims were written from the
version of record without the figure images, and the paper links no analysis
code. Only the trial count could be tested; every claim on EEG and ECG power,
the two claims of absence among them, needs signals or ratings that are not in
the dataset. The events files hold 264 emotional trials with a click from 40
participants, against the paper's 235 and an accepted 258.5; leaving out any
three participants gives 237 to 255 trials (median 244) of 37 participants,
inside both tolerances, as long as artefact rejection removes no more than 25
further trials. If three single trials were deleted instead, 261 are left, which
fails. For the other claims 150 of the 235 observations and 16 of the 40
participants cannot be formed, and the power for the paper's effects would be
0.21 to 0.46. The paper's models were run on the 84 observations left for
information only, with stand-ins for the cleaning steps the paper does not
specify: no effect the paper reports is significant under any of the 16
readings, and the ECG main effect reaches p < 0.05 in 21 of 253 further sets of
three participants left out, always with the opposite sign to the paper's. Some
blocked claims would meet their criterion if it were taken alone, such as
stronger coupling with familiarity, which the record calls weak evidence. Round
1 found that the author's rule of blocking below 50% power was not in the claims
file, that the automatic channel rejection was not EEGLAB's calculation, and
that the ICA cleaning, the residuals and the influence of single participants
were not checked; in reply the rule was dropped, the rejections rose from 23 to
167, which changed every number on EEG power, and the checks were added. They
show that the cleaning is unstable on these short signals: started elsewhere, it
moves the powers of six participants by 9% to 96% at the median. In the same
revision the author found that the conclusions did not match the executed copy,
as the ICA solution depends on the processor's linear algebra, and fixed the
OpenBLAS kernel. Round 2 found statements on "any reading" that held only for
the 16 readings, which were corrected. The author asked a reader no questions.
The notebook ran in about 17 minutes at first, 44 minutes after round 1 and
about 33 minutes at the end. Nothing failed in the final run of the first
version.

31 of the 40 signal files (.fdt) hold fewer samples than their headers describe,
seven of them under 3% of the recording, and overall half of the bytes are
there; the files stop part of the way through, so 114 of the 264 emotional
trials with a click have a whole click segment. The checksums are the same in
every snapshot that has the files, so the full recordings have to be uploaded
again (major). Six participants (sub-mit074, 079, 080, 104, 106 and 107) have no
ratings file in any snapshot, which leaves their 36 emotional trials with a
click without arousal and familiarity ratings (major). The stimuli directory,
the feedback sheet and the code directory the README describes, and the manual
rejection sheet the paper says is in the dataset, are in no snapshot, so the
paper's preprocessing cannot be repeated as it was done (major). Snapshots 1.0.0
to 1.0.3, among them the one the paper cites, have no EEG recording for
sub-mit081 and sub-mit108, which 1.0.4 added, that of sub-mit081 incomplete
(major). The other findings on the data are minor. The onset column of the
events files is in samples at 250 Hz, not in seconds as BIDS requires, and no
sidecar says so. The ECG and EMG of sub-mit123 are lost from about 1012 s of a
recording of 1325 s, which nothing in the dataset notes. The clips are named by
number with no key to the films or target emotions of the paper's Table A1.
`participants.tsv` has 55 rows for 40 participants with data, 14 of them people
with no folder and sub-mit081 twice, and five events files have seven or eight
emotional videos in place of nine. The dataset's 264 trials do not match the
paper's 235, and the paper does not say which were left out. In the paper, F(1,
162.41) = 3.58 and F(1, 231.07) = 3.82 correspond to p of about 0.060 and 0.052,
not the printed 0.043 and 0.045, none of the odds printed in Results 3.3 equals
the exponential of its coefficient, REML is named for logistic models, for which
lme4 does not offer it, and Methods 2.2 give a set of 15 clips where Table A1
lists 16. The questions put to the paper's authors are which 235 trials were
analysed, which three ECG recordings were deleted and how 40 subjects remain if
they were participants; how electrodes, samples, eye-blink components and
channels were rejected and whether removed channels were interpolated; and how
power and familiarity were scaled, how the electrodes of a region were combined
and which fixed effects were in the models behind three of the results.

The author's points on the protocol: it says to pin the version the paper cites
(1.0.3) but the task named 1.0.6, which was used after showing that all shared
participant files are identical; it does not say when a surviving subset is too
small to test, and a rule of 50% power was used, later dropped; one reading of
`trials-with-clicks` cannot be counted without the signals, and bounds were
given; that criterion does not define a partial result, and the protocol's
general meaning was used at first; it does not say whether a blocked claim may
show results, and they were shown with each cell linked; the schema forbids
`assumed: true` on a blocked outcome, so the assumptions went in the deviations
and findings; and the paper used lme4 in R, where the models were written in
Python and checked on synthetic data outside the notebook.
E
cat > summaries/mishra-2022-01.md <<'E'
None of the paper's main findings could be tested in this data, because most of the EEG and ECG signal files are cut short and six participants have no ratings. That covers the link between cardiac and brain activity growing stronger with familiarity, the negative relation between ECG power and right parietooccipital alpha power, and the prediction of high emotional arousal from ECG power, right prefrontal gamma power and familiarity together. Only 84 of the paper's 235 observations could be analysed, too few to decide either way. The number of trials with an emotional click does match the paper, if the three ECG recordings it deleted were those of three participants.
E
wc -w summaries/mishra-2022-01.md docs/pilot-notes/mishra-2022-01.md; grep -nE '—|rather|\*\*' summaries/mishra-2022-01.md docs/pilot-notes/mishra-2022-01.md; git status --short docs summaries
```

```
[]
 111 summaries/mishra-2022-01.md
1188 docs/pilot-notes/mishra-2022-01.md
1299 total
?? docs/pilot-notes/mishra-2022-01.md
?? summaries/mishra-2022-01.md
```

**Agent**

I wrote both files and changed nothing else. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes do not carry the conversion sentence.

`docs/pilot-notes/mishra-2022-01.md`:

# mishra-2022, Mishra et al. 2022

One claim reproduced on the dataset, none partially, none not reproduced and
14 blocked, all for missing data. The one reproduced, `trials-with-clicks`,
rests on an assumption, that the "three ECG recordings" the paper deleted are
those of three participants. The first verification round agreed with 14 of the
15 outcomes and gave `trials-with-clicks` as reproduced where the record had
partially reproduced; the author took it. The second round agreed with all 15
and nothing was proposed after it, so there was no third round. It pins version
1.0.6, not the 1.0.3 the paper cites; the events and ratings files are identical
in the two. The paper, Mishra, Srinivasan and Tiwary, "Cardiac-Brain Dynamics
Depend on Context Familiarity and Their Interaction Predicts Experience of
Emotional Arousal" (Brain Sciences 12(6), 702), records 128-channel EEG and ECG
in 40 analysed participants who clicked a mouse when they felt an emotion during
film clips, and reports that ECG power at 25-40 Hz is related to EEG power, more
strongly for familiar clips, and that ECG power, right prefrontal gamma power
and familiarity together predict high arousal. The claims were written from the
version of record without the figure images, and the paper links no analysis
code. Only the trial count could be tested; every claim on EEG and ECG power,
the two claims of absence among them, needs signals or ratings that are not in
the dataset. The events files hold 264 emotional trials with a click from 40
participants, against the paper's 235 and an accepted 258.5; leaving out any
three participants gives 237 to 255 trials (median 244) of 37 participants,
inside both tolerances, as long as artefact rejection removes no more than 25
further trials. If three single trials were deleted instead, 261 are left, which
fails. For the other claims 150 of the 235 observations and 16 of the 40
participants cannot be formed, and the power for the paper's effects would be
0.21 to 0.46. The paper's models were run on the 84 observations left for
information only, with stand-ins for the cleaning steps the paper does not
specify: no effect the paper reports is significant under any of the 16
readings, and the ECG main effect reaches p < 0.05 in 21 of 253 further sets of
three participants left out, always with the opposite sign to the paper's. Some
blocked claims would meet their criterion if it were taken alone, such as
stronger coupling with familiarity, which the record calls weak evidence. Round
1 found that the author's rule of blocking below 50% power was not in the claims
file, that the automatic channel rejection was not EEGLAB's calculation, and
that the ICA cleaning, the residuals and the influence of single participants
were not checked; in reply the rule was dropped, the rejections rose from 23 to
167, which changed every number on EEG power, and the checks were added. They
show that the cleaning is unstable on these short signals: started elsewhere, it
moves the powers of six participants by 9% to 96% at the median. In the same
revision the author found that the conclusions did not match the executed copy,
as the ICA solution depends on the processor's linear algebra, and fixed the
OpenBLAS kernel. Round 2 found statements on "any reading" that held only for
the 16 readings, which were corrected. The author asked a reader no questions.
The notebook ran in about 17 minutes at first, 44 minutes after round 1 and
about 33 minutes at the end. Nothing failed in the final run of the first
version.

31 of the 40 signal files (.fdt) hold fewer samples than their headers describe,
seven of them under 3% of the recording, and overall half of the bytes are
there; the files stop part of the way through, so 114 of the 264 emotional
trials with a click have a whole click segment. The checksums are the same in
every snapshot that has the files, so the full recordings have to be uploaded
again (major). Six participants (sub-mit074, 079, 080, 104, 106 and 107) have no
ratings file in any snapshot, which leaves their 36 emotional trials with a
click without arousal and familiarity ratings (major). The stimuli directory,
the feedback sheet and the code directory the README describes, and the manual
rejection sheet the paper says is in the dataset, are in no snapshot, so the
paper's preprocessing cannot be repeated as it was done (major). Snapshots 1.0.0
to 1.0.3, among them the one the paper cites, have no EEG recording for
sub-mit081 and sub-mit108, which 1.0.4 added, that of sub-mit081 incomplete
(major). The other findings on the data are minor. The onset column of the
events files is in samples at 250 Hz, not in seconds as BIDS requires, and no
sidecar says so. The ECG and EMG of sub-mit123 are lost from about 1012 s of a
recording of 1325 s, which nothing in the dataset notes. The clips are named by
number with no key to the films or target emotions of the paper's Table A1.
`participants.tsv` has 55 rows for 40 participants with data, 14 of them people
with no folder and sub-mit081 twice, and five events files have seven or eight
emotional videos in place of nine. The dataset's 264 trials do not match the
paper's 235, and the paper does not say which were left out. In the paper, F(1,
162.41) = 3.58 and F(1, 231.07) = 3.82 correspond to p of about 0.060 and 0.052,
not the printed 0.043 and 0.045, none of the odds printed in Results 3.3 equals
the exponential of its coefficient, REML is named for logistic models, for which
lme4 does not offer it, and Methods 2.2 give a set of 15 clips where Table A1
lists 16. The questions put to the paper's authors are which 235 trials were
analysed, which three ECG recordings were deleted and how 40 subjects remain if
they were participants; how electrodes, samples, eye-blink components and
channels were rejected and whether removed channels were interpolated; and how
power and familiarity were scaled, how the electrodes of a region were combined
and which fixed effects were in the models behind three of the results.

The author's points on the protocol: it says to pin the version the paper cites
(1.0.3) but the task named 1.0.6, which was used after showing that all shared
participant files are identical; it does not say when a surviving subset is too
small to test, and a rule of 50% power was used, later dropped; one reading of
`trials-with-clicks` cannot be counted without the signals, and bounds were
given; that criterion does not define a partial result, and the protocol's
general meaning was used at first; it does not say whether a blocked claim may
show results, and they were shown with each cell linked; the schema forbids
`assumed: true` on a blocked outcome, so the assumptions went in the deviations
and findings; and the paper used lme4 in R, where the models were written in
Python and checked on synthetic data outside the notebook.

`summaries/mishra-2022-01.md`:

None of the paper's main findings could be tested in this data, because most of the EEG and ECG signal files are cut short and six participants have no ratings. That covers the link between cardiac and brain activity growing stronger with familiarity, the negative relation between ECG power and right parietooccipital alpha power, and the prediction of high emotional arousal from ECG power, right prefrontal gamma power and familiarity together. Only 84 of the paper's 235 observations could be analysed, too few to decide either way. The number of trials with an emotional click does match the paper, if the three ECG recordings it deleted were those of three participants.

## End of run

10 turns, 1 minutes, $0.80 at API prices, result: success.
