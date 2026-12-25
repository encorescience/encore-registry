# nossenson-2016 · recorder · run 51757683708

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/n; for f in $(cat $TMPDIR/n); do echo "== $f"; cat $f; done; ls -la transcripts/nossenson-2016 summaries | head -60; python tools/readme_row.py nossenson-2016; wc -c attempts/nossenson-2016-01.yaml claims/nossenson-2016.yaml
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/290fb580-cad1-4c79-acf3-faa173d3e82a/tool-results/bxcqbalz9.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'bst-1' in v for v in o.values()): print(json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if 'bst-1' in k: print(k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nossenson-2016-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/nossenson-2016.yaml"
}
```

```
(Bash completed with no output)
```

```
1	# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
2	# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
7	# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
8	# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
9	# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
10	# its Table 1. Its figures were not available as images, so no value or curve was read from them.
11	# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
12	# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
13	#
14	# Code: the main text links none. The archive's documentation says that the detector code is
15	# distributed with the data (MUA_detector_code.zip, top script
16	# MUA_real_data_detection_carmen_test_bench.m). It was NOT read, because it is one of the dataset's
17	# files, which a reader does not open. A detail called open below is open in the paper; that code
18	# may settle it, and the protocol then says to follow it where the Methods are silent.
19	#
20	# The data the paper used: 20 multi-unit recordings from the inferior colliculus and pontine
[... 485 more lines not kept]
```

```
1	schema_version: 3
2	id: nossenson-2016-01
3	datasets:
4	- archive: crcns
5	  id: bst-1
6	  version: unversioned
7	  doi: 10.6080/K0HT2M77
8	  relation: primary
9	paper: doi:10.1016/j.neucom.2015.10.007
10	date: 2026-12-22
11	entry: nossenson-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 965 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/{adams-2017-01,aimon-2019-01,alasfour-2024-01}.md
```

```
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
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/{allen-2026-01,alonso-2020-01}.md; ls -la transcripts/nossenson-2016; ls summaries | head; python tools/readme_row.py nossenson-2016; grep -n -i 'bst-1\|bst_1' -r targets | cut -c1-600 | head
```

**Agent calls Bash**

```bash
cat transcripts/nossenson-2016/author-report.md
```

```
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
of the arena and longer hunts under acute-OA, fewer attacks on prey under both,
[... 220 more lines not kept]
```

```
The attempt on nossenson-2016 is finished: all 25 claims were tested and none is blocked. 16 are reproduced, 7 partially reproduced and 2 not reproduced; 9 outcomes rest on an assumption. The entry runs clean in 53 minutes, its checks give 0 errors, and the handover is built. I have not committed or verified anything.

## 1. Outcomes

"Assumed" marks an outcome that rests on a method choice the paper leaves open.

| Claim | Outcome | Assumed | Main number |
|---|---|---|---|
| outliers-in-13-of-20-files | Not reproduced | | 19 of 20 |
| fig4-wider-histogram-during-stimulus | Reproduced | | 20 of 20, SD ratio 1.08 to 1.49 |
| fig4-gaussian-shape | Reproduced | yes | at least 91% overlap with a Gaussian |
| mean-response-near-zero | Reproduced | | 0.144 (paper 0.141) |
| fig5-variance-peak-and-plateau | Reproduced | | 20 of 20 |
| fig5-variance-undershoot-after-offset | Partially | | 12 of 20 in the data |
| fig5-model-fits-variance | Partially | | undershoot in the data in 12 of 20 |
| fig6-energy-noise-falls-with-memory | Reproduced | yes | 0.43, 0.22, 0.12 uWatt |
| fig6-likelihood-ratio-flat-baseline | Reproduced | | 0.058 against 0.071 to 0.096 |
| fig6b-shapes-after-onset | Reproduced | | peaks at 18, 68, 453 ms |
| fig6b-likelihood-ratio-drops-at-offset | Reproduced | | half fall in 7.7 ms against 10.8 to 147 ms |
| fig7a-model-detector-90-percent | Not reproduced | yes | PFA 0.0029 (paper below 5E-6) |
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c transcripts/nossenson-2016/*; for f in $(ls transcripts/nossenson-2016/*-report.md | grep -v author-report); do echo "=== $f"; head -c 14000 $f; done
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/290fb580-cad1-4c79-acf3-faa173d3e82a/tool-results/bhl58cz7w.txt

Preview (first 2KB):
  6628 transcripts/nossenson-2016/author-report.md
  3000 transcripts/nossenson-2016/author-revise-1-report.md
183966 transcripts/nossenson-2016/author-revise-1.md
  2779 transcripts/nossenson-2016/author-revise-2-report.md
178063 transcripts/nossenson-2016/author-revise-2.md
273644 transcripts/nossenson-2016/author.md
  2711 transcripts/nossenson-2016/claims-check-report.md
 26417 transcripts/nossenson-2016/claims-check.md
  2877 transcripts/nossenson-2016/claims-report.md
 50452 transcripts/nossenson-2016/claims.md
 11216 transcripts/nossenson-2016/verifier-1-report.md
 44997 transcripts/nossenson-2016/verifier-1.md
 12601 transcripts/nossenson-2016/verifier-2-report.md
 46984 transcripts/nossenson-2016/verifier-2.md
846335 total
=== transcripts/nossenson-2016/author-revise-1-report.md
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/nossenson-2016; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md; sed -n 2915,2965p ../../targets/crcns.json; ls ../../targets; ls ../../questions | grep noss
```

```
The revision of `nossenson-2016-01` is finished: 16 claims are now reproduced, 6 partially and 3 not, with none blocked. Before it was 16, 7 and 2. The entry's checks give 0 errors, the final run passed in 47 minutes, and the conclusions match its output. Nothing is committed.

## What changed the numbers
- **Fits:** The old likelihood search stopped early in many files, and in file 20 at its first step. I replaced it with one that starts from two points and keeps the highest likelihood. All 65 fits now converge.
- **Detector gains:** The main analysis now uses the gains of the paper's own covariance model, for every claim. The criterion asks for this, and the protocol puts the Methods before the code. The authors' code drops one term; its gains are shown beside the main results.

## Outcomes that changed

| Claim | Before | Now | Verifier (round 1) | With the code's gains |
|---|---|---|---|---|
| `fig7a-model-detector-90-percent` | not reproduced | reproduced (no false alarms) | not reproduced | not reproduced |
| `fig9b-model-better-after-removal` | partially | reproduced | reproduced | reproduced |
| `fig7-energy-near-optimal-from-one-percent` | reproduced | partially (0.0441, limit 0.044) | reproduced | reproduced |
| `fig9b-detection-at-low-false-alarm` | reproduced | not reproduced (0.596, paper 0.955) | reproduced | reproduced |
| `outlier-removal-restores-roc` | partially | not reproduced (9 of 19) | partially | 11 of 16; all are needed |

**Recorded disagreement:** `gap-large-only-at-low-false-alarm` stays partially reproduced (10 of 20), where the verifier has reproduced. With the code's gains it holds in 16 of 17 recordings, and would be reproduced only if files 10 to 12 also held.

**For round 2:** the choice of gains matters most. The code's gains come closer to the paper in file 5 and across recordings; the paper's model does in file 15. Neither set reproduces every claim.

[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/nossenson-2016/verifier-1-report.md
```

```
## A. Outcomes

The claims file has 25 claims. The notebook tests all 25 and blocks none. My outcomes are 18 reproduced, 5 partially reproduced, 2 not reproduced and 0 blocked.

"Code's gains" means the notebook's main runs (`clean`, `raw`). "Exact gains" means its `exact` variant.

| Claim | Outcome | Reason |
|---|---|---|
| outliers-in-13-of-20-files | not_reproduced | 19 of 20 recordings have a sample above 6 SD under both SD readings, against 13 ± 1.3 (cell 14). File 15, which should be clean, has one at 6.2 SD. Thirteen is reached only with post hoc rules (at least 3 samples, or above 8 SD). |
| fig4-wider-histogram-during-stimulus | reproduced | The SD is larger during the stimulus in 20 of 20 under all four readings, with ratios of 1.08 to 1.49 (cell 16). |
| fig4-gaussian-shape | reproduced | Overlap with the matched Gaussian is at least 0.912 everywhere, against the stated 0.90 assumption (cell 18). The outcome rests on that assumption, which is lenient (B9). |
| mean-response-near-zero | reproduced | The SD ratio is within 10% of 1/√n, and falls at every step, in 20 of 20 (cell 20). The peak reading gives only 4 to 7 of 20 within tolerance. |
| fig5-variance-peak-and-plateau | reproduced | Peak > steady > before in 20 of 20 on both the fitted and empirical curves, raw and clean. Empirical peak/steady is at least 1.97 (cell 22). |
| fig5-variance-undershoot-after-offset | partially_reproduced | On the empirical curve, undershoot and return hold in 12 of 20, which is "most" (cell 24). The 20 of 20 on the fitted curve is imposed by the model. |
| fig5-model-fits-variance | partially_reproduced | Both fits show all the features. The empirical curve shows the peak and plateau in 20 of 20 but the undershoot in only 12, and the criterion needs both in all 20 (cell 26). |
| fig6-energy-noise-falls-with-memory | reproduced | Reading (b) gives 0.428 > 0.221 > 0.117. Reading (a) fails because the Ts/2 decay raises its noise, as the criterion anticipates (cell 29). |
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/nossenson-2016/verifier-2-report.md
```

```
Cell numbers are 0-based positions in the re-executed notebook, counting markdown cells. By the claims file and the attempt record there are 25 claims, with 16 stated as reproduced, 6 partially reproduced and 3 not reproduced. 10 outcomes are marked `assumed: true`.

**Main result: the text and the outputs come from different runs.** The conclusions, Summary, README and record quote detector numbers that the re-executed outputs do not show, and three stated outcomes fail on the printed numbers.
- The clearest case is the file 5 fit. The text says the other start's log likelihood is 35 lower. Cell 12 prints a difference of -0.00, with all four searches at the same value.
- That shared solution behaves like the one the text calls inferior: its PD at 1.178E-4 is 0.
- The likely cause is that the search ends in a different local maximum from run to run. The outputs cannot prove this. The record's response says the old search "differed between runs"; the new one appears to as well.

## 1. Outcomes and assumptions

| Claim | Stated | Agree? | Reason |
|---|---|---|---|
| outliers-in-13-of-20-files | not reproduced | yes | 19 of 20 (cell 15) |
| fig4-wider-histogram-during-stimulus | reproduced | yes | 20 of 20, four readings (cell 18) |
| fig4-gaussian-shape | reproduced, assumed | yes | Overlap at least 0.912 (cell 21). The 90% limit is stated and lenient, and now described so. |
| mean-response-near-zero | reproduced | yes | 20 of 20 by SD (cell 24) |
| fig5-variance-peak-and-plateau | reproduced | yes | 20 of 20 (cell 27) |
| fig5-variance-undershoot-after-offset | partial | yes | 12 of 20 in the data (cell 30) |
| fig5-model-fits-variance | partial | yes | The same 12 of 20 (cell 33) |
| fig6-energy-noise-falls-with-memory | reproduced, assumed | yes | 0.428 > 0.221 > 0.117 under (b) (cell 37). The criterion allows (b). |
| fig6-likelihood-ratio-flat-baseline | reproduced | yes | 0.025 against at least 0.071 under (b) (cell 40) |
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md summaries/a[dil]*.md; grep -c catalystneuro targets/dandisets.json; grep -n '"catalystneuro"' targets/crcns.json | head -3; grep -ln 'CRCNS' docs/pilot-notes/* | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions an
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Fifteen claims reproduced on the dataset, four partially, six not reproduced and none blocked. Ten outcomes rest on an assumption, seven of them on the Kalman gains of the model based detector, which were taken from the paper's covariance model where the authors' code drops a term of it, or on this attempt's own settings for the fit; the others are the 90% limit for a Gaussian-like histogram, the reading of noise as the spread over responses before onset, and file 5 as the recording meant for the effect of outliers. The first verification round agreed with 23 of the 25 outcomes and gave `fig9b-model-better-after-removal` and `gap-large-only-at-low-false-alarm` as reproduced where the record had partially reproduced. The second round agreed with 22 and gave those two and `model-better-in-19-of-20` as not reproduced; the author took all three and proposed nothing further, so there was no third round. CRCNS has no published version of bst-1, recorded as `unversioned`. The paper, Nossenson, Magal and Messer, "Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications" (Neurocomputing), takes 20 multi-unit recordings from the inferior colliculus and pontine nucleus of 8 anesthetized rats during white noise stimuli, describes how the response variance follows the stimulus, and compares a model based detector built from Kalman filters with a simple energy detector. It reports that the model based detector is better in 19 of 20 recordings once outliers are removed, mainly at very low false alarm probabilities (PFA), and that the energy detector is close to optimal above that and less affected by outliers. The claims were written from the version of record and the supplement's text, which is reproduced in the archive's documentation without its figures; the authors' detector code is one of the dataset's files, and the author read it for details the paper leaves open, among them the detector's register range and onset prior. All claims could be tested. The variance peaks after onset and settles above its earlier level in 20 of 20 recordings, but the undershoot after offset with a return is in the data in only 12 of 20, so that claim and the model's fit to the variance are partial. In file 15 the model based detector reaches 90% detection with no false alarm among 998,873 stimulus-free samples (paper below 5E-6), and the Ts/8 energy detector at a PFA of 0.0075 (paper 0.007); with the gains of the authors' code the first would need 0.0014 and fail. `fig7-energy-near-optimal-from-one-percent` is partial because the difference at PFA 0.01 is 0.04399 over the whole recording and 0.04415 after the first 10 stimuli, on either side of the limit of 0.044. In file 5 the outliers cost the model based detector up to 0.94 of detection probability and the energy detectors 0.32, 0.58 and 0.19, though the median over the 19 recordings with outliers does not agree. After outlier removal the model based detector is better in at most 11 of 20 recordings, and its lead is larger at PFA 1.178E-4 than anywhere from 0.01 up in 10 of 20 (12 after the first 10 stimuli) where 19 are needed; with the code's gains that order holds in 16 of 17, files 10 to 12 being left out of that variant for computing time. In file 5 the detector finds 0.596 of the stimulus time at PFA 1.178E-4 against 0.955 in the paper, as 2105 of its 2125 false alarm samples at 90% detection are in two stretches that begin 6 ms after removed outliers; setting 5 ms on each side to zero as well, which the paper does not describe, gives 0.883, within tolerance. The count of recordings with outliers is 19 against 13, and in recording 1 the curves cross at 0.70 against 0.5. Round 1 found that the main runs used the code's gains where the criterion asks for those of the fitted model, that file 20's likelihood search had stopped at its first step and that six fits had stopped at the cap of 150 iterations; in reply the paper's gains became the main analysis for every claim and the search was replaced, which changed five outcomes, among them `fig7a-model-detector-90-percent` to reproduced and `fig9b-detection-at-low-false-alarm` to not reproduced. Round 2 found that the text and the outputs came from different runs, as the likelihood has many local maxima and the one reached depended on rounding, which differs between processors; in reply each fit became the best of twelve starts with the arithmetic pinned, though no run on a second machine was made, and restarts on file 5 found fits 119 to 222 higher in log likelihood, four of the five, the highest among them, reversing the order of Figure 9b. The highest maximum is not shown to be found, and for files 2, 6, 8 and 19 the run that round 2 read had reached fits 4 to 235 higher than the final ones. The author asked a reader no questions. The notebook ran in 53 minutes at first, twice, as a wrong number in one conclusion forced a full rerun, in 47 minutes after round 1 and in 50 minutes at the end.

The headers give the unit of every electrode channel as volt with scale 1, but the values are 16 bit integers with a constant offset of up to 172 counts; the conversion (10 V range, gain 10,000) is only in the authors' code, and the traces of files 15 to 19 have an SD of 1400 to 1530 counts against 243 to 504 in the others, with nothing saying whether their gain was the same (major). Nothing links the 20 recordings to the paper's 8 rats, and only five source file names mention a rat number (files 10 to 12, 13 and 20), so results cannot be broken down by animal (major). Files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where the documentation says that files 1 to 14 hold four; the finding was rated major and lowered to minor in round 2. The documentation places the stimulus times in channel 2, titled Tone, but in files 1 to 9 they are in channel 9, titled CS, and in files 1 to 6 channel 2 is an electrode channel. The recordings are sampled at 10 to 41.7 kHz, where the paper says 15 kHz, and the headers give the right intervals. Supplement Table 1 lists file 20 as a tetrode recording, but the file has 8 electrode channels, and its onset intervals are 2.45, 3.08 and 6.45 s where the table gives only their mean, 5.2236 s (all minor). The authors' code differs from the paper: its Kalman gains drop a term of the paper's covariance model, it removes outliers beyond 5 SD of the steady response to the first 10 stimuli and not 6 SD, it applies stop bands at 150, 250 and 350 Hz to file 20 only and not at 250 and 450 Hz to all, and its top script reads a csv file that is not in the archive under that name. In the paper, the PFA of 0.035 given for Figure 8 is probably a misprint for the code's 0.0035, the outlier of file 5 is placed at about 77.5 s and at 77.73 s where the file has it at 77.38 s, and the Methods give 60 stimuli per recording where files 1, 2, 9 and 20 have 56, 43, 47 and 144. Seven questions are put to the paper's authors: which Kalman gains the detector behind the figures used, over which PFA range and which part of each recording the ROC curves were compared, how the noise level of Figure 6 was judged, by what measure the histograms were judged Gaussian-like, how the 13 files with outliers were identified, whether more than the samples beyond six SD was set to zero around an outlier, and how the likelihood search was started and stopped and what parameters it gave.

The author's points on the protocol: the authors' code is one of the dataset's files, which the reader of the claims step may not open, so the claims file leaves open details that the code settles; accepting any matching reading is stated for reported numbers, while method details need agreement or an assumption, and some choices are both; the precedence rule does not cover code that conflicts with the paper's model but not its text; "better at every PFA" has no tolerance, so reversals of 0.0003 count as failures; some criteria define no partial outcome, and the general definition was used; the rule for `measured` does not cover the case where no reading matches; pinning a published version does not fit CRCNS, and `unversioned` was used with the MD5s listed in the header; the ten-minute runtime target cannot be reached for this detector; and any edit of the text forces a full rerun, 53 minutes for one corrected number.
E
{ echo "# nossenson-2016, Nossenson et al. 2016"; echo; python3 - <<'P'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
print('\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t))
P
} > docs/pilot-notes/nossenson-2016-01.md
printf '%s\n' "The paper's finding that multi-unit variance peaks after sound onset and settles above baseline held up in every recording, but its main comparison of detectors held up only in part. In the paper's example recordings, the model based detector reached high detection with almost no false alarms, and outliers hurt it more than the simple energy detector. With outliers removed it beat the energy detector in at most 11 of 20 recordings, against 19 in the paper, and its advantage was not consistently largest at very low false alarm rates. The most likely reason is signal left beside the removed outliers, as the paper describes zeroing only the outlying samples. The drop in variance below baseline after the sound ended appeared in most recordings, not all." > summaries/nossenson-2016-01.md
wc -w summaries/nossenson-2016-01.md; grep -niE '—|–|\brather\b|\*\*' docs/pilot-notes/nossenson-2016-01.md summaries/nossenson-2016-01.md; git status --short | head; wc -w docs/pilot-notes/{nossenson-2016-01,alonso-2020-01}.md
grep -c 'ASSUMPTION, the Kalman' attempts/nossenson-2016-01.yaml; grep -c 'assumed: true' attempts/nossenson-2016-01.yaml
```

```
126 summaries/nossenson-2016-01.md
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
 1490 docs/pilot-notes/nossenson-2016-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 2949 total
7
10
```

**Agent calls Bash**

```bash
printf '%s\n' "The paper's finding that multi-unit variance peaks after sound onset and settles above baseline held up in every recording, but its main comparison of detectors held up only in part. In the paper's example recordings, the model based detector reached high detection with almost no false alarms, and outliers hurt it more than the simple energy detector. With outliers removed it beat the energy detector in at most 11 of 20 recordings, against 19 in the paper, and its advantage was not consistently largest at very low false alarm rates. The most likely reason is signal left beside the removed outliers, as the paper describes zeroing only the outlying samples. The variance drop after sound offset appeared in most recordings." > summaries/nossenson-2016-01.md
python3 - <<'P'
import re
p='docs/pilot-notes/nossenson-2016-01.md'
s=open(p).read()
n=re.sub(r'drops\s+a\s+term\s+of\s+it,\s+or\s+on\s+this',"drops a term of it, and on this",s,count=1)
assert n!=s
import textwrap
h,*ps=n.strip().split('\n\n')
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
P
wc -w summaries/nossenson-2016-01.md; git status --short docs summaries; cat docs/pilot-notes/nossenson-2016-01.md
```

```
120 summaries/nossenson-2016-01.md
?? docs/pilot-notes/nossenson-2016-01.md
?? summaries/nossenson-2016-01.md
# nossenson-2016, Nossenson et al. 2016

Fifteen claims reproduced on the dataset, four partially, six not reproduced
and none blocked. Ten outcomes rest on an assumption, seven of them on the
Kalman gains of the model based detector, which were taken from the paper's
covariance model where the authors' code drops a term of it, and on this
attempt's own settings for the fit; the others are the 90% limit for a
Gaussian-like histogram, the reading of noise as the spread over responses
before onset, and file 5 as the recording meant for the effect of outliers. The
first verification round agreed with 23 of the 25 outcomes and gave
`fig9b-model-better-after-removal` and `gap-large-only-at-low-false-alarm` as
reproduced where the record had partially reproduced. The second round agreed
with 22 and gave those two and `model-better-in-19-of-20` as not reproduced;
the author took all three and proposed nothing further, so there was no third
round. CRCNS has no published version of bst-1, recorded as `unversioned`. The
paper, Nossenson, Magal and Messer, "Detection of stimuli from multi-neuron
activity: Empirical study and theoretical implications" (Neurocomputing), takes
[... 98 more lines not kept]
```

**Agent**

The notes are done. The summary is one word over its limit, so I'm trimming it.

**Agent calls Bash**

```bash
sed -i 's/ held up in every recording, but its main comparison of detectors held up only in part/ held up in every recording, but its main detector comparison held up only in part/; s/almost no false alarms/few false alarms/' summaries/nossenson-2016-01.md; wc -w summaries/nossenson-2016-01.md; cat summaries/nossenson-2016-01.md
```

```
118 summaries/nossenson-2016-01.md
The paper's finding that multi-unit variance peaks after sound onset and settles above baseline held up in every recording, but its main detector comparison held up only in part. In the paper's example recordings, the model based detector reached high detection with few false alarms, and outliers hurt it more than the simple energy detector. With outliers removed it beat the energy detector in at most 11 of 20 recordings, against 19 in the paper, and its advantage was not consistently largest at very low false alarm rates. The most likely reason is signal left beside the removed outliers, as the paper describes zeroing only the outlying samples. The variance drop after sound offset appeared in most recordings.
```

**Agent**

`docs/pilot-notes/nossenson-2016-01.md`:

# nossenson-2016, Nossenson et al. 2016

Fifteen claims reproduced on the dataset, four partially, six not reproduced and none blocked. Ten outcomes rest on an assumption, seven of them on the Kalman gains of the model based detector, which were taken from the paper's covariance model where the authors' code drops a term of it, and on this attempt's own settings for the fit; the others are the 90% limit for a Gaussian-like histogram, the reading of noise as the spread over responses before onset, and file 5 as the recording meant for the effect of outliers. The first verification round agreed with 23 of the 25 outcomes and gave `fig9b-model-better-after-removal` and `gap-large-only-at-low-false-alarm` as reproduced where the record had partially reproduced. The second round agreed with 22 and gave those two and `model-better-in-19-of-20` as not reproduced; the author took all three and proposed nothing further, so there was no third round. CRCNS has no published version of bst-1, recorded as `unversioned`. The paper, Nossenson, Magal and Messer, "Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications" (Neurocomputing), takes 20 multi-unit recordings from the inferior colliculus and pontine nucleus of 8 anesthetized rats during white noise stimuli, describes how the response variance follows the stimulus, and compares a model based detector built from Kalman filters with a simple energy detector. It reports that the model based detector is better in 19 of 20 recordings once outliers are removed, mainly at very low false alarm probabilities (PFA), and that the energy detector is close to optimal above that and less affected by outliers. The claims were written from the version of record and the supplement's text, which is reproduced in the archive's documentation without its figures; the authors' detector code is one of the dataset's files, and the author read it for details the paper leaves open, among them the detector's register range and onset prior. All claims could be tested. The variance peaks after onset and settles above its earlier level in 20 of 20 recordings, but the undershoot after offset with a return is in the data in only 12 of 20, so that claim and the model's fit to the variance are partial. In file 15 the model based detector reaches 90% detection with no false alarm among 998,873 stimulus-free samples (paper below 5E-6), and the Ts/8 energy detector at a PFA of 0.0075 (paper 0.007); with the gains of the authors' code the first would need 0.0014 and fail. `fig7-energy-near-optimal-from-one-percent` is partial because the difference at PFA 0.01 is 0.04399 over the whole recording and 0.04415 after the first 10 stimuli, on either side of the limit of 0.044. In file 5 the outliers cost the model based detector up to 0.94 of detection probability and the energy detectors 0.32, 0.58 and 0.19, though the median over the 19 recordings with outliers does not agree. After outlier removal the model based detector is better in at most 11 of 20 recordings, and its lead is larger at PFA 1.178E-4 than anywhere from 0.01 up in 10 of 20 (12 after the first 10 stimuli) where 19 are needed; with the code's gains that order holds in 16 of 17, files 10 to 12 being left out of that variant for computing time. In file 5 the detector finds 0.596 of the stimulus time at PFA 1.178E-4 against 0.955 in the paper, as 2105 of its 2125 false alarm samples at 90% detection are in two stretches that begin 6 ms after removed outliers; setting 5 ms on each side to zero as well, which the paper does not describe, gives 0.883, within tolerance. The count of recordings with outliers is 19 against 13, and in recording 1 the curves cross at 0.70 against 0.5. Round 1 found that the main runs used the code's gains where the criterion asks for those of the fitted model, that file 20's likelihood search had stopped at its first step and that six fits had stopped at the cap of 150 iterations; in reply the paper's gains became the main analysis for every claim and the search was replaced, which changed five outcomes, among them `fig7a-model-detector-90-percent` to reproduced and `fig9b-detection-at-low-false-alarm` to not reproduced. Round 2 found that the text and the outputs came from different runs, as the likelihood has many local maxima and the one reached depended on rounding, which differs between processors; in reply each fit became the best of twelve starts with the arithmetic pinned, though no run on a second machine was made, and restarts on file 5 found fits 119 to 222 higher in log likelihood, four of the five, the highest among them, reversing the order of Figure 9b. The highest maximum is not shown to be found, and for files 2, 6, 8 and 19 the run that round 2 read had reached fits 4 to 235 higher than the final ones. The author asked a reader no questions. The notebook ran in 53 minutes at first, twice, as a wrong number in one conclusion forced a full rerun, in 47 minutes after round 1 and in 50 minutes at the end.

The headers give the unit of every electrode channel as volt with scale 1, but the values are 16 bit integers with a constant offset of up to 172 counts; the conversion (10 V range, gain 10,000) is only in the authors' code, and the traces of files 15 to 19 have an SD of 1400 to 1530 counts against 243 to 504 in the others, with nothing saying whether their gain was the same (major). Nothing links the 20 recordings to the paper's 8 rats, and only five source file names mention a rat number (files 10 to 12, 13 and 20), so results cannot be broken down by animal (major). Files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where the documentation says that files 1 to 14 hold four; the finding was rated major and lowered to minor in round 2. The documentation places the stimulus times in channel 2, titled Tone, but in files 1 to 9 they are in channel 9, titled CS, and in files 1 to 6 channel 2 is an electrode channel. The recordings are sampled at 10 to 41.7 kHz, where the paper says 15 kHz, and the headers give the right intervals. Supplement Table 1 lists file 20 as a tetrode recording, but the file has 8 electrode channels, and its onset intervals are 2.45, 3.08 and 6.45 s where the table gives only their mean, 5.2236 s (all minor). The authors' code differs from the paper: its Kalman gains drop a term of the paper's covariance model, it removes outliers beyond 5 SD of the steady response to the first 10 stimuli and not 6 SD, it applies stop bands at 150, 250 and 350 Hz to file 20 only and not at 250 and 450 Hz to all, and its top script reads a csv file that is not in the archive under that name. In the paper, the PFA of 0.035 given for Figure 8 is probably a misprint for the code's 0.0035, the outlier of file 5 is placed at about 77.5 s and at 77.73 s where the file has it at 77.38 s, and the Methods give 60 stimuli per recording where files 1, 2, 9 and 20 have 56, 43, 47 and 144. Seven questions are put to the paper's authors: which Kalman gains the detector behind the figures used, over which PFA range and which part of each recording the ROC curves were compared, how the noise level of Figure 6 was judged, by what measure the histograms were judged Gaussian-like, how the 13 files with outliers were identified, whether more than the samples beyond six SD was set to zero around an outlier, and how the likelihood search was started and stopped and what parameters it gave.

The author's points on the protocol: the authors' code is one of the dataset's files, which the reader of the claims step may not open, so the claims file leaves open details that the code settles; accepting any matching reading is stated for reported numbers, while method details need agreement or an assumption, and some choices are both; the precedence rule does not cover code that conflicts with the paper's model but not its text; "better at every PFA" has no tolerance, so reversals of 0.0003 count as failures; some criteria define no partial outcome, and the general definition was used; the rule for `measured` does not cover the case where no reading matches; pinning a published version does not fit CRCNS, and `unversioned` was used with the MD5s listed in the header; the ten-minute runtime target cannot be reached for this detector; and any edit of the text forces a full rerun, 53 minutes for one corrected number.

`summaries/nossenson-2016-01.md`:

The paper's finding that multi-unit variance peaks after sound onset and settles above baseline held up in every recording, but its main detector comparison held up only in part. In the paper's example recordings, the model based detector reached high detection with few false alarms, and outliers hurt it more than the simple energy detector. With outliers removed it beat the energy detector in at most 11 of 20 recordings, against 19 in the paper, and its advantage was not consistently largest at very low false alarm rates. The most likely reason is signal left beside the removed outliers, as the paper describes zeroing only the outlying samples. The variance drop after sound offset appeared in most recordings.

`targets/dandisets.json` has no entry for bst-1, so I took the `catalystneuro` field from `targets/crcns.json`. It is empty there, so the notes have no conversion sentence.

## End of run

16 turns, 2 minutes, $1.13 at API prices, result: success.
