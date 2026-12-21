# bierlich-2024 · claims-check · run 50732877713

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i bierlich; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/bierlich-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c337502-9977-4980-9694-a2c2711da543/tool-results/bp6nv4v85.txt"
}
```

```
1	  it against the paper. Readers never see the dataset's data.
2	- The **author** tests the claims on the dataset. It reads the paper to
3	  understand the claims, but the claims file binds it: it cannot change a
4	  claim's statement, expected values or criterion. A method detail the file
5	  lacks it takes from the paper, citing the passage, and it asks a reader
6	  only when it believes the file misreads the paper.
7	- The **verifier** checks the author's work and must not be the author.
8	
9	So every claim, the values it must match and how it is judged are fixed from
10	the paper before anyone analyses the data, and every method the analysis uses
11	comes from the paper. Where the paper leaves a method open, the choice made is
12	stated as an assumption, and the outcome is marked as resting on it.
13	
14	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
15	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
16	write the claims file. The other runs are made with the
17	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
18	`author`, `author-answers` when a reader answered a question on the claims
19	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
20	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 622 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper/; grep -n "## Reader" -A 60 docs/protocol.md | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 103,200p docs/protocol.md; python tools/claims_check.py claims/bierlich-2024.yaml paper/10.1002-hbm.70052.txt; wc -l paper/10.1002-hbm.70052.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. Now I'll read the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.70052.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.70052.txt",
 "offset": 640,
 "limit": 660
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "statistics\|p_relation\|checks\|ready" tools/claims_check.py | head -40; ls claims | head; grep -l "^checks:" claims/*.yaml | head -2
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
92:        for s in c.get("statistics", []):
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
```

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/adams-2017.yaml | head -30; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s.get('properties',{}).get('checks'),indent=0)[:1500])"
```

```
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
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 43 more lines not kept]
```

**Agent**

Now the edits. Header detail V first.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "#   V. Cluster sizes are in voxels of the analysis grid. The paper does not state the grid; the\n#      even-numbered peak coordinates and fMRIPrep's default output for this space imply 2 mm.",
 "new_string": "#   V. Cluster sizes are in voxels of the analysis grid. The paper does not state the grid in\n#      words, but Table S4.1 gives the TFCE peak in voxel coordinates (25, 26, 38), which on the\n#      2 mm MNI152NLin6Asym grid (x = 2i - 90, y = 2j - 126, z = 2k - 72) is -40, -74, 4, the\n#      left LOC peak of Table S7.1 with the same maximum 6.29. So the grid is 2 mm. (Not all\n#      printed peaks are even-numbered; Table S8.1 has odd ones, such as 45, -40, 9.)"
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "    four means are within tolerance; partially reproduced when both log BF10 exceed 1 (strong\n    evidence on the Jeffreys scheme the Methods cite) with autistic means higher but a value is\n    outside tolerance.",
 "new_string": "    four means are within tolerance; partially reproduced when both log BF10 exceed 2.303 (BF10\n    above 10, strong evidence on the Jeffreys scheme the Methods cite) with autistic means higher\n    but a value is outside tolerance."
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "  statement: In the ROI analysis of the pooled sample, the IPS of the observed videos positively\n    modulates activation",
 "new_string": "  statement: In the ROI analysis of the pooled sample, the IPS of the observed videos modulates\n    activation"
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "    detail C. Reproduced when at least 8 of the 10 are found, the expected values are within\n    tolerance, and no large significant cluster (over 100 voxels) lies outside the regions the\n    statement names; partially reproduced when 5 to 7 are found.",
 "new_string": "    detail C. The paper does not give the sign of the modulation; the code's contrast [1] tests\n    positive modulation only, and that is the test. Reproduced when at least 8 of the 10 are\n    found and the expected values are within tolerance; partially reproduced when 5 to 7 are\n    found. Any further significant cluster is reported with its location."
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent**

Now remove the p < 0.05 entries recorded under the claims of absence.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import re
p='claims/bierlich-2024.yaml'
t=open(p).read()
ids=['roi-ips-no-group-difference','roi-task-no-autistic-greater','wb-ips-no-group-difference','structural-no-group-difference']
for i in ids:
    start=t.index('- id: '+i+'\n')
    end=t.find('\n- id: ',start+1)
    if end<0: end=len(t)
    block=t[start:end]
    new=re.sub(r'  statistics:\n(?:  - .*\n|    .*\n)+?(?=  data:)','',block)
    assert new!=block,i
    t=t[:start]+new+t[end:]
open(p,'w').write(t)
EOF
python tools/claims_check.py claims/bierlich-2024.yaml paper/10.1002-hbm.70052.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the two absence claims whose readings had a gap.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "    difference in both directions; (b) as (a) with the group means also in the pooled model. The\n    claim is reproduced when no reading gives a cluster at corrected p < 0.05 for any of these\n    contrasts, and not reproduced when the reading the paper best supports, (a), does. Which",
 "new_string": "    difference in both directions; (b) as (a) with the group means also in the pooled model. The\n    claim is reproduced when reading (a), the one the paper best supports, gives no cluster at\n    corrected p < 0.05 for any of these contrasts, and not reproduced when it does; reading (b)\n    is reported, and when it gives a different outcome the result rests on reading (a). Which"
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "    not stated; Benjamini-Hochberg at q = 0.05 over all regions and both tissues is a standard\n    choice. How ICV correction is done is not stated (readings (a) value divided by ICV; (b)\n    residuals of a regression on ICV). Reproduced when no region survives under the readings,\n    not reproduced when one does under reading (a), the one the paper's \"ICV corrected values\"\n    best supports. The smallest corrected p is reported.",
 "new_string": "    not stated; Benjamini-Hochberg at q = 0.05 is taken, with the family open (readings (i) all\n    regions and both tissues together; (ii) each tissue separately). How ICV correction is done\n    is not stated (readings (a) value divided by ICV; (b) residuals of a regression on ICV).\n    Reproduced when no region survives under reading (a) with (i), the one the paper's \"ICV\n    corrected values\" and single FDR correction best support, and not reproduced when one does;\n    the other readings are reported, and when they give a different outcome the result rests on\n    that reading. The smallest corrected p is reported."
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/bierlich-2024.yaml",
 "old_string": "    the peak t of the whole-brain IPS modulation test (Table S7.1, left LOC), so it is read as the\n    whole-brain one-sample test of cope1.",
 "new_string": "    the peak t of the whole-brain IPS modulation test (Table S7.1, left LOC), and its voxel peak\n    (25, 26, 38) is that cluster's peak coordinate on the 2 mm grid (detail V), so it is read as\n    the whole-brain one-sample test of cope1."
}
```

```
The file claims/bierlich-2024.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  tail -c 200 claims/bierlich-2024.yaml | od -c | tail -3; cat >> claims/bierlich-2024.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header, detail V. The 2 mm grid was argued from even-numbered peak coordinates, but Table S8.1 prints odd ones (45, -40, 9). Replaced by the evidence of Table S4.1, whose voxel peak (25, 26, 38) maps on the 2 mm MNI152NLin6Asym grid to -40, -74, 4, the left LOC peak of Table S7.1 with the same maximum 6.29.
  - table1-groups-differ-aq-adc. The partial criterion called log BF10 above 1 strong evidence on the Jeffreys scheme; strong is BF10 above 10, log BF10 above 2.303 (Goss-Sampson 2020, cited in the Methods). Threshold corrected.
  - roi-ips-modulation. The statement said IPS positively modulates activation; the paper says only that it modulated activation (Results, ROI Analysis, paragraph 1). Removed "positively"; the criterion now says the code's contrast [1] tests positive modulation only.
  - roi-ips-modulation. Removed the condition that no significant cluster over 100 voxels lie outside the named regions; neither the threshold nor the condition comes from the paper. Further clusters are reported.
  - roi-ips-no-group-difference, roi-task-no-autistic-greater, wb-ips-no-group-difference, structural-no-group-difference. Removed the statistics entries recording p < 0.05. For a finding of absence that bound is the test's threshold, not a result the paper reports (it reports no p-value), and recorded as a result it states the opposite of the finding; the criteria keep the test and threshold. For structural-no-group-difference the 0.05 level is also not in the paper.
  - wb-no-association-with-produced-ips. The criterion left the outcome undefined when reading (b) found a cluster and reading (a) did not. Now judged on reading (a), with (b) reported and the outcome marked as resting on (a) when they differ.
  - structural-no-group-difference. The same gap between the ICV readings, and the FDR family (all regions and both tissues, or each tissue) could change the outcome but was fixed as a standard choice. Both are now named as readings, the outcome judged on (a) with (i) and marked as resting on it when the readings differ.
  - tfce-cluster-leakage. Added the voxel-coordinate evidence that Table S4.1 is the whole-brain IPS one-sample test.
  - Open. The paper's code was not available to this check (no file of the OSF project was opened); the code details in the header (cope numbering, -C 3.1, contrasts, brms model and hypothesis alphas, the group1 level) are taken from the first reader's account and were not verified here.
  - Open. Detail C (matching clusters by peak inside a cluster or a maximum within 8 mm) and the tfce-cluster-leakage partial rule (largest cluster over five times the largest cluster-mass cluster) are this file's operational choices; the paper gives no rule.
  - Open. Table S8.1 prints the left IFG pars triangularis peak as 17, 76, 49, not a plausible coordinate for that region; task-effect-pooled matches it by label.
  - Open. The Results say all IPS modulations were bilateral, while Table 2 lists the superior temporal cluster in the right hemisphere only; roi-ips-modulation follows the table.
EOF
python tools/claims_check.py claims/bierlich-2024.yaml paper/10.1002-hbm.70052.txt; grep -n " — \|rather" claims/bierlich-2024.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/bierlich-2024.yaml | grep -n ': ' | grep -v '^[0-9]*:\(- date\|  kind\|  model\|  ready\|  changes\|checks\)'
```

```
(Bash completed with no output)
```

**Agent**

The file is ready for an attempt. The checker's result line is `claims/bierlich-2024.yaml: 18 claims, 18 quotes, 5 statistical values, 0 problems` (it showed 9 statistical values before I removed four).

**Changes, by claim:**
- **Header, detail V:** the 2 mm grid was justified by "even-numbered peak coordinates", but Table S8.1 prints odd ones. I replaced that with better evidence from Table S4.1. Its voxel peak (25, 26, 38) falls on -40, -74, 4 on the 2 mm MNI grid, which is the left LOC peak of Table S7.1, with the same maximum of 6.29.
- **table1-groups-differ-aq-adc:** the partial criterion called a log BF10 above 1 "strong" evidence on the Jeffreys scheme. Strong means BF10 above 10, which is a log BF10 above 2.303. I corrected the threshold.
- **roi-ips-modulation:**
  - The statement said IPS "positively" modulates activation, but the paper does not give a direction. I removed the word, and the criterion now says the code's contrast tests positive modulation only.
  - I removed an invented condition that no significant cluster over 100 voxels may lie outside the named regions. Any extra clusters are now just reported.
- **roi-ips-no-group-difference, roi-task-no-autistic-greater, wb-ips-no-group-difference, structural-no-group-difference:** I removed the statistics entries that recorded p < 0.05. For a finding of no effect, that number is the test's threshold, not a result, and recorded as a result it says the opposite of the finding. The paper also never states the 0.05 level for the structural test.
- **wb-no-association-with-produced-ips:** the outcome was undefined when the two readings of the design disagreed. It is now judged on reading (a), with (b) reported and the outcome marked as resting on (a) if they differ.
- **structural-no-group-difference:** two open choices could change the outcome: how the ICV correction is done, and whether FDR runs over both tissues together or each separately. Both are now named as readings, judged the same way as the claim above.
- **tfce-cluster-leakage:** I added the voxel-coordinate evidence that Table S4.1 comes from the whole-brain IPS one-sample test.

**Open:**
- I did not open the paper's OSF code. The code details in the header come from the first reader's account and are unverified: which subject-level contrast is which, the t = 3.1 cluster threshold, the brms model and its alphas, and which group level is autistic.
- Two rules are the file's own choices, since the paper gives none: how a found cluster is matched to a reported one (peak inside the cluster, or a maximum within 8 mm), and the "five times" partial rule in tfce-cluster-leakage.
- Table S8.1 prints the left IFG pars triangularis peak at 17, 76, 49, which is not a plausible coordinate for that region. That cluster is matched by label only.
- The Results say all IPS modulations were bilateral, but Table 2 lists the superior temporal cluster on the right only. The claim follows the table.

Every main finding has a claim, and every claim comes from this paper. All edits are in `claims/bierlich-2024.yaml`, with a `checks` entry at the end listing them. Nothing is committed.

## End of run

19 turns, 2 minutes, $1.04 at API prices, result: success.
