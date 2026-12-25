# azimi-2020 · claims-check · run 51177368276

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*; grep -n -A60 -i "reader" docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/azimi-2020.yaml"
}
```

```
1	# Claims for Azimi, Barzan, Spoida, Surdin, Wollenweber, Mark, Herlitze & Jancke (2020), eLife,
2	# "Separable gain control of ongoing and evoked activity in the visual cortex by serotonergic
3	# input", on Dryad 931zcrjgk.
4	# Text read: the open access full text of the eLife article (PMC7138610, JATS as served by Europe
5	# PMC), with Results, Materials and methods and the legends of all figure supplements. The stored
6	# text drops the equations and has no figures, so Equations 1 to 7 were read from the same article's
7	# XML at Europe PMC and Figures 3 to 9 with their supplements from the images eLife publishes. The
8	# only supplementary file is the transparent reporting form, which was not read. The paper links no
9	# analysis code ("custom-written scripts in MATLAB"), so no code was read.
10	#
11	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
12	# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title and
13	# abstract on Dryad repeat the paper's, and the paper calls it the source data for Figures 3 to 9.
14	#
15	# The data the paper used. Adult ePet-Cre mice with ChR2 in serotonergic neurons of the dorsal raphe
16	# nucleus (DRN) and RCaMP in visual cortex.
17	#   Imaging, stimulus train: 8 anesthetized mice, 25 to 50 trials, 100 Hz frames, 30 s per condition.
18	#     Four conditions, V (10 gratings of 200 ms every 3 s), S (gray screen), Vph and Sph (the same
19	#     with 16 s of DRN photostimulation, from 2.5 s after recording onset).
20	#   MUA, stimulus train: 9 mice, 25 recordings, 104 multi-units, 10 to 20 trials, the same conditions.
[... 1069 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/azimi-2020.yaml paper/10.7554-elife.53552.txt; ls paper; sed -n 145,174p docs/protocol.md; head -c 48000 paper/10.7554-elife.53552.txt | fold -s -w 400; grep -n -A8 "^checks" claims/adams-2017.yaml claims/bech-2026.yaml | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/10.7554-elife.53552.txt | head -c 45000 | fold -s -w 400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53552.txt",
 "offset": 1,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53552.txt",
 "offset": 131,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" paper/*.txt | cut -c1-150; for f in claims/adams-2017.yaml claims/bech-2026.yaml claims/bellet-2021.yaml; do echo $f; grep -n -A25 "^checks" $f | cut -c1-300; done; ls tools docs papers | head -60; cat papers/datasets/azimi-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53552.txt",
 "offset": 360,
 "limit": 136
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; cd $TMPDIR/x; curl -sL -m 60 -o a.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7138610/fullTextXML"; ls -la; grep -o '<graphic[^>]*href="[^"]*"' a.xml | head -40; python3 -I - <<'E'
import re
s=open('a.xml').read()
for m in re.finditer(r'<disp-formula.*?</disp-formula>',s,re.S):
    print(re.sub(r'\s+',' ',re.sub(r'<(?!/?mml:m(sub|sup|frac))[^>]+>',' ',m.group(0)))[:900]);print('--')
E
curl -sL -m 60 -o /dev/null -w "%{http_code}\n" "https://iiif.elifesciences.org/lax/53552%2Felife-53552-fig5-v2.tif/full/1500,/0/default.jpg"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/x; python3 -I -c "
import re;s=open('a.xml').read()
print([m for m in re.findall(r'<disp-formula.*?</disp-formula>',s,re.S)][5])"
for f in fig3 fig4 fig5 fig6 fig7 fig8 fig9 fig5-figsupp1 fig5-figsupp2 fig5-figsupp3 fig8-figsupp1 fig8-figsupp2 fig9-figsupp1 fig9-figsupp2; do
for u in "https://europepmc.org/articles/PMC7138610/bin/elife-53552-$f.jpg" "https://iiif.elifesciences.org/lax:53552%2Felife-53552-$f-v2.tif/full/1500,/0/default.jpg" "https://iiif.elifesciences.org/lax:53552%2Felife-53552-$f-v1.tif/full/1500,/0/default.jpg"; do
c=$(curl -sL -m 60 -o $f.jpg -w "%{http_code} %{content_type}" "$u"); echo $f $c; case "$c" in "200 image"*) break;; esac; done; done; file *.jpg; pwd
```

```
<disp-formula id="equ6"><label>(6)</label><mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" id="m6" display="block"><mml:mstyle displaystyle="true" scriptlevel="0"><mml:mrow><mml:mrow><mml:mi mathvariant="bold">R</mml:mi></mml:mrow><mml:mo>=</mml:mo><mml:mrow><mml:msub><mml:mi mathvariant="bold">R</mml:mi><mml:mrow><mml:mi mathvariant="bold">m</mml:mi><mml:mi mathvariant="bold">a</mml:mi><mml:mi mathvariant="bold">x</mml:mi></mml:mrow></mml:msub></mml:mrow><mml:mfrac><mml:msup><mml:mi>c</mml:mi><mml:mi>n</mml:mi></mml:msup><mml:mrow><mml:msup><mml:mrow><mml:mo stretchy="false">(</mml:mo><mml:msup><mml:mi>c</mml:mi><mml:mi>n</mml:mi></mml:msup><mml:mo>+</mml:mo><mml:msub><mml:mi>c</mml:mi><mml:mrow><mml:mn>50</mml:mn></mml:mrow></mml:msub></mml:mrow><mml:mi>n</mml:mi></mml:msup><mml:mo stretchy="false">)</mml:mo></mml:mrow></mml:mfrac><mml:mo>+</mml:mo><mml:mrow><mml:msub><mml:mi mathvariant="bold">R</mml:mi><mml:mn mathvariant="bold">0</mml:mn></mml:msub></mml:mrow></mml:mrow></mml:mstyle></mml:math></disp-formula>
fig3 403 text/html; charset=UTF-8
fig3 404 text/plain;charset=utf-8
fig3 200 image/jpeg
fig4 403 text/html; charset=UTF-8
fig4 404 text/plain;charset=utf-8
fig4 200 image/jpeg
fig5 403 text/html; charset=UTF-8
fig5 404 text/plain;charset=utf-8
fig5 200 image/jpeg
fig6 403 text/html; charset=UTF-8
fig6 404 text/plain;charset=utf-8
fig6 200 image/jpeg
fig7 403 text/html; charset=UTF-8
fig7 404 text/plain;charset=utf-8
fig7 200 image/jpeg
fig8 403 text/html; charset=UTF-8
fig8 404 text/plain;charset=utf-8
fig8 200 image/jpeg
fig9 403 text/html; charset=UTF-8
[... 39 more lines not kept]
```

**Agent**

The checker passes with 0 problems, and I have read the full text and the equations. Next I'm comparing the figure-based details (significance marks, windows, bar signs) with the published images.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig4.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig6.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig7.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig8.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig9.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig5-figsupp1.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig5-figsupp2.jpg"
}
```

Result: no output.

## Prompt

[Image: original 1500x2353, displayed at 1275x2000. Multiply coordinates by 1.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig5-figsupp3.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig8-figsupp1.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig8-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig9-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig9-figsupp2.jpg"
}
```

Result: no output.

**Agent**

The figure marks, windows and printed slopes mostly match the file. A few criteria leave out or narrow something the paper shows, so I'm correcting those now.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/azimi-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   Imaging traces: df/f, averaged""","""#   Imaging preprocessing: each pixel divided by its mean over the first 200 ms, the mean blank (S)
#     subtracted and divided by, "in some cases" ICA to remove artifacts, then a spatial Gaussian (20
#     pixels) and a high-pass Butterworth filter (order 4, 33 pixels).
#   Imaging traces: df/f, averaged""")
r("""#     response to the first stimulus in V.
#   Evoked""","""#     response to the first stimulus in V. The evoked component is formed (Vph minus Sph) before that
#     mean is subtracted (MUA Methods).
#   Evoked""")
r("""# Tolerances are the paper's SEM""","""#   Equation 6 is printed with its parenthesis misplaced, as c^n / (c^n + c50)^n. The standard form is
#     used, because the Methods define c50 as the contrast of the half-maximal response.
#   Peaks for the contrast tuning: Methods, "peak maxima of each contrast response (mean over
#     experiments)"; Figure 8 legend, "peak values of traces shown in ai-aiii". Readings are (a) the peak
#     of each animal's trace, averaged, (b) the peak of the mean trace.
# Tolerances are the paper's SEM""")
r("""    Reproduced when, under either, the mean is within tolerance, p < 0.05, and it is more negative than
    the mean over the whole period.""","""    Reproduced when, under either, the mean is within tolerance, p < 0.05, and it is more negative than
    the mean over the whole period by a one-sided paired t test at p < 0.05 (Figure 3Aii).""")
r("""    within tolerance with p < 0.05. Whether the mean trace stays below the S trace to the end of
    photostimulation is reported, for the statement's second part.""","""    within tolerance with p < 0.05. For the statement's second part, two things are reported, whether the
    mean trace stays below the S trace to the end of photostimulation, and the paired t test of this window
    against the early one, which Figure 3Bii marks n.s.""")
r("""    subtracted and divided by the response to the first stimulus in V (MUA Methods), and w1 of 400 ms. The
""","""    subtracted and divided by the response to the first stimulus in V (MUA Methods), and w1 of 400 ms. The
    evoked component is Vph minus Sph taken before that subtraction (MUA Methods). The
""")
r("""    is fitted once with Vph and once with the evoked component. Reproduced when, under either, the slopes
    are""","""    is fitted once with Vph and once with the evoked component. The level of the evoked component is open,
    since panel a draws it at the spontaneous level of the other traces and not near 0. The readings are (i)
    Vph minus Sph, (ii) Vph minus the change of Sph from its mean over the first 1 s, which keeps that level.
    Reproduced when, under a combination of these readings, the slopes are""")
r("""    of Sph with S. Reproduced when no comparison has p < 0.05, not reproduced when any does. With
""","""    of Sph with S, one-sided for suppression, the direction tested in Figure 5 (the other direction is
    shown). Reproduced when no comparison has p < 0.05, not reproduced when any does. With
""")
r("""  statement: With 5-HT2A receptors blocked by MDL, the magnitude of the evoked component no longer differs from
    control, except just after the drug's onset (stimulus 2).""","""  statement: With 5-HT2A receptors blocked by MDL, the magnitudes of the evoked component and of the evoked
    response do not differ significantly from control, except just after the drug's onset (stimulus 2).""")
r("""    The control is S, the matching condition without light. With 4""","""    The control is open (V or S baselines, as in fig5bii-baseline-follows-spontaneous), so the absence must
    hold against both. With 4""")
r("""    fig5cii-magnitude-reduction-ca. One-sided two-sample t test of the 6 MDL animals against the 8 without
    drug. Reproduced when both means are within tolerance and suppression is weaker with MDL at p < 0.05;""","""    fig5cii-magnitude-reduction-ca. One-sided two-sample t test of the 6 MDL animals against the 8 without
    drug, for Vph (the bars Figure 7A compares) and for the evoked component (the text names both bars).
    Reproduced when both means are within tolerance and suppression is weaker with MDL at p < 0.05 for both;""")
r("""    0. Not reproduced when p < 0.05. Otherwise reproduced when the mean is also higher than in the 8 animals
    without drug by a two-sample t test at p < 0.05, and partially reproduced when it is not. Whether the
    mean is within tolerance is reported.""","""    0. Not reproduced when p < 0.05. Otherwise reproduced when the mean is within tolerance and higher than
    in the 8 animals without drug by a one-sided two-sample t test at p < 0.05, and partially reproduced
    when either of these fails.""")
r("""    suppression with MDL is weaker at p < 0.05 or does not differ from 0. Otherwise reproduced when the mean
    is within tolerance, and partially reproduced when it is not.""","""    suppression with MDL is weaker at p < 0.05 or does not differ from 0. Otherwise reproduced when the mean
    is within tolerance, and partially reproduced when it is not. The test for stronger suppression with MDL
    is reported.""")
r("""    animals and fitted with Equation 6, R = Rmax c^n / (c^n + c50^n) + R0 (Methods, Contrast tuning
    function). Reproduced""","""    animals and fitted with Equation 6, R = Rmax c^n / (c^n + c50^n) + R0 (Methods, Contrast tuning
    function; the printed form and the two readings of the peak are in the header). Reproduced""")
r("""    "two-paired" is open, and is read as (a) two-sided paired, (b) one-sided paired, the Methods' default.
    Reproduced when, under a reading, suppression""","""    "two-paired" is open, and is read as (a) two-sided paired, (b) one-sided paired, the Methods' default.
    Reproduced when, under a reading, Vph minus V is below 0 in awake mice at 100, 50 and 25% (one-sided
    one-sample t test, p < 0.05, as Figure 9Bi marks), suppression""")
r("""suppression is weaker awake with p < 0.05 at 100, 50 and 25% and
""","""is weaker awake with p < 0.05 at 100, 50 and 25%, and
""") if 0 else None
r("""Results, The weight of spontaneous activity in response normalization, paragraph 5; Figure
    9Bii""","""Results, The weight of spontaneous activity in response normalization
    differs between awake and anesthetized states, paragraph 5; Figure 9Bii""")
r("""    anesthetized states, paragraph 6
  quote: suppression of the magnitude""","""    anesthetized states, paragraph 6, which cites Figures 8Bi and 9Bi
  quote: suppression of the magnitude""")
r("""    n: 5 animals
  - about: awake against anesthetized
    test: two-sample t test
    p: 0.001""","""    n: 5 animals
  - about: anesthetized against 0 (Figure 9, figure supplement 2 legend)
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 18 animals
  - about: awake against anesthetized
    test: two-sample t test
    p: 0.001""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added the imaging preprocessing (Methods, Data analysis), which the file did not describe.
  - Header, fig5ci-amplitude-reduction-mua. Added that the MUA evoked component is formed before the baseline is subtracted (MUA Methods, last sentence).
  - Header, fig8-contrast-tuning-shifted-down. Equation 6 is misprinted in the paper as c^n / (c^n + c50)^n; the file gave the standard form without saying so. The reason for the standard form is now stated.
  - Header, fig8-contrast-tuning-shifted-down and the claims that use its fits. The peak was fixed as the mean of single-animal peaks. The Methods and the Figure 8 legend also allow the peak of the mean trace, now a named reading.
  - fig3a-spontaneous-ca-early-window. The comparison of the two windows had no test in the criterion; it now uses the paired t test marked in Figure 3Aii.
  - fig3b-spontaneous-mua-sustained. Added the comparison of the two windows, marked n.s. in Figure 3Bii, as a reported result.
  - fig5s2-evoked-divisive. The level of the evoked component was not raised as open. Panel a draws it at the spontaneous level, which a plain Vph minus Sph would not give, and the level can change the fit; two readings are named.
  - fig5s3-sham-no-effect. The direction of the test was missing; it is one-sided for suppression, as in the Figure 5 analysis the legend refers to.
  - fig6b-mdl-magnitude-restored. The statement named only the evoked component while the criterion also tested Vph. Figure 6Bi shows both without marks after stimulus 2, and marks stimulus 2 for Vph only, so the statement now names both.
  - fig6d-way-spontaneous-suppression-abolished. The control was fixed as S, which the paper does not say and the sister claims treat as open; the absence must now hold against V and S.
  - fig7a-mdl-reduces-magnitude-suppression. The criterion did not say which measure is compared between groups; it is now both, as the text names both bars.
  - fig7b-way-abolishes-spontaneous-suppression. The expected mean did not count towards the outcome; it now does, as in fig7b-mdl-leaves-spontaneous-suppression. The two-sample test is stated as one-sided (Statistical analysis).
  - fig7b-mdl-leaves-spontaneous-suppression. Only weaker suppression was tested; the opposite direction is now reported too.
  - fig9-awake-suppression-weaker. The first part of the statement, suppression in awake mice, was not tested; added with the one-sample tests of Figure 9Bi.
  - awake-spontaneous-at-peak-smaller. Added the one-sample test of the anesthetized state (p < 0.001), given in the legend of Figure 9, figure supplement 2.
  - fig9bii-spontaneous-suppressed-both-states, awake-remaining-magnitude-higher. Completed the sources (section title; the figures the text cites).
  - Open. The permutation correction is not described. The absence claims fig5biii-magnitude-equals-component and fig6b-mdl-magnitude-restored rest on the largest-t reading, which is lenient towards absence.
  - Open. For the claims of absence with 4 animals (fig5s3-sham-no-effect, fig6d-way-spontaneous-suppression-abolished) uncorrected p-values decide over many comparisons, so one can fall below 0.05 by chance. No reading of the paper's correction can work with 4 animals.
  - Open. The legend of Figure 9, figure supplement 2 gives p < 0.001 for Sph at the peak under anesthesia to a one-sample test, the Results to a two-sample test. Both are recorded.
  - Open. In Figure 9, figure supplement 2Bi the gray bars seem to follow the sum of the two weights and not g x Eph alone (near 0 at 6%), which fits the reading in fig9s2-low-contrast-weights-anesthetized but is not stated in the paper.
  - Open. Rules that are this file's and not the paper's, each named as such in its criterion, are the factor of a half in fig5s1-mua-baseline-explained and the SEM rule in fig9c-awake-normalization-by-gain. The shares needed for a partial outcome are also this file's.
"""
open(p,'w').write(s)
E
python $TMPDIR/ed.py && grep -n -A9 '"two-paired" is open' claims/azimi-2020.yaml; python tools/claims_check.py claims/azimi-2020.yaml paper/10.7554-elife.53552.txt | head -20
git diff --stat; grep -nE '—|\brather\b' claims/azimi-2020.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/azimi-2020.yaml'));print(len(d['claims']),[c for c in d['checks'][0]['changes'] if not isinstance(c,str)], type(d['checks'][0]['date']))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/azimi-2020.yaml';s=open(p).read()
a="""marks), suppression is weaker awake with p < 0.05 at 100, 50 and 25% and
    p > 0.05"""
assert s.count(a)==1
s=s.replace(a,"""marks), suppression is weaker awake
    with p < 0.05 at 100, 50 and 25% and p > 0.05""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/azimi-2020.yaml paper/10.7554-elife.53552.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/azimi-2020.yaml: 49 claims, 49 quotes, 50 statistical values, 0 problems`

**Verdict:** the file is ready for an attempt (`ready: true`). I checked it against the full text, the article's XML equations and the published images of Figures 3 to 9 with their supplements, except Figure 3, figure supplement 1. I read Figures 1 and 2 from their legends only. I did not look at the dataset's data. The paper's main findings each have a claim, and no claim comes from elsewhere. No claim ids or expected values changed.

## Changes
- **Header:**
  - Added the imaging preprocessing.
  - Added the order of steps for the MUA evoked component, also in `fig5ci-amplitude-reduction-mua`.
  - Noted that Equation 6 is misprinted in the paper and why the standard form is used.
  - Named two readings of the "peak" used in the contrast fits, also in `fig8-contrast-tuning-shifted-down`.
- **`fig3a-spontaneous-ca-early-window`:** the comparison of the two windows now uses the paper's paired t test.
- **`fig3b-spontaneous-mua-sustained`:** the n.s. comparison of windows in Figure 3Bii is now reported.
- **`fig5s2-evoked-divisive`:** the level of the evoked component is now named as open, with two readings.
- **`fig5s3-sham-no-effect`:** the direction of the test is now stated.
- **`fig6b-mdl-magnitude-restored`:** the statement now covers both measures the criterion tests.
- **`fig6d-way-spontaneous-suppression-abolished`:** the control had been fixed as S without support. The absence must now hold against both V and S.
- **`fig7a-mdl-reduces-magnitude-suppression`:** the group comparison must hold for both measures.
- **`fig7b-way-abolishes-spontaneous-suppression`:** the expected mean now counts towards the outcome, and the two-sample test is stated as one-sided.
- **`fig7b-mdl-leaves-spontaneous-suppression`:** the test for stronger suppression is also reported.
- **`fig9-awake-suppression-weaker`:** the criterion now tests that suppression is present in awake mice.
- **`awake-spontaneous-at-peak-smaller`:** added the one-sample test given in the legend.
- **`fig9bii-spontaneous-suppressed-both-states`, `awake-remaining-magnitude-higher`:** sources completed.

## Still open
- The paper does not describe its permutation correction. Two absence claims rest on the largest-t reading, which favours finding no effect.
- The two absence claims with 4 animals use uncorrected p-values over many comparisons, so one could fall below 0.05 by chance.
- For spontaneous activity at the peak under anesthesia, the legend gives p < 0.001 to a one-sample test and the Results to a two-sample test. Both are recorded.
- In Figure 9, figure supplement 2Bi, the gray bars seem to show the sum of the two weights. The paper does not say so.
- The "half" rule in `fig5s1-mua-baseline-explained`, the SEM rule in `fig9c-awake-normalization-by-gain` and the cut-offs for partial outcomes are the file's own, not the paper's.

## End of run

28 turns, 3 minutes, $1.67 at API prices, result: success.
