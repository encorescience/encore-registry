# peterson-2020 · recorder · run 51961313067

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; echo; python tools/readme_row.py peterson-2020; ls -la transcripts/peterson-2020 summaries entries/peterson-2020; git log --oneline | head -3; grep -n -B3 -A25 'ds003810' targets/dandisets.json
```

```
<persisted-output>
Output too large (78.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results/b7qcd2ai4.txt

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
cat claims/peterson-2020.yaml; wc -c attempts/peterson-2020-01.yaml transcripts/peterson-2020/*
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results/bt5ko0iyb.txt

Preview (first 2KB):
# Claims for Peterson, Galván, Hernández & Spies (2020), Heliyon 6(3):e03425, "A feasibility
# study of a complete low-cost consumer-grade brain-computer interface system", on
# OpenNeuro ds003810.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC7056654), in
# paper/10.1016-j.heliyon.2020.e03425.txt: abstract, all sections, figure legends (Figures 1 to
# 11). The paper has no tables and states that no additional information is available, so there
# is no supplement. No PDF was supplied, so the figures could not be read. Values shown only in
# figures (per-subject accuracies in Figure 9, maps in Figure 10, KVIQ-10 scores, R and p in
# Figure 11) are not known here.
#
# Code read.
# C1 github.com/vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, the
#    repository the paper links. Read: Matlab files (EEG and EMG processing), OpenViBE scenario
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/peterson-2020-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/peterson-2020/author-report.md"
}
```

```
1	The attempt on Peterson et al. 2020 is finished. Of 16 claims, 6 were reproduced, 1 partially reproduced, 4 not reproduced and 5 blocked. The entry passes its checks, runs from a clean environment, and the handover package is built. Nothing was committed, and I didn't verify my own work.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome | Key numbers |
6	|---|---|---|
7	| mcat-trial-counts | reproduced | 150 and 160 trials; 56.67% and 56.25% |
8	| emg-one-subject-excluded | blocked, metadata insufficient | kept subjects 0% contaminated; S13 at 36 to 56%, depending on unpublished cue times |
9	| fig7-filter-removes-50hz | reproduced, assumed | holds in 50 of 50 runs under reading (b), 28 of 50 under (a) |
10	| fig7-50hz-noise-2-to-4-times | reproduced, assumed | runs of at least 4 subjects in range |
11	| fig8-csp-variance-separation | reproduced narrowly, assumed | 6 of 10 subjects; 5 of 10 under the adopted reading |
12	| fig9-csp-accuracy | not reproduced, assumed, seed-sensitive | 75.59% against 73.15 ± 2.12, so higher than the paper |
13	| fig9-pfbcsp-accuracy | reproduced, assumed | 75.65% against 77.21 ± 1.82 |
14	| fig9-ptfbcsp-accuracy | not reproduced, assumed | 74.07% (72.84 to 80.34 over 32 readings) against 83.80 ± 3.08 |
15	| fig9-time-frequency-improves | not reproduced, assumed | PTFBCSP is 1.52 points below CSP; it is above CSP in 13 of 32 readings |
16	| fig9-subject9-below-mcat | not reproduced, seed-sensitive | 57.50 to 60.94%, threshold 56.25% |
17	| comparable-to-clinical-grade | blocked, data missing | no public copy of the clinical recordings found |
18	| noisy-signals-same-accuracy | reproduced, assumed | differences of -0.36, -0.07 and +0.14 points |
19	| fig10-maps-contralateral-motor | partially reproduced, assumed | PFBCSP up to 70 of 100 training sets (25 under the adopted reading), CSP at most 30 |
20	| fig11-kviq-no-correlation | blocked, data missing | KVIQ-10 scores not public |
[... 42 more lines not kept]
```

```
1	schema_version: 3
2	id: peterson-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds003810
6	  version: 2.0.2
7	  doi: 10.18112/openneuro.ds003810.v2.0.2
8	  relation: primary
9	paper: doi:10.1016/j.heliyon.2020.e03425
10	date: 2026-12-26
11	entry: peterson-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 634 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results; wc -l $D/b7qcd2ai4.txt; grep -n '^===' $D/b7qcd2ai4.txt; head -c 28000 $D/b7qcd2ai4.txt
```

```
1175 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results/b7qcd2ai4.txt
1:=== docs/pilot-notes/adams-2017-01.md
95:=== docs/pilot-notes/aimon-2019-01.md
195:=== docs/pilot-notes/alasfour-2024-01.md
298:=== docs/pilot-notes/allen-2026-01.md
398:=== docs/pilot-notes/alonso-2020-01.md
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
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results; tail -c +2000 $D/bt5ko0iyb.txt | head -c 28500
```

```
P. It is not open at the publisher, and the
# repository copy (hdl.handle.net/11336/108838) asked for a login.
#
# Data the paper used. Twelve healthy right-handed subjects (4 female, 25.9 +/- 3.7 years), one
# session each of about 1.5 h; 10 kept for the EEG analyses. RUN0 is real grasping. RUN1 to RUN4
# are kinesthetic imagery of grasping with the dominant (right) hand against rest, 40 trials per
# run, 20 per class in random order. EEG at 125 Hz from 15 electrodes (Fz, F3, F4, F7, F8, Cz,
# C3, C4, T3, T4, Pz, P3, P4, T5, T6), reference left and ground right ear lobe, OpenBCI Cyton +
# Daisy. EMG at 200 Hz from two forearm muscles, OpenBCI Ganglion, on another computer,
# synchronised by hand. KVIQ-10 score per subject (5 kinesthetic items, 5 to 25). C1 lists the
# 10 subjects as S02 to S10 and S12, and GenerateData.m processes them in that order, so the
# paper's Subject 1 is read as S02, Subject 2 as S03 and Subject 9 as S10. C1 also names S13 as
# the subject excluded for EMG activity, and S01 and S11 as dismissed for acquisition problems.
# The two accounts differ. The paper counts 12 subjects and loses two (one for EMG activity, one
# for EMG data lost to a bad wire), while C1 has 13 identifiers and loses three. Both keep 10.
#
# Outside data. The EMG recordings are deposited in C1 (folder "EMG Data"). The clinical-grade
# comparison uses the Ant Neuro dataset of reference [26]; the paper gives no location for it.
#
# Method fixed by the paper or the code it links.
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py peterson-2020; ls transcripts/peterson-2020; wc -c transcripts/peterson-2020/*; ls summaries | tail -5; cat $(ls -d summaries/*.md | tail -4); python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds003810' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds003810' in k: print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
| [OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2) | [Peterson et al. 2020](https://doi.org/10.1016/j.heliyon.2020.e03425) | 6 | 1 | 4 | 3 (+1) | [`peterson-2020`](entries/peterson-2020) |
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
  5347 transcripts/peterson-2020/author-report.md
  2901 transcripts/peterson-2020/author-revise-1-report.md
120983 transcripts/peterson-2020/author-revise-1.md
  2761 transcripts/peterson-2020/author-revise-2-report.md
 60133 transcripts/peterson-2020/author-revise-2.md
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62743cb1-399f-4f4b-9a27-74ee3994ee5d/tool-results; tail -c +28000 $D/b7qcd2ai4.txt | head -c 1200; echo; echo -----; sed -n '398,500p' $D/b7qcd2ai4.txt | head -c 13000; echo ----; sed -n '500,1175p' $D/b7qcd2ai4.txt | grep -n -i -A22 'ds003810' | head -60; cat tools/readme_row.py
```

```
on the protocol: `data: elsewhere` claims whose processed
data are in the dataset have no category, and the check requires `inputs` for
them; it does not say how to judge a criterion that lists readings when the
paper's own code settles a different one, and the claim was tested as written
with the code's reading as a variant and a question; `measured` cannot mark an
expected value that cannot be measured, and it was left out for
`rnaseq-assembly`; tests with no SciPy equivalent (GraphPad's Welch W and
Dunnett's T3) are not covered, and they were implemented; and the severity guide
does not fit a duplicated column that anyone comparing columns can see but that
silently corrupts an analysis, which was rated critical.
=== docs/pilot-notes/alonso-2020-01.md
# alonso-2020, Alonso et al. 2020

Eight claims reproduced on the dataset, five partially, five not reproduced and
four blocked, three for missing data and one, `fig8-up-down-ramps`, as too large
to run; the link claim `deposit-models`, that the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within to
-----
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/peterson-2020; for f in claims-report claims-check-report verifier-1-report author-revise-1-report; do echo "=== $f"; cat $f.md; done
```

```
=== claims-report
I wrote `claims/peterson-2020.yaml` with 16 claims; the checker finds no schema or quote problems.

**Text read**
- I read the version of record (PMC7056654) in full, including the Methods and figure legends. The paper has no supplement and no tables.
- No PDF was supplied, so I could not read the figures.

**Code read**
- **The paper's repository:** `vpeterson/MI-OpenBCI` at commit 57b4c04. It covers epoching, filtering and EMG screening, but has no code for classification, the maps or the KVIQ correlation. It also holds raw recordings: I saw their file names but opened none.
- **The RCSP toolbox:** this is the one the paper names for CSP.
- **The first author's GSDA code:** the paper does not link it, so its settings are recorded only as readings.

**Counts**

| Claims | Quotes | Criteria | Expected values | Statistics |
|---|---|---|---|---|
| 16 | 16 | 16 | 6 | 0 |

No claim has statistics because the only test results (R and p for the KVIQ correlation) are printed in Figure 11, not in the text.

[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/peterson-2020; for f in verifier-2-report author-revise-2-report; do echo "=== $f"; cat $f.md; done; cd ../..; grep -rl -i openneuro docs/pilot-notes | head -5; grep -n '3810' targets/*.json | cut -c1-1500 | head; grep -c . targets/dandisets.json; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])" | cut -c1-1500
```

```
/bin/bash: line 1: cd: transcripts/peterson-2020: No such file or directory
=== verifier-2-report
**1. Outcomes**

I agree with all 16 outcomes. Counted from the attempt record: 6 reproduced, 1 partially reproduced, 4 not reproduced, 5 blocked. Cell numbers are 0-based indices in the re-executed notebook.

| Claim | Outcome | Agree | Assumptions, and evidence |
|---|---|---|---|
| mcat-trial-counts | reproduced | yes | None needed (cell 16). |
| emg-one-subject-excluded | blocked, metadata insufficient | yes | S13 gives 36 to 56% under borrowed cue times (cell 21). |
| fig7-filter-removes-50hz | reproduced | yes | Stated, reasonable. Rests on reading (b) alone (cell 24). |
| fig7-50hz-noise-2-to-4-times | reproduced | yes | Stated, reasonable (cell 27). |
| fig8-csp-variance-separation | reproduced | yes, fragile | Stated. 6 of 10 in five of eight combinations, 5 of 10 under the adopted one (cell 54). |
| fig9-csp-accuracy | not_reproduced | yes, near miss | Stated. Misses by 0.05 points. Depends on the seed and on 3 pairs (cells 32, 34). |
| fig9-pfbcsp-accuracy | reproduced | yes | Stated, reasonable. 19 of 32 readings (cell 37). |
| fig9-ptfbcsp-accuracy | not_reproduced | yes | Stated. Holds under two assumed GSDA settings, all seeds, and filtered or recorded signals (cells 41, 42). |
| fig9-time-frequency-improves | not_reproduced | yes | Stated. Rests on variance features and 3 pairs (cells 47, 48). |
| fig9-subject9-below-mcat | not_reproduced | yes | Stated. Depends on the seed, 3 pairs and the filtered signal (cells 34, 51). |
| comparable-to-clinical-grade | blocked, data missing | yes | Searches are now printed (cell 64). |
| noisy-signals-same-accuracy | reproduced | yes | Stated, reasonable (cells 57, 58). |
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 508,545p targets/openneuro.json; grep -c ds003810 targets/dandisets.json; cat docs/pilot-notes/wimmer-2023-01.md | head -60; cat summaries/README.md summaries/alonso-2020-01.md; git status --short; awk '{print length}' docs/pilot-notes/alonso-2020-01.md | sort -n | tail -1
```

```
],
   "catalystneuro": []
  },
  {
   "id": "ds003810",
   "name": "Motor Imagery vs Rest - Low-Cost EEG System",
   "url": "https://openneuro.org/datasets/ds003810/versions/2.0.2",
   "doi": "10.18112/openneuro.ds003810.v2.0.2",
   "published_version": "2.0.2",
   "git_commit": "c674303319303b9ffc4ff7e2340b3a4807e8ffb5",
   "versions": 5,
   "latest": true,
   "published": "2021-11-09",
   "license": "CC0",
   "bids_version": "1.1.1",
   "modalities": [
    "eeg"
   ],
   "subjects": 10,
   "sessions": [],
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > docs/pilot-notes/peterson-2020-01.md <<'E'
# peterson-2020, Peterson et al. 2020

Six claims reproduced on the dataset, one partially, four not reproduced and
three blocked, all three for missing data; `comparable-to-clinical-grade`, which
also needs the Ant Neuro recordings of the paper's reference 26 (`with_inputs`),
is counted apart and is blocked for missing data, and `emg-one-subject-excluded`,
on EMG files in the GitHub repository the paper links (`data: elsewhere`), is
blocked as `metadata_insufficient`. Ten outcomes rest on an assumption, most on
the reading adopted for the accuracy claims: each 2-s window is cut and then
filtered forward and backward, features are variances, folds are stratified by
class, and the GSDA settings come from the example in the first author's code.
Both verification rounds agreed with all 16 outcomes, no outcome changed, and
there was no third round. It pins version 2.0.2. The paper, Peterson, Galván,
Hernández and Spies, "A feasibility study of a complete low-cost consumer-grade
brain-computer interface system" (Heliyon 6(3):e03425), records 15-channel EEG
with OpenBCI boards while subjects imagine grasping with the dominant hand or
rest, and reports average accuracies over 10 subjects of 73.15% with CSP, 77.21%
with a filter bank in one time window (PFBCSP) and 83.80% with a filter bank in
several windows (PTFBCSP), comparable to a clinical-grade system. The claims were
written from the version of record without its figures; the paper has no
supplement, and the repository it links has no code for the classification, the
maps or the KVIQ correlation. The trial counts and accuracy thresholds, the
removal of 50 Hz noise by the 1 to 40 Hz filter, the size of that noise, the
PFBCSP accuracy (75.63%, within tolerance in 19 of 32 readings) and the lack of a
difference between clean and noisy signals reproduce. The separation of the
conditions by CSP variance reproduces narrowly, in 6 of 10 subjects under five of
eight combinations of readings and in 5 of 10 under the adopted one. The CSP
accuracy is 75.59%, higher than the paper's, and the nearest of 16 readings
misses the upper bound of 75.27% by 0.05 points. PTFBCSP gives 74.07%, and 72.84
to 80.34% over 32 readings, below the lower bound of 80.72% under every reading
and seed. It is 1.53 points below CSP under the adopted reading and above it in
13 of 32 readings, 2 of 16 with variance and 11 of 16 with log variance, so the
failure of `fig9-time-frequency-improves` rests on taking the variance, as the
paper's text says. Subject 9 reaches 57.50 to 60.94% with CSP, above the 56.25%
threshold in all 16 readings. The Figure 10 maps are partial: the PFBCSP pattern
peaks at C3 or a neighbour in up to 70 of 100 training sets, but in 25 under the
adopted reading, and the CSP pattern in at most 30. The KVIQ-10 correlation, the
cost and the communication failures could not be tested, as the scores, the
prices and any log or count are missing. In the EMG claim, S13, the subject the
repository names as excluded, has 36 to 56% of trials contaminated under cue
times borrowed from other runs, as its own are not public. Round 1 found that
three spatial filters in all, another reading of "The number of spatial filters
in CSP was set to 3", and the signals as recorded had not been run, and that the
Figure 8 and Figure 10 outcomes hold only under readings other than the adopted
one; in reply both variants were run and the limits stated. With three filters
in all the CSP accuracy is within tolerance in 8, 8 and 15 of 16 readings,
depending on which three, and Subject 9 is below the threshold in 8 to 12 of 16;
on the signals as recorded these are 2 and 6 of 16, and PTFBCSP stays below its
bound. The claims file fixes 3 pairs, so the outcomes stay, and the reading went
to a reader in `questions/peterson-2020.yaml`. Round 2 found sentences the
outputs did not support, among them a flat statement that the gain from several
time windows is not found, which were corrected. References 26 and 28, which may
settle the GSDA settings and the number of filters, could not be read. The
author's session ran from 09:33 to 11:06 UTC, and the notebook ran in 13 minutes
at first and 1,483 s at the end. The first full run took 27 minutes because of
linear-algebra thread oversubscription and the second failed on a string error
in one cell, both fixed.

The KVIQ-10 scores, the EMG recordings and the recordings of the two subjects the
paper excluded are not in the dataset, and the README says that the EMG was
acquired but not where it is (major). All five runs of sub-09 and sub-10, and run
0 of sub-03, hold a narrow line at 31.25 Hz, a quarter of the sampling rate, of
17 to 37 uV RMS, larger than the whole 1 to 30 Hz signal in most of them; it is
inside the band the paper keeps and neither the files nor the paper mention it,
but removing it changes the average accuracies by at most 0.50 points (minor).
The run with 30 trials is run 3 of sub-02, where the paper says RUN4 of Subject 1
(minor). There are no events.tsv files, and the cues are EDF annotations named
OVTK_GDF_Right (imagery) and OVTK_GDF_Tongue (rest), which only
task-MIvsRest_events.json and the demo notebook explain; the EDF files give no
unit, and the EEG sidecars give SoftwareFilters as n/a though the README states a
0.5 to 45 Hz filter at acquisition (minor). The start dates in all 50 EDF headers
are 3 November 2021, after the paper was published (minor). Outside the dataset,
the epochs the authors released in Database-MIOpenBCI are described as filtered 1
to 40 Hz but are the signal as recorded, within 0.35 uV except in 21 of 1590
trials that are cut one sample apart. The EMG file of RUN0 of S09 in the linked
repository starts about 14 s after the EEG, with nothing there giving the offset.
The paper counts 12 subjects and loses two, where the repository has identifiers
up to S13 and dismisses three; both keep the same 10. The questions put to the
paper's authors are how the Figure 9 accuracies were computed (whether the CSP
filters were learned within the training folds, the features, the order and
direction of filtering, the GSDA penalties and prior information, and the folds),
how the 50 Hz ratio, the Figure 8 example, the most significant feature of Figure
10 and the comparison of clean and noisy signals were defined, and whether 3
spatial filters means 3 pairs and the accuracies used filtered signals.

The author's points on the protocol: some criteria accept a match under any one
reading while step 1.6 adopts a single one, and the criterion was followed with
the disagreement noted; it does not say how seed sensitivity applies over many
readings, and the whole criterion was applied under each seed; it does not cover
a blocked `elsewhere` claim with a partial analysis, and the EMG results were
kept in the notebook; no blocking reason fits claims that recordings cannot test,
such as cost and communication, and `data_missing` was used; its rules on outside
data cover claims only, and the released epochs, used only as a check, were
listed under `inputs`; no seed is defined for data checks, and the same formula
was used with the name `sanity`; the use of `assumed` on a not-reproduced outcome
is unclear when every reading fails, and it was set where the recorded value
comes from the adopted reading; and changing only markdown forces a full re-run,
which cost 13 minutes.
E
cat > summaries/peterson-2020-01.md <<'E'
Imagined grasping could be told from rest with low-cost EEG in this data, but the paper's best accuracy did not reproduce. Accuracy was above 73% with standard CSP, slightly higher than reported, and the single-window filter bank matched the paper. Using several time windows gave 74.07% against the reported 83.80%, most likely because the paper does not give the settings of its feature selection step. Spatial patterns over the motor area held only for the filter-bank method, under some readings of the analysis. The match to a clinical-grade system, the lack of correlation with motor imagery scores and the low cost could not be tested, as the comparison recordings, scores and prices are not available.
E
wc -w summaries/peterson-2020-01.md; awk 'length>82' docs/pilot-notes/peterson-2020-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/peterson-2020-01.md summaries/peterson-2020-01.md
sed -n 545,580p targets/openneuro.json; git status --short docs summaries; cat questions/peterson-2020.yaml | head -40; ls docs/pilot-notes | wc -l; grep -n "assumed: true" attempts/peterson-2020-01.yaml | wc -l
```

```
115 summaries/peterson-2020-01.md
    "codes": [
     "EVENTS_TSV_MISSING",
     "JSON_KEY_RECOMMENDED",
     "SIDECAR_KEY_RECOMMENDED",
     "SIDECAR_WITHOUT_DATAFILE"
    ]
   },
   "events": 0,
   "derivatives": [],
   "layout": {
    "CHANGES": {
     "files": 1,
     "size": 241
    },
    "Demo_datause.ipynb": {
     "files": 1,
     "size": 307651
    },
    "README": {
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import json
p='docs/pilot-notes/peterson-2020-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("Ten outcomes rest on an assumption, most on\nthe reading","Ten outcomes rest on an assumption, five on\nthe reading")
r("threshold in all 16 readings. The Figure 10","threshold in all 16 readings under the claim's seed; one reading under one other\nseed is below it. The Figure 10")
open(p,'w').write(s)
p='summaries/peterson-2020-01.md'; s=open(p).read()
r("slightly higher than reported,","just over the reported range,")
open(p,'w').write(s); print(len(s.split()))
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t['id']=='ds003810': print('catalystneuro' in t, t.get('catalystneuro'))
E
cat docs/pilot-notes/peterson-2020-01.md summaries/peterson-2020-01.md; git status --short docs summaries claims attempts entries
```

```
116
True []
# peterson-2020, Peterson et al. 2020

Six claims reproduced on the dataset, one partially, four not reproduced and
three blocked, all three for missing data; `comparable-to-clinical-grade`, which
also needs the Ant Neuro recordings of the paper's reference 26 (`with_inputs`),
is counted apart and is blocked for missing data, and `emg-one-subject-excluded`,
on EMG files in the GitHub repository the paper links (`data: elsewhere`), is
blocked as `metadata_insufficient`. Ten outcomes rest on an assumption, five on
the reading adopted for the accuracy claims: each 2-s window is cut and then
filtered forward and backward, features are variances, folds are stratified by
class, and the GSDA settings come from the example in the first author's code.
Both verification rounds agreed with all 16 outcomes, no outcome changed, and
there was no third round. It pins version 2.0.2. The paper, Peterson, Galván,
Hernández and Spies, "A feasibility study of a complete low-cost consumer-grade
brain-computer interface system" (Heliyon 6(3):e03425), records 15-channel EEG
with OpenBCI boards while subjects imagine grasping with the dominant hand or
rest, and reports average accuracies over 10 subjects of 73.15% with CSP, 77.21%
with a filter bank in one time window (PFBCSP) and 83.80% with a filter bank in
[... 84 more lines not kept]
```

**Agent**

# peterson-2020, Peterson et al. 2020

Six claims reproduced on the dataset, one partially, four not reproduced and three blocked, all three for missing data; `comparable-to-clinical-grade`, which also needs the Ant Neuro recordings of the paper's reference 26 (`with_inputs`), is counted apart and is blocked for missing data, and `emg-one-subject-excluded`, on EMG files in the GitHub repository the paper links (`data: elsewhere`), is blocked as `metadata_insufficient`. Ten outcomes rest on an assumption, five on the reading adopted for the accuracy claims: each 2-s window is cut and then filtered forward and backward, features are variances, folds are stratified by class, and the GSDA settings come from the example in the first author's code. Both verification rounds agreed with all 16 outcomes, no outcome changed, and there was no third round. It pins version 2.0.2. The paper, Peterson, Galván, Hernández and Spies, "A feasibility study of a complete low-cost consumer-grade brain-computer interface system" (Heliyon 6(3):e03425), records 15-channel EEG with OpenBCI boards while subjects imagine grasping with the dominant hand or rest, and reports average accuracies over 10 subjects of 73.15% with CSP, 77.21% with a filter bank in one time window (PFBCSP) and 83.80% with a filter bank in several windows (PTFBCSP), comparable to a clinical-grade system. The claims were written from the version of record without its figures; the paper has no supplement, and the repository it links has no code for the classification, the maps or the KVIQ correlation. The trial counts and accuracy thresholds, the removal of 50 Hz noise by the 1 to 40 Hz filter, the size of that noise, the PFBCSP accuracy (75.63%, within tolerance in 19 of 32 readings) and the lack of a difference between clean and noisy signals reproduce. The separation of the conditions by CSP variance reproduces narrowly, in 6 of 10 subjects under five of eight combinations of readings and in 5 of 10 under the adopted one. The CSP accuracy is 75.59%, higher than the paper's, and the nearest of 16 readings misses the upper bound of 75.27% by 0.05 points. PTFBCSP gives 74.07%, and 72.84 to 80.34% over 32 readings, below the lower bound of 80.72% under every reading and seed. It is 1.53 points below CSP under the adopted reading and above it in 13 of 32 readings, 2 of 16 with variance and 11 of 16 with log variance, so the failure of `fig9-time-frequency-improves` rests on taking the variance, as the paper's text says. Subject 9 reaches 57.50 to 60.94% with CSP, above the 56.25% threshold in all 16 readings under the claim's seed; one reading under one other seed is below it. The Figure 10 maps are partial: the PFBCSP pattern peaks at C3 or a neighbour in up to 70 of 100 training sets, but in 25 under the adopted reading, and the CSP pattern in at most 30. The KVIQ-10 correlation, the cost and the communication failures could not be tested, as the scores, the prices and any log or count are missing. In the EMG claim, S13, the subject the repository names as excluded, has 36 to 56% of trials contaminated under cue times borrowed from other runs, as its own are not public. Round 1 found that three spatial filters in all, another reading of "The number of spatial filters in CSP was set to 3", and the signals as recorded had not been run, and that the Figure 8 and Figure 10 outcomes hold only under readings other than the adopted one; in reply both variants were run and the limits stated. With three filters in all the CSP accuracy is within tolerance in 8, 8 and 15 of 16 readings, depending on which three, and Subject 9 is below the threshold in 8 to 12 of 16; on the signals as recorded these are 2 and 6 of 16, and PTFBCSP stays below its bound. The claims file fixes 3 pairs, so the outcomes stay, and the reading went to a reader in `questions/peterson-2020.yaml`. Round 2 found sentences the outputs did not support, among them a flat statement that the gain from several time windows is not found, which were corrected. References 26 and 28, which may settle the GSDA settings and the number of filters, could not be read. The author's session ran from 09:33 to 11:06 UTC, and the notebook ran in 13 minutes at first and 1,483 s at the end. The first full run took 27 minutes because of linear-algebra thread oversubscription and the second failed on a string error in one cell, both fixed.

The KVIQ-10 scores, the EMG recordings and the recordings of the two subjects the paper excluded are not in the dataset, and the README says that the EMG was acquired but not where it is (major). All five runs of sub-09 and sub-10, and run 0 of sub-03, hold a narrow line at 31.25 Hz, a quarter of the sampling rate, of 17 to 37 uV RMS, larger than the whole 1 to 30 Hz signal in most of them; it is inside the band the paper keeps and neither the files nor the paper mention it, but removing it changes the average accuracies by at most 0.50 points (minor). The run with 30 trials is run 3 of sub-02, where the paper says RUN4 of Subject 1 (minor). There are no events.tsv files, and the cues are EDF annotations named OVTK_GDF_Right (imagery) and OVTK_GDF_Tongue (rest), which only task-MIvsRest_events.json and the demo notebook explain; the EDF files give no unit, and the EEG sidecars give SoftwareFilters as n/a though the README states a 0.5 to 45 Hz filter at acquisition (minor). The start dates in all 50 EDF headers are 3 November 2021, after the paper was published (minor). Outside the dataset, the epochs the authors released in Database-MIOpenBCI are described as filtered 1 to 40 Hz but are the signal as recorded, within 0.35 uV except in 21 of 1590 trials that are cut one sample apart. The EMG file of RUN0 of S09 in the linked repository starts about 14 s after the EEG, with nothing there giving the offset. The paper counts 12 subjects and loses two, where the repository has identifiers up to S13 and dismisses three; both keep the same 10. The questions put to the paper's authors are how the Figure 9 accuracies were computed (whether the CSP filters were learned within the training folds, the features, the order and direction of filtering, the GSDA penalties and prior information, and the folds), how the 50 Hz ratio, the Figure 8 example, the most significant feature of Figure 10 and the comparison of clean and noisy signals were defined, and whether 3 spatial filters means 3 pairs and the accuracies used filtered signals.

The author's points on the protocol: some criteria accept a match under any one reading while step 1.6 adopts a single one, and the criterion was followed with the disagreement noted; it does not say how seed sensitivity applies over many readings, and the whole criterion was applied under each seed; it does not cover a blocked `elsewhere` claim with a partial analysis, and the EMG results were kept in the notebook; no blocking reason fits claims that recordings cannot test, such as cost and communication, and `data_missing` was used; its rules on outside data cover claims only, and the released epochs, used only as a check, were listed under `inputs`; no seed is defined for data checks, and the same formula was used with the name `sanity`; the use of `assumed` on a not-reproduced outcome is unclear when every reading fails, and it was set where the recorded value comes from the adopted reading; and changing only markdown forces a full re-run, which cost 13 minutes.

---

Imagined grasping could be told from rest with low-cost EEG in this data, but the paper's best accuracy did not reproduce. Accuracy was above 73% with standard CSP, just over the reported range, and the single-window filter bank matched the paper. Using several time windows gave 74.07% against the reported 83.80%, most likely because the paper does not give the settings of its feature selection step. Spatial patterns over the motor area held only for the filter-bank method, under some readings of the analysis. The match to a clinical-grade system, the lack of correlation with motor imagery scores and the low cost could not be tested, as the comparison recordings, scores and prices are not available.

---

Outside the two files: `targets/dandisets.json` has no entry for ds003810. I took the `catalystneuro` field from its entry in `targets/openneuro.json`, where it is empty, so the notes have no conversion sentence.

## End of run

14 turns, 1 minutes, $0.97 at API prices, result: success.
