# beest-2019 · claims-check · run 50868852431

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; cat claims/beest-2019.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/beest-2019.yaml"
}
```

```
1	# Claims for van Beest, Mukherjee, Kirchberger et al. on EBRAINS dataset VKV1-X9C.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
3	# 2026-12-21, protocol as stated in docs/protocol.md (version pilot-20).
4	#
5	# Text read: paper/10.2139-ssrn.3441090.txt. The registry names the SSRN preprint
6	# (doi:10.2139/ssrn.3441090, "A Fovea-Like Representation of Space in Mouse Visual Cortex"),
7	# but the text supplied is its version of record, "Mouse visual cortex contains a region of
8	# enhanced spatial resolution", Nature Communications 12, 4029 (2021),
9	# doi:10.1038/s41467-021-24311-5: main text, Methods, Supplementary Information
10	# (Supplementary Figs. 1 to 8), the peer review file and the reporting summary. All claims are
11	# read from the version of record. The PDF could not be rendered in this run, so figure
12	# values are taken from the text layer of the PDF where it prints them.
13	#
14	# Code read: https://github.com/fattsmellf/Focea-pRF-Fits at commit
15	# af76819185656949417ef93cb73537abbe8f41c3 (README.md and pRF_examplecode.m). It fits the
16	# wide-field pRF model to one example session: every other pixel of the 800 x 800 image (a
17	# 400 x 400 map), a regression without constant for each Gaussian (lscov), Gaussians whose
18	# gain beta is negative set to infinite error, the Gaussian of least squared error kept,
19	# FWHM = 2 sqrt(2 ln 2) sigma, and fit quality as Pearson's r between the prediction and the
20	# 31 evoked responses. The Code Availability statement says the rest of the analysis code is
[... 814 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md | head; python tools/claims_check.py claims/beest-2019.yaml paper/10.2139-ssrn.3441090.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,200p docs/protocol.md; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 700,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 1400,
 "limit": 450
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "Supplementary Fig\|Supplementary Figure\|=== page\|^Data availability\|Code availability" paper/10.2139-ssrn.3441090.txt | sed -n 1,200p
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 1849,
 "limit": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 2076,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 2440,2600p paper/10.2139-ssrn.3441090.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 2600,3066p paper/10.2139-ssrn.3441090.txt | grep -v "^\s*$" | cut -c1-220
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 2600,3066p paper/10.2139-ssrn.3441090.txt | grep -n -i "sliding\|1794\|exclud\|rotat\|16\.6\|cortical magnification\|CMF\|binocular zone\|r2\|window\|torsion\|minimum\|fit.*focea\|bin\b\|bins" | cut -c1-250
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 2600,3066p paper/10.2139-ssrn.3441090.txt | sed -n '160,260p;380,400p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "p_relation\|<=\|≤" tools/claims_check.py | head -20; grep -rn "checks:" -A8 claims/*.yaml | head -30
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
--
claims/aimon-2019.yaml:578:checks:
claims/aimon-2019.yaml-579-- date: 2026-12-08
claims/aimon-2019.yaml-580-  kind: agent
claims/aimon-2019.yaml-581-  model: claude-opus-5-5
claims/aimon-2019.yaml-582-  ready: true
claims/aimon-2019.yaml-583-  changes:
claims/aimon-2019.yaml-584-  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
claims/aimon-2019.yaml-585-  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
claims/aimon-2019.yaml-586-  - fig2c-stimulus-regions. Added a pointer to the per-fly values in S1 Data (sheet Figure S7). They fit the criterion (light OL median 0.090, the larg
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rhn "p_relation" claims/*.yaml | sort | uniq -c | sort -rn | head; grep -n "relation" tools/*.py | head
```

```
13 439:    p_relation: "<"
     12 443:    p_relation: "<"
     12 235:    p_relation: "<"
     10 465:    p_relation: "<"
     10 383:    p_relation: "<"
     10 313:    p_relation: "<"
     10 308:    p_relation: "<"
     10 283:    p_relation: "<"
      9 436:    p_relation: "<"
      9 382:    p_relation: "<"
tools/agent_run.py:103:                     + (" (data the paper reuses)" if d.get("relation") == "reuses" else "")
tools/agent_run.py:316:                         else f'relation {p["relation"] or "(none)"}') for p in papers)
tools/build_dryad_targets.py:67:               "relation": w["relationship"], "resource_type": "JournalArticle" if w["relationship"] ==
tools/build_dryad_targets.py:68:               "primary_article" else "Preprint", "preprint": w["relationship"] == "preprint"}
tools/build_dryad_targets.py:69:              for w in related if w["relationship"] in ("primary_article", "preprint")]
tools/build_dryad_targets.py:85:        "code": [w["identifier"] for w in related if w["relationship"] == "software"],
tools/build_ebrains_targets.py:11:- that names a paper: a DOI outside 10.25493 among its related identifiers (relationType IsDocumentedBy) or among
tools/build_ebrains_targets.py:300:        "papers": [{"doi": d, "title": titles[d][0], "relation": "IsDocumentedBy",
tools/build_figshare_targets.py:78:    dois = ([paper] if paper else []) + [r["identifier"].lower() for r in related if r["relation"] in PAPER_RELATIONS]
tools/build_figshare_targets.py:80:    papers = [{"doi": d, "title": title_of(d), "relation": "given" if d == paper else
```

**Agent calls Bash**

```bash
cd  grep -rhn "p_relation: \"<=\"\|p_relation: '<='\|p_relation: <=" claims/ | head -3; grep -rn "<=\|p_relation" schema* tools/claims_check.py docs/*.md 2>/dev/null | grep -i relation | head
```

```
schemas/claims.schema.json:304:          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
schemas/claims.schema.json:309:        "p_relation": {
docs/protocol.md:97:     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
```

**Agent calls Bash**

```bash
cd  sed -n 305,320p schemas/claims.schema.json
```

```
"type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "p_relation": {
          "description": "How p was reported: exactly (the default) or as a bound.",
          "enum": [
            "=",
            "<",
            ">"
          ]
        },
        "corrected": {
          "description": "The correction for multiple comparisons the paper applied, e.g. 'Bonferroni', 'FDR'.",
          "type": "string"
        },
```

**Agent**

Checker passes (30 claims, 0 problems). I've read the paper and supplement; now trying to render a few PDF pages to settle equations and figure asterisks.

**Agent calls Bash**

```bash
cd  python -c "
import fitz,os
d=fitz.open('paper/10.2139-ssrn.3441090.pdf'); print(len(d))
t=os.environ['TMPDIR']
for i in (8,12,13):
    p=d[i]; p.get_pixmap(dpi=110).save(f'{t}/p{i+1}.png')
print(t)
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftoppm mutool gs 2>&1; python -c "import pypdfium2" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.pdf",
 "pages": "9"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

PDF rendering isn't available here, so equations 7 and 13 stay open as the file already says. Making edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    weighted by 1 / r-eccentricity (Methods). The mean of G over the 22 hemispheres must lie\n    within tolerance. Where",
 "new_string": "    weighted by 1 / r-eccentricity (Methods). The Fig. 1h and 1i legends call the per-hemisphere\n    slope a linear regression (H0 beta = 0, two-tailed), so an unweighted least-squares\n    regression of pRF size on r-eccentricity is a second reading of the slope. The mean of G\n    over the 22 hemispheres must lie within tolerance. Where"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "  criterion: A claim of absence, judged on the paper's test. The rotated sessions against the\n    standard sessions of the same mice; per session, the linear fit of pRF size on\n    r-eccentricity (equation 6), and a t-test on slope and on intercept between the two sets.\n    Whether paired or unpaired is not stated; the paper names a t-test only, taken here as\n    two-sample. Reproduced when neither slope nor intercept differs at p < 0.05; not\n    reproduced when either does. The effect sizes and a paired variant are reported.",
 "new_string": "  criterion: A claim of absence, judged on the paper's test, a t-test on the regression slope\n    (beta) and intercept between the rotated sessions and the standard sessions (Supplementary\n    Fig. 4b). The paper does not say which mice or sessions form the two sets, nor the\n    regressor; the legend describes the relationship between azimuth and pRF size, so the\n    readings are (a) pRF size on r-eccentricity per session (equation 6) and (b) pRF size on\n    pRF azimuth per session, each over V1 pixels thresholded at r 0.75. Whether the t-test is\n    paired or unpaired is not stated; it is taken as two-sample, with a paired variant where\n    the same mice were imaged in both. The author adopts the reading the paper best supports,\n    as an assumption, and shows the other. Reproduced when neither slope nor intercept differs\n    at p < 0.05; not reproduced when either does. The effect sizes are reported."
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    (a) every bin above 30 deg r-eccentricity holding at least 10 sites and (b) the largest\n    three such bins. Reproduced",
 "new_string": "    (a) every bin above 30 deg r-eccentricity holding at least 10 sites and (b) the largest\n    three such bins; the 30 deg and the 10 sites are choices of this file. Reproduced"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    (Methods, Two-photon imaging). The paper reports no test. Per mouse, regressions of RF\n    FWHM on azimuth, elevation and r-eccentricity. Reproduced when the r-eccentricity slope\n    is not consistently positive across mice (not significantly positive at p < 0.05 in all\n    three) and its absolute value is below 0.2, the scale the paper calls small (Fig. 4h,\n    single-cell squares); the 0.2 is a choice of this file.",
 "new_string": "    (Methods, Two-photon imaging). The paper reports no test. Per mouse, regressions of RF\n    FWHM on azimuth, elevation and r-eccentricity. Reproduced when, for each of the three\n    predictors, the slope is not significant (p < 0.05) in the same direction in all three\n    mice (\"no consistent relationship\", Supplementary Fig. 5a), and the absolute\n    r-eccentricity slope is below 0.2 in each mouse. The 0.2 is a choice of this file, set\n    against the single-cell slopes Fig. 4h shows as squares; the paper gives no bound."
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now fig4c periphery, fig4i window size, fig5c statistics, fig5d range, figs8 gain.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    three mice. Reproduced when the azimuth CMF beyond 30 deg from 0 is within 0.009 to 0.011,\n    the CMF within 15 deg of 0 lies within 0.018 to 0.033, and the elevation CMF lies within\n    0.036 to 0.044 over most evaluation points; partially",
 "new_string": "    three mice. The paper does not bound \"periphery\" or \"binocular zone\" for Fig. 4c; the\n    binocular zone is read as within 15 deg of 0 (the boundary of the Results, Two-photon\n    imaging, paragraph 1), and the periphery as beyond 15 deg or beyond 30 deg (Fig. 1k\n    legend), both readings. \"Over most evaluation points\" means more than half, a choice of\n    this file. Reproduced when, under one reading, the mean azimuth CMF in the periphery is\n    within 0.009 to 0.011, the CMF within 15 deg of 0 lies within 0.018 to 0.033, and the\n    elevation CMF lies within 0.036 to 0.044 over most evaluation points; partially"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    window on the window's r-eccentricity. Windows of 400 um radius, the size Fig. 4f and 4i\n    show (up to about 150 cells), per mouse, with the r-eccentricity reading adopted in\n    fig4h-scatter-analysis-slope. Reproduced when p > 0.05 in each mouse; not reproduced when\n    p < 0.05 in any. The slopes are reported.",
 "new_string": "    window on the window's r-eccentricity, per mouse, with the r-eccentricity reading adopted\n    in fig4h-scatter-analysis-slope. The window size of Fig. 4i is not stated; the readings are\n    400 um (the size of the Fig. 4f example, which fits the axis of up to 150 cells) and each\n    of 50 to 400 um, as the co-regressors are used at every size. Reproduced when p > 0.05 in\n    each mouse; not reproduced when p < 0.05 in any. The slopes are reported."
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    approached the slope values for the wide-field data at 400 μm window sizes (Fig. 5c)\n  statistics:\n  - test: t-test on the regression slope, two-tailed\n    p: 0.05\n    p_relation: \"<\"\n    n: three mice\n  depends_on:",
 "new_string": "    approached the slope values for the wide-field data at 400 μm window sizes (Fig. 5c)\n  depends_on:"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    value: 45\n    tolerance: 9.5\n    unit: deg",
 "new_string": "    value: 45.5\n    tolerance: 9.5\n    unit: deg"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "    to 55 deg. Reproduced when the mean intercept lies in 36 to 55 deg at 200 or 400 um and\n    below 36 deg at 50 and 100 um.",
 "new_string": "    to 55 deg. The Results place the match at 400 um (\"at this window size\"). Reproduced when\n    the mean intercept lies in 36 to 55 deg at 400 um and below 36 deg at 50 and 100 um; the\n    200 um value is reported."
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "  criterion: Torsion against head pitch from the two passively tilted mice (right eye), a\n    linear fit; whether 0.325 is the mean of the two slopes or the slope of pooled data is\n    open, and both are readings. The 10% from rerunning fig8d-focea-elevation-stabilized with\n    gains 0.217 and 0.433, as the mean relative change over contexts. Reproduced when the gain\n    under one reading and both r values are within tolerance and the elevation change is\n    within tolerance.",
 "new_string": "  criterion: Torsion against head pitch from the two passively tilted mice (right eye), a\n    linear fit per mouse; 0.325 is the mean of the two mice's gains, which the response to\n    reviewers gives as 0.30 and 0.35 (\"All analyses in the revised manuscript were updated to\n    use the average torsion gain value (0.325)\"); the per-mouse gains are reported against\n    those values but not required. The 10% from rerunning fig8d-focea-elevation-stabilized\n    with gains 0.217 and 0.433; how the paper summarises the change over contexts and the two\n    gains is not stated, and the readings are the mean relative change over contexts and\n    gains, and the change per context. Reproduced when the mean gain and both r values are\n    within tolerance and the elevation change is within tolerance under one reading."
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  tail -c 200 claims/beest-2019.yaml | cat -A | tail -3; cat >> claims/beest-2019.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1hi-prf-size-linear-in-r-eccentricity, criterion. Added an unweighted least-squares slope as a second reading, as the Fig. 1h and 1i legends call the per-hemisphere slope a linear regression while the Methods use weighted fminsearch.
  - figs4-not-due-to-morphing, criterion. It asserted that the rotated and standard sessions come from the same mice and that the regressor is r-eccentricity; the paper says neither, and the Supplementary Fig. 4 legend speaks of the relationship between azimuth and pRF size. Both regressors are now named as readings, and the sets as not stated.
  - fig2c-rf-size-below-30, criterion. The 30 deg and the 10-site minimum are now marked as choices of this file.
  - figs5a-2p-cell-rf-size-flat, criterion. The statement covers azimuth, elevation and r-eccentricity but only r-eccentricity was judged; all three are now judged. Removed the assertion that the paper calls 0.2 small, which it does not; the 0.2 stays as a choice of this file.
  - fig4c-cmf-azimuth-elevation, criterion. "Periphery beyond 30 deg" was a boundary the paper does not give for Fig. 4c; beyond 15 deg (the paper's monocular boundary) and beyond 30 deg (Fig. 1k) are now readings, and "most evaluation points" is defined as a choice.
  - fig4i-cell-number-not-related, criterion. It said Fig. 4i shows 400 um windows; the legend does not say. 400 um and each window size are now readings.
  - fig5c-raw-image-slope-approaches-widefield, statistics removed. The text never reports which raw-image slopes are significant (the Fig. 5c legend only says asterisks mark significant values, and the text layer holds none), and the finding is a comparison of slopes for which no test is reported.
  - fig5d-raw-intercept-matches-widefield. Expected value 45 with tolerance 9.5 gave 35.5 to 54.5, not the 36 to 55 the criterion states (40 to 50 widened by 10% of each bound); value set to 45.5. The criterion required the match at 200 or 400 um; the Results place it at 400 um ("at this window size"), so 400 um is now required and 200 um reported.
  - figs8-torsion-gain, criterion. Whether 0.325 is a mean or a pooled slope was left open; the response to reviewers in the supplied text settles it as the mean of the two mice's gains (0.30 and 0.35). The aggregation of the 10% change over contexts and gains is now named as open, with readings.
  - Open, fig1b-prf-model-fit. The legend prints p <= 0.001; the schema allows only "<", which is recorded.
  - Open, header and fig4c-cmf-azimuth-elevation. The forms of equations 7 and 13 are garbled in the text layer and the PDF could not be rendered in this run either; the author is to check them in the PDF.
  - Open, fig1d-small-prf-region. The legend says the region was seen in all imaged mice; the criterion's 90% of hemispheres, lowest decile and 0.5 mm are choices of this file, not of the paper.
  - Open, fig2d-layers-similar-slopes. Which layer has which n, slope and p in Fig. 2d cannot be read from the text layer.
EOF
python tools/claims_check.py claims/beest-2019.yaml paper/10.2139-ssrn.3441090.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  git status --short; grep -n "—\|rather" claims/beest-2019.yaml | head
```

```
M claims/beest-2019.yaml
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

The claims file is ready for an attempt (`ready: true`). I made nine corrections and recorded four problems I could not settle.

**Checker result** after my edits: `claims/beest-2019.yaml: 30 claims, 30 quotes, 19 statistical values, 0 problems`. Before the edits it read 20 statistical values; one fewer now because I removed the fig5c entry.

**Changes, by claim** (each is also logged under `checks` with its reason):
- **fig1hi-prf-size-linear-in-r-eccentricity:** added a plain least-squares slope as a second reading. The Fig. 1h and 1i legends call the slope a linear regression, while the Methods fit it with a weighted minimisation.
- **figs4-not-due-to-morphing:** the criterion stated two things the paper does not: that both sets of sessions come from the same mice, and that the slope is on r-eccentricity. The Supplementary Fig. 4 legend talks about azimuth against pRF size, so azimuth and r-eccentricity are now both readings, and which sessions are compared is marked as not stated.
- **fig2c-rf-size-below-30:** the 30 deg cut and the 10-site minimum are now marked as choices of this file.
- **figs5a-2p-cell-rf-size-flat:** the statement covers azimuth, elevation and r-eccentricity, but only r-eccentricity was judged; all three are now judged. I removed the claim that the paper calls a slope of 0.2 "small", which it does not say.
- **fig4c-cmf-azimuth-elevation:** "periphery beyond 30 deg" was not the paper's definition. Beyond 15 deg and beyond 30 deg are now both readings, and "most evaluation points" is defined as more than half, a choice of this file.
- **fig4i-cell-number-not-related:** the paper does not give Fig. 4i's window size. 400 um and each of the window sizes are now readings.
- **fig5c-raw-image-slope-approaches-widefield:** removed the statistics entry. The text never says which raw-image slopes were significant, and no test is reported for the comparison itself.
- **fig5d-raw-intercept-matches-widefield:** the expected value was 45 ± 9.5, which gives 35.5 to 54.5, not the 36 to 55 the criterion states; I set it to 45.5. The Results place the match at 400 um, so 400 um is now required and 200 um is only reported.
- **figs8-torsion-gain:** the response to reviewers (in the supplied text) shows 0.325 is the average of the two mice's gains, 0.30 and 0.35, which settles a question the criterion had left open. How the "10% change" is summarised across contexts and gains is now named as open, with two readings.

**Still open:**
- **fig1b:** the paper prints p ≤ 0.001, but the schema only allows "<", so it is recorded as "<".
- **Equations 7 and 13:** they are garbled in the text, and no PDF renderer was available in this run. The author has to check their form in the PDF.
- **fig1d-small-prf-region:** the paper says the region was seen in all imaged mice. The criterion's thresholds (90% of hemispheres, lowest decile, 0.5 mm) are choices of this file, not the paper's.
- **fig2d:** which layer goes with which n, slope and p can't be read from the text.

**Coverage:** every main finding in the abstract and Results has a claim, and every claim comes from this paper. The text supplied is the Nature Communications version of record, not the SSRN preprint; the file's header already says so.

Only `claims/beest-2019.yaml` was changed. Nothing is committed or pushed.

## End of run

34 turns, 3 minutes, $1.67 at API prices, result: success.
