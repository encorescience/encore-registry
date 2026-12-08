# wang-2021 · claims-check · run 46520571390

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; cat claims/wang-2021.yaml; grep -n "Reader" -A60 docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/wang-2021.yaml"
}
```

```
1	# Claims for Wang, Zhou, Ghassemi, McBride, Casamento & Pfefer (2022), Sensors 22(1):215,
2	# doi:10.3390/s22010215, on PhysioNet face-oral-temp-data.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access full text from Europe PMC (PMC8749858, JATS XML
7	# flattened), with Methods, Results, Discussion, Tables 1 to 8 and Appendix A (Tables A1 and A2).
8	# The paper has no supplement. No PDF was supplied; the figures (1 to 9, A1 to A3) were not seen,
9	# only their legends. The paper links no code and its Data Availability Statement reads "Not
10	# applicable", so no code was read. The dataset's files were not opened; its archive description
11	# says it holds facial temperatures extracted from thermal images of two IRTs and subject oral
12	# temperatures from a clinical study of more than 1000 subjects, in six CSV files.
13	#
14	# Data the paper used, as it reports them.
15	# - Clinical study at the University of Maryland Health Center, November 2016 to May 2018. 1115
16	#   subjects collected; 6 with incomplete records and 56 with two oral readings more than 0.5 C
17	#   apart (or only one reading) removed; 33 (IRT-1) and 43 (IRT-2) removed for motion artifacts.
18	#   Analysed: 1020 subjects for IRT-1 (FLIR A325sc, 320 x 240) and 1010 for IRT-2 (ICI 8640
19	#   P-series, 640 x 512). 111 subjects in each have reference temperature above 37.5 C.
20	# - Ambient groups: Group 1, 20 to 24 C (544 IRT-1, 540 IRT-2 subjects; analysed before in the
[... 757 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md; wc -l paper/*.txt; python tools/claims_check.py claims/wang-2021.yaml paper/10.3390-s22010215.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-s22010215.txt",
 "limit": 1400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-s22010215.txt",
 "offset": 1400,
 "limit": 1440
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls claims | head; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f | head -30
```

```
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
armstrong-2026.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
checks:
- date: 2026-11-10
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2-rois-three-bands, fig2-inferior-temporal-all-bands, fig2-beta-temporal-only, fig2-single-band-rois. Removed the statistics entries (t-test against finite chance, BH FDR at 0.01); the threshold marks which features count as above chance (Figure 2 legend), a method and not a result. The criteria keep it through M6.
[... 11 more lines not kept]
```

**Agent**

I've checked every claim against the paper's text and tables. The checker passes. I'm now correcting the errors I found.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    \"similar\"; fixed here, the Group 1 and Group 2 r of every location differ by no more than\n    0.1, the largest difference Table 3 shows being 0.09.",
 "new_string": "    \"similar\"; fixed here, the Group 1 and Group 2 r of every location differ by no more than\n    0.1, the largest difference Table 3 shows being 0.10 (IRT-2 mean left canthus, 0.53 and\n    0.63)."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    location differ by no more than 0.05, the largest difference Table 4 shows (TFR, IRT-1).\n    Reproduced when the values are within tolerance and the TCEmax and Tmax AUC exceed the TFC\n    AUC in every group and IRT. The TFCmax Group 1 values are 0.84 for both IRTs.",
 "new_string": "    location differ by no more than 0.05, the largest difference Table 4 shows (IRT-1 mean left\n    canthus, mean canthus and TCmax1). Reproduced when the values are within tolerance and the\n    TCEmax and Tmax AUC exceed the TFC AUC in every group and IRT."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  - quantity: Group 1 IRT-1 AUC, TCEmax\n    value: 0.95\n    tolerance: 0.095\n  - quantity: Group 1 IRT-1 AUC, Tmax",
 "new_string": "  - quantity: Group 1 IRT-1 AUC, TFCmax\n    value: 0.84\n    tolerance: 0.084\n  - quantity: Group 1 IRT-1 AUC, TCEmax\n    value: 0.95\n    tolerance: 0.095\n  - quantity: Group 1 IRT-1 AUC, Tmax"
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  - quantity: Group 1 IRT-2 AUC, TCEmax",
 "new_string": "  - quantity: Group 1 IRT-2 AUC, TFCmax\n    value: 0.84\n    tolerance: 0.084\n  - quantity: Group 1 IRT-2 AUC, TCEmax"
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    the three pairwise intersections of the offset, ordinary and Deming lines; the density peak",
 "new_string": "    the three pairwise intersections of the offset, ordinary and Deming lines (under the readings\n    of the opening comment all three lines pass through the training means of Tskin and Tref, so\n    this is that point, as Section 3.1 paragraph 3 relates it to the mean offset); the density peak"
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  statement: Over all test subjects and over those with Tref below 37 C, the segmented linear\n    calibration generally gives the smallest bias SD and RMS difference for both IRTs (for\n    example, full range SD and Arms of 0.29 C for Tmax on IRT-1 and 0.27 C on IRT-2).",
 "new_string": "  statement: Over all test subjects and over those with Tref below 37 C, the segmented linear\n    calibration generally gives the smallest clinical bias, bias SD and RMS difference for both\n    IRTs (for example, full range SD and Arms of 0.29 C for Tmax on IRT-1 and 0.27 C on IRT-2)."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    all 16 of the paper's tables; \"generally\" is read here as at least 12. The paper's tables tie\n    several methods on bias (for example -0.03 C for four methods, IRT-1 TCEmax), so the absolute\n    bias is reported and not counted.",
 "new_string": "    all 16 of the paper's tables; \"generally\" is read here as at least 12. For the bias, the\n    paper's own tables give segmented the smallest absolute value in only 3 of the 8 cases, each\n    a tie (IRT-1 TCEmax, IRT-2 TCEmax and Tmax over all subjects), and never below 37 C, so the\n    absolute bias is reported and not counted; the bias part of the statement is not judged."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  criterion: As table7-best-diagnostic-methods. \"Worst\" is read as the largest dSeSp among the six\n    methods, ties counted as worst (Table 7 ties segmented and ordinary at 0.39 for IRT-1 TCEmax).",
 "new_string": "  criterion: As table7-best-diagnostic-methods. The paper says the Se/Sp values are the worst\n    without a measure; readings (a) the largest dSeSp among the six methods, (b) the lowest Se\n    (segmented has the highest Sp in Table 7), ties counted as worst under both (Table 7 ties\n    segmented and ordinary at 0.39 dSeSp and 0.61 Se for IRT-1 TCEmax)."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    Reproduced when segmented is worst in all four IRT and site cases and its bias over 37 to 38.5",
 "new_string": "    Reproduced when, under one reading, segmented is worst in all four IRT and site cases and its bias over 37 to 38.5"
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  criterion: The paper reports no test; it reads the tables. Fixed here, across the 48 cases of\n    Tables 5, 6, A1 and A2 (2 IRTs, 4 sites, 6 methods), Spearman correlation of dSeSp with the\n    absolute bias, the bias SD and the Arms, each over 37 to 38.5 C and over the full range.\n    Reproduced when the correlation with absolute bias over 37 to 38.5 C is positive with p <\n    0.05 and the three full range correlations are each weaker than their 37 to 38.5 C\n    counterparts. Shown both on the paper's table values and on the values recomputed here\n    (median over splits); the recomputed values decide.",
 "new_string": "  criterion: The paper reports no test; it reads the tables, saying the minimum metrics over 37 to\n    38.5 C \"are correlated to the minimum values of dSeSp\". Readings (a) fixed here, across the\n    48 cases of Tables 5, 6, A1 and A2 (2 IRTs, 4 sites, 6 methods), Spearman correlation of\n    dSeSp with the absolute bias, the bias SD and the Arms, each over 37 to 38.5 C and over the\n    full range; met when the correlation with absolute bias over 37 to 38.5 C is positive with\n    p < 0.05 and the three full range correlations are each weaker than their 37 to 38.5 C\n    counterparts; (b) the paper's wording, in each of the 8 IRT and site cases the method with\n    the smallest absolute bias over 37 to 38.5 C has the smallest dSeSp (ties met), in at least\n    6 of 8, while the method with the smallest full range Arms does so in fewer cases. On the\n    paper's own tables (b) holds in only 3 of 8 cases (IRT-1 TCEmax and Tmax, IRT-2 Tmax), so (b)\n    is shown and (a) decides. Shown both on the paper's table values and on the values\n    recomputed here (median over splits); the recomputed values decide."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  criterion: A claim of absence with no test in the paper and no values shown. Fixed here, each\n    method of Tables 5 to 7 refitted as Tskin = f(Tref) on the training set and inverted\n    (constant offset is unchanged and left out; binning and segmented under their main readings);\n    over the eight IRT and site cases and five methods, an improvement is a smaller dSeSp at 37.5\n    C together with a smaller Arms over 37 to 38.5 C. Reproduced when the inverse fit improves in\n    no more than a quarter of the cases (10 of 40); all metrics are shown.",
 "new_string": "  criterion: A claim of absence with no test in the paper and no values shown. Fixed here, each\n    method of Tables 5 to 7 refitted as Tskin = f(Tref) on the training set and inverted\n    (constant offset is unchanged and left out; Deming with variance ratio 1 is symmetric in the\n    two variables, so it is shown and not counted; binning and segmented under each of their\n    readings). The paper names the metrics of Tables 5 to 7, which hold TCEmax and Tmax only, so\n    the cases are 2 IRTs, TCEmax and Tmax, and ordinary, weighted, binning and segmented (16),\n    with TFC and TFCmax as a variant. An improvement is a smaller dSeSp at 37.5 C together with a\n    smaller Arms over 37 to 38.5 C. Reproduced when the inverse fit improves in no more than a\n    quarter of the cases (4 of 16); all metrics are shown."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "  criterion: Test set, IRT-1, Tmax, the four methods; R squared of the least squares line of Toral\n    on Tref, and the SD of the residuals from it as the dispersion. \"Closest to the ideal line\"",
 "new_string": "  criterion: Test set, IRT-1, Tmax, the four methods; R squared of the least squares line of Toral\n    on Tref. The dispersion is σΔcb, as Section 3.3.1 paragraph 2 equates the vertical spread\n    with it, with the SD of the residuals from the trend line as a variant. \"Closest to the ideal line\""
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    match its list exactly (IRT-2 Tmax offset has repeatability 0.22 C; IRT-2 TCEmax binning meets\n    all four), so the cases that meet the requirements are listed and compared with the paper's\n    list, which is not itself judged.",
 "new_string": "    match its list exactly (IRT-2 Tmax offset has repeatability 0.22 C; IRT-2 TCEmax binning meets\n    all four), so the cases that meet the requirements are listed and compared with the paper's\n    list, which is not itself judged. On the paper's own values the first part fails at the\n    bias boundary: IRT-2 Deming meets all four for TCEmax (bias -0.10, SD 0.30, Arms 0.31,\n    repeatability 0.11 C) and Tmax (-0.10, 0.28, 0.30, 0.18 C) with dSeSp 0.25 and 0.23."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "38.5 C \"are correlated to the minimum values of dSeSp\". Readings (a) fixed here, across the\n    48 cases of Tables 5, 6, A1 and A2 (2 IRTs, 4 sites, 6 methods), Spearman correlation of\n    dSeSp with the absolute bias, the bias SD and the Arms, each over 37 to 38.5 C and over the\n    full range; met when the correlation with absolute bias over 37 to 38.5 C is positive with\n    p < 0.05 and the three full range correlations are each weaker than their 37 to 38.5 C\n    counterparts; (b) the paper's wording, in each of the 8 IRT and site cases the method with\n    the smallest absolute bias over 37 to 38.5 C has the smallest dSeSp (ties met), in at least\n    6 of 8, while the method with the smallest full range Arms does so in fewer cases. On the\n    paper's own tables (b) holds in only 3 of 8 cases (IRT-1 TCEmax and Tmax, IRT-2 Tmax), so (b)\n    is shown and (a) decides. Shown both on the paper's table values and on the values\n    recomputed here (median over splits); the recomputed values decide.",
 "new_string": "38.5 C \"are correlated to the minimum values of dSeSp\". Fixed here, across the 48 cases of\n    Tables 5, 6, A1 and A2 (2 IRTs, 4 sites, 6 methods), Spearman correlation of dSeSp with the\n    absolute bias, the bias SD and the Arms, each over 37 to 38.5 C and over the full range.\n    Reproduced when the correlation with absolute bias over 37 to 38.5 C is positive with p <\n    0.05 and the three full range correlations are each weaker than their 37 to 38.5 C\n    counterparts. The paper's wording read literally (in each of the 8 IRT and site cases, the\n    method with the smallest absolute bias over 37 to 38.5 C has the smallest dSeSp) is shown as\n    a variant and not judged; the paper's own tables meet it in 3 of 8 cases (IRT-1 TCEmax and\n    Tmax, IRT-2 Tmax). Shown both on the paper's table values and on the values recomputed here\n    (median over splits); the recomputed values decide."
}
```

```
The file claims/wang-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/wang-2021.yaml <<'EOF'
checks:
- date: 2026-11-30
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - table3-correlation-groups. The criterion gave 0.09 as the largest Group 1 to Group 2 difference in Table 3; it is 0.10 (IRT-2 mean left canthus, 0.53 and 0.63). Corrected; the 0.1 rule is unchanged.
  - table4-auc-groups. The criterion named TFR, IRT-1 as the largest group difference (0.05); TFR differs by 0.03, and the 0.05 differences are IRT-1 mean left canthus, mean canthus and TCmax1. Corrected. Added the Group 1 TFCmax AUC (0.84, both IRTs) as expected values, which the criterion mentioned but did not list.
  - fig4-fig5-concurrency. Added that under the file's readings the offset, ordinary and Deming lines all pass through the training means, so the point of concurrency is that point (Section 3.1 paragraph 3). No change to the rule.
  - table5-6-segmented-full-range. The statement left out the clinical bias, which the paper's sentence includes; restored it. Replaced the reason bias is not counted with the paper's own numbers (segmented has the smallest absolute bias in only 3 of 8 cases, all ties) and said the bias part is not judged.
  - table7-segmented-worst. "Worst" Se/Sp has no measure in the paper; added lowest Se as a second reading beside largest dSeSp (both give segmented on Table 7).
  - sec34-zone-metrics-predict-diagnosis. Quoted the paper's own wording of the relation and added its literal reading (method with the smallest zone bias has the smallest dSeSp) as a variant, noting the paper's tables meet it in 3 of 8 cases. The Spearman rule still decides.
  - sec41-inverse-regression. The criterion counted eight IRT and site cases, but the paper names the metrics of Tables 5 to 7, which hold TCEmax and Tmax only; reduced to 4 cases. Deming with ratio 1 is symmetric in the two variables, so inverting it changes nothing; it is now shown and not counted. Threshold now 4 of 16. "Main readings" of binning and segmented did not exist; now each reading.
  - fig6-scatter-trend. The dispersion measure was the residual SD from the trend line; Section 3.3.1 paragraph 2 equates the vertical spread with σΔcb, so σΔcb is now the measure and the residual SD a variant.
  - sec42-performance-requirements. Added that on the paper's own values IRT-2 Deming meets all four requirements for TCEmax and Tmax (bias -0.10 C) with dSeSp 0.25 and 0.23, so the sufficiency part of the claim fails on the paper's tables at the boundary.
  - Open. Section 3.5.2 paragraph 1 also states that the optimal full range bias and SD differ little between forehead and canthus or face based Toral; it has no claim, as the paper gives no measure of "minimal differences" and its numbers are in Tables 5, 6, A1 and A2.
  - Open. Several criteria rest on rules this file fixes where the paper reports no test ("similar" in table3 and table4, the Spearman rule, the slope tests of fig7 and fig9, the improvement rule of sec41, the "better" readings of sec351-irt-vs-ncit-accuracy); each says so.
  - Open. sec351-irt-vs-ncit-accuracy and sec42-performance-requirements are not met literally by the paper's own tables (IRT-1 weighted bias 0.22 C against NCIT model C at 0.15 C; IRT-2 Deming as above). The criteria record this.
  - Open. The figures were not seen (no PDF); claims on Figures 3 to 9 rest on the text and legends.
EOF
python tools/claims_check.py claims/wang-2021.yaml paper/10.3390-s22010215.txt; python -c "import yaml;yaml.safe_load(open('claims/wang-2021.yaml'))" && echo ok
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/wang-2021.yaml",
 "old_string": "    bias boundary: IRT-2 Deming",
 "new_string": "    bias boundary, as IRT-2 Deming"
}
```

```
The file claims/wang-2021.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/wang-2021.yaml paper/10.3390-s22010215.txt; grep -n ': [^ ]*: ' claims/wang-2021.yaml | grep -v '^\s*#' | head; grep -n -- '—\|rather' claims/wang-2021.yaml | grep -v quote
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  git diff --stat; git status --short
```

```
claims/wang-2021.yaml | 83 ++++++++++++++++++++++++++++++++++++++-------------
 1 file changed, 62 insertions(+), 21 deletions(-)
 M claims/wang-2021.yaml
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

The file is ready for an attempt. The checker passes: `claims/wang-2021.yaml: 23 claims, 23 quotes, 2 statistical values, 0 problems`. I checked every expected value, source, quote and statistic against the paper's text and Tables 1 to 8, A1 and A2. They are all correct except where noted below.

**Changes, by claim**
- **table3-correlation-groups:** the criterion said the largest Group 1 to Group 2 difference in Table 3 is 0.09. It is 0.10 (IRT-2 mean left canthus). Corrected; the 0.1 rule stays.
- **table4-auc-groups:** the largest group difference, 0.05, was put on TFR, which differs by only 0.03. The 0.05 differences are in IRT-1 mean left canthus, mean canthus and TCmax1. Corrected. I also added the Group 1 TFCmax AUC (0.84 for both IRTs) to the expected values; the criterion mentioned them but did not list them.
- **fig4-fig5-concurrency:** I added a note that, under the file's readings, the offset, ordinary and Deming lines all pass through the training means. So the point of concurrency is that point. The rule is unchanged.
- **table5-6-segmented-full-range:** the statement had dropped the clinical bias, which the paper's sentence includes; I put it back. The criterion now gives the real reason bias is not counted: in the paper's own tables segmented has the smallest absolute bias in only 3 of 8 cases, all of them ties. The bias part is marked as not judged.
- **table7-segmented-worst:** "worst" Se/Sp has no measure in the paper. I added lowest Se as a second reading beside largest dSeSp.
- **sec34-zone-metrics-predict-diagnosis:** I added the paper's literal wording as a variant that is shown but not judged. That wording is that the method with the smallest bias over 37 to 38.5 C has the smallest dSeSp, and the paper's own tables meet it in only 3 of 8 cases. The Spearman rule still decides.
- **sec41-inverse-regression:** the criterion counted all eight IRT and site cases. The paper names the metrics of Tables 5 to 7, which cover TCEmax and Tmax only, so I cut it to those four cases. Deming with ratio 1 gives the same line when inverted, so it is now shown and not counted. The threshold is now 4 of 16. The criterion's "main readings" of binning and segmented did not exist, so it now runs each reading.
- **fig6-scatter-trend:** dispersion is now σΔcb, the bias SD, because Section 3.3.1 equates the vertical spread with it. The residual SD around the trend line is kept as a variant.
- **sec42-performance-requirements:** I recorded that the paper's own values break the claim at the bias boundary. IRT-2 Deming meets all four requirements (bias -0.10 C) for TCEmax and Tmax, yet its dSeSp is 0.25 and 0.23, above the 0.2 the claim promises.

**Open (recorded under `checks`)**
- One finding has no claim. Section 3.5.2 says the best full range bias and SD differ little between forehead-based and canthus or face-based estimates. The paper gives no measure for "minimal differences", so I did not write a criterion.
- Several criteria use pass rules the file sets itself, because the paper reports no test. These are "similar" in Tables 3 and 4, the Spearman rule, the slope tests for Figures 7 and 9, the improvement rule in sec41, and the "better than NCITs" readings.
- The paper's own tables do not meet two claims literally: sec351-irt-vs-ncit-accuracy (IRT-1 weighted bias 0.22 C against NCIT model C at 0.15 C) and sec42-performance-requirements (the IRT-2 Deming cases above).
- No PDF was supplied, so claims on Figures 3 to 9 rest on the text and figure legends.

I did not commit or push. The untracked dotfiles in the working tree were there before me and I left them alone.

## End of run

26 turns, 3 minutes, $1.57 at API prices, result: success.
