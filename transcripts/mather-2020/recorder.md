# mather-2020 · recorder · run 53093571826

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py mather-2020; ls -la transcripts/mather-2020 summaries | head -40; wc attempts/mather-2020-01.yaml claims/mather-2020.yaml transcripts/mather-2020/*.md
```

**Agent calls Bash**

```bash
cat attempts/mather-2020-01.yaml; grep -n -B3 -A25 'ds002647' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/mather-2020.yaml
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/biuy71qj5.txt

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

```
<persisted-output>
Output too large (59.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bwa6in4k5.txt

Preview (first 2KB):
# Claims for Mather, Huang, Clewett, Nielsen, Velasco, Tu, Han & Kennedy (2020), "Isometric exercise
# facilitates attention to salient events in women via the noradrenergic system", NeuroImage 210,
# 116560, doi:10.1016/j.neuroimage.2020.116560, on OpenNeuro dataset ds002647.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7061882, JATS XML flattened to text), which is
# the accepted, unedited manuscript, with Introduction, Methods, Results, Discussion and figure legends.
# The version of record was not supplied. The text cites no supplement. Not supplied: a PDF, the figure
# images and the reference list. No value was read from a figure.
# Code: the paper links one repository, github.com/EmotionCognitionLab/ET-remove-artifacts, read at
# commit 4e37f5b (15 April 2023) and, for its default settings, at 98c907e (17 January 2020, the last
# before publication). It holds the Matlab tool that finds and interpolates blinks in pupil
# recordings, a manual editor and example data. It holds no code for trial measures, statistics, MRI or
# the LC measure, so it settles only the blink step (P1). The paper links no other analysis code.
# Seen of the dataset: no data. The registry's target record (title, task names, file counts by type and
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (89.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bez8cv62c.txt

Preview (first 2KB):
schema_version: 3
id: mather-2020-01
datasets:
- archive: openneuro
  id: ds002647
  version: 1.0.1
  doi: 10.18112/openneuro.ds002647.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuroimage.2020.116560
date: '2026-12-31'
entry: mather-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mather-2020/*report.md
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bno8o500f.txt

Preview (first 2KB):
The reproduction attempt for `mather-2020` is finished: of 36 claims, 31 are reproduced (8 of them on an assumption), 2 partially reproduced, 1 not reproduced and 2 blocked. The final clean run and the registry check both pass, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `oddball-accuracy-group`, `fig3a-rt-group`, `fig3a-rt-handgrip`, `rt-handgrip-older`, `rt-no-interaction` | reproduced |
| `estradiol-group`, `progesterone-group`, `saa-concentration-group`, `saa-concentration-timing`, `saa-secretion-timing`, `saa-secretion-group`, `saa-no-condition-effect` | reproduced |
| `handgrip-pupil-increase`, `tonic-pupil-no-hormone-group`, `fig5-phasic-tone-type`, `fig5-phasic-oddball-handgrip`, `fig5-phasic-novel-standard-null` | reproduced |
| `fig3b-lc-contrast-group`, `fig7b-lc-contrast-rt`, `fig8-pupil-rt` | reproduced |
| `fpn-younger-groups-similar`, `fpn-no-condition-by-group`, `fpn-older-handgrip-like-young-control` | reproduced |
| `tonic-pupil-overall-null`, `tonic-pupil-first-segment`, `fig5-phasic-tone-by-grip`, `phasic-grip-main-effect`, `fig7c-lc-contrast-pupil` | reproduced, on an assumption |
| `fpn-responds-to-oddball-and-novel`, `fig6b-handgrip-increases-fpn` | reproduced, on an assumption |
| `fig6b-older-lower-fpn` | reproduced, on an assumption, seed sensitive (p = .0018 in four seeds, .075 in one) |
| `fig6a-component-matches-fpn` | partially reproduced, on an assumption (r = .415 and .136; paper .47 and .20) |
| `fpn-oddball-over-novel-over-standard` | partially reproduced, on an assumption (oddball > novel fails in all 18 readings) |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/biuy71qj5.txt"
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
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bez8cv62c.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: mather-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds002647
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds002647.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2020.116560
10	date: '2026-12-31'
11	entry: mather-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1357 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bwa6in4k5.txt",
 "allow_large": true
}
```

```
1	# Claims for Mather, Huang, Clewett, Nielsen, Velasco, Tu, Han & Kennedy (2020), "Isometric exercise
2	# facilitates attention to salient events in women via the noradrenergic system", NeuroImage 210,
3	# 116560, doi:10.1016/j.neuroimage.2020.116560, on OpenNeuro dataset ds002647.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text served by PubMed Central (PMC7061882, JATS XML flattened to text), which is
8	# the accepted, unedited manuscript, with Introduction, Methods, Results, Discussion and figure legends.
9	# The version of record was not supplied. The text cites no supplement. Not supplied: a PDF, the figure
10	# images and the reference list. No value was read from a figure.
11	# Code: the paper links one repository, github.com/EmotionCognitionLab/ET-remove-artifacts, read at
12	# commit 4e37f5b (15 April 2023) and, for its default settings, at 98c907e (17 January 2020, the last
13	# before publication). It holds the Matlab tool that finds and interpolates blinks in pupil
14	# recordings, a manual editor and example data. It holds no code for trial measures, statistics, MRI or
15	# the LC measure, so it settles only the blink step (P1). The paper links no other analysis code.
16	# Seen of the dataset: no data. The registry's target record (title, task names, file counts by type and
17	# names of the top-level files) and its match record were read. The match record says that the archive's
18	# README places additional pupillometry, behavioural and subject data in an OSF project
19	# (https://osf.io/2y47s/). The paper does not name that project, and it was not opened. No criterion was
20	# changed for any of this.
[... 1033 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf310fa9-735f-4230-a662-95667d25587a/tool-results/bno8o500f.txt",
 "allow_large": true
}
```

```
1	The reproduction attempt for `mather-2020` is finished: of 36 claims, 31 are reproduced (8 of them on an assumption), 2 partially reproduced, 1 not reproduced and 2 blocked. The final clean run and the registry check both pass, and the handover is built. Nothing is committed or pushed.
2	
3	## 1. Outcomes
4	
5	| Claims | Outcome |
6	|---|---|
7	| `oddball-accuracy-group`, `fig3a-rt-group`, `fig3a-rt-handgrip`, `rt-handgrip-older`, `rt-no-interaction` | reproduced |
8	| `estradiol-group`, `progesterone-group`, `saa-concentration-group`, `saa-concentration-timing`, `saa-secretion-timing`, `saa-secretion-group`, `saa-no-condition-effect` | reproduced |
9	| `handgrip-pupil-increase`, `tonic-pupil-no-hormone-group`, `fig5-phasic-tone-type`, `fig5-phasic-oddball-handgrip`, `fig5-phasic-novel-standard-null` | reproduced |
10	| `fig3b-lc-contrast-group`, `fig7b-lc-contrast-rt`, `fig8-pupil-rt` | reproduced |
11	| `fpn-younger-groups-similar`, `fpn-no-condition-by-group`, `fpn-older-handgrip-like-young-control` | reproduced |
12	| `tonic-pupil-overall-null`, `tonic-pupil-first-segment`, `fig5-phasic-tone-by-grip`, `phasic-grip-main-effect`, `fig7c-lc-contrast-pupil` | reproduced, on an assumption |
13	| `fpn-responds-to-oddball-and-novel`, `fig6b-handgrip-increases-fpn` | reproduced, on an assumption |
14	| `fig6b-older-lower-fpn` | reproduced, on an assumption, seed sensitive (p = .0018 in four seeds, .075 in one) |
15	| `fig6a-component-matches-fpn` | partially reproduced, on an assumption (r = .415 and .136; paper .47 and .20) |
16	| `fpn-oddball-over-novel-over-standard` | partially reproduced, on an assumption (oddball > novel fails in all 18 readings) |
17	| `fig7a-lc-contrast-fpn-connectivity` | not reproduced, on an assumption |
18	| `lc-fpn-connectivity-no-group-effects` | blocked, `methods_underspecified` |
19	| `fig2-handgrip-pupil-divergence` | blocked, `other` (traces not deposited) |
20	
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds002647' in v.lower() for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds002647' in k.lower(): print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat summaries/README.md summaries/aimon-2019-01.md summaries/aerts-2018-01.md summaries/abramson-2023-01.md; grep -ln 'ds00' attempts/*.yaml | head -3; grep -c . docs/pilot-notes/README.md; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program and its tuning are not available. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions were rebuilt, as the authors' lists are not deposited.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, t
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl -i "openneuro" docs/pilot-notes | head -5; grep -rh -A3 "elsewhere" docs/pilot-notes/a*.md | head -40
```

```
docs/pilot-notes/grootswagers-2024-01.md
docs/pilot-notes/keles-2024-01.md
docs/pilot-notes/jamshidi-2025-01.md
docs/pilot-notes/gaston-2023-01.md
docs/pilot-notes/dimakopoulos-2022-01.md
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
--
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
--
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
--
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rl ds002647 targets; grep -n -i -A20 "ds002647" targets/* | cut -c1-400 | head -60; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1500; sed -n 1,30p docs/pilot-notes/grootswagers-2024-01.md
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
targets/openneuro.json:35413:   "id": "ds002647",
targets/openneuro.json-35414-   "name": "Isometric exercise facilitates attention to salient events in women via the noradrenergic system",
targets/openneuro.json:35415:   "url": "https://openneuro.org/datasets/ds002647/versions/1.0.1",
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
# mather-2020, Mather et al. 2020

Fourteen claims reproduced on the dataset, none partially, none not reproduced and none blocked; the 12 claims that also use outside inputs (`with_inputs`), the network maps of Laird et al. (2011) or the authors' pupil data on OSF, are counted apart, with seven reproduced, three partially reproduced and two blocked as `methods_underspecified`, and so are the ten claims on the pupil data alone (`data: elsewhere`), with nine reproduced and `fig2-handgrip-pupil-divergence` blocked. Ten outcomes rest on an assumption: four on type III sums of squares, `fig7c-lc-contrast-pupil` on oddball-evoked dilation being the response to oddballs minus that to standards, and five network claims on unsmoothed scans and a component picked inside the brain mask, two of them also on the regressors. The first verification round agreed with 34 of the 36 outcomes and gave `fpn-responds-to-oddball-and-novel` as partially reproduced where the record had reproduced, and `fig7a-lc-contrast-fpn-connectivity` as blocked where it had not reproduced; the author took both. The second round agreed with all 36, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Mather, Huang, Clewett, Nielsen, Velasco, Tu, Han and Kennedy, "Isometric exercise facilitates attention to salient events in women via the noradrenergic system" (NeuroImage 210:116560), has 87 younger and postmenopausal women squeeze or only hold a ball before an auditory oddball task in the scanner, and reports that handgrip raises pupil dilation to oddballs and the loading on a right frontoparietal network, with a trend to faster responses, and that contrast of the locus coeruleus (LC) in MRI goes with response time, pupil dilation and LC connectivity with that network. The claims were written from the accepted manuscript, without the figure images; the one linked repository covers only the blink step. The time course of Figure 2 could not be tested, as no pupil trace of the handgrip task is deposited, nor could the two claims on LC connectivity, as the raters' LC positions and the group mask are not available. The saliva, LC contrast and handgrip pupil tests use the authors' deposited values, so they repeat the statistics and not the measurement. Responses are faster after handgrip (551.5 against 586.9 ms) with p = .068, a trend as in the paper, and dilation to oddballs is larger (3.63 against 2.48, p = .022), also in the raw traces (p = .016 and .025). The smaller baseline pupil after handgrip in the first third of the task (p = .035) is fragile: it depends on six of the 56 participants, and the raw traces do not show it (p = .45). The network analysis runs on 86 participants with a tensor ICA written from MELODIC's source, as FSL cannot be installed from a Python lock file. Its component matches the Laird network with r = .415 and the next one with .136, against .47 and .20 in the paper. It responds to oddballs and novel sounds, but standards are significant too under one of two possible sets of 12 regressors, and the response to oddballs is not larger than to novel sounds in any of 18 readings (z = -1.8 in the adopted one, 2.71 in the paper). Handgrip raises the loading (p = .015) in all three preprocessing readings. The lower loading of postmenopausal women (p = .0018) is marked seed sensitive, with p = .075 under one seed of five, and is .080 with motion regressed out. The preprocessing and the component were chosen by agreement with the authors' deposited loadings, so these tests are not fully independent of theirs, and a component picked over the whole image shows neither effect under four seeds. The rebuilt LC connectivity scores correlate at only .16 to .36 with the authors', whose own scores give the printed correlations of Figure 7A. Round 1 found that the two LC connectivity claims were treated unequally, that the circular choice, the averaged motion regressors and the lack of convergence of the ICA were not fully stated, and that the LC reference region was shifted to the wrong side; these were stated or corrected. Round 2 found sentences the outputs did not support, among them results of the whole-image component given for one seed only and 30 LC versions of which 27 are different, which were corrected. The run after round 2 settled on slightly different ICA solutions, so the network numbers were updated with no outcome changed; differences between machines are the likely cause, which was not shown. Only one of the 15 ICA starts meets MELODIC's tolerances, and it is the one that gives p = .075. The author asked a reader no questions. The notebook took 33 minutes at first, about 29 of them streaming and preprocessing the scans, and 20 minutes at the end.

The second oddball run of sub-108 is a byte-for-byte copy of the first (critical): the image header carries the acquisition time of run 1 (39598.3 s) where the run-2 sidecar gives 40028.2 s, so the scan of run 2 is missing and an analysis of run 2 would use run 1 without warning; this paper's claims use run 1 only. `participants.tsv` has sub-230 as Control and the authors' table on OSF as handgrip (major); the printed statistics come out only with handgrip (response time by condition, p = .068, against .048 with Control), while the paper's cell sizes and the alternation of conditions by odd and even number fit Control, and the files do not settle which is right. The neuromelanin-sensitive scans of sub-115 and sub-119 are zero in every voxel of their lowest five and seven slices and in most of the others, so the LC cannot be seen, though the authors' table has an LC contrast for both (major). The pupil recordings of the handgrip task and of the dark screen that sets the pupil scale are in neither the dataset nor the OSF project its README names, so the raw oddball traces cannot be scaled without the authors' table, which lacks the dark-screen maximum for sub-115, sub-121 and sub-319 (major). The other findings on the data are minor. sub-331, one of the paper's 87, has no files in the dataset. The oddball scans have 41 slices of 3 mm, an echo time of 25 ms and 178 volumes (5 min 56 s), where the paper states 37 slices of 3.5 mm, 30 ms and 6 min 12 s. Tone onsets differ between participants by up to 3.3 s at the last tone, where the paper says that timing was the same for everyone. The trial table on OSF stores zeros, without a flag, for participants who have no pupil data. In the paper, the Results say both that luteal women had more progesterone than women on contraception (p = .003) and that the two did not differ (p = .38), and the second value belongs to contraception against postmenopausal women; the handgrip pupil analysis includes sub-101 and sub-104, whom the paper says it excluded from all analyses; the printed p = .33 for LC contrast between the two younger groups does not come out of the authors' values, which give .057 or .12; and the handgrip pupil ANOVA is said to have F < 1 for all other effects, where the group effect has F(2,43) = 3.41, p = .042. The questions put to the paper's authors are which condition sub-230 did, how the BOLD data were preprocessed and whether the match to the Laird maps was computed over the whole image or in a brain mask, and in which space, what the 12 regressors and the response function were, whether the LC positions and group mask can be shared, whether oddball-evoked dilation in Figure 7C is the response to oddballs minus that to standards, and whether the sums of squares were type III.

The author's points on the protocol: the checker rejects `data_missing` for `elsewhere` claims, though the Figure 2 traces are not on OSF either, and `other` was used with the reason given; the handover removes every cell containing a "Result" with any methods text in it, which the protocol does not say, and each result was given its own cell; it does not say whether a reading may be chosen by the authors' deposited results, which was done with the circularity stated; it does not cover equally supported readings with different outcomes, as with two LC slice heights of which only one shows a group effect (p = .18 and .045), and that claim was blocked; it does not cover seeds for claims that share one computation, and all network claims use the seed of `fig6a-component-matches-fpn`; there is no clear place for findings about a companion deposit, and the unflagged zeros were noted under `inputs`; saliva and LC contrast are `data: dataset` claims whose values are only on OSF, and they were tested there; and for the unresolved label of sub-230 the "at most major" severity rule was applied.
E
fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//' > docs/pilot-notes/mather-2020-01.md
cat > summaries/mather-2020-01.md <<'E'
Most of the paper's main findings held up in this data: after handgrip exercise, women showed larger pupil dilation to oddball tones, stronger frontoparietal network engagement and a trend to faster responses. Higher locus coeruleus MRI contrast went with faster responses and larger oddball-evoked dilation. Its link to locus coeruleus connectivity with the frontoparietal network could not be tested, because the raters' locus coeruleus positions and group mask are not available. The network responded to oddball and novel sounds, but not more strongly to oddballs as reported; the paper does not describe its scan preprocessing or model regressors. Postmenopausal women engaged the network less, as reported, but this depended on the preprocessing and the random seed.
E
wc -w summaries/mather-2020-01.md; wc docs/pilot-notes/{mather-2020-01,aimon-2019-01,aerts-2018-01}.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/mather-2020-01.md summaries/mather-2020-01.md; git status --short docs summaries; cat docs/pilot-notes/mather-2020-01.md
```

```
116 summaries/mather-2020-01.md
  119  1492  8648 docs/pilot-notes/mather-2020-01.md
   99  1230  7293 docs/pilot-notes/aimon-2019-01.md
  110  1423  8048 docs/pilot-notes/aerts-2018-01.md
  328  4145 23989 total
?? docs/pilot-notes/mather-2020-01.md
?? summaries/mather-2020-01.md
# mather-2020, Mather et al. 2020

Fourteen claims reproduced on the dataset, none partially, none not reproduced
and none blocked; the 12 claims that also use outside inputs (`with_inputs`),
the network maps of Laird et al. (2011) or the authors' pupil data on OSF, are
counted apart, with seven reproduced, three partially reproduced and two
blocked as `methods_underspecified`, and so are the ten claims on the pupil
data alone (`data: elsewhere`), with nine reproduced and
`fig2-handgrip-pupil-divergence` blocked. Ten outcomes rest on an assumption:
four on type III sums of squares, `fig7c-lc-contrast-pupil` on oddball-evoked
dilation being the response to oddballs minus that to standards, and five
network claims on unsmoothed scans and a component picked inside the brain
mask, two of them also on the regressors. The first verification round agreed
[... 106 more lines not kept]
```

**Agent**

Both files are written. I'm tightening three phrases against the record, then I'll print the final text.

**Agent calls Bash**

```bash
cd $PWD && python - <<'E'
import os,textwrap
p=os.environ['TMPDIR']+'/n.txt'; s=open(p).read()
def r(s,a,b):
    assert s.count(a)==1,a; return s.replace(a,b)
s=r(s,"in any of 18 readings (z = -1.8 in the adopted one, 2.71 in the paper)","in any of 18 readings under the claim's seed (z = -1.8 in the adopted one, 2.71 in the paper)")
s=r(s,"Handgrip raises the loading (p = .015) in all three preprocessing readings.","Handgrip raises the loading in all three preprocessing readings (p = .015 in the adopted one, .021 and .011 in the others).")
open(p,'w').write(s)
q='summaries/mather-2020-01.md'; t=open(q).read()
t=r(t,"but not more strongly to oddballs as reported;","but the reported stronger response to oddballs was absent;")
open(q,'w').write(t)
E
fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//' > docs/pilot-notes/mather-2020-01.md
wc -w summaries/mather-2020-01.md; git status --short docs summaries entries attempts claims; sed -n 44,62p docs/pilot-notes/mather-2020-01.md; cat summaries/mather-2020-01.md
```

```
117 summaries/mather-2020-01.md
?? docs/pilot-notes/mather-2020-01.md
?? summaries/mather-2020-01.md
larger than to novel sounds in any of 18 readings under the claim's seed (z =
-1.8 in the adopted one, 2.71 in the paper). Handgrip raises the loading in
all three preprocessing readings (p = .015 in the adopted one, .021 and .011
in the others). The lower loading of postmenopausal women (p = .0018) is
marked seed sensitive, with p = .075 under one seed of five, and is .080 with
motion regressed out. The preprocessing and the component were chosen by
agreement with the authors' deposited loadings, so these tests are not fully
independent of theirs, and a component picked over the whole image shows
neither effect under four seeds. The rebuilt LC connectivity scores correlate
at only .16 to .36 with the authors', whose own scores give the printed
correlations of Figure 7A. Round 1 found that the two LC connectivity claims
were treated unequally, that the circular choice, the averaged motion
regressors and the lack of convergence of the ICA were not fully stated, and
that the LC reference region was shifted to the wrong side; these were stated
or corrected. Round 2 found sentences the outputs did not support, among them
results of the whole-image component given for one seed only and 30 LC
versions of which 27 are different, which were corrected. The run after round
[... 3 more lines not kept]
```

**Agent**

# mather-2020, Mather et al. 2020

Fourteen claims reproduced on the dataset, none partially, none not reproduced and none blocked; the 12 claims that also use outside inputs (`with_inputs`), the network maps of Laird et al. (2011) or the authors' pupil data on OSF, are counted apart, with seven reproduced, three partially reproduced and two blocked as `methods_underspecified`, and so are the ten claims on the pupil data alone (`data: elsewhere`), with nine reproduced and `fig2-handgrip-pupil-divergence` blocked. Ten outcomes rest on an assumption: four on type III sums of squares, `fig7c-lc-contrast-pupil` on oddball-evoked dilation being the response to oddballs minus that to standards, and five network claims on unsmoothed scans and a component picked inside the brain mask, two of them also on the regressors. The first verification round agreed with 34 of the 36 outcomes and gave `fpn-responds-to-oddball-and-novel` as partially reproduced where the record had reproduced, and `fig7a-lc-contrast-fpn-connectivity` as blocked where it had not reproduced; the author took both. The second round agreed with all 36, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Mather, Huang, Clewett, Nielsen, Velasco, Tu, Han and Kennedy, "Isometric exercise facilitates attention to salient events in women via the noradrenergic system" (NeuroImage 210:116560), has 87 younger and postmenopausal women squeeze or only hold a ball before an auditory oddball task in the scanner, and reports that handgrip raises pupil dilation to oddballs and the loading on a right frontoparietal network, with a trend to faster responses, and that contrast of the locus coeruleus (LC) in MRI goes with response time, pupil dilation and LC connectivity with that network. The claims were written from the accepted manuscript, without the figure images; the one linked repository covers only the blink step. The time course of Figure 2 could not be tested, as no pupil trace of the handgrip task is deposited, nor could the two claims on LC connectivity, as the raters' LC positions and the group mask are not available. The saliva, LC contrast and handgrip pupil tests use the authors' deposited values, so they repeat the statistics and not the measurement. Responses are faster after handgrip (551.5 against 586.9 ms) with p = .068, a trend as in the paper, and dilation to oddballs is larger (3.63 against 2.48, p = .022), also in the raw traces (p = .016 and .025). The smaller baseline pupil after handgrip in the first third of the task (p = .035) is fragile: it depends on six of the 56 participants, and the raw traces do not show it (p = .45). The network analysis runs on 86 participants with a tensor ICA written from MELODIC's source, as FSL cannot be installed from a Python lock file. Its component matches the Laird network with r = .415 and the next one with .136, against .47 and .20 in the paper. It responds to oddballs and novel sounds, but standards are significant too under one of two possible sets of 12 regressors, and the response to oddballs is not larger than to novel sounds in any of 18 readings under the claim's seed (z = -1.8 in the adopted one, 2.71 in the paper). Handgrip raises the loading in all three preprocessing readings (p = .015 in the adopted one, .021 and .011 in the others). The lower loading of postmenopausal women (p = .0018) is marked seed sensitive, with p = .075 under one seed of five, and is .080 with motion regressed out. The preprocessing and the component were chosen by agreement with the authors' deposited loadings, so these tests are not fully independent of theirs, and a component picked over the whole image shows neither effect under four seeds. The rebuilt LC connectivity scores correlate at only .16 to .36 with the authors', whose own scores give the printed correlations of Figure 7A. Round 1 found that the two LC connectivity claims were treated unequally, that the circular choice, the averaged motion regressors and the lack of convergence of the ICA were not fully stated, and that the LC reference region was shifted to the wrong side; these were stated or corrected. Round 2 found sentences the outputs did not support, among them results of the whole-image component given for one seed only and 30 LC versions of which 27 are different, which were corrected. The run after round 2 settled on slightly different ICA solutions, so the network numbers were updated with no outcome changed; differences between machines are the likely cause, which was not shown. Only one of the 15 ICA starts meets MELODIC's tolerances, and it is the one that gives p = .075. The author asked a reader no questions. The notebook took 33 minutes at first, about 29 of them streaming and preprocessing the scans, and 20 minutes at the end.

The second oddball run of sub-108 is a byte-for-byte copy of the first (critical): the image header carries the acquisition time of run 1 (39598.3 s) where the run-2 sidecar gives 40028.2 s, so the scan of run 2 is missing and an analysis of run 2 would use run 1 without warning; this paper's claims use run 1 only. `participants.tsv` has sub-230 as Control and the authors' table on OSF as handgrip (major); the printed statistics come out only with handgrip (response time by condition, p = .068, against .048 with Control), while the paper's cell sizes and the alternation of conditions by odd and even number fit Control, and the files do not settle which is right. The neuromelanin-sensitive scans of sub-115 and sub-119 are zero in every voxel of their lowest five and seven slices and in most of the others, so the LC cannot be seen, though the authors' table has an LC contrast for both (major). The pupil recordings of the handgrip task and of the dark screen that sets the pupil scale are in neither the dataset nor the OSF project its README names, so the raw oddball traces cannot be scaled without the authors' table, which lacks the dark-screen maximum for sub-115, sub-121 and sub-319 (major). The other findings on the data are minor. sub-331, one of the paper's 87, has no files in the dataset. The oddball scans have 41 slices of 3 mm, an echo time of 25 ms and 178 volumes (5 min 56 s), where the paper states 37 slices of 3.5 mm, 30 ms and 6 min 12 s. Tone onsets differ between participants by up to 3.3 s at the last tone, where the paper says that timing was the same for everyone. The trial table on OSF stores zeros, without a flag, for participants who have no pupil data. In the paper, the Results say both that luteal women had more progesterone than women on contraception (p = .003) and that the two did not differ (p = .38), and the second value belongs to contraception against postmenopausal women; the handgrip pupil analysis includes sub-101 and sub-104, whom the paper says it excluded from all analyses; the printed p = .33 for LC contrast between the two younger groups does not come out of the authors' values, which give .057 or .12; and the handgrip pupil ANOVA is said to have F < 1 for all other effects, where the group effect has F(2,43) = 3.41, p = .042. The questions put to the paper's authors are which condition sub-230 did, how the BOLD data were preprocessed and whether the match to the Laird maps was computed over the whole image or in a brain mask, and in which space, what the 12 regressors and the response function were, whether the LC positions and group mask can be shared, whether oddball-evoked dilation in Figure 7C is the response to oddballs minus that to standards, and whether the sums of squares were type III.

The author's points on the protocol: the checker rejects `data_missing` for `elsewhere` claims, though the Figure 2 traces are not on OSF either, and `other` was used with the reason given; the handover removes every cell containing a "Result" with any methods text in it, which the protocol does not say, and each result was given its own cell; it does not say whether a reading may be chosen by the authors' deposited results, which was done with the circularity stated; it does not cover equally supported readings with different outcomes, as with two LC slice heights of which only one shows a group effect (p = .18 and .045), and that claim was blocked; it does not cover seeds for claims that share one computation, and all network claims use the seed of `fig6a-component-matches-fpn`; there is no clear place for findings about a companion deposit, and the unflagged zeros were noted under `inputs`; saliva and LC contrast are `data: dataset` claims whose values are only on OSF, and they were tested there; and for the unresolved label of sub-230 the "at most major" severity rule was applied.

Most of the paper's main findings held up in this data: after handgrip exercise, women showed larger pupil dilation to oddball tones, stronger frontoparietal network engagement and a trend to faster responses. Higher locus coeruleus MRI contrast went with faster responses and larger oddball-evoked dilation. Its link to locus coeruleus connectivity with the frontoparietal network could not be tested, because the raters' locus coeruleus positions and group mask are not available. The network responded to oddball and novel sounds, but the reported stronger response to oddballs was absent; the paper does not describe its scan preprocessing or model regressors. Postmenopausal women engaged the network less, as reported, but this depended on the preprocessing and the random seed.

## End of run

14 turns, 2 minutes, $1.30 at API prices, result: success.
