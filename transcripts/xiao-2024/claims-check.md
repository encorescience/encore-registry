# xiao-2024 · claims-check · run 48237090364

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i xiao; cat claims/xiao-2024.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/xiao-2024.yaml; grep -n "Reader" -A60 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '103,260p' docs/protocol.md
```

```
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
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now read the paper and claims.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-024-01631-5.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-024-01631-5.txt",
 "offset": 161
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the claims file.

**Agent calls Read**

```json
{
 "file_path": "claims/xiao-2024.yaml"
}
```

```
1	# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
2	# responses in macaque visual cortex follow eye movements during natural vision",
3	# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
8	# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
9	# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
10	# result rests on it. No PDF was provided and no figure page was opened; no number below is read
11	# from a figure.
12	#
13	# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
14	# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
15	# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
16	# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
17	# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per
18	# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset
19	# files; they were not opened.
20	#
[... 766 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 120 git clone -q https://github.com/willwx/free_viewing fv 2>&1 | tail -2; cd fv 2>/dev/null && git checkout -q 8b0c4af8e93d2855696dd46644ba107660038ae3 && ls
```

```
Analysis
Image_features
Postprocessing
README.md
Summary
db
lib
test_data
test_results
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/fv; ls Analysis Summary; for f in Analysis/script_1a*.ipynb; do python -c "
import json,sys;nb=json.load(open('$f'))
for c in nb['cells']:
  s=''.join(c['source'])
  if c['cell_type']=='code': print('-----');print(s)
" ; done | grep -n -i -B3 -A12 "face.*face\|f2f\|prev\|adapt" | head -150
```

```
Analysis:
run_one_sess_0_preproc.sh
run_one_sess_1_fig1.sh
run_one_sess_2_fig2.sh
run_one_sess_3_fig3.sh
run_one_sess_4_fig4.sh
run_one_sess_5_fig5.sh
run_one_sess_6_fig6.sh
run_one_sess_7_fig7.sh
run_one_sess_all_main.sh
run_one_sess_hier_group.sh
script_0a_shared_processing.ipynb
script_0b_spike_density_function.ipynb
script_0c_select_fix_sacc.ipynb
script_1a_face_specific.ipynb
script_1b_face_specific_match_control.ipynb
script_2a_self_consistency.ipynb
script_2b_self_consistency_match_control.ipynb
script_2c_fix0_self_consistency.ipynb
script_2d_rsc_1pt.ipynb
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fv; dump(){ python -c "
import json,sys;nb=json.load(open(sys.argv[1]))
for c in nb['cells']:
  if c['cell_type']=='code': print('-----');print(''.join(c['source']))
" "$1"; }; dump "Summary/Fig 3h - RSC by region.ipynb" | grep -n -i -A3 "sided\|altern\|within\|between\|pres" | head -60; echo ====; dump Analysis/script_5a_vision_model.ipynb | grep -n -i -B2 -A4 "t_win\|latency" | head -60
```

```
34:stat_tests = (('Previous', 'Current', 'two-sided'),)  # population-level stat tests
35------
36-unit_df = {'Session': [], 'Unit': []}
37-results = {k: [] for k in ('current_rsc', 'previous_rsc')}
--
110:        ax.fill_between(ts, *spread, ec='none', fc=color, alpha=0.1, zorder=1.95+icond/10)
111-
112-ybound = (0, .2)
113-ymax = plot_region_tests(
====
26-# response windows
27-# - one (long) window, if > 0
28:t_win  =   0
29-# - OTHERWISE, sliding window
30-t_pre  = 200
31-t_post = 375  # inclusive, but window must fit fully in range
32-t_step =  10
--
56-proc_dir = preproc_dir
57-
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fv; grep -n "5a\|t_win" Analysis/run_one_sess_*.sh | head; python -c "
import json,sys;nb=json.load(open('Summary/Fig 6b - Model fit.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code': print('-----');print(''.join(c['source']))
" | head -80
```

```
Analysis/run_one_sess_5_fig5.sh:6:# Fig. 5a-c; see run_one_sess_hier_group.sh
Analysis/run_one_sess_6_fig6.sh:8:# - prereq: MWA with t_win=1 (equiv. to no MWA, but has the expected data format)
Analysis/run_one_sess_6_fig6.sh:13:script=5a_vision_model
Analysis/run_one_sess_6_fig6.sh:19:   papermill -p sess_name ${SESS} -p t_win 200 -p sdf_suffix -mwa_1 -p ifix_sel $ifix -p output_dir "$OUT_DIR_" script_${script}.ipynb "$OUT_DIR_"/log_${script}-${SESS}.ipynb
Analysis/run_one_sess_6_fig6.sh:34:flags=( -p t_aln fix_on -p t_win 200 -p ifix_sel 2 -p select_saccades False -p sdf_suffix -mwa_1 -p output_dir "$OUT_DIR2" )
Analysis/run_one_sess_hier_group.sh:5:# Results from here underlie Fig. 5a-c and derive, via scripts in Postprocessing/,
Analysis/run_one_sess_hier_group.sh:18:#    - Fig. 5a-c
Analysis/run_one_sess_hier_group.sh:19:#    - These scripts: 1a 2d 2e 5a 6a 6b (only fix-on latencies)
Analysis/run_one_sess_hier_group.sh:45:#    Used in: 1a 5a 7a
Analysis/run_one_sess_hier_group.sh:56:flags=( -p sdf_suffix "$sfx" -p latency_path '../db/per_hier_unit_latency-fix_on.csv.gz' -p t_aln fix_on -p t_win 200 -p ifix_sel 2 -p select_saccades False -p sdf_suffix -mwa_1-hg -p output_dir "$OUT_DIR2" )
-----
import sys
from pathlib import Path

import h5py as h5
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fv; grep -l -i "within\|x2\|between" Summary/*.ipynb; grep -rn -i "x2\|ext.*2a\|within.pres\|same_pres\|diff_pres" Summary/*.ipynb Analysis/run_*.sh | head -20
```

```
<persisted-output>
Output too large (909.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11b59898-3e28-4ae2-943a-faf691fb5593/tool-results/bgb3npti2.txt

Preview (first 2KB):
Summary/Fig 1bf - Example Behavior and Responses.ipynb
Summary/Fig 1cde - Behavior Stats.ipynb
Summary/Fig 1g - Mean PSTH.ipynb
Summary/Fig 2b - Face selectivity.ipynb
Summary/Fig 2ce, x1 - Face-selective PSTHs.ipynb
Summary/Fig 3bc - Fixation specificity.ipynb
Summary/Fig 3efg - Illustrate return-fixation self-consistency.ipynb
Summary/Fig 3h - RSC by region.ipynb
Summary/Fig 4a - RSC precision.ipynb
Summary/Fig 4c, x3 - Trial-level SC.ipynb
Summary/Fig 5ab - Latency distribution.ipynb
Summary/Fig 5c - Latency comparison.ipynb
Summary/Fig 5ef - Face-specific match control and neuron stats.ipynb
Summary/Fig 5hi - RSC neuron-level stats.ipynb
Summary/Fig 6b - Model fit.ipynb
Summary/Fig 6de - Illustrate Inferred RFs.ipynb
[... 6 more lines not kept]
```

**Agent**

The paper's code is cloned. It confirms the FSI exclusion rule and the Fig. 6b window. Now I'll make the edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  - quantity: monkeys\n    value: 13\n    tolerance: 1.3",
 "new_string": "  - quantity: monkeys\n    value: 13\n    tolerance: 0"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  criterion: Count sessions and distinct subjects; sum session recording durations; count the\n    fixations the dataset holds. The paper",
 "new_string": "  criterion: Count sessions and distinct subjects; sum session recording durations; count the\n    fixations the dataset holds. The subject count is a small integer and must match exactly, as in\n    areas-per-monkey. The paper"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  depends_on:\n  - fig2b-face-neurons\n  statistics:\n  - test: two-tailed permutation test per neuron, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR (two-stage Benjamini-Krieger-Yekutieli)\n    n: 6,312 neurons\n  expected:",
 "new_string": "  depends_on:\n  - fig2b-face-neurons\n  expected:"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    r ≥ 0.1 and significantly above zero ( Fig. 3b ).\n  statistics:\n  - test: one-tailed permutation test per neuron, FDR-corrected (selection threshold)\n    p: 0.01\n    p_relation: \"<\"\n  expected:",
 "new_string": "    r ≥ 0.1 and significantly above zero ( Fig. 3b ).\n  expected:"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  - fig3b-visually-selective\n  statistics:\n  - test: one-tailed permutation test per neuron, return against same-image self-consistency\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n    n: 26,975 neurons\n  expected:",
 "new_string": "  - fig3b-visually-selective\n  expected:"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  - fig2b-face-neurons\n  statistics:\n  - about: unmatched saccades, per neuron\n    test: one-tailed Mann-Whitney U test, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  - about: matched saccades, per neuron\n    test: one-tailed Wilcoxon test on paired samples, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  criterion:",
 "new_string": "  - fig2b-face-neurons\n  criterion:"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    inputs.\n  depends_on:\n  - fig3b-visually-selective\n  statistics:\n  - test: one-tailed permutation test per neuron, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  criterion:",
 "new_string": "    inputs.\n  depends_on:\n  - fig3b-visually-selective\n  criterion:"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    time courses T (both readings), means per monkey then over monkeys per area (C). The population\n    test of C on current minus previous, two-sided in the code's Summary/Fig 3h with the sign\n    giving the direction (the legend says one-tailed in each direction). Reproduced",
 "new_string": "    time courses T (both readings), means per monkey then over monkeys per area (C). The population\n    test of C on current minus previous, one-tailed in each direction as the Fig. 3h legend says\n    (main reading); the code's Summary/Fig 3h runs one two-sided test with the sign giving the\n    direction, run as a variant. Reproduced"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    and pairs across presentations, pooled over areas as in Extended Data Fig. 2a. Reproduced when\n    both pair types show significant current-above-previous bins after onset; partially reproduced\n    when one does.",
 "new_string": "    and pairs across presentations. Whether Extended Data Fig. 2a pools areas or shows them\n    separately is open (the legend does not say, and the code's Summary folder has no notebook for\n    this panel); both are run. Reproduced when, under one reading (pooled, or every area), both\n    pair types show significant current-above-previous bins after onset; partially reproduced\n    when one does."
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  - quantity: zeroth minus nonzeroth, return-fixation self-consistency\n    value: 0.03\n    tolerance: 0.003",
 "new_string": "  - quantity: zeroth minus nonzeroth, return-fixation self-consistency\n    value: 0.03\n    tolerance: 0.005"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    1). Whether the difference is of means or medians is open; both are reported. Reproduced when",
 "new_string": "    1). Whether the difference is of means or medians is open; both are reported. The tolerance on\n    the 0.03 difference is 0.005, half a unit of the printed precision, since 10% (0.003) is\n    smaller than the rounding of a one-digit value. Reproduced when"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    excluded, clipped to 0 to 1) squared (Methods, Computational model). Responses in the 200-ms\n    window after latency (L).",
 "new_string": "    excluded, clipped to 0 to 1) squared (Methods, Computational model). Responses in the 200-ms\n    window after latency (L); the Methods do not name the window for Fig. 6b, and the code sets it\n    (Analysis/run_one_sess_6_fig6.sh runs script_5a with t_win 200; Summary/Fig 6b uses the\n    rsc_1pt return self-consistency as the ceiling for both fixation types)."
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    Fig. 6d from Pa array 1 (Summary/Fig 6de names it). Extent is read as the Gaussian FWHM\n    (2.355 x sqrt(ab), Extended Data Fig. 8 legend). Agreement with conventional mapping needs the\n    flashed-stimulus mapping sessions; it holds when, for the arrays with both, the median model\n    RF centre lies within the m.a.d. of the conventional centre.",
 "new_string": "    Fig. 6d from Pa array 1 (Summary/Fig 6de names it). What \"about 3 dva across\" measures is open;\n    the readings are (a) the Gaussian FWHM (2.355 x sqrt(ab), the RF size measure of the Extended\n    Data Fig. 8 legend) and (b) twice the geometric-mean Gaussian s.d.; either within tolerance\n    holds. Agreement with conventional mapping needs the flashed-stimulus mapping sessions; the\n    paper gives no test of \"consistent\", so the rule here is chosen, not the paper's: it holds\n    when, for the arrays with both, the median model RF centre lies within the m.a.d. of the\n    conventional centre."
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    significant bins within -50 to 0 ms; the midpoint peak time and the RF 1 and RF 2 peak times\n    are reported per area (the expansion part holds when the midpoint peaks within one bin of\n    either). For history integration the paper names no test; the same test on RF 1 original\n    minus adjusted match after saccade onset is reported as a check, and the claim's history part\n    holds when it finds no significant bin after 50 ms.",
 "new_string": "    significant bins within -50 to 0 ms; the midpoint peak time and the RF 1 and RF 2 peak times\n    are reported per area (the expansion part holds when the midpoint peaks within one bin of\n    either; this margin is chosen here, the paper gives none). For history integration the paper\n    names no test and judges by eye (solid against dashed green lines); the same test on RF 1\n    original minus adjusted match after saccade onset is reported as a check, and the claim's\n    history part holds when it finds no significant bin after 50 ms (a cut chosen here). The\n    adjustment is fitted to the RF 1 courses themselves, so this check is weak, and the curves are\n    shown."
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "    as a 50-ms moving-average spike density sampled every 10 ms from -375 to 375 ms around\n    fixation onset, normalised",
 "new_string": "    as a 50-ms moving-average spike density sampled every 10 ms from -375 to 375 ms around\n    fixation onset (script_1a, sdf_suffix -mwa_50, t_step 10; the Methods give no binning for\n    these time courses), normalised"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -20'; cd $TMPDIR/fv; python -c "
import json;nb=json.load(open('Summary/Fig 5ab - Latency distribution.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code': print(''.join(c['source']))
" | grep -n -i "unit_sel\|csv\|more" | head
```

```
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
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 30 more lines not kept]
```

**Agent**

Code confirms the Fig. 5a,b inputs. I'll add the check entry.

**Agent calls Bash**

```bash
cd  cat >> claims/xiao-2024.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig3b-visually-selective, fig3c-gaze-specific, fig2b-few-fsi-differ, fig5f-no-individual-face-prediction, fig5hi-no-individual-feature-prediction. Removed the statistics entries. Each was the per-neuron significance threshold used to count neurons (the protocol's example of a method, not a result); every criterion still names the test, so nothing an attempt needs was lost. The population-level per-bin tests of fig2e, fig3h, fig6f and fig7d are results and stay.
  - dataset-scale. Tolerance on the 13 monkeys set to 0 (was 1.3); a subject count is a small integer, judged exactly as in areas-per-monkey.
  - fig3h-gaze-specific-dynamics. The Fig. 3h legend says one-tailed tests in each direction, while the criterion did not say which reading is the main one. Under the protocol the paper comes before its code, so the legend's tests are now the main reading and the code's two-sided test (Summary/Fig 3h, stat_tests 'two-sided') is a variant.
  - ed2a-within-between. The criterion said Extended Data Fig. 2a pools areas; neither the legend nor the code (no Summary notebook for that panel) says so. Pooled and per-area readings are now both named.
  - ed2bc-zeroth-vs-nonzeroth. The tolerance on the 0.03 difference went from 0.003 to 0.005 (half a unit of the printed precision), with the reason stated; 10% was finer than the rounding of a one-digit value.
  - fig6b-models-predict-free-viewing. The Methods name the fixed window for Figs. 2b, 3b, 3c and 5b, and for 6c and 6d, but not for 6b. The criterion now cites the code that sets it (run_one_sess_6_fig6.sh, t_win 200) and says the Methods leave it open.
  - fig6d-example-rf. Reading "about 3 dva across" as the FWHM was a choice the paper does not make. FWHM and twice the s.d. are now named as readings. The agreement rule with conventional RFs is now marked as chosen here.
  - fig7d-no-expansion-limited-prediction. The one-bin margin for the midpoint peak and the 50-ms cut for history are now marked as chosen here. The criterion notes that the match adjustment is fitted on the RF 1 courses, which makes the history check weak.
  - fig2e-face-responses-follow-fixation. The 50-ms moving average sampled every 10 ms is now cited to script_1a, with a note that the Methods give no binning for these courses.
  - Verified against the code at the cited commit. The FSI excludes face fixations followed by a face fixation (script_1a, fix_is_face & ~next_fix_is_face). The face-to-face against nonface-to-face test is two-sided (script_1a stat_tests_sacc). Fig. 5a,b use fixation_selective units and fix_on_latency-more. All three match the criteria.
  - Open. Several judging rules the paper does not give remain this file's choices and are labelled so in each criterion. These are the fig1g windows, the fig2e-face-adaptation window, "remained different" in fig4c, "similar" in fig6b, and the partial-reproduction thresholds.
  - Open. fig5c sets the tolerance on the mean difference (19 ms) to the stated s.d. across neurons (29 ms), as the protocol's "stated spread" allows. That tolerance is wide for a mean over 787 neurons. The one-tailed Wilcoxon test in the criterion keeps the claim's direction.
  - Open. Some minor findings have no claim: Fig. 5h left (neuron-level current against previous), Extended Data Fig. 3 (other presentation durations), Extended Data Fig. 6 (RF mapping validated on simulated responses) and Extended Data Fig. 8 (RF summary per array). None is a main finding.
EOF
python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt; grep -n " — \|rather" claims/xiao-2024.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "so the rule here is chosen, not the paper's: it holds",
 "new_string": "so the rule here is chosen, not the paper's. It holds"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt; grep -n "—\|rather" claims/xiao-2024.yaml | head; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  - Open. Some minor findings have no claim: Fig. 5h",
 "new_string": "  - Open. Some minor findings have no claim. These are Fig. 5h"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt; grep -nE "^\s+- [^'\"]*: " claims/xiao-2024.yaml | sed -n '/checks/,$p' | head; python -c "import yaml;d=yaml.safe_load(open('claims/xiao-2024.yaml'));print(all(isinstance(c,str) for c in d['checks'][-1]['changes']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `xiao-2024` is ready for an attempt. I made nine corrections. The rest of the file, including all 28 claims, agrees with the paper and with its code (`willwx/free_viewing` at 8b0c4af), which I cloned to check the points the criteria cite. Nothing was committed.

**Checker:** `claims/xiao-2024.yaml: 28 claims, 28 quotes, 17 statistical values, 0 problems`. Before my edits it read 23 statistical values; the drop to 17 is the removed thresholds below.

**Changes, by claim**
- **`fig3b-visually-selective`, `fig3c-gaze-specific`, `fig2b-few-fsi-differ`, `fig5f-no-individual-face-prediction`, `fig5hi-no-individual-feature-prediction`:** I removed their `statistics` entries. Each was the per-neuron significance cut used to count neurons, which the protocol treats as a method, not a result. Each criterion still names the test.
- **`dataset-scale`:** the tolerance on the 13 monkeys is now 0 (it was 1.3). A subject count is a small integer and is judged exactly, as in `areas-per-monkey`.
- **`fig3h-gaze-specific-dynamics`:** the main reading is now the legend's one-tailed tests in each direction. The code's two-sided test becomes a variant, since the paper comes before its code.
- **`ed2a-within-between`:** the criterion said the panel pools areas, but neither the legend nor the code says so. Both readings, pooled and per area, are now named.
- **`ed2bc-zeroth-vs-nonzeroth`:** the tolerance on the 0.03 difference is now 0.005 (it was 0.003), half a unit of the printed precision. The reason is stated.
- **`fig6b-models-predict-free-viewing`:** the Methods do not give the 200-ms window for Fig. 6b. The criterion now cites the code that sets it and says the Methods leave it open.
- **`fig6d-example-rf`:** "about 3 dva across" is now open between two readings, the Gaussian FWHM and twice the s.d. The test of agreement with conventionally mapped RFs is marked as chosen here, not taken from the paper.
- **`fig7d-no-expansion-limited-prediction`:** the one-bin margin and the 50-ms cut are marked as chosen here. A note says the history check is weak, because the adjustment is fitted on the same RF 1 curves it compares.
- **`fig2e-face-responses-follow-fixation`:** the time-course binning is now cited to the code (`script_1a`), since the Methods give none.

**Confirmed in the code with no change needed:** the FSI excludes face fixations followed by a face fixation, the adaptation test is two-sided, and Fig. 5a,b use the units and latencies the criteria name.

**Still open (recorded under `checks`)**
- Several pass/fail rules are the file's own choices, not the paper's, and each criterion labels them so. They cover the Fig. 1g windows, the adaptation window, "remained different" (Fig. 4c), "similar" (Fig. 6b) and the thresholds for "partially reproduced".
- In `fig5c-fixation-faster-than-image`, the tolerance on the 19-ms mean is the 29-ms s.d. across neurons. The protocol allows this, but it is wide for a mean over 787 neurons; the one-tailed Wilcoxon test in the criterion still requires fixation latencies to be smaller.
- A few minor results have no claim: Fig. 5h left, and Extended Data Figs. 3, 6 and 8. None is a main finding.

## End of run

34 turns, 3 minutes, $1.39 at API prices, result: success.
