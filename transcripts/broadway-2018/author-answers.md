# broadway-2018 · author-answers · run 52957240955

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat questions/broadway-2018.yaml; git ls-files entries/broadway-2018 paper | head -80; ls; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 11:44:01 UTC 2026
# Question from attempt broadway-2018-01 about the claims file claims/broadway-2018.yaml, asked under
# docs/protocol.md, "Author", step 1.6.
dataset: openneuro:ds003519
paper: doi:10.3758/s13415-018-0584-6
questions:
- claim: fig2b-group-tests-not-significant
  asked: 2026-12-31
  question: M4 of the opening comment says high Ospan is a score of 68 or more, "as the group sizes
    require". The paper prints the median (68) and the group sizes (13 high, 12 low) but not on which
    side a score of 68 falls. Should M4 give the sizes alone, with high as above 68 where the data
    need that to give 13 and 12? The same applies to fig2a-no-drug-difference-by-group and
    fig2b-crossover-means.
  passage: Results, Distractor-filtering versus load, paragraph 4, "median split; Mdn = 68; high span N
    = 13, low span N = 12".
  why: In the data two people score 68. High as 68 or more gives groups of 15 and 10, and high as
    above 68 gives 13 and 12. The attempt used the printed sizes and shows both. With 68 or more,
    fig2b-group-tests-not-significant would be reproduced under reading (a) of O1, where it is now
    not reproduced, and fig2b-crossover-means would be partially reproduced, where it is now
    reproduced.
[... 50 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defaac9e-5748-44e9-8f77-88de1326abfc/tool-results/b1z2nm8h3.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,620p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/broadway-2018.yaml | head -330; wc claims/broadway-2018.yaml; ls -R paper attempts | grep -i -A5 broadway; ls -la paper executed summaries | head -40
```

```
# Claims for Broadway et al. (2018), "Dopamine D2 agonist affects visuospatial working
# memory distractor interference depending on individual differences in baseline working memory
# span", doi:10.3758/s13415-018-0584-6, on OpenNeuro dataset ds003519.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6686845, JATS XML flattened to text), with
# the Method, Results, figure legends and Tables 1 to 4. The text names no supplement of its own. Not
# supplied: the images of Figures 1 to 5 and the reference list. No value was read from a figure;
# every number below is printed in the text, a legend or a table.
# Code: the paper links no code and no data. It names E-Prime and Psychophysics Toolbox for the tasks
# and no statistics software, so no open detail is settled by code.
# Seen of the dataset: the registry's match record (papers/match/openneuro-ds003519.yaml) and its entry
# in targets/openneuro.json, which prints the title, 27 subjects, two sessions and a summary of file
# names. No file of the dataset was opened. No criterion was changed for what was seen.
#
# Data the paper used (Method; Results, Ospan).
# - 30 healthy people took part (12 female); 3 did not complete the study because of adverse reactions
#   to cabergoline; 2 of the other 27 were excluded as low Ospan outliers. Final N = 25 (age 18 to 26,
#   M = 20.56, SD = 2.256, 12 female).
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/broadway-2018/vswm.py entries/broadway-2018/entry.yaml entries/broadway-2018/README.md; grep -rl "broadway-2018" --include=* . --exclude-dir=node_modules --exclude-dir=.git | head -30
```

```
"""Loading and measures for the visuospatial working memory task of OPENNEURO:ds003519.

Reads snapshot 1.1.0 from OpenNeuro into memory (nothing is written to disk). Methods are those of
Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
(claims/broadway-2018.yaml).

What the task's own code (stimuli/McNabb WM/WM.m, in the dataset) fixes and is used here:
- `lptwrite(888, type)`: trigger 1 = Condition 3, 2 = Condition 3+2, 3 = Condition 5.
- `lptwrite(888, 100+in)`: 101 = probe on a target, 100 = probe elsewhere.
- `201` is sent for a correct answer and `200` for an error; nothing is sent without an answer.
- `T=Shuffle([1:150])` orders the trial list (SequenceWM.mat) and the onset jitter (DELAY) alike.
"""
import io

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import stats
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,819p docs/protocol.md
```

```
shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
  read.

  Attempts made before `pilot-18` did not rate their findings. A later review
  rated them from their statements, and its ratings are in each record under
  `findings_review`, apart from the attempt's own fields. A critical rating
  there counts as checked only when the review also checked it against the
  executed notebook's outputs (`confirmed`, with a `note` naming the cell).
- **`provenance`**: who is accountable, and for an agent the harness, model
  and this protocol's version.

If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
`README.md` and the notebook's summary carry this sentence: "A failure to
reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method."

### 6. Hand over for verification
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,600p claims/broadway-2018.yaml
```

```
- ospan-final-sample
  criterion: ANCOVA as in omnibus-condition-drug-ospan with condition limited to 3 and 3+2. Reproduced when
    the three-way interaction has p < .05 and the Condition x Drug interaction has p >= .05; partially
    reproduced when only the three-way interaction holds. The Condition x Drug term is judged with
    z-scored Ospan, reading (b) of O2, which the text states and which the printed F < 1 fits; reading
    (a) is shown. Run under each reading of O1.
- id: load-no-interactions
  statement: For Condition 3 against Condition 5 (load), neither the Condition x Drug nor the Condition x
    Drug x Ospan interaction on K is significant.
  source: Results, Distractor-filtering versus load, paragraph 2
  quote: Here the Condition × Drug interaction was not significant (unlike the omnibus test), F < 1, and
    the Condition × Drug × Ospan interaction was not significant (unlike the omnibus test), F < 1.
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence, judged on the ANCOVA of omnibus-condition-drug-ospan with condition
    limited to 3 and 5. The paper prints F < 1 for both terms and no p. Reproduced when both have p >=
    .05, not reproduced when either has p < .05; F and partial eta squared are given either way. The
    Condition x Drug term is judged with z-scored Ospan, reading (b) of O2, as the text states;
    reading (a) is shown. Run under each reading of O1.
- id: fig2a-no-drug-difference-by-group
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,869p claims/broadway-2018.yaml
```

```
basically unaffected after controlling for K Condition 3 placebo, partial- r (22) = −.542, p =
    .006, and was even substantially increased by controlling for K Condition 3+2 cabergoline, partial-
    r (22) = −.606, p = .002
  statistics:
  - about: Ospan with KΔDD, given K in Condition 3 cabergoline
    test: partial correlation
    statistic: partial r(22) = -.492
    p: 0.015
    n: 25 participants
  - about: Ospan with KΔDD, given K in Condition 3+2 placebo
    test: partial correlation
    statistic: partial r(22) = -.513
    p: 0.01
    n: 25 participants
  - about: Ospan with KΔDD, given K in Condition 3 placebo
    test: partial correlation
    statistic: partial r(22) = -.542
    p: 0.006
    n: 25 participants
  - about: Ospan with KΔDD, given K in Condition 3+2 cabergoline
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/broadway-2018-01.yaml
```

```
schema_version: 3
id: broadway-2018-01
datasets:
- archive: openneuro
  id: ds003519
  version: 1.1.0
  doi: 10.18112/openneuro.ds003519.v1.1.0
  relation: primary
paper: doi:10.3758/s13415-018-0584-6
date: '2026-12-31'
entry: broadway-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/broadway-2018-01.yaml | head -c 29000
```

```
tsv and NSF_Metadata.xlsx,
    which give the opposite order for all 27 people. Assumed because the authors' script BP_AFFECT.m reads
    the drug from that file, and because the six means and standard errors of Table 1 fit it and are exchanged
    between drugs under the other. The files do not show which order is true.
  - The probe's place is not in the events files. It is recovered from the task code's shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
  - Run on 22 people, where the paper has 20.
  - The task code WM.m scores an unanswered target probe as -1 in the hit count, which the Methods do
    not say. This is shown as a variant (`task`) and does not decide.
- claim: table4-fa-in-cabergoline-unique
  outcome: reproduced
  notebook: reproduce_broadway_2018.ipynb
  output: claim:table4-fa-in-cabergoline-unique
  measured:
  - 0.211
  - 0.175
  assumed: true
  notes: Changes in R squared of .211 (F = 8.602, p = .009) and .175 (F = 6.918, p = .016), N = 22, under
    (a), and .201 and .175 with the open trial on a distractor. Under b and c they are significant but
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/broadway-2018/reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    import re
    if re.search(r'(?i)median|group|68|high|low ospan|question|reader',s) : print('=====',i,c['cell_type'],c['metadata'].get('tags'),'\n'+s)
E
```

```
===== 0 markdown None 
# Reproducing Broadway et al. (2018) from ds003519

Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span. *Cognitive, Affective, & Behavioral Neuroscience*. [doi:10.3758/s13415-018-0584-6](https://doi.org/10.3758/s13415-018-0584-6). The claims file was written from the full text in PubMed Central (PMC6686845).

Dataset: [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003519.v1.1.0. The paper cites no version. 1.1.0 is the newest, and it differs from the only other one, 1.0.0, in `CHANGES` and `dataset_description.json` alone (shown below).

What it holds: EEG and trigger codes of the visuospatial working memory task for 27 people in two sessions, the task code with its trial list, and spreadsheets with Ospan. The paper reports behaviour only, so the EEG is not read. Nothing comes from outside the dataset.

How K is scored here: from the trigger codes, by the claims file's methods M1 to M8 and its readings O1 to O5. Two things are not in the events files and are worked out below: which negative probes lay on a distractor, and which session was the drug, on which the dataset's files disagree.

No random numbers are drawn for any result. The random numbers in the search for each session's trial order repeat those of the task code.

All 33 claims of `claims/broadway-2018.yaml` are tested and none is blocked. They are the headings of the sections below.

| Claim | Status |
|---|---|
| ospan-final-sample | tested |
| k-condition-main-effect | tested |
| distractor-decrement | tested |
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/broadway-2018/reproduce_broadway_2018.ipynb'))
print(len(nb['cells']), json.dumps(nb,indent=1,ensure_ascii=False)[:200], open('entries/broadway-2018/reproduce_broadway_2018.ipynb').read()[:300])
for i in (16,17,124,126,127):
    if i<len(nb['cells']): print('=====',i,'\n'+''.join(nb['cells'][i]['source']))
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for i in (52,55,73,76,126):
    for o in nb['cells'][i]['outputs']: print('---',i,''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
tail -c 1500 attempts/broadway-2018-01.yaml; cat executed/broadway-2018/result.json | head -40; git status --short; grep -rn "claims_changed\|claims_sha\|questions/" tools/*.py schemas/* docs/agents/*answers* | head -30; ls docs/agents
```

```
127 {
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Reproducing Broadway et al. (2018) from ds003519\n",
    "\n",
    "Paper: Broadway JM, Fran {
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Reproducing Broadway et al. (2018) from ds003519\n",
    "\n",
    "Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interfe
===== 16 
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-answers.md; grep -n -i "median split\|Mdn" paper/*.txt | cut -c1-1800; git log --oneline -3; git status --short scripts; ls -la scripts; grep -n "decided\[" entries/broadway-2018/*.ipynb; cat summaries/broadway-2018-01.md; grep -rln "broadway-2018" targets papers docs queue questions transcripts 2>/dev/null; sed -n 1,40p questions/$(ls questions | head -1)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import json
p='entries/broadway-2018/reproduce_broadway_2018.ipynb'
raw=open(p).read(); nb=json.loads(raw)
ind=1; tail='\n' if raw.endswith('\n') else ''
assert json.dumps(nb,indent=ind,ensure_ascii=False)+tail==raw
C=nb['cells']
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def sub(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,a); s=s.replace(a,b)
    put(i,s)
put(51,"""### The median split (M4)

The paper gives a median of 68 and groups of 13 (high) and 12 (low) (Results, Distractor-filtering versus load, paragraph 4; Figure 2 legend). It does not print on which side a score of 68 falls. By M4, as a reader amended it on 2026-12-31 after a question from this attempt (`questions/broadway-2018.yaml`), high is 68 or more, or above 68, whichever gives 13 and 12. The other split is a variant that is shown and does not decide. The next cell makes that choice from the group sizes alone.""")
put(52,"""o27, o25 = people.ospan, final.ospan
print("median Ospan: 27 people", o27.median(), "; final 25", o25.median(), "; people at exactly 68:", int((o25 == 68).sum()))
print(f"of the 27: {int((o27 <= 68).sum())} at or below 68, {int((o27 > 68).sum())} above; outliers left out, all below 68: {int((~people.index.isin(final.index) & (o27 < 68)).sum())}")
SPLITS = {"above 68": lambda o: o > 68, "68 or more": lambda o: o >= 68}
sizes = {n: (int(f(o25).sum()), int((~f(o25)).sum())) for n, f in SPLITS.items()}
for n, (h, l) in sizes.items():
    print(f"high = {n}: high N = {h}, low N = {l}   (paper 13 and 12)")
fits = [n for n in SPLITS if sizes[n] == (13, 12)]
assert len(fits) == 1
SPLIT = fits[0]
print("split that decides (M4): high =", SPLIT)
SPLIT_LABEL = {n: "" if n == SPLIT else f"high = {n}, shown only" for n in SPLITS}""")
put(53,"""Only "above 68" gives the paper's 13 and 12, so it decides. The median of 68 is that of all 27 people: 14 score 68 or less, and leaving out the two low outliers makes 12. The median of the final 25 is 69. Both splits are shown wherever groups are used.""")
for i,k in ((55,"fig2a-no-drug-difference-by-group"),(73,"fig2b-crossover-means"),(76,"fig2b-group-tests-not-significant")):
    sub(i,('variant="high = " + s)','variant=SPLIT_LABEL[s])'))
sub(55,('high = {s}:")','high = {s} ({\'decides\' if s == SPLIT else \'shown only\'}):")'))
for i in (73,76): sub(i,('high = {s}:")','high = {s} ({\'decides\' if s == SPLIT else \'shown only\'}):")'))
sub(56,("No paired test is significant under any reading or either split. The smallest p is .061 under (a)","No paired test is significant with groups of 13 and 12, under any reading. The smallest p of the six tests is .061 under (a)"),
 ("well below the paper's .319.","well below the paper's .319. The split with high as 68 or more, which does not decide, finds none either (smallest p .100)."))
sub(74,("With the drug order","With high as 68 or more, which does not decide, no reading has all four means within tolerance. With the drug order"))
sub(77,("The task code's score","With high as 68 or more, which does not decide, no test is significant under (a) (smallest p .051), and at least one is under (b) and (c). The task code's score"))
sub(125,("| fig2b-group-tests-not-significant | not reproduced | yes |","| fig2b-group-tests-not-significant | not reproduced |  |"),
 ("\nAbout the dataset:","""- The median split. The paper does not print on which side a score of 68 falls. The claims file, amended after a question from this attempt, lets the printed group sizes decide, and only high as above 68 gives them. The amendment changed no outcome. The tests within groups no longer rest on an assumption about the split.

About the dataset:"""))
open(p,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+tail)

p='attempts/broadway-2018-01.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""  - Ospan groups are high = above 68 and low = 68 or less, which gives the paper's 13 and 12. The claims
    file's M4 says high is 68 or more 'as the group sizes require', but in the data that gives 15 and
    10. Chosen from the group sizes printed in Results, Distractor-filtering versus load, paragraph 4.
    The outcome is the same under both splits.
""","")
r("""  - Ospan groups are high = above 68 and low = 68 or less, which gives the paper's 13 and 12. The claims
    file's M4 says high is 68 or more 'as the group sizes require', but in the data that gives 15 and
    10. Assumed from the group sizes printed in Results, Distractor-filtering versus load, paragraph 4.
""","",2)
r("""    and .336 and .508 with the task code's score, which fits p > .319 better.
""","""    and .336 and .508 with the task code's score, which fits p > .319 better. A reader answered this attempt's
    question on the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In
    the data that is high as above 68, the split already used, so the numbers and the outcome are unchanged.
    The split is no longer a departure from the claims file, and 68 or more is a variant that does not
    decide.
""")
r("""the crossover is reversed, which would not reproduce the
    claim.
""","""the crossover is reversed, which would not reproduce the
    claim. A reader answered this attempt's question on the median split by amending M4, so that the printed
    sizes of 13 and 12 decide it. In the data that is high as above 68, the split already used, so the
    numbers and the outcome are unchanged. The split is no longer an assumption; the outcome still rests
    on the drug order. High as 68 or more is a variant that does not decide.
""")
r("""  output: claim:fig2b-group-tests-not-significant
  assumed: true
""","""  output: claim:fig2b-group-tests-not-significant
""")
r("""target probes as -1. The drug order changes only signs.
""","""target probes as -1. The drug order changes only signs. A reader answered this attempt's question on
    the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In the data that
    is high as above 68, the split already used, so the numbers and the outcome are unchanged. The outcome
    no longer rests on an assumption, and 68 or more is a variant that does not decide.
""")
i=s.rindex("- kind: paper_inconsistency")
s=s[:i]+"""- kind: methods_unavailable
  about: paper
  statement: On which side of the median split does an Ospan of 68 fall, and whose median is it? The paper
    prints a median of 68 and groups of 13 and 12, and does not say. In the data 68 is the median of all
    27 people, and that of the final 25 is 69. Only high span as above 68 gives 13 and 12; 68 or more
    gives 15 and 10.
  notebook: reproduce_broadway_2018.ipynb
"""+"  output: claim:fig2b-group-tests-not-significant\n"
open(p,'w').write(s)
E
tail -4 attempts/broadway-2018-01.yaml | cat -A | tail -2 | cut -c1-80
python3 $TMPDIR/ed.py && git diff --stat && git diff attempts
```

```
is 69. The printed group sizes, 13 and 12, need high span to mean above 68, 
    say; 68 or more gives 15 and 10.$
 attempts/broadway-2018-01.yaml                     | 38 +++++++++++----------
 .../broadway-2018/reproduce_broadway_2018.ipynb    | 39 +++++++++++++---------
 2 files changed, 44 insertions(+), 33 deletions(-)
diff --git a/attempts/broadway-2018-01.yaml b/attempts/broadway-2018-01.yaml
index 786d7300..057f2bdd 100644
--- a/attempts/broadway-2018-01.yaml
+++ b/attempts/broadway-2018-01.yaml
@@ -175,12 +175,12 @@ outcomes:
     for the high group in Condition 3; with high as 68 or more it is .100 to .129. The printed p > .319
     does not hold for the six tests, even with the task code's score, whose smallest p is .069. Tests
     on K averaged over conditions, reading (b) of the criterion, give p = .441 (low) and .604 (high),
-    and .336 and .508 with the task code's score, which fits p > .319 better.
+    and .336 and .508 with the task code's score, which fits p > .319 better. A reader answered this attempt's
+    question on the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In
+    the data that is high as above 68, the split already used, so the numbers and the outcome are unchanged.
+    The split is no longer a departure from the claims file, and 68 or more is a variant that does not
+    decide.
   deviations:
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/broadway-2018/reproduce_broadway_2018.ipynb'
raw=open(p).read(); nb=json.loads(raw)
nb['cells'][52]['metadata']['tags']=['finding-median-split']
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
p='attempts/broadway-2018-01.yaml'; s=open(p).read()
i=s.rindex("  output: claim:fig2b"); s=s[:i]+"  output: finding-median-split\n"; open(p,'w').write(s)
E
date -u
python tools/entry.py lock entries/broadway-2018 2>&1 | tail -15
python tools/entry.py all entries/broadway-2018 2>&1 | tail -30
python tools/entry.py handover entries/broadway-2018 2>&1 | tail; date -u; git status --short; git diff --stat
```

```
Thu Dec 31 11:45:05 UTC 2026
wrote broadway-2018/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-broadway-2018 in executed/broadway-2018/.venv/share/jupyter/kernels/registry-broadway-2018
0 error(s)
pass  reproduce_broadway_2018.ipynb  (118 s)
wrote executed/broadway-2018/handover
Thu Dec 31 11:47:59 UTC 2026
 M attempts/broadway-2018-01.yaml
 M entries/broadway-2018/reproduce_broadway_2018.ipynb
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
?? scripts
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for i in (52,55,73,76,126):
    print('---',i)
    for o in nb['cells'][i]['outputs']:
        t=''.join(o.get('text',o.get('data',{}).get('text/plain','')))
        print('\n'.join(l for l in t.splitlines() if i!=126 or re.search('fig2|claim  ',l)))
print('errors:',[i for i,c in enumerate(nb['cells']) for o in c.get('outputs',[]) if o['output_type']=='error'])
src=json.load(open('entries/broadway-2018/reproduce_broadway_2018.ipynb'))
print('outputs in source:',sum(bool(c.get('outputs')) for c in src['cells']))
E
grep -c "outcome: reproduced" attempts/broadway-2018-01.yaml; grep -c "outcome: partially" attempts/broadway-2018-01.yaml; grep -c "outcome: not_rep" attempts/broadway-2018-01.yaml
git diff -U0 | grep '^+' | grep -n "—\|rather" ; ls executed/broadway-2018/handover; grep -c "put to a reader" entries/broadway-2018/*.ipynb
```

```
--- 52
median Ospan: 27 people 68.0 ; final 25 69.0 ; people at exactly 68: 2
of the 27: 14 at or below 68, 13 above; outliers left out, all below 68: 2
high = above 68: high N = 13, low N = 12   (paper 13 and 12)
high = 68 or more: high N = 15, low N = 10   (paper 13 and 12)
split that decides (M4): high = above 68
--- 55

p of paired t tests, high = above 68 (decides):
drug order   O1  smallest of six  low 3  low 3+2  low 5  high 3  high 3+2  high 5  low mean K  high mean K
       mat    a            0.061  0.947    0.400  0.379   0.061     0.958   0.941       0.441        0.604
       mat    b            0.054  0.896    0.277  0.401   0.054     0.959   0.737       0.408        0.476
       mat    c            0.057  0.743    0.444  0.474   0.057     0.537   0.990       0.552        0.749
       mat task            0.069  0.859    0.320  0.293   0.069     0.764   0.847       0.336        0.508
       tsv    a            0.061  0.947    0.400  0.379   0.061     0.958   0.941       0.441        0.604
       tsv    b            0.054  0.896    0.277  0.401   0.054     0.959   0.737       0.408        0.476
       tsv    c            0.057  0.743    0.444  0.474   0.057     0.537   0.990       0.552        0.749
       tsv task            0.069  0.859    0.320  0.293   0.069     0.764   0.847       0.336        0.508

p of paired t tests, high = 68 or more (shown only):
[... 75 more lines not kept]
```

**Agent**

There was one question, about the median split. The reader's answer changed none of the outcomes. I re-ran the three affected claims under the amended claims file and updated the notebook and the attempt record. Lock, check (0 errors), the full run (118 s) and handover all passed. Nothing is committed or pushed, and I did not verify my own work.

**Question: on which side of the split does an Ospan of 68 fall?** The claims file had said high Ospan is 68 or more. The paper prints only the median (68) and the group sizes, 13 high and 12 low.

**What the answer changed:** the reader amended M4 so that the printed sizes decide. High is 68 or more, or above 68, whichever gives 13 and 12. The other split is shown but does not decide. The claims' statements, expected values and criteria are the same as before.

**What the data show:** high as above 68 gives 13 and 12, while 68 or more gives 15 and 10. This is the split I had already used, so no number moved. The median of 68 is that of all 27 people. Of the 14 who score 68 or less, two are the excluded outliers, which leaves 12.

| Affected claim | Earlier outcome | Outcome now | What changed |
|---|---|---|---|
| `fig2a-no-drug-difference-by-group` | reproduced | reproduced | The split is no longer listed as a deviation. Smallest p is .061 under reading (a). |
| `fig2b-crossover-means` | reproduced, on an assumption | reproduced, on an assumption | The split is no longer assumed. The outcome still rests on which session was the drug. |
| `fig2b-group-tests-not-significant` | not reproduced, on an assumption | not reproduced | It no longer rests on an assumption. The high group differs between drugs, p = .035 (a), .025 (b) and .007 (c). |

With high as 68 or more, `fig2b-crossover-means` would be partially reproduced. `fig2b-group-tests-not-significant` would be reproduced under reading (a) only. Both results are in the notebook as variants.

**Other edits**
- **Notebook:** it now picks the split from the group sizes in code and labels each table as deciding or shown only. The conclusions and summary are updated to match.
- **Claim notes:** each of the three claims says what the answer changed.
- **Finding on the median:** I changed its kind from `paper_inconsistency` to `methods_unavailable`, because the paper leaves the detail out and does not contradict itself. It is now a question for the paper's authors and points to the cell that shows the counts.

The totals are unchanged: 24 claims reproduced, 3 partially reproduced, 6 not reproduced and none blocked. The handover files for the verifier are in `executed/broadway-2018/handover/`.

## End of run

18 turns, 4 minutes, $1.12 at API prices, result: success.
