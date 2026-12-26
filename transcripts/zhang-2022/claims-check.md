# zhang-2022 · claims-check · run 51900601363

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools; wc paper/*.txt claims/zhang-2022.yaml; python tools/claims_check.py claims/zhang-2022.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhang-2022.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
2	# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
7	# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
8	# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
9	# figures were not seen and every claim rests on the text, the tables and the legends.
10	#
11	# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
12	# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
13	# reader does not open. The author should read it first. It may settle the details named as open.
14	#
15	# Data the paper used.
16	# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
17	#   system. 14 rats in the 2-box (575 cells), 8 in the 4-box (743 cells), 4 of them in both (973, 974,
18	#   975 and 976 in Table 2). Table 2 gives, per rat, all cells, HD cells, MD cells and recording site.
19	#   4-box rats 973, 974, 975, 976, 978, 006, 015, 027. 2-box rats 863, 872, 887, 889, 890, 891, 892,
20	#   910, 911, 912, 973, 974, 975, 976.
[... 1322 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "paper/10.1523-jneurosci.0619-22.2022.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -4; f=$(grep -l "^checks:" claims/*.yaml | head -1); grep -n -A25 "^checks:" $f; grep -n -i "check" tools/claims_check.py | head -40; git status --short | head
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
423:checks:
424-- date: 2026-12-03
425-  kind: agent
426-  model: claude-opus-5-5
427-  ready: true
428-  changes:
429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
433-  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
434-  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
435-  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
436-  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
437-  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import *
from statistics import NormalDist as N
for v,n in((7.98,9),(7.98,36),(13.69,29),(13.69,116),(4.76,9),(6.54,22)):print('V',v,n,1-N().cdf(v*sqrt(2/n)))
def welch(m,s,n):
    w=[1/x**2 for x in s];W=sum(w);g=sum(a*b for a,b in zip(w,m))/W;k=len(m)
    L=sum((1-a/W)**2/(c-1) for a,c in zip(w,n))
    print('F',sum(a*(b-g)**2 for a,b in zip(w,m))/(k-1)/(1+2*(k-2)/(k*k-1)*L),'df',(k*k-1)/(3*L))
def d(m,s,n,i,j):
    v=[(a*a*b) for a,b in zip(s,n)]
    return (m[i]-m[j])/sqrt(((n[i]-1)*v[i]+(n[j]-1)*v[j])/(n[i]+n[j]-2))
for m,s,n in(((133.97,138.66,109.38),(5.42,4.73,2.29),(9,9,102)),((68.51,74.69,60.4),(2.35,3.94,1.64),(67,48,102)),((402.39,405.83,162.75),(13.72,17.51,7.99),(67,48,102)),((88.17,89.67,42.12),(7.28,6.62,2.91),(67,48,102)),((.1,.1,.23),(.01,.01,.02),(67,48,102)),((.07,.08,.05),(.01,.01,.005),(67,48,102))):
    welch(m,s,n);print(d(m,s,n,0,2),d(m,s,n,1,2))
a,b,c,e=77,25,6,109
print('chi',217*(a*e-b*c)**2/((a+b)*(c+e)*(a+c)*(b+e)))
L=sqrt(-log(.142/2)/2);print('ne',(L/.165)**2)
E
python -I $TMPDIR/c.py
sed -n 1,110p tools/claims_check.py; python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['properties'].get('checks'),indent=1))
E
```

```
V 7.98 9 8.434473651930396e-05
V 7.98 36 0.029992486920834893
V 13.69 29 0.0001620898274141691
V 13.69 116 0.0361213933485256
V 4.76 9 0.012419884052861985
V 6.54 22 0.02431141405488968
F 19.99098529839993 df 14.554370726665018
1.0835183572831626 1.2960091333259
F 7.857566167748649 df 101.78186763119199
0.4590293096889096 0.6941081931272292
F 159.80235643598792 df 100.96292163366923
2.536962674490953 2.5457425056538114
F 33.61923174311494 df 94.927527430924
1.049377333485212 1.3409140566878197
F 18.68869694217685 df 139.86320638706385
-0.7864594830749507 -0.7585939311903306
F 4.387710618456242 df 101.02001457681882
0.3089703306752687 0.5250626431780298
chi 113.01847181833415
ne 48.57806064170471
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
from pathlib import Path
p=Path('claims/zhang-2022.yaml');s=p.read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#    standard errors give (about 20.0). Worked out by the reader from Table 3.
""","""#    standard errors give (about 20.0). Worked out by the reader from Table 3.
# - Results report one cell with a BD pattern in both 4-box baselines, from a rat with 2-box experience. The
#   Discussion says "We did not see any hint of bidirectional tuning in these rats".
# - The Figure 4 legend puts the two cross-correlogram peaks of the WC-BD cell "at 90° and 180°". Peaks of a
#   twofold pattern lie 180 degrees apart, as Results describe the cells.
# - The 1-box analyses use 40 of the 48 BD cells (32 open arena, 8 cylinder) and 65 of the 67 TD cells. The
#   paper does not say why the others are left out.
""")
r("""#    recomputed. "95% shuffle" is the 95th percentile of the cell's own shuffles.
""","""#    recomputed. "95% shuffle" is the 95th percentile of the cell's own shuffles. The fixed thresholds in M5
#    and M6 that the paper calls population thresholds (0.18, 0.15 and the BD score of 0.26) come from the
#    mean or median 95th percentile over all recorded cells in three door-open box trials. Use the printed
#    values.
""")
r("""    tested against zero with a one-sample t-test, two-tailed at 0.05. The paper names no test for it; this
    is the test it reports for the BD scores of the same cells (paragraph 4). Reproduced when no
    compartment's TD score differs from zero, the""","""    tested two-tailed at 0.05. The paper names no test for it. The readings are (a) a one-sample t-test
    against zero, the test it reports for the BD scores of the same cells (paragraph 4) and the one "near
    zero" best supports, and (b) a paired t-test against each cell's mean shuffled score, after the shuffle
    comparison it reports for WC-TD cells (paragraph 5). Reproduced when no compartment's TD score differs
    under (a), with (b) shown, the""")
r("""The BD score is tested against zero with a
    one-sample t-test, two-tailed at 0.05, as the paper reports for the BD scores of BC-TD cells; it names
    no test here. Reproduced when neither BD score differs from zero, both""","""The BD score is tested two-tailed at
    0.05. The paper names no test here. The readings are (a) a one-sample t-test against zero, as it reports
    for the BD scores of BC-TD cells and as "close to zero" best supports, and (b) a paired t-test against
    each cell's mean shuffled score. Reproduced when neither BD score differs under (a), with (b) shown, both""")
r("""  criterion: A claim of absence for which the paper names no test, measure or threshold, so all of it is
    open. The text allows (a) the""","""  criterion: A claim of absence for which the paper names no test, measure or threshold. Methods do name
    trials that look for it. In the door-closed trials (4 and 5) "The two lemon or two vanilla compartments
    were either adjacent or diagonal to test for the possibility" of cells consistent across a common odor
    (Electrophysiological recording procedures, trial 4). Results place the statement among the
    single-compartment results, which use the first box baseline. Both are readings of the trials, (i) the
    four compartments of the first box baseline and (ii) the door-closed trials, two compartments in each.
    For the measure the text allows (a) the""")
r("""  statement: Across all recorded cells, and not only those selected as TD, the autocorrelograms repeat at
    90 degrees in the 4-box but not in the 1-box.""","""  statement: Across all recorded cells, and not only those selected as TD, the fourfold pattern is evident to
    some extent, with autocorrelograms that repeat at 90 degrees in the 4-box but not in the 1-box.""")
r("""    790), so neither reading is confirmed. Reproduced""","""    790), so neither reading is confirmed. The 4-box "was randomly rotated before the second darkness trial"
    (Methods, Electrophysiological recording procedures), and the paper does not say whether head direction
    is taken (i) in camera coordinates or (ii) relative to the box; both are run where the orientation is
    known. Reproduced""")
r("""  statement: The larger peak of WC-BD cells rotates by about 180 degrees between the compartments (mean
    change in preferred direction 188 degrees).""","""  statement: Where the two peaks of WC-BD cells are asymmetric within a compartment, the direction of the
    larger one rotates by about 180 degrees between the compartments (mean change in preferred direction
    188 degrees).""")
r("""  quote: the direction of the large/small peaks rotated by ∼180° between the two subcompartments (Fig.
""","""  quote: Where the two peaks of the within-compartment tuning curves were asymmetric, the direction of the
    large/small peaks rotated by ∼180° between the two subcompartments (Fig.
""")
r("""  criterion: WC-BD cells, first box baseline, all 22 as the printed V and p imply. The""","""  criterion: WC-BD cells, first box baseline. The text limits the finding to cells with asymmetric peaks and
    gives no rule for asymmetry, but the printed V and p agree with all 22 cells, so all are used. The""")
r("""    paper does not say why 65 of the 67 TD cells are used.""","""    paper does not say why 65 of the 67 TD cells are used. The cylinder was "oriented in multiples of 90° in
    camera-defined coordinates at the beginning of the trial" (Methods, Electrophysiological recording
    procedures), so it may stand differently in the two baselines. The paper does not say whether the
    cross-correlogram takes head direction (i) in camera coordinates or (ii) relative to the cue card; both
    are readings where the orientation is known.""")
r("""    taken. Reproduced when none of the three groups""","""    taken. The boxes were placed in multiples of 90 degrees in camera coordinates, and the paper does not say
    whether directions are pooled over sessions (a) in camera coordinates or (b) relative to the box; both
    are readings where the orientation is known. Reproduced when none of the three groups""")
r("""    weighted by dwell time in seconds and (b) the same weighted by dwell time as a share of the total.
""","""    weighted by dwell time in seconds and (b) the same weighted by dwell time as a share of the total.
    Under (b) the weights sum to one and the CircStat p cannot fall below about 0.47, so (b) can never
    reject uniformity and its result alone is not evidence for the claim. If (a) and (b) differ the paper
    does not settle which holds, and the notes say so.
""")
r("""  statement: HD cells fire at shorter intervals than MD cells, their latency""","""  statement: HD cells fire at shorter intervals than MD cells, which the paper takes as a higher firing rate,
    their latency""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, inconsistencies. Added three. Results report one BD cell in the 4-box where the Discussion reports no hint of any; the Figure 4 legend puts WC-BD peaks at 90 and 180 degrees; 8 BD and 2 TD cells are missing from the 1-box analyses without a reason given.
  - Header M4. Added where the population thresholds come from (Methods, Shuffle control procedure), which the file used without saying.
  - fig2a-bc-td-single-compartments, fig4b-bc-bd-single-compartments. The one-sample t-test against zero was fixed although the paper names no test. A test against shuffle is now named as the other reading, and the test against zero stays the deciding one because the text says "near zero" and "close to zero".
  - no-hierarchy-of-compartments. The criterion said all of the method was open and missed that Methods (Electrophysiological recording procedures, trial 4) designed the door-closed trials to test this. Those trials are now a reading beside the first box baseline.
  - fig2c-fourfold-in-all-cells. The statement now carries the paper's qualifier "to some extent".
  - fig3c-crosscorrelation-stable. Added the reference frame of head direction as open, since the 4-box was randomly rotated before the second dark trial (Methods).
  - fig4c-wc-bd-rotates-180. The statement and quote dropped the paper's condition "Where the two peaks of the within-compartment tuning curves were asymmetric"; restored. The criterion says why all 22 cells are still used.
  - fig5c-md-in-cylinder, fig6a-preferred-directions-uniform. Added the reference frame as open, since cylinder and boxes were placed in multiples of 90 degrees in camera coordinates (Methods).
  - fig6b-dwell-times-uniform. Noted that reading (b), weights that sum to one, can never give p below about 0.47, so it cannot test the claim alone.
  - fig10a-isi-latency. The statement now says that the paper takes the shorter intervals as a higher firing rate, as the quote does.
  - Recomputed and left as they were. The V-test p-values with n equal to the number of cells, the Table 3 effect sizes from standard errors, the tuning width F of about 20.0, the chi-square of 113.02 without continuity correction, the Table 2 totals, and the effective sample of about 49 in fig3c.
  - Open. The quote checker cannot match the p of fig9b-gmm-clusters. The paper prints "p < 0.00,001", read as 0.00001; confirmed by reading.
  - Open. The samples of the KS tests against shuffle (M8) and of fig3c are not stated, and the printed D and p of fig3c match neither reading.
  - Open. The trough bins of the TD score (M2) and the precedence between HD and MD definitions (M5) are not stated and bear on every cell count.
  - Open. How the dwell-time curve enters the Rayleigh test (fig6b), which trials count for the egocentric criterion (fig7), and the definition of tuning width (fig10c) are not stated.
  - Open. The limits of 45 degrees (no-hierarchy-of-compartments) and 5% (fig7-few-egocentric-cells) are the first reader's, labelled so in the criteria. The paper gives none.
  - Open. No PDF was supplied, so the figures were not seen, and the paper links no code repository.
"""
p.write_text(s)
E
python -I $TMPDIR/e.py; python tools/claims_check.py claims/zhang-2022.yaml paper/*.txt; git diff --stat; grep -n "—\|rather" claims/zhang-2022.yaml
python -c "
from math import *
print(min(exp(sqrt(1+4+4*(1-r*r/1e4))-3) for r in range(101)))
import yaml;d=yaml.safe_load(open('claims/zhang-2022.yaml'));print(len(d['checks'][0]['changes']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^\(r("""\|""","""\)#    standard errors give/\1#   standard errors give/' $TMPDIR/e.py
python -I $TMPDIR/e.py && python tools/claims_check.py claims/zhang-2022.yaml paper/*.txt; git diff --stat; grep -n "—\|rather" claims/zhang-2022.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/zhang-2022.yaml'));print(len(d['checks'][0]['changes']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"; git diff claims | head -330
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `zhang-2022` is ready for an attempt (`ready: true`). I corrected nine claims and the header, and added the `checks` entry. No claim id, expected value, tolerance or recorded statistic changed.

**Checker:** `claims/zhang-2022.yaml: 41 claims, 41 quotes, 76 statistical values, 1 problems`

The one problem is the chi-square p of `fig9b-gmm-clusters`. The paper prints it as "p < 0.00,001", which the tool cannot match; I confirmed it by reading.

**Changes, by claim**
- **`fig4c-wc-bd-rotates-180`**: the statement and quote had dropped the paper's condition that the two peaks are asymmetric. I restored it, and the criterion says why all 22 cells are still used.
- **`no-hierarchy-of-compartments`**: the criterion missed that the Methods designed the door-closed trials to test this. They are now a reading alongside the first box baseline.
- **`fig2c-fourfold-in-all-cells`**: the statement now includes "to some extent", as in the paper.
- **`fig10a-isi-latency`**: the statement now says the paper takes the shorter intervals as a higher firing rate.
- **`fig2a-bc-td-single-compartments`, `fig4b-bc-bd-single-compartments`**: the paper names no test for these scores. A test against shuffle is now a second reading; the test against zero still decides.
- **`fig3c-crosscorrelation-stable`, `fig5c-md-in-cylinder`, `fig6a-preferred-directions-uniform`**: whether direction is relative to the camera or the apparatus is now named as open, because the apparatus was rotated between trials or sessions.
- **`fig6b-dwell-times-uniform`**: one reading can never reject uniformity (p stays above about 0.47), and the criterion now says so.
- **Header**: I added where the population thresholds come from and three more inconsistencies in the paper.

The paper's main findings each have a claim, and no claim comes from outside the paper. My recalculations of the V-tests, the Table 2 totals, the tuning-width F and the cluster chi-square agree with the file's notes.

**Still open (the paper does not settle these)**
- **Cell counts:** how the TD score troughs at 45 and 135 degrees map onto 6-degree bins, and which class wins when a cell meets both the HD and multidirectional definitions. These affect every cell count.
- **KS tests:** what the samples are. The printed D and p in Figure 3C match neither reading.
- **Other methods:** how dwell time enters the Rayleigh test, which trials count for the egocentric criterion, and how tuning width is defined.
- **Reader's own limits:** the 45-degree and 5% limits come from the first reader, not the paper, and are labelled so.
- **Sources:** no PDF was supplied, so the figures were not seen, and the paper links no code.

## End of run

9 turns, 2 minutes, $1.39 at API prices, result: success.
