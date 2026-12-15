# duvelle-2021 · claims-check · run 49524669959

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i duvelle; cat claims/duvelle-2021.yaml; grep -n -A60 "Reader" docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/duvelle-2021.yaml; python tools/claims_check.py claims/duvelle-2021.yaml paper/10.1016-j.cub.2021.01.005.txt | tail -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^## Reader/,/^## [A-Z]/p' docs/protocol.md | head -120; grep -n "^#" docs/protocol.md | head -40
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
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 140,198p docs/protocol.md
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
[... 38 more lines not kept]
```

**Agent**

Now read the claims file in full.

**Agent calls Read**

```json
{
 "file_path": "claims/duvelle-2021.yaml"
}
```

```
1	# Claims for Duvelle, Grieves, Liu, Jedidi-Ayoub, Holeniewska, Harris, Nyberg, Donnarumma, Lefort,
2	# Jeffery, Summerfield, Pezzulo & Spiers (2021), "Hippocampal place cells encode global location but
3	# not connectivity in a complex space", Current Biology 31, 1221-1233, on EBRAINS dataset
4	# 10.25493/7NJQ-ANH ("Hippocampal place cell recordings in a Four-Room navigation task", v1).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
6	# protocol as stated in docs/protocol.md (pilot-20).
7	#
8	# Text read: the version of record (open access), as served by Europe PMC (PMC7988036, JATS),
9	# in paper/10.1016-j.cub.2021.01.005.txt: Summary, Results with Tables 1 to 3, Discussion, STAR
10	# Methods. Supplement read: Document S1 (Figures S1 to S7, Tables S1 to S4, mmc1.pdf) and Document
11	# S2 (article plus supplement, mmc4.pdf), both extracted into the same text file. Equations lost in
12	# the JATS text (bridge index, decoder, confusion matrix) were read from the mmc4 text. Figure panels
13	# were read from rendered PDF pages: Figure 1 and 2 (mmc4 pages 3 and 6), Figure 4 (page 11), and
14	# Figures S3, S5 and S6 (mmc1 pages 6, 9 and 10). Videos S1 and S2 were not read.
15	#
16	# Code: the paper's MATLAB code is deposited inside the same EBRAINS dataset (Data and code
17	# availability; Key Resources Table). It was not read: the reader may not open the dataset's files,
18	# and the code is among them. No other repository is linked. Every method below is from the STAR
19	# Methods, the legends and the tables; the author may read the deposited code and should say where it
20	# settles a detail named open here.
[... 954 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l paper/*.txt; grep -n "^#\|^==\|^[A-Z][A-Za-z ]\{3,60\}$" paper/10.1016-j.cub.2021.01.005.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.01.005.txt",
 "offset": 1,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.01.005.txt",
 "offset": 300,
 "limit": 480
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.01.005.txt",
 "offset": 879,
 "limit": 210
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.01.005.txt",
 "offset": 1153,
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1016-j.cub.2021.01.005.supp-mmc4.pdf')
print(len(d))
for p in [2,5,10]:
    d[p].get_pixmap(dpi=150).save(f'p{p+1}.png')
d=fitz.open('paper/10.1016-j.cub.2021.01.005.supp-mmc1.pdf')
for p in [5,8,9]:
    d[p].get_pixmap(dpi=150).save(f's{p+1}.png')
"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool; ls .venv* 2>/dev/null | head; python -c "import pypdfium2" 2>&1; uv --version 2>&1
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
uv 0.13.15 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv run --with pymupdf python -c "
import fitz
d=fitz.open('paper/10.1016-j.cub.2021.01.005.supp-mmc4.pdf')
print(len(d))
for p in [2,5,10]:
    d[p].get_pixmap(dpi=200).save(f'p{p+1}.png')
d=fitz.open('paper/10.1016-j.cub.2021.01.005.supp-mmc1.pdf')
for p in [5,8,9]:
    d[p].get_pixmap(dpi=200).save(f's{p+1}.png')
" 2>&1 | tail -3; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

## Prompt

[Image: original 1675x2175, displayed at 1540x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Message**

[Image: original 1675x2175, displayed at 1540x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
}
```

Result: no output.

**Message**

[Image: original 1675x2175, displayed at 1540x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s9.png"
}
```

Result: no output.

**Message**

[Image: original 1654x2339, displayed at 1414x2000. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s6.png"
}
```

Result: no output.

**Message**

[Image: original 1654x2339, displayed at 1414x2000. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Bash**

```bash
cd  sed -n 1570,1760p paper/10.1016-j.cub.2021.01.005.txt | tr '\n' ' ' | sed 's/  */ /g' | fold -w 200
```

Result: not kept, because it reads the paper's text.

**Agent**

The rest of the supplement checks out. Applying the corrections now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "  statement: In One-Way sequences rats pushed the locked door sides less in C1 and C2, and still\n    less in O3.",
 "new_string": "  statement: In One-Way sequences rats pushed all door sides equally in O1 and O2, pushed the locked\n    door sides less in C1 and C2, and still less in O3."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "sides the same way). Reproduced when the interaction has p < 0.05 and closed/control is\n    significantly lower in C1, C2 and O3; partially reproduced when C1 and C2 hold but O3 does not.",
 "new_string": "sides the same way). Reproduced when the interaction has p < 0.05, closed/control is\n    significantly lower in C1, C2 and O3, and no difference is significant in O1 or O2 (Table 1 row\n    E, all other p > 0.15); partially reproduced when C1 and C2 hold but O3 does not."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    two-way ANOVA on box and session with interaction, one value per box per session per sequence;\n    the text says \"univariate ANOVA\", so reading (b) is a one-way ANOVA on session for each box and\n    for session duration. Reproduced when the session effect has p >= 0.05; the effect sizes are\n    reported. The mean session duration is checked against 23 min.",
 "new_string": "    two-way ANOVA on box and session with interaction, one value per box per session per sequence;\n    the text says \"univariate ANOVA\", so reading (b) is a one-way ANOVA on session for each box and\n    for session duration. The text says \"p > 0.05 in all cases\", so reproduced when every term\n    tested (box, session and interaction under (a); session for each box and for duration under\n    (b)) has p >= 0.05; the effect sizes are reported. The mean session duration is checked against\n    23 min."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "session. Reproduced when the period effect has p < 0.05 with speed higher after the bell, and\n    the post hoc test is significant in at least four of the five sessions.",
 "new_string": "session. Reproduced when the period effect has p < 0.05 with speed higher after the bell, and\n    the post hoc test has p < 0.05 in all five sessions (Table 1 row J, all p < 0.001)."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    Reproduced when the effect has p < 0.05 with actual times shorter, and the post hoc test is\n    significant in at least four of the five sessions.",
 "new_string": "    Reproduced when the effect has p < 0.05 with actual times shorter, and the post hoc test has\n    p < 0.05 in all five sessions (Table 1 row K, all p < 0.001)."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    correction (Table 1 row L). Reproduced when the proportion exceeds 0.5 significantly in at least\n    one condition and not in at least one other.",
 "new_string": "    correction (Table 1 row L). Reproduced when the mean proportion is above 0.5 in most of the nine\n    conditions (open sessions at distance 1; C1 and C2 at distances 1, 2 and 3), significantly so in\n    at least one and not in at least one other. Figure 1L marks O1 distance 1, C1 distance 3, C2\n    distances 2 and 3 not significant and the other five significant; the per-condition result is\n    reported against this. Table 1 row L lists ten p-values for the nine plotted conditions, so the\n    table's order is not used."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    M). Reproduced when the proportion is significantly above chance at distance 1 in every session\n    and not significantly above chance at distances 2 and 3.",
 "new_string": "    M). Distance 3 exists only in C1 and C2, so there are twelve conditions; Figure 1M and Table 1\n    row M mark distance 1 significant in every session, and distances 2 and 3 not significant except\n    O1 distance 2 (p = 0.002). Reproduced when the proportion is significantly above chance at\n    distance 1 in every session and not significantly above chance at distance 2 or 3 in O2, C1, C2\n    and O3; O1 distance 2 is reported and not used to judge, as the paper's own result is\n    significant there."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    sequence types, the median observed correlation exceeds the 95th percentile of the shuffle, and\n    in O2 more than 60% of cells exceed the shuffle's 95th percentile in each sequence type. The",
 "new_string": "    sequence types, the median observed correlation exceeds the 95th percentile of the shuffle, and\n    in O2 more than 60% of cells exceed the shuffle's 95th percentile in each sequence type (the\n    Figure S3E legend also gives fewer than 37% below it in Closed-Door and fewer than 30% in\n    One-Way; these fractions are reported against those bounds). The"
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "    and t(115) = 1.1, p = 0.288 (One-Way), read from the figure images; the test of the shift\n    differences shown in Figure S5B and S5E is not named, and the shift comparison is judged on the\n    means.",
 "new_string": "    and t(115) = 1.1, p = 0.288 (One-Way), read from the figure images. Figure S5B and S5E mark the\n    O1-O2 shift as significantly larger than O2-C1 (*** Closed-Door, * One-Way), but the test is not\n    named in the legend, Table S4 or the Methods; the shift comparison is judged on the means, and\n    a one-way ANOVA on session pair with Tukey-Kramer post hoc, the design the paper uses for other\n    per-pair comparisons (Table 2 rows F and L), is shown as a variant."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "  criterion: Pyramidal cells (width above 300 us, sorted as pyramidal) that fail the place cell\n    criteria, analysed as in fig2c-session-correlations-closed-door, fig2dj-correlations-decline-with-time\n    and fig2fl-rate-remapping. Reproduced when O2-C1 correlations are not significantly lower than\n    O1-O2, the lag effect has p >= 0.05, and O2-C1 rate remapping is not significantly higher than\n    O1-O2, in both sequence types. Which cells count as pyramidal non-place cells is not stated\n    beyond this; the cells with mean rate under 5 Hz and width above 300 us that fail the spatial\n    criteria are used.",
 "new_string": "  criterion: Units kept at spike sorting as putative pyramidal cells (Neural activity analyses) that\n    fail the place cell criteria (Unit classification), analysed as in\n    fig2c-session-correlations-closed-door, fig2dj-correlations-decline-with-time and\n    fig2fl-rate-remapping. Reproduced when O2-C1 correlations are not significantly lower than\n    O1-O2, the lag effect has p >= 0.05, and O2-C1 rate remapping is not significantly higher than\n    O1-O2, in both sequence types. The paper does not say which of these units enter Figure S4, nor\n    which cells the rate remapping uses; readings (a) every sorted unit that is not a place cell\n    (325 - 261 = 64 Closed-Door, 232 - 161 = 71 One-Way), (b) those of them with waveform width\n    above 300 us; both are run."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "1/16 for Closed-Door and the two off-box categories are not. How the quadrant boundaries are\n    drawn is given only as lines through the box centroids; the box diagonals and the midlines are\n    the readings, both run.",
 "new_string": "1/16 for Closed-Door and the two off-box categories are not. The Methods give the quadrant\n    boundaries only as linear inequalities centred on the box centroids; Figure 4F draws them as the\n    two box diagonals (quadrants 1 to 4 top, left, right, bottom), and these are used."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/duvelle-2021.yaml",
 "old_string": "# chance\" decoding; how the per-door push rate is normalised; the omnibus design of Figure 1I.",
 "new_string": "# chance\" decoding; how the per-door push rate is normalised; the omnibus design of Figure 1I; which\n# units count as pyramidal non-place cells in Figure S4; the test behind the field shifts of Figure\n# S5B and S5E."
}
```

```
The file claims/duvelle-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  tail -3 claims/duvelle-2021.yaml; grep -rl "^checks:" claims/ | head -2
```

```
features of every cluster on the tetrode. Reproduced when the measures the dataset allows are
    within tolerance. Which session's rate enters the mean firing rate is open; readings (a) the
    session with the highest rate, (b) the mean over sessions.
claims/economo-2018.yaml
claims/gonzalez-2026.yaml
```

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/economo-2018.yaml | head -20
```

```
checks:
- date: "2026-10-20"
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Opening comment. Added two code details read in Ephys.zip Code/ (Figshare doi:10.25378/janelia.7007846 v1),
    the zero weight of a neuron with rank-sum p of 1 in DirectionVector, and the epoch means taking time > start
    and <= end, unlike the CD windows.
  - pt-types-transcriptomic. Statement said the data divide PT neurons into two types; the paper says they suggest
    it.
  - pt-projection-cluster-mapping. Source was paragraphs 4 and 5; both counts are in paragraph 4.
  - pt-types-account-for-all-pt. Statement made the paper's "suggest" a conclusion; reworded to "suggesting".
  - pt-depth. The code plots each unit's depth field (meta.depth), not the session manipulator depth it also stores;
    both are named as readings.
  - pt-lower-heterogeneous-rates. Bartlett's test was made the main reading from the words "χ2 test", which do not
    name a two-sample test, and the code's F test only a variant; both are now readings, and the outcome is the one
    they give.
  - pt-upper-early-preparatory. The rule for "larger" (PTupper 5th percentile above the PTlower median) is not in the
    paper; it is now named as one of two readings fixed here, with the plain comparison of medians.
```

**Agent calls Bash**

```bash
cd  cat >> claims/duvelle-2021.yaml <<'EOF'
checks:
- date: "2026-12-15"
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Opening comment. Added the two details named open below (Figure S4 cell selection, Figure S5 shift
    test) to the list of open details.
  - fig1e-one-way-pushes. Statement and criterion left out the equal pushing in O1 and O2 that the quote
    states and Table 1 row E supports (all other p > 0.15); added to both.
  - fig1i-time-per-box. Criterion judged only the session effect; the text says p > 0.05 in all cases and
    Table 1 row I gives box, session and interaction terms, so every term tested must be non-significant.
  - fig1j-speed-after-bell. Criterion allowed one session in five to fail; Table 1 row J gives all post hoc
    p < 0.001 and the statement says every session, so all five are required.
  - fig1k-door-push-after-bell. Same change as fig1j, from Table 1 row K (all p < 0.001).
  - fig1l-optimal-first-door. Criterion passed with a single significant condition, which does not test
    "tended to"; it now also requires the proportion above 0.5 in most of the nine conditions, and gives
    the Figure 1L pattern. Noted that Table 1 row L lists ten p-values for nine plotted conditions.
  - fig1m-correct-first-foraging. Criterion required no significance at distance 2 in every session, but the
    paper's own O1 distance 2 is significant (Figure 1M, Table 1 row M, p = 0.002); O1 distance 2 is now
    reported and not used to judge.
  - figs3-no-task-remapping. Added the legend's bounds on the remapping fractions in O2 (under 37%
    Closed-Door, under 30% One-Way) to the criterion.
  - figs5-field-shift. Criterion said the shift comparison has no test; Figure S5B and S5E mark it
    significant though the test is unnamed. Kept judgement on means and named a variant test.
  - figs4-non-place-cells. Criterion selected non-place cells by a 5 Hz rate cap and 300 us width that the
    paper does not apply to them; replaced with the paper's definition (sorted pyramidal units that fail
    the place cell criteria) and two readings.
  - fig4gh-decoding-global. Quadrant boundaries were named open with two readings; Figure 4F draws them as
    the box diagonals, which are now used.
  - Not settled. sample-counts, the reported chi-square (0.021, p = 0.89) does not fit the printed counts;
    kept as written in the criterion.
  - Not settled. fig2c and fig2i, the text says O2-C1 correlations "were not different" from O1-O2 while
    Table 2 prints p = 0.015, and row I repeats row C; the criteria handle this and it stays open.
  - Not settled. fig2n-individual-remapping, 13 cells as 4.5% matches no total the paper gives.
  - Not settled. tables2-cluster-quality uses 10% tolerances; Table S2 gives standard deviations across
    cells, which describe spread and not the uncertainty of the mean, so they were not used.
  - Not settled. The deposited MATLAB code was not read (it sits in the dataset); the author should check it
    against each detail named open.
EOF
python tools/claims_check.py claims/duvelle-2021.yaml paper/10.1016-j.cub.2021.01.005.txt | tail -5; grep -n "—\|rather" claims/duvelle-2021.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file `claims/duvelle-2021.yaml` is ready for an attempt (`ready: true`), after 11 corrections and with 5 problems I could not settle.

**Checker:** `claims/duvelle-2021.yaml: 35 claims, 34 quotes, 72 statistical values, 0 problems`. That was the result before my edits and again after them.

I checked each claim against the main text, Tables 1 to 3 and S1 to S4, the Methods, and the figures rendered from the PDFs (Figures 1, 2 and 4, S3 and S5). The quotes, sources and recorded statistics hold up, and the statistics are results, not thresholds used to count cells. Every main finding has a claim, and every claim comes from this paper.

**Changes, by claim:**
- **fig1e-one-way-pushes:** the quote says pushing was equal across doors in O1 and O2, and Table 1 row E supports it (all other p > 0.15). I added this to the statement and the criterion.
- **fig1i-time-per-box:** the criterion only required the session effect to be non-significant. The text says "p > 0.05 in all cases", so now every term must be non-significant.
- **fig1j-speed-after-bell and fig1k-door-push-after-bell:** the criterion let one session in five fail. Tables 1 J and K give post hoc p < 0.001 in every session, so all five sessions are now required.
- **fig1l-optimal-first-door:** the criterion passed on a single significant condition, which does not test "tended to". It now also requires the proportion to be above 0.5 in most of the nine conditions, and gives the pattern from Figure 1L. I also noted that Table 1 row L lists 10 p-values for 9 plotted conditions.
- **fig1m-correct-first-foraging:** the criterion required no significance at distance 2 in any session. But the paper's own result for O1 at distance 2 is significant (Figure 1M, Table 1 row M, p = 0.002), so that condition is now reported but not used to judge.
- **figs3-no-task-remapping:** added the legend's limits on the share of cells that remap in O2 (under 37% Closed-Door, under 30% One-Way).
- **figs5-field-shift:** the criterion said the shift comparison had no test. Figures S5B and S5E mark it significant, though the test is never named. It is still judged on the means, with a one-way ANOVA plus Tukey-Kramer shown as a variant.
- **figs4-non-place-cells:** the criterion picked cells using a 5 Hz cap the paper does not apply to these cells. I replaced it with the paper's definition (sorted putative pyramidal units that fail the place cell criteria), with two readings: all of them, or only those with waveform width above 300 µs.
- **fig4gh-decoding-global:** the criterion listed the quadrant boundaries as open, with two readings. Figure 4F draws them as the box diagonals, so the diagonals are now used.
- **Opening comment:** added the two new open details to its list.

**Still open** (recorded under `checks`):
- **sample-counts:** the reported chi-square (0.021, p = 0.89) does not fit the printed counts.
- **fig2c and fig2i:** the text says O2-C1 and O1-O2 correlations "were not different", but Table 2 prints p = 0.015, and row I repeats row C exactly.
- **fig2n:** 13 cells is given as 4.5%, which matches no total in the paper (13 of 261 is 5.0%).
- **tables2-cluster-quality:** the tolerances are 10% of each value. Table S2's standard deviations describe the spread across cells, not the uncertainty of the mean, so I did not use them.
- **The paper's MATLAB code** is stored inside the dataset, so neither the writer nor I read it. The author should check it against each detail listed as open.

Nothing was committed or pushed.

## End of run

41 turns, 4 minutes, $1.66 at API prices, result: success.
