# schoppik-2017 · claims-check · run 52063684031

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; wc paper/*.txt claims/schoppik-2017.yaml; for t in paper/*.txt; do echo "== $t"; python tools/claims_check.py claims/schoppik-2017.yaml $t; done; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/schoppik-2017.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Schoppik et al. (2017), Journal of Neuroscience, doi:10.1523/jneurosci.1711-17.2017.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
3	# 2026-12-27, protocol as stated in docs/protocol.md.
4	#
5	# Text read: the full text in PubMed Central as served by Europe PMC (PMC5700419, open access
6	# JATS, flattened to paper/10.1523-jneurosci.1711-17.2017.txt): main text, Methods and figure
7	# legends. The supplement is six movies (Figures 2-1, 2-2, 7-1, 7-2, 9-1, 9-2); their legends are
8	# in the text and were read, the movies were not seen. No PDF was supplied, so the figures were
9	# not seen, only their legends and the Results sentences that cite them.
10	#
11	# Code: the paper links none. It names "custom MATLAB scripts" for the behavior and LabView
12	# software for the eye tracking, and gives no address for either, or for the model.
13	#
14	# Data the paper used. Larval zebrafish, 2 to 11 days post fertilization (dpf).
15	# - Anatomy (Figs 1 to 4). Confocal stacks of Tg(-6.7FRhcrtR:gal4VP16) fish on Tg(isl1:GFP); 27
16	#   singly labeled, traced vestibular neurons (5 to 7 dpf); 20 electroporated wild-type fish with
17	#   singly labeled neurons; one fish with two neurons traced at 5 and 11 dpf; synaptophysin puncta.
18	# - Tilts and lesions (Fig 5). Torsional angle of the left eye at 200 Hz, in the dark, with
19	#   platform velocity and acceleration. 10 cycles of 10 degree steps, 0 to -60, -60 to 60 and back
20	#   to 0 degrees (positive is nose-down), peak velocity 35 degrees/s, 5 s between steps. Laser
[... 587 more lines not kept]
```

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

**Agent calls Bash**

```bash
sed -n 1,125p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 126,252p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/schoppik-2017.yaml; grep -n -A12 "^checks" claims/yang-2025.yaml claims/chen-2017.yaml claims/sohn-2019.yaml | head -60; cat tools/claims_check.py | head -80
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/jneurosci.1711-17.2017
title: Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools
datasets:
- archive: zenodo
  id: '3372782'
  relation: primary
claims/yang-2025.yaml:489:checks:
claims/yang-2025.yaml-490-- date: 2026-11-09
claims/yang-2025.yaml-491-  kind: agent
claims/yang-2025.yaml-492-  model: claude-opus-5-5
claims/yang-2025.yaml-493-  ready: true
claims/yang-2025.yaml-494-  changes:
claims/yang-2025.yaml-495-  - fig2-r1-target-shifts, removed the expected seizure count (34, tolerance 0); the claim does not
claims/yang-2025.yaml-496-    rest on it and the criterion already says a different count does not decide it. The count (9,
claims/yang-2025.yaml-497-    9, 7, 9 in Figure 2A) stays in the criterion.
claims/yang-2025.yaml-498-  - fig3a-per-rat-site-differences, statistics about now says the p bound comes from the pairwise
claims/yang-2025.yaml-499-    marks of Figure 3A; the paper prints no omnibus Kruskal-Wallis p per rat.
claims/yang-2025.yaml-500-  - fig3b-same-site-target-vs-nontarget, criterion no longer says Methods G gives Mann-Whitney for
[... 95 more lines not kept]
```

**Agent**

Read the text in full.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1711-17.2017.txt",
 "limit": 160,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 161,190p paper/*.txt; echo; sed -n 191,252p paper/*.txt | cut -c1-120 | head -40; python -c "
import math
for tau in (1.5,1500):
  print(tau,[sum(math.exp(-k/tau) for k in range(n)) for n in (2,3,4,5)])
"; python - <<'E'
from itertools import product
from collections import Counter
c=Counter()
for s in product([0,1],repeat=5): c[sum(r for r,x in zip(range(1,6),s) if x)]+=1
print([(w,min(1,2*sum(c[k] for k in range(w+1))/32)) for w in range(8)], 2/2**14, 2/252)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A2 "To confirm these results, we chemo" paper/*.txt; grep -n -A22 "^## Discussion" paper/*.txt; tail -12 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/schoppik-2017.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r('''#   rank test on per-trial''','''#   rank test on per-trial''')
r('''#   from zero (main reading); (b) the rank sum test of the after values against the before values.
''','''#   from zero (main reading); (b) the rank sum test of the after values against the before values.
# - LIGHT-POOL, how a fish's trials become one peak rotation. Readings (a) the peak of the fish's mean
#   trace over trials, as a fish's response to a step is the mean over its repeats and Figure 7C
#   shows the average response of each fish (main reading); (b) the median over trials of each
#   trial's peak. It applies wherever a criterion takes a fish's peak rotation.
''')
r('''#   steps of the model, unsmoothed; (b) both in 10 ms bins, a stated choice. No smoothing is given.
''','''#   steps of the model, unsmoothed; (b) both in 10 ms bins, a stated choice. No smoothing is given.
#   The coefficient of determination is taken as the squared linear correlation of the two, as the
#   Results (A simple model, paragraph 1) call the measure "the correlation between vestibular input
#   and motoneuron output" and the two have different scales.
# - MODEL-WINDOW, the samples encoding fidelity is computed on. The Methods give a window, where the
#   rate function is positive, for output strength only. Readings (a) the same window (main reading);
#   (b) the whole simulated time, with time at zero velocity before and after the step, whose length
#   is not given and is a stated choice.
''')
r('''    in fig5c-facial-lesion-gain, and the number is reported without deciding the outcome. The
    smallest p-value the test can give with 5 fish is 0.0625, which the notes say.
''','''    in fig5c-facial-lesion-gain, and the number is reported without deciding the outcome. The printed
    0.44 is a value the two-sided exact test can give with 5 fish (0.4375). The smallest it can give
    is 0.0625, which the notes say.
''')
r('''  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 2
  quote: produced''','''  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 2 (the text cites
    Figure 5C, whose legend names the gain only)
  quote: produced''')
r('''    but a median is outside. The other''','''    but a median is outside; not reproduced when the test finds a difference. The other''')
r('''Reproduced when the
    fish's median peak is eyes-down''','''Reproduced when the
    fish's peak (LIGHT-POOL) is eyes-down''')
r('''    applied to the longest flash, 100 ms. Reproduced when none of the 3 fish responds; not reproduced
    when any does. The''','''    applied to the longest flash, 100 ms. The paper names no test for these siblings and no duration
    at which they were judged, so the 100 ms flash, the longest, is an assumption, and the same test
    at every other duration is shown as a variant. Reproduced when none of the 3 fish responds; not
    reproduced when any does. The''')
r('''    pan-neuronal fish against the fish of Figure 7B before the lesion (n = 10), by the Methods' rank
    sum test between groups. Reproduced''','''    pan-neuronal fish against fish with expression in the labeled vestibular neurons, by the Methods'
    rank sum test between groups. The paper does not say which of the latter it compares with.
    Readings (a) the fish of Figure 7B before the lesion (n = 10), shown as traces for the same flash
    as Figure 7C (main reading); (b) the ChR2+ fish of Figure 7A (n = 10) at 100 ms. Reproduced''')
r('''variance in the input rate function than smaller ones, by an amount that varies with the number of
    inputs.''','''variance in the input rate function than smaller ones, and the variance explained varies with the
    number of inputs per motoneuron.''')
r('''    ordering is the same for a positive R. Run under all four model readings, MODEL-FIT included.''','''    ordering is the same for a positive R. Run under the readings of all five model details,
    MODEL-FIT and MODEL-WINDOW included.''')
r('''only one does. The
    window is where the original rate function is positive, as in the Methods.''','''only one does. The
    window follows MODEL-WINDOW, with "positive" taken from the rate function before basal activity is
    added, since with it the rate is positive throughout.''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - fig8d-larger-population-encodes-better, the statement said the advantage of larger populations
    varies with the number of inputs; the paper says performance does ("performance varied with the
    precise number of presynaptic inputs"), so the statement now says that.
  - fig8d-larger-population-encodes-better and text-basal-activity-keeps-advantage, the window for the
    variance explained was attributed to the Methods, which give one for output strength only. It is
    now named as open (MODEL-WINDOW, opening comment), with two readings.
  - Opening comment, MODEL-FIT, now says how the coefficient of determination is taken (squared linear
    correlation), from the Results' own description of the measure as a correlation.
  - Opening comment, LIGHT-POOL added. The paper does not say whether a fish's peak rotation is the
    peak of its mean trace or a summary of single-trial peaks, and the file did not name this as open.
    fig7a-activation-eyes-down said "median peak" as if it were settled and now points to the label.
  - fig7a-controls-no-response, the criterion used the 100 ms flash without saying that the paper names
    neither a test nor a duration for the siblings; it now says so and shows the other durations as
    variants.
  - text-panneuronal-smaller, the comparison group was given as the fish of Figure 7B; the Discussion
    does not say which fish are meant, so the fish of Figure 7A are added as a second reading.
  - text-postlesion-up-down-equal, the criterion lacked the outcome when the test finds a difference;
    added as not reproduced, as the protocol has it for a claim of absence.
  - fig5c-facial-lesion-range, source now says that the text cites Figure 5C while its legend names gain
    only; the criterion now notes that 0.44 is a value the exact test can give with 5 fish.
  - Not settled, the p = 0.41 of fig5c-facial-lesion-gain cannot come from an exact signed rank test on
    5 fish, and the paper does not say what the test ran on or the sign of the 38.5% and 31% changes.
  - Not settled, the peak response of 45 degrees/s in fig7a-scales-with-duration is printed as a
    velocity where the Methods and the Figure 7A legend measure a rotation; both readings stay.
  - Not settled, the model's time constant (1.5 s as printed) and threshold rule conflict with the
    Methods' own example of four spikes in 4 ms; the readings in the opening comment stay.
  - Not settled, the figures and movies were not seen, as only the text was supplied, so values and
    details shown only in them were not checked.
  - No claim added. That the somata of neurons projecting only to nIII are intermingled with the others
    (Results, first section, paragraph 6) is a passing observation without a number or figure and has
    no claim.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/schoppik-2017.yaml paper/*.txt; grep -nE "—|\brather\b" claims/schoppik-2017.yaml; awk 'length>104' claims/schoppik-2017.yaml; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/schoppik-2017.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),len(d['claims']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/schoppik-2017.yaml: 32 claims, 32 quotes, 7 statistical values, 0 problems`, both before and after my edits.

**Ready for an attempt: yes.** Statements, quotes, sources, statistics and expected values match the paper, apart from the fixes below. No claim ids changed and nothing was committed.

**Changes, by claim**
- **`fig8d-larger-population-encodes-better`**:
  - The statement said the advantage of larger populations varies with the number of inputs. The paper says performance does, so I corrected it.
  - The time window for the variance explained is not given in the paper, so it is now named as open (`MODEL-WINDOW`, two readings).
  - The coefficient of determination is now defined as the squared linear correlation, because the Results call the measure a correlation.
- **`text-basal-activity-keeps-advantage`**: it credited that window to the Methods, which give one for output strength only. It now follows `MODEL-WINDOW`.
- **Opening comment and `fig7a-activation-eyes-down`**: how a fish's trials become one peak rotation was open but not named. I added `LIGHT-POOL` with two readings.
- **`fig7a-controls-no-response`**: it now says that the paper names no test or flash duration for the siblings. The 100 ms flash is marked as an assumption, with the other durations as variants.
- **`text-panneuronal-smaller`**: the paper does not say which fish are compared, so the Figure 7A fish are added as a second reading.
- **`text-postlesion-up-down-equal`**: I added the missing "not reproduced" outcome.
- **`fig5c-facial-lesion-range`**:
  - The source now notes that the text cites Figure 5C, whose legend names gain only.
  - The criterion notes that the printed p = 0.44 is possible with 5 fish.

**Still open**
- **Facial lesion gain:** p = 0.41 cannot come from an exact signed rank test on 5 fish. The signs of the 38.5% and 31% changes are not stated either.
- **Peak light response:** 45°/s is printed as a velocity, but the Methods and the legend measure a rotation.
- **Model:** the printed time constant (1.5 s) and threshold rule conflict with the Methods' own four-spike example.
- **Figures and movies:** only the text was supplied, so anything shown only in them was not checked.
- **Finding without a claim:** the paper mentions in passing that the somata of the two neuron types are intermingled. I left it out because it has no number or figure.

The first three are covered by readings or notes in the file. All five are recorded in the `checks` entry.

## End of run

11 turns, 2 minutes, $1.11 at API prices, result: success.
