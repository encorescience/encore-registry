# gomez-2023 · claims-check · run 51845175731

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/gomez-2023.yaml; cat docs/protocol.md; cat claims/gomez-2023.yaml
```

**Agent calls Bash**

```bash
for f in paper/*.txt; do python tools/claims_check.py claims/gomez-2023.yaml "$f"; done
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt claims/gomez-2023.yaml docs/protocol.md; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/gomez-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gomez, Dooley & Blumberg (2023), eLife 12, e82103, on Dryad 18931zd1w.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
3	# protocol as stated in docs/protocol.md (Reader).
4	#
5	# Text read: the version of record, as PubMed Central JATS XML flattened to
6	# paper/10.7554-elife.82103.txt (PMC9901933), with Results, Methods, all figure legends and the
7	# legends of the figure supplements (Figure 2-S1, 3-S1, 6-S1 and 7-S1). The text names no other
8	# supplement. No PDF or figure image was available, so which bars carry asterisks could not be
9	# read; where the text does not say, the criterion says so.
10	#
11	# Code read: https://github.com/lexjgomez/Gomez_et_al_2023 at commit
12	# 53d289b76363d841590cb78182402175c997887d, the revision the paper archives. It holds
13	# Firing_Rate_by_State, FiringRate_Movement_NoMovement.m, PorportionResponsive, Spindles_by_State
14	# and Dependencies (FiringRates, Keep_Responsive, Keep_ResponsiveArea, lxcorrel.m). The function
15	# Movement_Periods, which finds movement periods, is called but is not in the repository. There is
16	# no code for spindle-burst detection, activation rate, the spindle-burst reshuffles or any of the
17	# urethane experiment. No data file was opened by the reader.
18	#
19	# Data the paper used.
20	# - Experiment 1. Unanesthetized head-fixed Sprague-Dawley rats cycling between sleep and wake,
[... 688 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "Reader|claims file|tolerance|criterion|checks",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
21:- The **verifier** checks the author's work and must not be the author.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
69:### 3. Write the claims file
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
111:   - `criterion`: how the claim will be judged, for any claim that is not
115:     form the denominator, which subset is meant), list in the criterion the
121:     criterion's method (the selection, the measure, the test, windows,
124:     links, and the criterion says which. Search all of them before
130:     is chosen), the criterion names the readings the paper's text allows,
138:     criterion names the test and threshold the paper used. The claim is
144:   - If a criterion turns out unable to decide (two candidates tied), break
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.82103.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln '^checks:' claims/*.yaml | head -3; f=$(grep -ln '^checks:' claims/*.yaml | head -1); sed -n '/^checks:/,$p' "$f" | head -40; mkdir -p $TMPDIR/c; cd $TMPDIR/c && git clone -q https://github.com/lexjgomez/Gomez_et_al_2023 repo && cd repo && git log --oneline | head; find . -type f -not -path './.git/*' | head -60; git checkout -q 53d289b76363d841590cb78182402175c997887d
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and p
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c/repo; for f in README.md Firing_Rate_by_State FiringRate_Movement_NoMovement.m Dependencies/* PorportionResponsive Spindles_by_State; do echo "=== $f"; cat -n "$f"; done
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd0b4f29-d7c3-44f7-80a8-2b53fdc90677/tool-results/bhrwn2w3x.txt

Preview (first 2KB):
=== README.md
     1	# Gomez_et_al_2023
     2	Repository for code used in Gomez et al. 2023: "Activity in developing prefrontal cortex is shaped by sleep and sensory input"
     3	
     4	This repository contains the main scripts for determining firing rate by state (and by periods of movement/no movment), the proportion of responsive neurons within an area, and spindle bursts by state. These codes are meant to be run on the database constructed for "Gomez et al. 2023", which is hosted on Dryad (https://doi.org/10.5061/dryad.18931zd1w). 
=== Firing_Rate_by_State
     1	%% Firing Rate By State 
     2	% Requries the main database for either M1-M2 recordings or M1-mPFC recordings, which will be listed in the variable space as "Database" once imported
     3	
     4	%separate database by age
     5	count8 = 1; count12 = 1;
     6	for k = 1:length(Database)
     7	    age = Database(k).age;
     8	    if age < 10
     9	        p8DB(count8) = Database(k);
    10	        count8 = count8 +1; 
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
try:
    from scipy import stats as s
except Exception as e: print(e); raise SystemExit
t=lambda t,d:round(2*s.t.sf(t,d),5)
f=lambda F,a,b:round(s.f.sf(F,a,b),5)
for n,a,b in [('2b',4.38,7),('2d',3.17,7),('2d',3.17,8),('3c',3.805,7),('pc',3.51,7),('pc',3.51,8),('5b',4.44,7),('5c',3.13,7),('5c',3.13,8),('6b',2.28,7),('6b5.91',5.91,7),('6c',2.53,8),('1.73',1.73,7),('4.06',4.06,7),('5.79',5.79,7),('4.27',4.27,7),('2.16',2.16,7),('11.9',11.9,5),('3.83',3.83,10),('5.01',5.01,10),('3.18',3.18,10),('3.36',3.36,10),('3.36',3.36,5),('1.64',1.64,5),('1.0',1,5)]: print(n,a,b,t(a,b),'d1',round(a/(b+1)**.5,3))
for a,b in[(16.9,7),(16.9,8),(6.83,7),(6.83,8),(5.35,7),(5.35,8),(6.11,7)]:print(a,b,f(a,1,b),'eta',round(a/(a+b),3))
print(87.14/6.75,10.84/5.84, 0.0125, s.t.isf(.0125,7),s.t.isf(.0085,7),s.t.isf(.0085,8))
E
```

```
No module named 'scipy'
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd0b4f29-d7c3-44f7-80a8-2b53fdc90677/tool-results/bhrwn2w3x.txt",
 "offset": 28
}
```

```
28	    22	avgMeans = [];
29	    23	for k = 1:length(thisDB)
30	    24	    cCase = thisDB(k);
31	    25	    Neurons1 = cCase.Neurons1;
32	    26	    Neurons2 = cCase.Neurons2; 
33	    27	    ranges = cCase.ranges;
34	    28	    getRanges = [3]; 
35	    29	    [fRateN1] = FiringRates(Neurons1, ranges, getRanges); 
36	    30	    [fRateN2] = FiringRates(Neurons2, ranges, getRanges);
37	    31	
38	    32	    N1neu = zeros(length(fRateN1),3);
39	    33	    avgN1 = zeros(length(fRateN1),2);
40	    34	    for t = 1:length(fRateN1)
41	    35	        N1neu(t,1) = fRateN1(t).ActiveSleep/(fRateN1(t).ActiveSleep); %normalize by AS firing rate 
42	    36	        N1neu(t,2) = fRateN1(t).ActiveWake/(fRateN1(t).ActiveSleep);
43	    37	        N1neu(t,3) = fRateN1(t).BeQuiet/(fRateN1(t).ActiveSleep);
44	    38	        avgN1(t,1) = fRateN1(t).avgRate;
45	    39	        avgN1(t,2) = fRateN1(t).ActiveSleep;
46	    40	    end 
47	    41	
[... 875 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def sf(t,d,n=200000,U=None):
    # two-sided via x=d/(d+t^2) incomplete beta numeric; substitute theta: T=sqrt(d)tan(th)
    c=math.gamma((d+1)/2)/(math.sqrt(math.pi)*math.gamma(d/2))
    a=math.atan(t/math.sqrt(d)); h=(math.pi/2-a)/n
    return round(2*c*h*sum(math.cos(a+(i+.5)*h)**(d-1) for i in range(n)),5)
for n,a,b in [('2b',4.38,7),('2d',3.17,7),('2d',3.17,8),('3c',3.805,7),('pc',3.51,7),('pc',3.51,8),('5b',4.44,7),('5c',3.13,7),('5c',3.13,8),('6b',2.28,7),('6b5.91',5.91,7),('6c',2.53,8),('1.73',1.73,7),('4.06',4.06,7),('5.79',5.79,7),('4.27',4.27,7),('2.16',2.16,7),('11.9',11.9,5),('3.83',3.83,10),('5.01',5.01,10),('3.18',3.18,10),('3.36',3.36,10),('3.36',3.36,5),('1.64',1.64,5),('1.64',1.64,10),('1.0',1,5)]: print(n,a,b,sf(a,b),'d',round(a/(b+1)**.5,3))
for a,b in[(16.9,7),(16.9,8),(6.83,7),(6.83,8),(5.35,7),(5.35,8),(6.11,7)]:print(a,b,sf(a**.5,b),'eta',round(a/(a+b),3))
print(87.14/6.75,10.84/5.84)
E
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "p_relation" -r tools docs schema* 2>/dev/null | head -20
```

```
2b 4.38 7 0.00323 d 1.549
2d 3.17 7 0.01571 d 1.121
2d 3.17 8 0.01319 d 1.057
3c 3.805 7 0.00667 d 1.345
pc 3.51 7 0.00986 d 1.241
pc 3.51 8 0.00796 d 1.17
5b 4.44 7 0.00301 d 1.57
5c 3.13 7 0.01661 d 1.107
5c 3.13 8 0.01402 d 1.043
6b 2.28 7 0.05664 d 0.806
6b5.91 5.91 7 0.00059 d 2.09
6c 2.53 8 0.03526 d 0.843
1.73 1.73 7 0.12725 d 0.612
4.06 4.06 7 0.00481 d 1.435
5.79 5.79 7 0.00067 d 2.047
4.27 4.27 7 0.0037 d 1.51
2.16 2.16 7 0.06761 d 0.764
11.9 11.9 5 7e-05 d 4.858
3.83 3.83 10 0.00332 d 1.155
5.01 5.01 10 0.00053 d 1.511
[... 14 more lines not kept]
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

[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 295,325p schemas/claims.schema.json; grep -n '"checks"' -A45 schemas/claims.schema.json
cat > $TMPDIR/e.py <<'E'
p='claims/gomez-2023.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""#   urethane (1.0 mg/g; 7 pups, 1 excluded for loss of neural activity) or saline (6 pups), each
#   period followed by 50 stimulations. Sleep and wake were not scored.
""","""#   urethane (1.0 mg/g; 7 pups, 1 excluded for loss of neural activity) or saline (6 pups), each
#   period followed by 50 stimulations. The post-injection recording began at least 10 min after
#   the injection. Sleep and wake were not scored.
""")
r("""#   nearest the schema has. Tolerances on means printed with ± are the paper's SEM.
""","""#   nearest the schema has. Tolerances on means printed with ± are the paper's SEM.
# - The pre- and post-injection periods of Experiment 2 are the two 30 min recordings (Methods,
#   Experiment 2, Experimental design). The paper does not say whether the 50 stimulations that
#   follow each one count as part of it; they are left out, as an assumption.
""")
r("""    for Experiment 1 is not stated. The readings are (a) the whole recording, or (b) the 40 min
    before the stimulations.
""","""    for Experiment 1 is not stated. The readings are (a) the whole recording, or (b) the 40 min
    before the stimulations. How the onset is placed is also open, as the Methods only cite
    Dooley et al., 2020, which is not among the texts read; the time the amplitude first exceeds
    the threshold is used, as an assumption.
""")
r("""responsive units; the Methods say "recorded units"
    after restricting the analysis to responsive units. Judged on responsive units, which all
    three passages support; all recorded units is shown as a variant.
""","""responsive units; the Methods say "recorded units"
    after restricting the analysis to responsive units. Judged on responsive units, which the
    Results and the legend state and the restriction in the Methods supports; all recorded units
    is shown as a variant. The threshold is also given two ways, "more than 30%" in the Methods
    and the Figure 6A legend and "at least 30%" in the Results. The Methods are followed, and at
    least 30% is shown as a variant.
""")
r("""    readings (a) responsive units and (b) all recorded units, as described there.
""","""    readings (a) responsive units and (b) all recorded units, and the threshold the variant of at
    least 30%, as described there.
""")
r("Activation rate, paired t test, threshold (p ≤ 0.017) and variant as in\n","Activation rate, paired t test, threshold (p ≤ 0.017) and variants as in\n")
r("""    t(7) = 1.73 for mPFC, and no p-values.
""","""    t(7) = 1.73 for mPFC, and no p-values.
  depends_on:
  - fig5c-responsive-declines-p12
""")
r("""    units for the 30%. Reproduced when mPFC is significantly lower for both event types;
    partially reproduced when it is for one.
""","""    units for the 30%, and the variant of at least 30%. Reproduced when mPFC is significantly
    lower for both event types; partially reproduced when it is for one.
  depends_on:
  - fig5c-responsive-declines-p12
""")
r("""    least one in each recording set, and M1 has the higher mean in most of the six.
""","""    least one in each recording set, and M1 has the higher mean in most of the six.
  depends_on:
  - fig5c-responsive-declines-p12
""")
r("""  - fig5b-responsive-mpfc-p8
- id: fig6b-activation-similar-p8
""","""  - fig5b-responsive-mpfc-p8
  - fig5c-responsive-declines-p12
- id: fig6b-activation-similar-p8
""")
r("  statement: Limb movement falls by 87.14% after urethane.\n","  statement: Limb movement falls significantly after urethane, by a mean of 87.14%.\n")
r("""    give t = 1.86 for a one-sample test, which favours a paired test of movement before against
    after; both are run.
""","""    give t = 1.86 for a one-sample test, which does not match, so the claim is judged on a paired
    test of movement before against after, as an assumption; the one-sample test is a variant.
""")
r("""both areas that fraction after urethane exceeds""","""both areas that fraction after urethane exceeds""",0) if False else None
r("""    saline; partially reproduced when it does in one area. No test is reported for this. Whether
""","""    saline; partially reproduced when it does in one area. Taking that fraction as the measure is
    this file's choice, as the paper names none. No test is reported for this. Whether
""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, Experiment 2. Added that the post-injection recording began at least 10 min after the injection (Methods, Experiment 2, Experimental design), which the author needs to place the period.
  - Header, conventions. The paper does not say whether the 50 stimulations count in the pre- and post-injection periods. This was not named; the two 30 min recordings without them are now stated as an assumption.
  - fig3c-spindle-state. How spindle-burst onset is placed was not named as open. The Methods only cite Dooley et al., 2020; the first threshold crossing is now stated as an assumption, for use only if bursts must be detected again.
  - fig6b-activation-similar-p8. The criterion said all three passages support responsive units as the denominator, though the Methods say recorded units. Reworded to say what each passage supports.
  - fig6b-activation-similar-p8, fig6b-mpfc-stim-lower-p8, fig6c-activation-similar-p12, fig6c-mpfc-lower-p12. The Results say at least 30% and the Methods and Figure 6A legend more than 30%. The difference was not named; the Methods are followed and the other is a variant.
  - fig5c-m1-most-responsive-p12, fig5-response-after-event, fig6c-activation-similar-p12, fig6c-mpfc-lower-p12. Added depends_on fig5c-responsive-declines-p12, whose P12 responsive units they use.
  - urethane-movement-decrease. The statement left out that the decrease is significant, which the quoted sentence says; added.
  - saline-movement-unchanged. The criterion ran two tests without saying which decides a claim of absence. The paired test now decides, because the printed mean and SEM give t = 1.86 for the one-sample test and the paper prints 1.00.
  - fig7-burst-suppression. The criterion now says that the fraction of ISIs of 10 s or longer is this file's measure, as the paper names none.
  - Open. No PDF or figure image was available, so the asterisks and brackets of Figures 4, 5 and 6 and Figure 6, figure supplement 1 could not be read. Which planned comparison failed, which P8 M1 ANOVA has the interaction and whether all six tests of Figure 5B and of 5C are significant stay as readings.
  - Open. The paper gives no measure or test for continuity-p8-p12, no-shared-input and urethane-abolishes-states, so their criteria name no method.
  - Open. The movement test behind t(5) = 11.90 and t(5) = 1.00 is not named, and the printed means and SEMs do not give these values in a one-sample test.
  - Open. The paper prints t(5) for the ISI tests, but p = 0.007 and D = 1.94 fit 10 degrees of freedom (recomputed); the file's use of 10 stands.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/gomez-2023.yaml paper/10.7554-elife.82103.txt; git status --short; git diff --stat; grep -nP '—|\brather\b' claims/gomez-2023.yaml; awk 'length>101 && !/^  - /' claims/gomez-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**`claims/gomez-2023.yaml` is ready for an attempt (`ready: true`).** Checker result after my edits: `38 claims, 38 quotes, 21 statistical values, 0 problems`.

I read every claim against the paper text and against the authors' code at the archived commit. I also recomputed the p-values and most effect sizes from the printed statistics. No expected value, tolerance, recorded statistic, quote or source needed changing. Each main finding has a claim, and none comes from outside this paper. I did not look at the dataset's data.

**Changes**
- **Header:**
  - The post-injection recording starts at least 10 min after the injection.
  - The paper does not say whether the 50 stimulations count in the pre- and post-injection periods. They are now left out, as a stated assumption.
- **`fig3c-spindle-state`:** the paper does not define how spindle-burst onset is placed. The first threshold crossing is now a stated assumption, needed only if bursts must be detected again.
- **`fig6b-activation-similar-p8`:** the criterion said all three passages support responsive units as the denominator, but the Methods say "recorded units". Reworded.
- **All four activation-rate claims (`fig6b-*`, `fig6c-*`):** the Results say "at least 30%", while the Methods and legend say more than 30%. The Methods are followed, with the other as a variant.
- **`fig5c-m1-most-responsive-p12`, `fig5-response-after-event`, `fig6c-activation-similar-p12`, `fig6c-mpfc-lower-p12`:** added the missing dependency on `fig5c-responsive-declines-p12`.
- **`urethane-movement-decrease`:** the statement now says the decrease is significant, as the paper does.
- **`saline-movement-unchanged`:** two tests were listed with no rule for which decides. The paired test now does, because the printed mean and SEM give t = 1.86 for a one-sample test, not the printed 1.00.
- **`fig7-burst-suppression`:** the criterion now says its measure is the file's own choice, as the paper names none.

**Still open (recorded under `checks`)**
- **Figures:** no PDF or images were available, so significance marks could not be read. This leaves three points as named readings or noted as unnamed by the paper:
  - which planned comparison failed;
  - which P8 M1 ANOVA has the interaction;
  - whether all six tests in Figure 5B, and in 5C, are significant.
- **No method in the paper:** `continuity-p8-p12`, `no-shared-input` and `urethane-abolishes-states` have no measure or test to apply.
- **Movement test:** the paper does not name the test behind t(5) = 11.90 and t(5) = 1.00, and the printed means and SEMs do not give those values in a one-sample test.
- **ISI tests:** the paper prints t(5), but its p and Cohen's D fit 10 degrees of freedom. The file already used 10, and I kept it.

Nothing was committed or pushed.

## End of run

15 turns, 2 minutes, $1.18 at API prices, result: success.
