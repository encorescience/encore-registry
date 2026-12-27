# banjac-2025 · claims · run 52109863729

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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
ls -la paper claims tools | head -80; wc paper/*.txt; grep -rl "24302716" --include=* . --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-025-27298-x.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/banjac-2025.yaml papers/match/zenodo-24302716.yaml; ls -la paper/; cat tools/claims_check.py | head -80; grep -n -A12 24302716 targets/zenodo.json | cut -c1-1500; ls -t claims | tail -3; head -60 claims/bender-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 80,200p tools/claims_check.py; grep -noiE "[A-Za-z0-9_ -]+\.(R|Rmd|qmd|py|ipynb|zip)\b" transcripts/match/zenodo-24302716/paper-match-report.md | head; grep -n -i -E "osf" transcripts/match/zenodo-24302716/paper-match-report.md | cut -c1-500; grep -l "data: elsewhere" claims/*.yaml | head -3; grep -h -B2 -A6 "data: elsewhere" claims/bech-2026.yaml claims/azimi-2020.yaml | head -40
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
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 40 "https://api.osf.io/v2/nodes/ekxm2/files/osfstorage/?view_only=fae9f753b43243f886693609f648b22d" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
if 'data' not in d: print(d)
else:
  for f in d['data']: print(f['attributes']['kind'],f['attributes']['name'])
  print(d['links'].get('next'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import json,urllib.request,collections,re
V="view_only=fae9f753b43243f886693609f648b22d"
def get(u):
    if V not in u: u+=("&" if "?" in u else "?")+V
    return json.load(urllib.request.urlopen(u,timeout=40))
ext=collections.Counter()
def walk(u,p):
    while u:
        d=get(u)
        for f in d['data']:
            n=f['attributes']['name']
            if f['attributes']['kind']=='folder':
                print("DIR",p+n); walk(f['relationships']['files']['links']['related']['href'],p+n+"/")
            else:
                e=n.rsplit('.',1)[-1].lower(); ext[e]+=1
                if e in('r','rmd','qmd','py','ipynb','m','html','zip','rproj','jasp','sps') : print("CODE",p+n,f['links'].get('download'), f['attributes'].get('size'))
        u=d['links'].get('next')
walk("https://api.osf.io/v2/nodes/ekxm2/files/osfstorage/","")
print(ext)
E
python3 -I $TMPDIR/w.py
```

```
DIR WKY_USVs_2024_2025
DIR WKY_MOL_MARKERS_2025
Counter({'xlsx': 13})
```

**Agent calls Bash**

```bash
python3 -c "
from scipy import stats as s
import math
def w(a,sa,b,sb,n,m=None):
    print(s.ttest_ind_from_stats(a,sa,n,b,sb,m or n,equal_var=False))
w(1.83,1.27,1.03,1.12,24); w(4.92,1.08,2.96,1.05,36); w(6.71,.62,3.48,2.17,24)
w(.29,.15,.19,.07,36,35);w(.29,.15,.19,.07,35,36)
for F,a,b in [(8.52,2,60),(8.52,2,33),(8.52,2,66),(3.71,2,140),(6.91,1,63),(6.91,1,64),(3.34,2,64),(3.17,2,138),(12.94,2,33)]: print(F,a,b,s.f.sf(F,a,b))
# logistic odds check
print(23*23,11*11,18/6,(11/13)/3)
for lo,se in [(math.log(529),math.sqrt(2+2/23)),(math.log(121),math.sqrt(2+2/11)),(math.log((11/13)/3),math.sqrt(1/18+1/6+1/11+1/13))]: print(2*s.norm.sf(abs(lo/se)))
# W AMPH calls 1st->4th, paired t p for a range of correlations
for r in (-.5,0,.5):
  sd=math.sqrt(.68**2+.34**2-2*r*.68*.34); t=.63/(sd/12**.5); print(r,t,2*s.t.sf(t,11))
"; python3 -c "
import fitz
d=fitz.open('paper/10.1038-s41598-025-27298-x.supp-41598_2025_27298_MOESM1_ESM.pdf'); print(len(d))
import os; d[7].get_pixmap(dpi=110).save(os.environ['TMPDIR']+'/p8.png'); d[8].get_pixmap(dpi=110).save(os.environ['TMPDIR']+'/p9.png')"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v >/dev/null && v/bin/pip -q install scipy 2>&1 | tail -2; cat > s.py <<'E'
from scipy import stats as s
import math
def w(l,a,sa,b,sb,n,m=None):
    m=m or n; v=sa*sa/n; u=sb*sb/m
    r=s.ttest_ind_from_stats(a,sa,n,b,sb,m,equal_var=False); print(l,r, (v+u)**2/(v*v/(n-1)+u*u/(m-1)))
w('SAL',1.83,1.27,1.03,1.12,24); w('basal',4.92,1.08,2.96,1.05,36); w('WKY amph-sal',3.48,2.17,1.03,1.12,24)
w('spt1',.29,.15,.19,.07,36,35);w('spt1',.29,.15,.19,.07,35,36)
for F,a,b in [(8.52,2,60),(8.52,2,33),(8.52,2,66),(3.71,2,140),(6.91,1,63),(6.91,1,64),(3.34,2,64),(3.17,2,138),(12.94,2,33)]: print(F,a,b,s.f.sf(F,a,b))
for lo,se in [(math.log(529),math.sqrt(2+2/23)),(math.log(121),math.sqrt(2+2/11)),(math.log((11/13)/3),math.sqrt(1/18+1/6+1/11+1/13))]: print('wald',2*s.norm.sf(abs(lo/se)))
for r in (-.5,0,.5):
  sd=math.sqrt(.68**2+.34**2-2*r*.68*.34); t=.63/(sd/12**.5); print('W 1-4',r,t,2*s.t.sf(t,11))
for n,a,b in [('W',(4293.71,817.40),(4982.59,1075.11)),('WKY',(2598.40,965.07),(3459.75,724.49))]:
  for r in (0,.5,.8): 
    sd=math.sqrt(a[1]**2+b[1]**2-2*r*a[1]*b[1]); t=(b[0]-a[0])/(sd/12**.5); print(n,r,2*s.t.sf(t,11))
E
v/bin/python s.py; cd - >/dev/null; ls -A $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-025-27298-x.supp-41598_2025_27298_MOESM1_ESM.pdf",
 "pages": "7-9"
}
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
SAL Ttest_indResult(statistic=np.float64(2.314509887933971), pvalue=np.float64(0.025229721649633146)) 45.29196742851378
basal Ttest_indResult(statistic=np.float64(7.8072780048682455), pvalue=np.float64(4.154911103513705e-11)) 69.94452150010014
WKY amph-sal Ttest_indResult(statistic=np.float64(4.915054933150955), pvalue=np.float64(2.149205681933716e-05)) 34.44194520639357
spt1 Ttest_indResult(statistic=np.float64(3.6155076303109355), pvalue=np.float64(0.0006976282013830572)) 49.860763571927194
spt1 Ttest_indResult(statistic=np.float64(3.582944826842246), pvalue=np.float64(0.0007935912406659235)) 47.83844130305334
8.52 2 60 0.0005534129123995062
8.52 2 33 0.0010393086482467745
8.52 2 66 0.0005110549936376243
3.71 2 140 0.026916216756157556
6.91 1 63 0.010755446412785107
6.91 1 64 0.010719762301589495
3.34 2 64 0.04171284971765961
3.17 2 138 0.0450790334146007
12.94 2 33 7.095962080635817e-05
wald 1.4190340989924693e-05
wald 0.001167245010764789
wald 0.042708772830903984
W 1-4 -0.5 2.4260694855648564 0.03364319373413063
[... 15 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/banjac-2025.yaml <<'E'
# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and the figures
# were not seen, so claims rest on the text, the tables and the legends.
#
# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
# no detail below comes from code.
#
# Data the paper used. Male Wistar (W, n = 36) and Wistar-Kyoto (WKY, n = 36) rats, 8 weeks old.
# Six groups of 12, by line and treatment: d-amphetamine (AMPH) 1 mg/kg, morphine (MORPH) 1 mg/kg,
# or saline (SAL), all subcutaneous.
#   D0 to D2    first sucrose preference test (SPT1), 12 h, water against 2% sucrose
#   D3          basal 50-kHz calls for 10 min after SAL, in a cage; habituation to the CPP arena
#   D4 to D11   conditioning; AMPH and MORPH rats got drug and SAL on alternating days (4 of each),
#               SAL rats got SAL every day; 20 min in the paired compartment after each injection
#   before the fourth drug dose, 10 min in the drug-paired compartment (anticipatory calls and
#               locomotion, supplement)
#   D12         conditioned place preference (CPP) test, 30 min
#   D13 to D14  second sucrose preference test (SPT2)
# Measured variables: number of 50-kHz calls, in total and by type (trill, FM, flat, other), at
# baseline and in minutes 10 to 20 after the first and fourth administration; distance moved (cm)
# in the same minutes; time in the drug-paired and SAL-paired compartments in the first 5, 15 and
# 30 min; sucrose solution drunk (g) divided by body weight (g).
# Missing, as the paper gives it: 1 rat in SPT1, 2 in SPT2, rat WKY25 in the 15 min CPP analysis,
# 1 rat in the anticipatory measurements.
#
# Where the data are. The paper names only its OSF project (osf.io/ekxm2). The registry's match
# record (papers/match/zenodo-24302716.yaml) finds call, locomotion and sucrose files on Zenodo and
# place preference files only on OSF, so the CPP claims are `elsewhere`.
#
# Methods shared by the criteria (Methods, Statistical analyses, unless said otherwise):
# - Call counts are log-transformed; distance and sucrose intake are not (tables S2 and S5). Alpha
#   is 0.05.
# - "Between-subjects ANOVA" is a Line x Treatment ANOVA. For drug-evoked calls and locomotion its
#   error df of 138 mean that the first and fourth administrations are pooled as 144 independent
#   observations, 24 per line and treatment. The criteria do the same.
# - "Within-subjects ANOVA" is Administration x Treatment group within one line, with
#   administration as the repeated factor.
# - Post hoc tests are Welch's t-tests between groups and paired t-tests between administrations,
#   Bonferroni-corrected.
# - Logistic regressions: outcome 1 when a rat emitted at least one call of the type; terms line
#   (reference W), treatment (reference SAL) and their interaction (Tables 1 and 2). Odds ratios
#   and p-values are those of the single coefficients. The printed p-values are Wald tests, as the
#   counts behind the printed odds ratios show (0.0427 for 0.28, 0.0012 for 121).
#
# Details the paper leaves open, with the readings the criteria name:
# - LOG: how zero counts were transformed. The means in table S1 fit a natural logarithm, and the
#   ANOVA df show that zero counts were kept. Readings: (a) ln(N + 1); (b) ln(N) with a zero count
#   set to 0. Reading (a) is the usual one and is listed first.
# - FAMILY: the comparisons over which Bonferroni was applied, and whether a printed p is the
#   corrected one. The printed p = 0.0249 (WKY against W, SAL) is what an uncorrected Welch test
#   gives from the means and SDs of table S1 (0.0252). Readings: (a) corrected over the set of
#   comparisons each criterion names; (b) uncorrected.
# - the error df of the WKY call ANOVA (calls-wky-first-to-fourth-amph);
# - which tests stand behind "MORPH did not affect" (the two morphine claims);
# - the test behind the statements on the first administration alone (Discussion only);
# - how a treatment effect was judged in the logistic models with complete separation
#   (fm-overall-line-only, flat-overall-no-predictor, fm-flat-no-predictor-by-administration);
# - the contrasts of the Type III ANOVA and the SPT2 sample (the spt2 claims);
# - the post hoc test of the CPP (cpp-morph-wky-15min).
# When readings give different outcomes, the rule of docs/protocol.md (Reader, step 3) applies.
#
# The paper disagrees with itself in places, noted where they matter: F(2,60) against F(2,33) for
# the same design; error df of 63 for SPT2, where two missing rats give 64; an interaction with
# p = 0.0451 called a trend; two supplementary tables numbered S5; the Methods give Line x Treatment
# ANOVAs for the CPP and the Results separate ANOVAs for each line.
#
# Tolerances are 10% of the reported value. The attempt recomputes means over the same animals, and
# the printed SDs are spreads across animals, so they are not used as tolerances.
#
# Left out: Figure 4 percentages (only plotted), and remarks in the Discussion with no result shown
# (a negligible number of 22-kHz calls, time spent in the middle compartment).
schema_version: 2
paper: doi:10.1038/s41598-025-27298-x
claims:
- id: fig2a-basal-calls-fewer-in-wky
  statement: WKY rats emit fewer basal 50-kHz calls than W rats.
  source: Results, Basal 50-kHz calls, paragraph 1; Figure 2a; Supplementary Table S1
  quote: Welch's two-sample t-test showed that WKY rats emitted significantly less 50-kHz calls
    compared to W rats
  statistics:
  - test: Welch's two-sample t-test, two-tailed
    statistic: t = 7.78, df = 69.94
    p: 0.0001
    p_relation: "<"
    n: 36 W and 36 WKY rats
  expected:
  - quantity: W, mean log-transformed number of basal calls
    value: 4.92
    tolerance: 0.492
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of basal calls
    value: 2.96
    tolerance: 0.296
    unit: ln(calls)
  criterion: Total basal 50-kHz calls per rat (10 min after SAL, Figure 2 legend), log-transformed
    (Methods), compared between lines with a two-tailed Welch t-test (Results). Run under both LOG
    readings of the header. Reproduced when the WKY mean is lower with p < 0.05 and both means are
    within tolerance under one reading; partially reproduced when the test holds and a mean is
    outside.
- id: fig2b-basal-line-by-type-interaction
  statement: The difference between the lines in basal calling depends on the call type (trill, FM,
    flat), with a significant interaction of line and call type.
  source: Results, Basal 50-kHz calls, paragraph 1; Figure 2b
  quote: Two-way within-subjects ANOVA revealed a significant interaction between line and 50-kHz
    call type
  statistics:
  - test: two-way within-subjects ANOVA, line by call type interaction
    statistic: F(2,140) = 3.71, omega squared = 0.07 (the interval is for omega squared)
    p: 0.0269
    ci:
      level: 0.95
      low: 0.01
      high: 0.16
    n: 36 W and 36 WKY rats
  criterion: ANOVA of the log-transformed number of basal calls of each rat and type (Methods; table
    S1 gives these on the log scale), with call type (trill, FM, flat) as the repeated factor and
    line between rats, which gives the printed df of 2 and 140. Run under both LOG readings of the
    header. Reproduced when the interaction has p < 0.05. The paper names no sphericity correction;
    the uncorrected test is the main one, as the printed df are uncorrected, and a
    Greenhouse-Geisser corrected p is shown as a variant.
- id: fig2b-basal-type-order
  statement: In both lines FM calls are the most frequent basal call type, followed by flats, with
    trills the least frequent.
  source: Results, Basal 50-kHz calls, paragraph 1; Figure 2b; Supplementary Table S1
  quote: Both lines emitted the highest number of FM 50-kHz call types, followed by flats and the
    lowest number of trills
  expected:
  - quantity: W, mean log-transformed number of trills
    value: 1.61
    tolerance: 0.161
    unit: ln(calls)
  - quantity: W, mean log-transformed number of FM calls
    value: 4.18
    tolerance: 0.418
    unit: ln(calls)
  - quantity: W, mean log-transformed number of flats
    value: 2.98
    tolerance: 0.298
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of trills
    value: 0.18
    tolerance: 0.018
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of FM calls
    value: 2.13
    tolerance: 0.213
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of flats
    value: 0.62
    tolerance: 0.062
    unit: ln(calls)
  criterion: Means over the 36 rats of each line of the log-transformed number of basal calls of each
    type (table S1), under both LOG readings of the header. Reproduced when the order FM > flat >
    trill holds in both lines and the six means are within tolerance under one reading; partially
    reproduced when the order holds in both lines and a mean is outside, or the order holds in one
    line only. The order of the untransformed means (Figure 2b plots these) is reported as well.
- id: fig3a-calls-line-effect
  statement: Across treatments and administrations, WKY rats emit fewer 50-kHz calls than W rats after
    injection.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 1; Figure 3a; Supplementary
    Table S1
  quote: Two-way between-subjects ANOVA revealed a significant main effect of line on the number of
    50-kHz calls ... WKY emitted a significantly lower number of calls than W
  statistics:
  - about: main effect of line
    test: two-way between-subjects ANOVA (Line x Treatment group)
    statistic: F(1,138) = 65.19, omega squared = 0.31 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.18
      high: 0.43
    n: 144 observations, 72 rats at two administrations
  - about: WKY against W, post hoc
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: W, mean log-transformed number of calls over all treatments
    value: 3.49
    tolerance: 0.349
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of calls over all treatments
    value: 1.68
    tolerance: 0.168
    unit: ln(calls)
  criterion: Line x Treatment ANOVA of log-transformed total calls in minutes 10 to 20, first and
    fourth administrations pooled as independent observations (header, from the printed df), under
    both LOG readings. Reproduced when the line effect has p < 0.05, WKY is lower and both means are
    within tolerance under one reading; partially reproduced when the effect holds and a mean is
    outside. A mixed model with rat as a random factor is shown as a variant.
- id: fig3a-calls-line-by-treatment-interaction
  statement: The effect of treatment on the number of 50-kHz calls differs between the lines, with a
    significant interaction of line and treatment group.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 1; Figure 3a
  quote: A significant interaction between line and treatment group was also revealed
  statistics:
  - test: two-way between-subjects ANOVA, Line x Treatment group interaction
    statistic: F(2,138) = 10.70, omega squared = 0.12 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.03
      high: 0.23
    n: 144 observations, 72 rats at two administrations
  criterion: The interaction term of the ANOVA of fig3a-calls-line-effect, under both LOG readings of
    the header. Reproduced when it has p < 0.05.
- id: fig3a-amph-increases-calls-both-lines
  statement: In both lines, AMPH-treated rats emit more 50-kHz calls than SAL-treated rats, over the
    first and fourth administrations together.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 1; Figure 3a; Supplementary
    Table S1
  quote: "In both lines, AMPH-treated animals emitted more calls than SAL-treated animals (W: p <
    0.0001; WKY: p < 0.0001)"
  statistics:
  - about: W, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: WKY, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: W, AMPH, mean log-transformed number of calls
    value: 6.71
    tolerance: 0.671
    unit: ln(calls)
  - quantity: W, SAL, mean log-transformed number of calls
    value: 1.83
    tolerance: 0.183
    unit: ln(calls)
  - quantity: WKY, AMPH, mean log-transformed number of calls
    value: 3.48
    tolerance: 0.348
    unit: ln(calls)
  - quantity: WKY, SAL, mean log-transformed number of calls
    value: 1.03
    tolerance: 0.103
    unit: ln(calls)
  criterion: Within each line, a Welch t-test of log-transformed calls, AMPH against SAL, with both
    administrations pooled (24 observations per group, as in table S1, "overall"), under both LOG
    readings of the header. The FAMILY set is the three pairs of treatments within a line. Reproduced
    when AMPH is higher with p < 0.05 in both lines and the four means are within tolerance under one
    LOG reading; partially reproduced when both tests hold and a mean is outside, or one line's test
    holds.
- id: fig3a-wky-fewer-calls-each-treatment
  statement: WKY rats emit fewer 50-kHz calls than W rats in each treatment group (SAL, MORPH, AMPH).
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 1; Figure 3a
  quote: "WKY emitted significantly less 50-kHz calls than W in every treatment group (SAL: p = 0.0249;
    MORPH: p = 0.00019; AMPH: p < 0.0001)"
  statistics:
  - about: SAL, WKY against W
    test: Welch's t-test
    p: 0.0249
    corrected: Bonferroni
  - about: MORPH, WKY against W
    test: Welch's t-test
    p: 0.00019
    corrected: Bonferroni
  - about: AMPH, WKY against W
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  criterion: Within each treatment, a Welch t-test of log-transformed calls, WKY against W, with both
    administrations pooled (24 observations per group), under both LOG readings of the header. The
    FAMILY readings are (a) corrected over the three treatments and (b) uncorrected; the printed SAL
    p is what the uncorrected test gives from table S1, so the paper's numbers support (b), while the
    Methods state a correction. Reproduced when WKY is lower with p < 0.05 in all three groups;
    partially reproduced when in one or two.
- id: fig3a-wky-fewer-calls-first-and-fourth-amph
  statement: WKY rats emit fewer 50-kHz calls than W rats after both the first and the fourth AMPH
    administration.
  source: Discussion, paragraph 2; Abstract; Figure 3a; Supplementary Table S1
  quote: In this study, WKY rats emitted fewer 50-kHz calls compared to W rats following both the first
    and fourth AMPH administrations.
  expected:
  - quantity: W, first AMPH, mean log-transformed number of calls
    value: 6.39
    tolerance: 0.639
    unit: ln(calls)
  - quantity: WKY, first AMPH, mean log-transformed number of calls
    value: 1.64
    tolerance: 0.164
    unit: ln(calls)
  - quantity: W, fourth AMPH, mean log-transformed number of calls
    value: 7.02
    tolerance: 0.702
    unit: ln(calls)
  - quantity: WKY, fourth AMPH, mean log-transformed number of calls
    value: 5.32
    tolerance: 0.532
    unit: ln(calls)
  criterion: The paper prints no test for each administration, so the post hoc test of the Methods is
    used, a Welch t-test of log-transformed calls of the AMPH rats, WKY against W (12 per group), at
    each administration, under both LOG readings of the header. The FAMILY set is the two
    administrations. Reproduced when WKY is lower with p < 0.05 at both and the four means are within
    tolerance under one LOG reading; partially reproduced when both tests hold and a mean is outside,
    or one test holds.
- id: calls-wky-first-to-fourth-amph
  statement: In WKY rats the number of 50-kHz calls rises from the first to the fourth AMPH
    administration, with a significant interaction of treatment group and administration.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 2; Figure 3a; Supplementary
    Table S1
  quote: Two-way within-subjects ANOVAs revealed a significant interaction between treatment group and
    administration only in WKY rats ... The number of 50-kHz calls in WKY rats increased from first to
    fourth AMPH administration
  statistics:
  - about: WKY, treatment group by administration interaction
    test: two-way within-subjects ANOVA
    statistic: F(2,60) = 8.52, omega squared = 0.17 (the interval is for omega squared)
    p: 0.00055
    ci:
      level: 0.95
      low: 0.02
      high: 0.35
  - about: WKY, first against fourth AMPH administration
    test: paired-sample t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
    n: 12 rats
  expected:
  - quantity: WKY, first AMPH, mean log-transformed number of calls
    value: 1.64
    tolerance: 0.164
    unit: ln(calls)
  - quantity: WKY, fourth AMPH, mean log-transformed number of calls
    value: 5.32
    tolerance: 0.532
    unit: ln(calls)
  criterion: In WKY rats, an Administration x Treatment ANOVA of log-transformed calls and a paired
    t-test of first against fourth administration in the AMPH group (Methods), under both LOG
    readings of the header. The FAMILY set is the three treatment groups of the line. The error df of
    60 do not fit 36 rats, and the paper does not explain them. The readings are (a) administration
    as a repeated factor, error df 33, as the Methods say and as printed for locomotion; (b) the 72
    observations as independent, error df 66, of which 60 would be left with six observations missing
    that the paper does not name. Reproduced when the interaction and the paired test have p < 0.05,
    the fourth is higher, and both means are within tolerance under one LOG reading; partially
    reproduced when the rise is significant but the interaction is not, or a mean is outside.
- id: calls-w-no-change-first-to-fourth-amph
  statement: In W rats the number of 50-kHz calls does not differ significantly between the first and
    the fourth AMPH administration.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 2; Figure 3a; Supplementary
    Table S1
  quote: The number of 50-kHz calls in W rats did not differ significantly between the first and fourth
    AMPH administrations.
  criterion: A claim of absence. In the W rats of the AMPH group (n = 12), the paired t-test of
    log-transformed calls, first against fourth administration, Bonferroni-corrected (Methods), at
    p < 0.05. Reproduced when it is not significant; not reproduced when it is. The set of
    comparisons corrected for is not stated. The readings are the three treatment groups of the line,
    or the six line and treatment groups; the uncorrected p is shown as well, since the paper may
    print uncorrected values (header, FAMILY). Both LOG readings are run. The Administration x
    Treatment interaction in W rats, which the paper found significant "only in WKY rats", is
    reported beside it, with the two means, printed as 6.39 (first) and 7.02 (fourth) in table S1.
- id: calls-w-raised-by-first-amph
  statement: In W rats the first AMPH administration already raises the number of 50-kHz calls.
  source: Discussion, paragraph 3; Figure 3a
  quote: In contrast, control W rats showed elevated 50-kHz calls after the first AMPH administration.
  criterion: The Results print no test for the first administration alone, so the post hoc test of the
    Methods is used, a Welch t-test of log-transformed calls after the first administration, AMPH
    against SAL group of W rats (12 per group). The comparison with the SAL treatment is the one the
    Conclusion names. The FAMILY set is the three pairs of treatments within the line; both LOG
    readings of the header are run. Reproduced when AMPH is higher with p < 0.05.
- id: calls-wky-not-raised-by-first-amph
  statement: In WKY rats the first AMPH administration does not increase the number of 50-kHz calls; the
    increase appears only after the fourth.
  source: Discussion, paragraph 3; Abstract; Figure 3a
  quote: Additionally, the first AMPH administration did not increase 50-kHz calls in WKY rats; the
    increase was observed only after the fourth administration.
  criterion: A claim of absence. The Results print no test for one administration alone, so the post
    hoc test of the Methods is used, a Bonferroni-corrected Welch t-test of log-transformed calls,
    AMPH against SAL group of WKY rats (12 per group), at p < 0.05. The comparison with the SAL
    treatment is the one the Conclusion names. The FAMILY set is the three pairs of treatments within
    the line; both LOG readings of the header are run. Reproduced when the test is not significant
    after the first administration and AMPH is higher with p < 0.05 after the fourth; partially
    reproduced when neither is significant; not reproduced when the first is significant.
- id: calls-morph-no-effect
  statement: MORPH does not affect the number of 50-kHz calls in either line.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 2; Figure 3a
  quote: MORPH did not affect call emission in either line.
  criterion: A claim of absence, for which the paper prints no test value. Its two post hoc tests
    (Methods) both bear on the sentence, and both are run in each line on log-transformed calls, at
    p < 0.05 with Bonferroni correction. They are the Welch t-test of MORPH against SAL with both
    administrations pooled (24 observations per group; family, the three pairs of treatments), and
    the paired t-test of first against fourth MORPH administration (12 rats; family, the three
    treatment groups). Reproduced when none of the four tests is significant; not reproduced when any
    is. Both LOG readings of the header and the uncorrected p-values are shown.
- id: fig3b-locomotion-line-effect
  statement: WKY rats travel a shorter distance than W rats, over all treatments.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 3; Figure 3b; Supplementary
    Table S2
  quote: a two-way between-subjects ANOVA showed a significant main effect of line on the traveled
    distance ... WKY rats moved significantly less than W across all conditions
  statistics:
  - about: main effect of line
    test: two-way between-subjects ANOVA (Line x Treatment group)
    statistic: F(1,138) = 95.95, omega squared = 0.40 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.27
      high: 0.52
    n: 144 observations, 72 rats at two administrations
  - about: WKY against W, post hoc
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: W, mean distance over all treatments
    value: 2776.21
    tolerance: 277.6
    unit: cm
  - quantity: WKY, mean distance over all treatments
    value: 1583.13
    tolerance: 158.3
    unit: cm
  criterion: Line x Treatment ANOVA of the distance moved in minutes 10 to 20, untransformed (table
    S2), first and fourth administrations pooled as independent observations (header, from the printed
    df). Reproduced when the line effect has p < 0.05, WKY is lower and both means are within
    tolerance; partially reproduced when the effect holds and a mean is outside. The two lines are
    also compared within each treatment, since the sentence says "across all conditions".
- id: fig3b-locomotion-treatment-effect
  statement: Treatment affects the distance travelled; AMPH-treated rats travel further than SAL-treated
    and MORPH-treated rats.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 3; Figure 3b
  quote: The same ANOVA test revealed a significant main effect of treatment ... AMPH-treated animals
    traveled a larger distance compared to SAL-treated ( p < 0.0001) and MORPH-treated animals
  statistics:
  - about: main effect of treatment
    test: two-way between-subjects ANOVA (Line x Treatment group)
    statistic: F(2,138) = 184.65, omega squared = 0.72 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.63
      high: 0.79
    n: 144 observations, 72 rats at two administrations
  - about: AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: AMPH against MORPH
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  criterion: The treatment term of the ANOVA of fig3b-locomotion-line-effect, and Welch t-tests of AMPH
    against SAL and against MORPH with both lines and administrations pooled (48 observations per
    group), Bonferroni-corrected over the three pairs of treatments (header, FAMILY). Reproduced when
    the treatment effect and both comparisons have p < 0.05 with AMPH higher; partially reproduced
    when the effect and one comparison hold.
- id: fig3b-locomotion-interaction-trend
  statement: Line and treatment group tend to interact in their effect on the distance travelled, which
    the paper calls a trend although the printed p is below 0.05.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 3; Figure 3b
  quote: A trend towards significant interaction between the line and treatment group was also observed
  statistics:
  - test: two-way between-subjects ANOVA, Line x Treatment group interaction
    statistic: F(2,138) = 3.17, omega squared = 0.03 (the interval is for omega squared)
    p: 0.0451
    ci:
      level: 0.95
      low: 0.0
      high: 0.1
    n: 144 observations, 72 rats at two administrations
  expected:
  - quantity: F statistic of the Line x Treatment interaction, distance moved
    value: 3.17
    tolerance: 0.317
  criterion: The interaction term of the ANOVA of fig3b-locomotion-line-effect. "Trend" has no
    threshold in the paper, and its p is under the paper's own 0.05, so the claim is judged on the F
    value. Reproduced when F is within tolerance; partially reproduced when it is outside and p is
    below 0.1.
- id: fig3b-amph-increases-locomotion-both-lines
  statement: In both lines, AMPH-treated rats travel further than SAL-treated rats, over the first and
    fourth administrations together.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 3; Figure 3b; Supplementary
    Table S2
  quote: "In both lines, AMPH-treated animals moved significantly more than SAL-treated animals (W: p <
    0.0001; WKY: p < 0.0001)."
  statistics:
  - about: W, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: WKY, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: W, AMPH, mean distance
    value: 4638.15
    tolerance: 463.8
    unit: cm
  - quantity: W, SAL, mean distance
    value: 1738.27
    tolerance: 173.8
    unit: cm
  - quantity: WKY, AMPH, mean distance
    value: 3029.07
    tolerance: 302.9
    unit: cm
  - quantity: WKY, SAL, mean distance
    value: 859.39
    tolerance: 85.9
    unit: cm
  criterion: Within each line, a Welch t-test of the distance moved in minutes 10 to 20, AMPH against
    SAL, both administrations pooled (24 observations per group, table S2, "overall"),
    Bonferroni-corrected over the three pairs of treatments within a line (header, FAMILY).
    Reproduced when AMPH is higher with p < 0.05 in both lines and the four means are within
    tolerance; partially reproduced when both tests hold and a mean is outside, or one line's test
    holds.
- id: locomotion-first-to-fourth-amph-both-lines
  statement: In both lines the distance travelled rises from the first to the fourth AMPH
    administration, with a significant interaction of treatment group and administration.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 4; Figure 3b; Supplementary
    Table S2
  quote: "Two-way within subject ANOVAs showed a significant interaction between treatment group and
    administration within both lines ... Traveled distance increased from first to fourth AMPH
    administration in both lines (W: p = 0.006; WKY: p = 0.00081)."
  statistics:
  - about: W, treatment group by administration interaction
    test: two-way within-subjects ANOVA
    statistic: F(2,33) = 12.94, omega squared = 0.25 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.02
      high: 0.48
    n: 36 rats
  - about: WKY, treatment group by administration interaction
    test: two-way within-subjects ANOVA
    statistic: F(2,33) = 13.04, omega squared = 0.25 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.02
      high: 0.48
    n: 36 rats
  - about: W, first against fourth AMPH administration
    test: paired-sample t-test
    p: 0.006
    corrected: Bonferroni
    n: 12 rats
  - about: WKY, first against fourth AMPH administration
    test: paired-sample t-test
    p: 0.00081
    corrected: Bonferroni
    n: 12 rats
  expected:
  - quantity: W, first AMPH, mean distance
    value: 4293.71
    tolerance: 429.4
    unit: cm
  - quantity: W, fourth AMPH, mean distance
    value: 4982.59
    tolerance: 498.3
    unit: cm
  - quantity: WKY, first AMPH, mean distance
    value: 2598.40
    tolerance: 259.8
    unit: cm
  - quantity: WKY, fourth AMPH, mean distance
    value: 3459.75
    tolerance: 346.0
    unit: cm
  criterion: Within each line, an Administration x Treatment ANOVA of the distance moved, with
    administration as the repeated factor (error df 33 as printed), and a paired t-test of first
    against fourth administration in the AMPH group, Bonferroni-corrected over the three treatment
    groups of the line (header, FAMILY). Reproduced when, in both lines, the interaction and the
    paired test have p < 0.05 with the fourth higher, and the four means are within tolerance;
    partially reproduced when the tests hold and a mean is outside, or when they hold in one line.
- id: locomotion-morph-no-effect
  statement: MORPH does not affect locomotor activity in either line.
  source: Results, Drug-evoked 50-kHz calls and locomotion, paragraph 4; Figure 3b
  quote: MORPH did not affect locomotor activity in either line.
  criterion: A claim of absence, for which the paper prints no test value. As for calls-morph-no-effect,
    on the untransformed distance, in each line, at p < 0.05 with Bonferroni correction. The tests are
    the Welch t-test of MORPH against SAL with both administrations pooled (24 observations per group;
    family, the three pairs of treatments), and the paired t-test of first against fourth MORPH
    administration (12 rats; family, the three treatment groups). Reproduced when none of the four
    tests is significant; not reproduced when any is. The uncorrected p-values are shown.
- id: locomotion-wky-raised-by-first-amph
  statement: In WKY rats the first AMPH administration already raises locomotor activity above the SAL
    treatment, unlike the 50-kHz calls.
  source: Discussion, paragraph 8; Conclusion; Figure 3b
  quote: Remarkably, WKY rats demonstrated an elevated locomotor response to the first AMPH
    administration, contrary to 50-kHz calls.
  criterion: The Results print no test for the first administration alone, so the post hoc test of the
    Methods is used, a Welch t-test of the distance moved after the first administration, AMPH against
    SAL group of WKY rats (12 per group), Bonferroni-corrected over the three pairs of treatments
    (header, FAMILY). The comparison with SAL is the one the Conclusion names. Reproduced when AMPH is
    higher with p < 0.05. The contrast with the calls is tested by calls-wky-not-raised-by-first-amph,
    and its outcome is reported in the notes.
- id: tables3-call-types-under-amph
  statement: Under AMPH, W rats emit more trills, FM calls and flats on average than WKY rats, over both
    administrations.
  source: Supplementary Table S3, "Overall trills and flats"
  inferred: Read from the means in Supplementary Table S3; no sentence states the comparison, and the
    supplement says that these numbers were not tested.
  expected:
  - quantity: W, AMPH, mean number of trills
    value: 38.33
    tolerance: 3.833
    unit: calls
  - quantity: W, AMPH, mean number of FM calls
    value: 602.54
    tolerance: 60.25
    unit: calls
  - quantity: W, AMPH, mean number of flats
    value: 262.25
    tolerance: 26.23
    unit: calls
  - quantity: WKY, AMPH, mean number of trills
    value: 6.96
    tolerance: 0.696
    unit: calls
  - quantity: WKY, AMPH, mean number of FM calls
    value: 78.04
    tolerance: 7.804
    unit: calls
  - quantity: WKY, AMPH, mean number of flats
    value: 13.88
    tolerance: 1.388
    unit: calls
  criterion: Untransformed means over the 24 observations of each line (12 rats, first and fourth
    administration), as in table S3. No test, as the paper made none. Reproduced when the six means
    are within tolerance; partially reproduced when W is higher for all three types and a mean is
    outside.
- id: table1-trill-overall-treatment-only
  statement: Over both administrations, only treatment predicts whether a rat emits trills; the odds are
    529 times higher with AMPH than with SAL.
  source: Results, Probability of trill, FM and flat call emission, paragraph 3; Table 1, upper part
  quote: only treatment was a significant predictor (ref = SAL) for the probability of emitting a trill
    call. The odds of rats emitting trills were 529 times higher for treatment with AMPH than for
    treatment with SAL
  statistics:
  - about: AMPH against SAL, adjusted odds ratio 529
    test: binary logistic regression
    p: 0.001
    p_relation: "<"
    n: 144 observations
  - about: WKY against W
    test: binary logistic regression
    p: 0.99
    n: 144 observations
  expected:
  - quantity: adjusted odds ratio of emitting a trill, AMPH against SAL
    value: 529
    tolerance: 52.9
  - quantity: McFadden R2 of the trill model
    value: 0.63
    tolerance: 0.063
  - quantity: AIC of the trill model
    value: 75.0
    tolerance: 7.5
  criterion: Logistic regression of trill emission (0 or 1) on line, treatment and their interaction
    over the 144 observations of both administrations (Methods; Table 1; references W and SAL).
    Reproduced when the AMPH coefficient has p < 0.05, the line, MORPH and interaction coefficients do
    not, and the expected values are within tolerance; partially reproduced when the pattern of
    significance holds and a value is outside. Table 1 prints a 95% interval of 50.73 to 19 841.45 for
    the odds ratio.
- id: table1-fm-overall-line-only
  statement: Over both administrations, line and not treatment predicts whether a rat emits FM calls; the
    odds are 72% lower in WKY than in W rats.
  source: Results, Probability of trill, FM and flat call emission, paragraph 3; Table 1, lower part
  quote: For the probability of emitting FM calls, treatment was not a significant predictor, but the
    line was. The odds of WKY rats emitting FM calls are 72% lower than for W rats
  statistics:
  - about: WKY against W, adjusted odds ratio 0.28
    test: binary logistic regression
    p: 0.043
    ci:
      level: 0.95
      low: 0.08
      high: 0.93
    n: 144 observations
  - about: AMPH against SAL
    test: binary logistic regression
    p: 0.99
    n: 144 observations
  - about: MORPH against SAL
    test: binary logistic regression
    p: 0.732
    n: 144 observations
  expected:
  - quantity: adjusted odds ratio of emitting an FM call, WKY against W
    value: 0.28
    tolerance: 0.028
  - quantity: McFadden R2 of the FM model
    value: 0.29
    tolerance: 0.029
  - quantity: AIC of the FM model
    value: 137.42
    tolerance: 13.74
  criterion: Logistic regression of FM emission (0 or 1) on line, treatment and their interaction over
    the 144 observations (Methods; Table 1; references W and SAL). Treatment is judged on the Wald
    p-values of its coefficients, as Table 1 prints them. Reproduced when the line coefficient has
    p < 0.05, the AMPH and MORPH coefficients do not, and the expected values are within tolerance;
    partially reproduced when that pattern holds and a value is outside, or the line effect alone
    holds. The AMPH odds ratio of Table 1 (38549597.63) shows complete separation, where a Wald test
    cannot find an effect, so a likelihood-ratio test of the treatment factor is shown as a variant.
- id: flat-overall-no-predictor
  statement: Over both administrations, neither line nor treatment significantly predicts whether a rat
    emits flat calls.
  source: Results, Probability of trill, FM and flat call emission, paragraph 3
  quote: No significant predictor was found for the probability of emitting a flat call.
  criterion: A claim of absence. Logistic regression of flat emission (0 or 1) on line, treatment and
    their interaction over the 144 observations, as for the trill and FM models (Methods). The paper
    prints no values for this model; the test is the one of Table 1, the Wald p of each coefficient
    except the intercept, at 0.05. Reproduced when none is below 0.05; not reproduced when any is. A
    model without the interaction and likelihood-ratio tests of the factors are shown as variants.
- id: table2-trill-fourth-treatment
  statement: After the fourth administration the odds of emitting trills are 121 times higher with AMPH
    than with SAL.
  source: Results, Probability of trill, FM and flat call emission, paragraph 4; Table 2
  quote: The probability of rats emitting trill calls after the fourth administration was 121 times
    higher for treatment with AMPH than for treatment with SAL
  statistics:
  - about: AMPH against SAL, adjusted odds ratio 121
    test: binary logistic regression
    p: 0.0011
    ci:
      level: 0.95
      low: 10.52
      high: 4714.53
    n: 72 rats
  expected:
  - quantity: adjusted odds ratio of emitting a trill after the fourth administration, AMPH against SAL
    value: 121
    tolerance: 12.1
  - quantity: McFadden R2 of the model
    value: 0.78
    tolerance: 0.078
  - quantity: AIC of the model
    value: 32.65
    tolerance: 3.265
  criterion: Logistic regression of trill emission (0 or 1) after the fourth administration on line,
    treatment and their interaction over 72 rats (Methods; Table 2; references W and SAL). Reproduced
    when the AMPH coefficient has p < 0.05 and the expected values are within tolerance; partially
    reproduced when it is significant and a value is outside.
- id: trill-first-no-treatment-association
  statement: After the first administration, treatment is not significantly associated with the
    probability of emitting trills.
  source: Results, Probability of trill, FM and flat call emission, paragraph 4
  quote: Separate models for the first and fourth administration showed a significant association between
    the probability of emitting trill and treatment only after the fourth administration.
  criterion: A claim of absence. Logistic regression of trill emission (0 or 1) after the first
    administration on line, treatment and their interaction over 72 rats (Methods). The paper prints
    no values for this model; the test is the one of Tables 1 and 2, the Wald p of the AMPH and MORPH
    coefficients, at 0.05. Reproduced when neither is below 0.05; not reproduced when one is. The
    share of rats emitting trills in each group and a likelihood-ratio test of treatment are shown,
    since a Wald test cannot find an effect where a group has no trills (table S3 prints 0.00 trills
    for both SAL groups).
- id: fm-flat-no-predictor-by-administration
  statement: Neither line nor treatment significantly predicts the emission of flat or FM calls when the
    first and the fourth administrations are analysed separately.
  source: Results, Probability of trill, FM and flat call emission, paragraph 4
  quote: No significant predictor was found for the probability of emitting flat or FM calls following the
    first or fourth administration.
  criterion: A claim of absence. Four logistic regressions (FM and flat, first and fourth administration)
    of emission (0 or 1) on line, treatment and their interaction, 72 rats each (Methods). The paper
    prints no values; the test is the one of Tables 1 and 2, the Wald p of each coefficient except the
    intercept, at 0.05. Reproduced when none is below 0.05 in any of the four models; not reproduced
    when any is, with the models named. Models without the interaction and likelihood-ratio tests of
    the factors are shown as variants.
- id: cpp-morph-wky-15min
  statement: In the first 15 min of the place preference test, WKY rats spend more time in the
    MORPH-paired than in the SAL-paired compartment.
  source: Results, Conditioned place preference, paragraph 1; Figure 5a; Supplementary Table S4
  quote: Separate two-way ANOVAs for each line revealed a significant interaction only when first 15 min.
    were tested ... WKY rats spent significantly more time in MORPH-associated than SAL-associated
    compartment.
  statistics:
  - test: two-way ANOVA, interaction
    statistic: F(2,64) = 3.34, omega squared = 0.06 (the interval is for omega squared)
    p: 0.0415
    ci:
      level: 0.95
      low: 0.0
      high: 0.19
  data: elsewhere
  where: OSF ekxm2 (https://osf.io/ekxm2), the project the paper's Data availability section links
  expected:
  - quantity: WKY, MORPH, mean log-transformed time in the drug-paired compartment, 0 to 15 min
    value: 5.62
    tolerance: 0.562
    unit: ln(s)
  - quantity: WKY, MORPH, mean log-transformed time in the SAL-paired compartment, 0 to 15 min
    value: 5.16
    tolerance: 0.516
    unit: ln(s)
  criterion: In WKY rats, a Compartment (drug-paired, SAL-paired) x Treatment ANOVA of the
    log-transformed time in the first 15 min (table S4), without WKY25, whose value was missing (text
    above table S4). With 35 rats and two compartments, the printed error df of 64 mean that the 70
    values were treated as independent; an ANOVA with compartment as a repeated factor is shown as a
    variant. The Methods describe Line x Treatment ANOVAs instead, but only the ANOVA by line gives
    the printed result. The post hoc test in the MORPH group is not named. The readings are the two
    the Methods give, (a) a paired t-test and (b) a Welch t-test, each Bonferroni-corrected over the
    three treatment groups and uncorrected. Reproduced when the interaction and the post hoc test have
    p < 0.05 with more time in the MORPH-paired compartment, and both means are within tolerance;
    partially reproduced when only the interaction or only the post hoc test holds, or a mean is
    outside.
- id: cpp-no-other-preference
  statement: No other drug-dependent place preference is seen; the interaction is not significant in WKY
    rats at 5 or 30 min, or in W rats at any of the three times.
  source: Discussion, paragraph 10; Results, Conditioned place preference, paragraph 1; Figure 5a
  quote: The only effect observed was a significant preference for MORPH in WKY rats after 15 min.
  data: elsewhere
  where: OSF ekxm2 (https://osf.io/ekxm2), the project the paper's Data availability section links
  criterion: A claim of absence. The Compartment x Treatment ANOVA of cpp-morph-wky-15min, on
    log-transformed times (table S4), in W rats at 5, 15 and 30 min and in WKY rats at 5 and 30 min.
    Reproduced when none of the five interactions has p < 0.05; not reproduced when any has. The
    paper names the family-wise error over the three times as a concern and does not say that these p
    were corrected, so the uncorrected p decides. AMPH-paired against SAL-paired time in each line is
    reported as well.
- id: fig6-spt1-wky-less-sucrose
  statement: Before drug treatment (SPT1), WKY rats drink less sucrose solution per body weight than W
    rats.
  source: Results, Sucrose preference, paragraph 1; Figure 6; first Supplementary Table S5
  quote: revealed a significant difference in sucrose consumption between the lines after the first and
    the second SPT ... WKY rats consumed less sucrose solution compared to W rats in both tests.
  statistics:
  - test: two-sample two-tailed t-test
    statistic: t = 3.67, df = 45.80
    p: 0.0006
    n: 71 rats
  expected:
  - quantity: W, mean sucrose intake per body weight, SPT1
    value: 0.29
    tolerance: 0.029
    unit: g/g
  - quantity: WKY, mean sucrose intake per body weight, SPT1
    value: 0.19
    tolerance: 0.019
    unit: g/g
  criterion: Sucrose solution drunk (g) divided by body weight (g), untransformed, compared between lines
    with a two-tailed Welch t-test (Methods; the fractional df fit Welch). One rat is missing, and the
    three rats without a sucrose preference stay in (Methods, SPT). Reproduced when WKY is lower with
    p < 0.05 and both means are within tolerance; partially reproduced when the test holds and a mean
    is outside.
- id: fig6-spt2-wky-less-sucrose
  statement: After drug treatment (SPT2), WKY rats still drink less sucrose solution per body weight than
    W rats.
  source: Results, Sucrose preference, paragraph 1; Figure 6; first Supplementary Table S5
  quote: revealed a significant difference in sucrose consumption between the lines after the first and
    the second SPT ... WKY rats consumed less sucrose solution compared to W rats in both tests.
  statistics:
  - about: main effect of line
    test: two-way between-subjects ANOVA (Line x Treatment group), Type III
    statistic: F(1,63) = 6.91, omega squared = 0.08 (the interval is for omega squared)
    p: 0.0107
    ci:
      level: 0.95
      low: 0.0
      high: 0.24
  expected:
  - quantity: W, mean sucrose intake per body weight, SPT2
    value: 0.17
    tolerance: 0.017
    unit: g/g
  - quantity: WKY, mean sucrose intake per body weight, SPT2
    value: 0.13
    tolerance: 0.013
    unit: g/g
  criterion: Line x Treatment ANOVA with Type III sums of squares (Methods) of sucrose solution drunk
    divided by body weight, in SPT2, keeping the rats without a sucrose preference (Methods, SPT). Two
    details are open. The contrasts are not named; the readings are (a) sum-to-zero contrasts, under
    which a Type III main effect is averaged over treatments, and (b) R's default treatment contrasts.
    Two missing rats give 64 error df and the paper prints 63, so one more may have been left out; the
    test uses every rat with a value. Reproduced when the line effect has p < 0.05, WKY is lower and
    both means are within tolerance; partially reproduced when the effect holds and a mean is outside.
- id: spt2-no-drug-effect
  statement: Drug treatment does not influence sucrose intake in the second sucrose preference test.
  source: Results, Sucrose preference, paragraph 1; Figure 6
  quote: Drug treatment did not influence sucrose intake in the second SPT.
  criterion: A claim of absence. The main effect of treatment in the Type III ANOVA of
    fig6-spt2-wky-less-sucrose, at p < 0.05, under both contrast readings given there, sum-to-zero
    first. Reproduced when it is not significant; not reproduced when it is. The paper prints no value
    for it. The Line x Treatment interaction is reported as well.
- id: supp-anticipatory-calls-line-only
  statement: In the 10 min before the fourth administration, WKY rats emit fewer anticipatory 50-kHz calls
    than W rats, and line is the only significant effect.
  source: Supplementary file 1, Anticipatory 50-kHz calls and locomotion; Fig. S1a; second Table S5
  quote: revealed only a significant effect of line
  statistics:
  - about: main effect of line
    test: two-way between-subjects ANOVA (Line x Treatment group)
    statistic: F(1,65) = 32.76, omega squared = 0.31 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.13
      high: 0.49
    n: 71 rats
  expected:
  - quantity: W, mean log-transformed number of anticipatory calls
    value: 3.57
    tolerance: 0.357
    unit: ln(calls)
  - quantity: WKY, mean log-transformed number of anticipatory calls
    value: 1.98
    tolerance: 0.198
    unit: ln(calls)
  criterion: Line x Treatment ANOVA of the log-transformed number of calls in the 10 min in the
    drug-paired compartment before the fourth administration (supplement), one rat missing, under both
    LOG readings of the header. Reproduced when the line effect has p < 0.05 with WKY lower, treatment
    and the interaction do not, and both means are within tolerance under one reading; partially
    reproduced when the line effect holds and another part does not. With one rat missing the type of
    the sums of squares can matter slightly and is not given for this test; Type III, which the
    Methods use for unequal groups, is used and Type II shown.
- id: supp-anticipatory-locomotion-line-effect
  statement: In the 10 min before the fourth administration, WKY rats travel a shorter distance than W
    rats.
  source: Supplementary file 1, Anticipatory 50-kHz calls and locomotion; Fig. S1b; second Table S5
  quote: A similar main effect was observed for traveled distance
  statistics:
  - about: main effect of line
    test: two-way between-subjects ANOVA (Line x Treatment group)
    statistic: F(1,66) = 111.50, omega squared = 0.61 (the interval is for omega squared)
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.44
      high: 0.73
    n: 72 rats
  expected:
  - quantity: W, mean anticipatory distance
    value: 3374.54
    tolerance: 337.5
    unit: cm
  - quantity: WKY, mean anticipatory distance
    value: 2013.82
    tolerance: 201.4
    unit: cm
  criterion: Line x Treatment ANOVA of the untransformed distance moved in the 10 min before the fourth
    administration (supplement). Reproduced when the line effect has p < 0.05, WKY is lower and both
    means are within tolerance; partially reproduced when the effect holds and a mean is outside. The
    treatment and interaction terms are reported as well.
- id: supp-anticipatory-trill-flat-no-predictor
  statement: Drug treatment does not predict whether rats of either line emit trill or flat calls in the
    10 min before the fourth administration.
  source: Supplementary file 1, Anticipatory 50-kHz calls and locomotion
  quote: showed no significant predictors in either line
  criterion: A claim of absence. Logistic regressions of trill and of flat emission (0 or 1) in the 10
    min before the fourth administration, at 0.05 on the Wald p of each coefficient except the
    intercept, as in Tables 1 and 2. The paper prints no values. The form of the model is open. The
    readings are (a) a model within each line with treatment alone (reference SAL), as "in either line"
    suggests, and (b) the model of the Methods with line, treatment and their interaction, judged on
    the treatment and interaction terms. Reading (a) is the closer to the sentence and decides if the
    two differ. Reproduced when no term is below 0.05; not reproduced when any is.
E
python tools/claims_check.py claims/banjac-2025.yaml paper/10.1038-s41598-025-27298-x.txt
grep -nE "—|–|\brather\b" claims/banjac-2025.yaml; git status --short | head
python -c "
import yaml;d=yaml.safe_load(open('claims/banjac-2025.yaml'))['claims']
print(len(d),*[(k,sum(k in c for c in d)) for k in('quote','inferred','statistics','expected','criterion')])"
awk 'length>105' claims/banjac-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The quote checker passes. A recount of the Discussion shows a few source pointers name the wrong paragraph, so I'm correcting those.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/banjac-2025.yaml';s=open(p).read()
for a,b,n in [("Discussion, paragraph 8;","Discussion, paragraph 9;",1),("Discussion, paragraph 10;","Discussion, paragraph 11;",1),
 ("Probability of trill, FM and flat call emission, paragraph 3","Probability of trill, FM and flat call emission, paragraph\n    beginning \"The regression model\"",3),
 ("Probability of trill, FM and flat call emission, paragraph 4","Probability of trill, FM and flat call emission, paragraph\n    beginning \"Separate models\"",3)]:
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/banjac-2025.yaml paper/10.1038-s41598-025-27298-x.txt; git status --short claims; rm -rf $TMPDIR/v $TMPDIR/s.py $TMPDIR/w.py
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/banjac-2025.yaml` is written, and the quote checker finds 0 problems. I did not commit it.

**Text read**
- The version of record (Europe PMC, PMC12686103), with Methods, Tables 1 and 2 and legends, plus Supplementary file 1.
- No PDF of the main text was supplied and I did not see any figures. Claims rest on the text, tables and legends.
- The paper links no code. I listed the OSF project it cites by folder and file type only: 13 xlsx files, no scripts. I opened no data files.

**Claims:** 35 in total. 34 have quotes and 1 is marked `inferred` (Table S3 means). 20 have statistics, 19 have expected values, and all 35 have a criterion.

The two place preference claims are `data: elsewhere` (OSF ekxm2). The registry's match record finds no place preference file on Zenodo.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| Log transform of zero counts | ln(N+1), or ln(N) with zeros set to 0 |
| Bonferroni | corrected over the comparisons each criterion names, or uncorrected; the printed p = 0.0249 matches an uncorrected test on the Table S1 values (0.0252) |
| WKY call ANOVA, F(2,60) | administration repeated (error df 33), or observations independent (error df 66); neither gives 60 |
| "MORPH did not affect" | MORPH against SAL, and first against fourth dose; both must be non-significant |
| Effects of the first dose alone (Discussion only, no test printed) | the Methods' post hoc test, against SAL |
| Logistic models where every rat in a group called, or none did | Wald p decides, as in the paper's tables; likelihood-ratio test shown as a variant |
| Second sucrose test, Type III contrasts | sum-to-zero, or R's default |
| Place preference post hoc test | paired or Welch t-test |
| Anticipatory trill and flat model | one model per line (decides if they differ), or the full model |

**Missing from the paper**
- Test values for the claims of no effect (morphine, flat calls, drug effect on sucrose, other place preference times) and for the first dose alone.
- Which rats were left out of the F(2,60) test, and of the second sucrose test (error df 63 printed, where two missing rats give 64).
- The Figure 4 percentages, which are only plotted, so no claim covers them.

**Inconsistencies noted in the file**
- An interaction with p = 0.0451 is called a trend.
- Two supplementary tables are both numbered S5.
- The Methods and Results describe different ANOVAs for place preference.

## End of run

14 turns, 4 minutes, $1.69 at API prices, result: success.
