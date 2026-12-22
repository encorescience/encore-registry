# panzeri-2025 · claims-check · run 49063529401

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i panzeri; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120; cat claims/panzeri-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E "panzeri|690099"; awk '/^## Reader/,/^## Author/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/panzeri-2025.yaml paper/10.1101-2025.11.24.690099.txt; wc -l claims/panzeri-2025.yaml paper/10.1101-2025.11.24.690099.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/panzeri-2025.yaml"
}
```

```
1	# Claims for Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025),
2	# "Contralesional activity reflects compensation, while brainstem detour pathways support skilled
3	# motor recovery after stroke", tested on dandiset 001635.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-13, protocol pilot-20 as stated in docs/protocol.md (Reader).
7	#
8	# Text read: the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted November 26, 2025), full
9	# text from the bioRxiv HTML (paper/10.1101-2025.11.24.690099.txt: Results, figure legends,
10	# Discussion, Methods), and the supplement (supp-media-1.pdf: Tables S1 and S2, Figures S1 to S5
11	# legends). The equations of the Methods (hemodynamic correction, dF/F, the R model formula) are
12	# images missing from the text; the PDF of the main text is not under paper/. Table S1 labels its
13	# rows by panel letters shifted by one from the figures (its "1E (middle)" is the reward rate of
14	# Figure 1F, its "1F" rows are the grasp features of Figure 1H, its "S1F (right)" is Figure S1D);
15	# the rows are matched to panels here by their order and content.
16	#
17	# Code read: https://github.com/Wahl-lab/Panzeri_ContralesionalStroke at commit
18	# 1b598239495f3696f8d0725e50c3c82e24610eb0 (DataJoint schema for preprocessing, ridge regression
19	# in util/regression/SVDRidgeCV.py and schema/mpanze_glm, and figure notebooks F1_SF1, F2_SF4,
20	# F3_F4_SF6_SF7, SF5 (matched movements, Figure S3 of the paper), figure_5 (brainstem heatmaps)).
[... 878 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/panzeri-2025.yaml",
 "offset": 898
}
```

```
898	    physical training (Contralesional M1, late; (Rehab - Stroke: 0.196%, 95%CI [0.067, 0.325],
899	    p=0.072; linear mixed models, Figure 4C)
900	  statistics:
901	  - test: linear mixed model, contrasts on estimated marginal means
902	    p: 0.072
903	    corrected: Benjamini-Hochberg
904	    ci:
905	      level: 0.95
906	      low: 0.067
907	      high: 0.325
908	      unit: '% dF/F'
909	  expected:
910	    quantity: Rehab - Stroke task-variable predicted response, contralesional M1, late
911	    value: 0.196
912	    tolerance: 0.129
913	    unit: '% dF/F'
914	  criterion: Cue plus reward partitioned predictions (M5) treated as in M4. A claim of absence on
915	    the paper's test; reproduced when the late Rehab - Stroke contrast in contralesional MOp is
916	    positive, within tolerance, and not significant after BH correction; not reproduced when it
917	    is significant; partially reproduced when not significant but out of tolerance.
[... 357 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 176,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (45 claims, 0 problems). I have read the main text and claims; now checking the supplement for the Table S1 points the file relies on.

**Agent calls Bash**

```bash
cd  sed -n '326,1740p' paper/10.1101-2025.11.24.690099.txt | grep -n -i -E "supplement|table s|figure s|^S[0-9]" | head -40; ls $TMPDIR; which pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 569,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 968,
 "limit": 480
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 1447,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Table S1 and the supplement legends agree with most of the file. I found a few method readings that contradict the legends, plus some loose criteria. Making the edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "#   is used for the per-grasp features of Figure 1H. For the per-session measures of 1F and 1G a\n#   day term nested in mouse has one level per row and cannot be fitted, so the readings are\n#   (a) `y ~ 1 + p * g + (1 | mouse_id)` on session values, pre-stroke included; (b) the same on\n#   session values minus each mouse's pre-stroke median, post-stroke sessions only. The code's\n#   Figure S1C model `y ~ p + g + (1 | mouse_id)` (no interaction) is shown as a variant.",
 "new_string": "#   is used for the per-grasp features of Figure 1H. For the per-session measures of 1F and 1G a\n#   day term nested in mouse has one level per row and cannot be fitted, so the model is\n#   `y ~ 1 + p * g + (1 | mouse_id)` on raw session values, pre-stroke included (the 1F and 1G\n#   legends count n=163 sessions, which includes the 61 pre-stroke sessions). The code's\n#   Figure S1C model `y ~ p + g + (1 | mouse_id)` (no interaction) is shown as a variant."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -n -E "model readings|M3 readings|one model reading|one combination of the M2 and M3" claims/panzeri-2025.yaml
```

```
187:  criterion: Reward rate per session under the readings of M2, compared by the model readings of
248:    and M3 readings, Stroke is significantly below Sham, Rehab does not differ from Sham, Rehab
292:  criterion: Accuracy per session as in M2, compared by the model readings of M3. Reproduced when,
293:    under one model reading, both late contrasts are significantly positive and within
```

**Agent calls Read**

```json
{
 "file_path": "claims/panzeri-2025.yaml",
 "offset": 186,
 "limit": 10
}
```

```
186	    unit: 1/s
187	  criterion: Reward rate per session under the readings of M2, compared by the model readings of
188	    M3. Tolerances are the distance from each estimate to the farther bound of its printed 95%
189	    interval. Reproduced when, under one combination of readings, both stroke groups are
190	    significantly below Sham, Rehab and Stroke do not differ significantly, and the three
191	    estimates are within tolerance; partially reproduced when the significance pattern holds but
192	    an estimate is out of tolerance.
193	- id: fig1f-late-rehab-recovers
194	  statement: In the late post-stroke phase only the Rehab group recovered its reward rate to Sham
195	    levels; Stroke stayed below Sham (-0.038/s) and Rehab was above Stroke (0.031/s).
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "  criterion: Reward rate per session under the readings of M2, compared by the model readings of\n    M3. Tolerances are the distance from each estimate to the farther bound of its printed 95%\n    interval. Reproduced when, under one combination of readings, both stroke groups are",
 "new_string": "  criterion: Reward rate per session under the readings of M2, compared by the per-session model\n    of M3. Tolerances are the distance from each estimate to the farther bound of its printed 95%\n    interval. Reproduced when, under one M2 reading, both stroke groups are"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "is taken as a misprint; its tolerance\n    is the distance to the lower bound, 0.019. Reproduced when, under one combination of the M2\n    and M3 readings, Stroke",
 "new_string": "is taken as a misprint; its tolerance\n    is the distance to the lower bound, 0.019. Reproduced when, under one M2 reading, Stroke"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "  criterion: Accuracy per session as in M2, compared by the model readings of M3. Reproduced when,\n    under one model reading, both late contrasts",
 "new_string": "  criterion: Accuracy per session as in M2, compared by the per-session model of M3. Reproduced\n    when both late contrasts"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent**

Now Figure 1I: the legend says all data is normalized per mouse, so that has to be the main reading, with the code's raw choice as a variant.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    against the session's task outcome, Spearman, early sessions of all groups\n    pooled. The outcome has readings (a) reward rate (text and legend), under both M2 readings;\n    (b) task performance in % with sessions of performance above 5% only, as the code does\n    (perf_to_test = \"performance\", query \"performance > 5\"). Outcome values are raw, as in the\n    code; the legend's per-mouse normalization is shown as a variant. Reproduced when, under one\n    reading, all three",
 "new_string": "    against the session's reward rate (text and legend) under both M2 readings, minus the mouse's\n    pre-stroke median (\"all data is normalized per-mouse by subtracting the pre-stroke baseline\n    median\", Figure 1I legend), Spearman, early sessions of all groups pooled. The code's choice,\n    raw task performance in % with sessions of performance above 5% only (perf_to_test =\n    \"performance\", query \"performance > 5\"), differs from the legend and is shown as a variant\n    that does not decide the outcome. Reproduced when, under one M2 reading, all three"
}
```

```
<tool_use_error>String to replace not found in file.
String:     against the session's task outcome, Spearman, early sessions of all groups
    pooled. The outcome has readings (a) reward rate (text and legend), under both M2 readings;
    (b) task performance in % with sessions of performance above 5% only, as the code does
    (perf_to_test = "performance", query "performance > 5"). Outcome values are raw, as in the
    code; the legend's per-mouse normalization is shown as a variant. Reproduced when, under one
    reading, all three</tool_use_error>
```

**Agent calls Read**

```json
{
 "file_path": "claims/panzeri-2025.yaml",
 "offset": 440,
 "limit": 35
}
```

```
440	    value: 0.50
441	    tolerance: 0.05
442	  criterion: Per session, the mean over rewarded grasps of each feature minus the mouse's median
443	    pre-stroke grasp value (Figure 1I legend; F1_SF1.ipynb, "Figure 1J - correlations with motor
444	    features"), against the session's task outcome, Spearman, early sessions of all groups
445	    pooled. The outcome has readings (a) reward rate (text and legend), under both M2 readings;
446	    (b) task performance in % with sessions of performance above 5% only, as the code does
447	    (perf_to_test = "performance", query "performance > 5"). Outcome values are raw, as in the
448	    code; the legend's per-mouse normalization is shown as a variant. Reproduced when, under one
449	    reading, all three correlations have p < 0.05 with the reported signs and r within
450	    tolerance; partially reproduced when the signs and significance hold with r out of
451	    tolerance, or two of three hold.
452	- id: fig1i-late-only-rotation
453	  statement: In the late phase only limb rotation range correlated with task performance
454	    (Spearman r = 0.40), suggesting mice performed the task despite chronic distal impairment.
455	  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1I
456	  quote: >-
457	    But only the limb rotation was correlated to improved performance in the lever-pressing task,
458	    indicated as increase in rewarded trials (rotation range: Spearman r:0.40, p=0.001
459	  statistics:
[... 15 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    features\"), against the session's task outcome, Spearman, early sessions of all groups\n    pooled. The outcome has readings (a) reward rate (text and legend), under both M2 readings;\n    (b) task performance in % with sessions of performance above 5% only, as the code does\n    (perf_to_test = \"performance\", query \"performance > 5\"). Outcome values are raw, as in the\n    code; the legend's per-mouse normalization is shown as a variant. Reproduced when, under one\n    reading, all three",
 "new_string": "    features\"), against the session's reward rate (text and legend) under both M2 readings,\n    minus the mouse's pre-stroke median (\"all data is normalized per-mouse by subtracting the\n    pre-stroke baseline median\", Figure 1I legend), Spearman, early sessions of all groups\n    pooled. The code's choice, raw task performance in % with sessions of performance above 5%\n    only (perf_to_test = \"performance\", query \"performance > 5\"), departs from the legend and is\n    shown as a variant that does not decide the outcome. Reproduced when, under one M2 reading,\n    all three"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "  criterion: As fig1i-early-feature-correlations, on late sessions. Reproduced when, under one\n    reading, rotation range",
 "new_string": "  criterion: As fig1i-early-feature-correlations, on late sessions. Reproduced when, under one M2\n    reading, rotation range"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent**

Next: fig2e statement, figs3 threshold, figs5 reading, fig5 contralesional nuclei, fig6gh.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "  statement: Late after stroke, Rehab mice had enhanced responses in contralesional sensorimotor\n    and premotor areas compared with Stroke mice.",
 "new_string": "  statement: Rehab mice had enhanced responses in all contralesional sensorimotor and premotor\n    areas compared with Sham or Stroke mice, particularly in the late phase."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "difference at BH p < 0.05 for seven of them (all but MOs-medial_L). Reproduced when",
 "new_string": "difference at BH p < 0.05 for seven of them (all but MOs-medial_L), and late Sham against Rehab\n    differences only for SSp-nose+mouth_L and SSp-ul_L, so the late Rehab - Stroke contrast is the\n    one tested. Reproduced when"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "a grasp is kept\n    when its distance is at or below the median distance",
 "new_string": "a grasp is kept\n    when its distance is below the median distance"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    at p < 0.05 (Figure S5 legend), on per-mouse normalized counts in the ipsilesional basal\n    ganglia and on total brainstem density. Reproduced when neither test has p < 0.05.",
 "new_string": "    at p < 0.05 (Figure S5 legend), on per-mouse normalized counts in the ipsilesional basal\n    ganglia (Figure S5B) and on total density (Figure S5C). The Results call S5C the brainstem,\n    the legend \"Total BDA+ fiber density in the brain\"; both readings are computed, total\n    brainstem density and total density over all counted regions. Reproduced when the basal\n    ganglia test and the total-density test under one reading have p >= 0.05."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    0.05 (Figure 5 legend). Reproduced when, for at least six of the seven, neither stroke group\n    mean exceeds the Sham mean with a significant test; not reproduced when three or more show a\n    significant increase.",
 "new_string": "    0.05 (Figure 5 legend). The text names these seven as the targets with reduced or unchanged\n    density. A nucleus counts as increased when the test has p < 0.05 and a stroke group mean\n    exceeds the Sham mean. Reproduced when none of the seven is increased; partially reproduced\n    when one or two are; not reproduced when three or more are."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "lamina IX is read as the 8-9 group. Reproduced when, in the distal cord, Stroke is above\n    Sham with corrected p < 0.05 in laminae 4-5 or 6-7, and neither stroke group is above Sham\n    with corrected p < 0.05 in laminae 8-9 at either level; partially reproduced when Stroke is\n    highest in 4-5 and 6-7 without significance and the 8-9 part holds.",
 "new_string": "lamina IX is read as the 8-9 group. The text cites Figure 6H, the distal cord, for laminae\n    IV-V and VI-VII. Reproduced when, in the distal cord, Stroke is above Sham with corrected p <\n    0.05 in both laminae 4-5 and 6-7, and neither stroke group is above Sham with corrected p <\n    0.05 in laminae 8-9 at either level; partially reproduced when the 8-9 part holds and Stroke\n    is above Sham with corrected p < 0.05 in one of 4-5 and 6-7, or is highest in both without\n    significance."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'echo {}; sed -n "/^checks:/,\$p" {} | head -20'
```

```
claims/adams-2017.yaml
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 
[... 23 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    rewarded trials with reward rate (both M2 readings) as a variant. Reproduced when neither\n    correlation has p < 0.05 for task performance in %.",
 "new_string": "    rewarded trials with reward rate (both M2 readings) as a variant. Reproduced when neither\n    correlation has p < 0.05 for task performance in %. The Discussion says midline-crossing\n    sprouting \"was negatively correlated to functional outcome parameters (Figure 6E)\"; the\n    Results and the legend are followed, and the sign of r is reported."
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  cat >> claims/panzeri-2025.yaml <<'EOF'
checks:
- date: 2026-12-13
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header M3, fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab. Removed model reading (b), post-stroke sessions minus the pre-stroke median. The Figure 1F and 1G legends count n=163 sessions, which includes the 61 pre-stroke sessions, and no passage says these values are baseline-subtracted; the reading was not the paper's. The per-session model is now the single reading (a).
  - fig1i-early-feature-correlations, fig1i-late-only-rotation. The criterion took raw outcome values from the code and showed the legend's per-mouse normalization as a variant. The Figure 1I legend says all data is normalized per mouse by subtracting the pre-stroke median, and the Methods come before the code (protocol, step 2), so reward rate minus the pre-stroke median is now the main reading and the code's raw performance with sessions above 5% is a variant that does not decide.
  - fig2e-rehab-sensorimotor-maps. The statement said only "compared with Stroke mice" and only the late phase; the paper says "all sensorimotor and premotor areas compared to Sham or Stroke animals ... particularly in the chronic, late stage". Restated. The criterion now says why the late Rehab - Stroke contrast is the one tested (Table S1 lists late Sham against Rehab differences for two of the eight ROIs only).
  - figs3-matched-grasps. A grasp was kept at or below the median distance; the Methods keep grasps "with SBD below this threshold". Changed to below.
  - figs5-overall-density-unchanged. The criterion read Figure S5C as total brainstem density, but its legend says total density in the brain, while the Results say brainstem. Both readings are now named.
  - fig5-contralesional-nuclei-not-increased. The criterion allowed one of the seven nuclei to be increased and left two increases undecided. The text names these seven nuclei as the targets with reduced or unchanged density, so the claim now holds when none is increased, is partial for one or two, and fails for three or more.
  - fig6gh-laminar-sprouting. The criterion accepted significance in laminae 4-5 or 6-7; the text says sprouting was prominent in both, so both are now required for reproduced and one for partial.
  - fig6e-segment-sprouting-uncorrelated. Noted that the Discussion says midline-crossing sprouting was negatively correlated with outcome (Figure 6E), against the Results; the Results are followed.
  - Checked without change. Every quote, p-value and interval passes tools/claims_check.py. All tolerances equal the distance to the farther printed interval bound, the stated SEM, or 10%, as stated. The Table S1 rows cited for fig1h, fig2d, fig4b, figs1cd, figs3 and figs4 match their p-values and support the readings named for the mislabelled contrasts.
  - Open. The code at Wahl-lab/Panzeri_ContralesionalStroke 1b59823 was not reopened in this check; the code details cited in the header and criteria (model formulas, lags, folds, response frames, mouse_id filter) are taken as the first reader recorded them.
  - Open. The R model formula and the dF/F equations are images missing from the text, and the main-text PDF is not under paper/; M3 and M4 rest on the legends and the code.
  - Open. fig3b-prestroke-model-contributions, fig5e-ipsilesional-ventral-sprouting and fig3d-unique-variance-localized use thresholds and summaries the paper does not define ("dominant", "substantially", the heatmap fractions). Each criterion says these are fixed here, and outcomes rest on them.
  - Open. Several group sizes for histology differ between legends (Stroke 7 in Figure 5B, 9 in Figures 6B and S5B), and the brainstem summary statistics are printed as "± 0.0". The author must take the mice the dataset holds and report the counts.
EOF
python tools/claims_check.py claims/panzeri-2025.yaml paper/10.1101-2025.11.24.690099.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/panzeri-2025.yaml | grep -n "  - .*: " ; git status --short
```

```
M claims/panzeri-2025.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
```

**Agent**

The checker reports `claims/panzeri-2025.yaml: 45 claims, 45 quotes, 86 statistical values, 0 problems`. That was the result both before and after my edits. Nothing is committed.

**Changes, by claim**
- **M3 header, fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab:** I removed model reading (b), which used post-stroke sessions with the pre-stroke median subtracted. The legends count n=163 sessions, which includes the 61 pre-stroke sessions, and no passage says these values are baseline-subtracted. The per-session model on raw values is now the only reading.
- **fig1i-early-feature-correlations, fig1i-late-only-rotation:** The legend says "all data is normalized per-mouse by subtracting the pre-stroke baseline median". The Methods and legends rank above the code, so the normalized reward rate is now the main reading. The code's raw performance (sessions above 5% only) is kept as a variant that does not decide the outcome.
- **fig2e-rehab-sensorimotor-maps:** The statement now says "compared with Sham or Stroke mice, particularly in the late phase", as the paper does. The criterion now explains why the late Rehab minus Stroke contrast is the one tested, using Table S1.
- **figs3-matched-grasps:** The criterion kept grasps "at or below" the median distance. The Methods say "below", so I changed it.
- **figs5-overall-density-unchanged:** For Figure S5C, the Results say brainstem and the legend says "brain". Both readings are now named.
- **fig5-contralesional-nuclei-not-increased:** The criterion allowed one of the seven nuclei to be increased and left two increases undecided. The paper names all seven as reduced or unchanged. It is now: reproduced when none is increased, partial for one or two, not reproduced for three or more.
- **fig6gh-laminar-sprouting:** The criterion required laminae IV–V "or" VI–VII. The text says sprouting was prominent in both, so both are now required for reproduced and one is enough for partial.
- **fig6e-segment-sprouting-uncorrelated:** I added a note that the Discussion says this correlation was negative, which contradicts the Results. The Results are followed.

All quotes, p-values, intervals and tolerances check out. The Table S1 readings for the mislabelled contrasts (fig1h finger bend, fig2d late ipsilesional M1, fig4b) also hold.

**Still open (recorded under `checks`)**
- I did not reopen the linked code repository. The code details in the file are taken from the first reader's record.
- The R model formula and the ΔF/F equations are images missing from the text, and the main-text PDF is not in `paper/`.
- fig3b, fig3d and fig5e use thresholds and summaries the paper does not define. Each criterion says so.
- Histology group sizes differ between legends (Stroke n=7 in one figure, n=9 in others). The brainstem means are printed as "± 0.0", so their tolerances are 10% of the value.

**Ready:** yes. The last check entry has `ready: true`.

`git status` shows untracked dotfiles plus `.idea`, `.vscode` and `scripts` in the repo root that I did not create. I left them alone.

## End of run

32 turns, 3 minutes, $1.60 at API prices, result: success.
