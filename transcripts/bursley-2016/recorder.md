# bursley-2016 · recorder · run 52872964742

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; head -n 5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py bursley-2016; ls -la transcripts/bursley-2016 summaries | head -40; wc attempts/bursley-2016-01.yaml claims/bursley-2016.yaml transcripts/bursley-2016/*.md; grep -n -B12 -A25 ds000168 targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bursley-2016-01.yaml"
}
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fc8c1360-490a-4759-871b-5f41a8ce1cb5/tool-results/bnk1wdbpe.txt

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
1	schema_version: 3
2	id: bursley-2016-01
3	datasets:
4	- archive: openneuro
5	  id: ds000168
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds000168.v1.0.0
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0127522
10	date: 2026-12-30
11	entry: bursley-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 521 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/bursley-2016.yaml"
}
```

```
1	# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
2	# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
3	# ds000168.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
8	# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
9	# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
10	# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
11	# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
12	# MATLAB R2011b and "custom MATLAB scripts".
13	# Of the dataset, only the archive's title and readme were read. The readme says the data are
14	# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
15	# scores for the two distractor-condition memory tests, the immediate-recall test, the two
16	# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
17	#
18	# Data the paper used, as it reports them.
19	# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
20	#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/bursley-2016/author-report.md
```

```
The attempt on bursley-2016 is finished: 12 of 13 claims were tested and one is blocked. The entry passes its checks, ran cleanly in 15.4 minutes, and is handed over. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| fig2-distractor-improves-recall | reproduced | 8.73 vs 7.94, t = 2.142 (same) |
| vocabulary-accuracy-no-difference | reproduced | t = 0.729, p = 0.471 (same) |
| vocabulary-rt-no-difference | blocked, `data_missing` | no reaction times in the dataset |
| fig3-encoding-clusters | partially reproduced, assumed | 2 of 4 clusters (left DLPFC, PrC) |
| table1-encoding-peaks | not reproduced | 1 of 8 values within tolerance |
| fig4-dlpfc-discriminates-vocabulary-tasks | not reproduced | p = 0.325 (0.023) |
| fig4-prc-discriminates-vocabulary-tasks | not reproduced | p = 0.081 (0.006) |
| fig4-mfg-marginal-discrimination | not reproduced | p = 0.368 (0.063) |
| fig4-precentral-no-discrimination | reproduced | p = 0.954 |
| hippocampus-no-discrimination | reproduced, assumed | p = 0.690 left, 0.827 right |
| fig4-dlpfc-encoding-classified-as-distractor | not reproduced, assumed | 52.8%, p = 0.054 (52.0%, 0.030) |
| fig4-prc-encoding-not-above-chance | reproduced, assumed | 48.9%, p = 0.899 |
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bnk1wdbpe.txt); wc $f; sed -n 25,330p $f | cut -c1-600 | head -c 24000
```

```
577  6805 40968 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fc8c1360-490a-4759-871b-5f41a8ce1cb5/tool-results/bnk1wdbpe.txt
under it, where the next closest reading (aca) gives 60.6% and would be
reproduced. The per-animal claim is partial because BK49 cannot be tested, the
other four animals passing, and `fig1bc-session-types` because 32 of 645 runs
are slower than the tolerance allows. `cells-analysed` is not reproduced, with
760 cells recorded and 485 kept against 930 and 679; the missing sessions
explain the recorded total but not the 285 fixed-distance cells, where the
authors kept 347 in the same sessions. `fig3b-roc-threshold` is a near miss: the
best threshold is -0.02, not distinguishable from 0 in a bootstrap, but the
Youden index at 0 is 86% of its peak where the criterion asks for 90%.
`fig3c-shuffle` fails in all 48 combinations under five seeds once runs are
truly cut at 16 s, which does not show that session type has no effect. The two
firing-rate claims reproduce with weak support, as the paper's test on 10
histogram bar heights has little power. Round 1 found that some outcomes hang on
a narrow choice of reading, that failures from missing sessions should be kept
apart from the others, that the shuffle conclusion needed careful wording and
that the check of the port against the authors' table left out the FIT slopes;
adding them exposed an outlier rule that removed too few runs, and once
corrected the slopes agreed in all 594 cells, against 556 before, with no
outcome changed. Round 2 found statements of the record that no output
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bnk1wdbpe.txt); sed -n '25,$p' $f | cut -c1-600 | tail -c +24001 | head -c 20000; ls transcripts/bursley-2016
```

```
or). Recordings the
paper analyses are not in the dataset: the norpA fly, the Cha-Gal4 behaving
fly, the GFP controls, the TH-Gal4 and DDC-Gal4 ArcLight flies and the bead
recordings, and the two TH-Gal4-only flies have neither behaviour nor
components; seven claims are blocked for this (major). The deposited component
sets hold every ICA component (118 to 236 per ArcLight fly) with no label for
which are activity-related, while the paper counts 28 to 77 per ArcLight fly
(major). The descriptor gives the ball columns as forward speed, right turning
and left turning, but in GSB2 to GSB5 and GSB7 columns 1 and 2 are almost never
high together (0 to 3.4% of samples) while column 3 is high with either, which
fits columns 1 and 2 being turning and column 3 forward speed, as the paper's
code uses them (major). Five behaving flies have no behaviour file, three have
no hand annotation, and in GSB2 the groom and rest columns are all zero (major).
For GSB1 to GSB5 the preprocessed and component series hold 1.8 to 2.9 times as
many frames as the raw volumes, as the fluorescence was interpolated onto the
behaviour video's time stamps, which the dataset does not say, and the video
time stamps are not deposited (major). Four raw volume files store time in the
third axis, and every header gives voxel size 1 and time step 0 or 1; GSB1 to
GSB4 have two behaviour columns the descriptor does not describe; AOL1a, GOL5a
and GOL7 begin with the excitation light off; TDGSB2_psfproj_dff_kfAvROI.mat is
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bursley-2016; for f in $(ls *-report.md | grep -v '^author-report.md'); do echo "=== $f"; cat $f; done | head -c 28000
```

```
=== author-revise-1-report.md
The round-1 revision of `bursley-2016-01` is finished, and no outcome changed. The verifier agreed with all 13 outcomes. The full re-run passed in 14 minutes, the entry check reports 0 errors, and the conclusions match the new numbers. Nothing was committed or pushed.

## What changed behind the outcomes
- **Encoding claims, new adopted reading:** the encoding volumes are now centered on one mean over both encoding blocks, the reading the verifier said was missing. It matches how the vocabulary blocks are centered, and I chose it before computing its result.

| Region | Before | Now | Outcome |
|---|---|---|---|
| Left DLPFC | 52.84%, p = 0.054 | 51.44%, p = 0.242 | not reproduced |
| PrC | 48.93%, p = 0.899 | 49.67%, p = 0.623 | reproduced |

- **The DLPFC encoding outcome is unstable:** keeping all 48 encoding volumes gives 52.21%, p = 0.037, which would reproduce the claim. Removing the training data's mean would make it a partial reproduction. The record now says this.

## Corrected
- **Order of choices:** the record said the pattern readings were chosen before any result was seen. The author transcript does not support that, so I withdrew it for both pattern analyses.
- **Figure 4 argument:** I also withdrew the standard-error comparison as a reason for the encoding reading, because it relies on a result.
- **Peak detection:** local maxima now use 18 neighbours, as SPM8 does. No cluster count changed.

## Added
- **Slow drift:** 37 of the 41 d' values that are exactly 0 come from recordings where both folds gave every test volume the same label. The null results are now described as weak evidence.
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if 'ds000168' in [v for v in o.values() if isinstance(v,str)]: print(json.dumps(o,indent=1))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
d=json.load(open('targets/dandisets.json'));w(d)
if isinstance(d,dict): print([ (k,v) for k,v in d.items() if 'ds000168' in k])
E
grep -n "ds000168" targets/dandisets.json; tail -c 700 transcripts/bursley-2016/verifier-2-report.md; cat summaries/README.md summaries/a[bdgi]*-01.md; git status --short; grep -nE "failed|time limit|timed out|hung" transcripts/bursley-2016/*-report.md; date
```

```
[]
hat the recording does not fit sub-11's order. Fifteen subjects share order A, so it is consistent with sub-07 but does not identify that person uniquely. "sub-11's own images are missing" is well supported.
- **Versions:** cell 6 shows the duplication in 1.0.0 and prints `True` for the same two pairs in 00001. Both named versions are supported. No `fixed_in` is given, which is correct, as no version shown fixes it.
- **Rating:** `critical` is right. One recording is deposited as two subjects, one of them with the wrong task order, and the notebook reports no notice of it in the files. An analysis that takes the files as given counts one person twice and models sub-11 with the wrong blocks.
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it eval
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rnil "ds000168" targets docs tools | head; head -c 900 targets/dandisets.json; grep -c OPENNEURO targets/dandisets.json; grep -rn "catalystneuro" docs/agents/recorder.md; grep -L "^The dataset was converted" $(grep -l OpenNeuro docs/pilot-notes/*.md) | head -3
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
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/bursley-2016-01.md <<'E'
# bursley-2016, Bursley et al. 2016

Five claims reproduced on the dataset, one partially and six not reproduced;
one is blocked for missing data. Four outcomes rest on an assumption:
`fig3-encoding-clusters`, that the instruction, bonus and trivia screens are
modelled and that any local maximum counts as a cluster's peak,
`hippocampus-no-discrimination`, on the Harvard-Oxford atlas masks, and the two
claims on classified encoding activity, on the training blocks, the volumes
dropped and the mean removed. Both verification rounds agreed with all 13
outcomes and no change was proposed after the second, so there was no third
round. It pins version 1.0.0. The paper, Bursley, Nestor, Tarr and Creswell,
"Awake, Offline Processing during Associative Learning" (PLOS ONE
11(4):e0127522), scans 35 people who learn names of fictitious animals, and
reports that recall is better after a two-minute vocabulary task than
immediately, that patterns in left DLPFC and precuneus (PrC) tell that task
from an independent vocabulary task, and that encoding activity in left DLPFC
is classified more often as the former, which it takes as reactivation during
offline processing. The claims were written from the version of record; the
paper links no code. All could be tested but the one on vocabulary reaction
times, the image claims on 34 recordings and one functional run. The recall
benefit reproduces (8.73 against 7.94, t(34) = 2.142, p = 0.039), though a
signed-rank test gives p = 0.056, and so does the equal vocabulary accuracy. Of
the four encoding clusters left DLPFC and PrC are found; the PrC match is a
local maximum in a cluster of 4,933 voxels and is lost with the affine part of
the normalization alone, and by highest peaks only the claim would not be
reproduced. One of eight Table 1 values is within tolerance. No reading
separates the two vocabulary tasks in left DLPFC (p = 0.325 against 0.023) or
PrC (p = 0.081 against 0.006), but the test has little power, and in PrC two
variants outside the criterion pass, a sphere at the peak found here (p = 0.031)
and removal of a straight line over the run (p = 0.018). The absence claims in
right precentral gyrus and hippocampus therefore reproduce with weak support.
The left DLPFC encoding outcome is unstable: 51.44% with p = 0.242 as adopted,
52.21% with p = 0.037 when all 48 encoding volumes are kept, which would
reproduce it, and 64 to 77% with the training data's means removed, which would
be partial. The PrC encoding claim reproduces but would not with the training
data's means removed. The percentage in left DLPFC rises over the encoding
period (r = 0.80), where the paper has r(33) = -0.31. Round 1 found that the
encoding reading was justified by a comparison with the paper's Figure 4, which
is a result, and that a joint mean over both encoding blocks had not been run;
the author withdrew the argument and adopted the joint mean, by the author's
account before its result was computed, which the files cannot confirm. It moved
left DLPFC from 52.84% (p = 0.054) to 51.44% and changed no outcome. Round 2
found sentences that no output supported, which were removed, reworded or backed
by a printed output. The author asked a reader no questions. SPM8 needs MATLAB
and was not run: most steps were re-implemented from its source, with ANTs for
coregistration and normalization. The notebook ran in 15.4 minutes at first, and
the last two runs took 14 and 19. One development command hung for an hour on a
classifier that could not converge and hit its time limit, and a wrong ANTs
setting gave bad registrations until it was fixed before the final runs.

sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte,
in versions 00001 and 1.0.0, while their sex, task order and scores differ
(critical). The recording follows sub-07's task order and not sub-11's (variance
explained by the task blocks 0.078 against 0.050), so sub-11's own images are
missing, though fifteen subjects share sub-07's order and it does not by itself
identify the person; an analysis of the files as given counts one person twice
and models sub-11 with the wrong blocks. There are no reaction times and no
single-trial responses, only whole blocks and totals per task (major). The BOLD
runs appear to have been realigned before deposit, which neither the README nor
the JSON files mention (major): the largest shift from the first volume is 0.085
mm over 22 minutes, and the original motion estimates are not given, so motion
cannot be modelled or used to exclude subjects as in the paper. The other
findings on the data are minor. The second 528-volume run the paper describes, a
"fast mapping" task whose results it does not report, is left out without
notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing has
a probability of 3e-8, and the paper's means include these scores. The filename
column of every `scans.tsv` names a file that does not exist. The events files
call the distractor-condition and independent vocabulary blocks alike, so the
condition has to be read from the order of blocks, and give the trivia block 70
s where the paper says 60 s. In the paper, the Methods name a signed-rank test
for the pattern analyses and the Results a rank-sum test, the correlation over
the encoding period has 33 degrees of freedom where the period has 48 volumes,
and the standard deviations printed with the vocabulary means are over 70 task
occurrences, while the test beside them has 34 degrees of freedom. The questions
put to the paper's authors are over which volumes patterns were centered, which
blocks trained the classifier in each fold and in the encoding analysis, whether
the first encoding volumes were dropped and which mean was removed from them,
whether slow signal changes were removed, which SVM software and cost were used,
how the hippocampal ROIs were defined, which 35 points the correlation rests on,
and whether Table 1, which lists no cluster in visual cortex, is encoding
against fixation, with which screens modelled and whether over the second run
too.

The author's points on the protocol: it does not say when to substitute software
that cannot be installed, here SPM8, and when to block as `not_runnable`; ANTs
samples at random and five full seed runs would have come close to the notebook
limit, so it was made to sample every voxel; "a peak within 15 mm" in the claims
file does not say whether side peaks count, and it was taken literally with both
counts shown; one named reading, centering each block, leaves a linear
classifier no information and was counted as no discrimination; absence claims
are to be judged on the paper's test alone, but that test is itself open here,
and the adopted reading was used and marked assumed; templates and atlases do
not clearly fit `with_inputs` or `with_labels` and were listed under `inputs`;
`measured` cannot hold a missing value for a cluster that was not found, so it
was left out for `table1-encoding-peaks`; and duplicate recordings with
different behavioural scores are not covered, and all 35 subjects were kept for
behaviour and 34 for images.
E
cat > summaries/bursley-2016-01.md <<'E'
The paper's behavioural finding held up in this data, but its main brain findings did not. People recalled more animal names after a two-minute distractor task than immediately after learning, as reported. Activity patterns in left DLPFC and precuneus did not reliably distinguish the distractor task from an independent vocabulary task, in a test with little power whose details the paper leaves open. The key sign of offline reactivation, encoding activity in left DLPFC being classified as the distractor task more often than chance, did not reproduce (51.4%, p = 0.24), but this result is unstable and depends on processing choices the paper does not describe. Of the four regions reported as active during encoding, only left DLPFC and precuneus were found.
E
wc -w summaries/bursley-2016-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/bursley-2016-01.md summaries/bursley-2016-01.md; git status --short docs summaries; awk 'length>80' docs/pilot-notes/bursley-2016-01.md
```

```
122 summaries/bursley-2016-01.md
?? docs/pilot-notes/bursley-2016-01.md
?? summaries/bursley-2016-01.md
notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing has
```

**Agent**

The summary is 122 words, over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/bursley-2016-01.md <<'E'
The paper's behavioural finding held up in this data, but its main brain findings did not. People recalled more animal names after a two-minute distractor task than immediately after learning. Activity patterns in left DLPFC and precuneus did not reliably distinguish the distractor task from an independent vocabulary task, in a test with little power whose details the paper leaves open. The key sign of offline reactivation, encoding activity in left DLPFC classified as the distractor task more often than chance, did not reproduce (51.4%, p = 0.24), but this result is unstable and depends on processing choices the paper does not describe. Of four regions reported as active during encoding, only left DLPFC and precuneus were found.
E
wc -w summaries/bursley-2016-01.md
python3 - <<'E'
p='docs/pilot-notes/bursley-2016-01.md'
s=open(p).read()
a='''notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing has
a probability of 3e-8, and the paper's means include these scores. The filename
'''
assert a in s
s=s.replace(a,'''notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing
has a probability of 3e-8, and the paper's means include these scores. The filename
''')
open(p,'w').write(s)
E
cat docs/pilot-notes/bursley-2016-01.md
```

```
118 summaries/bursley-2016-01.md
# bursley-2016, Bursley et al. 2016

Five claims reproduced on the dataset, one partially and six not reproduced;
one is blocked for missing data. Four outcomes rest on an assumption:
`fig3-encoding-clusters`, that the instruction, bonus and trivia screens are
modelled and that any local maximum counts as a cluster's peak,
`hippocampus-no-discrimination`, on the Harvard-Oxford atlas masks, and the two
claims on classified encoding activity, on the training blocks, the volumes
dropped and the mean removed. Both verification rounds agreed with all 13
outcomes and no change was proposed after the second, so there was no third
round. It pins version 1.0.0. The paper, Bursley, Nestor, Tarr and Creswell,
"Awake, Offline Processing during Associative Learning" (PLOS ONE
11(4):e0127522), scans 35 people who learn names of fictitious animals, and
reports that recall is better after a two-minute vocabulary task than
immediately, that patterns in left DLPFC and precuneus (PrC) tell that task
from an independent vocabulary task, and that encoding activity in left DLPFC
is classified more often as the former, which it takes as reactivation during
offline processing. The claims were written from the version of record; the
paper links no code. All could be tested but the one on vocabulary reaction
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/bursley-2016-01.md'
s=open(p).read()
a='''signed-rank test gives p = 0.056, and so does the equal vocabulary accuracy. Of
the four'''
assert a in s
s=s.replace(a,'''signed-rank test gives p = 0.056; the equal vocabulary accuracy reproduces too. Of
the four''')
open(p,'w').write(s)
E
git status --short docs summaries
```

```
?? docs/pilot-notes/bursley-2016-01.md
?? summaries/bursley-2016-01.md
```

**Agent**

Both files are written and nothing is committed. `targets/dandisets.json` has no entry for ds000168, so the notes make no statement about a CatalystNeuro conversion.

**`docs/pilot-notes/bursley-2016-01.md`**

# bursley-2016, Bursley et al. 2016

Five claims reproduced on the dataset, one partially and six not reproduced; one is blocked for missing data. Four outcomes rest on an assumption: `fig3-encoding-clusters`, that the instruction, bonus and trivia screens are modelled and that any local maximum counts as a cluster's peak, `hippocampus-no-discrimination`, on the Harvard-Oxford atlas masks, and the two claims on classified encoding activity, on the training blocks, the volumes dropped and the mean removed. Both verification rounds agreed with all 13 outcomes and no change was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Bursley, Nestor, Tarr and Creswell, "Awake, Offline Processing during Associative Learning" (PLOS ONE 11(4):e0127522), scans 35 people who learn names of fictitious animals, and reports that recall is better after a two-minute vocabulary task than immediately, that patterns in left DLPFC and precuneus (PrC) tell that task from an independent vocabulary task, and that encoding activity in left DLPFC is classified more often as the former, which it takes as reactivation during offline processing. The claims were written from the version of record; the paper links no code. All could be tested but the one on vocabulary reaction times, the image claims on 34 recordings and one functional run. The recall benefit reproduces (8.73 against 7.94, t(34) = 2.142, p = 0.039), though a signed-rank test gives p = 0.056; the equal vocabulary accuracy reproduces too. Of the four encoding clusters left DLPFC and PrC are found; the PrC match is a local maximum in a cluster of 4,933 voxels and is lost with the affine part of the normalization alone, and by highest peaks only the claim would not be reproduced. One of eight Table 1 values is within tolerance. No reading separates the two vocabulary tasks in left DLPFC (p = 0.325 against 0.023) or PrC (p = 0.081 against 0.006), but the test has little power, and in PrC two variants outside the criterion pass, a sphere at the peak found here (p = 0.031) and removal of a straight line over the run (p = 0.018). The absence claims in right precentral gyrus and hippocampus therefore reproduce with weak support. The left DLPFC encoding outcome is unstable: 51.44% with p = 0.242 as adopted, 52.21% with p = 0.037 when all 48 encoding volumes are kept, which would reproduce it, and 64 to 77% with the training data's means removed, which would be partial. The PrC encoding claim reproduces but would not with the training data's means removed. The percentage in left DLPFC rises over the encoding period (r = 0.80), where the paper has r(33) = -0.31. Round 1 found that the encoding reading was justified by a comparison with the paper's Figure 4, which is a result, and that a joint mean over both encoding blocks had not been run; the author withdrew the argument and adopted the joint mean, by the author's account before its result was computed, which the files cannot confirm. It moved left DLPFC from 52.84% (p = 0.054) to 51.44% and changed no outcome. Round 2 found sentences that no output supported, which were removed, reworded or backed by a printed output. The author asked a reader no questions. SPM8 needs MATLAB and was not run: most steps were re-implemented from its source, with ANTs for coregistration and normalization. The notebook ran in 15.4 minutes at first, and the last two runs took 14 and 19. One development command hung for an hour on a classifier that could not converge and hit its time limit, and a wrong ANTs setting gave bad registrations until it was fixed before the final runs.

sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte, in versions 00001 and 1.0.0, while their sex, task order and scores differ (critical). The recording follows sub-07's task order and not sub-11's (variance explained by the task blocks 0.078 against 0.050), so sub-11's own images are missing, though fifteen subjects share sub-07's order and it does not by itself identify the person; an analysis of the files as given counts one person twice and models sub-11 with the wrong blocks. There are no reaction times and no single-trial responses, only whole blocks and totals per task (major). The BOLD runs appear to have been realigned before deposit, which neither the README nor the JSON files mention (major): the largest shift from the first volume is 0.085 mm over 22 minutes, and the original motion estimates are not given, so motion cannot be modelled or used to exclude subjects as in the paper. The other findings on the data are minor. The second 528-volume run the paper describes, a "fast mapping" task whose results it does not report, is left out without notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing has a probability of 3e-8, and the paper's means include these scores. The filename column of every `scans.tsv` names a file that does not exist. The events files call the distractor-condition and independent vocabulary blocks alike, so the condition has to be read from the order of blocks, and give the trivia block 70 s where the paper says 60 s. In the paper, the Methods name a signed-rank test for the pattern analyses and the Results a rank-sum test, the correlation over the encoding period has 33 degrees of freedom where the period has 48 volumes, and the standard deviations printed with the vocabulary means are over 70 task occurrences, while the test beside them has 34 degrees of freedom. The questions put to the paper's authors are over which volumes patterns were centered, which blocks trained the classifier in each fold and in the encoding analysis, whether the first encoding volumes were dropped and which mean was removed from them, whether slow signal changes were removed, which SVM software and cost were used, how the hippocampal ROIs were defined, which 35 points the correlation rests on, and whether Table 1, which lists no cluster in visual cortex, is encoding against fixation, with which screens modelled and whether over the second run too.

The author's points on the protocol: it does not say when to substitute software that cannot be installed, here SPM8, and when to block as `not_runnable`; ANTs samples at random and five full seed runs would have come close to the notebook limit, so it was made to sample every voxel; "a peak within 15 mm" in the claims file does not say whether side peaks count, and it was taken literally with both counts shown; one named reading, centering each block, leaves a linear classifier no information and was counted as no discrimination; absence claims are to be judged on the paper's test alone, but that test is itself open here, and the adopted reading was used and marked assumed; templates and atlases do not clearly fit `with_inputs` or `with_labels` and were listed under `inputs`; `measured` cannot hold a missing value for a cluster that was not found, so it was left out for `table1-encoding-peaks`; and duplicate recordings with different behavioural scores are not covered, and all 35 subjects were kept for behaviour and 34 for images.

**`summaries/bursley-2016-01.md`**

The paper's behavioural finding held up in this data, but its main brain findings did not. People recalled more animal names after a two-minute distractor task than immediately after learning. Activity patterns in left DLPFC and precuneus did not reliably distinguish the distractor task from an independent vocabulary task, in a test with little power whose details the paper leaves open. The key sign of offline reactivation, encoding activity in left DLPFC classified as the distractor task more often than chance, did not reproduce (51.4%, p = 0.24), but this result is unstable and depends on processing choices the paper does not describe. Of four regions reported as active during encoding, only left DLPFC and precuneus were found.

## End of run

13 turns, 1 minutes, $0.85 at API prices, result: success.
