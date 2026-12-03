# adams-2017 · recorder · run 47044453737

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/adams-2017/; python tools/readme_row.py adams-2017; cat attempts/adams-2017-01.yaml claims/adams-2017.yaml
```

```
<persisted-output>
Output too large (72.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/001fe7c8-3045-4e17-a794-c38dccfd2822/tool-results/banrt3xfw.txt

Preview (first 2KB):
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/adams-2017-01.yaml; for f in allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 amjad-2025-01 amjad-2025-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -20 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (74.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/001fe7c8-3045-4e17-a794-c38dccfd2822/tool-results/bt5mqwyix.txt

Preview (first 2KB):
schema_version: 3
id: adams-2017-01
datasets:
- archive: physionet
  id: tappy
  version: 1.0.0
  doi: 10.13026/c2k08d
  relation: primary
paper: doi:10.1371/journal.pone.0188226
date: 2026-12-03
entry: adams-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/adams-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: adams-2017-01
3	datasets:
4	- archive: physionet
5	  id: tappy
6	  version: 1.0.0
7	  doi: 10.13026/c2k08d
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0188226
10	date: 2026-12-03
11	entry: adams-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 677 more lines not kept]
```

**Agent calls Bash**

```bash
for f in allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 amjad-2025-01 amjad-2025-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
=== allen-2026-01
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/adams-2017/author-report.md; echo =====; grep -n -i -B2 -A8 '"tappy"' targets/dandisets.json | head -40
```

```
I've finished steps 1 to 6 for adams-2017. The entry checks and runs cleanly, and the handover package is built in `executed/adams-2017/handover/`. I ran the entry's checks and runs but did not verify the outcomes myself, and nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| table3-all-participants | reproduced |
| table3-analysis-subset | reproduced, rests on an assumption |
| table7-fig6-group-a | not reproduced (best: 83% accuracy, AUC 0.90, against 100%) |
| fig7-group-a-probabilities | reproduced, but depends on the seed |
| latency-better-than-hold | not reproduced |
| ensemble-better-than-single-models | not reproduced |
| lda-improves-accuracy | not reproduced |
| weight-1-2-optimal | not reproduced |
| individual-features-unreliable | not reproduced (rests on an assumption) |
| group-b-subset | not reproduced (21 or 14 PD, against 12) |
| table8-fig8-group-b | not reproduced (accuracy at most 76%, AUC at most 0.69) |
| fig9-group-b-probabilities | reproduced |
| table9-better-than-clinicians | not reproduced |
| under-400-words-sufficient | not reproduced (rests on an assumption) |
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'tappy' targets/*.json | head; for f in author-revise-1-report author-revise-2-report claims-report claims-check-report verifier-1-report verifier-2-report; do echo "===== $f"; wc -w transcripts/adams-2017/$f.md; done; git log --format='%h %ad %s' --date=iso -- transcripts/adams-2017 | head
```

```
targets/physionet.json:4271:   "id": "tappy",
targets/physionet.json:4272:   "name": "Tappy Keystroke Data",
targets/physionet.json:4273:   "url": "https://physionet.org/content/tappy/1.0.0/",
targets/physionet.json:4288:   "description": "This is the keystroke dataset for the study titled 'High-accuracy detection of early Parkinson's Disease using multiple characteristics of finger movement while typing'. This research report is currently under review for publication by PLOS ONE. The dataset contains keystroke logs collected from over 200 subjects, with and without Parkinson's Disease (PD), as they typed normally on their own computer (without any supervision) over a period of weeks or months (having initially installed a custom keystroke recording app, Tappy). This dataset has been collected and analyzed in order to indicate that the routine interaction with computer keyboards can be used to detect changes in the characteristics of finger movement in the early stages of PD.",
targets/physionet.json:4295:    "url": "https://physionet.org/files/tappy/1.0.0/SHA256SUMS.txt",
===== author-revise-1-report
662 transcripts/adams-2017/author-revise-1-report.md
===== author-revise-2-report
570 transcripts/adams-2017/author-revise-2-report.md
===== claims-report
554 transcripts/adams-2017/claims-report.md
===== claims-check-report
515 transcripts/adams-2017/claims-check-report.md
===== verifier-1-report
1764 transcripts/adams-2017/verifier-1-report.md
===== verifier-2-report
1211 transcripts/adams-2017/verifier-2-report.md
99ea57b 2026-12-03 00:41:42 -0500 Merge main into attempt/adams-2017
```

**Agent**

Quick update: `tappy` has no entry in `targets/dandisets.json`. It is listed in `targets/physionet.json`, so I'll take the `catalystneuro` field from there. Next I'm reading the remaining reports.

**Agent calls Bash**

```bash
sed -n 4265,4310p targets/physionet.json; cd transcripts/adams-2017; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md
```

```
"preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "tappy",
   "name": "Tappy Keystroke Data",
   "url": "https://physionet.org/content/tappy/1.0.0/",
   "doi": "10.13026/c2k08d",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
    "10.13026/c2k08d"
   ],
   "resource_type": "Database",
   "access_policy": "Open",
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,200p tools/readme_row.py | grep -n -i -E 'elsewhere|with_inputs|blocked|\+|header|def ' | head -40; grep -n -E '^  - id:|^- id:|data:' claims/adams-2017.yaml | head -50
```

```
6:elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
7:findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
27:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
30:def lead(record: dict) -> str:
37:    return "| " + ", ".join(cells)
40:def claim_kinds(record: dict) -> dict[str, str]:
48:def row(name: str) -> str:
62:            m = sum(1 for o in mine if kinds.get(o["claim"]) == "with_inputs")
63:            cells.append(f"{n} (+{m})" if m else str(n))
65:    surname, year = re.match(r"^(.+?)-(\d{4})(?:-|$)", paper).groups()
70:            f"| [{surname.capitalize()} et al. {year}](https://doi.org/{doi}) | " + " | ".join(cells)
71:            + f" | [`{entry_dir.name}`](entries/{entry_dir.name}){note} |")
74:def main() -> int:
98:- id: table3-all-participants
122:- id: table3-analysis-subset
160:- id: table7-fig6-group-a
192:- id: fig7-group-a-probabilities
215:- id: latency-better-than-hold
228:- id: ensemble-better-than-single-models
243:- id: lda-improves-accuracy
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,97p claims/adams-2017.yaml; sed -n 1,60p transcripts/adams-2017/verifier-1-report.md; echo ======; sed -n 1,40p transcripts/adams-2017/verifier-2-report.md
```

```
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
# Data the paper used.
# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on
[... 170 more lines not kept]
```

**Agent**

I have everything I need. Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/adams-2017-01.md",
 "content": "# adams-2017, Adams et al. 2017\n\nThree claims reproduced on the dataset and seven not reproduced; the four\nclaims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,\n`with_inputs`) are counted apart, with one reproduced and three not\nreproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),\nis blocked as `metadata_insufficient`. Three outcomes rest on an assumption:\n`table3-analysis-subset`, that a PD participant with an empty Impact field\ncounts as Mild, and `individual-features-unreliable` and\n`under-400-words-sufficient`, on the readings and cleaning used where the\ncriterion fixes only the evaluation scheme. The first verification round\nagreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where\nthe record had not reproduced; the author took it. The second round agreed\nwith all 15, and nothing was proposed after it, so there was no third round.\nIt pins version 1.0.0, the only version. The paper, Adams, \"High-accuracy\ndetection of early Parkinson's Disease using multiple characteristics of\nfinger movement while typing\" (PLoS ONE 12(11):e0188226), computes 27 hold\ntime and latency features from keystrokes that 217 people with and without\nPD logged at home with the Tappy app, passes them through LDA and an\nensemble of eight scikit-learn classifiers, and reports 100% sensitivity,\nspecificity and accuracy (AUC 1.00) on 53 participants with mild PD or none\n(Group A), 92%, 95% and 94% (AUC 0.97) on 50 neuroQWERTY subjects (Group B),\nand better results than clinicians. The claims were written from the version\nof record; the paper has no supplement and publishes no code, and its two\ndisplay equations were lost in extraction, so how Group A was evaluated, the\nform of Eq 2 and the scikit-learn version are among nine details left open.\nThe two Table 3 cohort claims reproduce, the analysis subset of 53 exactly\nunder its assumption. No reading of Table 7 comes within tolerance in any of\n192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and\nonly in schemes where test participants enter the fitting; with\npre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The\nsame biased schemes give median accuracies of 78% to 81% on random features.\nThe latency, ensemble, LDA, weight, single-feature and 400-word claims fail\nunder the every-reading rule, and the single-feature comparison cannot tell\nfeatures apart, as the ensemble is below the 62.3% of calling everyone\nnon-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256\ncombinations, and the clinician and combined abstract claims fail. The two\nWelch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted\nclass, cut from P_PD itself, which gives a large F by construction (118 of\n120 Group A readings on random features); grouped by true status they do\nnot, and the record says the match is not evidence. Round 1 found that\ncircular grouping, that schemes b, c and e-b are biased upward, that the\nGroup B levodopa reading rested on an unmarked assumption, and that the\nno-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480\ngroup fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9\nquestion went to a reader in `questions/adams-2017.yaml`, and a new check of\nthe Group B data found 819 rows in 78 of the 116 files with negative press\ntimes that gave latencies of about 1.4e12 ms; these rows are now dropped, as\nthe dataset's loader does, which changed the Group B results but no outcome.\nRound 2 found sentences the outputs did not support, among them a repeated\nrow count for a participant that no cell printed and that was wrong, which\nwere corrected. The author's session took about 1 h 55 min, and the\nnotebook ran in 17 minutes on 4 CPUs at first, with peak memory 5 GB, and\n23.8 min at the end. Nothing failed.\n\nThe timing columns do not agree with each other as the project page\ndefines them (major): where the previous row is the previous key and less\nthan 790 ms earlier, latency is within 20 ms of the timestamp step in only\n38% of the rows, flight time exceeds latency in 16% of rows, Direction names\na previous hand other than the previous row's in 13%, no latency exceeds 800\nms though the timestamps show longer pauses, and hold times include 14,139\nzeros, 6 negative values (5 near minus one day) and 643 values over 5 s;\nwhich column is right could not be established. 1.9% of the keystroke rows\n(178,486 of 9,316,024, in 93 users) repeat an earlier row of the same user in\nevery field, 80% of rows in user 0EA27ICBLF, and 32 of the 53 participants of\nthe analysis subset have repeats; the finding was rated major and lowered to\nminor in round 2. 10 user files have no keystroke files and 49 users with\nkeystroke files (301,835 keystrokes) have no user file, so their disease\nstatus is unknown. Four PD users have an empty Impact field, which Table 3's\n68 Mild participants count as Mild without saying so, and UPDRS is \"Don't\nknow\" for 209 of the 217 users with keystrokes. The project page calls the\nkeystroke files comma separated where they are tab separated and omits Hand S\nand Direction SS, and 834 of 9,316,858 lines do not parse. The keystroke dates\nstart on 7 June 2016, where the paper gives July 2016. The Group B dataset\nholds no medication records, so the paper's levodopa filter cannot be formed,\nand it gives 21 PD and 40 controls (14 PD in its de-novo set alone) against\nthe paper's 12 and 38. Four questions are put to the paper's author: how\nTable 7 was evaluated, with the form of Eq 2 and the scikit-learn version,\nwhether the keystroke rows were cleaned, whether an empty Impact field\ncounted as Mild, and how levodopa status was known for Group B and which\nsubjects were kept.\n\nThe author's points on the protocol: the claims file's seeds (0, with 0 to 9\nas a variant) conflict with the protocol's, which were used with 0 to 9 as a\nvariant; claims that re-read another claim's run would each get their own\nseed, and the run and seeds of `table7-fig6-group-a` were reused to keep the\ncomparisons paired; two criteria lack the fallback to every reading that\ntheir siblings have, and it was applied to them; data cleaning is not a named\nreading, though the raw hold times wreck the skewness and kurtosis features,\nand it was added and run both ways; the severity guide does not cover rows\nrepeated within a file; it does not say how to treat an outside dataset that\nlacks a variable the criterion reads; and the 2017 scikit-learn releases\ncannot be installed on Python 3.13, so their defaults were set by hand.\n"
}
```

```
File created successfully at: docs/pilot-notes/adams-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/adams-2017-01.md",
 "old_string": "AUC 0.635 in 256\ncombinations, and",
 "new_string": "AUC 0.635 in 256\ncombinations under the claim seed, and"
}
```

```
The file docs/pilot-notes/adams-2017-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/adams-2017-01.md",
 "content": "The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed, as that dataset has no medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those same predictions. The minor claims on latency features, LDA, weighting and short typing samples did not reproduce.\n"
}
```

```
File created successfully at: summaries/adams-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/adams-2017-01.md docs/pilot-notes/adams-2017-01.md; grep -n -i -E 'rather|—' summaries/adams-2017-01.md docs/pilot-notes/adams-2017-01.md; git status --short
```

```
124 summaries/adams-2017-01.md
1134 docs/pilot-notes/adams-2017-01.md
1258 total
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
?? docs/pilot-notes/adams-2017-01.md
?? scripts
?? summaries/adams-2017-01.md
```

**Agent**

Trimming the summary to under 120 words.

**Agent calls Write**

```json
{
 "file_path": "summaries/adams-2017-01.md",
 "content": "The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.\n"
}
```

```
The file summaries/adams-2017-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/adams-2017-01.md
```

```
118 summaries/adams-2017-01.md
```

**Agent**

I wrote the two files: `docs/pilot-notes/adams-2017-01.md` and `summaries/adams-2017-01.md`. Nothing else was changed and nothing is committed. Two things to know. `tappy` is not in `targets/dandisets.json`; I used its entry in `targets/physionet.json`, where `catalystneuro` is empty, so the notes do not open with the CatalystNeuro sentence. Also, the working tree has untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others; the round-1 revision report already mentions them), and they should stay out of the commit.

# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd, `with_inputs`) are counted apart, with one reproduced and three not reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`), is blocked as `metadata_insufficient`. Three outcomes rest on an assumption: `table3-analysis-subset`, that a PD participant with an empty Impact field counts as Mild, and `individual-features-unreliable` and `under-400-words-sufficient`, on the readings and cleaning used where the criterion fixes only the evaluation scheme. The first verification round agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where the record had not reproduced; the author took it. The second round agreed with all 15, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy detection of early Parkinson's Disease using multiple characteristics of finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold time and latency features from keystrokes that 217 people with and without PD logged at home with the Tappy app, passes them through LDA and an ensemble of eight scikit-learn classifiers, and reports 100% sensitivity, specificity and accuracy (AUC 1.00) on 53 participants with mild PD or none (Group A), 92%, 95% and 94% (AUC 0.97) on 50 neuroQWERTY subjects (Group B), and better results than clinicians. The claims were written from the version of record; the paper has no supplement and publishes no code, and its two display equations were lost in extraction, so how Group A was evaluated, the form of Eq 2 and the scikit-learn version are among nine details left open. The two Table 3 cohort claims reproduce, the analysis subset of 53 exactly under its assumption. No reading of Table 7 comes within tolerance in any of 192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and only in schemes where test participants enter the fitting; with pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The same biased schemes give median accuracies of 78% to 81% on random features. The latency, ensemble, LDA, weight, single-feature and 400-word claims fail under the every-reading rule, and the single-feature comparison cannot tell features apart, as the ensemble is below the 62.3% of calling everyone non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256 combinations under the claim seed, and the clinician and combined abstract claims fail. The two Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted class, cut from P_PD itself, which gives a large F by construction (118 of 120 Group A readings on random features); grouped by true status they do not, and the record says the match is not evidence. Round 1 found that circular grouping, that schemes b, c and e-b are biased upward, that the Group B levodopa reading rested on an unmarked assumption, and that the no-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480 group fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9 question went to a reader in `questions/adams-2017.yaml`, and a new check of the Group B data found 819 rows in 78 of the 116 files with negative press times that gave latencies of about 1.4e12 ms; these rows are now dropped, as the dataset's loader does, which changed the Group B results but no outcome. Round 2 found sentences the outputs did not support, among them a repeated row count for a participant that no cell printed and that was wrong, which were corrected. The author's session took about 1 h 55 min, and the notebook ran in 17 minutes on 4 CPUs at first, with peak memory 5 GB, and 23.8 min at the end. Nothing failed.

The timing columns do not agree with each other as the project page defines them (major): where the previous row is the previous key and less than 790 ms earlier, latency is within 20 ms of the timestamp step in only 38% of the rows, flight time exceeds latency in 16% of rows, Direction names a previous hand other than the previous row's in 13%, no latency exceeds 800 ms though the timestamps show longer pauses, and hold times include 14,139 zeros, 6 negative values (5 near minus one day) and 643 values over 5 s; which column is right could not be established. 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of the same user in every field, 80% of rows in user 0EA27ICBLF, and 32 of the 53 participants of the analysis subset have repeats; the finding was rated major and lowered to minor in round 2. 10 user files have no keystroke files and 49 users with keystroke files (301,835 keystrokes) have no user file, so their disease status is unknown. Four PD users have an empty Impact field, which Table 3's 68 Mild participants count as Mild without saying so, and UPDRS is "Don't know" for 209 of the 217 users with keystrokes. The project page calls the keystroke files comma separated where they are tab separated and omits Hand S and Direction SS, and 834 of 9,316,858 lines do not parse. The keystroke dates start on 7 June 2016, where the paper gives July 2016. The Group B dataset holds no medication records, so the paper's levodopa filter cannot be formed, and it gives 21 PD and 40 controls (14 PD in its de-novo set alone) against the paper's 12 and 38. Four questions are put to the paper's author: how Table 7 was evaluated, with the form of Eq 2 and the scikit-learn version, whether the keystroke rows were cleaned, whether an empty Impact field counted as Mild, and how levodopa status was known for Group B and which subjects were kept.

The author's points on the protocol: the claims file's seeds (0, with 0 to 9 as a variant) conflict with the protocol's, which were used with 0 to 9 as a variant; claims that re-read another claim's run would each get their own seed, and the run and seeds of `table7-fig6-group-a` were reused to keep the comparisons paired; two criteria lack the fallback to every reading that their siblings have, and it was applied to them; data cleaning is not a named reading, though the raw hold times wreck the skewness and kurtosis features, and it was added and run both ways; the severity guide does not cover rows repeated within a file; it does not say how to treat an outside dataset that lacks a variable the criterion reads; and the 2017 scikit-learn releases cannot be installed on Python 3.13, so their defaults were set by hand.

---

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

## End of run

16 turns, 2 minutes, $0.86 at API prices, result: success.
