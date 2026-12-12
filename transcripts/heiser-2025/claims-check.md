# heiser-2025 · claims-check · run 48256911033

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i heiser; python tools/claims_check.py claims/heiser-2025.yaml paper/heiser-2025.txt; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; sed -n '/^## Reader/,/^## [A-Z]/p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/heiser-2025.yaml paper/10.1038-s41467-025-58688-4.txt; wc -l claims/heiser-2025.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/heiser-2025.yaml"
}
```

```
1	# Claims for Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl
2	# (2025), "Brain-wide microstrokes affect the stability of memory circuits in the hippocampus",
3	# Nature Communications, doi:10.1038/s41467-025-58688-4, on DANDI:001184.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
6	# Actions"), 2026-12-09, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read: the version of record (paper/10.1038-s41467-025-58688-4.txt, Europe PMC
9	# PMC11992252, open access JATS): main text, figure legends, Methods, Data and Code
10	# availability. The Supplementary Information (41467_2025_58688_MOESM1_ESM.pdf: Table S1 with
11	# the test and exact p-value of every significant comparison, Table S2 with each mouse's ID,
12	# strain, sex, group and neurons imaged per session, Figures S1 to S8 with legends) is in the
13	# same text file and was read there; the PDF was not opened, as the text was legible. The
14	# Source Data workbook and the Peer Review file are not under paper/ and were not read.
15	# Figure panels were read from their legends and the Results; no claim needs a value read off
16	# a plot.
17	#
18	# Code read (Code availability, Zenodo doi:10.5281/zenodo.14906653): the GitHub repository
19	# Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit
20	# 2bc9f982a7805f62087403634660c4a9a51cc74b (2025-01-28). It holds the DataJoint table code of
[... 928 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/heiser-2025.yaml",
 "offset": 949
}
```

```
949	    unit: percent
950	  - quantity: sensitivity, No-Recovery, early
951	    value: 72.1
952	    tolerance: 1.6
953	    unit: percent
954	  depends_on:
955	  - fig3d-decoder-healthy-above-chance
956	  criterion: Within-session decoder as in the header, per mouse and phase, with the mouse
957	    excluded by fig3d-decoder-healthy-above-chance left out; two-way RM ANOVA with GG and
958	    Tukey-Kramer. Reproduced when at least five of the six values are within tolerance and
959	    both early accuracy comparisons and the No-Recovery sensitivity comparison have p < 0.05
960	    with the stroke group lower; partially when the comparisons hold but fewer values are
961	    within tolerance, or two of the three comparisons hold.
962	- id: fig3de-decoder-recovery-late
963	  statement: In Recovery mice, decoder accuracy and reward-zone sensitivity improve from the
964	    early to the late phase (accuracy 21.2%, sensitivity 83.5% late).
965	  source: Results, Functional stability of spatial coding influences cognitive outcome,
966	    paragraph 2; Figure 3D, 3E
967	  quote: >-
968	    The decoder showed a significantly improved accuracy and sensitivity to predict the animal's
[... 602 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 67,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (45 claims, 0 problems). I'm now reading the Methods and the supplement so I can check each claim against them.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 126,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 206,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '306,1075p' paper/10.1038-s41467-025-58688-4.txt | tr '\n' ' ' | sed 's/=== page/\n=== page/g' | fold -w 4000 -s
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker is clean. I've read the main text, Methods, Table S1, Table S2 and the supplementary legends. Now making the corrections I can support from the paper.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  statement: In healthy networks, place cells remain place cells 3 days later more often than\n    chance (dP 13.5%), and noncoding cells become place cells less often than chance (dP\n    -1.3%).",
 "new_string": "  statement: In healthy networks, place cells remain place cells on the next day more often\n    than chance (dP 13.5%), and noncoding cells become place cells less often than chance (dP\n    -1.3%)."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  criterion: dP per mouse for healthy session pairs 3 days apart, as in the header, for the 20\n    mice; one-sample two-sided t-tests against 0, Bonferroni over the two transitions.",
 "new_string": "  criterion: dP per mouse for healthy session pairs, as in the header, for the 20 mice. The\n    Results (\"to be a place cell on the next day in healthy networks\") and the Figure 2B legend\n    (\"on the next days\") pair consecutive healthy sessions, which were imaged on consecutive\n    days (Results, paragraph 5, \"5 consecutive days pre-stroke\"); the 3-day pairs of the\n    header (code, and Figure 2C legend for the post-stroke phases) are a second reading. The\n    two readings are run and reported. One-sample two-sided t-tests against 0, Bonferroni\n    over the two transitions."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  statement: A generalized linear model finds no significant association between the number of\n    microspheres in any brain region and the early post-stroke task performance.",
 "new_string": "  statement: Regression models find no significant association between the number of\n    microspheres in any brain region and the early post-stroke task performance or metrics of\n    neural coding."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    of the fraction of a mouse's spheres in Allen VIS areas against its relative task\n    performance, early and late, at p < 0.05. Reproduced when neither is significant; r is\n    reported.",
 "new_string": "    of the fraction of a mouse's spheres in Allen VIS areas against its task performance,\n    early and late, at p < 0.05. The paper does not say which performance measure; readings\n    (a) performance relative to the healthy baseline (as Figure S1H), (b) SI in bits (as\n    Figure 1F); both are run. Reproduced when neither phase is significant under either\n    reading, not reproduced when a phase is significant under both; otherwise the outcome\n    rests on the reading and is marked so. r is reported."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 3;\n    Figure S2D to S2F\n  quote: Notably,",
 "new_string": "  source: Results, Microstrokes impair spatial memory and place cell stability, paragraphs 3\n    and 4; Figure S2D to S2F\n  quote: Notably,"
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    against Stroke 9) and mean licks per trial (Sham, Recovery, No Recovery); two-way RM ANOVA\n    with GG and Tukey-Kramer (Figure S2 legend). Reproduced when no between-group comparison\n    within a phase has p < 0.05; not reproduced when any has.",
 "new_string": "    against Stroke 9) and mean licks per trial (Sham, Recovery, No Recovery); two-way RM ANOVA\n    with GG. The Figure S2 legend names Tukey-Kramer comparisons and Table S1 (S2 D-F)\n    Bonferroni; both are run. Reproduced when no between-group comparison within a phase has\n    p < 0.05 under either; not reproduced when one has under both; otherwise the outcome\n    rests on the choice and is marked so."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    imaged cells per session. Reproduced when the place cell pair CDF lies\n    below the noncoding pair CDF at high r and, of pairs above the session's 95th percentile,\n    place cell pairs are overrepresented relative to their share of all pairs (more than 5% of\n    place cell pairs above the percentile, against less than 5% of noncoding pairs).",
 "new_string": "    per pair class (place cell pairs, noncoding pairs)."
}
```

```
<tool_use_error>String to replace not found in file.
String:     imaged cells per session. Reproduced when the place cell pair CDF lies
    below the noncoding pair CDF at high r and, of pairs above the session's 95th percentile,
    place cell pairs are overrepresented relative to their share of all pairs (more than 5% of
    place cell pairs above the percentile, against less than 5% of noncoding pairs).</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    pair class (place cell pairs, noncoding pairs). Reproduced when the place cell pair CDF lies\n    below the noncoding pair CDF at high r and, of pairs above the session's 95th percentile,\n    place cell pairs are overrepresented relative to their share of all pairs (more than 5% of\n    place cell pairs above the percentile, against less than 5% of noncoding pairs).",
 "new_string": "    pair class (place cell pairs, noncoding pairs). Two parts. (1) The largest gap between the\n    two CDFs lies at about the 95th percentile of all pairs, with the place cell pair CDF\n    below (Figure 5C legend). (2) \"Most cell pairs with high synchronous activity ... were\n    place cells\"; readings (a) more than half of the pairs above the session's 95th\n    percentile are place cell pairs, (b) place cell pairs are overrepresented there relative\n    to their share of all pairs (more than 5% of place cell pairs above the percentile, against\n    less than 5% of noncoding pairs, the measure of Figure 5D and S5B). Reproduced when both\n    parts hold, part 2 under either reading; partially when one part holds. The percentile at\n    which the gap is largest is reported."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    distance of place fields to the next zone for unstable minus stable place cells, Wilcoxon",
 "new_string": "    distance of place fields to the next zone for stable minus unstable place cells (positive\n    when unstable place cells are closer, Results, paragraph 3), Wilcoxon"
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  criterion: All cell pairs of all sessions of the 20 mice, Euclidean distance between ROI\n    centres against the pair's dF/F r.",
 "new_string": "  criterion: All cell pairs of the 20 mice, Euclidean distance between ROI centres against the\n    pair's dF/F r. The legend speaks of the pair's \"average pairwise dF/F correlation\" without\n    saying over what; readings (a) per pair, r averaged over its sessions, (b) each pair in\n    each session as one point."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "    ANOVA with Bonferroni. Reproduced when no sex effect or sex comparison has p < 0.05; not\n    reproduced when any has.",
 "new_string": "    ANOVA. The post-hoc correction is named three ways (Figure S8 legend Bonferroni, and\n    Tukey-Kramer for S8B; Table S1 Šídák); the sex main effects do not depend on it, and\n    the comparisons are run with Bonferroni and Šídák. Reproduced when no sex effect or sex\n    comparison has p < 0.05; not reproduced when any has under both corrections."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  criterion: Per mouse with histology, the extrapolated whole-brain sphere count against its\n    mean SI task performance (bits) in the early phase (Figure 1F legend).",
 "new_string": "  criterion: Per mouse with histology, the extrapolated whole-brain sphere count against its\n    mean SI task performance (bits) in the early phase (Figure 1F legend). The legend does not\n    say which mice enter the post-stroke correlations; readings (a) all mice with sphere\n    counts, sham-operated included, (b) injected mice only."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "#   phase, the counts of tracked cells going from class A on one session to class B on the\n#   session 3 days later, summed",
 "new_string": "#   phase, the counts of tracked cells going from class A on one session to class B on the\n#   session 3 days later (for the healthy phase of Fig 2B the Results say the next day; see\n#   fig2b-healthy-transitions), summed"
}
```

```
<tool_use_error>String to replace not found in file.
String: #   phase, the counts of tracked cells going from class A on one session to class B on the
#   session 3 days later, summed</tool_use_error>
```

**Agent calls Bash**

```bash
cd  grep -n "^checks" claims/heiser-2025.yaml; tail -3 claims/heiser-2025.yaml
```

```
Tukey-Kramer for S8B; Table S1 Šídák); the sex main effects do not depend on it, and
    the comparisons are run with Bonferroni and Šídák. Reproduced when no sex effect or sex
    comparison has p < 0.05; not reproduced when any has under both corrections.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "#   session 3 days later, summed over",
 "new_string": "#   session 3 days later (for the healthy phase of Fig 2B the Results say the next day; see\n#   fig2b-healthy-transitions), summed over"
}
```

```
The file claims/heiser-2025.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  cat >> claims/heiser-2025.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2b-healthy-transitions, statement and criterion said healthy pairs 3 days apart; the
    Results and Figure 2B legend say the next day and healthy sessions were on consecutive
    days, so next-day pairs are the main reading and 3-day pairs (code) a second one; header
    note added.
  - figs1h-no-region-effect, statement covered only task performance while the quote and
    criterion include the neural coding metrics (Figure S1I, OLS); statement widened to match.
  - figs1g-visual-areas, the criterion fixed relative performance, which the paper does not
    name; relative performance and SI in bits are now both named as readings.
  - figs2-no-licking-speed-change, the Figure S2 legend says Tukey-Kramer and Table S1 says
    Bonferroni; both are now run and the rule for disagreement stated; source extended to
    paragraph 4, where running speed is cited.
  - fig5c-synchronous-pairs-place-cells, the criterion did not test the legend's point that
    the CDFs differ most at the 95th percentile, and replaced "most cell pairs ... were place
    cells" by overrepresentation only; both parts and both readings of "most" are now named.
  - figs6-reward-distance-stability, the criterion's difference had the sign opposite to the
    Results (positive when unstable place cells are closer); corrected to stable minus
    unstable.
  - figs5a-distance-synchrony, the legend's "average pairwise correlation" does not say over
    what; per-pair session average and per-session pairs named as readings.
  - figs8-no-sex-difference, the post-hoc correction is Bonferroni in the legend, Tukey-Kramer
    for S8B and Šídák in Table S1; criterion no longer fixes Bonferroni alone.
  - fig1f-spheres-performance, which mice enter the post-stroke correlation is not stated;
    with and without sham-operated mice named as readings.
  - Open, not settled from the paper. The code-derived details in the header (transition
    pairing, PVC slope window and scale, decoder zone widening, place cell rule over a phase)
    could not be checked against the repository here, as only the paper is available to this
    check.
  - Open. How the one Recovery mouse excluded from Figure 3D to 3F was judged not above chance
    is not stated; the criterion's per-mouse test is a reading.
EOF
python tools/claims_check.py claims/heiser-2025.yaml paper/10.1038-s41467-025-58688-4.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes after my edits: `claims/heiser-2025.yaml: 45 claims, 44 quotes, 83 statistical values, 0 problems`. It gave the same result before them. The file is ready (`ready: true`). Nothing is committed.

**Changes, by claim:**
- **fig2b-healthy-transitions:** the claim compared healthy sessions 3 days apart, but the Results and the Fig 2B legend say "the next day", and healthy sessions were on consecutive days. The statement now says next day. The criterion runs next-day pairs as the main reading and the code's 3-day pairs as a second one. I added a note to the header saying the same.
- **figs1h-no-region-effect:** the statement covered only task performance, while the quote and criterion also include the neural coding metrics (Fig S1I). I widened the statement to match.
- **figs1g-visual-areas:** the criterion assumed performance relative to baseline, which the paper does not specify. Relative performance and SI in bits are now both readings.
- **figs2-no-licking-speed-change:** the Fig S2 legend says Tukey-Kramer and Table S1 says Bonferroni. The criterion now runs both and says what happens when they disagree. I also added paragraph 4 to the source, since running speed is cited there.
- **fig5c-synchronous-pairs-place-cells:** the criterion did not test the legend's statement that the two distributions differ most at the 95th percentile. It also turned "most cell pairs … were place cells" into overrepresentation only. Both parts are now in, and "most" has two readings: more than half, or overrepresented.
- **figs6-reward-distance-stability:** the distance difference had the opposite sign to the Results. It is now stable minus unstable, positive when unstable place cells are closer to a reward zone.
- **figs5a-distance-synchrony:** the legend's "average pairwise correlation" does not say what is averaged. Two readings are named: each pair averaged over its sessions, or each pair in each session as one point.
- **figs8-no-sex-difference:** the correction for the comparisons is given three ways (Bonferroni in the legend, Tukey-Kramer for S8B, Šídák in Table S1). The criterion no longer fixes Bonferroni alone.
- **fig1f-spheres-performance:** the paper does not say which mice enter the post-stroke correlation. The two readings are with and without the sham-operated mice.

**Still open (recorded under `checks`):**
- Several details in the header come from the analysis code, not the paper: how transitions are paired, the window and unit of the PVC slope, how the decoder widens reward zones, and how a cell counts as a place cell over a phase. Only the paper is available to this check, so I could not confirm them.
- The paper does not say how the one Recovery mouse excluded from Fig 3D–F was judged not above chance. The criterion's per-mouse test is a reading.

**Coverage:** every main finding (Figs 1F–G, 1J–L, 2B–D, 3A–F, 4A–G, 5B–G and the supplementary findings) has a claim. All claims come from this paper.

## End of run

27 turns, 3 minutes, $1.61 at API prices, result: success.
