# poppenk-2017 · claims · run 52885390013

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; wc paper/*.txt; sed -n '/^## .*Reader/,/^## .*Author/p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-jocn_a_01132.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl ds002311 --include=*.yaml --include=*.json --include=*.md . | head; cat papers/datasets/poppenk-2017.yaml; ls claims | head -40
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if 'ds002311' in map(str,o.values()): print({k:(v if len(str(v))<1500 else str(v)[:1500]) for k,v in o.items()}); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
mkdir -p $TMPDIR/mvpa && cd $TMPDIR/mvpa && git clone --depth 1 https://github.com/PrincetonUniversity/princeton-mvpa-toolbox.git . 2>&1 | tail -3; git log -1 --format='%H %ad'; find . -name '*ridge*' -o -name 'perfmet_maxclass*' -o -name 'cross_validation.m' -o -name 'shift_regressors*'
```

```
{'id': 'ds002311', 'name': 'Multiple-object tracking as atool for parametrically modulating memory reactivation', 'url': 'https://openneuro.org/datasets/ds002311/versions/1.1.0', 'doi': '10.18112/openneuro.ds002311.v1.1.0', 'published_version': '1.1.0', 'git_commit': 'b77b0bb509f9a1770587b4fe660d04fe789070cd', 'versions': 2, 'latest': True, 'published': '2019-11-12', 'license': 'CC0', 'bids_version': '1.2.0', 'modalities': ['mri'], 'subjects': 23, 'sessions': [], 'tasks': ['Post-MOT memory test', 'Category Localizer', 'MOT task', 'Pre-MOT memory test'], 'asset_count': 328, 'size_gb': 12.6913, 'snapshot_size_gb': 12.6769, 'data_standards': ['BIDS', 'NIfTI'], 'validation': {'errors': 7, 'warnings': 5329, 'codes': ['GZIP_HEADER_FILENAME', 'GZIP_HEADER_MTIME', 'JSON_KEY_RECOMMENDED', 'NIFTI_HEADER_UNREADABLE', 'README_FILE_MISSING', 'SIDECAR_KEY_RECOMMENDED', 'SUSPICIOUSLY_LONG_EVENT_DESIGN', 'TSV_ADDITIONAL_COLUMNS_UNDEFINED']}, 'events': 138, 'derivatives': [], 'layout': {'CHANGES': {'files': 1, 'size': 81}, 'T1w.nii.gz': {'files': 23, 'size': 76808405}, 'bold.json': {'files': 4, 'size': 697}, 'bold.nii.gz': {'files': 138, 'size': 12607087962}, 'dataset_description.json': {'files': 1, 'size': 470}, 'events.tsv': {'files': 138, 'size': 185993}, 'fieldmap.nii.gz': {'files': 23, 'size': 7190222}}, 'files': [{'path': 'CHANGES', 'size': 81, 'id': 'b4aff0949c58db07b42099239dd851a0cdabade6', 'git_sha1': 'b4aff0949c58db07b42099239dd851a0cdabade6'}, {'path': 'dataset_description.json', 'size': 470, 'id': 'f4017027c7c0a32242f6d075a6dd81d9b0e8d828', 'git_sha1': 'f4017027c7c0a32242f6d075a6dd81d9b0e8d828'}, {'path': 'task-loc_bold.json', 'size': 176, 'id': 'a0f85b30be1e911a8bc616b9456b70057ae493bc', 'git_sha1': 'a0f85b30be1e911a8bc616b9456b70057ae493bc'}, {'path': 'task-mot_bold.json', 'size': 166, 'id': '9eca91905d67ba2d99b44d621e5859360e53210f', 'git_sha1': '9eca91905d67ba2d99b44d621e5859360e53210f'}, {'path': 'task-postmemory_bold.json', 'size': 178, 'id': 'c43df6c6cdab31281644
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sIL -m 30 http://www.pni.princeton.edu/mvpa/ | grep -iE '^(HTTP|location)'; grep -L 'dataset:' $(ls claims/*2019*.yaml | head -12) | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/mvpa/core/learn && grep -v '^ *$' train_ridge.m & cd $TMPDIR/mvpa/core/learn && grep -v '^ *$' test_ridge.m; grep -v '^ *$' perfmet_maxclass.m; grep -v '^%' cross_validation.m | grep -v '^ *$' | head -150; wait; cat $TMPDIR/mvpa/core/preproc/zscore_runs.m | grep -v '^ *$' | head -60
```

```
function [acts scratchpad] = test_ridge(testpats,testtargs,scratchpad)
% Generates predictions using a trained ridge regression model
%
% [ACTS SCRATCHPAD] = TEST_RIDGE(TESTPATS,TESTTARGS,SCRATCHPAD)
%
% License:
%=====================================================================
%
% This is part of the Princeton MVPA toolbox, released under
% the GPL. See http://www.csbmb.princeton.edu/mvpa for more
% information.
% 
% The Princeton MVPA toolbox is available free and
% unsupported to those who might find it useful. We do not
% take any responsibility whatsoever for any problems that
% you have related to the use of the MVPA toolbox.
%
% ======================================================================
sanity_check(testpats,testtargs,scratchpad);
% output predictions goes into "ACTS"
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
head -90 claims/arsenault-2019.yaml
```

```
# Claims for Arsenault & Vanduffel (2019), Nature Communications 10:3591, "Ventral midbrain
# stimulation induces perceptual learning and cortical plasticity in primates",
# doi:10.1038/s41467-019-11527-9, on EBRAINS dataset 12x0-nby (doi:10.25493/12X0-NBY).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC6689065, open access JATS XML
# flattened to text), in paper/10.1038-s41467-019-11527-9.txt, with its Results, figure legends
# and Methods, and the Supplementary Information (41467_2019_11527_MOESM1_ESM.pdf, from the
# publisher's site, as extracted text appended to the same file): Supplementary Figures 1 to 5
# and Supplementary Tables 1 to 4. The supplement's figure panels and the layout of
# Supplementary Table 2 are garbled in the extracted text, and no PDF renderer was available
# in this run, so no page image was read. In Supplementary Table 2 the first test (accuracy,
# pre-association, chi-squared 4.570, p = 0.206) is placed; the other five Friedman results
# (p from 0.448 to 0.950) cannot be assigned to their phase and measure from the text. The
# paper links no code. Its Data availability says the data "will be available upon reasonable
# request", and that a Source Data file published with the paper holds the data behind Figs.
# 1a, b, 4f, g, Supplementary Fig. 4a, b and Supplementary Tables 1, 2a, b and 3a, b. Software
# named: Plexon Offline Sorter (spike sorting), SPM5 (GLM), JIP (registration), CoSMoMVPA
# (searchlight naive Bayes), lme4 in R (mixed models).
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/poppenk-2017.yaml <<'EOF'
# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
# supplied, so no figure image was read and no value is taken from a figure. The text cites no
# supplement. The figure numbers of the legends are not printed in the extracted text; they are
# assigned here from the citations in the Results.
#
# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
# it fixes how a ridge classifier is fitted and scored by default, not which options were used.
# The Methods also say the classifier was run "in the same manner as described in" Poppenk &
# Norman (2014), a separate paper that was not supplied and was not read.
#
# Dataset: the archive title is "Multiple-object tracking as atool for parametrically modulating
# memory reactivation" (sic), 23 subjects, tasks "Pre-MOT memory test", "Category Localizer",
# "MOT task" and "Post-MOT memory test". These are Phases 4, 3, 5 and 6. The registry's record of
# the dataset, read for the title, also shows counts of files by type; no data file was opened.
# Claims on Phases 1 and 2 (outside the scanner) are kept as findings of the paper; whether the
# dataset holds those data is the author's to find.
#
# Data the paper used, as it reports them. 24 right-handed volunteers (16 female, age M = 20.5
# years), one excluded for motion, 23 analysed. 3 T Skyra; EPI TR 2000 ms, TE 33 ms, 34 slices, 3
# mm, 64 x 64 matrix; MPRAGE 1 mm; fieldmap.
# - Phase 1 (testing room, at least one day before): 8 calibration word-scene pairs; Quest
#   staircase of dot speed v to 85% accuracy with 5 targets among 10 dots, 72 trials after 8
#   practice trials.
# - Phase 2 (testing room): 30 recall manipulation pairs studied, then a train-to-criterion test
#   (visualization rated 1 to 4, then 4AFC; an item is dropped once chosen correctly).
# - Phase 3 (scanner, localizer): 16 pairs learned in the scanner, then 32 MOT trials, 16 cues and
#   16 familiar lures, half of each with 1 target and half with 5 (8 trials per cell), 517 volumes.
# - Phases 4 and 6 (scanner, memory tests before and after reactivation): 30 cues each, 8 s
#   visualization, 4AFC within 3 s, three odd-even questions, 335 volumes.
# - Phase 5 (scanner, reactivation): three runs of 405 volumes, each with 10 cues tracked with 1
#   target, 10 cues with 5 targets and 5 familiar lures with 5 targets. The other 10 of the 30
#   cues are omitted from this phase (the baseline).
# - An MOT trial is 32 s: 2 s with targets in red and a fixation cross, 18 s of motion with the
#   word at the centre, a probe dot (3 s to answer target or non-target), 1 s feedback, two
#   odd-even trials, 4 s fixation.
# Measured: probe accuracy and RT, visualization ratings during tracking (1 to 4), 4AFC accuracy
# and RT, BOLD.
#
# Inconsistencies in the text, left as found:
# - Classifier accuracy against chance is BSR = 3.11 in the Methods and BSR = 3.18 in the Results.
#   The Methods cite Fig. 2b for it, whose legend is dot-tracking performance.
# - Ratings were prompted "every five seconds" in an 18 s period (Methods), which gives three
#   prompts; the Results analyse "the four visualization prompts".
# - The Phase 5 timecourse starts at TR -1, but its baseline is the average of TR -2 to TR 0.
# - The Results test weakening against omitted cues; the Discussion says responses were slower and
#   classifier output lower "than in the pre-reactivation memory test", with no test reported.
#
# Conventions. The paper prints "P = n.s." for null tests; these are recorded as p > 0.05, its
# threshold (|BSR| 1.96, approximately 95%). A BSR is given the default 10% tolerance. For claims
# of absence the BSR is recorded under statistics only, because the outcome is the test's.
schema_version: 2
paper: doi:10.1162/jocn_a_01132
claims:
- id: staircase-dot-velocity
  statement: The staircase to 85% dot-tracking accuracy with 5 targets gave a median dot velocity
    of 1.43 degrees/s over participants (SD 0.90, range 0.52 to 3.36).
  source: Results, Validation of MOT as a scalable distractor task, paragraph 1
  quote: This resulted in a median velocity of 1.43°/s, SD = 0.90°/s, range = [0.52°/s – 3.36°/s]
  expected:
  - quantity: median over participants of the calibrated velocity v
    value: 1.43
    tolerance: 0.143
    unit: degrees/s
  - quantity: SD over participants of v
    value: 0.9
    tolerance: 0.09
    unit: degrees/s
  - quantity: lowest v
    value: 0.52
    tolerance: 0.052
    unit: degrees/s
  - quantity: highest v
    value: 3.36
    tolerance: 0.336
    unit: degrees/s
  criterion: v is each participant's speed threshold from the Phase 1 Quest staircase, the speed
    used in all later MOT tasks (Methods, Phase 1). Reproduced when all four values are within
    tolerance over the participants analysed.
- id: trials-to-criterion
  statement: Participants learned the 30 recall manipulation pairs to criterion in a mean of 37.0
    test trials (SD 7.5).
  source: Methods, Phase 2, paragraph 1
  quote: Participants quickly learned the 30 paired associates to criterion levels ( M = 37.0
    trials, SD = 7.5 trials)
  expected:
  - quantity: mean over participants of train-to-criterion trials
    value: 37.0
    tolerance: 3.7
    unit: trials
  - quantity: SD over participants of train-to-criterion trials
    value: 7.5
    tolerance: 0.75
    unit: trials
  criterion: Count, per participant, the trials of the Phase 2 train-to-criterion test, in which an
    item stays in the list until it gets a correct multiple-choice response (Methods, Phase 1,
    paragraph 3). Reproduced when both values are within tolerance.
- id: fig2a-localizer-accuracy-at-goal
  statement: In the Phase 3 localizer, mean dot-tracking accuracy on 5-target trials did not differ
    significantly from the 85% staircasing goal (participants ranged from 75% to 100%).
  source: Results, Validation of MOT as a scalable distractor task, paragraph 1; Figure 2a
  quote: In the Phase 3 localizer task, mean dot-tracking accuracy under 5 MOT target conditions was
    not significantly different than the staircasing goal of 85% accuracy, BSR = 0.83, P= n.s.,
    range = [75%–100%]
  statistics:
  - test: bootstrap ratio against 85%
    statistic: BSR = 0.83
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged on the paper's bootstrap ratio (Methods, Significance
    testing, which says the same approach was used for the behavioral data). Per participant, the
    proportion of correct probe responses over the 16 localizer trials with 5 targets, cues and
    familiar lures together ("5 MOT target conditions"), minus 0.85. BSR is the mean over
    participants divided by the standard deviation of that mean over 10,000 resamples of 23
    participants with replacement. Reproduced when |BSR| is below 1.96, not reproduced otherwise.
    Report the BSR and the range beside the paper's. Open in the paper, how a trial with no
    response in the 3 s is scored; the main reading counts it as not correct, and leaving it out is
    shown as a variant. The random seed is not given and any may be used.
- id: fig2b-phase5-accuracy-at-goal
  statement: In Phase 5, mean dot-tracking accuracy on 5-target trials did not differ significantly
    from the 85% staircasing goal (participants ranged from 70% to 100%).
  source: Results, Validation of MOT as a scalable distractor task, paragraph 1; Figure 2b
  quote: In the Phase 5 memory reactivation task, mean dot-tracking accuracy under 5 MOT target
    conditions was again not significantly different than the staircasing goal of 85% accuracy, BSR =
    1.52, P = n.s., range = [70%–100%]
  statistics:
  - test: bootstrap ratio against 85%
    statistic: BSR = 1.52
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged with the bootstrap ratio of fig2a-localizer-accuracy-at-goal
    on Phase 5. Per participant, accuracy over all 5-target trials of the three runs (30 cue and 15
    familiar lure trials) minus 0.85. Reproduced when |BSR| is below 1.96, not reproduced otherwise.
    Report the BSR and the range beside the paper's. The paper does not say how the two 5-target
    conditions are combined; the main reading pools the trials, and the mean of the two condition
    accuracies and the cue trials alone are shown as variants, as is leaving out trials with no
    response.
- id: fig2a-localizer-one-target-more-accurate
  statement: In the Phase 3 localizer, dot tracking was more accurate with 1 target than with 5.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 2; Figure 2a
  quote: Performance on 1 MOT target trials was superior to that of 5 MOT target trials, both during
    the Phase 3 localizer ( Fig. 2a ), BSR = 3.31, P < 0.001
  statistics:
  - test: bootstrap ratio, 1 against 5 targets
    statistic: BSR = 3.31
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, accuracy with 1 target minus 5 targets, Phase 3
    value: 3.31
    tolerance: 0.331
  criterion: Per participant, probe accuracy on 1-target trials minus accuracy on 5-target trials;
    BSR as the mean difference over the standard deviation of the mean difference in 10,000
    resamples of the 23 participants (Methods, Significance testing). Open in the paper, (1) the
    trials, either (a) cues and familiar lures together, or (b) cues only; (2) trials with no
    response, either counted as not correct or left out. Reproduced when, under one combination of
    readings, BSR is above 1.96 and within tolerance. Partially reproduced when it is above 1.96 but
    never within tolerance. Not reproduced otherwise.
- id: fig2b-phase5-one-target-more-accurate
  statement: In Phase 5, dot tracking was more accurate with 1 target than with 5.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 2; Figure 2b
  quote: Performance on 1 MOT target trials was superior to that of 5 MOT target trials ... and the
    Phase 5 memory reactivation ( Fig. 2b ), BSR = 6.28, P < 0.001
  statistics:
  - test: bootstrap ratio, 1 against 5 targets
    statistic: BSR = 6.28
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, accuracy with 1 target minus 5 targets, Phase 5
    value: 6.28
    tolerance: 0.628
  criterion: As fig2a-localizer-one-target-more-accurate, over the three Phase 5 runs together. All
    1-target trials there are cue trials. Open in the paper, (1) the 5-target trials, either (a)
    cues and familiar lures together, or (b) cues only; (2) trials with no response, either counted
    as not correct or left out. Reproduced when, under one combination, BSR is above 1.96 and within
    tolerance. Partially reproduced when it is above 1.96 but never within tolerance. Not reproduced
    otherwise.
- id: phase5-one-target-faster
  statement: In Phase 5, participants answered the dot probe faster on 1-target than on 5-target
    trials.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 2
  quote: during Phase 5 memory reactivation, participants were faster to respond (median reaction
    time; RT) on 1 MOT target trials than 5 MOT target trials, BSR = −2.41, P < 0.05
  statistics:
  - test: bootstrap ratio, 1 against 5 targets, median RT
    statistic: BSR = -2.41
    p: 0.05
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, median RT with 1 target minus 5 targets, Phase 5
    value: -2.41
    tolerance: 0.241
  criterion: Per participant, the median RT (from probe dot presentation to the response, Results,
    paragraph 3 of the same section) on 1-target trials minus that on 5-target trials, over the
    three runs; BSR as in fig2a-localizer-accuracy-at-goal, on the paired differences. Open in the
    paper, (1) the trials, either (a) every trial with a response, or (b) correct trials only; (2)
    the 5-target trials, either cues and familiar lures together or cues only. Reproduced when,
    under one combination, BSR is below -1.96 and within tolerance. Partially reproduced when it is
    below -1.96 but never within tolerance. Not reproduced otherwise.
- id: localizer-rt-load-no-difference
  statement: In the Phase 3 localizer, the dot-probe RT did not differ significantly between
    1-target and 5-target trials.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 2
  quote: although this pattern was not significant during the localizer, BSR = −1.03, P = n.s.
  statistics:
  - test: bootstrap ratio, 1 against 5 targets, median RT
    statistic: BSR = -1.03
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged on the bootstrap ratio of phase5-one-target-faster applied to
    the localizer, with the median RT of each participant over all trials with a response, cues and
    familiar lures together. Reproduced when |BSR| is below 1.96, not reproduced otherwise; report
    the BSR and the mean difference either way. Correct trials only is shown as a variant, because
    the paper does not say which trials enter.
- id: fig2-cue-lure-accuracy-no-difference
  statement: Dot-tracking accuracy did not differ between cue and familiar lure trials, for 5-target
    and 1-target trials in the localizer and for 5-target trials in Phase 5, consistent with
    tracking taking priority over visualization.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 3; Figure 2 legend
  quote: During the Phase 3 localizer task, we found no such difference in accuracy on 5 MOT target
    trials, BSR = −0.28, P = n.s., nor on 1 MOT target trials, BSR = 1.26, P = n.s. Likewise, during
    5 MOT target trials in the Phase 5 memory reactivation task, we found no such difference, BSR =
    −0.30, P =n.s.
  statistics:
  - about: localizer, 5 targets, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = -0.28
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: localizer, 1 target, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = 1.26
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: Phase 5, 5 targets, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = -0.30
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged on the paper's bootstrap ratio (as in
    fig2a-localizer-accuracy-at-goal) of the paired differences in accuracy, cue minus familiar
    lure, for the three comparisons. A trial with no response counts as not correct; leaving it out
    is a variant, because the paper does not say. Reproduced when |BSR| is below 1.96 in all three,
    partially reproduced when it is in one or two, not reproduced when it is in none. Report each
    BSR and mean difference. The paper gives no order of subtraction, so the signs are not judged.
- id: cue-lure-rt-no-difference
  statement: Dot-probe RT did not differ between cue and familiar lure trials, for 5-target and
    1-target trials in the localizer and for 5-target trials in Phase 5.
  source: Results, Validation of MOT as a scalable distractor task, paragraph 3
  quote: During the Phase 3 localizer task, we found no RT differences between cue and lure trials on
    5 MOT target trials, BSR = 0.73, P =n.s., or 1 MOT target trials, BSR = 0.78, P =n.s. During
    Phase 5 memory reactivation, we also found no differences on 5 MOT target trials, BSR = −0.88, P
    =n.s.
  statistics:
  - about: localizer, 5 targets, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = 0.73
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: localizer, 1 target, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = 0.78
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: Phase 5, 5 targets, cue against familiar lure
    test: bootstrap ratio
    statistic: BSR = -0.88
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged on the bootstrap ratio of the paired differences in each
    participant's median RT, cue minus familiar lure, over trials with a response (median RT as the
    paper states for the dot-tracking RT, paragraph 2 of the same section). Reproduced when |BSR| is
    below 1.96 in all three comparisons, partially reproduced when it is in one or two, not
    reproduced when it is in none. Report each BSR and mean difference. Correct trials only is a
    variant, because the paper does not say which trials enter. Signs are not judged.
- id: classifier-above-chance
  statement: A ridge classifier trained to tell associative cue from familiar lure trials performed
    above chance on held-out portions of the Phase 3 localizer (mean accuracy 0.58).
  source: Results, Validation of classifier measure of memory reactivation, paragraph 1; also
    Methods, Classifier training, paragraph 5
  quote: Our classifier performed above chance when tested on left-out portions of the data from the
    Phase 3 localizer task, M = 0.58, 95% CI = [.54 .63], BSR = 3.18, P < 0.005
  statistics:
  - about: mean accuracy against chance
    test: bootstrap ratio
    statistic: BSR = 3.18
    p: 0.005
    p_relation: "<"
    n: 23 participants
  - about: mean accuracy
    ci:
      level: 0.95
      low: 0.54
      high: 0.63
    n: 23 participants
  expected:
  - quantity: mean cross-validated accuracy, cue against familiar lure
    value: 0.58
    tolerance: 0.045
  - quantity: BSR of accuracy against 0.5
    value: 3.18
    tolerance: 0.318
  criterion: >-
    The accuracy tolerance is half the width of the paper's 95% interval.
    Preprocessing (Methods, fMRI pre-processing). Functional images are motion corrected to the mean
    image of the first functional run and corrected for distortion with the fieldmap in one
    resampling, high-pass filtered (full-width half maximum 160 s) and despiked (AFNI 3dDespike). No
    smoothing is mentioned, so none is used.
    Mask. FreeSurfer (v5.1) segmentation resampled to functional space; the grey-matter voxels of
    precuneus, fusiform, parahippocampal, inferior frontal, cingulate, inferior parietal and
    superior parietal gyri, both hemispheres.
    Classifier (Methods, Classifier training). Per participant, ridge regression with penalty 1, one
    regression for cue and one for familiar lure, on the volumes in which the word was on screen (18
    s, 9 volumes per trial) with the regressor shifted by 4 s (2 volumes), collapsing over the
    number of targets. The toolbox's train_ridge.m fits without an intercept by default, and at a
    penalty of 1 its form equals the usual ridge solution. Volumes outside both conditions are left
    out, as the Methods say the two targets are perfectly anti-correlated.
    Eight folds, each holding out one trial of each of the four types (cue or lure, 1 or 5 targets).
    Test. BSR of the participants' mean accuracy over folds minus 0.5, from 10,000 resamples
    (Methods, Significance testing).
    Open in the paper, with the readings to run. (1) The unit scored, either (a) each volume, right
    when the larger of the two outputs is the true class (perfmet_maxclass.m, the default measure of
    the toolbox's cross_validation.m), or (b) each held-out trial, from its outputs averaged over
    volumes. (2) Voxel scaling before the classifier, either (a) none beyond the stated steps, with
    each voxel's run mean removed or not as the filter leaves it, or (b) z-scoring within run (the
    toolbox's zscore_runs.m); the paper names neither. (3) The FreeSurfer labels behind the named
    gyri, either (a) the Desikan-Killiany atlas (inferior frontal as pars opercularis, triangularis
    and orbitalis; cingulate as its four parts), or (b) the Destrieux atlas's gyri of those names.
    Which trials share a fold is not given; assign them in order of presentation within type, and
    show the spread over random assignments. The resampling of the mask (nearest neighbour) and the
    software for alignment and filtering are standard choices.
    Reproduced when, under one combination of readings, the BSR is above 1.96 and both values are
    within tolerance. Partially reproduced when the BSR is above 1.96 but no combination puts both
    within tolerance. Not reproduced otherwise. The Methods print BSR = 3.11 for the same test,
    which is inside the tolerance.
- id: classifier-insensitive-to-load-on-lures
  statement: On familiar lure trials of the localizer, where no recall is expected, classifier
    evidence for associative recall did not differ between 5-target (mean -0.04) and 1-target (mean
    -0.08) trials.
  source: Results, Validation of classifier measure of memory reactivation, paragraph 1
  quote: on familiar lure trials with 5 MOT targets ( M = −0.04, 95% CI = [−0.10 0.01]) and those with
    1 MOT target ( M = −0.08, 95% CI = [−0.15 −0.02]), and observed no difference, BSR = 1.14, P =
    n.s.
  statistics:
  - about: familiar lures, 5 against 1 target
    test: bootstrap ratio
    statistic: BSR = 1.14
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: mean evidence, familiar lures with 5 targets
    ci:
      level: 0.95
      low: -0.1
      high: 0.01
    n: 23 participants
  - about: mean evidence, familiar lures with 1 target
    ci:
      level: 0.95
      low: -0.15
      high: -0.02
    n: 23 participants
  depends_on:
  - classifier-above-chance
  criterion: A claim of absence, judged on the paper's bootstrap ratio. Evidence for associative
    recall is the cue output minus the familiar lure output (Methods, Classifier output as a
    dependent measure). For each fold of classifier-above-chance, take it on the held-out familiar
    lure trials, average within participant and number of targets, and test the paired difference, 5
    minus 1 target. Reproduced when |BSR| is below 1.96, not reproduced otherwise. Report the two
    means beside the paper's -0.04 and -0.08. The classifier is fitted as the reading of
    classifier-above-chance that best matches the paper's accuracy, and the other readings are shown
    as variants. The paper does not say over which volumes the evidence is averaged here; the main
    analysis uses the held-out volumes the classifier is tested on, without a baseline, and the
    onset-normalized 4 to 18 s window of fig3b-classifier-load is a variant.
- id: fig3a-visualization-load
  statement: In Phase 5, participants reported lower visualization on associative cue trials with 5
    targets than with 1 target.
  source: Results, Memory reactivation during MOT tasks, paragraph 1; Figure 3a
  quote: During Phase 5 (memory reactivation), participants reported lower subjective visualization
    during associative cue (5 MOT targets) trials than associative cue (1 MOT target) trials, BSR =
    −2.16, P < 0.05
  statistics:
  - test: bootstrap ratio, 5 against 1 target
    statistic: BSR = -2.16
    p: 0.05
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, visualization rating, cue 5 targets minus cue 1 target
    value: -2.16
    tolerance: 0.216
  criterion: Ratings are on the 1 to 4 scale, given when the central dot turned red during tracking
    (Methods, Phase 1). Per participant and condition, the mean rating over the prompts and trials
    of the three runs; BSR of the paired difference as in fig2a-localizer-accuracy-at-goal. Open in
    the paper, how prompts are averaged when some have no response, either (a) all ratings pooled, or
    (b) a mean per trial, then over trials; prompts with no response are left out in both.
    Reproduced when, under one reading, BSR is below -1.96 and within tolerance. Partially
    reproduced when it is below -1.96 but not within tolerance. Not reproduced otherwise.
- id: fig3a-visualization-above-null
  statement: In Phase 5, visualization on associative cue trials with 5 targets was still above the
    null score of 1.
  source: Results, Memory reactivation during MOT tasks, paragraph 1; Figure 3a
  quote: associative cue (5 MOT targets) trials still had higher-than-null (i.e., a score greater than
    1) visualization, BSR = 24.51, P < 0.001
  statistics:
  - test: bootstrap ratio against a score of 1
    statistic: BSR = 24.51
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, visualization rating on cue 5-target trials minus 1
    value: 24.51
    tolerance: 2.451
  criterion: The participant means of fig3a-visualization-load for cue 5-target trials, minus 1, with
    the same bootstrap ratio and the same two readings. Reproduced when, under one reading, BSR is
    above 1.96 and within tolerance. Partially reproduced when it is above 1.96 but not within
    tolerance. Not reproduced otherwise.
- id: fig3a-visualization-lures-lower
  statement: In Phase 5, visualization scores for familiar lure trials (5 targets) were lower than for
    associative cue trials with 5 targets and with 1 target.
  source: Results, Memory reactivation during MOT tasks, paragraph 1; Figure 3a
  quote: subjective visualization scores for familiar lure (5 MOT target) trials were significantly
    lower than for associative cue (5 MOT target) trials, BSR = −11.63, P < 0.001, and also for
    associative cue (1 MOT target) trials, BSR = −12.29, P < 0.001
  statistics:
  - about: familiar lure 5 targets against cue 5 targets
    test: bootstrap ratio
    statistic: BSR = -11.63
    p: 0.001
    p_relation: "<"
    n: 23 participants
  - about: familiar lure 5 targets against cue 1 target
    test: bootstrap ratio
    statistic: BSR = -12.29
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, visualization rating, familiar lure minus cue 5 targets
    value: -11.63
    tolerance: 1.163
  - quantity: BSR, visualization rating, familiar lure minus cue 1 target
    value: -12.29
    tolerance: 1.229
  criterion: Participant means and the bootstrap ratio as in fig3a-visualization-load, with the same
    two readings. Reproduced when, under one reading, both BSRs are below -1.96 and within
    tolerance. Partially reproduced when only one is below -1.96, or both are but not both within
    tolerance. Not reproduced otherwise.
- id: visualization-within-trial-variance
  statement: Visualization ratings varied little within an MOT trial, with an average within-trial
    variance of 0.19 for 5-target trials and 0.22 for 1-target trials (SD 0.14 for both).
  source: Results, Memory reactivation during MOT tasks, paragraph 2
  quote: Participant responses to the four visualization prompts within each MOT trial had low
    within-trial variance in all types of trials; for 5 MOT target trials, average within-trial
    variance = 0.19, SD = 0.14; for 1 MOT target trials, average within-trial variance = 0.22, SD =
    0.14
  expected:
  - quantity: average within-trial variance of ratings, 5-target trials
    value: 0.19
    tolerance: 0.019
  - quantity: average within-trial variance of ratings, 1-target trials
    value: 0.22
    tolerance: 0.022
  criterion: The variance of the ratings within each trial (at least two ratings), averaged over
    trials within participant and then over participants. "Low" is judged by the two values. The
    paragraph follows the Phase 5 results and is read as Phase 5. Open in the paper, (1) the
    variance, either with n - 1 or with n in the denominator; (2) the 5-target trials, either cues
    and familiar lures together ("all types of trials") or cues only. The SD of 0.14 is reported
    beside the SD over participants; the paper does not say whether it is over participants or
    trials. Reproduced when, under one combination, both values are within tolerance. Partially
    reproduced when only one is. Not reproduced otherwise.
- id: visualization-upward-drift
  statement: Visualization scores drifted upwards over the prompts of an associative cue trial, with a
    mean slope of 0.03 with 5 targets and 0.05 with 1 target.
  source: Results, Memory reactivation during MOT tasks, paragraph 2
  quote: The mean within-trial slope across the four visualization prompts for associative cue (5 MOT
    target) trials was 0.03, BSR = 2.49, P < 0.05, and the mean within-trial slope for associative
    cue (1 MOT target) trials was 0.05, BSR = 3.85, P < 0.001
  statistics:
  - about: slope against zero, cue 5 targets
    test: bootstrap ratio
    statistic: BSR = 2.49
    p: 0.05
    p_relation: "<"
    n: 23 participants
  - about: slope against zero, cue 1 target
    test: bootstrap ratio
    statistic: BSR = 3.85
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: mean within-trial slope, cue 5 targets
    value: 0.03
    tolerance: 0.005
    unit: rating points per prompt
  - quantity: mean within-trial slope, cue 1 target
    value: 0.05
    tolerance: 0.005
    unit: rating points per prompt
  - quantity: BSR of the slope, cue 5 targets
    value: 2.49
    tolerance: 0.249
  - quantity: BSR of the slope, cue 1 target
    value: 3.85
    tolerance: 0.385
  criterion: The slope tolerance is the rounding of the printed value, because 10% would be finer than
    its last digit. Phase 5 cue trials. Per trial, the least-squares slope of the rating on the
    prompt's number, averaged within participant and condition; bootstrap ratio against zero as in
    fig2a-localizer-accuracy-at-goal. Open in the paper, (1) the fit, either (a) a line per trial,
    then averaged, or (b) a line through the participant's mean rating at each prompt; (2) trials
    with a missing rating, either kept with the ratings present or left out. The unit (per prompt)
    is not printed and is read from "slope across the four visualization prompts". Reproduced when,
    under one combination, both BSRs are above 1.96 and all four values are within tolerance.
    Partially reproduced when at least one BSR is above 1.96 with a positive slope. Not reproduced
    otherwise.
- id: criterion-visualization-scores
  statement: Mean visualization scores in the train-to-criterion test, taken as full recall, were 2.64
    for both the localizer set and the recall manipulation set.
  source: Results, Memory reactivation during MOT tasks, paragraph 3
  quote: Mean visualization scores during train-to-criterion were 2.64, 95%CI = [2.45 2.86] for the
    localizer set, and M=2.64, 95%CI = [2.44 2.84] for the recall manipulation set
  statistics:
  - about: localizer set
    ci:
      level: 0.95
      low: 2.45
      high: 2.86
    n: 23 participants
  - about: recall manipulation set
    ci:
      level: 0.95
      low: 2.44
      high: 2.84
    n: 23 participants
  expected:
  - quantity: mean train-to-criterion visualization score, localizer set
    value: 2.64
    tolerance: 0.205
  - quantity: mean train-to-criterion visualization score, recall manipulation set
    value: 2.64
    tolerance: 0.2
  criterion: Tolerances are half the width of the paper's 95% intervals. Ratings (1 to 4) given before
    the 4AFC choice in the train-to-criterion tests, averaged within participant, then over
    participants. The recall manipulation set was tested in Phase 2 and the localizer set in the
    scanner before Phase 3. Open in the paper, which passes through the list count, either (a) every
    test trial, or (b) for each item the trial with the correct choice, as the scores are described
    as sampled "immediately before correctly identifying the visualized scene in 4AFC". Reproduced
    when, under one reading, both values are within tolerance; partially reproduced when only one
    is; not reproduced otherwise.
- id: localizer-five-targets-below-full-recall
  statement: In the Phase 3 localizer, visualization on associative cue trials with 5 targets was lower
    than during train-to-criterion, which the paper takes as partial reactivation.
  source: Results, Memory reactivation during MOT tasks, paragraph 3
  quote: These scores were higher than participants later reported during the Phase 3 localizer task in
    associative cue (5 MOT target) trials, BSR = 4.19, P < 0.001
  statistics:
  - test: bootstrap ratio, train-to-criterion against cue 5 targets
    statistic: BSR = 4.19
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, train-to-criterion score minus localizer cue 5-target score
    value: 4.19
    tolerance: 0.419
  depends_on:
  - criterion-visualization-scores
  criterion: Per participant, the train-to-criterion score of the localizer set (the set shown in
    Phase 3; both readings of criterion-visualization-scores) minus the mean rating on localizer cue
    trials with 5 targets (both readings of fig3a-visualization-load); bootstrap ratio as in
    fig2a-localizer-accuracy-at-goal. Reproduced when, under one combination, BSR is above 1.96 and
    within tolerance. Partially reproduced when it is above 1.96 but never within tolerance. Not
    reproduced otherwise.
- id: localizer-one-target-at-full-recall
  statement: In the Phase 3 localizer, visualization on associative cue trials with 1 target did not
    differ significantly from train-to-criterion, which the paper takes as full reactivation.
  source: Results, Memory reactivation during MOT tasks, paragraph 3
  quote: but not in the associative cue (1 MOT target) trials in that task, BSR = 1.31, P = n.s.
  statistics:
  - test: bootstrap ratio, train-to-criterion against cue 1 target
    statistic: BSR = 1.31
    p: 0.05
    p_relation: ">"
    n: 23 participants
  depends_on:
  - criterion-visualization-scores
  criterion: A claim of absence, judged on the bootstrap ratio of
    localizer-five-targets-below-full-recall applied to localizer cue trials with 1 target.
    Reproduced when |BSR| is below 1.96, not reproduced otherwise; report the BSR and mean
    difference either way. The main analysis averages every train-to-criterion trial and pools all
    ratings; the other readings named in criterion-visualization-scores and fig3a-visualization-load
    are variants.
- id: phase5-below-full-recall
  statement: In Phase 5, visualization on associative cue trials was lower than during
    train-to-criterion both with 5 targets and with 1 target.
  source: Results, Memory reactivation during MOT tasks, paragraph 3; Figure 3a
  quote: Likewise, train-to-criterion visualization scores were higher than associative cue (5 MOT
    targets) trials during the Phase 5 memory reactivation task, BSR = 7.18, P < 0.001, ( Fig. 3a ),
    although visualization scores were also lower for associative cue (1 MOT target) trials, BSR =
    3.62, P < 0.001 in that task
  statistics:
  - about: train-to-criterion against cue 5 targets
    test: bootstrap ratio
    statistic: BSR = 7.18
    p: 0.001
    p_relation: "<"
    n: 23 participants
  - about: train-to-criterion against cue 1 target
    test: bootstrap ratio
    statistic: BSR = 3.62
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, train-to-criterion score minus Phase 5 cue 5-target score
    value: 7.18
    tolerance: 0.718
  - quantity: BSR, train-to-criterion score minus Phase 5 cue 1-target score
    value: 3.62
    tolerance: 0.362
  depends_on:
  - criterion-visualization-scores
  criterion: Per participant, the train-to-criterion score of the recall manipulation set (the set
    shown in Phase 5; both readings of criterion-visualization-scores) minus the mean Phase 5 rating
    (both readings of fig3a-visualization-load), for each number of targets; bootstrap ratio as in
    fig2a-localizer-accuracy-at-goal. The paper does not say whether the score covers all 30 items or
    only the items of the condition compared; both are run. Reproduced when, under one combination,
    both BSRs are above 1.96 and within tolerance. Partially reproduced when only one is above 1.96,
    or both are but not both within tolerance. Not reproduced otherwise.
- id: fig3b-classifier-load
  statement: In Phase 5, classifier evidence for associative recall was greater on associative cue
    trials with 1 target than with 5 targets.
  source: Results, Memory reactivation during MOT tasks, paragraph 4; Figure 3b
  quote: greater signal was observed during associative cue (1 MOT target) trials than associative cue
    (5 MOT target) trials, BSR = 2.05, P < 0.05
  statistics:
  - test: bootstrap ratio, 1 against 5 targets
    statistic: BSR = 2.05
    p: 0.05
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, classifier evidence, cue 1 target minus cue 5 targets
    value: 2.05
    tolerance: 0.205
  depends_on:
  - classifier-above-chance
  criterion: >-
    Preprocessing, mask and classifier as in classifier-above-chance, trained on all Phase 3 trials
    and applied to every Phase 5 volume. Evidence is the cue output minus the familiar lure output.
    Each trial's timecourse is normalized by subtracting the average of TR -2 to TR 0, and the
    measure is its mean from 4 to 18 s after onset, with no further shift for hemodynamic lag
    (Methods, Classifier output as a dependent measure). Average over the trials of the three runs
    within participant and condition, then the bootstrap ratio of the paired difference, 1 minus 5
    targets (Methods, Significance testing).
    Open in the paper, with the readings to run. (1) The onset called TR 0, either (a) the word cue,
    after the 2 s display of the targets, as the Methods define the timecourse from "each memory cue
    onset", or (b) the start of the trial. (2) The end of the window, either (a) the volumes at 4 to
    18 s inclusive (TR 2 to TR 9), or (b) those acquired wholly within it (TR 2 to TR 8). (3) The
    voxel scaling and atlas readings of classifier-above-chance, with the same choice in training
    and test.
    Reproduced when, under one combination, BSR is above 1.96 and within tolerance. Partially
    reproduced when it is above 1.96 but never within tolerance. Not reproduced otherwise. All
    combinations are shown.
- id: fig3b-classifier-lures-lower
  statement: In Phase 5, classifier evidence for associative recall was lower on familiar lure trials (5
    targets) than on associative cue trials with 5 targets and with 1 target.
  source: Results, Memory reactivation during MOT tasks, paragraph 4; Figure 3b
  quote: classifier output for familiar lure (5 MOT target) trials was significantly lower than
    associative cue (5 MOT targets) trials, BSR = −3.95, P < 0.001, and associative cue (1 MOT
    target) trials, BSR = −4.48, P < 0.001
  statistics:
  - about: familiar lure 5 targets against cue 5 targets
    test: bootstrap ratio
    statistic: BSR = -3.95
    p: 0.001
    p_relation: "<"
    n: 23 participants
  - about: familiar lure 5 targets against cue 1 target
    test: bootstrap ratio
    statistic: BSR = -4.48
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, classifier evidence, familiar lure minus cue 5 targets
    value: -3.95
    tolerance: 0.395
  - quantity: BSR, classifier evidence, familiar lure minus cue 1 target
    value: -4.48
    tolerance: 0.448
  depends_on:
  - classifier-above-chance
  criterion: The measure, test and readings of fig3b-classifier-load. Reproduced when, under one
    combination, both BSRs are below -1.96 and within tolerance. Partially reproduced when only one
    is below -1.96, or both are but not both within tolerance. Not reproduced otherwise.
- id: classifier-trialwise-normality
  statement: Trial-wise classifier evidence in Phase 5 did not depart from a normal distribution within
    participants, with mean Shapiro-Wilk p-values of 0.48 (cue, 5 targets) and 0.37 (cue, 1 target),
    well above 0.05, which argues against a mixture of all-or-none recall.
  source: Results, Memory reactivation during MOT tasks, paragraph 5
  quote: the mean of participant P -values in the associative cue (5 MOT targets) condition falling well
    above the cutoff of 0.05 required to assert non-normality, M = 0.48, BSR = 7.53, P < 0.001.
    Normality was therefore upheld. This same pattern of high P- values was seen in the 1-MOT target
    condition, M = 0.37, BSR = 5.93, P < 0.001
  statistics:
  - about: mean Shapiro-Wilk p-value against 0.05, cue 5 targets
    test: bootstrap ratio
    statistic: BSR = 7.53
    p: 0.001
    p_relation: "<"
    n: 23 participants
  - about: mean Shapiro-Wilk p-value against 0.05, cue 1 target
    test: bootstrap ratio
    statistic: BSR = 5.93
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: mean over participants of the Shapiro-Wilk p-value, cue 5 targets
    value: 0.48
    tolerance: 0.048
  - quantity: mean over participants of the Shapiro-Wilk p-value, cue 1 target
    value: 0.37
    tolerance: 0.037
  - quantity: BSR of the p-values against 0.05, cue 5 targets
    value: 7.53
    tolerance: 0.753
  - quantity: BSR of the p-values against 0.05, cue 1 target
    value: 5.93
    tolerance: 0.593
  depends_on:
  - classifier-above-chance
  criterion: Per participant and condition, a Shapiro-Wilk test on the trial values (30 trials), then
    the bootstrap ratio over participants of the p-values minus the cutoff of 0.05, the comparison
    the sentence describes. A trial's value is read as its mean evidence in the 4 to 18 s window, as
    in fig3b-classifier-load and with its readings; the paper does not define it again here.
    Reproduced when, under one combination, both BSRs are above 1.96 and all four values are within
    tolerance. Partially reproduced when both BSRs are above 1.96 but not all values are within
    tolerance, or only one BSR is above 1.96. Not reproduced otherwise. The paper's inspection of
    histograms has no stated measure and is not judged.
- id: fig4b-accuracy-reactivated-not-lower
  statement: In the Phase 6 memory test, 4AFC accuracy was numerically lower for cues reactivated with 5
    targets or 1 target than for cues omitted from Phase 5, but neither difference was significant.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4b
  quote: was numerically lower than accuracy for baseline cues (which were omitted from Phase 5 MOT
    reactivation), but these differences from baseline were not significant ... BSR = −1.47, P =
    n.s. for the associative cue (5 MOT targets) condition, and BSR = −0.95, P = n.s. for the
    associative cue (1 MOT target) condition
  statistics:
  - about: cue 5 targets against omitted
    test: bootstrap ratio
    statistic: BSR = -1.47
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: cue 1 target against omitted
    test: bootstrap ratio
    statistic: BSR = -0.95
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, judged on the paper's bootstrap ratio (as in
    fig2a-localizer-accuracy-at-goal) of the paired differences in Phase 6 accuracy, each condition
    minus omitted, 10 cues per condition, over all trials (Methods, Phases 4 and 6). A trial with no
    response in 3 s counts as not correct; leaving it out is a variant, because the paper does not
    say. Reproduced when |BSR| is below 1.96 for both and both mean differences are negative.
    Partially reproduced when |BSR| is below 1.96 for both but a mean difference is not negative, or
    when only one comparison is without a significant difference. Not reproduced when both differ
    significantly. The change from Phase 4 to Phase 6 is a variant.
- id: fig4b-accuracy-load-no-difference
  statement: Phase 6 accuracy did not differ between cues reactivated with 5 targets and with 1 target.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4b
  quote: no reliable difference in accuracy was found between associative cue (5 MOT targets) and
    associative cue (1 MOT target) trials, BSR = −0.29, P = n.s
  statistics:
  - test: bootstrap ratio, 5 against 1 target
    statistic: BSR = -0.29
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, on the measure and test of fig4b-accuracy-reactivated-not-lower, 5
    targets minus 1 target. Reproduced when |BSR| is below 1.96, not reproduced otherwise; report
    the BSR and the mean difference either way.
- id: fig4c-reactivated-slower
  statement: In the Phase 6 memory test, participants responded more slowly to cues that had been
    reactivated in Phase 5, with 5 targets or with 1 target, than to cues omitted from Phase 5.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4c
  quote: Participants responded more quickly to associative cues left out from the Phase 5 memory
    reactivation task than associative cues that had been presented with 5 MOT targets, BSR = 2.51, P
    < 0.05, or 1 MOT target, BSR = 2.62, P < 0.01
  statistics:
  - about: cue 5 targets against omitted
    test: bootstrap ratio
    statistic: BSR = 2.51
    p: 0.05
    p_relation: "<"
    n: 23 participants
  - about: cue 1 target against omitted
    test: bootstrap ratio
    statistic: BSR = 2.62
    p: 0.01
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, Phase 6 RT, cue 5 targets minus omitted
    value: 2.51
    tolerance: 0.251
  - quantity: BSR, Phase 6 RT, cue 1 target minus omitted
    value: 2.62
    tolerance: 0.262
  criterion: 4AFC response time in Phase 6 over all trials with a response, correct or not (Methods,
    Phases 4 and 6, "accuracy and reaction time for all trials of each memory test"), per
    participant and condition; bootstrap ratio of the paired differences as in
    fig2a-localizer-accuracy-at-goal. The sign is taken as reactivated minus omitted, from the
    direction the sentence states. Open in the paper, the average within a participant, either (a)
    the median, which the Results name for the dot-tracking RT, or (b) the mean. Reproduced when,
    under one reading, both BSRs are above 1.96 and within tolerance. Partially reproduced when only
    one is above 1.96, or both are but not both within tolerance. Not reproduced otherwise. The
    change from Phase 4 to Phase 6 is a variant, because the Discussion speaks of a comparison with
    the pre-reactivation test while the Results test Phase 6 between conditions.
- id: fig4c-rt-load-no-difference
  statement: Phase 6 response times did not differ between cues reactivated with 5 targets and with 1
    target.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4c
  quote: there was no difference in response times for associative cue (5 MOT targets) or associative cue
    (1 MOT target) trials, BSR = 0.38, P = n.s.
  statistics:
  - test: bootstrap ratio, 5 against 1 target
    statistic: BSR = 0.38
    p: 0.05
    p_relation: ">"
    n: 23 participants
  criterion: A claim of absence, on the measure and test of fig4c-reactivated-slower, 5 targets minus 1
    target, with the median RT; the mean RT is a variant. Reproduced when |BSR| is below 1.96, not
    reproduced otherwise; report the BSR and the mean difference either way.
- id: fig4d-classifier-five-targets-reduced
  statement: In the Phase 6 memory test, classifier evidence for associative recall was lower for cues
    reactivated with 5 targets than for cues omitted from Phase 5.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4d
  quote: reduced classifier signal was observed in association with associative cue (5 MOT targets)
    trials relative to ones left out from Phase 5 memory reactivation, BSR = −2.58, P < 0.01
  statistics:
  - test: bootstrap ratio, cue 5 targets against omitted
    statistic: BSR = -2.58
    p: 0.01
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: BSR, Phase 6 classifier evidence, cue 5 targets minus omitted
    value: -2.58
    tolerance: 0.258
  depends_on:
  - classifier-above-chance
  criterion: >-
    The classifier of fig3b-classifier-load (trained on all Phase 3 trials) applied to every Phase 6
    volume; evidence is the cue output minus the familiar lure output. Each trial's timecourse is
    normalized by subtracting its value at TR 0, the onset of the cue, and the measure is its mean
    from 4 to 8 s after onset (Methods, Classifier output as a dependent measure). Average over the
    10 cues of each condition, then the bootstrap ratio of the paired difference, 5 targets minus
    omitted. Open in the paper, (1) the end of the window, either (a) the volumes at 4, 6 and 8 s
    (TR 2 to TR 4), or (b) those acquired wholly within it (TR 2 and TR 3); (2) the voxel scaling
    and atlas readings of classifier-above-chance. Reproduced when, under one combination, BSR is
    below -1.96 and within tolerance. Partially reproduced when it is below -1.96 but never within
    tolerance. Not reproduced otherwise. All combinations are shown. The change from Phase 4 to
    Phase 6 is a variant, for the reason given in fig4c-reactivated-slower.
- id: fig4d-classifier-other-no-difference
  statement: Phase 6 classifier evidence did not differ significantly between cues reactivated with 1
    target and omitted cues, nor between cues reactivated with 5 targets and with 1 target.
  source: Results, Impact of memory reactivation on subsequent recall, paragraph 1; Figure 4d
  quote: No such difference was found for associative cue (1 MOT target) trials, BSR = −1.47, P = n.s.,
    and there was also no significant difference in classifier output for associative cue (5 MOT
    targets) and associative cue (1 MOT target) trials, BSR = −0.72, P = n.s.
  statistics:
  - about: cue 1 target against omitted
    test: bootstrap ratio
    statistic: BSR = -1.47
    p: 0.05
    p_relation: ">"
    n: 23 participants
  - about: cue 5 targets against cue 1 target
    test: bootstrap ratio
    statistic: BSR = -0.72
    p: 0.05
    p_relation: ">"
    n: 23 participants
  depends_on:
  - classifier-above-chance
  criterion: A claim of absence, on the measure and test of fig4d-classifier-five-targets-reduced, with
    the window at 4, 6 and 8 s and the classifier reading that best matches the paper's accuracy in
    classifier-above-chance; the other readings are variants. Reproduced when |BSR| is below 1.96
    for both comparisons, partially reproduced when it is for one, not reproduced when it is for
    neither. Report each BSR and mean difference.
- id: fig4-weakening-greatest-five-targets
  statement: Numerically, weakening relative to omitted cues was greatest for cues reactivated with 5
    targets on all three measures, accuracy, reaction time and classifier output.
  source: Discussion, Effects of partial reactivation on memory, paragraph 1; Figure 4b to 4d
  quote: Numerically, weakening (i.e., a reduction in memory strength relative to the
    omit/not-reactivated condition) was consistently greatest across our dependent measures
    (accuracy, reaction time, and classifier output) for associative cue (5 MOT targets) trials
  depends_on:
  - classifier-above-chance
  criterion: A numerical comparison of Phase 6 group means, with no test, on the measures of
    fig4b-accuracy-reactivated-not-lower, fig4c-reactivated-slower and
    fig4d-classifier-five-targets-reduced and with the readings they name. Weakening is lower
    accuracy, longer RT or lower classifier evidence than for omitted cues. Reproduced when, under
    one combination of readings, cues with 5 targets show weakening and more of it than cues with 1
    target on all three measures. Partially reproduced when they do on two at most. Not reproduced
    when they do on none.
EOF
python tools/claims_check.py claims/poppenk-2017.yaml paper/10.1162-jocn_a_01132.txt
grep -nP '—|\brather\b' claims/poppenk-2017.yaml; git status --short | head
python3 -c "
import yaml;c=yaml.safe_load(open('claims/poppenk-2017.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/poppenk-2017.yaml';s=open(p).read()
a="Partially reproduced when they do on two at most. Not reproduced\n    when they do on none."
assert s.count(a)==1
s=s.replace(a,"Partially reproduced when they do on one or two. Not reproduced\n    when they do on none.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/poppenk-2017.yaml paper/10.1162-jocn_a_01132.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/poppenk-2017.yaml` with 31 claims. The quote checker finds no problems, and nothing was committed.

**Text read**
- I read the full text as served by PubMed Central (PMC5502712): Methods, Results, legends and Table 1. It cites no supplement.
- There was no PDF, so I read no figure images and took no values from figures.
- The paper links only the Princeton MVPA Toolbox, a general library. I read it at commit `214b50d`.
- The paper says its classifier follows Poppenk & Norman (2014). That paper was not supplied and I did not read it.
- For the dataset, I meant to read only the title and description. The registry record I printed also showed file counts and a few top-level file names; I opened no data files.

**Counts**

| Claims | Quotes | Statistics | Criteria | Expected values |
|---|---|---|---|---|
| 31 | 31 | 27 | 31 | 19 |

Null results printed "P = n.s." are recorded as p > 0.05, the paper's threshold. Claims of absence are judged on the paper's test alone, with one main reading and the others as variants.

**Details the paper leaves open, with the readings named**
- **Trials with no response:** counted as not correct, or left out.
- **5-target trials:** cues and lures pooled, or cues only. For Phase 5 accuracy against 85%, the mean of the two conditions is also a variant.
- **Response times:** for the dot probe, all answered trials or correct ones only. For the memory test, the median or the mean.
- **Visualization ratings:** pooled, or averaged per trial first. The variance denominator, the slope fit and missing ratings also have named readings.
- **Train-to-criterion scores:** every pass, or only the pass with the correct choice. For Phase 5, all 30 items or only those in the condition.
- **Classifier:**
  - scored per volume or per trial
  - voxels z-scored or not
  - Desikan-Killiany or Destrieux labels for the mask
  - fold assignment not given, so presentation order is used and the spread over random assignments shown
- **Classifier time windows:** onset at the word cue or at trial start (Phase 5), and whether the last volume is included. For the lure test in the localizer, held-out volumes are the main reading and the 4 to 18 s window is a variant.
- **Weakening:** Phase 6 between conditions, as the Results test it. Change from Phase 4 is a variant.

**Missing from the paper or inconsistent**
- It gives no analysis code, condition means for most tests, or p-values for null results.
- Classifier accuracy has BSR 3.11 in the Methods and 3.18 in the Results.
- Ratings every 5 s over 18 s would give three prompts, but the Results analyse four.
- The Phase 5 baseline starts at TR -2, before the stated timecourse start of TR -1.
- The Discussion describes weakening relative to the pre-reactivation test, but the Results report no such test.

The staircase and train-to-criterion claims, and those comparing with train-to-criterion scores, need behavioural data from outside the four scanned tasks. The author will have to check whether the dataset holds them.

## End of run

14 turns, 4 minutes, $1.45 at API prices, result: success.
