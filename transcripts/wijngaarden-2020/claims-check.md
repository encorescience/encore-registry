# wijngaarden-2020 · claims-check · run 51857946629

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/wijngaarden-2020.yaml; python tools/claims_check.py claims/wijngaarden-2020.yaml paper/*.txt; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/wijngaarden-2020.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for van Wijngaarden, Babl & Ito (2020), "Entorhinal-retrosplenial circuits for
2	# allocentric-egocentric transformation of boundary coding", eLife 9:e59816.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-25, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, full text from PubMed Central (JATS XML, PMC7609058), with
8	# the Methods and the legends of all figure supplements. The images of the figures were not
9	# available (no PDF was supplied), so numbers printed only inside a figure (the Venn counts of
10	# Figure 1, figure supplement 2C and the proportions of Figure 6B, for example) were not read.
11	#
12	# Dataset: the paper names one deposit for its raw data, Dryad doi:10.5061/dryad.8cz8w9gnj. Its
13	# title and its description on the archive (abstract, methods and usage notes, which name the
14	# deposited variables) were read; no data file was opened or listed. The criteria below follow
15	# the paper and were not fitted to that description.
16	#
17	# Code: the paper links no analysis code of its own. It links two tools. KiloSort is the spike
18	# sorter. EMDeBruijn (github.com/dkoslicki/EMDeBruijn, commit c745c94) is the wrapper of the
19	# FastEMD code used for the Earth Mover's Distance; RunEMDeBruijn.m and the FastEMD README, help
20	# text and first demo were read. They take the ground distance matrix as an input, so they do not
[... 2149 more lines not kept]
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
 "file_path": "paper/10.7554-elife.59816.txt",
 "offset": 1,
 "limit": 150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.59816.txt",
 "offset": 151,
 "limit": 188,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); grep -n -A25 "^checks:" $f
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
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
437-  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no c
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in RunEMDeBruijn.m README.md; do echo "== $f"; curl -sSL -m 40 https://raw.githubusercontent.com/dkoslicki/EMDeBruijn/c745c94/$f | head -60; done
curl -sS -m 40 "https://api.github.com/repos/dkoslicki/EMDeBruijn/git/trees/c745c94?recursive=1" | grep '"path"' | head -60
python3 - <<'E'
from math import sqrt
def z2(a,n,b,m):
    p=(a+b)/(n+m); return (a/n-b/m)/sqrt(p*(1-p)*(1/n+1/m))
print(z2(29,276,23,285), z2(10,49,7,49), z2(6,21,5,21))
print("one-sample 7 vs 10/49",3/sqrt(49*10/49*39/49),"n=8 max z",18/sqrt(8*9*17/24))
for n in (485,5415): print(n,.037*sqrt((n-2)/(1-.037**2)))
E
cd - >/dev/null; grep -nP "\x{2014}|\brather\b" claims/wijngaarden-2020.yaml; grep -n "depends_on\|allowed\|def " tools/claims_check.py | head -40
```

Result: the fetched text is not kept.

**Agent**

The arithmetic holds up, and the linked wrapper matches the header's description. Now I'll apply the corrections.

**Agent calls Bash**

```bash
curl -sSL -m 40 https://raw.githubusercontent.com/dkoslicki/EMDeBruijn/c745c94/FastEMD/emd_hat_gd_metric_mex.m | head -50
cat > $TMPDIR/fix.py <<'E'
import re
p='claims/wijngaarden-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#   its cue lights, whisker trimming, a novel arena and room, and arenas of other shapes.
""","""#   its cue lights, whisker trimming, a novel arena and room, and arenas of other shapes. The
#   laser was on for a middle session of 5 min in the opsin experiments (Methods, Behavioral
#   methods). The laser controls ran as OFF1, ON1, ON2, OFF2, and the DREADDs experiments as one
#   session before the agonist and one at least 30 min after it.
""")
r("""    panel A, which could not be read here.
""","""    panel A, which could not be read here. The legend's words are "no major difference", so an
    outcome that rests on this test rests on an assumption.
""")
r("""    readings are (a) a line of bins with the value 1, like the outer ring, before smoothing; and
    (b) the bins next to the wall on both sides with the value 1.
""","""    readings are (a) a line of bins with the value 1, like the outer ring, before smoothing; and
    (b) the bins next to the wall on both sides with the value 1. The printed signs of z do not
    follow the medians (W1 and W2 both fall, with z of -3.89 and 2.59), so the direction is judged
    on the medians and the sign of z is not to be matched.
""")
r("""    Reproduced when A to B1 differs from zero, A to A' and B1 to B2 do not, and the two medians are
    within tolerance; partially reproduced when the tests hold and a median is outside, or when A
    to B1 shifts but another session pair does too.""","""    Reproduced when A to B1 differs from zero, A to B1 rotated back differs from zero too (the
    shift is less than the full rotation), A to A' and B1 to B2 do not, and the two medians are
    within tolerance; partially reproduced when A to B1 differs from zero but another part does not
    hold.""")
r("""    Spatially stable cells have a spatial correlation (A with A') above the 99th percentile of a
    distribution made with time-shifted spikes and are not border cells (Results, same paragraph;
    Figure 4H legend).""","""    Spatially stable cells have a spatial correlation above the 99th percentile of a distribution
    made with time-shifted spikes and are not border cells (Results, same paragraph; Figure 4H
    legend). The paper does not name the sessions of that correlation here; A with A' is taken,
    after the same class of cells in Figure 5, figure supplement 3C, which uses the two laser-off
    sessions.""")
r("""    test" in figs3-1b-whisker-trimming-proportion. On the counts printed here that form gives z =
    0.80, not 1.05, so the statistic itself is not to be matched; a binomial test of one count
    against the other proportion is shown as a variant.""","""    test" in figs3-1b-whisker-trimming-proportion. On the counts printed here that form gives z =
    0.80, not 1.05, so the statistic itself is not to be matched; a one-sample binomial z test of 7
    of 49 against the proportion 10/49, which gives 1.06 on the printed counts, is shown as a
    variant.""")
r("""    partially reproduced when it is beyond 30 cm in one range only.
""","""    partially reproduced when it is in the three ranges up to 30 cm and in only one of the two
    ranges beyond.
""")
r("  - about: change of moving direction around spikes\n","  - about: change of moving direction around spikes (test and p from the key of the Figure 6 legend, which names no panel)\n")
r("""    motion (Methods, Self-motion maps); the paper states no span or correction for this panel, so
    the lags that pass and the size of the average are reported.
""","""    motion (Methods, Self-motion maps); the paper states no span or correction for this panel, so
    the lags that pass and the size of the average are reported, and an outcome rests on the span
    as an assumption.
""")
# new claims
r("""# ---------------------------------------------------------------- Figure 4: egocentric tuning
""","""- id: figs3-1i-s1-correlation-drops-with-object
  statement: >-
    In S1 border cells, spatial correlations between regular and object sessions fall in the inner
    area of the rate map, where the object is.
  source: Figure 3, figure supplement 1I
  quote: >-
    Spatial correlations between rate maps of regular and object sessions decreased significantly
    when comparing the inner area of the rate map, consistent with the formation of firing fields
    around the object
  criterion: >-
    The inner area is the map without its outer ring of four rows, as in
    fig2i-correlation-kept-with-object (Figure 2I legend). Reproduced when Reg-Object is below
    Reg-Reg there by a two-sided Wilcoxon signed-rank test (the test the legend of the supplement
    names) at alpha = 0.017, the level the paper uses for the same comparisons in RSC; partially
    reproduced when it is below at p < 0.05 only. The text prints no medians, z or p for this
    panel. Open: the Reg-Object value, read as (a) the mean over the regular and object pairs, or
    (b) R1 with O1. The outer ring is reported beside it.
  depends_on:
  - figs3-1g-s1-border-cells

# ---------------------------------------------------------------- Figure 4: egocentric tuning
""")
r("- id: fig6b-directional-tuning-types\n","""- id: figs6-1e-distance-tuning-similar
  statement: >-
    RSC and MEC border cells have similar distributions of preferred distance to the wall.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2; Figure 4J; Figure 6, figure supplement 1E
  quote: >-
    but both populations had a similar distribution of peak distance tuning
  criterion: >-
    A claim of absence for which the paper names no test. Preferred distance is that of the bin of
    maximal rate in the boundary rate map (4 cm by 20 degree bins; Methods, Border rate maps), for
    RSC border cells and MEC border cells (Methods, MEC border cells). The paper's test for RSC
    against MEC in the same figure supplement is the two-sided Wilcoxon rank-sum test. Reproduced
    when it gives p of 0.05 or more, not reproduced when p < 0.05. The medians, the main peaks and
    both distributions are given either way. That test is a reading of the paper, not its
    statement, so an outcome rests on an assumption.
  depends_on:
  - fig1e-border-cell-fraction
- id: fig6b-directional-tuning-types
""")
B='fig1e-border-cell-fraction';N='fig1e-null-cutoff';E_='figs4-1a-egocentric-fraction'
dep={B:N}
for i in """figs1-4g-novel-arena figs1-4ac-arena-shapes fig2c-new-field-at-wall fig2d-correlation-drops-with-wall
fig2e-boundary-emd-rises-with-wall fig2e-wall-emd-falls-with-wall fig2h-no-field-at-object fig2j-boundary-emd-rises-with-object
fig2j-object-emd-unchanged fig2i-correlation-kept-with-object fig3d-emd-unchanged-in-dark fig3c-correlation-kept-in-dark
fig3g-majority-unaffected-by-drop-edge fig4h-spatial-cells-rotate""".split(): dep[i]=B
for i in """figs3-1b-whisker-trimming-proportion figs3-1g-s1-border-cells figs4-1c-template-range fig5d-mec-inhibition-raises-emd
fig5o-axon-terminal-inhibition fig5o-cell-body-inhibition figs5-4d-laser-control-emd figs5-3c-spatial-cells-disrupted""".split(): dep[i]=N
dep['figs3-1c-whisker-trimming-rate']='figs3-1b-whisker-trimming-proportion'
for i in "fig4g-border-cells-keep-direction figs3-1-trimming-direction-tuning fig3-darkness-direction-tuning".split(): dep[i]=E_
for i,d in dep.items():
    m=re.search(r"- id: "+re.escape(i)+r"\n(?:(?:  .*)\n)+",s); b=m.group(0)
    assert "depends_on" not in b,i
    s=s[:m.end()]+f"  depends_on:\n  - {d}\n"+s[m.end():]
s=s.rstrip("\n")+"""

checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added the 5 min laser session, the OFF1, ON1, ON2, OFF2 order of the laser controls and the before and after design of the DREADDs experiments (Methods, Behavioral methods; Results on the laser controls), which the list of designs left out.
  - figs1-3ab-waveforms-and-layers. The criterion now says that its test is an assumption, since the legend says "no major difference" and names no test.
  - fig2e-wall-emd-falls-with-wall. Added that the printed signs of z do not follow the medians (W1 and W2 both fall, with z of -3.89 and 2.59), so the direction is judged on the medians.
  - fig4g-head-direction-cells-rotate. The statement says the shift is less than the full rotation, but the criterion did not use the paper's test of it. Added that A to B1 rotated back must differ from zero (paper p = 0.002), and made the partial outcome cover every other part.
  - fig4h-spatial-cells-rotate. The selection on the correlation of A with A' was cited to the Results and the legend, which name no sessions. Now given as a reading, after Figure 5, figure supplement 3C.
  - figs3-1-trimming-direction-tuning. The variant is now specified as 7 of 49 against 10/49, since that one-sample form gives 1.06 on the printed counts, close to the paper's 1.05.
  - fig6c-mec-decodes-far-distances. The partial outcome did not say what must hold up to 30 cm. It now asks for all three nearer ranges.
  - fig6h-rsc-precedes-ipsilateral-turns. The recorded p < 0.05 and t-test come from the key of the Figure 6 legend, which names no panel. The entry now says so.
  - fig6i-mec-not-locked-to-turns. The 1 s span is not in the paper for this panel, so an outcome is now marked as resting on it as an assumption.
  - figs3-1i-s1-correlation-drops-with-object. Added. The legend reports this result and no claim covered it.
  - figs6-1e-distance-tuning-similar. Added. The Results state that RSC and MEC border cells have a similar distribution of peak distance tuning and no claim covered it.
  - depends_on. Added to 27 claims that select cells or use a cut-off set by another claim and did not list it. Claims on the DREADDs, optogenetic, laser control, S1 and whisker trimming cells point to fig1e-null-cutoff, since they apply the cut-off to their own sessions.
  - Checker. The two values it did not find, 9.0e-8 (fig2e-boundary-emd-rises-with-wall) and 4.0e-5 (fig5o-cell-body-inhibition), were read in the Results as 9.0 x 10^-8 and 4.0 x 10^-5. No change.
  - Open. The ground distance of the EMD and its scaling to 0 to 1 are in neither the paper nor the linked wrapper, which loads a distance matrix for k-mers. Every EMD claim rests on the readings in fig1e-null-cutoff.
  - Open. The figures were not available, so numbers printed only in them (Figure 1, figure supplement 2C; Figure 6B) and the panels that carry the stars of the Figure 6 legend could not be read.
  - Open. The paper prints the same z = 1.16 and p = 0.25 for the last comparison of Reg-Object in the outer rows and in the inner area (fig2i-correlation-kept-with-object), and calls it a comparison "with R-O". One of the two may be a copying error. Recorded as printed.
  - Open. The bounds for "a small fraction", "nearly all", "a high degree", "substantial" and "most" are readings, as the criteria say. The paper gives no numbers.
  - Left out. The whisker responses of S1 cells under anaesthesia (Figure 3, figure supplement 1F) check the placement of the probe and have no claim.
"""
open(p,'w').write(s); print(len(dep))
E
python3 $TMPDIR/fix.py && python tools/claims_check.py claims/wijngaarden-2020.yaml paper/*.txt; git status --short; grep -nP "\x{2014}|\brather\b" claims/wijngaarden-2020.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/wijngaarden-2020.yaml'));ids={c['id'] for c in d['claims']}
print(len(ids),[x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids],all(isinstance(x,str) for x in d['checks'][0]['changes']))"
```

Result: the fetched text is not kept.

**Agent**

The claims file for `wijngaarden-2020` is **ready for an attempt**. I corrected it against the paper and added the `checks` entry with `ready: true`.

**Checker result:** `claims/wijngaarden-2020.yaml: 71 claims, 71 quotes, 99 statistical values, 2 problems`

The two problems are p-values the checker could not match: 9.0e-8 (`fig2e-boundary-emd-rises-with-wall`) and 4.0e-5 (`fig5o-cell-body-inhibition`). Both are in the Results, printed as 9.0 × 10⁻⁸ and 4.0 × 10⁻⁵, so neither needed a change. No existing statement, quote, expected value or claim id was changed.

**Changes, by claim**
- **Header:** added the 5 min laser session, the session order of the laser controls, and the before and after design of the DREADDs experiments.
- **`figs1-3ab`:** its test is now marked as an assumption, because the legend names none.
- **`fig2e-wall-emd-falls-with-wall`:** the printed signs of z do not follow the medians, so direction is judged on the medians.
- **`fig4g-head-direction-cells-rotate`:** the criterion now includes the paper's test that the shift is less than the full rotation.
- **`fig4h-spatial-cells-rotate`:** the sessions used to select cells were cited to passages that do not name them. The choice is now given as a reading.
- **`figs3-1-trimming-direction-tuning`:** the binomial variant is now specified. It gives z = 1.06 on the printed counts, against the paper's 1.05.
- **`fig6c-mec-decodes-far-distances`:** the partial outcome is now unambiguous.
- **`fig6h-rsc-precedes-ipsilateral-turns`:** the p-value and test come from the Figure 6 legend's key, which names no panel. The entry now says so.
- **`fig6i-mec-not-locked-to-turns`:** the 1 s span is now marked as an assumption.
- **New claims:**
  - `figs3-1i-s1-correlation-drops-with-object`
  - `figs6-1e-distance-tuning-similar`
- **`depends_on`:** added to 27 claims that use another claim's cells or cut-off.

**What remains open**
- **EMD ground distance:** neither the paper nor the linked code gives the ground distance or its scaling. Every EMD claim rests on the readings listed in `fig1e-null-cutoff`.
- **Figures not available:** numbers printed only in a figure could not be read (Figure 1, supplement 2C; Figure 6B), nor could the panels carrying the Figure 6 stars.
- **Possible copying error in the paper:** the same z = 1.16, p = 0.25 is printed for both areas in Figure 2I. It is recorded as printed.
- **Wording without numbers:** the bounds for "a small fraction", "nearly all" and similar phrases are readings, and the criteria say so.
- **Left without a claim:** the whisker responses of S1 cells under anaesthesia, which only check probe placement.

## End of run

9 turns, 3 minutes, $1.68 at API prices, result: success.
