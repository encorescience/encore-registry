# lanfranco-2025 · claims-check · run 50730922736

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i lanfranco; cat claims/lanfranco-2025.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i lanf; wc -l claims/lanfranco-2025.yaml; python tools/claims_check.py claims/lanfranco-2025.yaml paper/lanfranco-2025.txt 2>&1 | tail -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | head; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/lanfranco-2025.yaml paper/10.1073-pnas.2503629122.txt 2>&1 | tail -30; wc -l paper/*.txt; grep -c "SI Appendix\|Supporting" paper/10.1073-pnas.2503629122.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftotext; pdftotext -layout paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf $TMPDIR/si.txt && wc -l $TMPDIR/si.txt; grep -n "SI Materials\|Table S1" paper/10.1073-pnas.2503629122.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (35 claims, 0 problems). The paper text includes the SI. Now I'm reading the paper and the claims in full.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.txt",
 "offset": 107,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/lanfranco-2025.yaml"
}
```

```
1	# Claims for Lanfranco, Katyal, Hagerdal, Luan, Nos and Ehrsson (2025), PNAS 122,
2	# "Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception",
3	# doi:10.1073/pnas.2503629122, tested on OSF:fm96c (relation primary).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
6	# files; only its title and description on the archive were read.
7	#
8	# Text read: the version of record as open access JATS from Europe PMC (PMC12704745), with main
9	# text, figure legends, Materials and Methods, and its one supplement, the SI Appendix
10	# (pnas.2503629122.sapp.pdf: SI Materials and Methods, Figs. S1 to S5, Tables S1 and S2), read as
11	# extracted text. SI pages 9 to 11 (Figs. S3 to S5) were opened as images to read axis labels the
12	# text does not give: the asynchrony levels of Experiments 2 and 3, and which experiment is higher
13	# in Fig. S3A. The main-text figures were not available as images; their legends were read.
14	#
15	# Code. The paper gives one place for code, "The data along with custom code can be accessed
16	# through the Open Science Framework (https://osf.io/fm96c/)", which is the dataset itself. It was
17	# not opened, under the rule that a reader does not look at the dataset's files, so no choice below
18	# is settled from the paper's code. The author may read that code and should follow it where the
19	# claims below name a detail as open, citing it. The SI names the published toolboxes the analysis
20	# adapted, Maniscalco and Lau's type-2 SDT code (columbia.edu/~bsm2105/type2sdt) for meta-d' by
[... 877 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.txt",
 "offset": 306,
 "limit": 562
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "toleran" docs/protocol.md | head -30; grep -n -i "checks" docs/protocol.md | head; ls claims | head; grep -l "kind: agent" claims/*.yaml | head -3
```

```
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
14:  and how each is to be tested, taken from the paper. A second reader checks
21:- The **verifier** checks the author's work and must not be the author.
175:A second reader, in a separate run, checks the claims file against the paper:
182:show is wrong, and records each change, with its reason, under `checks` at
192:takes it from the paper. The reader, who has not seen the data, checks each
212:it got, then write the attempt record and run the entry's checks. A record
255:     claims are the registry's checks, not findings of the paper, so the
388:notebook shows it, and the entry's README says which checks were made.
431:  run. The verifier's re-run and the pull request's checks allow eighty, as a
649:paper, under `paper/`, but checks the analysis against the claims file, and a
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 85,200p docs/protocol.md; grep -n -A12 "^checks:" claims/adams-2017.yaml | head -30
```

```
reader check the statement against the paper without opening it. For a
     finding shown only in a figure, quote the legend or the sentence of the
     Results that cites the panel.
   - `inferred`: every finding has a quote or, when no sentence of the paper
     states it (numbers only in a table, a result spread over several
     legends), a short note under `inferred` saying so. The statement is
     then a reading of the paper, and the note says what it was
     read from.
   - `statistics`: the statistical support the paper reports for the
     finding, one entry per test or interval: what it compares (`about`,
     when there is more than one), the `test` and `statistic` as named, the
     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
     for multiple comparisons, a confidence interval (`ci`), and `n` in
     words. It records the paper; the
     numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
[... 109 more lines not kept]
```

**Agent**

Checker passes. I've read the paper and all 35 claims. Now I'm checking the figure-only details (Exp 2/3 asynchrony levels, Fig. S3A direction) against the SI PDF pages.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf",
 "pages": "9-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf')
for i in (8,9,10):
    d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
    print(i+1)
" && ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import pypdf" 2>&1; python -c "import pdfplumber" 2>&1; python -c "import pymupdf" 2>&1; which mutool gs convert magick 2>&1 | grep -v "no "
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pymupdf
ModuleNotFoundError: No module named 'pymupdf'
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "# - Experiment 3 ANOVAs, called \"one-way ANOVA\" in Fig. S5. Their error degrees of freedom (120,\n#   156, 176) do not match a repeated-measures design on 65 or 41 participants; (a) a one-way\n#   ANOVA on per-participant values with asynchrony as a between-groups factor; (b) a one-way\n#   repeated-measures ANOVA.",
 "new_string": "# - Experiment 3 ANOVAs, called \"one-way ANOVA\" in Fig. S5. Their error degrees of freedom are 120,\n#   156 and 176. 120 is 3 x 40, a one-way repeated-measures design on 41 participants (the v-ratio\n#   sample); 156 is 160 - 4, a between-groups design on 40 per asynchrony (or repeated measures on\n#   53); 176 is 180 - 4, a between-groups design on 45 per asynchrony. None fits 65 participants.\n#   (a) a one-way ANOVA on per-participant values with asynchrony as a between-groups factor;\n#   (b) a one-way repeated-measures ANOVA."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "#   name for ANOVAs on \"number of touches\"; (b) paired t-tests, Bonferroni corrected.",
 "new_string": "#   name for ANOVAs on \"number of touches\"; (b) paired t-tests without correction, as Fig. S4 marks\n#   the pair with \"*p < .05\" and names no correction.\n# - Sidedness of the bias t-tests against zero (Fig. S1A and S1B). The SI Methods give one-sided\n#   tests for sensitivity only; (a) one-sided, (b) two-sided.\n# - Pooling for the hierarchical M-ratio by touch level (Fig. 4G and 4H) and by asynchrony in\n#   Experiment 2 (Fig. S4L and S4M). No passage says how trials of the other factor enter; the\n#   reading run is trials pooled over the other factor, and the paper does not confirm it."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the claim-level edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "  criterion: Tolerances are 10% of each mean; the SDs of Table S2 (d' 0.365, 0.317, 0.353, 0.559,\n    0.871; meta-d' 0.433, 0.481, 0.604, 0.587, 0.930) are the spread of participants, not an\n    uncertainty of the mean, and are matched to 10% as well. The d' can be",
 "new_string": "  criterion: Tolerances are 10% of each mean; the SDs of Table S2 (d' 0.365, 0.317, 0.353, 0.559,\n    0.871; meta-d' 0.433, 0.481, 0.604, 0.587, 0.930) are the spread of participants, not an\n    uncertainty of the mean, and are reported against the values found, not counted. The d' can be"
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    estimate) does not differ between asynchronies; every pairwise difference of the group\n    posteriors has a 95% HDI including zero.",
 "new_string": "    estimate) does not differ between asynchronies; all pairwise comparisons of the group\n    posteriors (31 against 18 ms, 52 against 31 ms, and so on) have 95% HDIs including zero."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "the opening comment. Reproduced when the 95% HDI of the difference includes zero for every\n    pair of adjacent asynchronies (the pairs Fig. 2H shows); not reproduced when any excludes\n    zero.",
 "new_string": "the opening comment. Reproduced when the 95% HDI of the difference includes zero for every\n    pair of adjacent asynchronies (the sequence the text gives, \"31 ms vs. 18 ms, 52 ms vs. 31\n    ms, and so on\"; Fig. 2H was not seen as an image); not reproduced when any excludes zero."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    the random participant effect (SI Methods, Statistical analyses), as JASP computes it.",
 "new_string": "    the random participant effect (SI Methods, Statistical analyses)."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    partially reproduced when one does. The sidedness of the bias t-test is not stated; the\n    Methods give one-sided tests for sensitivity, so one-sided is used and two-sided is reported.",
 "new_string": "    partially reproduced when one does. The sidedness of the bias t-test is not stated (opening\n    comment); both readings, one-sided (above zero) and two-sided, are run, and the outcome is\n    marked as resting on the reading when they differ."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    run. Reproduced when the repeated-measures ANOVA and all five two-sided t-tests against 0 give\n    p >= 0.05; not reproduced when any is significant.",
 "new_string": "    run. Reproduced when the repeated-measures ANOVA and all five t-tests against 0 give p >= 0.05;\n    not reproduced when any is significant. The sidedness of the t-tests is not stated (opening\n    comment); one-sided and two-sided are both run, and the outcome is marked as resting on the\n    reading when they differ."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    zero and the HDIs of the other adjacent pairs (18 to 31, 31 to 52, 88 to 150 ms; Fig. 3H) include\n    zero;",
 "new_string": "    zero and the HDIs of the other adjacent pairs (18 to 31, 31 to 52, 88 to 150 ms, as in\n    Experiment 1; Fig. 3H was not seen as an image, and its legend says \"No other comparisons\n    showed credible differences\") include zero;"
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "  criterion: A claim of absence for the HDI part, judged on the paper's test. HMeta-d fit with the\n    touch levels as conditions (trials pooled over asynchronies), reading a or b of the opening\n    comment;",
 "new_string": "  criterion: A claim of absence for the HDI part, judged on the paper's test. HMeta-d fit with the\n    touch levels as conditions (trials pooled over asynchronies, a pooling the paper does not\n    state; opening comment), reading a or b of the opening comment;"
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "  criterion: A claim of absence, judged on the paper's test. HMeta-d fit with the asynchronies as\n    conditions (trials pooled over touch levels), reading a or b of the opening comment.",
 "new_string": "  criterion: A claim of absence, judged on the paper's test. HMeta-d fit with the asynchronies as\n    conditions (trials pooled over touch levels, a pooling the paper does not state; opening\n    comment), reading a or b of the opening comment."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    (reading a or b of the opening comment) then Tukey HSD. Reproduced when the ANOVA gives p <\n    0.001 with F within tolerance (under reading a, whose degrees of freedom match those printed),",
 "new_string": "    (reading a or b of the opening comment) then Tukey HSD. Reproduced when the ANOVA gives p <\n    0.001 with F within tolerance under a reading (the printed 156 fits neither exactly; reading a\n    on 41 participants gives 160, reading b gives 120),"
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/lanfranco-2025.yaml",
 "old_string": "    PAS). The printed degrees of freedom (120 and 176) match neither 65 nor 41 participants, so the\n    sample entering each test is open; it is run on all 65 (decision) and 41 (post-decision)\n    participants, between-groups (reading a) and repeated measures (reading b).",
 "new_string": "    PAS). The printed 120 is a repeated-measures design on 41 participants, and 176 fits neither 65\n    nor 41, so the sample entering each test is open; decision times are run on all 65 and on the\n    41 with post-decision times, post-decision times on the 41, each between-groups (reading a) and\n    repeated measures (reading b)."
}
```

```
The file claims/lanfranco-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the `checks` entry.

**Agent calls Bash**

```bash
cd  cat >> claims/lanfranco-2025.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header, Experiment 3 ANOVAs. The header said the error degrees of freedom 120, 156 and 176 match no repeated-measures design on 65 or 41 participants; 120 is 3 x 40, a one-way repeated-measures design on 41. The note now gives what each value fits.
  - exp3-rt-no-asynchrony-effect. Same error in the criterion; decision times are now also run on the 41 participants whose design the printed F(3, 120) fits.
  - exp3-vratio-drift-increases. The criterion said reading a matches the printed F(3, 156); a between-groups ANOVA on 41 participants gives 160. Restated as fitting neither reading exactly.
  - exp1-bias-left and exp1-pas-bias-none. The two criteria fixed the unstated sidedness of the bias t-tests in opposite ways (one-sided for one, two-sided for the other) without a passage that fixes either; the SI Methods name one-sided tests for sensitivity only. Sidedness is now an open detail in the header, with both readings run.
  - Header, Experiment 2 post hoc tests. Reading b named Bonferroni correction, which the paper never mentions; it now reads uncorrected paired t-tests, since Fig. S4 marks "*p < .05" and names no correction.
  - exp1-mratio-constant. The criterion said the adjacent pairs are "the pairs Fig. 2H shows", but the header says the main-text figures were not seen. It now cites the text's sequence "31 ms vs. 18 ms, 52 ms vs. 31 ms, and so on". The statement now gives the paper's wording in place of "every pairwise difference".
  - ce2-mratio-88-above-52. The criterion cited Fig. 3H for the set of adjacent pairs, which was not seen either; it now cites the Experiment 1 sequence and the legend.
  - exp1-mratio-bayes-anova. Removed "as JASP computes it"; the paper says Experiment 1 was analysed in MATLAB and names JASP only for Experiment 3.
  - exp1-table-s2-means. The criterion said the Table S2 SDs are "matched to 10% as well" but did not count them or list them in expected. They are now reported against the values found and not counted.
  - exp2-mratio-touches-constant and exp2-mratio-asynchrony-constant. The criteria pooled trials over the other factor without saying that the paper does not state this. The pooling is now named as an open detail in the header and in each criterion.
  - Open. No PDF renderer was available to this check, so the details the writer read from SI figure images could not be confirmed. These are the Experiment 2 asynchronies (18, 36, 72, 144 ms), which experiment is higher in Fig. S3A (exp1-vs-ce2-dprime), and nine touches below six in Fig. S4K. Fig. S5C's legend confirms 18 and 36 ms for Experiment 3.
  - Open. The paper's own inconsistencies recorded in the header stand: the 31 ms meta-d' BF (text above 10, Fig. 2F 6.8 to 11.6), d = 0.183 at 88 ms in Control Experiment 2, the Experiment 2 meta-d' degrees of freedom, and N = 44 against 45 in Experiment 2. Fig. 4C and 4F give BF ranges below 1.4 for touch levels whose legends say "overwhelming" evidence; no claim uses them.
  - Open. 10% tolerances on the near-zero Table S2 means (d' 0.065, meta-d' -0.026, M-ratio -0.518) follow the protocol rule but are very tight. The 8-of-10 and 4-of-5 counts allow for this.
EOF
python tools/claims_check.py claims/lanfranco-2025.yaml paper/10.1073-pnas.2503629122.txt; grep -n " — \|rather" claims/lanfranco-2025.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -i "s/^  - Open. The paper's own inconsistencies recorded in the header stand: the 31 ms/  - Open. The paper's own inconsistencies recorded in the header stand, namely the 31 ms/" claims/lanfranco-2025.yaml; python tools/claims_check.py claims/lanfranco-2025.yaml paper/10.1073-pnas.2503629122.txt; grep -c "rather\| — " claims/lanfranco-2025.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `lanfranco-2025` is ready for an attempt. I made 10 corrections, and none changed a claim's id or the main findings.

**Checker:** `claims/lanfranco-2025.yaml: 35 claims, 33 quotes, 37 statistical values, 0 problems`. That is on the final file. The run before it failed once because one of my own `checks` lines contained ": ", which I then fixed.

**Changes, by claim:**
- **Header and `exp3-rt-no-asynchrony-effect`:** the file said the Experiment 3 ANOVA error degrees of freedom (120, 156, 176) match no repeated-measures design on 65 or 41 participants. That is wrong for 120: 3 × 40 is exactly a one-way repeated-measures design on 41. The header now says what each value fits, and decision times are also run on those 41.
- **`exp3-vratio-drift-increases`:** the file said reading (a) matches the printed F(3, 156). A between-groups ANOVA on 41 participants gives 160, so it now says neither reading fits exactly.
- **`exp1-bias-left` and `exp1-pas-bias-none`:** the paper never says whether the bias t-tests are one-sided or two-sided. The two claims had settled it in opposite ways, one-sided for one and two-sided for the other. It is now named as open, and both readings are run.
- **Header, Experiment 2 post hoc tests:** reading (b) used Bonferroni correction, which the paper never mentions. It is now uncorrected paired t-tests, since Fig. S4 marks "*p < .05" and names no correction.
- **`exp1-mratio-constant` and `ce2-mratio-88-above-52`:** the criteria cited Fig. 2H and Fig. 3H for which pairs of asynchronies are compared. The writer says it never saw those figures as images, so they now cite the text's "31 ms vs. 18 ms, 52 ms vs. 31 ms, and so on" and the Fig. 3H legend. The statement now uses the paper's wording.
- **`exp1-mratio-bayes-anova`:** removed "as JASP computes it". The paper analysed Experiment 1 in MATLAB and names JASP only for Experiment 3.
- **`exp1-table-s2-means`:** the criterion said the Table S2 SDs are "matched to 10%" but never counted them. They are now reported but not counted.
- **`exp2-mratio-touches-constant` and `exp2-mratio-asynchrony-constant`:** both pool trials over the other factor, which the paper never states. That is now named as open in the header and in each criterion.

**Still open:**
- **Details read only from figure images:** no PDF renderer was available, so I couldn't confirm what the writer read from SI images. That covers the Experiment 2 asynchronies (18, 36, 72, 144 ms), which experiment is higher in Fig. S3A (`exp1-vs-ce2-dprime`), and nine touches being lower than six in Fig. S4K. The Fig. S5C legend does confirm 18 and 36 ms for Experiment 3.
- **The paper's own inconsistencies:** these stay recorded, not resolved:
  - the 31 ms meta-d′ Bayes factor (text says above 10; Fig. 2F gives 6.8 to 11.6);
  - d = 0.183 at 88 ms in Control Experiment 2, which doesn't follow from its t;
  - Experiment 2's meta-d′ degrees of freedom don't fit 44 participants, and the main text says 44 where the SI says 45;
  - the Fig. 4C and 4F Bayes factors are below 1.4 although the legends call the evidence "overwhelming" (no claim uses them).
- **Tight tolerances:** the 10% tolerances on near-zero Table S2 means follow the protocol rule but are very narrow. The claims already allow for this by needing only 8 of 10 (or 4 of 5) values to match.

Every main finding has a claim, and none comes from outside this paper. Nothing was committed or pushed.

## End of run

30 turns, 3 minutes, $1.44 at API prices, result: success.
