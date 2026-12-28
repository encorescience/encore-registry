# mittag-2022 · claims-check · run 51930209472

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; python tools/claims_check.py claims/mittag-2022.yaml paper/*.txt; grep -n -i -A40 "reader" docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/mittag-2022.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
2	# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
3	# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
7	# description of the dataset on the archive, and none of its data.
8	#
9	# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
10	# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
11	# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
12	# nothing here is read off a figure.
13	#
14	# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
15	# MaxFilter, FreeSurfer and statsmodels.
16	#
17	# The data the paper used. Final sample of 53 infants from English-speaking homes: 24 at 6 months
18	# (12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three of the
19	# infants recruited (31 and 48) took part at both ages; whether they are in the final sample is not
20	# said. Risk means a biological parent with diagnosed dyslexia and a further
[... 539 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-ijerph19031180.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 120,185p docs/protocol.md; grep -rln "^checks:" claims | head -3; f=$(grep -rln "^checks:" claims | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f; grep -n -i "checks" -A30 schema*/*claim* tools/claims_check.py | head -80; cat papers/datasets/mittag-2022.yaml
```

```
- Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import math
try:
    from scipy.stats import t as T, f as F
except ImportError:
    print("no scipy"); raise SystemExit
for r,n,p in [(-.468,25,.018),(-.481,25,.015),(-.449,25,.024),(-.427,25,.033),(-.452,25,.023),(-.421,25,.036),(-.403,25,.046),(-.398,26,.044),(-.412,27,.033),(-.421,26,.032),(-.515,25,.008),(-.566,11,.069),(-.473,14,.087),(-.57,14,.033),(-.8,11,.003),(-.494,14,.073),(-.536,14,.048),(-.536,15,.048),(-.464,14,.12),(-.464,15,.12)]:
    t=r*math.sqrt((n-2)/(1-r*r)); print(r,n,p,round(2*T.sf(abs(t),n-2),4))
E
```

```
no scipy
```

**Agent calls Bash**

```bash
python - <<'E'
import math
def p(r,n):
    v=n-2;t=abs(r)*math.sqrt(v/(1-r*r));c=math.gamma((v+1)/2)/math.sqrt(v*math.pi)/math.gamma(v/2)
    N=20000;h=t/N;f=lambda x:c*(1+x*x/v)**(-(v+1)/2)
    s=f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N));return 1-2*s*h/3
for r,n,q in [(-.468,25,.018),(-.481,25,.015),(-.449,25,.024),(-.427,25,.033),(-.452,25,.023),(-.421,25,.036),(-.403,25,.046),(-.398,26,.044),(-.412,27,.033),(-.421,26,.032),(-.515,25,.008),(-.566,11,.069),(-.473,14,.087),(-.57,14,.033),(-.8,11,.003),(-.494,14,.073),(-.536,14,.048),(-.536,15,.048),(-.464,14,.12),(-.464,15,.12)]:
    print(r,n,q,round(p(r,n),4))
E
```

```
-0.468 25 0.018 0.0183
-0.481 25 0.015 0.0149
-0.449 25 0.024 0.0244
-0.427 25 0.033 0.0333
-0.452 25 0.023 0.0233
-0.421 25 0.036 0.0361
-0.403 25 0.046 0.0458
-0.398 26 0.044 0.044
-0.412 27 0.033 0.0327
-0.421 26 0.032 0.0322
-0.515 25 0.008 0.0084
-0.566 11 0.069 0.0695
-0.473 14 0.087 0.0876
-0.57 14 0.033 0.0333
-0.8 11 0.003 0.0031
-0.494 14 0.073 0.0726
-0.536 14 0.048 0.0482
-0.536 15 0.048 0.0394
-0.464 14 0.12 0.0947
-0.464 15 0.12 0.0815
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/mittag-2022.yaml'; s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""# stimuli, 65 dB SPL. Infants with fewer than 60 epochs were excluded. Behaviour: MacArthur-Bates
""","""# stimuli, 65 dB SPL. Excluded (Methods 2.1): 7 infants at 6 months and 17 at 12 months, for not
# tolerating the head position coils (9), coils not localized (6), fewer than 60 epochs (6) or no
# reliable dipole signal (3). 48 less 17 is 31, not the 29 of the final 12-month sample; the paper
# does not explain the difference. Behaviour: MacArthur-Bates
""")
r("""#   Also not stated: the sensor type(s)""","""#   Also not stated: which way the multiple correlation runs in the text (it says the variance
#   explained "by the cropped stimulus AM TFR", while orthonormalizing the sensors' TFRs implies the
#   sensors are the predictors, as above; for a single stimulus regressor against many sensors the
#   coefficient of multiple correlation is defined only that way), the sensor type(s)""")
r("""    explained by many sensors is positive by construction and is not evidence by itself. Open
""","""    explained by many sensors is positive by construction and is not evidence by itself. The final
    sample was already selected for a reliable response, as three infants were excluded for "a lack
    of a reliable dipole signal" (Methods 2.1); the paper does not say how that was judged. Open
""")
r("""analysis, and includes part of the 2-3 Hz range the Methods leave out; the map at 4-7 Hz is a
    variant.""","""analysis and reaches down to the edge of the 2-3 Hz interval the Methods leave out; the map at
    4-7 Hz is a variant.""")
r("""    control infants, with a model coefficient of -0.14.
""","""    control infants over the entire brain surface, with a model coefficient of -0.14.
""")
r("""    with p < 0.0083 but outside the tolerance. The random effects""","""    with p < 0.0083 but outside the tolerance. The paper reports no test per vertex or region, so
    "over the entire brain surface" is judged on this one term, which pools both hemispheres; the
    map of control minus at-risk infants (Figure 3C) is shown as a variant. The random effects""")
r("""    subject, and (b) a random intercept per recording, which differs only if infants
    seen at both ages (three of those recruited) are in the final sample. Open details O1 to O5 apply; the coefficient depends on O4 and O5 directly.
""","""    subject, and (b) a random intercept per recording, which differs only if infants seen at both
    ages (three of those recruited) are in the final sample. Open details O1 to O5 apply; the
    coefficient depends on O4 and O5 directly.
""")
r("""    within each age, and its theta coefficient and p-value are given. Reproduced under (b)""","""    within each age, and its theta coefficient and p-value are given. Reproduced under (a) when the
    theta term is negative with p < 0.0083, whatever its size. Reproduced under (b)""")
r("""    p < 0.05, and the other gesture correlations of the group (early and all, both hemispheres, and
    late in the right) have p of 0.05 or more;""","""    p < 0.05, and the other gesture correlations of the group at 15 months (early and all, both
    hemispheres, and late in the right) have p of 0.05 or more (those at 13 months are counted in
    disc43-gesture-correlation-counts);""")
r("""  statement: The link between theta locking and words understood comes from the 6-month-olds in the
    control group and from the 12-month-olds in the at-risk group.
""","""  statement: The link between theta locking and words understood likely comes from the 6-month-olds in
    the control group (words at 15 months) and from the 12-month-olds in the at-risk group (words at
    13 and 15 months).
""")
r("Pearson r, control 6-month-olds, middle of the reported range (-0.8 to -0.566); the\n      tolerance spans the range widened","Pearson r, control 6-month-olds, reported range -0.8 to -0.566; value and\n      tolerance are the middle and half width of the range widened")
r("Pearson r, 12-month-olds, middle of the reported range (-0.536 to -0.464); the tolerance\n      spans the range widened","Pearson r, 12-month-olds, reported range -0.536 to -0.464; value and tolerance are\n      the middle and half width of the range widened")
r("""  - {about: "12-month-olds, weakest correlation and highest p of the ranges", test: Pearson correlation, statistic: r = -0.464, p: 0.12, n: 14 to 15 infants}
""","""  - {about: "12-month-olds, weakest correlation of the range", test: Pearson correlation, statistic: r = -0.464, n: 14 to 15 infants}
  - {about: "12-month-olds, highest p of the range", test: Pearson correlation, p: 0.12, n: 14 to 15 infants}
""")
r("""    12-month-olds are negative with smaller p-values than those of the 6-month-olds.
""","""    12-month-olds are negative with smaller p-values than those of the 6-month-olds. The reported
    ranges do not fit each other: r = -0.464 gives p of about 0.08 to 0.09 at n = 14 to 15, and p =
    0.12 needs a weaker r (about -0.44 at n = 14), which the widened range still holds.
""")
s=s.replace("test: ANOVA,","test: F test,")
r("""  statement: Parents with dyslexia score lower than control parents on verbal IQ, reading, basic reading,
    spelling and long-term retrieval, and read words and pseudowords more slowly, among parents of
    both 6- and 12-month-old infants.
""","""  statement: Parents with dyslexia score lower than control parents on verbal IQ (though still above
    average), reading, basic reading, spelling and long-term retrieval, and read words and
    pseudowords more slowly, among parents of both 6- and 12-month-old infants.
""")
r("""    seconds, so higher is poorer); partially""","""    seconds, so higher is poorer) and the mean verbal IQ of parents with dyslexia is above average
    at both ages; the paper does not define average, and it is read as 100, the norm mean of the
    WASI-II standard score (Table 1 footnote d calls it a standard score); partially""")
r("""  statement: At-risk and control infants do not differ in age at test or sex at either age, nor their
    families in socioeconomic status.
""","""  statement: At-risk and control infants do not differ in age at test or sex at either age, and
    families' socioeconomic status does not differ between risk groups or between infant ages.
""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment. Listed all four exclusion reasons of Methods 2.1 in place of the 60-epoch one alone, and noted that 48 less 17 infants is 31, not the 29 reported at 12 months. Named the direction of the multiple correlation as unclear in the text of Methods 2.6.
  - sec32-reliable-assr. Added that three infants were excluded for lacking a reliable dipole signal (Methods 2.1), which bears on a claim about every infant.
  - fig2c-auditory-cortex-maximum. The criterion said 3-5 Hz includes part of the excluded 2-3 Hz interval; the two meet only at 3 Hz, so this was corrected.
  - fig3-theta-reduced-at-risk. Added "over the entire brain surface" to the statement, as the Results sentence says it, and said in the criterion how it is judged, since the paper reports no test per vertex.
  - disc41-theta-reduced-at-both-ages. Reading (a) had no rule for its outcome; added one, with the Bonferroni threshold of Table 2.
  - fig4-at-risk-left-theta-late-gestures. The criterion did not say at which month the other gesture correlations must be nonsignificant; set to 15 months, the month of the Results passage and the Figure 4 legend.
  - disc43-words-understood-by-age. The paper says the effect "likely stems" from these groups; added "likely" and the months the sentence gives.
  - disc43-gestures-by-age and disc43-combined-words-by-age. The expected values were labelled the middle of the reported range but are the middle of the widened range; the labels were corrected and the numbers kept.
  - disc43-combined-words-by-age. Split the entry that paired r = -0.464 with p = 0.12; the paper gives two separate ranges, and the two values do not fit each other at n = 14 to 15. Noted this in the criterion.
  - table1-parents-with-dyslexia-poorer and table1-parents-matched. The statistics named the test as ANOVA, which Table 1 does not; changed to F test. The criteria still say it is read as a one-way ANOVA.
  - table1-parents-with-dyslexia-poorer. Added "though still above average" for verbal IQ, which the Results sentence states, and its reading to the criterion.
  - methods-infant-groups-matched. Added to the statement that socioeconomic status does not differ between infant ages, which the quote and the statistics already held.
  - Open, not settled. sec32-reliable-assr. The paper gives no measure or threshold of reliability, so any outcome rests on an assumption, as the criterion says.
  - Open, not settled. The locking measure (O1 to O5, sensor type, wavelet width, power or amplitude) and the random effects of the model are not fixed by the paper, and it links no code. The figures were not available to this check either.
  - Open, not settled. disc43-gesture-correlation-counts. The sixth significant gesture correlation in control infants is not in the Results.
  - Open, not settled. fig4-control-left-theta-combined-words. The combined words score is not among the CDI subsections of Methods 2.7, and the values at 24 and 27 months are printed as identical (r, n and p); the paper does not say whether one is a misprint.
  - Open, not settled. Two remarks of Discussion 4.3 have no claim of their own, that words understood correlates on the left in at-risk and on the right in control infants, and that control infants show a similar but nonsignificant direction on the right for combined words. The first is covered in part by the two claims on words understood; both are secondary.
"""
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/mittag-2022.yaml paper/*.txt; git status --short; git diff --stat; grep -n "test: ANOVA\|rather\|—" claims/mittag-2022.yaml; grep -n -A8 "Also not stated" claims/mittag-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The edits are in, but one sentence I added contains a ": " that breaks the YAML. I'm fixing that, tidying one overlong comment line, and then rerunning the checker.

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
p='claims/mittag-2022.yaml'; s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("ranges do not fit each other: r = -0.464","ranges do not fit each other, as r = -0.464")
a=s.index("#   Also not stated:"); b=s.index("schema_version: 2")
s=s[:a]+"""#   Also not stated: the direction of the multiple correlation (the text says the variance explained
#   "by the cropped stimulus AM TFR", but orthonormalizing the sensors' TFRs implies that the sensors
#   are the predictors, as written above), the sensor type(s) used (magnetometers, gradiometers or
#   both), epoch rejection, any digital filter, whether the TFR holds power or amplitude (the Figure 2
#   legend says "oscillatory power"), and whether 1 s is the full wavelet length or another width.
"""+s[b:]
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/f.py && python tools/claims_check.py claims/mittag-2022.yaml paper/*.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/mittag-2022.yaml'))
print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes'] if not isinstance(c,str)], len(d['checks'][0]['changes']))"
git diff claims | grep '^-- id\|^+- id'; grep -n "test: ANOVA\|rather\|—" claims/mittag-2022.yaml; git diff claims | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

The schema requires a p-value or an interval in every statistics entry. I'll keep p = 0.12 in its own entry and mention r = -0.464 in that entry's description, as a separately reported range.

**Agent calls Bash**

```bash
cat > $TMPDIR/g.py <<'E'
p='claims/mittag-2022.yaml'; s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""  - {about: "12-month-olds, weakest correlation of the range", test: Pearson correlation, statistic: r = -0.464, n: 14 to 15 infants}
""","")
r('about: "12-month-olds, highest p of the range"','about: "12-month-olds, highest p of its range; the range of r, printed apart from it, ends at -0.464"')
r("Split the entry that paired r = -0.464 with p = 0.12; the paper gives two separate ranges, and","The statistics paired r = -0.464 with p = 0.12 as one test; the paper gives two separate ranges, so the entry now holds only the p-value and names the end of the range of r, as")
r("""    map of control minus at-risk infants (Figure 3C) is shown as a variant. The random effects are not stated. The readings are
    (a) a random intercept per infant, which the Methods suggest by calling the factors within
    subject, and (b)""","""    map of control minus at-risk infants (Figure 3C) is shown as a variant. The random effects are
    not stated. The readings are (a) a random intercept per infant, which the Methods suggest by
    calling the factors within subject, and (b)""")
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/g.py && python tools/claims_check.py claims/mittag-2022.yaml paper/*.txt; echo exit $?
grep -n "test: ANOVA\|rather" claims/mittag-2022.yaml; grep -c "test: F test" claims/mittag-2022.yaml; git diff --stat; git diff claims | sed -n '/table1-parents-with/,$p'
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `mittag-2022` is ready for an attempt. I marked it `ready: true` and recorded the check at the end of the file.

**Checker result:** `claims/mittag-2022.yaml: 21 claims, 21 quotes, 74 statistical values, 0 problems`

No claim ids, expected values or tolerances changed. Nothing was committed, and I did not look at the dataset's data.

**Changes, by claim**
- **Opening comment:**
  - It now lists all four exclusion reasons from Methods 2.1.
  - It notes that 48 less 17 infants is 31, not the 29 the paper reports at 12 months.
  - It names the direction of the multiple correlation as unclear in the text.
- **`sec32-reliable-assr`:** added that three infants were excluded for lacking a reliable dipole signal, which bears on a claim about every infant.
- **`fig2c-auditory-cortex-maximum`:** corrected the statement that 3-5 Hz includes part of the excluded 2-3 Hz interval. They meet only at 3 Hz.
- **`fig3-theta-reduced-at-risk`:** added "over the entire brain surface", as the paper says, and how that is judged.
- **`disc41-theta-reduced-at-both-ages`:** added the missing outcome rule for reading (a).
- **`fig4-at-risk-left-theta-late-gestures`:** set the comparison gesture correlations to 15 months.
- **`disc43-words-understood-by-age`:** added the paper's "likely" and the months.
- **`disc43-gestures-by-age`, `disc43-combined-words-by-age`:** corrected the labels on the expected ranges.
- **`disc43-combined-words-by-age`:** separated r = -0.464 from p = 0.12. The paper does not pair them, and they do not fit each other at n = 14 to 15.
- **`table1-parents-with-dyslexia-poorer`, `table1-parents-matched`:** changed "ANOVA" to "F test", since Table 1 does not name an ANOVA.
- **`table1-parents-with-dyslexia-poorer`:** also added that verbal IQ is still above average. I read average as 100, which the paper does not define.
- **`methods-infant-groups-matched`:** added that socioeconomic status does not differ between infant ages.

**What remains open**
- The paper sets no measure or threshold for a "reliable" response, so that outcome will rest on an assumption.
- Several details of the locking measure and the model's random effects are not stated, and the paper links no code. The figures were not available to me.
- The sixth significant gesture correlation in control infants is not identified in the Results.
- The "combined words" score is not among the measures the Methods list. Its 24- and 27-month values are printed as identical, possibly a misprint.
- Two secondary remarks in Discussion 4.3, on left and right hemisphere patterns, have no claim of their own. The main findings all have claims.

## End of run

10 turns, 2 minutes, $0.98 at API prices, result: success.
