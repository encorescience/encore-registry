# sqalli-2022 · recorder · run 46537044228

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py sqalli-2022; ls transcripts/sqalli-2022/; ls summaries | head; cat attempts/sqalli-2022-01.yaml; cat claims/sqalli-2022.yaml
```

```
<persisted-output>
Output too large (49.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/335a2c90-f7cf-46a7-9141-7aa31a8bc95e/tool-results/b1ldgz9d3.txt

Preview (first 2KB):
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
docs/pilot-notes/andreassen-2022-01.md
| [PHYSIONET:eye-tracking-ecg](https://physionet.org/content/eye-tracking-ecg/1.0.0/) | [Sqalli et al. 2022](https://doi.org/10.2196/34058) | 1 | 4 | 1 | 3 | [`sqalli-2022`](entries/sqalli-2022) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/335a2c90-f7cf-46a7-9141-7aa31a8bc95e/tool-results/b1ldgz9d3.txt"
}
```

```
1	docs/pilot-notes/allen-2026-01.md
2	docs/pilot-notes/alonso-2020-01.md
3	docs/pilot-notes/amjad-2025-01.md
4	docs/pilot-notes/amjad-2025-02.md
5	docs/pilot-notes/andreassen-2022-01.md
6	| [PHYSIONET:eye-tracking-ecg](https://physionet.org/content/eye-tracking-ecg/1.0.0/) | [Sqalli et al. 2022](https://doi.org/10.2196/34058) | 1 | 4 | 1 | 3 | [`sqalli-2022`](entries/sqalli-2022) |
7	answer-report.md
8	answer.md
9	author-answers-report.md
10	author-answers.md
11	author-report.md
12	author-revise-1-report.md
13	author-revise-1.md
14	author-revise-2-report.md
15	author-revise-2.md
16	author.md
17	claims-check-report.md
18	claims-check.md
19	claims-report.md
20	claims.md
[... 809 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in allen-2026-01 alonso-2020-01 amjad-2025-01 amjad-2025-02 andreassen-2022-01; do echo "== $f"; cat docs/pilot-notes/$f.md; echo "-- summary"; cat summaries/$f.md 2>/dev/null; done; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/335a2c90-f7cf-46a7-9141-7aa31a8bc95e/tool-results/bfi1rxpkr.txt

Preview (first 2KB):
== allen-2026-01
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
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/335a2c90-f7cf-46a7-9141-7aa31a8bc95e/tool-results/bfi1rxpkr.txt"
}
```

```
1	== allen-2026-01
2	# allen-2026, Allen et al. 2026
3	
4	Fifteen claims reproduced on the dataset, one partially, one not reproduced
5	and four blocked, all four for missing data; the ten transcriptomic claims,
6	whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
7	counted apart, with seven reproduced, two partially and one not reproduced.
8	One outcome, `fig4a-pca`, rests on an assumption. The first verification round
9	agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
10	reproduced where the record had not reproduced, and
11	`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
12	where it had reproduced; the author took all three. The second round agreed
13	with all 31, and nothing was proposed after it, so there was no third round. It
14	pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
15	al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
16	drives behavioral plasticity and visual integration under environmental
17	acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
18	8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
19	(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
20	higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^| Dataset\|^| Data" README.md | head -3; python - <<'E'
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
    if 'eye-tracking' in json.dumps(x): print(json.dumps(x,indent=1))
E
cd transcripts/sqalli-2022; wc -w *-report.md; cat author-report.md
```

```
<persisted-output>
Output too large (230.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/335a2c90-f7cf-46a7-9141-7aa31a8bc95e/tool-results/bitv456ni.txt

Preview (first 2KB):
[
 {
  "dandiset": "000003",
  "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
  "published_version": "0.261122.2143",
  "asset_count": 101,
  "size_gb": 1887.65,
  "data_standards": [
   "Neurodata Without Borders (NWB)"
  ],
  "species": [
   "Mus musculus - House mouse"
  ],
  "approaches": [
   "behavioral approach",
   "electrophysiological approach"
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reproduced\|Partially" README.md | head -3; grep -n -i "eye-tracking\|physionet" targets/dandisets.json | head; wc -w transcripts/sqalli-2022/*-report.md
```

```
8563:   "name": "Non-human primate behavioral and eye-tracking data on learning from gains and losses",
  192 transcripts/sqalli-2022/answer-report.md
  566 transcripts/sqalli-2022/author-answers-report.md
  843 transcripts/sqalli-2022/author-report.md
  554 transcripts/sqalli-2022/author-revise-1-report.md
  324 transcripts/sqalli-2022/author-revise-2-report.md
  378 transcripts/sqalli-2022/claims-check-report.md
  575 transcripts/sqalli-2022/claims-report.md
  913 transcripts/sqalli-2022/verifier-1-report.md
  889 transcripts/sqalli-2022/verifier-2-report.md
 5234 total
```

**Agent calls Bash**

```bash
cd  grep -n "outcome\|print\|join" tools/readme_row.py | head -30; cd transcripts/sqalli-2022; for f in author-report author-answers-report answer-report author-revise-1-report verifier-1-report; do echo "=== $f"; cat $f.md; done
```

```
3:    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
37:    return "| " + ", ".join(cells)
59:        for outcome in COLUMNS:
60:            mine = [o for o in record["outcomes"] if o["outcome"] == outcome]
66:    surname = " ".join(w.capitalize() for w in surname.split("-"))
70:            f"| [{surname.capitalize()} et al. {year}](https://doi.org/{doi}) | " + " | ".join(cells)
78:    print(row(args.paper))
=== author-report
Steps 1 to 6 are done for sqalli-2022. The entry passes `python tools/entry.py all` (0 errors, notebook runs in 9 s), and `handover` built the verifier's package with the conclusion and summary cells taken out. I did not verify my own work, and nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| accuracy-by-category | blocked, `data_missing` |
| accuracy-differs-chi-square | blocked, `data_missing` |
| accuracy-by-ecg | blocked, `data_missing` |
| total-fixations-by-category | partially reproduced: all five medians are within tolerance (technicians 2537.5 against 2535), but technicians, not students, are highest |
| total-fixations-kruskal-wallis | not reproduced: p = 0.077; across 8 readings p runs from 0.056 to 0.11, against the paper's .03 |
| fixations-per-lead-by-category | partially reproduced: 4 of 5 within tolerance on the 12 standard leads |
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/readme_row.py | grep -n "COLUMNS" ; grep -n "^COLUMNS" -A3 tools/readme_row.py; cd transcripts/sqalli-2022; for f in verifier-2-report author-revise-2-report claims-report claims-check-report; do echo "=== $f"; cat $f.md; done
```

```
27:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
55:        cells = ["–"] * len(COLUMNS)
59:        for outcome in COLUMNS:
27:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
28-
29-
30-def lead(record: dict) -> str:
=== verifier-2-report
**Verifier report, round 2: sqalli-2022-01**

**1. Outcomes**

The attempt record has nine outcomes. I agree with all nine.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| accuracy-by-category | blocked (data_missing) | yes | Cell 12: no answer or correctness column, and the full text of Table_2_ECG_abnormalities.pdf holds only each ECG's name, abbreviation and definition. |
| accuracy-differs-chi-square | blocked | yes | Depends on the claim above. |
| accuracy-by-ecg | blocked | yes | Same reason. |
| total-fixations-by-category | partially_reproduced | yes | Cell 20: all five medians are within tolerance and consultants are lowest. Technicians, not students, are highest in all 8 readings. |
[... 111 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/sqalli-2022-01.md",
 "content": "# sqalli-2022, Tahri Sqalli et al. 2022\n\nOne claim reproduced, four partially, one not reproduced and three blocked, all\nthree for missing data. One outcome, `total-fixations-kruskal-wallis`, rests on\nan assumption, the mapping of the files' ten groups to the paper's five\ncategories. Both verification rounds agreed with all nine outcomes, so there was\nno third round. It pins version 1.0.0, the only published version; the paper\ncites none. The paper, Tahri Sqalli et al. (2022, JMIR Medical Education), has 63\nparticipants of five levels of expertise (medical students, nurses, technicians,\nfellows and cardiology consultants) interpret 10 ECGs for 30 s each while a\nTobii Pro X2-60 records their gaze, and reports that accuracy rises with\nexpertise, that total fixations differ between categories (Kruskal-Wallis P =\n.03), with consultants lowest and students highest, that technicians revisit\nleads most and consultants least (ANOVA F = 30.56, eta squared 0.36), and that\nconsultants and fellows target specific leads while nurses and technicians scan\nall 12. The claims were written from the version of record without its figures\nor its four Multimedia Appendices, which hold the answer options, the AOI grid,\nthe ECG definitions and the heat maps; the paper links no code. The dataset holds\niMotions summaries per AOI for 63 participants and 10 ECGs, in two AOI layouts,\nwith no gaze samples, fixation sequences or answers, so the three accuracy claims\n(the accuracy by category, its chi-square test and the accuracy per ECG) are\nblocked. Fixations per lead reproduce with each grid lead AOI as a cell (students\n10.82, technicians 11.13, nurses 9.53, fellows 10.62, consultants 5.72). Total\nfixations are partial: all five medians are within tolerance and consultants are\nlowest, but technicians, not students, are highest (by 71.5, Mann-Whitney p =\n0.549). The Kruskal-Wallis test gives H = 8.44, p = 0.077, and no reading of\neight reaches p below 0.05, though moving one participant between nurses and\nstudents does in some cases (5 of 15 nurse moves with the 12 standard leads).\nRevisitations are partial, with technicians highest and consultants lowest in all\n16 readings but the technicians' tolerance of 0.06 never met; the ANOVA is\nsignificant (F = 4.49, eta squared 0.236) in 48 of 56 readings, none with F and\neta squared within tolerance; and the heat-map strategies hold three of four\norderings by the number of leads fixated. One question went to a reader in\n`questions/sqalli-2022.yaml`, whether the per-lead cells are the 12 standard\nleads or every lead AOI of the grid; the reader amended both per-lead criteria\nto accept either, and `fixations-per-lead-by-category` moved from partially\nreproduced to reproduced. Round 1 asked for the ANOVA over visited cells only, a\ntest of the short displays, the spread for the reproducing per-lead reading, the\nfixation filter the PhysioNet page gives, single-participant reassignments for\nthe Kruskal-Wallis test and the text of Table_2_ECG_abnormalities.pdf; all were\nadded, and the Kruskal-Wallis outcome was marked as resting on the group\nmapping. The consultants' median display time is 179.7 s, against 300.8 to 301.3\ns for the others, and shorter viewing explains most of their low totals, not all.\nRound 2 found sentences the outputs did not fully support, on the consultants'\nviewing, the 12-lead ratios, the heat-map differences, a hard-coded gender count\nand the run time, which were corrected. The author's work took about 16 minutes\n(22:08 to 22:24 UTC), and the notebook ran in 9 s at first and about 6 s at the\nend; the first scratch commands failed on a missing pandas and a column name that\nclashed with a pandas method, both fixed.\n\nThe dataset holds no diagnosis chosen by the participants and no answer key\n(major), so the accuracy of interpretation, the first of the paper's three\nhypotheses and its Figure 1, cannot be computed, though the paper says the\nresponses were recorded; the 49 mouse clicks it records are on the ECG AOIs. The\nparticipants' groups differ from the paper's Table 1 (major): the files have ten\nGroup values, including two general doctors and one resident the paper does not\nlist, and give 5 junior and 11 senior students (paper 9 and 10), 15 nurses (paper\n14) and 10 fellows (paper 11), and 52 male and 11 female where the paper gives 51\nand 12, so the paper's five categories cannot be rebuilt exactly. The dataset's\nown documentation disagrees with its files: Table_1_Demographics.pdf gives 5 CCU\nnurses and 4 general nurses where the Group column has 3 CCU Nurse and 6 Nurse,\nand Table_3_Eye_Tracking_Features.pdf lists five Group values where the files\nhave ten. 139 of 630 ECG displays last less than 29 s (the shortest 2.8 s), in 19\nof 63 participants, most of them consultants and fellows, where the documentation\ngives a fixed duration of about 30000 ms. Revisit_F_Revisits and\nRevisit_G_Revisits are documented as the number of revisits but are never 1, so\nthey appear to count visits when there is more than one. Some AOI labels are\nwrong (two II-3 VTach and no II-4, V3-3 NSR where V1-3 is, three labels ending in\n\"copy\"), and age is 0 for 54 of 63 participants. In the paper, the ANOVA's F,\ncritical F and eta squared fit no single design, Cramer V 0.36 with P = .02 does\nnot fit a table of all 630 answers, and the fixation table is cited as both Table\n2 and Table 3. Four questions are put to the paper's authors: where the general\ndoctors and the resident were analysed and how the student counts arise, whether\nthe fixation count per lead is over the 12 standard leads or every grid lead AOI\nand is a mean or a median, which revisit value was used and over which AOIs, and\nthe unit of the ANOVA.\n\nThe author's points on the protocol: a criterion with no partial rule leaves it\nopen whether a near miss is partially or not reproduced, and the general\ndefinition was used; a data column of ambiguous meaning is not covered by the\nstep on method details, and both readings were run; the clock check assumes a\ncontrast between conditions where there are no time series, and AOI times were\nchecked against display times; the choice of group mapping was handled as a\nmethod detail and also recorded as a finding; and it does not say whether viewing\nthe AOI figures counts as downloading data, and scratch copies were kept under\n`$TMPDIR` only.\n"
}
```

```
File created successfully at: docs/pilot-notes/sqalli-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/sqalli-2022-01.md",
 "content": "The eye-tracking findings held in part in this data, and the accuracy findings could not be tested, as the dataset holds no participants' answers and no answer key. Consultants made the fewest fixations and fixations per lead matched the paper, but technicians, not students, made the most, and the difference in total fixations between categories was not significant (p = 0.077), a result that rests on how the files' ten groups map to the paper's five. Technicians revisited leads most and consultants least, with a significant but weaker category effect than reported. Consultants and fellows spread their fixations over fewer leads than technicians, but fellows not fewer than nurses.\n"
}
```

```
File created successfully at: summaries/sqalli-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/sqalli-2022-01.md; grep -c "—\|rather" docs/pilot-notes/sqalli-2022-01.md summaries/sqalli-2022-01.md; git status --short
```

```
109 summaries/sqalli-2022-01.md
docs/pilot-notes/sqalli-2022-01.md:0
summaries/sqalli-2022-01.md:0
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
?? docs/pilot-notes/sqalli-2022-01.md
?? scripts
?? summaries/sqalli-2022-01.md
```

**Agent**

# sqalli-2022, Tahri Sqalli et al. 2022

One claim reproduced, four partially, one not reproduced and three blocked, all
three for missing data. One outcome, `total-fixations-kruskal-wallis`, rests on
an assumption, the mapping of the files' ten groups to the paper's five
categories. Both verification rounds agreed with all nine outcomes, so there was
no third round. It pins version 1.0.0, the only published version; the paper
cites none. The paper, Tahri Sqalli et al. (2022, JMIR Medical Education), has 63
participants of five levels of expertise (medical students, nurses, technicians,
fellows and cardiology consultants) interpret 10 ECGs for 30 s each while a
Tobii Pro X2-60 records their gaze, and reports that accuracy rises with
expertise, that total fixations differ between categories (Kruskal-Wallis P =
.03), with consultants lowest and students highest, that technicians revisit
leads most and consultants least (ANOVA F = 30.56, eta squared 0.36), and that
consultants and fellows target specific leads while nurses and technicians scan
all 12. The claims were written from the version of record without its figures
or its four Multimedia Appendices, which hold the answer options, the AOI grid,
the ECG definitions and the heat maps; the paper links no code. The dataset holds
iMotions summaries per AOI for 63 participants and 10 ECGs, in two AOI layouts,
with no gaze samples, fixation sequences or answers, so the three accuracy claims
(the accuracy by category, its chi-square test and the accuracy per ECG) are
blocked. Fixations per lead reproduce with each grid lead AOI as a cell (students
10.82, technicians 11.13, nurses 9.53, fellows 10.62, consultants 5.72). Total
fixations are partial: all five medians are within tolerance and consultants are
lowest, but technicians, not students, are highest (by 71.5, Mann-Whitney p =
0.549). The Kruskal-Wallis test gives H = 8.44, p = 0.077, and no reading of
eight reaches p below 0.05, though moving one participant between nurses and
students does in some cases (5 of 15 nurse moves with the 12 standard leads).
Revisitations are partial, with technicians highest and consultants lowest in all
16 readings but the technicians' tolerance of 0.06 never met; the ANOVA is
significant (F = 4.49, eta squared 0.236) in 48 of 56 readings, none with F and
eta squared within tolerance; and the heat-map strategies hold three of four
orderings by the number of leads fixated. One question went to a reader in
`questions/sqalli-2022.yaml`, whether the per-lead cells are the 12 standard
leads or every lead AOI of the grid; the reader amended both per-lead criteria
to accept either, and `fixations-per-lead-by-category` moved from partially
reproduced to reproduced. Round 1 asked for the ANOVA over visited cells only, a
test of the short displays, the spread for the reproducing per-lead reading, the
fixation filter the PhysioNet page gives, single-participant reassignments for
the Kruskal-Wallis test and the text of Table_2_ECG_abnormalities.pdf; all were
added, and the Kruskal-Wallis outcome was marked as resting on the group
mapping. The consultants' median display time is 179.7 s, against 300.8 to 301.3
s for the others, and shorter viewing explains most of their low totals, not all.
Round 2 found sentences the outputs did not fully support, on the consultants'
viewing, the 12-lead ratios, the heat-map differences, a hard-coded gender count
and the run time, which were corrected. The author's work took about 16 minutes
(22:08 to 22:24 UTC), and the notebook ran in 9 s at first and about 6 s at the
end; the first scratch commands failed on a missing pandas and a column name that
clashed with a pandas method, both fixed.

The dataset holds no diagnosis chosen by the participants and no answer key
(major), so the accuracy of interpretation, the first of the paper's three
hypotheses and its Figure 1, cannot be computed, though the paper says the
responses were recorded; the 49 mouse clicks it records are on the ECG AOIs. The
participants' groups differ from the paper's Table 1 (major): the files have ten
Group values, including two general doctors and one resident the paper does not
list, and give 5 junior and 11 senior students (paper 9 and 10), 15 nurses (paper
14) and 10 fellows (paper 11), and 52 male and 11 female where the paper gives 51
and 12, so the paper's five categories cannot be rebuilt exactly. The dataset's
own documentation disagrees with its files: Table_1_Demographics.pdf gives 5 CCU
nurses and 4 general nurses where the Group column has 3 CCU Nurse and 6 Nurse,
and Table_3_Eye_Tracking_Features.pdf lists five Group values where the files
have ten. 139 of 630 ECG displays last less than 29 s (the shortest 2.8 s), in 19
of 63 participants, most of them consultants and fellows, where the documentation
gives a fixed duration of about 30000 ms. Revisit_F_Revisits and
Revisit_G_Revisits are documented as the number of revisits but are never 1, so
they appear to count visits when there is more than one. Some AOI labels are
wrong (two II-3 VTach and no II-4, V3-3 NSR where V1-3 is, three labels ending in
"copy"), and age is 0 for 54 of 63 participants. In the paper, the ANOVA's F,
critical F and eta squared fit no single design, Cramer V 0.36 with P = .02 does
not fit a table of all 630 answers, and the fixation table is cited as both Table
2 and Table 3. Four questions are put to the paper's authors: where the general
doctors and the resident were analysed and how the student counts arise, whether
the fixation count per lead is over the 12 standard leads or every grid lead AOI
and is a mean or a median, which revisit value was used and over which AOIs, and
the unit of the ANOVA.

The author's points on the protocol: a criterion with no partial rule leaves it
open whether a near miss is partially or not reproduced, and the general
definition was used; a data column of ambiguous meaning is not covered by the
step on method details, and both readings were run; the clock check assumes a
contrast between conditions where there are no time series, and AOI times were
checked against display times; the choice of group mapping was handled as a
method detail and also recorded as a finding; and it does not say whether viewing
the AOI figures counts as downloading data, and scratch copies were kept under
`$TMPDIR` only.

---

The eye-tracking findings held in part in this data, and the accuracy findings could not be tested, as the dataset holds no participants' answers and no answer key. Consultants made the fewest fixations and fixations per lead matched the paper, but technicians, not students, made the most, and the difference in total fixations between categories was not significant (p = 0.077), a result that rests on how the files' ten groups map to the paper's five. Technicians revisited leads most and consultants least, with a significant but weaker category effect than reported. Consultants and fellows spread their fixations over fewer leads than technicians, but fellows not fewer than nurses.

## End of run

12 turns, 1 minutes, $0.75 at API prices, result: success.
