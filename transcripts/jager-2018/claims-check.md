# jager-2018 · claims-check · run 47015209977

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i jager; python tools/claims_check.py claims/jager-2018.yaml paper/jager-2018.txt; cat claims/jager-2018.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E "jag|0202125"; wc -l claims/jager-2018.yaml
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

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/jager-2018.yaml paper/10.1371-journal.pone.0202125.txt; wc -l paper/10.1371-journal.pone.0202125.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/jager-2018.yaml"
}
```

```
1	# Claims for Jager et al. (2018), "Characterization and automatic classification of preterm and
2	# term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS
7	# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for
8	# sample entropy, median frequency and peak amplitude are lost in the flattened text; their
9	# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)
10	# and two text files of one example interval (S1, S2 File); only their captions are in the text,
11	# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,
12	# except the second "53 non-pregnant / 53 preterm" header of Table 6, which the Results show is
13	# the non-pregnant against term block. The paper links no code.
14	#
15	# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as
16	# PhysioNet tpehgt (doi:10.13026/C2166R): 26 30-min records of pregnant women (13 preterm records
17	# from eight pregnancies, 13 term records from ten pregnancies) and 5 30-min records of
18	# non-pregnant women. Each record holds three bipolar abdominal EHG signals, S1 (E2-E1, top
19	# electrodes), S2 (E2-E3, left electrodes) and S3 (E4-E3, lower electrodes), and an external
20	# tocogram (TOCO), all analog low-passed at 5 Hz and sampled at 20 Hz. Manually annotated
[... 907 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "relation\|VALUE NOT FOUND" -A3 tools/claims_check.py | head -60; grep -rn "p_relation" schema* tools/*.py docs/*.md 2>/dev/null | head
```

```
98:                    print("VALUE NOT FOUND (confirm by reading)", c["id"], v)
99-                    problems += 1
100-    print(f"{claims_path}: {len(doc.get('claims', []))} claims, {quotes} quotes, "
101-          f"{values} statistical values, {problems} problems")
schemas/claims.schema.json:304:          "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
schemas/claims.schema.json:309:        "p_relation": {
tools/build_site.py:1965:        parts.append(f'p {s.get("p_relation", "=")} {p_text(s["p"])}')
docs/protocol.md:97:     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
```

**Agent calls Bash**

```bash
cd  sed -n 290,330p schemas/claims.schema.json; sed -n 60,100p tools/claims_check.py
```

```
"properties": {
        "about": {
          "description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
          "type": "string"
        },
        "test": {
          "description": "The test as the paper names it, e.g. 'Wilcoxon rank-sum', 'two-tailed t-test'.",
          "type": "string"
        },
        "statistic": {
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
[... 62 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 700,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 1199,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 1898,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 2597,
 "limit": 450
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 3046,
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 4046
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat papers/datasets/jager-2018.yaml 2>/dev/null; ls papers/datasets | head -3; grep -n "checks" -A12 schemas/claims.schema.json | head -60
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0202125
title: Characterization and automatic classification of preterm and term uterine records
datasets:
- archive: physionet
  id: tpehgt
  relation: primary
adams-2017.yaml
alasfour-2024.yaml
allen-2026.yaml
209:    "checks": {
210-      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
211-      "type": "array",
212-      "items": {
213-        "type": "object",
214-        "additionalProperties": false,
215-        "required": [
216-          "date",
217-          "kind",
[... 4 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "    printed values closely, and a mismatch is reported with its size. Lengths carry 10%.",
 "new_string": "    printed values closely, and a mismatch is reported with its size. Lengths carry 10%, which is\n    tighter than the printed standard deviations (36 to 48 s); those describe the spread of single\n    intervals, not the uncertainty of a mean over fixed annotations."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "  statement: The ratio of the median PA in B1 of term nonlabor to preterm nonlabor intervals is\n    highest in TOCO and next in S2, for both interval types (8.2 and 2.533 for contraction, 5.6 and\n    4.0 for dummy intervals).\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Table 1; Discussion, A new biophysical marker, paragraph 1",
 "new_string": "  statement: The ratio of the median PA in B1 of term nonlabor to preterm nonlabor intervals is\n    highest in TOCO and next in S2, for both interval types (8.2 and 2.533 for contraction, 5.6 and\n    4.0 for dummy intervals); the same order holds for the ratio of the term nonlabor median to the\n    larger of the two preterm medians (4.920 and 1.583 for contraction, 5.250 and 3.310 for dummy\n    intervals).\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Table 1; Discussion, A new biophysical marker, paragraph 1"
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "  - quantity: ratio term nonlabor to preterm nonlabor, S2, dummy intervals\n    value: 4.0\n    tolerance: 0.4\n  criterion: Ratios of the group medians of table1-contraction-pa-b1 and table1-dummy-pa-b1.\n    Reproduced when, for both interval types, the TOCO ratio is the largest of the four signals and\n    the S2 ratio the second, and the four values are within tolerance; partially reproduced when\n    the order holds and the values do not.",
 "new_string": "  - quantity: ratio term nonlabor to preterm nonlabor, S2, dummy intervals\n    value: 4.0\n    tolerance: 0.4\n  - quantity: ratio term nonlabor to max of preterm groups, TOCO, contraction intervals\n    value: 4.920\n    tolerance: 0.492\n  - quantity: ratio term nonlabor to max of preterm groups, S2, contraction intervals\n    value: 1.583\n    tolerance: 0.1583\n  - quantity: ratio term nonlabor to max of preterm groups, TOCO, dummy intervals\n    value: 5.250\n    tolerance: 0.525\n  - quantity: ratio term nonlabor to max of preterm groups, S2, dummy intervals\n    value: 3.310\n    tolerance: 0.331\n  criterion: Ratios of the group medians of table1-contraction-pa-b1 and table1-dummy-pa-b1, the\n    second set dividing the term nonlabor median by the larger of the preterm nonlabor and preterm\n    labor medians (Table 1, rows \"Max (47 preterm intervals)\" and \"Ratio\"). Reproduced when, for\n    both interval types and both ratios, the TOCO ratio is the largest of the four signals and the\n    S2 ratio the second, and the eight values are within tolerance; partially reproduced when the\n    order holds and the values do not."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "    read from Table 1, where the dummy to contraction ratio of medians lies between 0.68 and 1.46;\n    the TOCO part holds when every ratio lies within 0.6 to 1.6 (that range widened by about 10%).",
 "new_string": "    read from Table 1, where the dummy to contraction ratio of medians lies between 0.64 (preterm\n    labor, 0.016 against 0.025) and 1.46 (term labor); the TOCO part holds when every ratio lies\n    within 0.58 to 1.61 (that range widened by 10% of each bound)."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "    SMOTE-balanced sets (M6, O5). Reproduced when, in all six cases, the term mean is higher and p\n    is below 0.01; partially reproduced when four or five hold. The test on the unbalanced 47\n    against 53 intervals is a variant, and the medians per signal are reported.",
 "new_string": "    SMOTE-balanced sets (M6, O5). The paper names no significance level (Table 2 only marks p at or\n    below 1e-3 in bold, and prints 0.002 for S3 contraction), so the level 0.01 used here is a\n    choice of this file, set to admit the largest printed p. Reproduced when, in all six cases, the\n    term mean is higher and p is below 0.01; partially reproduced when four or five hold. The six\n    p-values are reported against the printed ones. The test on the unbalanced 47 against 53\n    intervals is a variant, and the medians per signal are reported."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "  criterion: Separability measured by the Bhattacharyya criterion (M7, O8) on the SMOTE-balanced\n    53 against 53 intervals (M6), whose values for PA in B1 are printed in Table 2. Reproduced when\n    the dummy value exceeds the contraction value for S2, S3 and TOCO, the six values lying within\n    tolerance being reported apart (they depend on O8 and the SMOTE draw, reported over several\n    seeds). S1 is not in Table 2 and is reported as well.",
 "new_string": "  criterion: Separability measured by the Bhattacharyya criterion (M7, O8) on the SMOTE-balanced\n    53 against 53 intervals (M6), whose values for PA in B1 are printed in Table 2 for S2, S3 and\n    TOCO. The statement covers each signal of Fig 15, S1 included. Reproduced when the dummy value\n    exceeds the contraction value for S1, S2, S3 and TOCO; partially reproduced when it does for\n    S2, S3 and TOCO (the signals of Table 2) and not for S1. The six values lying within tolerance\n    are reported apart (they depend on O8 and the SMOTE draw, reported over several seeds)."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now Table 3, Table 6 and Table 10.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "    82.70%), above contraction intervals, and over all intervals contraction intervals give CA\n    74.53%.",
 "new_string": "    82.70%), above contraction intervals, and over all preterm and term intervals with S2 and TOCO\n    contraction intervals give the higher accuracy (CA 74.53%, against 70.75% for dummy intervals)."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "    repetitions (M8), O6 and O7 run. Reproduced when the CA and AUC values are within tolerance\n    and, for nonlabor intervals with S2 and TOCO, the dummy CA exceeds the contraction CA;\n    partially reproduced when the values hold and the ordering does not. The other Se, Sp and AUC\n    entries of Table 3 are reported.",
 "new_string": "    repetitions (M8), O6 and O7 run. Reproduced when the CA and AUC values are within tolerance\n    and, with S2 and TOCO, the dummy CA exceeds the contraction CA for nonlabor intervals and the\n    contraction CA exceeds the dummy CA for all intervals; partially reproduced when the values\n    hold and one ordering does not. The other Se, Sp and AUC entries of Table 3 are reported (for\n    all intervals the dummy AUC, 79.98%, is above the contraction AUC, so the ordering is judged on\n    CA, the measure the paper's sentence gives)."
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "  statement: To separate non-pregnant dummy intervals from pregnant intervals, few features are\n    selected, all sample entropies; with S2 and TOCO a single feature, the TOCO sample entropy in",
 "new_string": "  statement: To separate non-pregnant dummy intervals from pregnant intervals, few features are\n    selected, with sample entropies among them in every task; with S2 and TOCO a single feature,\n    the TOCO sample entropy in"
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jager-2018.yaml",
 "old_string": "  expected:\n  - quantity: CA, early records, 10-fold\n    value: 100\n    tolerance: 10\n    unit: '%'",
 "new_string": "  expected:\n  - quantity: CA, early records, 5-fold\n    value: 100\n    tolerance: 10\n    unit: '%'\n  - quantity: AUC, early records, 5-fold\n    value: 100\n    tolerance: 10\n    unit: '%'\n  - quantity: CA, early records, 10-fold\n    value: 100\n    tolerance: 10\n    unit: '%'"
}
```

```
The file claims/jager-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/jager-2018.yaml'
s=open(p).read()
old="""  - quantity: CA, early records, 5-fold
    value: 100
    tolerance: 10
    unit: '%'
  - quantity: AUC, early records, 5-fold
    value: 100
    tolerance: 10
    unit: '%'
  - quantity: CA, early records, 10-fold
    value: 100
    tolerance: 10
    unit: '%'
  - quantity: AUC, early records, 10-fold
    value: 100
    tolerance: 10
    unit: '%'"""
assert s.count(old)==1
s=s.replace(old,old.replace("tolerance: 10\n","tolerance: 1\n"))
old2="    cross-validation, 30 repetitions (M8, O6, O7). Values with the protocol's 10% tolerance.\n"
assert s.count(old2)==1
s=s.replace(old2,"""    cross-validation, 30 repetitions (M8, O6, O7). Values for all records carry the protocol's 10%
    tolerance. For the early records, printed as 100%, a 10% tolerance would admit 90%, which the
    paper's claim of perfect classification does not, so the tolerance is one point, as in
    table7-nonpregnant-classification.
""")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  sed -n 209,260p schemas/claims.schema.json; grep -l "^checks:" claims/*.yaml | head -2
```

```
"checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person"
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/jager-2018.yaml <<'EOF'
checks:
- date: '2026-12-03'
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig13-dummy-above-contraction, criterion. The lowest TOCO dummy to contraction ratio in Table 1
    is 0.64 (preterm labor, 0.016 against 0.025), not 0.68; the range is now 0.64 to 1.46, widened
    by 10% of each bound to 0.58 to 1.61.
  - table6-nonpregnant-one-toco-feature, statement. It said all selected features are sample
    entropies; Table 6 shows MF features among them (S2 MF in B2 and S3 MF in B0, non-pregnant
    against term contraction, S2 and S3). The paper says sample entropies were selected in all
    cases, and the statement now says that.
  - table1-ratio-toco-s2, statement, expected and criterion. The paper's sentence (Results,
    paragraph 4) gives the same TOCO then S2 order for the ratio of term nonlabor to the larger
    preterm median, printed in Table 1 (4.920, 1.583, 5.250, 3.310); added.
  - table3-pa-b1-classification, statement and criterion. The paper says contraction intervals give
    the higher accuracy over all intervals; the claim stated only 74.53% and did not test the
    ordering. Now stated against dummy 70.75% (S2 and TOCO) and tested on CA, with the note that
    the dummy AUC is the higher one.
  - fig15-dummy-more-separable, criterion. The statement says "for each signal" of Fig 15, which
    includes S1, but the criterion only reported S1; S1 is now required for reproduced, and S2, S3
    and TOCO alone give partially reproduced.
  - term-above-preterm-pa-b1, criterion. The level p below 0.01 is not the paper's; it now says so
    and why it was chosen (to admit the printed 0.002). The checker reports the p-values 0.001 as
    not found; the text prints them as "≤ 1 −3" (10^-3 flattened), confirmed by reading Table 2,
    and the schema allows only "<" for the bound.
  - tpehgdb-table10-classification, expected and criterion. Added the 5-fold early-record CA and
    AUC (100%) that the statement cites, and set the tolerance of the four 100% values to one point
    with its reason, as in table7-nonpregnant-classification, since 10% would admit 90%.
  - tpehgt-composition, criterion. Gave the reason for the 10% tolerance on mean interval lengths in
    place of the printed standard deviations.
  - Open, not settled. Several criteria fix a measure the paper does not give (fig5-6 band-power
    ratio, harmonics-b2-b3 matching within 0.1 Hz, fig15-nonpregnant-like-preterm closeness of
    medians, the counting thresholds of table4 and tpehgdb-se-most-selected). Each says it is fixed
    here; none can be taken from the paper, which shows these findings in figures only or gives no
    threshold.
  - Open, not settled. fig13-term-labor-drop is judged on TOCO only because Table 1 does not show
    the drop for S2 contraction or S3; the Fig 13 box plots, which the paper cites, cannot be read
    from the text, so whether the paper's S2 and S3 statement rests on something other than the
    medians stays open.
EOF
python tools/claims_check.py claims/jager-2018.yaml paper/10.1371-journal.pone.0202125.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/jager-2018.yaml | grep -n ': ' | grep -v -E '^\s*[0-9]+:(- )?\s*(date|kind|model|ready|changes):' ; git diff --stat
```

```
claims/jager-2018.yaml | 126 +++++++++++++++++++++++++++++++++++++++----------
 1 file changed, 102 insertions(+), 24 deletions(-)
```

**Agent**

The claims file is ready for an attempt. I corrected eight things and left two questions open, both noted in the file.

**Checker result:** `claims/jager-2018.yaml: 26 claims, 26 quotes, 4 statistical values, 3 problems`. All 26 quotes match the text word for word. The 3 problems are the three `p: 0.001` entries in `term-above-preterm-pa-b1`. They are not errors: the text file prints them as "≤ 1 −3" (10⁻³ garbled when the text was extracted), and I confirmed them by reading Table 2. The only bound the schema allows is "<", so "≤" can't be recorded exactly.

I checked every expected value against Tables 1 to 10, and they all match the paper. Every main finding has a claim, and all claims come from this paper. The TPEHG DB claims are correctly marked as using data held elsewhere.

**Changes, by claim:**
- **`fig13-dummy-above-contraction`:** the criterion said the TOCO dummy-to-contraction ratio in Table 1 ranges from 0.68 to 1.46. The real low end is 0.64 (preterm labor, 0.016 against 0.025). The range is now 0.64 to 1.46, widened by 10% to 0.58 to 1.61.
- **`table6-nonpregnant-one-toco-feature`:** the statement said every selected feature is a sample entropy. Table 6 also selects median-frequency features (non-pregnant against term contraction, S2 and S3). The paper says sample entropies were selected in every case, and the statement now says that.
- **`table1-ratio-toco-s2`:** added the second ratio the paper names (term nonlabor against the larger preterm median: 4.920, 1.583, 5.250, 3.310). It shows the same TOCO-then-S2 order, and the criterion now requires that order.
- **`table3-pa-b1-classification`:** added the paper's ordering for all intervals with S2 and TOCO (contraction CA 74.53% above dummy 70.75%) to the statement and criterion. It is judged on accuracy, because the dummy intervals have the higher AUC.
- **`fig15-dummy-more-separable`:** the statement says "for each signal", which includes S1, but the criterion only reported S1. S1 is now required for "reproduced"; S2, S3 and TOCO alone give "partially reproduced".
- **`term-above-preterm-pa-b1`:** the criterion now says that the p < 0.01 level is this file's choice, not the paper's, and why it was set there (to admit the printed 0.002).
- **`tpehgdb-table10-classification`:** added the 5-fold early-record values the statement cites. The four 100% values now have a one-point tolerance, since 10% would accept 90%. This matches `table7-nonpregnant-classification`.
- **`tpehgt-composition`:** gave the reason for using a 10% tolerance on mean interval lengths instead of the printed standard deviations.

**Still open:**
- Several criteria use a measure the paper never defines: the band-power ratio for Figs 5 and 6, the 0.1 Hz harmonic match, "closer median" for the non-pregnant comparison, and the count thresholds for Table 4 and Table 9. Each criterion says the measure was fixed in the claims file. The paper shows these findings only in figures, or gives no threshold.
- `fig13-term-labor-drop` is judged on TOCO only. Table 1 does not show the S2 and S3 drop the paper describes, and the Fig 13 box plots can't be read from the text.

I did not commit or push.

## End of run

30 turns, 3 minutes, $1.83 at API prices, result: success.
