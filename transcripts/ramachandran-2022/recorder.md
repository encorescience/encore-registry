# ramachandran-2022 · recorder · run 48477720085

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py ramachandran-2022; ls transcripts/ramachandran-2022/; ls summaries | head; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [000173](https://dandiarchive.org/dandiset/000173) | [Ramachandran et al. 2022](https://doi.org/10.1088/1741-2552/ac889f) | 8 | 4 | 4 | 7 | [`ramachandran-2022`](entries/ramachandran-2022) |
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
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md; cat docs/pilot-notes/knierim-2000-02.md | head -3; grep -n "^|" README.md | head -3; ls docs/pilot-notes | grep -- -02; cat summaries/amjad-2025-02.md
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/bxsg6azno.txt

Preview (first 2KB):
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
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/bxsg6azno.txt"
}
```

```
1	# adams-2017, Adams et al. 2017
2	
3	Three claims reproduced on the dataset and seven not reproduced; the four
4	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
5	`with_inputs`) are counted apart, with one reproduced and three not
6	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
7	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
8	`table3-analysis-subset`, that a PD participant with an empty Impact field
9	counts as Mild, and `individual-features-unreliable` and
10	`under-400-words-sufficient`, on the readings and cleaning used where the
11	criterion fixes only the evaluation scheme. The first verification round
12	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
13	the record had not reproduced; the author took it. The second round agreed
14	with all 15, and nothing was proposed after it, so there was no third round.
15	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
16	detection of early Parkinson's Disease using multiple characteristics of
17	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
18	time and latency features from keystrokes that 217 people with and without
19	PD logged at home with the Tappy app, passes them through LDA and an
20	ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
head -n 1 docs/pilot-notes/*-02.md | grep "^#" | head -20; ls docs/pilot-notes | grep ramachandran; ls summaries | grep ramach; ls attempts | grep ramach
```

```
# amjad-2025, Amjad et al. 2025, second attempt
# asari-2009, Asari et al. 2009, second attempt
# calvigioni-2023, Calvigioni et al. 2023, second attempt
# 001933 again, Chen et al. 2026, under pilot-7 (2026-10-15)
# choi-2025, Choi et al. 2025, second attempt
# 000138, Churchland et al. 2010
# churchland-2012, Churchland et al. 2012, second attempt
# 000006, Economo et al. 2018, second attempt
# 001785, Fujimoto et al. 2026
# crcns-pfc-2, Fujisawa et al. 2008
# gao-2018, Gao et al. 2018, second attempt
# 000946, Gao et al. 2025
# 000336, Gillon et al. 2023
# 000061, Girardeau et al. 2017, second attempt
# grosmark-2016, Grosmark et al. 2016, second attempt
# huszar-2022, Huszar et al. 2022, second attempt
# 001347, Kauvar et al. 2025
# kim-2022, Kim et al. 2022 (second attempt)
# 000632, Kim et al. 2023
# 001754 again, on the fixed draft (2026-10-15)
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/amjad-2025-02.md; cat attempts/ramachandran-2022-02.yaml; grep -n -A12 '"000173"' targets/dandisets.json
```

```
<persisted-output>
Output too large (82.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/b7l08zeno.txt

Preview (first 2KB):
# amjad-2025, Amjad et al. 2025, second attempt

Seven claims reproduced, one partially, one not reproduced and four blocked,
three for missing data and one as `metadata_insufficient`, plus one claim
linking the dandiset to the paper's Zenodo deposit, reproduced (trial lists
agree for 99.82 to 100% of trials); both verification rounds agreed with
every outcome, so there was no third round. It pins version 0.261120.1306,
published after the first attempt with fixes to the problems that attempt
found. The paper describes microinvasive probes (s-µIPs) for recording
dopamine by FSCV and electrical activity in monkeys; the recording
parameters, the beta power and burst claims, the dopamine reward effect and
the isolation of a sorted unit reproduce, the FSCV waveform partially (its
lowest potential is -0.347 V against -0.4 V), and the redox peaks of Figure
3A do not: on the raw current the falling-sweep minimum is at 0.897 V and
the mean voltammogram is flat within noise. The insertion yields, the
recording duration after implant, the second dopamine channel of Figure 3A
[... 14 more lines not kept]
```

**Agent**

I've read the five most recent notes and a second-attempt example. Next I'm reading the attempt record, the claims and the reports.

**Agent calls Bash**

```bash
cat attempts/ramachandran-2022-02.yaml; grep -n -B2 -A14 '000173' targets/dandisets.json
```

```
<persisted-output>
Output too large (78KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/byvdwueps.txt

Preview (first 2KB):
schema_version: 3
id: ramachandran-2022-02
datasets:
- archive: dandi
  id: '000173'
  version: 0.220927.0404
  doi: 10.48324/dandi.000173/0.220927.0404
  relation: primary
paper: doi:10.1088/1741-2552/ac889f
date: '2026-12-10'
entry: ramachandran-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/byvdwueps.txt"
}
```

```
1	schema_version: 3
2	id: ramachandran-2022-02
3	datasets:
4	- archive: dandi
5	  id: '000173'
6	  version: 0.220927.0404
7	  doi: 10.48324/dandi.000173/0.220927.0404
8	  relation: primary
9	paper: doi:10.1088/1741-2552/ac889f
10	date: '2026-12-10'
11	entry: ramachandran-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 686 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/13d50071-e6fa-4bcc-bffb-e53eae93971a/tool-results/byvdwueps.txt",
 "offset": 707
}
```

```
707	    reason: 'Reading (b), S1_10, 5-min bins, E1: fraction lasting to the end 0.508, median of the others 10 min. Only
708	      6 of 48 combinations meet the full criterion. Under reading (a), the 50 Hz sessions, none reach even the partial
709	      range. The same NaN-dropping as in fig3c applies. It asked for per-session durations with session IDs and post-block
710	      lengths, to see how ''to the end'' depends on truncated blocks.'
711	    response: 'Sessions failing a lock check (G1) are now left out of the main analysis; this drops BH243_100sham, BH272_75sham
712	      and BH301_100sham (ultrasound) and BH270_75sham (sham, replaced by the rat''s next copy). A case''s series now
713	      ends at its first bin outside the block. Added the per-case table with post-block lengths: 8 of the cases lasting
714	      to the end are in post blocks shorter than 55 min, and without those sessions the fraction is 0.444, inside the
715	      partial band only; this is in the notes and the deviations. Main reading 0.509, median 10 min. No change of outcome.'
716	  - claim: fig4fh-few-neurons-drive-changes
717	    agrees: true
718	    outcome: reproduced
719	    reason: 'Under S3 there are hub sessions with more than half of the significant pairs at 100 Hz (4) and at 50 Hz
720	      (1). If ''in those sessions'' means every hub session, it fails: two of three 50 Hz hub sessions are at 0.44 and
721	      0.36. Sham also has hubs (3/22). The criterion needs one stated reading.'
722	    response: 'Sessions failing a lock check (G1) are now left out of the main analysis; this drops BH243_100sham, BH272_75sham
723	      and BH301_100sham (ultrasound) and BH270_75sham (sham, replaced by the rat''s next copy). Both readings are now
724	      printed and named: R1 (at least one hub session of each SRF holds) is adopted, since the paper shows Figures 4F
725	      to 4H as characteristic sessions, and recorded as an assumption; R2 (every hub session) fails at 50 Hz. Under S3,
7
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A25 '"dandiset": "000173"' targets/dandisets.json | sed -n 15,30p; grep -n "| Dandiset\|^| ---\|Reproduced" README.md | head -3; wc -w transcripts/ramachandran-2022/*-report.md; cat claims/ramachandran-2022.yaml | head -80
```

```
1509-   "papers": [
1510-    {
1511-     "doi": "10.1088/1741-2552/ac889f",
1512-     "title": "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex",
1513-     "relation": "IsDescribedBy",
1514-     "resource_type": null,
1515-     "preprint": false,
1516-     "source": "description"
1517-    }
1518-   ],
1519-   "catalystneuro": []
1520-  },
  941 transcripts/ramachandran-2022/author-report.md
  641 transcripts/ramachandran-2022/author-revise-1-report.md
  621 transcripts/ramachandran-2022/author-revise-2-report.md
  478 transcripts/ramachandran-2022/claims-check-report.md
  663 transcripts/ramachandran-2022/claims-report.md
  587 transcripts/ramachandran-2022/reconcile-report.md
 1689 transcripts/ramachandran-2022/verifier-1-report.md
 1248 transcripts/ramachandran-2022/verifier-2-report.md
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/ramachandran-2022; cat author-report.md author-revise-1-report.md author-revise-2-report.md reconcile-report.md
```

```
I've written the entry at `entries/ramachandran-2022/` and the record at `attempts/ramachandran-2022-02.yaml`, and built the handover. `entry.py check` reports 0 errors, and the notebook runs clean from a fresh environment in 89 s. Nothing is committed. I did not see any earlier attempt on this paper.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig3a-psth-shape | not reproduced: burst, trough and second wave are there, but the trough never drops to baseline |
| fig3b-ultrasound-increase-vs-sham | reproduced |
| fig3b-sham-no-increase | reproduced |
| fig3b-10hz-highest | not reproduced: 10 Hz is highest but not significantly above 75 or 125 Hz |
| fig3b-75hz-least | not reproduced: 50 Hz has the least change |
| fig3b-control | blocked (data_missing) |
| control-vs-sham-firing | blocked (data_missing) |
| fig3c-increase-duration | reproduced (median 10 min) |
| fig4a-correlation-vs-sham | not reproduced: 75 Hz does not differ from sham and 10 Hz does; it reproduces when all sessions are kept |
| fig4a-control-only-100hz | blocked (data_missing) |
| fig4a-100hz-highest | partially reproduced: above 4 of 5 groups, not significantly above 125 Hz; no control |
| fig4a-50hz-lowest | partially reproduced: all 4 testable comparisons hold; no control |
| fig4a-direction-by-srf | reproduced |
| fig4b-significant-change-ratio | reproduced |
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/ramachandran-2022; cat verifier-1-report.md verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/ramachandran-2022: No such file or directory
**A. Outcomes** (23 claims in the claims file)

| claim id | outcome | reason |
|---|---|---|
| fig3a-psth-shape | not_reproduced | At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (cell 21: at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s). So there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. |
| fig3b-ultrasound-increase-vs-sham | reproduced | Main analysis (cell 25): all five SRF means are above 0 and above sham (−0.092), with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13. |
| fig3b-sham-no-increase | reproduced | Sham mean is −0.092 and median −0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2 (cell 27). F1 flags 54% of sham units as changed, F2 flags 1.8%. |
| fig3b-10hz-highest | not_reproduced | 10 Hz has the highest mean (0.299), but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2) (cell 29). Neither branch of the criterion holds. |
| fig3b-75hz-least | not_reproduced | The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz (cell 31). In the all-sessions variant 75 Hz is not lowest either (cell 19). |
| fig3b-control | blocked (data_missing) | No session is labelled control (cell 10). Archive metadata gives `variableMeasured` = Units for all 118 assets and no control label. |
| control-vs-sham-firing | blocked (data_missing) | Same reason. |
| fig3c-increase-duration | reproduced | Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29). Both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end (cell 33). Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. |

[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- id:\|^  statement:\|^  source\|abstract\|Abstract" claims/ramachandran-2022.yaml | head -80; cat docs/pilot-notes/ramachandran-2025-01.md | head -5; grep -c . questions/ramachandran-2022.yaml
```

```
5:# JATS: Abstract, Introduction, Methods, Results, Discussion, Conclusions and figure legends. No
80:- id: fig3a-psth-shape
81:  statement: After peripheral electrical stimulation, S1HL neurons fire a burst, then fall quiet,
83:  source: Results, Spiking Response, paragraph 1; Figure 3A
93:- id: fig3b-ultrasound-increase-vs-sham
94:  statement: After ultrasound at every SRF the response to peripheral stimulation increases on
96:  source: Results, Spiking Response, paragraph 1; Figure 3B
111:- id: fig3b-sham-no-increase
112:  statement: In sham sessions the response either does not change or decreases, the decreases
114:  source: Results, Spiking Response, paragraph 1; Figure 3B
128:- id: fig3b-10hz-highest
129:  statement: The 10 Hz condition gives the largest increase in response, significantly more than
131:  source: Results, Spiking Response, paragraph 1; Figure 3B
144:- id: fig3b-75hz-least
145:  statement: Among ultrasound conditions 75 Hz gives the least change in response, and it differs
147:  source: Results, Spiking Response, paragraph 1; Figure 3B
153:- id: fig3b-control
154:  statement: The no-ultrasound control differs significantly from every ultrasound condition
156:  source: Results, Spiking Response, paragraph 1; Figure 3B
172:- id: control-vs-sham-firing
[... 56 more lines not kept]
```

**Agent**

I have everything I need. Writing the notes file now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/ramachandran-2022-02.md",
 "content": "# ramachandran-2022, Ramachandran et al. 2022, second attempt\n\nEight claims reproduced, four partially, four not reproduced and seven\nblocked, all seven for missing data. Every tested outcome rests on an\nassumption: the stimulus times, the end of ultrasound and the split of each\nfile into its ultrasound and sham sessions are recovered from the spikes, as\nthe dataset holds none of them, and sessions are kept when they have the\npaper's 120 trials and 10 min on each side and pass the lock check G1 (38\nultrasound sessions of 59 and the sham sessions of 22 rats). The first\nverification round agreed with all 23 outcomes. The second agreed with 22 and\ngave `fig4ce-correlation-duration` as partially reproduced unless some reading\nreached 0.45 to 0.55 without the post blocks shorter than 55 min; the author\nrevised both duration claims to leave those blocks out, 8 of 48 readings then\nmet the full criterion, and the outcome was kept as reproduced with the\ndisagreement recorded. Nothing was proposed after it, so there was no third\nround. It pins version 0.220927.0404; both published versions and the draft\nhold the same asset ids. The paper, Ramachandran, Niu, Yu and He,\n\"Transcranial ultrasound neuromodulation induces neuronal correlation change\nin the rat somatosensory cortex\", records units in S1HL of 30 anesthetized\nrats while the right hind limb is stimulated electrically once every 5 s,\nbefore and after 5 min of transcranial ultrasound delivered at a stimulus\nrepetition frequency (SRF) of 10, 50, 75, 100 or 125 Hz, or sham, and reports\nhow the evoked response and the pairwise correlation (STTC) of units change\nwith SRF, that a few neurons drive the correlation changes, and differences\nbetween cortical layers. The claims were written from the author manuscript\non PubMed Central without its figures; the paper cites no supplement and links\nno code. The increase in elicited spikes after ultrasound at every SRF against\nsham reproduces (mean change 0.03 to 0.30 against -0.17), though with one mean\nper session no SRF differs from sham (uncorrected p 0.11 to 0.50), and so do\nthe duration of the increase (median 15 min under E1), the sign of the\ncorrelation change by SRF, the majority of positive significant changes, the\nduration of correlation changes, the hub neurons (resting on reading S3,\nreading R1 and the single 50 Hz session BH246_50sham) and the link between\ncorrelation and firing changes (only under F1, which also marks 0.56 of sham\nunits). The trough of the average PSTH stays above baseline (lowest bin 3.2\nSDs of the baseline bins above it), 10 Hz is not significantly above 75 Hz (p\n0.17), the least firing change is at 50 Hz (0.03), not 75 Hz, and in the\ncorrelation comparison with sham 75 Hz does not differ and 10 Hz does, a\ndifference that rests on BH256_10sham (leaving it out gives p 0.86). The\nclaims that compare against the control condition are partial where the other\ncomparisons hold, or blocked, and the four layer claims of Figure 5 are\nblocked. Round 1 found no quality gate on the recovered stimulus times, STTC\nwindows that crossed into neighbouring blocks and missing bins dropped\nwherever they fell, and asked for session-level tests; in reply the lock check\nG1 was added to the selection, which drops four sessions, the windows were\nclipped, a series now ends at its first bin outside the block, and the\nsession-level tests were added, with no change of outcome. Round 2 found\nsentences the outputs did not support, on the duplicate counts, the path dates\nand which files share the sham part, which were corrected, and noted that the\n`fig3c-increase-duration` criterion takes one median over the sessions that\ngenerally end and those that last to the end; that went to a reader in\n`questions/ramachandran-2022.yaml`. The attempt was blind. The eight outcomes\nthat differ from `ramachandran-2022-01`, all blocked there, trace to one\nchoice, recovering the stimulus onsets from the stimulus lock of the spikes;\nthe earlier attempt's code could not be read for the reconciliation, as the\nrepository history is squashed into one commit. The author's analysis\nfinished about 1 h 20 min into the run, after an early layout pass of 16 min\nwas rewritten; the notebook ran in 89 s at first, with peak memory 0.7 GB,\nand 162 s after the first revision. A command to read a saved tool output\noutside the sandbox was denied, and nothing failed in the final run.\n\nEach rat's sham session is deposited in every file of that rat (critical):\nevery file holds its own ultrasound session followed by the rat's sham\nsession, each copy sorted separately, and in all 56 files of the 27 rats with\nmore than one file a stretch of the file holds spikes on the same samples as\nanother file's at a fixed lag, at least 4% of spikes in the best 10 min\nagainst at most 0.3% at chance (27 to 29% against 0.2% for BH249). Nothing in\nthe files or the identifiers says so, so an analysis that takes each file's\nsham part as a session counts most sham recordings two or three times. The\n118 assets are 59 recordings; 57 are deposited twice and BH243_100sham three\ntimes, under different asset paths with identical spike times, and only\nBH274_75sham once (major). The files hold only spike times (major): no\nperipheral stimulus times, no ultrasound times, no epochs or trials, and\nnothing that marks the two sessions of a file or where the 30 min and 60 min\nblocks begin; the ultrasound period itself is cut out and the blocks joined.\nNo end of ultrasound was found in 19 of the 118 sessions, and 17 more have\nblocks shorter than 10 min. There is no electrodes table and no unit depth or\nchannel, so the layer analysis cannot be repeated (major). No control session\nis in the dataset, where the paper reports five in three rats, and the files\nhold 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15\n(major). 56 of the 118 asset paths carry a session date that is not the\nfile's session_start_time (ses-20211103 in 55, ses-20211021 in one), and each\nrat's session_start_time is midnight on one of 30 consecutive days from\n2021-11-03 to 2021-12-02 in the order of the animal numbers, which look like\nplaceholders; the second was checked in the reconciliation from the earlier\nattempt's findings. In eight files 66 to 89 min pass between the end of\nultrasound and the start of the sham part, where the protocol gives 60, and\nnothing labels the extra minutes. In the paper, Statistical Analysis speaks of\n\"the thirty sessions analyzed\" against the 60 ultrasound sessions, a sham\nsession in each of 30 rats and five control sessions of the Setup section.\nFive questions are put to the paper's authors: which standard deviation of\nthe baseline correlation defines a significant change, which comparisons form\nthe Bonferroni family, when a firing or correlation change counts as ended,\nwhat a significant firing change or an outlier neuron is for one neuron, and\nwhether the stimulus times came from the EMG only and sessions with blocks\nshorter than 120 trials were kept.\n\nThe author's points on the protocol: it has no rule for data whose\nexperimental structure must be inferred from the recordings, which was\ninferred and marked `assumed`, defined for method choices only; criteria that\nneed a condition the dataset lacks were applied literally, giving partial at\nbest; the rule on multiple readings does not cover the author's own data\nhandling such as session selection, and the paper's 120-trial windows were\nused with the variant shown; counting each recording once does not say which\nof several separate sortings to use, and the first file in path order was\ntaken; the clock check assumes several data streams where there is only spike\ndata, and a contrast with a half-period shift was used; the older version was\nfirst compared only by paths and sizes; and the seed rules did not apply, as\nnothing in the analysis is random.\n"
}
```

```
File created successfully at: docs/pilot-notes/ramachandran-2022-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat > summaries/ramachandran-2022-02.md <<'EOF'
In this data the paper's central firing result held: after ultrasound at every stimulus repetition frequency, neurons responded more to hind-limb stimulation than after sham, though not when each session is reduced to one mean. Its correlation results held in part, with the largest rise in pairwise correlation at 100 Hz, but which frequencies differ from sham did not match. The shape of the evoked response and the ranking of firing changes across frequencies did not reproduce. The layer differences and the comparisons with no-ultrasound controls could not be tested, as the dataset holds no unit depths or control sessions. Stimulus times are also missing and were inferred from the spikes, so every tested result rests on that step.
EOF
wc -w summaries/ramachandran-2022-02.md; grep -n "—\|rather" summaries/ramachandran-2022-02.md docs/pilot-notes/ramachandran-2022-02.md; git status --short
```

```
119 summaries/ramachandran-2022-02.md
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
?? docs/pilot-notes/ramachandran-2022-02.md
?? scripts
?? summaries/ramachandran-2022-02.md
```

**Agent calls Bash**

```bash
sed -i 's/Stimulus times are also missing/Stimulus times are missing too/; s/ so every tested result rests on that step./ and every tested result rests on that step./' summaries/ramachandran-2022-02.md; sed -i 's/Stimulus times are missing too/Stimulus times are missing/' summaries/ramachandran-2022-02.md; wc -w summaries/ramachandran-2022-02.md; cat summaries/ramachandran-2022-02.md
```

```
118 summaries/ramachandran-2022-02.md
In this data the paper's central firing result held: after ultrasound at every stimulus repetition frequency, neurons responded more to hind-limb stimulation than after sham, though not when each session is reduced to one mean. Its correlation results held in part, with the largest rise in pairwise correlation at 100 Hz, but which frequencies differ from sham did not match. The shape of the evoked response and the ranking of firing changes across frequencies did not reproduce. The layer differences and the comparisons with no-ultrasound controls could not be tested, as the dataset holds no unit depths or control sessions. Stimulus times are missing and were inferred from the spikes, and every tested result rests on that step.
```

**Agent**

I added two files, `docs/pilot-notes/ramachandran-2022-02.md` and `summaries/ramachandran-2022-02.md`, and changed nothing else. Nothing is committed. The `catalystneuro` field for 000173 is empty, so the notes do not have the CatalystNeuro opening sentence.

# ramachandran-2022, Ramachandran et al. 2022, second attempt

Eight claims reproduced, four partially, four not reproduced and seven blocked, all seven for missing data. Every tested outcome rests on an assumption: the stimulus times, the end of ultrasound and the split of each file into its ultrasound and sham sessions are recovered from the spikes, as the dataset holds none of them, and sessions are kept when they have the paper's 120 trials and 10 min on each side and pass the lock check G1 (38 ultrasound sessions of 59 and the sham sessions of 22 rats). The first verification round agreed with all 23 outcomes. The second agreed with 22 and gave `fig4ce-correlation-duration` as partially reproduced unless some reading reached 0.45 to 0.55 without the post blocks shorter than 55 min; the author revised both duration claims to leave those blocks out, 8 of 48 readings then met the full criterion, and the outcome was kept as reproduced with the disagreement recorded. Nothing was proposed after it, so there was no third round. It pins version 0.220927.0404; both published versions and the draft hold the same asset ids. The paper, Ramachandran, Niu, Yu and He, "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex", records units in S1HL of 30 anesthetized rats while the right hind limb is stimulated electrically once every 5 s, before and after 5 min of transcranial ultrasound delivered at a stimulus repetition frequency (SRF) of 10, 50, 75, 100 or 125 Hz, or sham, and reports how the evoked response and the pairwise correlation (STTC) of units change with SRF, that a few neurons drive the correlation changes, and differences between cortical layers. The claims were written from the author manuscript on PubMed Central without its figures; the paper cites no supplement and links no code. The increase in elicited spikes after ultrasound at every SRF against sham reproduces (mean change 0.03 to 0.30 against -0.17), though with one mean per session no SRF differs from sham (uncorrected p 0.11 to 0.50), and so do the duration of the increase (median 15 min under E1), the sign of the correlation change by SRF, the majority of positive significant changes, the duration of correlation changes, the hub neurons (resting on reading S3, reading R1 and the single 50 Hz session BH246_50sham) and the link between correlation and firing changes (only under F1, which also marks 0.56 of sham units). The trough of the average PSTH stays above baseline (lowest bin 3.2 SDs of the baseline bins above it), 10 Hz is not significantly above 75 Hz (p 0.17), the least firing change is at 50 Hz (0.03), not 75 Hz, and in the correlation comparison with sham 75 Hz does not differ and 10 Hz does, a difference that rests on BH256_10sham (leaving it out gives p 0.86). The claims that compare against the control condition are partial where the other comparisons hold, or blocked, and the four layer claims of Figure 5 are blocked. Round 1 found no quality gate on the recovered stimulus times, STTC windows that crossed into neighbouring blocks and missing bins dropped wherever they fell, and asked for session-level tests; in reply the lock check G1 was added to the selection, which drops four sessions, the windows were clipped, a series now ends at its first bin outside the block, and the session-level tests were added, with no change of outcome. Round 2 found sentences the outputs did not support, on the duplicate counts, the path dates and which files share the sham part, which were corrected, and noted that the `fig3c-increase-duration` criterion takes one median over the sessions that generally end and those that last to the end; that went to a reader in `questions/ramachandran-2022.yaml`. The attempt was blind. The eight outcomes that differ from `ramachandran-2022-01`, all blocked there, trace to one choice, recovering the stimulus onsets from the stimulus lock of the spikes; the earlier attempt's code could not be read for the reconciliation, as the repository history is squashed into one commit. The author's analysis finished about 1 h 20 min into the run, after an early layout pass of 16 min was rewritten; the notebook ran in 89 s at first, with peak memory 0.7 GB, and 162 s after the first revision. A command to read a saved tool output outside the sandbox was denied, and nothing failed in the final run.

Each rat's sham session is deposited in every file of that rat (critical): every file holds its own ultrasound session followed by the rat's sham session, each copy sorted separately, and in all 56 files of the 27 rats with more than one file a stretch of the file holds spikes on the same samples as another file's at a fixed lag, at least 4% of spikes in the best 10 min against at most 0.3% at chance (27 to 29% against 0.2% for BH249). Nothing in the files or the identifiers says so, so an analysis that takes each file's sham part as a session counts most sham recordings two or three times. The 118 assets are 59 recordings; 57 are deposited twice and BH243_100sham three times, under different asset paths with identical spike times, and only BH274_75sham once (major). The files hold only spike times (major): no peripheral stimulus times, no ultrasound times, no epochs or trials, and nothing that marks the two sessions of a file or where the 30 min and 60 min blocks begin; the ultrasound period itself is cut out and the blocks joined. No end of ultrasound was found in 19 of the 118 sessions, and 17 more have blocks shorter than 10 min. There is no electrodes table and no unit depth or channel, so the layer analysis cannot be repeated (major). No control session is in the dataset, where the paper reports five in three rats, and the files hold 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15 (major). 56 of the 118 asset paths carry a session date that is not the file's session_start_time (ses-20211103 in 55, ses-20211021 in one), and each rat's session_start_time is midnight on one of 30 consecutive days from 2021-11-03 to 2021-12-02 in the order of the animal numbers, which look like placeholders; the second was checked in the reconciliation from the earlier attempt's findings. In eight files 66 to 89 min pass between the end of ultrasound and the start of the sham part, where the protocol gives 60, and nothing labels the extra minutes. In the paper, Statistical Analysis speaks of "the thirty sessions analyzed" against the 60 ultrasound sessions, a sham session in each of 30 rats and five control sessions of the Setup section. Five questions are put to the paper's authors: which standard deviation of the baseline correlation defines a significant change, which comparisons form the Bonferroni family, when a firing or correlation change counts as ended, what a significant firing change or an outlier neuron is for one neuron, and whether the stimulus times came from the EMG only and sessions with blocks shorter than 120 trials were kept.

The author's points on the protocol: it has no rule for data whose experimental structure must be inferred from the recordings, which was inferred and marked `assumed`, defined for method choices only; criteria that need a condition the dataset lacks were applied literally, giving partial at best; the rule on multiple readings does not cover the author's own data handling such as session selection, and the paper's 120-trial windows were used with the variant shown; counting each recording once does not say which of several separate sortings to use, and the first file in path order was taken; the clock check assumes several data streams where there is only spike data, and a contrast with a half-period shift was used; the older version was first compared only by paths and sizes; and the seed rules did not apply, as nothing in the analysis is random.

---

In this data the paper's central firing result held: after ultrasound at every stimulus repetition frequency, neurons responded more to hind-limb stimulation than after sham, though not when each session is reduced to one mean. Its correlation results held in part, with the largest rise in pairwise correlation at 100 Hz, but which frequencies differ from sham did not match. The shape of the evoked response and the ranking of firing changes across frequencies did not reproduce. The layer differences and the comparisons with no-ultrasound controls could not be tested, as the dataset holds no unit depths or control sessions. Stimulus times are missing and were inferred from the spikes, and every tested result rests on that step.

## End of run

16 turns, 2 minutes, $1.10 at API prices, result: success.
