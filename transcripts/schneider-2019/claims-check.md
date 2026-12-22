# schneider-2019 · claims-check · run 48183918113

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/schneider-2019.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -l claims/schneider-2019.yaml paper/*.txt; python tools/claims_check.py claims/schneider-2019.yaml paper/10.1073-pnas.1814504116.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Reader" docs/protocol.md | head;
```

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
```

**Agent calls Read**

```json
{
 "file_path": "claims/schneider-2019.yaml"
}
```

```
1	# Claims for Schneider, Kemper, Emmerling, De Martino & Goebel (2019), PNAS 116(13), "Columnar
2	# clusters in the human motion complex reflect consciously perceived motion axis".
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC6421420, open access JATS), main
7	# text, figure legends and Materials and Methods, with the SI Appendix (pnas.1814504116.sapp.pdf,
8	# 28 pages, SI Materials and Methods, SI Results, SI Discussion, Figs. S1 to S13 legends, Tables
9	# S1 to S4) from PMC's open-data files. The main-text reference list is not in the text; refs 43
10	# and 44 (data and scripts) were identified from the SI and the code repository's README. The main
11	# PDF is not under paper/, so numbers drawn only in main figures (Fig. 3B intervals, Fig. 4D
12	# intervals) cannot be read.
13	#
14	# Code read: github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a
15	# (2019-02-27), archived as Zenodo record 1489246. It holds the PsychoPy stimulus scripts
16	# (MotionQuartet/ambiguous.py and unambiguous.py, the hMT+ localizer, the random dot motion
17	# scripts for control experiments I and II) and the preprocessing scripts per subject and
18	# session (BrainVoyager slice scan time correction and high-pass filtering with a GLM Fourier
19	# basis of 5 cycles, SPM12 motion correction, FSL topup, FLIRT and FNIRT). It holds no code for
20	# the statistics (GLMs, permutation tests, correlations, grid sampling, Meng's test). The pRF
[... 1086 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43,120p docs/protocol.md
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
[... 58 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1814504116.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1814504116.txt",
 "offset": 568,
 "limit": 870
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 120,200p docs/protocol.md
```

```
- Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
[... 60 more lines not kept]
```

**Agent**

Checker reports 0 problems. I've read the paper and the claims; now checking the schema for the `data` field and other files for conventions.

**Agent calls Bash**

```bash
grep -n "data\b\|'data'\|\"data\"" tools/claims_check.py | head -30; grep -n "^  data:\|^    data:" claims/*.yaml | head; grep -rn "checks:" -A12 claims/*.yaml | head -40
```

```
18:import unicodedata
35:    s = unicodedata.normalize("NFKC", html.unescape(s))
claims/adams-2017.yaml:291:  data: elsewhere
claims/adams-2017.yaml:314:  data: with_inputs
claims/adams-2017.yaml:350:  data: with_inputs
claims/adams-2017.yaml:370:  data: with_inputs
claims/adams-2017.yaml:401:  data: with_inputs
claims/aimon-2019.yaml:67:  data: elsewhere
claims/aimon-2019.yaml:558:  data: elsewhere
claims/alasfour-2024.yaml:253:  data: with_inputs
claims/alasfour-2024.yaml:272:  data: with_inputs
claims/alasfour-2024.yaml:283:  data: with_inputs
claims/adams-2017.yaml:423:checks:
claims/adams-2017.yaml-424-- date: 2026-12-03
claims/adams-2017.yaml-425-  kind: agent
claims/adams-2017.yaml-426-  model: claude-opus-5-5
claims/adams-2017.yaml-427-  ready: true
claims/adams-2017.yaml-428-  changes:
claims/adams-2017.yaml-429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
claims/adams-2017.yaml-430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
[... 32 more lines not kept]
```

**Agent**

Edits now. First, the P-value reading in the permutation criterion, which the S3 vertical result (t = -4.44, P = 0.018) contradicts.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "or (b) AR(2). The reported P is read as twice the fraction of permuted t at or above the\n    empirical t (two-sided, as the Methods say the 97.5th percentile rule amounts to). Reproduced",
 "new_string": "or (b) AR(2). The reported P is read as twice the smaller of the fractions of permuted t at\n    or above and at or below the empirical t (two-sided, as the Methods say the 97.5th\n    percentile rule amounts to; every reported P is a multiple of 0.002, and the S3 vertical\n    cluster of Results, paragraph 7, has t = -4.44 with P = 0.018, which only the lower tail\n    gives). Significance is decided by the 97.5th percentile rule alone. Reproduced"
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "  statement: During physical motion, with clusters assigned by leave-one-run-out\n    cross-validation, the horizontal and vertical clusters showed the same qualitative pattern\n    as during ambiguous motion.",
 "new_string": "  statement: During physical motion, with clusters assigned by leave-one-run-out\n    cross-validation, the horizontal and vertical clusters showed a similar qualitative pattern\n    to that during ambiguous motion."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    from the across-period spread; all are run. Reproduced when, under one reading, at least 16\n    of the 20 values are within tolerance and every sign matches the table; partially reproduced\n    when every sign matches but fewer values are within tolerance.",
 "new_string": "    from the across-period spread; all are run. Reproduced when, under one reading, at least 16\n    of the 20 values are within tolerance and every sign matches the table; partially reproduced\n    when every sign matches but fewer values are within tolerance. The count of 16 is fixed\n    here; the paper gives no criterion."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    readings named there and in fig2b-physical-similar-pattern for the periods. Reproduced when,\n    under one reading, at least 16 of the 20 values are within tolerance and every sign matches;\n    partially reproduced when every sign matches but fewer values are within tolerance.",
 "new_string": "    readings named there and in fig2b-physical-similar-pattern for the periods. Over what the\n    standard error is taken is open for physical motion, (a) perceptual periods pooled over the\n    left-out runs or (b) cross-validation folds, as the Fig. 2B legend uses for its error bars;\n    both are run. Reproduced when, under one reading, at least 16 of the 20 values are within\n    tolerance and every sign matches; partially reproduced when every sign matches but fewer\n    values are within tolerance. The count of 16 is fixed here; the paper gives no criterion."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "percentile rule amounts to; every reported P is a multiple",
 "new_string": "percentile rule amounts to; every reported permutation P is a multiple"
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    fig4d-columnarity-physical or (b) several levels between 0.1 and 0.9, as the SI's spacing of\n    0.4 to 0.8 of thickness suggests; both are run.",
 "new_string": "    fig4d-columnarity-physical (0.1 and 0.9) or (b) three levels, 0.1, 0.5 and 0.9, the one set\n    that includes the paper's two levels and gives separations of exactly 0.4 and 0.8 of\n    thickness, the bounds the SI states; both are run."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    and with all voxels as the variant. The trajectory images need the subject's quartet\n    geometry (Table S4, horizontal 3 degrees).",
 "new_string": "    and with all voxels as the variant. The trajectory images need the subject's quartet\n    geometry (Table S4, horizontal 3 degrees). The SI states the peak normalisation for the\n    coverage maps only and does not define the overlap or the trajectory images beyond \"binary\n    images\"; the readings are the overlap as (a) the sum or (b) the mean of the peak-normalised\n    Gaussian over the trajectory pixels, with each trajectory (a) the path swept by the 1 degree\n    squares between the inducer positions or (b) a line between their centres."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    unit: s\n  criterion: As in SI, Behavioral data analysis.",
 "new_string": "    unit: s\n  - quantity: SD across subjects of the horizontal period means\n    value: 1.9\n    tolerance: 0.19\n    unit: s\n  - quantity: SD across subjects of the vertical period means\n    value: 2.4\n    tolerance: 0.24\n    unit: s\n  criterion: As in SI, Behavioral data analysis."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    SDs the paper gives; the range bounds are widened by 10%. Reproduced when, under one reading,\n    all four values are within tolerance.",
 "new_string": "    SDs the paper gives; the range bounds and the SDs themselves are widened by 10%. Reproduced\n    when, under one reading, all six values are within tolerance."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    is expected) is applied to the four weighted averages. Reproduced when, under one reading,",
 "new_string": "    is expected) is applied to the four weighted averages; the paper shows Fig. 1B only as a\n    figure, so applying this measure to the group average is a choice made here. Reproduced\n    when, under one reading,"
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    as the 2.5th bootstrap percentile above zero at the majority of the 30 subject and size\n    combinations. Reproduced when this holds under one reading; the full table is reported.",
 "new_string": "    as the 2.5th bootstrap percentile above zero at the majority of the 30 subject and size\n    combinations; the paper gives no criterion, so this one is fixed here. Reproduced when this\n    holds under one reading; the full table is reported."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/schneider-2019.yaml",
 "old_string": "    exceeds plane I in at least four of five bins in at least four of five subjects; partially\n    reproduced in three subjects.",
 "new_string": "    exceeds plane I in at least four of five bins in at least four of five subjects; partially\n    reproduced in three subjects. These counts are fixed here; the paper gives no criterion."
}
```

```
The file claims/schneider-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the `checks` entry, then re-run the checker.

**Agent calls Bash**

```bash
cat >> claims/schneider-2019.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2a-horizontal-clusters-permutation (and the claims that take its readings). The P reading was twice the fraction of permuted t at or above the empirical t; Results, paragraph 7, gives S3's vertical cluster t = -4.44 with P = 0.018, which that reading cannot give. P is now read as twice the smaller tail fraction, with significance still decided by the 97.5th percentile rule the Methods state.
  - fig2b-physical-similar-pattern, statement. It said "the same qualitative pattern"; the paper says "a similar qualitative pattern" (Results, paragraph 4). Reworded.
  - tables2-physical-modulation, criterion. Table S2 gives a standard error without saying over what, and the Fig. 2B legend takes the physical-motion spread over cross-validation folds; named as open, (a) periods or (b) folds.
  - tables2-ambiguous-modulation and tables2-physical-modulation, criterion. The pass count of 16 of 20 is not the paper's; now said to be fixed here.
  - fig1b-group-modulation, criterion. Applying the SI trough-to-peak measure to the group averages is not in the paper (Fig. 1B is shown only as a figure); now said to be a choice made here.
  - figs6-consistency-voxel-number and figs10-directional-autocorrelation, criterion. The pass rules are not the paper's; now said to be fixed here.
  - figs10-directional-autocorrelation, criterion. Reading (b), "several levels", was left vague; the SI's separations of at least 0.4 and at most 0.8 of thickness, with the paper's levels 0.1 and 0.9, give 0.1, 0.5 and 0.9, now named.
  - figs8-prf-no-coverage-difference, criterion. The overlap measure and the trajectory images are not defined beyond "binary images" (SI, Control experiment III); readings for both are now named.
  - behaviour-perceptual-periods, expected. The statement gives the across-subject SDs 1.9 and 2.4 s but expected lacked them; added (10%), and the pass rule now covers six values.
  - Open, not settled. The Fig. 3B bootstrap intervals and the Fig. 4D confidence intervals are drawn only in the main figures; the main PDF is not under paper/, so they could not be read.
  - Open, not settled. The DoF the paper reports for the physical motion GLM (1492 for five runs, 1792 for six) imply eight model parameters whatever the run count; the paper does not say which, so the design matrix is left to the DoF check in physical-clusters.
EOF
python tools/claims_check.py claims/schneider-2019.yaml paper/10.1073-pnas.1814504116.txt; grep -n " — \|rather" claims/schneider-2019.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/schneider-2019.yaml'));print(len(d['checks'][0]['changes']), d['checks'][0]['ready'])"; git status --short
```

```
11 True
 M claims/schneider-2019.yaml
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

The claims file is ready for an attempt. I added the check entry with `ready: true`. Nothing was committed or pushed.

**Checker result:** `claims/schneider-2019.yaml: 23 claims, 21 quotes, 54 statistical values, 0 problems`, both before and after my edits.

**Changes, by claim**
- **fig2a-horizontal-clusters-permutation** (fig2a-vertical-clusters-permutation and figs7cd-retinotopically-matched-clusters reuse its readings): the file read the reported P as twice the share of permuted t at or above the empirical t. That reading cannot produce S3's vertical result in Results paragraph 7 (t = -4.44, P = 0.018). P is now read as twice the smaller of the two tail shares. Significance is still decided by the 97.5th percentile rule from the Methods.
- **fig2b-physical-similar-pattern:** the statement said "the same qualitative pattern"; the paper says "similar", so I changed it.
- **tables2-physical-modulation:** Table S2 doesn't say what its standard error is taken over, and the Fig. 2B legend uses cross-validation folds. Both readings, perceptual periods or folds, are now named as open.
- **tables2-ambiguous-modulation, tables2-physical-modulation, figs6-consistency-voxel-number, figs10-directional-autocorrelation:** these pass rules are not the paper's. Each criterion now says so.
- **fig1b-group-modulation:** applying the SI trough-to-peak measure to the group averages is not in the paper. The criterion now says this is a choice made in the file.
- **figs10-directional-autocorrelation:** reading (b) said only "several levels". It is now the levels 0.1, 0.5 and 0.9. That is the one set that keeps the paper's two levels and matches the SI's spacing bounds of 0.4 and 0.8 of thickness.
- **figs8-prf-no-coverage-difference:** the SI does not define the overlap measure or the trajectory images beyond "binary images". Readings for both are now named.
- **behaviour-perceptual-periods:** the statement gives the across-subject SDs (1.9 and 2.4 s) but `expected` lacked them. I added them with a 10% tolerance, and the pass rule now covers all six values.

The statements, sources, statistics and Table S1 to S3 values all match the paper. Every main finding has a claim, and none comes from outside the paper.

**Open, recorded under `checks`**
- The intervals in Fig. 3B and Fig. 4D are drawn only in the main figures, and the main PDF is not under `paper/`, so they could not be read.
- The physical-motion GLM's reported degrees of freedom imply eight model parameters whatever the number of runs. The paper does not say what they are, so the design is left to the degrees-of-freedom check in physical-clusters.

## End of run

24 turns, 2 minutes, $1.22 at API prices, result: success.
