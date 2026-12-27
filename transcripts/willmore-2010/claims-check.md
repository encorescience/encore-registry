# willmore-2010 · claims-check · run 51799598745

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; cat docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/willmore-2010.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/willmore-2010.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
2	# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
3	# data set v2-1.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as the PubMed Central article page, flattened to text under
8	# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
9	# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
10	# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
11	# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
12	# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
13	# from it.
14	#
15	# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
16	# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
17	# were not read. Every method below comes from the Methods, Results, legends and Table 1.
18	#
19	# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
20	# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, single tungsten
[... 813 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; python tools/claims_check.py claims/willmore-2010.yaml $f 2>&1 | head -60; done; grep -n -i "reader" docs/protocol.md | head -40
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1} /^#+ /&&!/Reader/{if(p&&n++>3)p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 170,200p docs/protocol.md; cat paper/v2-1.data-description.txt | head -90; grep -ln "kind: agent" claims/*.yaml | head -3; f=$(grep -ln "kind: agent" claims/*.yaml | head -1); grep -n -A25 "^checks" $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 27000 paper/10*.txt
```

**Agent calls Bash**

```bash
tail -c +27001 paper/10*.txt | head -c 27000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +54001 paper/10*.txt | head -c 20000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/willmore-2010.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("male Macaca mulatta, single tungsten\n# electrodes.","male Macaca mulatta, tungsten\n# electrodes.")
r("filters, mentioned without a number (Results, Wavelet STRFs, paragraph 3)","filters, mentioned without a number (Results, Wavelet STRFs, paragraph 4)")
r("""and the resampling
#   is not described. (a)""","""and the resampling
#   is not described; the images "were typically shown at 128 x 128 pixels" (Discussion, Natural
#   stimuli). (a)""")
r("""    (3) the quantity, with""","""    and (3) the quantity, with""")
r("""for the logistic model; (4) the validation data, with the
    readings (a) the separate repeated set and (b) the second reserved 10% (Methods, Boosting). P1
    to P5 apply.""","""for the logistic model. The validation data are not open, as the
    paper names the cross-validation set for these numbers; a score on the second reserved 10%
    (Methods, Boosting) is a variant only. P1 to P5 apply.""")
r("""predicted response is typically about 0.3.
""","""predicted response is typically about 0.3,
    which is significant at p < 1e-7.
""")
r("""The validation data have the
    two readings given in strf-prediction-accuracy. Reproduced when one reading is within tolerance.""","""The validation data are read as
    (a) the cross-validation set of 600 images, which the paragraph is about, or (b) the second
    reserved 10%, on which the Methods (Boosting) also measure predictions. Reproduced when one
    reading is within tolerance. The paper names no test for p < 1e-7; the p-value of a Pearson
    correlation of the typical size at the number of validation frames is reported beside this and
    does not decide it.""")
r("""for all neurons and for each area. The validation data have the readings of strf-prediction-accuracy.""","""for all neurons and for each area. The validation data have the readings of prediction-correlation.""")
r("""criterion: Each model is defined in Methods, Alternative STRF models, fit""","""criterion: The rows of Table 1 give nine alternatives, though its legend says "seven other STRF
    models"; all nine are taken. Each is defined in Methods, Alternative STRF models, fit""")
r("""without sizes for the other) and the
    fitting of the logistic slope; the simplest choice is a stated assumption.""","""without sizes for the other), for
    which the simplest choice is a stated assumption, and the details of the threshold, half-squaring,
    logistic and contrast models, with the readings given in table1-output-nonlinearity,
    table1-logistic-threshold and table1-contrast-normalization.""")
r("""    are (a) after, as the Methods name the rectified responses first, and (b) before.""","""    are (a) after, as the Methods name the rectified responses first, and (b) before. Also open are how
    a response is thresholded, with the readings (a) the threshold is subtracted and negative results
    set to zero and (b) responses below the threshold are set to zero and the others kept; and whether
    half-squaring is applied (a) to each filter's output only, giving 729 channels, as the Methods and
    Table 1 name no separate negative part, or (b) to the positive and negative parts apart, giving
    1458.""")
r("""and the model's explainable variance is no more than 10% above that of the rectified BWT in either area
    (the paper's argument is that a threshold effect would make the logistic model predict better);
    partially""","""and the model's explainable variance is within 10% of that of the rectified BWT in both areas ("similar
    predictions"; the 10% is the tolerance of this file, as the paper defines no margin);
    partially""")
r("""    sigmoid with fitted scale and offset.""","""    sigmoid with fitted scale and offset. Whether the wavelets are still rectified is open too. The
    readings are (a) yes, as the Methods change only the regression, and (b) no, as the Results say the
    logistic is used "instead of the half-wave rectified linear output nonlinearity" and Table 1 lists
    only a logistic output nonlinearity.""")
r("""    difference of the median E is smaller than for the rectified BWT; partially reproduced when the tests
    hold but a difference does not decrease, or when one model meets both.""","""    difference of the median E is smaller than for the rectified BWT, and the explainable variance is not
    more than 10% above that of the rectified BWT in either area (the margin of table1-bwt-predicts-best);
    partially reproduced when both tests hold but another part fails, or when one model meets all three.""")
r("""inside the CRF,
    vertical, of medium spatial frequency and phase-invariant, with weak suppression at the orthogonal
    orientation.""","""inside the CRF,
    vertical, of medium spatial frequency and phase-invariant, with weak low-frequency suppression at the
    orthogonal orientation.""")
r("""horizontal orientation and smaller in sum than the excitatory ones.""","""horizontal orientation and smaller in sum than the excitatory ones. The scale and location of the
    suppressive weights are reported and do not decide, as the text puts them at low frequency within
    the CRF and the Figure 5 legend both within and outside the CRF, without a scale.""")
r("""channel and the mean suppression of A1 is largest at 90 degrees; partially reproduced when one part
    holds.""","""channel, and A1 has a median E above 0 and its largest mean suppression at 90 degrees; partially
    reproduced when one of these two parts holds.""")
r("""It compares the
    two example cells of Figure 5, which the text does not identify, so the comparison is read as""","""It compares
    the V1 neuron of Figure 5a with "a typical strongly suppressed V2 neuron (cluster B)", which it does
    not say is the one of Figure 5b. The text identifies neither cell, so the comparison is read as""")
r("""    and the sum over lags.
""","""    and the sum over lags. The definitions of strong and no response are assumptions.
""")
r("""can be judged only if
    the cells can be identified.""","""can be judged only if
    the cells can be identified. The V1 neuron is that of Figure 5a; the paper does not say that the V2
    neuron is that of Figure 5b.""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. "Single tungsten electrodes" is now "tungsten electrodes"; the paper does not say single (Methods, Data collection).
  - Header, findings not made into claims. The Gabor filter remark is in paragraph 4 of Results, Wavelet STRFs, not paragraph 3.
  - Header P1. Added the image size the paper gives, typically 128 x 128 pixels (Discussion, Natural stimuli), which bears on the resampling.
  - strf-prediction-accuracy. The second reserved 10% was offered as a reading of the validation data; the paper names the cross-validation set for the 40% and 30%, so it is now a variant.
  - prediction-correlation. The statement now gives the significance that its quote and statistics hold; the criterion says that the paper names no test for it. The two readings of the validation data are now written here, with their sources.
  - fig8b-no-fit-quality-bias. The readings of the validation data now point to prediction-correlation, where they are defined.
  - table1-bwt-predicts-best. The criterion now notes that the legend says seven models and the rows give nine, as the header promised, and points to the claims that hold the open details of each model.
  - table1-output-nonlinearity. Named two open details that can change the result, how a response is thresholded and whether half-squaring covers one or both signs of the wavelet response.
  - table1-logistic-threshold. The criterion passed a model that predicts far worse, while the statement and the paper say "similar predictions"; it now asks for agreement within 10% both ways. Named as open whether the wavelets stay rectified, on which Methods, Results and Table 1 read differently.
  - table1-contrast-normalization. The statement says predictions do not improve, but the criterion did not test it; added.
  - fig5a-v1-example. Added "low-frequency" to the statement, from the quote; the criterion notes that text and legend differ on where the suppression lies.
  - cluster-a-single-channel. The criterion defined weak suppression (E above 0) but did not use it; it is now part of the test for A1.
  - fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice. The criterion of the first said that Figure 9 compares the two cells of Figure 5; the paper says so only of the V1 cell (Figure 9a is the neuron of Figure 5a). Both now say this, and the first marks its response bounds as assumptions.
  - Open. The displayed equations and the inset of Figure 6 are not in the text and no PDF was supplied, so the formula of E is inferred from the legend and from the form of C.
  - Open. The explainable variance formula is only cited (David and Gallant, 2005), and that paper was not available to this check.
  - Open. The example cells of Figures 5, 9 and 10 are not identified in the text, so claims on them can be judged only as existence or not at all.
  - Open. Several criteria rest on operational readings the paper does not give (fig4-a2-broad-orientation, fig7-excitation-similar, fig6de-no-animal-difference, cluster-a-single-channel, suppression-diverse, fig8a-no-strength-bias, fig8b-no-fit-quality-bias, fig9-suppression-increases-selectivity, fig10-frequency-pooling); each says so.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/willmore-2010.yaml paper/10*.txt; grep -n -i -w rather claims/willmore-2010.yaml; grep -n '—' claims/willmore-2010.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/willmore-2010.yaml'));print(d['checks'][0]['date'],[type(c).__name__ for c in d['checks'][0]['changes']])"; git status --short; git diff | grep '^[-+]' | awk 'length>125' | grep -v '^+  - ' | head
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/willmore-2010.yaml: 33 claims, 33 quotes, 20 statistical values, 0 problems` (rerun after the edits). I compared every claim with the text, and all Table 1 values match.

**The file is ready for an attempt** (`ready: true`). The `checks` entry is added, no claim id changed, and nothing was committed.

## Changes
- **Header:**
  - Removed "single" from the electrode description, which the paper does not say.
  - Corrected the paragraph cited for the Gabor filter remark (4, not 3).
  - Added the paper's typical image size, 128 x 128 pixels, to the resampling detail (P1).
- **strf-prediction-accuracy:** The second reserved 10% is now only a variant. The paper names the cross-validation set for the 40% and 30%.
- **prediction-correlation:** The statement now includes p < 1e-7, with a note that no test is named. The two readings of the validation data are defined here.
- **fig8b-no-fit-quality-bias:** Now points to those two readings.
- **table1-bwt-predicts-best:** Notes that the legend says seven models but the rows give nine. It also points to the claims that hold each model's open details.
- **table1-output-nonlinearity:** Named two missing open details: how the threshold is applied, and whether half-squaring covers one or both signs.
- **table1-logistic-threshold:** "Similar predictions" is now tested in both directions; before, a much worse model would have passed. Whether the wavelets stay rectified is named as open, because the paper's passages differ.
- **table1-contrast-normalization:** Added the missing test that predictions do not improve.
- **fig5a-v1-example:** Added "low-frequency" to the suppression, and noted that the text and legend differ on where it lies.
- **cluster-a-single-channel:** Weak suppression was defined but never tested; it now is.
- **fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice:** The paper ties only the V1 cell to Figure 5, not the V2 cell. The first claim also marks its response bounds as assumptions.

I found no main finding without a claim, and no claim drawn from anything but this paper.

## Still open
- The formula for the excitation index E is inferred from the Figure 6 legend, because the equations and inset are missing and there was no PDF.
- The explainable variance formula is only cited (David and Gallant, 2005), and I did not have that paper.
- The text does not identify the example cells of Figures 5, 9 and 10. Claims on them can be judged only as existence, or not at all.
- Nine claims rest on working definitions the paper does not give. Each says so, and the `checks` entry lists them.

## End of run

10 turns, 2 minutes, $0.96 at API prices, result: success.
