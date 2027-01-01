# cavanagh-2018 · recorder · run 53116084901

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py cavanagh-2018; ls transcripts/cavanagh-2018 summaries; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds003490' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:5000])
        for k,v in x.items():
            if 'ds003490' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/bqxlvz16e.txt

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
wc -c attempts/cavanagh-2018-01.yaml claims/cavanagh-2018.yaml transcripts/cavanagh-2018/*report.md; cat claims/cavanagh-2018.yaml
```

**Agent calls Bash**

```bash
cat attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (50.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/by1tlty7n.txt

Preview (first 2KB):
135252 attempts/cavanagh-2018-01.yaml
 51327 claims/cavanagh-2018.yaml
  5750 transcripts/cavanagh-2018/author-report.md
  2854 transcripts/cavanagh-2018/author-revise-1-report.md
  2871 transcripts/cavanagh-2018/author-revise-2-report.md
  2216 transcripts/cavanagh-2018/author-revise-3-report.md
  2558 transcripts/cavanagh-2018/claims-check-report.md
  2876 transcripts/cavanagh-2018/claims-report.md
 11959 transcripts/cavanagh-2018/verifier-1-report.md
  9244 transcripts/cavanagh-2018/verifier-2-report.md
  6783 transcripts/cavanagh-2018/verifier-3-report.md
233690 total
# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
# Data in OPENNEURO:ds003490.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
[... 15 more lines not kept]
```

```
<persisted-output>
Output too large (132.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/buv7x1jzk.txt

Preview (first 2KB):
schema_version: 3
id: cavanagh-2018-01
datasets:
- archive: openneuro
  id: ds003490
  version: 1.1.0
  doi: 10.18112/openneuro.ds003490.v1.1.0
  relation: primary
paper: doi:10.1016/j.clinph.2017.11.023
date: 2026-12-31
entry: cavanagh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/cavanagh-2018/*report.md
```

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b88xsp986.txt

Preview (first 2KB):
The reproduction attempt for Cavanagh et al. (2018) is finished. All 35 claims were tested: 23 reproduced, 8 partially reproduced, 4 not reproduced, none blocked. The final clean run and `entry.py check` pass with 0 errors, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption, because other readings of the method change it. "S" means the five seeds do not all give the same outcome.

| Claim | Outcome | |
|---|---|---|
| table1-groups-matched | reproduced | |
| target-counts-accurate (ON 100, CTL 95.8, OFF 91.7%) | partially | |
| updrs-no-medication-change | reproduced | |
| years-dx-levodopa-dose (r = 0.596) | reproduced | |
| fig1-standard-enhanced-in-pd (ON only) | partially | |
| fig1-novel-enhanced-on | reproduced | |
| fig1-topography-frontal-midline | partially | A |
| p3a-trend-larger-in-pd | reproduced | |
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/bqxlvz16e.txt"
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
[... 1360 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b88xsp986.txt"
}
```

```
1	The reproduction attempt for Cavanagh et al. (2018) is finished. All 35 claims were tested: 23 reproduced, 8 partially reproduced, 4 not reproduced, none blocked. The final clean run and `entry.py check` pass with 0 errors, and the handover package is built. Nothing is committed, and I did not verify my own work.
2	
3	## 1. Outcomes
4	
5	"A" means the outcome rests on an assumption, because other readings of the method change it. "S" means the five seeds do not all give the same outcome.
6	
7	| Claim | Outcome | |
8	|---|---|---|
9	| table1-groups-matched | reproduced | |
10	| target-counts-accurate (ON 100, CTL 95.8, OFF 91.7%) | partially | |
11	| updrs-no-medication-change | reproduced | |
12	| years-dx-levodopa-dose (r = 0.596) | reproduced | |
13	| fig1-standard-enhanced-in-pd (ON only) | partially | |
14	| fig1-novel-enhanced-on | reproduced | |
15	| fig1-topography-frontal-midline | partially | A |
16	| p3a-trend-larger-in-pd | reproduced | |
17	| p3a-highpass-1hz-reverses-trend (trend shrinks, does not reverse) | partially | |
18	| no-on-off-eeg-differences | reproduced | |
19	| fig2a-controls-habituate | **not reproduced** | |
20	| fig2a-on-sensitization (same time, opposite direction) | partially | |
[... 493 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2018.yaml"
}
```

```
1	# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
2	# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
3	# Data in OPENNEURO:ds003490.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and
6	# README text on the archive were read.
7	#
8	# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text
9	# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at
10	# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of
11	# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results
12	# are printed without p values, so the claims that rest on them have no `statistics`.
13	#
14	# Code read: the paper says "All data and code for this experiment are available on the PRED+CT
15	# website: www.predictsite.com". Tool t001 there ("PD Oddball Classification", http://bit.ly/2qs4KTF, a
16	# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:
17	# Step1_PreProcess_ODDBALL.m (epochs), APPLE_PDDys.m (artifacts), Step2_Get_Random_Effects_ERPs.m (ERPs,
18	# tertiles, wavelets), Step3_Plot_TF_n_ERPs.m (tests, topographies, correlations), Run_Thresh_1D.m and
19	# Run_Thresh_2D.m (permutation tests), Step4_Prep_For_Classification.m, Step5_Classify.m, CLASSIFY.m,
20	# Step6_Plot_Classify_Outputs.m, Step7_PCA_and_Laplace_During_Revisions.m,
[... 746 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/cavanagh-2018-01.yaml; grep -n '^[a-z]' attempts/cavanagh-2018-01.yaml
```

```
1836 attempts/cavanagh-2018-01.yaml
1:schema_version: 3
2:id: cavanagh-2018-01
3:datasets:
9:paper: doi:10.1016/j.clinph.2017.11.023
10:date: 2026-12-31
11:entry: cavanagh-2018
12:provenance:
23:outcomes:
1026:findings:
1151:verifications:
```

**Agent calls Bash**

```bash
sed -n 23,520p attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b1om9fzv8.txt

Preview (first 2KB):
outcomes:
- claim: table1-groups-matched
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:table1-groups-matched
  measured:
  - 16
  - 16
  - 69.68
  - 69.32
  notes: 16 and 16 men, 9 and 9 women; mean age 69.68 and 69.32 years, t(48) = 0.14, p = 0.89. Education
    17.24 and 16.40 years (paper 17.24 and 16.42), t = 0.98, p = 0.33. Parental education 12.92 and 11.98
    (paper 12.98 and 12.11), t(46) = 1.07, p = 0.29. MMSE t = -0.27, NAART t = -0.37, BDI t = 1.31, p
    = 0.20. The t values equal those of Table 1.
  deviations:
  - One entry of education, 16+, is read as 16.
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,1025p attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b6p5x2uw7.txt

Preview (first 2KB):
  deviations:
  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
    every second sample) in place of runica, which the paper's code calls without options. The numerical
    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
    solution for some recordings still differs between machines.
  - Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1),
    so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome.
  - Session 1 of sub-009 (ON) stops after 63 of 200 trials and has no last third of the task, so it is
    left out of analyses of change over trials (24 ON sessions, where the paper has 25). Keeping it gives
    the same outcome.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
  - The paired permutations shuffle all rows without keeping the pairs, as Run_Thresh_2D.m does; flipping
    signs within people, the standard choice, gives the same outcome.
- claim: fig3c-ctl-off-itpc-change
  outcome: reproduced
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1026,1200p attempts/cavanagh-2018-01.yaml; echo; grep -n 'round:\|^- date\|agreed\|questions' attempts/cavanagh-2018-01.yaml | tail -60
```

```
findings:
- kind: data_missing
  about: data
  severity: major
  notebook: reproduce_cavanagh_2018.ipynb
  output: finding-cut-recording
  statement: Session 1 of sub-009 (patient 810, ON medication) holds 63 of 200 sounds (44 standards, 10
    targets, 9 novels) and ends 0.8 s after the last. The paper's code (code/Step1_PreProcess_ODDBALL.m)
    merges a second file, 810_1_ODDBALLb, for this session, and that file is not in the dataset. No analysis
    of change over the task can use this session. Nothing in the README or participants.tsv says that
    it is cut.
- kind: metadata_error
  about: data
  severity: major
  notebook: reproduce_cavanagh_2018.ipynb
  output: finding-medication-label
  statement: The files disagree on which session of sub-018 (patient 820) was ON medication. participants.tsv
    and code/PDDys_4BIDS.xlsx say session 1, code/ONOFF_4Oddball.mat, which the paper's scripts read,
    says session 2. Thirteen patients ON first, as the paper states, fits the first two (13 against 12).
    If the scripts were run with this file, the paper's ON and OFF sets have this patient's sessions exchanged.
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A25 'ds003490' targets/dandisets.json | head -60; ls targets; cat summaries/README.md | head -40; for s in cavanagh-2019-01 cavanagh-2021-01 singh-2018-01; do cat summaries/$s.md; done; grep -c assumed attempts/cavanagh-2018-01.yaml; ls questions | grep cavanagh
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
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main findings on anxiety largely hold up in this data, but those on depression could not be tested. Among students with high depression scores, higher anxiety went with better learning from punishment and more theta power after it, though theta tracked poorer reward learning instead. Anxiety's link to punishment-related prediction error signals was weaker than published (0.30 against 0.43), most likely because the authors' code uses a different EEG baseline from the Methods. Depression's link to a smaller reward positivity was untestable, as the dataset lacks the questionnaire subscales behind the depression score. This group's lower learning rate for gains narrowly missed significance, depending on the model fits' starting points.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A25 'ds003490' targets/openneuro.json | head -50; python -c "
import json
d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])
print('ds003490' in json.dumps(d))"; grep -rn 'ds003490' targets | cut -c1-300 | head; sed -n 1489,1520p attempts/cavanagh-2018-01.yaml; sed -n 1766,1836p attempts/cavanagh-2018-01.yaml; grep -c 'assumed: true' attempts/cavanagh-2018-01.yaml;  grep -n 'seed_sens\|seed.*: true\|proposed' attempts/cavanagh-2018-01.yaml; grep -B12 'assumed: true' attempts/cavanagh-2018-01.yaml | grep claim; git status --short
```

```
40789:   "id": "ds003490",
40790-   "name": "EEG: 3-Stim Auditory Oddball and Rest in Parkinson's",
40791:   "url": "https://openneuro.org/datasets/ds003490/versions/1.1.0",
40792:   "doi": "10.18112/openneuro.ds003490.v1.1.0",
40793-   "published_version": "1.1.0",
40794-   "git_commit": "1c3ab705e15b37667db91f708bfe547a2e92969f",
40795-   "versions": 2,
40796-   "latest": true,
40797-   "published": "2021-01-27",
40798-   "license": "CC0",
40799-   "bids_version": "1.1.1",
40800-   "modalities": [
40801-    "eeg"
40802-   ],
40803-   "subjects": 50,
40804-   "sessions": [
40805-    "01",
40806-    "02"
40807-   ],
40808-   "tasks": [
[... 163 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b1om9fzv8.txt"
}
```

```
1	outcomes:
2	- claim: table1-groups-matched
3	  outcome: reproduced
4	  notebook: reproduce_cavanagh_2018.ipynb
5	  output: claim:table1-groups-matched
6	  measured:
7	  - 16
8	  - 16
9	  - 69.68
10	  - 69.32
11	  notes: 16 and 16 men, 9 and 9 women; mean age 69.68 and 69.32 years, t(48) = 0.14, p = 0.89. Education
12	    17.24 and 16.40 years (paper 17.24 and 16.42), t = 0.98, p = 0.33. Parental education 12.92 and 11.98
13	    (paper 12.98 and 12.11), t(46) = 1.07, p = 0.29. MMSE t = -0.27, NAART t = -0.37, BDI t = 1.31, p
14	    = 0.20. The t values equal those of Table 1.
15	  deviations:
16	  - One entry of education, 16+, is read as 16.
17	  - Parental education is missing for two people (46 degrees of freedom, where the paper has 48), and
18	    how the paper combined the two parents is not stated; their mean is used.
19	- claim: target-counts-accurate
20	  outcome: partially_reproduced
[... 479 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b60d278c-0c70-48fb-8134-c975c2d2e2f8/tool-results/b6p5x2uw7.txt"
}
```

```
1	  deviations:
2	  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
3	    every second sample) in place of runica, which the paper's code calls without options. The numerical
4	    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
5	    solution for some recordings still differs between machines.
6	  - Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1),
7	    so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome.
8	  - Session 1 of sub-009 (ON) stops after 63 of 200 trials and has no last third of the task, so it is
9	    left out of analyses of change over trials (24 ON sessions, where the paper has 25). Keeping it gives
10	    the same outcome.
11	  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
12	    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
13	  - The paired permutations shuffle all rows without keeping the pairs, as Run_Thresh_2D.m does; flipping
14	    signs within people, the standard choice, gives the same outcome.
15	- claim: fig3c-ctl-off-itpc-change
16	  outcome: reproduced
17	  notebook: reproduce_cavanagh_2018.ipynb
18	  output: claim:fig3c-ctl-off-itpc-change
19	  notes: 'Cluster from 1.5 to 3.3 Hz, 12 to 750 ms, controls higher, mass 4215, threshold 3381, p = 0.029
20	    (five seeds 0.026 to 0.031). Code''s width p = 0.018, code''s paired test p = 0.019. Template rule
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40785,40850p targets/openneuro.json | grep -n -i 'catalyst\|^  }'; mkdir -p "$TMPDIR"
cat > docs/pilot-notes/cavanagh-2018-01.md <<'E'
# cavanagh-2018, Cavanagh et al. 2018

Twenty-three claims reproduced on the dataset, eight partially and four not
reproduced; none is blocked. Sixteen outcomes rest on an assumption, most often
the rule for removing blinks, the medication label of one patient or the
amplitude as the classifier's feature, and five are marked seed sensitive. The
first verification round agreed with 32 of the 35 outcomes; it read a copy run
on another processor, where the ICA of a few recordings ended in another
solution, and gave the two claims on the OFF correlation of Figure 2C as
partially reproduced where the record had not reproduced, and
`fig6c-off-correlation-grows` as partially reproduced where it had reproduced.
The author kept all three, and the second round agreed with all 35. The author
then proposed five changes from a run on another machine, and a third round
agreed with none of them, as the executed copy did not print the numbers they
rest on; the verified outcomes stand and the proposals stay in the record as not
agreed. It pins version 1.1.0. The paper, "Diminished EEG habituation to novel
events effectively classifies Parkinson's patients" (Clinical Neurophysiology,
doi:10.1016/j.clinph.2017.11.023), records EEG in a three-stimulus auditory
oddball task from 25 people with Parkinson's disease (PD), ON and OFF
medication, and 25 matched controls, and reports that the response to novel
sounds habituates in controls and not in PD, that this change goes with years
since diagnosis OFF medication, and that a classifier on the novelty response
separates the groups with up to 82% accuracy. The claims were written from the
accepted manuscript and the authors' scripts, without the figures, so values
shown only in figures are not held to. Every claim could be tested, but the
authors picked blink components by eye, so the two automatic rules in their
script were run in place of that choice. The classifier reaches 84% for OFF
against controls with novel sounds (82 to 84% over five seeds), and novelty is
the best condition in both states, but ON (68%) and OFF (82%) differ by 14
points where the criterion allows 8.2. The habituation of the ERP does not
reproduce as worded: from the first to the last third of novel trials the
voltage at Fz tends to rise in controls (+0.86, p = 0.146) and falls ON
medication (cluster at 650 to 826 ms, p = 0.009), the opposite of the paper's
words, and only ON differs from controls in the cluster test (p = 0.031, OFF p =
0.100). `fig2b-laplacian-frontal-midline` and
`fig4c-habituation-not-one-component` are reproduced only in the sense that a
difference exists, in that opposite direction, and do not support less
habituation in PD. Phase consistency does behave as worded: it declines in
controls (p = 0.003), does not change significantly in PD, and declines more in
controls than OFF (p = 0.029). The OFF correlation with years since diagnosis is
0.39 (p = 0.054) and 0.32 without the outlier, against 0.50 and 0.43, and falls
on either side of 0.05 with the blink rule, the medication label and the
machine. `habituation-novel-only` is fragile, as the other blink rule and both
ICA restarts give a change for standards in controls. The evidence that
classifier confidence goes with years since diagnosis ON and not OFF is weak: it
holds with Spearman (ON 0.43, p = 0.033) and not with Pearson, under two of five
seeds, and the two states are not shown to differ. With a 1 Hz high-pass filter
the P3a trend goes away but does not reverse. Round 1 found that the blink rule
was weak in 25 of 75 recordings, that the direction of the change had to be
stated and that the claims on classifier confidence and on the number of
features were unstable; in reply checks with a filtered eye channel, ICA
restarts, bootstraps and further trial draws were added. Round 2 found numbers
on Figure 7 from another run than the executed copy, and the statement that
machines agree was withdrawn; round 3 found the same fault more widely, and the
text and record were rewritten from one executed copy. The cause of the
difference between machines was not found. The author asked a reader no
questions. The first full run failed after 60 minutes, because numpy was loaded
before the one-thread limit was set; the notebook then ran in 28 minutes, and in
47 minutes at the end.

The onsets of standard and target tones in the events files are triggers, and
the tones sounded 450 ms later, while novel sounds started at theirs; neither
the README nor the sidecars say so, and ERPs made from the onsets as given are
450 ms late for two of the three sounds (major). The files disagree on which
session of sub-018 was ON medication: `participants.tsv` and
`code/PDDys_4BIDS.xlsx` say session 1, and `code/ONOFF_4Oddball.mat`, which the
paper's scripts read, says session 2 (major). The first two fit the paper's 13
patients who were ON first, and six claims change outcome with the label.
Session 1 of sub-009 holds 63 of 200 sounds, as the second file that the paper's
code merges for it is not in the dataset, so it cannot be used for change over
the task, and nothing in the README or `participants.tsv` says that it is cut
(major). The other findings on the data are minor. In 10 of 75 recordings the
VEOG channel has little in common with the frontal electrodes, and whether these
people blinked little or the channel failed cannot be told. Participant 892 has
a target count of 75 for a block with 15 targets, participant 896 has none, and
the sheet does not say from which visit the patients' counts are. The task is
named Rest in every file name, although each recording also holds the oddball
task, and the types and units of all channels are n/a. In the paper, the
Methods and the code take the change over novel trials as first minus last
third, while the legend of Figure 2 says last minus first and the words of the
Results fit only that, so the words on the direction of the ERP effects may be
reversed. The features called 1 to 50 Hz run from 0 to 64.5 Hz, and about 11 of
50 per electrode are copies of lower ones. In the paper's code, the trials of a
set that was cut to size are left in shuffled order before they are split in
thirds, and with that order neither trend of Figure 6C appears; the code also
differs from the Methods in the number of PCA factors, the P3a measure, the
wavelet width, the number of permutations and the use of amplitude for power.
The questions put to the paper's authors are which blink components were removed
and whether the ICA weights could be shared, which sign Figure 2 shows, whether
the features were amplitude or power, which correlation was used with
confidence, how the difference between thirds was formed and whether the thirds
were in order of time, when patient 820 (sub-018) was ON medication, whether the
missing file of patient 810 (sub-009) can be added, and from which visit the
target counts are.

The author's points on the protocol: it does not cover labels that conflict
inside a dataset, and the best-supported file was taken as an assumption and the
other run as well; it does not cover a cut recording in a matched design, which
was used in whole-task averages and left out of analyses of change, with the
alternatives run; it does not say how seeds and readings combine, and the five
seeds were run on the main reading only; the target-count criterion has no
partial outcome, and partial was recorded as two of its three values match;
claims that share one computation, as on Figure 7, conflict with one generator
per claim, and they share that of the first; the paper's code and tables sit
inside the dataset and were treated as dataset files, not as outside inputs; it
has no rule for fewer repeats in costly variants, and the Figure 7 variants used
20 where the main reading used 50; and the handover removes conclusions but not
outcome labels, so the verifier sees the criterion's result in round 1.
E
cat > summaries/cavanagh-2018-01.md <<'E'
The paper's main findings held up only in part in this data. A classifier using EEG responses to novel sounds separated people with Parkinson's disease from controls about as well as reported (84% against 82%), and the phase consistency of those responses declined over trials in controls but not in patients. The reported habituation of the voltage response did not reproduce: it tended to rise in controls and fell in patients on medication, most likely because the paper contradicts itself on the sign of the change. Its correlation with years since diagnosis off medication narrowly missed significance, and depends on blink removal that the authors did by eye. Evidence linking classifier confidence to years since diagnosis only on medication was weak.
E
wc -w summaries/cavanagh-2018-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/cavanagh-2018-01.md summaries/cavanagh-2018-01.md; awk 'length>80' docs/pilot-notes/cavanagh-2018-01.md; git status --short docs summaries attempts entries claims
```

```
2:   "catalystneuro": []
3:  },
121 summaries/cavanagh-2018-01.md
?? docs/pilot-notes/cavanagh-2018-01.md
?? summaries/cavanagh-2018-01.md
```

**Agent**

The draft summary is 121 words, one over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/cavanagh-2018-01.md <<'E'
The paper's main findings held up only in part in this data. A classifier using EEG responses to novel sounds separated people with Parkinson's disease from controls about as well as reported (84% against 82%), and the phase consistency of those responses declined over trials in controls but not in patients. The reported habituation of the voltage response did not reproduce: it tended to rise in controls and fell in patients on medication, most likely because the paper contradicts itself on the sign of the change. Its correlation with years since diagnosis off medication narrowly missed significance, and depends on blink removal, which the authors did by eye. Classifier confidence tracked years since diagnosis only on medication, but on weak evidence.
E
wc -w summaries/cavanagh-2018-01.md; cat docs/pilot-notes/cavanagh-2018-01.md | wc
```

```
121 summaries/cavanagh-2018-01.md
    108    1380    7920
```

**Agent calls Bash**

```bash
cat > summaries/cavanagh-2018-01.md <<'E'
The paper's main findings held up only in part in this data. A classifier using EEG responses to novel sounds separated people with Parkinson's disease from controls about as well as reported (84% against 82%), and the phase consistency of those responses declined over trials in controls but not in patients. The reported habituation of the voltage response did not reproduce: it tended to rise in controls and fell in patients on medication, most likely because the paper contradicts itself on the sign of the change. Its correlation with years since diagnosis off medication narrowly missed significance, and depends on blink removal, which the authors did by eye. Classifier confidence tracked disease duration only on medication, but the evidence is weak.
E
sed -i 's/ in this data\. A classifier/ here. A classifier/' summaries/cavanagh-2018-01.md
wc -w summaries/cavanagh-2018-01.md; cat summaries/cavanagh-2018-01.md
```

```
119 summaries/cavanagh-2018-01.md
The paper's main findings held up only in part here. A classifier using EEG responses to novel sounds separated people with Parkinson's disease from controls about as well as reported (84% against 82%), and the phase consistency of those responses declined over trials in controls but not in patients. The reported habituation of the voltage response did not reproduce: it tended to rise in controls and fell in patients on medication, most likely because the paper contradicts itself on the sign of the change. Its correlation with years since diagnosis off medication narrowly missed significance, and depends on blink removal, which the authors did by eye. Classifier confidence tracked disease duration only on medication, but the evidence is weak.
```

**Agent**

# cavanagh-2018, Cavanagh et al. 2018

Twenty-three claims reproduced on the dataset, eight partially and four not reproduced; none is blocked. Sixteen outcomes rest on an assumption, most often the rule for removing blinks, the medication label of one patient or the amplitude as the classifier's feature, and five are marked seed sensitive. The first verification round agreed with 32 of the 35 outcomes; it read a copy run on another processor, where the ICA of a few recordings ended in another solution, and gave the two claims on the OFF correlation of Figure 2C as partially reproduced where the record had not reproduced, and `fig6c-off-correlation-grows` as partially reproduced where it had reproduced. The author kept all three, and the second round agreed with all 35. The author then proposed five changes from a run on another machine, and a third round agreed with none of them, as the executed copy did not print the numbers they rest on; the verified outcomes stand and the proposals stay in the record as not agreed. It pins version 1.1.0. The paper, "Diminished EEG habituation to novel events effectively classifies Parkinson's patients" (Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023), records EEG in a three-stimulus auditory oddball task from 25 people with Parkinson's disease (PD), ON and OFF medication, and 25 matched controls, and reports that the response to novel sounds habituates in controls and not in PD, that this change goes with years since diagnosis OFF medication, and that a classifier on the novelty response separates the groups with up to 82% accuracy. The claims were written from the accepted manuscript and the authors' scripts, without the figures, so values shown only in figures are not held to. Every claim could be tested, but the authors picked blink components by eye, so the two automatic rules in their script were run in place of that choice. The classifier reaches 84% for OFF against controls with novel sounds (82 to 84% over five seeds), and novelty is the best condition in both states, but ON (68%) and OFF (82%) differ by 14 points where the criterion allows 8.2. The habituation of the ERP does not reproduce as worded: from the first to the last third of novel trials the voltage at Fz tends to rise in controls (+0.86, p = 0.146) and falls ON medication (cluster at 650 to 826 ms, p = 0.009), the opposite of the paper's words, and only ON differs from controls in the cluster test (p = 0.031, OFF p = 0.100). `fig2b-laplacian-frontal-midline` and `fig4c-habituation-not-one-component` are reproduced only in the sense that a difference exists, in that opposite direction, and do not support less habituation in PD. Phase consistency does behave as worded: it declines in controls (p = 0.003), does not change significantly in PD, and declines more in controls than OFF (p = 0.029). The OFF correlation with years since diagnosis is 0.39 (p = 0.054) and 0.32 without the outlier, against 0.50 and 0.43, and falls on either side of 0.05 with the blink rule, the medication label and the machine. `habituation-novel-only` is fragile, as the other blink rule and both ICA restarts give a change for standards in controls. The evidence that classifier confidence goes with years since diagnosis ON and not OFF is weak: it holds with Spearman (ON 0.43, p = 0.033) and not with Pearson, under two of five seeds, and the two states are not shown to differ. With a 1 Hz high-pass filter the P3a trend goes away but does not reverse. Round 1 found that the blink rule was weak in 25 of 75 recordings, that the direction of the change had to be stated and that the claims on classifier confidence and on the number of features were unstable; in reply checks with a filtered eye channel, ICA restarts, bootstraps and further trial draws were added. Round 2 found numbers on Figure 7 from another run than the executed copy, and the statement that machines agree was withdrawn; round 3 found the same fault more widely, and the text and record were rewritten from one executed copy. The cause of the difference between machines was not found. The author asked a reader no questions. The first full run failed after 60 minutes, because numpy was loaded before the one-thread limit was set; the notebook then ran in 28 minutes, and in 47 minutes at the end.

The onsets of standard and target tones in the events files are triggers, and the tones sounded 450 ms later, while novel sounds started at theirs; neither the README nor the sidecars say so, and ERPs made from the onsets as given are 450 ms late for two of the three sounds (major). The files disagree on which session of sub-018 was ON medication: `participants.tsv` and `code/PDDys_4BIDS.xlsx` say session 1, and `code/ONOFF_4Oddball.mat`, which the paper's scripts read, says session 2 (major). The first two fit the paper's 13 patients who were ON first, and six claims change outcome with the label. Session 1 of sub-009 holds 63 of 200 sounds, as the second file that the paper's code merges for it is not in the dataset, so it cannot be used for change over the task, and nothing in the README or `participants.tsv` says that it is cut (major). The other findings on the data are minor. In 10 of 75 recordings the VEOG channel has little in common with the frontal electrodes, and whether these people blinked little or the channel failed cannot be told. Participant 892 has a target count of 75 for a block with 15 targets, participant 896 has none, and the sheet does not say from which visit the patients' counts are. The task is named Rest in every file name, although each recording also holds the oddball task, and the types and units of all channels are n/a. In the paper, the Methods and the code take the change over novel trials as first minus last third, while the legend of Figure 2 says last minus first and the words of the Results fit only that, so the words on the direction of the ERP effects may be reversed. The features called 1 to 50 Hz run from 0 to 64.5 Hz, and about 11 of 50 per electrode are copies of lower ones. In the paper's code, the trials of a set that was cut to size are left in shuffled order before they are split in thirds, and with that order neither trend of Figure 6C appears; the code also differs from the Methods in the number of PCA factors, the P3a measure, the wavelet width, the number of permutations and the use of amplitude for power. The questions put to the paper's authors are which blink components were removed and whether the ICA weights could be shared, which sign Figure 2 shows, whether the features were amplitude or power, which correlation was used with confidence, how the difference between thirds was formed and whether the thirds were in order of time, when patient 820 (sub-018) was ON medication, whether the missing file of patient 810 (sub-009) can be added, and from which visit the target counts are.

The author's points on the protocol: it does not cover labels that conflict inside a dataset, and the best-supported file was taken as an assumption and the other run as well; it does not cover a cut recording in a matched design, which was used in whole-task averages and left out of analyses of change, with the alternatives run; it does not say how seeds and readings combine, and the five seeds were run on the main reading only; the target-count criterion has no partial outcome, and partial was recorded as two of its three values match; claims that share one computation, as on Figure 7, conflict with one generator per claim, and they share that of the first; the paper's code and tables sit inside the dataset and were treated as dataset files, not as outside inputs; it has no rule for fewer repeats in costly variants, and the Figure 7 variants used 20 where the main reading used 50; and the handover removes conclusions but not outcome labels, so the verifier sees the criterion's result in round 1.

---

The paper's main findings held up only in part here. A classifier using EEG responses to novel sounds separated people with Parkinson's disease from controls about as well as reported (84% against 82%), and the phase consistency of those responses declined over trials in controls but not in patients. The reported habituation of the voltage response did not reproduce: it tended to rise in controls and fell in patients on medication, most likely because the paper contradicts itself on the sign of the change. Its correlation with years since diagnosis off medication narrowly missed significance, and depends on blink removal, which the authors did by eye. Classifier confidence tracked disease duration only on medication, but the evidence is weak.

---

`targets/dandisets.json` has no entry for ds003490. I used its entry in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes do not mention a conversion.

## End of run

19 turns, 1 minutes, $1.39 at API prices, result: success.
