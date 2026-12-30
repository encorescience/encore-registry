# moerel-2022 · recorder · run 52581154998

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py moerel-2022; ls transcripts/moerel-2022 summaries | head -40; wc attempts/moerel-2022-01.yaml claims/moerel-2022.yaml transcripts/moerel-2022/*.md; grep -n -B5 -A25 ds004043 targets/dandisets.json
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d01b8c8-cac6-4848-ad7d-b84b08dea2d5/tool-results/bzyjpinar.txt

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

**Agent calls Bash**

```bash
cat attempts/moerel-2022-01.yaml
```

**Agent calls Bash**

```bash
cat claims/moerel-2022.yaml
```

**Agent calls Bash**

```bash
cat transcripts/moerel-2022/*report.md
```

```
# Claims for Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson & Rich (2022), Scientific Reports,
# tested on OpenNeuro ds004043.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9050682, JATS flattened to text), main
# text, Methods and all figure legends. The text cites no supplement. No PDF or figure image was supplied,
# so no claim rests on reading a curve from a figure.
#
# Code read: the paper's OSF project 10.17605/OSF.IO/5B8K6, folder code/, files dated 2022-02-24. OSF has
# no commits, so the files are pinned by the start of their SHA-256: step1_preprocessing.m (8c8cfbdf),
# step2_run_decoding.m (8a02849c), step3_summarise_results.m (318feaac), step4_stats.m (a470152f). There is
# no code for the behaviour, for the onset times or for the figures. The project's folder results/
# (per-participant decoding outputs) was listed and not opened. Two functions the code calls were read for
# their defaults: cosmo_classify_lda.m (github.com/CoSMoMVPA/CoSMoMVPA, master, last changed in 8c328fba,
# 2025) and codes/local_functions/bayesfactor_R_wrapper.m (github.com/LinaTeichmann1/BFF_repo at 863eb8d7; the
# paper does not say which copy it used). The dataset's data and files were not looked at.
#
# Data the paper used: EEG of 20 healthy adults (12 female, 8 male; 19 right-handed; mean age 23.80 years,
# range 18 to 59), 64 electrodes, BrainVision ActiChamp, 1000 Hz, online reference Cz. Stimuli
[... 333 more lines not kept]
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d01b8c8-cac6-4848-ad7d-b84b08dea2d5/tool-results/b7vrhml0l.txt

Preview (first 2KB):
schema_version: 3
id: moerel-2022-01
datasets:
- archive: openneuro
  id: ds004043
  version: 1.1.0
  doi: 10.18112/openneuro.ds004043.v1.1.0
  relation: primary
paper: doi:10.1038/s41598-022-10687-x
date: 2026-12-29
entry: moerel-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

```
The attempt on moerel-2022 is finished: 15 of the 16 claims are reproduced, one is not, and none is blocked. The entry passes its checks, runs from a clean environment, and has its handover package. Nothing is committed.

## 1. Outcomes

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| behaviour-hit-rate | 60.96 / 58.06% | 60.33 / 57.01% | reproduced |
| behaviour-foil-false-alarms | 11.12 / 9.89% | 9.22 / 8.33% | **not reproduced** |
| behaviour-nontarget-false-alarms | 0.34 / 0.34% | 0.338 / 0.338% | reproduced |
| behaviour-discriminate-colours | hits above foils | 20 of 20 participants | reproduced |
| fig2a-cued-onset | 84 ms | 84 ms | reproduced |
| fig2a-uncued-onset | 80 ms | 80 ms | reproduced |
| fig2b-attention-onset | 232 ms | 232 ms | reproduced |
| fig2-initially-equal | no difference | no two consecutive points | reproduced |
| fig2a-cued-maintained-uncued-decreases | in words | both readings hold, (b) narrowly | reproduced |
| fig3a-constant-varied-onsets | 88 / 84 ms | 88 / 84 ms | reproduced |
| fig3b-no-expectation-effect | most points without an effect | 110 of 124 points | reproduced |
| fig3b-few-points-constant-stronger | a few | 14 of 124 points | reproduced |
| fig4a-attention-onset-constant | 248 ms | 248 ms | reproduced |
| fig4b-attention-onset-varied | 232 ms | 240 ms | reproduced |
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py moerel-2022; ls transcripts/moerel-2022; ls -t summaries | head -40; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
| [OPENNEURO:ds004043](https://openneuro.org/datasets/ds004043/versions/1.1.0) | [Moerel et al. 2022](https://doi.org/10.1038/s41598-022-10687-x) | 15 | 0 | 1 | 0 | [`moerel-2022`](entries/moerel-2022) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zheng-2026-01.md
zhuang-2025-01.md
zhong-2026-01.md
zhu-2022-01.md
zynudheen-2026-01.md
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B12 -A25 ds004043 targets/dandisets.json | cut -c1-1500; sed -n 150,420p attempts/moerel-2022-01.yaml
```

**Agent calls Bash**

```bash
sed -n 25,150p attempts/moerel-2022-01.yaml
```

```
8a02849c, step3_summarise_results.m 318feaac, step4_stats.m a470152f). The notebook prints the lines it rests on.
  source: https://doi.org/10.17605/OSF.IO/5B8K6
- what: The authors' decoding accuracies of the 20 participants (results/sub-XX_task-tempex_decoding.mat, files of
    2022-02-24, pinned by SHA-256 in tempex.py). Used only to check the decoder. No outcome uses them.
  source: https://doi.org/10.17605/OSF.IO/5B8K6
outcomes:
- claim: behaviour-hit-rate
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:behaviour-hit-rate
  measured: [60.33, 57.01]
  notes: Mean over 20 participants, SD 11.74 and 11.57, range 34.69 to 85.42% and 34.69 to 76.92% (paper SD 11.60 and
    11.49, range 36.73 to 85.42% and 36.73 to 78.85%). With the onset of the stimulus on which the press was logged as
    the time of the press, 59.91% and 56.90%. Readings (a) and (b) are the same, as two targets or foils are never less
    than 5.28 s apart. 579 of 959 and 548 of 961 targets had a response; the paper's means would need about 6 and 10
    more. The tables in sourcedata/ give the same rates.
  deviations:
  - The paper's code does not cover behaviour. The 2000 ms window is applied with the experiment's own scoring (the
    columns `correct` and `rt`, whose largest value is 1.992 s), and with stimulus onsets as a variant, because the
    dataset does not give the time of a key press.
[... 106 more lines not kept]
```

```
which the paper's code calls (step1_preprocessing.m, "Downsample").
  - Epochs start from the 250 Hz sample at or before the marker, as EEGLAB's pop_epoch does (step1_preprocessing.m). The
    Methods do not say. The epochs cut this way equal the authors' stored ones (first three time points, all
    20 participants).
- claim: fig2a-cued-maintained-uncued-decreases
  outcome: reproduced
  notebook: reproduce_moerel_2022.ipynb
  output: claim:fig2a-cued-maintained-uncued-decreases
  notes: Both readings hold. (a) 99 cued against 53 uncued points after 200 ms with BF > 10, of 149. (b) Mean accuracy
    after 200 ms less that at 200 ms is -1.43 points for uncued and -1.13 for cued. Reading (b) holds narrowly, as the
    uncued change is the lower one in 11 of 20 participants and the 95% interval of the difference includes zero (-0.87
    to 0.27). With baselines of 196 to 204, 192 to 208 and 180 to 220 ms in place of the single sample at 200 ms, the
    uncued change is still the lower one, by 0.22, 0.14 and 0.14 points. The result supports stronger and longer coding
    of the cued orientation, not coding that stays level. Cued accuracy is 52.25% at 200 ms, 52.90% from 204 to 300 ms,
    51.75% from 304 to 400 ms and 50.43% from 504 ms.
  deviations:
  - The preprocessing, classifier and Bayes factors are written in Python from the definitions of the EEGLAB, CoSMoMVPA
    and BayesFactor functions the paper used. The preprocessed data correlate with the authors' files at 0.99998 or more
    in every channel and participant, and the classifier gives the accuracies the authors stored on OSF from those files.
  - The Methods do not state the anti-aliasing filter of the downsampling. It is the default of EEGLAB's pop_resample,
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | sed -n '1,3p' | xargs cat
```

```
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
75.1 in the paper), and also by the FIT and p-value metrics and with peaks in
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | sed -n '4,5p' | xargs cat; for f in $(ls summaries/*.md | head -3); do cat $f; echo; done
```

```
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
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
that one claim and agreed. CRCNS has one published state of fly-1, recorded as
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rln "ds004043" --include=* . --exclude-dir=.git | head -20; python - <<'E'
import json,glob
for f in glob.glob('targets/*.json'):
    d=json.load(open(f))
    L=d if isinstance(d,list) else sum([v for v in d.values() if isinstance(v,list)],[])
    print(f,len(L),type(d),L[0] if L else list(d.items())[:1])
    for e in L:
        if 'ds004043' in json.dumps(e): print('HIT',f,json.dumps(e)[:3000])
E
grep -n "s00\|openneuro" docs/pilot-notes/*.md -i | head -12
```

**Agent calls Bash**

```bash
sed -n 420,640p attempts/moerel-2022-01.yaml; ls questions | grep moerel; cat docs/agents/recorder.md | head -60; head -40 entries/moerel-2022/README.md
```

```
<persisted-output>
Output too large (185KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d01b8c8-cac6-4848-ad7d-b84b08dea2d5/tool-results/bud14ztg4.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

```
reason: 232 ms under S1 and S2; the paper gives 232.
    response: No change beyond the checks added for all EEG claims.
  - claim: fig2-initially-equal
    agrees: true
    outcome: reproduced
    reason: Decoding onsets are 84 and 80 ms. From 80 to 208 ms only one isolated point (132 ms) has BF > 10, and 22 of
      33 points have BF < 1/10.
    response: No change.
  - claim: fig2a-cued-maintained-uncued-decreases
    agrees: true
    outcome: reproduced
    reason: 'Both readings hold: (a) 99 against 53 points; (b) −1.13 cued against −1.43 uncued. The support is weak.
      (Problem 3) The claim passes on a weak criterion. Cued accuracy also falls after 200 ms. The uncued decline is
      larger in only 11 of 20 participants, and reading (b) depends on a single 200 ms baseline sample. What is
      supported is stronger and longer cued coding, not level coding. The conclusion should say so.'
    response: Outcome unchanged. The conclusion now says so. Added reading (b) with three wider baselines, where it still
      holds, and the 95% interval of the difference between the two changes, which includes zero.
  - claim: fig3a-constant-varied-onsets
    agrees: true
    outcome: reproduced
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/moerel-2022-01.md <<'E'
# moerel-2022, Moerel et al. 2022

Fifteen claims reproduced on the dataset, none partially and one not
reproduced; none is blocked. No outcome rests on an assumption. Both
verification rounds agreed with all 16 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.0. The paper,
Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson and Rich (Scientific
Reports, 2022, doi:10.1038/s41598-022-10687-x), records 64-channel EEG from 20
adults who watched rapid sequences of overlaid blue and orange line gratings
and pressed a button to a target orientation in the cued colour, with a
constant or a varied interval between stimuli (ISI). It reports that the cued
and uncued orientations are at first coded to a similar extent, that attention
strengthens coding of the cued one from 232 ms, and that temporal expectation
has no reliable effect on orientation coding and does not change the effect of
attention. The claims were written from the version of record and the paper's
code on OSF, without the figure images, so the plotted curves could not be
checked, and no claim depends on them. Every claim could be tested. The
analysis starts from the raw EEG, with the preprocessing, classifier and Bayes
factors written in Python; the preprocessed data correlate with the authors'
files at 0.99998 or more in every channel and participant, and on those files
the classifier gives the accuracies the authors stored on OSF in all 27,000
values. Decoding starts at 84 ms for the cued and 80 ms for the uncued
orientation, and at 88 and 84 ms for constant and varied ISI, all as in the
paper. The effect of attention starts at 232 ms over all sequences and at 248
ms at constant ISI, also as in the paper, and at 240 ms at varied ISI against
232 ms, where the authors' preprocessed files give 232 ms; the gap between the
two ISI conditions moves from -4 to 44 ms when one participant is left out and
is not evidence of a difference. Some reproduced outcomes have weak support.
Cued accuracy also falls after 200 ms, and the uncued drop is the larger one in
only 11 of 20 participants, so the result supports stronger and longer cued
coding, not coding that stays level. The absence of an effect of expectation
holds by the paper's rule for most points (110 of 124 after 300 ms), but 70 of
these are inconclusive and constant ISI keeps a mean advantage of 0.34 points
(95% interval 0.16 to 0.52). The few points with a larger effect of attention
at varied ISI are two, the least the criterion accepts. Hit rates (60.33% and
57.01%) and false alarms on non-targets (0.338% in both conditions) reproduce,
and hits exceed foil responses in 20 of 20 participants. The claim that fails
is `behaviour-foil-false-alarms`, with 9.22% and 8.33% against 11.12% and
9.89%; 88 of 955 and 80 of 965 foils had a response, and the paper's means
would need about 18 and 15 more. The paper's code does not cover behaviour, and
the cause is open. Round 1 found that the tables in `sourcedata/` had not been
opened, that the "maintained" and "no expectation effect" claims pass on
lenient criteria and that the decoder had not been compared with the authors'
results; in reply the tables were compared and give the same rates, the
decoder check was added and the conclusions were reworded. Round 2 found
statements about the foil rates that were too strong, among them that the files
hold no press the paper could have credited, where participant 15 has one
logged 2.1 s after the foil and scored as neither, and these were corrected.
The author asked a reader no questions. The notebook streams about 21 GB and
took 7.5 minutes at first and 505 s at the end. The final run of the author's
session had no failures; earlier slips were small script errors, fixed before
it.

The `onset` column of every events.tsv is in samples of the 250 Hz preprocessed
data, counted from 1, and `duration` is in milliseconds, where BIDS defines
both in seconds and no sidecar states the units (major). Read as milliseconds
the onsets are too small by a factor of 4 and still fall inside the recording,
so their range does not show the error; the onset in seconds is (onset - 1) /
250, which the marker files confirm. The second verifier called this rating
defensible but close to minor. The `rt` column is not the time of the key press
and nothing says so (major): its values follow the stimulus onsets, 9 are
negative, and the 450 presses not scored as a response to a target or foil have
0, so reaction times cannot be taken from it to better than about one stimulus
(300 ms). The other findings on the data are minor. There is no events.json,
participants.tsv, channels.tsv or electrodes.tsv; the codes of the event
columns are not described, which value of `target_col` is blue cannot be read
from the files, and the participants' age, sex and handedness are not given.
Channels PO8 and AF8 of participant 20 have very noisy stretches, with a
standard deviation of 1473 to 2646 uV in PO8 in three consecutive tenths of the
recording against 25 to 60 uV in the rest, and the dataset has no channel status
or note on them. The foil rates from the event tables are lower than the
paper's, as above, and none of the seven windows tried, from 1.5 to 5 s, gives
both the paper's means, within 10%, and its ranges. Participant 14 shows no
orientation decoding, though the marker times match the event table; nobody was
excluded, as the paper excludes nobody. In the paper, the RGB values printed
for blue and orange appear to be swapped, which affects no claim. One question
is put to the paper's authors: how button presses were assigned to targets and
foils, and whether the rates were computed from the tables in the dataset and
with which rule.

The author's points on the protocol: it does not say whether to start from the
raw data or from the authors' preprocessed files when the dataset holds both,
and the raw data were used for the outcomes and the preprocessed files as a
check and variant; reading only the parts needed does not fit a 0.1 Hz filter,
which needs the full recording, so each one was streamed into memory; the
criterion's 2000 ms window assumes exact press times, which the dataset lacks,
and the experiment's own scoring was used with stimulus onsets as a variant; it
says to name participants who fail the decoding check but not whether to keep
them, and they were kept; it is unclear whether code read only for method
details belongs under `inputs`, and it was listed there; and a small count
difference from the paper fits both a finding on the data and one on the paper,
and was recorded as a minor data finding plus a `methods_unavailable` question.
E
cat > summaries/moerel-2022-01.md <<'E'
The paper's main findings held up in this data. Attended and unattended orientations were at first coded to a similar extent, and attention strengthened coding of the attended one from 232 ms after stimulus onset, exactly as reported. The timing of attention's effect was similar for predictable and unpredictable stimulus timing, and predictability had no reliable effect on orientation coding by the paper's own rule, though many time points were inconclusive and a small average advantage for predictable timing remained. Attended coding lasted longer than unattended coding but also declined. Among the behavioural results, only the rate of responses to the target orientation in the wrong colour did not reproduce, coming out lower than reported; the paper does not fully describe how presses were scored.
E
wc -w docs/pilot-notes/moerel-2022-01.md summaries/moerel-2022-01.md; grep -nE "—|rather|\*\*" docs/pilot-notes/moerel-2022-01.md summaries/moerel-2022-01.md; git status --short | head
```

```
1176 docs/pilot-notes/moerel-2022-01.md
 125 summaries/moerel-2022-01.md
1301 total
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
```

**Agent calls Bash**

```bash
cat > summaries/moerel-2022-01.md <<'E'
The paper's main findings held up in this data. Attended and unattended orientations were at first coded to a similar extent, and attention strengthened coding of the attended one from 232 ms after stimulus onset, as reported. This effect did not reliably depend on whether stimulus timing was predictable. Predictability also had no reliable effect on orientation coding by the paper's own rule, though many time points were inconclusive and a small average advantage for predictable timing remained. Among the behavioural results, only the false alarm rate for the target orientation in the unattended colour did not reproduce, coming out lower than reported, and the paper's code does not cover how presses were scored.
E
wc -w summaries/moerel-2022-01.md; cat docs/pilot-notes/moerel-2022-01.md; git status --short docs summaries attempts claims entries
```

```
114 summaries/moerel-2022-01.md
# moerel-2022, Moerel et al. 2022

Fifteen claims reproduced on the dataset, none partially and one not
reproduced; none is blocked. No outcome rests on an assumption. Both
verification rounds agreed with all 16 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.0. The paper,
Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson and Rich (Scientific
Reports, 2022, doi:10.1038/s41598-022-10687-x), records 64-channel EEG from 20
adults who watched rapid sequences of overlaid blue and orange line gratings
and pressed a button to a target orientation in the cued colour, with a
constant or a varied interval between stimuli (ISI). It reports that the cued
and uncued orientations are at first coded to a similar extent, that attention
strengthens coding of the cued one from 232 ms, and that temporal expectation
has no reliable effect on orientation coding and does not change the effect of
attention. The claims were written from the version of record and the paper's
code on OSF, without the figure images, so the plotted curves could not be
checked, and no claim depends on them. Every claim could be tested. The
analysis starts from the raw EEG, with the preprocessing, classifier and Bayes
factors written in Python; the preprocessed data correlate with the authors'
[... 75 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for ds004043, so the notes say nothing about a CatalystNeuro conversion. Both files are written and nothing is committed.

# moerel-2022, Moerel et al. 2022

Fifteen claims reproduced on the dataset, none partially and one not reproduced; none is blocked. No outcome rests on an assumption. Both verification rounds agreed with all 16 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.1.0. The paper, Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson and Rich (Scientific Reports, 2022, doi:10.1038/s41598-022-10687-x), records 64-channel EEG from 20 adults who watched rapid sequences of overlaid blue and orange line gratings and pressed a button to a target orientation in the cued colour, with a constant or a varied interval between stimuli (ISI). It reports that the cued and uncued orientations are at first coded to a similar extent, that attention strengthens coding of the cued one from 232 ms, and that temporal expectation has no reliable effect on orientation coding and does not change the effect of attention. The claims were written from the version of record and the paper's code on OSF, without the figure images, so the plotted curves could not be checked, and no claim depends on them. Every claim could be tested. The analysis starts from the raw EEG, with the preprocessing, classifier and Bayes factors written in Python; the preprocessed data correlate with the authors' files at 0.99998 or more in every channel and participant, and on those files the classifier gives the accuracies the authors stored on OSF in all 27,000 values. Decoding starts at 84 ms for the cued and 80 ms for the uncued orientation, and at 88 and 84 ms for constant and varied ISI, all as in the paper. The effect of attention starts at 232 ms over all sequences and at 248 ms at constant ISI, also as in the paper, and at 240 ms at varied ISI against 232 ms, where the authors' preprocessed files give 232 ms; the gap between the two ISI conditions moves from -4 to 44 ms when one participant is left out and is not evidence of a difference. Some reproduced outcomes have weak support. Cued accuracy also falls after 200 ms, and the uncued drop is the larger one in only 11 of 20 participants, so the result supports stronger and longer cued coding, not coding that stays level. The absence of an effect of expectation holds by the paper's rule for most points (110 of 124 after 300 ms), but 70 of these are inconclusive and constant ISI keeps a mean advantage of 0.34 points (95% interval 0.16 to 0.52). The few points with a larger effect of attention at varied ISI are two, the least the criterion accepts. Hit rates (60.33% and 57.01%) and false alarms on non-targets (0.338% in both conditions) reproduce, and hits exceed foil responses in 20 of 20 participants. The claim that fails is `behaviour-foil-false-alarms`, with 9.22% and 8.33% against 11.12% and 9.89%; 88 of 955 and 80 of 965 foils had a response, and the paper's means would need about 18 and 15 more. The paper's code does not cover behaviour, and the cause is open. Round 1 found that the tables in `sourcedata/` had not been opened, that the "maintained" and "no expectation effect" claims pass on lenient criteria and that the decoder had not been compared with the authors' results; in reply the tables were compared and give the same rates, the decoder check was added and the conclusions were reworded. Round 2 found statements about the foil rates that were too strong, among them that the files hold no press the paper could have credited, where participant 15 has one logged 2.1 s after the foil and scored as neither, and these were corrected. The author asked a reader no questions. The notebook streams about 21 GB and took 7.5 minutes at first and 505 s at the end. The final run of the author's session had no failures; earlier slips were small script errors, fixed before it.

The `onset` column of every events.tsv is in samples of the 250 Hz preprocessed data, counted from 1, and `duration` is in milliseconds, where BIDS defines both in seconds and no sidecar states the units (major). Read as milliseconds the onsets are too small by a factor of 4 and still fall inside the recording, so their range does not show the error; the onset in seconds is (onset - 1) / 250, which the marker files confirm. The second verifier called this rating defensible but close to minor. The `rt` column is not the time of the key press and nothing says so (major): its values follow the stimulus onsets, 9 are negative, and the 450 presses not scored as a response to a target or foil have 0, so reaction times cannot be taken from it to better than about one stimulus (300 ms). The other findings on the data are minor. There is no events.json, participants.tsv, channels.tsv or electrodes.tsv; the codes of the event columns are not described, which value of `target_col` is blue cannot be read from the files, and the participants' age, sex and handedness are not given. Channels PO8 and AF8 of participant 20 have very noisy stretches, with a standard deviation of 1473 to 2646 uV in PO8 in three consecutive tenths of the recording against 25 to 60 uV in the rest, and the dataset has no channel status or note on them. The foil rates from the event tables are lower than the paper's, as above, and none of the seven windows tried, from 1.5 to 5 s, gives both the paper's means, within 10%, and its ranges. Participant 14 shows no orientation decoding, though the marker times match the event table; nobody was excluded, as the paper excludes nobody. In the paper, the RGB values printed for blue and orange appear to be swapped, which affects no claim. One question is put to the paper's authors: how button presses were assigned to targets and foils, and whether the rates were computed from the tables in the dataset and with which rule.

The author's points on the protocol: it does not say whether to start from the raw data or from the authors' preprocessed files when the dataset holds both, and the raw data were used for the outcomes and the preprocessed files as a check and variant; reading only the parts needed does not fit a 0.1 Hz filter, which needs the full recording, so each one was streamed into memory; the criterion's 2000 ms window assumes exact press times, which the dataset lacks, and the experiment's own scoring was used with stimulus onsets as a variant; it says to name participants who fail the decoding check but not whether to keep them, and they were kept; it is unclear whether code read only for method details belongs under `inputs`, and it was listed there; and a small count difference from the paper fits both a finding on the data and one on the paper, and was recorded as a minor data finding plus a `methods_unavailable` question.

---

The paper's main findings held up in this data. Attended and unattended orientations were at first coded to a similar extent, and attention strengthened coding of the attended one from 232 ms after stimulus onset, as reported. This effect did not reliably depend on whether stimulus timing was predictable. Predictability also had no reliable effect on orientation coding by the paper's own rule, though many time points were inconclusive and a small average advantage for predictable timing remained. Among the behavioural results, only the false alarm rate for the target orientation in the unattended colour did not reproduce, coming out lower than reported, and the paper's code does not cover how presses were scored.

## End of run

14 turns, 1 minutes, $0.79 at API prices, result: success.
