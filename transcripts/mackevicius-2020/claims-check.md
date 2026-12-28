# mackevicius-2020 · claims-check · run 48178064238

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper | grep -i mack; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/mackevicius-2020.yaml
```

```
<persisted-output>
Output too large (43.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75d0a256-1c9f-41c2-9ab8-d4adb5eb96f8/tool-results/b86u6d0zs.txt

Preview (first 2KB):
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
- The **verifier** checks the author's work and must not be the author.

So every claim, the values it must match and how it is judged are fixed from
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper | grep -i mack; awk '/^## Reader/,/^## [^R]/' docs/protocol.md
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

**Agent calls Bash**

```bash
cd  ls paper/; cat -n claims/mackevicius-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/mackevicius-2020.yaml"
}
```

```
1	# Claims for Mackevicius, Happ & Fee (2020), "An avian cortical circuit for chunking tutor song
2	# syllables into simple vocal-motor units", Nature Communications 11, 5029,
3	# doi:10.1038/s41467-020-18732-x, tested on CRCNS am-4 ("Single unit electrophysiological
4	# recordings in Nucleus Interface in juvenile birds singing and listening to a tutor, including
5	# HVC-projectors").
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
7	# protocol pilot-20 as stated in docs/protocol.md.
8	#
9	# Text read. The version of record (PMC7538968, Europe PMC full-text XML, flattened, in
10	# paper/10.1038-s41467-020-18732-x.txt): main text, figure legends, Methods, Data and Code
11	# availability. Supplement: the Supplementary Information PDF (Supplementary Figs. 1 to 5, legends
12	# only) and the Description of Additional Supplementary Files, both extracted into the same text
13	# file. Supplementary Movie 1 and the Peer Review File were not read; no claim rests on them. No
14	# figure needed the PDF: every number used is in the text or a legend.
15	#
16	# Code. (1) Analysis code. The paper says the analysis code and the code that makes the data
17	# figures are "posted alongside the raw data on the CRCNS data sharing platform". It is among the
18	# dataset's files, so it was not read here (the reader does not look at the dataset's files). It
19	# may settle the details named as open below (PSTH smoothing kernel, raster extent, number of
20	# shuffles, the statistic compared in the tutoring test); the author should read it and follow it
[... 713 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/mackevicius-2020.yaml paper/10.1038-s41467-020-18732-x.txt; wc -l paper/10.1038-s41467-020-18732-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-18732-x.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-18732-x.txt",
 "offset": 113,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "select|am-3|okubo|isolat" paper/am-4.data-description.txt | head -30; cat papers/datasets/mackevicius-2020.yaml 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker is clean. I've read the paper. The changes I'm making follow from the text and from simple arithmetic.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "  criterion: Stage by the bird's age on the recording day (Fig. 3c legend); a burst before onset\n    is a latency below 0 ms. The set of neurons is ambiguous; the legend says \"song-locked putative\n    NIfHVC neurons\". Readings (a) the identified projectors found song-locked (19); (b) those\n    plus the non-identified song-locked neurons that peak before onset, read as putative\n    projectors (35); (c) all song-locked neurons (54, which matches the Methods' 17 + 37\n    song-locked neurons of isolate and non-isolate birds). With 19 neurons, percentages near 80%\n    in all three stages are hard to reach, which favours (c). Reproduced when all three\n    percentages are within tolerance under one reading; partially reproduced when the majority\n    peak before onset in every stage but not all three are within tolerance.",
 "new_string": "  criterion: Stage by the bird's age on the recording day (Fig. 3c legend); a burst before onset\n    is a latency below 0 ms. The set of neurons is ambiguous; the legend says \"song-locked putative\n    NIfHVC neurons\". Readings (a) the identified projectors found song-locked (19); (b) those\n    plus the non-identified song-locked neurons that peak before onset, read as putative\n    projectors (35); (c) all song-locked neurons (54, the Methods' 17 + 37 song-locked neurons of\n    isolate and non-isolate birds). The paper's own numbers favour (b). Under (a), at most four\n    projectors were recorded in subsong, and 80% of four or fewer is not a whole count. Under (c),\n    19 of the 54 peak 0 to 25 ms after onset (Results, paragraph 2), so at most 65% peak before\n    onset, below 79% in every stage. All three readings are run. Reproduced when all three\n    percentages are within tolerance under one reading; partially reproduced when the majority\n    peak before onset in every stage but not all three are within tolerance."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "  criterion: Needs each site's position along NIf from post-hoc histology, for the 33 song-locked\n    neurons whose track could be assigned (Supplementary Fig. 3 legend); the author finds whether\n    the dataset holds it, and blocks the claim as data missing when not. A claim of absence whose\n    test the paper does not name. The reading named is a linear regression of latency on position\n    (Pearson correlation) at p < 0.05. Note that R2 = 0.15 over 33 points gives r = 0.39 and p of\n    about 0.03 under that reading, so the paper's test may be another (per bird, or with bird as a\n    factor); the author shows these as variants. Reproduced when R2 is within tolerance and the\n    named test finds no correlation; the effect size is given either way.",
 "new_string": "  criterion: Needs each site's position along NIf from post-hoc histology, for the 33 song-locked\n    neurons whose track could be assigned (Supplementary Fig. 3 legend); the author finds whether\n    the dataset holds it, and blocks the claim as data missing when not. R2 is that of a linear fit\n    of position on latency over the 33 points (Supplementary Fig. 3 legend). A claim of absence\n    whose test the paper does not name, so the test is open. Readings (a) the pooled Pearson\n    correlation at p < 0.05; (b) a linear model of position on latency with bird as a factor, at\n    p < 0.05 for the latency term. Under (a), R2 = 0.15 over 33 points is itself r = 0.39, p of\n    about 0.03, so (a) cannot give both the paper's R2 and its \"no significant correlation\"; a\n    result that matches the R2 but is significant under (a) is not counted against the claim on\n    that ground alone. Reproduced when R2 is within tolerance and the test finds no correlation\n    under (b), or under (a); the effect size and both p-values are given either way, and the\n    outcome is marked as resting on the reading."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "  criterion: Latency tolerances are the paper's stated spread (whether SD or SEM is not said).",
 "new_string": "  criterion: Latency tolerances are the paper's stated spread (whether SD or SEM is not said). The\n    centre of each \"latency ± spread\" is read as the mean of the locked neurons' latencies; the\n    paper does not say mean or median, and the median is shown as a variant."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "  criterion: The 8 neurons are the song-locked projectors recorded in birds whose song has more\n    than one labelled syllable type (n = 8 from two birds, Fig. 4f legend). One-way ANOVA of spike\n    counts (-50 to +20 ms around onset) across syllable types, at 0.05/8. Syllables without a type\n    label are left out. Reproduced when 6 of 8 pass; the tolerance of 0.6 admits only 6.",
 "new_string": "  criterion: The set of 8 neurons from two birds is stated two ways. Readings (a) the song-locked\n    projectors recorded in birds whose song has more than one labelled syllable type (Results,\n    paragraph 6); (b) all NIfHVC neurons recorded in such birds (Fig. 4f legend, \"all NIfHVC\n    neurons recorded in birds singing songs with multiple syllable types\"). The reading that\n    gives 8 neurons from two birds is preferred; both are shown. One-way ANOVA of spike counts\n    (-50 to +20 ms around onset, Methods and Fig. 4e legend) across syllable types, at 0.05/8\n    (Bonferroni, Fig. 4f legend; the factor 8 is read from n). Syllables without a type label are\n    left out. Reproduced when 6 of 8 pass; the tolerance of 0.6 admits only 6."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "    ANOVA F (counts -50 to +20 ms) is nearest 83.6. Reproduced when that F is within tolerance,\n    its p is below 1e-50, and the mean count for the type with more firing exceeds the other in a\n    two-sample t-test at p < 0.05 for some pair of types read as H and M. The legend's t-test p is\n    printed \"p < 48.2e−34\", recorded here as 4.82e-33.",
 "new_string": "    ANOVA F (counts -50 to +20 ms) is nearest 83.6. Reproduced when that F is within tolerance,\n    its p is below the Fig. 4f Bonferroni threshold (0.05/8), and some pair of types, read as H\n    and M, differs in a two-sample t-test at the legend's bound, p < 4.82e-33, with more firing\n    for the type read as M. The legend's t-test p is printed \"p < 48.2e−34\", recorded here as\n    4.82e-33. The p of the ANOVA follows from F and the number of syllables; it is reported, not\n    held to 2e-65."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "    nearest 8.5. Reproduced when F and n are within tolerance, p is below 1e-5, and some pair of\n    types differs by a two-sample t-test at p < 9.5e-5.",
 "new_string": "    nearest 8.5. Reproduced when F and n are within tolerance, the ANOVA p is below the Fig. 6e\n    Bonferroni threshold (0.05/8), and some pair of types, read as P and S, differs by a\n    two-sample t-test at the legend's bound, p < 9.5e-5, with more firing for the type read as P.\n    The ANOVA p follows from F and n; it is reported, not held to 1.5e-6."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "    rhythmic durations cluster at the stimulation period (median within 10%) and the non-rhythmic\n    durations span at least 150 to 900 ms (the range widened by 10%), with a wider spread than the\n    rhythmic ones.",
 "new_string": "    rhythmic durations cluster at the stimulation period (median within 10%) and the non-rhythmic\n    durations span the paper's range with 10% of each bound as tolerance (shortest at most 165\n    ms, longest at least 900 ms), with a wider spread than the rhythmic ones."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "# \"reproduced from ref. 40\", Okubo et al. 2015 (Nature 528, 352), whose recordings are public as\n# CRCNS am-3. The recording-site",
 "new_string": "# \"reproduced from ref. 40\", Okubo et al. 2015 (Nature 528, 352). The paper does not say where\n# those recordings are; that they are CRCNS am-3 is the first reader's statement, not the paper's,\n# and the author confirms it before use. The recording-site"
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mackevicius-2020.yaml",
 "old_string": "    projectors) are found at that stage and at least half of them have a significant peak; partially\n    reproduced when the count differs but at least half of the subsong units are song-locked. The\n    \"at least half\" is set here, as the paper gives no count of locked subsong units; Fig. 3c's\n    80% suggests 4 of 5.",
 "new_string": "    projectors) are found at that stage and at least five of them have a significant peak;\n    partially reproduced when the count differs but at least half of the subsong units are\n    song-locked. The paper gives no count of locked subsong units. The five is read from Fig. 3c,\n    whose 80% for subsong is a whole fraction of six or fewer neurons only as 4 of 5; a sixth\n    locked unit may fall outside the Fig. 3c set (see fig3c-latencies-before-onset, reading b).\n    The \"at least half\" of the partial outcome is set here."
}
```

```
The file claims/mackevicius-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  tail -3 claims/mackevicius-2020.yaml; grep -n "^checks" claims/mackevicius-2020.yaml; grep -rn "^checks:" -A12 claims/*.yaml | head -30
```

```
and a duplication (two ensembles for one tutor syllable, alternating), as the Fig. 9 legend
    describes; and when a rerun of the model across seeds 1 to 100, classified with
    generateOrderData.m, yields at least one run of each kind.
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
claims/adams-2017.yaml-435-  - table3-analysis-subset. The statem
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/mackevicius-2020.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig3c-latencies-before-onset. The criterion favoured reading (c), all 54 song-locked neurons, but the paper's numbers exclude it (19 of the 54 peak 0 to 25 ms after onset, so at most 65% before onset) and exclude (a) (80% in subsong is not a whole fraction of four or fewer projectors). It now says (b) is the reading the numbers allow; all three are still run.
  - fig3-subsong-onset-bursts. The "at least half" threshold was set by the first reader. The full outcome now requires at least five locked subsong units, read from Fig. 3c's 80% (4 of 5, the only whole fraction of six or fewer); "at least half" stays only for the partial outcome and is marked as set here.
  - figs3-no-latency-position-correlation. The criterion named pooled Pearson as the test, under which the paper's own R2 = 0.15 with n = 33 is significant (p about 0.03), so a matching R2 could never reproduce the claim. The test is now named as open, with readings (a) pooled Pearson and (b) a model with bird as a factor; the outcome rests on the reading.
  - methods-isolate-vs-raised. The expected quantities call the latencies means, which the Methods do not say; the criterion now names mean as the reading and median as a variant.
  - fig4-singing-syllable-selectivity. The Fig. 4f legend says "all NIfHVC neurons recorded in birds singing songs with multiple syllable types" where the Results say song-locked ones; both readings are now named, and the Bonferroni factor 8 is marked as read from n.
  - fig4e-example-neuron-singing. The thresholds p < 1e-50 (ANOVA) and p < 0.05 (t-test) were made up. The ANOVA is now held to the Fig. 4f Bonferroni threshold, and the pair of types to the legend's own bound p < 4.82e-33 with more firing for M.
  - fig6d-example-neuron-tutoring. The ANOVA threshold p < 1e-5 was made up; it is now the Fig. 6e Bonferroni threshold, and the t-test direction (more firing for P) is required as the legend says.
  - fig8bc-model-syllable-durations. "Span at least 150 to 900 ms" applied the 10% widening to the upper bound only; the shortest duration may now be up to 165 ms.
  - Header, data from outside. The header said the Okubo et al. 2015 recordings are CRCNS am-3; the paper does not say where they are. It now says so and leaves the location for the author to confirm.
  - Open. Whether the Okubo et al. 2015 recordings (ref. 40, Fig. 3d) are public, and where, is not settled from the paper.
  - Open. The test behind "no significant correlation" (Supplementary Fig. 3, and the tutoring analogue in Results, NIf activity during tutoring, paragraph 2, which has no claim of its own) is not named in the paper.
  - Open. The Supplementary Code 1 details and checksum in the header and model claims were not rechecked here; the code was not opened in this check.
EOF
python tools/claims_check.py claims/mackevicius-2020.yaml paper/10.1038-s41467-020-18732-x.txt; grep -n ": " claims/mackevicius-2020.yaml | grep -v -E "^[0-9]+:\s*(- )?[a-z_]+: " | grep -v "^[0-9]*:#" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -E "—|rather" claims/mackevicius-2020.yaml; git diff --stat
```

```
claims/mackevicius-2020.yaml | 91 +++++++++++++++++++++++++++++++-------------
 1 file changed, 64 insertions(+), 27 deletions(-)
```

**Agent**

I checked the claims file against the paper. I corrected nine problems and left three questions open. The file is ready for an attempt.

**Checker result:** `claims/mackevicius-2020.yaml: 23 claims, 23 quotes, 9 statistical values, 0 problems`. I got the same line before and after my edits.

**Changes, by claim:**
- **fig3c-latencies-before-onset:** The criterion favoured reading (c), all 54 song-locked neurons. The paper's own numbers rule that out: 19 of the 54 peak 0 to 25 ms after onset, so at most 65% peak before onset, but the paper reports at least 79% in every stage. Reading (a), projectors only, is also ruled out, because 80% in subsong cannot be a whole fraction of four or fewer projectors. Reading (b) is the one the numbers allow, and the criterion now says so; all three readings are still run.
- **fig3-subsong-onset-bursts:** The "at least half" threshold was made up. The full outcome now needs at least 5 locked subsong units. That number comes from Fig. 3c: 80% of six or fewer neurons is only possible as 4 of 5. "At least half" remains only for the partial outcome, marked as set by the reader.
- **figs3-no-latency-position-correlation:** The file named a pooled Pearson test. Under that test the paper's own R² = 0.15 with n = 33 is significant (p about 0.03), so a matching R² could never reproduce the claim. The test is now marked as open, with two readings: (a) pooled Pearson, (b) a model with bird as a factor. The outcome is marked as resting on the reading.
- **methods-isolate-vs-raised:** The Methods do not say the latencies are means. Mean is now named as the reading, with the median as a variant.
- **fig4-singing-syllable-selectivity:** The Results say "song-locked" projectors, while the Fig. 4f legend says "all NIfHVC neurons" in those birds. Both readings are now named, and the Bonferroni factor of 8 is marked as taken from n.
- **fig4e-example-neuron-singing:** The thresholds p < 1e-50 (ANOVA) and p < 0.05 (t-test) were made up. They are now the Fig. 4f Bonferroni threshold and the legend's own bound, p < 4.82e-33, with more firing for syllable M.
- **fig6d-example-neuron-tutoring:** The ANOVA threshold p < 1e-5 was made up. It is now the Fig. 6e Bonferroni threshold, and the legend's direction (more firing for syllable P) is required.
- **fig8bc-model-syllable-durations:** The 10% widening was applied to the upper bound only. The shortest duration may now be up to 165 ms, against 150 before.
- **Header, outside data:** The header said the Okubo et al. 2015 recordings are on CRCNS as am-3. The paper does not say this, so the author now has to confirm it.

**Still open:**
- Whether and where the Okubo et al. 2015 recordings (ref. 40, used for Fig. 3d) are public.
- Which test is behind the paper's "no significant correlation" between latency and recording position. This applies to Supplementary Fig. 3 and to the matching tutoring sentence, which has no claim of its own.
- The details and checksum of the model code (Supplementary Code 1) in the header were not rechecked, because I did not open the code.

All changes and open questions are recorded in a new `checks` entry at the end of the file with `ready: true`. Nothing was committed.

## End of run

21 turns, 2 minutes, $1.10 at API prices, result: success.
