# sollai-2017 · claims-check · run 46496775243

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/sollai-2017.yaml; python tools/claims_check.py claims/sollai-2017.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/sollai-2017.yaml paper/10.1038-srep40353.txt; echo EXIT $?; wc -l claims/sollai-2017.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-srep40353.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/sollai-2017.yaml"
}
```

```
1	# Claims for Sollai, Melis, Pani, Cosseddu, Usai, Crnjar, Bonfiglio & Tomassini Barbarossa
2	# (2017), Sci. Rep. 7, 40353, doi:10.1038/srep40353, tested on PHYSIONET:unicaprop.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC5225483, open access JATS),
7	# main text, figure legends, Table 1 and Methods. The supplementary file is not in the text;
8	# it holds Supplementary Fig. 1 (responses to other taste qualities, cited only in the
9	# Discussion) and Supplemental Table 1 (the three-way ANOVA that documents the taster groups,
10	# Methods, PROP Taster Status). No claim below rests on either. The paper links no code; the
11	# analysis was done in Matlab, Clampfit 10.0 and STATISTICA 7, and the data are "available
12	# from the corresponding author upon request".
13	#
14	# Data the paper used. 45 non-smoking Caucasian volunteers from Sardinia (17 males, 28
15	# females, age 28.6 +/- 0.86 years); 2 were excluded for inconsistent taster classification,
16	# leaving 43 (13 non-tasters, 15 medium tasters, 15 super-tasters; TAS2R38 genotypes 7
17	# PAV/PAV, 25 PAV/AVI, 11 AVI/AVI). Two sessions on consecutive days. Session 1, PROP taster
18	# status by the three-solution test (PROP 0.032, 0.32, 3.2 mM against NaCl, rated on the
19	# Labeled Magnitude Scale) checked with the impregnated paper screening test, and saliva for
20	# genotyping. Session 2, one ElectroTastegram (ETG) recording per subject, differential
[... 695 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A3 "tolerance\|thresholds used\|checks\|claim of absence\|p_relation" docs/protocol.md | head -120; grep -n "1e-08\|e-0\|float\|VALUE NOT FOUND" tools/claims_check.py | head -30
```

```
14:  and how each is to be tested, taken from the paper. A second reader checks
15-  it against the paper. Readers never see the dataset's data.
16-- The **author** tests the claims on the dataset. It reads the paper to
17-  understand the claims, but the claims file binds it: it cannot change a
--
21:- The **verifier** checks the author's work and must not be the author.
22-
23-So every claim, the values it must match and how it is judged are fixed from
24-the paper before anyone analyses the data, and every method the analysis uses
--
97:     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
98-     for multiple comparisons, a confidence interval (`ci`), and `n` in
99-     words. It records the paper; the
100:     numbers the attempt must match, with tolerances, stay in `expected`.
101-     Record only tests whose result is the finding. A significance threshold
102-     used to select or count units, cells or pairs ("238 of 288 neurons were
103-     better fit, p < 0.05") is a method, not a result, and is left out.
--
106:   - `expected`: each reported number the claim rests on, with a tolerance.
107-     Use the paper's own uncertainty when it gives one (a confidence
[... 63 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 80,
 "limit": 110
}
```

```
80	   - `statement`: the finding in words. `source`: where the paper shows it,
81	     precise enough to find without searching: a figure panel, or a section
82	     and paragraph ("Results, Place fields, paragraph 3").
83	   - `quote`: the sentence at `source` that states the finding, copied word
84	     for word from the full text, cut with "..." where it runs long. It lets a
85	     reader check the statement against the paper without opening it. For a
86	     finding shown only in a figure, quote the legend or the sentence of the
87	     Results that cites the panel.
88	   - `inferred`: every finding has a quote or, when no sentence of the paper
89	     states it (numbers only in a table, a result spread over several
90	     legends), a short note under `inferred` saying so. The statement is
91	     then a reading of the paper, and the note says what it was
92	     read from.
93	   - `statistics`: the statistical support the paper reports for the
94	     finding, one entry per test or interval: what it compares (`about`,
95	     when there is more than one), the `test` and `statistic` as named, the
96	     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
97	     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
98	     for multiple comparisons, a confidence interval (`ci`), and `n` in
99	     words. It records the paper; the
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "p_relation\|checks\|ready\|kind" tools/claims_check.py | head -30; grep -rn "p_relation" schemas/ docs/ 2>/dev/null | head; ls claims | head; grep -l "^checks:" claims/*.yaml | head -3
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
schemas/claims.schema.json:304:          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
schemas/claims.schema.json:309:        "p_relation": {
docs/protocol.md:97:     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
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
```

**Agent calls Bash**

```bash
sed -n 300,330p schemas/claims.schema.json; grep -n -A25 '"checks"' schemas/claims.schema.json | head -50; grep -n -A12 "^checks:" claims/alonso-2020.yaml
```

```
"description": "The test statistic as reported, e.g. 't(14) = 3.2', 'F(2, 40) = 5.1', 'r = 0.38'.",
          "type": "string"
        },
        "p": {
          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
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
[... 50 more lines not kept]
```

**Agent**

The checker passes everything except one p-value whose print format it can't match. I've read the paper against every claim; now making the corrections.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sollai-2017.yaml",
 "old_string": "#   a variant there.\n# (O7) Fisher's method in Genepop 4.0 for Table 1. Readings are (a) Genepop's exact test of\n#   genotypic or genic differentiation between groups (Markov chain, default settings); (b)\n#   Fisher's exact test on the group by genotype (or haplotype) contingency table.",
 "new_string": "#   a variant there. Under either reading it is also open whether the super-tasters' ratings\n#   are the raw LMS ratings or the ratings normalized by their gLMS heaviness ratings\n#   (Methods, PROP Taster Status, paragraph 2); both are readings.\n# (O7) Fisher's method in Genepop 4.0 for Table 1. Readings are (a) Genepop's exact test of\n#   genotypic or genic differentiation between groups (Markov chain, default settings); (b)\n#   Fisher's exact test on the group by genotype (or haplotype) contingency table. The\n#   printed chi2 values fit Genepop's Fisher's method over a single test, chi2 = -2 ln P on 2\n#   degrees of freedom (chi2 15.804 gives P = 0.00037, as printed), so chi2 is a transform of\n#   P and not a contingency chi-square."
}
```

```
The file claims/sollai-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sollai-2017.yaml",
 "old_string": "    negative deflection as large as the PROP response of the same subject. Not testable\n    when the dataset holds no control recordings.",
 "new_string": "    negative deflection as large as the PROP response of the same subject. The paper gives\n    no measure or summary for the controls; the windows, the median over subjects and the\n    comparison with the same subject's PROP response are standard choices. Not testable\n    when the dataset holds no control recordings."
}
```

```
The file claims/sollai-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sollai-2017.yaml",
 "old_string": "    interaction is not significant, not reproduced when it is; under both corrections of (O5),\n    with the F, the group means at each time and the group main effect reported.",
 "new_string": "    interaction is not significant, not reproduced when it is; under both corrections of (O5),\n    with the F, the group means at each time and the group main effect reported. The shift\n    the statement names is judged on those means; the paper gives no test of it. Partially\n    reproduced when the interaction is not significant but the group means are not ordered\n    non-tasters < medium tasters < super-tasters at every time."
}
```

```
The file claims/sollai-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the `corrected` fields (schema: multiple-comparison correction; these hold a sphericity correction).

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
p='sollai-2017.yaml'
s=open(p).read()
old="    corrected: Greenhouse-Geisser or Huynh-Feldt (sphericity)\n"
print(s.count(old))
import re
lines=s.split('\n')
out=[]
for i,l in enumerate(lines):
    if l+"\n"==old: continue
    out.append(l)
s2='\n'.join(out)
for a in ["taster group by time interaction, amplitude","genotype by time interaction, amplitude","taster group by time interaction, depolarization rate","genotype by time interaction, depolarization rate"]:
    assert s2.count("about: "+a+"\n")==1, a
    s2=s2.replace("about: "+a+"\n","about: "+a+", degrees of freedom corrected for sphericity (O5)\n")
open(p,'w').write(s2)
EOF
grep -n "sphericity (O5)" sollai-2017.yaml
```

```
4
559:  - about: taster group by time interaction, amplitude, degrees of freedom corrected for sphericity (O5)
583:  - about: genotype by time interaction, amplitude, degrees of freedom corrected for sphericity (O5)
619:  - about: taster group by time interaction, depolarization rate, degrees of freedom corrected for sphericity (O5)
661:  - about: genotype by time interaction, depolarization rate, degrees of freedom corrected for sphericity (O5)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cat >> claims/sollai-2017.yaml <<'EOF'
checks:
- date: 2026-11-30
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Opening comment, (O6) now also names as open whether super-tasters' bitterness ratings are raw LMS or normalized by their gLMS heaviness ratings (Methods, PROP Taster Status, paragraph 2), which bears on fig1-bitterness-by-genotype, fig1-pav-homo-het-no-difference, fig4b and fig4d.
  - Opening comment, (O7) notes that the printed chi2 values fit Genepop's Fisher's method over one test, chi2 = -2 ln P on 2 degrees of freedom (15.804 gives P = 0.00037), so chi2 is a transform of P; this supports reading (O7a) for table1-genotype-by-taster and table1-pairwise-only-nontasters.
  - fig3e-controls, criterion now says that its windows, the median over subjects and the comparison with the same subject's PROP response are standard choices, as the paper gives no measure for the controls.
  - fig6a-amplitude-time-taster-parallel, the statement's parallel shift to larger values with taster status was not tested by the criterion; it is now judged on the ordering of group means at each time (partially reproduced when the interaction is absent but the order fails), as the paper gives no test of the shift.
  - fig6a-amplitude-time-taster-parallel, fig6a-amplitude-time-genotype, fig6b-rate-time-taster, fig6b-rate-time-genotype, the sphericity correction was recorded under `corrected`, which the schema keeps for multiple-comparison corrections; it is now noted in `about`.
  - Not settled, table1-genotype-by-taster, the checker reports the p bound 1e-8 as not found; the paper prints it as "1.00e-008", confirmed by reading.
  - Not settled, fig3e-controls, the paper says control 1 produced "no potential changes" but gives no measure of no change; the criterion requires only a median change that is not negative.
  - Not settled, the paper reports 43 subjects and the opening comment notes that the dataset's description names 39; expected counts and statistics are the paper's.
EOF
cd  && python tools/claims_check.py claims/sollai-2017.yaml paper/10.1038-srep40353.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is ready for an attempt. I made five corrections and found no wrong numbers. Nothing is committed.

**Checker result:** `claims/sollai-2017.yaml: 28 claims, 28 quotes, 35 statistical values, 1 problems`. The one problem is the p-value bound 1e-8 in `table1-genotype-by-taster`. The paper prints it as "1.00e-008", which the checker doesn't recognise. I confirmed it by reading and left it as is.

All quotes, sources (including paragraph numbers), statistics, F/r values and 10% tolerances match the paper. Every main finding has a claim, and every claim comes from this paper.

**Changes, by claim**
- **Shared open-details note, item O6** (the bitterness rating): it now also says the paper doesn't state whether super-tasters' ratings are raw or normalized by their heaviness ratings (Methods, PROP Taster Status, paragraph 2). This bears on `fig1-bitterness-by-genotype`, `fig1-pav-homo-het-no-difference`, `fig4b` and `fig4d`.
- **Shared note, item O7** (Fisher's method in Genepop): the printed chi2 values equal −2 ln P on 2 degrees of freedom (15.804 gives P = 0.00037). So chi2 is a transform of P and not a contingency chi-square, which supports reading O7a for the two Table 1 claims.
- **`fig3e-controls`:** the criterion now says its windows, the median over subjects and the comparison with each subject's own PROP response are standard choices. The paper gives no measure for the controls.
- **`fig6a-amplitude-time-taster-parallel`:** the statement claims a "parallel shift toward proportionally increased values", but the criterion only tested whether the group-by-time interaction was absent. The ordering of group means (non-tasters < medium < super-tasters at every time) now decides it; if only the ordering fails, the claim counts as partially reproduced.
- **The four `fig6` repeated-measures claims:** the sphericity correction was filed under `corrected`, which the schema keeps for multiple-comparison corrections. I moved it into `about`.

**Still open (recorded in `checks`)**
- The 1e-8 format mismatch described above.
- `fig3e-controls`: the paper says control 1 produced "no potential changes" but gives no measure of no change. The criterion only requires that the median change is not negative.
- The paper reports 43 subjects and the dataset's description names 39. Expected values stay the paper's.

The `checks` entry has `ready: true`.

## End of run

14 turns, 2 minutes, $0.91 at API prices, result: success.
