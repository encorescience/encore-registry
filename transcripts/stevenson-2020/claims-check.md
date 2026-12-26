# stevenson-2020 · claims-check · run 51898344775

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; cat docs/protocol.md; wc paper/*.txt; python tools/claims_check.py claims/stevenson-2020.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/stevenson-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
6	# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
7	# the figures were not seen; no claim rests on a value read from a figure. The paper has two
8	# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
9	# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
10	# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
11	#
12	# What the reader knew of the data: the text file ends with a note on the Excel file giving its
13	# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
14	# reading. No values were seen, and no criterion below is drawn from that note.
15	#
16	# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
17	# one-week Western-style (WS) diet or to their habitual diet (control). 110 completed Day 1, 105
18	# Day 8 and 102 Day 29. Table 1 and the degrees of freedom give 105 analysed, 54 WS-diet (33 female,
19	# 21 male) and 51 control (30 female, 21 male). Measured: age, body mass index, waist, DASS total,
20	# WS-diet score, IPAQ activity, TFEQ restraint, disinhibition and hunger, sleep quality, matrix
[... 762 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/stevenson-2020.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md | cut -c1-200 | head -60; wc docs/protocol.md; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 paper/10.1098-rsos.191338.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/10.1098-rsos.191338.txt | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +42001 paper/10.1098-rsos.191338.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. I found a few points to correct, so I'm looking at how `checks` is written in other files.

**Agent calls Bash**

```bash
grep -A14 -h "^checks:" claims/adams-2017.yaml claims/aimon-2019.yaml claims/bakalar-2023.yaml | cut -c1-240; grep -n -i -w "rather" claims/stevenson-2020.yaml; grep -n "—" claims/stevenson-2020.yaml; python3 -c "
from math import *
d=atanh(.46)-atanh(.01)
print(d/sqrt(1/51+1/48), d/sqrt(1.06/51+1.06/48))"
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation,
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now dr
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
--
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/stevenson-2020.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''"Day 8 trial 2, WS-diet group", value: 8.9, tolerance: 0.5''','''"Day 8 trial 2, WS-diet group", value: 8.9, tolerance: 0.6''')
r('''    by day or by their interaction, and were generally high.
''','''    by day or by their interaction; participants found it generally pleasant and filling.
''')
r('''    were contrasted, the difference between them shrinking after the WS diet.
''','''    were contrasted, the difference between their changes across breakfast being smaller in the
    WS-diet group after the intervention.
''')
r('''    bias-corrected and accelerated method; the number of resamples and the seed are a standard
    choice. (2)''','''    bias-corrected and accelerated method; the interval methods, the number of resamples and the
    seed are standard choices, not the paper's. (2)''')
r('''    retention formula, if it has to be computed; the paper cites Attuquayefio et al. [7] for it, and
    the readings are the delayed score over the better of trials 2 and 3, or over trial 3, times
    100. Reproduced''','''    retention formula, if it has to be computed; the paper only cites Attuquayefio et al. [7] for
    it. The two readings used are common ways to score the test and are the reader's, not the
    paper's, namely the delayed score over the better of trials 2 and 3, or over trial 3, times
    100. Reproduced''')
r('''with a Z test for two independent correlations. The paper does not name its form. The readings
    both use''','''with a Z test for two independent correlations. The paper does not name its form. The readings
    are standard forms supplied by the reader; from the printed coefficients (0.46 and 0.01, n = 54
    and 51) they give (a) 2.42 and (b) 2.35, so (b) agrees with the printed Z. Both use''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - table3-hvlt-scores. Tolerance of Day 8 trial 2, WS-diet group, changed from 0.5 to 0.6, the larger half of the printed CI (8.9, 8.4 to 9.5), as the file's own rule asks.
  - table2-breakfast-evaluations-same. The statement said the ratings were "generally high"; the paper says that participants found the breakfast "generally pleasant and filling", so the statement now says that.
  - fig1ef-wanting-liking-interaction. The statement said that the difference between wanting and liking shrank; the paper's measure is the difference between their changes across breakfast (Figure 1 legend), so it now says that.
  - table3-hvlt-day8-retention. The two retention formulas and the bootstrap interval methods are not in the paper; the criterion now says that they are the reader's standard choices. The readings are unchanged.
  - correlations-differ-between-groups. The two forms of the Z test are not in the paper; the criterion now says so, and adds that the printed coefficients give 2.42 under (a) and 2.35 under (b), the printed Z.
  - Open, not settled - table3-hvlt-day8-retention, how retention was computed and what was bootstrapped; the paper cites its reference 7 and says only that bootstrapping was used.
  - Open, not settled - table2-breakfast-energy-higher, the Results sentence both states a group difference and lists group among the absent effects; Table 2 supports the difference, which the criterion follows.
  - Open, not settled - ws-group-day8-equivalent-decline, the Discussion's "equivalent decline" conflicts with the Results, where liking changed less than wanting in each group on each day, and no test is printed; the claim keeps the literal sense.
  - Open, not settled - appetitive-control-score, the order of subtraction in the text gives the opposite sign to the printed means; both directions stay as readings.
  - Open, not settled - energy-covariate-enlarges-effects, which day's energy intake was the covariate, which analyses were repeated and the effect sizes are not printed.
  - Open, not settled - mood-arousal-no-group-differences, anthropometrics-stable-across-days and memory-and-craving-questionnaires-same, the paper names no test for these absences; the tests are read from the list in the Method, Analysis.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/stevenson-2020.yaml paper/10.1098-rsos.191338.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/stevenson-2020.yaml'))
print(all(isinstance(c,str) for c in d['checks'][0]['changes']),len(d['claims']))
E
git diff --stat; grep -n -i -w rather claims/stevenson-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `stevenson-2020` is **ready for an attempt** (`ready: true`). I made five small corrections and changed no claim ids.

**Checker:** `claims/stevenson-2020.yaml: 38 claims, 36 quotes, 47 statistical values, 0 problems` (same result before and after my edits).

**Changes, by claim**
- `table3-hvlt-scores`: the tolerance for Day 8 trial 2, WS-diet group, goes from 0.5 to 0.6. That is the larger half of the printed CI (8.9, 8.4 to 9.5).
- `table2-breakfast-evaluations-same`: the statement said the ratings were "generally high". It now says what the paper says, that participants found breakfast generally pleasant and filling.
- `fig1ef-wanting-liking-interaction`: the statement now refers to the difference between the changes in wanting and liking across breakfast, which is the paper's measure.
- `table3-hvlt-day8-retention`: the retention formulas and bootstrap interval methods are not in the paper. They are now labelled as the reader's standard choices.
- `correlations-differ-between-groups`: the two Z-test forms are now labelled the same way. From the printed correlations, form (a) gives 2.42 and form (b) gives 2.35, which is the printed Z.

Every main finding has a claim, and no claim comes from outside this paper.

**Still open (recorded under `checks`)**
- **HVLT retention:** the paper does not say how it was computed or what was bootstrapped.
- **Breakfast energy:** one Results sentence both states and denies a group difference. The criterion follows Table 2, which supports the difference.
- **"Equivalent decline" on Day 8:** this Discussion statement conflicts with the Results, and the paper prints no test for it.
- **Appetitive control score:** the order of subtraction in the text gives the opposite sign to the printed means, so both directions stay as readings.
- **Energy covariate:** the paper does not say which day's intake was used or which analyses were repeated, and it prints no effect sizes.
- **Unnamed tests:** the paper names no test for the reported absence of effects in mood, anthropometrics, and the memory and craving questionnaires. The criteria use tests from the paper's Analysis section.

I did not open the dataset's data, and nothing was committed or pushed. The figures were not checked, because no PDF was supplied; no claim rests on a value read from one.

## End of run

10 turns, 2 minutes, $0.84 at API prices, result: success.
