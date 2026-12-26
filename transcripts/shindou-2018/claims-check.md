# shindou-2018 · claims-check · run 51906787863

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat claims/shindou-2018.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/shindou-2018.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d34b44f8-d79b-464d-b2fe-14e96ea2c72d/tool-results/b0fpra3uy.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/shindou-2018.yaml"
}
```

```
1	# Claims for Shindou, Shindou, Watanabe & Wickens, "A silent eligibility trace enables
2	# dopamine-dependent synaptic plasticity for reinforcement learning in the mouse striatum",
3	# Eur J Neurosci, doi:10.1111/ejn.13921.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article (PMC6585681, Europe PMC JATS,
8	# flattened), with Materials and methods, Results and all figure legends, and the one
9	# supplement supplied, EJN-49-726-s001.pdf. That supplement is the peer review history
10	# (decision letter, reviews, authors' response); it holds no extra methods or results beyond
11	# what the article prints. The article lists two supporting files and only this one was
12	# supplied. No PDF of the article was supplied, so the figures themselves were not seen; no
13	# claim rests on a value read off a plot. The paper links no analysis code. It says only
14	# "Data files were uploaded with manuscript". The dataset's data were not looked at; its title,
15	# its description and the file names quoted in papers/match/figshare-6121766.yaml were seen.
16	#
17	# Data the paper used. Male drd1a-EGFP and drd2-EGFP mice, 2 to 4 months; oblique striatal
18	# slices; 132 whole-cell recorded neurons, each in its own slice, from 71 mice, identified as
19	# D1 or D2 medium spiny neurons (MSNs) by EGFP; voltammetry in 29 slices from 7 mice.
20	#   Plasticity (Figures 1, 3, 4): EPSPs of about 3 mV evoked from the corpus callosum in current
[... 742 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "Reader|claims file|^#|tolerance",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
13:- The **reader** reads the paper and writes the claims file: every finding,
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
175:A second reader, in a separate run, checks the claims file against the paper:
183:the end of the file. A claims file is ready for an attempt when its last check
186:### 6. Answer questions
188:A reader is asked only when the author or a verifier believes the claims file
191:verification"). A method detail the claims file lacks is not asked: the author
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13921.txt",
 "limit": 420,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
find paper -type f; python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt | tail -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.13921.txt",
 "offset": 420,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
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
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; cat papers/match/figshare-6121766.yaml | head -80; python -c "
from scipy import stats as s
for t,d in [(6.49,9),(1.82,5),(.32,7),(.61,5),(.34,7),(4.448,17),(5.81,7),(3.81,15),(3.31,6),(5.23,15),(3.34,12),(2.96,14),(.36,9),(1.34,6),(2.23,12),(2.57,11),(1.008,10),(2.51,7),(4.11,7),(5.3,12),(2.16,12),(3.38,14),(.38,12),(.24,14),(.05,13),(.48,10),(.58,9),(.46,9)]: print(t,d,2*s.t.sf(t,d))
print(s.f.sf(20.17,1,20),s.f.sf(18.39,2,6),s.f.sf(18.39,2,14))
def t(a,sa,n,b,sb,m):
  v=(sa*sa*n*(n-1)+sb*sb*m*(m-1))/(n+m-2); return (a-b)/(v*(1/n+1/m))**.5
print(t(-32.3,4.6,10,-12.1,3.1,7),t(-32.3,4.6,10,53.2,17.1,7),t(-12.1,3.1,7,53.2,17.1,7),t(53.2,17.1,7,16,12,7),t(-32.3,4.6,10,-4.2,7.1,8),t(53.2,17.1,7,70.2,56.2,4),t(-14.8,2,9,-.22,.54,5),t(1.25,.05,6,1.03,.07,7),t(1.25,.05,6,1.36,.09,6))
for m,e in [(32.3,4.6),(12.8,7.4),(3.9,13.7),(3.8,9.8),(4.2,7.1),(24.8,4.3),(53.2,17.1),(16,12)]: print(m/e)
print(22.2/(31.5/8**.5),9.7/(6.8/8**.5),31.5/8**.5,6.8/8**.5)
"
```

```
Exit code 1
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, s
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
from math import *
def p(t,d,N=20000):
  c=gamma((d+1)/2)/sqrt(d*pi)/gamma(d/2); h=t/N
  f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
  return 1-2*h/3*(f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N)))
for t,d,q in [(6.49,9,.00011),(1.82,5,.13),(.32,7,.76),(.61,5,.57),(.34,7,.74),(4.448,17,.00035),(5.81,7,.00066),(3.81,15,.002),(3.31,6,.016),(5.23,15,.0001),(3.34,12,.006),(2.96,14,.01),(.36,9,.73),(1.34,6,.23),(2.23,12,.046),(2.57,11,.026),(1.008,10,.34),(2.51,7,.04),(4.11,7,.005),(5.3,12,.00019),(2.16,12,.009),(3.12,12,.009),(3.38,14,.004),(.38,12,.71),(.24,14,.82),(.05,13,.96),(.48,10,.64),(.58,9,.58),(.46,9,.65),(sqrt(20.17),20,.00022),(1.78,12,.1)]: print(t,d,q,'%.5f'%p(t,d))
print('F2,6',(1+2*18.39/6)**-3,'F2,14',(1+2*18.39/14)**-7)
def t(a,sa,n,b,sb,m):
  v=(sa*sa*n*(n-1)+sb*sb*m*(m-1))/(n+m-2); return (a-b)/(v*(1/n+1/m))**.5
print(t(-32.3,4.6,10,-12.1,3.1,7),t(-32.3,4.6,10,53.2,17.1,7),t(-12.1,3.1,7,53.2,17.1,7),t(53.2,17.1,7,16,12,7),t(-32.3,4.6,10,-4.2,7.1,8),t(-32.3,4.6,10,-4.2,7.1,9),t(53.2,17.1,7,70.2,56.2,4),t(-14.8,2,9,-.22,.54,5),t(1.25,.05,6,1.03,.07,7),t(1.25,.05,6,1.36,.09,6))
print(t(27.2,8.81,7,-4.2,7.1,7),t(27.2,8.81,7,-4.2,7.1,8), t(53.2,17.1,7,-4.2,7.1,9),t(53.2,17.1,7,-4.2,7.1,8))
for m,e in [(32.3,4.6),(12.8,7.4),(3.9,13.7),(3.8,9.8),(4.2,7.1),(24.8,4.3),(53.2,17.1),(16,12)]: print(m/e)
print(22.2/(31.5/8**.5),9.7/(6.8/8**.5),31.5/8**.5,6.8/8**.5,.39/.31,.25/.31,.41/.43,.42/.43)
"; git log --oneline -3; git status --short; grep -n "data: " claims/*.yaml | head -4; grep -n "required\|criterion" tools/claims_check.py | head -30
```

```
6.49 9 0.00011 0.00011
1.82 5 0.13 0.12841
0.32 7 0.76 0.75831
0.61 5 0.57 0.56852
0.34 7 0.74 0.74383
4.448 17 0.00035 0.00035
5.81 7 0.00066 0.00066
3.81 15 0.002 0.00171
3.31 6 0.016 0.01620
5.23 15 0.0001 0.00010
3.34 12 0.006 0.00589
2.96 14 0.01 0.01034
0.36 9 0.73 0.72715
1.34 6 0.23 0.22876
2.23 12 0.046 0.04561
2.57 11 0.026 0.02605
1.008 10 0.34 0.33722
2.51 7 0.04 0.04040
4.11 7 0.005 0.00452
5.3 12 0.00019 0.00019
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/shindou-2018.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''printed means, SEMs and n do not give back several printed t values under (a): 3.31
#      against 3.81 (control vs. SKF), 5.64 against 5.23 (control vs. SKF + nimo), 3.76 against
#      3.34, 1.78 against 2.23 (SKF + nimo vs. NAS).
''','''printed means, SEMs and n do not give back several printed t values under (a): 3.30
#      against 3.81 (control vs. SKF), 3.39 against 4.448 (control vs. nimo, with 9 nimodipine
#      cells), 5.64 against 5.23 (control vs. SKF + nimo), 3.76 against 3.34 (SKF vs. SKF +
#      nimo), 3.38 against 2.96 (nimo vs. SKF + nimo, 9 nimodipine cells), 1.78 against 2.23
#      (SKF + nimo vs. NAS). No reading of the text explains this.
''')
r('''  criterion: The signal is the peak amplitude of the fluorescence transient as delta R / R max
    (Methods, Calcium imaging; the Results print no unit). Supralinear''','''  criterion: The signal is the peak amplitude of the fluorescence transient as delta R / R max,
    taken from a dual exponential fit to the average of three to five trials (Methods, Calcium
    imaging; the Results print no unit). Supralinear''')
r('''having been applied to each spine; both are shown. Reproduced when the four means are within
    tolerance and, under (a) and for the mean difference under (b), pre-post exceeds the sum and
    post-pre does not.''','''having been applied to each spine. With every protocol in every spine the mean difference is
    the same under both, so the outcome is judged on the means, and the number of spines that
    follow the pattern is reported for (b). Reproduced when the four means are within tolerance,
    the mean pre-post signal exceeds the sum and the mean post-pre signal does not.''')
r('''groups and the interaction has P < 0.05; partially reproduced when D1 pre-post is highest
    and only a main effect has P < 0.05.''','''groups and either the interaction has P < 0.05 or a main effect gives the printed F(1,20) of
    20.17, which would show it to be the test the paper reports; partially reproduced when D1
    pre-post is highest and only a main effect with another F has P < 0.05.''')
r('''    = 3.31, P = 0.016, paired t ‐test, Fig. 3 b, d)
''','''    = 3.31, P = 0.016, paired t ‐test, Fig. 3 b, d) ... control vs. SKF + nimo: t (15) = 5.23, P =
    0.0001; SKF vs. SKF + nimo: t (12) = 3.34, P = 0.006; nimo vs. SKF + nimo: t (14) = 2.96, P =
    0.01
''')
r('''    Fig. 3 c, d)
  statistics:
  - about: EPSPs before against after pairing, with NAS''','''    Fig. 3 c, d) ... SKF + nimo vs. NAS + SKF + nimo: t (12) = 2.23, P = 0.046
  statistics:
  - about: EPSPs before against after pairing, with NAS''')
r('''printed SEM and t-test require. Independent samples t-test as M3. Reproduced''','''printed SEM and t-test require. The paper does not say whether the 6 control cells are the 6
    D1 cells of Figure 2, whose group means give a similar value (1.26); the control group the
    dataset gives with Figure 3e is used, or the Figure 2 cells if it gives none, as an
    assumption. Independent samples t-test as M3. Reproduced''')
r('''    the printed spreads fit t(7) only as standard deviations (9.7 / (6.8 / sqrt 8) = 4.03 against
    the printed 4.11; read as an SEM it would give 1.43), so the tolerance is the spread over
    sqrt 8. Open''','''    the printed spreads are closer to the printed t(7) as standard deviations. At +4 s, 9.7 / (6.8
    / sqrt 8) = 4.03 against the printed 4.11, and 1.43 if 6.8 is an SEM. At +2 s, 22.2 / (31.5 /
    sqrt 8) = 1.99 (two-sided P = 0.09) against the printed 2.51, and 0.70 if 31.5 is an SEM. So
    the tolerance is the spread over sqrt 8, the narrower reading, and the +2 s test may not have
    been run on the normalized values. Open''')
r('''    tolerance: 30.0
    unit: nM
''','''    tolerance: 30.0
    unit: nM
  criterion: Peak concentration per recording from voltammetry with principal components regression
    (Methods, Voltammetry), averaged over the 10 recordings at 20 uA; the paper does not say what
    one n is. It reports no test. Reproduced when the mean is within tolerance; partially
    reproduced when it is above zero by more than its SEM but outside tolerance. The means at the
    other currents of Figure 5d (5 to 30 uA), for which no numbers are printed, are reported.
''')
r('''taken here as zero lying within the mean +/- SEM, the spread the Methods report. Both are
    shown.''','''taken here as zero lying within the mean +/- SEM. The Methods report that spread, but its use
    as a limit is this file's choice, not the paper's, and it is a weak one, since the printed
    5.4 +/- 5.4 nM in APV, which the paper counts as reduced release, would pass it. Both are
    shown, beside the bicuculline values.''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O2. The t recomputed for control vs. SKF from the printed means, SEMs and n is 3.30, not 3.31; corrected. The two nimodipine comparisons that also fail to give back the printed t (3.39 against 4.448, 3.38 against 2.96) were missing; added.
  - fig2b-d1-supralinear-calcium. The criterion left out how the peak is obtained; added the dual exponential fit and the averages of three to five trials (Methods, Calcium imaging).
  - fig2b-d1-supralinear-calcium. The criterion treated the group mean and per-spine readings as two tests, but their mean difference is the same number when every spine has every protocol; the outcome now rests on the means and the per-spine count is reported.
  - fig2c-nonlinearity-anova. The legend does not say which effect F(1,20) is, yet a main effect equal to the printed 20.17 would have counted as partial only; it now counts as the paper's test (protocol, Reader, step 3, readings of a reported number).
  - fig3b-skf-nimodipine-ltp, fig3c-nas-blocks-ltp. The quotes did not hold the group comparisons that the statements give; added from the Figure 3d legend.
  - fig3e-nimodipine-blocks-supralinearity. Whether the 6 control cells are the D1 cells of Figure 2 is not said; named as open, with the group to use.
  - fig4a-rectification-increase. The criterion said the printed spreads fit t(7) as standard deviations but showed only +4 s; at +2 s that reading gives 1.99 against the printed 2.51. Both are now given and the wording is weakened. Expected values and tolerances are unchanged.
  - fig5d-theta-stimulation-releases-dopamine. Had no criterion; added the measure (Methods, Voltammetry), the outcomes, and a report of the other currents of Figure 5d.
  - fig5f-own-protocol-no-dopamine. The mean +/- SEM limit in reading (b) read as if it came from the Methods; it is now marked as this file's choice, with its weakness.
  - Open. The size of the nimodipine control group (8 in the text, 9 and 7 by degrees of freedom) cannot be settled from the paper (O4).
  - Open. Several printed t values do not follow from the printed means, SEMs and n (O2, fig4a-rectification-increase); the paper does not explain it.
  - Open. For uncaging at +2 s with nimodipine, t(12) = 2.16 and P = 0.009 disagree (two-sided P is 0.052); both are printed twice, so the text does not show which is wrong.
  - Open. The paper gives no detection limit, test or n for the absence of dopamine release with its own protocol.
  - Open. No PDF of the article was supplied, so nothing was checked against the figures themselves.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt; grep -nwi "rather\|—" claims/shindou-2018.yaml; git diff --stat; python -c "
import yaml;d=yaml.safe_load(open('claims/shindou-2018.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']],[c['id'] for c in d['claims'] if 'criterion' not in c], type(d['checks'][0]['date']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

The new quotes fail because the checker needs the pieces in the paper's order, and the Figure 3d legend comes before those Results paragraphs. I'm reordering them.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
p='claims/shindou-2018.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(''' ... control vs. SKF + nimo: t (15) = 5.23, P =
    0.0001; SKF vs. SKF + nimo: t (12) = 3.34, P = 0.006; nimo vs. SKF + nimo: t (14) = 2.96, P =
    0.01
''','\n')
r('''    Under these conditions, t‐LTP induction''','''    control vs. SKF + nimo: t (15) = 5.23, P = 0.0001; SKF vs. SKF + nimo: t (12) = 3.34, P =
    0.006; nimo vs. SKF + nimo: t (14) = 2.96, P = 0.01 ...
    Under these conditions, t‐LTP induction''')
r(''' ... SKF + nimo vs. NAS + SKF + nimo: t (12) = 2.23, P = 0.046
  stat''','\n  stat')
r('''    We found that t‐LTP was blocked''','''    SKF + nimo vs. NAS + SKF + nimo: t (12) = 2.23, P = 0.046 ...
    We found that t‐LTP was blocked''')
open(p,'w').write(s)
E
python $TMPDIR/e2.py && python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt; git diff | cat; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import textwrap,re,yaml
p='claims/shindou-2018.yaml'; s=open(p).read(); 
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("No reading of the text explains this.","The paper does not explain this.")
r("reproduced when it is above zero by more than its SEM but outside tolerance.","reproduced when it is above zero but outside tolerance.")
old=yaml.safe_load(s)
h,c=s.split('\nchecks:\n')
def w(m):
    t=' '.join(m.group(0).split())
    if max(map(len,m.group(0).split('\n')))<=100: return m.group(0)
    return textwrap.fill(t,98,initial_indent='  ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)
h=re.sub(r'^  criterion: .*(?:\n    .*)*',w,h,flags=re.M)
s=h+'\nchecks:\n'+c
assert yaml.safe_load(s)==old
open(p,'w').write(s)
E
python $TMPDIR/e3.py && python tools/claims_check.py claims/shindou-2018.yaml paper/10.1111-ejn.13921.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `shindou-2018` is ready for an attempt (`ready: true`). Nothing was committed or pushed.

**Checker:** `claims/shindou-2018.yaml: 26 claims, 26 quotes, 30 statistical values, 0 problems`

I compared every claim with the paper and recomputed each printed t and F against its P. All agree within rounding except the +2 s uncaging result with nimodipine, covered below. Every main finding has a claim, and no claim comes from another source. No claim id, statement, expected value or tolerance changed.

**Changes**
- **Header, O2:** one recomputed t corrected (3.30, not 3.31). I added the two nimodipine comparisons whose printed t also does not follow from the printed means.
- **`fig2b-d1-supralinear-calcium`:** added how the peak is measured (dual exponential fit, average of three to five trials). The two readings give the same mean difference, so the outcome is judged on the means.
- **`fig2c-nonlinearity-anova`:** a main effect equal to the printed F of 20.17 now counts as the paper's test, because the legend does not say which effect was reported.
- **`fig3b-skf-nimodipine-ltp`, `fig3c-nas-blocks-ltp`:** the quotes now include the group comparisons their statements rely on.
- **`fig3e-nimodipine-blocks-supralinearity`:** names as open whether the control cells are those of Figure 2.
- **`fig4a-rectification-increase`:** the file said the printed spreads fit as standard deviations, but at +2 s that gives t = 1.99 against the printed 2.51. The wording is weaker and both checks are shown.
- **`fig5d-theta-stimulation-releases-dopamine`:** had no criterion, so I added one.
- **`fig5f-own-protocol-no-dopamine`:** the mean ± SEM limit is now marked as the file's own choice, not the paper's.

**Still open**
- The nimodipine control group is 8 cells in the text, but the degrees of freedom imply 9 in one place and 7 in another.
- Several printed t values do not follow from the printed means, SEMs and n.
- For uncaging at +2 s with nimodipine, t(12) = 2.16 gives a two-sided P of 0.052, not the printed 0.009.
- The paper gives no test, n or detection limit for the absence of dopamine release with its own protocol.
- No PDF of the article was supplied, so nothing was checked against the figures.

## End of run

14 turns, 2 minutes, $1.08 at API prices, result: success.
