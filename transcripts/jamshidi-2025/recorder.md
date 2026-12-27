# jamshidi-2025 · recorder · run 52034487600

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py jamshidi-2025; ls -la transcripts/jamshidi-2025 summaries | head -60; wc attempts/jamshidi-2025-01.yaml claims/jamshidi-2025.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds007020' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds007020' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(d)
E
```

**Agent calls Read**

```json
{
 "file_path": "attempts/jamshidi-2025-01.yaml"
}
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a17a0cf-cd7e-4e66-b8a4-cb358aeed454/tool-results/b1i1113pt.txt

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
1	schema_version: 3
2	id: jamshidi-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds007020
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds007020.v1.0.0
8	  relation: primary
9	paper: doi:10.1016/j.prdoa.2025.100409
10	date: 2026-12-26
11	entry: jamshidi-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 625 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jamshidi-2025.yaml"
}
```

```
1	# Claims for Jamshidi et al. (2025), "Linear predictive coding electroencephalography algorithms
2	# predict mortality in Parkinson's disease".
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published open access article as Europe PMC serves it (PMC12719220, JATS), with its
7	# Methods and all three supplementary files (Table A1, single-channel accuracies; Table A2,
8	# hyperparameters; Supplementary Data 3, the mathematics of LEAPD). The equations of Supplementary
9	# Data 3 are images missing from the text file; their symbols were read from the images in the docx.
10	# The figures were not available, so no claim rests on a value readable only from a figure.
11	#
12	# Data the paper used, as it reports them: 94 patients with Parkinson's disease from the University of
13	# Iowa, 72 "living" and 22 "deceased" by chart review in 2023 to 2024; one resting-state EEG each,
14	# two minutes, medication ON, 64-channel actiCAP, 500 Hz, reference Pz; 59 channels kept (Pz, TP9,
15	# TP10, FT9 and FT10 excluded). Per patient also age, sex, disease duration, Hoehn-Yahr stage, UPDRS
16	# III, LEDD, MoCA and, for the deceased, the days from EEG to death. The archive's description says it
17	# shares the living or deceased label and no other clinical information. No data file was opened.
18	#
19	# Code: the paper promises "essential analysis codes" at narayanan.lab.uiowa.edu and OpenNeuro. On
20	# 2026-12-26 the lab's Datasets page had no entry for this paper, so its own analysis code was not
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jamshidi-2025; for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (31.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a17a0cf-cd7e-4e66-b8a4-cb358aeed454/tool-results/b1w52w0e1.txt

Preview (first 2KB):
=== author-report.md
# Attempt jamshidi-2025-01: report

The attempt is finished: 8 of the 16 claims were tested and none was reproduced; the other 8 are blocked. The entry passes its checks, both notebooks ran from a clean environment, and the handover package is built. I have not verified my own work.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig1e-single-channel-loocv | not reproduced | lowest channel 75.0% (93.2); 0 of 59 channels at 100% (39) |
| fig1f-truncation-top5 | not reproduced, assumed | medians 47.7 to 56.8% (65.4% needed) |
| fig1f-fcz-truncation | not reproduced | 47.7, 47.7, 47.7, 52.3% (100, 97.7, 84.1, 81.8) |
| fig1f-p5-truncation | not reproduced | 50% at all four lengths (100, 100, 81.8, 72.7) |
| fig2ab-p5-truncation-auc | not reproduced | 0.47, 0.47, 0.50, 0.48 (1.00, 1.00, 0.89, 0.74) |
| oos-five-channel-accuracy | not reproduced, assumed | 52.7% (83) |
| fig2cd-oos-five-channel-auc | not reproduced, assumed | 0.57 (0.80) |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a17a0cf-cd7e-4e66-b8a4-cb358aeed454/tool-results/b1w52w0e1.txt"
}
```

```
1	=== author-report.md
2	# Attempt jamshidi-2025-01: report
3	
4	The attempt is finished: 8 of the 16 claims were tested and none was reproduced; the other 8 are blocked. The entry passes its checks, both notebooks ran from a clean environment, and the handover package is built. I have not verified my own work.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome | Measured (paper) |
9	|---|---|---|
10	| fig1e-single-channel-loocv | not reproduced | lowest channel 75.0% (93.2); 0 of 59 channels at 100% (39) |
11	| fig1f-truncation-top5 | not reproduced, assumed | medians 47.7 to 56.8% (65.4% needed) |
12	| fig1f-fcz-truncation | not reproduced | 47.7, 47.7, 47.7, 52.3% (100, 97.7, 84.1, 81.8) |
13	| fig1f-p5-truncation | not reproduced | 50% at all four lengths (100, 100, 81.8, 72.7) |
14	| fig2ab-p5-truncation-auc | not reproduced | 0.47, 0.47, 0.50, 0.48 (1.00, 1.00, 0.89, 0.74) |
15	| oos-five-channel-accuracy | not reproduced, assumed | 52.7% (83) |
16	| fig2cd-oos-five-channel-auc | not reproduced, assumed | 0.57 (0.80) |
17	| corr-channels-loocv-accuracy | not reproduced | 79.5 to 81.8% (97.7 to 100) |
18	| table1 (3 claims) | blocked, `data_missing` | no clinical data |
19	| corr-top5, corr-all-channels, corr-out-of-sample, corr-adjusted, corr-five-channel-set | blocked, `data_missing` | no time to death |
20	
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a17a0cf-cd7e-4e66-b8a4-cb358aeed454/tool-results/b1i1113pt.txt"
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
[... 554 more lines not kept]
```

**Agent**

The dataset search printed nothing, so I'm checking how `dandisets.json` keys its entries, and what state the companion notebook ended up in.

**Agent calls Bash**

```bash
cd  ls targets; grep -n -i -B12 -A12 "007020\|jamshidi" targets/dandisets.json | cut -c1-400 | head -60; echo ---; grep -rl "007020" targets | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else json.dumps(d[0])[:600])
E
cat summaries/README.md summaries/adams-2017-01.md summaries/bakalar-2023-01.md; ls -la entries/jamshidi-2025 docs/pilot-notes/jamshidi* summaries/jamshidi*; git status --short | head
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
---
targets/openneuro.json
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries
[... 29 more lines not kept]
```

**Agent**

`dandisets.json` covers DANDI only and has no entry for this dataset, so I'm checking the OpenNeuro target list for a conversion field.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds007020' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
E
grep -c -i catalystneuro targets/openneuro.json targets/dandisets.json; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | xargs grep -l "openneuro\|OpenNeuro" | head -4); do echo "== $f"; head -c 900 $f; done
```

```
{
 "id": "ds007020",
 "name": "EEG Mortality Dataset in Parkinson's Disease",
 "url": "https://openneuro.org/datasets/ds007020/versions/1.0.0",
 "doi": "10.18112/openneuro.ds007020.v1.0.0",
 "published_version": "1.0.0",
 "git_commit": "b063f0d23e466fa4dfd77b6e4afaf6fb4f672a9a",
 "versions": 1,
 "latest": true,
 "published": "2025-12-02",
 "license": "CC0",
 "bids_version": "1.8.0",
 "modalities": [
  "eeg"
 ],
 "subjects": 94,
 "sessions": [
  "01"
 ],
 "tasks": [
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/jamshidi-2025-01.md <<'E'
# jamshidi-2025, Jamshidi et al. 2025

No claim reproduced on the dataset and none partially, with eight not reproduced
and eight blocked, all eight for missing data. Three outcomes,
`fig1f-truncation-top5`, `oos-five-channel-accuracy` and
`fig2cd-oos-five-channel-auc`, rest on an assumption, that electrodes are taken
by their place in the file, so that PO4 is the electrode named I2 in 86 of 94
recordings; all three come out the same without PO4. Both verification rounds
agreed with all 16 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version 1.0.0. The paper, Jamshidi et al., "Linear
predictive coding electroencephalography algorithms predict mortality in
Parkinson's disease" (doi:10.1016/j.prdoa.2025.100409), applies LEAPD, which
compares the linear predictive coding coefficients of a resting EEG channel with
a hyperplane for each group, to 94 patients with Parkinson's disease, 72 living
and 22 deceased at chart review, and reports near-perfect leave-one-out
classification at single channels in a balanced set of 44, performance that
holds as the recordings are shortened, 83% accuracy (AUC 0.80) out of sample
with five channels, and an index that correlates with the time from EEG to
death. The classification claims could be tested; the three on clinical
differences between the groups and the five on the correlation with time to
death could not. The claims were written from the published article and its three
supplementary files, without the figures. The paper's own code was not found, so
the code of the group's 2020 LEAPD paper was read for details, and seven are
left open (O1 to O7), among them which patients form the 44 and the training 30,
the steps of the search grid and the two minutes used; results are medians over
random draws of patients. The lowest of 59 channels has a leave-one-out accuracy
of 75.0% against 93.182%, and no channel is at 100% in the median draw, where
the paper has 39. The search takes the best of 21,600 settings on the same 44
patients, and groups drawn without regard to the label reach the same median
channel, 79.5%. With the reported settings FCz gives 47.7 to 52.3% and P5 50.0%
over the four recording lengths, against 100% for both at full length, and the
area for P5 is 0.47 to 0.50. The five-channel classifier gives 52.7% and an area
of 0.57 out of sample with settings searched on each training set, and 49.0% and
0.49 with the reported ones. A few single splits do reach the paper's area of
0.80 (2 of 100 with searched settings), so one particular selection of patients
cannot be excluded. The classifier separates simulated groups at 100%. Round 1
found that the wide search grid, run by a shortcut for the filter, had its lowest
channel one patient short of the bound (81.8% against 83.9%), that no run without
PO4 was shown, that the spread over tied settings was incomplete and that only
one reading of the filter had been run; in reply these runs were added, and
groups drawn without regard to the label also gave 81.8% on the wide grid. The
author also found that the record quoted out-of-sample values from an earlier run
on another type of processor, which were corrected. Round 2 found that the
Summary's sentence that no draw came near the paper's values was false for the
out-of-sample claims, which was corrected, and in reply 8 channels were filtered
exactly in all 5,040 bands of the wide grid, which puts its lowest channel at no
more than 81.8% in the median draw. The first submitted run took 38 and 23
minutes for its two notebooks, and the run after round 1 took 39, 32 and 41
minutes for three. The full run of the second revision did not complete: it hit a
2-hour limit on a single command, and the main notebook failed in it on a naming
clash, since fixed, and passed when run separately. The new notebook,
`wide_grid_exact.ipynb`, had run once in full as a script but not yet as a
notebook when the author finished; no outcome depends on it.

The dataset holds only the living or deceased label, with no age, sex, disease
duration, Hoehn-Yahr stage, UPDRS III, LEDD, MoCA or days from EEG to death, as
its README says, which blocks eight claims (major). It does not mark which 22
living patients form the balanced 44, which 30 patients form the training set, or
which two minutes of recordings of 121 to 343 s were analysed, and every
classification result of the paper rests on these choices (major). In 86 of the
94 recordings, 17 of the 22 deceased among them, electrodes I1, I2 and Iz stand
where the other 8 have PO3, PO4 and FT9, and the signals fit these names (median
correlation with Oz 0.91 for Iz and 0.23 for FT9), while the paper reports PO3
and PO4 in all patients and uses PO4 in its five-channel classifier (major). The
deceased were recorded earlier (area under the curve 0.78 for the date alone) and
for longer (0.65), which could help a classifier separate the groups. The README
says the dataset contains age-matched healthy controls, but there are none. All
63 EEG channels of all 94 recordings have the status good, though four recordings
have channels with a standard deviation above 1 mV, 57 of the 59 channels the
paper keeps in sub-PD1861 (all minor). The analysis code the paper promises on
the lab's site and OpenNeuro was in neither on 2026-12-26. In the paper, the
lowest single-channel accuracy is 93.33% in the Results and 93.182% in Table A1,
and only the second is possible with 44 patients; P6 has 100% in the Results and
95.455% in Table A1; and the class is called death within three years, though the
median time to death of the 22 deceased is 45 months. Questions are put to the
paper's authors: which patients form the 44 and the training 30, which two
minutes were used, the steps of the search and the accuracy maximized in
training, whether the tested patient was left out of both hyperplanes and how
this was done in the truncation analysis, what FASTER and pop_rejchan removed and
whether any other filter or re-referencing was applied, and which electrodes are
the paper's PO3 and PO4 in the 86 recordings.

The author's points on the protocol: listing the id of every file read in the
header is impractical for 94 recordings, and a cell after loading prints them for
the recordings and `participants.tsv` only; it does not say whether random draws
that the criterion prescribes count as an assumption, and they were recorded as
deviations only; a claim whose readings span two notebooks does not fit the
single `notebook` field, so the record names the main one and the notes the
other; conclusions need the numbers first, so text edits force a full re-run, and
the hour-long run was done twice; exact filtering of the wide search grid would
take about three hours, so its extra bands were computed from the signal's
spectrum and 60 of them compared with exact filtering; with each vector's own
mean removed the paper's FC5 setting has no defined index, so that variant uses
four channels; and the optional variant that chooses the five channels again on
each training set was not run.
E
cat > summaries/jamshidi-2025-01.md <<'E'
The paper's central finding, that resting EEG separates Parkinson's patients who later died from those still living, did not hold up in this data. Single-channel classification with the paper's LEAPD method was near-perfect in the paper, but here it did no better than with randomly assigned groups. The five-channel classifier, tested on patients left out of training, reached 52.7% accuracy against the reported 83%. The most likely reason is that neither the paper nor the dataset says which patients formed the balanced and training sets, so random selections were used. The other main finding, that a higher LEAPD index goes with a shorter time to death, could not be tested, because the dataset gives no survival times.
E
wc -w summaries/jamshidi-2025-01.md; awk 'length>81' docs/pilot-notes/jamshidi-2025-01.md; grep -niE "rather|—|–|\*\*" docs/pilot-notes/jamshidi-2025-01.md summaries/jamshidi-2025-01.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/jamshidi-2025-01.md
?? docs/pilot-notes/jamshidi-2025-01.md
?? summaries/jamshidi-2025-01.md
```

**Agent calls Bash**

```bash
sed -i "s/^the code of the group's 2020 LEAPD paper was read/the code of the earlier 2020 LEAPD paper was read/" docs/pilot-notes/jamshidi-2025-01.md; cat docs/pilot-notes/jamshidi-2025-01.md | sed -n 24,30p
```

```
left open (O1 to O7), among them which patients form the 44 and the training 30,
the steps of the search grid and the two minutes used; results are medians over
random draws of patients. The lowest of 59 channels has a leave-one-out accuracy
of 75.0% against 93.182%, and no channel is at 100% in the median draw, where
the paper has 39. The search takes the best of 21,600 settings on the same 44
patients, and groups drawn without regard to the label reach the same median
channel, 79.5%. With the reported settings FCz gives 47.7 to 52.3% and P5 50.0%
```

**Agent calls Bash**

```bash
sed -n 5,24p docs/pilot-notes/jamshidi-2025-01.md; git status --short docs summaries attempts claims entries
```

```
`fig1f-truncation-top5`, `oos-five-channel-accuracy` and
`fig2cd-oos-five-channel-auc`, rest on an assumption, that electrodes are taken
by their place in the file, so that PO4 is the electrode named I2 in 86 of 94
recordings; all three come out the same without PO4. Both verification rounds
agreed with all 16 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version 1.0.0. The paper, Jamshidi et al., "Linear
predictive coding electroencephalography algorithms predict mortality in
Parkinson's disease" (doi:10.1016/j.prdoa.2025.100409), applies LEAPD, which
compares the linear predictive coding coefficients of a resting EEG channel with
a hyperplane for each group, to 94 patients with Parkinson's disease, 72 living
and 22 deceased at chart review, and reports near-perfect leave-one-out
classification at single channels in a balanced set of 44, performance that
holds as the recordings are shortened, 83% accuracy (AUC 0.80) out of sample
with five channels, and an index that correlates with the time from EEG to
death. The classification claims could be tested; the three on clinical
differences between the groups and the five on the correlation with time to
death could not. The claims were written from the published article and its three
supplementary files, without the figures. The paper's own code was not found, so
the code of the earlier 2020 LEAPD paper was read for details, and seven are
left open (O1 to O7), among them which patients form the 44 and the training 30,
[... 2 more lines not kept]
```

**Agent**

# jamshidi-2025, Jamshidi et al. 2025

No claim reproduced on the dataset and none partially, with eight not reproduced and eight blocked, all eight for missing data. Three outcomes, `fig1f-truncation-top5`, `oos-five-channel-accuracy` and `fig2cd-oos-five-channel-auc`, rest on an assumption, that electrodes are taken by their place in the file, so that PO4 is the electrode named I2 in 86 of 94 recordings; all three come out the same without PO4. Both verification rounds agreed with all 16 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Jamshidi et al., "Linear predictive coding electroencephalography algorithms predict mortality in Parkinson's disease" (doi:10.1016/j.prdoa.2025.100409), applies LEAPD, which compares the linear predictive coding coefficients of a resting EEG channel with a hyperplane for each group, to 94 patients with Parkinson's disease, 72 living and 22 deceased at chart review, and reports near-perfect leave-one-out classification at single channels in a balanced set of 44, performance that holds as the recordings are shortened, 83% accuracy (AUC 0.80) out of sample with five channels, and an index that correlates with the time from EEG to death. The classification claims could be tested; the three on clinical differences between the groups and the five on the correlation with time to death could not. The claims were written from the published article and its three supplementary files, without the figures. The paper's own code was not found, so the code of the earlier 2020 LEAPD paper was read for details, and seven are left open (O1 to O7), among them which patients form the 44 and the training 30, the steps of the search grid and the two minutes used; results are medians over random draws of patients. The lowest of 59 channels has a leave-one-out accuracy of 75.0% against 93.182%, and no channel is at 100% in the median draw, where the paper has 39. The search takes the best of 21,600 settings on the same 44 patients, and groups drawn without regard to the label reach the same median channel, 79.5%. With the reported settings FCz gives 47.7 to 52.3% and P5 50.0% over the four recording lengths, against 100% for both at full length, and the area for P5 is 0.47 to 0.50. The five-channel classifier gives 52.7% and an area of 0.57 out of sample with settings searched on each training set, and 49.0% and 0.49 with the reported ones. A few single splits do reach the paper's area of 0.80 (2 of 100 with searched settings), so one particular selection of patients cannot be excluded. The classifier separates simulated groups at 100%. Round 1 found that the wide search grid, run by a shortcut for the filter, had its lowest channel one patient short of the bound (81.8% against 83.9%), that no run without PO4 was shown, that the spread over tied settings was incomplete and that only one reading of the filter had been run; in reply these runs were added, and groups drawn without regard to the label also gave 81.8% on the wide grid. The author also found that the record quoted out-of-sample values from an earlier run on another type of processor, which were corrected. Round 2 found that the Summary's sentence that no draw came near the paper's values was false for the out-of-sample claims, which was corrected, and in reply 8 channels were filtered exactly in all 5,040 bands of the wide grid, which puts its lowest channel at no more than 81.8% in the median draw. The first submitted run took 38 and 23 minutes for its two notebooks, and the run after round 1 took 39, 32 and 41 minutes for three. The full run of the second revision did not complete: it hit a 2-hour limit on a single command, and the main notebook failed in it on a naming clash, since fixed, and passed when run separately. The new notebook, `wide_grid_exact.ipynb`, had run once in full as a script but not yet as a notebook when the author finished; no outcome depends on it.

The dataset holds only the living or deceased label, with no age, sex, disease duration, Hoehn-Yahr stage, UPDRS III, LEDD, MoCA or days from EEG to death, as its README says, which blocks eight claims (major). It does not mark which 22 living patients form the balanced 44, which 30 patients form the training set, or which two minutes of recordings of 121 to 343 s were analysed, and every classification result of the paper rests on these choices (major). In 86 of the 94 recordings, 17 of the 22 deceased among them, electrodes I1, I2 and Iz stand where the other 8 have PO3, PO4 and FT9, and the signals fit these names (median correlation with Oz 0.91 for Iz and 0.23 for FT9), while the paper reports PO3 and PO4 in all patients and uses PO4 in its five-channel classifier (major). The deceased were recorded earlier (area under the curve 0.78 for the date alone) and for longer (0.65), which could help a classifier separate the groups. The README says the dataset contains age-matched healthy controls, but there are none. All 63 EEG channels of all 94 recordings have the status good, though four recordings have channels with a standard deviation above 1 mV, 57 of the 59 channels the paper keeps in sub-PD1861 (all minor). The analysis code the paper promises on the lab's site and OpenNeuro was in neither on 2026-12-26. In the paper, the lowest single-channel accuracy is 93.33% in the Results and 93.182% in Table A1, and only the second is possible with 44 patients; P6 has 100% in the Results and 95.455% in Table A1; and the class is called death within three years, though the median time to death of the 22 deceased is 45 months. Questions are put to the paper's authors: which patients form the 44 and the training 30, which two minutes were used, the steps of the search and the accuracy maximized in training, whether the tested patient was left out of both hyperplanes and how this was done in the truncation analysis, what FASTER and pop_rejchan removed and whether any other filter or re-referencing was applied, and which electrodes are the paper's PO3 and PO4 in the 86 recordings.

The author's points on the protocol: listing the id of every file read in the header is impractical for 94 recordings, and a cell after loading prints them for the recordings and `participants.tsv` only; it does not say whether random draws that the criterion prescribes count as an assumption, and they were recorded as deviations only; a claim whose readings span two notebooks does not fit the single `notebook` field, so the record names the main one and the notes the other; conclusions need the numbers first, so text edits force a full re-run, and the hour-long run was done twice; exact filtering of the wide search grid would take about three hours, so its extra bands were computed from the signal's spectrum and 60 of them compared with exact filtering; with each vector's own mean removed the paper's FC5 setting has no defined index, so that variant uses four channels; and the optional variant that chooses the five channels again on each training set was not run.

---

The paper's central finding, that resting EEG separates Parkinson's patients who later died from those still living, did not hold up in this data. Single-channel classification with the paper's LEAPD method was near-perfect in the paper, but here it did no better than with randomly assigned groups. The five-channel classifier, tested on patients left out of training, reached 52.7% accuracy against the reported 83%. The most likely reason is that neither the paper nor the dataset says which patients formed the balanced and training sets, so random selections were used. The other main finding, that a higher LEAPD index goes with a shorter time to death, could not be tested, because the dataset gives no survival times.

---

Two things to know that are not in the files:
- **Conversion field:** `targets/dandisets.json` has no entry for ds007020. I used the one in `targets/openneuro.json`, whose `catalystneuro` field is empty, so the notes do not open with the conversion sentence.
- **Left out of the notes:** the author's report raises a possible de-identification concern about the recording dates and suggests taking it up privately with the data owner. That is for you to decide.

## End of run

12 turns, 1 minutes, $0.96 at API prices, result: success.
