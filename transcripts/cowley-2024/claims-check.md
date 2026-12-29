# cowley-2024 · claims-check · run 48254623399

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ claims/; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/cowley-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/ | grep -i cowley; grep -n "Reader" docs/protocol.md | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper | head; ls paper | wc -l; grep -rl "10.1038/s41586-024-07451-8" paper | head
```

```
10.1038-s41586-024-07451-8.supp-41586_2024_7451_MOESM1_ESM.pdf
10.1038-s41586-024-07451-8.txt
2
paper/10.1038-s41586-024-07451-8.txt
```

**Agent calls Bash**

```bash
sed -n 43,140p docs/protocol.md; python tools/claims_check.py claims/cowley-2024.yaml paper/10.1038-s41586-024-07451-8.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 140,220p docs/protocol.md
```

```
when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
[... 61 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cowley-2024.yaml"
}
```

```
1	# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
2	# "Mapping model units to visual neurons reveals population code for social behaviour",
3	# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
4	# neurons reveals population code for social behavior"; behavioural and cell population imaging
5	# data of Drosophila melanogaster).
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
7	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
10	# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
11	# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
12	# genetic lines of the silencing and imaging experiments). The figures themselves are not under
13	# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
14	# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
15	# expected number. The reference list is not in the text read; references cited by number (for
16	# example ref. 59 for the noise-corrected R2) are named by number.
17	#
18	# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6
19	# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),
20	# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class
[... 911 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-07451-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker result: 36 claims, 36 quotes, 0 problems. Now reading the rest of the paper.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=57 && NR<=400 && length($0)>0 {print NR": "$0}' 10.1038-s41586-024-07451-8.txt | awk '!seen[substr($0,index($0,": ")+2)]++' | cut -c1-6000 | head -c 90000
```

```
<persisted-output>
Output too large (87.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8acd42bf-dd6d-4fe1-aa33-2ebe7fb0efeb/tool-results/bhzatiopy.txt

Preview (first 2KB):
57: Here we compare the extent to which the 1-to-1 network better predicts frame-by-frame behavior versus other network architectures and baseline models as well as other training procedures. a . We considered different network architectures for the 1-to-1 network and compared their prediction performance to baseline models. We trained each model on control sessions only and tested on held-out test frames of control sessions. For baseline models, we considered a generalized linear model (GLM) that took as input the last 300 ms of movement history, including forward, lateral, and angular velocity (‘movement history GLM’); past song history, including Pfast, Pslow, and sine song (‘song history GLM’); as well as the male’s past visual history represented by female size, position, and rotation (‘visual history GLM’). The movement-history-GLM had good prediction of forward and lateral velocity (two leftmost plots), as expected, but failed at predicting angular velocity and song production. Its good prediction ( R 2 > 0.6 for forward velocity) stems from the fact that an animal’s forward velocity at time step t is likely similar to its forward velocity at time step t − 1 based on the physics of movement. Likewise, the song history GLM best predicted song production (three rightmost plots), as songs often occur in bouts, but failed at predicting moment-to-moment movement (three leftmost plots). Also expected was the poor prediction performance of the visual-history-GLM, whose inputs of the fictive female’s parameters likely must pass through a strong nonlinear transformation to accurately recover behavior (all orange bars are low). Next, we considered the DNN architecture of the 1-to-1 network (Fig. 1a ). We trained the 1-to-1 network on contr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'length($0)>0 {print NR": "$0}' paper/10.1038-s41586-024-07451-8.txt | awk '!seen[substr($0,index($0,": ")+2)]++' | sed -n '1,$p' > $TMPDIR/p.txt; wc -c $TMPDIR/p.txt; grep -n "" $TMPDIR/p.txt | awk -F: '{print $1": "$2": "substr($0,1,80)}' | sed -n '20,200p' | cut -c1-110
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1038-s41586-024-07451-8.txt; for n in 65 73 79 85 93 97 103 107 113; do echo "=== $n"; sed -n "${n}p" $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8acd42bf-dd6d-4fe1-aa33-2ebe7fb0efeb/tool-results/bp1jeuh31.txt"
}
```

```
1	=== 65
2	Given the mean changes in behavior due to silencing (where the mean is taken over the entire session, Extended Data Fig. 1 ), we wondered to what extent the knockout (KO) network predicted these overall changes versus training a dropout (DO) network, for which a randomly-chosen model LC unit was inactivated during training, and a noKO network, for which no inactivation of any model LC unit was performed during training. a . For each LC neuron type, we computed the average behavior across all held-out courtship frames in the test set (‘real data’). We then computed the mean behavior as predicted by the KO network across the same frames (‘KO network’). Each dot denotes one LC type (color dots) or control session (black dot); colors are indicated at left. Dashed lines are the best linear fit; the correlation ρ is taken across all LC types excluding the control sessions. The KO network has large ρ ’s across behavior outputs, indicating good prediction of overall changes. b . Same as in a except for the DO network; for evaluation, no model LC units were inactivated (i.e., dropout was used for regularization 36 ). Correlations were smaller for the DO network than for the KO network (compare ρ ’s between a and b ). However, for the movement variables, correlations for the DO network were only slightly smaller than those of the KO network. Because the DO network had no access to which LC type was silenced, this suggests that the statistics of visual inputs differed across LC types. For example, imagine if the DO network accurately predicted the behavior of control male flies, including that the male does not sing when the female is far away. Then, if silencing LC10a resulted in the male not being interested in courting the female, the female would be far away in most frames, and the DO network would correctly predict a decrease in song production, even though the DO network has no knowledge LC10a was silenced. Thus, DO training is an appropriate control to ask wh
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
f=paper/10.1038-s41586-024-07451-8.txt; for n in 89 119 125 129 135 139 141 143 145 151 157 163 167 173 177 179 181 185 191 195; do echo "=== $n"; sed -n "${n}p" $f; done > $TMPDIR/r.txt; wc -c $TMPDIR/r.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r.txt"
}
```

```
1	=== 89
2	Predicting real LC responses to artificial stimuli and predicting response magnitude. a . In addition to our own recordings, we further tested the 1-to-1 network’s neural predictions on a large number of LC neuron types whose responses were recorded in another study 31 . One caveat was that these responses were recorded from females, not males. We considered responses to artificial stimuli of laterally moving spots with different diameters and different movement directions as well as looming spots with different loom accelerations (top row). Traces denote responses averaged over repeats and flies, shaded regions denote 1 s.e.m. (some regions are small enough to be hidden by the mean traces). Data same as in Fig. 3 a of ref. 31 . b . Model LC responses from the 1-to-1 network. We fed as input the same stimuli but changed the spot to a fictive female facing forward (to better match these artificial stimuli to the fictive female stimuli on which the 1-to-1 network was trained). For visual comparison, we matched the mean and standard deviation (taken across all stimuli) of each LC type’s model responses to those of the real LC responses; we also flipped the sign of a model LC unit’s responses to ensure a positive correlation with the real LC type (flipping was only performed for LC6 and LC21). To account for adaptation effects, model LC unit’s responses decayed to their initial baseline after no change in the original responses occurred (see Methods ). Overall, it appeared that almost all the real LC neurons and model LC units respond to these artificial stimuli. Some of the best qualitative matches were LC11—where the 1-to-1 network correctly identified the object size selectivity of LC11 neurons 27 —LC15, LC17, and LC21. A failure of the model was predicting LC12 responses; this was true of our LC recordings as well ( c and Extended Data Fig. 8 ). This failure may be due to an unlucky random initialization, as networks trained with knockout over 10 training
[... 39 more lines not kept]
```

**Agent**

Read through the Results and legends. Now the Methods.

**Agent calls Bash**

```bash
f=paper/10.1038-s41586-024-07451-8.txt; for n in 211 215 329 331 333 335 337 339 341 343 345 349 351 373 375 379 383 387 391 393 395 397 399 401 403 405 407 419 421 425 427 429 433 435 437 439 441 443 445 449 453 457; do echo "=== $n"; sed -n "${n}p" $f; done > $TMPDIR/m.txt; wc -c $TMPDIR/m.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m.txt"
}
```

```
1	=== 211
2	For all experiments, we used four- to seven-day-old virgin flies collected from density-controlled bottles seeded with eight males and eight females. Fly bottles were kept at 25 °C and 60% relative humidity. Virgin flies were housed individually and kept in behavioural incubators under a 12 h:12 h light:dark cycling; individual males were paired with a pheromone insensitive and blind (PIBL) female to encourage longer courtship sessions—see Supplementary Table 1 for more info on genotype. UAS-TNT-C was obtained from the Bloomington Stock Center. All LC split-GAL4 lines and the spGAL4 control line 33 , 49 were generously provided by M. Reiser, A. Nern and G. Rubin—see Supplementary Table 2 for more information. We note that LC10 has seven different types (LC10a–g) whose genetic lines have not all been isolated; their names come from prior cell typing based on light microscopy 12 . LC10 genetic line names have not yet been mapped to these new types identified in the connectome.
3	=== 215
4	Behavioural chambers were constructed as previously described 9 , 50 . Each recording chamber had a floor lined with white plastic mesh and equipped with 16 microphones (Extended Data Fig. 1 ). Video was recorded from above the chamber at a 60 Hz frame rate; features for behavioural tracking were extracted from the video and downsampled to 30 Hz for later analysis. Audio was recorded at 10 kHz. Flies were introduced gently into the chamber using an aspirator. Recordings were timed to be within 150 min of the behavioural incubator lights switching on to catch the morning activity peak. Recordings were stopped either after 30 min or after copulation, whichever came sooner. All flies were used; we did not use any criteria (for example, if males sang during the first 5 min of the experiment or not) to drop fly sessions from analyses. In total, behaviour was recorded and analysed from 459 pairs; the number of flies per condition were as follows:
5	=== 329
6	Joint positions for
[... 79 more lines not kept]
```

**Agent**

Main issues so far are in criteria that state choices without naming them as choices, and one invented reading of the CLIP clip rule. Checking the supplement for the LC31 lines.

**Agent calls Bash**

```bash
cd paper; pdftotext -layout 10.1038-s41586-024-07451-8.supp-41586_2024_7451_MOESM1_ESM.pdf - 2>/dev/null | grep -n -i -E "LC31|LC10|control|Table" | head -30
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-07451-8.supp-41586_2024_7451_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '217,327p' paper/10.1038-s41586-024-07451-8.txt | grep -v '^$' | tr '\n' ' '; echo; grep -n "checks:" -A3 claims/c*.yaml | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '852,880p' claims/calvigioni-2023.yaml
```

```
checks:
- date: 2026-11-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - ed1j-optotagged-tonic, criterion said the paper does not define optotagging; the Methods (In vivo
    optotagged LHA-LHb units) give the rule (responses in more than 10% of trials in the 10 ms bin, SALT
    at alpha 0.01, waveform r > 0.9), now used. The tonic rule is marked as a choice.
  - ed1j-optotagged-tonic, open, the legend gives N = 5 mice for the 165 units and N = 9 mice for the 9
    optotagged units; named in the criterion.
  - ed7g-eye-closing-airpuff, the per-trial reading was not in the paper; the code
    (Extended_Data_Fig7g_boxplots.jl) and Extended Data Fig. 7g use one count per mouse, so that
    reading is removed and the event thresholds are marked as choices.
  - ed7g-eye-closing-airpuff, open, an exact signed-rank test on 5 mice cannot reach the printed p-values
    (0.002, 0.0078); they match a 10-pair test with the code's NaN padding counted as data. The 5-mouse
    groups are judged by direction in every mouse, a choice, with the code's computation as a variant.
  - fig4f-pupil-persistent and fig4g-opto-tuning-score, tolerances changed from 10% to the s.d. that
    Supplementary Tables 5 and 6 print with each mean, as the protocol prescribes the stated spread and
    the file gave no reason for another tolerance.
[... 9 more lines not kept]
```

**Agent**

Supplement confirms two LC31 lines, and the session counts match the Methods table. Applying corrections now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    Across the 23 silenced LC types the KO network's predicted mean behaviour correlates\n    significantly with the real mean, for forward velocity and for sine song among others.",
 "new_string": "    Across the 23 silenced LC types the KO network's predicted mean behaviour correlates\n    significantly with the real mean, for forward velocity and for sine song."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    \"Outperformed\" read as a significant paired one-sided permutation test across the 23 types\n    (the legend's asterisk), 1,000 runs. The tolerance of one run is chosen here for counts out of\n    10. Reproduced when both counts are within tolerance.",
 "new_string": "    The legend does not say whether \"outperformed\" counts runs with the asterisk. Readings: (a) a\n    significant paired one-sided permutation test across the 23 types (the legend's asterisk,\n    difference in means), 1,000 runs; (b) a higher mean R2 over the 23 types. The tolerance of one\n    run is chosen here for counts out of 10. Reproduced when both counts are within tolerance under\n    one reading."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    Real responses: per fly and stimulus, dF/F0 averaged over repeats, then the peak (reading a) or\n    the mean over the stimulus period (reading b) of the trace minus the 400-ms grey pre-stimulus\n    baseline, averaged",
 "new_string": "    The paper does not say how response magnitude is measured; the measures here are chosen. Real\n    responses: per fly and stimulus, dF/F0 averaged over repeats, then the peak (reading a) or\n    the mean over the stimulus period (reading b) of the trace minus the 400-ms grey pre-stimulus\n    baseline (Methods, the blank before each moving spot sequence), averaged"
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    whether the causal smoothing filter is applied first (not said; with and without). Reproduced\n    when the KO mean is within tolerance under one reading; the DO and noKO means are reported and\n    \"similar\" holds when each is within 0.1 of KO.",
 "new_string": "    whether the causal smoothing filter is applied first (not said; with and without). Reproduced\n    when the KO mean is within tolerance under one reading; the DO and noKO means are reported and\n    \"similar\" holds when each is within 0.1 of KO (a margin chosen here; the paper gives none)."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    R2 for the movement outputs and 1 minus binary cross-entropy for song. Normalized change per\n    Methods (none minus K, divided by none minus all inactivated). Reproduced when for every unit\n    and output the single-unit normalized change is below 0.30 (the Figure 5a cut) and inactivating",
 "new_string": "    R2 for the movement outputs and 1 minus binary cross-entropy for song. Normalized change per\n    Methods (none minus K, divided by none minus all inactivated). The paper gives no cut for\n    \"little to no drop\"; the 0.30 of Figure 5a, a cut for contribution in CLIP, is used here by\n    choice. Reproduced when for every unit\n    and output the single-unit normalized change is below 0.30 and inactivating"
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    left; normalized change per unit as in fig4-single-inactivation-small, increases clipped to 1\n    as the Methods say (the Extended Data Figure 12 legend says positive differences were clipped;\n    both read as no negative contribution). Contribution at normalized change > 0.30 (Figure 5a).",
 "new_string": "    left; normalized change per unit as in fig4-single-inactivation-small. Where inactivation\n    increased performance, the Methods and the Extended Data Figure 12 legend say the change was\n    \"clipped to 1\", which the text does not explain. Readings: (a) as written, such a unit gets a\n    normalized change of 1; (b) the clip read as on a retained-performance scale, so such a unit\n    gets a change of 0. Both are run. Contribution at normalized change > 0.30 (Figure 5a)."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    each unit's mean over the sequence (code). R2 of the inactivated output against the intact\n    output; normalized change = 1 minus R2. Reproduced when the 10 weakest give a normalized change\n    below 0.30 and inactivating the other 13 gives one above 0.30 (the Figure 5a cut); partially\n    reproduced when one holds.",
 "new_string": "    each unit's mean over the sequence (Methods and code). R2 of the inactivated output against the\n    intact output; normalized change = 1 minus R2 (reading a) or 1 minus R2 divided by 1 minus the R2\n    with all units inactivated (reading b, the Methods' normalization). The paper gives no cut for\n    \"no change\" or \"large deficit\"; the 0.30 contribution cut of Figure 5a is used here by choice.\n    Reproduced when the 10 weakest give a normalized change below 0.30 and inactivating the other 13\n    gives one above 0.30; partially reproduced when one holds."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    the mean. Reproduced when LC11 and LC25 are the first two units of the CLIP order and\n    inactivating them together gives a normalized change below 0.30, while adding any third unit\n    raises it above 0.30 (reading a) or above the change for LC11 and LC25 (reading b); partially",
 "new_string": "    the mean. The paper gives no cut for \"required\"; the 0.30 of Figure 5a is used here by choice.\n    Reproduced when LC11 and LC25 are the first two units of the CLIP order and\n    inactivating them together gives a normalized change below 0.30, while adding any third unit\n    raises it above 0.30 (reading a) or above the change for LC11 and LC25 (reading b); partially"
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "place of LC31a-c. Denominators are partner types with at least one connection (the paper counts\n    538 presynaptic and 956 postsynaptic types over all 57 LC types; over the 28 is a reading).",
 "new_string": "place of LC31a-c. Denominators are partner types with at least one connection. The Methods\n    identify 538 presynaptic and 956 postsynaptic types without saying whether over the 57 LC types\n    or the 28; readings are partners of the 28 (a) and partners of the 57 (b)."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    to several; LC16, LC17 and LPLC1 contribute to angular velocity when female size varies, and\n    LC12 contributes nothing there though it does for natural courtship.",
 "new_string": "    to several; LC16, LC17 and LPLC1 contribute to angular velocity when female size varies, and\n    LC12 contributes to nothing for these sequences though it does for natural courtship."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cowley-2024.yaml",
 "old_string": "    and control (Extended Data Figure 3c pools 459 sessions) and, as a variant, over control frames\n    only (Figure 1f).",
 "new_string": "    and control (Extended Data Figure 3c pools 459 sessions; pooled frames, or the mean of the\n    per-type R2 values its dots show) and, as a variant, over control frames only (Figure 1f)."
}
```

```
The file claims/cowley-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  && cat >> claims/cowley-2024.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1gh-mean-change-prediction, statement said the correlation is significant for other outputs
    "among others"; the legend reports P < 0.002 for forward velocity and sine song only, so the
    phrase is removed.
  - extfig3d-ko-vs-do-nok-runs, the criterion read "outperformed" only as a significant test; the
    legend does not say the 8 and 5 runs are the starred ones, so a higher mean R2 is added as a
    second reading.
  - fig1f-behaviour-prediction, Extended Data Figure 3c shows one R2 per LC type, so the mean of
    per-type R2 is added as a reading beside pooled frames.
  - fig2-artificial-responses, the paper does not say how response magnitude is measured; the peak
    or mean minus the pre-stimulus blank is now marked as chosen.
  - extfig8d-linear-mapping, the 0.1 margin for "similar" is not from the paper; now marked as a
    choice.
  - fig4-single-inactivation-small, the 0.30 cut for "little to no drop" was presented as the
    Figure 5a cut; Figure 5a uses it for contribution in CLIP, so it is now marked as a choice here.
  - fig4bc-clip-contributors, the criterion read the Methods' "clipped to 1" as no negative
    contribution, which the text does not say; the literal reading (change set to 1) and the
    retained-performance reading (change set to 0) are both named and run.
  - fig4d-size-forward-sufficient-necessary, the criterion left out the Methods' normalization by
    the change with all units inactivated; added as reading b. The 0.30 cut is marked as a choice.
  - fig4e-pslow-all-but-two, the 0.30 cut for "required" is marked as a choice.
  - fig4f-simple-stimuli-contributors, statement said LC12 contributes nothing "there" (vary size);
    the paper says white squares for LC12 across Figure 4f and Extended Data Figure 7b says no change
    for the simple sequences, so the statement now says these sequences, matching the criterion.
  - fig5bc-connectome-sharing, the criterion said the 538 and 956 partner types are over all 57 LC
    types; the Methods do not say which set, so both denominators are named as readings.
  - open, extfig8b-all-runs and fig2e-ko-beats-other-networks, the paper's untrained networks share
    each run's initialisation, which is not released; the untrained comparison uses fresh
    initialisations and stays a variant.
  - open, fig4e-pslow-all-but-two takes the vary rotation sequence from the code; the legend does not
    name the sequence, and this check did not read the code.
  - open, the noise-corrected R2 of ref. 59 and the d' of ref. 58 are not specified in the text
    read (no reference list); the author must take them from the cited papers.
  - open, not covered by a claim, the Figure 3g examples of LC11 (position) and LPLC2 (size, and
    speed in vary position) and the Extended Data Figure 7a,b comparison with the female LC data of
    ref. 31; the first is not defined well enough for a criterion, the second uses data not in the
    dandiset. Neither is a main finding.
EOF
python tools/claims_check.py claims/cowley-2024.yaml paper/10.1038-s41586-024-07451-8.txt; grep -n -E "—| rather" claims/cowley-2024.yaml | head; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker line is the same before and after my changes: `claims/cowley-2024.yaml: 36 claims, 36 quotes, 12 statistical values, 0 problems`.

All quotes, sources and statistics match the paper. The counts by line agree with the Methods table, and Supplementary Table 1 confirms that LC31 has two driver lines.

**Changes, by claim**
- **fig1gh-mean-change-prediction**: I removed "among others" from the statement. The legend reports P < 0.002 only for forward velocity and sine song.
- **extfig3d-ko-vs-do-nok-runs**: the legend doesn't say that "outperformed" means a significant test. A higher mean R2 is now a second reading.
- **fig1f-behaviour-prediction**: Extended Data Figure 3c shows one R2 per LC type, so the mean of those per-type values is added as a reading beside pooled frames.
- **fig2-artificial-responses**: the paper doesn't say how response size is measured. The peak or mean minus the pre-stimulus baseline is now marked as a choice.
- **extfig8d-linear-mapping**: the 0.1 margin for "similar" is now marked as a choice.
- **fig4-single-inactivation-small, fig4e-pslow-all-but-two, fig4d-size-forward-sufficient-necessary**: the 0.30 cut was presented as the paper's. Figure 5a uses 0.30 only as the cut for a unit's contribution in the cumulative inactivation, so here it is now marked as a choice. For fig4d I also added the Methods' normalization (dividing by the change with all units inactivated) as a reading; the criterion had left it out.
- **fig4bc-clip-contributors**: the criterion read the paper's "clipped to 1" as "no negative contribution", which the paper doesn't say. Both readings are now named and run: the literal one (the change is set to 1) and the other (the change is set to 0).
- **fig4f-simple-stimuli-contributors**: the statement said LC12 contributes nothing only for the vary-size sequence. It now covers all the simple sequences, as the paper says and as the criterion already tested.
- **fig5bc-connectome-sharing**: the criterion said the 538 presynaptic and 956 postsynaptic partner types are counted over all 57 LC types. The Methods don't say whether that is over the 57 or the 28, so both are now readings.

**Still open (recorded in `checks`)**
- The paper's untrained networks share each run's starting weights, which are not released. The untrained comparison in fig2e and extfig8b therefore uses fresh starting weights and stays a variant.
- fig4e takes the vary-rotation sequence from the paper's code. I did not read the code to confirm it.
- The noise-corrected R2 (ref. 59) and the d' (ref. 58) are not spelled out in the text, and there is no reference list. The author has to take them from the cited papers.
- Two findings have no claim, and neither is a main finding:
  - The Figure 3g examples for LC11 and LPLC2 are too loosely defined to write a criterion for.
  - The Extended Data Figure 7a,b comparison uses another study's data on females, which isn't in this dataset.

**Ready:** yes. The checks entry is appended with `ready: true`. Only `claims/cowley-2024.yaml` was changed, and nothing is committed or pushed.

## End of run

32 turns, 3 minutes, $1.62 at API prices, result: success.
