# kong-2021 · claims-check · run 51842050906

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls paper claims; wc paper/*.txt claims/kong-2021.yaml; python tools/claims_check.py claims/kong-2021.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/kong-2021.yaml"
}
```

Result: not kept, because it reads the paper's text.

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

```
1	# Claims for Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
3	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
4	# files. The dataset (Dryad 2z34tmpn0) was known only by the title the paper's reference gives it,
5	# "BA-dHPC simultaneous recording", which points to the recordings of Figures 1 and 2.
6	#
7	# Text read: the version of record, JATS XML from PubMed Central (PMC8500711) flattened to text, with
8	# the main text, the Methods, Appendix 1 and all figure, figure supplement and appendix legends. No
9	# PDF was supplied, so no figure was seen and values shown only in a plot are not recorded here.
10	# Supplementary file 1 (tables 1A to 1F) was NOT supplied; only its captions are in the text. The
11	# findings below are stated, with their p-values, in the main text and legends, so they do not need
12	# it. Table 1F names the test behind each p-value, so the test is open wherever a legend does not
13	# name it (T1 to T4 below). Tables 1B to 1D hold the place cells' firing properties, of which no
14	# claim is made, and 1E the coordinates.
15	#
16	# Code read, both linked by the paper. (1) KimLab-UW/Crosscorrelation, commit f016d43 (program.py,
17	# dialog.py, window.py): reads a NeuroExplorer export of cross-correlograms and selects pairs by
18	# firing rate, peak Z-score and peak position. Its built-in example uses Z > 3 and a peak position
19	# between -0.1 and 0.1 s, keeps pairs whose two cells each fire at 0.1 Hz or more in the session
20	# tested, and plots lags from -0.5 to 0.5 s in 10 ms bins. (2) KimLab-UW/Behavioral_Analysis, commit
[... 1149 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.72040.txt",
 "limit": 75
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -L paper/*.txt; awk '{print NR": "length($0)}' paper/*.txt | sort -t: -k2 -n -r | head -5; grep -n '^#\|^[A-Z][A-Za-z ,-]\{3,80\}$' paper/*.txt | head -80; ls schemas; cat papers/datasets/kong-2021.yaml; grep -n -A12 '^checks' claims/adams-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.7554-elife.72040.txt; for r in 81,83 87,95 97,101 105,109 115,119; do sed -n "${r}p" $F; done | awk 'length>5 && !s[$0]++'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.7554-elife.72040.txt; for r in 123,149 ; do sed -n "${r}p" $F; done | awk 'length>5 && !s[$0]++'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.7554-elife.72040.txt; for r in 151,243 ; do sed -n "${r}p" $F; done | awk 'length>5 && !s[$0]++'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.7554-elife.72040.txt; for r in 291,306 309,330 ; do sed -n "${r}p" $F; done | awk 'length>5 && !s[$0]++'; grep -n "72040\|Kong" $F | cut -c1-300; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent**

The quotes pass the checker, so the work is in the criteria. I'll verify the header's recomputed statistics and the linked code next.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import sqrt
from scipy import stats as s
def pr(r,n): t=r*sqrt((n-2)/(1-r*r)); return round(2*s.t.sf(abs(t),n-2),4)
for r,n in [(-.2446,62),(-.2446,65),(-.001316,112),(-.2203,319),(.2594,319),(-.1755,319),(.11,319),(.05898,319),(.2239,319),(-.132,253),(.1625,253),(.1153,253),(-.05983,253),(-.00171,253),(.1815,253),(.09758,64),(.006948,64),(-.08056,64),(.04943,64),(-.0004102,64),(.2326,64)]: print(r,n,pr(r,n))
for c in (0,1): print('1I',s.chi2_contingency([[40,40],[59,71]],correction=bool(c))[:2])
for a,b in((40,59),(40,71)):
  print('gof',(a-b)**2/(a+b),'2x2',s.chi2_contingency([[a,714-a],[b,714-b]],correction=False)[0],s.chi2_contingency([[a,714-a],[b,714-b]])[0])
for t in (5.042,8.828,.692,4.5): print(t,[(a,b) for a in range(1,90) for b in range(a+1,90) if abs((a-b)**2/(a+b)-t)<.0005])
for u in range(11): 
  pass
import itertools
cnt={}
for c in itertools.combinations(range(1,10),5):
  u=sum(c)-15; cnt[u]=cnt.get(u,0)+1
print([(u,round(min(1,2*sum(v for k,v in cnt.items() if k<=u)/126),4)) for u in range(11)])
E
python $TMPDIR/c.py; grep -oi 'wilcoxon[^.]*\|mann.whitney\|paired t[^.]\{0,20\}' paper/*.txt | sort | uniq -c
cd $TMPDIR && for r in Crosscorrelation Behavioral_Analysis; do git clone -q https://github.com/KimLab-UW/$r && git -C $r log --oneline | head -3; ls -R $r | head -40; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import *
import itertools
def tp(t,v):
  # Simpson over the tail complement
  c=exp(lgamma((v+1)/2)-lgamma(v/2))/sqrt(v*pi); N=2000; h=t/N
  f=lambda x:c*(1+x*x/v)**(-(v+1)/2)
  return 1-2*h/3*sum((1 if i in(0,N) else 4 if i%2 else 2)*f(i*h) for i in range(N+1))
def pr(r,n): t=abs(r)*sqrt((n-2)/(1-r*r)); return round(tp(t,n-2),5)
for r,n in [(-.2446,62),(-.2446,65),(-.001316,112),(-.2203,319),(.2594,319),(-.1755,319),(.11,319),(.05898,319),(.2239,319),(-.132,253),(.1625,253),(.1153,253),(-.05983,253),(-.00171,253),(.1815,253),(.09758,64),(.006948,64),(-.08056,64),(.04943,64),(-.0004102,64),(.2326,64)]: print(r,n,pr(r,n))
def chi(a,b,c,d,y=0):
  n=a+b+c+d; return n*max(0,abs(a*d-b*c)-y*n/2)**2/((a+b)*(c+d)*(a+c)*(b+d))
P=lambda x:erfc(sqrt(x/2))
for y in(0,1): x=chi(40,40,59,71,y);print('1I',x,P(x))
for a,b in((40,59),(40,71)): print('gof',(a-b)**2/(a+b),'2x2',chi(a,714-a,b,714-b),chi(a,714-a,b,714-b,1))
for t in (5.042,8.828,.692,4.5): print(t,P(t),[(a,b) for a in range(1,90) for b in range(a+1,90) if abs((a-b)**2/(a+b)-t)<.0005])
cnt={}
for c in itertools.combinations(range(1,10),5):
  u=sum(c)-15; cnt[u]=cnt.get(u,0)+1
print([(u,round(min(1,2*sum(v for k,v in cnt.items() if k<=u)/126),4)) for u in range(11)])
E
python3 -I $TMPDIR/c.py; cd $TMPDIR; cat Crosscorrelation/program.py; cat Crosscorrelation/dialog.py | head -150; wc -l Crosscorrelation/window.py
```

```
-0.2446 62 0.05536
-0.2446 65 0.04956
-0.001316 112 0.98901
-0.2203 319 7e-05
0.2594 319 0.0
-0.1755 319 0.00165
0.11 319 0.04966
0.05898 319 0.29363
0.2239 319 5e-05
-0.132 253 0.03587
0.1625 253 0.00962
0.1153 253 0.0671
-0.05983 253 0.34324
-0.00171 253 0.97841
0.1815 253 0.00377
0.09758 64 0.44303
0.006948 64 0.95655
-0.08056 64 0.52686
0.04943 64 0.6981
-0.0004102 64 0.99743
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat Crosscorrelation/window.py | head -250; echo =======; cat Behavioral_Analysis/program.py; cat Behavioral_Analysis/neuralynx.py | head -150
```

```
# -*- coding: utf-8 -*-
# Icon made by Freepik from www.flaticon.com

import sys
from PyQt5 import QtCore
from dialog import *

if hasattr(Qt, 'AA_EnableHighDpiScaling'):
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)

if hasattr(Qt, 'AA_UseHighDpiPixmaps'):
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUI()

        self.file_path = None
[... 424 more lines not kept]
```

**Agent**

The header's recomputed p-values all hold, and the code is described correctly. I found several defects in the criteria, which I'm correcting now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/kong-2021.yaml'; t=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
# header
r("""#    BA->dHPC. The code's -0.5 to 0.5 s is taken as the correlogram's lag range, which the Methods omit.
""","""#    BA->dHPC. The code's -0.5 to 0.5 s is taken as the correlogram's lag range, which the Methods omit.
#    Robot attempts within 10 s of the previous activation are left out, as in M4 ("excluded from the
#    analysis").
""")
r("""#    post-surge epoch (Methods, "during the pre- and post-surge periods").
""","""#    post-surge epoch (Methods, "during the pre- and post-surge periods"); (c) above 0.1 Hz in each of
#    the four epochs (another sense of "during each epoch", and one that gives a single count of 714).
""")
r("""#    Methods speak of "parametric comparisons between cell types", which favours (a).
""","""#    Methods speak of "parametric comparisons between cell types", which favours (a). The Methods list
#    one-way ANOVA only as repeated measures; the caption of Supplementary file 1B names it for cell types.
""")
r("""#   9.39 (2 x 2 over 714 pairs), not 5.042 and 8.828.
""","""#   9.39 (2 x 2 over 714 pairs), not 5.042 and 8.828. Goodness of fit gives the printed values for 37
#   against 59 and 42 against 74 pairs, so the counts tested may differ from those printed.
""")
# fig1e / fig1g
r("""before the robot surge, and as a group these
    pairs were not correlated after the surge or before the pellet was taken.""","""before the robot surge, and the same
    pairs did not show correlated firing after the surge or before the pellet was taken.""")
r("""  criterion: Pairs as M5, readings O4. "Did not show correlated firing" is judged as M5 judges a pair, with
    the mean Z-scored correlogram of the selected pairs (Figure 1-figure supplement 1G) in the
    post-surge and pre-pellet epochs. It holds when that mean has no peak with Z > 3 within 100 ms.
    The number of single pairs that are synchronous in those epochs is reported, as the paper itself
    has seven in both surge epochs. Reproduced when the counts are within tolerance and this holds
    for both epochs, partially when one of the two parts fails. As""","""  criterion: Pairs as M5, readings O4. "Did not show correlated firing" is judged by the share of the selected
    pairs that are also synchronous (M5) in the post-surge and in the pre-pellet epoch. It cannot mean
    none, as the paper has seven pairs in both surge epochs and 29 in a surge and a pellet epoch. The
    bounds, set by this file from those counts, are 9.6% for the post-surge epoch (7 of 80, widened by
    10%) and 40% for the pre-pellet epoch (29 of 80, the most the paper's counts allow, widened by
    10%). Reproduced when the count and the share of eligible pairs are within tolerance and both
    bounds hold, partially when one of the two parts fails. The mean Z-scored correlograms
    (Figure 1-figure supplement 1G) are shown and do not enter the outcome. As""")
r("""after the robot surge, and as a group were
    not correlated before the surge or after the pellet was taken.""","""after the robot surge, but not before the
    surge or after the pellet was taken.""")
r("""    pre-surge and post-pellet epochs.
- id: figs1c""","""    pre-surge and post-pellet epochs. The bounds are 5.9% for the pre-surge epoch (7 of 130, widened by
    10%) and 24.5% for the post-pellet epoch (29 of 130, widened by 10%).
- id: figs1c""")
r("under (a) a third reading, a pair","under (a) a further reading, a pair")
r("""(a)
    the epoch tested or (b) both surge epochs. Reproduced when all""","""(a)
    the epoch tested, (b) both surge epochs or (c) all four epochs. Reproduced when all""")
r("""second before 10 s (9 to 10 s). Reproduced""","""second before 10 s (9 to 10 s), a reading this file sets. Reproduced""")
# new claim
r("""- id: fig2e-stability-falls-with-distance
""","""- id: fig2d-nest-proximal-similar
  statement: Between the pre-robot and robot sessions, spatial correlation did not differ between nest and
    proximal cells.
  source: Results, BA and dHPC cell heterogeneity, paragraph 4; Figure 2D, middle
  quote: Nest and proximal cells were combined in succeeding spike synchrony analyses because there was no
    difference in spatial correlations between these two cell types
  criterion: A claim of absence, from the comparison of nest and proximal cells in the test of
    fig2d-distal-correlation-lower (Z' as M3, readings O1 to O3, T2). The text gives no p-value.
    Reproduced when p >= 0.05 after correction, not reproduced when p < 0.05; the difference is given
    either way, as there are only 25 proximal cells.
  depends_on:
  - fig2d-place-cell-types
- id: fig2e-stability-falls-with-distance
""")
r("""(a) goodness of fit to equal numbers in the two epochs, which gives exactly 0.692 and
    4.500 for some whole-number counts, (b)""","""(a) goodness of fit to equal numbers in the two epochs, which gives each of the four
    printed values for some whole-number counts and is best supported, (b)""")
r("""the peak response times of
    synchronous Robot and distal cells mostly did not overlap.""","""their peak response latencies
    after the surge did not overlap, especially between Robot cells and distal cells.""")
r("""Compared between Robot and nonRobot pairs by T3; the""","""Compared between Robot and nonRobot pairs, pre- and post-surge pairs together (the legend shows one
    comparison), by T3; the""")
r("""synchronous around the robot were less synchronous
    around the pellet, although""","""synchronous around the robot did not show
    reliable synchrony around the pellet, although""")
r("""No paired two-group test
    is named in the Methods; readings (a) unpaired t-test, as listed there, (b) paired t-test, (c)
    Wilcoxon signed-rank test. The""","""The test
    is not named; readings, all from the Methods' list, (a) unpaired t-test, (b) one-way repeated
    measures ANOVA, which for two epochs equals a paired t-test, (c) Friedman test. The""")
r("""A failed trial counts as
    180 s, the time at which the gate closed (Methods). Reproduced""","""How a failed trial was
    scored is not stated; 180 s is taken, as the gate closed after 3 min (Methods). Reproduced""")
r("""on the trials without light (averaged
    per rat; the averaging is not stated). Reproduced when p >= 0.05, not reproduced otherwise.""","""on the trials without light. The
    unit is not stated; readings (a) the mean per rat, (b) each trial. The exact Mann-Whitney test on five
    against four untied values cannot give 0.7843 (the nearest values are 0.730 and 0.905), so the printed p
    is not one to match. Reproduced when p >= 0.05, not reproduced otherwise.""")
# app1e
r("""despite the
    absence of robot-predator sensory cues
""","""despite the
    absence of robot-predator sensory cues ... As the post-robot trials proceeded, both remapping and foraging time
    differences gradually disappeared (first three and five trials)
""")
r("""No paired two-group test is named; readings (a) two-way ANOVA, session by number of
    trials, with Bonferroni comparisons, (b) paired t-test. Reproduced when the post-robot time is longer
    at p < 0.05 for the first two trials and not for the first ten; partially when it is longer for both.""","""The test is not named; readings (a) two-way ANOVA, session by number of
    trials, with Bonferroni comparisons, (b) one-way repeated measures ANOVA, which for two sessions equals a
    paired t-test. Reproduced when the post-robot time is longer at p < 0.05 for the first two trials and
    not for the first five, by which the text says the difference disappeared; partially when it is longer
    for both. The first three and ten trials are shown.""")
# depends_on
sel="""  - fig2b-ba-cell-types
  - fig2d-place-cell-types
  - fig1e-presurge-synchrony
  - fig1g-postsurge-synchrony
"""
r("  - fig2gh-distal-robot-paired-remap\n",sel,5)
i=t.index('- id: figs2-4eh'); j=t.index('- id: fig3b'); b=t[i:j]
assert b.endswith("  - fig2b-ba-cell-types\n")
t=t[:j]+"  - fig1e-presurge-synchrony\n  - fig1g-postsurge-synchrony\n"+t[j:]
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header M5. Added that robot attempts within 10 s of the previous activation are left out, since the Methods (Behavioral procedure for the simultaneous recording) exclude them from the analysis and M5 did not say so.
  - Header O4, fig1-pair-counts, figs1def-pellet-pairs. Added reading (c), above 0.1 Hz in all four epochs, which "the average firing rate during each epoch" (Results, Spike synchrony, paragraph 1) allows.
  - Header T2. Said where one-way ANOVA between cell types comes from (caption of Supplementary file 1B), since the Methods list one-way ANOVA only as repeated measures.
  - Header, inconsistencies, and figs2-3e-more-pairs-after-surge. Goodness of fit gives all four printed chi-square values for whole-number counts (5.042 for 37 and 59, 8.828 for 42 and 74), not only two of them, so reading (a) is named as best supported.
  - fig1e-presurge-synchrony, fig1g-postsurge-synchrony. The statements said "as a group", which the paper does not; they now follow its sentences.
  - fig1e-presurge-synchrony, fig1g-postsurge-synchrony. The criterion asked that the mean Z-scored correlogram have no peak above 3. Pairs peak at different lags, so such a mean can stay below 3 even in the selected epoch, and the test could hardly fail. It now uses the share of selected pairs synchronous in the other epochs, with bounds derived from the paper's counts (7 and 29 pairs) and said to be set by this file.
  - figs2-1c-robot-cells-sustained. The 9 to 10 s window is now said to be set by this file, as the paper does not give it.
  - fig2d-nest-proximal-similar. Added. The Results (BA and dHPC cell heterogeneity, paragraph 4) report no difference between nest and proximal cells and pool them on that ground, and no claim covered it.
  - figs2-4ab-peak-times-differ. The statement said "mostly did not overlap" and only for Robot and distal cells; the paper says the latencies did not overlap between BA and dHPC cells, especially those. The criterion already notes the pairs the legend marks as sharing a bin.
  - figs2-4c-robot-cells-fire-more. Said that pre- and post-surge pairs are taken together, as the legend shows one comparison.
  - figs2-4eh-synchrony-without-rate-change. The statement said "less synchronous"; the paper says the pairs did not show reliable synchrony around the pellet.
  - figs2-4eh-synchrony-without-rate-change, app1e-residual-foraging-time. The Wilcoxon signed-rank test and the paired t-test are nowhere in the paper. Replaced by tests the Methods list, repeated measures ANOVA (equal to a paired t-test for two conditions) and, for the first claim, Friedman.
  - fig3j-ba-stimulation-delays-foraging. The 180 s score of a failed trial was given as if from the Methods, which give only the 3 min limit; now named as a detail left open.
  - fig3j-no-difference-without-light. Added the reading with each trial as the unit, and that the printed p = 0.7843 cannot come from an exact Mann-Whitney test on nine untied rats.
  - app1e-residual-foraging-time. The criterion required the difference to be gone by the first ten trials; Appendix 1 says it disappeared over the first three and five trials, so five is used, as in app1d-residual-remapping. The quote now includes that sentence.
  - depends_on of figs2-3d, fig2i, fig2j, figs2-4c and figs2-4d named fig2gh-distal-robot-paired-remap, whose result they do not use; they now name the claims that select their cells and pairs. figs2-4eh now names the two synchrony claims it takes its pairs from.
  - Not settled. Supplementary file 1 was not supplied. Its table 1F names the test behind each p-value, so readings T1 to T4 stay open.
  - Not settled. Map making (O1) and part of the theta analysis (O8) are in neither the paper nor its code, and Kim et al. 2015 was not supplied.
  - Not settled. The figures were not seen (no PDF). Values shown only in plots, and which comparison each p-value in Figure 2D and Figure 2-figure supplement 3C belongs to, could not be checked.
  - Not claimed. The Discussion says Robot-paired and nonRobot-paired distal cells had comparable firing rates, citing Figure 2G and 2H, whose legends describe spatial correlations. No result in the text supports it, so no claim was written.
"""
open(p,'w',encoding='utf8').write(t)
E
python3 -I $TMPDIR/e.py && python tools/claims_check.py claims/kong-2021.yaml paper/*.txt; grep -n '—\|\brather\b' claims/kong-2021.yaml; git status --short | head; git diff --stat
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/kong-2021.yaml'));ids=[c['id'] for c in d['claims']]
print(len(ids),len(set(ids)),[x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
print([ (c['id'],c['depends_on']) for c in d['claims'] if c['id'].startswith(('figs2-3d','figs2-4','fig2i','fig2j'))]); print([type(x).__name__ for x in d['checks'][0]['changes']])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/kong-2021.yaml: 55 claims, 55 quotes, 62 statistical values, 0 problems` (54 claims before my edits).

I also recomputed the header's p-values and chi-square values and read both linked repositories at the recorded commits. The header's figures and its description of the code hold up.

**Ready:** yes. I recorded `ready: true` in the new `checks` entry. No ids were changed, and nothing was committed.

## Changes by claim
- **Header:**
  - M5 now leaves out robot attempts made within 10 s of the last one, as the Methods say.
  - O4 gains a reading in which both cells fire above 0.1 Hz in all four epochs. It also applies to `fig1-pair-counts` and `figs1def-pellet-pairs`.
  - T2 now says where one-way ANOVA between cell types comes from.
- **`fig1e-presurge-synchrony`, `fig1g-postsurge-synchrony`:**
  - I removed "as a group", which the paper does not say.
  - The old test for "no correlated firing" could hardly fail. It now uses the share of selected pairs also synchronous in the other epochs, with bounds this file sets from the paper's counts (7 and 29 pairs).
- **`fig2d-nest-proximal-similar`:** new claim. The paper reports no difference between nest and proximal cells and pools them on that basis.
- **`figs2-1c`:** the 9 to 10 s window is now labelled as this file's choice.
- **`figs2-3e`:** goodness of fit can produce all four printed chi-square values, so it is named as the best supported reading.
- **`figs2-4ab`, `figs2-4eh`:** the statements now say what the paper says.
- **`figs2-4c`:** pre- and post-surge pairs are now taken together.
- **`figs2-4eh`, `app1e`:** Wilcoxon signed-rank and paired t-tests are not in the paper, so I replaced them with tests the Methods list.
- **`fig3j` (both claims):**
  - The 180 s score for a failed trial is now marked as not stated in the paper.
  - The no-light claim gains a per-trial reading. An exact Mann-Whitney test on nine untied rats cannot give the printed p of 0.7843.
- **`app1e`:** the difference must now be gone by the first five trials, as the text says, not the first ten. The quote was extended to include that sentence.
- **`depends_on`:** five claims pointed to a result they do not use and now name the claims that select their cells and pairs. `figs2-4eh` gained the two synchrony claims it takes its pairs from.

## Still open
- Supplementary file 1 was not supplied. Its table 1F names the test behind each p-value, so readings T1 to T4 stay open.
- Kim et al. 2015 was not supplied, so the map-making settings are open. Parts of the theta analysis are not specified either, and the two theta claims that test for an increase may have to be blocked.
- No PDF was supplied, so I could not check values shown only in plots. It also remains unclear which comparisons the p-values in Figure 2D and Figure 2-figure supplement 3C belong to.
- The Discussion says Robot-paired and nonRobot-paired distal cells fire at comparable rates, citing Figure 2G and 2H. Those legends describe spatial correlations, so I wrote no claim for it.

## End of run

14 turns, 3 minutes, $1.67 at API prices, result: success.
