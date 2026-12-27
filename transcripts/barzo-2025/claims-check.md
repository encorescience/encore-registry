# barzo-2025 · claims-check · run 48309443258

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i barzo; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/barzo-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i barzo; awk '/^## Reader/,/^## [^R]/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/barzo-2025.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/barzo-2025.yaml paper/10.7554-elife.100390.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.100390.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.100390.txt",
 "offset": 543,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the claims file.

**Agent calls Read**

```json
{
 "file_path": "claims/barzo-2025.yaml",
 "limit": 420
}
```

```
1	# Claims for Barzo, Szocs, Tamas et al. (2025), eLife 13:RP100390, "Electrophysiology and
2	# morphology of human cortical supragranular pyramidal cells in a wide age range", on dandiset
3	# 001281.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
6	# files; only its title and description on the archive were read (title as the paper's, 457 NWB
7	# assets, human, electrophysiological approach).
8	#
9	# Text read: the version of record (open access), full text as served by Europe PMC (PMC11952751,
10	# JATS), with the Results, figure and figure-supplement legends, Tables 1 to 4, the Materials and
11	# methods, and both supplementary files (Supplementary file 1, patients' age, sex, brain region,
12	# hemisphere and surgical procedure, 109 rows; Supplementary file 2, spine counts of the six
13	# spine-analysed cells). No PDF was available, so no figure panel was seen; values are from the
14	# text and tables. In Supplementary file 2 two cells are garbled by spreadsheet date parsing (SD of
15	# branched spines in late adulthood, SD of stubby spines in infant) and are not used.
16	#
17	# Code read. The paper links no code. The Methods say features were measured with Fitmaster (HEKA)
18	# and custom MATLAB scripts, morphology with NeuroExplorer and Origin 9, and statistics with
19	# custom R scripts (R 4.1.2, mgcv 1.8.38); none of these scripts is published. Every method below is
20	# therefore from the Methods, Table 4 (definitions of the features) and the legends.
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/barzo-2025.yaml",
 "offset": 420,
 "limit": 420
}
```

```
420	    tolerance: 8.114
421	    unit: MOhm
422	  depends_on:
423	  - fig2-subthreshold-kruskal
424	  criterion: Input resistance per M5 and O2 on the 457 recordings. The pair behind p=1.88e-6 is not
425	    named; readings are (a) infant against early childhood, the step "after the first year"; (b)
426	    infant against all older cells pooled. Dunn p under O9 (a) and (b). Reproduced when the infant
427	    mean is the highest, the drop from infant to early childhood is the largest between adjacent
428	    groups' means, and the Dunn test of infant against early childhood gives p<0.05.
429	- id: fig2c-tau
430	  statement: The membrane time constant is lower in all older groups than in infants (23.88 ms),
431	    and is conserved after infancy (8.49 to 10.39 ms).
432	  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,
433	    paragraph 2; Figure 2C; Table 1
434	  quote: The membrane time constant also decreased significantly in the older groups compared to
435	    the infant group, after infancy we found more conserved mean values of membrane time constant
436	    into older age
437	  expected:
438	  - quantity: tau, infant, mean (Table 1)
439	    value: 23.88
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/barzo-2025.yaml",
 "offset": 840,
 "limit": 760
}
```

```
840	    the other groups of age (p=7.67 × 10 –4 , Kruskal-Wallis test), which is the most prominent
841	    with the oldest age group (p=8.41 × 10 –6 , Kruskal–Wallis test with post-hoc Dunn test)
842	  statistics:
843	  - about: across the seven groups
844	    test: Kruskal-Wallis
845	    p: 7.67e-4
846	    n: 331 cells
847	  - about: infant against late adulthood
848	    test: Kruskal-Wallis test with post-hoc Dunn test
849	    p: 8.41e-6
850	    n: 331 cells
851	  expected:
852	  - quantity: first AP latency, infant, mean (Table 2)
853	    value: 161.26
854	    tolerance: 16.126
855	    unit: ms
856	  - quantity: first AP latency, early childhood, mean (Table 2)
857	    value: 121.36
858	    tolerance: 12.136
859	    unit: ms
[... 737 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "expected" tools/claims_check.py | head -30; grep -n "checks" -A12 docs/*.md | grep -i -A12 "kind" | head -40; grep -l "^checks:" claims/*.yaml | head -3
```

```
docs/pilot-notes.md-257-link claims of step 6). They now say `kind: link` and are counted apart:
docs/pilot-notes.md-258-the README table and the dashboard's totals are of the paper's findings
docs/pilot-notes.md-259-only, and the links have a line of their own. And a finding with no quote
docs/pilot-notes.md-260-gave no sign of whether the paper states it at all. Every finding now has
docs/pilot-notes.md-261-either a quote or an `inferred` note saying why the statement is the
docs/pilot-notes.md-262-author's reading, such as numbers that appear only in a supplementary
docs/pilot-notes.md-263-table. Abstract-only papers are quoted from the abstract where it states the
docs/pilot-notes.md-264-finding. Every claim must come from and pertain to its paper, so five
docs/pilot-notes.md-265-claims that the paper's open text does not state were dropped, with their
docs/pilot-notes.md-266-outcomes: four of 001754 taken from the dandiset's description, and one of
docs/pilot-notes.md-267-000691 read from the paper's code (its method is now written out in the
--
docs/pilot-notes.md:318:checks that no method choice is the author's own.
--
docs/pilot-notes.md-322-An attempt is now made by two kinds of agent that see different things. A
docs/pilot-notes.md-323-reader reads the paper and writes the claims file, with every claim's method
docs/pilot-notes.md:324:taken from the paper and cited; a second reader checks it against the paper
docs/pilot-notes.md-325-and records the check in the file. Readers never see the dandiset's data. The
docs/pilot-notes.md-326-author then tests the claims on the dandiset without the paper: the claims
docs/pilot-notes.md-327-file is its only account of it, and it may not change a claim's statement,
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/adams-2017.yaml | head -30; grep -rn "expected" schemas/ 2>/dev/null | head; ls tools schemas 2>/dev/null | head -30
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
[... 38 more lines not kept]
```

**Agent**

Schema allows a single `expected` object, so the burst claim is valid. Now the edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "# M2 Group comparisons. Kruskal-Wallis across the seven age groups, post-hoc Dunn test (Statistics;\n#    Figure 2 to 5 legends). Significance at p<0.05 (Statistics).",
 "new_string": "# M2 Group comparisons. Kruskal-Wallis across the seven age groups, post-hoc Dunn test (Statistics;\n#    Figure 2 and 5 legends; the Figure 3 and 4 legends show asterisks without naming the test, and\n#    the Results name Kruskal-Wallis with post-hoc Dunn for their pairs). Significance at p<0.05\n#    (Statistics)."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "#    only fully visible spines classified; Mann-Whitney test across segments of the two groups.",
 "new_string": "#    only fully visible spines classified (Results); Mann-Whitney test between the two groups. That\n#    the test unit is the segment is read from the density definition; the paper does not say it."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "#    ISI(n)), averaged over all sweeps with at least three APs (as Table 4 states for \"ISI mean\");\n#    (b) the same on the highest step only.",
 "new_string": "#    ISI(n)), averaged over all sweeps with at least three APs (as Table 4 states for \"ISI mean\");\n#    (b) the same on the highest step only. Table 4 gives no formula; the index in (a) is a\n#    standard one (the Allen Institute IPFX adaptation index), not the paper's."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent**

Now fig1b, metadata, fig2b.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    the counts and says which set the dandiset holds. Reproduced when all values are within\n    tolerance.\n- id: fig1s1-patient-metadata",
 "new_string": "    the counts and says which set the dandiset holds. The Figure 1B cell counts sum to 499, one\n    more than the 498 of the text; each value is judged against its own number. Reproduced when\n    all values are within tolerance.\n- id: fig1s1-patient-metadata"
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    counts are (a) the Methods numbers above; (b) the Figure 1-figure supplement 1D numbers.\n    Reproduced when sex counts are within tolerance and the region counts match under one\n    reading.",
 "new_string": "    counts are (a) the Methods numbers above; (b) the Figure 1-figure supplement 1D numbers.\n    Surgical procedure per age group is counted and compared with Figure 1-figure supplement 1B\n    (shunt against tumor removal, infant 4 and 2, early childhood 5 and 2, late childhood 1 and 5,\n    adolescence 4 and 7, young adulthood 6 and 13, middle adulthood 9 and 12, late adulthood 12\n    and 19); \"children mostly shunt\" holds in those counts for infant and early childhood only.\n    Reproduced when sex counts are within tolerance, the region counts match under one reading,\n    and shunt outnumbers tumor removal in infant and early childhood while tumor removal\n    outnumbers shunt in each adult group."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    groups' means, and the Dunn test of infant against early childhood gives p<0.05.",
 "new_string": "    groups' means, and the Dunn test of the reading's comparison gives p<0.05 under one reading."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "  source: Materials and methods, Slice preparation; Figure 1-figure supplement 1; Supplementary\n    file 1",
 "new_string": "  source: Materials and methods, Slice preparation; Figure 1-figure supplement 1; Supplementary\n    file 1; Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 3 (surgery by age)"
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    p<0.05; the p-value and the group means are reported either way. Readings O7 (a) and (b) are\n    both shown; the main result is O7 (a).",
 "new_string": "    p<0.05; the p-value and the group means are reported either way. Readings O7 (a) and (b) are\n    both run; the paper does not fix which steps enter the fit, so where they disagree the\n    outcome rests on the reading adopted, stated as an assumption."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    pooled and within each group. Part 1, absence judged on the paper's test, no pooled\n    comparison at p<0.05. Part 2, the four named exceptions each at p<0.05. Reproduced when both\n    hold; partially reproduced when one does. The count of other significant group-by-feature\n    tests is reported; \"a few exceptions\" holds when it is small against the 77 within-group\n    tests (no more than 4 beyond the four named, about the 5% expected by chance, a threshold\n    chosen here).",
 "new_string": "    pooled and within each group. Part 1, absence judged on the paper's test. The text says no\n    overall differences \"within the age groups\" and states no pooled result, though the legends\n    show a pooled column; readings are (a) few significant within-group tests beyond the four\n    named, no more than 4 of the 77 (about the 5% expected by chance, a threshold chosen here);\n    (b) no pooled comparison at p<0.05. Part 2, the four named exceptions each at p<0.05.\n    Reproduced when part 1 holds under reading (a) and part 2 holds; partially reproduced when\n    one part does. Reading (b) and every p-value are reported."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    meant. Part 1, absence on the paper's test, the pooled all-ages comparison not significant for\n    any of the seven features. Part 2, each of the eight named exceptions at p<0.05. Reproduced\n    when part 1 holds and at least six of the eight exceptions hold; partially reproduced when\n    one part holds. Every p-value is reported.",
 "new_string": "    meant. Part 1, absence on the paper's test. \"No overall differences with some sporadic\n    exceptions\" is read as (a) few significant within-group tests beyond the eight named, no more\n    than 3 of the 49 (about 5%, a threshold chosen here); (b) the pooled all-ages comparison not\n    significant for any of the seven features. Part 2, each of the eight named exceptions at\n    p<0.05. Reproduced when part 1 holds under reading (a) and at least six of the eight\n    exceptions hold (a threshold chosen here; the paper gives none); partially reproduced when\n    one part holds. Reading (b) and every p-value are reported."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    slope) are not significant as printed and are reported but not judged. Reproduced when at\n    least 8 of the other 10 comparisons give p<0.05 in the stated direction (direction not stated\n    for the infant comparisons); partially reproduced for 4 to 7.",
 "new_string": "    slope) are not significant as printed and are reported but not judged. Reproduced when at\n    least 8 of the other 10 comparisons give p<0.05 in the stated direction (direction not stated\n    for the infant comparisons); partially reproduced for 4 to 7. These counts are thresholds\n    chosen here; the paper gives none."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "    dandiset's cells by total count. Reproduced when the per-cell totals match within 10% and at\n    least 13 of the 16 means are within tolerance.",
 "new_string": "    dandiset's cells by total count. Counts of labelled spines leave no room for method choices,\n    so all values are judged. Reproduced when the per-cell totals match within 10% and all 16\n    means are within tolerance; partially reproduced when the totals match and some type means\n    do not. Classification counts only fully visible spines (Results); Supplementary file 2 also\n    lists not-classified spines (infant mean 927.67, late adulthood 608.67), which are reported."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "  statement: Thin spines, filopodia and branched spines make up a higher percentage of spines on\n    both apical and basal dendrites in infant cells than in late adulthood cells.",
 "new_string": "  statement: Thin spines and filopodia are present in higher numbers, and branched spines at a\n    higher percentage, on both apical and basal dendrites in infant cells than in late adulthood\n    cells."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/barzo-2025.yaml",
 "old_string": "  criterion: As in fig6-spine-types-older, with the same readings for the percentage. Reproduced\n    when all six comparisons give infant higher at p<0.05 under one reading; partially for three\n    to five.",
 "new_string": "  criterion: As in fig6-spine-types-older, with the same readings for the percentage. The text\n    says thin spines and filopodia are higher in \"numbers\" and branched spines in \"percentage\";\n    for thin spines and filopodia the measure is read as (i) the percentage per branch, as for\n    the other types (Histology and reconstruction); (ii) the count per branch; (iii) the density\n    of the type, spines per um per branch (M6). Branched spines are judged on the percentage.\n    Reproduced when all six comparisons give infant higher at p<0.05 under one reading;\n    partially for three to five."
}
```

```
The file claims/barzo-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  cat >> claims/barzo-2025.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header M2. Cited the Figure 2 to 5 legends for Kruskal-Wallis with Dunn; the Figure 3 and 4 legends name no test. Now cites the Figure 2 and 5 legends and the Results for Figures 3 and 4.
  - Header M6. Stated the segment as the paper's test unit; the paper defines density per segment but does not name the unit of the Mann-Whitney test. Now marked as read from the definition (fig6b-spine-density already names the readings).
  - Header O8. Reading (a) gave an adaptation formula without saying where it comes from; Table 4 gives none. Now named as a standard index, not the paper's.
  - fig1b-cohort. The Figure 1B cell counts sum to 499 against the text's 498; the criterion now says so.
  - fig1s1-patient-metadata. The statement says children mostly had shunt surgery and adults tumor removal, but the criterion did not judge it. Added the Figure 1-figure supplement 1B counts per group to the criterion and the Results sentence that states it to the source.
  - fig2b-input-resistance. The criterion named readings (a) and (b) for the pair behind p=1.88e-6 but judged only (a); it now judges under one reading.
  - fig4b-fi-slope-no-difference. The criterion made O7 (a) the main result, a choice the paper does not make; now both readings are run and a disagreement is an assumption.
  - depth-control. Part 1 judged absence on the pooled comparison, which the text does not report; the text speaks of differences within the age groups. The within-group reading is now the one judged, the pooled comparison a named reading reported.
  - pathology-control-active. Same change as depth-control for "no overall differences"; the six-of-eight threshold is now marked as chosen here.
  - sex-control-active. The 8-of-10 and 4-to-7 thresholds are now marked as chosen here.
  - supp2-spine-counts. The 13-of-16 threshold was made up; counts of labelled spines leave no method choice, so all 16 means are now judged, with not-classified counts reported.
  - fig6-spine-types-infant. The statement said thin spines and filopodia make up a higher percentage; the paper says "higher numbers" for these and "percentage" only for branched spines. Statement corrected, and the criterion names the readings of "numbers" (percentage, count, density per branch).
  - Open. The Results say "Stubby spines were also more prevalent" without saying whether by percentage or number; fig6-spine-types-older judges the percentage, following the mushroom sentence before it.
  - Open. The Discussion reports a positive resting potential shift between middle and late adulthood, while Table 1 means go from -65.14 to -67.05 mV; no claim is made of it.
  - Open. No figure panel could be seen (no PDF), so the asterisks of Figure 2-figure supplement 2 and of the control supplements are unknown; the criteria rest on the text.
EOF
python tools/claims_check.py claims/barzo-2025.yaml paper/10.7554-elife.100390.txt; grep -n ": .*: " claims/barzo-2025.yaml | grep -v "^\s*#" | awk -F: '$2 !~ /^ *#/' | grep -v "quote\|^[0-9]*:#" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "rather\|—" claims/barzo-2025.yaml; python -c "import yaml;d=yaml.safe_load(open('claims/barzo-2025.yaml'));print(len(d['checks'][0]['changes']))"; git status --short
```

```
15
 M claims/barzo-2025.yaml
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

I checked `claims/barzo-2025.yaml` against the paper and corrected 12 things. The file is ready for an attempt, and I've recorded it as `ready: true` in a new `checks` entry at the end of the file.

**Checker result:** `claims/barzo-2025.yaml: 37 claims, 36 quotes, 68 statistical values, 0 problems`. I got the same line before and after my edits.

**Changes, by claim:**
- **Header, M2:** it said the Figure 2 to 5 legends name Kruskal-Wallis with Dunn. Only the Figure 2 and 5 legends do; for Figures 3 and 4 the test is named in the Results, and the header now says so.
- **Header, M6:** it stated that the spine test is run on dendritic segments. The paper never says what unit the test uses, so this is now marked as read from how spine density is defined.
- **Header, O8:** the adaptation formula given as reading (a) is not in the paper. It is now labelled as a standard index (the one in the Allen Institute's IPFX).
- **fig1b-cohort:** the Figure 1B cell counts add up to 499, while the text says 498. The criterion now notes this.
- **fig1s1-patient-metadata:** the statement says children mostly had shunt surgery and adults tumor removal, but nothing checked it. I added the per-group surgery counts from Figure 1-figure supplement 1B to the criterion, and the Results sentence that says this to the source. In those counts the "children mostly shunt" part holds only for infant and early childhood.
- **fig2b-input-resistance:** two readings were named for which groups the p=1.88e-6 compares, but only the first was judged. It is now judged under either.
- **fig4b-fi-slope-no-difference:** the criterion made one reading of which current steps enter the slope fit the main result, which the paper does not decide. Both readings are now run, and if they disagree the outcome rests on a stated assumption.
- **depth-control and pathology-control-active:** "no overall differences" was judged on the all-ages comparison, which the text never reports; the text talks about differences within age groups. The within-group reading is now the one judged, and the all-ages comparison is reported. The cut-offs these claims use to count "a few" exceptions are now marked as chosen by the claims file, not taken from the paper.
- **sex-control-active:** the count thresholds for reproduced and partially reproduced are now marked as chosen by the claims file.
- **supp2-spine-counts:** the "13 of 16 within tolerance" rule was made up. Spine counts leave no method choices, so all 16 means are now judged, and the not-classified spine counts are reported.
- **fig6-spine-types-infant:** the statement said thin spines and filopodia make up a higher percentage. The paper says "higher numbers" for those two and "percentage" only for branched spines. I fixed the statement, and the criterion now judges "numbers" three ways: percentage, count, or density per branch.

**Still open:**
- "Stubby spines were also more prevalent" doesn't say whether by percentage or number. The claim judges percentage, following the mushroom-spine sentence before it.
- The Discussion reports a positive resting-potential shift from middle to late adulthood, but Table 1 shows it going more negative (-65.14 to -67.05 mV). No claim covers this.
- There is no PDF, so I couldn't see the significance stars in the figure panels (Figure 2-figure supplement 2 and the depth, pathology and sex control supplements). Those criteria rest on the text alone.

All 37 claims come from this paper, and every main finding has a claim. Nothing is committed; only the claims file was changed.

## End of run

28 turns, 3 minutes, $1.49 at API prices, result: success.
