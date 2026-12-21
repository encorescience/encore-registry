# jercog-2019 · claims-check · run 49214786809

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper | grep -i jercog; python tools/claims_check.py claims/jercog-2019.yaml paper/jercog-2019.txt; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper; sed -n '/^## Reader/,/^## [A-Z]/p' docs/protocol.md
```

```
10.1038-s41467-019-10139-7.supp-41467_2019_10139_MOESM1_ESM.pdf
10.1038-s41467-019-10139-7.txt
hc-22.data-description.txt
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
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/jercog-2019.yaml paper/10.1038-s41467-019-10139-7.txt; wc -l claims/jercog-2019.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/jercog-2019.yaml"
}
```

```
1	# Claims for Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019), Nature Communications
2	# 10, 2333, doi:10.1038/s41467-019-10139-7, on CRCNS hc-22.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader).
5	#
6	# Text read: the version of record (PMC6536526, Europe PMC full-text XML, as supplied under
7	# paper/), with Results, figure legends of Figures 1 to 3, Methods and Data availability, and the
8	# Supplementary Information PDF (legends of Supplementary Figures 1 to 9). No PDF of the main
9	# article was supplied, so the figures were not seen. The extraction dropped the display
10	# equations of the Methods (the spatial information formula, the model equation, the variance
11	# explained formulas of Fig. 1a and Fig. 2c), and the last Methods paragraph ("In Fig. 2c, we
12	# compared ... and") stops mid-sentence. The model equation is given in words in the Results
13	# (R(x, y, H) = alpha + g cos(theta - theta_p)); the variance explained formulas are missing, and
14	# the criteria that need them name readings. The Source Data file was not supplied and is not
15	# used.
16	#
17	# Code: the paper links no analysis code (Data availability names only the Source Data file and
18	# CRCNS hc-22). The fits used MATLAB fminsearch (Methods, Model fitting). Every method below is
19	# from the Results, the Methods or the legends.
20	#
[... 480 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-10139-7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "#   (\"at least 500 ms in each spatial bin over at least 4 different visits\"). In both, 500 ms is\n#   the total over the visits. How",
 "new_string": "#   (\"at least 500 ms in each spatial bin over at least 4 different visits\"). Whether 500 ms is\n#   the total over the visits or is needed on each of the 4 visits is also open; the wording of\n#   both passages reads most naturally as the total, the main reading, with 500 ms per visit as a\n#   variant. How"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    common method (the equation itself is missing from the supplied text). Spike trains",
 "new_string": "    common method (the equation itself is missing from the supplied text). Whether r(x, y) here is\n    the H-averaged rate of the common method or the plain map of spikes over occupancy per spatial\n    bin, and whether the occupancy and 0.5 Hz rules apply, is not said; both maps are computed,\n    with all occupied bins. Spike trains"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    (b) the cells with more than 400 spikes. Holds when",
 "new_string": "    (b) the cells with more than 400 spikes; (c) all recorded neurons above 0.1 Hz (the sentence\n    begins with \"most of the recorded neurons\"). Holds when"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    (x, y, H) bins; (b) the same on R, where it reduces to the variance of r(x, y) against the\n    total. Holds when, under one reading, the median over the analysed neurons is below 50%.",
 "new_string": "    (x, y, H) bins; (b) the same on the spike counts per frame, the prediction for a frame being\n    30 times... r(x, y) of its spatial bin divided by 30, over the kept frames. The paper sets no\n    summary for \"typically\"; fixed here, holds when, under one reading, the median over the\n    analysed neurons is below 50%, and so is the median over the neurons with significant spatial\n    information (fig1a-spatial-information), the \"most significant neurons\"."
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Oops, I left a stray fragment in that last edit; fixing it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "the prediction for a frame being\n    30 times... r(x, y) of its spatial bin divided by 30, over the kept frames.",
 "new_string": "the prediction for a frame being\n    r(x, y) of its spatial bin divided by 30, over the kept frames in used bins."
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    p: 6.0e-14\n    n: 697 neurons\n",
 "new_string": "    p: 6.0e-14\n"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    (Supplementary Fig. 3b). Holds when, under one reading,",
 "new_string": "    (Supplementary Fig. 3b). The paper sets no test; fixed here, holds when, under one reading,"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    population mean tuning strength of the common method at each shift. Holds when",
 "new_string": "    population mean tuning strength of the common method at each shift. The paper sets no test;\n    fixed here, holds when"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "    tolerance under one pairing and one reading, each well below a third of the neurons.",
 "new_string": "    tolerance under one pairing and one reading."
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jercog-2019.yaml",
 "old_string": "  criterion: A claim of absence, judged on the paper's test (Methods, procedure 4). The density map\n    of the reference points within the box on the 10 by 10 grid,",
 "new_string": "  criterion: A claim of absence, judged on the paper's test (Methods, procedure 4). Which points\n    enter is open; the Results and the Methods speak of points within the box, the Fig. 3e legend of\n    points \"inside and near the enclosure\". Readings are (a) points within the box, the main\n    reading; (b) points within the box or near it, as a variant. The density map\n    of these reference points on the 10 by 10 grid of the box,"
}
```

```
The file claims/jercog-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  cat >> claims/jercog-2019.yaml <<'EOF'
checks:
- date: 2026-12-14
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - common method, occupancy rule. The file fixed 500 ms as the total over visits, which neither the Results nor the Methods say; now open, total as the main reading and 500 ms per visit as a variant.
  - fig1a-spatial-information. The map used for spatial information (H-averaged or plain occupancy map) and whether the bin rules apply are not given in the Methods; both maps are now named. Added all recorded neurons as a denominator reading, since the sentence opens on the recorded neurons.
  - fig1a-place-variance-small. Reading (b) of the variance explained (on R) gives about zero by construction and is not a reading of the text; replaced with the variance of the frame spike counts. The median rule is now marked as fixed here, and it is also applied to the neurons with significant spatial information, as the statement is about the most significant neurons.
  - fig1d-hd-tuning. Removed n of 697 from the chi-square entry; the paper gives no n for the test.
  - supfig3-angular-sampling and supfig4-time-shift. The decision rules are the file's own; now marked as fixed here, since the paper reports no test.
  - fig1f-not-behavioural. Removed the condition "well below a third of the neurons", a bound the paper does not set and the tolerances already cover.
  - fig3e-no-central-clustering. The Fig. 3e legend speaks of points inside and near the enclosure, the Results and Methods of points within the box; the set of points is now open, within the box as the main reading.
  - open. The variance explained formulas (Fig. 1a, Fig. 2c) and the spatial information equation are missing from the supplied text; the readings stand in for them until the PDF of the article is read.
  - open. The pairing of 13.4% and 11.2% with velocity and direction of motion differs between the Results and the Fig. 1f legend on one side and the Methods and Supplementary Fig. 5 on the other; the claim allows either pairing.
  - open. The paper's paired t test for distal reference point directions (fig3f-distal-south-east) is not specified enough to repeat; the claim is judged on the percentile band of Methods procedure 5.
EOF
python tools/claims_check.py claims/jercog-2019.yaml paper/10.1038-s41467-019-10139-7.txt; grep -n ' — \|rather' claims/jercog-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/jercog-2019.yaml | grep -n '[^ ]: ' | grep -v '^\S*:\s*\(-\|  \)\?\s*\(date\|kind\|model\|ready\|changes\)'
```

```
(Bash completed with no output)
```

**Agent**

**Checker:** `claims/jercog-2019.yaml: 22 claims, 22 quotes, 7 statistical values, 0 problems`. It gave the same line before and after my edits. The paper text is `paper/10.1038-s41467-019-10139-7.txt`.

**Changes, by claim:**
- **Common method (header):** the file said the 500 ms occupancy rule is the total over visits. The paper doesn't say that, so it is now open: the total is the main reading and 500 ms on each visit is a variant.
- **fig1a-spatial-information:** the Methods don't say which map spatial information is computed on (the heading-averaged rate or a plain occupancy map), or whether the bin rules apply. Both maps are now named. I also added "all recorded neurons" as a denominator reading, because the sentence starts from "most of the recorded neurons".
- **fig1a-place-variance-small:** reading (b) computed variance explained on R, which gives about zero by construction, so it was not a reading of the text. I replaced it with variance explained on the spike counts per frame. The median rule is now marked as the file's own choice, and it now also applies to neurons with significant spatial information, because the statement is about "the most significant neurons".
- **fig1d-hd-tuning:** removed `n: 697 neurons` from the chi-square entry. The paper gives no n for that test.
- **supfig3-angular-sampling and supfig4-time-shift:** the decision rules are now marked as the file's own, since the paper reports no test for either.
- **fig1f-not-behavioural:** removed "well below a third of the neurons". The paper sets no such bound, and the tolerances already cover it.
- **fig3e-no-central-clustering:** which points enter is now open. The Results and Methods say points within the box (the main reading); the Fig. 3e legend says points "inside and near" the enclosure (a variant).
- I added a `checks` entry dated 2026-12-14 that lists each change and its reason.

I checked the other claims against the text and found nothing wrong: statements, sources, statistics, tolerances and criteria all hold. Every main finding has a claim, and none comes from outside the paper.

**Still open (recorded in the checks entry):**
- The supplied text is missing the equations for variance explained (Figs. 1a and 2c) and for spatial information. The criteria use named readings in their place.
- The paper pairs 13.4% and 11.2% with velocity and direction of motion in two different ways. The Results and the Fig. 1f legend give one pairing; the Methods and Supplementary Fig. 5 give the other. The claim accepts either.
- The paper's paired t test for the direction of distal reference points (fig3f-distal-south-east) is not described well enough to repeat. The claim is judged on the percentile-band test from the Methods instead.

**Ready:** yes, and the checks entry says `ready: true`. Nothing was committed or pushed.

## End of run

18 turns, 2 minutes, $0.71 at API prices, result: success.
