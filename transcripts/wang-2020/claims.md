# wang-2020 · claims · run 51829169364

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; head -c 1500 paper/*.txt; ls claims | grep -i -E "wang|dryad"; grep -rl 1c59zw3rs . --include=* 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.54474.txt",
 "limit": 230,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.54474.txt",
 "offset": 231,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py papers/datasets/wang-2020.yaml papers/match/dryad-1c59zw3rs.yaml; grep -n -A12 1c59zw3rs targets/dryad.json | head -60; head -60 claims/wang-2019.yaml; ls schema* docs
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

[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 3478,3530p targets/dryad.json; curl -sS -m 40 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1c59zw3rs' | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('title','abstract','methods','usageNotes','relatedWorks','versionNumber'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for f in $(git log -1 --format= --name-only -- claims | head -3; ls claims | shuf -n 200 --random-source=/dev/zero | sed 's#^#claims/#'); do grep -l 'pilot-20' $f; done 2>/dev/null | head -4 | while read f; do echo "== $f"; grep -n -A12 '^schema_version' $f; done
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/gen.py <<'EOF'
import yaml, sys
HEAD = '''# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
# DRYAD:1c59zw3rs.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
#
# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
# text does not name is not recorded.
#
# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
#
# The archive's description (title, abstract, usage notes; no file opened) lists two parts.
# "Behavior": one file per session, with outcome, block type and stimulus per trial, and response
# latency per trial. "Recording": one file per mouse, tracked units after duplicate screening,
# spikes aligned to the Go signal, with the trial information of each unit.
#
# Data the paper used. 68 male C57BL/6 mice, 11 of them for recordings. Freely moving
# two-alternative choice: left port rewarded for a spatial frequency (SF) below the boundary,
# right port for one above it. Sessions alternate low-boundary and high-boundary blocks of at
# least 60 trials; the boundary switches, uncued, once performance for the reversing stimulus
# (SF4) reaches a criterion over its last 10 trials (70% for the mice of Figures 1 to 3, 80% for
# the others, Methods, Behavioral models). SF1 and SF4 make up 90% of trials in low-boundary
# blocks, SF4 and SF7 in high-boundary blocks. For SF4 the right port is correct in low-boundary
# blocks and the left port in high-boundary blocks.
#   Figures 1 to 3: 10 mice, 11 sessions each; SFs 0.03, 0.044, 0.065, 0.095, 0.139, 0.204, 0.3.
#   Figure 4: 10 mice with hM4D in M2, saline and CNO sessions (8.7 +- 0.95, SD, of each), same
#     SFs. Controls with EGFP in M2 (13 mice), hM4D in mPFC (13 mice), hM4D in OFC (9 mice), with
#     SFs 0.06, 0.073, 0.09, 0.11, 0.134, 0.164, 0.2. Two more mice for the test of CNO on firing.
#   Figures 5 and 6: 11 mice, the second set of SFs, 16-site probe in left or right M2;
#     113 neurons for choice, 72 for previous stimulus.
# Trial timing: central port entry at 0 ms, stimulus at 200 ms, Go signal at 700 ms.
# Example mice and neurons (Figures 1C, 1D, 1G, 1I, 5A to 5J) are given no claims of their own.
# Figure 2D compares parameters between periods, but no sentence says which of them differ, so
# it has no claim.
#
# SHARED METHODS. These are part of every criterion that names them. "Open" marks a detail that
# neither the text nor any code fixes; the readings listed are to be run and shown.
#
# S1 Periods. Stable period: the last 15 trials before a boundary switch. Switching period: the
#   first 15 trials after it (Results, Flexible visual categorization task, paragraph 2; Methods,
#   Analysis of behavior). The 15 trials count trials of all stimuli, as the model fits need
#   (the non-reversing stimuli drive gamma2); reversing-stimulus measures use the SF4 trials
#   among them. The last block of a session has no stable period and the first no switching
#   period. Trials are combined over all sessions of a mouse.
# S2 Tests. Wilcoxon two-sided signed rank test for paired values and for a parameter against
#   zero, two-sided rank sum test for unpaired, Pearson correlation, two-way or two-way repeated
#   measures ANOVA with Sidak's test; significant at p < 0.05 (Methods, Statistical analysis).
#   One value per mouse for behavior. The paper names no correction over parameters or models.
# S3 Trials to reverse choice. Correct rate for SF4 after the switch, averaged over all blocks in
#   all sessions of a mouse, fitted with f(n) = A(1 - exp(-n/tau)) + I; the value is the number of
#   trials at which the fitted curve crosses 50% (Methods, Analysis of behavior). Open: what n
#   counts. Reading (a), position among all trials after the switch, 1 to 60 ("the first 60 trials
#   after boundary switch", Results); reading (b), position among SF4 trials ("the first 60
#   reversing-stimulus trials", Methods), as far as the blocks reach. The fitting method is not
#   given; least squares is a standard choice.
# S4 Decision boundary. All trials except those within 30 trials after a switch, all sessions, per
#   block type; the psychometric function gamma + (1 - gamma - lambda)/(1 + exp(-(x - alpha)/beta))
#   fitted with psignifit to the seven SFs; the boundary is alpha (Methods, Analysis of behavior).
#   The Methods say "correct rate"; the figures are psychometric curves of right choice, so the
#   fitted quantity is the probability of a right choice. Open: whether x is SF or log SF. Reading
#   (a), log SF, as the SFs are equally spaced in log; reading (b), SF in cycles per degree.
# S5 Dynamic-DC model (Methods, Behavioral models). p(right) = 1/(1 + exp(-z)), z = gamma1*S - DC. S
#   runs from -1 (SF1) to 1 (SF7) with 0 at SF4, which only equal steps in log SF give. After an
#   SF4 trial, DC = (1 - beta)*DC + alpha1 (rewarded left), - alpha1 (rewarded right), - alpha2
#   (unrewarded left), + alpha2 (unrewarded right). After another stimulus, DC = (1 - beta)*DC +
#   gamma2*S(t-1). gamma1 >= 0, beta <= 1. Model 1 is full; model 2, alpha1 = 0; 3, alpha2 = 0;
#   4, both 0; 5, beta = 0; 6, gamma1 = 1; 7, gamma2 = 0. Fitted per mouse to all sessions
#   combined, separately to the stable and switching periods, or to all trials where a claim says
#   so. DC at the first trial of each stable period gives a correct rate for SF4 of 70%; at the
#   first of each switching period, 30% (mice of Figures 1 to 3) or 20% (other mice). Maximum
#   likelihood (minimum mean negative log-likelihood, sequential quadratic programming); 200 runs
#   of 5-fold cross-validation with balanced numbers of low- and high-boundary blocks; a parameter
#   is the median of its distribution over the fits. Folds are read as made of whole blocks, since
#   the text balances blocks. Starting points and seeds are not given; standard choices. Open, for
#   fits to all trials: DC at the first trial of a session. Reading (a), 0; reading (b), the value
#   for a 70% correct rate. Later blocks inherit DC, as in the paper's simulation.
# S6 CV likelihood: the likelihood of the held-out trials under S5's folds, averaged over folds and
#   runs, one value per mouse and model. Open: its scale. Reading (a), mean log-likelihood per
#   trial; reading (b), its exponential, the likelihood per trial.
# S7 RL model (Methods, Behavioral models). p(right) = exp(Qr)/(exp(Ql) + exp(Qr)), Ql =
#   gamma*(1 - S)*Vl, Qr = gamma*S*Vr, S from 0 (SF1) to 1 (SF7); the chosen side's V is updated by
#   alpha*(1 - Q) when rewarded and alpha*(0 - Q) when not, 0 < alpha < 1. Fitted as S5. S is taken in
#   equal steps of log SF, as in S5. Open: Vl and Vr at the first trial of a period or session, on
#   which the text is silent. Reading (a), both 0; reading (b), as for DC, values 0.5 - d and 0.5 + d
#   with d set so that SF4 has the correct rate S5 gives (or d = 0 where S5 has DC = 0).
# S8 Right choice bias (Methods, Analysis of behavior). On SF4 trials of a period, the probability
#   of a right choice after a lower-SF (higher-SF) trial minus that averaged over all SF4 trials in
#   the low-boundary (high-boundary) block. Open: whether the average is over (a) the SF4 trials of
#   the same period or (b) those of the whole blocks; and whether the trials after a low (high) SF are
#   (c) those in low-boundary (high-boundary) blocks only or (d) those in both block types.
# S9 Neurons (Methods, Analysis of neuronal responses). Units tracked for at least 2 sessions,
#   duplicates removed. Spike count per SF4 trial within 0 to 700 ms after central port entry
#   (-700 to 0 ms from the Go signal). Four conditions: correct and wrong trials in the stable and
#   switching periods (S1). A neuron needs at least 10 trials of each type (left and right choice, or
#   previous SF lower and higher than SF4) in each condition, and a rate above 0.5 spikes/s in at least
#   one. Trials whose previous stimulus was SF4 are left out of the previous-stimulus groups.
#   Preference = 2*(auROC - 0.5); positive for higher rates with a right choice, or with a previous
#   high SF. The numbers of neurons found are reported beside the paper's 113 and 72.
# S10 Decoding (Results, Information about choice and sensory history, paragraph 4; Methods, Analysis
#   of neuronal responses). Neurons of S9, z-scored spike counts, linear SVM (fitcsvm). Per
#   condition, 10 trials of each type drawn without replacement from each neuron form a
#   pseudopopulation; trained on 75%, tested on 25%, repeated 100 times and averaged; 1500
#   resampled datasets. Time courses use spikes within 0 to 900 ms of port entry, 50 ms bins in
#   25 ms steps, 100 resampled datasets, and a two-way ANOVA with Sidak's test per bin (Figure 6
#   legend). The factors are read as condition and time bin. Open: the trials over which counts are
#   z-scored. Reading (a), all of the neuron's trials used in the four conditions; reading (b), the
#   trials of the condition decoded. The SVM's box constraint is not given; the default is used.
'''
C=[]
def st(test,p,rel=None,about=None,n=None,statistic=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if statistic: d['statistic']=statistic
    d['p']=p
    if rel: d['p_relation']=rel
    if n: d['n']=n
    return d
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def c(id,statement,source,quote,criterion,stats=None,expected=None,dep=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if stats: d['statistics']=stats
    if expected: d['expected']=expected
    d['criterion']=criterion
    if dep: d['depends_on']=dep
    C.append(d)
W='Wilcoxon signed rank test'; RS='Wilcoxon rank sum test'; P='Pearson correlation'
RM="two-way repeated measures ANOVA followed by Sidak's multiple comparisons test"
m10='10 mice'
T='Results, Flexible visual categorization task for freely-moving mice, paragraph '
B='Results, Behavioral strategies revealed by computational modeling, paragraph '
M='Results, M2 inactivation impaired the reversing response after boundary switch, paragraph '
N='Results, Information about choice and sensory history encoded by M2 neurons, paragraph '

c('fig1e-trials-per-block','Across 10 mice with 11 sessions each, a block had 61.9 trials on average.',T+'1; Figure 1E',
 'Across all sessions from 10 mice (11 sessions/mouse), the number of trials in each block was 61.9 ± 0.33 (mean ± SEM)',
 'Mean over mice of each mouse\'s mean block length (Figure 1E plots one value per mouse). Tolerance is the paper\'s SEM. Open, whether the last block of a session, which ends with the session and not with a switch, is counted. Readings are (a) blocks that ended in a switch, (b) all blocks. Reproduced when the mean is within tolerance under a reading.',
 expected=[ex('mean trials per block',61.9,0.33,'trials')])
c('fig1f-switches-per-session','The boundary switched 6.91 times per session on average.',T+'1; Figure 1F',
 'the number of switches in a session was 6.91 ± 0.29 (mean ± SEM)',
 'Mean over mice of each mouse\'s mean number of switches per session (Figure 1F plots one value per mouse). Tolerance is the paper\'s SEM. Reproduced when within tolerance.',
 expected=[ex('mean switches per session',6.91,0.29,'switches')])
c('fig1g-both-stimuli-influenced','The change of categorical boundary influenced choices for the non-reversing stimuli as well as for the reversing stimulus.',T+'2; Figure 1G',
 'we found that the performance for both the reversing and the non-reversing stimuli was influenced by the change of categorical boundary',
 'The paper shows the psychometric curves of one example mouse and gives no test of this sentence. Trials as in S4. Per mouse and block type, the probability of a right choice for SF4, and the same probability averaged over the six non-reversing SFs. The paper\'s test for paired values per mouse (S2) compares block types. Reproduced when both probabilities are higher in low-boundary blocks with p < 0.05; partially reproduced when only the reversing stimulus shows it. The difference at each SF is reported.')
c('fig1h-decision-boundary-shifts','The subjective categorical boundary estimated from the psychometric curve was lower in low-boundary than in high-boundary blocks.',T+'2; Figure 1H',
 'The subjective categorical boundary estimated from the psychometric curve was significantly lower in the low-boundary than in the high-boundary block',
 'Boundary per mouse and block type as in S4. Reproduced when it is lower in low-boundary blocks with p < 0.05 by the signed rank test over the 10 mice.',
 [st(W,0.002,n=m10)])
c('fig1j-trials-to-reverse','Mice took 6.41 trials on average to reverse their choice for the reversing stimulus after the boundary switch.',T+'2; Figure 1J',
 'The number of trials to reverse choice, which was the number of trials needed to cross the 50% correct rate of the fitted curve, was 6.41 ± 0.42 (mean ± SEM, n = 10 mice',
 'Trials to reverse choice per mouse as in S3, averaged over mice. Tolerance is the paper\'s SEM. Reproduced when the mean is within tolerance under a reading of S3.',
 expected=[ex('mean trials to reverse choice',6.41,0.42,'trials')])
c('fig2bc-gamma1-positive','The weight of the current stimulus, gamma1, was larger than zero in both the stable and the switching period.',B+'2; Figure 2B and 2C',
 'For both the stable and switching periods, γ1 was significantly larger than zero (p=2 × 10 −3 , n = 10, Wilcoxon signed rank test)',
 'Model 1 fitted to each period (S5), signed rank test of gamma1 against zero over 10 mice. Reproduced when gamma1 is positive with p < 0.05 in both periods; partially reproduced when in one. As gamma1 is constrained to be at least 0, its values are reported.',
 [st(W+' against zero',0.002,n=m10,about='each of the stable and switching periods')])
c('fig2bc-alpha1-not-different','The reward history parameter alpha1 did not differ from zero in either period.',B+'2; Figure 2B and 2C',
 'The reward history parameter α1 was not significantly different from zero in either the stable (p=0.23) or the switching period (p=0.49, Wilcoxon signed rank test)',
 'A claim of absence. Model 1 fitted to each period (S5), signed rank test of alpha1 against zero over 10 mice. Reproduced when p >= 0.05 in both periods, partially reproduced when in one, not reproduced when in neither. The median alpha1 is given.',
 [st(W+' against zero',0.23,about='stable period',n=m10),st(W+' against zero',0.49,about='switching period',n=m10)])
c('fig2bc-alpha2-stable-only','The non-reward history parameter alpha2 was larger than zero in the stable period (a lose-shift strategy) but did not differ from zero in the switching period.',B+'2; Figure 2B and 2C',
 'The non-reward history parameter α2 was significantly larger than zero in the stable period (p=9.8 × 10 −3 , Wilcoxon signed rank test), but not significantly different from zero in the switching period (p=0.7, Wilcoxon signed rank test)',
 'Model 1 fitted to each period (S5), signed rank test of alpha2 against zero over 10 mice. Reproduced when alpha2 is positive with p < 0.05 in the stable period and p >= 0.05 in the switching period; partially reproduced when only the stable result holds.',
 [st(W+' against zero',0.0098,about='stable period',n=m10),st(W+' against zero',0.7,about='switching period',n=m10)])
c('fig2bc-gamma2-positive','The sensory history parameter gamma2 was larger than zero in both the stable and the switching period.',B+'2; Figure 2B and 2C',
 'The sensory history parameter γ2 was significantly larger than zero in both the stable and the switching periods (p=0.037 and p=2 × 10 −3 , Wilcoxon signed rank test)',
 'Model 1 fitted to each period (S5), signed rank test of gamma2 against zero over 10 mice. Reproduced when gamma2 is positive with p < 0.05 in both periods; partially reproduced when in one.',
 [st(W+' against zero',0.037,about='stable period',n=m10),st(W+' against zero',0.002,about='switching period',n=m10)])
c('fig2bc-beta-switching-only','The drift parameter beta was larger than zero in the switching period, so that the decision criterion tended to drift towards zero, but not in the stable period.',B+'2; Figure 2B and 2C',
 'The DC-drift parameter β was significantly larger than zero in the switching period (p=2 × 10 −3 ) but not in the stable period (p=0.56, Wilcoxon signed rank test)',
 'Model 1 fitted to each period (S5), signed rank test of beta against zero over 10 mice. Reproduced when beta is positive with p < 0.05 in the switching period and p >= 0.05 in the stable period; partially reproduced when only the switching result holds.',
 [st(W+' against zero',0.002,about='switching period',n=m10),st(W+' against zero',0.56,about='stable period',n=m10)])
c('fig3a-stable-only-gamma1-needed','In the stable period, of the reduced models only the one with gamma1 fixed at 1 predicted choices worse than the full model.',B+'3; Figure 3A',
 'For the stable period, only model 6 (γ1 = 1) showed a significantly lower cross-validated (CV) likelihood as compared to that of the full model',
 'CV likelihood (S6) of models 1 to 7 fitted to the stable period (S5), each reduced model against model 1 by signed rank test over 10 mice. Reproduced when model 6 is lower with p < 0.05 and no other model is; partially reproduced when model 6 is lower and another is too.',
 [st(W,0.002,about='model 6 against model 1',n=m10)])
c('fig3b-switching-beta-gamma1-gamma2-needed','In the switching period, removing the drift (beta = 0), fixing the stimulus weight (gamma1 = 1) or removing sensory history (gamma2 = 0) each lowered the cross-validated likelihood below that of the full model.',B+'3; Figure 3B',
 'For the switching period, the CV likelihood for model 5 (β = 0), model 6 (γ1 = 1) and model 7 (γ2 = 0) was significantly reduced as compared to that of the full model',
 'As fig3a-stable-only-gamma1-needed, for the switching period. Reproduced when models 5, 6 and 7 are each lower than model 1 with p < 0.05; partially reproduced when one or two are.',
 [st(W,0.0059,about='model 5 against model 1',n=m10),st(W,0.002,about='model 6 against model 1',n=m10),st(W,0.0059,about='model 7 against model 1',n=m10)])
c('fig3ab-model4-beats-full','In both periods the model without choice outcome history (model 4, alpha1 = alpha2 = 0) had a higher cross-validated likelihood than the full model.',B+'3; Figure 3A and 3B',
 'For both the stable and switching periods, the CV likelihood for model 4 (α1 = 0 and α2 = 0) was significantly higher than that of the full model (p=0.037 and 0.02, Wilcoxon signed rank test',
 'CV likelihood (S6) of model 4 against model 1 in each period, signed rank test over 10 mice. Reproduced when model 4 is higher with p < 0.05 in both periods; partially reproduced when in one.',
 [st(W,0.037,about='stable period',n=m10),st(W,0.02,about='switching period',n=m10)])
c('fig3f-rl-worse-switching','In the switching period a reinforcement learning model without an internal boundary predicted choices worse than the best dynamic-DC model (model 4).',B+'4; Figure 3F',
 'the CV likelihood of the RL model was significantly lower than that of the best dynamic-DC model (model 4: α1 = 0 and α2 = 0) in the switching period',
 'CV likelihood (S6) of the RL model (S7) against model 4 (S5), switching period, signed rank test over 10 mice. Reproduced when the RL model is lower with p < 0.05.',
 [st(W,0.002,n=m10)])
c('fig3e-rl-equal-stable','In the stable period the cross-validated likelihood of the RL model did not differ from that of model 4.','Figure 3E legend',
 'Comparison of CV likelihood between the RL model and model 4 of the dynamic-DC model for the stable period. p=0.32, Wilcoxon signed rank test',
 'A claim of absence. As fig3f-rl-worse-switching, for the stable period. Reproduced when p >= 0.05, not reproduced otherwise. The mean difference is given.',
 [st(W,0.32,n=m10)])
c('fig3gh-model4-best-most-mice','Model 4 was the best model for the largest number of mice in both the stable and the switching period.',B+'5; Figure 3G and 3H',
 'We found that model 4 of the dynamic-DC model (α1 = 0 and α2 = 0) was the best model for the greatest number of mice in both the stable and the switching periods',
 'For each mouse and period, the best of eight models (models 1 to 7 and the RL model) is the one with the largest CV likelihood (S5 to S7). Reproduced when model 4 is best for more mice than any other model in both periods; partially reproduced when in one period, or when it ties for the most in both.')
c('fig3s1ef-dc-models-beat-rl-all-trials','When fitted to choices in all trials, model 1 and model 4 each had a higher cross-validated likelihood than the RL model.',B+'6; Figure 3, figure supplement 1E and 1F',
 'We found that the CV likelihood of model 1 or model four was both significantly higher than that of the RL model',
 'Models 1 and 4 (S5) and the RL model (S7) fitted to all trials, CV likelihood (S6), signed rank tests over 10 mice. Reproduced when both are higher than the RL model with p < 0.05; partially reproduced when one is.',
 [st(W,0.004,about='RL model against model 1',n=m10),st(W,0.002,about='RL model against model 4',n=m10)])
c('fig3s1g-model4-wins-all-trials','When fitted to choices in all trials, model 4 remained the winning model.',B+'6; Figure 3, figure supplement 1D and 1G',
 'Combining the result of model comparison and the histogram of the number of mice best fit by each model, we found that model 4 of the dynamic-DC model (α1 = 0 and α2 = 0) remained the winning model',
 'All eight models fitted to all trials (S5 to S7). Reproduced when model 4 has the largest CV likelihood for more mice than any other model. The signed rank test of each reduced model against model 1 is reported, as the paper gives its result only in the figure.')
SIM=' Simulation as in Methods, Behavioral models. 50 low- and 50 high-boundary blocks, parameters of each mouse\'s fit to all trials (S5), a switch once a block has at least 60 trials and 70% correct over the last 10 SF4 trials, DC carried over between blocks. Stimulus probabilities follow the task (90% for the two frequent SFs, 10% for the others); an equal split within each group is assumed, as the text gives none.'
c('fig3s2b-simulated-reversal','In simulated behavior, model 4 matched the actual number of trials to reverse choice, while model 1 tended to give a larger number.',B+'6; Figure 3, figure supplement 2B',
 'We found that the number of trials to reverse choice estimated from model one simulation tended to be larger than that estimated from the actual performance, whereas that estimated from model four simulation matched well with the actual data',
 'Trials to reverse choice (S3) in simulated and actual data, 10 mice, signed rank test (legend).'+SIM+' Reproduced when the mean for model 1 is above the actual mean and model 4 does not differ from the actual data (p >= 0.05); partially reproduced when one of the two holds.')
c('fig3s2d-simulated-boundary','The simulated decision boundary was similar to the actual one in high-boundary blocks and lower than the actual one in low-boundary blocks, for both model 1 and model 4.',B+'6; Figure 3, figure supplement 2D',
 'the simulated decision boundary in the high-boundary block was similar to the actual data (p=0.16 and 0.08 for model 1 and model 4, respectively, Wilcoxon signed rank test), whereas that in the low-boundary block was significantly lower than the actual data (p=0.002 for both model 1 and model 4, Wilcoxon signed rank test',
 'Decision boundary (S4) in simulated and actual data, signed rank test over 10 mice.'+SIM+' Reproduced when, for both models, p >= 0.05 in high-boundary blocks and the simulated boundary is lower with p < 0.05 in low-boundary blocks; partially reproduced when at least two of the four comparisons agree with the paper.',
 [st(W,0.16,about='model 1 against actual, high-boundary block',n=m10),st(W,0.08,about='model 4 against actual, high-boundary block',n=m10),st(W,0.002,about='model 1 and model 4, each against actual, low-boundary block',n=m10)])
c('fig3s3-performance-asymmetry','In the mice\'s actual behavior the difference in performance between low and high SFs was more evident in high-boundary than in low-boundary blocks, whereas the models gave a difference in both, with low SFs worse in low-boundary blocks and high SFs worse in high-boundary blocks.',B+'6; Figure 3, figure supplement 3',
 'the performance for low SFs was lower than that for high SFs in the low-boundary block and the performance for low SFs was higher than that for high SFs in the high-boundary block ... For the mice’s actual behavior, however, the performance difference between low and high SFs was more evident in the high-boundary block but less so in the low-boundary block',
 'The paper gives no test. Correct rate per SF and block type, averaged over 10 mice, for actual data and for data simulated with models 1 and 4. Low SFs are SF1 to SF3 and high SFs SF5 to SF7, averaged within each group (legend, SFs lower or higher than the reversing stimulus). Open, the trials used; readings are (a) those of S4, (b) all trials.'+SIM+' Reproduced when both models have low SFs below high SFs in low-boundary blocks and above them in high-boundary blocks, and the actual absolute difference is larger in high-boundary than in low-boundary blocks; partially reproduced when only the models\' or only the actual pattern holds.')
c('fig3s4to6-parameter-recovery','Parameters recovered by fitting data simulated with model 1 and model 4 agreed with the original parameters, for fits to all trials and for separate fits to the two periods.',B+'7; Figure 3, figure supplements 4 to 6',
 'For both models, the recovered parameters matched the original parameters ... For both cases, there was good agreement between the recovered and original parameters',
 'The paper shows points along the identity line and gives no measure of agreement, so one is fixed here with the paper\'s own tests (S2).'+SIM+' For the separate periods, the first DC of the stable (switching) period corresponds to 70% (30%) correct for SF4. Simulated data are fitted as in S5. For each parameter of each model over the 10 mice, agreement means a positive Pearson correlation of original and recovered values with p < 0.05 and no signed rank difference between them (p >= 0.05). Reproduced when at least 75% of the parameters agree in the fits to all trials and in those to the two periods; partially reproduced when more than half do. The wide-range set (Methods gives ranges and fixed values, not the grid) is a variant.')
c('fig3ij-model4-gamma2-positive','In model 4 the sensory history parameter gamma2 was larger than zero in both the stable and the switching period.',B+'8; Figure 3I and 3J',
 'the sensory history parameter γ2 in model four was significantly larger than zero in both the stable and switching periods (p=0.014 and 2 × 10 −3 , Wilcoxon signed rank test)',
 'Model 4 fitted to each period (S5), signed rank test of gamma2 against zero over 10 mice. Reproduced when gamma2 is positive with p < 0.05 in both periods; partially reproduced when in one.',
 [st(W+' against zero',0.014,about='stable period',n=m10),st(W+' against zero',0.002,about='switching period',n=m10)])
c('fig3s7-history-bias-switching','In the switching period the right choice bias for the reversing stimulus was larger after a lower-SF than after a higher-SF stimulus.',B+'8; Figure 3, figure supplement 7B',
 'during the switching period, the right choice bias was significantly larger when the previous stimulus was at a lower than at a higher SF (p=2 × 10 −3 , Wilcoxon signed rank test)',
 'Right choice bias (S8) after a low and after a high SF in the switching period, signed rank test over 10 mice. Reproduced when the bias after a low SF is larger with p < 0.05. The stable period is reported as a variant, as the text does not state its result.',
 [st(W,0.002,n=m10)])
c('fig3k-gamma2-predicts-reversal','Mice with a larger sensory history parameter gamma2 (model 4, switching period) needed fewer trials to reverse their choice.',B+'8; Figure 3K',
 'larger value of γ2 in the switching period (model 4) was associated with fewer number of trials to reverse choice (Pearson’s r = −0.71, p=0.02',
 'Pearson correlation over 10 mice of gamma2 (S5, model 4, switching period) with trials to reverse choice (S3). Tolerance is 10% of r. Reproduced when r is within tolerance with p < 0.05; partially reproduced when r is negative with p < 0.05 but outside tolerance.',
 [st(P,0.02,statistic='r = -0.71',n=m10)],[ex('Pearson r, gamma2 against trials to reverse',-0.71,0.071)],
 ['fig3ij-model4-gamma2-positive','fig1j-trials-to-reverse'])
c('fig4b-cno-reduces-firing','Intraperitoneal CNO reduced the firing rates of M2 neurons in mice expressing hM4D in M2.',M+'1; Figure 4B',
 'intraperitoneal injection of clozapine-N-oxide (CNO) could significantly reduce the firing rates of M2 neurons (p<0.001, n = 24 and 14 cells from two mice, respectively, Wilcoxon signed rank test',
 'Per neuron, mean firing rate 0 to 20 min before CNO against 40 to 120 min after it (first mouse) or 40 to 100 min after it (second mouse), signed rank test per mouse (Figure 4 legend). Reproduced when the rate falls with p < 0.05 in both mice; partially reproduced when in one.',
 [st(W,0.001,'<',about='each of the two mice',n='24 cells from one mouse and 14 from another')])
SES=' Only sessions with at least 2 blocks (Results). '
RMN=' The factors are not stated; they are read as treatment (saline, CNO) and period (stable, switching), both within mouse, with Sidak\'s test of treatment in each period. Open, whether latency uses (a) all SF4 trials or (b) correct ones, and whether it is averaged by (c) mean or (d) median.'
c('fig4d-m2-switching-impaired','Chemogenetic inactivation of M2 lowered the correct rate and the response latency for the reversing stimulus in the switching period.',M+'1; Figure 4D',
 'chemogenetic inactivation of M2 significantly decreased the correct rate and response latency for the reversing stimulus during the switching period (p=0.022 and 0.019, two-way repeated-measures ANOVA followed by Sidak’s multiple comparisons test)',
 'Correct rate and response latency (stimulus onset to side port entry, Methods) for SF4 per mouse, treatment and period (S1).'+SES+RMN+' Reproduced when both are lower with CNO in the switching period with p < 0.05; partially reproduced when one is.',
 [st(RM,0.022,about='correct rate, switching period',n=m10),st(RM,0.019,about='response latency, switching period',n=m10)])
c('fig4c-m2-stable-unaffected','M2 inactivation did not change the correct rate or the response latency for the reversing stimulus in the stable period.',M+'1; Figure 4C',
 'while did not significantly affect those during the stable period (p=0.87 and 0.47, n = 10, two-way repeated-measures ANOVA followed by Sidak’s multiple comparisons test',
 'A claim of absence, judged on the tests of fig4d-m2-switching-impaired for the stable period.'+SES+RMN+' Reproduced when p >= 0.05 for both, partially reproduced when for one. The mean differences are given.',
 [st(RM,0.87,about='correct rate, stable period',n=m10),st(RM,0.47,about='response latency, stable period',n=m10)])
c('fig4-m2-slower-reversal','After the boundary switch, mice needed more trials to reverse their choice in CNO sessions (7.48) than in saline sessions (5.45).',M+'1',
 'the number of trials to reverse choice for the reversing stimulus was greater in the CNO sessions (7.48 ± 1.19, mean ± SEM) than in the saline sessions (5.45 ± 0.40, mean ± SEM, p=0.049, n = 10, Wilcoxon signed rank test)',
 'Trials to reverse choice (S3) per mouse and treatment.'+SES+'Tolerances are the paper\'s SEMs. Reproduced when both means are within tolerance and CNO exceeds saline with p < 0.05 by the signed rank test; partially reproduced when only the test or only the two means hold.',
 [st(W,0.049,n=m10)],[ex('mean trials to reverse, CNO',7.48,1.19,'trials'),ex('mean trials to reverse, saline',5.45,0.40,'trials')])
c('fig4s2b-egfp-performance-unaffected','In control mice expressing EGFP in M2, CNO did not change the correct rate for the reversing stimulus in either period.',M+'1; Figure 4, figure supplement 2B',
 'For control mice with EGFP expressed in M2, data from saline and CNO sessions did not differ in the correct rate for reversing stimulus during either the stable or the switching period',
 'A claim of absence. Correct rate for SF4 per mouse, treatment and period (S1), saline against CNO by signed rank test in each period, 13 mice (legend).'+SES+'Reproduced when p >= 0.05 in both periods, partially reproduced when in one. The mean differences are given.')
c('fig4s3-m2-no-general-deficit','M2 inactivation did not change the correct rate for the non-reversing stimuli, the number of trials per block, the number of switches per session or the distance between the two subjective boundaries.',M+'1; Figure 4, figure supplement 3',
 'M2 inactivation did not affect the correct rate for the non-reversing stimuli, the number of trials within a block, the number of switches per session or the distance between the two subjective categorical boundaries estimated from trials after the switching period',
 'A claim of absence. Four measures per mouse, saline against CNO by signed rank test, 10 mice (legend). Boundaries as in S4, with the 30 trials after a switch left out (Methods); leaving out only the 15 of the switching period, as the Results sentence can be read, is a variant. Open, the trials behind the non-reversing correct rate; readings are (a) all trials with the six other SFs pooled, (b) those within the stable and the switching period, each tested. Reproduced when p >= 0.05 for all four, partially reproduced when for two or three.')
c('fig4eg-m2-stable-model-unchanged','In the stable period, M2 inactivation did not change the dynamic-DC model parameters or the DC curves.',M+'2; Figure 4E and 4G',
 'We found that M2 inactivation did not cause significant changes in the model parameters (p>0.05, Wilcoxon signed rank test) or in the DC curves (p>0.05, two-way repeated measures ANOVA) during the stable period',
 'A claim of absence. Models 1 and 4 fitted to the stable period of saline and of CNO sessions (S5). Each parameter, saline against CNO, by signed rank test; DC over the 15 trials, from those parameters, by two-way repeated measures ANOVA with treatment and trial as factors (the factors are read from the curves compared; treatment is the effect judged). Open, how DC is averaged over block types; readings are (a) with the sign flipped in one so that the blocks align, (b) each block type apart. Reproduced when no test has p < 0.05 for either model; partially reproduced when only the parameters or only the curves are unchanged.',
 [st(W,0.05,'>',about='model parameters, saline against CNO, stable period',n=m10),st('two-way repeated measures ANOVA',0.05,'>',about='DC curves, saline against CNO, stable period',n=m10)])
c('fig4ef-m2-gamma1-unchanged','M2 inactivation did not change the weight of the current stimulus, gamma1, in either period.',M+'2; Figure 4E and 4F',
 'did not significantly affect the value of γ1 (weight of current stimulus) in either the stable or the switching period (p>0.05, Wilcoxon signed rank test)',
 'A claim of absence. gamma1 of models 1 and 4 (S5), saline against CNO, signed rank test in each period, 10 mice. Reproduced when p >= 0.05 for both models in both periods, partially reproduced when in one period only.',
 [st(W,0.05,'>',about='gamma1, saline against CNO, each period',n=m10)])
c('fig4f-m2-gamma2-reduced','In the switching period, M2 inactivation reduced the sensory history parameter gamma2 in both model 1 and model 4.',M+'2; Figure 4F',
 'M2 inactivation caused a significant decrease in γ2 in both model 1 and model four during the switching period (p=0.02 and 0.014, Wilcoxon signed rank test',
 'Models 1 and 4 fitted to the switching period of saline and of CNO sessions (S5), gamma2 compared by signed rank test over 10 mice. Reproduced when gamma2 is lower with CNO with p < 0.05 in both models; partially reproduced when in one.',
 [st(W,0.02,about='model 1',n=m10),st(W,0.014,about='model 4',n=m10)])
c('fig4s4-m2-history-bias-reduced','In the switching period, M2 inactivation tended to reduce the difference in right choice bias between previous low-SF and previous high-SF stimuli.',M+'2; Figure 4, figure supplement 4',
 'Analysis of choice bias during the switching period showed that M2 inactivation tended to reduce the choice bias difference between different conditions of sensory history',
 'Bias after a low SF minus bias after a high SF (S8, legend), switching period, per mouse and treatment. A tendency, for which the text gives no p-value. Reproduced when the mean difference over the 10 mice is smaller with CNO than with saline; the signed rank test of the legend is reported.')
c('fig4h-m2-slows-dc','M2 inactivation slowed the change of the decision criterion during the switching period.',M+'2; Figure 4H',
 'M2 inactivation also slowed down the change of DC during the switching period',
 'DC over the 15 trials of the switching period, from the parameters of models 1 and 4 fitted to saline and to CNO sessions (S5), by two-way repeated measures ANOVA with treatment and trial as factors (Figure 4 legend names the test). The text does not say which effect was judged; readings are (a) the effect of treatment, (b) its interaction with trial. Open, how DC is averaged over block types, with the readings of fig4eg-m2-stable-model-unchanged. Reproduced when, for both models, the effect has p < 0.05 and DC with CNO moves less from its starting value by trial 15; partially reproduced when for one model.',
 dep=['fig4f-m2-gamma2-reduced'])
c('fig4s5-gamma2-change-recovered','In behavior simulated with model 1 or model 4, the recovered gamma2 in the switching period was lower for CNO than for saline sessions.',M+'2; Figure 4, figure supplement 5',
 'By simulating behavior with model 1 or model 4, we found that the recovered parameter γ2 in the switching period showed a significant decrease in CNO sessions as compared to saline sessions',
 'Data simulated with each mouse\'s saline and CNO parameters for the switching period (50 low- and 50 high-boundary blocks) and refitted as in S5 (Methods, Behavioral models). The simulation\'s first DC is set to 30% correct for SF4, as the Methods say; 20%, the value used to fit these mice, is a variant. Signed rank test of recovered gamma2 over 10 mice. Reproduced when it is lower for CNO with p < 0.05 in both models; partially reproduced when in one.',
 [st(W,0.05,'<',about='recovered gamma2, saline against CNO, switching period',n=m10)],dep=['fig4f-m2-gamma2-reduced'])
c('fig4s2ef-egfp-model-unchanged','In control mice expressing EGFP in M2, CNO did not change any model parameter in either period.',M+'2; Figure 4, figure supplement 2E and 2F',
 'For control mice with EGFP expressed in M2, CNO injection did not cause a significant change in any of the model parameters for the stable or the switching period',
 'A claim of absence. Models 1 and 4 fitted to each period of saline and of CNO sessions (S5), each parameter compared by signed rank test over 13 mice. Reproduced when no parameter has p < 0.05; partially reproduced when gamma2 is unchanged in both periods but another parameter changes.')
c('fig4s6s7-mpfc-ofc-performance-unaffected','Inactivation of mPFC or OFC did not change performance for the reversing stimulus, the distance between the subjective boundaries or the number of switches per session.',M+'3; Figure 4, figure supplements 6B to 6D and 7B to 7D',
 'bilateral inactivation of mPFC or OFC did not cause significant change in the performance for the reversing stimulus, the distance between internal categorical boundaries or number of switches per session (p>0.05, Wilcoxon signed rank test, mPFC: n = 13 mice, OFC: n = 9 mice',
 'A claim of absence. Per region, saline against CNO by signed rank test for the correct rate for SF4 in each period (S1), the distance between boundaries (S4) and the number of switches per session.'+SES+'Reproduced when p >= 0.05 for all measures in both regions, partially reproduced when for all in one region. The mean differences are given.',
 [st(W,0.05,'>',about='each measure, saline against CNO, mPFC',n='13 mice'),st(W,0.05,'>',about='each measure, saline against CNO, OFC',n='9 mice')])
c('fig4s7d-ofc-more-trials-per-block','OFC inactivation tended to increase the number of trials per block.',M+'3; Figure 4, figure supplement 7D',
 'although OFC inactivation tended to increase the number of trials per block',
 'Mean trials per block per mouse and treatment, 9 mice, with the readings of fig1e-trials-per-block for the last block. A tendency, for which the text gives no p-value. Reproduced when the mean over mice is higher with CNO; the signed rank test of the legend is reported.')
c('fig4s6s7-mpfc-ofc-model-unchanged','Inactivation of mPFC or OFC did not change the parameters of the dynamic-DC model.',M+'3; Figure 4, figure supplements 6E, 6F, 7E and 7F',
 'Inactivation of mPFC or OFC did not affect the parameters in the dynamic-DC model',
 'A claim of absence. Models 1 and 4 fitted to each period of saline and of CNO sessions (S5), each parameter compared by signed rank test (legends; 13 mPFC and 9 OFC mice). Reproduced when no parameter has p < 0.05 in either region; partially reproduced when that holds in one region.')
c('fig5s2-recording-mice-strategy','The mice used for recordings adopted behavioral strategies similar to those of the mice of Figures 2 and 3.',N+'1; Figure 5, figure supplement 2',
 'Mice used for electrophysiological recordings were also found to adopt behavioral strategies ... similar to those mice in',
 'The paper does not say what counts as similar. The findings it draws from Figures 2 and 3 are used. Models fitted to the 11 mice (S5 to S7). Reproduced when, in the switching period, gamma1 and gamma2 of model 4 are positive with p < 0.05 (signed rank test) and model 4 has a higher CV likelihood than the RL model with p < 0.05, and model 4 is best for more mice than any other model in both periods; partially reproduced when gamma2 is positive with p < 0.05 but another part fails.')
c('discussion-win-shift-alpha1','The mice of Figure 4 (saline sessions) and the mice used for recordings showed a win-shift strategy (alpha1 below zero) in the switching period.','Discussion, paragraph 2; Figure 4F and Figure 5, figure supplement 2J',
 'exhibited a win-shift strategy (α1 < 0) in the switching period, suggesting that the effect of choice-outcome history may depend on length of training or stimulus difficulty',
 'alpha1 of model 1 fitted to the switching period (S5), signed rank test against zero as for Figure 2, in the saline sessions of the 10 M2 mice and in the 11 recorded mice. Reproduced when alpha1 is negative with p < 0.05 in both groups; partially reproduced when in one.')
c('fig5s3-recording-mice-history-bias','In the mice used for recordings, the right choice bias was larger after a lower-SF than after a higher-SF stimulus.',N+'2; Figure 5, figure supplement 3',
 'the right choice bias of the mice was significantly larger when the previous stimulus was at a lower than at a higher frequency',
 'Right choice bias (S8) in each period, signed rank test over 11 mice. The sentence names no period and the legend marks p < 0.01 without saying where. Reproduced when the bias after a low SF is larger with p < 0.05 in both periods; partially reproduced when in one.',
 [st(W,0.01,'<',n='11 mice')])
HEMI=' The hemisphere of each recording is needed.'
c('fig5s4-hemispheres-equal','Neither choice preference nor previous-stimulus preference differed between neurons recorded in the left and the right hemisphere.',N+'3; Figure 5, figure supplement 4',
 'neither the choice preference nor the previous-stimulus preference was different between neurons recorded from the left and right hemispheres',
 'A claim of absence. Preferences as in S9 for the 72 neurons (44 left, 28 right), rank sum test between hemispheres for each preference in each of the four conditions (legend).'+HEMI+' Reproduced when all eight tests have p >= 0.05, partially reproduced when all four for one preference do.')
c('fig5k-choice-preference-correct-wrong','The left-right choice preferences of M2 neurons in correct and in wrong trials were positively correlated in both periods.',N+'3; Figure 5K',
 'We found that the choice preferences in correct and wrong trials were positively correlated (stable period: Pearson’s r = 0.36, p=1.0 × 10 −4 ; switching period: Pearson’s r = 0.24, p=9.3 × 10 −3 ; n = 113',
 'Choice preference (S9) in correct against wrong trials over neurons, Pearson correlation in each period. Tolerance is 10% of r. Reproduced when both r are within tolerance with p < 0.05; partially reproduced when r is positive with p < 0.05 in at least one period.',
 [st(P,0.0001,statistic='r = 0.36',about='stable period',n='113 neurons'),st(P,0.0093,statistic='r = 0.24',about='switching period',n='113 neurons')],
 [ex('Pearson r, stable period',0.36,0.036),ex('Pearson r, switching period',0.24,0.024)])
c('fig5l-choice-history-correlated-correct','In correct trials, preference for the left-right choice was strongly and negatively correlated with preference for the previous stimulus in both periods.',N+'3; Figure 5L',
 'For correct trials, the preference for left-right choice in current trial showed a significant negative correlation with the preference for stimulus in the last trial (stable period: Pearson’s r = −0.87, p=3.2 × 10 −23 ; switching period: Pearson’s r = −0.92, p=9.5 × 10 −31 ; n = 72',
 'Choice preference against previous-stimulus preference (S9) in correct trials, over the neurons that pass for previous stimulus, Pearson correlation in each period. Tolerance is 10% of r. Reproduced when both r are within tolerance with p < 0.05; partially reproduced when r is negative with p < 0.05 in both periods but a value is outside tolerance.',
 [st(P,3.2e-23,statistic='r = -0.87',about='stable period',n='72 neurons'),st(P,9.5e-31,statistic='r = -0.92',about='switching period',n='72 neurons')],
 [ex('Pearson r, stable period',-0.87,0.087),ex('Pearson r, switching period',-0.92,0.092)])
c('fig5s5-correlation-each-hemisphere','The correlation of choice preference with previous-stimulus preference in correct trials was present for neurons of each hemisphere.',N+'3; Figure 5, figure supplement 5',
 'such effect could be observed for M2 neurons recorded in both hemispheres',
 'As fig5l-choice-history-correlated-correct, for the 44 left and 28 right neurons apart.'+HEMI+' Reproduced when r is negative with p < 0.05 in both hemispheres and both periods; partially reproduced when in both periods of one hemisphere.',
 dep=['fig5l-choice-history-correlated-correct'])
BIN='Correct trials, spikes within 0 to 900 ms after port entry, 50 ms bins in 25 ms steps, the 72 neurons (Methods, Analysis of neuronal responses; legend). '
c('fig5s6ab-correlation-all-bins','In a sliding window, the negative correlation between choice preference and previous-stimulus preference was present in all time bins, including those before stimulus onset.',N+'3; Figure 5, figure supplement 6A and 6B',
 'Using a sliding window of 50 ms, we found that the negative correlation was observed in all time bins, including those time bins between central port entry and stimulus onset',
 BIN+'Pearson correlation per bin and period, p < 0.05 without correction, as the legend marks bins. Reproduced when r is negative with p < 0.05 in every bin of both periods; partially reproduced when in more than half of the bins of each.',
 [st(P,0.05,'<',about='each time bin',n='72 neurons')],dep=['fig5l-choice-history-correlated-correct'])
c('fig5s6cd-earlier-trial-not-coupled','Choice preference was not correlated in most time bins with preference for the stimulus in the trial before last.',N+'3; Figure 5, figure supplement 6C and 6D',
 'For the sliding window analysis of correlation between the preference for left-right choice in current trial and the preference for stimulus in the trial before last ... the statistical significance of the correlation diminished in most time bins',
 BIN+'As fig5s6ab-correlation-all-bins, with trials grouped by whether the stimulus two trials back was lower or higher than SF4. Reproduced when p >= 0.05 in more than half of the bins in both periods ("most"); partially reproduced when in one period.')
c('fig5m-not-correlated-wrong','In wrong trials, choice preference and previous-stimulus preference were not correlated in either period.',N+'3; Figure 5M',
 'For wrong trials, however, the correlation between choice preference and previous-stimulus preference was not significant (stable period: Pearson’s r = −0.15, p=0.2; switching period: Pearson’s r = 0.08, p=0.5; n = 72',
 'A claim of absence. As fig5l-choice-history-correlated-correct, for wrong trials. Reproduced when p >= 0.05 in both periods, partially reproduced when in one. The r values are given beside the paper\'s.',
 [st(P,0.2,statistic='r = -0.15',about='stable period',n='72 neurons'),st(P,0.5,statistic='r = 0.08',about='switching period',n='72 neurons')])
c('fig5s7-ipsi-contra-not-correlated','Preference for the ipsilateral or contralateral choice was not correlated with preference for the previous stimulus, in correct or in wrong trials.',N+'3; Figure 5, figure supplement 7',
 'the preference for ipsilateral-contralateral choice in current trial did not exhibit a significant correlation with the preference for stimulus in last trial, for either correct or wrong trials',
 'A claim of absence. Choice preference recomputed with choices labelled ipsilateral or contralateral to the recorded hemisphere, against previous-stimulus preference (S9), Pearson correlation in each of the four conditions, 72 neurons (legend).'+HEMI+' Reproduced when p >= 0.05 in all four, partially reproduced when in both periods of correct or of wrong trials.')
n6a='1500 resampled datasets, 113 neurons'; n6b='1500 resampled datasets, 72 neurons'
RSN=' by rank sum test over the 1500 resampled datasets'
c('fig6a-choice-switching-over-stable','Upcoming choice was decoded from M2 activity more accurately in the switching than in the stable period, in correct trials.',N+'4; Figure 6A',
 'the accuracy of predicting choice was significantly higher in the switching than in the stable period for correct trials (p<1.0 × 10 −4 , Wilcoxon rank sum test)',
 'Decoding of choice (S10) in correct trials, switching against stable'+RSN+'. Reproduced when accuracy is higher in the switching period with p < 0.05. The mean accuracies are given, as resamples of the same neurons make small differences significant.',
 [st(RS,0.0001,'<',n=n6a)])
c('fig6a-choice-correct-over-wrong','Upcoming choice was decoded more accurately in correct than in wrong trials, in both periods.',N+'4; Figure 6A',
 'For both the stable and switching periods, the accuracy of predicting choice was higher for correct trials than for wrong trials (p<1.0 × 10 −4 , Wilcoxon rank sum test',
 'Decoding of choice (S10), correct against wrong trials in each period'+RSN+'. Reproduced when accuracy is higher in correct trials with p < 0.05 in both periods; partially reproduced when in one. The mean accuracies are given.',
 [st(RS,0.0001,'<',about='each of the stable and switching periods',n=n6a)])
c('fig6b-history-switching-over-stable','Whether the previous stimulus was of lower or higher SF was decoded more accurately in the switching than in the stable period, in correct trials.',N+'4; Figure 6B',
 'When we examined the accuracy for classifying the previous stimulus as a lower or a higher frequency, we also found that the accuracy was significantly higher in the switching than in the stable period for correct trials (p<1.0 × 10 −4 , Wilcoxon rank sum test)',
 'Decoding of the previous stimulus (S10) in correct trials, switching against stable'+RSN+'. Reproduced when accuracy is higher in the switching period with p < 0.05. The mean accuracies are given.',
 [st(RS,0.0001,'<',n=n6b)])
c('fig6b-history-correct-over-wrong','In the switching period, the previous stimulus was decoded more accurately in correct than in wrong trials.',N+'4; Figure 6B',
 'the accuracy for the switching period was higher in correct than in wrong trials (p<1.0 × 10 −4 , Wilcoxon rank sum test',
 'Decoding of the previous stimulus (S10) in the switching period, correct against wrong trials'+RSN+'. Reproduced when accuracy is higher in correct trials with p < 0.05. The mean accuracies are given; the stable period is reported too.',
 [st(RS,0.0001,'<',n=n6b)])
TC=' Times are from the Go signal, and a bin is placed by its center.'
c('fig6ce-choice-accuracy-rises','Decoding accuracy for the upcoming choice tended to increase over time during the holding period.',N+'5; Figure 6C to 6E',
 'For decoding upcoming choice, we found that the prediction accuracy tended to increase over time during the holding period',
 'Time course of choice decoding (S10) in the four conditions, averaged over the 100 resampled datasets, for bins from port entry (-700 ms) to the Go signal (0 ms). The paper gives no test, so one it uses elsewhere is taken, the Pearson correlation of accuracy with bin time. Reproduced when r is positive with p < 0.05 in all four conditions; partially reproduced when in two or three.'+TC)
c('fig6c-choice-switching-around-onset','In correct trials, the higher accuracy for upcoming choice in the switching than in the stable period was mostly found within 200 ms of stimulus onset.',N+'5; Figure 6C',
 'For decoding upcoming choice in correct trials, higher accuracy in the switching than in the stable period was mostly observed within a ± 200 ms window around stimulus onset',
 'Time course of choice decoding (S10), correct trials, switching against stable, Sidak\'s test per bin. Stimulus onset is at -500 ms, so the window is -700 to -300 ms. Reproduced when bins with higher accuracy in the switching period (p < 0.05) exist and more than half of them ("mostly") lie in the window.'+TC,
 [st("two-way ANOVA followed by Sidak's multiple comparisons test",0.05,'<',about='marked time bins')])
c('fig6fh-history-peaks-at-entry','Decoding accuracy for the previous stimulus was highest around the time of central port entry.',N+'5; Figure 6F to 6H',
 'For decoding previous stimulus, the prediction accuracy was highest around the time of central port entry',
 'Time course of previous-stimulus decoding (S10) in the four conditions, averaged over resampled datasets. "Around" is not defined; the time from port entry to stimulus onset (-700 to -500 ms) is taken, as the bins start at port entry. Reproduced when the bin of highest accuracy lies there in all four conditions; partially reproduced when in two or three.'+TC)
c('fig6f-history-switching-entry-and-go','In correct trials, the previous stimulus was decoded more accurately in the switching than in the stable period both around central port entry and after the Go signal.',N+'5; Figure 6F',
 'For decoding previous stimulus in correct trials, higher accuracy in the switching than in the stable period was evident both around the time of central port entry and after the onset of ‘Go’ signal',
 'Time course of previous-stimulus decoding (S10), correct trials, switching against stable, Sidak\'s test per bin. Reproduced when at least one bin between port entry and stimulus onset (-700 to -500 ms) and at least one after the Go signal (0 to 200 ms) has higher accuracy in the switching period with p < 0.05; partially reproduced when only one of the two windows has. The number of such bins is given.'+TC,
 [st("two-way ANOVA followed by Sidak's multiple comparisons test",0.05,'<',about='marked time bins')])
c('fig6gh-history-correct-over-wrong-late','After stimulus onset, accuracy for the previous stimulus fell more in wrong than in correct trials, so that it was higher in correct trials.',N+'5; Figure 6G and 6H',
 'Although the prediction accuracy for previous stimulus was decreased after stimulus onset, the decrease was more evident in wrong trials, resulting in higher accuracy in correct than in wrong trials',
 'Time course of previous-stimulus decoding (S10), correct against wrong trials in each period, Sidak\'s test per bin. Per condition, the decrease is the mean accuracy before stimulus onset (-700 to -500 ms) minus that after it; the end of the later window is not given, and readings are (a) the Go signal (0 ms), (b) the end of the analysis (200 ms). Reproduced when, in both periods, accuracy falls in both trial types, falls more in wrong trials, and is higher in correct trials with p < 0.05 in at least one bin after onset; partially reproduced when in one period.'+TC,
 [st("two-way ANOVA followed by Sidak's multiple comparisons test",0.05,'<',about='marked time bins')])

class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
body=yaml.dump(dict(schema_version=2,paper='doi:10.7554/elife.54474',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=96)
open(sys.argv[1],'w').write(HEAD+body)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
ids={x['id'] for x in C}; assert len(ids)==len(C)
for x in C: assert set(x.get('depends_on',[]))<=ids
EOF
python3 $TMPDIR/w/gen.py claims/wang-2020.yaml && python tools/claims_check.py claims/wang-2020.yaml paper/10.7554-elife.54474.txt; grep -n -i -E '\brather\b|—' claims/wang-2020.yaml; awk 'length>104' claims/wang-2020.yaml | head; sed -n 125,190p claims/wang-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims are drafted, but my custom YAML indentation made the file unreadable. I'm regenerating it with the default dumper and rechecking.

**Agent calls Bash**

```bash
cd 
sed -i '/^class D(/,/^    def increase_indent/d; s/Dumper=D,/Dumper=yaml.SafeDumper,/' $TMPDIR/w/gen.py
python3 $TMPDIR/w/gen.py claims/wang-2020.yaml && python tools/claims_check.py claims/wang-2020.yaml paper/10.7554-elife.54474.txt; grep -n -i -E '\brather\b|—' claims/wang-2020.yaml; awk 'length>104' claims/wang-2020.yaml | head; grep -n "^  [a-z_]*: ['\"]" claims/wang-2020.yaml | head; sed -n 112,215p claims/wang-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/wang-2020.yaml` with 61 claims, and the checker reports 0 problems (61 quotes and 56 statistical values checked). Nothing was committed.

**Text read:** the version of record (PMC7343391), including the Methods and the legends of all figures and figure supplements. No PDF was supplied, so I saw no figures. The paper links no code. On Dryad I read only the title, abstract and usage notes.

**Counts:** all 61 claims have a quote and a criterion, 37 have statistics, and 7 have expected values. Methods shared by several claims (S1 to S10) are in the opening comment, and the criteria cite them by label.

**Details the paper leaves open, with the readings named**

*Behavior*
- **Trials to reverse choice:** "first 60" counts all trials (Results) or reversing-stimulus trials (Methods); the two passages disagree.
- **Psychometric fit:** the x axis is log SF or SF.
- **Trials per block:** the session's last, unswitched block is counted or not.
- **Right choice bias:** the baseline comes from the same period or whole blocks, and the trials from the matching block type or both.
- **Response latency (Figure 4):** all or correct trials, averaged by mean or median. The ANOVA factors are not stated; I read them as treatment by period.
- **Non-reversing correct rate (Figure 4, figure supplement 3):** all trials pooled, or each period tested apart.
- **Low against high SF performance (Figure 3, figure supplement 3):** the psychometric-fit trials or all trials.

*Models*
- **Cross-validated likelihood:** mean log-likelihood per trial, or its exponential.
- **Decision criterion at session start (all-trial fits):** 0, or the value giving 70% correct.
- **Reinforcement learning model, starting values:** both 0, or set to match the criterion rule. The text is silent, so these readings are mine.
- **Decision criterion curves:** block types aligned by sign or kept apart. For the switching-period ANOVA, the effect judged is treatment or its interaction with trial.

*Neurons*
- **Decoder z-scoring:** over all four conditions, or only the condition decoded.
- **Previous-stimulus decoding after stimulus onset (Figure 6G and 6H):** the window ends at the Go signal or at the end of the analysis.

**Criteria that rest on my own rule:** the paper gives no measure or test for some findings, and those criteria say so. They are parameter recovery, "similar" strategies in the recorded mice, rising choice accuracy, "around" port entry, "mostly" and "most" bins, and the non-reversing stimulus effect.

**Missing from the paper as supplied**
- **Source data files:** these hold the "complete statistics" and were not supplied. Some claims therefore have no p-value, such as the control-mouse, hemisphere and decision criterion results.
- **Figure 2D:** it has no claim, because no sentence says which parameters differ between periods.
- **Hemisphere labels:** three claims need the recorded hemisphere, which the archive's usage notes do not mention.
- **CNO test on firing rates:** the usage notes do not mention these recordings either.

## End of run

12 turns, 5 minutes, $1.85 at API prices, result: success.
