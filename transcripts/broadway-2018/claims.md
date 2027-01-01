# broadway-2018 · claims · run 52939480944

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl -i "ds003519\|broadway" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; grep -n -i 'reader' docs/protocol.md | cut -c1-120 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003519.yaml papers/datasets/broadway-2018.yaml; ls tools; git log --stat -1 | head -20
```

```
# Whether each paper OpenNeuro:ds003519 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003519
date: '2026-12-31'
papers:
- doi: 10.3758/s13415-018-0584-6
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: >-
    The dataset's README says the behavioural data of this visual working memory task were
    published in this paper, and the drug, dose, two-session crossover and sample (30 enrolled,
    3 dropouts, 27 left) agree. The paper reports behaviour only; the EEG in the dataset is
[... 94 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 165
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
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
[... 145 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13415-018-0584-6.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 300,372p docs/protocol.md; head -c 9000 claims/aminoff-2015.yaml
```

```
- `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
     procedure well enough to repeat it, and no choice has a defensible basis
     (step 6; see also chance levels, under "Record the attempt").
   - `data_unreadable` and `too_large`.
   - `dataset_missing`: the claim rests on one of the paper's datasets that
     this attempt could not use; the record lists it under
     `missing_datasets`.
   - `not_runnable`: the paper's method cannot be run here, because its
     software cannot be installed in a locked environment or it cannot run
     within the time limit. Say what was tried. For an outside input that is
     public but slow to fetch, use this only when the notebook itself shows
     the fetch does not fit the limit; otherwise test the claim.
   - `other`: say what, for example too few units under the claim's own rule.

   A claim that depends on a blocked claim is blocked for the same reason.

6. Take from the paper what the claims file does not say. When a claim needs
   a method detail the claims file does not give (which trials, which subset,
[... 165 more lines not kept]
```

**Agent**

The text is complete, and the paper cites no supplement or code. Next I'm checking the printed statistics against each other, because the criteria depend on how some of them were computed.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import numpy as np
from scipy import stats as s
F=s.f.sf;T=lambda t,d:2*s.t.sf(abs(t),d)
for f,a,b in [(44.346,2,23),(1.453,1,24),(4.475,2,22),(4.607,2,22),(9.631,1,23),(9.358,1,23)]:
    print(f,a,b,'p',F(f,a,b),'eta',f*a/(f*a+b), 'univ p', F(f,a,2*b+ (2 if b==23 else 2)))
def pr(r,df): t=r*np.sqrt(df/(1-r*r)); return t,T(t,df)
for r,d in [(.451,23),(.357,23),(-.502,23),(-.543,23),(-.243,23),(-.535,18),(.363,18),(-.519,18),(.107,18),(-.492,22),(-.513,22),(-.542,22),(-.606,22),(.245,18),(-.214,18),(.220,23)]: print('r',r,d,pr(r,d))
for t,d in [(1.485,23),(1.334,12),(-.783,11),(.418,19)]: print('t',t,T(t,d))
def meng(r1,r2,rx,N,cap=True):
    z1,z2=np.arctanh(r1),np.arctanh(r2);r2b=(r1*r1+r2*r2)/2
    f=(1-rx)/(2*(1-r2b)); f=min(f,1) if cap else f
    h=(1-f*r2b)/(1-r2b); se=np.sqrt(2*(1-rx)*h/(N-3)); d=z1-z2
    return d/se,d-1.96*se,d+1.96*se,f
print(meng(-.502,.357,-.243,25),meng(-.535,.363,.107,20))
r=np.array([.058,.220,.115,.451,.028,.196]);ic=np.array([.880,.665,.235,.318,.160,.627,.158,.112,-.016,.445,.621,.430,.634,.628,.663])
z=np.arctanh(r);r2=(r**2).mean()
for n,rx in [('median',np.median(ic)),('mean',ic.mean())]:
    f=min(1,(1-rx)/(2*(1-r2)));h=(1-f*r2)/(1-r2);c=22*((z-z.mean())**2).sum()/((1-rx)*h);print('chi',n,rx,c,s.chi2.sf(c,5))
# KDD: raw vs z covariate
m=(13*-.175+12*.110)/25
ss=12*(13*.131**2)+11*(12*.140**2)+13*(-.175-m)**2+12*(.110-m)**2; sd=np.sqrt(ss/24)
res=np.sqrt(sd**2*(1-.543**2)*24/23)
print('KDD mean',m,'sd',sd,'F centred',(m/(res/5))**2, 'dz t24',m/(sd/5))
b=-.543*sd/5.348; a=m-b*67.76; se=res*np.sqrt(1/25+67.76**2/(24*5.348**2)); print('F raw',(a/se)**2,'b z',b*5.348)
zm=(67.76-64.963)/11.315; bz=b*11.315; a=m-bz*zm; print('F z27',(a/(res*np.sqrt(1/25+(67.76-64.963)**2/(24*5.348**2))))**2,'B',bz)
# regression from table 3
R=lambda i:(lambda A,v:v@np.linalg.solve(A,v))
C=np.array([[1,-.214,.245],[-.214,1,.107],[.245,.107,1]]);v=np.array([-.519,.363,-.535])
for i in [[0],[0,1],[0,2],[0,1,2]]: print(i,v[i]@np.linalg.solve(C[np.ix_(i,i)],v[i]), np.linalg.solve(C[np.ix_(i,i)],v[i]))
for m_,N,k in [(2.410,3,25),(2.554,3,25),(2.285,3,25),(2.390,3,25),(3.256,5,25),(3.456,5,25)]: print(m_, m_*25*k/N)
for d in range(10,26): print(d,.171*20*d,.154*20*d,end=' | ')
print(); print('outliers sum',27*64.963-25*67.76,'cut',64.963-2*11.315)
E
python3 $TMPDIR/c.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
sed -n 1,16p papers/keys.yaml; grep -n -i broadway -A6 papers/keys.yaml papers/manifest.yaml | head -40; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if 'ds003519' in str({k:v for k,v in x.items() if not isinstance(v,(list,dict))}): print(json.dumps(x)[:3000])
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
# The key each paper's records are filed under (tools/paper_keys.py, docs/paper-first.md).
# Assigned once and never recomputed: change a key only together with every path that uses it.
schema_version: 1
keys:
  10.1002/adfm.202112045: lee-2022
  10.1002/advs.202406224: yang-2025-sensory
  10.1002/alz.70813: chaunsali-2025
  10.1002/cne.70001: luo-2024
  10.1002/hbm.24958: uhlmann-2020
  10.1002/hbm.70052: bierlich-2024
  10.1002/mds.30171: ammann-2025
  10.1002/mds.70348: vered-2026
  10.1007/s00213-025-06927-3: martinez-caballero-2025
  10.1007/s10162-026-01066-8: tanmy-2026
  10.1007/s10827-006-7059-4: gill-2006
  10.1007/s10827-018-0696-6: lawlor-2018
papers/keys.yaml:697:  10.3758/s13415-018-0584-6: broadway-2018
papers/keys.yaml-698-  10.3758/s13415-024-01208-6: koloski-2024
papers/keys.yaml-699-  10.3758/s13428-025-02627-0: gado-2025
papers/keys.yaml-700-  10.3758/s13428-026-03099-6: vazquez-millan-2026
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && (python3 -m venv v && v/bin/pip -q install numpy scipy 2>&1 | tail -3; v/bin/python c.py)
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
44.346 2 23 p 1.2811982482834138e-08 eta 0.7940765677040432 univ p 1.2358203638538511e-11
1.453 1 24 p 0.23979799662483697 eta 0.05708560876910384 univ p 0.23372103093461996
4.475 2 22 p 0.02340896984183536 eta 0.28917609046849757 univ p 0.01675610615973428
4.607 2 22 p 0.021320913225556452 eta 0.29518805664125075 univ p 0.015007151872857687
9.631 1 23 p 0.005007254979082806 eta 0.29514878489779656 univ p 0.003203638199061324
9.358 1 23 p 0.005560472848558572 eta 0.2892020520427715 univ p 0.003626275102137611
r 0.451 23 (np.float64(2.423374766370084), np.float64(0.02365162296667739))
r 0.357 23 (np.float64(1.8328913592024503), np.float64(0.07979614496839349))
r -0.502 23 (np.float64(-2.7836715923106086), np.float64(0.01055843144073555))
r -0.543 23 (np.float64(-3.101149366833034), np.float64(0.005033859028649343))
r -0.243 23 (np.float64(-1.2013973994489138), np.float64(0.24182275230712835))
r -0.535 18 (np.float64(-2.6866393304810834), np.float64(0.015073077921497714))
r 0.363 18 (np.float64(1.6528187597093342), np.float64(0.11570304411781626))
r -0.519 18 (np.float64(-2.5760375262076765), np.float64(0.019033290341644655))
r 0.107 18 (np.float64(0.45658379167435087), np.float64(0.6534317420268531))
r -0.492 22 (np.float64(-2.650697542644689), np.float64(0.014603663959877607))
r -0.513 22 (np.float64(-2.8031398205799274), np.float64(0.01036141459305688))
r -0.542 22 (np.float64(-3.0250718975941506), np.float64(0.006221953797057273))
[... 27 more lines not kept]
```

**Agent**

The recomputation answered several questions about how the paper ran its statistics. Now I'm writing the claims file.

## Prompt

Your response above was cut off mid-stream. Resume directly from where it stops — no apology, no recap. If none of it survived, answer the request from the start.

**Agent calls Bash**

```bash
cat > claims/broadway-2018.yaml <<'E'
# Claims for Broadway, Frank & Cavanagh (2018), "Dopamine D2 agonist affects visuospatial working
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
# - Two sessions at least 1 week apart, 1.25 mg cabergoline or placebo, randomized, double-blind,
#   crossover. The VSWM task began on average 180 min after ingestion and took about 20 min.
# - Ospan (operation span, partial-credit score, 0 to 75), done once, in the first session, just after
#   ingestion.
# - VSWM task per session: 150 trials, 50 per condition. Condition 3 (3 red targets), Condition 3+2 (3
#   red targets, 2 yellow distractors), Condition 5 (5 red targets), on a ring of 16 squares; 2 s
#   delay; probe "?" in one square; yes/no by joystick (left = yes, was a red dot); 4 s deadline;
#   probes positive on 50% of trials. In Condition 3+2, 13 of the 25 negative probes fell where a
#   distractor had been.
# - The paper reports behaviour only.
#
# Shared methods, cited in the criteria by letter.
# M1 Sample: the 25 people left after excluding Ospan scores more than two standard deviations below the
#    mean of the 27 (Results, Ospan).
# M2 K = N x (hit rate minus false alarm rate), N = number of targets, 3 in Conditions 3 and 3+2, 5 in
#    Condition 5 (Results, VSWM capacity), per person, condition and drug.
# M3 KΔ = K in Condition 3+2 minus K in Condition 3, per drug (Results, Capacity decrement). A negative
#    value is a decrement. KΔDD = KΔ under cabergoline minus KΔ under placebo.
# M4 Ospan groups by median split, Mdn = 68, high N = 13, low N = 12 (Results, Distractor-filtering
#    versus load). High is a score of 68 or more, as the group sizes require.
# M5 FA-in error: a "yes" to a probe where a distractor had just been, Condition 3+2. FA-in analyses use
#    only people with at least one FA-in error under either drug, N = 20 (Results, Distractor-location
#    encoding).
# M6 Correlations are Pearson's r (notes of Tables 2 and 3). Correlated correlations are compared by the
#    test of Meng, Rosenthal & Rubin (1992), which the Results cite.
# M7 Significance is p < .05. Tests are two-sided: the printed p-values are the two-sided ones for the
#    printed t and r. This was checked by recomputing them.
# M8 ANOVA and ANCOVA with a three-level condition factor are the multivariate tests of repeated
#    measures. The printed degrees of freedom, F(2, 23) and F(2, 22) with N = 25, are those of the
#    multivariate test; the univariate test would have 48 and 46 error degrees of freedom. With two
#    levels the two are the same.
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each one.
# O1 Trials with no answer within 4 s. Readings: (a) kept in the denominator, not counted as "yes"; (b)
#    kept and counted as errors for both probe types; (c) left out of the rates. The six cell means of
#    K in Table 1, times 25 people, are whole counts over 25 trials to within rounding (2.410, 2.554,
#    2.285 and 2.390 in steps of 3/25; 3.256 and 3.456 in steps of 5/25). So the rates had a
#    denominator of 25, as in (a) or (b), unless there were no omissions. The text does not say which.
# O2 Scale of the Ospan covariate. The text says "normalized" and the notes of Table 1 and Figure 2 say
#    z-scored. Readings: (a) raw, uncentred Ospan; (b) z-scored over the final sample. The choice
#    changes only effects that do not involve Ospan, as these are then tested at Ospan = 0. The
#    paper seems to use both. The drug effect on KΔ and the Condition (3, 3+2) x Drug effect on K are
#    the same test, yet the paper prints F = 9.358 for the first and F < 1 for the second. From the
#    printed means, standard errors and r, (a) gives about 9.3 and (b) about 0.2. The omnibus
#    Condition x Drug effect may rest on (a) in the same way. Each criterion says which reading it
#    is judged on.
# O3 Denominator of the FA-in error rate. Readings: (a) the number of negative probes at a distractor
#    location that the person had in that session; (b) 13, as printed; (c) all 25 negative probes of
#    Condition 3+2. (a) is the plain sense of "error rate" and "only 13 trials". The printed means
#    (.171 and .154, N = 20) are not both whole counts over 13 trials, but are over 12.
# O4 d' with a hit or false alarm rate of 0 or 1. No correction is given. Readings: (a) replace 0 by
#    1/(2n) and 1 by 1 - 1/(2n), n the number of trials; (b) the log-linear correction, 0.5 added to
#    the counts and 1 to the trials.
# O5 Meng et al. tests. The mean of the correlations among the K cells of Table 2 gives the printed
#    chi-squared (5.19); their median, .445, gives 5.26. For the FA-in comparison the printed Z
#    (-3.224) is nearer the value for N = 25 (-3.25) than for N = 20 (-2.86), computed from the
#    printed r. Both are named in the criteria.
# Standard choices: standard deviations use N - 1; session order is not modelled, as the paper reports
# no such term.
#
# Slips in print that bear on the claims.
# - r(18) = -.535 has p = .019 in the Results and p = .015 in the legend of Figure 5. The r gives .015;
#   .019 is the p of the r = -.519 in Table 3.
# - Low Ospan KΔ has SE = .0218 (placebo) and .406 (cabergoline). These cannot both hold with the SE of
#   .140 printed for their paired difference, so they are not used as tolerances.
# - "No other effect was significant (p > .802)" cannot cover the main effect of Ospan on K, which has p
#   near .28 by Tables 1 and 2.
# - The SEs printed for KΔ (.054, .060) are close to covariate-adjusted ones, not plain SEs of the mean.
# - The duration of the visual array is missing from the Method.
#
# Tolerances: the printed standard error for means that have one, otherwise 10% of the value. F, t and
# chi-squared are recorded under `statistics` and are not targets. "Partially reproduced" rules are this
# file's grading, not a method of the paper.
# Not made into claims: where the sample lies in the published norms of Redick et al. (2012), and the
# readings of Ospan as a proxy of baseline dopamine and of cabergoline as D2-selective, which this
# experiment does not test.
schema_version: 2
paper: doi:10.3758/s13415-018-0584-6
claims:
- id: ospan-final-sample
  statement: Two of 27 people were outliers with low Ospan scores; the 25 left scored from 54 to 75 with
    a mean of 67.76.
  source: Results, Ospan
  quote: two individuals were identified as outliers, with Ospan scores that were more than two standard
    deviations below the sample mean ( M = 64.963, SD = 11.315) ... Ospan scores in the final sample (
    N = 25) ranged from 54 to 75 ( M = 67.760, SD = 5.348)
  expected:
  - quantity: mean Ospan before exclusion (27 people)
    value: 64.963
    tolerance: 6.4963
    unit: points
  - quantity: SD of Ospan before exclusion (27 people)
    value: 11.315
    tolerance: 1.1315
    unit: points
  - quantity: people left after exclusion
    value: 25
    tolerance: 0
  - quantity: mean Ospan, final sample
    value: 67.76
    tolerance: 6.776
    unit: points
  - quantity: SD of Ospan, final sample
    value: 5.348
    tolerance: 0.5348
    unit: points
  - quantity: lowest Ospan, final sample
    value: 54
    tolerance: 0
    unit: points
  - quantity: highest Ospan, final sample
    value: 75
    tolerance: 0
    unit: points
  criterion: The exclusion rule is M1. The count and the range are exact, so their tolerance is zero.
    Reproduced when all values match. Skew (-1.008) and kurtosis (.841) are reported beside the
    paper's but do not decide, as their formulas are not given.
- id: k-condition-main-effect
  statement: VSWM capacity K differs between the three task conditions, and each pair of conditions
    differs (K about 2.48 for Condition 3, 2.34 for 3+2 and 3.36 for 5).
  source: Results, VSWM capacity, paragraph 1; Table 1
  quote: ANOVA results showed a significant main effect of condition, F (2, 23) = 44.346, p < .001, η p 2
    = .794. ... Bonferroni-corrected post hoc tests confirmed that each pairwise comparison between
    conditions was significantly different ( p < .001
  statistics:
  - about: main effect of condition
    test: 3 x 2 repeated-measures ANOVA
    statistic: F(2, 23) = 44.346, partial eta squared = .794
    p: 0.001
    p_relation: "<"
    n: 25 participants
  - about: each pair of conditions
    test: post hoc pairwise comparisons
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
  - quantity: mean K, Condition 3, over both drugs
    value: 2.482
    tolerance: 0.065
  - quantity: mean K, Condition 3+2, over both drugs
    value: 2.338
    tolerance: 0.076
  - quantity: mean K, Condition 5, over both drugs
    value: 3.356
    tolerance: 0.151
  criterion: K by M2 in the sample of M1; condition (3, 3+2, 5) by drug repeated-measures ANOVA, tested as
    in M8; then paired comparisons of the condition means over both drugs, Bonferroni-corrected for
    three pairs (Results, VSWM capacity, paragraph 1). Reproduced when the main effect and all three
    pairs have p < .05 and the three means are within tolerance, partially reproduced when the main
    effect holds but a pair or a mean does not. Run under each reading of O1.
- id: distractor-decrement
  statement: K is lower when two distractors accompany three targets (Condition 3+2) than for three
    targets alone (Condition 3).
  source: Results, VSWM capacity, paragraph 1; Table 1
  quote: Critically, K was significantly lower in Condition 3+2 versus Condition3. This means that there
    was a significant decrement in VSWM capacity due to the presence of distractors in the visual array
  statistics:
  - test: post hoc pairwise comparison after repeated-measures ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: The comparison of Condition 3+2 with Condition 3 from k-condition-main-effect (K over both
    drugs, Bonferroni-corrected for three pairs). Reproduced when mean K is lower in Condition 3+2
    with corrected p < .05. Run under each reading of O1.
- id: table1-k-condition-by-drug
  statement: Mean K is slightly higher under cabergoline than under placebo in each condition (2.554
    against 2.410 in Condition 3, 2.390 against 2.285 in Condition 3+2, 3.456 against 3.256 in
    Condition 5).
  source: Table 1
  inferred: Numbers from Table 1; no sentence of the Results states the six cell means or their order.
  depends_on:
  - ospan-final-sample
  expected:
  - quantity: mean K, Condition 3, placebo
    value: 2.41
    tolerance: 0.092
  - quantity: mean K, Condition 3, cabergoline
    value: 2.554
    tolerance: 0.073
  - quantity: mean K, Condition 3+2, placebo
    value: 2.285
    tolerance: 0.127
  - quantity: mean K, Condition 3+2, cabergoline
    value: 2.39
    tolerance: 0.071
  - quantity: mean K, Condition 5, placebo
    value: 3.256
    tolerance: 0.214
  - quantity: mean K, Condition 5, cabergoline
    value: 3.456
    tolerance: 0.141
  criterion: K by M2 in the sample of M1. Reproduced when, under one reading of O1, all six means are
    within tolerance and the cabergoline mean is the higher in each condition; partially reproduced
    when at least four means are within tolerance. The differences are not significant in the paper
    (k-no-drug-main-effect), so their order is descriptive.
- id: k-no-drug-main-effect
  statement: Without regard to WM span, cabergoline has no significant main effect on K.
  source: Results, VSWM capacity, paragraph 1
  quote: The main effect of drug was not significant, F (1, 24) = 1.453, p = .240, η p 2 = .057
  statistics:
  - test: 3 x 2 repeated-measures ANOVA, main effect of drug
    statistic: F(1, 24) = 1.453, partial eta squared = .057
    p: 0.24
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence, judged on the main effect of drug in the ANOVA of
    k-condition-main-effect. Reproduced when p >= .05, not reproduced when p < .05. The difference in
    mean K between drugs is given either way. Run under each reading of O1.
- id: k-no-condition-by-drug
  statement: Without regard to WM span, the effect of drug on K does not differ between conditions.
  source: Results, VSWM capacity, paragraph 1
  quote: the Condition × Drug interaction was not significant ( F < 1)
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence, judged on the Condition x Drug interaction in the ANOVA of
    k-condition-main-effect, tested as in M8. The paper prints F < 1 and no p. Reproduced when p >= .05,
    not reproduced when p < .05; F and partial eta squared are given either way. Run under each reading
    of O1.
- id: dprime-same-results
  statement: The results are qualitatively the same when d' replaces K.
  source: Results, VSWM capacity, paragraph 1
  quote: results were qualitatively the same in all respects using the signal detection measure d ’
  depends_on:
  - ospan-final-sample
  criterion: The paper gives no numbers for d'. d' is z(hit rate) minus z(false alarm rate), its standard
    definition, per person, condition and drug, under the readings of O4 for rates of 0 and 1. "In all
    respects" is read as the paper's main tests on K, repeated on d' as their own claims describe them,
    namely the main effects of condition and drug and the Condition x Drug interaction (ANOVA), the
    Condition x Drug x Ospan interaction for all three conditions, for 3 against 3+2 and for 3 against
    5 (ANCOVA), and the correlations of Ospan with the 3+2 minus 3 decrement under placebo, under
    cabergoline and for their difference. Reproduced when all nine fall on the side of p = .05 the
    paper reports for K, with the same sign for the correlations; partially reproduced when the
    three-way interaction for 3 against 3+2 does and at least five others do.
- id: omnibus-condition-drug-ospan
  statement: WM span moderates the effect of cabergoline on K across conditions, a significant Condition x
    Drug x Ospan interaction.
  source: Results, VSWM capacity, paragraph 2; Figure 2A legend
  quote: a significant Condition × Drug × Ospan interaction, F (2, 22) = 4.607, p = .021, η p 2 = .291
  statistics:
  - test: 3 x 2 repeated-measures ANCOVA with Ospan as covariate, three-way interaction
    statistic: F(2, 22) = 4.607, partial eta squared = .291
    p: 0.021
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: Repeated-measures ANCOVA on K (M2, sample of M1) with condition (3, 3+2, 5) and drug within
    subjects and Ospan as a continuous covariate, tested as in M8. The scale of Ospan (O2) does not
    change this term. Reproduced when p < .05. Run under each reading of O1.
- id: omnibus-ancova-condition-by-drug
  statement: With Ospan as covariate, the Condition x Drug interaction on K is significant and no effect
    other than it and the three-way interaction is.
  source: Results, VSWM capacity, paragraph 2
  quote: ANCOVA results showed a significant Condition × Drug interaction, F (2, 22) = 4.475, p = .023, η
    p 2 = .289 ... No other effect was significant ( p > .802)
  statistics:
  - about: Condition x Drug interaction
    test: 3 x 2 repeated-measures ANCOVA with Ospan as covariate
    statistic: F(2, 22) = 4.475, partial eta squared = .289
    p: 0.023
    n: 25 participants
  - about: all other effects
    test: 3 x 2 repeated-measures ANCOVA with Ospan as covariate
    p: 0.802
    p_relation: ">"
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: The ANCOVA of omnibus-condition-drug-ospan, under both readings of O2. The text says
    normalized Ospan, reading (b), under which this term tests the interaction at the mean Ospan;
    under (a) it tests it at an Ospan of zero, far outside the data. The reading that gives the printed
    F is taken as the paper's and the outcome is judged on it, marked as resting on an assumption; if
    neither gives it, on (b). Reproduced when the Condition x Drug interaction has p < .05 and the
    main effects of condition and drug and their interactions with Ospan have p >= .05; partially
    reproduced when only the first part holds. The main effect of Ospan is reported and does not
    decide, as the printed p > .802 cannot include it. The other reading is shown. Run under each
    reading of O1.
- id: filtering-condition-drug-ospan
  statement: For Condition 3 against Condition 3+2 (distractor filtering), WM span moderates the effect of
    cabergoline on K, while the Condition x Drug interaction is not significant.
  source: Results, Distractor-filtering versus load, paragraph 1
  quote: Here the Condition × Drug interaction was not significant (unlike the omnibus test), F < 1, but
    the Condition × Drug × Ospan interaction was again significant (like the omnibus test), F (1, 23) =
    9.631, p = .005, η p 2 = .295
  statistics:
  - about: Condition x Drug x Ospan interaction
    test: 2 x 2 repeated-measures ANCOVA with Ospan as covariate
    statistic: F(1, 23) = 9.631, partial eta squared = .295
    p: 0.005
    n: 25 participants
  depends_on:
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
  statement: Within the low and the high Ospan group, K does not differ significantly between cabergoline
    and placebo.
  source: Results, Distractor-filtering versus load, paragraph 4; Figure 2A
  quote: Paired t tests comparing cabergoline versus placebo across conditions, separately for low and
    high Ospan groups, showed no significant difference ( p > .319)
  statistics:
  - test: paired t tests, cabergoline against placebo
    p: 0.319
    p_relation: ">"
    n: 13 high and 12 low Ospan participants
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence. Groups by M4. "Across conditions" can be read as (a) one paired t test in
    each of the three conditions and two groups, six tests, which Figure 2A shows and its legend calls
    pairwise tests; or (b) one test per group on K averaged over conditions. Judged on (a), with (b)
    shown. Reproduced when no test has p < .05 (uncorrected, as no correction is named), not
    reproduced when any does. The smallest p is compared with .319. Run under each reading of O1.
- id: fig4-ospan-k3-cabergoline
  statement: People with higher Ospan have higher K in Condition 3 under cabergoline (r = .451).
  source: Results, Distractor-filtering versus load, paragraph 5; Table 2; Figure 4
  quote: Ospan was significantly positively correlated with K Condition 3 under cabergoline, r (23) =
    .451, p = .024
  statistics:
  - test: Pearson correlation
    statistic: r(23) = .451
    p: 0.024
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
    quantity: Pearson r, Ospan with K in Condition 3 under cabergoline
    value: 0.451
    tolerance: 0.0451
  criterion: Pearson's r (M6) in the sample of M1. Reproduced when, under one reading of O1, r is within
    tolerance and p < .05; partially reproduced when r is positive with p < .05 but outside tolerance.
- id: table2-ospan-other-cells
  statement: In the other five condition and drug cells the correlation of Ospan with K is positive but not
    significant.
  source: Results, Distractor-filtering versus load, paragraph 5; Table 2
  quote: Correlations between Ospan and K in other cells of the experimental design were consistently
    positive but not significant
  depends_on:
  - ospan-final-sample
  criterion: Pearson's r (M6) of Ospan with K in Conditions 3, 3+2 and 5 under placebo and 3+2 and 5 under
    cabergoline. Table 2 gives .058, .220, .115, .028 and .196. Reproduced when all five are above zero
    with p >= .05; partially reproduced when none is significant but a sign differs; not reproduced
    when any has p < .05. Run under each reading of O1.
- id: table2-correlations-homogeneous
  statement: The six correlations between Ospan and K do not differ significantly from one another.
  source: Results, Distractor-filtering versus load, paragraph 5
  quote: there were not significant differences among magnitudes of these correlations, χ 2 (5) = 5.194, p
    > .05
  statistics:
  - test: heterogeneity test for correlated correlations (Meng, Rosenthal & Rubin, 1992)
    statistic: chi-squared(5) = 5.194
    p: 0.05
    p_relation: ">"
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence, judged on the heterogeneity test of Meng et al. (1992), which the paper
    cites, over the six correlations of Ospan with K. The correlation among the K cells enters as (a)
    their median or (b) their mean (O5). Reproduced when p >= .05, not reproduced when p < .05.
    Chi-squared is given either way. Run under each reading of O1.
- id: kdelta-drug-effect
  statement: In an ANCOVA with Ospan as covariate, the capacity decrement KΔ is greater under cabergoline
    (-.163) than under placebo (-.125).
  source: Results, Capacity decrement (KΔ), paragraphs 1 and 2
  quote: One-way ANCOVA on KΔ showed a significant effect of drug, F (1, 23) = 9.358, p = .006, η p 2
    =.289 ... The main effect of drug was a greater decrement in VSWM capacity (more negative KΔ
    scores) under cabergoline ( M = −.163, SE = .054) versus placebo ( M = −.125, SE = .060)
  statistics:
  - test: one-way repeated-measures ANCOVA with Ospan as covariate, effect of drug
    statistic: F(1, 23) = 9.358, partial eta squared = .289
    p: 0.006
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
  - quantity: mean KΔ, cabergoline
    value: -0.163
    tolerance: 0.054
  - quantity: mean KΔ, placebo
    value: -0.125
    tolerance: 0.06
  criterion: KΔ by M3; ANCOVA with drug within subjects and Ospan as covariate. The printed F fits only
    raw, uncentred Ospan, reading (a) of O2, by which drug is tested at an Ospan of zero; the outcome
    is judged on (a) and marked as resting on that assumption. Reproduced when both means are within
    tolerance, KΔ is more negative under cabergoline and the drug effect has p < .05; partially
    reproduced when only the means and their order hold. The result with z-scored Ospan, reading (b),
    and a plain paired t test of KΔ between drugs are shown and stated in the notes, as they test the
    difference between the two printed means. Run under each reading of O1.
- id: kdelta-drug-by-ospan
  statement: WM span moderates the effect of cabergoline on the capacity decrement KΔ.
  source: Results, Capacity decrement (KΔ), paragraph 1; Figure 2B legend
  quote: a significant Drug × Ospan interaction, F (1, 23) = 9.631, p = .005, η p 2 = .295
  statistics:
  - test: one-way repeated-measures ANCOVA with Ospan as covariate, Drug x Ospan interaction
    statistic: F(1, 23) = 9.631, partial eta squared = .295
    p: 0.005
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: The ANCOVA of kdelta-drug-effect. The scale of Ospan (O2) does not change this term.
    Reproduced when the Drug x Ospan interaction has p < .05. It is the same test as the three-way
    interaction in filtering-condition-drug-ospan, which the notes say. Run under each reading of O1.
- id: fig2b-crossover-means
  statement: In the high Ospan group KΔ is more negative under cabergoline than placebo (-.222 against
    -.046); in the low Ospan group the pattern is reversed (-.100 against -.210).
  source: Results, Capacity decrement (KΔ), paragraph 2; Figure 2B
  quote: for higher Ospan individuals, KΔ was more negative under cabergoline ( M = −.222, SE = .049)
    versus placebo ( M = −.046, SE = .105), but for lower Ospan individuals this pattern was reversed,
    with KΔ more negative under placebo ( M = −.210, SE = .0218) versus cabergoline ( M = −.100, SE =
    .406)
  depends_on:
  - ospan-final-sample
  expected:
  - quantity: mean KΔ, high Ospan, cabergoline
    value: -0.222
    tolerance: 0.049
  - quantity: mean KΔ, high Ospan, placebo
    value: -0.046
    tolerance: 0.105
  - quantity: mean KΔ, low Ospan, cabergoline
    value: -0.1
    tolerance: 0.01
  - quantity: mean KΔ, low Ospan, placebo
    value: -0.21
    tolerance: 0.021
  criterion: KΔ by M3, groups by M4. Tolerances are the printed standard errors for the high group and 10%
    for the low group, whose printed standard errors cannot both be right (see the opening comment).
    Reproduced when, under one reading of O1, all four means are within tolerance; partially reproduced
    when the order of the drugs is as stated in both groups but a mean is outside tolerance. The
    pattern is descriptive; its tests are in fig2b-group-tests-not-significant.
- id: fig2b-group-tests-not-significant
  statement: The drug difference in KΔ is positive in the low and negative in the high Ospan group, but the
    groups do not differ significantly, nor does KΔ differ between drugs within either group.
  source: Results, Capacity decrement (KΔ), paragraph 2
  quote: However, these were not significantly different, t (23) = 1.485, p = .151. Also, paired t tests
    comparing KΔ under placebo versus cabergoline separately for high/low Ospan groups showed no
    significant difference for higher Ospan, t (12) = 1.334, p = .207, or lower Ospan, t (11) = −.783,
    p = .450
  statistics:
  - about: KΔDD, low against high Ospan
    test: t test between groups
    statistic: t(23) = 1.485
    p: 0.151
    n: 12 low and 13 high Ospan participants
  - about: KΔ, placebo against cabergoline, high Ospan
    test: paired t test
    statistic: t(12) = 1.334
    p: 0.207
    n: 13 participants
  - about: KΔ, placebo against cabergoline, low Ospan
    test: paired t test
    statistic: t(11) = -.783
    p: 0.45
    n: 12 participants
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence. KΔ and KΔDD by M3, groups by M4. A t test of KΔDD between groups with
    equal variances assumed, as its 23 degrees of freedom show, and a paired t test of KΔ between drugs
    in each group. Reproduced when all three have p >= .05, not reproduced when any has p < .05. Mean
    KΔDD per group is given beside the paper's (.110, SE .140, low; -.175, SE .131, high). Run under
    each reading of O1.
- id: fig3a-ospan-kdelta-placebo
  statement: Under placebo Ospan is not significantly correlated with KΔ (r = .357, p = .080).
  source: Results, Capacity decrement (KΔ), paragraph 3; Figure 3A
  quote: Ospan was not significantly correlated with KΔ under placebo, r (23) = .357, p = .080
  statistics:
  - test: Pearson correlation
    statistic: r(23) = .357
    p: 0.08
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: A claim of absence, judged on Pearson's r (M6) of Ospan with KΔ (M3) under placebo.
    Reproduced when p >= .05, not reproduced when p < .05. The value of r is given beside the paper's
    .357 either way. Run under each reading of O1.
- id: fig3b-ospan-kdelta-cabergoline
  statement: Under cabergoline people with higher Ospan have a larger capacity decrement (r = -.502 between
    Ospan and KΔ).
  source: Results, Capacity decrement (KΔ), paragraph 3; Figure 3B
  quote: but was significantly negatively correlated with it under cabergoline ( Fig. 3b ), r (23) =
    −.502, p = .011
  statistics:
  - test: Pearson correlation
    statistic: r(23) = -.502
    p: 0.011
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
    quantity: Pearson r, Ospan with KΔ under cabergoline
    value: -0.502
    tolerance: 0.0502
  criterion: Pearson's r (M6) of Ospan with KΔ (M3) under cabergoline. Reproduced when, under one reading
    of O1, r is within tolerance and p < .05; partially reproduced when r is negative with p < .05 but
    outside tolerance.
- id: fig3ab-correlations-differ
  statement: The correlation of Ospan with KΔ under cabergoline differs from that under placebo.
  source: Results, Capacity decrement (KΔ), paragraph 3; Figure 3 legend
  quote: Controlling for their intercorrelation, r (23) = −.243, p = .243, these correlations were
    significantly different from each other, Z = −2.657, p < .05, 95% CI for the difference (−1.608,
    −.243)
  statistics:
  - test: Z test for correlated correlations (Meng, Rosenthal & Rubin, 1992)
    statistic: Z = -2.657
    p: 0.05
    p_relation: "<"
    ci:
      level: 0.95
      low: -1.608
      high: -0.243
    n: 25 participants
  depends_on:
  - ospan-final-sample
  criterion: The Z test and confidence interval of Meng et al. (1992), which the paper cites, on the two
    correlations with Ospan (cabergoline minus placebo, Fisher z), with the correlation of the two KΔ
    scores as their intercorrelation. Reproduced when p < .05 with a negative difference and an
    interval that leaves out zero. Z and the interval are given beside the paper's. Run under each
    reading of O1.
- id: fig3c-ospan-kdeltadd
  statement: People with higher Ospan show a larger increase of the capacity decrement under cabergoline (r
    = -.543 between Ospan and KΔDD).
  source: Results, Capacity decrement (KΔ), paragraph 3; Figure 3C
  quote: the drug-difference score for KΔ (cabergoline minus placebo; KΔDD) was negatively correlated with
    Ospan, r (23) = −.543, p = .005
  statistics:
  - test: Pearson correlation
    statistic: r(23) = -.543
    p: 0.005
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
    quantity: Pearson r, Ospan with KΔDD
    value: -0.543
    tolerance: 0.0543
  criterion: Pearson's r (M6) of Ospan with KΔDD (M3). Reproduced when, under one reading of O1, r is
    within tolerance and p < .05; partially reproduced when r is negative with p < .05 but outside
    tolerance.
- id: fig4-partial-correlations
  statement: The correlation of Ospan with KΔDD shrinks when K in Condition 3 under cabergoline or in
    Condition 3+2 under placebo is held constant, is unchanged for Condition 3 under placebo, and
    grows for Condition 3+2 under cabergoline.
  source: Results, Capacity decrement (KΔ), paragraph 5
  quote: was substantially reduced after controlling for K Condition 3 cabergoline, partial- r (22) =
    −.492, p = .015. And it was also reduced after controlling for K Condition 3+2 placebo, partial- r
    (22) = −.513, p = .010. In contrast, the zero-order correlation between Ospan and KΔDD was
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
    test: partial correlation
    statistic: partial r(22) = -.606
    p: 0.002
    n: 25 participants
  depends_on:
  - ospan-final-sample
  - fig3c-ospan-kdeltadd
  expected:
  - quantity: partial r given K in Condition 3 cabergoline
    value: -0.492
    tolerance: 0.0492
  - quantity: partial r given K in Condition 3+2 placebo
    value: -0.513
    tolerance: 0.0513
  - quantity: partial r given K in Condition 3 placebo
    value: -0.542
    tolerance: 0.0542
  - quantity: partial r given K in Condition 3+2 cabergoline
    value: -0.606
    tolerance: 0.0606
  criterion: Partial correlations of Ospan with KΔDD, one K cell held constant at a time. The paper tests
    no difference between them, so the pattern is judged by size. Reproduced when, under one reading of
    O1, all four are within tolerance and their sizes rank as printed (3 cabergoline, 3+2 placebo, 3
    placebo, 3+2 cabergoline, from smallest to largest), with the first two below the size of the
    zero-order r and the last above it; partially reproduced when all are within tolerance but the
    order differs.
- id: fa-in-subsample
  statement: Five of the 25 people made no FA-in error under either drug, which leaves 20 for the FA-in
    analyses.
  source: Results, Distractor-location encoding, paragraph 1
  quote: Five individuals did not commit any FA-in errors under either placebo or cabergoline. We
    therefore selected a subsample of individuals who committed at least one FA-in error under placebo
    or cabergoline, or both ( N = 20)
  depends_on:
  - ospan-final-sample
  expected:
    quantity: people with at least one FA-in error under either drug
    value: 20
    tolerance: 0
  criterion: FA-in errors by M5 in the sample of M1. The count is exact, so its tolerance is zero. The
    number of negative probes at a distractor location per person and session is reported beside the
    paper's 13.
- id: fa-in-no-drug-effect
  statement: The FA-in error rate does not differ between placebo (.171) and cabergoline (.154).
  source: Results, Distractor-location encoding, paragraph 2
  quote: FA-in error rates did not differ between drug conditions, t (19) = .418, p = .681 (placebo M =
    .171, SE = .032; cabergoline M = .154, SE = .027)
  statistics:
  - test: paired t test
    statistic: t(19) = .418
    p: 0.681
    n: 20 participants
  depends_on:
  - fa-in-subsample
  criterion: A claim of absence, judged on a paired t test of the FA-in error rates of the 20 people (M5),
    the test its 19 degrees of freedom show. Reproduced when p >= .05, not reproduced when p < .05.
    The two mean rates are given beside the paper's under each reading of O3, and the notes say which
    reading matches them. O1 applies to unanswered probes too.
- id: fig5a-fa-in-cabergoline-kdeltadd
  statement: People with a larger increase of the capacity decrement under cabergoline make more FA-in
    errors under cabergoline (r = -.535 with KΔDD).
  source: Results, Distractor-location encoding, paragraph 2; Figure 5A; Table 3
  quote: FA-in error rates under cabergoline were significantly negatively correlated with KΔDD, r (18) =
    −.535, p = .015
  statistics:
  - about: as printed in the legend of Figure 5
    test: Pearson correlation
    statistic: r(18) = -.535
    p: 0.015
    n: 20 participants
  - about: the same correlation as printed in the Results
    test: Pearson correlation
    statistic: r(18) = -.535
    p: 0.019
    n: 20 participants
  depends_on:
  - fa-in-subsample
  expected:
    quantity: Pearson r, FA-in error rate under cabergoline with KΔDD
    value: -0.535
    tolerance: 0.0535
  criterion: Pearson's r (M6) of the FA-in error rate under cabergoline (M5) with KΔDD (M3) in the 20
    people. The quote is from the legend, whose p is the one that r gives. Reproduced when, under one
    reading of O1 and O3, r is within tolerance and p < .05; partially reproduced when r is negative
    with p < .05 but outside tolerance.
- id: fig5b-fa-in-placebo-kdeltadd
  statement: The FA-in error rate under placebo is not significantly correlated with KΔDD (r = .363).
  source: Figure 5B legend; Table 3
  quote: FA-in errors under placebo were not significantly correlated with KΔDD, r (18) = .363, p = .116
  statistics:
  - test: Pearson correlation
    statistic: r(18) = .363
    p: 0.116
    n: 20 participants
  depends_on:
  - fa-in-subsample
  criterion: A claim of absence, judged on Pearson's r (M6) of the FA-in error rate under placebo with
    KΔDD in the 20 people. Reproduced when p >= .05, not reproduced when p < .05. The value of r is
    given beside the paper's .363 either way. Run under each reading of O1 and O3.
- id: fig5ab-correlations-differ
  statement: The correlation of KΔDD with FA-in errors under cabergoline differs from that with FA-in
    errors under placebo.
  source: Results, Distractor-location encoding, paragraph 2; Figure 5 legend
  quote: Controlling for their intercorrelation, r (18) = .107, p = .653, these correlations were
    significantly different from each other, Z = −3.224, p < .05, 95% CI for the difference (−1.571,
    −.382)
  statistics:
  - test: Z test for correlated correlations (Meng, Rosenthal & Rubin, 1992)
    statistic: Z = -3.224
    p: 0.05
    p_relation: "<"
    ci:
      level: 0.95
      low: -1.571
      high: -0.382
    n: 20 participants
  depends_on:
  - fa-in-subsample
  criterion: The test of fig3ab-correlations-differ on the correlations of KΔDD with the two FA-in error
    rates (cabergoline minus placebo), with the correlation of the two rates as their
    intercorrelation. Judged with N = 20, the number of people used. Reproduced when p < .05 with a
    negative difference and an interval that leaves out zero. The result with N = 25, which comes
    nearer the printed Z (O5), is shown. Run under each reading of O1 and O3.
- id: table3-ospan-fa-in
  statement: Ospan is not significantly correlated with FA-in errors under cabergoline or placebo.
  source: Results, Distractor-location encoding, paragraph 3; Table 3
  quote: Ospan was not significantly correlated with FA-in errors under cabergoline or placebo
  depends_on:
  - fa-in-subsample
  criterion: A claim of absence, judged on Pearson's r (M6) of Ospan with each FA-in error rate in the 20
    people. Reproduced when both have p >= .05, not reproduced when either has p < .05. The values are
    given beside those of Table 3 (.245 cabergoline, -.214 placebo). Run under each reading of O1 and
    O3.
- id: table3-ospan-kdeltadd-subsample
  statement: In the 20 people with FA-in errors, higher Ospan still goes with a larger increase of the
    capacity decrement under cabergoline (r = -.519), and Ospan alone explains 27% of the variance in
    KΔDD.
  source: Table 3; Table 4, models 1.1 and 2.1
  inferred: Numbers from Tables 3 and 4; no sentence of the Results states this correlation in the
    subsample.
  statistics:
  - about: Ospan with KΔDD
    test: Pearson correlation
    statistic: r = -.519
    p: 0.05
    p_relation: "<"
    n: 20 participants
  - about: regression of KΔDD on z-scored Ospan
    test: linear regression, model 1.1
    statistic: F(1, 18) = 6.63, B = -.26, t = -2.58
    p: 0.02
    n: 20 participants
  depends_on:
  - fa-in-subsample
  expected:
  - quantity: Pearson r, Ospan with KΔDD, 20 people
    value: -0.519
    tolerance: 0.0519
  - quantity: R squared of KΔDD on Ospan
    value: 0.27
    tolerance: 0.027
  criterion: Pearson's r and the simple regression of KΔDD on Ospan in the 20 people. Reproduced when, under
    one reading of O1, both values are within tolerance and p < .05; partially reproduced when r is
    negative with p < .05 but a value is outside tolerance.
- id: table4-fa-in-cabergoline-unique
  statement: FA-in errors under cabergoline explain a further 18 to 22% of the variance in KΔDD beyond
    Ospan and FA-in errors under placebo.
  source: Results, Distractor-location encoding, paragraph 3; Table 4, models 1.3 and 2.2
  quote: FA-in errors under cabergoline accounted for significant unique variance in KΔDD, over-and-above
    variance accounted for by Ospan and FA-in errors under placebo (yielding incremental prediction of
    approximately 18%–22%)
  statistics:
  - about: FA-in cabergoline added to Ospan and FA-in placebo (model 1.3)
    test: hierarchical regression, F for change in R squared
    statistic: F(1, 16) = 8.03, R squared change = .22
    p: 0.01
    n: 20 participants
  - about: FA-in cabergoline added to Ospan (model 2.2)
    test: hierarchical regression, F for change in R squared
    statistic: F(1, 17) = 5.44, R squared change = .18
    p: 0.03
    n: 20 participants
  depends_on:
  - fa-in-subsample
  expected:
  - quantity: R squared change, FA-in cabergoline added to Ospan and FA-in placebo
    value: 0.22
    tolerance: 0.022
  - quantity: R squared change, FA-in cabergoline added to Ospan
    value: 0.18
    tolerance: 0.018
  criterion: Hierarchical linear regressions of KΔDD in the 20 people, in the order of Table 4 (1.1 Ospan,
    1.2 adds FA-in placebo, 1.3 adds FA-in cabergoline; 2.1 Ospan, 2.2 adds FA-in cabergoline, 2.3
    adds FA-in placebo). Reproduced when, under one reading of O1 and O3, both changes are within
    tolerance with p < .05; partially reproduced when both have p < .05 but a value is outside
    tolerance, or only one has p < .05.
- id: table4-fa-in-placebo-not-unique
  statement: FA-in errors under placebo explain no significant further variance in KΔDD beyond Ospan or
    FA-in errors under cabergoline.
  source: Results, Distractor-location encoding, paragraph 3; Table 4, models 1.2 and 2.3
  quote: FA-in errors under placebo did not account for significant unique variance in KΔDD, while
    controlling for Ospan or FA-in errors under cabergoline
  statistics:
  - about: FA-in placebo added to Ospan (model 1.2)
    test: hierarchical regression, F for change in R squared
    statistic: F(1, 17) = 1.70, R squared change = .07
    p: 0.21
    n: 20 participants
  - about: FA-in placebo added to Ospan and FA-in cabergoline (model 2.3)
    test: hierarchical regression, F for change in R squared
    statistic: F(1, 16) = 4.03, R squared change = .11
    p: 0.06
    n: 20 participants
  depends_on:
  - fa-in-subsample
  criterion: A claim of absence, judged on models 1.2 and 2.3 of the regressions in
    table4-fa-in-cabergoline-unique. Reproduced when the change in R squared has p >= .05 in both, not
    reproduced when either has p < .05. The changes are given beside the paper's either way. Run under
    each reading of O1 and O3.
E
python3 tools/claims_check.py claims/broadway-2018.yaml paper/10.3758-s13415-018-0584-6.txt
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/broadway-2018.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')},[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -n -i 'rather\|—' claims/broadway-2018.yaml; sed -n 1,8p papers/match/openneuro-ds003519.yaml >/dev/null; grep -n -i 'cavanagh\|broadway' paper/*.txt | cut -c1-80; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i '1s/Broadway, Frank & Cavanagh (2018)/Broadway et al. (2018)/' claims/broadway-2018.yaml
cat > $TMPDIR/d.py <<'E'
import numpy as np
from scipy import stats as s
sd=5*np.array([.092,.127,.214,.073,.071,.141]);r=np.array([.058,.220,.115,.451,.028,.196])
R=np.eye(6);ic=[.880,.665,.235,.318,.160,.627,.158,.112,-.016,.445,.621,.430,.634,.628,.663]
R[np.triu_indices(6,1)]=ic;R=np.maximum(R,R.T)+np.minimum(R,R.T)-np.diag(np.diag(R));C=R*np.outer(sd,sd)
q=(r*sd).sum()/np.sqrt(C.sum());t=q*np.sqrt(23/(1-q*q));print(q,2*s.t.sf(t,23))
for i,j,rr in((0,1,.357),(3,4,-.502)):
    v=C[i,i]+C[j,j]-2*C[i,j];se=np.sqrt(v/25);print(se,se*np.sqrt((1-rr**2)*24/23))
print('low SE min',.406-.0218)
E
$TMPDIR/v/bin/python $TMPDIR/d.py; python3 tools/claims_check.py claims/broadway-2018.yaml paper/10.3758-s13415-018-0584-6.txt; head -3 claims/broadway-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/broadway-2018.yaml` with 33 claims, and it is ready for the second reader. All quotes match the text. The checker still exits with 2 "value not found" reports. Both are confidence bounds printed as "−.243" and "−.382", a form it doesn't recognise. I confirmed both in the paper.

**Text read**
- I read the full text as served by PubMed Central (PMC6686845): Method, Results, legends and Tables 1 to 4.
- The paper cites no supplement of its own and links no code or data.
- The figure images and the reference list were not supplied. No claim needed them, because every number used is printed in the text, legends or tables.

**Claims**

| | Count |
|---|---|
| Total | 33 |
| With a quote | 31 |
| Marked `inferred` (numbers found only in tables) | 2 |
| With statistics | 24 |
| With expected values | 13 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **Unanswered trials:** they are kept as "not yes", kept as errors, or dropped. The means in Table 1 point to a denominator of 25, so one of the first two, unless there were no omissions.
- **Ospan (working memory span) covariate:** it is raw or z-scored.
    - The paper says z-scored, but its drug effect on the capacity decrement (F = 9.358) fits only raw scores. With z-scores I get about 0.2.
    - The paper also prints F < 1 for what is mathematically the same test. The drug main effect therefore rests on an assumption, and its criterion says so.
- **Rate of false alarms at distractor locations:** the denominator is the actual number of such probes, 13, or 25.
- **d′ when a rate is 0 or 1:** two standard corrections are named.
- **Meng tests comparing correlations:** the open points are mean or median intercorrelation, and N = 20 or 25. The printed Z of −3.224 is closer to N = 25.
- **"Across conditions" in the Figure 2A t tests:** this means six tests, or one per group.

**Printing slips noted in the file**
- r = −.535 is given p = .019 in the Results and .015 in the Figure 5 legend; .015 is correct.
- The two standard errors for the low-span group (.0218 and .406) cannot both be right. I used 10% tolerances there instead.
- "No other effect was significant (p > .802)" cannot include the main effect of Ospan, which is near p = .28.
- The display duration of the visual array is missing from the Method.

**Dataset exposure:** a registry lookup printed a summary of the dataset's file names. I opened none of its files, changed no criterion because of it, and disclosed it in the opening comment.

## End of run

16 turns, 6 minutes, $1.48 at API prices, result: success.
