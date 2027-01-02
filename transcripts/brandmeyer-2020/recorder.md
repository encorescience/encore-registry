# brandmeyer-2020 · recorder · run 53163053388

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py brandmeyer-2020; ls -la transcripts/brandmeyer-2020 summaries | head -60; wc attempts/brandmeyer-2020-01.yaml claims/brandmeyer-2020.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/brandmeyer-2020-01.yaml"
}
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6017af9d-85c6-47ee-88dd-21c562b6c4e4/tool-results/bo4u3r052.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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
2	id: brandmeyer-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds004350
6	  version: 2.0.0
7	  doi: 10.18112/openneuro.ds004350.v2.0.0
8	  relation: primary
9	paper: doi:10.3389/fnhum.2020.00246
10	date: 2027-01-01
11	entry: brandmeyer-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 756 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brandmeyer-2020.yaml"
}
```

```
1	# Claims for Brandmeyer & Delorme (2020), Frontiers in Human Neuroscience 14:246, "Closed-Loop
2	# Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation",
3	# doi:10.3389/fnhum.2020.00246. Dataset OPENNEURO:ds004350.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC7344173, JATS flattened), in
8	# paper/10.3389-fnhum.2020.00246.txt: main text, Materials and Methods, Table 1 and the figure
9	# legends. The footnote of Table 1, lost in the flattening, was read in the JATS at Europe PMC. No PDF
10	# was supplied; Figures 5 to 8 were read as images at the publisher's site, because they print numbers
11	# and labels found nowhere in the text (p-values in Figure 7, the 30-45 Hz band in Figure 8). Values
12	# read off an image are marked so. The supplement is one video of a feedback block (Video_1.mov);
13	# no result rests on it and it was not viewed.
14	#
15	# Code read. https://github.com/arnodelorme/neurofeedbacklab, HEAD d15ae199 (2026-04-23), and the
16	# original experiment scripts at commit 92e9f350 (2017-03-25, src/neurofeedback_process.m and
17	# neurofeedback_setup.m). It holds the real-time acquisition and feedback program only. There is no
18	# code for the n-back, SART or local-global tasks, for the offline EEG processing or for any
19	# statistical test (the paper used Statistica, R and EEGLAB).
20	#
[... 516 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/brandmeyer-2020/*report.md; do echo "=== $f"; cat "$f"; done; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds004350' in json.dumps({k:v for k,v in x.items() if isinstance(v,str)}): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if 'ds004350' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for i in x: w(i)
w(d)
E
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6017af9d-85c6-47ee-88dd-21c562b6c4e4/tool-results/bg60mo1ko.txt

Preview (first 2KB):
=== transcripts/brandmeyer-2020/author-report.md
The attempt is complete: 13 of the 23 claims are tested and 10 are blocked. The entry passes its checks, runs clean, and the handover package is built. Nothing is committed.

## 1. Outcomes

NF is the neurofeedback group.

| Claim | Outcome | Main result |
|---|---|---|
| `fig7-nback-rt-group-session-interaction` | not reproduced (assumed) | p = 0.119; direction as in the paper |
| `fig7-nback-rt-means` | partially reproduced | 3 of 4 means within tolerance, all 4 signs match |
| `nback-2back-rt-group-difference` | not reproduced (assumed) | interaction p = 0.056; groups after training p = 0.37 |
| `table1-nback-correct-condition` | reproduced | F = 105.2 (paper 127.36) |
| `table1-nback-correct-session` | reproduced | p = 0.030 |
| `table1-nback-correct-response-type` | reproduced | both effects p < 0.0001 |
| `table1-nback-correct-no-group-effect` | reproduced | smallest p = 0.066 |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6017af9d-85c6-47ee-88dd-21c562b6c4e4/tool-results/bo4u3r052.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 552 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6017af9d-85c6-47ee-88dd-21c562b6c4e4/tool-results/bg60mo1ko.txt"
}
```

```
1	=== transcripts/brandmeyer-2020/author-report.md
2	The attempt is complete: 13 of the 23 claims are tested and 10 are blocked. The entry passes its checks, runs clean, and the handover package is built. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	NF is the neurofeedback group.
7	
8	| Claim | Outcome | Main result |
9	|---|---|---|
10	| `fig7-nback-rt-group-session-interaction` | not reproduced (assumed) | p = 0.119; direction as in the paper |
11	| `fig7-nback-rt-means` | partially reproduced | 3 of 4 means within tolerance, all 4 signs match |
12	| `nback-2back-rt-group-difference` | not reproduced (assumed) | interaction p = 0.056; groups after training p = 0.37 |
13	| `table1-nback-correct-condition` | reproduced | F = 105.2 (paper 127.36) |
14	| `table1-nback-correct-session` | reproduced | p = 0.030 |
15	| `table1-nback-correct-response-type` | reproduced | both effects p < 0.0001 |
16	| `table1-nback-correct-no-group-effect` | reproduced | smallest p = 0.066 |
17	| `sart-no-behavioural-change` | reproduced | smallest p = 0.090 |
18	| `localglobal-no-behavioural-change` | not reproduced | count interaction p = 0.0006, caused by missing trials; reaction time by session p = 0.0033 |
19	| `fig8-nf-gamma-increase-2back` | not reproduced | gamma falls, at 31 of 64 electrodes |
20	| `fig8-sham-gamma-no-change-2back` | reproduced | no electrode significant |
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
ls summaries | wc -l; for f in $(ls summaries/*.md | head -4); do echo "== $f"; cat $f; done; grep -n -B3 -A25 ds004350 targets/dandisets.json | head -80
```

```
860
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aerts-2018-01.md
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected fo
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rlE "ds004350|ds_?4350" targets | head; head -c 900 targets/dandisets.json; grep -c catalystneuro targets/dandisets.json; grep -n -i -m5 openneuro targets/dandisets.json; grep -n "dandisets.json" -r docs/agents/recorder.md; grep -L "converted by CatalystNeuro" $(grep -li openneuro docs/pilot-notes/*.md | head -8)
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
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Eight claims reproduced on the dataset, one partially and four not reproduced; ten are blocked, all for missing data. Five outcomes rest on an assumption: two on the unit of the reaction time model or the 1500 ms response window, two on leaving out two copied recordings, and `sart-localglobal-eeg-no-change` on taking the test of Figure 8 for tasks where the paper names none. Both verification rounds agreed with all 23 outcomes and nothing was proposed after the second, so there was no third round. It pins version 2.0.0. The paper, Brandmeyer and Delorme, "Closed-Loop Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation" (Frontiers in Human Neuroscience 14:246), trains 12 participants with neurofeedback and 12 with sham feedback over eight days, and reports that frontal midline theta rises with neurofeedback, that reaction times on correct n-back trials become faster than in the sham group, and that gamma power in the 2-back task increases. The claims were written from the version of record, with Figures 5 to 8 read as images; the linked code covers the real-time feedback only. The nine claims on training and the one on the participants' strategies could not be tested, as the dataset holds only the n-back, SART and local-global tasks done before and after training. In the n-back reaction times the group by session interaction has the paper's direction but p = 0.119 on participant means, where single trials, taken as independent, give p < 0.0001; the paper does not say which was used. Of the four group means of Figure 7 three are within tolerance and all four differences have the paper's sign, but no reading puts all four contrasts on the paper's side of 0.05. The 2-back alone is borderline (p = 0.056): with presses after 1500 ms counted it has p = 0.030, and with the surviving half of sub-012's own recording 0.038, either of which would reproduce the claim. Gamma power increases at no electrode under any reading and falls at 31 of 64 in the neurofeedback group (p < 0.05); power falls at all frequencies above about 15 Hz, so the record does not read it as a neural effect, and its cause is not established. The effects of memory load, session and response type on correct responses reproduce. The absence of a group effect on them would be partial with the copied recordings in (p = 0.037) or with rates in place of counts (p = 0.0027), and the absence of a group difference in the gamma change is weakly supported, as 10 or 11 electrodes are significant with the copies in. `localglobal-no-behavioural-change` is not reproduced (p = 0.0006 for the interaction in correct counts), but this largely measures missing trials and is not evidence of a training effect on accuracy; for correct rates the interaction has p = 0.67. Round 1 found that the exclusion of the copies decides two outcomes, that the local-global result should not be presented as a training effect, that two recordings the README calls excluded were used without comment and that the remains of sub-012's own 2-back were described incompletely; variants for each were added. Round 2 found that the gap-free p = 0.040 for the 2-back without the 1500 ms limit was left out, that one more outcome needed marking as assumed, that the plot of the gamma interaction misled and that a finding on sub-012's component maps was wrong, all of which were corrected. The author asked a reader no questions. The notebook takes about 2.6 minutes, and one full run failed on a typo in a plot title, which was fixed.

Two 2-back recordings before training are filed under two participants each (critical): the file of sub-007 is sub-006's recording and that of sub-012 is sub-009's, with the same signals and events, and all four participants are in the neurofeedback group. About half of sub-012's own recording remains in `sourcedata`, in two files of 184 s and 77 s. The authors' cleaning lists for the two files were made on the copies, so the paper very likely counts sub-006 and sub-009 twice in the 2-back. The recordings of the eight training days, the main experiment of the paper, and the daily answers about strategies are not in the dataset (major), and the paper's data statement names ds001787, which is another study. Ten recordings have missing or extra trials that the README does not mention, among them 318 to 320 of 800 local-global trials for sub-012 in both sessions (major). In the n-back events the label "miss" is also on the letter after a missed target, so 1909 of the 4674 letters labelled miss are not targets and were correctly left unanswered (major). The other findings on the data are minor. `events.json` gives response times in milliseconds for every task, but they are in seconds in the SART and local-global events, and it describes the response type "incorrect" as a correct response. The README says the signals were average referenced and high-pass filtered, but in the 144 recordings of the 2-back, SART and local-global tasks they were not, except for sub-011's 2-back before training, and the two recordings it calls excluded are there. The SART has 300 digits about 1.08 s apart in 43 recordings and 1.48 s in 5, where 250 digits and 2 s are stated, and the local-global task 800 trials where 200 are stated. The cleaning lists in `code` are not described, and for 20 of the 144 recordings the component maps are missing or do not fit the channels. Three source files named `.bdf` are MATLAB files, one of them with 184 s of sub-012's own 2-back. In the paper, Table 1 prints 2 degrees of freedom for response type, a factor with two levels, and its F of 900.74 was not obtained under any variant. The questions put to the paper's authors are whether the reaction time model was run on participant means or single trials, whether responses after 1500 ms were dropped and which test gives the p-values of Figure 7; which time range, spectral estimate, permutation statistic and direction of change Figure 8 uses; whether the two copied recordings were used; how the correct responses of Table 1 were scaled; and which EEG measure and contrast were tested in the SART and local-global tasks.

The author's points on the protocol: it says to count copied recordings once, but not what to do when the paper's own sample probably included them, and they were left out with both versions shown; the claims file expected an automatic stand-in for the manual cleaning, and the authors' lists in the dataset were used; it does not say whether a claim is not or partially reproduced when the direction matches but the test misses significance and the criterion defines only "reproduced", and not reproduced was chosen; for a claim of absence whose count effect comes from missing trials, the paper's test was judged as written and the cleaner tests shown as variants; 388 file ids are too many to list in the header, so the notebook prints one hash over all of them and the ids of four key files; the criterion asks for at least 2,000 permutations, but 10 participants allow only 1,024 sign flips, and all were run; and the clock check is clear for the local-global task and most SART recordings but not for each 2-back recording, which the whole-recording gamma measure does not depend on.
E
{ echo "# brandmeyer-2020, Brandmeyer et al. 2020"; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/brandmeyer-2020-01.md
cat > summaries/brandmeyer-2020-01.md <<'E'
The paper's central finding, that neurofeedback training raises frontal midline theta, could not be tested because the training recordings are not in the dataset. Its two reported gains in the n-back task did not hold up in this data. Reaction times sped up relative to sham, but not significantly on participant averages; the paper does not say whether it used averages or single trials, and single trials do give a significant effect. Gamma power in the 2-back task fell after neurofeedback at 31 of 64 electrodes where the paper reports an increase, and its spectral method and direction of change are not described. The effects of memory load and session on correct responses reproduced, as did most reported absences of change.
E
wc -w summaries/brandmeyer-2020-01.md; grep -nE "—|\brather\b|\*\*" docs/pilot-notes/brandmeyer-2020-01.md summaries/brandmeyer-2020-01.md; git status --short; cat docs/pilot-notes/brandmeyer-2020-01.md
```

```
121 summaries/brandmeyer-2020-01.md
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
?? docs/pilot-notes/brandmeyer-2020-01.md
?? scripts
?? summaries/brandmeyer-2020-01.md
# brandmeyer-2020, Brandmeyer et al. 2020

Eight claims reproduced on the dataset, one partially and four not reproduced;
ten are blocked, all for missing data. Five outcomes rest on an assumption:
two on the unit of the reaction time model or the 1500 ms response window, two
on leaving out two copied recordings, and `sart-localglobal-eeg-no-change` on
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/brandmeyer-2020-01.md <<'E'
The paper's central finding, that neurofeedback training raises frontal midline theta, could not be tested because the training recordings are not in the dataset. Its two reported gains in the n-back task did not hold up in this data. Reaction times sped up relative to sham, but not significantly on participant averages; the paper does not say whether it used averages or single trials, which do give a significant effect. Gamma power in the 2-back task fell after neurofeedback at 31 of 64 electrodes where the paper reports an increase, and its spectral method is not described. The effects of memory load and session on correct responses reproduced, as did most reported absences of change.
E
wc -w summaries/brandmeyer-2020-01.md
```

```
115 summaries/brandmeyer-2020-01.md
```

**Agent**

I wrote both files. ds004350 has no entry in `targets/dandisets.json` (it appears only in `targets/openneuro.json`), so the notes have no CatalystNeuro conversion sentence.

# brandmeyer-2020, Brandmeyer et al. 2020

Eight claims reproduced on the dataset, one partially and four not reproduced; ten are blocked, all for missing data. Five outcomes rest on an assumption: two on the unit of the reaction time model or the 1500 ms response window, two on leaving out two copied recordings, and `sart-localglobal-eeg-no-change` on taking the test of Figure 8 for tasks where the paper names none. Both verification rounds agreed with all 23 outcomes and nothing was proposed after the second, so there was no third round. It pins version 2.0.0. The paper, Brandmeyer and Delorme, "Closed-Loop Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation" (Frontiers in Human Neuroscience 14:246), trains 12 participants with neurofeedback and 12 with sham feedback over eight days, and reports that frontal midline theta rises with neurofeedback, that reaction times on correct n-back trials become faster than in the sham group, and that gamma power in the 2-back task increases. The claims were written from the version of record, with Figures 5 to 8 read as images; the linked code covers the real-time feedback only. The nine claims on training and the one on the participants' strategies could not be tested, as the dataset holds only the n-back, SART and local-global tasks done before and after training. In the n-back reaction times the group by session interaction has the paper's direction but p = 0.119 on participant means, where single trials, taken as independent, give p < 0.0001; the paper does not say which was used. Of the four group means of Figure 7 three are within tolerance and all four differences have the paper's sign, but no reading puts all four contrasts on the paper's side of 0.05. The 2-back alone is borderline (p = 0.056): with presses after 1500 ms counted it has p = 0.030, and with the surviving half of sub-012's own recording 0.038, either of which would reproduce the claim. Gamma power increases at no electrode under any reading and falls at 31 of 64 in the neurofeedback group (p < 0.05); power falls at all frequencies above about 15 Hz, so the record does not read it as a neural effect, and its cause is not established. The effects of memory load, session and response type on correct responses reproduce. The absence of a group effect on them would be partial with the copied recordings in (p = 0.037) or with rates in place of counts (p = 0.0027), and the absence of a group difference in the gamma change is weakly supported, as 10 or 11 electrodes are significant with the copies in. `localglobal-no-behavioural-change` is not reproduced (p = 0.0006 for the interaction in correct counts), but this largely measures missing trials and is not evidence of a training effect on accuracy; for correct rates the interaction has p = 0.67. Round 1 found that the exclusion of the copies decides two outcomes, that the local-global result should not be presented as a training effect, that two recordings the README calls excluded were used without comment and that the remains of sub-012's own 2-back were described incompletely; variants for each were added. Round 2 found that the gap-free p = 0.040 for the 2-back without the 1500 ms limit was left out, that one more outcome needed marking as assumed, that the plot of the gamma interaction misled and that a finding on sub-012's component maps was wrong, all of which were corrected. The author asked a reader no questions. The notebook takes about 2.6 minutes, and one full run failed on a typo in a plot title, which was fixed.

Two 2-back recordings before training are filed under two participants each (critical): the file of sub-007 is sub-006's recording and that of sub-012 is sub-009's, with the same signals and events, and all four participants are in the neurofeedback group. About half of sub-012's own recording remains in `sourcedata`, in two files of 184 s and 77 s. The authors' cleaning lists for the two files were made on the copies, so the paper very likely counts sub-006 and sub-009 twice in the 2-back. The recordings of the eight training days, the main experiment of the paper, and the daily answers about strategies are not in the dataset (major), and the paper's data statement names ds001787, which is another study. Ten recordings have missing or extra trials that the README does not mention, among them 318 to 320 of 800 local-global trials for sub-012 in both sessions (major). In the n-back events the label "miss" is also on the letter after a missed target, so 1909 of the 4674 letters labelled miss are not targets and were correctly left unanswered (major). The other findings on the data are minor. `events.json` gives response times in milliseconds for every task, but they are in seconds in the SART and local-global events, and it describes the response type "incorrect" as a correct response. The README says the signals were average referenced and high-pass filtered, but in the 144 recordings of the 2-back, SART and local-global tasks they were not, except for sub-011's 2-back before training, and the two recordings it calls excluded are there. The SART has 300 digits about 1.08 s apart in 43 recordings and 1.48 s in 5, where 250 digits and 2 s are stated, and the local-global task 800 trials where 200 are stated. The cleaning lists in `code` are not described, and for 20 of the 144 recordings the component maps are missing or do not fit the channels. Three source files named `.bdf` are MATLAB files, one of them with 184 s of sub-012's own 2-back. In the paper, Table 1 prints 2 degrees of freedom for response type, a factor with two levels, and its F of 900.74 was not obtained under any variant. The questions put to the paper's authors are whether the reaction time model was run on participant means or single trials, whether responses after 1500 ms were dropped and which test gives the p-values of Figure 7; which time range, spectral estimate, permutation statistic and direction of change Figure 8 uses; whether the two copied recordings were used; how the correct responses of Table 1 were scaled; and which EEG measure and contrast were tested in the SART and local-global tasks.

The author's points on the protocol: it says to count copied recordings once, but not what to do when the paper's own sample probably included them, and they were left out with both versions shown; the claims file expected an automatic stand-in for the manual cleaning, and the authors' lists in the dataset were used; it does not say whether a claim is not or partially reproduced when the direction matches but the test misses significance and the criterion defines only "reproduced", and not reproduced was chosen; for a claim of absence whose count effect comes from missing trials, the paper's test was judged as written and the cleaner tests shown as variants; 388 file ids are too many to list in the header, so the notebook prints one hash over all of them and the ids of four key files; the criterion asks for at least 2,000 permutations, but 10 participants allow only 1,024 sign flips, and all were run; and the clock check is clear for the local-global task and most SART recordings but not for each 2-back recording, which the whole-recording gamma measure does not depend on.

**Summary** (`summaries/brandmeyer-2020-01.md`)

The paper's central finding, that neurofeedback training raises frontal midline theta, could not be tested because the training recordings are not in the dataset. Its two reported gains in the n-back task did not hold up in this data. Reaction times sped up relative to sham, but not significantly on participant averages; the paper does not say whether it used averages or single trials, which do give a significant effect. Gamma power in the 2-back task fell after neurofeedback at 31 of 64 electrodes where the paper reports an increase, and its spectral method is not described. The effects of memory load and session on correct responses reproduced, as did most reported absences of change.

## End of run

11 turns, 1 minutes, $0.95 at API prices, result: success.
