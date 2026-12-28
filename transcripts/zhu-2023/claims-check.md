# zhu-2023 · claims-check · run 48230222695

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i zhu; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/zhu-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i zhu; awk '/^## Reader/{f=1} f&&/^## /&&!/Reader/{exit} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/zhu-2023.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/zhu-2023.yaml paper/10.1038-s41593-023-01453-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 92,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 202,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '92,201p' paper/10.1038-s41593-023-01453-x.txt | awk 'length($0)<2500 || NR%2==0' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '92,201p' paper/10.1038-s41593-023-01453-x.txt | awk 'NF && !(length($0)>300 && /Source data$/)' > $TMPDIR/p1.txt; wc -c $TMPDIR/p1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p1.txt"
}
```

```
1	For each task epoch, we computed selectivity between individual neuron’s preferred and non-preferred trial types defined for that epoch. Sample epoch selectivity emerged during the sensory stimulus but dissipated during the delay epoch (Fig. 2e ). During the delay epoch, additional neurons emerged to signal trial type (Extended Data Fig. 4b ). Selectivity ramped up throughout the delay, reaching a maximum just before the motor response (Fig. 2e ). Neurons with selectivity during the delay epoch (‘preparatory activity’) were distributed across the cerebellar cortex but appeared clustered in certain hotspots (Fig. 2e ), including parts of Crus 1/2, simplex lobule and posterior vermal lobule VII. Preparatory activity collapsed during the response epoch (Fig. 2e ): many neurons inverted their trial-type preference (for example, neurons 1 and 2; Fig. 2d ), while other neurons became selective only during the motor response (for example, neuron 4; Fig. 2d and Extended Data Fig. 4c,d ). In contrast to preparatory activity, selectivity during the motor response was widespread across the cerebellar cortex (Fig. 2e ).
2	Most neurons showing selectivity during the delay epoch also exhibited ramping activity, which gradually increased or decreased in a trial-type-specific manner (for example, ramp up, neurons 1–2; ramp down, neuron 3; Figure 2d and Extended Data Fig. 4e ). The majority of neurons exhibited ramp-up activity (Extended Data Fig. 4f,g ). We considered the possibility that trial-type selective activity during the delay epoch might be attributable to ongoing movements of the mice, which could differ in ‘lick left’ and ‘lick right’ trials. To address this, we built generalized linear models (GLMs) to predict neurons’ firing rate from videos of orofacial movements ( Methods ). Video analysis shows that ongoing movements could not explain the trial-type selectivity nor the ramping activity during the delay epoch (Extended Data Fig. 5 ), which suggests the activity was
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '401,579p' paper/10.1038-s41593-023-01453-x.txt | awk 'NF' | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2023.yaml",
 "limit": 350
}
```

```
1	# Claims for Zhu, Hasanbegović, Liu, Gao & Li (2023), Nature Neuroscience, "Activity map of a
2	# cortico-cerebellar loop underlying motor planning", doi:10.1038/s41593-023-01453-x, on dandiset
3	# 000572.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC10620095):
8	# main text, Methods, the legends of Figures 1 to 8 and of Extended Data Figures 1 to 10. The
9	# Supplementary information is a Reporting Summary only; the Source Data files (Excel, at the
10	# article page) were not read. No PDF was available, so no figure was opened and no number below
11	# is read from a figure; values shown only in figures are named as such.
12	#
13	# Code read. None. The Code availability statement says "Custom codes are available from the
14	# corresponding authors upon request." Every method detail below is from the Methods or the
15	# figure legends, and details they leave open are named in the criteria.
16	#
17	# Data the paper used, as it reports them. 66 mice (older than P60, both sexes). Electrophysiology:
18	# 41 L7-cre x Ai32 mice (ChR2 in Purkinje cells), 64-channel Cambridge NeuroTech H2 probes (2
19	# shanks, 25 um spacing), Intan at 20 kHz; cerebellar recordings in the left hemisphere, 1,366
20	# single units from 36 mice, 271 sessions, 542 penetrations, unit positions in Allen CCFv3 from
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2023.yaml",
 "offset": 350,
 "limit": 350
}
```

```
350	    (a) the preference in the first epoch in which it is selective, (b) the epoch of its largest
351	    selectivity. Intermingling, for which no test is given, is judged as both preferences present
352	    among the selective neurons of every region group (conjunction, input-dominant,
353	    output-dominant) in each epoch with at least 10 selective neurons. Reproduced when both
354	    counts are within tolerance under one reading and the intermingling holds.
355	- id: fig2e-selectivity-dynamics
356	  statement: Sample-epoch selectivity emerges during the stimulus and fades in the delay;
357	    delay selectivity ramps up through the delay to a maximum just before the response, and
358	    delay-selective neurons cluster in hotspots in Crus 1/2, simplex and lobule VII.
359	  source: Results, An activity map of the cerebellar cortex, paragraph 3; Figure 2e
360	  quote: Sample epoch selectivity emerged during the sensory stimulus but dissipated during the
361	    delay epoch ... Selectivity ramped up throughout the delay, reaching a maximum just before the
362	    motor response
363	  depends_on:
364	  - fig2e-selective-counts
365	  criterion: Population selectivity (mean over neurons, 200 ms window) of sample-selective and of
366	    delay-selective neurons, each with preference set in its own epoch (opening comment). The
367	    paper gives no test. Reproduced when (1) for sample-selective neurons, the mean selectivity
368	    in the last 500 ms of the delay is below half its peak in the sample epoch; (2) for
369	    delay-selective neurons, the mean in the last 500 ms of the delay exceeds the mean in the
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhu-2023.yaml",
 "offset": 700,
 "limit": 360
}
```

```
700	- id: fig4c-response-left-bias
701	  statement: Response-epoch photostimulation of most cerebellar regions biases licking to the
702	    left, lowering 'lick right' and raising 'lick left' performance.
703	  source: Results, Conjunction regions are required for motor planning of directional licking,
704	    paragraph 3; Figure 4c; Extended Data Figure 8b
705	  quote: During the response epoch, photoactivation of most cerebellar regions biased lick
706	    direction to the left, resulting in decreased performance in the ‘lick right’ trials and
707	    increased performance in the ‘lick left’ trials
708	  depends_on:
709	  - fig4a-mapping-counts
710	  criterion: The bootstrap of fig4c-sample-little-effect, response-epoch photostimulation. The
711	    paper found a significant 'lick right' decrease at 12 spots (2, 3, 5, 7, 8, 9, 10, 11, 12,
712	    14, 15, 17) and a 'lick left' change at 6 (3, 5, 7, 8, 12, 15), the direction of which is
713	    stated in the Results as an increase. Reproduced when the 'lick right' decrease is significant
714	    at more than half of the 17 spots and the significant 'lick left' changes are increases;
715	    partially reproduced when the 'lick right' decrease is significant at 6 to 8 spots.
716	- id: ed8cd-reaction-ignore
717	  statement: Response-epoch photostimulation lengthens reaction time and blocks licking on some
718	    trials, raising the ignore rate.
719	  source: Results, Conjunction regions are required for motor planning of directional licking,
[... 330 more lines not kept]
```

**Agent**

I've reviewed all 41 claims. The main problems are criteria in fig1e and fig1h that contradict the paper's own region lists. I'll make those edits now, along with a few smaller ones.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    projection density), per mouse, both hemispheres combined. Reproduced when the hemispheric\n    lobules (SIM, Crus 1, Crus 2, PRM, COPY) and posterior vermal lobules (VI to IX) carry the\n    highest mean densities, and at least five lobules exceed the input threshold of 1e-11 used in\n    the Methods, so that the input is spread over many lobules. The per-lobule values are shown\n    only in Figure 1e; where the author can read them there, they are compared.",
 "new_string": "    projection density), per mouse, both hemispheres combined. The Methods' region lists fix\n    which lobules exceed the input threshold of 1e-11: SIM, Crus 1, Crus 2 (both portions), PRM\n    and lobule VII, and not COPY, lobules I to VI, VIII to X, PFL or FL. Reproduced when, in the\n    mean over mice, the lobules above 1e-11 are these five, give or take one lobule, so that the\n    input is spread over several hemispheric lobules and the posterior vermis. Consistency across\n    injections has no measure in the paper (Extended Data Fig. 1d is judged by eye); it is shown\n    as the same lobules lying above threshold in each mouse, reported per mouse. The per-lobule\n    values are shown only in Figure 1e; where the author can read them there, they are compared."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    AAV1-cre mice, Fig. 1e the 7 AAV1 mice). Reproduced when both hemispheres hold terminals in",
 "new_string": "    AAV1-cre mice, Fig. 1e the 7 AAV1 mice; the Results cite both, so readings (a) the 3 AAV1-cre\n    mice, (b) the 7 AAV1 mice). Reproduced when both hemispheres hold terminals in"
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "  statement: Photostimulating ALM pyramidal-tract neurons changes cerebellar firing more in input\n    regions, in line with mossy fiber density; the effect size and the fraction of responsive\n    neurons differ between conjunction, input-dominant and output-dominant regions.",
 "new_string": "  statement: The cerebellar response to photostimulating ALM pyramidal-tract neurons is correlated\n    with mossy fiber terminal density across regions; the effect size and the fraction of\n    responsive neurons differ between conjunction, input-dominant and output-dominant regions."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    Normalized mossy fiber projection density and Purkinje cell density). Reproduced when the\n    vermal lobules (II to X) and SIM, Crus 1 and Crus 2 exceed the output threshold of 1e-11 in\n    the mean over mice and PRM does not, as the Methods' region lists imply.",
 "new_string": "    Normalized mossy fiber projection density and Purkinje cell density), with SIM, Crus 1 and\n    Crus 2 split as in the opening comment (M). The Methods' region lists imply that vermal\n    lobules II to X, COPY and medial SIM, medial Crus 1 and medial Crus 2 exceed the output\n    threshold of 1e-11, and that lobule I, lateral SIM, lateral Crus 1, lateral Crus 2, PRM, PFL\n    and FL do not. Reproduced when, in the mean over mice, this holds for all but at most two of\n    these 19 lobules and sub-lobules (lobules IV and V are one structure in the Allen annotation\n    and one unit, Lob IV/V, in the paper); the allowance of two is a choice made here."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    with the highest density differs between the pathways. No test is reported.",
 "new_string": "    with the highest density differs between the pathways. No test or measure of distinctness is\n    reported; the lateral shift is from the Extended Data Fig. 7a legend, and the\n    highest-density lobule is a reading chosen here."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    output-dominant COPY, II to VI, VIII to X; neither lobule I, PFL, FL) for at least 17 of the\n    20 lobules and sub-lobules, and partially reproduced for 14 to 16.",
 "new_string": "    output-dominant COPY, II to VI, VIII to X; neither lobule I, PFL, FL) for at least 17 of the\n    19 lobules and sub-lobules (lobules IV and V are one structure in the Allen annotation and one\n    unit, Lob IV/V, in the paper), and partially reproduced for 14 to 16. These cut points are a\n    choice made here; the paper gives none."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "  statement: Few Purkinje cells show significant trial-type selectivity in CS activity, fewer\n    than in SS activity.",
 "new_string": "  statement: Few Purkinje cells show significant trial-type selectivity in CS activity."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    the figure. Reproduced when the CS fraction is lower than the SS fraction in each epoch, and\n    the delay-epoch CS fraction is below 5%, a reading of \"few\" chosen here as five times the\n    nominal false-positive rate of the test; the fractions are reported.",
 "new_string": "    the figure. Reproduced when the delay-epoch CS fraction is below 5%, a reading of \"few\" chosen\n    here as five times the nominal false-positive rate of the test. The CS and SS fractions of\n    every epoch are reported; the comparison with SS is shown, and does not decide the claim."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    spots, and spot 17 also decreases 'lick left' performance significantly; partially\n    reproduced when two or three of the five spots hold.",
 "new_string": "    spots, and spot 17 also decreases 'lick left' performance significantly; partially\n    reproduced when two or three of the five spots hold. These counts of spots are a choice made\n    here; the paper gives none."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    selectivity in delay-photostimulation trials is not above 0 at P < 0.05 or is below a quarter\n    of the control value, and is significantly lower than control.",
 "new_string": "    selectivity in delay-photostimulation trials is not above 0 at P < 0.05 or is below a quarter\n    of the control value (a bound chosen here for \"abolished\"), and is significantly lower than\n    control."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    fraction of units with a significant change exceeds the false-positive rate of the test\n    (binomial test, P < 0.05).",
 "new_string": "    fraction of units with a significant change exceeds the false-positive rate of the test\n    (binomial test, P < 0.05, named here)."
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent**

Now I'll add a new claim for the bilateral ALM effect after fig6c, plus the checks entry.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zhu-2023.yaml",
 "old_string": "    ratios are below both other ratios; partially reproduced when the ratio ordering holds but a\n    test does not.\n- id: methods-purkinje-count",
 "new_string": "    ratios are below both other ratios; partially reproduced when the ratio ordering holds but a\n    test does not.\n- id: fig6c-both-alm-hemispheres\n  statement: Unilateral photostimulation of the right cerebellum has similar effects on\n    preparatory activity in both ALM hemispheres.\n  source: Figure 6c legend; Discussion, paragraph 4\n  quote: Photostimulation produced similar effects across both ALM hemispheres; thus, data from\n    both ALM hemispheres were pooled\n  depends_on:\n  - fig6c-alm-selectivity-conjunction\n  criterion: The analysis of fig6c-alm-selectivity-conjunction, run on the left and right ALM\n    hemispheres separately, under its readings. The paper gives no test or measure of similarity.\n    Reproduced when, in each hemisphere, both conjunction conditions have a lower late-delay\n    ratio of photostimulation to control selectivity than both other conditions; the ratios per\n    hemisphere and condition are reported. This ordering is a reading chosen here for \"similar\n    effects\".\n- id: methods-purkinje-count"
}
```

```
The file claims/zhu-2023.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -n "^checks" claims/zhu-2023.yaml; grep -rn -A12 "^checks:" claims/*.yaml | head -30
```

```
claims/adams-2017.yaml:423:checks:
claims/adams-2017.yaml-424-- date: 2026-12-03
claims/adams-2017.yaml-425-  kind: agent
claims/adams-2017.yaml-426-  model: claude-opus-5-5
claims/adams-2017.yaml-427-  ready: true
claims/adams-2017.yaml-428-  changes:
claims/adams-2017.yaml-429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
claims/adams-2017.yaml-430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
claims/adams-2017.yaml-431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
claims/adams-2017.yaml-432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
claims/adams-2017.yaml-433-  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
claims/adams-2017.yaml-434-  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
claims/adams-2017.yaml-435-  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
--
claims/aimon-2019.yaml:578:checks:
claims/aimon-2019.yaml-579-- date: 2026-12-08
claims/aimon-2019.yaml-580-  kind: agent
claims/aimon-2019.yam
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/zhu-2023.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1e-alm-input-divergent. The criterion counted COPY and lobules VI, VIII and IX among the lobules with the highest input density, but the Methods list them as output-dominant, that is below the input threshold. It now tests the input lobules the Methods' lists imply (SIM, Crus 1, Crus 2, PRM, lobule VII). It also names the consistency across injections, which the statement claims, as having no measure in the paper and gives the per-mouse reading.
  - fig1h-output-purkinje. The criterion left out COPY, which the Methods put above the output threshold (output-dominant), and judged SIM, Crus 1 and Crus 2 as whole lobules, where only the medial portions exceed the threshold. It now tests the sub-lobules against the Methods' lists. The allowance of two lobules is marked as a choice made here.
  - ed1h-contralateral-stronger. The Results cite both Fig. 1e (7 AAV1 mice) and Extended Data Fig. 1h (3 AAV1-cre mice), and the criterion did not say which mice are used. Both are now named as readings.
  - ed2ei-functional-alm-input. The statement said firing changed "more in input regions", which the paper does not say. It now gives the paper's claim, a correlation with mossy fiber density across regions. The checker could not find P = 6.3769e-6 and 6.6871e-8, but both are printed in the Extended Data Fig. 2i legend, so they stand.
  - ed3fj-dentate-distinct. The highest-density-lobule test was not marked as the reader's own. It is now marked as a reading chosen here, and the lateral shift is traced to the Extended Data Fig. 7a legend.
  - fig3b-input-output-misaligned. The count of 20 lobules and sub-lobules is 19, since lobules IV and V are one Allen structure and one unit in the paper. The 17 and 14 to 16 cut points are now marked as a choice made here.
  - ed9b-few-cs-selective. The statement added "fewer than in SS activity", which the paper does not state. It was removed, and the SS comparison no longer decides the claim; it is still reported.
  - fig4c-delay-spots, fig5c-cerebellar-selectivity-abolished, fig6b-alm-activity-changes. Bounds the reader chose (the counts of spots, the quarter-of-control bound, the binomial test) were not marked as such. They now are.
  - fig6c-both-alm-hemispheres. Added. The Figure 6c legend and Discussion paragraph 4 report that unilateral cerebellar perturbation affects both ALM hemispheres similarly, and the Discussion draws a conclusion from it, but no claim covered this.
  - Open, not settled. Several numbers are printed differently in different places of the paper. Fig. 3c gives n = 73, 20, 41 and Extended Data Fig. 6a gives 71, 22, 40. For the dentate test the Results give H(2) = 1.61, P = 0.447 and the Extended Data Fig. 7d legend gives H(2) = 2.84, P = 0.2416, with n of 63, 30, 3 in Extended Data Fig. 7d and 55, 38, 3 in Extended Data Fig. 7e. The posterior spot is 6 mice in the Results and Methods and 7 in the legends. The claims carry both readings, and the paper does not settle which is right.
  - Open, not settled. No code is available ("upon request"), and the Source Data files were not read. Values shown only in figures (per-lobule densities, the voxel r values, the CS and SS fractions, spot numbering and grouping) cannot be checked here.
EOF
python tools/claims_check.py claims/zhu-2023.yaml paper/10.1038-s41593-023-01453-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i 's/exceed the input threshold of 1e-11: SIM, Crus 1/exceed the input threshold of 1e-11, namely SIM, Crus 1/' claims/zhu-2023.yaml; grep -n ': ' claims/zhu-2023.yaml | grep -vE '^[0-9]+:\s*(- )?[a-z_]+: ' | head; python tools/claims_check.py claims/zhu-2023.yaml paper/10.1038-s41593-023-01453-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -e '—' -e 'rather' claims/zhu-2023.yaml; git diff --stat
```

```
claims/zhu-2023.yaml | 88 +++++++++++++++++++++++++++++++++++++++-------------
 1 file changed, 66 insertions(+), 22 deletions(-)
```

**Agent**

I checked `claims/zhu-2023.yaml` against the paper, corrected it, and added the check entry. The file is ready for an attempt. Nothing was committed.

**Checker result:** `claims/zhu-2023.yaml: 42 claims, 42 quotes, 39 statistical values, 2 problems`. Both problems are in ed2ei-functional-alm-input: the checker could not find P = 6.3769 × 10⁻⁶ and 6.6871 × 10⁻⁸. Both are printed in the Extended Data Fig. 2i legend, so I kept them.

**Changes, by claim**
- **fig1e-alm-input-divergent:** the criterion counted COPY and lobules VI, VIII and IX among the lobules with the most ALM input. The Methods class them as output-dominant, which means they are below the input threshold. It now tests the lobules the Methods put above that threshold: SIM, Crus 1, Crus 2, PRM and lobule VII. "Consistent across injections" is now named as having no measure in the paper, with a per-mouse reading.
- **fig1h-output-purkinje:** the criterion left out COPY and judged SIM, Crus 1 and Crus 2 as whole lobules. It now uses the medial and lateral sub-lobules and matches the Methods' region lists.
- **ed1h-contralateral-stronger:** the paper uses two sets of mice here (7 AAV1 mice, 3 AAV1-cre mice). Both are now named as readings.
- **ed2ei-functional-alm-input:** the statement said firing changed "more in input regions", which the paper does not say. It now gives the paper's claim: the response is correlated with mossy fiber density across regions.
- **ed3fj-dentate-distinct:** the test based on which lobule has the highest density is now marked as the reader's own choice.
- **fig3b-input-output-misaligned:** the lobule count is 19, not 20, because the paper treats lobules IV and V as one unit. The pass/fail cut points are marked as a choice made here.
- **ed9b-few-cs-selective:** removed "fewer than in SS activity", which the paper does not state.
- **fig4c-delay-spots, fig5c-cerebellar-selectivity-abolished, fig6b-alm-activity-changes:** thresholds the first reader chose are now marked as such.
- **New claim, fig6c-both-alm-hemispheres:** unilateral cerebellar perturbation has similar effects in both ALM hemispheres (Fig. 6c legend, Discussion paragraph 4). No existing claim covered it.

**Still open**
- The paper prints some numbers differently in different places, and the claims carry both versions:
  - The group sizes are 73/20/41 in Fig. 3c and 71/22/40 in Extended Data Fig. 6a.
  - The dentate test is H(2) = 1.61, P = 0.447 in the Results and H(2) = 2.84, P = 0.2416 in the Extended Data Fig. 7d legend. Its group sizes are 63/30/3 in Extended Data Fig. 7d and 55/38/3 in Extended Data Fig. 7e.
  - The posterior vermis spot is 6 mice in the Results and Methods, and 7 in the legends.
- The paper's code is only "available upon request", and the Source Data files were not read. Values shown only in figures can't be checked here: per-lobule densities, the voxel correlation values, the CS and SS fractions, and the spot numbering and grouping.

## End of run

31 turns, 3 minutes, $1.61 at API prices, result: success.
