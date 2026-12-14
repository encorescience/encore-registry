# huang-2017 · recorder · run 49205950015

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py huang-2017; ls transcripts/huang-2017/; cat attempts/huang-2017-01.yaml claims/huang-2017.yaml
```

```
<persisted-output>
Output too large (83.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/bx4xscu07.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:tes-1](http://crcns.org/data-sets/methods/tes-1) | [Huang et al. 2017](https://doi.org/10.7554/elife.18834) | 3 | 1 | 0 | 21 | [`huang-2017`](entries/huang-2017) |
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
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md; do echo "=== $f"; cat $f; done; cat attempts/huang-2017-01.yaml
```

```
<persisted-output>
Output too large (78.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/bhn0rns6s.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/bhn0rns6s.txt"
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
[... 831 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/bhn0rns6s.txt",
 "offset": 852
}
```

```
852	  - claim: fig3c-stability
853	    agrees: true
854	    outcome: blocked
855	    reason: 'Same as above: there are no per-session values.'
856	    response: No change. A cell of its own (finding-missing-data) now lists what the data set holds.
857	  - claim: voltage-correlation
858	    agrees: true
859	    outcome: blocked
860	    reason: 'It needs the optimized conductivities, which were not run. The reason given is the run-time budget,
861	      not the size of the data (problem 5). Problem 5: fourteen claims are blocked as too_large because of run time,
862	      not data size; the notebook''s own figure (89 evaluations in 4.5 min at 2 mm for P03) implies a coarse search
863	      over 13 montages takes a few hours; the blocking is a budget choice and should be recorded as other: run time.'
864	    response: 'Kept as too_large. The protocol uses too_large for a computation whose estimate is over the notebook
865	      limit or the time left (Author, step 3, Develop on a subset), which is the case here: the notes and the notebook
866	      now give the estimate, about 49 hours for the paper''s 300 evaluations at 1 mm and about 3.3 hours at 2 mm,
867	      against a 60-minute notebook limit.'
868	  - claim: fig5e-p03-field-correlation
869	    agrees: true
870	    outcome: blocked
871	    reason: 'The r part needs the optimized model. The N part can be tested from the recordings: cell 26 gives 69
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims/huang-2017.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
it = d if isinstance(d,list) else d.get('dandisets', d)
if isinstance(it,dict): it=list(it.values())
for e in it:
    if 'tes-1' in json.dumps(e) or 'huang' in json.dumps(e).lower(): print(json.dumps(e,indent=1))
E
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/b6o3gl39i.txt

Preview (first 2KB):
# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
# (doi:10.6080/K0XW4GQ1).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
# P014 montages), so the positions of the P014 montages B to D are not given in words.
# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
# read. The data set's descriptor says its voltages were updated to follow that correction, so
# numbers recorded here are those of the original version of record and may differ from the
# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/815f72a5-cf3d-44a9-92c8-3f3802691148/tool-results/b6o3gl39i.txt"
}
```

```
1	# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
2	# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
3	# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
4	# (doi:10.6080/K0XW4GQ1).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
6	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
7	#
8	# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
9	# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
10	# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
11	# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
12	# P014 montages), so the positions of the P014 montages B to D are not given in words.
13	# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
14	# read. The data set's descriptor says its voltages were updated to follow that correction, so
15	# numbers recorded here are those of the original version of record and may differ from the
16	# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
17	# the data set holds; no claim comes from it.
18	#
19	# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus
20	# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).
[... 595 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 'tes-1\|huang' targets/dandisets.json | head -60; head -c 600 targets/dandisets.json
```

```
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 3 more lines not kept]
```

**Agent**

No entry for CRCNS tes-1 in `targets/dandisets.json`, so no CatalystNeuro sentence applies. Now the reports.

**Agent calls Bash**

```bash
cd transcripts/huang-2017; wc -w *-report.md; cat author-report.md
```

```
809 author-report.md
  721 author-revise-1-report.md
  596 author-revise-2-report.md
  497 claims-check-report.md
  516 claims-report.md
 1551 verifier-1-report.md
 1201 verifier-2-report.md
 5891 total
## Report: huang-2017, author run

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| electrode-counts | Reproduced (1205 of 1380 usable; all ten per-subject counts match exactly) |
| depth-fields-as-strong | Reproduced on the current release (0.0593 and 0.0658 V/m against 0.059 and 0.065) |
| fig7-literature-slopes | Partially reproduced (current release: means 0.795 voltage and 0.731 field are within tolerance; P03's field slope is 1.093 against 0.72) |
| individual-anatomy-matters | Reproduced under the MNI-distance pairs (t(89) = 3.91) and the nominal-spacing pairs (t(89) = 2.35). Not under the voxel-distance pairs (t = 0.66, p = 0.51). It is weaker than the paper's t = 5.60 under every reading. |
| fig3a, fig3b, fig3c, extended-fov-better, csf-matters-for-magnitude, three-layer-skull-no-gain, dti-no-advantage | Blocked, `data_missing` |
| voltage-correlation, fig5e, field-correlation-per-subject, fig5fg, fig6a, p014-lateral-montages, max-field-08-at-2ma, prediction-error-maxima, fig6c, optimal-conductivities, median-better-distribution, median-magnitude-not-different, calibrated-magnitude-unbiased, peak-under-electrodes (14) | Blocked, `too_large` |
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/huang-2017; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md
```

```
I wrote `claims/huang-2017.yaml`, and the quote checker passes it: 24 claims, 24 quotes, 12 statistical values, 0 problems.

**Text read:** the version of record (PMC5370189), flattened from the publisher's XML. It includes the main text, Methods, all figure legends, the legend of the one figure supplement (Figure 8, figure supplement 1) and Table 1. The paper has no other supplementary file and links no analysis code. There was no PDF, and none was needed.

**Claims:** 24, all with quotes. 8 claims carry 12 statistics entries (Pearson correlations and paired t-tests), and all 24 have a criterion. Only two can be tested from the recordings alone: the electrode counts, and the spread of measured fields in depth versus cortical electrodes (SD 0.059 against 0.065 V/m). The pair counts in two other claims (N = 45 for P03; 405 cortical and 164 depth pooled) can also be checked from the recordings. Every model-based claim needs the head models rebuilt from the dataset's segmentations, because no model predictions are deposited. The claims on voltage linearity, frequency drop, session stability and DTI need data the dataset's description does not list.

**Details the paper leaves open, and the readings named:**
- **Distance between paired electrodes:** the localized coordinates, or the nominal spacing (10 mm for grids and strips, 5 mm for depth).
- **Counting pairs:** each electrode contributes its own pair, or each pair counts once.
- **Subject P014 (four electrode montages):** counted as ten subjects (montage A only, or the four averaged), or as 13 subject-montages. The paper's t(12) and t(10) imply 13 and 11 subject-montages.
- **Which data files:** the dataset's original files as the main reading, with its "Corrected" files as a variant.
- **t-tests on correlations:** on r itself or on Fisher's z of r. One- or two-sided is not stated; I assumed two-sided.
- **Conductivity fitting:** the start and bounds of the Pattern Search are not given; I assumed the literature valu
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/huang-2017; cat verifier-1-report.md verifier-2-report.md
```

```
**Verifier report, round 1: Huang, Liu et al. 2017 (eLife 6:e18834) on CRCNS tes-1**

The claims file has 25 claims. The notebook tests 4 of them, blocks 7 for missing data and blocks 14 as too large to run.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| electrode-counts | reproduced | Cell 23: all ten per-subject usable and recorded counts and both totals (1205 of 1380) match exactly, under all three P014 readings and in both releases. |
| fig3a-linear-with-intensity | blocked (data_missing) | I checked the archive (S3 listing and filelist.txt): there is one 1 mA-calibrated value per electrode, with no per-current values and no raw recordings. |
| fig3b-frequency-drop | blocked (data_missing) | Same as above: there are no per-frequency values. |
| fig3c-stability | blocked (data_missing) | Same as above: there are no per-session values. |
| voltage-correlation | blocked (too_large) | It needs the optimized conductivities, which were not run. The reason given is the run-time budget, not the size of the data (problem 5). |
| fig5e-p03-field-correlation | blocked (too_large) | The r part needs the optimized model. The N part can be tested from the recordings: cell 26 gives 69 pairs for P03 (voxel distances, each electrode counted with its own pair), outside 45 ± 4.5. The other pair-counting readings are not output for P03. |
| field-correlation-per-subject | blocked (too_large) | Needs the optimized and median conductivities. |
| fig5fg-pooled-correlation | blocked (too_large) | The r values need the optimized model. Cell 25 already shows the pair counts. No reading puts the cortical N inside 405 ± 40.5: 453, 259, 253, 135, 863 and 648 with the mid-line P014 montage, 591 and 340 with all four. The depth N is inside 164 ± 16.4 only under voxel distances with directed pairs (176 with the mid-line montage). |
| depth-fields-as-strong | reproduced | Cell 25 gives cortical and depth SDs of 0.0593 and 0.0658 V/m on the current release. That reading uses v
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls summaries | head; for f in $(ls summaries | head -3); do echo "== $f"; cat summaries/$f; echo; done; ls docs/pilot-notes/huang* summaries/huang* 2>&1
```

```
Exit code 2
README.md
adams-2017-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
andreassen-2022-01.md
andrews-2024-01.md
== README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

== adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

== alasfour-2024-01.md
[... 4 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/huang-2017-01.md",
 "content": "# huang-2017, Huang et al. 2017\n\nThree claims reproduced, one partially and 21 blocked, seven for missing data\nand 14 as too large to run. One outcome, `individual-anatomy-matters`, rests on\nan assumption: the affine that carries electrodes between subjects. The first\nverification round agreed with 24 of the 25 outcomes and gave\n`fig7-literature-slopes` as not reproduced where the record had partially\nreproduced; the author kept partially reproduced, and the second round agreed\nwith all 25. Nothing was proposed after it, so there was no third round. CRCNS\ndoes not version its data sets; the attempt pins the current release and shows\nthe earlier one, kept under `live/old/`, as a variant. The paper, Huang, Liu,\nLafon et al., \"Measurements and models of electric fields in the in vivo human\nbrain during transcranial electric stimulation\" (eLife 6:e18834), records\nintracranial voltages in ten epilepsy patients during stimulation through pads\nat Fpz and Oz, builds head models from each subject's MRI, calibrates their\nconductivities against the recordings, and reports that the calibrated models\npredict the recorded voltages (r = 0.94) and projected fields (r = 0.81), that\nfields reach about 0.8 V/m at 2 mA, that deep areas see fields comparable to\nthe cortex, and which model refinements matter. The claims were written from\nthe version of record (PMC5370189); the paper links no code, and its published\ncorrection (doi:10.7554/eLife.35178) was read only in the second revision. The\nmodels are the author's own substitute, a finite-volume solver on the data\nset's 1 mm segmentations with the paper's literature conductivities, as the\npaper's ScanIP and Abaqus are commercial. The electrode counts reproduce\nexactly (1205 of 1380, every subject). `depth-fields-as-strong` reproduces on\nthe current release (SDs 0.0593 and 0.0658 V/m against 0.059 and 0.065) in 5\nof 32 readings, all with pairs chosen in voxel coordinates, and in none on the\nearlier release, where every SD is half as large. `individual-anatomy-matters`\nreproduces only with pairs chosen in MNI coordinates (t(89) = 3.11 to 3.92,\nagainst the paper's 5.60), on 376 pairs in all, as few as 14 for P07, so no\nsingle pair reading reproduces both claims. In `fig7-literature-slopes` both\nmeans across subjects are within tolerance under every reading (0.795 and\n0.731), but P03's field slope is outside under every one (0.848 to 1.095). The\n14 claims that need the individually optimized conductivities are blocked: one\nsolve of the 1 mm model takes 16 to 42 s, so the paper's 300-evaluation search\nover 13 montages would take about 38 hours, and about 3.1 hours at 2 mm, against\nthe 60-minute limit for a notebook. The pair counts these claims carry were\nchecked from the recordings: 48 pairs for P03 under one reading against 45, and\nno reading gives the pooled 405 cortical pairs. Round 1 found that the\nnominal-distance reading paired contacts by index, that the release question\nwas left open though it decides two claims, that the cross-subject affine was\nnot robust (an electrode of P06 40.5 mm off), that the pair counts were not\nchecked, and that the too-large outcomes rested on run time; in reply the\npairing was fixed, the claims were judged on the current release, the affine\nwas refitted without outliers with a matched control, the pair counts were\nchecked, `too_large` was kept as the protocol defines it, and the truncated\nmodel of `extended-fov-better` was found not to be rebuildable, with a variant\non nine montages. Round 2 found sentences the outputs did not support, among\nthem solve times and a run time, and noted that the two reproduced pair claims\nrest on opposite readings; these were corrected and stated, and the correction\nnotice, read for this round, settled the release. The author's session took\nabout 3 h 25 min, and the notebook ran in 15 min at first, 23 min after the\nfirst revision and 19.4 min at the end. A second notebook, which ran the 2 mm\nconductivity search for 13 subject-montages, did not finish within a 100-minute\nlimit and was stopped without saving its progress; it was removed from the\nentry and its 14 claims recorded as too large.\n\nThe data set holds one fitted voltage per electrode (major): the recordings at\neach current, frequency and session of Figure 3, the raw recordings, the DTI\nscans, the alternative models (truncated, intact, without CSF, three-layer\nskull) and the models' predictions are not in it, though the paper says it\nmade \"all relevant measurement data publicly available\", and seven claims\ncannot be tested for that reason. The earlier release under `live/old/`\n(data.tar.gz, and HuangLiu2016dataset.zip, descriptor 0.8) holds voltages\nexactly half of the current release's in all 17 tables (major); the\ndescriptor's change history says only that the data were updated after the\ncorrection notice, and the old files carry no note, so a user of them would\nread fields half as strong as the paper's. The sign of the voltages relative\nto the pads differs between subjects: with the frontal pad positive the\nliterature models correlate at r = 0.78 to 0.98 in P06, P010 and P011 and at\nr = -0.90 to -0.99 in the other ten montages, and nothing documents which pad\nthe sign refers to. The descriptor gives the voxel coordinates in millimetres,\nbut they are voxel indices; read as millimetres, 23 of P010's 88 electrodes\nfall in the scalp and 6 outside the head. The descriptor does not say where\nP014's pads are; the segmentations show P014B is the mid-line montage, not\nP014A as the claims file guessed. The segmentations of eight subjects extend\nbelow the original MRI with voxels from a standard head that nothing marks, and\nin P03, P05, P07, P08, P09 and P014 the occipital pad lies wholly or partly on\nthat part. Seven questions are put to the paper's authors: which coordinates\nset the distance between paired electrodes and how pairs were counted, which\npad the voltage sign refers to, the conductivity of the subgaleal electrodes,\nthe start point, bounds and mesh of the Pattern Search, which duplicate\nmeasurement points the correction excluded and whether the coordinates carry\nits adjustments, how electrodes were carried between subjects, and where the\noccipital pad went in the truncated models.\n\nThe author's points on the protocol: it does not say how to treat an older\nrelease kept in the same unversioned data set, and the current one was pinned\nwith both shown; the release is not a method reading yet decides the magnitude\nclaims, and each claim was judged on the pinned release with a deviation;\nreplacing commercial software with a substitute solver is not covered, and it\nwas recorded as a deviation; the rule of reproduced under any reading made\n`individual-anatomy-matters` reproduced though the main voxel reading fails,\nand every reading was reported; a major finding needs a cell of its own, and\nthe missing-data finding first pointed at a shared cell to avoid another full\nrun; and it does not address splitting work across notebooks, which cannot\npass results to each other, so the conductivity search could not be split\ninto runs under 60 minutes.\n"
}
```

```
File created successfully at: docs/pilot-notes/huang-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat > summaries/huang-2017-01.md <<'E'
Most of the paper's main findings could not be tested here: how closely calibrated head models predict the intracranial recordings, the calibrated conductivities and the maximal field strength in the brain all need an individual conductivity search that would take about 38 hours, far beyond the time a notebook may run. The recordings' linearity, frequency response and stability, and the comparisons of model refinements such as CSF, a layered skull and DTI, could not be tested because those data are not in the dataset. What could be tested held up: the electrode counts, fields in depth electrodes nearly as strong as at the cortex, and worse predictions from other subjects' anatomy, the last only under one way of pairing electrodes. Models with literature conductivities gave close magnitudes on average but not for the paper's example subject.
E
wc -w summaries/huang-2017-01.md; git status --short
```

```
136 summaries/huang-2017-01.md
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
?? docs/pilot-notes/huang-2017-01.md
?? scripts
?? summaries/huang-2017-01.md
```

**Agent**

Too long; trimming to under 120 words.

**Agent calls Bash**

```bash
cd  cat > summaries/huang-2017-01.md <<'E'
Most of the paper's main findings could not be tested here: how well calibrated head models predict the intracranial recordings, the calibrated conductivities and the maximal field strength all need a conductivity search that would take about 38 hours, beyond the time a notebook may run. The recordings' linearity, frequency response and stability, and the comparisons of model refinements, could not be tested because those data are not in the dataset. What could be tested held up: the electrode counts, depth fields nearly as strong as cortical ones, and worse predictions from other subjects' anatomy, the last under only one way of pairing electrodes. Models with literature conductivities gave close magnitudes on average but not for the paper's example subject.
E
wc -w summaries/huang-2017-01.md
```

```
120 summaries/huang-2017-01.md
```

**Agent calls Bash**

```bash
cd  cat > summaries/huang-2017-01.md <<'E'
Most of the paper's main findings could not be tested here: how well calibrated head models predict the intracranial recordings, the calibrated conductivities and the maximal field strength all need a conductivity search that would take about 38 hours, beyond the time a notebook may run. The recordings' linearity, frequency response and stability, and the comparisons of model refinements, could not be tested because those data are not in the dataset. What could be tested held up: the electrode counts, depth fields nearly as strong as cortical ones, and worse predictions from other subjects' anatomy, the last under only one way of pairing electrodes. Literature conductivities gave close magnitudes on average but not for the paper's example subject.
E
wc -w summaries/huang-2017-01.md
```

```
118 summaries/huang-2017-01.md
```

**Agent**

I wrote both files and changed nothing else. They are not committed. `targets/dandisets.json` has no entry for CRCNS tes-1, so the notes leave out the CatalystNeuro sentence. The summary is 118 words.

## docs/pilot-notes/huang-2017-01.md

# huang-2017, Huang et al. 2017

Three claims reproduced, one partially and 21 blocked, seven for missing data and 14 as too large to run. One outcome, `individual-anatomy-matters`, rests on an assumption: the affine that carries electrodes between subjects. The first verification round agreed with 24 of the 25 outcomes and gave `fig7-literature-slopes` as not reproduced where the record had partially reproduced; the author kept partially reproduced, and the second round agreed with all 25. Nothing was proposed after it, so there was no third round. CRCNS does not version its data sets; the attempt pins the current release and shows the earlier one, kept under `live/old/`, as a variant. The paper, Huang, Liu, Lafon et al., "Measurements and models of electric fields in the in vivo human brain during transcranial electric stimulation" (eLife 6:e18834), records intracranial voltages in ten epilepsy patients during stimulation through pads at Fpz and Oz, builds head models from each subject's MRI, calibrates their conductivities against the recordings, and reports that the calibrated models predict the recorded voltages (r = 0.94) and projected fields (r = 0.81), that fields reach about 0.8 V/m at 2 mA, that deep areas see fields comparable to the cortex, and which model refinements matter. The claims were written from the version of record (PMC5370189); the paper links no code, and its published correction (doi:10.7554/eLife.35178) was read only in the second revision. The models are the author's own substitute, a finite-volume solver on the data set's 1 mm segmentations with the paper's literature conductivities, as the paper's ScanIP and Abaqus are commercial. The electrode counts reproduce exactly (1205 of 1380, every subject). `depth-fields-as-strong` reproduces on the current release (SDs 0.0593 and 0.0658 V/m against 0.059 and 0.065) in 5 of 32 readings, all with pairs chosen in voxel coordinates, and in none on the earlier release, where every SD is half as large. `individual-anatomy-matters` reproduces only with pairs chosen in MNI coordinates (t(89) = 3.11 to 3.92, against the paper's 5.60), on 376 pairs in all, as few as 14 for P07, so no single pair reading reproduces both claims. In `fig7-literature-slopes` both means across subjects are within tolerance under every reading (0.795 and 0.731), but P03's field slope is outside under every one (0.848 to 1.095). The 14 claims that need the individually optimized conductivities are blocked: one solve of the 1 mm model takes 16 to 42 s, so the paper's 300-evaluation search over 13 montages would take about 38 hours, and about 3.1 hours at 2 mm, against the 60-minute limit for a notebook. The pair counts these claims carry were checked from the recordings: 48 pairs for P03 under one reading against 45, and no reading gives the pooled 405 cortical pairs. Round 1 found that the nominal-distance reading paired contacts by index, that the release question was left open though it decides two claims, that the cross-subject affine was not robust (an electrode of P06 40.5 mm off), that the pair counts were not checked, and that the too-large outcomes rested on run time; in reply the pairing was fixed, the claims were judged on the current release, the affine was refitted without outliers with a matched control, the pair counts were checked, `too_large` was kept as the protocol defines it, and the truncated model of `extended-fov-better` was found not to be rebuildable, with a variant on nine montages. Round 2 found sentences the outputs did not support, among them solve times and a run time, and noted that the two reproduced pair claims rest on opposite readings; these were corrected and stated, and the correction notice, read for this round, settled the release. The author's session took about 3 h 25 min, and the notebook ran in 15 min at first, 23 min after the first revision and 19.4 min at the end. A second notebook, which ran the 2 mm conductivity search for 13 subject-montages, did not finish within a 100-minute limit and was stopped without saving its progress; it was removed from the entry and its 14 claims recorded as too large.

The data set holds one fitted voltage per electrode (major): the recordings at each current, frequency and session of Figure 3, the raw recordings, the DTI scans, the alternative models (truncated, intact, without CSF, three-layer skull) and the models' predictions are not in it, though the paper says it made "all relevant measurement data publicly available", and seven claims cannot be tested for that reason. The earlier release under `live/old/` (data.tar.gz, and HuangLiu2016dataset.zip, descriptor 0.8) holds voltages exactly half of the current release's in all 17 tables (major); the descriptor's change history says only that the data were updated after the correction notice, and the old files carry no note, so a user of them would read fields half as strong as the paper's. The sign of the voltages relative to the pads differs between subjects: with the frontal pad positive the literature models correlate at r = 0.78 to 0.98 in P06, P010 and P011 and at r = -0.90 to -0.99 in the other ten montages, and nothing documents which pad the sign refers to. The descriptor gives the voxel coordinates in millimetres, but they are voxel indices; read as millimetres, 23 of P010's 88 electrodes fall in the scalp and 6 outside the head. The descriptor does not say where P014's pads are; the segmentations show P014B is the mid-line montage, not P014A as the claims file guessed. The segmentations of eight subjects extend below the original MRI with voxels from a standard head that nothing marks, and in P03, P05, P07, P08, P09 and P014 the occipital pad lies wholly or partly on that part. Seven questions are put to the paper's authors: which coordinates set the distance between paired electrodes and how pairs were counted, which pad the voltage sign refers to, the conductivity of the subgaleal electrodes, the start point, bounds and mesh of the Pattern Search, which duplicate measurement points the correction excluded and whether the coordinates carry its adjustments, how electrodes were carried between subjects, and where the occipital pad went in the truncated models.

The author's points on the protocol: it does not say how to treat an older release kept in the same unversioned data set, and the current one was pinned with both shown; the release is not a method reading yet decides the magnitude claims, and each claim was judged on the pinned release with a deviation; replacing commercial software with a substitute solver is not covered, and it was recorded as a deviation; the rule of reproduced under any reading made `individual-anatomy-matters` reproduced though the main voxel reading fails, and every reading was reported; a major finding needs a cell of its own, and the missing-data finding first pointed at a shared cell to avoid another full run; and it does not address splitting work across notebooks, which cannot pass results to each other, so the conductivity search could not be split into runs under 60 minutes.

## summaries/huang-2017-01.md

Most of the paper's main findings could not be tested here: how well calibrated head models predict the intracranial recordings, the calibrated conductivities and the maximal field strength all need a conductivity search that would take about 38 hours, beyond the time a notebook may run. The recordings' linearity, frequency response and stability, and the comparisons of model refinements, could not be tested because those data are not in the dataset. What could be tested held up: the electrode counts, depth fields nearly as strong as cortical ones, and worse predictions from other subjects' anatomy, the last under only one way of pairing electrodes. Literature conductivities gave close magnitudes on average but not for the paper's example subject.

## End of run

16 turns, 1 minutes, $1.03 at API prices, result: success.
