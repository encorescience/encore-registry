# taswell-2018 · claims · run 51692370004

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims tools; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#",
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
ls -la . paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*; ls claims | grep -i -E "tasw|averb|2098"; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; grep -rl taswell -i --include=*.yaml . | head; cat papers/datasets/taswell-2018.yaml
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 102 more lines not kept]
```

**Agent**

The text includes the Methods and supplement. Next I'll check the schema, the figures and the archive's title and description.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; curl -s https://api.dandiarchive.org/api/dandisets/002098/versions/draft/ | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description')); print(d.get('relatedResource'))"; ls -t claims | head -5
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf",
 "pages": "2-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -40 claims/zhuang-2025.yaml; python3 -c "import fitz" ; grep -L "^dataset:" claims/*.yaml | head -3
```

```
# Claims for Zhuang, Lemak, Sridhar & Nelson (2025), Brain 149:238-251, on dandiset 001177.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-28,
# protocol pilot-12 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive were read. Claim fig1fg-delay-discounting
# was added by the check of 2026-10-28.
#
# Text read: the version of record (open access, CC BY), full text as served by Europe PMC
# (PMC12597312), with its one supplement, awaf312_supplementary_data.pdf (Figures S1 to S8 and
# legends, Supplementary Materials and methods, and Table 1, "Experimental analysis and
# statistics"). Figure panels of the main paper were not available as images; values in the main
# figure legends were read from the text. The pie-chart percentages of Figures S5D and S8A-B were
# read from the supplement PDF (pages 7 and 10), as the text holds only the legends.
#
# Code read. The paper links (1) UCSF-Nelson-Lab/ICD-Cognitive-Analysis, tag ICD, commit 5528e22
# (Zenodo doi:10.5281/zenodo.10703139, record 10703140): Python scripts that count task events per
# block of the delay discounting task (delay_discounting_task.py, phase2.py, phase3.py) and
# Summary_Cognitive.m, which averages each mouse's sessions within a condition, fits
# V = A/(1 + K*D) to the four delays with lsqcurvefit (start A = 1, K = 0.5, no bounds) and takes
# the AUC as the trapezoidal integral of the fitted values at D = 0, 3, 6, 9 s; (2)
# UCSF-Nelson-Lab/ICD-Cognitive-Arduino, tag ICD, commit f7cff8b (Zenodo doi:10.5281/zenodo.10703131),
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen && cat > $TMPDIR/gen/gen.py <<'EOF'
import yaml, sys
HEAD = '''# Claims for Taswell, Costa, Murray & Averbeck (2018), PNAS 115(52):E12398-E12406, on DANDI:002098.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). The writer did not look at the dandiset's data
# or files; only its title and description on the archive were read.
#
# Text read: the version of record, full text with Methods, and its one supplement (SI Appendix,
# Figures S1 to S6; the results for the familiar blocks are printed under Figures S1 to S4). The
# figures were seen in the PDFs. The paper links no code and names no data deposit, so every method
# below comes from the Methods, Results, legends or supplement.
#
# Data the paper used. Seven rhesus macaques (six male, one female): three males with bilateral
# excitotoxic (quinolinic acid) lesions of the ventral striatum (VS group), four unoperated
# controls (three male, one female). One male control did not complete task 4, which has three
# controls. Two-armed bandit with tokens: fixation 500 ms, two images left and right, choice by
# saccade and 500 ms hold, tokens added or removed (never below zero), cash-out for juice every
# four to seven trials. Four tasks in a fixed order:
#   Task 1 (TkD) cues +2, +1, -1, -2, deterministic; 6 conditions (cue pairs); novel blocks of 108
#     trials (18 per condition), familiar blocks of 36 (6 per condition).
#   Task 2 (TkN in Methods, NtK in Fig. 1) cues +2, +1, 0, -1, -2, deterministic; 10 conditions;
#     novel and familiar blocks of 120 trials (12 per condition).
#   Task 3 (TkS) cues as task 1; the outcome is given on 75% of trials, no change on 25%; 108 trials.
#   Task 4 (TkL) cues +2, +1, -1, -4, deterministic, with four tokens given after each cash-out;
#     108 trials (18 per condition).
# A session had nine novel and three familiar blocks, interleaved. Novel blocks use new images,
# familiar blocks the same images for the whole task. Measured: choice, tokens, aborted trials
# (fixation held, no image selected; the condition was then repeated) and reaction time. The
# number of sessions per animal and task is not reported.
# The archive's description says the dandiset also holds the data of Taswell et al. (2023) and some
# unpublished data; these claims rest only on the seven animals and four tasks above.
#
# Details the paper leaves open that recur below, with the readings named in the criteria:
# - ANOVA terms. The Methods name the random effects (monkey; session nested under monkey) but not
#   the interactions. Every reading is (a) or (b) of the criteria. The printed denominator degrees
#   of freedom are small and vary from test to test, which fits (a).
# - The arcsine transformation is taken as arcsin(sqrt(p)), the usual form for proportions, and
#   type III sums of squares, the default of anovan. Both are standard choices, not stated.
# - The learning t tests. The paper gives a correlation of accuracy with trial and a t value with
#   (animals - 1) degrees of freedom, but not the level at which the correlation was computed.
# - The model fits. Optimizer, bounds and starting values are not given. Fig. 6D shows negative
#   mean learning rates for loss cues, so learning rates were not bounded at zero.
# - Reaction time is not defined, nor any exclusion of outliers.
#
# Not made into claims: the lesion map (Fig. 1B), which describes the group and states no result.
# Inconsistencies in the paper: the Discussion says group differences were found in the familiar
# blocks of all tasks, while the supplement prints a group by condition effect only for task 1 and
# a group main effect only for tasks 2 to 4; the text under Fig. S4 cites a "Fig. 8B" that does not
# exist; the Discussion says the CUE model best fit all tasks, while the Results give 57% of
# sessions.
'''
def st(about,stat,p,rel=None,test=None,n=None,corr=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
AN='mixed-effects N-way ANOVA'
TT='one-sample t test across animals'
N7='4 control and 3 VS monkeys'; N6='3 control and 3 VS monkeys'
def acc(kind,ntr):
    return (f"{kind} blocks. The measure is the fraction of completed trials on which the higher value cue was chosen, "
     f"per session, condition and trial position within the condition (1 to {ntr}), averaged over the session's blocks "
     "(Fig. 2 legend; Methods, Statistics). It is arcsine transformed and entered in an N-way ANOVA with "
     "Group, Condition and Trial and their interactions fixed, and Monkey and Session (nested under Monkey) random "
     "(Methods, Statistics). The interaction terms are open. The readings are (a) random interactions of Monkey with "
     "Condition and with Trial are included, with the synthesized denominators of MATLAB's anovan, which the printed "
     "degrees of freedom support, and (b) Monkey and Session enter as main effects only. ")
def one(kind,ntr):
    return (f"{kind} blocks, one condition at a time. The arcsine-transformed fraction correct per session and trial position "
     f"(1 to {ntr}) in the ANOVA of the Methods (Statistics) without Condition, with Group and Trial fixed, Monkey and "
     "Session (nested under Monkey) random, so that Group is tested against Monkey, as the printed F(1,5) shows. ")
def learn(ntr,cond,kind='Novel'):
    return (f"{kind} blocks, {cond} condition. Learning is a positive correlation between choice accuracy and trial (Results, "
     "Deterministic RL of Stimulus-Outcome Associations, paragraph 4), taken here as one coefficient per animal over "
     f"trial positions 1 to {ntr}, tested against zero with a t test over animals, as the degrees of freedom (animals "
     "minus 1) imply. The level of the correlation is open. The readings are (a) the correlation of each animal's accuracy "
     "averaged over sessions with trial, and (b) the correlation per session, averaged within animal. The paper does not name the "
     "coefficient; Pearson is used as the standard choice. ")
CH=("A further reading, (c), is each animal's mean fraction correct tested against 0.5, because the paper here does not repeat "
    "that the test is on the correlation and elsewhere (Fig. S1 text) tests accuracy against chance. Reading (a) or (b) "
    "is best supported, by the parallel with task 1. ")
def chance(cond):
    return (f"Familiar blocks, {cond}. Each animal's average fraction correct in the condition, over trials, blocks and sessions, tested "
     "against 0.5 with a t test over animals (text under Fig. S1; degrees of freedom are animals minus 1). Whether the "
     "fractions were arcsine transformed first is open; the readings are (a) untransformed and (b) transformed, with "
     "chance transformed alike. ")
FIT=("Models fit to novel blocks (Results, RL Models) for each session of each animal, as the BIC comparison is per session. "
     "Values start at 0 for each block's new images and follow Eq. 1 for the chosen cue, with R the change in the number of tokens after the choice "
     "(0 when a loss cue is chosen with no tokens); choice probabilities follow Eq. 2, with the choice autocorrelation "
     "of Eq. 3 (free kappa and lambda, tracked per cue and location), by maximum likelihood (Eq. 4). VALENCE has one "
     "inverse temperature and learning rates for positive and negative cues; CUE has one inverse temperature and a learning "
     "rate per cue, with none for the null cue (Methods, Reinforcement Learning Models). The optimizer, bounds and starts are not "
     "given; several random starts are used as a standard choice, and learning rates may be negative, as Fig. 6D shows. ")
PRED=("Each animal's fraction correct in the 2 vs. 1 condition, by trial position and averaged over tasks (Fig. 6 legend), for behavior and "
     "for the model, in an ANOVA with Model vs. Behavior and Group fixed and Monkey random, which gives the "
     "printed F(1,5). How the model's performance was computed is open. The readings are (a) the fitted probability of the "
     "better cue on each trial given the animal's own past choices and outcomes, and (b) choices simulated from the fitted "
     "parameters. The arcsine transformation is applied as for choice accuracy (Methods, Statistics), and the "
     "untransformed values are shown as a variant. ")
LR=("CUE model learning rates per session and cue, in a mixed-effects ANOVA with Session and Monkey random and experiment "
    "and cue fixed (Methods, Statistics), with Group and its interactions as in the Results. The -2 cue and the -4 cue of "
    "task 4 are one level (Fig. 6C axis). The random interactions are open. The readings are (a) Monkey by cue and Monkey by "
    "task are included, which the printed denominators (15 and 14) support, and (b) they are not. ")
AB=("The measure, per session, block type and condition, is the fraction of trials with initial fixation held on which neither "
    "image was selected (Fig. 7 legend). ANOVA with Group, Task and Condition nested under Task (all conditions of "
    "task 2 included, Fig. 7 legend), Monkey and Session (nested under Monkey) random (Methods, Statistics), novel and familiar blocks "
    "separately. The paper states the arcsine transformation only for choice accuracy, so the fractions are used "
    "as they are, and transformed as a variant. The random interactions are open. The readings are (a) Monkey by Task and "
    "Monkey by Condition are included, which the printed denominators support, and (b) they are not. ")
RT=("The measure is the mean reaction time on completed trials per session, block type and condition. The paper does not define reaction "
    "time. The readings are (i) from image onset to the saccade leaving fixation, and (ii) from image onset to "
    "acquisition of the chosen image; no trials are excluded, as no exclusion is stated. ANOVA with Group, Task and Condition nested under "
    "Task (Fig. 7 legend), Monkey and Session (nested under Monkey) random (Methods, Statistics), novel and familiar blocks separately. The "
    "random interactions are open. The readings are (a) Monkey by Task and Monkey by Condition are included, which the "
    "printed denominators support, and (b) they are not. ")
POST=("Within each group, pairwise comparisons of conditions with MATLAB's multcompare, Bonferroni method (Methods, Statistics), after "
    "an ANOVA of that group's session values with Monkey and Session random. The set of conditions is open. The readings are (a) the six "
    "conditions of Fig. 7, averaged over tasks with task 4's -1 vs. -4 counted as the loss-loss condition and the null-cue "
    "conditions of task 2 left out, and (b) within each task, its loss-loss condition against each of its other conditions. ")
AN05="Reproduced when both effects have p < 0.05; partially reproduced when one does. "
C=[]
def c(id,statement,source,quote,stats=None,crit=None,expected=None,dep=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if stats: d['statistics']=stats
    if expected: d['expected']=expected
    if dep: d['depends_on']=dep
    if crit: d['criterion']=crit.strip()
    C.append(d)
D1='Results, Deterministic RL of Stimulus-Outcome Associations, paragraph '
D2='Results, Deterministic RL Augmented by a Null Cue, paragraph '
D3='Results, Stochastic RL, paragraph 2'
D4='Results, Deterministic RL with a Large Loss, paragraph 2'
RL='Results, RL Models, paragraph '
AR='Results, Aborted Trials and Reaction Times, paragraph '
def cond(id,t,ntr,src,q,f1,f2,n,kind='Novel'):
    c(id,f"In the novel blocks of task {t}, choice accuracy differs across conditions (cue pairs), and its course over trials differs across conditions.",
      src,q,[st('Condition',f1,.001,'<',AN,n),st('Condition by Trial',f2,.001,'<',AN,n)],acc(kind,ntr)+AN05)
def learnall(p,q_only):
    return
cond('fig2-condition-effect','1 (deterministic)',18,D1+'2; Figure 2',"There were differences in performance across conditions [Condition; F(5,20) = 140, P < 0.001] and differences in performance across trials in the different conditions [Condition × Trial; F(85,38) = 5.7, P < 0.001]",'F(5,20) = 140','F(85,38) = 5.7',N7)
c('fig2-best-conditions',"In task 1 the monkeys perform best when a loss cue is paired with the largest reward, the +2 vs. -1 and +2 vs. -2 conditions.",D1+'2; Figure 2',
 "The monkeys performed best in the conditions in which there was a loss paired with the largest reward. For example, they most often picked the best cue when choosing between the +2 and −1 and +2 and −2 conditions",None,
 "Novel blocks of task 1. Fraction of completed trials with the higher value cue chosen, per condition, averaged over trials, blocks and sessions for each animal and then over the seven animals (Fig. 2 legend). The paper gives no test for this ranking. Reproduced when the two conditions with the highest mean are 2 vs. -1 and 2 vs. -2; partially reproduced when only one of them is among the top two. The ranking within each group is reported.")
c('fig2-no-group-difference',"In the novel blocks of task 1, monkeys with VS lesions and controls do not differ in choice accuracy, overall or across conditions.",D1+'3; Figure 2',
 "In task 1, there were no differences between groups [Group; F(1,9) = 0.1, P = 0.7611] and no differences between the groups across conditions [Group × Condition; F(5,22) = 0.5, P = 0.7801]",
 [st('Group','F(1,9) = 0.1',.7611,None,AN,N7),st('Group by Condition','F(5,22) = 0.5',.7801,None,AN,N7)],
 acc('Novel',18)+"A claim of absence. Reproduced when neither Group nor Group by Condition has p < 0.05; partially reproduced when one does; not reproduced when both do. The group means are given either way.")
c('fig2-loss-loss-learning',"In task 1 the monkeys learn to choose the smaller of two losses (-1 vs. -2), across all animals and in each group.",D1+'4; Figure 2',
 "The monkeys did not perform well in the −1 vs. −2 condition, although across the groups there was a significant positive correlation between choice accuracy and trial, which indicates learning ... both groups learned to choose the smaller loss more often with experience",
 [st('all animals','t(6) = 9.1',.001,'<',TT,'7 monkeys'),st('controls','t(3) = 6.9',.006,None,TT,'4 monkeys'),st('VS','t(2) = 13.4',.005,None,TT,'3 monkeys')],
 learn(18,'-1 vs. -2')+"Reproduced when the mean correlation is positive with p < 0.05 for all animals and in each group; partially reproduced when it holds for all animals but not in both groups.")
cond('fig3-condition-effect','2 (null cue)',12,D2+'2; Figure 3',"there was again a difference in performance across conditions [Condition; F(9,19) = 54.7, P < 0.001] and also a difference in performance across trials in the different conditions [Condition × Trial; F(99,398) = 8.2, P < 0.001]",'F(9,19) = 54.7','F(99,398) = 8.2',N7)
c('fig3-no-group-difference',"In the novel blocks of task 2, the groups do not differ in choice accuracy, overall or by condition.",D2+'2; Figure 3',
 "There were no differences between groups [Group; F(1,9) = 0.1, P = 0.778] and no differences by condition [Group × Condition; F(9,14) = 0.6, P = 0.793]",
 [st('Group','F(1,9) = 0.1',.778,None,AN,N7),st('Group by Condition','F(9,14) = 0.6',.793,None,AN,N7)],
 acc('Novel',12)+"A claim of absence. Reproduced when neither Group nor Group by Condition has p < 0.05; partially reproduced when one does; not reproduced when both do. The group means are given either way.")
c('fig3-2v1-no-group-difference',"In task 2 the groups do not differ in the 2 vs. 1 condition examined alone.",D2+'2; Figure 3',
 "There was also no difference between groups when we examined only the 2 vs. 1 condition [Group; F(1,5) = 3.6, P = 0.117]",
 [st(None,'F(1,5) = 3.6',.117,None,AN+', Group effect',N7)],
 one('Novel',12)+"A claim of absence. Reproduced when Group has p >= 0.05 in the 2 vs. 1 condition, and not reproduced otherwise. The group means are given either way.")
c('fig3-loss-loss-learning',"In task 2 the monkeys learn to choose the smaller of two losses across all animals, but neither group reaches significance alone.",D2+'3; Figure 3',
 "when we grouped all of the animals together, there was a significant correlation between trial and performance when the animals had to choose between the two loss cues ... However, when we separated the groups, neither group reached significance alone",
 [st('all animals','t(6) = 3.3',.016,None,TT,'7 monkeys'),st('controls','t(3) = 2.3',.103,None,TT,'4 monkeys'),st('VS','t(2) = 3.1',.092,None,TT,'3 monkeys')],
 learn(12,'-1 vs. -2')+"Reproduced when the mean correlation is positive with p < 0.05 for all animals and p >= 0.05 in each group; partially reproduced when it holds for all animals but a group is also significant.")
c('fig3-null-vs-minus1-learning',"In task 2 the monkeys learn to choose the null cue over the -1 cue across all animals, but not in either group alone.",D2+'3; Figure 3',
 "There was also significant learning when the animals had to choose between the 0 and −1 cue across groups, but not in either group individually",
 [st('all animals','t(6) = 3.9',.007,None,TT,'7 monkeys'),st('controls','t(3) = 2.9',.062,None,TT,'4 monkeys'),st('VS','t(2) = 2.1',.164,None,TT,'3 monkeys')],
 learn(12,'0 vs. -1')+"Reproduced when the mean correlation is positive with p < 0.05 for all animals and p >= 0.05 in each group; partially reproduced when it holds for all animals but a group is also significant.")
c('fig3-null-vs-minus2-learning',"In task 2 the monkeys learn to choose the null cue over the -2 cue across all animals; examined separately, only the controls are significant.",D2+'3; Figure 3',
 "When the animals had to choose between the 0 and −2 cues there was learning across groups ... However, when we examined the groups separately, we found that only the controls performed significantly better than chance",
 [st('all animals','t(6) = 5.7',.001,None,TT,'7 monkeys'),st('controls','t(3) = 3.5',.037,None,TT,'4 monkeys'),st('VS','t(2) = 4.1',.053,None,TT,'3 monkeys')],
 learn(12,'0 vs. -2')+"A further reading, (c), is each animal's mean fraction correct tested against 0.5, because the paper describes the separate groups as performing better than chance. Reproduced when the effect is positive with p < 0.05 for all animals and for controls and p >= 0.05 for VS; partially reproduced when it holds for all animals but the groups do not divide this way.")
cond('fig4-condition-effect','3 (stochastic)',18,D3+'; Figure 4',"there was a difference in performance across conditions [Condition; F(5,38) = 315.0, P < 0.001] and learning also differed across trials in the different conditions [Condition × Trial; F(85,135) = 7.4, P < 0.001]",'F(5,38) = 315.0','F(85,135) = 7.4',N7)
c('fig4-group-effect',"In the novel blocks of task 3, with stochastic outcomes, there is an overall group effect on choice accuracy, the VS group being impaired.",D3+'; Figure 4; direction from Discussion, paragraph 1',
 "unlike the case for the tasks with deterministic outcomes, there was an overall effect of group [Group; F(1,70) = 15.2, P < 0.001] ... monkeys with VS lesions were impaired when the feedback was stochastic",
 [st('Group','F(1,70) = 15.2',.001,'<',AN,N7)],
 acc('Novel',18)+"Reproduced when Group has p < 0.05 and the VS group's mean accuracy is lower than the controls'; not reproduced otherwise.")
c('fig4-2v1-group-uncorrected',"In task 3 the group difference in the 2 vs. 1 condition approaches significance but does not survive correction for six comparisons.",D3+'; Figure 4',
 "we found that the 2 vs. 1 condition approached significance, but this did not survive correction for six comparisons [Group; F(1,5) = 6.73, P = 0.049]",
 [st('Group, 2 vs. 1 condition, uncorrected','F(1,5) = 6.73',.049,None,AN,N7)],
 one('Novel',18)+"The correction is for six comparisons, a threshold of 0.05/6 (Bonferroni, named in the text under Fig. S1). Reproduced when 2 vs. 1 has the smallest Group p of the six conditions, with VS below controls, and that p is above 0.05/6 and below 0.1. The paper gives no bound for approaching significance; 0.1 is the usual one. Partially reproduced when the p is above 0.05/6 but one of the other parts fails.")
c('fig4-loss-loss-learning',"In task 3 the monkeys learn to choose the smaller of two losses across all animals; examined separately, only the controls do.",D3+'; Figure 4',
 "In this task, monkeys showed learning when choosing between the −1 and −2 cues ... When we looked at the groups separately we found that only controls learned to choose the smaller loss",
 [st('all animals','t(6) = 2.7',.037,None,TT,'7 monkeys'),st('controls','t(3) = 3.3',.045,None,TT,'4 monkeys'),st('VS','t(2) = 0.7',.523,None,TT,'3 monkeys')],
 learn(18,'-1 vs. -2')+CH+"Reproduced when the effect is positive with p < 0.05 for all animals and for controls and p >= 0.05 for VS; partially reproduced when it holds for all animals but the groups do not divide this way.")
cond('fig5-condition-effect','4 (large loss)',18,D4+'; Figure 5',"Performance in novel blocks again showed a difference in performance across conditions [Fig. 5; Condition; F(5,43) = 231.0, P < 0.001] and a difference in performance across trials in different conditions [Condition × Trial; F(85,313) = 4.6, P < 0.001]",'F(5,43) = 231.0','F(85,313) = 4.6',N6)
c('fig5-group-effect',"In the novel blocks of task 4, with a large loss, there is a main effect of group on choice accuracy, the VS group being impaired.",D4+'; Figure 5; direction from Discussion, Learning Deficits in VS-Lesioned Animals, paragraph 1, and Discussion, paragraph 1',
 "There was also a main effect of group [Group; F(1,31) = 30.7, P < 0.001] ... monkeys with VS lesions were impaired when the feedback was stochastic, and when the large loss choice had a value of −4",
 [st('Group','F(1,31) = 30.7',.001,'<',AN,N6)],
 acc('Novel',18)+"Reproduced when Group has p < 0.05 and the VS group's mean accuracy is lower than the controls'; not reproduced otherwise.")
c('fig5-no-single-condition-group-effect',"In task 4 no group effect in an individual condition survives correction for multiple comparisons.",D4+'; Figure 5',
 "None of the group effects in individual conditions survived multiple-comparisons corrections",None,
 one('Novel',18)+"A claim of absence. The paper prints no values here; the threshold is Bonferroni for the six conditions, 0.05/6, as for task 3 and in the text under Fig. S1. Reproduced when no condition has a Group p below 0.05/6, and not reproduced otherwise. All six p values and group means are given.")
c('fig5-loss-loss-learning',"In task 4 the monkeys learn to choose the smaller of two losses (-1 vs. -4), across all animals and in each group.",D4+'; Figure 5',
 "The monkeys were able to learn to choose the smaller of the two losses ... In addition, when we examined each group separately, we found that both groups were able to learn to choose the smaller of the two losses",
 [st('all animals','t(5) = 10.8',.001,'<',TT,'6 monkeys'),st('controls','t(2) = 5.2',.035,None,TT,'3 monkeys'),st('VS','t(2) = 14.6',.004,None,TT,'3 monkeys')],
 learn(18,'-1 vs. -4')+CH+"Reproduced when the effect is positive with p < 0.05 for all animals and in each group; partially reproduced when it holds for all animals but not in both groups.")
c('deficit-specific-to-gain-pairs',"The accuracy deficits of the VS group in tasks 3 and 4 are driven by choices between two gains (2 vs. 1), with no deficit when an option is associated with a loss.",'Discussion, Conclusion; Figures 4 and 5',
 "These deficits were consistently driven by trials in which animals had to choose between two cues that differed in positive reward magnitude. There were no deficits when animals had to choose between options, one of which was associated with a loss",None,
 one('Novel',18)+"Tasks 3 and 4, the two with a group effect. The paper gives no separate test for this summary, so it is judged on its per-condition tests. Reproduced when, in both tasks, the deficit (control minus VS mean fraction correct) is largest in 2 vs. 1 and no condition with a loss cue has a significantly lower VS accuracy at 0.05/6, the six-comparison threshold of the Results. Partially reproduced when that holds in one task. Conditions with an uncorrected p < 0.05 are listed.",dep=['fig4-group-effect','fig5-group-effect'])
c('zero-token-loss-choices',"The monkeys choose a loss cue while holding no tokens, and so see no change in tokens, 12.5% of the time in task 1, 17.5% in task 2, 13.2% in task 3 and 2.6% in task 4.",'Methods, TkL: Token Task 4 (Deterministic Learning), paragraph 2'.replace(': ',', '),
 "In some trials, the animals had zero tokens and chose a loss cue. In this case, they had no change in tokens ... In task 1, this happened 12.5% of the time; in task 2, 17.5% of the time; in task 3, 13.2% of the time; and in task 4, 2.6% of the time",None,
 "What the percentage is of is open. The readings are (a) of all completed trials, (b) of completed trials on which a loss cue was chosen, and (c) of completed trials begun with zero tokens. Each is taken over novel blocks and over novel and familiar blocks together, pooled over all trials and as a mean over animals, as the paper states none of these. Reproduced when all four values are within tolerance under one reading; partially reproduced when two or three are.",
 [dict(quantity=f'zero-token loss choices, task {i+1}',value=v,tolerance=round(v/10,3),unit='%') for i,v in enumerate([12.5,17.5,13.2,2.6])])
c('figs5-valence-overpredicts-task3',"In task 3 the VALENCE model overpredicts performance in the 2 vs. 1 condition in both groups, most strongly in the VS group.",RL+'1; Figure S5B and S5D',
 "This could be seen, for example, in task 3 which had stochastic outcomes, and in which there was a large discrepancy between behavior and model predictions in the 2 vs. 1 condition ... This effect was strongest for the VS animals ... but could also be seen for the control animals",None,
 FIT+"The paper shows this in Fig. S5 without a test. Model minus observed fraction correct in the 2 vs. 1 condition of task 3, averaged over trials for each animal and over animals. The model's performance has the two readings of fig6ab-valence-overpredicts, (a) fitted probabilities and (b) simulated choices. Reproduced when the difference is positive in both groups and larger in VS; partially reproduced when it is positive in VS only, or positive in both but not larger in VS.")
c('figs5-other-fits-unbiased',"In task 3 the VALENCE model fits well in the conditions other than 2 vs. 1, and the CUE model shows no bias in any condition in either group.",RL+'1; Figure S5',
 "In the other conditions, however, the VALENCE model fit well. The CUE model did not show biases in any condition in either group",None,
 FIT+"A claim of absence that the paper reads from Fig. S5 without a test. The test taken is the paper's own for 2 vs. 1, an ANOVA of Model vs. Behavior with Group fixed and Monkey random (Results, RL Models, paragraph 2), applied to each condition of task 3, with model performance as fitted probabilities (a) or simulated choices (b). Reproduced when no Model vs. Behavior effect has p < 0.05 for VALENCE in the five other conditions and for CUE in all six; partially reproduced when that holds for one of the two models. The curves with mean and SEM over animals, as in Fig. S5, are shown.")
c('fig6ab-valence-overpredicts',"Averaged across tasks, the VALENCE model overpredicts performance in the 2 vs. 1 condition in both groups.",RL+'2; Figure 6A and 6B',
 "Averaged across tasks, the VALENCE model overpredicted performance in the 2 vs. 1 condition in both groups [Fig. 6 A and B; VALENCE model vs. Behavior, F(1,5) = 167.9, P < 0.001]",
 [st('VALENCE model vs. Behavior','F(1,5) = 167.9',.001,'<','ANOVA',N7)],
 FIT+PRED+"Reproduced when Model vs. Behavior has p < 0.05 and the model's mean is above behavior in both groups; partially reproduced when the effect holds but the model is above behavior in one group only.")
c('fig6ab-valence-overpredicts-vs-more',"The VALENCE model overpredicts performance in the 2 vs. 1 condition more for the VS group than for the controls.",RL+'2; Figure 6A and 6B',
 "The VALENCE model overpredicted behavior more for the VS group than the controls [Group × VALENCE model vs. Behavior, F(1,5) = 19.4, P = 0.007]",
 [st('Group by VALENCE model vs. Behavior','F(1,5) = 19.4',.007,None,'ANOVA',N7)],
 FIT+PRED+"Reproduced when the Group by Model vs. Behavior interaction has p < 0.05 and the mean overprediction is larger in VS; not reproduced otherwise.")
c('fig6ab-cue-matches-behavior',"The CUE model does not differ from behavior in the 2 vs. 1 condition across tasks.",RL+'2; Figure 6A and 6B',
 "The CUE model, on the other hand, did not differ from behavior in the 2 vs. 1 condition, across tasks [CUE model vs. behavior, F(1,5) = 0.2, P = 0.582]",
 [st('CUE model vs. Behavior','F(1,5) = 0.2',.582,None,'ANOVA',N7)],
 FIT+PRED+"A claim of absence. Reproduced when Model vs. Behavior has p >= 0.05 for the CUE model, and not reproduced otherwise. The mean difference is given either way.")
c('fig6ab-cue-fit-by-group',"The fit of the CUE model in the 2 vs. 1 condition differs by group, being closer in the VS group.",RL+'2; Figure 6A and 6B',
 "although the fit did differ by group [CUE model vs. Behavior × Group, F(1,5) = 14.2, P = 0.016], with a closer fit between behavior and model in the VS group",
 [st('CUE model vs. Behavior by Group','F(1,5) = 14.2',.016,None,'ANOVA',N7)],
 FIT+PRED+"Reproduced when the interaction has p < 0.05 and the absolute mean difference between CUE model and behavior is smaller in VS; partially reproduced when only the interaction holds.")
c('bic-prefers-cue-model',"By the Bayesian information criterion the CUE model is the best model more often than the VALENCE model (57% of sessions) across groups, a preference not significant in either group alone.",RL+'2',
 "Across groups, there was a preference for the CUE model over the VALENCE model [t(6) = 2.84, P < 0.030; 57% of sessions best fit by CUE model]. This preference was not significant individually in the control ... or VS animals",
 [st('all animals','t(6) = 2.84',.03,'<',TT,'7 monkeys'),st('controls','t(3) = 1.6',.21,None,TT,'4 monkeys'),st('VS','t(2) = 3.03',.094,None,TT,'3 monkeys')],
 FIT+"BIC per session, animal and task (Results), in its standard form k ln(n) - 2 ln(L), n being the choices fitted. For each animal the fraction of sessions with the lower BIC for CUE, averaged across tasks, tested against 0.5 over animals; the null value is not printed and follows from the comparison of two models. The 57% can be read as (a) the mean of the animals' task-averaged fractions or (b) the fraction of all sessions pooled. Reproduced when the all-animal preference for CUE has p < 0.05, neither group has p < 0.05 alone, and the percentage is within tolerance under one reading; partially reproduced when the all-animal preference holds but another part fails.",
 [dict(quantity='sessions best fit by the CUE model, all animals',value=57,tolerance=5.7,unit='%')])
c('other-models-no-better',"Giving loss choices their own inverse temperature does not improve the fit of the RL model.",'Discussion, RL Model, paragraph 2; Methods, Reinforcement Learning Models, last paragraph',
 "We did not find, however, that allowing for a different choice consistency parameter (i.e., inverse temperature) for loss choices improved the fit of the RL model",None,
 FIT+"The model is number ii of the Methods, with one inverse temperature for the loss-loss condition and one for the rest, and two learning rates (positive and negative outcomes), against VALENCE, the same model with one inverse temperature. The paper shows no results and does not name the measure; BIC is used, its only model comparison (Results, RL Models, paragraph 2). A claim of absence. Reproduced when the fraction of sessions, averaged across tasks per animal, in which model ii has the lower BIC is not significantly above 0.5 over animals (t test, p < 0.05), and not reproduced otherwise.")
c('fig6c-learning-rates-by-cue-and-task',"The learning rates of the CUE model vary across cues and across tasks.",RL+'3; Figure 6C',
 "We found that the parameters varied across cues [Fig. 6C; F(3,15) = 45.6, P < 0.001] and tasks [F(3,14) = 4.0, P = 0.030]",
 [st('Cue','F(3,15) = 45.6',.001,'<',AN,N7),st('Task','F(3,14) = 4.0',.03,None,AN,N7)],FIT+LR+AN05)
c('fig6c-lower-learning-rates-vs',"Learning rates of the CUE model are lower in the VS group than in controls.",RL+'3; Figure 6C',
 "Learning rates were lower in the VS group [Group; F(1,5) = 9.75, P = 0.026]",
 [st('Group','F(1,5) = 9.75',.026,None,AN,N7)],FIT+LR+"Reproduced when Group has p < 0.05 and the VS mean is lower; not reproduced otherwise.")
c('fig6c-no-group-interactions',"Over all four cues, the group difference in learning rates does not vary across cues or tasks.",RL+'3; Figure 6C',
 "The groups did not differ across cues [Group × Cue, F(3,15) = 2.9, P = 0.070] or tasks [Group × Task, F(3,14) = 1.8, P = 0.193]",
 [st('Group by Cue','F(3,15) = 2.9',.07,None,AN,N7),st('Group by Task','F(3,14) = 1.8',.193,None,AN,N7)],
 FIT+LR+"A claim of absence. Reproduced when neither interaction has p < 0.05; partially reproduced when one does; not reproduced when both do.")
c('fig6c-gain-cue-learning-rates',"Within the gain cues, learning rates are lower in the VS group, and the group difference varies across the +2 and +1 cues.",RL+'3; Figure 6C; direction from Discussion, paragraph 1',
 "There were group differences within the gain cues [Group, F(1,5) = 10.35, P = 0.024], and these effects differed marginally across the two cues [Group × Cue, F(1,5) = 9.3, P = 0.029] ... animals with VS lesions had significantly reduced learning rates specifically for the gain cues",
 [st('Group, gain cues','F(1,5) = 10.35',.024,None,AN,N7),st('Group by Cue, gain cues','F(1,5) = 9.3',.029,None,AN,N7)],
 FIT+LR+"Restricted to the +2 and +1 cues. Reproduced when Group has p < 0.05 with the VS mean lower and Group by Cue has p < 0.05; partially reproduced when only the Group effect holds.")
c('fig6c-loss-cue-learning-rates',"Within the loss cues, learning rates do not differ between groups overall, but the groups differ by cue.",RL+'3; Figure 6C',
 "There were no group differences in the loss cues [Group, F(1,5) = 2.1, P = 0.206], but the groups did differ by cue [Group × Cue, F(1,5) = 9.2, P = 0.029]",
 [st('Group, loss cues','F(1,5) = 2.1',.206,None,AN,N7),st('Group by Cue, loss cues','F(1,5) = 9.2',.029,None,AN,N7)],
 FIT+LR+"Restricted to the -1 and -2 (task 4, -4) cues. The absence of a Group effect is the main part. Reproduced when Group has p >= 0.05 and Group by Cue has p < 0.05; partially reproduced when Group has p >= 0.05 but the interaction does not hold; not reproduced when Group has p < 0.05.")
c('fig6d-task3-group-by-cue',"Examined task by task, the groups' learning rates differ across cues in task 3 (stochastic outcomes) and show no group differences in the other tasks.",RL+'3; Figure 6D',
 "we found a difference in groups across cues for task 3 with stochastic outcomes [Fig. 6D; Group × Cue, F(3,15) = 5.0, P = 0.014] but no other group differences in the other tasks (P > 0.05)",
 [st('Group by Cue, task 3','F(3,15) = 5.0',.014,None,AN,N7),st('group differences, other tasks',None,.05,'>',AN)],
 FIT+LR+"Run for each task alone, without Task. Reproduced when Group by Cue has p < 0.05 in task 3 and neither Group nor Group by Cue has p < 0.05 in tasks 1, 2 and 4; partially reproduced when the task 3 effect holds but another task shows a group difference.")
c('inverse-temperature-by-task-not-group',"The inverse temperatures of the model fits differ by task but not between groups or by group across tasks.",RL+'3',
 "We also examined the inverse temperatures from the model fits. These differed by experiment [F(3,14) = 4.4, P = 0.021]. However, there were no differences across groups [F(1,5) = 0.0, P = 0.887] or by group across experiments [F(3,14) = 1.5, P = 0.267]",
 [st('Experiment','F(3,14) = 4.4',.021,None,AN,N7),st('Group','F(1,5) = 0.0',.887,None,AN,N7),st('Group by Experiment','F(3,14) = 1.5',.267,None,AN,N7)],
 FIT+"The CUE model's inverse temperature per session (the paragraph is on the CUE model; VALENCE is shown as a variant), in the mixed-effects ANOVA of the learning rates (Methods, Statistics) without cue, with Monkey by task random, (a), or not, (b); the printed denominator of 14 supports (a). Reproduced when Experiment has p < 0.05 and neither Group nor Group by Experiment does; partially reproduced when the two absences hold but the Experiment effect does not, or the Experiment effect holds and one absence does.")
c('autocorrelation-no-group-difference',"The choice autocorrelation parameters do not vary by group.",RL+'3; Methods, Reinforcement Learning Models, Eq. 3',
 "None of the choice autocorrelation parameters (Methods) varied by group (P > 0.05)",
 [st('Group',None,.05,'>',AN,N7)],
 FIT+"Kappa and lambda of the CUE model per session, each in the ANOVA used for the inverse temperature (Group and Task fixed, Monkey and Session random); the paper prints no test statistic. A claim of absence. Reproduced when Group has p >= 0.05 for both parameters; partially reproduced for one; not reproduced for neither. Group by Task is reported.")
c('fig7ab-aborts-by-condition-and-task',"The rate of aborted trials differs across conditions and across tasks, in novel and in familiar blocks.",AR+'1; Figure 7A and 7B',
 "This differed by condition ... F(24,116) = 17.9, P < 0.001; Familiar; F(24,116) = 9.92, P < 0.001] and task ... F(3,23) = 4,653.0, P < 0.001; F(3,16) = 155.9, P < 0.001]",
 [st('Condition, novel','F(24,116) = 17.9',.001,'<',AN,N7),st('Condition, familiar','F(24,116) = 9.92',.001,'<',AN,N7),st('Task, novel','F(3,23) = 4,653.0',.001,'<',AN,N7),st('Task, second value printed, taken as familiar','F(3,16) = 155.9',.001,'<',AN,N7)],
 AB+"Reproduced when Condition and Task have p < 0.05 in both block types; partially reproduced when two or three of the four effects do.")
c('fig7ab-loss-loss-most-aborted',"In novel and familiar blocks, both groups abort more trials in the loss-loss (-1 vs. -2) condition than in any other condition.",AR+'1; Figure 7A and 7B',
 "In novel and familiar blocks, both groups aborted more trials in the −1 vs. −2 condition than any of the other conditions, when compared pairwise",
 [st('controls, all pairs',None,.001,'<','multcompare',None,'Bonferroni'),st('VS, all pairs',None,.001,'<','multcompare',None,'Bonferroni')],
 "Aborted fraction as in fig7ab-aborts-by-condition-and-task (Fig. 7 legend). "+POST+"Reading (a) follows Fig. 7. Reproduced when, in each group and block type, the loss-loss rate is the highest and every comparison with it has a corrected p < 0.05; partially reproduced when this holds in at least two of the four combinations.")
c('fig7ab-aborts-no-group-effect',"The rate of aborted trials does not differ between groups, and task does not interact with other variables.",AR+'1; Figure 7A and 7B',
 "There were, however, no interactions of task with other variables, and there was no effect of group ... F(1,5) = 2.26, P = 0.189 ... F(1,5) = 0.85, P = 0.400]",
 [st('Group, novel','F(1,5) = 2.26',.189,None,AN,N7),st('Group, familiar','F(1,5) = 0.85',.4,None,AN,N7)],
 AB+"A claim of absence, judged on the Group effect, for which the paper prints its values. Reproduced when Group has p >= 0.05 in both block types; partially reproduced in one; not reproduced in neither. The Group by Task interaction, the only one of task the nested design allows between fixed factors, is reported.")
c('fig7-loss-loss-aborts-familiar-higher',"In the loss-loss (-1 vs. -2) condition, more trials are aborted in familiar than in novel blocks.",AR+'1; Figure 7A and 7B',
 "The number of aborted trials was also larger in the familiar than novel tasks in the −1 vs. −2 condition [Novel vs. Familiar, F(1,5) = 8.95, P = 0.031]",
 [st('Novel vs. Familiar','F(1,5) = 8.95',.031,None,AN,N7)],
 "The aborted fraction of Fig. 7 (legend) in the loss-loss condition only, novel and familiar blocks together, in the ANOVA of the Methods (Statistics) with block type, Group and Task fixed and Monkey and Session random; block type is tested against Monkey by block type, as the printed F(1,5) implies. The paper says number of trials, while Fig. 7 plots a fraction; the fraction is used because sessions have three times as many novel blocks. Whether task 4's -1 vs. -4 counts as this condition is open. The readings are (a) it does, as Fig. 7 averages across tasks under the label -1v-2, and (b) it does not. Reproduced when block type has p < 0.05 with familiar higher; not reproduced otherwise.")
c('fig7cd-rt-by-condition-and-task',"Reaction times differ across conditions and, marginally, across tasks, in novel and in familiar blocks.",AR+'2; Figure 7C and 7D',
 "there were differences in reaction times across conditions ... F(24,116) = 11.4, P < 0.001 ... F(24,115) = 15.2, P < 0.001] and marginal differences across tasks ... F(3,14) = 3.4, P = 0.046 ... F(3,14) = 4.09, P = 0.029]",
 [st('Condition, novel','F(24,116) = 11.4',.001,'<',AN,N7),st('Condition, familiar','F(24,115) = 15.2',.001,'<',AN,N7),st('Task, novel','F(3,14) = 3.4',.046,None,AN,N7),st('Task, familiar','F(3,14) = 4.09',.029,None,AN,N7)],
 RT+"Reproduced when Condition and Task have p < 0.05 in both block types; partially reproduced when Condition does in both but Task does not.")
c('fig7cd-loss-loss-slowest',"In novel and familiar blocks, both groups are slowest when choosing between the two loss cues.",AR+'2; Figure 7C and 7D',
 "In both the novel and familiar blocks, animals in both groups were slowest when choosing between the two loss cues relative to all other conditions",
 [st('controls, all pairs',None,.001,'<','multcompare',None,'Bonferroni'),st('VS, all pairs',None,.001,'<','multcompare',None,'Bonferroni')],
 "Reaction time as in fig7cd-rt-by-condition-and-task, with its readings (i) and (ii). "+POST+"Reading (a) follows Fig. 7. Reproduced when, in each group and block type, the loss-loss mean is the longest and every comparison with it has a corrected p < 0.05; partially reproduced when this holds in at least two of the four combinations.")
c('fig7cd-rt-no-group-effect',"Reaction times do not differ between groups in novel or familiar blocks.",AR+'2; Figure 7C and 7D',
 "However, there were no differences between groups ... F(1,5) = 0.45, P = 0.534 ... F(1,5) = 0.25, P = 0.636] and no higher-order interactions (P > 0.05)",
 [st('Group, novel','F(1,5) = 0.45',.534,None,AN,N7),st('Group, familiar','F(1,5) = 0.25',.636,None,AN,N7),st('higher-order interactions',None,.05,'>',AN,N7)],
 RT+"A claim of absence. Reproduced when Group, Group by Task and Group by Condition have p >= 0.05 in both block types; partially reproduced when Group does in both but an interaction does not; not reproduced when Group has p < 0.05 in either. The direction is reported, as the Discussion (Learning Deficits in VS-Lesioned Animals, paragraph 4) describes a trend for slower responses in VS.")
c('figs1-familiar-condition-effects',"In the familiar blocks of task 1, accuracy differs across conditions and the groups differ across conditions.",'Supplement, text under Figure S1',
 "there were differences in performance across conditions despite the extensive experience the animals had with all cues (Condition; F(5,34) = 182.0, p < 0.001). There were also differences between the groups across conditions (Group x Condition; F(5,26) = 14.8, p < 0.001)",
 [st('Condition','F(5,34) = 182.0',.001,'<',AN,N7),st('Group by Condition','F(5,26) = 14.8',.001,'<',AN,N7)],acc('Familiar',6)+AN05)
c('figs1-familiar-group-difference-loss-loss',"In the familiar blocks of task 1, only the -1 vs. -2 condition shows a significant group difference, the VS animals being slightly above and the controls slightly below chance.",'Supplement, text under Figure S1',
 "The only condition that showed a significant difference between the groups was the -1 v -2 condition (F(1,5 ) = 18.55, p = 0.008) ... Overall, the VS animals performed slightly above chance, and the control animals performed slightly below chance",
 [st('Group, -1 vs. -2 condition, uncorrected','F(1,5) = 18.55',.008,None,AN,N7)],
 one('Familiar',6)+"Significance is at Bonferroni for the number of conditions, 0.05/6, with uncorrected p values reported (text under Fig. S1). Reproduced when only -1 vs. -2 has a Group p below 0.05/6, with the VS mean above 0.5 and the control mean below 0.5; partially reproduced when -1 vs. -2 is significant with VS higher but another part fails.")
c('figs1-familiar-loss-loss-chance',"In the familiar blocks of task 1, the monkeys do not choose the smaller of two losses above chance, together or in either group.",'Supplement, text under Figure S1',
 "When we examined the average fraction correct in this condition we found that the monkeys did not do better than chance (t(6) = 0.8, p = 0.452) ... neither group learned to choose the smaller loss at above chance levels",
 [st('all animals','t(6) = 0.8',.452,None,TT,'7 monkeys'),st('controls','t(3) = -2.9',.058,None,TT,'4 monkeys'),st('VS','t(2) = 3.2',.087,None,TT,'3 monkeys')],
 chance('-1 vs. -2 condition of task 1')+"A claim of absence. Reproduced when no test shows accuracy above 0.5 with p < 0.05; partially reproduced when the all-animal test does not but a group does; not reproduced when the all-animal test does.")
c('figs2-familiar-effects',"In the familiar blocks of task 2, accuracy differs across conditions and between groups, with no group by condition effect.",'Supplement, text under Figure S2',
 "there were differences across conditions (Condition; F(9,50) = 53.9, p < 0.001). There was also an effect of group (Group; F(1,20) = 7.8, p = 0.011), but no effect of group by condition (Group x Condition; F(9,41) = 0.8, p = 0.580)",
 [st('Condition','F(9,50) = 53.9',.001,'<',AN,N7),st('Group','F(1,20) = 7.8',.011,None,AN,N7),st('Group by Condition','F(9,41) = 0.8',.58,None,AN,N7)],
 acc('Familiar',12)+"Reproduced when Condition and Group have p < 0.05 and Group by Condition does not; partially reproduced when two of the three parts hold. The direction of the group effect is reported, as the paper does not state it.")
c('figs2-familiar-loss-loss',"In the familiar blocks of task 2, the monkeys choose the smaller of two losses above chance; tested separately, only the VS group does.",'Supplement, text under Figure S2',
 "the animals performance in the condition in which they had to choose between the two loss cues was above chance (t(6) = 3.5, p = 0.012). When we tested the groups separately we found that only the VS animals reached significance",
 [st('all animals','t(6) = 3.5',.012,None,TT,'7 monkeys'),st('controls','t(3) = 1.6',.198,None,TT,'4 monkeys'),st('VS','t(2) = 6.6',.022,None,TT,'3 monkeys')],
 chance('-1 vs. -2 condition of task 2')+"Reproduced when accuracy is above 0.5 with p < 0.05 for all animals and VS and p >= 0.05 for controls; partially reproduced when it holds for all animals but the groups do not divide this way.")
c('figs2-familiar-null-vs-loss',"In the familiar blocks of task 2, all animals and both groups choose the null cue over the -1 cue and over the -2 cue above chance.",'Supplement, text under Figure S2',
 "All the animals and both groups chose between the 0 and -1 cue above chance ... This was also the case for choosing between the 0 and -2 cue",
 [st('0 vs. -1, all animals','t(6) = 11.5',.001,'<',TT,'7 monkeys'),st('0 vs. -1, controls','t(3) = 7.3',.005,None,TT,'4 monkeys'),st('0 vs. -1, VS','t(2) = 10.1',.009,None,TT,'3 monkeys'),st('0 vs. -2, all animals','t(6) = 13.9',.001,'<',TT,'7 monkeys'),st('0 vs. -2, controls','t(3) = 8.5',.003,None,TT,'4 monkeys'),st('0 vs. -2, VS','t(2) = 19.5',.002,'<',TT,'3 monkeys')],
 chance('0 vs. -1 and 0 vs. -2 conditions of task 2')+"Reproduced when all six tests show accuracy above 0.5 with p < 0.05; partially reproduced when both all-animal tests do but a group test does not.")
c('figs3-familiar-effects',"In the familiar blocks of task 3, accuracy differs across conditions and between groups, with no group by condition effect.",'Supplement, text under Figure S3',
 "there was a difference in performance across conditions (Conditions; F(5,38) = 539.0, p < 0.001). There was also a difference between groups (Group; F(1,32) = 8.2, p = 0.007), but no difference in groups by condition (Group x Condition; F(5,35) = 1.5, p = 0.249)",
 [st('Condition','F(5,38) = 539.0',.001,'<',AN,N7),st('Group','F(1,32) = 8.2',.007,None,AN,N7),st('Group by Condition','F(5,35) = 1.5',.249,None,AN,N7)],
 acc('Familiar',18)+"Reproduced when Condition and Group have p < 0.05 and Group by Condition does not; partially reproduced when two of the three parts hold. The direction of the group effect is reported, as the paper does not state it.")
def famlearn(cond): return chance(cond)+"The paper's word here is learned or chose the smaller loss; a further reading, (c), is the correlation of accuracy with trial tested against zero over animals, as for the novel blocks (Results). The parallel with Figs. S1 and S2 supports the test against chance. "
c('figs3-familiar-loss-loss',"In the familiar blocks of task 3, the monkeys learn to choose the smaller of two losses across all animals, but neither group reaches significance alone.",'Supplement, text under Figure S3',
 "The animals learned in the -1 v -2 condition (t(6) = 2.7, p = 0.032). However, when we examined each group separately, neither group reached significance alone",
 [st('all animals','t(6) = 2.7',.032,None,TT,'7 monkeys'),st('controls','t(3) = 2.4',.095,None,TT,'4 monkeys'),st('VS','t(2) = 2.9',.101,None,TT,'3 monkeys')],
 famlearn('-1 vs. -2 condition of task 3')+"Reproduced when the effect is positive with p < 0.05 for all animals and p >= 0.05 in each group; partially reproduced when it holds for all animals but a group is also significant.")
c('figs4-familiar-effects',"In the familiar blocks of task 4, accuracy differs across conditions and between groups, with no group by condition effect.",'Supplement, text under Figure S4',
 "In the familiar condition there were differences in performance across conditions ... F(5,24) = 29.9, p < 0.001). There was also an effect of group (F(1,40)= 6.1, p = 0.017), but no group by condition effect (Group x Condition; F(5,17) = 0.2, p = 0.955)",
 [st('Condition','F(5,24) = 29.9',.001,'<',AN,N6),st('Group','F(1,40) = 6.1',.017,None,AN,N6),st('Group by Condition','F(5,17) = 0.2',.955,None,AN,N6)],
 acc('Familiar',18)+"Reproduced when Condition and Group have p < 0.05 and Group by Condition does not; partially reproduced when two of the three parts hold. The direction of the group effect is reported, as the paper does not state it.")
c('figs4-familiar-loss-loss',"In the familiar blocks of task 4, the monkeys choose the smaller of two losses (-1 vs. -4) above chance, across all animals and in each group.",'Supplement, text under Figure S4',
 "the animals were able to pick the smaller of the two losses more often than chance (t(5) = 13.9, p < 0.001). When we examined the groups individually we found that both groups chose the smaller loss",
 [st('all animals','t(5) = 13.9',.001,'<',TT,'6 monkeys'),st('controls','t(2) = 6.7',.022,None,TT,'3 monkeys'),st('VS','t(2) = 21.9',.002,None,TT,'3 monkeys')],
 chance('-1 vs. -4 condition of task 4')+"Reproduced when accuracy is above 0.5 with p < 0.05 for all animals and in each group; partially reproduced when it holds for all animals but not in both groups.")
body=yaml.safe_dump(dict(schema_version=2,paper='doi:10.1073/pnas.1809833115',claims=C),sort_keys=False,allow_unicode=True,width=96)
open(sys.argv[1],'w').write(HEAD+body)
print(len(C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
bad=[w for w in ('\u2014','rather') if w in (HEAD+body).lower()]
print('bad',bad)
for x in C:
    for k in ('statement','source','criterion','quote'):
        if ': ' in x.get(k,''): print('colon',x['id'],k)
EOF
python3 $TMPDIR/gen/gen.py claims/taswell-2018.yaml && python tools/claims_check.py claims/taswell-2018.yaml paper/10.1073-pnas.1809833115.txt; git status --short; wc claims/taswell-2018.yaml; sed -n 60,110p claims/taswell-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

One quote runs across a page footer, so I'll cut it there. I'll also fix a paragraph reference, use the paper's own bound for "approached significance", and name two inferences I had left implicit.

**Agent calls Bash**

```bash
cd $TMPDIR/gen && python3 - <<'EOF'
s=open('gen.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('"We found that the parameters varied across cues','"We found that the parameters ... varied across cues')
r("D1+'4; Figure 2'","D1+'3; Figure 2'")
r('Associations, paragraph 4)','Associations, paragraph 3)')
r("and that p is above 0.05/6 and below 0.1. The paper gives no bound for approaching significance; 0.1 is the usual one. Partially reproduced when the p is above 0.05/6 but one of the other parts fails.",
  "and that p lies between 0.05/6 and 0.05, which is what the printed uncorrected P = 0.049 means by approaching significance. Partially reproduced when no condition has p below 0.05/6 and VS is below controls in 2 vs. 1, but its p is above 0.05 or not the smallest.")
r('"image was selected (Fig. 7 legend). ANOVA with','"image was selected (Fig. 7 legend). The denominator is read from that legend as the trials with fixation held; all trials started is shown as a variant. ANOVA with')
r("# - Reaction time is not defined,","# - Trials counted. The paper does not say outright that aborted trials are left out of choice\n#   accuracy and of the trial axis. It follows from 18 (or 12, or 6) choices per condition and from\n#   the condition being repeated after an abort (Results, Aborted Trials and Reaction Times).\n# - Reaction time is not defined,")
open('gen.py','w').write(s)
EOF
cd 
python3 $TMPDIR/gen/gen.py claims/taswell-2018.yaml && python tools/claims_check.py claims/taswell-2018.yaml paper/10.1073-pnas.1809833115.txt; rm -r $TMPDIR/gen; grep -nP "\x{2014}|rather" claims/taswell-2018.yaml; ls -la scripts; git status --short claims; sed -n 1,75p claims/taswell-2018.yaml; grep -n -A45 "id: fig7ab-aborts-by" claims/taswell-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/taswell-2018.yaml` with 53 claims. It passes the schema and `tools/claims_check.py` with 0 problems. I did not commit it.

**Text read:** the version of record (PNAS 115(52):E12398-E12406) with its Methods, plus the one supplement (Figures S1 to S6 and the familiar-block results printed under S1 to S4). I read the figures in the PDFs. The paper links no code. For the dataset, I read only its title and description on the archive.

**Counts**

| Item | Claims |
|---|---|
| Total | 53 |
| With a quote | 53 |
| With statistics | 46 |
| With a criterion | 53 |
| With expected values | 2 |

- **Expected values:** these are the share of choices of a loss cue with zero tokens in each task (12.5, 17.5, 13.2 and 2.6%) and the 57% of sessions best fit by the CUE model. The tolerance is 10%.
- **Data needed:** every claim rests on the paper's own recordings.

**Details the paper leaves open, with the readings named**
- **ANOVA interaction terms:** (a) monkey-by-factor random interactions are included, or (b) they are not. The printed degrees of freedom support (a).
- **Learning t tests:** the correlation of accuracy with trial is computed on each animal's session average, or per session and then averaged. For task 2 (0 vs. -2), task 3 and task 4, mean accuracy against 0.5 is a third reading.
- **Familiar-block tests against chance:** values untransformed or arcsine transformed. For task 3, the correlation with trial is a further reading.
- **Model performance:** fitted choice probabilities, or simulated choices.
- **57% of sessions:** the mean over animals, or all sessions pooled.
- **Zero-token percentages:** of all trials, of trials where a loss cue was chosen, or of trials begun with zero tokens. Each is taken over novel blocks or all blocks, and pooled or per animal.
- **Reaction time:** from image onset to leaving fixation, or to acquiring the chosen image.
- **Post hoc condition set:** the six conditions pooled over tasks as in Figure 7, or the conditions within each task.
- **Familiar vs. novel aborts:** task 4's -1 vs. -4 counts as the loss-loss condition, or it does not.
- **Standard or inferred choices, stated as such:**
  - statistics: arcsin(sqrt(p)), type III sums of squares, Pearson correlation, the usual BIC formula
  - procedure: random-start fitting, aborted trials left out of accuracy

**Missing from the paper**
- It does not report the number of sessions per animal, the optimizer or parameter bounds, or a definition of reaction time.
- These findings have no printed test:
  - the task 4 per-condition group effects
  - the Figure S5 model fits
  - the comparison with a separate inverse temperature for losses
  - the ranking of the best task 1 conditions
  - the Conclusion's statement that deficits were confined to pairs of gains

  Their criteria use the paper's nearest own test, or direction or rank where it has none, and say so.
- The direction of the familiar-block group effects in tasks 2 to 4 is not stated, so the criteria only ask for it to be reported.

**For the second reader and the author**
- The file's opening comment lists three inconsistencies in the paper. One is that the Discussion says the CUE model fit best in all tasks, while the Results give 57% of sessions.
- The dataset also holds data from Taswell et al. (2023) and unpublished data, so the author must first select the seven animals and four tasks of this paper.

## End of run

16 turns, 4 minutes, $1.90 at API prices, result: success.
