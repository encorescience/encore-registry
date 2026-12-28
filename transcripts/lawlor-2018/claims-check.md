# lawlor-2018 · claims-check · run 49170844804

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/lawlor-2018.yaml; python tools/claims_check.py claims/lawlor-2018.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/lawlor-2018.yaml"
}
```

```
1	# Claims for Lawlor, Perich, Miller & Kording (2018), "Linear-nonlinear-time-warp-poisson
2	# models of neural activity", J Comput Neurosci, doi:10.1007/s10827-018-0696-6, tested on
3	# CRCNS pmd-1.
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-13, protocol as stated in docs/protocol.md (version pilot-20).
7	#
8	# Text read: the PMC author manuscript (PMC6409107, JATS XML flattened), main text, Methods,
9	# figure legends and Table 1, and the Electronic Supplementary Material
10	# (10827_2018_696_MOESM1_ESM.pdf from the publisher's site: Supplemental Results, Figures
11	# S1 to S6, Supplementary Methods). The version of record was not read. The Pseudo-R2
12	# equations (Eqns. 18 and 19) and several model equations are lost in the extracted text;
13	# their form is taken from the paper's code.
14	#
15	# Code read: github.com/pnlawlor/LNTWP at commit 0c0bc457a9bc623f43ec5a57358a4381aa3970ac
16	# (2018-01-23), the code the Methods link. It holds the Matlab model fitting (main.m,
17	# initialize.m, load_data.m, process.m, fit_model.m), the DTW (dtw/), the basis definitions
18	# (TW_define_filters.m, TW_define_filters2.m), Pseudo-R2 and relative Pseudo-R2
19	# (misc/compute_pseudo_R2.m, misc/compute_rel_pseudo_R2.m), duplicate-unit removal
20	# (misc/remove_duplicate_neurons.m), reach extraction (processing/clean_miller_data.m,
[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/lawlor-2018.yaml paper/10.1007-s10827-018-0696-6.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10827-018-0696-6.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10827-018-0696-6.txt",
 "offset": 207,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10827-018-0696-6.txt",
 "offset": 606,
 "limit": 930
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Next I'm reading the protocol's rules for `statistics` and `checks` so my edits stay within the schema.

**Agent calls Bash**

```bash
grep -n -i -E "statistics|threshold|checks|ready|tolerance" docs/protocol.md | head -60; ls claims | head; grep -l "checks:" claims/*.yaml | head -3
```

```
14:  and how each is to be tested, taken from the paper. A second reader checks
21:- The **verifier** checks the author's work and must not be the author.
93:   - `statistics`: the statistical support the paper reports for the
100:     numbers the attempt must match, with tolerances, stay in `expected`.
101:     Record only tests whose result is the finding. A significance threshold
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
122:     bins, thresholds, what a measure is compared with) is taken from the
138:     criterion names the test and threshold the paper used. The claim is
175:A second reader, in a separate run, checks the claims file against the paper:
178:mechanically); that each source points at the place; that the statistics are
179:the paper's and are results, not thresholds; that every part of every
182:show is wrong, and records each change, with its reason, under `checks` at
183:the end of the file. A claims file is ready for an attempt when its last check
192:takes it from the paper. The reader, who has not seen the data, checks each
212:it got, then write the attempt record and run the entry's checks. A record
250:     dataset already holds, such as stimulus names for its stimulus codes.
255:     claims are the registry's checks, not findings of the paper, so the
320:   a window, a threshold, what a measure is compared with), take it from the
388:notebook shows it, and the entry's README says which checks were made.
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 88,145p docs/protocol.md; sed -n 175,195p docs/protocol.md; grep -n -A12 "^checks:" claims/adams-2017.yaml | head -30
```

```
- `inferred`: every finding has a quote or, when no sentence of the paper
     states it (numbers only in a table, a result spread over several
     legends), a short note under `inferred` saying so. The statement is
     then a reading of the paper, and the note says what it was
     read from.
   - `statistics`: the statistical support the paper reports for the
     finding, one entry per test or interval: what it compares (`about`,
     when there is more than one), the `test` and `statistic` as named, the
     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
     for multiple comparisons, a confidence interval (`ci`), and `n` in
     words. It records the paper; the
     numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "inferred" tools/claims_check.py | head; grep -B3 -A3 "^  inferred:" claims/*.yaml | head -20
```

```
claims/alasfour-2024.yaml-  statement: Table 1 gives, per participant, sex, age, good electrodes and minutes of talking,
claims/alasfour-2024.yaml-    watching TV and using electronics; all five have at least 2 h of data for the two states.
claims/alasfour-2024.yaml-  source: Table 1 and its footnote; Methods, 2.1 Data preprocessing, paragraph 2
claims/alasfour-2024.yaml:  inferred: Numbers from Table 1; no sentence states them. The footnote sentence "All five
claims/alasfour-2024.yaml-    participants have at least 2 h of data for two behavioral states suitable for subsequent
claims/alasfour-2024.yaml-    analysis" states the 2-h finding.
claims/alasfour-2024.yaml-  expected:
--
claims/allen-2026.yaml-  statement: Exposure tanks were held at pH 8.20 and PCO2 414 uatm (control), pH 7.81 and 1187 uatm
claims/allen-2026.yaml-    (acute-OA) and pH 7.80 and 1155 uatm (chronic-OA).
claims/allen-2026.yaml-  source: Supplementary Table 5
claims/allen-2026.yaml:  inferred: Numbers from Supplementary Table 5 (weekly means ± SEM); no sentence of the Results
claims/allen-2026.yaml-    states them.
claims/allen-2026.yaml-  expected:
claims/allen-2026.yaml-  - quantity: control pH
--
claims/alvarez-estevez-2022.yaml-    LMI 25.27 and 31.73, PLMI 13.91 and 14.14, AHI 5.86 and 6.54, AI 1.26 and 1.57, HI 3.10 and
claims/alvarez-estevez-2022.yaml-    4.55, ODI 6.48 and 12.04, and ArI 17.57 and 18.38 per hour.
claims/alvarez-estevez-2022.yaml-  source: Table 4, Summary of index distributions
claims/alvarez-estevez-2022.yaml:  inferred: The medians appear only in Table 4; no sentence of the text states them.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "  statement: The inferred DTW path of each reach follows the high-likelihood regions of the\n    alignment matrix; a shift shows as early horizontal steps, a stretch as a shallow stretch\n    of path, and a reach needing little correction as a nearly diagonal path.",
 "new_string": "  statement: The inferred DTW path of each reach follows the high-likelihood regions of the\n    alignment matrix; a shift (reach 154) shows as many horizontal steps at the beginning of the\n    reach, a stretch (reach 315) as in the stretch schematic of Fig. 3C, and a reach needing\n    little correction (reach 28) as a relatively diagonal path."
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    the path's own likelihood; the test is the shape of the paths. Reproduced when, for the\n    example reaches, the reach the paper shows as a shift has more horizontal (over 1) steps\n    in its first half than in its second, the stretched reach has more horizontal steps than\n    up-2 steps overall, and the reach shown as needing little correction has the largest share\n    of diagonal steps of the four. The step counts are the reader's reading of\n    the legend's descriptions and are recorded as such.",
 "new_string": "    the path's own likelihood; the test is the shape of the paths. The example reaches are those\n    the Results name, 154 (shift, Fig. 8A), 315 (stretch, Fig. 8B) and 28 (little correction,\n    Fig. 8D), with 276 the fourth (main.m); if the paper's reach numbering cannot be matched,\n    the four reaches of fig7-single-reach-corrections are classified by their Fig. 7 panels.\n    Since every path runs from (1,1) to (T,T) with t advancing one bin per step, the counts of\n    horizontal (tau + 0) and up-2 (tau + 2) steps over a whole path are always equal, so only\n    their placement can be tested. Reproduced when reach 154 has more horizontal steps in its\n    first half than in its second; reach 315 has a run of path, not beginning at the first\n    bin, over which horizontal steps exceed up-2 steps by at least 3 (slope of tau against t\n    below 1, the stretch of Fig. 3C); and reach 28 has the largest share of diagonal steps of\n    the four. The step rules and the run threshold of 3 are the reader's reading of the text's\n    descriptions and are recorded as such."
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    improved predictive power (28/48 in Monkey M; 28/38 in Monkey T; at p < .05, bootstrap test)\n  statistics:\n  - test: bootstrap test, per neuron\n    p: 0.05\n    p_relation: \"<\"\n    n: 48 neurons (Monkey M) and 38 neurons (Monkey T)\n  expected:",
 "new_string": "    improved predictive power (28/48 in Monkey M; 28/38 in Monkey T; at p < .05, bootstrap test)\n  expected:"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    code's cross validation, lassoglm settings and step prior (see the opening comment). For",
 "new_string": "    code's cross validation, lassoglm settings and step prior (see the opening comment).\n    Reaches are successful reaches (held at the target at least 100 ms), aligned to the 8 cm/s\n    onset, window 400 ms before to 200 ms after onset in 10 ms bins (Methods). The Methods also\n    drop reaches with peak speed below 12 cm/s and reaches with multiple speed peaks, which the\n    code does not implement (processing/is_reach_wonky.m is empty) and whose peak definition the\n    paper does not give; readings, (i) both rules applied, a speed peak being a local maximum of\n    hand speed above the 8 cm/s threshold, (ii) the code's reach set without them. Every claim\n    on the PMd data uses the same readings. For"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "  quote: The median effect size of time-warp variability remains greater than zero (purple markers)\n  statistics:\n  - test: bootstrap test, per neuron\n    p: 0.05\n    p_relation: \"<\"\n    n: 48 neurons (Monkey M) and 38 neurons (Monkey T)\n  expected:",
 "new_string": "  quote: The median effect size of time-warp variability remains greater than zero (purple markers)\n  expected:"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "  source: Table 1, row Comprehensive, Spike history; Figure 10 right panel, green markers\n  quote: For each effect, this table presents the median effect size (in terms of RPR 2 ) across all\n    neurons, as well as the number of individual neurons for which that effect was statistically\n    significant\n  statistics:\n  - test: bootstrap test, per neuron\n    p: 0.05\n    p_relation: \"<\"\n    n: 48 neurons (Monkey M) and 38 neurons (Monkey T)\n  expected:",
 "new_string": "  source: Table 1, row Comprehensive, Spike history; Figure 10 right panel, green markers\n  inferred: Numbers from Table 1 cells; no sentence states them. The legend says the table gives\n    median RPR2 and the count of neurons significant at p < .05, bootstrap test.\n  expected:"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "  source: Table 1, row Comprehensive, Directional tuning; Figure 10 right panel, orange markers\n  quote: For each effect, this table presents the median effect size (in terms of RPR 2 ) across all\n    neurons, as well as the number of individual neurons for which that effect was statistically\n    significant\n  statistics:\n  - test: bootstrap test, per neuron\n    p: 0.05\n    p_relation: \"<\"\n    n: 48 neurons (Monkey M) and 38 neurons (Monkey T)\n  expected:",
 "new_string": "  source: Table 1, row Comprehensive, Directional tuning; Figure 10 right panel, orange markers\n  inferred: Numbers from Table 1 cells; no sentence states them. The legend says the table gives\n    median RPR2 and the count of neurons significant at p < .05, bootstrap test.\n  expected:"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    magnitude\"; these four are a standard choice). The population measure is the median over\n    neurons of the held-out Pseudo-R2. \"Not particularly sensitive\"",
 "new_string": "    magnitude\"; these four are a reader's choice, and the grid could change the outcome). The\n    population measure is not named; readings, (a) the median over neurons of the held-out\n    Pseudo-R2, (b) the mean over neurons. Monkey M because the supplement says all fitting\n    parameters were set on MM. \"Not particularly sensitive\""
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    all reaches and neurons, basic model. The monkey is not stated; readings, (a) Monkey M (the\n    code's default file), (b) Monkey T, (c) both pooled. Reproduced when, under one reading, both\n    values are within tolerance.",
 "new_string": "    all reaches and neurons. The monkey is not stated; readings, (a) Monkey M (the code's default\n    file), (b) Monkey T, (c) both pooled. The model is not stated either; readings, (i) the basic\n    model (main.m), (ii) the comprehensive model. Reproduced when, under one reading, both\n    values are within tolerance."
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lawlor-2018.yaml",
 "old_string": "    value: 7.5\n    tolerance: 3.0\n    unit: iterations",
 "new_string": "    value: 7.75\n    tolerance: 3.25\n    unit: iterations"
}
```

```
The file claims/lawlor-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> claims/lawlor-2018.yaml <<'EOF'
checks:
- date: 2026-12-13
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig8-warp-paths. The criterion required the stretched reach to have more horizontal than up-2 steps overall, which cannot happen because every path runs from (1,1) to (T,T) with t advancing one bin per step (Methods, DTW Priors; Results, Dynamic Time Warping), so the two counts are always equal. The stretch test now looks for an interior run of path with slope below 1, a reader's threshold recorded as such.
  - fig8-warp-paths. The statement's "shallow stretch of path" is not in the paper; it now gives the reaches the Results name (154 shift, 315 stretch, 28 little correction) and refers to Fig. 3C, and the criterion names those reaches.
  - fig9-basic-sig-neurons, tab1-comprehensive-time-warp, tab1-spike-history, tab1-directional-tuning. Removed the statistics entries; p < .05 is the threshold used to count significant neurons, a method (protocol, Reader step 1), not a result.
  - tab1-spike-history, tab1-directional-tuning. The quoted Table 1 legend does not state the numbers; replaced the quote with an inferred note saying the values are read from Table 1 cells.
  - fig9-basic-sig-neurons. The header lists the 12 cm/s peak-speed and multiple-speed-peak reach exclusions as open and named in the criteria, but no criterion named them; added readings (i) rules applied, (ii) the code's reach set without them, for all claims on the PMd data (Methods, Data acquisition and processing, paragraph 2).
  - lambda-insensitivity. The lambda grid was called a standard choice, but a grid can change the outcome; now called a reader's choice. The population measure is not named in the supplement; added the mean as a second reading. Added the supplement's statement that all fitting parameters were set on MM as the reason for Monkey M.
  - figs3-gain. The model of the gain analysis is not stated in the supplement (the header lists it as open); added readings basic and comprehensive model.
  - figs6-convergence. Expected 7.5 with tolerance 3.0 (4.5 to 10.5) disagreed with the criterion's range 4.5 to 11, which is the protocol's rule for a range (5 to 10 widened by 10% of each bound); set to 7.75 with tolerance 3.25.
  - Open, not settled. Unit counts (MM 95 in the paper, 94 in the dataset description) and the session choice (MM_S1, MT_S1) rest on the code and dataset description, not the paper.
  - Open, not settled. Code details cited in the header (bootci settings, comparison models, basis offsets, shuffle bins, stopping rule) were not checked against the repository here; only the paper and supplement were read.
EOF
python tools/claims_check.py claims/lawlor-2018.yaml paper/10.1007-s10827-018-0696-6.txt; grep -n ": " claims/lawlor-2018.yaml | grep -v -E "^\s*[0-9]+:\s*(#|-? ?[a-z_]+: )" | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked the `lawlor-2018` claims file against the paper and its supplement, fixed what I could show was wrong, and marked it ready.

**Checker result** (after my edits): `claims/lawlor-2018.yaml: 20 claims, 18 quotes, 0 statistical values, 0 problems`. There are now 18 quotes because I replaced 2 with notes, and 0 statistical values because I removed all 4.

**Changes, by claim**
- **fig8-warp-paths**: The test could never pass. It required the stretched reach to have more horizontal than up-2 steps overall. But every path runs from (1,1) to (T,T) with t moving one bin per step, so those two counts are always equal. The test now looks for a run of path in the middle of the reach with slope below 1, as in Fig. 3C. The run length of 3 is my threshold and is recorded as such. The statement also said "shallow stretch of path", which the paper does not say. It now names the reaches the Results give: 154 (shift), 315 (stretch) and 28 (little correction).
- **fig9-basic-sig-neurons, tab1-comprehensive-time-warp, tab1-spike-history, tab1-directional-tuning**: I removed the `statistics` entries. The p < .05 there is the cutoff used to count significant neurons, which the protocol treats as a method, not a result.
- **tab1-spike-history, tab1-directional-tuning**: The quoted table legend does not state the numbers. I replaced it with an `inferred` note saying the values come from Table 1 cells.
- **fig9-basic-sig-neurons**: The header said the reach exclusions (peak speed at least 12 cm/s, single speed peak) were open and named in the criteria, but no criterion named them. I added two readings: apply both rules, or use the code's reach set without them. They apply to every claim on the monkey data.
- **lambda-insensitivity**: The lambda values were called "a standard choice", but the choice of values could change the result, so it is now a reader's choice. The paper does not name the population measure, so I added the mean as a second reading next to the median. I also added the supplement's reason for using Monkey M (all fitting parameters were set on Monkey M).
- **figs3-gain**: The supplement does not say which model the gain analysis used. I added two readings: the basic and the comprehensive model.
- **figs6-convergence**: The expected value (7.5 ± 3.0) did not match the criterion's range of 4.5 to 11. That range is the protocol's rule for a reported range (5 to 10, widened by 10% of each bound), so I set it to 7.75 ± 3.25.

**Still open** (recorded in `checks`)
- The unit and session choices come from the code and the dataset description, not the paper. The dataset description lists 94 units for Monkey M; the paper says 95.
- I did not have the linked code repository, so the details the header attributes to it are unchecked. These are the bootstrap settings, which models are compared, the basis offsets, the shuffle bins and the stopping rule.

Every main finding has a claim: the time-warp effect and its significance counts, the shuffle control, the comprehensive-model comparisons, the robustness controls and the simulations. All claims come from this paper.

**Ready:** yes (`ready: true`). Only `claims/lawlor-2018.yaml` was changed; nothing was committed or pushed.

## End of run

21 turns, 2 minutes, $1.01 at API prices, result: success.
