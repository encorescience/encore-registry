# gaucher-2020 · claims-check · run 51875762284

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*; grep -n -A60 "Reader" docs/protocol.md | head -150; for f in paper/*.txt; do python tools/claims_check.py claims/gaucher-2020.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/gaucher-2020.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Gaucher, Panniello, Ivanov, Dahmen, King & Walker (2020), "Complexity of frequency
2	# receptive fields predicts tonotopic variability across species", eLife, doi:10.7554/elife.53462,
3	# whose data are in DRYAD:9ghx3ffd9.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md, Reader steps 1 to 4.
6	#
7	# Text read: paper/10.7554-elife.53462.txt, the version of record, flattened from the PubMed Central
8	# JATS XML (PMC7269667): main text, Methods, Table 1 and the legends of all figure supplements. No
9	# PDF was stored and no figure was seen; values printed only inside a figure are not recorded.
10	# Supplement read: "Supplementary statistics for t-tests and ANOVAs described in the main figures",
11	# called "the supplement" below. It was not under paper/; it was fetched from eLife
12	# (https://cdn.elifesciences.org/articles/53462/elife-53462-supp1-v2.docx, sha256
13	# 6c96c03bd53746e26e3eb0d504a31a3d9a5450008e659c19025f2c0a022e7520). It gives means, SDs, ns and
14	# effect sizes for Figures 2C to 2E, 3A, 3B, 4C and 5D to 5F. Every quote is from the main text.
15	#
16	# Code: not read. The paper says its Matlab scripts are on Dryad, inside the dataset itself, and the
17	# reader may not open the dataset's files. No other repository is named for the analysis. Details
18	# listed as open below may be settled by those scripts; where they are, the author follows them
19	# where the Methods are silent, and says so.
20	# What the reader saw of the dataset: its title, and part of the registry's own listing of its file
[... 1500 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 100,330p docs/protocol.md
```

```
numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
wc -L paper/*.txt; head -c 48000 paper/10.7554-elife.53462.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/10.7554-elife.53462.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s && cd $TMPDIR/s && curl -sSL -m 60 -o s.docx https://cdn.elifesciences.org/articles/53462/elife-53462-supp1-v2.docx; ls -l; sha256sum s.docx
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53462.txt",
 "limit": 160,
 "offset": 10,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53462.txt",
 "offset": 170,
 "limit": 230,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I -c "
import zipfile,re,sys
x=zipfile.ZipFile('s/s.docx').read('word/document.xml').decode()
x=re.sub(r'</w:tc>','\t',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>(?!\t)','\n',x)
t=re.sub(r'<[^>]+>','',x);print(re.sub(r'\n\s*\n+','\n',re.sub(r'\n\t','\t',t)))"
```

```
eLife 08-11-2019-RA-eLife-53462 
"Complexity of frequency receptive fields predicts tonotopic variability across species" 
Gaucher, Panniello et al.
Supplementary statistics for ANOVAs and t-tests presented in the manuscript
1. Figure 2C
Unpaired t-test comparing the local BF variation in single-peaked neurons and in double-peaked neurons in ferrets.
Group	Mean	Standard deviation	N (FRA)	t value	p value	Effect size
(Cohen’s d)	
Single-peaked	1.344	1.650	245	4.148	4.09x10-5	-0.419	
Double-peaked	2.166	2.356	163				
Unpaired t-test comparing the local BF variation in single-peaked neurons and in complex neurons in ferrets.
Group	Mean	Standard deviation	N (FRA)	t value	p value	Effect size
(Cohen’s d)	
Single-peaked	1.344	1.650	245	7.547	3.39x10-13	-0.813	
Complex	3.052	2.748	133				
Paired t-test comparing the local BF variation in double-peaked neurons and in the second peak of double-peaked neurons in ferrets.
Group	Mean	Standard deviation	N (FRA)	t value	p value	Effect size
(Cohen’s d)	
Double-peaked	2.166	2.356	163	1.914	0.057	-0.210	
Peak2	2.695	2.670	163				
[... 95 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53462.txt",
 "offset": 399,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; cat papers/datasets/gaucher-2020.yaml; python3 - <<'E'
import math
try:
    from scipy import stats as s
except Exception as e: print(e); raise SystemExit
def tt(m1,s1,n1,m2,s2,n2):
    r=s.ttest_ind_from_stats(m1,s1,n1,m2,s2,n2); w=s.ttest_ind_from_stats(m1,s1,n1,m2,s2,n2,equal_var=False); print(r,w.statistic,s1/n1**.5,s2/n2**.5)
tt(1.344,1.65,245,2.166,2.356,163);tt(1.344,1.65,245,3.052,2.748,133)
tt(2.579,2.414,202,4.148,3.313,76);tt(2.737,3.148,87,4.148,3.313,76);tt(1.326,1.632,272,2.176,2.279,709)
tt(.905,.809,296,.604,.753,177);tt(.755,.746,296,.914,.725,220)
def lr(a,n,b,m):
    return s.chi2_contingency([[a,n-a],[b,m-b]],correction=False,lambda_='log-likelihood')[:2]
print(lr(517,854,296,693),lr(224,854,220,693),lr(113,854,173,693),lr(113,854,177,693))
for r,n in[(.4,296),(.46,220),(.32,173),(.32,177),(.096,220),(.13,220),(.02,296),(.11,202),(.11,517),(.11,400)]:
    t=r*math.sqrt((n-2)/(1-r*r));print(r,n,2*s.t.sf(t,n-2))
print(2*s.t.sf(3.43,335),s.t.sf(3.43,335),2*s.t.sf(3.2,628),s.t.sf(3.2,628),2*s.t.sf(.73,739), 2*s.t.sf(3.2,1e4))
print(456/1412,237/2192)
E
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def lr(a,n,b,m):
    g=0
    for x,N in((a,n),(b,m)):
        for o,c in((x,a+b),(N-x,n+m-a-b)):
            g+=2*o*math.log(o/(N*c/(n+m)))
    return g,math.erfc(math.sqrt(g/2))
for q in [(517,854,296,693),(224,854,220,693),(113,854,173,693),(113,854,177,693)]: print(q,lr(*q))
def t(m1,s1,n1,m2,s2,n2):
    sp=math.sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2)); return (m2-m1)/sp/math.sqrt(1/n1+1/n2),(m2-m1)/math.sqrt(s1**2/n1+s2**2/n2)
for a in [(1.344,1.65,245,2.166,2.356,163),(1.344,1.65,245,3.052,2.748,133),(2.579,2.414,202,4.148,3.313,76),(2.737,3.148,87,4.148,3.313,76),(1.326,1.632,272,2.176,2.279,709),(.905,.809,296,.604,.753,177)]: print(a,t(*a))
# t p two sided by numeric integration
def p(t,df):
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    h=.001;return 2*sum(c*(1+(t+(i+.5)*h)**2/df)**(-(df+1)/2)*h for i in range(30000))
print('t3.20',p(3.2,628),'3.43',p(3.43,335),'-.73',p(.73,739),'2.37',p(2.37,628),'.99',p(.99,739))
for r,n in[(.4,296),(.46,220),(.32,173),(.096,220),(.13,220),(.135,220),(.02,296),(.02,245),(.11,517),(.11,202),(.11,390),(.21,2770),(.17,1240),(.06,670)]:
    print(r,n,p(r*math.sqrt((n-2)/(1-r*r)),n-2))
print(sum(1 for _ in open('claims/gaucher-2020.yaml')))
E
tail -3 claims/gaucher-2020.yaml; grep -n "\brather\b\|—" claims/gaucher-2020.yaml; sed -n 1,60p tools/claims_check.py
```

```
(517, 854, 296, 693) (48.961734798815186, 2.610050274896584e-12)
(224, 854, 220, 693) (5.673315457235617, 0.017224871382607785)
(113, 854, 173, 693) (34.82808816501368, 3.601400319581257e-09)
(113, 854, 177, 693) (37.94738110629788, 7.267856412312253e-10)
(1.344, 1.65, 245, 2.166, 2.356, 163) (4.144110930565871, 3.867824604234607)
(1.344, 1.65, 245, 3.052, 2.748, 133) (7.544810949656284, 6.55516242582451)
(2.579, 2.414, 202, 4.148, 3.313, 76) (4.337306191682816, 3.769314142258924)
(2.737, 3.148, 87, 4.148, 3.313, 76) (2.785780611171253, 2.776141637686351)
(1.326, 1.632, 272, 2.176, 2.279, 709) (5.6221833849549965, 6.496772468487922)
(0.905, 0.809, 296, 0.604, 0.753, 177) (-4.017397231950401, -4.090593354219683)
t3.20 0.0014435298823797314 3.43 0.0006790131959196461 -.73 0.4656215000133654 2.37 0.018089270561783735 .99 0.3224981294200254
0.4 296 8.45281388304692e-13
0.46 220 6.423424320164355e-13
0.32 173 1.772062404322643e-05
0.096 220 0.15587622796860662
0.13 220 0.05417863537979793
0.135 220 0.045485990092567444
0.02 296 0.7318456976452642
0.02 245 0.7554359452698186
0.11 517 0.012325532798509252
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/gaucher-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   profile is its mean over levels; BF is the profile's peak (Methods, Calculating best frequency).
""","""#   profile is its mean over levels; BF is the profile's peak (Methods, Calculating best frequency).
#   In ferrets only neurons in A1 are analyzed (Figure 4 figure supplement 1 legend); if the dataset
#   holds neurons outside A1, they are left out of every claim.
""")
r("""#   p = 1.9e-4 (two-sided it is near 7e-4 with 224 and 113 neurons).
""","""#   p = 1.9e-4 (two-sided it is near 7e-4 with 224 and 113 neurons), nor t = 3.20 for single-peaked
#   against complex neurons the printed 0.0010 (two-sided it is near 0.0014 with 517 and 113); the SEM
#   of the single-peaked noise correlation, 0.016, is four times that of the other two classes although
#   single-peaked pairs are the most numerous, so it may be a misprint, and it is kept as the tolerance.
""")
a=s.index("    Frequency sensitivity as in P1, neurons pooled over the ferrets of each indicator."); b=s.index("- id: fig1cd-example-field")
s=s[:a]+"""    Frequency sensitivity as in P1, neurons pooled over the ferrets of each indicator, four ferrets
    each (Results, paragraph 1). Which ferrets had which indicator is stated in two ways. Methods,
    Viral vector injections, give GCaMP6m to ferrets 1 to 4 and GCaMP6f to 5 to 8; the Figure 1 figure
    supplement 1 legend gives GCaMP6f to ferret 3 and GCaMP6m to ferret 7. The readings are (a) the
    Methods as written; (b) the reverse for all, GCaMP6f in ferrets 1 to 4 and GCaMP6m in 5 to 8;
    (c) the Methods with only ferrets 3 and 7 exchanged, as the legend names no others. A label for
    the indicator in the dataset itself settles it. The printed percentages fit 456 of 1412 GCaMP6m
    and 237 of 2192 GCaMP6f neurons; these counts are derived from the result, so they are shown for
    comparison and do not choose the groups. Reproduced when both percentages are within tolerance
    under a reading.
"""+s[b:]
r("""    neurons, and lower proportions of double-peaked and complex neurons, than two-photon imaging.
""","""    neurons, and lower proportions of double-peaked and complex neurons, than two-photon imaging.
    More than 80% of the frequency-sensitive neurons recorded with microelectrodes are single-peaked.
""")
r("paragraph 7; Figure 2F\n","paragraph 7; Figure 2F; Discussion, Comparison to previous electrophysiological studies, paragraph 1\n")
r("""    double-peaked (χ 2 = 22.16, p=2.5×10 −6 ) and complex (χ 2 = 30.06, p=4.2×10 −8 ) FRAs
""","""    double-peaked (χ 2 = 22.16, p=2.5×10 −6 ) and complex (χ 2 = 30.06, p=4.2×10 −8 ) FRAs ...
    > 80% of frequency-sensitive neurons that we recorded from superficial A1 using microelectrodes
    had single-peaked FRAs
""")
r("""    single-peaked result holds and one of the others does not. The number""","""    single-peaked test holds and any of the other conditions does not. The number""")
r("""Reproduced when p >= 0.05, not reproduced when p < 0.05 with
    a negative r. The cortical""","""Reproduced when p >= 0.05, not reproduced when p < 0.05 with
    a negative r. A positive r with p < 0.05 is no decrease but is not the paper's null result
    either, and counts as partially reproduced. The cortical""")
r("""not reproduced when p < 0.05 with
    double-peaked neurons higher.
""","""not reproduced when p < 0.05 with
    double-peaked neurons higher. If p < 0.05 with double-peaked neurons lower, the claim is partially
    reproduced, as they are then not higher but the paper's null result is not found.
""")
r("""high frequencies dorsal. Not
    reproduced when the trace effect has p < 0.05.""","""high frequencies dorsal.
    Partially reproduced when the trace effect has p >= 0.05 but that correlation is not found. Not
    reproduced when the trace effect has p < 0.05.""")
r("""(n = 296 fits the ferret r and p) or those
    of the fields with three neurons of each class (P3).""","""(n = 296 fits the ferret r and p) or those
    of the fields with three neurons of each class (P3). The mouse r and p fit about 390 neurons, which
    is neither the 517 of the first reading nor the 202 of the second (supplement), so the mouse
    sample stays unexplained.""")
r("""  - test: Likelihood Ratio Test
    p: 0.001
""","""  - about: single-peaked proportion, mouse against ferret (from the stars of the figure legend)
    test: Likelihood Ratio Test
    p: 0.001
""")
r("""the center is the median BF of all sensitive neurons in the field
    (Results) or the average BF of the class (Methods);""","""the center is the median BF of all sensitive neurons in the field
    (Results), their average BF (Figure 5F legend, "average BF of each imaging field") or the average
    BF of the class (Methods);""")
r("""    In both species almost 90% of single-peaked neurons in a field, about 60% of double-peaked and only
    30% of complex neurons have a BF within the expected range.
""","""    In both ferrets and mice almost 90% of single-peaked neurons in a field have a BF within the
    expected range, against about 60% of double-peaked and only 30% of complex neurons.
""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header P1. Added that only ferret neurons in A1 are analyzed; the Figure 4 figure supplement 1 legend says so and the file did not.
  - Header, disagreeing values. Added that t = 3.20 does not give the printed p = 0.0010 in mice, and that the SEM of 0.016 for single-peaked noise correlations looks like a misprint. Expected values and tolerances are unchanged.
  - gcamp6m-more-sensitive-neurons. Added reading (c), only ferrets 3 and 7 exchanged, because the legend contradicts the Methods for those two alone. The neuron counts derived from the printed percentages no longer help to choose the groups, as that would fit the grouping to the result.
  - fig2f-microelectrodes-oversample-single. The criterion required more than 80% single-peaked units, which the statement and quote did not say; both now give it, with the Discussion as source. The partial outcome now covers a failure of that condition too.
  - fig3g-complex-no-distance-effect, fig5d-mouse-single-double-equal. The criteria gave no outcome for a significant effect in the opposite direction; it is now partially reproduced.
  - fig4s3de-non-deconvolved-global. The criterion gave no outcome for no trace effect without a tonotopic correlation; it is now partially reproduced.
  - fig5s2bc-bandwidth-not-predictive. Added that the mouse r and p fit about 390 neurons, which neither named sample gives.
  - fig5s4a-all-neurons-class-proportions. The test entry now says what it compares and that its bound is read from the stars in the legend.
  - fig5f-class-effect-on-expected-range. Added the average BF of the field as a center, which the Figure 5F legend names; the file had only the median of the field and the average of the class.
  - discussion-expected-range-percentages. The statement gave all three percentages for both species; the paper says "both ferrets and mice" only of the single-peaked value. Reworded.
  - Checked, no change. The checker does not find p = 5.0e-7 (fig4s3b-non-deconvolved-response-strength) and p = 2.0e-5 (fig5d-mouse-complex-most-variable); both are printed in the Results, as 5.0×10 −7 and 2.0×10 −5.
  - Checked, no change. The supplement was fetched again from eLife with the same sha256; its means, SDs, ns and tests are as recorded. Pooled variance and the uncorrected likelihood ratio test give the printed t and chi2 values that could be recomputed.
  - Open. The Matlab scripts are inside the dataset and were not read; they may settle the reference group and unit of local BF variance (P3), the fit (P7), the pairs (P8) and the Figure 5F range.
  - Open. No figure was seen, so values printed only in figures (unit counts of Figure 2 figure supplement 4, r and p of several supplements) are not recorded.
  - Open. The 709 mouse neurons of Figure 5E, the four complex neurons missing from Figure 4C and the sample of the mouse bandwidth correlation are not explained by the paper.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py; python tools/claims_check.py claims/gaucher-2020.yaml paper/10.7554-elife.53462.txt; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/gaucher-2020.yaml'));print([type(c).__name__ for c in d['checks'][0]['changes']],d['claims'][11]['source'])"; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 106,109p claims/gaucher-2020.yaml | cat -A | cut -c1-130; ls -la scripts
```

```
# and GCaMP6f to ferrets 5 to 8, the Figure 1 figure supplement 1 legend the reverse for ferrets 3$
# and 7; in mice, t = 3.43 for double-peaked against complex neurons does not give the printed$
# p = 1.9e-4 (two-sided it is near 7e-4 with 224 and 113 neurons).$
#$
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 01:11 scripts
```

**Agent calls Bash**

```bash
sed -i 's/^r("""#   p = 1.9e-4/r("""# p = 1.9e-4/; s/""","""#   p = 1.9e-4/""","""# p = 1.9e-4/; s/^#   against complex neurons the/# against complex neurons the/; s/^#   of the single-peaked noise/# of the single-peaked noise/; s/^#   single-peaked pairs are the most/# single-peaked pairs are the most/' $TMPDIR/e.py
python3 $TMPDIR/e.py && python tools/claims_check.py claims/gaucher-2020.yaml paper/10.7554-elife.53462.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/gaucher-2020.yaml'));print({type(c).__name__ for c in d['checks'][0]['changes']},[c['source'] for c in d['claims'] if 'fig2f' in c['id']])"; git diff | grep '^[-+]' | head -190; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/gaucher-2020.yaml` is **ready for an attempt** (`ready: true`). I corrected ten claims and added two header notes. No claim was added or removed, no ids changed, and no expected values or tolerances changed. Nothing was committed.

**Checker result:** `claims/gaucher-2020.yaml: 53 claims, 53 quotes, 67 statistical values, 2 problems`

The checker's two problems are number formatting. It can't find p = 5.0e-7 (`fig4s3b-non-deconvolved-response-strength`) or p = 2.0e-5 (`fig5d-mouse-complex-most-variable`), but both are printed in the Results.

I fetched the eLife supplement again; its checksum matches the one recorded. I recomputed several printed t values and the Figure 5C chi2 values from it and the paper's counts, and they match.

**Changes**
- **Header:**
  - Only ferret neurons in A1 are analyzed (figure legend).
  - Two more doubtful printed values are noted: a mouse p of 0.0010 that its t does not give, and a likely misprinted SEM of 0.016.
- **`gcamp6m-more-sensitive-neurons`:** added the reading where only ferrets 3 and 7 swap indicator. Counts derived from the result no longer help choose the groups.
- **`fig2f-microelectrodes-oversample-single`:** the criterion required more than 80% single-peaked units, but the statement and quote did not say so. Both now do, citing the Discussion.
- **`fig3g-complex-no-distance-effect`, `fig5d-mouse-single-double-equal`, `fig4s3de-non-deconvolved-global`:** some outcomes had no verdict; these now count as partially reproduced.
- **`fig5f-class-effect-on-expected-range`:** added the field's average BF as a possible center, from the Figure 5F legend.
- **`discussion-expected-range-percentages`:** the paper says "both ferrets and mice" only for the single-peaked value, so I reworded the statement.
- **`fig5s2bc-bandwidth-not-predictive`:** noted that the mouse r and p fit about 390 neurons, which neither named sample gives.
- **`fig5s4a-all-neurons-class-proportions`:** the test entry now says what it compares and that its p bound comes from the legend's stars.

**Still open**
- The paper's Matlab scripts are inside the dataset, so I did not read them. They may settle how local BF variance, the tonotopic fit, the correlation pairs and the Figure 5F range were computed.
- I saw no figures, so values printed only in figures are not recorded.
- The paper does not explain three samples:
  - the 709 mouse neurons in Figure 5E
  - the four complex neurons missing from Figure 4C
  - the mouse bandwidth correlation sample

## End of run

16 turns, 2 minutes, $1.49 at API prices, result: success.
