# nwakamma-2024 · recorder · run 53003613447

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py nwakamma-2024; ls -la transcripts/nwakamma-2024 summaries | head -40; head -5 docs/pilot-notes/knierim-2000-02.md | cut -c1-600
```

**Agent calls Bash**

```bash
cat attempts/nwakamma-2024-01.yaml; grep -n -B3 -A25 'ds003522' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/nwakamma-2024.yaml
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/b08a54z4q.txt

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

**Agent calls Bash**

```bash
cd transcripts/nwakamma-2024 && for f in *-report.md; do echo "== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (72.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/bqc9u5h5q.txt

Preview (first 2KB):
schema_version: 3
id: nwakamma-2024-01
datasets:
- archive: openneuro
  id: ds003522
  version: 1.1.0
  doi: 10.18112/openneuro.ds003522.v1.1.0
  relation: primary
paper: doi:10.1089/neur.2024.0004
date: 2026-12-31
entry: nwakamma-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 40 more lines not kept]
```

```
<persisted-output>
Output too large (53.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/bamuchr5j.txt

Preview (first 2KB):
# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/by8hzfuv6.txt

Preview (first 2KB):
== author-report.md
The attempt on nwakamma-2024 is finished: all 25 claims were tested and none is blocked. 17 are reproduced, 3 partially and 5 not. The main finding holds with nearly the paper's values: the frontoparietal (FP) alpha centre frequency is slower after mTBI.

The entry passes its checks with 0 errors, and the handover is in `executed/nwakamma-2024/handover/`. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result (paper in brackets) |
|---|---|---|
| table1-cohort-matched | reproduced | 58 and 32 people (56 and 32); age p = 0.997, sex p = 0.375 |
| table1-education-differs | reproduced | 13.48 and 14.78 years, p = 0.023 |
| supptable1-preprocessing-quality | reproduced | p = 0.338, 0.169, 0.169 |
| suppfig1-model-fit | reproduced, A | mean R² 0.990 to 0.992, lowest 0.958 |
| aperiodic-whole-brain-no-difference | reproduced | p = 0.334, 0.304 |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/b08a54z4q.txt"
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
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6658a423-f7b4-47e5-a021-c53fd9db4e73/tool-results/by8hzfuv6.txt"
}
```

```
1	== author-report.md
2	The attempt on nwakamma-2024 is finished: all 25 claims were tested and none is blocked. 17 are reproduced, 3 partially and 5 not. The main finding holds with nearly the paper's values: the frontoparietal (FP) alpha centre frequency is slower after mTBI.
3	
4	The entry passes its checks with 0 errors, and the handover is in `executed/nwakamma-2024/handover/`. Nothing is committed, and I did not verify my own work.
5	
6	## 1. Outcomes
7	
8	"A" marks an outcome that rests on a stated assumption.
9	
10	| Claim | Outcome | Key result (paper in brackets) |
11	|---|---|---|
12	| table1-cohort-matched | reproduced | 58 and 32 people (56 and 32); age p = 0.997, sex p = 0.375 |
13	| table1-education-differs | reproduced | 13.48 and 14.78 years, p = 0.023 |
14	| supptable1-preprocessing-quality | reproduced | p = 0.338, 0.169, 0.169 |
15	| suppfig1-model-fit | reproduced, A | mean R² 0.990 to 0.992, lowest 0.958 |
16	| aperiodic-whole-brain-no-difference | reproduced | p = 0.334, 0.304 |
17	| aperiodic-fp-no-difference | reproduced | p = 0.477, 0.591 |
18	| peak-counts | not reproduced, A | 2.86, 2.65, 3.23, 3.04 (3.94, 3.03, 4.26, 4.37) |
19	| group-peaks-alpha-beta1 | reproduced | about 10 and 20 Hz in both groups |
20	| table2-whole-brain-periodic-no-difference | not reproduced, A | beta bandwidth differs, p = 0.022; the other five do not |
[... 399 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nwakamma-2024-01.yaml"
}
```

```
1	schema_version: 3
2	id: nwakamma-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds003522
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds003522.v1.1.0
8	  relation: primary
9	paper: doi:10.1089/neur.2024.0004
10	date: 2026-12-31
11	entry: nwakamma-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1146 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/nwakamma-2024.yaml"
}
```

```
1	# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
2	# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
3	# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
8	# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
9	# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
10	# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
11	# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
12	# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
13	# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
14	# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
15	# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
16	# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
17	# supplement supplied has no such table.
18	#
19	# Code read. The paper links no analysis code ("custom-written scripts within MATLAB 2020b" and a
20	# JupyterLab notebook are not shared). The two public packages it names were read for defaults.
[... 969 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.upper().endswith('DS003522') for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'ds003522' in k.lower(): print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"; python tools/readme_row.py nwakamma-2024; ls summaries | tail -5; git status --short
```

```
| [OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0) | [Nwakamma et al. 2024](https://doi.org/10.1089/neur.2024.0004) | 17 | 3 | 5 | 0 | [`nwakamma-2024`](entries/nwakamma-2024) |
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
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
?? scripts
```

**Agent calls Bash**

```bash
grep -n -i -A25 'ds003522' targets/dandisets.json | cut -c1-600 | head -60; grep -c '"catalystneuro": "[^"]' targets/dandisets.json; cat summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/README.md; ls targets
```

```
0
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A25 'ds003522' targets/openneuro.json | cut -c1-600 | head -60; grep -c -i catalystneuro targets/openneuro.json targets/dandisets.json; grep -m3 -n catalystneuro targets/dandisets.json
```

```
45153:   "id": "ds003522",
45154-   "name": "EEG: Three-Stim Auditory Oddball and Rest in Acute and Chronic TBI",
45155:   "url": "https://openneuro.org/datasets/ds003522/versions/1.1.0",
45156:   "doi": "10.18112/openneuro.ds003522.v1.1.0",
45157-   "published_version": "1.1.0",
45158-   "git_commit": "fdec2faaa03172eaf40439d7f87437080c266770",
45159-   "versions": 2,
45160-   "latest": true,
45161-   "published": "2021-02-19",
45162-   "license": "CC0",
45163-   "bids_version": "1.1.1",
45164-   "modalities": [
45165-    "eeg"
45166-   ],
45167-   "subjects": 96,
45168-   "sessions": [
45169-    "01",
45170-    "02",
45171-    "03"
45172-   ],
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45181,45230p' targets/openneuro.json | cut -c1-200
cat > docs/pilot-notes/nwakamma-2024-01.md <<'E'
# nwakamma-2024, Nwakamma et al. 2024

Seventeen claims reproduced on the dataset, three partially and five not
reproduced; none is blocked. Nine outcomes rest on an assumption, most often
that both eyes closed rest periods are used, joined, that Welch's method runs
over the joined segments, or that power is taken at whole frequencies. Both
verification rounds agreed with all 25 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.0. The paper,
Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman and Morris, "Slowing of
Parameterized Resting-State Electroencephalography After Mild Traumatic Brain
Injury" (Neurotrauma Reports 5(1):448-461), fits resting EEG spectra with FOOOF
in 56 people with mild traumatic brain injury (mTBI) and 32 controls, and
reports a slower frontoparietal (FP) alpha peak after mTBI, no aperiodic
difference, lower executive composite and fluency scores, and an alpha
frequency that goes with the change of the composite score over 4 months. The
claims were written from the version of record and the supplement, with Figures
1 to 4 read from their legends only; the paper links no analysis code. Every
claim could be tested, but the EEG claims on 44 mTBI and 26 control
participants, as the other recordings are not in the snapshot. The main finding
reproduces, with FP alpha at 9.837 against 10.476 Hz and p = 0.023 (9.760,
10.476 and 0.02 in the paper), and in eight of nine other readings; with the
second rest period alone p = 0.223. It also depends on the wavelet step, where
MATLAB's closed function was replaced by a published method: with a higher
threshold p = 0.097, through the noisy recording sub-024, and 0.045 without it.
The composite (p = 0.040) and fluency (p = 0.037) scores are lower in mTBI, and
relative theta power is higher (p = 0.023 in both regions). The alpha by time
interaction is partial, 0.023 per session with p = 0.436 against 0.049 and
0.039; one participant, sub-009, is influential, and without them it is 0.087
with p = 0.050. The simple slopes are partial because the one at -1 SD is also
significant (p = 0.034), which rests on sub-009 too, and the FP beta1 decrease
has the right direction with p = 0.480. Of the five failures, `peak-counts` has
one of four means within tolerance, and the whole-brain periodic claim fails on
beta bandwidth alone (p = 0.022, one of six uncorrected tests), which the record
calls weak evidence. The frontal and parietal comparison comes out reversed
(frontal p = 0.161, parietal p = 0.044), but one control, sub-041, decides it,
and without them it would be reproduced. The canonical alpha peak is slower
without reaching significance (p = 0.081 and 0.143), so the claim that its
whole-brain difference disappears after parameterization fails as well; without
sub-024 the first would be partially reproduced and the second reproduced.
Round 1 found that the Welch reading was adopted without a reason, that the
frontal and parietal result was unstable, that the longitudinal outcomes hang on
sub-009 and that the paper's stated inclusion criteria had not been tried; in
reply the assumption was stated, tables of outcomes under every reading and
without key participants were added, and the wavelet step was varied, with no
outcome changed. Round 2 found two sentences on intervals that the outputs did
not support, a p-value that round 1 had wrongly led the author to change from
0.160 to 0.180, and a statement that two participants decide the frontal and
parietal outcome where only sub-041 does; all were corrected. The port was not
compared with HAPPE's or MATLAB's output, as neither was available. The author
asked a reader no questions. The author's final run took 17 minutes, after one
of 33 minutes in which the thread limit was set too late, and the re-runs took
22 minutes and 699 s. During development a filter let the recordings' constant
offset through and inflated the bad channel counts, which was fixed before any
group result was computed.

sub-027 and sub-028 are one recording filed as two participants (critical):
their session 1 EEG files have the same checksum, both rows have Original_ID
3013, and their URSI differ by two swapped digits, so an analysis by
participant_id counts this control twice. In `code/BigAgg_4BIDS.xlsx`,
participants 3020 (mTBI, sub-032) and 3023 (control, sub-031) have the same
eight EXAMINER values at session 1, to six decimals, while their other tests of
that visit differ (critical); the scores of one appear to have been entered for
the other, and the files do not show whose they are. Without both, the
composite and fluency differences remain (p = 0.029 and 0.031). Session 1 EEG is
missing for 14 mTBI and 6 control participants who have scores in the sheet
(major). The other findings on the data are minor. The second rest period lies
between the two halves of the oddball task and not in the last 2 min as the
paper says, so taking the last 2 min of a file would give task data; the
triggers S1 to S4 locate rest correctly. Three session 1 files (sub-063, sub-016
and sub-035) have short eyes closed data. The recording of sub-024 has 38 of 64
channels bad by HAPPE's rules, among them all six FP electrodes, and nothing in
the BIDS files marks it. `channels.tsv` gives n/a for the type and units of
every channel, the EEG sidecar miscounts the channels, `participants.json` does
not say which sex is 1, and the tones have other codes in the session 1 files of
sub-040 and sub-060. All seven findings hold for versions 1.0.0 and 1.1.0. In
the paper, the 56 mTBI participants match the sheet's 58 without 3116 and 3120,
which is not explained, and include eight people outside its stated criteria,
six of whom the sheet lists as excluded. The printed simple slopes (0.10, 0.12
and 0.20) are not equally spaced, as one linear interaction requires, the
abstract says slowing went with improvement where the Results say a higher
frequency did, and three log odds in Table 2 lie outside their own intervals and
equal rows of the supplement's table. The questions put to the paper's authors
are whether both rest periods were used, how Welch's method was run and 1 Hz
resolution reached from a 2 s window, what was done with influential
participants and how time was coded, how the canonical alpha peak was defined
and which electrodes and test were used for the frontal and parietal regions,
whether sub-024 and session 3 of participant 3034, who had a new TBI before it,
were used, and what the right beta values of Table 2 are and how the simple
slopes come from one interaction.

The author's points on the protocol: it takes every seed from the claim, but
HAPPE's code fixes its own random stream, which was used for the main result
with five claim-based seeds beside it; one preprocessing run serves all the EEG
claims, so they share the seeds of the main claim; it says to judge an absence
claim on the paper's test alone while the claims file says to combine readings,
and the main reading was used, marked as an assumption where readings differ;
the claims file's "64 channels as recorded" does not fit files with 63 scalp
channels, VEOG and EKG, and the scalp channels plus VEOG were submitted; it does
not say what to do when scores cover more people than recordings, and everyone
with the needed data was used, with the EEG subset shown; it has no rule for a
MATLAB pipeline that can only be rewritten, and the port and the replaced
wavelet step were recorded as deviations; the archive page wants each file's id
in the notebook header, and with over 200 files they are printed at the end; and
no finding kind fits duplicated recordings or scores, so `metadata_error` and
`other` were used.
E
cat > summaries/nwakamma-2024-01.md <<'E'
The paper's central finding held up in this data: the frontoparietal alpha peak is slower after mild traumatic brain injury, at 9.84 Hz against 10.48 Hz in controls. Lower executive composite and verbal fluency scores after injury, and the absence of a group difference in aperiodic activity, also held up. The link between alpha frequency and later change in the composite score was only partly reproduced: it had the reported direction but was not significant, most likely because one influential participant weakens it and the paper does not say how such cases were handled. Several secondary results, such as the slower alpha peak without parameterization, were not confirmed. EEG recordings for 20 of the paper's 88 participants are missing from the dataset.
E
wc -w summaries/nwakamma-2024-01.md; wc docs/pilot-notes/nwakamma-2024-01.md; grep -nE '—|–|[Rr]ather|\*\*' docs/pilot-notes/nwakamma-2024-01.md summaries/nwakamma-2024-01.md; git status --short docs summaries
```

```
"EEGLAB",
    "MATLAB"
   ],
   "validation": {
    "errors": 400,
    "warnings": 10003,
    "codes": [
     "EEG_CHANNEL_COUNT_MISMATCH",
     "ENTITY_NOT_IN_RULE",
     "JSON_KEY_RECOMMENDED",
     "MISC_CHANNEL_COUNT_MISMATCH",
     "SIDECAR_KEY_RECOMMENDED",
     "TSV_ADDITIONAL_COLUMNS_UNDEFINED",
     "TSV_COLUMN_TYPE_REDEFINED"
    ]
   },
   "events": 200,
   "derivatives": [],
   "layout": {
    "APPLE_3AOB.m": {
[... 34 more lines not kept]
```

**Agent**

The first draft of the summary was over the word limit. It also said 20 of the paper's 88 participants lack EEG, but the 20 is counted from the scores sheet, not from the paper's 88. I'm fixing both.

**Agent calls Bash**

```bash
cat > summaries/nwakamma-2024-01.md <<'E'
The paper's central finding held up in this data: the frontoparietal alpha peak is slower after mild traumatic brain injury, at 9.84 Hz against 10.48 Hz in controls. Lower executive composite and verbal fluency scores after injury, and the absence of a group difference in aperiodic activity, also held up. The link between alpha frequency and later change in the composite score was only partly reproduced: it had the reported direction but was not significant, most likely because one influential participant weakens it. Several secondary results, such as the slower alpha peak without parameterization, were not confirmed. EEG recordings of some of the paper's participants are missing from the dataset, which lowers the power of these tests.
E
wc -w summaries/nwakamma-2024-01.md; git status --short docs summaries; cat docs/pilot-notes/nwakamma-2024-01.md
```

```
117 summaries/nwakamma-2024-01.md
?? docs/pilot-notes/nwakamma-2024-01.md
?? summaries/nwakamma-2024-01.md
# nwakamma-2024, Nwakamma et al. 2024

Seventeen claims reproduced on the dataset, three partially and five not
reproduced; none is blocked. Nine outcomes rest on an assumption, most often
that both eyes closed rest periods are used, joined, that Welch's method runs
over the joined segments, or that power is taken at whole frequencies. Both
verification rounds agreed with all 25 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.0. The paper,
Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman and Morris, "Slowing of
Parameterized Resting-State Electroencephalography After Mild Traumatic Brain
Injury" (Neurotrauma Reports 5(1):448-461), fits resting EEG spectra with FOOOF
in 56 people with mild traumatic brain injury (mTBI) and 32 controls, and
reports a slower frontoparietal (FP) alpha peak after mTBI, no aperiodic
difference, lower executive composite and fluency scores, and an alpha
frequency that goes with the change of the composite score over 4 months. The
claims were written from the version of record and the supplement, with Figures
1 to 4 read from their legends only; the paper links no analysis code. Every
[... 88 more lines not kept]
```

**Agent**

I wrote the notes and the summary (117 words), and changed no other file. ds003522 has no entry in `targets/dandisets.json`, only in `targets/openneuro.json`, where the lines I read show no `catalystneuro` field. I therefore left out the CatalystNeuro sentence.

## Notes: `docs/pilot-notes/nwakamma-2024-01.md`

# nwakamma-2024, Nwakamma et al. 2024

Seventeen claims reproduced on the dataset, three partially and five not reproduced; none is blocked. Nine outcomes rest on an assumption, most often that both eyes closed rest periods are used, joined, that Welch's method runs over the joined segments, or that power is taken at whole frequencies. Both verification rounds agreed with all 25 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.1.0. The paper, Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman and Morris, "Slowing of Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury" (Neurotrauma Reports 5(1):448-461), fits resting EEG spectra with FOOOF in 56 people with mild traumatic brain injury (mTBI) and 32 controls, and reports a slower frontoparietal (FP) alpha peak after mTBI, no aperiodic difference, lower executive composite and fluency scores, and an alpha frequency that goes with the change of the composite score over 4 months. The claims were written from the version of record and the supplement, with Figures 1 to 4 read from their legends only; the paper links no analysis code. Every claim could be tested, but the EEG claims on 44 mTBI and 26 control participants, as the other recordings are not in the snapshot. The main finding reproduces, with FP alpha at 9.837 against 10.476 Hz and p = 0.023 (9.760, 10.476 and 0.02 in the paper), and in eight of nine other readings; with the second rest period alone p = 0.223. It also depends on the wavelet step, where MATLAB's closed function was replaced by a published method: with a higher threshold p = 0.097, through the noisy recording sub-024, and 0.045 without it. The composite (p = 0.040) and fluency (p = 0.037) scores are lower in mTBI, and relative theta power is higher (p = 0.023 in both regions). The alpha by time interaction is partial, 0.023 per session with p = 0.436 against 0.049 and 0.039; one participant, sub-009, is influential, and without them it is 0.087 with p = 0.050. The simple slopes are partial because the one at -1 SD is also significant (p = 0.034), which rests on sub-009 too, and the FP beta1 decrease has the right direction with p = 0.480. Of the five failures, `peak-counts` has one of four means within tolerance, and the whole-brain periodic claim fails on beta bandwidth alone (p = 0.022, one of six uncorrected tests), which the record calls weak evidence. The frontal and parietal comparison comes out reversed (frontal p = 0.161, parietal p = 0.044), but one control, sub-041, decides it, and without them it would be reproduced. The canonical alpha peak is slower without reaching significance (p = 0.081 and 0.143), so the claim that its whole-brain difference disappears after parameterization fails as well; without sub-024 the first would be partially reproduced and the second reproduced. Round 1 found that the Welch reading was adopted without a reason, that the frontal and parietal result was unstable, that the longitudinal outcomes hang on sub-009 and that the paper's stated inclusion criteria had not been tried; in reply the assumption was stated, tables of outcomes under every reading and without key participants were added, and the wavelet step was varied, with no outcome changed. Round 2 found two sentences on intervals that the outputs did not support, a p-value that round 1 had wrongly led the author to change from 0.160 to 0.180, and a statement that two participants decide the frontal and parietal outcome where only sub-041 does; all were corrected. The port was not compared with HAPPE's or MATLAB's output, as neither was available. The author asked a reader no questions. The author's final run took 17 minutes, after one of 33 minutes in which the thread limit was set too late, and the re-runs took 22 minutes and 699 s. During development a filter let the recordings' constant offset through and inflated the bad channel counts, which was fixed before any group result was computed.

sub-027 and sub-028 are one recording filed as two participants (critical): their session 1 EEG files have the same checksum, both rows have Original_ID 3013, and their URSI differ by two swapped digits, so an analysis by participant_id counts this control twice. In `code/BigAgg_4BIDS.xlsx`, participants 3020 (mTBI, sub-032) and 3023 (control, sub-031) have the same eight EXAMINER values at session 1, to six decimals, while their other tests of that visit differ (critical); the scores of one appear to have been entered for the other, and the files do not show whose they are. Without both, the composite and fluency differences remain (p = 0.029 and 0.031). Session 1 EEG is missing for 14 mTBI and 6 control participants who have scores in the sheet (major). The other findings on the data are minor. The second rest period lies between the two halves of the oddball task and not in the last 2 min as the paper says, so taking the last 2 min of a file would give task data; the triggers S1 to S4 locate rest correctly. Three session 1 files (sub-063, sub-016 and sub-035) have short eyes closed data. The recording of sub-024 has 38 of 64 channels bad by HAPPE's rules, among them all six FP electrodes, and nothing in the BIDS files marks it. `channels.tsv` gives n/a for the type and units of every channel, the EEG sidecar miscounts the channels, `participants.json` does not say which sex is 1, and the tones have other codes in the session 1 files of sub-040 and sub-060. All seven findings hold for versions 1.0.0 and 1.1.0. In the paper, the 56 mTBI participants match the sheet's 58 without 3116 and 3120, which is not explained, and include eight people outside its stated criteria, six of whom the sheet lists as excluded. The printed simple slopes (0.10, 0.12 and 0.20) are not equally spaced, as one linear interaction requires, the abstract says slowing went with improvement where the Results say a higher frequency did, and three log odds in Table 2 lie outside their own intervals and equal rows of the supplement's table. The questions put to the paper's authors are whether both rest periods were used, how Welch's method was run and 1 Hz resolution reached from a 2 s window, what was done with influential participants and how time was coded, how the canonical alpha peak was defined and which electrodes and test were used for the frontal and parietal regions, whether sub-024 and session 3 of participant 3034, who had a new TBI before it, were used, and what the right beta values of Table 2 are and how the simple slopes come from one interaction.

The author's points on the protocol: it takes every seed from the claim, but HAPPE's code fixes its own random stream, which was used for the main result with five claim-based seeds beside it; one preprocessing run serves all the EEG claims, so they share the seeds of the main claim; it says to judge an absence claim on the paper's test alone while the claims file says to combine readings, and the main reading was used, marked as an assumption where readings differ; the claims file's "64 channels as recorded" does not fit files with 63 scalp channels, VEOG and EKG, and the scalp channels plus VEOG were submitted; it does not say what to do when scores cover more people than recordings, and everyone with the needed data was used, with the EEG subset shown; it has no rule for a MATLAB pipeline that can only be rewritten, and the port and the replaced wavelet step were recorded as deviations; the archive page wants each file's id in the notebook header, and with over 200 files they are printed at the end; and no finding kind fits duplicated recordings or scores, so `metadata_error` and `other` were used.

## Summary: `summaries/nwakamma-2024-01.md`

The paper's central finding held up in this data: the frontoparietal alpha peak is slower after mild traumatic brain injury, at 9.84 Hz against 10.48 Hz in controls. Lower executive composite and verbal fluency scores after injury, and the absence of a group difference in aperiodic activity, also held up. The link between alpha frequency and later change in the composite score was only partly reproduced: it had the reported direction but was not significant, most likely because one influential participant weakens it. Several secondary results, such as the slower alpha peak without parameterization, were not confirmed. EEG recordings of some of the paper's participants are missing from the dataset, which lowers the power of these tests.

## End of run

14 turns, 1 minutes, $1.18 at API prices, result: success.
