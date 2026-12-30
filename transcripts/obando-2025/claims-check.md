# obando-2025 · claims-check · run 50698353999

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i obando; cat claims/obando-2025.yaml; grep -n "Reader" -A60 docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i 2416720122; wc -l claims/obando-2025.yaml paper/10.1073-pnas.2416720122.txt; python tools/claims_check.py claims/obando-2025.yaml paper/10.1073-pnas.2416720122.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -60
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 155
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/obando-2025.yaml"
}
```

```
1	# Claims for Masís Obando, Musslick & Cohen (2025), "Learning expectations shape cognitive control
2	# allocation", PNAS 122, doi:10.1073/pnas.2416720122, tested on OSF:w46ev (relation primary).
3	#
4	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did
6	# not open the dataset's data or files. Its title and description were read from the registry's
7	# target record (targets/osf.json); that record also lists file paths, of which the first few
8	# (rawdata/*.json) were printed while the title was read. No file was opened.
9	#
10	# Text read: the version of record as served by Europe PMC (PMC12595486, open access JATS,
11	# paper/10.1073-pnas.2416720122.txt), with the Significance statement, main text, figure legends,
12	# Materials and Methods and Data Availability, and the SI Appendix (pnas.2416720122.sapp.pdf, its
13	# text extracted with PyMuPDF; the PDF itself is not stored), which holds the supplementary
14	# Methods, the Supplemental Discussion, Tables S1 to S13 and Figs. S1 to S21. No figure was read
15	# from a PDF; the main figures and the SI figures are known from their legends and the text.
16	#
17	# Code read: none. Data Availability says "Data and code are available at https://osf.io/w46ev/",
18	# the same OSF project as the dataset, so the code is among the dataset's files, which this run
19	# was told not to open; the OSF API was also not reachable from the run. No method detail below is
20	# settled by code. The SI names the software: Python, HDDM with the HDDM-LAN(nn) extension for the
[... 828 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passed (31 claims, 0 problems). Now reading the paper to check each claim against it.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 400,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 1100,
 "limit": 800
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 1900,
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "# - O2, the coding of coherence in Eqs. 16 and 17. Readings, (a) a proportion (0.05, 0.10, 0.15);\n#   (b) percent (5, 10, 15).\n# - O3, the t0 subtracted to make decision time. Readings, (a) the group mean, 310 ms, as the SI\n#   Methods state for the DDM fits; (b) each participant's own mean signal detection time.",
 "new_string": "# - O2, the coding of coherence in Eqs. 16 and 17, settled by the size of the Table S1 and S2\n#   coefficients. Coded as a proportion (0.05, 0.10, 0.15): a coherence effect of 1.468 on outcome\n#   (intercept 0.457) and a trial by coherence effect of -0.321 s on DT are possible only so; coded\n#   in percent they would put accuracy above 1 and decision time below 0.\n# - O3, the t0 subtracted to make decision time, settled by the SI Methods (Baseline signal\n#   detection task): the average over participants, 310 ms, subtracted from every reaction time;\n#   the Methods define DT = RT - t0 for the linear regressions too. Each participant's own mean\n#   signal detection time is a variant, shown but not counted toward a match."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "#   lme4); (b) log base 10.",
 "new_string": "#   lme4); (b) log base 10.\n# - O9, whether the Block 1 regressors (starting drift rate, change in drift rate, inferred final\n#   threshold) are centered or scaled before Eqs. 14 and 15 and the Block 2 DDM variants. The\n#   Methods and SI say nothing. With an interaction term, centering changes what the main effects\n#   measure and can change their sign. Readings, (a) raw, the default of HDDM and pymer4;\n#   (b) mean-centered; (c) z-scored."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "intercept near 0.5 and accuracy rising with coherence). Trial scale O1 (a, b, d), coherence\n    coding O2 and trial selection O4 are open.",
 "new_string": "intercept near 0.5 and accuracy rising with coherence). Coherence is a proportion (O2). Trial\n    scale O1 (a, b, d) and trial selection O4 are open."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    (negative trial by coherence interaction), with no main effect of coherence.",
 "new_string": "    (negative trial by coherence interaction)."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "CIs. Trial scale O1 (a, b, d), coherence coding O2, t0 O3 and trial selection O4 are open (O3\n    moves only the intercept).",
 "new_string": "CIs. Coherence is a proportion (O2) and t0 is 310 ms (O3). Trial scale O1 (a, b, d) and trial\n    selection O4 are open."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    (O5); trial scale O1, t0 O3, trials O4 open.",
 "new_string": "    (O5); trial scale O1 and trials O4 open; t0 is 310 ms (O3)."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now fig3f overlap, fig3b, fig4c, and the Table S6 to S7 criteria.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    of the intercept of initial threshold from the fit of fig3e-drift-scales-with-coherence. The\n    interval is the 89% high-density interval the SI uses for posteriors (Figs. S9, S11). Reproduced",
 "new_string": "    of the intercept of initial threshold from the fit of fig3e-drift-scales-with-coherence. The\n    paper gives no interval or threshold for \"largely overlapped\"; the 89% high-density interval\n    the SI uses for its other posteriors (Figs. S9, S11) is adopted, an assumption. Reproduced"
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "  criterion: Decision time is RT minus t0 (O3) over the first 25 trials of Block 2",
 "new_string": "  criterion: Decision time is RT minus 310 ms (O3) over the first 25 trials of Block 2"
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    (Methods, DDM regressions; Table S13). Regressors enter raw, as the Methods give no\n    standardization. Open, O1, O3 to O7. Reproduced when, under one reading, the posterior means\n    of starting drift rate, change in drift rate and inferred final threshold are positive with\n    89% HDIs (the SI's interval) above 0, and the interaction's posterior mean is negative;\n    partially reproduced when the signs hold but an HDI of a main effect includes 0. The\n    interaction's HDI is reported.",
 "new_string": "    (Methods, DDM regressions; Table S13). Open, O1, O4 to O7 and O9 (centering of the\n    regressors). Reproduced when, under one reading, the posterior means of starting drift rate\n    and change in drift rate are positive with 89% HDIs (the SI's interval) above 0, the\n    interaction's posterior mean is negative, and the inferred final threshold's posterior mean\n    is positive (Fig. S9 legend, signs consistent with the model); partially reproduced when the\n    signs hold but an HDI of starting or change in drift rate includes 0. The HDIs of the\n    interaction and of inferred final threshold are reported."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    threshold + (1 | participant), with pymer4 (Satterthwaite p-values), on the first 25 Block 2\n    trials, regressors as in fig4c-block2-threshold-regression. Tolerances are the half-widths of\n    the Table S6 95% CIs; the observation count, zero tolerance, checks trial selection. Open, O1,\n    O3 to O6 and O8.",
 "new_string": "    threshold + (1 | participant), with pymer4 (Satterthwaite p-values), on the first 25 Block 2\n    trials, DT in seconds (the reading under which the intercept, -0.225, is a plausible log\n    decision time), regressors as in fig4c-block2-threshold-regression. Tolerances are the\n    half-widths of the Table S6 95% CIs; the observation count, zero tolerance, checks trial\n    selection. Open, O1, O4 to O6, O8 and O9."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    from the fit of fig3e-drift-scales-with-coherence, on decision time * trial. Open, O1, O3, O4,\n    O5, O6.",
 "new_string": "    from the fit of fig3e-drift-scales-with-coherence, on decision time * trial. Open, O1, O4, O5,\n    O6; decision time is RT minus 310 ms (O3)."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "  criterion: Decision time is RT minus t0 (O3), trials O4, over the 159 included participants.",
 "new_string": "  criterion: Decision time is RT minus 310 ms (O3), trials O4, over the 159 included participants\n    (the 30,852 denominator is the Table S1 count for them; the Fig. S6 legend gives n = 195, and\n    accuracy is also reported over all participants as a variant)."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Next: the ddm-fit-sanity and table-s11 sources, ddm-fit-sanity's Block 2 prior, the figs14 prior, figs18 timesteps, and figs21 participants.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "  source: Methods, DDM regressions, paragraph 3; SI Methods, Baseline signal detection task; SI Figs.",
 "new_string": "  source: Methods, DDM regressions, last paragraph; SI Methods, Baseline signal detection task; SI Figs."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "  source: SI Table S11; Methods, DDM regressions, paragraph 3",
 "new_string": "  source: SI Table S11; Methods, DDM regressions, last paragraph"
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    (a sixth of the 310 ms subtracted), recorded as a deviation, and the values are reported.",
 "new_string": "    (a sixth of the 310 ms subtracted), recorded as a deviation, and the values are reported. In\n    Block 2 the Table S12 prior bounds non-decision time to 0.001 to 0.01 s, so that part holds by\n    construction and only Block 1 tests it."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    angle are not in Table S12; the Block 1 angle prior is used, as an assumption. Reproduced when",
 "new_string": "    angle are not in Table S12; the Block 1 angle prior is used, as an assumption. The prior for\n    Block 2 initial threshold is open, (a) the Block 2 threshold row (0.3 to 2.5), (b) the Block 1\n    initial threshold row (0.3 to 3). Reproduced when"
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    and 25 trials (Fig. S18). Reproduced when, for both timesteps, the first threshold is highest\n    for the 5% condition fit and the order of its optimal initial decision times across conditions\n    differs from the data's order in fig3b-block2-dt-by-coherence.",
 "new_string": "    and 25 trials (Fig. S18). Reproduced when, at a timestep of 1 trial (Fig. S18b), the first\n    threshold is highest for the 5% condition fit, and at both timesteps the order of the optimal\n    initial decision times across conditions differs from the data's order in\n    fig3b-block2-dt-by-coherence. The order of first thresholds at 25 trials is reported, not\n    judged, since the Fig. S18 legend says the larger timestep raises or lowers the first threshold\n    depending on stimulus difficulty."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/obando-2025.yaml",
 "old_string": "    which is followed. Measures as in Fig. S21, error rate and decision time over Block 2 trials,\n    per condition, in the data and the model.",
 "new_string": "    which is followed. Measures as in Fig. S21, error rate and decision time over Block 2 trials,\n    per condition, in the data and the model; the data are of all participants (Fig. S21 legend,\n    n = 56, 63 and 76), with the 159 included as a variant."
}
```

```
The file claims/obando-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Grep**

```json
{
 "pattern": "O3|O2|checks",
 "path": "claims/obando-2025.yaml",
 "output_mode": "content"
}
```

```
69:# - O2, the coding of coherence in Eqs. 16 and 17, settled by the size of the Table S1 and S2
73:# - O3, the t0 subtracted to make decision time, settled by the SI Methods (Baseline signal
217:    intercept near 0.5 and accuracy rising with coherence). Coherence is a proportion (O2). Trial
265:    CIs. Coherence is a proportion (O2) and t0 is 310 ms (O3). Trial scale O1 (a, b, d) and trial
293:    (O5); trial scale O1 and trials O4 open; t0 is 310 ms (O3). Measure, the posterior mean of the group intercept
331:  criterion: Decision time is RT minus 310 ms (O3) over the first 25 trials of Block 2 (SI Table S13,
450:    half-widths of the Table S6 95% CIs; the observation count, zero tolerance, checks trial
710:    O6; decision time is RT minus 310 ms (O3). Tolerances are the half-widths of the Table S3 95% CIs. Reproduced when the decision
776:  criterion: Decision time is RT minus 310 ms (O3), trials O4, over the 159 included participants
```

**Agent**

Now appending the check entry.

**Agent calls Bash**

```bash
cd  cat >> claims/obando-2025.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O2, settled as coherence coded as a proportion; the Table S1 and S2 coefficients (1.468 on outcome, -0.321 s on DT) are impossible in percent coding. table-s1-accuracy-learning and table-s2-decision-time-learning updated.
  - Header O3, settled as the group mean t0 of 310 ms; the SI Methods (Baseline signal detection task) state it, so a per-participant t0 is now only a variant. The criteria that listed O3 as open now say 310 ms.
  - Header O9 added, centering or scaling of the Block 1 regressors, which no part of the paper fixes and which changes the main effects when an interaction is in the model. Named open in fig4c-block2-threshold-regression and table-s6-dt-skill-and-learning, and inherited by the claims that refer to them.
  - table-s2-decision-time-learning, removed "with no main effect of coherence" from the statement; the paper does not claim it and the criterion does not judge it.
  - fig3f-starting-threshold-similar, criterion now says the paper gives no interval for "largely overlapped" and that the 89% HDI is an assumption taken from the SI's other figures.
  - fig4c-block2-threshold-regression, the inferred final threshold now needs only a positive posterior mean; the paper (Fig. S9 legend) claims only its sign, not an interval excluding 0.
  - table-s6-dt-skill-and-learning, DT in seconds stated, as the -0.225 intercept implies.
  - ddm-fit-sanity and table-s11-collapsing-bound-dic, source corrected from "DDM regressions, paragraph 3" to its last paragraph, where the collapsing bound and the Block 2 drift check are.
  - ddm-fit-sanity, criterion notes that the Table S12 Block 2 prior bounds non-decision time to 0.01 s, so only Block 1 tests that part.
  - figs14-collapsing-bound-fixed-angle, the prior for Block 2 initial threshold named open with its two Table S12 readings.
  - figs18-sophisticated-greedy-mismatch, the first-threshold order is judged at a timestep of 1 trial only; the Fig. S18 legend says a 25-trial timestep raises or lowers the first threshold depending on difficulty.
  - figs6-lapses-long-decision-times and figs21-decaying-threshold-block2, the participant set named against the figure legends (n = 195) with the other set as a variant.
  - Open, ddm-fit-sanity uses a 50 ms bound for "around 0" that the paper does not give; Fig. S7a's axis runs to 0.15 s, so Block 1 t0 may exceed 50 ms while the paper still calls it near 0. Left as recorded, a deviation.
  - Open, the paper's code (OSF w46ev) was not read, so O1, O4 to O9, the RSI, the Eq. 6 time constant and the threshold grid remain open; the code may settle them.
EOF
python tools/claims_check.py claims/obando-2025.yaml paper/10.1073-pnas.2416720122.txt; grep -n ' — \|rather' claims/obando-2025.yaml | grep -v "Rather Not" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/obando-2025.yaml | grep -n ': .*: ' ; python -c "import yaml;d=yaml.safe_load(open('claims/obando-2025.yaml'));print(len(d['checks'][-1]['changes']))"; git status --short
```

```
14
 M claims/obando-2025.yaml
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

The claims file is ready for an attempt. I made 12 corrections and left two problems open. All the changes are in `claims/obando-2025.yaml`, with a `checks` entry at the end; nothing is committed.

**Checker result** (before and after my edits): `claims/obando-2025.yaml: 31 claims, 30 quotes, 42 statistical values, 0 problems`

**Changes, by claim**
- **Header, O2 (how coherence is coded):** settled as a proportion. The Table S1 and S2 coefficients are only possible that way; in percent, accuracy would go above 1 and decision time below 0. Updated `table-s1-accuracy-learning` and `table-s2-decision-time-learning` to match.
- **Header, O3 (the t0 subtracted to get decision time):** settled as the group mean of 310 ms, which the SI Methods state. A per-participant t0 is now a variant only. Every criterion that listed O3 as open now says 310 ms.
- **Header, new O9:** whether the Block 1 regressors are centered or scaled is not given anywhere. With an interaction in the model, this can change the main effects' signs. The readings are raw, mean-centered and z-scored. It is named in `fig4c-block2-threshold-regression` and `table-s6-dt-skill-and-learning`, and the claims built on those inherit it.
- **`table-s2-decision-time-learning`:** removed "with no main effect of coherence" from the statement. The paper does not claim it and the criterion does not judge it.
- **`fig3f-starting-threshold-similar`:** the criterion now says the paper gives no interval for "largely overlapped". The 89% interval comes from the SI's other figures and is marked as an assumption.
- **`fig4c-block2-threshold-regression`:** the inferred final threshold now only needs a positive posterior mean. The paper (Fig. S9 legend) claims its sign, not a credible interval above 0.
- **`table-s6-dt-skill-and-learning`:** now states decision time is in seconds, which the intercept of -0.225 implies.
- **`ddm-fit-sanity` and `table-s11-collapsing-bound-dic`:** the source said "DDM regressions, paragraph 3"; the passage is the last paragraph of that section.
- **`ddm-fit-sanity`:** added that the Table S12 prior caps Block 2 non-decision time at 0.01 s, so only Block 1 actually tests it.
- **`figs14-collapsing-bound-fixed-angle`:** the prior for Block 2 initial threshold is now named as open, with the two Table S12 rows it could be.
- **`figs18-sophisticated-greedy-mismatch`:** the order of first thresholds is judged only at a timestep of 1 trial. The Fig. S18 legend says a 25-trial timestep can raise or lower the first threshold depending on difficulty.
- **`figs6-lapses-long-decision-times` and `figs21-decaying-threshold-block2`:** the participant set is now named against the figure legends (n = 195), with the 159 included participants as a variant (or the reverse).

**Still open**
- `ddm-fit-sanity` uses 50 ms as the bound for non-decision time "around 0", which the paper does not give. The Fig. S7a axis runs to 0.15 s, so this bound could fail where the paper calls the value near 0. I left it, recorded as a deviation.
- The paper's code on OSF was not read. Several details remain open until it is: O1, O4 to O9, the response-to-stimulus interval, the Eq. 6 time constant and the threshold grid.

Every main finding has a claim, and every claim comes from this paper.

## End of run

32 turns, 3 minutes, $1.54 at API prices, result: success.
