# martinez-2022 · claims · run 51864313140

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat claims/fouke-2025.yaml | head -c 30000
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls schemas; ls claims | grep -i martinez; ls papers papers/datasets | head -20; cat papers/datasets/martinez-2022.yaml; grep -rl "8kprr4xpv" --include=*.yaml --include=*.json --include=*.md . --exclude-dir=node_modules | head; wc claims/fouke-2025.yaml; head -c 24000 claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; ls docs docs/agents; tail -c 6000 claims/fouke-2025.yaml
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

[... 246 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.74929.txt",
 "limit": 260
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/agents/claims.md"
}
```

```
1	You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.
2	
3	Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.
4	
5	{existing}
6	
7	Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
8	
9	Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.
10	
11	Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).
12	
13	Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.
14	
15	Run every command in the fore
[... 1 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/match/dryad-8kprr4xpv.yaml; grep -n -A25 8kprr4xpv targets/dryad.json | head -60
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
[... 379 more lines not kept]
```

**Agent**

The grep of `targets/dryad.json` also printed part of the dataset's file listing. I'll stop there, leave it out of the claims and mention it in the report. Next is the rest of the paper.

**Agent calls Bash**

```bash
sed -n '253,708p' paper/10.7554-elife.74929.txt | grep -v '^$' | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -o '.\{120\}\(github\|gitlab\|zenodo\|osf.io\|dryad\|source data\|source code\|supplementary file\|matlab\).\{160\}' paper/10.7554-elife.74929.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/gen.py <<'EOF'
import yaml, sys, re
HEAD = '''# Claims for Martinez et al. (2022), eLife, doi:10.7554/elife.74929, "Dorsal striatum coding for the
# timely execution of action sequences", tested on DRYAD:8kprr4xpv.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC9699698, JATS XML flattened), with
# the Methods, Table 1 and the legends of all figure supplements. There was no PDF, so no figure was seen
# and values shown only in a plot are not given as expected values.
#
# Code: the paper links no repository. It says that its analysis code is in the Dryad deposit with the
# data. A reader may not open the dataset's files, so the code was NOT read, and no commit can be named.
# Details called open below are open in the paper's text. The author should look for them in the
# deposited code, which counts as the paper's code (protocol, Reader, step 2).
# The reader saw part of the deposit's file listing by accident, in targets/dryad.json, while looking up
# the dataset's title. No file was opened and nothing below was taken from the listing.
#
# Data the paper used, as it reports them:
# - Male Long-Evans rats, tetrodes in the dorsal striatum, spikes sorted into units, port entries and
#   exits and licks from infrared beams. A trial starts at port entry and ends at port exit. The waiting
#   time runs from the end of the previous trial to port entry.
# - Trial types: timely (waiting time at or above the criterion) and premature (below it), each with an
#   8-lick sequence (8L) or fewer licks (<8L). Timely trials get a 100 ms light cue 200 ms after entry and
#   water with probability 0.5 after the eighth lick. Correct trials are timely 8L trials.
# - Standard 2.5-s task, adults, behaviour and recordings (Table 1: rat, sessions, units): 7, 15, 32;
#   11, 7, 62; 12, 16, 69; 19, 25, 106; 29, 16, 108. Rat 33 adds 2 sessions and 25 units after its switch
#   from the 5-s task.
# - Standard 2.5-s task, adolescents: 21, 19, 79; 25, 18, 166; 26, 13, 307; 45, 10, no units;
#   47, 14, 95; 49, 15, 229.
# - 5-s task, adults: 31, 6, 41; 33, 6, 51; 34, 7, no units.
# - 2.5 to 5 s task, adults: 35, 22, 279; 37, 10, no units; 41, 9, 94.
# - Accelerometer: adults 42 (5 sessions) and 43 (6 sessions), adolescents 47 and 49.
# - Behaviour only, 2.5-s task: adults 16, 17, 601 to 604; adolescents 22, 24, 352 to 355.
# - Units: 867 in adults (402 in the 2.5-s task, 92 in the 5-s task, 373 in the 2.5 to 5 s task) and 876
#   in adolescents.
#
# Places where the paper disagrees with itself, found while reading:
# - Late sessions: after three consecutive sessions with more than 70% correct trials (Results) or after
#   two consecutive days with 80% timely 8-lick trials (Methods).
# - Figure 3 legend: data from five 2.5-s and two 2.5 to 5 s rats (at most 775 units by Table 1). The
#   Results give proportions of all 867 adult units, which include the 5-s task.
# - Figure 4B: F(1, 330) implies 331 port entry neurons, but the legend names the five 2.5-s adults, for
#   which Figure 7M has 124. Figure 7J: F(1, 362) implies 363 adolescent neurons, and Figure 7M has 235.
# - Expected no reward-responsive neurons: 33 in the Results, 31 by the degrees of freedom q(30).
# - Figure 1G: F(1, 14) = 12.59 is printed with p = 3.21e-4; that F gives p of about 0.003.
# - Figure 7D: R2 = 0.067 is printed with F(1, 84) = 170.98; that F gives R2 of about 0.67.
# - Figure 7C: "no interaction" is printed with p = 0.037.
# - Figure 7F and 7G: F(1, 34) implies 36 session pairs; the paper has 20 adolescent and 15 adult pairs.
# - Figure 7, supplement 1C: F(1, 19) = 0.68 is printed with p = 2.12e-7.
# - Figure 7, supplement 4B: p = 6.12e-26 is printed for a Wilcoxon test on 16 pairs, which cannot give
#   a p-value below about 3e-5.
# - Figure 2, supplement 1F: F(1, 24) = 12.05 is printed with p = 0.020; that F gives p of about 0.002.
# Statistics are recorded as printed.
'''
C=[]
def st(about=None,test=None,stat=None,p=None,rel=None,ci=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    if p is not None:d['p']=p
    if rel:d['p_relation']=rel
    if ci:d['ci']={'level':0.95,'low':ci[0],'high':ci[1]}
    if n:d['n']=n
    return d
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
def c(id,statement,source,quote=None,inferred=None,stats=None,expected=None,crit=None,dep=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if expected:d['expected']=expected
    if crit:d['criterion']=crit
    if dep:d['depends_on']=dep
    C.append(d)

# ---------- shared method passages ----------
LATE=("Early sessions run from the first day of training, as many per rat as that rat has late sessions "
 "(Methods, Behavioral training). The start of the late stage is open, as the paper gives two rules, (a) 80% of timely "
 "trials with a complete 8-lick sequence for two consecutive days (Methods, Behavioral training), (b) three consecutive "
 "sessions with more than 70% correct trials (Results, first section, paragraph 2). Run both. Whether the sessions that "
 "meet the rule are themselves late is also open; run both ways. If the dataset labels the stages, its labels are the "
 "first reading. Early and late sessions are paired in order within a rat, a standard choice, as the paper does not "
 "say how it formed pairs. ")
AD="Adult rats with recordings in the standard 2.5-s task (rats 7, 11, 12, 19 and 29 in Table 1). "
YO="Adolescent rats in the standard 2.5-s task (rats 21, 25, 26, 45, 47 and 49 in Table 1). "
A5="Adult rats of the 5-s task (rats 31, 33 and 34 in Table 1), with a criterion time of 5 s. "
CUT="Adult rats of the 2.5 to 5 s task (rats 35, 37 and 41 in Table 1). Trials are premature below 2.5 s of waiting, timely from 2.5 to 5 s and late above 5 s (Methods, Variants of the rewarded task). "
RATE=("Reward rate is not defined in the text. The readings are rewards per minute of session, with the session taken "
 "(a) from its start to its end, (b) from the first port entry to the last port exit. ")
def RM(a,b): return (f"A two-way repeated-measures ANOVA (Methods, Statistical analysis) on session values, with learning stage and {b} "
 f"as within-pair factors. ")
Z=("Peri-event histograms use 80 ms bins and are z-scored with the unit's mean firing rate and SD over the 20 s before "
 "and after port entry (Methods, Neural recording and data analysis). Two details are open. The SD can be (a) over the bins "
 "of the trial-averaged histogram or (b) over the bins of single trials. The trials used to classify a unit can be "
 "(a) correct trials, as Figure 3B shows, or (b) all trials. Run them; (a) and (a) is the main reading. ")
ENTRY="Port entry neurons are those whose mean z-scored rate from -640 to -80 ms before port entry is above 1 (Methods), including those that also respond at port exit (Results). "
EXIT="Port exit neurons are those whose mean z-scored rate from -240 to +320 ms around port exit is above 1 (Methods), including those that also respond at port entry (Results). "
OUT=("Outcome neurons have a mean rate from +160 to +560 ms after the eighth lick that is above 0.5 SD of their mean rate from "
 "-640 to -160 ms before it, and above 2 SD of their mean over the 40-s window centred on port entry (Methods). They are split by whether the rate "
 "from +160 to +560 ms in either non-rewarded condition differs from that in rewarded trials by more than 1.5 SD (Methods). "
 "Open is which condition must pass the first two rules, and how a unit is given to one group. The reading the Results support is that a "
 "reward-responsive unit passes in rewarded trials and is higher there, a no reward-responsive unit passes in timely "
 "unrewarded trials and is higher there than in rewarded ones, and an expected no reward-responsive unit passes in "
 "premature 8-lick trials and not in timely unrewarded ones. The second reading assigns each unit that passes in any condition to the "
 "condition with its highest rate. ")
MISS="A unit without trials in every condition is left out, as the test needs all of them. "
POP=("The population is open. The legend names the five adult rats of the 2.5-s task, and F(1, 330) implies 331 units, more than "
 "the 124 port entry units Figure 7M gives for those rats. The readings are (a) the five rats, (b) those and the rats of the 2.5 to 5 s "
 "task. ")
TRI="Whether the bins hold all trials or only 8-lick trials is open for Figure 4 (the Results speak of 8-lick trials for Figure 7M); run both. "
BINS=("Trials are grouped by waiting time in the ten intervals the Methods list (451 to 1915, 1916 to 2499, 2500 to 3131, 3132 to 3803, "
 "3804 to 4999, 5000 to 6084, 6085 to 8421, 8422 to 12621, 12622 to 22013 and 22014 to 1710755 ms), without trials below 450 ms. ")
ACC=("As the Methods give it (Accelerometer recordings), the three axes are band-pass filtered (0.25 to 6 Hz, fourth-order Butterworth), "
 "their Euclidean norm is cut into 10-sample windows ({ov}), and a window with SD below 3.5 is a no-movement window. "
 "Trials have a waiting time below 5 s, and initiation is sought up to 1.2 s before port entry. Open is how the time is read from "
 "the windows, (a) the end of the last no-movement window before port entry, (b) the start of the first movement window within "
 "the 1.2 s. The unit of the 3.5 threshold is not stated and is taken as the recorded unit. ")
NOJ="The paper gives no test, so the rule here only puts its words into a comparison. "
def anova(ok,extra=""): return ok+extra

# ---------- Figure 1 ----------
R1="Results, Rats learn to make timely action sequences to obtain a water reward, paragraph 2"
R1b="Results, Rats learn to make timely action sequences to obtain a water reward, paragraph 3"
c("fig1e-reward-rate-doubles","Adult rats doubled their reward rate from early to late training in the 2.5-s task.",R1+"; Figure 1E",
 "This was evidenced by a twofold increase in the reward rate in sessions late in training ... compared to early in training",
 stats=[st(test="Wilcoxon matched pairs test",p=6.10e-5,n="15 pairs of early and late sessions from 5 rats")],
 expected=[ex("ratio of late to early mean reward rate",2.0,0.2)],
 crit=AD+LATE+RATE+"A Wilcoxon matched-pairs test on early against late (Methods, Statistical analysis). Reproduced when late is higher at p < 0.05 and the ratio of the means is within tolerance. Partially reproduced when only the test holds.")
for pid,pan,nm,what,s in [("fig1f-trial-duration","1F","trial duration","port entry to port exit (Methods, trials end when the head leaves the nose-poke)",[st("learning stage","two-way repeated-measures ANOVA","F(1, 14) = 19.85",5.43e-4,n="15 session pairs, 5 rats"),st("rewarded against unrewarded trials","two-way repeated-measures ANOVA","F(1, 14) = 19.91",5.37e-4,n="15 session pairs, 5 rats")]),
 ("fig1g-first-lick-latency","1G","latency to the first lick","port entry to the first lick",[st("learning stage","two-way repeated-measures ANOVA","F(1, 14) = 12.59",3.21e-4,n="15 session pairs, 5 rats")]),
 ("fig1h-sequence-time","1H","time to complete the 8-lick sequence","the first to the eighth lick",[st("learning stage","two-way repeated-measures ANOVA","F(1, 14) = 18.33",7.60e-4,n="15 session pairs, 5 rats")])]:
    c(pid,f"In adult rats the {nm} of correct trials fell with training, for both rewarded and unrewarded trials.",R1+"; Figure "+pan,
     "Performance in 8-lick trials became faster with training ... diminished with training for both rewarded and unrewarded timely trials (significant effect of learning stage, non-significant interaction, two-way Repeated Measures ANOVAs)",
     stats=s,crit=AD+LATE+f"The measure is the session mean of the time from {what}, over timely 8-lick trials, rewarded and unrewarded apart. The paper does not say whether a session's value is a mean or a median; run both. "+RM(0,"outcome")+"Reproduced when the effect of learning stage has p < 0.05 with late below early and the interaction has p >= 0.05. Partially reproduced when the stage effect holds and the interaction is significant.")

# ---------- Figure 2 ----------
c("fig2a-premature-lowers-reward","Across sessions of adult rats, the more premature trials, the lower the reward rate.",R1b+"; Figure 2A",
 "Premature nose-poke entries delayed the opportunity to get the reward as evidenced by a negative correlation between the relative number of premature trials and reward rate across sessions",
 stats=[st(test="linear regression, slope against zero",stat="F(1, 60) = 5.96, R2 = 0.090",p=0.018,n="62 sessions from 5 rats")],
 expected=[ex("regression slope",-0.023,0.0023,"reward rate per percent premature trials"),ex("R2",0.090,0.009)],
 crit=AD+RATE+"Linear regression (Methods, Statistical analysis) of session reward rate on the percentage of all trials that are premature. The paper used 62 sessions and Table 1 lists 79 for these rats; which were left out is open, so use (a) all sessions, (b) early, intermediate and late sessions as the dataset labels them. Reproduced when the slope is negative at p < 0.05 and both values are within tolerance. Partially reproduced when only the sign and the test hold.")
c("fig2-premature-share-falls","In adult rats premature trials fell from more than 30% of all trials at the start of training to about 15% at the end.",R1b,
 "Premature trials diminished with training from >30% of all trials at the beginning of training to ~15% at the end of training",
 expected=[ex("premature share of all trials, late",15,1.5,"%")],
 crit=AD+LATE+"The share of premature trials (waiting time below 2.5 s) among all trials, as the mean over sessions. Reproduced when the early share is above 30% and the late one is within tolerance. Partially reproduced when the share falls and one of the two values does not match.")
c("fig2b-premature-8lick-share-rises","In adult rats the share of premature trials that hold an 8-lick sequence rose from 40% to 70% with training, in parallel with the rise among timely trials.",R1b+"; Figure 2B",
 "premature trials followed by an 8-lick sequence rose from 40% to 70% of all premature trials with training, paralleling the relative increase of 8-lick sequences observed in timely trials",
 stats=[st("learning stage","two-way repeated-measures ANOVA","F(1, 14) = 32.87",5.20e-5,n="15 session pairs, 5 rats"),st("trial timing","two-way repeated-measures ANOVA","F(1, 14) = 121.74",2.73e-8,n="15 session pairs, 5 rats")],
 expected=[ex("premature trials with 8 licks, early",40,4,"%"),ex("premature trials with 8 licks, late",70,7,"%")],
 crit=AD+LATE+"The session percentage of premature, and of timely, trials with an 8-lick sequence. "+RM(0,"trial timing")+"Reproduced when the stage effect has p < 0.05 with late higher, the interaction has p >= 0.05, and both values are within tolerance. Partially reproduced when the stage effect holds and another part does not.")
for pid,pan,nm,what,F,p in [("fig2c-sequence-time","2C","time to complete the 8-lick sequence","time from the first to the eighth lick","15.63",0.001),("fig2d-first-lick-latency","2D","latency to the first lick","time from port entry to the first lick","14.30",0.002),("fig2e-lick-interval-variation","2E","coefficient of variation of the inter-lick intervals","SD over mean of the seven intervals between the first eight licks","6.78",0.021)]:
    c(pid,f"In adult rats the {nm} fell with training alike in premature and timely 8-lick trials, with no effect of trial type.",R1b+"; Figure "+pan,
     "time to complete the 8-lick sequence ... latency to the first lick of the sequence ... and variation coefficient of the inter-lick intervals ... diminished with training both for timely and premature trials ( Figure 2C–E ; significant effect of learning stage, no effect of trial type, no interaction, two-way RM ANOVA)",
     stats=[st("learning stage","two-way repeated-measures ANOVA",f"F(1, 14) = {F}",p,n="15 session pairs, 5 rats")],
     crit=AD+LATE+f"The session mean of the {what}, over 8-lick trials, premature and timely apart. "+("Whether the variation is taken per trial and then averaged, or over all of a session's intervals, is open; run both. " if pan=="2E" else "")+RM(0,"trial timing")+"Reproduced when the stage effect has p < 0.05 with late lower, and the effect of trial type and the interaction both have p >= 0.05. Partially reproduced when the stage effect holds and one of the others is significant.")
c("fig2f-premature-8lick-tracks-reward","Across sessions of adult rats, the percentage of premature trials that hold an 8-lick sequence correlates positively with reward rate.",R1b+"; Figure 2F",
 "there was a significant positive correlation between the percentage of premature trials followed by an 8-lick sequence and reward rate",
 stats=[st(test="linear regression, slope against zero",stat="F(1, 60) = 54.98, R2 = 0.478",p=1.03e-9,n="62 sessions from 5 rats")],
 expected=[ex("regression slope",0.024,0.0024,"reward rate per percent"),ex("R2",0.478,0.048)],
 crit=AD+RATE+"Linear regression (Methods, Statistical analysis) of session reward rate on the percentage of premature trials with 8 licks, on the same sessions as fig2a-premature-lowers-reward, under the same readings. Reproduced when the slope is positive at p < 0.05 and both values are within tolerance. Partially reproduced when only the sign and the test hold.")
RT="Results, Rats learn to make timely action sequences to obtain a water reward, paragraph 4"
HIST="Histograms of waiting time use 100-ms bins, a 4-bin smoothing span and a peak set to 1 (Methods, Behavioral analysis). "
c("fig2gh-initiation-peaks-at-criterion","In adult rats the probability that a trial holds an 8-lick sequence rises sharply at the end of the 2.5 s interval, peaks just after it, and then falls gradually.",RT+"; Figure 2G and 2H",
 "The probability of a trial including an 8-lick sequence sharply increased at the end of the 2.5 s waiting interval, peaked immediately after its finalization, and then diminished gradually",
 crit=AD+LATE+HIST+"The sentence can mean (a) the frequency distribution of the waiting times of 8-lick trials, the main curve, or (b) the percentage of trials with 8 licks per bin, the inset. "+NOJ+"\"Immediately after\" is read as within 1 s, a choice of this file. Reproduced for late sessions when, under one reading, the curve's peak lies between 2.5 and 3.5 s, its mean over 2.5 to 3.5 s is above that over 1.5 to 2.5 s, and its mean over 5 to 7.5 s is below that over 2.5 to 5 s.")
c("fig2i-quick-switch","Rats trained with a 5-s waiting interval quickly moved their trial initiations to a shorter interval when the criterion became 2.5 s.",RT+"; Figure 2I",
 "rats trained with the long waiting interval (5 s) quickly learned to adjust trial initiations to a shorter waiting interval (2.5 s)",
 crit="The rats switched from the 5-s to the 2.5-s task (two rats by the Methods, Variants of the rewarded task; Table 1 lists only rat 33). The last sessions with 5 s are compared with the two sessions after the switch (Figure 2 legend). "+HIST+"How many 5-s sessions the figure uses is open; use (a) the last one, (b) all late ones. "+NOJ+"Reproduced when the peak of the distribution for 8-lick trials moves to a shorter waiting time after the switch and lies nearer 2.5 s than 5 s. Partially reproduced when it moves and stays nearer 5 s.")
S21="Figure 2, figure supplement 1"
c("figs2-1a-reward-rate-5s","Rats trained with a 5-s waiting time raised their reward rate with training.",S21+"A",
 "Reward rates for each training stage of rats trained with a 5-s waiting time requirement Wilcoxon matched pairs signed-rank test",
 stats=[st(test="Wilcoxon matched-pairs signed-rank test",p=7.80e-3,n="9 session pairs from 3 rats")],
 crit=A5+LATE+RATE+"Reproduced when a Wilcoxon matched-pairs signed-rank test (legend) has p < 0.05 with late higher.")
c("figs2-1b-8lick-share-5s","In the 5-s task timely trials hold 8-lick sequences more often than premature ones, and training changes the two types differently.",S21+"B",
 "Proportion of trials followed by 8-lick sequences at early and late learning stages. Two-way RM ANOVA: Training stage",
 stats=[st("training stage","two-way repeated-measures ANOVA","F(1, 8) = 5.119",0.053,n="9 session pairs"),st("trial type","two-way repeated-measures ANOVA","F(1, 8) = 198.63",6.24e-7,n="9 session pairs"),st("interaction","two-way repeated-measures ANOVA","F(1, 8) = 8.52",0.019,n="9 session pairs")],
 crit=A5+LATE+RM(0,"trial timing")+"Reproduced when trial type has p < 0.05 with timely higher and the interaction has p < 0.05. Partially reproduced when only the effect of trial type holds.")
c("figs2-1cde-no-difference-5s","In the 5-s task the paired tests of 8-lick sequence time, first-lick latency and inter-lick interval variation are not significant.",S21+"C to 2E of the supplement",
 "( C ) Time to complete the 8-lick sequence, Paired t -test, t (8) = 0.67. ( D ) Latency to first lick for prematurely and timely initiated trials, at early and late learning stages, Paired t -test, t (8) = 0.42, p = 0.683. ( E ) Coefficient of variation",
 stats=[st("latency to first lick","paired t-test","t(8) = 0.42",0.683,n="9 sessions"),st("coefficient of variation of inter-lick intervals","paired t-test","t(8) = 0.13",0.896,n="9 sessions")],
 crit=A5+LATE+"A claim of absence, judged on paired t-tests (legend). What is paired is open, since the legend names both trial types and both stages, (a) premature against timely 8-lick trials in late sessions, (b) early against late sessions. Reading (a) is the main one, as the paper uses the panels to compare the two trial types. Reproduced when all three tests have p >= 0.05, partially when one or two do.")
c("figs2-1fg-regressions-5s","In the 5-s task reward rate falls with the share of premature trials and rises with the share of premature trials that hold an 8-lick sequence.",S21+"F and 1G of the supplement",
 "Correlation between prematurely initiated trials and reward rate, Linear regression ... Slope significantly different from zero",
 stats=[st("all premature trials","linear regression","F(1, 24) = 12.05, R2 = 0.334",0.020,n="26 sessions from 3 rats"),st("premature trials with 8 licks","linear regression","F(1, 24) = 6.30, R2 = 0.208",0.019,n="26 sessions from 3 rats")],
 expected=[ex("slope on percent premature trials",-0.02755,0.0028),ex("slope on percent of premature trials with 8 licks",0.01321,0.0013)],
 crit=A5+RATE+"Linear regressions as in Figure 2A and 2F. The paper used 26 sessions and Table 1 lists 19 with these rats in the 5-s task, so the sessions are open; use all the dataset has. Reproduced when both slopes have the stated sign at p < 0.05 and are within tolerance. Partially reproduced when the signs and tests hold, or one regression does.")
S22="Figure 2, figure supplement 2"
c("figs2-2cde-similar-licking-cutoff","In the 2.5 to 5 s task the first-lick latency, the 8-lick sequence time and the inter-lick interval variation do not differ between premature, timely and late trials.",S22+"C to E",
 "( C ) Latency to first lick for prematurely, timely and late initiated trials, one-way RM ANOVA NS ... ( D ) Time to complete the 8-lick sequence for the different types of trials, one-way RM ANOVA ... ( E ) Variation coefficient of the 8-lick sequence inter-lick intervals for the different types of trials, one-way RM ANOVA NS",
 stats=[st("latency to first lick","one-way repeated-measures ANOVA","F(1.21, 24.21) = 3.36",0.072,n="21 sessions, from the degrees of freedom"),st("8-lick sequence time","one-way repeated-measures ANOVA","F(1.29, 25.87) = 0.45",0.559,n="21 sessions, from the degrees of freedom"),st("coefficient of variation","one-way repeated-measures ANOVA",None,0.6407)],
 crit=CUT+"A claim of absence, judged on one-way repeated-measures ANOVAs over session means of 8-lick trials with the Greenhouse-Geisser correction (the fractional degrees of freedom show one). Sessions are the late ones (Figure 4I legend, 21 late sessions); how late is set for this task is open, and the Methods rule of 80% timely 8-lick trials on two days is used, or the dataset's labels. Reproduced when all three have p >= 0.05, partially when one or two do.")
c("figs2-2fg-learn-upper-limit","Over training with the 2.5 to 5 s window, the share of 8-lick trials started within the window changes between sessions 3 and 4 and sessions 6 and 7; with the plain 2.5-s task it does not.",S22+"F and G",
 "Inset: area below the curve calculated between 2.5 and 5 s for sessions 3 and 4 versus sessions 6 and 7, Mann–Whitney test, NS, p = 0.8857 ... Inset: area below the curve calculated between 2.5 and 5 s for sessions 3 and 4 versus sessions 6 and 7, Mann–Whitney test *p = 0.024",
 stats=[st("2.5-s task","Mann-Whitney test",None,0.8857),st("2.5 to 5 s task","Mann-Whitney test",None,0.024)],
 crit=CUT+"The comparison group is trained with the 2.5-s task; which rats is open, (a) the five adults with recordings, (b) all adults of that task. "+HIST+"The area under each session's normalized curve for 8-lick trials between 2.5 and 5 s, sessions 3 and 4 against 6 and 7 (legend). Whether session numbers start at the shaping sessions or at the first session with the 5-s limit is open; run both. Reproduced when a Mann-Whitney test has p < 0.05 for the 2.5 to 5 s task and p >= 0.05 for the 2.5-s task. Partially reproduced when only the first holds. The direction of the change is not stated in the text and is reported.")

# ---------- Figure 3 ----------
R3="Results, Task-sensitive striatal activity concentrates at the boundaries of the learned behavioral response, paragraph 1"
U3="The units are open. The Results divide by all 867 adult units; the Figure 3 legend names the five rats of the 2.5-s task and two of the 2.5 to 5 s task. Run (a) all adult units, (b) the legend's. "
c("fig3c-boundary-neurons","About half of the striatal units of adult rats (473 of 867) fire above baseline before port entry, at port exit, or at both.",R3+"; Figure 3C to 3F",
 "~50% of the recorded units (473 out of 867) showed higher activity (>1 SD over baseline) preceding port entry (‘anticipatory activity’; 19%, Figure 3D ), at the time of port exit (18%, Figure 3E ) or both before port entry and at port exit (12%, Figure 3F )",
 expected=[ex("units with entry or exit activity",54.6,5.5,"%"),ex("port entry only",19,1.9,"%"),ex("port exit only",18,1.8,"%"),ex("both",12,1.2,"%")],
 crit=U3+Z+ENTRY+EXIT+"The first expected value is 473/867; the printed classes add to 49%. Reproduced when all four values are within tolerance under one reading. Partially reproduced when the total is within 45 to 60% and a class is not within tolerance; that range spans the paper's \"~50%\" and its 473/867, widened by 10%.")
c("fig3df-low-during-sequence","On average, neurons active at port entry, port exit or both fire below baseline while the learned action sequence is executed.",R3+"; Figure 3D to 3F",
 "On average, these neurons showed lower than baseline firing rates during the execution of the learned action sequence",
 crit=U3+Z+"The window is open. The Methods give 400 to 1520 ms after port entry for activity during the lick sequence, used here; the time from first to eighth lick is the variant. Baseline is the unit's mean over the 40 s window, z = 0. "+NOJ+"Reproduced when the population mean z-scored rate in the window is below 0 in each of the three classes, partially when in one or two.",dep=["fig3c-boundary-neurons"])
c("fig3g-inside-port-neurons","A further 12% of adult units (108) are most active while the animal is inside the port.",R3+"; Figure 3G",
 "There were also neurons ( n = 108, 12% of all recorded neurons) showing higher activity when the animal was inside the port than during the waiting period or at the initiation and finalization of the action sequence",
 expected=[ex("inside port units",12,1.2,"%")],
 crit=U3+Z+"Inside port units have a mean z-scored rate from 400 to 1520 ms after port entry above 1 (Methods). Whether units that also pass the entry or exit rule are left out is open; the main reading leaves them out, as the paper counts these neurons apart, and the variant keeps them.")
c("figs3-1a-tonic-neurons","Of the adult units classed as not task responsive, 82 fire tonically through the waiting period whatever its length.",R3+"; Figure 3, figure supplement 1A",
 "82 neurons classified as non-task responsive were tonically active during the waiting period regardless of the waited time",
 expected=[ex("tonically active units",82,8.2,"units")],
 crit=U3+Z+"Tonic units have a mean rate over the whole waiting period, whatever its duration, above 1 SD of their mean in the 40 s window centred on port entry (Methods), and pass none of the entry, exit or inside port rules. How trials of different length are combined is open, (a) one mean over all waiting time, (b) above 1 SD in each waiting time interval of the Methods.")
c("figs3-1b-types-emerge-early","All main types of task-related activity are already present early in training.",R3+"; Figure 3, figure supplement 1B",
 "All main types of task-related activity emerged early during training",
 crit=AD+LATE+Z+"Units are classed as in fig3c-boundary-neurons and fig3g-inside-port-neurons, in early and in late sessions. "+NOJ+"Reproduced when each of the four classes (entry, exit, both, inside port) holds at least one unit in early sessions; the proportions per stage are reported.",dep=["fig3c-boundary-neurons","fig3g-inside-port-neurons"])

# ---------- Figure 4 ----------
R4="Results, Waiting time modulates anticipatory activity, paragraph 1"
R4b="Results, Waiting time modulates anticipatory activity, paragraph 2"
c("fig4b-entry-activity-timely-higher","In adult rats the activity of port entry neurons before trial initiation is higher for timely than for premature trials, whether or not an 8-lick sequence follows.",R4+"; Figure 4A and 4B",
 "the average firing rate modulation anticipating trial initiation was higher for timely than for premature trials irrespective of the upcoming action including the 8-lick sequence or not",
 stats=[st("trial initiation timing","two-way repeated-measures ANOVA","F(1, 330) = 30.84",7.01e-8,n="331 neurons, from the degrees of freedom"),st("action sequence structure","two-way repeated-measures ANOVA","F(1, 330) = 0.089",0.765),st("interaction","two-way repeated-measures ANOVA","F(1, 330) = 9.64e-5",0.992)],
 crit=POP+Z+ENTRY+"For each neuron the mean z-scored rate from -640 to -80 ms before port entry (Figure 4B legend) in premature and timely trials, with 8 licks or fewer. "+MISS+"A two-way repeated-measures ANOVA over neurons, timing by sequence. Reproduced when timing has p < 0.05 with timely higher, and sequence and interaction have p >= 0.05. Partially reproduced when the timing effect holds and one of the others is significant.")
c("fig4a-anticipatory-time-course","The anticipatory activity begins about 1 s before port entry and peaks about 0.5 s before it, in premature and timely trials alike.",R4+"; Figure 4A",
 "On average, this activity began 1 s before and peaked 0.5 s before the animal crossed the infrared beam located at port entry, both in premature and timely trials",
 expected=[ex("time of peak before port entry, premature and timely",0.5,0.08,"s"),ex("onset before port entry, premature and timely",1.0,0.16,"s")],
 crit=POP+Z+ENTRY+"The population mean histogram for premature and for timely trials. Tolerances are one 80 ms bin for the peak and two for the onset, as the histogram resolves no finer. The onset rule is open, (a) the first bin of the run up to the peak that is above the unit mean, z = 0, (b) the first above half the peak. Reproduced when peak and onset match for both trial types, partially when the peak does.",dep=["fig4b-entry-activity-timely-higher"])
c("fig4c-movement-start-same","In adult rats the time from movement start to port entry does not differ between premature and timely 8-lick trials.",R4+"; Figure 4C",
 "The accelerometer recordings did not show differences in movement initiation time between premature and timely 8-lick trials",
 stats=[st(test="paired t-test",stat="t(8) = 0.636",p=0.543,n="9 sessions from 2 rats")],
 expected=[ex("movement start before port entry, premature",0.357,0.0357,"s"),ex("movement start before port entry, timely",0.382,0.0382,"s")],
 crit="Adult rats with an accelerometer (rats 42 and 43 in Table 1). "+ACC.format(ov="80% overlap in adults")+"A claim of absence, judged on a paired t-test over session means, premature against timely 8-lick trials. Table 1 lists 11 sessions and the paper used nine; which is open, so use all that can be aligned. Reproduced when p >= 0.05. The match to the two expected means is reported and does not decide the outcome.")
c("fig4de-activity-steps-at-criterion","In adult rats anticipatory activity rises steeply as the time waited reaches the 2.5 s criterion and then levels off.",R4b+"; Figure 4D and 4E",
 "we plotted its amplitude at increasing waiting times observing that it increased with a steep slope as time waited reached the learned waiting interval and then plateaued",
 crit=AD+Z+ENTRY+BINS+TRI+"The measure is the mean z-scored rate from -640 to -80 ms before port entry. "+NOJ+"Reproduced when the population mean of every interval from 2500 ms on is above that of both intervals below 2500 ms, and the range among the intervals from 3132 ms on is smaller than the rise from the first interval to their mean. Partially reproduced when the mean over the intervals above 2500 ms is higher than below and another part fails.")
c("figs4-1-step-in-5s-task","Anticipatory activity is also modulated by waiting time in rats trained with a 5-s interval.",R4b+"; Figure 4, figure supplement 1",
 "Similar results were obtained in rats trained with a longer waiting interval",
 crit="Units of the 5-s task (rats 31 and 33 in Table 1). "+Z+ENTRY+TRI+"The mean z-scored rate from -640 to -80 ms before port entry (supplement legend), per waiting time group. The text gives no intervals for this task; the readings are (a) the ten intervals of the Methods, (b) the same with bounds doubled to match a 5-s criterion. "+NOJ+"Reproduced when the mean over intervals that start at or after 5 s is above the mean over intervals that end before 5 s, by a paired comparison over neurons (Wilcoxon signed-rank, a standard choice) at p < 0.05.")
c("fig4f-no-effect-of-next-wait","Anticipatory activity is not modulated by the time waited before the following trial.",R4b+"; Figure 4F",
 "there was no modulation of this neuronal activity by time waited in the following trial",
 crit=AD+Z+ENTRY+BINS.replace("grouped by waiting time","grouped by the waiting time of the next trial")+TRI+"The measure is the mean z-scored rate from -640 to -80 ms before port entry. A claim of absence for which the paper names no test. The test is therefore open; the paper's test for one factor over neurons, the one-way repeated-measures ANOVA (Methods, Statistical analysis), is used across the ten intervals. Reproduced when it has p >= 0.05. The range over intervals is reported beside that of fig4de-activity-steps-at-criterion.",dep=["fig4de-activity-steps-at-criterion"])
c("fig4g-exit-no-effect-of-wait","Activity at port exit is not modulated by the time waited before the trial.",R4b+"; Figure 4G",
 "there was no modulation of this neuronal activity by time waited in the following trial ( Figure 4F ), nor of port exit-related activity by the previous waiting time",
 crit=AD+Z+EXIT+BINS+TRI+"The measure is the mean z-scored rate from -240 to +320 ms around port exit. A claim of absence for which the paper names no test. The test is therefore open; the one-way repeated-measures ANOVA over neurons (Methods, Statistical analysis) is used across the ten intervals. Reproduced when it has p >= 0.05. The range over intervals is reported beside that of fig4de-activity-steps-at-criterion.")
c("fig4i-fewer-late-trials","In the 2.5 to 5 s task late trials are followed by an 8-lick sequence less often than timely trials after training.",R4b+"; Figure 4I",
 "as evidenced by a reduced number of late trials with training",
 stats=[st("late against timely trials","Tukey post hoc test","q(20) = 10.64",1.10e-9,n="21 late sessions"),st("trial type","one-way repeated-measures ANOVA","F(1.70, 34.05) = 33.07",1.81e-6,n="21 late sessions")],
 crit=CUT+"Late sessions, by the dataset's labels or, where it has none, the Methods rule of 80% timely 8-lick trials on two consecutive days. The measure is open, (a) the percentage of each type's trials that hold an 8-lick sequence, as the legend says, (b) each type's share of all 8-lick trials, as \"reduced number\" suggests. One-way repeated-measures ANOVA over sessions with Tukey's test. Reproduced when, under one reading, the ANOVA has p < 0.05 and late is below timely at p < 0.05.")
c("fig4j-activity-falls-after-cutoff","In the 2.5 to 5 s task anticipatory activity rises steeply at 2.5 s and falls again once the 5-s cutoff has passed.",R4b+"; Figure 4J",
 "The firing rate modulation preceding trial initiation increased with a steep slope at 2.5 s, but instead of plateauing, it decreased after surpassing the 5-s cutoff time",
 crit="Units of the 2.5 to 5 s task (rats 35 and 41 in Table 1). "+Z+ENTRY+BINS+TRI+"The measure is the mean z-scored rate from -640 to -80 ms before port entry. The legend does not list intervals for this task; the Methods' ten have edges at 2500 and 5000 ms and are used. "+NOJ+"Reproduced when the population mean over the intervals from 2500 to 4999 ms is above that over the intervals below 2500 ms and above that over the intervals from 5000 ms on, each by a paired comparison over neurons (Wilcoxon signed-rank, a standard choice) at p < 0.05. Partially reproduced when one of the two holds.")
c("fig4k-task-by-wait-interaction","The effect of waiting time on anticipatory activity depends on the task, with and without the 5-s cutoff.",R4b+"; Figure 4K",
 "A comparison of the effects of waiting time on anticipatory activity in the tasks with and without the 5-s cutoff yielded a significant interaction in a two-way RM ANOVA",
 stats=[st("task","two-way repeated-measures ANOVA","F(1, 334) = 4.54",0.034,n="336 neurons, from the degrees of freedom"),st("trials","two-way repeated-measures ANOVA","F(1.96, 656.34) = 67.73",1.01e-15),st("interaction","two-way repeated-measures ANOVA","F(2, 668) = 29.27",6.53e-13)],
 crit="Port entry neurons of the 2.5-s task (adults) and of the 2.5 to 5 s task. "+Z+ENTRY+TRI+"Three waiting time groups, below 2.5 s, 2.5 to 5 s and above 5 s (Figure 4H legend and the degrees of freedom), without trials below 450 ms. The measure is the mean z-scored rate from -640 to -80 ms, relative to the mean rate of timely trials (Figure 4K legend). Relative can mean (a) minus or (b) divided by the timely mean, per neuron or per task; run each. An ANOVA with task between and trial group within neurons. "+MISS+"Reproduced when the interaction has p < 0.05 and late minus timely is lower in the task with the cutoff.",dep=["fig4j-activity-falls-after-cutoff"])

# ---------- Figure 5 ----------
R5="Results, Trial initiation timing modulates striatal activity at predicted outcome time, paragraph 1"
R5b="Results, Trial initiation timing modulates striatal activity at predicted outcome time, paragraph 2"
P5="Units of adult rats. The Figure 5 legend names the five rats of the 2.5-s task and two of the 2.5 to 5 s task, and the Results divide by all 867; run both. "
c("figs5-1-cue-neurons","A small group of units (27, 3% of the total) responds at the time of the visual cue and is less active in premature trials, which have no cue.",R5+"; Figure 5, figure supplement 1",
 "a small population of neurons whose activity was modulated at the time of the visual cue ( n = 27, 3% of all recorded neurons) showed lower activity during premature trials, when the visual cue was not presented",
 stats=[st("trial condition","one-way repeated-measures ANOVA","F(1.75, 45.49) = 17.80",5.00e-6,n="27 neurons"),st("premature against rewarded","Tukey post hoc test","q(26) = 6.64",2.15e-4,n="27 neurons"),st("premature against unrewarded","Tukey post hoc test","q(26) = 6.79",1.62e-4,n="27 neurons")],
 expected=[ex("cue units",27,2.7,"units")],
 crit=P5+Z+"Cue units have a mean z-scored rate from +160 to +400 ms after port entry above 2 (Methods). The measure is that mean in timely rewarded, timely unrewarded and premature trials. One-way repeated-measures ANOVA with Tukey's test. Reproduced when the ANOVA and both comparisons with premature have p < 0.05 with premature lower, and the count is within tolerance. Partially reproduced when the tests hold and the count does not.")
c("fig5b-lick-neurons-no-timing-effect","Units active during licking are not modulated by when the trial was started, and respond with similar amplitude at the eighth lick whether or not reward comes.",R5+"; Figure 5B",
 "neurons showing increased activity during licking did not show any modulation by trial initiation timing ... it showed a similar amplitude irrespective of reward delivery or omission",
 crit=P5+Z+"Lick units have a mean z-scored rate from -200 to +200 ms around a lick above 1 (Methods); the lick is the first, third or eighth (Figure 5 legend), each a reading, with the eighth as main. The measure is the same window's mean in timely rewarded, timely unrewarded and premature 8-lick trials. A claim of absence for which the Results give no test; the Methods name the one-way repeated-measures ANOVA for comparing neurons between these three trial types. Reproduced when it has p >= 0.05.")
c("fig5-outcome-neuron-share","About 15% of adult units (125 of 867) respond at the eighth lick differently between rewarded, timely unrewarded and premature trials.",R5b+"; Figure 5C to 5G",
 "~15% of the neurons recorded in adult rats (125 out of 867) showed responses at the time of the 8-lick that differed between these trial types",
 expected=[ex("outcome units",14.4,1.44,"%"),ex("reward-responsive units",49,4.9,"units"),ex("expected no reward-responsive units",33,3.3,"units")],
 crit=P5+Z+OUT+"The first value is 125/867. The number of no reward-responsive units is printed only as 5% (46 by the degrees of freedom) and is reported. Reproduced when all three values are within tolerance under one reading, partially when only the total is.")
def f5(id,st_,q,stats,rule,src,pre="",dep="fig5-outcome-neuron-share"):
    c(id,st_,src,q,stats=stats,crit=pre+Z+OUT+"The measure is the mean z-scored rate from +160 to +560 ms after the eighth lick (Methods), per neuron, in timely rewarded, timely unrewarded and premature 8-lick trials. One-way repeated-measures ANOVA with Tukey's test (Methods and Results). "+rule+" The selection uses the same window as the test and favours part of the result; this is the paper's method and the notes should say so.",dep=[dep])
def q3(a,b,cc,F,Fp,n,df):
    T="Tukey post hoc test"
    return [st("rewarded against unrewarded",T,f"q({df}) = {a[0]}",a[1],n=n),st("rewarded against premature",T,f"q({df}) = {b[0]}",b[1],n=n),st("unrewarded against premature",T,f"q({df}) = {cc[0]}",cc[1],n=n),st("trial condition","one-way repeated-measures ANOVA",F,Fp,n=n)]
f5("fig5f-reward-neurons","Reward-responsive units of adult rats are more active when reward is delivered than in either non-rewarded condition.",
 "showed a higher activity modulation when a reward was obtained than in either no-reward conditions",
 q3(("11.18",5.77e-15),("12.52",9.82e-17),("4.89",1.18e-5),"F(1.27, 61.14) = 66.01",2.69e-11,"49 neurons","48"),
 "Reproduced when the ANOVA has p < 0.05 and rewarded is above both others at p < 0.05.",R5b+"; Figure 5C and 5F top",P5)
f5("fig5f-no-reward-neurons","No reward-responsive units of adult rats are active at the missing reward of timely unrewarded trials, and also at the eighth lick of premature trials, and do not respond to reward.",
 "Five percent of the striatal neurons showed activation at the time of the no-reward outcome in timely unrewarded trials and were unresponsive to reward delivery ... these neurons showed a marked activation at the time of the eighth lick during premature 8-lick trials",
 q3(("12.61",2.23e-16),("9.77",1.08e-12),("3.85",3.69e-4),"F(1.28, 57.7) = 57.11",3.75e-10,"46 neurons, from the degrees of freedom","45"),
 "Reproduced when the ANOVA has p < 0.05 and both non-rewarded conditions are above rewarded at p < 0.05.",R5b+"; Figure 5D and 5F middle",P5)
f5("fig5f-expected-no-reward-neurons","Expected no reward-responsive units of adult rats are about twice as active at the eighth lick of premature trials as in timely unrewarded trials.",
 "there were 33 neurons (4% of all recorded neurons) that showed a twofold higher activation at the time of the eighth lick in premature trials than in timely unrewarded trials",
 q3(("5.51",5.39e-6),("12.07",4.81e-13),("10.72",8.86e-12),"F(1.71, 51.39) = 51.34",2.99e-9,"31 neurons, from the degrees of freedom","30"),
 "Reproduced when the ANOVA has p < 0.05, premature is above both others at p < 0.05, and the ratio of the population means, premature over unrewarded, is within tolerance of 2. Partially reproduced when only the tests hold.",R5b+"; Figure 5E and 5F bottom",P5)
C[-1]['expected']=[ex("ratio of premature to timely unrewarded activation",2.0,0.2)]
c("fig5g-expected-no-reward-discriminates-best","The units most active in premature trials separate the two non-rewarded conditions better than the other two outcome groups do.",R5b+"; Figure 5G",
 "those neurons showing a higher activation during premature trials discriminated better between the two no-reward conditions",
 stats=[st("neuron group","one-way test (the paper names a mixed-effects analysis after a one-way repeated-measures ANOVA)","F(1.62, 99.89) = 11.80",8.65e-4),st("reward against no reward units","post hoc test","q(45) = 0.39",0.694),st("reward against expected no reward units","post hoc test","q(30) = 5.01",2.23e-5),st("no reward against expected no reward units","post hoc test","q(30) = 5.43",6.89e-6)],
 crit=P5+Z+OUT+"The discrimination index is the absolute difference between a unit's normalized rate in timely unrewarded and in premature trials (Figure 5G legend), from +160 to +560 ms after the eighth lick. The printed pairs are named by trial type; they are read as the three neuron groups, which is what the panel compares. The paper treats groups of different neurons as repeated measures; the main reading follows it with a mixed-effects model (REML), and a one-way ANOVA between groups is the variant. Reproduced when the group effect has p < 0.05 and the expected no reward group is above both others at p < 0.05, Tukey's test.",dep=["fig5-outcome-neuron-share"])
c("fig5h-licking-same-in-unrewarded","Licking falls at similar rates after the eighth lick in timely unrewarded and premature 8-lick trials.",R5b+"; Figure 5H",
 "licking decreased at similar rates after the eighth lick in both types of non-rewarded trials",
 crit=P5+"Lick histograms use 10-ms bins, normalized to the session's mean and SD of licks per bin (Methods, Behavioral analysis), and are centred on the eighth lick (Figure 5H legend; the Methods say port entry). A claim of absence. The Methods name a mixed-effects model (REML) for comparing licking between rewarded, unrewarded and premature trials. The window is open, (a) +160 to +560 ms after the eighth lick, that of the neuronal comparison, (b) 0 to 2 s. Window (a) decides. Reproduced when unrewarded and premature do not differ at p < 0.05 in the model's post hoc comparison (Tukey), with session as the random factor.")

# ---------- Figure 6 ----------
R6="Results, Activity at port exit reports whether the animal has performed the learned action sequence or not, paragraph 1"
c("fig6b-exit-activity-reports-sequence","In adult rats port exit neurons are more active after 8-lick trials than after trials with fewer licks, whether the trial was timely or premature.",R6+"; Figure 6A and 6B",
 "a higher activity was observed for 8-lick trials than for trials with an incomplete licking sequence, independently of whether the trials were timely initiated or not",
 stats=[st("lick sequence structure","two-way repeated-measures ANOVA","F(1, 101) = 36.28",2.79e-8,n="102 neurons, from the degrees of freedom"),st("trial timing","two-way repeated-measures ANOVA","F(1, 101) = 1.86",0.176),st("interaction","two-way repeated-measures ANOVA","F(1, 101) = 4.07",0.046)],
 crit=AD+Z+EXIT+"For each neuron the mean z-scored rate from -240 to +320 ms around port exit in the four trial types. "+MISS+"A two-way repeated-measures ANOVA over neurons, sequence by timing. Reproduced when sequence has p < 0.05 with 8-lick higher and timing has p >= 0.05. Partially reproduced when the sequence effect holds and timing is significant.")
c("fig6c-exit-movement-same","Head acceleration around port exit does not differ between trial types in adult rats.",R6+"; Figure 6C",
 "there was no difference between trial types in the accelerometer data at the time animals exited the port",
 crit="Adult rats with an accelerometer (rats 42 and 43 in Table 1). The three axes are band-pass filtered (0.25 to 6 Hz, fourth-order Butterworth) and their Euclidean norm taken (Methods, Accelerometer recordings). A claim of absence shown as means with 95% confidence intervals for premature and timely trials (Figure 6 legend), with no test. The window is open; that of port exit activity, -240 to +320 ms, is used. Reproduced when the 95% confidence intervals of the two means overlap throughout the window. Intervals are taken over sessions (nine in the paper) or over trials, which is open; run both.")

# ---------- Figure 7 ----------
R7="Results, Adolescent rats make more premature trials, paragraph 1"
c("fig7b-adolescent-reward-rate","Adolescent rats raised their reward rate with training in the 2.5-s task.",R7+"; Figure 7A and 7B",
 "The rats successfully improved their performance in the task as shown by a higher percentage of correct trials ( Figure 7A ), a higher reward rate",
 stats=[st(test="Wilcoxon matched pairs signed-rank test",p=2.00e-6,n="20 session pairs")],
 crit=YO+LATE+RATE+"Reproduced when a Wilcoxon matched-pairs signed-rank test has p < 0.05 with late higher, and the mean percentage of correct trials (timely with 8 licks, of all trials) is higher late than early. Partially reproduced when one holds.")
c("fig7c-adolescent-premature-8lick-rises","In adolescent rats the share of premature trials that hold an 8-lick sequence rose with training.",R7+"; Figure 7C",
 "the proportion of premature 8-lick sequence trials increased with training in adolescent rats",
 stats=[st("learning stage","two-way repeated-measures ANOVA","F(1, 19) = 93.97",8.66e-9,n="20 session pairs"),st("trial timing","two-way repeated-measures ANOVA","F(1, 19) = 211.67",9.40e-12,n="20 session pairs"),st("interaction","two-way repeated-measures ANOVA","F(1, 19) = 5.01",0.037,n="20 session pairs")],
 crit=YO+LATE+RM(0,"trial timing")+"The measure is the session percentage of premature, and of timely, trials with 8 licks. Reproduced when the stage and timing effects have p < 0.05 and the premature share is higher late than early. The interaction is reported and does not decide, as the paper calls it absent and prints p = 0.037.")
c("fig7d-adolescent-8lick-tracks-reward","Across sessions of adolescent rats, the percentage of premature trials with an 8-lick sequence correlates positively with reward rate.",R7+"; Figure 7D",
 "the proportion of premature 8-lick sequence trials increased with training in adolescent rats ... in parallel with reward rate",
 stats=[st(test="linear regression, slope against zero",stat="F(1, 84) = 170.98, R2 = 0.067",p=5.88e-22,n="86 sessions from 6 rats")],
 expected=[ex("regression slope",0.026,0.0026,"reward rate per percent")],
 crit=YO+RATE+"Linear regression of session reward rate on the percentage of premature trials with 8 licks, over all sessions (86 in the paper, 89 in Table 1). Reproduced when the slope is positive at p < 0.05 and within tolerance, partially when only the sign and test hold. R2 is not an expected value, since the printed 0.067 does not fit the printed F, which gives 0.67; the value found is reported against both.")
c("fig7e-adolescents-learn-interval","The distribution of trial initiation times shows that adolescent rats learned the 2.5 s waiting interval.",R7+"; Figure 7E",
 "the frequency distribution of trial initiation times showed that adolescent rats learned the waiting interval",
 crit=YO+LATE+HIST+NOJ+"Judged as in fig2gh-initiation-peaks-at-criterion. Reproduced when, in late sessions, the distribution of waiting times of 8-lick trials peaks between 2.5 and 3.5 s and its mean over 2.5 to 3.5 s is above that over 1.5 to 2.5 s.")
AGE="Adult and adolescent rats of the 2.5-s task with recordings (rats 7, 11, 12, 19 and 29; 21, 25, 26, 45, 47 and 49 in Table 1). "
MIX="A two-way ANOVA with age between and learning stage within session pairs. "
c("fig7f-adolescents-more-premature-per-reward","Adolescent rats make about twice as many premature trials per reward as adult rats, even after training.",R7+"; Figure 7F",
 "The number of premature trials per reward obtained was twofold higher in adolescent than adult rats even after training",
 stats=[st("age group","two-way repeated-measures ANOVA","F(1, 34) = 28.51",6.22e-6),st("training","two-way repeated-measures ANOVA","F(1, 34) = 50.19",3.49e-8),st("interaction","two-way repeated-measures ANOVA","F(1, 34) = 10.43",2.74e-3)],
 expected=[ex("ratio of adolescent to adult premature trials per reward, late",2.0,0.2)],
 crit=AGE+LATE+"The number of premature trials over the number of rewards, per session. "+MIX+"Reproduced when age has p < 0.05 with adolescents higher and the late ratio of group means is within tolerance. Partially reproduced when only the age effect holds. Training and interaction are reported.")
c("fig7g-premature-8lick-per-reward","Adolescent rats make more premature 8-lick trials per reward than adults, and training does not reduce them.",R7+"; Figure 7G",
 "this was due to preferential retention of the premature 8-lick trials through training",
 stats=[st("age group","two-way repeated-measures ANOVA","F(1, 34) = 17.88",1.67e-4),st("training","two-way repeated-measures ANOVA","F(1, 34) = 0.19",0.662),st("interaction","two-way repeated-measures ANOVA","F(1, 34) = 1.58",0.217)],
 crit=AGE+LATE+"The number of premature 8-lick trials over the number of rewards, per session. "+MIX+"Reproduced when age has p < 0.05 with adolescents higher, and training and interaction have p >= 0.05. Partially reproduced when only the age effect holds.")
c("fig7-same-reward-rate","Adolescent rats reach the same reward rate as adult rats.",R7,
 "adolescent rats achieved the same reward rate as adult rats but at the expense of a higher cost as evidenced by the excess of premature responses per reward obtained",
 crit=AGE+LATE+RATE+"A claim of absence for which the paper names no test, so the test is open. The Methods use a Mann-Whitney test to compare independent sessions at the late stage, and it is used here on late sessions, adolescent against adult. Reproduced when p >= 0.05; the difference of the means is given.")
c("figs7-1abc-same-speed-as-adults","Trial duration, first-lick latency and 8-lick sequence time do not differ between adolescent and adult rats.",R7+"; Figure 7, figure supplement 1A to 1C",
 "Trial duration, latency to first lick and 8-lick sequence duration did not differ between 8-lick trials of adolescent and adult rats",
 crit=AGE+LATE+"Session means over correct trials. A claim of absence for which the paper prints no test of age; the supplement's ANOVAs are within adolescents. The test is open, and the paper's design for age is used (Figure 7F), an ANOVA with age between and stage within session pairs. Reproduced when age has p >= 0.05 for all three measures, partially when for one or two.")
c("figs7-1efg-premature-like-timely","In adolescent rats first-lick latency, 8-lick sequence time and inter-lick interval variation do not differ between premature and timely 8-lick trials.",R7+"; Figure 7, figure supplement 1E to 1G",
 "Trial duration, latency to first lick and 8-lick sequence duration did not differ ... nor between premature 8-lick and timely 8-lick trials in adolescent rats",
 stats=[st("latency to first lick, trial type","two-way repeated-measures ANOVA","F(1, 19) = 3.81",0.066,n="20 session pairs"),st("8-lick sequence time, trial type","two-way repeated-measures ANOVA","F(1, 19) = 1.53",0.231,n="20 session pairs"),st("coefficient of variation, trial type","two-way repeated-measures ANOVA","F(1, 19) = 0.21",0.649,n="20 session pairs")],
 crit=YO+LATE+RM(0,"trial timing")+"Measures as in Figure 2C to 2E. A claim of absence. Reproduced when trial type has p >= 0.05 for all three measures, partially when for one or two. The interaction, which the paper finds for the coefficient of variation (p = 5.78e-6), is reported.")
c("figs7-1d-no-reward-cost","In adolescent rats the share of premature trials is not related to reward rate, unlike in adults.","Discussion, paragraph 4; Figure 7, figure supplement 1D",
 "they do not show the negative effect of premature trials on reward rate that is observed in adults",
 stats=[st(test="linear regression, slope against zero",stat="F(1, 26) = 2.33, R2 = 0.026",p=0.131,n="86 sessions from 6 rats")],
 crit=YO+RATE+"A claim of absence, judged on the linear regression of session reward rate on the percentage of premature trials, over all sessions. Reproduced when the slope has p >= 0.05. The slope is given beside the paper's, -0.01307.")
c("figs7-1i-movement-start-same","In adolescent rats the time from movement start to port entry does not differ between premature and timely 8-lick trials.",R7+"; Figure 7, figure supplement 1I",
 "Accelerometer recordings of head movements available from two adolescent rats did not show differences of movement initiation time between premature and timely 8-lick trials",
 stats=[st(test="paired t-test",stat="t(9) = 1.537",p=0.1586,n="10 sessions from 2 rats")],
 expected=[ex("movement start before port entry, premature",0.591,0.0591,"s"),ex("movement start before port entry, timely",0.637,0.0637,"s")],
 crit="Adolescent rats with an accelerometer (rats 47 and 49 in Table 1). "+ACC.format(ov="no overlap in adolescents")+"A claim of absence, judged on a paired t-test over session means, premature against timely 8-lick trials. The paper used 10 sessions; which is open, so use all that can be aligned. Reproduced when p >= 0.05. The match to the two expected means is reported and does not decide the outcome.")
R8="Results, Steepest reward anticipation signal preceding trial initiation in adolescent rats, paragraph 1"
R8b="Results, Steepest reward anticipation signal preceding trial initiation in adolescent rats, paragraph 2"
R8c="Results, Steepest reward anticipation signal preceding trial initiation in adolescent rats, paragraph 3"
c("fig7h-same-proportions","The proportions of units with port entry, port exit and lick-related activity are similar in adolescent and adult rats.",R8+"; Figure 7H",
 "the proportion of neurons showing port entry-, port exit-, and lick-related activity was similar to that found in adult rats",
 stats=[st(test="chi-square test",stat="chi-square(4) = 1.87",p=0.759,n="876 adolescent units")],
 crit=Z+"Units are classed as entry only, exit only, both, inside port or none, as for Figure 3; these five classes fit the four degrees of freedom. The adult units are open, (a) all 867, (b) those of the 2.5-s task. A claim of absence, judged on a chi-square test of age by class. Reproduced when p >= 0.05, with reading (a) deciding, as the proportions in adults were given for those units.",dep=["fig3c-boundary-neurons","fig3g-inside-port-neurons"])
c("fig7j-adolescent-entry-activity","In adolescent rats too, activity before port entry is higher for timely than for premature trials, whether or not the 8-lick sequence is completed.",R8+"; Figure 7I and 7J",
 "like in adult rats, the activations preceding port entry were higher for timely than for premature trials regardless of whether the 8-lick sequence was completed or not",
 stats=[st("trial initiation timing","two-way repeated-measures ANOVA","F(1, 362) = 148",3.72e-27,n="363 neurons, from the degrees of freedom"),st("action sequence structure","two-way repeated-measures ANOVA","F(1, 362) = 1.04",0.309),st("interaction","two-way repeated-measures ANOVA","F(1, 362) = 0.12",0.723)],
 crit="Units of the adolescent rats of the 2.5-s task. "+Z+ENTRY+"For each neuron the mean z-scored rate from -640 to -80 ms before port entry in the four trial types. "+MISS+"A two-way repeated-measures ANOVA over neurons. Reproduced when timing has p < 0.05 with timely higher, and sequence and interaction have p >= 0.05. Partially reproduced when the timing effect holds and one of the others is significant.")
PY="Units of the adolescent rats of the 2.5-s task. "
S73="Figure 7, figure supplement 3B"
def y5(id,s,q,stats,rule,pos): f5(id,s,q,stats,rule,R8+"; "+S73+" "+pos,PY,dep="fig5-outcome-neuron-share"); C[-1].pop('depends_on')
y5("figs7-3b-reward-neurons","Adolescent rats have reward-responsive units that are more active when reward is delivered than in either non-rewarded condition.","Outcome-related activations discriminating reward delivery from reward omission, and selective activations at expected reward time during premature 8-lick trials, not attributable to differences in lick rate, were also present",
 q3(("10.76",1.86e-11),("13.60",7.33e-14),("3.22",0.003),"F(1.99, 55.62) = 50.81",2.33e-9,"29 neurons, from the degrees of freedom","28"),"Reproduced when the ANOVA has p < 0.05 and rewarded is above both others at p < 0.05.","top")
y5("figs7-3b-expected-no-reward-neurons","Adolescent rats have units that are selectively active at the expected reward time of premature 8-lick trials.","selective activations at expected reward time during premature 8-lick trials, not attributable to differences in lick rate, were also present",
 q3(("4.19",2.14e-4),("13.49",1.63e-14),("8.78",6.58e-10),"F(1.95, 60.58) = 43.19",1.34e-8,"32 neurons, from the degrees of freedom","31"),"Reproduced when the ANOVA has p < 0.05 and premature is above both others at p < 0.05.","bottom")
c("figs7-3f-adolescent-exit-activity","In adolescent rats port exit neurons are more active after 8-lick trials than after trials with fewer licks.","Figure 7, figure supplement 3E and 3F",
 "Average striatal activity corresponding to the PETH shown in ( E ), Two-way RM ANOVA, Licks’ sequence",
 stats=[st("lick sequence","two-way repeated-measures ANOVA","F(1, 255) = 116.04",1.51e-22,n="256 neurons, from the degrees of freedom"),st("second factor, printed as training","two-way repeated-measures ANOVA","F(1, 255) = 1.98",0.160),st("interaction","two-way repeated-measures ANOVA","F(1, 255) = 27.57",3.19e-7)],
 crit=PY+Z+EXIT+"The mean z-scored rate from -240 to +320 ms around port exit in the four trial types. "+MISS+"A two-way repeated-measures ANOVA over neurons, sequence by timing. The legend calls the second factor training; it is read as trial timing, which panel E shows. Reproduced when sequence has p < 0.05 with 8-lick higher. The other effects are reported.")
c("fig7k-outcome-activity-no-age-effect","How well outcome units separate timely unrewarded from premature trials does not differ between adolescent and adult rats.",R8b+"; Figure 7K",
 "Activations at the time of expected reward ... no effect of age",
 stats=[st("age","mixed-effects model (REML)","F(1, 50) = 0.42",0.518),st("printed as trial initiation timing","mixed-effects model (REML)","F(1.95, 76.18) = 8.53",4.64e-3),st("interaction","mixed-effects model (REML)","F(2, 78) = 0.95",0.390)],
 crit=AGE+Z+OUT+"The discrimination index is the absolute difference between a unit's normalized rate in timely unrewarded and in premature trials (Figure 5G legend). A claim of absence, judged on a mixed-effects model (REML) of the index on age and neuron group, the three outcome groups that the Figure 7K legend names. Reproduced when age has p >= 0.05. The interaction is reported.")
c("fig7l-exit-activity-no-age-effect","Activity at port exit does not differ between adolescent and adult rats; in both it depends on whether the 8-lick sequence was made.",R8b+"; Figure 7L",
 "activity at port exit – probably reflecting that the correct action sequence was emitted ... did not differ between adolescent and adult rats",
 stats=[st("age","three-way ANOVA","F(1, 356) = 0.12",0.727,n="358 neurons, from the degrees of freedom"),st("sequence structure","three-way ANOVA","F(1, 356) = 124.14",6.18e-25),st("timing","three-way ANOVA","F(1, 356) = 4.11",0.043),st("timing by sequence","three-way ANOVA","F(1, 356) = 21.21",5.74e-6)],
 crit=AGE+Z+EXIT+"The mean z-scored rate from -240 to +320 ms around port exit. "+MISS+"A three-way ANOVA with age between, and sequence and timing within neurons (the degrees of freedom fit 102 adult and 256 adolescent neurons). Reproduced when age has p >= 0.05 and sequence has p < 0.05 with 8-lick higher. Not reproduced when age has p < 0.05.",dep=["fig6b-exit-activity-reports-sequence","figs7-3f-adolescent-exit-activity"])
LOG="The logistic function is y = p1/(1 + exp(-p2 (x - p3))) (Methods, Statistical analysis). "
c("fig7m-steeper-neural-modulation","Anticipatory activity grows more steeply with waiting time in adolescent than in adult rats, as measured by the slope of a logistic function.",R8c+"; Figure 7M",
 "the adolescent rats curve showed a significantly steeper increase than the adult rats curve",
 stats=[st("p2, adolescent against adult","F test on logistic fits","F(1, 16) = 4.86",0.042,n="235 adolescent and 124 adult neurons"),st("p2, adolescents","profile likelihood 95% confidence interval",ci=(0.533,2.160)),st("p2, adults","profile likelihood 95% confidence interval",ci=(0.273,0.747))],
 expected=[ex("p2, adolescents",1.080,0.547,"1/s"),ex("p2, adults",0.4525,0.1795,"1/s"),ex("R2, adolescents",0.904,0.0904),ex("R2, adults",0.945,0.0945)],
 crit=AGE+Z+ENTRY+"8-lick trials (Results) are grouped by waiting time in the eleven intervals the Methods give for Figure 7M (451 to 1699, 1700 to 2199, 2200 to 2699, 2700 to 3199, 3200 to 3799, 3800 to 4999, 5000 to 6084, 6085 to 8421, 8422 to 12621, 12622 to 22013 and 22014 to 1710755 ms). The mean z-scored rate from -640 to -80 ms before port entry, averaged over neurons, gives one point per interval and age. "+LOG+"It is fitted to the eleven points of each age, and p2 is compared by an F test of a shared against separate p2; 22 points less 6 parameters give the printed 16 degrees of freedom. The waiting time given to an interval is open, (a) the median of its trials, (b) their mean, (c) its midpoint. Tolerances for p2 are the distance from the estimate to the nearer bound of the paper's interval. Reproduced when p2 is higher in adolescents at p < 0.05 and both p2 are within tolerance. Partially reproduced when p2 is higher in adolescents and the test or a value fails. R2 is reported.")
CUM="The cumulative frequency distribution of the waiting times of 8-lick trials, per session, normalized to 1. "
c("fig7n-steeper-initiation-curve","The cumulative distribution of 8-lick trial initiation times grows more steeply in adolescent than in adult rats.",R8c+"; Figure 7N",
 "the curve of the adolescent group showed a significantly steeper growth rate",
 stats=[st("p2, adolescent against adult","F test on logistic fits","F(1, 9960) = 658.8",9.60e-14),st("p2, adolescents","profile likelihood 95% confidence interval",ci=(0.683,0.724)),st("p2, adults","profile likelihood 95% confidence interval",ci=(0.380,0.406))],
 expected=[ex("p2, adolescents",0.703,0.0703,"1/s"),ex("p2, adults",0.392,0.0392,"1/s")],
 crit=AGE+CUM+LOG+"It is fitted to the points of all sessions of an age; the 9960 degrees of freedom show that single sessions, and not a group mean, were fitted. An F test compares a shared with separate p2. Open are the sessions, (a) late, (b) all; and the longest waiting time included, (a) 30 s, (b) all. Bins are 100 ms, the Methods' bin for initiation times. The tolerance is 10%, wider than the paper's intervals, which are narrow because bins of one curve are counted as independent. Reproduced when p2 is higher in adolescents at p < 0.05 and both values are within tolerance under one reading. Partially reproduced when only the test holds.")
c("fig7n-share-by-5s","By a waiting time of 5.1 s adult rats had started 50% of their 8-lick trials and adolescent rats 70%.",R8c+"; Figure 7N",
 "for a waiting time of 5.1 s, adult rats had accumulated 50% of 8-lick trials, while adolescent rats had already accumulated 70% of the trials",
 expected=[ex("adults, share of 8-lick trials by 5.1 s",50,5,"%"),ex("adolescents, share of 8-lick trials by 5.1 s",70,7,"%")],
 crit=AGE+CUM+"The sessions are open, (a) late, (b) all. The value can be read from (a) the mean of the session curves, (b) the fitted logistic function. Reproduced when both values are within tolerance under one reading. Partially reproduced when the adolescent share is higher and a value is not.")
c("fig7o-slopes-correlate","Across rats, the slope of the waiting time modulation of neuronal activity correlates with the slope of the distribution of trial initiation times.",R8c+"; Figure 7O",
 "We then computed a correlation between the p2 parameters obtained for the waiting modulation of neuronal activity and trial initiation times, and found a significant correlation",
 stats=[st(test="correlation",stat="R2 = 0.833",p=2e-4,n="10 rats")],
 expected=[ex("R2",0.833,0.0833)],
 crit="The rats of the 2.5-s task with units (five adults and the five adolescents with units in Table 1). "+LOG+"It is fitted to each rat's binned anticipatory activity and to its initiation times, as in fig7m-steeper-neural-modulation and fig7n-steeper-initiation-curve, under the same readings. The kind of correlation is not named; Pearson's is used, as an R2 is given. Reproduced when the correlation is positive at p < 0.05 and R2 is within tolerance, partially when only the first holds. Rats whose fit does not converge are named.",dep=["fig7m-steeper-neural-modulation","fig7n-steeper-initiation-curve"])
S4="Figure 7, figure supplement 4"
NI="Rats without implants (adults 16, 17 and 601 to 604; adolescents 22, 24 and 352 to 355 in Table 1). "
c("figs7-4j-nonimplanted-premature-per-reward","In rats without implants too, adolescents make more premature trials per reward than adults.",S4+"J",
 "Ratio between the number of premature trials made and the obtained rewards for adolescents and adults, Two-way RM ANOVA",
 stats=[st("training","two-way repeated-measures ANOVA","F(1, 21) = 16.33",6.00e-4,n="16 adolescent and 7 adult session pairs"),st("age","two-way repeated-measures ANOVA","F(1, 21) = 8.43",0.008),st("interaction","two-way repeated-measures ANOVA","F(1, 21) = 0.91",0.350)],
 crit=NI+LATE+"The number of premature trials over the number of rewards, per session. "+MIX+"Reproduced when age has p < 0.05 with adolescents higher. The other effects are reported.")
c("figs7-4k-nonimplanted-premature-8lick","In rats without implants, adolescents make more premature 8-lick trials per reward than adults, and training has no significant effect.",S4+"K",
 "Premature trials with 8-lick sequences made per obtained rewards for adolescents and adults",
 stats=[st("training","two-way repeated-measures ANOVA","F(1, 21) = 3.75",0.066,n="16 adolescent and 7 adult session pairs"),st("age","two-way repeated-measures ANOVA","F(1, 21) = 7.46",0.012),st("interaction","two-way repeated-measures ANOVA","F(1, 21) = 2.96",0.099)],
 crit=NI+LATE+"The number of premature 8-lick trials over the number of rewards, per session. "+MIX+"Reproduced when age has p < 0.05 with adolescents higher and training has p >= 0.05, partially when only the age effect holds.")
c("figs7-4dh-nonimplanted-regressions","In rats without implants of both ages, the percentage of premature trials with an 8-lick sequence correlates positively with reward rate.",S4+"D and H",
 "Correlation between percentage of prematurely initiated trials followed by an 8-lick sequence and reward rate in adolescent rats ... Correlation between percentage of prematurely initiated trials followed by an 8-lick sequence and reward rate in adult rats",
 stats=[st("adolescents","linear regression","F(1, 90) = 82.88, R2 = 0.4850",2.51e-14,n="92 sessions from 6 rats"),st("adults","linear regression","F(1, 69) = 205.78, R2 = 0.749",5.88e-22,n="71 sessions from 6 rats")],
 expected=[ex("slope, adolescents",0.038,0.0038),ex("slope, adults",0.037,0.0037),ex("R2, adolescents",0.485,0.0485),ex("R2, adults",0.749,0.0749)],
 crit=NI+RATE+"Linear regression over all sessions, as in Figure 2F, per age. Reproduced when both slopes are positive at p < 0.05 and all four values are within tolerance, partially when the signs and tests hold.")
c("figs7-4l-nonimplanted-steeper-curve","In rats without implants the cumulative distribution of 8-lick trial initiation times is steeper in adolescents than in adults.",R8c+"; "+S4+"L",
 "Similar behavioral results were obtained in an independent sample of 6 adolescent and 6 adult rats without electrode implants",
 stats=[st("p2, adolescent against adult","F test on logistic fits","F(1, 5652) = 170.3",2.71e-38),st("p2, adolescents","profile likelihood 95% confidence interval",ci=(1.223,1.304)),st("p2, adults","profile likelihood 95% confidence interval",ci=(0.8032,0.8984))],
 expected=[ex("p2, adolescents",1.262,0.1262,"1/s"),ex("p2, adults",0.8490,0.0849,"1/s")],
 crit=NI+CUM+LOG+"Fitted and compared as in fig7n-steeper-initiation-curve, under the same readings and with the same reason for a 10% tolerance. Reproduced when p2 is higher in adolescents at p < 0.05 and both values are within tolerance under one reading, partially when only the test holds.")

for d in C:
    d['source']=d['source'].replace("supplement 1C to 2E of the supplement","supplement 1C to 1E").replace("supplement 1F and 1G of the supplement","supplement 1F and 1G")
class D(yaml.SafeDumper): pass
def s(dumper,v):
    v=v.strip()
    return dumper.represent_scalar('tag:yaml.org,2002:str',v)
D.add_representer(str,s)
def f(dumper,v):
    t=repr(v)
    if 'e' in t:
        m,e=t.split('e'); t=(m if '.' in m else m+'.0')+'e'+e
    return dumper.represent_scalar('tag:yaml.org,2002:float',t)
D.add_representer(float,f)
D.ignore_aliases=lambda *a:True
class I(D):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
body=yaml.dump(dict(schema_version=2,paper="doi:10.7554/elife.74929",claims=C),Dumper=I,sort_keys=False,width=100,allow_unicode=True)
open('claims/martinez-2022.yaml','w').write(HEAD+body)
print(len(C),*(sum(k in d for d in C) for k in('quote','statistics','criterion','expected')))
ids={d['id'] for d in C}
assert len(ids)==len(C) and all(x in ids for d in C for x in d.get('depends_on',[]))
EOF
python $TMPDIR/w/gen.py && python tools/claims_check.py claims/martinez-2022.yaml paper/10.7554-elife.74929.txt; grep -n -i 'rather\|—' claims/martinez-2022.yaml; wc claims/martinez-2022.yaml; grep -n -A3 '  source:' claims/martinez-2022.yaml | grep -n supplement
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python - <<'EOF'
s=open('gen.py').read()
s=s.replace("(at most 775 units by Table 1)","(at most 750 units by Table 1)")
a='''c("figs7-1efg-premature-like-timely"'''
new='''c("figs7-1abc-faster-with-training","Adolescent rats perform correct trials faster with training, in trial duration, first-lick latency and 8-lick sequence time.",R7+"; Figure 7, figure supplement 1A to 1C",
 "a faster performance with training",
 stats=[st("trial duration, training stage","two-way repeated-measures ANOVA","F(1, 19) = 91.81",1.04e-8,n="20 session pairs"),st("latency to first lick, training stage","two-way repeated-measures ANOVA","F(1, 19) = 26.74",5.43e-5,n="20 session pairs"),st("8-lick sequence time, training stage","two-way repeated-measures ANOVA","F(1, 19) = 0.68",2.12e-7,n="20 session pairs")],
 crit=YO+LATE+"Session means over correct trials, rewarded and unrewarded apart, measured as in Figure 1F to 1H. "+RM(0,"outcome")+"Reproduced when training stage has p < 0.05 with late below early for all three measures, partially when for one or two.")
'''
assert a in s; s=s.replace(a,new+a)
b='''y5("figs7-3b-expected-no-reward-neurons"'''
new2='''y5("figs7-3b-no-reward-neurons","Adolescent rats have no reward-responsive units, more active in both non-rewarded conditions than in rewarded trials.","Middle: No reward-responsive neurons, Rewarded versus Unrewarded trials",
 q3(("10.24",1.96e-10),("4.46",1.52e-4),("3.28",0.003),"F(1.57, 39.27) = 18.33",1.17e-4,"26 neurons, from the degrees of freedom","25"),"Reproduced when the ANOVA has p < 0.05 and both non-rewarded conditions are above rewarded at p < 0.05.","middle")
'''
assert b in s; s=s.replace(b,new2+b)
open('gen.py','w').write(s)
EOF
cd - >/dev/null; python $TMPDIR/w/gen.py; python tools/claims_check.py claims/martinez-2022.yaml paper/10.7554-elife.74929.txt
for v in '6.10 × 10 –5' '7.60 × 10 −4' '5.20 × 10 −5' '7.80 × 10 −3' '1.10 × 10 −9' '5.00 × 10 −6' '9.40 × 10 −12' '6.00 × 10 –4'; do echo "$v $(grep -c "$v" paper/*.txt)"; done
python -c "
from scipy.stats import f
for F,a,b in [(12.59,1,14),(12.05,1,24),(.68,1,19),(5.01,1,19),(170.98,1,84),(5.96,1,60)]: print(F,b,f.sf(F,a,b),'R2',F/(F+b))" || echo noscipy
grep -niE '\brather\b|—|genuinely|actually' claims/martinez-2022.yaml; git status --short | head; sed -n '60,130p' claims/martinez-2022.yaml; grep -n -A45 'id: fig7m' claims/martinez-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o 'p = 9.40.\{12\}' paper/*.txt | head -2
python - <<'EOF'
import math
def p(F,n):
    t=math.sqrt(F);c=math.exp(math.lgamma((n+1)/2)-math.lgamma(n/2))/math.sqrt(n*math.pi)
    N=200000;h=t/N
    g=lambda x:(1+x*x/n)**(-(n+1)/2)
    s=g(0)+g(t)+sum((4 if i%2 else 2)*g(i*h) for i in range(1,N))
    return 1-2*c*s*h/3
for F,n in[(12.59,14),(12.05,24),(.68,19),(5.01,19),(5.96,60),(170.98,84),(2.33,84)]:print(F,n,round(p(F,n),5),'R2',round(F/(F+n),3))
EOF
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/martinez-2022.yaml'))
for c in d['claims']:
    if c['id'] in('fig5g-expected-no-reward-discriminates-best','figs2-1cde-no-difference-5s','fig4c-movement-start-same','fig7k-outcome-activity-no-age-effect'): print(c['id'],c['source'],'\n',c['criterion'],'\n')
EOF
rm -rf $TMPDIR/w; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/martinez-2022.yaml` with 72 claims from the full text, but I could not read the paper's analysis code. The code is only inside the Dryad deposit, which a reader may not open.

**Text read**
- I read the version of record (PMC9699698), with Methods, Table 1 and all figure-supplement legends.
- There was no PDF, so I saw no figures. Values that appear only in a plot are described as such and not given as expected numbers.

**Counts**
- All 72 claims have a quote and a criterion, 50 have statistics, and 23 have expected values.
- The checker found every quote and no schema errors. It exits non-zero on 8 p-values printed with trailing zeros (such as "6.10 × 10 –5"); I confirmed each one in the text.

**Disclosure:** while looking up the dataset's title, I saw part of the deposit's file listing in `targets/dryad.json`. I opened no data file and used nothing from the listing. The file's header says so.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Start of late training | 80% timely 8-lick trials for two days (Methods), or more than 70% correct for three sessions (Results); qualifying sessions counted as late or not |
| Reward rate | Per minute of the whole session, or from first entry to last exit |
| z-score SD, and trials used to classify units | Trial-averaged or single-trial bins; correct trials or all trials |
| Units analysed (Figures 3 to 5, 7H) | All 867 adult units, the legend's rats, or a subset by task |
| Outcome-neuron groups | Two assignment rules |
| Waiting-time analyses | All or 8-lick trials; the x value for each interval; late or all sessions; longest wait included |
| Movement start | End of the last still window, or start of the first moving one; the unit of the 3.5 threshold is not stated |
| Figure 4K normalization | Minus or divided by the timely mean, per neuron or per task |
| Absence claims with no test printed (4F, 4G, 5B, 6C, equal reward rate, adolescent and adult speed) | A test from the paper's Methods, or its confidence intervals for 6C; named as open |

Where the paper gives only words, such as "steep" or "plateaued", the criterion's decision rule is mine and is marked as such. Smaller open details are named in the individual criteria.

**Inconsistencies in the paper**

The header lists 11, and the statistics are recorded as printed. These matter most:
- **Neuron counts:** Figure 4B implies 331 port entry neurons, but Figure 7M has 124 for the same rats. Adolescents show 363 against 235.
- **Figure 7D:** the printed R² of 0.067 does not fit its F value, which gives 0.67. I left R² out of the expected values.
- **Figure 1G:** the printed p is ten times smaller than its F value gives.

**Missing or left out**
- The analysis code is what the claims most lacked. The author should check it for the open details first.
- The paper does not say which sessions were excluded (62 used against 79 in Table 1 for adults). For the 5-s task it reports 26 sessions, and Table 1 lists 19.
- I wrote no claims for the reward-rate and trial-duration panels of Figure 2, supplement 2, because the reference value for the reward-rate test is not given.
- I also wrote none for the training effects within non-implanted rats (Figure 7, supplement 4B, C, F and G).

## End of run

13 turns, 5 minutes, $2.16 at API prices, result: success.
