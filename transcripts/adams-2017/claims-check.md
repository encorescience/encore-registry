# adams-2017 · claims-check · run 47005951909

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i adams; cat claims/adams-2017.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; awk '/^## Reader/,/^## Author/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/adams-2017.yaml paper/10.1371-journal.pone.0188226.txt; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0188226.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "with_inputs\|with_labels\|inferred" docs/protocol.md | head -30; grep -rn "inferred" tools/claims_check.py | head; ls claims | head -30
```

```
88:   - `inferred`: every finding has a quote or, when no sentence of the paper
90:     legends), a short note under `inferred` saying so. The statement is
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
288:   - The notes of a `with_inputs` claim say which side a difference comes
adams-2017.yaml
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
azcorra-2023.yaml
bakalar-2023.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 236,295p docs/protocol.md; grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'echo {}; sed -n "/^checks:/,\$p" {} | head -20'
```

```
for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
     claims are the registry's checks, not findings of the paper, so the
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/adams-2017.yaml'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
rep("""#   probabilities, pre-processing fitted inside each training fold; (b) as (a) with imputation,
#   scaling and LDA fitted once on all 53 before the folds, the order in which the Pre-processing
#   section describes them; (c) one random 65:35 split, the model fitted on the 65% and
#   probabilities computed for all 53; (d) as (c) with metrics on the 35% test set only.""",
"""#   probabilities, pre-processing fitted inside each training fold; (b) as (a) with imputation,
#   scaling and LDA fitted once on all 53 before the folds, the order in which the Pre-processing
#   section describes them; (c) one random 65:35 split, the model fitted on the 65% and
#   probabilities computed for all 53; (d) as (c) with metrics on the 35% test set only; (e) as
#   (a) or (b) with sensitivity, specificity, accuracy and AUC computed in each fold and averaged
#   over the ten folds, as "results from the ten k-folds were then averaged to produce a single
#   estimation" (Data reliability and cross-validation, paragraph 1) allows.""")
rep("""# - O3, scikit-learn defaults. The version is not given; the paper dates from 2017. Readings: (a)
#   current defaults; (b) version 0.19 defaults (for example logistic regression with liblinear,
#   random forest with 10 trees).""",
"""# - O3, scikit-learn defaults. The version is not given; the data were collected to March 2017
#   and the paper appeared in November 2017. Readings: (a) current defaults; (b) the defaults of
#   the 2017 releases, 0.18 or 0.19 (for example logistic regression with liblinear, random
#   forest with 10 trees, SVC with gamma 'auto').""")
rep("""# - O7, Group B visits. The early-PD cohort of nqmitcsxpd typed at two visits. Readings: (a) the
#   first visit; (b) both visits pooled per subject.""",
"""# - O7, Group B recordings. The paper does not say how a subject with more than one typing
#   recording in nqmitcsxpd is treated. Readings: (a) the first recording; (b) all recordings
#   pooled per subject.""")
rep("""# - O8, Group B key mapping. Fig 3 is not in the text, which fixes five columns per hand without
#   numeric keys, and E, D and C as left column 3. Reading: the standard touch-typing split (left
#   Q to T, A to G, Z to B; right Y to P, H to the semicolon, N to the slash), space separate.""",
"""# - O8, Group B key mapping. Fig 3 is not in the text, which fixes five columns per hand without
#   numeric keys, and E, D and C as left column 3; Table 6 says numeric, navigation and
#   punctuation keys were removed from Group B. Reading: the standard touch-typing split of the
#   letter keys (left Q to T, A to G, Z to B; right Y to P, H to L, N and M), space separate,
#   punctuation keys dropped.""")
rep("""#   (seed 0, with the spread over seeds 0 to 9 shown as a variant); fold order without shuffling.""",
"""#   (seed 0, with the spread over seeds 0 to 9 shown as a variant). Folds and the 65:35 split are
#   drawn at random (shuffled, with the seeds above), as "randomly separating the data" (Pre-processing,
#   paragraph 2) says.""")
rep("""  - quantity: PD participants of Mild severity
    value: 68
    tolerance: 6.8
""","""  - quantity: PD participants of Mild severity
    value: 68
    tolerance: 6.8
  - quantity: PD participants of Medium severity
    value: 70
    tolerance: 7
  - quantity: PD participants of Severe severity
    value: 24
    tolerance: 2.4
""")
rep("""  - quantity: male participants in the subset
    value: 26
    tolerance: 2.6
  - quantity: PD participants with tremors in the subset
    value: 10
    tolerance: 1
""","""  - quantity: male participants in the subset
    value: 26
    tolerance: 2.6
  - quantity: female participants in the subset
    value: 27
    tolerance: 2.7
  - quantity: PD participants with tremors in the subset
    value: 10
    tolerance: 1
  - quantity: PD participants with left sidedness in the subset
    value: 7
    tolerance: 0.7
  - quantity: PD participants with right sidedness in the subset
    value: 8
    tolerance: 0.8
  - quantity: PD participants with no sidedness in the subset
    value: 5
    tolerance: 0.5
""")
rep("""    status. The paper leaves open the evaluation scheme (O1 a to d),""","""    status. The paper leaves open the evaluation scheme (O1 a to e),""")
for cid in ["source: Materials and methods, Classification, paragraph 1; Data reliability and\n    cross-validation, paragraph 3"]:
    rep(cid,"source: Materials and methods, Classification, paragraph 1; Data reliability and\n    cross-validation, the paragraph after the list")
s=s.replace("source: Materials and methods, Data reliability and cross-validation, paragraph 3",
 "source: Materials and methods, Data reliability and cross-validation, the paragraph after the\n    list")
open(p,'w').write(s)
EOF
grep -n "paragraph after" claims/adams-2017.yaml
```

```
232:    cross-validation, the paragraph after the list
246:  source: Materials and methods, Data reliability and cross-validation, the paragraph after the
258:  source: Materials and methods, Data reliability and cross-validation, the paragraph after the
```

**Agent calls Bash**

```bash
cd  cat >> claims/adams-2017.yaml <<'EOF'
- id: abstract-two-groups-combined
  statement: Over the two participant groups together (103 subjects, 32 with mild PD), the approach
    discriminated early-PD subjects from controls with 96% sensitivity, 97% specificity and an AUC
    of 0.98.
  source: Abstract; Conclusion, paragraph 1
  quote: When applied to two separate participant groups, this approach was able to successfully
    discriminate between early-PD subjects and controls with 96% sensitivity, 97% specificity and an
    AUC of 0.98
  data: with_inputs
  depends_on:
  - table7-fig6-group-a
  - table8-fig8-group-b
  expected:
  - quantity: sensitivity over both groups
    value: 96
    tolerance: 9.6
    unit: percent
  - quantity: specificity over both groups
    value: 97
    tolerance: 9.7
    unit: percent
  - quantity: AUC over both groups
    value: 0.98
    tolerance: 0.098
  criterion: The 103 subjects and 32 with PD are the two analysis subsets (53 and 50; 20 and 12,
    Tables 7 and 8). The paper does not say how the two groups' results are combined. Readings are
    (a) the mean of the Group A and Group B values (Tables 7 and 8 give 96, 97.5 and 0.985); (b)
    counts pooled over the 103 subjects (31 of 32 and 69 of 71 in Tables 7 and 8), with the AUC
    of the pooled P_PD. The values come from the readings that reproduce table7-fig6-group-a and
    table8-fig8-group-b. Reproduced when, under one reading, all three are within tolerance.
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 2 were lost in extraction and no PDF was available; the exact form of the weighted mean (O2) could not be read.
  - Open. Fig 3 (keyboard area captured) is an image not in the text; the Group B key mapping (O8) rests on a standard touch-typing split.
  - Open. The readings of the unspecified analyses (weights tried, preliminary single-feature analysis, the 400-word figure) are this file's operational choices; each criterion says so.
EOF
python tools/claims_check.py claims/adams-2017.yaml paper/10.1371-journal.pone.0188226.txt; grep -nP "[^\x00-\x7F]" claims/adams-2017.yaml | grep -n "—" ; grep -n -i "rather" claims/adams-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -v '^#' claims/adams-2017.yaml | grep -nE '^\s*(- )?[a-z_]+: .*: ' ; grep -v '^#' claims/adams-2017.yaml | grep -nE '^\s+[^#-].*: ' | grep -vE '^\S*\s+[a-z_]+: ' | head; git diff --stat
```

```
10:  - quantity: participants in the complete dataset
13:  - quantity: participants with PD
16:  - quantity: participants without PD
19:  - quantity: PD participants of Mild severity
22:  - quantity: PD participants of Medium severity
25:  - quantity: PD participants of Severe severity
35:  - quantity: participants in the analysis subset
38:  - quantity: PD participants in the subset
41:  - quantity: controls in the subset
44:  - quantity: male participants in the subset
 claims/adams-2017.yaml | 103 ++++++++++++++++++++++++++++++++++++++++++-------
 1 file changed, 90 insertions(+), 13 deletions(-)
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('claims/adams-2017.yaml'))
def walk(x,p=''):
    if isinstance(x,dict):
        [walk(v,p+'/'+k) for k,v in x.items()]
    elif isinstance(x,list):
        [walk(v,p) for v in x]
    elif isinstance(x,str) and ': ' in x: print(p,x[:80])
walk(d)"; grep -c '—' claims/adams-2017.yaml
```

```
0
```

**Agent**

I checked `claims/adams-2017.yaml` against the paper, corrected what the paper shows is wrong, and marked the file ready. Nothing is committed or pushed.

**Checker result**
- Before my changes: `claims/adams-2017.yaml: 14 claims, 14 quotes, 2 statistical values, 0 problems`
- After: `claims/adams-2017.yaml: 15 claims, 15 quotes, 2 statistical values, 0 problems`

**Changes**
- **Opening comment, open details:**
  - **O1 (how Group A was evaluated):** added a fifth reading, (e), in which the metrics are computed in each of the ten folds and then averaged. The paper says "results from the ten k-folds were then averaged to produce a single estimation". `table7-fig6-group-a` now runs O1 readings a to e.
  - **O3 (scikit-learn defaults):** the file named only version 0.19, which came out after data collection ended in March 2017. It now names the 2017 releases, 0.18 or 0.19.
  - **O7 (Group B recordings):** it said, from outside the paper, that one Group B cohort "typed at two visits". The paper says nothing about visits, so it is now the open question of how to treat a subject with more than one recording.
  - **O8 (Group B key mapping):** it put the semicolon and slash among the right-hand keys. Table 6 says punctuation keys were removed from Group B, so the mapping now covers letter keys only.
  - **Folds:** the file fixed the folds as unshuffled and called this unable to change the outcome. Fold assignment can change it, and the paper says the data were separated "randomly". Folds and the 65:35 split are now drawn at random with the stated seeds.
- **`table3-all-participants`:** the statement gave the Medium (70) and Severe (24) counts, but the expected values lacked them. I added both from Table 3, with 10% tolerance.
- **`table3-analysis-subset`:** I added 27 female and the sidedness counts (7 left, 8 right, 5 none) to the expected values, for the same reason.
- **`ensemble-better-than-single-models`, `lda-improves-accuracy`, `weight-1-2-optimal`:** the source said "paragraph 3", which is ambiguous because of a bulleted list. It now says "the paragraph after the list".
- **New claim `abstract-two-groups-combined`:** the abstract's headline result had no claim: 96% sensitivity, 97% specificity and an AUC of 0.98 over both groups. The paper doesn't say how the two groups were combined, so the claim allows two readings: the mean of the two groups' values, or counts pooled over all 103 subjects.

The other claims' statements, quotes, statistics, expected values and tolerances match the paper. The two Welch F tests are results, not thresholds.

**Still open**
- Eq 1 and Eq 2 were lost when the text was extracted, and no PDF was available. The exact form of the weighted mean that combines the two feature groups (O2) still can't be read.
- Fig 3, the keyboard area the software captured, is only an image. The Group B key mapping rests on a standard touch-typing split.
- Several analyses the paper describes without detail use readings the claims file chose: the weights tried, the preliminary single-feature analysis, and the "less than 400 words" figure. Each criterion says so.

**Ready:** yes. The `checks` entry is added with `ready: true`.

## End of run

11 turns, 2 minutes, $0.77 at API prices, result: success.
