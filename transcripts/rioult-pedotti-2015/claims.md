# rioult-pedotti-2015 · claims · run 51056169791

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims | head -80; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la . paper claims; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl mp5s3 . --include=* 2>/dev/null | head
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
[... 340 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la . paper claims; wc paper/*; cat papers/datasets/rioult-pedotti-2015.yaml papers/match/dryad-mp5s3.yaml; grep -n -A25 'rioult' papers/manifest.yaml; grep -n -B8 -A12 mp5s3 targets/dryad.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt; cat papers/datasets/rioult-pedotti-2015.yaml papers/match/dryad-mp5s3.yaml; grep -n -A12 'rioult' papers/manifest.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; which pdftoppm pdftotext; python -c "import fitz" ; python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def f(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'mp5s3' in v for v in o.values()):
            print({k:(v if len(str(v))<1500 else str(v)[:1500]) for k,v in o.items() if 'file' not in k.lower()}); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
grep -n -i -E "code|github|supp|dryad" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy import stats as s
except ImportError:
    raise SystemExit("no scipy")
for F,a,b in [(2.557,16,168),(7.398,2,20),(1.980,12,150),(1.974,14,140),(2.645,21,168),(1.157,14,140),(1.090,21,161)]: print(F,a,b,s.f.sf(F,a,b))
for t in (.2820,1.907): print(t,2*s.t.sf(t,4))
G=dict(ctl=(160.1,8.34,7),plc=(117.2,4.8,8),pka=(148.5,5.1,5),d1ag=(154.4,12.8,4),d2ag=(162.9,9.82,11),ag=(150.3,9.81,5))
import itertools
for a,b in itertools.combinations(G,2):
    (m,e,n),(M,E,N)=G[a],G[b]
    f=lambda ev:s.ttest_ind_from_stats(m,e*n**.5,n,M,E*N**.5,N,equal_var=ev).pvalue
    print(a,b,"student %.4f welch %.4f"%(f(True),f(False)))
for k,(m,e,n) in dict(ag=(1.03,.113,7),plc=(1.01,.07,9),d2=(.995,.061,10),d1ag=(.99,.11,4),d2ag=(1.01,.065,13)).items(): print(k,2*s.t.sf(abs(m-1)/e,n-1))
E
```

```
Exit code 1
no scipy
```

**Agent calls Bash**

```bash
pip install --target "$TMPDIR/sp" scipy 2>&1 | tail -1; cat > "$TMPDIR/c.py" <<'E'
from scipy import stats as s
import itertools
for F,a,b in [(2.557,16,168),(7.398,2,20),(1.980,12,150),(1.974,14,140),(2.645,21,168),(1.157,14,140),(1.090,21,161)]: print(F,a,b,s.f.sf(F,a,b))
for t in (.2820,1.907): print(t,2*s.t.sf(t,4))
G=dict(ctl=(160.1,8.34,7),plc=(117.2,4.8,8),pka=(148.5,5.1,5),d1ag=(154.4,12.8,4),d2ag=(162.9,9.82,11),ag=(150.3,9.81,5))
for a,b in itertools.combinations(G,2):
    (m,e,n),(M,E,N)=G[a],G[b]
    f=lambda ev:s.ttest_ind_from_stats(m,e*n**.5,n,M,E*N**.5,N,equal_var=ev).pvalue
    print(a,b,"student %.4f welch %.4f"%(f(True),f(False)))
for k,(m,e,n) in dict(ag=(1.03,.113,7),plc=(1.01,.07,9),d2=(.995,.061,10),d1ag=(.99,.11,4),d2ag=(1.01,.065,13)).items(): print(k,2*s.t.sf(abs(m-1)/e,n-1))
E
PYTHONPATH="$TMPDIR/sp" python "$TMPDIR/c.py"
```

```
Successfully installed numpy-2.5.5 scipy-1.18.1
2.557 16 168 0.0014642805605792496
7.398 2 20 0.003935561785744212
1.98 12 150 0.02968336361263195
1.974 14 140 0.02387060358293652
2.645 21 168 0.0002999762522113326
1.157 14 140 0.3150639562369261
1.09 21 161 0.36363669397528375
0.282 0.7919324051886882
1.907 0.12919184167059083
ctl plc student 0.0005 welch 0.0013
ctl pka student 0.3107 welch 0.2646
ctl d1ag student 0.7054 welch 0.7228
ctl d2ag student 0.8446 welch 0.8307
ctl ag student 0.4646 welch 0.4665
plc pka student 0.0013 welch 0.0013
plc d1ag student 0.0072 welch 0.0548
plc d2ag student 0.0017 welch 0.0009
plc ag student 0.0060 welch 0.0233
pka d1ag student 0.6549 welch 0.6908
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/rioult-pedotti-2015.yaml <<'E'
# Claims for Rioult-Pedotti et al. (2015), "Dopamine Promotes Motor Cortex Plasticity and
# Motor Skill Learning via PLC Activation", PLoS ONE, doi:10.1371/journal.pone.0124986.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the open access JATS text of the version of record from Europe PMC
# (PMC4418826), flattened, with main text, Material and Methods, Results, figure legends and
# Discussion. No PDF or figure image was supplied, so nothing here was read from a plot. The
# text cites no supplement and links no analysis code. Of the dataset (Dryad mp5s3) only
# the title and the descriptions quoted in papers/match/dryad-mp5s3.yaml were read.
#
# Data the paper used
# Subjects: adult male Long-Evans rats, 8 to 10 weeks old.
# Behaviour: single pellet reaching task. Success rate is successful trials over all trials in
# a session (100 trials; the first session, 50 trials, set the preferred forelimb). Latency is
# the time between pellet removal and the next door opening, an index of motivation.
# - Fig 2A, minipump infusion during learning: PLC inhibitor U-73122 (N = 6), PKA inhibitor
#   H-89 (N = 6), controls (N = 12). The Results call the controls vehicle-treated; the legend
#   calls the black curve inactive PLC inhibitor U-73343.
# - Fig 2B, cannula injection on training days 2 and 3: PLC inhibitor, PKA inhibitor, control.
#   The text gives no group sizes; F (12, 150) implies 28 rats and 7 sessions.
# - Fig 3A, minipump PLC inhibitor after learning (N = 5), sessions 6-8 against 9-13.
# - Fig 4A, injections on days 2 and 3: D1 antagonist SCH23390 (N = 9), SCH23390 + PLC agonist
#   m-3m3fbs (N = 7), control (N = 7).
# - Fig 4B, the same design: D2 antagonist raclopride (N = 10), raclopride + m-3m3fbs (N = 6),
#   m-3m3fbs alone (N = 6), control (N = 6).
# Slices: field potential peak amplitude in M1 layer II/III horizontal connections. LTP is
# amplitude after repeated theta burst stimulation (saturation), as % of baseline.
# - Fig 2C-E and 5A: control (N = 7), PLC inhibitor (N = 8), PKA inhibitor (N = 5), D1
#   antagonist + agonist (N = 4), D2 antagonist + agonist (N = 11), agonist alone (N = 5).
# - Fig 3B and 5B: amplitude before and after drug application, without LTP induction.
#
# Methods shared by the criteria, and what the paper leaves open
# ANOVA. Statistical Analysis fixes a repeated measures ANOVA with training day within
#   subjects, group between subjects, and their interaction; post hoc Dunnett's tests against
#   control when group or the interaction is significant; two-tailed, significant at 5% or
#   less; GraphPad Prism 6. The printed degrees of freedom are whole, so no sphericity
#   correction is used.
# DUNNETT. The paper does not give the error term or the family. The equal width of the
#   printed intervals across sessions shows one standard error pooled over sessions. Readings
#   of the error term: (a) subject and residual sums of squares pooled; (b) the residual
#   (subject by session) mean square. Family: the comparisons with control within a session,
#   as the paper tests groups against control session by session. The printed intervals can
#   show which reading was used.
# SESSIONS. The number of sessions in each ANOVA follows from its degrees of freedom: 9 in
#   Fig 2A, 7 in Fig 2B, 8 in Fig 4A and 4B. The text says 8 successive days (Fig 2A) and 7
#   successive days (cannula groups), and does not say whether the forelimb preference session
#   is the extra one. Readings of "training session k" where there is an extra session:
#   (a) the k-th of the sessions analysed; (b) the k-th after the preference session.
# LTP. The test for LTP comparisons is not named, and Statistical Analysis covers behaviour
#   only. The paper reports pairwise p-values with means, and the only two-sample test it
#   names is a t-test (Results, Fig 3A). Groups are separate recordings, so an unpaired
#   two-tailed t-test is used. Readings: (a) Student's, equal variances; (b) Welch's. From the
#   printed means, errors and N, (a) gives p = 0.31 for PKA inhibitor against control and
#   0.84 for D2 antagonist + agonist against control, close to the print (0.31, 0.85), so (a)
#   is the test for claims of absence and (b) is a variant. The window over which saturated
#   LTP is averaged is also open. Readings: (a) the value per recording as deposited, if
#   there is one; (b) the mean of the last 10 responses after the last induction (10 is the
#   number averaged in the example traces, Fig 2 legend). N is not defined as slices or rats.
# SPREAD. "Error bars indicate SEM" is said of the behaviour figures; the ± of the slice
#   values is not defined and is read as SEM.
# Tolerances: half the width of the confidence interval for mean differences, and the printed
#   ± for slice means, as these are the paper's own uncertainties. The notebook also says
#   whether each value is within 10%.
schema_version: 2
paper: doi:10.1371/journal.pone.0124986
claims:
- id: fig2a-plc-inhibitor-impairs-learning
  statement: Continuous infusion of the PLC inhibitor U-73122 into M1 during training impairs
    acquisition of the reaching skill. Success rate shows a group by session interaction and is
    below control in training sessions 5, 6, 7 and 9.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A left
  quote: Learning curves as illustrated in Fig 2 indicate a significant impairment of skill
    acquisition in animals that received intracortical infusion of the PLC inhibitor U73122
  statistics:
  - about: group by session interaction, success rate
    test: repeated measures ANOVA
    statistic: F (16, 168) = 2.557
    p: 0.0015
    n: 6 PLC inhibitor, 6 PKA inhibitor and 12 control rats
  - about: PLC inhibitor minus control, session 5
    test: Dunnett's test
    ci: {low: -26.55, high: -1.977}
  - about: PLC inhibitor minus control, session 6
    test: Dunnett's test
    ci: {low: -31.59, high: -7.016}
  - about: PLC inhibitor minus control, session 7
    test: Dunnett's test
    ci: {low: -25.64, high: -1.067}
  - about: PLC inhibitor minus control, session 9
    test: Dunnett's test
    ci: {low: -25.71, high: -1.141}
  expected:
  - {quantity: "mean difference in success rate, PLC inhibitor minus control, session 5", value: -14.26, tolerance: 12.29, unit: percentage points}
  - {quantity: "mean difference in success rate, PLC inhibitor minus control, session 6", value: -19.30, tolerance: 12.29, unit: percentage points}
  - {quantity: "mean difference in success rate, PLC inhibitor minus control, session 7", value: -13.35, tolerance: 12.29, unit: percentage points}
  - {quantity: "mean difference in success rate, PLC inhibitor minus control, session 9", value: -13.43, tolerance: 12.29, unit: percentage points}
  criterion: Repeated measures ANOVA of success rate on group (PLC inhibitor, PKA inhibitor,
    control) and session (9), then Dunnett's tests against control (Statistical Analysis; ANOVA,
    DUNNETT and SESSIONS notes at the top). Reproduced when the interaction has p <= 0.05, the four
    differences are within tolerance, and Dunnett's test finds PLC inhibitor below control in
    sessions 5, 6, 7 and 9 under one of the named readings. Partially reproduced when the
    interaction is significant and PLC inhibitor is below control in at least one but not all of
    these sessions. Not reproduced otherwise.
- id: fig2a-pka-inhibitor-no-effect-on-learning
  statement: Continuous infusion of the PKA inhibitor H-89 into M1 during training has no effect on
    acquisition of the reaching skill.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A left
  quote: while infusion of PKA inhibitor H89 had no effect
  criterion: A claim of absence, judged on the paper's test, Dunnett's test of PKA inhibitor
    against control in each of the 9 sessions after the ANOVA of
    fig2a-plc-inhibitor-impairs-learning (Statistical Analysis; DUNNETT note). Reproduced when
    no session has p <= 0.05; not reproduced when any does. The paper prints no p-value for this
    comparison. If the two error terms disagree, the one that gives the printed PLC inhibitor
    intervals decides. The mean differences and their intervals are reported either way.
- id: fig2a-plc-inhibitor-longer-latency
  statement: Intervals between reaching trials are longer in PLC inhibitor-treated rats than in
    controls in all training sessions, with a main effect of group and significant post hoc
    differences in sessions 3, 4 and 6.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A right
  quote: They were significantly longer in all training sessions in PLC inhibitor-treated rats as
    compared with vehicle-treated controls
  statistics:
  - about: main effect of group, latency
    test: repeated measures ANOVA
    statistic: F (2, 20) = 7.398
    p: 0.0039
    n: 23 rats, from the degrees of freedom
  - about: PLC inhibitor minus control, session 3
    test: Dunnett's test
    ci: {low: 2.891, high: 12.93}
  - about: PLC inhibitor minus control, session 4
    test: Dunnett's test
    ci: {low: 0.9507, high: 10.99}
  - about: PLC inhibitor minus control, session 6
    test: Dunnett's test
    ci: {low: 1.959, high: 12.00}
  expected:
  - {quantity: "mean difference in latency, PLC inhibitor minus control, session 3 (the text gives no unit)", value: 7.910, tolerance: 5.02}
  - {quantity: "mean difference in latency, PLC inhibitor minus control, session 4 (the text gives no unit)", value: 5.970, tolerance: 5.02}
  - {quantity: "mean difference in latency, PLC inhibitor minus control, session 6 (the text gives no unit)", value: 6.978, tolerance: 5.02}
  criterion: Repeated measures ANOVA of latency on group and session, then Dunnett's tests against
    control (Statistical Analysis; notes at the top). The error degrees of freedom imply 23 of the
    24 rats; the text does not say which is left out or why, so rats with complete latency data
    are used. The text says the latencies were significantly longer in all sessions but lists
    post hoc results for sessions 3, 4 and 6 only. Readings are (a) a main effect of group with
    the PLC inhibitor mean above control in every session; (b) a main effect of group with
    Dunnett's test significant in sessions 3, 4 and 6. Reproduced when the group effect has
    p <= 0.05, the three differences are within tolerance, and (a) or (b) holds. Partially
    reproduced when only the group effect holds, with the PLC inhibitor mean over sessions above
    control. Not reproduced otherwise. The notebook lists every session with a significant test.
- id: fig2a-pka-inhibitor-latency-unaffected
  statement: Intervals between reaching trials are unaffected by continuous infusion of the PKA
    inhibitor.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A right
  quote: but were unaffected in PKA inhibitor-treated rats
  criterion: A claim of absence, judged on Dunnett's test of PKA inhibitor against control in each
    session, after the ANOVA of fig2a-plc-inhibitor-longer-latency (Statistical Analysis; DUNNETT
    note). Reproduced when no session has p <= 0.05; not reproduced when any does. The paper
    prints no p-value for this comparison. If the two error terms disagree, the one that gives the
    printed PLC inhibitor intervals decides. The differences are reported either way.
- id: fig2b-acute-plc-inhibitor-impairs-learning
  statement: Injection of the PLC inhibitor, but not the PKA inhibitor, into M1 on training days 2
    and 3 impairs skill acquisition. The group by session interaction is significant, but no
    group differs from control in post hoc tests.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2B
  quote: Skill acquisition was impaired in the presence of PLC- but not PKA inhibitor compared to
    control rats ... This data set revealed a significant interaction of group and time ... but
    post hoc tests comparing the groups individually to control were not significant
  statistics:
  - about: group by session interaction, success rate
    test: repeated measures ANOVA
    statistic: F (12, 150) = 1.980
    p: 0.0297
    n: 28 rats, from the degrees of freedom
  - about: each inhibitor group against control
    test: Dunnett's test
    p: 0.8
    p_relation: ">"
  criterion: Repeated measures ANOVA of success rate on group (PLC inhibitor, PKA inhibitor,
    control) and session (7), then Dunnett's tests against control (Statistical Analysis). The
    post hoc result "p>0.8" can be read as (a) tests in each session; (b) one test per group on
    the mean over sessions, as the text says the groups were compared individually to control.
    The sessions in which the impairment is meant can be read as (a) days 2 and 3, the injection
    days; (b) days 2 to 7. Reproduced when the interaction has p <= 0.05, the PLC inhibitor mean
    is below control over the sessions of one reading, and no post hoc test is significant under
    one reading. Partially reproduced when the interaction is significant with the PLC inhibitor
    mean below control but a post hoc test is significant under both readings. Not reproduced
    otherwise. Whether the post hoc p-values exceed 0.8 is reported.
- id: fig2b-no-improvement-day-2-to-3
  statement: With acute PLC inhibitor injections, success does not improve between training days 2
    and 3, the injection days.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2B inset
  quote: The inset in Fig 2B emphasizes the lack of success improvement between days 2 and 3.
  criterion: The rate of learning is the change in success rate from one day to the next (Fig 2B
    legend), taken per rat and averaged by group. The paper reports no test, does not name the
    group in this sentence, and does not say what counts as a lack of improvement. The group is
    read as PLC inhibitor, the one the paragraph calls impaired. Readings are (a) its mean
    change from day 2 to day 3 is zero or below; (b) that change is smaller than the control
    group's change from day 2 to day 3 and smaller than its own changes from day 1 to 2, 3 to 4
    and 4 to 5, the intervals the legend names. Reproduced when (a) or (b) holds; not reproduced
    otherwise. The changes for all three groups are shown with their SEM.
- id: fig2b-latency-no-group-difference
  statement: With acute injections of PLC or PKA inhibitor, intervals between reaching trials do not
    differ between groups.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2B
  quote: There were no differences between groups with respect to the time intervals between reaching
    trials.
  criterion: A claim of absence, judged on the repeated measures ANOVA of latency on group and
    session (Statistical Analysis). Reproduced when neither the group effect nor the interaction
    has p <= 0.05. When either does, the paper's procedure goes on to Dunnett's tests against
    control, and the claim is reproduced only if none is significant; otherwise it is not
    reproduced. The paper prints no statistics for this result.
- id: fig2c-plc-inhibitor-reduces-ltp
  statement: Saturated LTP in M1 layer II/III horizontal connections is lower with the PLC inhibitor
    (117.2% of baseline) than in control slices (160.1%).
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 2; Figure 2C and 2E
  quote: LTP saturation was significantly reduced when PLC was blocked with U-73122 (117.2±4.8%, N =
    8), as compared to the control condition (160.1±8.34%, N = 7, p = 0.0012
  statistics:
  - about: PLC inhibitor against control
    test: not named
    p: 0.0012
    n: 8 PLC inhibitor and 7 control recordings
  expected:
  - {quantity: LTP with PLC inhibitor, value: 117.2, tolerance: 4.8, unit: "% of baseline"}
  - {quantity: LTP in control, value: 160.1, tolerance: 8.34, unit: "% of baseline"}
  criterion: Field potential peak amplitude at LTP saturation as a percentage of baseline (Fig 2
    legend; LTP induction), compared by an unpaired two-tailed t-test (test and averaging window
    are open, see the LTP note for the readings). Reproduced when, under one reading, PLC inhibitor
    is below control with p <= 0.05 and both means are within tolerance. Partially reproduced when
    the test holds but a mean is outside tolerance. Not reproduced otherwise.
- id: fig2d-pka-inhibitor-ltp-unchanged
  statement: Saturated LTP with the PKA inhibitor (148.5% of baseline) does not differ significantly
    from control.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 2; Figure 2D and 2E
  quote: Superfusion of slices with the PKA inhibitor H-89 resulted in LTP that was not significantly
    different from control LTP (148.5%±5.1%, N = 5, p = 0.31
  statistics:
  - about: PKA inhibitor against control
    test: not named
    p: 0.31
    n: 5 PKA inhibitor and 7 control recordings
  expected:
    quantity: LTP with PKA inhibitor
    value: 148.5
    tolerance: 5.1
    unit: "% of baseline"
  criterion: A claim of absence. LTP as in fig2c-plc-inhibitor-reduces-ltp, PKA inhibitor against
    control by Student's unpaired two-tailed t-test at 0.05 (LTP note), with Welch's test as a
    variant. Reproduced when p > 0.05 and the mean is within tolerance; partially reproduced when
    p > 0.05 but the mean is outside; not reproduced when p <= 0.05. The difference is reported.
- id: fig2e-pka-above-plc-inhibitor-ltp
  statement: Saturated LTP is higher with the PKA inhibitor than with the PLC inhibitor.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 2; Figure 2E
  quote: but significantly different from LTP in the presence of the PLC inhibitor (p = 0.0027
  statistics:
  - about: PKA inhibitor against PLC inhibitor
    test: not named
    p: 0.0027
    n: 5 PKA inhibitor and 8 PLC inhibitor recordings
  criterion: LTP as in fig2c-plc-inhibitor-reduces-ltp, PKA inhibitor against PLC inhibitor by an
    unpaired two-tailed t-test (LTP note for the readings). Reproduced when, under one reading,
    the PKA inhibitor mean is higher with p <= 0.05; not reproduced otherwise.
- id: fig3a-plc-inhibitor-no-effect-on-learned-success
  statement: Once the task has been learned, continuous infusion of the PLC inhibitor does not change
    reaching success.
  source: Results, PLC inhibitor has no effect on movement execution and M1 synaptic transmission,
    paragraph 1; Figure 3A left
  quote: Reaching performance was not affected when PLC was blocked (N = 5, t-test comparing the means
    of sessions 6–8 and sessions 9–13, t(4) = 0.2820, p = 0.79
  statistics:
  - about: success rate, sessions 6-8 against 9-13
    test: t-test
    statistic: t(4) = 0.2820
    p: 0.79
    n: 5 rats
  criterion: A claim of absence. Per rat, the mean success rate over sessions 6-8 and over sessions
    9-13, compared by a two-tailed t-test (Results, same paragraph), paired because 4 degrees of
    freedom with 5 rats allow only a paired test. Reproduced when p > 0.05; not reproduced when
    p <= 0.05. The mean change and the t statistic are reported against the printed one.
- id: fig3a-plc-inhibitor-no-effect-on-learned-latency
  statement: Once the task has been learned, continuous infusion of the PLC inhibitor does not change
    intertrial latency.
  source: Results, PLC inhibitor has no effect on movement execution and M1 synaptic transmission,
    paragraph 1; Figure 3A right
  quote: Likewise, the intertrial latencies remained unaffected (t(4) = 1.907, p = 0.13
  statistics:
  - about: latency, sessions 6-8 against 9-13
    test: t-test
    statistic: t(4) = 1.907
    p: 0.13
    n: 5 rats
  criterion: A claim of absence, tested as fig3a-plc-inhibitor-no-effect-on-learned-success with
    latency in place of success rate. Reproduced when p > 0.05; not reproduced when p <= 0.05. The
    mean change and the t statistic are reported against the printed one.
- id: fig3b-plc-inhibitor-baseline-transmission-unchanged
  statement: The PLC inhibitor does not change baseline field potential amplitude in M1 layer II/III
    horizontal connections (0.788 mV before, 0.784 mV after).
  source: Results, PLC inhibitor has no effect on movement execution and M1 synaptic transmission,
    paragraph 2; Figure 3B
  quote: remained unchanged in shape and amplitude ... baseline 0.788±0.050 mV, N = 9; PLC inhibitor
    0,784±0.052 mV, N = 9, p = 0.48
  statistics:
  - about: amplitude before against after PLC inhibitor
    test: not named
    p: 0.48
    n: 9 recordings
  expected:
  - {quantity: field potential amplitude at baseline, value: 0.788, tolerance: 0.050, unit: mV}
  - {quantity: field potential amplitude with PLC inhibitor, value: 0.784, tolerance: 0.052, unit: mV}
  criterion: A claim of absence. The test is not named; amplitudes were recorded before and after
    superfusion in the same recordings (Results, same paragraph), so a paired two-tailed t-test at
    0.05 is used. Reproduced when p > 0.05 and both means are within tolerance; partially
    reproduced when p > 0.05 but a mean is outside; not reproduced when p <= 0.05. The averaging
    window is not given, so the deposited value per recording is used. Shape is shown by example
    traces only, with no measure, and is not judged.
- id: text-pka-inhibitor-baseline-transmission-unchanged
  statement: The PKA inhibitor does not change baseline field potential amplitude (1.15 mV before,
    1.16 mV after).
  source: Results, PLC inhibitor has no effect on movement execution and M1 synaptic transmission,
    paragraph 2 (no figure panel)
  quote: remained unchanged in shape and amplitude ... baseline 1.15±0.048 mV, PKA inhibitor
    1.16±0.049 mV, N = 5, p = 0.61
  statistics:
  - about: amplitude before against after PKA inhibitor
    test: not named
    p: 0.61
    n: 5 recordings
  expected:
  - {quantity: field potential amplitude at baseline, value: 1.15, tolerance: 0.048, unit: mV}
  - {quantity: field potential amplitude with PKA inhibitor, value: 1.16, tolerance: 0.049, unit: mV}
  criterion: A claim of absence, tested and judged as
    fig3b-plc-inhibitor-baseline-transmission-unchanged, on the PKA inhibitor recordings.
- id: fig4a-d1-antagonist-impairs-learning
  statement: The D1 antagonist SCH23390 injected into M1 on training days 2 and 3 impairs skill
    learning. Success rate shows a group by session interaction and is below control in training
    sessions 3 and 4.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4A left
  quote: DA receptor antagonists alone significantly impaired skill learning compared to control ...
    significant post-hoc Dunnett’s test between SCH 23390 and control for training session 3
  statistics:
  - about: group by session interaction, success rate
    test: repeated measures ANOVA
    statistic: F (14, 140) = 1.974
    p: 0.0238
    n: 9 SCH23390, 7 SCH23390 + m-3m3fbs and 7 control rats
  - about: SCH23390 minus control, session 3
    test: Dunnett's test
    ci: {low: -23.41, high: -0.8420}
  - about: SCH23390 minus control, session 4
    test: Dunnett's test
    ci: {low: -23.86, high: -1.290}
  expected:
  - {quantity: "mean difference in success rate, SCH23390 minus control, session 3", value: -12.13, tolerance: 11.28, unit: percentage points}
  - {quantity: "mean difference in success rate, SCH23390 minus control, session 4", value: -12.57, tolerance: 11.28, unit: percentage points}
  criterion: Repeated measures ANOVA of success rate on group (SCH23390, SCH23390 + m-3m3fbs,
    control) and session (8), then Dunnett's tests against control (Statistical Analysis; DUNNETT
    and SESSIONS notes for the readings). Reproduced when the interaction has p <= 0.05, both
    differences are within tolerance, and Dunnett's test finds SCH23390 below control in sessions 3
    and 4 under one of the named readings. Partially reproduced when the interaction is significant
    and SCH23390 is below control in one of the two. Not reproduced otherwise.
- id: fig4a-plc-agonist-prevents-d1-deficit
  statement: Co-administration of the PLC agonist m-3m3fbs prevents the learning deficit caused by the
    D1 antagonist, so that success in the co-treated group does not differ from control.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4A left
  quote: learning deficits were prevented by co-administration of the PLC agonist m-3m3fbs ... All
    Dunnett’s test for comparisons between DA-antagonist+PLC-agonist groups and control were not
    significant.
  depends_on:
  - fig4a-d1-antagonist-impairs-learning
  criterion: A claim of absence, judged on the paper's test, Dunnett's test of SCH23390 + m-3m3fbs
    against control in each session after the ANOVA of fig4a-d1-antagonist-impairs-learning.
    Reproduced when no session has p <= 0.05 and the deficit it prevents is at least partially
    reproduced in that claim; not reproduced when any session is significant. If the two error
    terms disagree, the one that gives the printed SCH23390 intervals decides. The paper does not
    test the co-treated group against SCH23390 alone; that difference is reported, not judged.
- id: fig4b-d2-antagonist-impairs-learning
  statement: The D2 antagonist raclopride injected into M1 on training days 2 and 3 impairs skill
    learning. Success rate shows a group by session interaction and is below control in training
    session 3.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4B left
  quote: DA receptor antagonists alone significantly impaired skill learning compared to control ...
    significant post-hoc Dunnett’s test between raclopride and control for training session 3
  statistics:
  - about: group by session interaction, success rate
    test: repeated measures ANOVA
    statistic: F (21, 168) = 2.645
    p: 0.0003
    n: 10 raclopride, 6 raclopride + m-3m3fbs, 6 m-3m3fbs and 6 control rats
  - about: raclopride minus control, session 3
    test: Dunnett's test
    ci: {low: -30.71, high: -3.286}
  expected:
    quantity: mean difference in success rate, raclopride minus control, session 3
    value: -17.00
    tolerance: 13.71
    unit: percentage points
  criterion: Repeated measures ANOVA of success rate on group (raclopride, raclopride + m-3m3fbs,
    m-3m3fbs alone, control) and session (8), then Dunnett's tests against control (Statistical
    Analysis; DUNNETT and SESSIONS notes for the readings). Reproduced when the interaction has
    p <= 0.05, the difference is within tolerance, and Dunnett's test finds raclopride below
    control in session 3 under one of the named readings. Partially reproduced when the interaction
    is significant and raclopride is below control in another session only. Not reproduced
    otherwise.
- id: fig4b-plc-agonist-prevents-d2-deficit
  statement: Co-administration of the PLC agonist m-3m3fbs prevents the learning deficit caused by the
    D2 antagonist, so that success in the co-treated group does not differ from control.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4B left
  quote: learning deficits were prevented by co-administration of the PLC agonist m-3m3fbs ... All
    Dunnett’s test for comparisons between DA-antagonist+PLC-agonist groups and control were not
    significant.
  depends_on:
  - fig4b-d2-antagonist-impairs-learning
  criterion: A claim of absence, judged on Dunnett's test of raclopride + m-3m3fbs against control in
    each session after the ANOVA of fig4b-d2-antagonist-impairs-learning. Reproduced when no
    session has p <= 0.05 and the deficit it prevents is at least partially reproduced in that
    claim; not reproduced when any session is significant. If the two error terms disagree, the one
    that gives the printed raclopride interval decides. The paper does not test the co-treated
    group against raclopride alone; that difference is reported, not judged.
- id: fig4b-plc-agonist-alone-no-effect
  statement: The PLC agonist m-3m3fbs alone does not change the learning curve compared with vehicle.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4B left
  quote: The learning curves of PLC agonist treated rats and vehicle treated controls were not
    significantly different (post-hoc Dunnett’s tests were not significant
  criterion: A claim of absence, judged on Dunnett's test of m-3m3fbs alone against control in each
    session after the ANOVA of fig4b-d2-antagonist-impairs-learning. Reproduced when no session has
    p <= 0.05; not reproduced when any does. If the two error terms disagree, the one that gives
    the printed raclopride interval decides. The differences are reported.
- id: fig4a-latency-unaffected
  statement: Intertrial latencies are unaffected by the D1 antagonist, alone or with the PLC agonist.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4A right
  quote: were not significantly different from vehicle-treated controls (SCH23390 experiment group by
    time effect
  statistics:
  - about: group by session interaction, latency
    test: repeated measures ANOVA
    statistic: F (14, 140) = 1.157
    p: 0.34
    n: 9 SCH23390, 7 SCH23390 + m-3m3fbs and 7 control rats
  criterion: A claim of absence, judged on the group by session interaction in the repeated measures
    ANOVA of latency, the effect the paper reports. Reproduced when p > 0.05; not reproduced when
    p <= 0.05. The group main effect, which the paper does not print, is shown as a variant. The
    printed F and degrees of freedom give p = 0.32, not the printed 0.34, so the F value is the one
    to compare.
- id: fig4b-latency-unaffected
  statement: Intertrial latencies are unaffected by the D2 antagonist, the PLC agonist, or the two
    together.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 1; Figure 4B right
  quote: Intertrial latencies in rats treated with DA-receptor antagonists, PLC agonist, and PLC
    agonist combined with DA antagonists were not significantly different from vehicle-treated
    controls
  statistics:
  - about: group by session interaction, latency
    test: repeated measures ANOVA
    statistic: F (21, 161) = 1.090
    p: 0.36
    n: 27 rats, from the degrees of freedom
  criterion: A claim of absence, judged on the group by session interaction in the repeated measures
    ANOVA of latency, the effect the paper reports. Reproduced when p > 0.05; not reproduced when
    p <= 0.05. The degrees of freedom imply 27 of the 28 rats; the text does not say which is left
    out, so rats with complete latency data are used. The group main effect is shown as a variant.
- id: fig5a-d2-antagonist-reduces-ltp
  statement: Blocking D2 receptors with raclopride reduces LTP in M1.
  source: Discussion, paragraph 3; Figure 5A right (yellow bar)
  quote: The results of this study demonstrate that blocking D2 receptors impaired skill acquisition
    and reduced long-term potentiation (LTP) within M1
  criterion: The text gives no value, N or test for this group, and elsewhere credits the LTP
    impairment by D1 and D2 antagonists to an earlier study (reference 15), so the bar may show
    earlier data. Saturated LTP with raclopride alone against control, by the unpaired two-tailed
    t-test used for the other groups (LTP note for the readings). Reproduced when, under one
    reading, raclopride is below control with p <= 0.05; not reproduced otherwise.
- id: fig5a-plc-agonist-rescues-ltp-d1
  statement: With the PLC agonist added to the D1 antagonist, saturated LTP (154.4% of baseline) is
    comparable to control.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 2; Figure 5A right
  quote: resulted in levels of LTP (154.4±12.8, N = 4 and 162.9±9.82%, N = 11 respectively; Fig 5A
    left) comparable to controls (160.1±8.34%, N = 7, P = 0.35 and p = 0.85 respectively
  statistics:
  - about: D1 antagonist + PLC agonist against control
    test: not named
    p: 0.35
    n: 4 co-treated and 7 control recordings
  expected:
    quantity: LTP with D1 antagonist + PLC agonist
    value: 154.4
    tolerance: 12.8
    unit: "% of baseline"
  criterion: A claim of absence. LTP as in fig2c-plc-inhibitor-reduces-ltp, co-treated against
    control by Student's unpaired two-tailed t-test at 0.05, with Welch's test as a variant (LTP
    note). Reproduced when p > 0.05 and the mean is within tolerance; partially reproduced when
    p > 0.05 but the mean is outside; not reproduced when p <= 0.05. The printed means, errors and
    N give p = 0.71 by Student's test, not 0.35, so the printed p-value is not a target.
- id: fig5a-plc-agonist-rescues-ltp-d2
  statement: With the PLC agonist added to the D2 antagonist, saturated LTP (162.9% of baseline) is
    comparable to control.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 2; Figure 5A
  quote: resulted in levels of LTP (154.4±12.8, N = 4 and 162.9±9.82%, N = 11 respectively; Fig 5A
    left) comparable to controls (160.1±8.34%, N = 7, P = 0.35 and p = 0.85 respectively
  statistics:
  - about: D2 antagonist + PLC agonist against control
    test: not named
    p: 0.85
    n: 11 co-treated and 7 control recordings
  expected:
    quantity: LTP with D2 antagonist + PLC agonist
    value: 162.9
    tolerance: 9.82
    unit: "% of baseline"
  criterion: A claim of absence, tested and judged as fig5a-plc-agonist-rescues-ltp-d1, on the
    recordings with raclopride + m-3m3fbs.
- id: fig5a-plc-agonist-alone-ltp-unchanged
  statement: The PLC agonist alone does not affect LTP saturation (150.3% of baseline).
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 2; Figure 5A and its legend
  quote: m-3m3fbs alone did not affect LTP saturation (green).
  statistics:
  - about: first of two p-values printed for m-3m3fbs alone; the comparison is not clear
    test: not named
    p: 0.42
    n: 5 m-3m3fbs recordings; the other group is not clear
  - about: second of two p-values printed for m-3m3fbs alone; the comparison is not clear
    test: not named
    p: 0.68
    n: 5 m-3m3fbs recordings; the other group is not clear
  expected:
    quantity: LTP with PLC agonist alone
    value: 150.3
    tolerance: 9.81
    unit: "% of baseline"
  criterion: A claim of absence. The legend's statement needs a comparison with control, so LTP with
    m-3m3fbs alone is compared with control by Student's unpaired two-tailed t-test at 0.05, with
    Welch's test as a variant (LTP note). Reproduced when p > 0.05 and the mean is within tolerance;
    partially reproduced when p > 0.05 but the mean is outside; not reproduced when p <= 0.05. The
    two p-values in the Results ("p = 0.42 and p = 0.68 respectively") read as the D1 and D2
    co-treated groups each against m-3m3fbs alone; those two tests are shown as variants.
- id: fig5b-baseline-transmission-unchanged
  statement: Baseline synaptic transmission is not affected by the PLC agonist, the PLC inhibitor, the
    D2 antagonist, or either antagonist combined with the PLC agonist. Amplitude relative to before
    the drug stays close to 1 in all five conditions.
  source: Results, PLC activation prevents DA antagonist-induced learning deficit and LTP,
    paragraph 2; Figure 5B right
  quote: The extracellular FPs remained unchanged in shape and amplitude. The histogram in Fig 5B
    (right) illustrates drug effects as relative change to control condition (before drug
    application)
  statistics:
  - {about: PLC agonist, test: not named, p: 0.85, n: 7 recordings}
  - {about: PLC antagonist, test: not named, p: 0.96, n: 9 recordings}
  - {about: D2 antagonist, test: not named, p: 0.95, n: 10 recordings}
  - {about: D1 antagonist + PLC agonist, test: not named, p: 0.60, n: 4 recordings}
  - {about: D2 antagonist + PLC agonist, test: not named, p: 0.96, n: 13 recordings}
  expected:
  - {quantity: relative amplitude with PLC agonist, value: 1.03, tolerance: 0.113}
  - {quantity: relative amplitude with PLC antagonist, value: 1.01, tolerance: 0.07}
  - {quantity: relative amplitude with D2 antagonist, value: 0.995, tolerance: 0.061}
  - {quantity: relative amplitude with D1 antagonist + PLC agonist, value: 0.99, tolerance: 0.11}
  - {quantity: relative amplitude with D2 antagonist + PLC agonist, value: 1.01, tolerance: 0.065}
  criterion: A claim of absence. Per recording, amplitude after the drug divided by amplitude before
    it (Fig 5 legend). The test is not named; the comparison is with the same recording before the
    drug, so a paired two-tailed t-test of amplitudes before and after at 0.05 is used, as in
    fig3b-plc-inhibitor-baseline-transmission-unchanged, with a one-sample t-test of the ratios
    against 1 as a variant. If only ratios are available, the one-sample test decides. Reproduced
    when no condition has p <= 0.05 and all five ratios are within tolerance; partially reproduced
    when no condition is significant but a ratio is outside; not reproduced when any condition is
    significant. Shape has no measure in the paper and is not judged.
E
python tools/claims_check.py claims/rioult-pedotti-2015.yaml paper/10.1371-journal.pone.0124986.txt
grep -n -i -E "—|rather" claims/rioult-pedotti-2015.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/rioult-pedotti-2015.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c),len(c))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts; rm -rf "$TMPDIR/sp" "$TMPDIR/c.py"
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 11:51 scripts
```

**Agent**

I wrote `claims/rioult-pedotti-2015.yaml` with 26 claims, and the claims checker finds no problems. A second reader still has to check it.

**Text read:** the version of record (PMC4418826, Europe PMC JATS text), with full Methods, Results, legends and Discussion. The text cites no supplement and links no code. No PDF or figure image was supplied, so nothing was read from a plot.

**Counts**

| | Claims (of 26) |
|---|---|
| Quote | 26 |
| Criterion | 26 |
| Statistics | 18 |
| Expected values | 12 |

**Details the paper leaves open, with the readings named**
- **LTP test (not named):** Student's or Welch's unpaired t-test. Claims of absence use Student's, which comes close to two of the printed p-values.
- **LTP averaging window:** the deposited value per recording, or the last 10 responses.
- **Dunnett's error term:** subject and residual pooled, or residual only. Tests are taken within each session.
- **Session numbering (Fig 2A, 4A, 4B):** counted with or without the forelimb preference session.
- **Fig 2A latency:** the text says "all training sessions", but lists post hoc results for sessions 3, 4 and 6 only. Both readings are named.
- **Fig 2B:**
  - The post hoc p > 0.8 is per session or per group.
  - The impairment is on days 2 and 3 or days 2 to 7.
  - "Lack of improvement" has no test, and two readings are named.
- **Baseline transmission test (not named):** a paired t-test, with a one-sample test of the ratios as a variant for Fig 5B.
- **PLC agonist alone, LTP:** it is unclear what p = 0.42 and p = 0.68 compare. The criterion tests against control and shows the other comparisons as variants.

**Printed values that do not agree**
- **D1 antagonist + agonist LTP:** the paper prints p = 0.35, but its own means, errors and N give about 0.71.
- **Fig 4A latency:** the paper prints p = 0.34, but its F value gives 0.32.

**Missing from the paper**
- Group sizes for Fig 2B; the degrees of freedom imply 28 rats in total.
- Which rat is left out of the latency analyses in Fig 2A and Fig 4B.
- The latency unit, and whether N in the slice work means slices or rats.
- Any value, N or test for LTP with the D2 antagonist alone. That bar may show data from the authors' earlier study (reference 15).

## End of run

15 turns, 4 minutes, $1.17 at API prices, result: success.
