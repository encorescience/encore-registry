# liao-2023 · claims-check · run 48223114401

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i liao; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/liao-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i liao; awk '/^## Reader/,/^## [^R]/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/liao-2023.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/liao-2023.yaml paper/10.1016-j.cub.2023.04.008.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.04.008.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the main text; now the remaining legends.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.04.008.txt",
 "offset": 246,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^(Figure S|Table S|\\(?[A-H]\\) )|Kolmogorov|Supplemental|Table S1",
 "path": "paper/10.1016-j.cub.2023.04.008.txt",
 "output_mode": "content",
 "offset": 0
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '675,705p;825,845p;968,1000p;1043,1055p;1205,1213p' paper/10.1016-j.cub.2023.04.008.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the claims file.

**Agent calls Read**

```json
{
 "file_path": "claims/liao-2023.yaml"
}
```

```
1	# Claims for Liao & Kleinfeld (2023), Current Biology 33, "A change in behavioral state switches the
2	# pattern of motor output that underlies rhythmic head and orofacial movements",
3	# doi:10.1016/j.cub.2023.04.008, on dandiset 000540.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The accepted author manuscript in PubMed Central (PMC10225163, JATS flattened to text):
8	# Summary, Introduction, Results, Discussion, STAR Methods (including the model) and the main figure
9	# legends; and the publisher's Supplemental Information (mmc2.pdf, pages 24 to 34, as text): the
10	# legends of Figures S1 to S4 and Table S1. The reference list is empty in the text, so reference 92
11	# (cited for the MATLAB analysis code) could not be resolved. Table S1 (implants per rat) is garbled in
12	# the text: its rat identifiers (SLR...) survive, but its columns cannot be assigned to muscles, so no
13	# claim rests on it. No figure page was opened; no number below is read from a figure.
14	#
15	# Code read. None. The paper links no analysis code. Its Data and code availability says the data
16	# "will be available at https://datadryad.org/" and the model code "at https://github.com/" upon
17	# publication, naming no repository; the data are on DANDI (000540). Spectral analysis used Chronux
18	# (chronux.org), a general toolbox, not read in this run; where a criterion names a coherence and its
19	# 0.95 confidence level, these are Chronux's multitaper coherence (coherencyc) and its confidence
20	# level, as the paper names that toolbox. Every other method detail below is from the STAR Methods,
[... 802 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/liao-2023.yaml 2>/dev/null; ls claims | head; grep -l "checks:" claims/*.yaml | head -3
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.cub.2023.04.008
title: A change in behavioral state switches the pattern of motor output that underlies rhythmic head
  and orofacial movements
datasets:
- archive: dandi
  id: '000540'
  relation: primary
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
claims/adams-2017.yaml
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A12 "^checks:" claims/adams-2017.yaml | head -30
```

```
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
```

**Agent**

The checker passes (31 claims, 0 problems). I've read the paper and the claims; now making the corrections I can show from the paper.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "  - quantity: foraging minor component mean\n    value: 5.5\n    tolerance: 0.55\n    unit: Hz\n  - quantity: foraging main component relative amplitude",
 "new_string": "  - quantity: foraging minor component mean\n    value: 5.5\n    tolerance: 0.55\n    unit: Hz\n  - quantity: foraging minor component SD\n    value: 1.8\n    tolerance: 0.18\n    unit: Hz\n  - quantity: foraging main component relative amplitude"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "frequencies, each at p < 0.001 with foraging higher. Reproduced when, under one reading of S and\n    of the test, the four means and SDs are within tolerance and at least 29 rats are significant;\n    partially reproduced when foraging is higher than rearing in most rats but the values miss.",
 "new_string": "frequencies, each at p < 0.001 with foraging higher. Reproduced when, under one reading of S and\n    of the test, the means and SDs of the foraging main component and of the rearing component are\n    within tolerance and at least 29 rats are significant; the minor foraging component (mean, SD)\n    and the relative amplitude are reported against their expected values but do not decide.\n    Partially reproduced when foraging is higher than rearing in most rats but the values miss."
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "trial's length), (2) what an \"event\" is (readings, time points; contiguous state epochs, counted\n    at their onset), (3) bin width (1 s, a plotting choice). Reproduced when, under one reading,\n    foraging probability exceeds rearing probability in every bin of the final quarter of the\n    approach and the foraging probability rises toward the find (Spearman correlation with time to\n    find negative, p < 0.05).",
 "new_string": "trial's length), (2) what an \"event\" is (readings, time points; contiguous state epochs, counted\n    at their onset), (3) bin width (1 s, a plotting choice). The paper gives no test for\n    \"dominated\"; the rule that follows is a choice made here. Reproduced when, under one reading,\n    foraging probability exceeds rearing probability in every bin of the final quarter of the\n    approach and the foraging probability rises toward the find (Spearman correlation with time to\n    find negative, p < 0.05)."
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "(b) all foraging segments pooled. Reproduced when, under one reading, coherence exceeds the\n    confidence level over at least half of 8 to 12 Hz, and its mean over 8 to 12 Hz is above its\n    mean over 1 to 5 Hz.",
 "new_string": "(b) all foraging segments pooled. The paper gives no measure of \"strongly\" and \"weakly\"; the\n    rule that follows is a choice made here. Reproduced when, under one reading, coherence exceeds\n    the confidence level over at least half of 8 to 12 Hz, and its mean over 8 to 12 Hz is above\n    its mean over 1 to 5 Hz."
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "  criterion: Per rat and state, the yaw angular velocity averaged around inspiration onsets,\n    separately in CW and CCW epochs (Results; Figure 2D legend), then averaged over rats with SE\n    (egocentric 17/15 rats, allocentric 33/31 rats in foraging/rearing; rearing epochs under 0.4 s\n    left out). Open, how an epoch",
 "new_string": "  criterion: Per rat and state, the yaw angular velocity related to breathing separately in CW and\n    CCW epochs, then averaged over rats with SE (egocentric 17/15 rats, allocentric 33/31 rats in\n    foraging/rearing; rearing epochs under 0.4 s left out; Figure 2D legend). Open, the measure: the\n    Results say \"the correlation between the angular velocity of each movement and breathing\", the\n    legend \"relative to the onset of inspiration\"; readings (a) velocity averaged around\n    inspiration onsets, (b) cross-correlation of velocity with the breathing signal (lag 0 at\n    coincidence). Open, how an epoch"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "CW, (b) for CCW, (c) the mean of the two (the sentence allows each). Reproduced when, under one\n    reading, the difference is within tolerance and both peaks lie within a quarter sniff cycle of\n    onset;",
 "new_string": "CW, (b) for CCW, (c) the mean of the two (the sentence allows each). \"Close to\" onset is read as\n    within a quarter sniff cycle, a bound chosen here. Reproduced when, under one reading, the\n    difference is within tolerance and both peaks lie within a quarter sniff cycle of onset;"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    half-bandwidth 2 Hz, with the Figure 2D data (33/31 rats), in each state (opening comment, C and\n    P); the shift",
 "new_string": "    half-bandwidth 2 Hz, with the Figure 2D data (33/31 rats), in each state (opening comment, C and\n    P). The Figure 2E legend gives no segment length; readings, 4 s with 15 tapers (as Figure 2C,\n    which has the same half-bandwidth) and 5 s with 19 tapers (Figure 2A). The shift"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    cycle after onset. Reproduced when the NL and DN peak lags",
 "new_string": "    cycle after onset, a measure chosen here (the legend gives none). Reproduced when the NL and DN\n    peak lags"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    confidence level (Figure 5B legend; opening comment, C and S for segment states). Reproduced when,\n    for all five muscles, coherence exceeds the confidence level over most (more than half) of 8 to\n    14 Hz",
 "new_string": "    confidence level (Figure 5B legend; opening comment, C and S for segment states). The share of\n    each band that must be significant is not given; more than half is a choice made here.\n    Reproduced when, for all five muscles, coherence exceeds the confidence level over more than\n    half of 8 to 14 Hz"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "  - quantity: inspiratory cluster centre\n    value: 0.96\n    tolerance: 0.096\n    unit: rad\n  - quantity: expiratory cluster centre\n    value: 4.28\n    tolerance: 0.428\n    unit: rad",
 "new_string": "  - quantity: inspiratory cluster centre\n    value: 0.96\n    tolerance: 0.785\n    unit: rad\n  - quantity: expiratory cluster centre\n    value: 4.28\n    tolerance: 0.785\n    unit: rad"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    tested here as the two largest modes of the density. Open, the density bin (readings, pi/8 and\n    pi/16).",
 "new_string": "    tested here as the two largest modes of the density. The tolerance is pi/4 (0.785 rad), half\n    the width of the pi/2 window the legend centres on each value, so a mode within it lies in the\n    paper's INS or EXP window; 10% of a phase depends on where zero is put and, for 0.96 rad, is\n    finer than either density bin. Open, the density bin (readings, pi/8 and pi/16)."
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    Kolmogorov-Smirnov test per direction. The CW result is a claim of absence, judged on this test at\n    p < 0.05. Reproduced when",
 "new_string": "    Kolmogorov-Smirnov test per direction. The CW result is a claim of absence, judged on this test;\n    the paper states no significance level, and p < 0.05 is a standard choice. \"Less evident\" is\n    judged against foraging by the KS statistic of scans pooled the same way, a comparison chosen\n    here, as the paper tests foraging per rat only. Reproduced when"
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    significant). Reproduced when, under one reading, the three counts are within tolerance (counts\n    are whole rats, so 5 and 11 must match exactly, 16 within one); partially reproduced when two are.",
 "new_string": "    significant). Reproduced when, under one reading, the three counts are within tolerance (counts\n    are whole rats, so 5 must match exactly, 11 and 16 within one); partially reproduced when two are."
}
```

```
The file claims/liao-2023.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  cat >> claims/liao-2023.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1h-sniff-frequency-by-state. The statement and the Figure 1H legend give the minor foraging component an SD of 1.8 Hz, which expected lacked; added (10%). The criterion said "the four means and SDs" while expected holds three means and three SDs; it now names the four that decide (foraging main and rearing) and says the minor component and amplitude are reported only.
  - fig1i-foraging-near-food. The final-quarter rule and the Spearman test are not in the paper; the criterion now says they are a choice made here.
  - fig2abc-yaw-breathing-coherence. The "at least half of 8 to 12 Hz" rule is not in the paper; marked as a choice made here.
  - fig2d-yaw-locked-both-states. The criterion used only onset-triggered averages, but the Results say "calculated the correlation between the angular velocity of each movement and breathing" while the legend says "relative to the onset of inspiration"; both are now named as readings.
  - fig2d-yaw-lag-difference. The quarter-cycle bound for "close to" onset is not in the paper; marked as a choice made here.
  - fig2e-pitch-phase-shift. The Figure 2E legend gives the half-bandwidth (2 Hz) but no segment length; the criterion now names the readings the legends allow (4 s as Figure 2C, 5 s as Figure 2A).
  - fig4d-orofacial-timing. The timing measure (lag of the largest peak) is not in the paper; marked as a choice made here.
  - fig5b-neck-coherence-significant. "More than half" of each band is not in the paper; marked as a choice made here.
  - fig6bc-two-yaw-clusters. Tolerances of 10% of a phase (0.096 and 0.428 rad) depend on where phase zero lies and the first is finer than the density bins named; both set to pi/4, half the width of the pi/2 windows the Figure 6C legend centres on 0.96 and 4.28 rad.
  - figs3ab-rearing-less-evident. The paper states no significance level for the CW absence; p < 0.05 is now called a standard choice. The comparison of rearing with foraging by pooled KS statistics is not in the paper; marked as a choice made here.
  - figs3cdef-other-features. The criterion said 11 rats must match exactly, contradicting its own tolerance of 1.1 (10 to 12); corrected to "5 exactly, 11 and 16 within one".
  - Open, not settled. Figure 2E legend says the pitch phase shift is about pi/2 while the Results say pi; fig2e-pitch-phase-shift names both and the paper does not settle it.
  - Open, not settled. The test behind "p < 0.001 across 32 of 33 rats" (Figure 1H) is not named; fig1h-sniff-frequency-by-state lists three readings.
  - Open, not settled. The EMG band-pass printed in the Methods (low pass 300 Hz, high pass 9,999 Hz) is not a usable filter; header E reads it as 300 to 9,999 Hz.
  - Open, not settled. No analysis code is linked (reference 92 cannot be resolved from the text) and Table S1 is garbled, so per-rat implant assignments rest on the Results counts only.
EOF
python tools/claims_check.py claims/liao-2023.yaml paper/10.1016-j.cub.2023.04.008.txt; grep -n " — \|rather" claims/liao-2023.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i 's/Open, the measure: the$/Open, the measure, since the/' claims/liao-2023.yaml; python tools/claims_check.py claims/liao-2023.yaml paper/10.1016-j.cub.2023.04.008.txt; grep -nE '—|rather|[^ ]: ' claims/liao-2023.yaml | grep -vE '^[0-9]+:\s*(- )?[a-z_]+: ' | head; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '280,288p' claims/liao-2023.yaml
```

```
movement and breathing was lost when the sum of the two directions is considered
  criterion: Per rat and state, the yaw angular velocity related to breathing separately in CW and
    CCW epochs, then averaged over rats with SE (egocentric 17/15 rats, allocentric 33/31 rats in
    foraging/rearing; rearing epochs under 0.4 s left out; Figure 2D legend). Open, the measure, since the
    Results say "the correlation between the angular velocity of each movement and breathing", the
    legend "relative to the onset of inspiration"; readings (a) velocity averaged around
    inspiration onsets, (b) cross-correlation of velocity with the breathing signal (lag 0 at
    coincidence). Open, how an epoch is assigned to a direction (readings, by the sign of the velocity at
    each sample; by the sign of the slow, below 5 Hz, component); the averaging window (plus and
```

**Agent**

I checked `claims/liao-2023.yaml` against the paper, made 11 corrections, and the file is ready for an attempt.

**Checker result** (run again after the edits): `claims/liao-2023.yaml: 31 claims, 31 quotes, 8 statistical values, 0 problems`

**Changes, by claim**
- **fig1h-sniff-frequency-by-state**: Added the minor foraging component's SD of 1.8 Hz (from the Figure 1H legend), which the statement implied but `expected` lacked. The criterion said "the four means and SDs", but `expected` has three of each. It now names the four values that decide (foraging main and rearing). The minor component and the relative amplitude are reported but do not decide.
- **fig6bc-two-yaw-clusters**: The tolerances were 10% of a phase angle (0.096 and 0.428 rad). That depends on where phase zero is put, and 0.096 rad is finer than the density bins the criterion names. Both are now π/4, half the width of the π/2 windows the Figure 6C legend centres on 0.96 and 4.28 rad.
- **figs3cdef-other-features**: The criterion said 11 rats must match exactly, which contradicts its own tolerance of 1.1. Corrected to "5 exactly, 11 and 16 within one".
- **fig2d-yaw-locked-both-states**: The criterion used only inspiration-triggered averages. The Results describe a correlation of velocity with breathing, and the legend says "relative to the onset of inspiration", so both are now named as readings.
- **fig2e-pitch-phase-shift**: The legend gives no segment length. The criterion now names 4 s (as in Figure 2C) and 5 s (as in Figure 2A) as readings.
- **figs3ab-rearing-less-evident**: The paper gives no significance level for the absent CW effect, so p < 0.05 is now called a standard choice. Comparing rearing with foraging by the pooled KS statistic is not in the paper, so it is now marked as a choice made here.
- **fig1i, fig2abc, fig2d-yaw-lag-difference, fig4d, fig5b-neck-coherence-significant**: Each criterion had a decision rule the paper does not give (the Spearman test, the "at least half" or "more than half" band rules, the quarter-cycle bound, the peak-lag measure). Each is now marked as a choice made here.

The other claims hold: statements, sources, statistics, expected values and the two model computations agree with the paper. I recomputed Γ_B = 19.2 and 11.8 rad/s from Eqs 30 and 31 and both give the stated shifts. Every main finding has a claim, and nothing comes from outside the paper.

**Still open** (recorded under `checks`)
- The Figure 2E pitch phase shift is about π/2 in the legend but π in the Results. The claim names both readings.
- The test behind "p < 0.001 across 32 of 33 rats" (Figure 1H) is not named. The claim lists three possible tests.
- The EMG filter as printed in the Methods (low pass 300 Hz, high pass 9,999 Hz) cannot be applied. The header reads it as a band-pass from 300 to 9,999 Hz.
- The paper links no analysis code, and Table S1 is garbled in the text.

**Ready**: yes (`ready: true`). Nothing was committed or pushed.

## End of run

28 turns, 2 minutes, $1.28 at API prices, result: success.
