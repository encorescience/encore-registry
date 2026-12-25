# kanitscheider-2015 · claims-check · run 49020784619

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i kanit; python tools/claims_check.py claims/kanitscheider-2015.yaml paper/kanitscheider-2015.txt; cat claims/kanitscheider-2015.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/;
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/kanitscheider-2015.yaml paper/10.1371-journal.pcbi.1004218.txt; wc -l paper/*.txt claims/kanitscheider-2015.yaml; grep -n "" docs/protocol.md | sed -n '1,400p' | grep -n -i "reader" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 43,200p docs/protocol.md
```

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
[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/kanitscheider-2015.yaml"
}
```

```
1	# Claims for Kanitscheider, Coen-Cagli, Kohn & Pouget (2015), "Measuring Fisher Information
2	# Accurately in Correlated Neural Populations", PLoS Comput Biol 11(6) e1004218, on CRCNS infe-1.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-12, protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the version of record (PMC4451760, open access, Europe PMC full-text XML), main text,
8	# Materials and Methods sections 1 to 9, figure legends, and the supplement: S1 Text (synthetic
9	# tuning curve model) and the legends of S1 to S7 Fig (pcbi.1004218.s001 to s008). The flattened
10	# text in paper/ drops the display equations; they were read from the same Europe PMC XML (Eqs 1
11	# to 34). The axes of Fig 6 and Fig 7 (trial grid and units) were read from the published figure
12	# images, as the text does not give them. The data descriptor of infe-1 was read only to know
13	# which data the archive holds.
14	#
15	# Code: the paper says "All relevant data and matlab code to reproduce the results of the paper
16	# are available through the CRCNS public repository" (Data Availability), doi:10.6080/K0PK0D3B,
17	# which is infe-1 itself. The code sits among the dataset's files, which a reader does not open,
18	# so it was not read here and no commit applies. By the descriptor it holds the analytical
19	# bias-corrected estimators (I, I_shuffle, I_diag, I_cross), decoders with early stopping, ridge
20	# regression and variational Bayes, conversion between Fisher information and percent correct,
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1004218.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1004218.txt",
 "offset": 377,
 "limit": 470
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "simulat\|with_inputs\|elsewhere\|range" docs/protocol.md | head -50; ls docs tools schemas 2>/dev/null; grep -rn "range\|data\b\|'data'" tools/claims_check.py | head -30
```

```
109:     For a reported range ("2 to 13%"), the claim holds inside the range
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
377:check the description against the values: units and ranges, sampling rates,
419:  2000, 3000 and 4000. Give the range of the measured value over the five in
460:   by subject, session and condition, and the ranges and units of every
465:   - Give the range of every plotted quantity, or say how many points fall
docs:
agents
archives
archives.md
author-responses.md
badges.md
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 230,300p docs/protocol.md; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])" | head -150; grep -l "^checks:" claims/*.yaml | head -3
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B2 -A3 "widened" claims/*.yaml | grep -v kanitscheider | head -40
```

```
claims/aimon-2019.yaml-104-    distance from the focal plane (Methods, Imaging setup, paragraph 2; MatlabFiles/Calibration).
claims/aimon-2019.yaml-105-    Reproduced when the smallest and largest widths for each objective and axis fall within the
claims/aimon-2019.yaml:106:    reported ranges widened by 10% of each bound, and the width grows with distance. The expected
claims/aimon-2019.yaml-107-    entries list the bounds of these ranges; as ranges, a measured width is judged against the
claims/aimon-2019.yaml:108:    widened range (for 20x axial, 5.4 to 38.5 um), not against each bound alone. S1 Data (sheet
claims/aimon-2019.yaml-109-    Figure S2) gives 3.4 to 11.5 um lateral and 6.7 to 31.1 um axial for 20x, 2.1 to 7.0 um
claims/aimon-2019.yaml:110:    lateral and 4.1 to 20.9 um axial for 40x, inside these widened ranges.
claims/aimon-2019.yaml-111-- id: methods-photobleaching
claims/aimon-2019.yaml-112-  statement: Photobleaching decreased the fluorescence after 30 s by 13% (SD 9%, N = 12) for GCaMP6
claims/aimon-2019.yaml-113-    and by 20% (SD 13%, N = 6) for ArcLight.
--
claims/aimon-2019.yaml-583-  changes:
claims/aimon-2019.yaml-584-  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
claims/aimon-2019.yaml:585:  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
claims/aimon-2019.yaml-586-  - fig2c-stimulus-regions. Added a pointer to the per-fly values in S1 Data (sheet Figure S7). They fit the criterion (light OL median 0.090, the largest; odor LH, MB, AL and SNP 0.13 to 0.19, all above OL 0.004).
claims/aimon-2019.yaml-587-  - s9-calcium-voltage-similar and s23-a
[... 24 more lines not kept]
```

**Agent**

I've read the paper and the claims file; the checker passes (27 quotes, 0 problems). Now making the corrections I can show from the text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "#     order. The measured variable is the spike count of each unit per trial. The main count\n#     window is 250 ms; Fig 7C uses windows of 250, 200, 100 and 50 ms starting 30 ms after\n#     stimulus onset.",
 "new_string": "#     order. The measured variable is the spike count of each unit per trial. The main count\n#     window is 250 ms; Fig 7C uses windows of 250, 200, 100 and 50 ms starting 30 ms after\n#     stimulus onset, and its 250 ms panel \"is identical to the top-left panel of Fig 6\" (Fig 7C\n#     legend), so the Fig 6 counts are read as 30 to 280 ms after onset."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    900 lies strictly between the decoder's validation and training values at T = 900, under\n    either reading of the T = 900 decoder. Reproduced when it holds; the other three conditions\n    of Fig 6 are reported as well.",
 "new_string": "    900 lies strictly between the decoder's validation and training values at T = 900. Reproduced\n    when it holds under one reading of the T = 900 decoder (single run, mean of 100 runs); both\n    are shown, and the other three conditions of Fig 6 are reported as well."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "  criterion: For each condition, (training minus validation)/asymptote at T = 900. Reproduced when\n    all four gaps lie in the range widened by 10% of each bound (8.1% to 104.5%) under one\n    combination of readings (asymptotic value a or b; T = 900 decoder single run or mean of\n    100), and the smallest and largest are each within tolerance of 9% and 95%. Partially\n    reproduced when all four lie in the widened range but an end does not match.",
 "new_string": "  criterion: For each condition, (training minus validation)/asymptote at T = 900. The expected\n    entries are the bounds of a reported range; as a range they are judged together (protocol,\n    expected). Reproduced when all four gaps lie in the range widened by 10% of each bound (8.1%\n    to 104.5%) under one combination of readings (asymptotic value a or b; T = 900 decoder single\n    run or mean of 100). The smallest and largest gaps are reported against 9% and 95%."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "  criterion: For each condition, the smallest grid T at which the mean BC estimate over 100\n    subsamples is within 10% of the asymptotic value. Reproduced when every condition's T lies",
 "new_string": "  criterion: For each condition, the smallest grid T at which the mean BC estimate over 100\n    subsamples is within 10% of the asymptotic value. The expected entries are the bounds of a\n    reported range and are judged together as a range. Reproduced when every condition's T lies"
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "  statement: In the V1 data, the bias-corrected estimates of I_shuffle and I_diag behave as in\n    the simulations of Figs 4 and 5, converging with fewer trials than the cross-validated\n    decoder.",
 "new_string": "  statement: In the V1 data, the direct and decoder-based estimates of I_shuffle and I_diag\n    compare as in the simulations of Figs 4 and 5, where the direct estimator was the more\n    reliable."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    each stimulus; I_diag by Eq 29 and by the decoder trained on shuffled and tested on original\n    trials; 100 subsamples per T. Reproduced when, under one reading, the mean BC estimate of each\n    quantity is within 10% of its T = 900 value by T = 150 while the decoder's training and\n    validation values still differ by more than 10% of that value at T = 150.",
 "new_string": "    each stimulus; I_diag by Eq 29 and by the decoder trained on shuffled and tested on original\n    trials; 100 subsamples per T. The paper does not say what \"analogous\" is judged by. Two\n    readings, each a choice made here: (i) as Figs 4 and 5 (panel b, whose conventions S5 Fig\n    follows), the direct estimator has the lower MSE at every grid T at or above 2N (150), with\n    ground truth taken as in S4 Fig (mean of the decoder's training and validation values at T =\n    900); (ii) as the Fig 6 comparison, the mean BC estimate of each quantity is within 10% of its\n    T = 900 value by T = 150 while the decoder's training and validation values still differ by\n    more than 10% of that value at T = 150. Reproduced when, under one reading of the conditions,\n    (i) or (ii) holds for both quantities; both are shown."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "  criterion: The 7 deg no-noise condition (Fig 7C legend), windows starting 30 ms after onset.\n    Silent trials are counted over (a) the trials of the two stimuli of that condition, or (b)\n    all trials of all conditions. Reproduced when all three values are within tolerance under one\n    reading.",
 "new_string": "  criterion: The 7 deg no-noise condition (Fig 7C legend), windows starting 30 ms after onset.\n    Silent trials are counted over (a) the trials of the two stimuli of that condition (1800),\n    (b) the trials of the three no-noise stimuli (2700), or (c) all trials of all conditions\n    (5400). Under (a) one trial is 0.056% of trials, so no count gives 0.07% within 0.007; under\n    (a) the 250 ms value is judged with a tolerance of one trial (0.056 percentage points), for\n    that reason. Reproduced when all three values are within tolerance under one reading."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    asymptotic value\" is applied. Reproduced when the mean BC estimate at T = 50 differs from the\n    BC estimate at T = 900 by more than 10% of the latter, and the mean BC at T = 600 is within\n    10% of it.",
 "new_string": "    asymptotic value\" is applied, and T = 600 is taken as the test of \"asymptotically unbiased\";\n    both are choices made here. Reproduced when the mean BC estimate at T = 50 differs from the\n    BC estimate at T = 900 by more than 10% of the latter, and the mean BC at T = 600 is within\n    10% of it."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    of the opening comment. \"Gap\" is read as the ratio of decoder to BC MSE. Reproduced when BC\n    has the lower MSE at every grid T from 100 to 4000 and the ratio for I_shuffle exceeds the\n    ratio for I at every grid T below 1000.",
 "new_string": "    of the opening comment. The paper does not define \"gap\"; readings (a) the ratio of decoder to\n    BC MSE, (b) the difference between decoder and BC relative errors. Reproduced when BC has the\n    lower MSE at every grid T from 100 to 4000 and, under one reading, the gap for I_shuffle\n    exceeds the gap for I at every grid T below 1000."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    No test is given for \"significantly worse\"; read as a higher MSE at every grid T. The\n    expected range 1 to 4 orders is widened by 10% of each bound (0.9 to 4.4).",
 "new_string": "    No test is given for \"significantly worse\"; read as a higher MSE at every grid T. The\n    expected entries are the bounds of a reported range, judged together as the range widened by\n    10% of each bound (0.9 to 4.4 orders)."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "    exceeds that at T = N for every N tested, varies across N by less than it varies across T/N,\n    and at least one T below N has the decoder more accurate.",
 "new_string": "    exceeds that at T = N for every N tested, varies across N by less than it varies across T/N\n    (a reading of \"roughly independent\" made here; the paper gives none), and at least one T\n    below N has the decoder more accurate."
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/kanitscheider-2015.yaml <<'EOF'
checks:
- date: '2026-12-12'
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Opening comment. Added that the Fig 6 counts are read as 30 to 280 ms after onset, since the Fig 7C legend says its 250 ms panel, starting 30 ms after onset, is identical to Fig 6 top-left.
  - fig6-asymptote-between-bounds. The criterion said "under either reading" of the T = 900 decoder; it now says one reading suffices and both are shown, as the protocol rule for readings requires.
  - fig6-decoder-gap-all-conditions. The criterion also required each end of the range to match 9% and 95% within 10%; the protocol judges a reported range as the range widened by 10% of each bound, so it now does that and reports the ends. The partial rule went with it.
  - fig6-bc-50-150-trials. Said that the two expected entries are range bounds judged together, matching its criterion.
  - s5-shuffle-diag-cortical. The statement said the estimators converge with fewer trials than the decoder, which the paper does not say (it says only results analogous to Figs 4 and 5). Restated. The criterion took its 10% and T = 150 test from the Fig 6 paragraph without saying so; it now names two readings, the Fig 4 and 5 MSE comparison (with the S4 Fig ground truth) and the Fig 6 comparison, as choices made here.
  - fig7c-50ms-low-counts. Added reading (b), the three no-noise stimuli. Under reading (a) (1800 trials) no count of trials gives 0.07% within the 10% tolerance (1 trial is 0.056%), so the 250 ms value under (a) is judged with a tolerance of one trial, with that reason.
  - fig7c-50ms-bc-biased. Said that the 10% band and the use of T = 600 for asymptotic unbiasedness are choices made here.
  - fig4-ishuffle. The criterion read "gap" as an MSE ratio only; added the difference of relative errors as a second reading, as the paper does not define it.
  - fig2bcd-population-size. Said that the test of "roughly independent" is a reading made here.
  - s7-other-decoders. Said that the run-time expected entries are range bounds judged together, matching the criterion.
  - Open. The trial grids (V1 50 to 900, simulations 50 to 4000), the rad^-2 units and the 200 ms window are said to be read from the figure images, which are not under paper/; not verified here.
  - Open. Relative error as sqrt(MSE)/I rests on the Results wording ("ratio between estimation error and true value"); the flattened Fig 2 legend shows "MSE / I" with the root likely lost in flattening.
  - Open. The conversion from Fisher information to percent correct is not given in the paper; the two readings stand until the deposited code is read.
  - Open. The deposited code was not read (it sits in the dataset); decoder learning rate, initialization and stopping details are left to it.
EOF
python tools/claims_check.py claims/kanitscheider-2015.yaml paper/10.1371-journal.pcbi.1004218.txt; grep -n " — \|rather" claims/kanitscheider-2015.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kanitscheider-2015.yaml",
 "old_string": "each a choice made here: (i)",
 "new_string": "each a choice made here. (i)"
}
```

```
The file claims/kanitscheider-2015.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/kanitscheider-2015.yaml paper/10.1371-journal.pcbi.1004218.txt; grep -n " — \|rather" claims/kanitscheider-2015.yaml; python -c "
import yaml,json,jsonschema;d=yaml.safe_load(open('claims/kanitscheider-2015.yaml'));jsonschema.validate(d,json.load(open('schemas/claims.schema.json')));print('schema ok')"
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is fit for an attempt (`ready: true`), after the corrections below. Only `claims/kanitscheider-2015.yaml` was edited; nothing is committed.

**Checker result:** `claims/kanitscheider-2015.yaml: 27 claims, 27 quotes, 0 statistical values, 0 problems`. The file also validates against the schema.

**Changes, by claim:**
- **Opening comment:** added that the Fig 6 counts are read as 30 to 280 ms after onset. The Fig 7C legend says its 250 ms panel starts 30 ms after onset and is identical to Fig 6 top-left.
- **fig6-asymptote-between-bounds:** the criterion said "under either reading" of the T = 900 decoder. It now says one reading is enough and both are shown, as the protocol's rule for readings requires.
- **fig6-decoder-gap-all-conditions:** the criterion also required each end of the 9% to 95% range to match within 10%. The protocol judges a reported range as the range widened by 10% of each bound, so it now does that and only reports the ends.
- **fig6-bc-50-150-trials** and **s7-other-decoders:** both now say their expected entries are the two ends of a range, judged together.
- **s5-shuffle-diag-cortical:** the statement claimed the direct estimators "converge with fewer trials" than the decoder. The paper says only that the results are "analogous" to Figs 4 and 5, so I restated it. The criterion had borrowed its test from the Fig 6 paragraph without saying so. It now names two readings as choices made here: an MSE comparison as in Figs 4 and 5 (using the S4 Fig ground truth), or the Fig 6 convergence comparison.
- **fig7c-50ms-low-counts:** added a reading that counts silent trials over the three no-noise stimuli (2,700 trials). Over the 1,800 trials of one condition, no whole number of trials gives 0.07% within the 10% tolerance, since one trial is 0.056%. Under that reading the tolerance is now one trial, with the reason given.
- **fig7c-50ms-bc-biased:** now says that the 10% band and using T = 600 to test "asymptotically unbiased" are choices made here.
- **fig4-ishuffle:** the paper does not define "gap". Added the difference of relative errors as a second reading next to the MSE ratio.
- **fig2bcd-population-size:** now says that its test of "roughly independent" of population size is a reading made here.

**Still open (recorded in `checks`):**
- **Figure readings:** the trial grids, the rad⁻² units and the 200 ms window were taken from figure images that are not under `paper/`, so I could not verify them.
- **Relative error:** reading it as sqrt(MSE)/I rests on the Results wording. The flattened Fig 2 legend shows "MSE / I", probably with the square root lost.
- **Percent correct:** the paper calls its conversion from Fisher information "known" but never gives it. Both readings stand until the deposited code is read.
- **Decoder details:** the deposited code sits among the dataset's files, which a reader does not open, so it was not read. The decoder's learning rate, initialization and stopping details are left to it.

Every main finding has a claim, and every claim comes from this paper.

## End of run

26 turns, 2 minutes, $1.26 at API prices, result: success.
