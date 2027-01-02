# lopezcaballero-2023 · claims-check · run 53183348248

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; cat claims/lopezcaballero-2023.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/lopezcaballero-2023.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md; ls claims | head; ls docs
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (53.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ab93f13-bc4c-48ef-9a1e-308ebe67c0a6/tool-results/bfutdvq70.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

**Agent calls Read**

```json
{
 "file_path": "claims/lopezcaballero-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Lopez-Caballero et al. (2023), European Journal of Neuroscience,
2	# doi:10.1111/ejn.16107, "Is source-resolved magnetoencephalographic mismatch negativity a viable
3	# biomarker for early psychosis?". Data in OPENNEURO:ds004837.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md. The dataset's data and files were not
6	# opened.
7	#
8	# Text read: the full text as served by PubMed Central (PMC10837325, JATS flattened), with its
9	# Method, Tables 1 to 4 and figure legends. No PDF or figure image was supplied, so values shown
10	# only in the plots are not given here.
11	# NOT READ: the supplement (Figure S1 and Tables S1 to S4), which is cited but not supplied. Figure
12	# S1 shows the A1 values of Figure 4b before the log transform. Tables S1 to S4 hold the grey
13	# matter volumes and their tests. Only the two volume claims rest on it (volumes-no-difference-fesz
14	# and volumes-no-difference-fep). The main text states their result, test threshold and correction,
15	# but not the test's name or the means.
16	# Code: the paper links none, so none was read. The analyses used MaxFilter, EEGLAB, Brainstorm,
17	# DUNEuro, FreeSurfer, the HCP pipelines and SPSS 26. Of these only the version of SPSS is given.
18	#
19	# Data the paper used: 32 healthy controls (C) and 35 first-episode psychosis patients (FEP), of
20	# whom 27 have a schizophrenia spectrum diagnosis (FEsz: schizophrenia 17, schizoaffective 1,
[... 1146 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.16107.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#+ |Reader",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
tail -3 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ab93f13-bc4c-48ef-9a1e-308ebe67c0a6/tool-results/bqfunyvuf.txt
```

```
functioning among the correlations, but no result is printed for them; they are shown if the
    data allow and do not count.
claims/lopezcaballero-2023.yaml: 33 claims, 31 quotes, 66 statistical values, 0 problems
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
grep -ln "^checks:" claims/*.yaml | head; f=$(grep -ln "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f; grep -n "checks\|kind\|ready\|changes" tools/claims_check.py | head -30
python3 - <<'E'
import math
from math import sqrt
def t(m1,s1,n1,m2,s2,n2):
    sp=sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2)); return (m2-m1)/(sp*sqrt(1/n1+1/n2))
for l,a in {'age':(22.7,3.7,35,24.4,4.9,32),'pses':(42.5,14.4,35,47.1,9.7,32),'ses':(29.9,11.3,35,45.1,10,32),'voc':(49.6,7.8,35,51.8,5.1,32),'reas':(51.7,8.9,35,59,5.6,32),'mccb':(33.2,13.9,35,51.9,8,32),'age2':(22.7,3.8,26,24.7,5,26),'pses2':(40.4,13.2,26,44.8,8.7,26),'mccb2':(32.1,15.4,26,51.1,8,26)}.items(): print(l,round(t(*a),2))
def chi(a,b,c,d,y=0):
    n=a+b+c+d; return n*(abs(a*d-b*c)-y*n/2)**2/((a+b)*(c+d)*(a+c)*(b+d))
print(chi(26,9,18,14),chi(20,6,15,11),chi(20,6,15,11,1),chi(26,9,18,14,1))
for tt,n1,n2 in [(1.2,26,26),(1.57,26,26),(2.23,26,26),(1.02,26,26),(1.27,35,32),(1.66,35,32),(2.19,35,32),(1.34,35,32)]: print(tt,round(tt*sqrt(1/n1+1/n2),3))
T={'A1L':(.28,.20,.30,.15,.32,.16,.47,.32),'A1R':(.27,.15,.46,.33,.33,.19,.51,.32),'MBL':(.2,.1,.22,.1,.26,.16,.29,.18),'MBR':(.28,.18,.38,.222,.32,.16,.44,.18),'LBL':(.26,.16,.28,.13,.27,.12,.41,.26),'LBR':(.28,.18,.47,.34,.34,.2,.51,.31),'PBL':(.28,.18,.3,.14,.28,.18,.43,.26),'PBR':(.28,.17,.28,.17,.32,.17,.32,.17)}
for k,v in T.items(): print(k,[round(x/sqrt(26),3) for x in v[1::2]],sum(v[0::2])/4)
# BH over 32
P=[.36,.582,.699,.033,.339,.89,.673,.447,.307,.977,.828,.306,.528,.015,.253,.022,.517,.116,.762,.124,.78,.707,.958,.761,.649,.59,.933,.878,.914,.396,.604,.838]
s=sorted(P);print(len(P),min(p*32/(i+1) for i,p in enumerate(s)))
from statistics import NormalDist
N=NormalDist().cdf;print(2*N(-.305))
E
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
claims/aerts-2018.yaml
claims/agarwal-2018.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alagapan-2016.yaml
claims/alasfour-2024.yaml
claims/alatorre-cruz-2022.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
[... 64 more lines not kept]
```

**Agent**

The checker passes, and I have read the paper against every claim. I'm applying the corrections now, after one check on how the paper rounds its numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
p='claims/lopezcaballero-2023.yaml'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""#   two-sided with pooled variance""","""#   two-sided with pooled variance""",0) if False else None
r("""# two-sided with pooled variance: the printed degrees of freedom are n - 2 and the printed p values
# are two-sided. Significance is p < 0.05. Cohen's d has no formula in the paper; the printed values
# equal t x sqrt(1/n1 + 1/n2), the mean difference over the pooled standard deviation.
""","""# two-sided with pooled variance: the printed degrees of freedom are n - 2 and the printed p values
# are two-sided. Significance is p < 0.05 (legends of Table 2 and Figure 4). Cohen's d has no formula
# in the paper; the printed values are t x sqrt(1/n1 + 1/n2), the mean difference over the pooled
# standard deviation, cut to two decimals and not rounded (2.23 gives 0.618, printed .61). The printed
# p values of the t and F tests are cut the same way (F(1,50) = 4.11 gives 0.048, printed .04).
""")
r("""# 15/11. Parental SES 42.5""","""# 15/11. SES 29.9 (11.3), 45.1 (10); 30.8 (11.8), 44.4 (10.6). Parental SES 42.5""")
r("""    Sizable MMN to pitch and duration deviants were observed in both groups.
  criterion""","""    Sizable MMN to pitch and duration deviants were observed in both groups. ... These butterfly
    plots indicate the low pre-stimulus activity as well as the expected evoked response
    activity across the head.
  criterion""")
r("""later than pMMN but a latency is out of tolerance under every reading. Members are open
    (O6).""","""later than pMMN but a latency is out of tolerance under every reading. Not reproduced
    otherwise. Members are open (O6).""")
r("""    parcels are ranked. Table 3 itself has A1 first only on the average over both deviants, both
    hemispheres and both groups (0.37, against 0.35 for LBelt); in the right hemisphere LBelt
    equals or exceeds A1. So""","""    parcels are ranked. In Table 3 A1 is first on the average over both deviants, both
    hemispheres and both groups (0.37, against 0.35 for LBelt) and in the left hemisphere, where
    PBelt equals it in FEsz; in the right hemisphere LBelt equals or exceeds A1. So""")
r("""expected values and only reported. Reproduced when all 22""","""expected values and only reported. The order of the two groups is reported for each parcel,
    hemisphere and deviant and does not decide, as some printed differences (0.26 against 0.27)
    are smaller than the tolerance. Reproduced when all 22""")
r("""    Results, MEG sources data, paragraph 4; Figure 4b
  quote: >-
    left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1
    activity was reduced in the FEsz group
  statistics:
  - test: independent-samples t test
    statistic: t(56) = 2.23""","""    Results, MEG sources data, paragraph 4; Figure 4b; Abstract (moderate effect size)
  quote: >-
    left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1
    activity was reduced in the FEsz group
  statistics:
  - test: independent-samples t test
    statistic: t(56) = 2.23""")
r("""    value: 0.29
    tolerance: 0.05
""","""    value: 0.29
    tolerance: 0.029
""")
r("""    the paper computed no test here because the affective group is small. The paper does not
    give the direction of these differences, so absolute values are compared. The tolerance is
    0.05 for each, as 10% of values this near zero is about the rounding of the printed numbers.
""","""    the paper computed no ANOVA here, as the affective group is small and could not be matched.
    The paper does not give the direction of these differences, so absolute values are compared.
    The tolerance is 10% for 0.29, and 0.05 for the other three, as 10% of values this near zero
    is about the two decimals of the printed numbers.
""")
r("""    the paper computed no test here because the affective group is small. Reproduced when the
""","""    the paper computed no ANOVA here, as the affective group is small and could not be matched.
    Reproduced when the
""")
r("""    patients and controls, overall or in either hemisphere.
""","""    patients and controls, overall or in either hemisphere, though the overall reduction
    approaches significance.
""")
r("""    For most FEsz patients the dMMN amplitude overlaps with that of controls, so that it does
    not serve as a diagnostic marker.
""","""    For most FEsz patients the dMMN amplitude overlaps with that of controls, so that its effect
    size may be insufficient for clinical use as a diagnostic biomarker.
""")
r("""The family of the correction is not stated; all eight tests
    of this comparison are corrected together, and the uncorrected p values are shown.
""","""The family of the correction is not stated. The readings are
    (i) the eight tests of this comparison, (ii) the four parcels of one hemisphere and (iii)
    the sixteen tests of both comparisons (FEsz and FEP). Judged on (i), as an assumption, with
    (ii), (iii) and the uncorrected p values shown.
""",2)
r("as the table's note speaks of the whole table","as the table's legend speaks of the whole table")
new='''- id: fig4a-a1-source-peaks
  statement: >-
    A1 source waveforms show clear MMN peaks to pitch and to duration deviants at the expected
    latencies, in both hemispheres.
  source: >-
    Results, MEG sources data, paragraph 2; Figure 4a
  quote: >-
    Clear MMN peaks were identified for both pitch and duration at the expected latencies and in
    both hemispheres.
  criterion: >-
    A1 source waveforms in dSPM values, without the log10, averaged over the participants of
    each group (Figure 4a, legend), for each hemisphere and deviant, eight waveforms in all.
    [MMN source values] in the opening comment, up to the average over the parcel, with the
    readings O1 to O3 and O6. The paper gives no measure of a clear peak and no number for the
    expected latencies here. As an assumption, the peak is the largest absolute value from 0 to
    300 ms, and is clear when it exceeds the largest absolute value of the baseline (-50 to 0
    ms). The readings of the expected latency are (a) the 110 and 160 ms of the sensor data
    (Results, MEG sensor data), within 10%; (b) the windows shaded in Figure 4a (70 to 170 ms
    for pMMN, 110 to 210 ms for dMMN). Reproduced when all eight waveforms have a clear peak at
    the expected latency under one reading, partially reproduced when at least four have, not
    reproduced below that.
'''
r("- id: table3-a1-means\n",new+"- id: table3-a1-means\n")
s=s.rstrip("\n")+'''
checks:
- date: 2027-01-01
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text (PubMed Central). Every number in the claims was compared with the
    Results and Tables 2 to 4, and the d values and the chi-squares were recomputed.
  - Opening comment, Group tests, the 0.05 level is now cited to the legends that give it, since the
    Method does not. Added that the printed d and p values are cut and not rounded, which matters
    for p = .04 (0.048 from the printed F).
  - Opening comment, Table 2, the SES values were missing from the list that identifies the samples;
    added.
  - fig4a-a1-source-peaks, new claim; the Results state clear A1 source peaks at the expected
    latencies in both hemispheres and no claim covered it.
  - fig2-mmn-in-both-groups, the quote did not cover the low activity before the stimulus; the sentence
    that states it was added.
  - fig2-mmn-peak-latencies, the criterion did not say when the claim is not reproduced; added.
  - a1-largest-source-activity, the criterion said Table 3 has A1 first only on the overall average. It
    is also first in the left hemisphere (tied with PBelt in FEsz); corrected.
  - table3-belt-means, the statement gives the order of the groups but the criterion did not say how it
    counts; it is now reported and does not decide.
  - fig4b-a1-dmmn-left-reduced, the word moderate comes from the Abstract; added to the source.
  - fig5-affective-like-controls, the tolerance for d = 0.29 was 0.05 for a reason that holds only near
    zero; now 10% (0.029).
  - fig5-affective-like-controls and fig5-fesz-below-affective, the paper says no ANOVA was computed,
    and gives the lack of matching as a second reason; wording corrected.
  - fep-a1-pmmn-trend, the statement left out that the overall reduction approached significance; added.
  - dmmn-overlap-with-controls, the statement said dMMN does not serve as a diagnostic marker; the paper
    says the effect size may be insufficient. Softened.
  - volumes-no-difference-fesz and volumes-no-difference-fep, the family of the FDR correction is open
    and could change the outcome, but one reading was given; two more are named.
  - table4-duration-correlation-not-fdr, the sentence on the FDR correction is in the legend of Table 4,
    not in a note; corrected.
  - Not settled, volumes-no-difference-fesz and volumes-no-difference-fep, Tables S1 to S4 were not
    supplied, so the test, the means and the family of the correction could not be checked.
  - Not settled, O1 to O4, the sensors, the place of the subtraction, the value of a vertex under the
    loose constraint and the order of the log10 are not in the paper, and no code is linked.
  - Not settled, O6, the paper does not list the 26 FEsz and 26 C of the main analyses.
  - Not settled, fig2-mmn-in-both-groups, fig3-sources-in-auditory-cortex, sources-same-location,
    no-frontal-sources, fig4a-a1-source-peaks and dmmn-overlap-with-controls, the paper judges these
    by eye or names no measure, so their decision rules are assumptions. The rule of
    sources-same-location is close to that of fig3-sources-in-auditory-cortex.
  - Not settled, the 56 degrees of freedom of the dMMN t tests and the repeated right PBelt values of
    Table 3 look like misprints, but the paper has no correction to confirm it.
'''
open(p,'w').write(s)
E
python - <<'E'
try:
    from scipy.stats import t,f
    for a,d in [(1.2,50),(1.57,50),(2.23,50),(1.02,50),(1.27,65),(1.66,65),(2.19,65),(1.34,65),(1.39,50),(1.59,50)]: print('t',a,d,2*t.sf(a,d))
    for a,d in [(3.31,50),(4.11,50),(.82,50),(2.31,50),(2.44,50),(2.45,50),(3.39,50),(3.43,50),(3.48,50),(3.5,65),(4.87,65)]: print('F',a,d,f.sf(a,1,d),a/(a+d))
except ImportError as e: print(e)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/lopezcaballero-2023.yaml paper/10.1111-ejn.16107.txt; git status --short; git diff | grep -n "—\|rather"; awk 'length>104' claims/lopezcaballero-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

scipy isn't installed here, so I'll check the claim that the paper cuts its decimals by numerical integration. I'll also fix two overlong lines.

**Agent calls Bash**

```bash
python - <<'E'
import math
def p(t,n):
    c=math.exp(math.lgamma((n+1)/2)-math.lgamma(n/2))/math.sqrt(n*math.pi)
    N=4000;h=t/N;f=lambda x:(1+x*x/n)**(-(n+1)/2)
    return 1-2*c*h/3*(f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N)))
for t,n,q in [(1.2,50,.23),(1.57,50,.12),(2.23,50,.03),(1.02,50,.31),(1.27,65,.20),(1.66,65,.09),(2.19,65,.03),(1.34,65,.18),(1.57,65,.12),(1.54,65,.12),(1.35,65,.18),(1.59,50,.11),(1.39,50,.16),(1.07,50,.29)]: print('t',t,n,round(p(t,n),4),q)
for F,n,q in [(3.31,50,.07),(4.11,50,.04),(.82,50,.36),(2.31,50,.13),(2.44,50,.12),(2.45,50,.12),(3.39,50,.07),(3.43,50,.07),(3.48,50,.06),(3.5,65,.06),(4.87,65,.03)]: print('F',F,n,round(p(F**.5,n),4),q)
P='claims/lopezcaballero-2023.yaml'
s=open(P).read()
i=s.index("# 15/11. SES 29.9"); j=s.index("#\n# Inconsistencies",i)
import textwrap
b=" ".join(l[2:] for l in s[i:j].strip().split("\n"))
s=s[:i]+textwrap.fill(b,100,initial_indent="# ",subsequent_indent="# ")+"\n"+s[j:]
i=s.index("    PBelt equals it in FEsz; in the right"); j=s.index("- id:",i)
s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),96,initial_indent="    ",subsequent_indent="    ")+"\n"+s[j:]
open(P,'w').write(s)
E
python tools/claims_check.py claims/lopezcaballero-2023.yaml paper/10.1111-ejn.16107.txt; git diff; ls -la scripts
```

Result: not kept, because it reads the paper's text.

**Agent**

The integration shows the cutting is not uniform: F = 3.43 gives 0.0699 and is printed as .07. I'm correcting my note to say so.

**Agent calls Bash**

```bash
python - <<'E'
P='claims/lopezcaballero-2023.yaml'
s=open(P).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""The printed
# p values of the t and F tests are cut the same way (F(1,50) = 4.11 gives 0.048, printed .04).
""","""Most
# printed p values of the t and F tests are also cut (F(1,50) = 4.11 gives 0.048, printed .04), though
# not clearly all (F(1,50) = 3.43 gives 0.0699, printed .07).
""")
r("Added that the printed d and p values are cut and not rounded, which matters\n    for","Added that the printed d and most p values are cut and not rounded, which matters\n    for")
r("""    Reproduced when the
    FEsz mean is the lowest of the three groups in all four comparisons and all four d are
    within tolerance.""","""    Reproduced when the FEsz mean is the lowest of the three groups in all four comparisons and
    all four d are within tolerance.""")
open(P,'w').write(s)
E
python tools/claims_check.py claims/lopezcaballero-2023.yaml paper/10.1111-ejn.16107.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/lopezcaballero-2023.yaml: 34 claims, 32 quotes, 66 statistical values, 0 problems`

The file is **ready** for an attempt (`ready: true`). I compared every number with the Results and Tables 2 to 4. I also recomputed the d values, the chi-squares and most of the p-values. No expected value, statistic or claim id was wrong or changed.

## Changes
- **Opening comment:**
  - The 0.05 level is now cited to the legends of Table 2 and Figure 4, because the Method does not state it.
  - I added the SES values that help identify the samples.
  - I added a note that the printed d values and most p-values are cut, not rounded. For example, p = .04 is 0.048 from the printed F.
- **`fig4a-a1-source-peaks`:** new claim. The paper reports clear A1 source peaks in both hemispheres, and no claim covered it.
- **`fig2-mmn-in-both-groups`:** the quote now includes the sentence on low activity before the stimulus.
- **`fig2-mmn-peak-latencies`:** the "not reproduced" outcome was missing and is added.
- **`a1-largest-source-activity`:** the criterion misread Table 3. A1 is also first in the left hemisphere, tied with PBelt in FEsz.
- **`table3-belt-means`:** the criterion now says the order of the groups is reported but does not decide.
- **`fig4b-a1-dmmn-left-reduced`:** the Abstract is added as the source of "moderate".
- **`fig5-affective-like-controls`:** the tolerance for d = 0.29 goes from 0.05 to 0.029 (10%), because the stated reason only held near zero.
- **Both `fig5` claims:** the wording now says that no ANOVA was computed, and gives both of the paper's reasons.
- **`fep-a1-pmmn-trend`:** the statement now includes the trend towards significance.
- **`dmmn-overlap-with-controls`:** the statement was stronger than the paper and is softened.
- **Both `volumes` claims:** two more readings of the FDR family are named.
- **`table4-duration-correlation-not-fdr`:** "note" is corrected to "legend".

## Still open
- **Supplement:** Tables S1 to S4 were not supplied, so the test and FDR family behind the two volume claims could not be checked.
- **Source analysis:** the paper does not give the sensors used, where the subtraction is made, the value of a vertex or the order of the log10. No code is linked. The readings are listed as O1 to O4.
- **Matched sample:** the paper does not list the 26 FEsz and 26 C members (O6).
- **Judged by eye:** six claims have no measure in the paper, so their decision rules are assumptions. They cover visible MMN, source location (three claims), A1 peaks and overlap with controls. The rule for `sources-same-location` nearly repeats the one for `fig3-sources-in-auditory-cortex`.
- **Likely misprints:** these are the 56 degrees of freedom in the dMMN t tests and the repeated right PBelt values in Table 3. Nothing in the paper confirms either.

## End of run

12 turns, 2 minutes, $1.08 at API prices, result: success.
