# moerel-2022 · claims · run 52525671081

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -80; wc paper/*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 25,
 "limit": 175
}
```

```
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
[... 155 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-022-10687-x.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text and Methods are present, and the paper cites no supplement. Next I'll read the linked analysis code on OSF.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf; cd $TMPDIR/osf; curl -sSL -m 60 "https://api.osf.io/v2/nodes/5b8k6/" | head -c 1500; echo; curl -sSL -m 60 "https://api.osf.io/v2/nodes/5b8k6/files/osfstorage/?page[size]=100" -g | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for f in d['data']: a=f['attributes'];print(a['kind'],a['materialized_path'],a.get('size'),a.get('date_modified'),(a.get('extra')or{}).get('hashes',{}).get('sha256'),f['links'].get('download'),f['id'])"; curl -sSL -m 60 "https://api.osf.io/v2/nodes/5b8k6/children/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for id in 62180e54b702cd02e1fc3b4e 62180ffe7f41120325fa1ea9; do curl -gsSL -m 60 "https://api.osf.io/v2/nodes/5b8k6/files/osfstorage/$id/?page[size]=100" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for f in d['data']: a=f['attributes'];print(a['kind'],a['materialized_path'],a.get('size'),a.get('date_modified'),(a.get('extra')or{}).get('hashes',{}).get('sha256'),f['links'].get('download'),f['id'])"; done
```

Result: the fetched text is not kept.

**Agent**

I'll read only the four code files. The results files hold per-participant values derived from the data, so I'm leaving those closed.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for p in "gxmca step1" "mdhf9 step2" "jyd8q step3" "v9ekr step4"; do set -- $p; curl -sSL -m 60 -o $2.m https://osf.io/download/$1/; echo "=== $2"; sha256sum $2.m; cat -n $2.m; done
```

**Agent calls Bash**

```bash
ls papers/ | head; cat papers/datasets/moerel-2022.yaml; ls claims | grep -i -E "grootswagers|openneuro|moerel"; ls -t claims | head -3; grep -l "openneuro" claims/*.yaml | head -5; grep -l -i "bayes factor" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-022-10687-x
title: The time-course of feature-based attention effects dissociated from temporal expectation and target-related
  processes
datasets:
- archive: openneuro
  id: ds004043
  relation: primary
grootswagers-2024.yaml
zynudheen-2026.yaml
[... 17 more lines not kept]
```

**Agent**

The code settles most of the open choices. Two still depend on defaults in functions it calls: the LDA regularisation, and which Bayes factor the R wrapper returns. I'll look those up.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/tb; cd $TMPDIR/tb
curl -sSL -m 60 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/cosmo_classify_lda.m | head -190
curl -sSL -m 60 "https://api.github.com/repos/CoSMoMVPA/CoSMoMVPA/commits?path=mvpa/cosmo_classify_lda.m&per_page=5" | grep -E '"(sha|date)"' | head -20
curl -sSL -m 60 "https://api.github.com/search/repositories?q=bayesfactor_R_wrapper" | head -c 1500
for r in LinaTeichmann1/BFF_repo/master tijlgrootswagers/bayesfactor_R_wrapper/master LinaTeichmann1/BFF_repo/main; do echo "== $r"; curl -sSL -m 30 https://raw.githubusercontent.com/$r/bayesfactor_R_wrapper.m | head -100; done
curl -sSL -m 30 "https://api.github.com/repos/LinaTeichmann1/BFF_repo/git/trees/HEAD?recursive=1" | grep '"path"'
```

**Agent calls Bash**

```bash
head -75 claims/grootswagers-2024.yaml; grep -n -i "SD\b" claims/grootswagers-2024.yaml claims/hassall-2022.yaml claims/holtze-2022.yaml claims/dimakopoulos-2022.yaml | head -20; grep -n -A5 "expected:" claims/hassall-2022.yaml | head -40
```

Result: the fetched text is not kept.

```
# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
# OpenNeuro ds004357.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
#
# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
#
# Data the paper used. EEG: 16 participants (11 female, 5 male, 18 to 27 years), 128 channels, BrainVision
# ActiChamp, online reference FCz, 1000 Hz. 256 gratings, all combinations of 4 orientations (22.5, 67.5,
# 112.5, 157.5 degrees), 4 spatial frequencies (2.17, 1.58, 0.98, 0.39 cycles per degree), 4 colours (RGB
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb; curl -sSL -m 30 https://raw.githubusercontent.com/LinaTeichmann1/BFF_repo/HEAD/codes/local_functions/bayesfactor_R_wrapper.m; curl -sSL -m 30 "https://api.github.com/repos/LinaTeichmann1/BFF_repo/commits?per_page=1" | grep -m1 sha; curl -sSL -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9050682/fullTextXML" | grep -o -i 'supplementary[^<]\{0,80\}' | head; ls -d ~/work/encore-registry/encore-registry/paper
```

Result: the fetched text is not kept.

**Agent**

Both defaults are settled, so nothing blocks writing the file.

**Agent calls Write**

```json
{
 "file_path": "claims/moerel-2022.yaml",
 "content": "# Claims for Moerel, Grootswagers, Robinson, Shatek, Woolgar, Carlson & Rich (2022), Scientific Reports,\n# tested on OpenNeuro ds004043.\n# Provenance: written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-29, protocol as stated in docs/protocol.md.\n#\n# Text read: the version of record as served by PubMed Central (PMC9050682, JATS flattened to text), main\n# text, Methods and all figure legends. The text cites no supplement. No PDF or figure image was supplied,\n# so no claim rests on reading a curve from a figure.\n#\n# Code read: the paper's OSF project 10.17605/OSF.IO/5B8K6, folder code/, files dated 2022-02-24. OSF has\n# no commits, so the files are pinned by the start of their SHA-256: step1_preprocessing.m (8c8cfbdf),\n# step2_run_decoding.m (8a02849c), step3_summarise_results.m (318feaac), step4_stats.m (a470152f). There is\n# no code for the behaviour, for the onset times or for the figures. The project's folder results/\n# (per-participant decoding outputs) was listed and not opened. Two functions the code calls were read for\n# their defaults: cosmo_classify_lda.m (github.com/CoSMoMVPA/CoSMoMVPA, master, last changed in 8c328fba,\n# 2025) and bayesfactor_R_wrapper.m (github.com/LinaTeichmann1/BFF_repo at 863eb8d7; the paper does not say\n# which copy it used). The dataset's data and files were not looked at.\n#\n# Data the paper used: EEG of 20 healthy adults (12 female, 8 male; 19 right-handed; mean age 23.80 years,\n# range 18 to 59), 64 electrodes, BrainVision ActiChamp, 1000 Hz, online reference Cz, one session. Stimuli\n# are overlaid blue and orange line gratings, 100 ms each, always 45 degrees apart. Non-target orientations\n# are 22.5, 67.5, 112.5 and 157.5 degrees, 8 combinations. There are 64 sequences, each with a cued target\n# (0 or 90 degrees, blue or orange). The interval between stimuli (ISI) is constant at 200 ms in half of the\n# sequences, and takes one of 13 values from 100 to 300 ms in the other half. Each sequence has 104\n# non-target stimuli for analysis, 1 or 2 targets, 1 or 2 foils (target orientation in the uncued colour),\n# and padding stimuli (4 at the start and end, 3 before and 4 after each target or foil). Participants\n# pressed a button to targets. Variables the code reads from the event list are is_target, ori_pair_num,\n# timing_predictability (1 constant, 2 varied), att_ori, unatt_ori and stream_number.\n#\n# Method shared by the EEG claims. Criteria call it \"the shared method\" and name what they add.\n# - Trials (Methods, Stimuli and design; step2, is_target==0): the 104 non-target stimuli of each sequence.\n#   Targets, foils and padding are removed.\n# - Preprocessing (Methods, EEG acquisition and pre-processing; step1): Hamming windowed FIR filters, 0.1 Hz\n#   high pass and 100 Hz low pass (EEGLAB pop_eegfiltnew, default order), average reference, downsampling to\n#   250 Hz, epochs from -100 to 800 ms around stimulus onset. The code adds Cz back as a channel, and\n#   re-references before filtering where the Methods filter first; both steps are linear, so the order\n#   should not matter. Neither text nor code applies a baseline correction, artefact rejection, or channel\n#   interpolation, so none is applied.\n# - Decoding (Methods, Decoding analysis; Figure 1B legend; step2): per participant and time point, all\n#   channels, regularised linear discriminant analysis, leave-one-sequence-out cross-validation, accuracy.\n#   Cued orientation is decoded as 22.5 against 112.5 and as 67.5 against 157.5 degrees; uncued orientation\n#   likewise, within the same analysis groups. Accuracies are averaged over the two pairs; chance is 50%. The\n#   Methods do not give the regularisation; the code leaves the CoSMoMVPA default, 0.01 (that fraction of\n#   the mean variance is added to the diagonal of the pooled within-class covariance).\n# - Conditions: cued and uncued over all sequences (\"collapsed\"); or separately trained and tested within\n#   the constant and within the varied ISI sequences. The constant and the varied ISI time-courses of Figure\n#   3 are the mean of the cued and uncued accuracies of that ISI condition (Methods; step3).\n# - Bayes factors (Methods, Statistical inference; step4): at each time point, one-sample ttestBF of the R\n#   package BayesFactor over the 20 participants, against the point null d = 0. Directional tests use a\n#   half-Cauchy of width 0.707 with 0 < d < 0.5 excluded, nullInterval=c(0.5,Inf), first Bayes factor\n#   returned. The interaction uses the whole Cauchy with -0.5 < d < 0.5 excluded, nullInterval=c(-0.5,0.5),\n#   the complementary (second) Bayes factor returned.\n# - Thresholds (Methods, Statistical inference): BF > 10 strong evidence for the alternative, BF < 1/10\n#   strong evidence for the null, between them inconclusive (Figure 2 legend).\n# - Onset (Methods, Statistical inference): the second consecutive time point with BF > 10, that is, the\n#   later point of the first such pair. Neither text nor code says where the search starts. Two readings are\n#   allowed. (S1) from stimulus onset, 0 ms, as the onsets are given \"after stimulus onset\"; (S2) from the\n#   start of the epoch, -100 ms, as Bayes factors were computed \"for each point in time\". They differ only\n#   if a pair of points before 4 ms has BF > 10.\n# The bootstrap confidence intervals are for plotting only (Methods) and no claim uses them.\n#\n# Tolerances are 10% of the reported value. For the behavioural means the paper gives an SD and a range over\n# participants. These describe the spread of the participants, not the uncertainty of the mean, and the test\n# uses the same participants, so they do not set the tolerance.\n#\n# The paper gives Bayes factors only as thresholds, and no p-value or confidence interval in numbers, so no\n# claim has a `statistics` field. It gives no rule for a partial result; the rules that separate reproduced,\n# partially reproduced and not reproduced are the registry's wherever no passage is cited.\n#\n# Oddity in the paper: the RGB values printed for blue (239, 159, 115) and orange (72, 179, 217) look\n# swapped. No claim uses them.\n#\n# Not made into claims: the remark that the few time points favouring constant ISI are \"likely driven by more\n# sustained decoding of the uncued orientation in the constant condition\" (Discussion, paragraph 4), an\n# explanation offered without a measure; comparisons with earlier studies; and the channel searchlight\n# that the code computes and the paper does not report.\nschema_version: 2\npaper: doi:10.1038/s41598-022-10687-x\nclaims:\n- id: behaviour-hit-rate\n  statement: Participants detected the targets with a mean hit rate of 60.96% in the constant interval\n    condition and 58.06% in the varied interval condition.\n  source: Results, paragraph 1\n  quote: Participants performed the target-detection task in the constant interval condition with a mean\n    hit rate of 60.96% (SD = 11.60%, range = 36.73–85.42%) ... On the varied interval condition, participants\n    had a mean hit rate of 58.06% (SD = 11.49%, range = 36.73–78.85%)\n  expected:\n  - quantity: mean hit rate, constant ISI\n    value: 60.96\n    tolerance: 6.1\n    unit: \"%\"\n  - quantity: mean hit rate, varied ISI\n    value: 58.06\n    tolerance: 5.81\n    unit: \"%\"\n  criterion: Per participant and ISI condition, the percentage of target events with a button press within\n    2000 ms after target onset (Results, paragraph 1), then the mean over the 20 participants. The paper's\n    code does not cover behaviour. Reproduced when both means are within tolerance, partially reproduced\n    when one is. The SD and range over participants are reported beside the paper's.\n- id: behaviour-foil-false-alarms\n  statement: Participants responded to foils, which show the target orientation in the uncued colour, at a\n    mean rate of 11.12% in the constant and 9.89% in the varied interval condition.\n  source: Results, paragraph 1\n  quote: a mean false alarm rate on foils (target orientation in uncued colour) of 11.12% (SD = 6.46%, range\n    = 0.00–28.26%) ... a mean false alarm rate on foils of 9.89% (SD = 6.43, range = 0.00–25.00%)\n  expected:\n  - quantity: mean false alarm rate on foils, constant ISI\n    value: 11.12\n    tolerance: 1.11\n    unit: \"%\"\n  - quantity: mean false alarm rate on foils, varied ISI\n    value: 9.89\n    tolerance: 0.99\n    unit: \"%\"\n  criterion: Per participant and ISI condition, the percentage of foil events with a button press within\n    2000 ms after foil onset (Results, paragraph 1), then the mean over the 20 participants. The paper does\n    not say what happens to a press that falls within 2000 ms of both a target and a foil. The readings are\n    (a) it counts for both events; (b) it counts only for the event that came last before it. Reproduced\n    when, under one reading, both means are within tolerance; partially reproduced when at most one mean is\n    within tolerance under any reading. Not reproduced when none is.\n- id: behaviour-nontarget-false-alarms\n  statement: False alarms on non-target trials were rare, with a mean rate of 0.34% in both interval\n    conditions.\n  source: Results, paragraph 1\n  quote: a mean false alarm rate on the non-target trials of 0.34% (SD = 0.41%, range 0.00–1.68%) ... a mean\n    false alarm rate on non-target trials of 0.34% (SD = 0.45%, range 0.03–1.95%)\n  expected:\n  - quantity: mean false alarm rate on non-target trials, constant ISI\n    value: 0.34\n    tolerance: 0.034\n    unit: \"%\"\n  - quantity: mean false alarm rate on non-target trials, varied ISI\n    value: 0.34\n    tolerance: 0.034\n    unit: \"%\"\n  criterion: Per participant and ISI condition, the button presses that are not within 2000 ms after a target\n    or foil (the window of Results, paragraph 1), as a percentage of non-target trials, then the mean over\n    the 20 participants. The paper does not say which trials form the denominator. The readings are (a) the\n    104 analysed non-target stimuli per sequence, 3328 per condition, which fits the printed range, as one\n    press in 3328 is 0.03%, 56 are 1.68% and 65 are 1.95%; (b) all non-target stimuli, padding included.\n    Reproduced when both means are within tolerance under one reading, partially reproduced when only one\n    mean is under any reading.\n- id: behaviour-discriminate-colours\n  statement: Participants were engaged in the task and told apart the orientations of the cued and the uncued\n    colour, responding more often to targets than to foils in both interval conditions.\n  source: Results, paragraph 1\n  quote: This indicates that the participants were engaged in the task and managed to discriminate between\n    the orientations of the cued and uncued colour.\n  depends_on:\n  - behaviour-hit-rate\n  - behaviour-foil-false-alarms\n  criterion: The paper draws this from the rates alone and reports no test. Reproduced when the mean hit\n    rate is above the mean false alarm rate on foils in both ISI conditions, under every reading of\n    behaviour-foil-false-alarms; partially reproduced when in one condition only. The number of participants\n    whose hit rate exceeds their foil rate is reported.\n- id: fig2a-cued-onset\n  statement: The orientation in the cued colour can be decoded above chance from 84 ms after stimulus onset.\n  source: Results, paragraph 2; Figure 2A and legend\n  quote: The cued orientation could be decoded from 84 ms after the onset of the stimulus, and the uncued\n    orientation from 80 ms after stimulus onset.\n  expected:\n    quantity: onset of above-chance decoding, cued orientation\n    value: 84\n    tolerance: 8.4\n    unit: ms\n  criterion: The shared method in the header, cued orientation collapsed over ISI conditions, directional\n    Bayes factor of accuracy against 50%. Reproduced when the onset, under reading S1 or S2, is within\n    tolerance; partially reproduced when there is an onset after 0 ms outside tolerance; not reproduced when\n    no two consecutive points have BF > 10.\n- id: fig2a-uncued-onset\n  statement: The orientation in the uncued colour can be decoded above chance from 80 ms after stimulus\n    onset.\n  source: Results, paragraph 2; Figure 2A and legend\n  quote: There was strong evidence for above chance decoding of both the cued and uncued orientation from\n    approximately 80 ms after stimulus onset (84 ms and 80 ms respectively).\n  expected:\n    quantity: onset of above-chance decoding, uncued orientation\n    value: 80\n    tolerance: 8\n    unit: ms\n  criterion: As fig2a-cued-onset, for the uncued orientation, with the same rules for the outcome.\n- id: fig2b-attention-onset\n  statement: Attention strengthens the coding of the cued compared with the uncued orientation from 232 ms\n    after stimulus onset, in an analysis of non-target trials only.\n  source: Results, paragraph 2; Figure 2B and legend\n  quote: There was strong evidence for an effect of attention, defined as stronger coding of the cued compared\n    to uncued orientation, from 232 ms\n  expected:\n    quantity: onset of the effect of attention, cued minus uncued\n    value: 232\n    tolerance: 23.2\n    unit: ms\n  criterion: The shared method in the header, both ISI conditions together. The measure is each participant's\n    cued minus uncued accuracy, with the directional Bayes factor (cued higher) against zero (Methods,\n    Statistical inference, paragraph 2; step4, bf_att_diff). Reproduced when the onset, under reading S1 or\n    S2, is within tolerance; partially reproduced when there is an onset after 0 ms outside tolerance; not\n    reproduced when no two consecutive points have BF > 10.\n- id: fig2-initially-equal\n  statement: The cued and uncued orientations are at first coded to a similar extent, from about 80 ms until\n    the effect of attention emerges.\n  source: Results, paragraph 2; Discussion, paragraph 1; Figure 2A and 2B\n  quote: This suggests the brain initially represented both the cued and uncued stimuli to a similar extent,\n    but later prioritised the processing of the attended information.\n  depends_on:\n  - fig2a-cued-onset\n  - fig2a-uncued-onset\n  - fig2b-attention-onset\n  criterion: A claim of absence, judged on the paper's test, the directional Bayes factor of cued minus uncued\n    accuracy with the rule of two consecutive points with BF > 10 (Methods, Statistical inference), over\n    all ISI conditions. The period runs from 80 ms, the earlier decoding onset the paper reports, to 228 ms,\n    the last sample before its attention onset. Reproduced when both orientations have a decoding onset\n    before 228 ms and no two consecutive points of the period have BF > 10 for the difference; not\n    reproduced otherwise. The test is one-sided, so the mean difference over the period and the numbers of\n    points with BF < 1/10 and with inconclusive evidence are reported either way.\n- id: fig2a-cued-maintained-uncued-decreases\n  statement: Coding of the attended orientation is maintained after 200 ms, while coding of the unattended\n    orientation decreases after 200 ms.\n  source: Discussion, paragraph 3, describing Figure 2A\n  quote: Our results show that the coding of the attended information is maintained after 200 ms, whereas the\n    stimulus coding of the unattended information decreases after 200 ms.\n  criterion: The shared method in the header, cued and uncued orientation over all ISI conditions. The paper\n    gives no measure of \"maintained\" or \"decreases\". The readings are (a) evidence, the number of time points\n    after 200 ms to the end of the epoch with BF > 10 for above-chance decoding is larger for the cued than for\n    the uncued orientation; (b) level, the group mean accuracy averaged over the time points after 200 ms,\n    minus that at 200 ms, is negative for the uncued orientation and lower than the same change for the\n    cued orientation. Reproduced when both readings hold; when they disagree the author adopts the one the\n    paper best supports, as the protocol says; not reproduced when neither holds.\n- id: fig3a-constant-varied-onsets\n  statement: Orientation can be decoded from 88 ms after stimulus onset when stimuli come at a constant ISI\n    and from 84 ms when they come at a varied ISI.\n  source: Figure 3A legend\n  quote: The orientations of stimuli presented at a constant ISI or varied ISI could be decoded from 88 and 84\n    ms after stimulus onset respectively.\n  expected:\n  - quantity: onset of above-chance decoding, constant ISI\n    value: 88\n    tolerance: 8.8\n    unit: ms\n  - quantity: onset of above-chance decoding, varied ISI\n    value: 84\n    tolerance: 8.4\n    unit: ms\n  criterion: The shared method in the header, decoding within each ISI condition, then the mean of cued and\n    uncued accuracy, with the directional Bayes factor against 50%. Reproduced when both onsets are within\n    tolerance under reading S1 or S2; partially reproduced when one is, or when both conditions have an onset\n    after 0 ms outside tolerance; not reproduced when either condition has no onset.\n- id: fig3b-no-expectation-effect\n  statement: Temporal expectation has no reliable effect on the coding of orientation; most time points after\n    300 ms give inconclusive evidence or strong evidence for no difference between constant and varied ISI.\n  source: Results, paragraph 3; Figure 3B and legend\n  quote: There was no reliable effect of temporal expectation on the processing of visual information. Although\n    a few time-points after 300 ms showed evidence for stronger orientation coding for the constant compared to\n    varied ISI conditions (BF 10 > 10), most time-points after 300 ms showed either inconclusive evidence or\n    strong evidence for no effect (BF 10 < 1/10).\n  criterion: A claim of absence, judged on the paper's test. The measure is each participant's accuracy at\n    constant minus varied ISI, each the mean of cued and uncued (shared method in the header), with the\n    directional Bayes factor (constant higher) against zero (Methods, Statistical inference, paragraph 2; step4,\n    bf_pred_diff). The paper judges it by most time points, not by the onset rule, and does not say whether\n    its few points with BF > 10 are consecutive. Reproduced when more than half of the time points after\n    300 ms, to the end of the epoch, have BF of 10 or less; not reproduced otherwise. The numbers of points\n    with BF > 10, inconclusive, and BF < 1/10, any run of two or more points with BF > 10, the result up to\n    300 ms, and the size of the difference are reported either way.\n- id: fig3b-few-points-constant-stronger\n  statement: At a few time points after 300 ms, orientation coding is stronger for constant than for varied\n    ISI.\n  source: Results, paragraph 3; Figure 3B legend\n  quote: A few time-points after 300 ms showed stronger orientation coding for the constant compared to varied\n    ISI conditions\n  criterion: The measure and Bayes factor of fig3b-no-expectation-effect. The Results give the threshold, BF > 10,\n    and no count. \"A few\" is taken as at least two and fewer than half of the time points after 300 ms to the\n    end of the epoch, a bound of the registry's. Reproduced when the count of points with BF > 10 is in that\n    range; partially reproduced when it is one; not reproduced otherwise. The count and the times are\n    reported.\n- id: fig4a-attention-onset-constant\n  statement: With a constant, predictable ISI, the effect of attention on orientation coding starts at 248 ms\n    after stimulus onset.\n  source: Results, paragraph 4; Figure 4A, 4C and legend\n  quote: We observed an effect of attention for both timing conditions, starting at 248 ms after stimulus onset\n    for the constant timing condition, and at 232 ms after stimulus onset for the varied timing condition.\n  expected:\n    quantity: onset of the effect of attention, constant ISI\n    value: 248\n    tolerance: 24.8\n    unit: ms\n  criterion: As fig2b-attention-onset, with decoding within the constant ISI sequences only (Methods, Decoding\n    analysis, last paragraph; step4, bf_interaction row 5), and the same rules for the outcome.\n- id: fig4b-attention-onset-varied\n  statement: With a varied, unpredictable ISI, the effect of attention on orientation coding starts at 232 ms\n    after stimulus onset.\n  source: Results, paragraph 4; Figure 4B, 4C and legend\n  quote: starting at 248 ms after stimulus onset for the constant ISI condition, and at 232 ms after stimulus\n    onset for the varied ISI condition\n  expected:\n    quantity: onset of the effect of attention, varied ISI\n    value: 232\n    tolerance: 23.2\n    unit: ms\n  criterion: As fig2b-attention-onset, with decoding within the varied ISI sequences only (Methods, Decoding\n    analysis, last paragraph; step4, bf_interaction row 6), and the same rules for the outcome.\n- id: fig4c-no-interaction\n  statement: The effect of attention does not depend on temporal expectation; no two consecutive time points\n    show strong evidence for a difference between the ISI conditions, and most show strong evidence for none.\n  source: Results, paragraph 4; Figure 4C and legend\n  quote: no two consecutive time-points showed strong evidence (BF 10 > 10) for this difference, and the\n    majority of time-points showed strong evidence for no effect (BF 10 < 1/10)\n  criterion: A claim of absence, judged on the paper's test. The measure is each participant's cued minus uncued\n    accuracy at constant ISI, minus the same at varied ISI (shared method in the header), with the two-sided\n    Bayes factor that excludes effect sizes from -0.5 to 0.5 (Methods, Statistical inference, paragraph 2;\n    step4, bf_interaction row 7). Reproduced when no two consecutive time points have BF > 10 and more than\n    half have BF < 1/10; partially reproduced when only the first holds; not reproduced when two consecutive\n    points have BF > 10. The paper limits neither statement to a part of the epoch, so all time points from\n    -100 ms count; the result from 0 ms on is shown as a variant. The size of the difference is reported\n    either way.\n- id: fig4c-few-points-varied-larger\n  statement: At a few isolated time points, the effect of attention is larger with a varied than with a\n    constant ISI.\n  source: Results, paragraph 4; Figure 4C\n  quote: Although a few time-points showed evidence for a larger effect of attention in the varied ISI condition,\n    no two consecutive time-points showed strong evidence (BF 10 > 10) for this difference\n  criterion: The measure and Bayes factor of fig4c-no-interaction, counting points where the group mean effect of\n    attention is larger at varied than at constant ISI, as the test is two-sided. The strength of \"evidence\"\n    is not given for these points. The readings are (a) BF > 10, the paper's threshold for strong evidence;\n    (b) BF > 3, which its Methods call substantial evidence. \"A few\" is taken as at least two and fewer than\n    half of all time points, a bound of the registry's. Reproduced when the count is in that range under one\n    reading; partially reproduced when the highest count under any reading is one; not reproduced\n    otherwise. The times are reported.\n"
}
```

```
File created successfully at: claims/moerel-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/moerel-2022.yaml paper/10.1038-s41598-022-10687-x.txt; grep -n -i -E "—|\brather\b" claims/moerel-2022.yaml; awk 'length>112' claims/moerel-2022.yaml | head; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

Quotes all pass. My re-read turned up four slips to fix: a self-contradictory partial rule, a wrong Discussion paragraph number, the S1/S2 boundary, and "one session", which the paper never states.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/moerel-2022.yaml'; s=open(p).read()
for a,b in [
("partially reproduced when at most one mean is\n    within tolerance under any reading. Not reproduced when none is.","partially reproduced when no reading puts\n    both within tolerance and at least one reading puts one; not reproduced otherwise."),
("condition\" (Discussion, paragraph 4)","condition\" (Discussion, paragraph 5)"),
("#   if a pair of points before 4 ms has BF > 10.","#   if a pair of consecutive points that includes a point before 0 ms has BF > 10."),
("online reference Cz, one session.","online reference Cz."),
]:
    if s.count(a)!=1: print("MISS",a)
    s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/moerel-2022.yaml paper/10.1038-s41598-022-10687-x.txt; grep -n "paragraph 5\|one session\|before 0 ms has" claims/moerel-2022.yaml; git status --short scripts claims; ls -la scripts
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/moerel-2022.yaml`. It passes the checker with 16 claims, 16 quotes and 0 problems. I did not commit it.

## Text and code read
- **Paper:** the PubMed Central text (PMC9050682), covering the main text, Methods and all figure legends. It cites no supplement. No PDF or figure image was supplied, so no claim relies on reading a curve.
- **Code:** the four MATLAB scripts in the paper's OSF project (5B8K6), pinned by SHA-256. I also read two functions they call, to get their defaults: the CoSMoMVPA classifier and the Bayes factor wrapper. The paper doesn't say which copy of the wrapper it used.
- **Not opened:** the OSF per-participant result files (listed only) and the dataset itself.

## Claims
- **Coverage:** 4 on behaviour, 5 on Figure 2, 3 on Figure 3 and 4 on Figure 4.
- **Fields:** all 16 have quotes and criteria, and 9 have expected values with 10% tolerances.
- **Statistics:** none have a `statistics` field. The paper reports Bayes factors only as thresholds, and the schema needs a p-value or a confidence interval.

## Settled by the code
- LDA regularisation is the toolbox default, 0.01.
- The Bayes factor intervals, and which of the two factors is returned.
- No baseline correction or artefact rejection appears in the text or the code, so none is applied.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Where the onset search starts | from 0 ms, or from -100 ms |
| A press within 2000 ms of both a target and a foil | counts for both, or only for the later event |
| Denominator for non-target false alarms | the 104 analysed stimuli per sequence (fits the printed ranges), or all non-targets including padding |
| "Maintained" and "decreases" after 200 ms | number of time points with BF > 10, or change in mean accuracy |
| Evidence for a larger attention effect with varied ISI | BF > 10, or BF > 3 |

These rules are the registry's, not the paper's:
- "A few" time points means at least two and fewer than half.
- The rules for a partial result.

## Missing from the paper
- There is no code for behaviour, onset times or figures.
- There are no numeric Bayes factors, and no counts of the "few" or "most" time points.

One remark was left out because the paper gives no measure for it: that more sustained decoding of the uncued orientation likely explains the few points favouring constant ISI.

## End of run

17 turns, 4 minutes, $1.23 at API prices, result: success.
