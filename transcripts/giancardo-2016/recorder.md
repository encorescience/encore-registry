# giancardo-2016 · recorder · run 46526844970

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py giancardo-2016; ls transcripts/giancardo-2016/; cat attempts/giancardo-2016-01.yaml claims/giancardo-2016.yaml
```

```
<persisted-output>
Output too large (79.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6232120-f5dd-45cd-aa04-d4ff6bcae683/tool-results/bjiktrh61.txt

Preview (first 2KB):
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
docs/pilot-notes/andreassen-2022-01.md
| [PHYSIONET:nqmitcsxpd](https://physionet.org/content/nqmitcsxpd/1.0.0/) | [Giancardo et al. 2016](https://doi.org/10.1038/srep34468) | 13 | 3 | 1 | 7 | [`giancardo-2016`](entries/giancardo-2016) |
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
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6232120-f5dd-45cd-aa04-d4ff6bcae683/tool-results/bjiktrh61.txt"
}
```

```
1	docs/pilot-notes/allen-2026-01.md
2	docs/pilot-notes/alonso-2020-01.md
3	docs/pilot-notes/amjad-2025-01.md
4	docs/pilot-notes/amjad-2025-02.md
5	docs/pilot-notes/andreassen-2022-01.md
6	| [PHYSIONET:nqmitcsxpd](https://physionet.org/content/nqmitcsxpd/1.0.0/) | [Giancardo et al. 2016](https://doi.org/10.1038/srep34468) | 13 | 3 | 1 | 7 | [`giancardo-2016`](entries/giancardo-2016) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author.md
13	claims-check-report.md
14	claims-check.md
15	claims-report.md
16	claims.md
17	verifier-1-report.md
18	verifier-1.md
19	verifier-2-report.md
20	verifier-2.md
[... 944 more lines not kept]
```

**Agent calls Bash**

```bash
head -n 30 README.md | grep -n '|' | head; cat tools/readme_row.py | head -60
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e6232120-f5dd-45cd-aa04-d4ff6bcae683/tool-results/bjiktrh61.txt",
 "offset": 965
}
```

```
965	    n: 18 early PD and the controls
966	  criterion: As fig2b-denovo-vs-controls, with the 18 early PD subjects as the PD group, and the
967	    control readings (a) all 43 controls, (b) the 13 controls of the Early-PD dataset.
968	- id: fig3-nqi-auc
969	  statement: nQi separates PD from controls on the combined dataset with an AUC of 0.81 (95% CI
970	    0.72 to 0.88), the best of the three motor measures.
971	  source: Results, paragraph 2; Figure 3
972	  quote: nQi showed the best classification performance with an Area under the Receiving
973	    Operating Characteristic Curve (AUC) of 0.81 (0.72–0.88 95% CI, p-value = 0.001)
974	  statistics:
975	  - test: logistic regression with sex, age and years of education (and typing speed) as
976	      covariates
977	    p: 0.001
978	    ci:
979	      level: 0.95
980	      low: 0.72
981	      high: 0.88
982	    n: 42 PD and 43 controls
983	  expected:
984	    quantity: AUC of subject nQi, PD against controls, combined dataset
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in allen-2026-01 alonso-2020-01 amjad-2025-01 amjad-2025-02 andreassen-2022-01; do echo "=== $f"; cat $f.md; done; echo; head -5 knierim-2000-02.md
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
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/giancardo-2016/author-report.md; for f in author-revise-1-report author-revise-2-report claims-check-report claims-report verifier-1-report verifier-2-report; do echo "=== $f"; cat transcripts/giancardo-2016/$f.md | head -c 4000; echo; done; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
import sys
s=json.dumps(d)
" ; grep -n -B3 -A20 nqmitcsxpd targets/dandisets.json | head -50
```

```
cat: transcripts/giancardo-2016/author-report.md: No such file or directory
=== author-revise-1-report
cat: transcripts/giancardo-2016/author-revise-1-report.md: No such file or directory

=== author-revise-2-report
cat: transcripts/giancardo-2016/author-revise-2-report.md: No such file or directory

=== claims-check-report
cat: transcripts/giancardo-2016/claims-check-report.md: No such file or directory

=== claims-report
cat: transcripts/giancardo-2016/claims-report.md: No such file or directory

=== verifier-1-report
cat: transcripts/giancardo-2016/verifier-1-report.md: No such file or directory

=== verifier-2-report
cat: transcripts/giancardo-2016/verifier-2-report.md: No such file or directory

Traceback (most recent call last):
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  T=transcripts/giancardo-2016; wc -c $T/*-report.md; cat $T/author-report.md; grep -n -B3 -A20 nqmitcsxpd targets/dandisets.json | head -50
```

```
5635 transcripts/giancardo-2016/author-report.md
 3607 transcripts/giancardo-2016/author-revise-1-report.md
 2155 transcripts/giancardo-2016/author-revise-2-report.md
 2524 transcripts/giancardo-2016/claims-check-report.md
 3617 transcripts/giancardo-2016/claims-report.md
 8358 transcripts/giancardo-2016/verifier-1-report.md
 4851 transcripts/giancardo-2016/verifier-2-report.md
30747 total
Steps 1 to 5 of the Author section are done and the handover is built. `tools/entry.py all` passes with 0 errors, and the notebook runs from a clean environment in 747 s with a peak of 0.36 GB. I committed nothing.

The entry is in `entries/giancardo-2016/`, the record is `attempts/giancardo-2016-01.yaml`, and the verifier's package is in `executed/giancardo-2016/handover/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig2a-nqi-pd-vs-controls | blocked: data_missing |
| table1-nqi-means | partially_reproduced |
| table1-nqi-covariates-not-significant | blocked: data_missing |
| fig2b-denovo-vs-controls | blocked: data_missing |
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  T=transcripts/giancardo-2016; for f in author-revise-1-report author-revise-2-report claims-report claims-check-report verifier-1-report verifier-2-report; do echo "=== $f"; cat $T/$f.md; done; ls targets; grep -rn -A15 nqmitcsxpd targets | head -40
```

```
=== author-revise-1-report
The round-1 revision is finished. The final `python tools/entry.py all entries/giancardo-2016` run passed with 0 check errors and took 24 minutes. Its numbers match those now in the record, notebook and README. Nothing is committed, as instructed.

**Outcomes changed.** Three claims change, each to the outcome the verifier gave:
- **fig3-aft-auc: blocked → partially reproduced** (AUC 0.833). The AUC half of the criterion was tested and met. Only the adjusted p-value needs the sex, age and education data, which the dataset lacks. The notes now say the AUC is above the paper's whole CI (0.64 to 0.83).
- **fig3-nqi-vs-aft-delong: blocked → not reproduced** (p = 0.33). nQi's AUC is below alternating finger tapping's in all 288 combinations of readings, and the deposited nqScore is below it too.
- **fig3-aft-vs-skt-delong: blocked → reproduced** (p = 0.0020, paper 0.008).

I had blocked the two DeLong tests because they depend on fig3-aft-auc. They use only its tapping scores, which the dataset holds, so the block did not apply. The verifier agreed with the other 21 outcomes, and they stay as they were.

**Outputs the verifier asked for, now in the notebook and record:**
- **Typing speed** (the one covariate the dataset has) is not significant in the nQi plus typing speed model: p = 0.50 with my recomputed nQi, 0.99 with the deposited score. table1-nqi-covariates-not-significant stays blocked, since the other three covariates are missing.
- **fig3-nqi-auc CIs** for all 288 combinations: the DeLong lower bound runs from 0.628 to 0.708 and the upper bound from 0.841 to 0.897. Every interval contains 0.81.
- **Other handling of the 9 subjects without the tapping test:** filling them with the mean or median gives an AUC of 0.811 to 0.815, still above the paper's 0.75. Per-cohort tapping means are printed too. The paper gives no per-cohort values to compare them with.
- **Table 2:** the matching combinations are now counted by how the UPDRS target i
[... 236 more lines not kept]
```

**Agent**

I've read all the sources. The dataset entry is in `targets/physionet.json`, not `dandisets.json`, so I'm checking its `catalystneuro` field there.

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
e=[x for x in items if x.get('id')=='nqmitcsxpd'][0]
print({k:v for k,v in e.items() if k not in ('files',)})"; ls docs/pilot-notes | grep -i physio; grep -l "PhysioNet\|physionet" docs/pilot-notes/*.md | head
```

```
{'id': 'nqmitcsxpd', 'name': 'neuroQWERTY MIT-CSXPD Dataset', 'url': 'https://physionet.org/content/nqmitcsxpd/1.0.0/', 'doi': '10.13026/c2859q', 'published_version': '1.0.0', 'core_doi': '10.13026/g0bd-1m78', 'versions': ['1.0.0'], 'version_dois': ['10.13026/g0bd-1m78', '10.13026/c2859q'], 'resource_type': 'Database', 'access_policy': 'Open', 'dua': None, 'published': '2016-12-20', 'license': 'Open Data Commons Attribution License v1.0', 'description': 'The neuroQWERTY MIT-CSXPD database contains keystroke logs collected from 85 subjects with and without parkinsons disease (PD). This dataset has been collected and analyzed in order to indicate that the routine interaction with computer keyboards can be used to detect motor signs in the early stages of PD.', 'asset_count': 121, 'size_gb': 0.0076, 'data_standards': ['CSV', 'Python', 'ipynb', 'zip'], 'checksums': {'url': 'https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt', 'sha256': '09e1b1b478113cec4b027dfd05694153b0a6bf4d5989b35524f8a8cec2135724'}, 'readme': True, 'code': [], 'species': [], 'approaches': [], 'keywords': ['brain', 'neuroelectric', 'parkinsons'], 'papers': [{'doi': '10.1038/srep34468', 'title': 'Computer keyboard interaction as an indicator of early Parkinson’s disease', 'relation': 'given', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
yang-2026-electrophysiological-01.md
docs/pilot-notes/bhogal-2017-01.md
docs/pilot-notes/novak-2019-01.md
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/giancardo-2016-01.md",
 "content": "# giancardo-2016, Giancardo et al. 2016\n\nThirteen claims reproduced, three partially, one not reproduced and seven\nblocked, all seven for missing data. No outcome rests on an assumption. The\nfirst verification round agreed with 21 of the 24 outcomes and gave\n`fig3-aft-auc` as partially reproduced, `fig3-nqi-vs-aft-delong` as not\nreproduced and `fig3-aft-vs-skt-delong` as reproduced where the record had\nblocked all three; the author took all three, as the two DeLong tests use only\nthe tapping scores, which the dataset holds, and not the adjusted p-value of\n`fig3-aft-auc`. The second round agreed with all 24 and proposed no change, so\nthere was no third round. It pins version 1.0.0, the only published version.\nThe paper, Giancardo, Sanchez-Ferro, Arroyo-Gallego et al., \"Computer keyboard\ninteraction as an indicator of early Parkinson's disease\" (Scientific Reports\n6, 34468), logs the key hold times of 85 subjects in two Madrid cohorts\n(Early-PD, 18 PD and 13 controls; De-novo, 24 drug-naive PD and 30 controls)\nwhile they type for about 14 minutes, and scores 90 s windows with an ensemble\nof 200 linear SVRs trained on UPDRS-III to give nQi, which it reports\nseparates PD from controls with an AUC of 0.81, better than alternating finger\ntapping and single key tapping, and with AUCs of 0.92 and 0.77 when trained on\none cohort and tested on the other. The claims were written from the version\nof record without its supplement and with its display equations lost, and the\npaper links no code, so nQi was recomputed under 288 combinations of the\nclaims file's readings O1 to O6, with the deposited `nqScore` as a variant.\nThe nQi AUC (0.777 under the first listed combination, 0.735 to 0.802 over\nall), the cross-cohort AUCs, the window-level AUC, the Table 2 cut-offs, the\ntapping and UPDRS-III means and the typing duration reproduce. `table1-nqi-means`\nis partial because no combination puts both means in tolerance (control mean\n0.067 to 0.082 against 0.060), and `fig3-nqi-vs-skt-delong` because DeLong's p\nis 0.0089 to 0.099, never below 0.001. `fig3-nqi-vs-aft-delong` is not\nreproduced: nQi has the lower AUC than alternating finger tapping in all 288\ncombinations and with the deposited `nqScore` (z = -0.66, p = 0.51). The\nadjusted group differences of Figure 2, the covariate claim of Table 1 and the\nmatching of Table 3 are blocked; a variant with typing speed as the only\ncovariate gives nQi p = 3.6e-04, and the typing speed part of Table 3 holds.\n`fig3-nqi-auc` is reproduced on its AUC criterion alone, and its statement's\n\"best of the three motor measures\" fails, which round 1 called a misreading by\nthe claims file and which went to a reader in `questions/giancardo-2016.yaml`.\nRound 1 also asked for the typing speed term of the logistic model, the CIs\nover all combinations, the alternating tapping AUC under other handling of the\n9 missing subjects and the Table 2 matches by target scale, all of which were\nadded; round 2 found a sentence on the single key tapping p-value and one in\nthe summary that the outputs did not support, which were corrected. The\nauthor's run took about an hour (18:30 to about 19:31 UTC), and the notebook\nran in 747 s with a peak of 0.36 GB, about 25 minutes for the full entry run\nafter the revisions; nothing failed, and the notebook was re-run once after its\nheader was rewritten so as not to show outcomes to the verifier.\n\nThe dataset holds no sex, age, years of education or disease duration for its\n85 subjects (major); the ground-truth tables have only pID, gt, updrs108,\nafTap, sTap, nqScore, typingSpeed and the file names, so the paper's Table 3\nand all its adjusted tests cannot be repeated, and `fig3-aft-auc` can be tested\nonly for its AUC. The deposited alternating finger tapping scores give a\ncontrol mean of 128.99 (SD 27.85) where Table 1 prints 128.37 (28.85), and an\nAUC of 0.833 on the 76 subjects with the test where the paper reports 0.75\nwith a CI of 0.64 to 0.83 (0.811 to 0.815 with the 9 missing set to the mean\nor median of the others); with these scores alternating finger tapping\nseparates the groups better than the deposited nQi (0.807), the reverse of the\npaper's ranking, and the files cannot show whether the difference lies in the\nscores or in the paper. The deposited `nqScore` gives Table 1's nQi means and\nTable 2's rows exactly, while the recomputed nQi has a Spearman correlation of\n0.68 to 0.85 with it. 819 of 177513 keystroke rows, in 78 of 116 files, have no\npress time, which the deposited loader drops but nothing documents. The\nkeystroke files have no header, and only the loader's code shows that the\ncolumns are key, hold time, release time and press time. By the Unix times in\nthe file names, the two typing tests of 8 of the 31 Early-PD subjects are\noutside the Methods' 7 to 30 days between visits, 3 being 5.0 to 7.0 days and\n5 being 30.0 to 50.0 days apart. In the paper, the Figure 3 legend and Table 1\ngive 42 PD and 43 controls for every measure although 5 PD and 4 controls lack\nalternating finger tapping, and the adjusted p-value of single key tapping is\n0.35 in the Results and 0.035 in Table 1. Questions are put to the paper's\nauthors on how v_de is summarized over a window, how the histogram is\nnormalized, whether the features are standardized before the SVR, what the\nnormalized UPDRS-III target is, and how the two Early-PD sessions are combined\nand which keys and cleaning rules were used.\n\nThe author's points on the protocol: the rule that a claim depending on a\nblocked claim is blocked for the same reason hid that the data reverse the\npaper's ranking of nQi over alternating tapping; a criterion that passes on\nany one of 288 combinations is a weak test; there is no outcome for a criterion\nthat can be decided only in part; one random generator per claim does not fit\nscores that several claims share, and nQi was computed once with the seed of\n`fig3-nqi-auc`; it does not say whether outputs the dataset already holds, here\n`nqScore`, count as a reading, and they were treated as a variant; a notebook\nheader that shows outcomes would pass them to the round-1 verifier, so it lists\nonly which claims are tested or blocked; and the clock check does not apply to\nfiles that each hold a single stream, so hold times and visit spacing were\nchecked instead.\n"
}
```

```
File created successfully at: docs/pilot-notes/giancardo-2016-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/giancardo-2016-01.md",
 "old_string": "nQi has the lower AUC than alternating",
 "new_string": "nQi has a lower AUC than alternating"
}
```

```
The file docs/pilot-notes/giancardo-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/giancardo-2016-01.md",
 "content": "In this dataset the paper's central result holds: the nQi score, recomputed from typing hold times, separates early Parkinson's disease from controls about as well as reported (AUC 0.777 against 0.81), also when trained on one cohort and tested on the other. The claim that nQi beats alternating finger tapping does not hold, because the deposited tapping scores separate the groups better than the paper reports. The group differences adjusted for sex, age and education, and the matching of the groups on these, could not be tested, as the dataset holds none of these variables. The nQi group means and the margin over single key tapping hold only in part, since the paper's exact method could not be recovered; the cut-offs, clinical scores and typing duration reproduce.\n"
}
```

```
File created successfully at: summaries/giancardo-2016-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/giancardo-2016-01.md; grep -c "—\|rather" docs/pilot-notes/giancardo-2016-01.md summaries/giancardo-2016-01.md; git status --short
```

```
127 summaries/giancardo-2016-01.md
docs/pilot-notes/giancardo-2016-01.md:0
summaries/giancardo-2016-01.md:0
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
?? docs/pilot-notes/giancardo-2016-01.md
?? scripts
?? summaries/giancardo-2016-01.md
```

**Agent**

Trimming the summary to under 120 words.

**Agent calls Write**

```json
{
 "file_path": "summaries/giancardo-2016-01.md",
 "content": "In this dataset the paper's central result holds: the nQi score, recomputed from typing hold times, separates early Parkinson's disease from controls about as well as reported (AUC 0.777 against 0.81), also when trained on one cohort and tested on the other. The claim that nQi beats alternating finger tapping does not hold, because the deposited tapping scores separate the groups better than the paper reports. The group differences adjusted for sex, age and education, and the matching of groups on these, could not be tested, as the dataset lacks these variables. The nQi group means and margin over single key tapping hold only in part, as the exact method could not be recovered; cut-offs and clinical scores reproduce.\n"
}
```

```
The file summaries/giancardo-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/giancardo-2016-01.md
```

```
119 summaries/giancardo-2016-01.md
```

**Agent**

I wrote two new files and committed nothing: `docs/pilot-notes/giancardo-2016-01.md` and `summaries/giancardo-2016-01.md`. The summary is 119 words. The task pointed to `targets/dandisets.json`, but this dataset is listed in `targets/physionet.json`. Its `catalystneuro` field there is empty, so the second paragraph does not open with the conversion sentence.

# giancardo-2016, Giancardo et al. 2016

Thirteen claims reproduced, three partially, one not reproduced and seven
blocked, all seven for missing data. No outcome rests on an assumption. The
first verification round agreed with 21 of the 24 outcomes and gave
`fig3-aft-auc` as partially reproduced, `fig3-nqi-vs-aft-delong` as not
reproduced and `fig3-aft-vs-skt-delong` as reproduced where the record had
blocked all three; the author took all three, as the two DeLong tests use only
the tapping scores, which the dataset holds, and not the adjusted p-value of
`fig3-aft-auc`. The second round agreed with all 24 and proposed no change, so
there was no third round. It pins version 1.0.0, the only published version.
The paper, Giancardo, Sanchez-Ferro, Arroyo-Gallego et al., "Computer keyboard
interaction as an indicator of early Parkinson's disease" (Scientific Reports
6, 34468), logs the key hold times of 85 subjects in two Madrid cohorts
(Early-PD, 18 PD and 13 controls; De-novo, 24 drug-naive PD and 30 controls)
while they type for about 14 minutes, and scores 90 s windows with an ensemble
of 200 linear SVRs trained on UPDRS-III to give nQi, which it reports
separates PD from controls with an AUC of 0.81, better than alternating finger
tapping and single key tapping, and with AUCs of 0.92 and 0.77 when trained on
one cohort and tested on the other. The claims were written from the version
of record without its supplement and with its display equations lost, and the
paper links no code, so nQi was recomputed under 288 combinations of the
claims file's readings O1 to O6, with the deposited `nqScore` as a variant.
The nQi AUC (0.777 under the first listed combination, 0.735 to 0.802 over
all), the cross-cohort AUCs, the window-level AUC, the Table 2 cut-offs, the
tapping and UPDRS-III means and the typing duration reproduce. `table1-nqi-means`
is partial because no combination puts both means in tolerance (control mean
0.067 to 0.082 against 0.060), and `fig3-nqi-vs-skt-delong` because DeLong's p
is 0.0089 to 0.099, never below 0.001. `fig3-nqi-vs-aft-delong` is not
reproduced: nQi has a lower AUC than alternating finger tapping in all 288
combinations and with the deposited `nqScore` (z = -0.66, p = 0.51). The
adjusted group differences of Figure 2, the covariate claim of Table 1 and the
matching of Table 3 are blocked; a variant with typing speed as the only
covariate gives nQi p = 3.6e-04, and the typing speed part of Table 3 holds.
`fig3-nqi-auc` is reproduced on its AUC criterion alone, and its statement's
"best of the three motor measures" fails, which round 1 called a misreading by
the claims file and which went to a reader in `questions/giancardo-2016.yaml`.
Round 1 also asked for the typing speed term of the logistic model, the CIs
over all combinations, the alternating tapping AUC under other handling of the
9 missing subjects and the Table 2 matches by target scale, all of which were
added; round 2 found a sentence on the single key tapping p-value and one in
the summary that the outputs did not support, which were corrected. The
author's run took about an hour (18:30 to about 19:31 UTC), and the notebook
ran in 747 s with a peak of 0.36 GB, about 25 minutes for the full entry run
after the revisions; nothing failed, and the notebook was re-run once after its
header was rewritten so as not to show outcomes to the verifier.

The dataset holds no sex, age, years of education or disease duration for its
85 subjects (major); the ground-truth tables have only pID, gt, updrs108,
afTap, sTap, nqScore, typingSpeed and the file names, so the paper's Table 3
and all its adjusted tests cannot be repeated, and `fig3-aft-auc` can be tested
only for its AUC. The deposited alternating finger tapping scores give a
control mean of 128.99 (SD 27.85) where Table 1 prints 128.37 (28.85), and an
AUC of 0.833 on the 76 subjects with the test where the paper reports 0.75
with a CI of 0.64 to 0.83 (0.811 to 0.815 with the 9 missing set to the mean
or median of the others); with these scores alternating finger tapping
separates the groups better than the deposited nQi (0.807), the reverse of the
paper's ranking, and the files cannot show whether the difference lies in the
scores or in the paper. The deposited `nqScore` gives Table 1's nQi means and
Table 2's rows exactly, while the recomputed nQi has a Spearman correlation of
0.68 to 0.85 with it. 819 of 177513 keystroke rows, in 78 of 116 files, have no
press time, which the deposited loader drops but nothing documents. The
keystroke files have no header, and only the loader's code shows that the
columns are key, hold time, release time and press time. By the Unix times in
the file names, the two typing tests of 8 of the 31 Early-PD subjects are
outside the Methods' 7 to 30 days between visits, 3 being 5.0 to 7.0 days and
5 being 30.0 to 50.0 days apart. In the paper, the Figure 3 legend and Table 1
give 42 PD and 43 controls for every measure although 5 PD and 4 controls lack
alternating finger tapping, and the adjusted p-value of single key tapping is
0.35 in the Results and 0.035 in Table 1. Questions are put to the paper's
authors on how v_de is summarized over a window, how the histogram is
normalized, whether the features are standardized before the SVR, what the
normalized UPDRS-III target is, and how the two Early-PD sessions are combined
and which keys and cleaning rules were used.

The author's points on the protocol: the rule that a claim depending on a
blocked claim is blocked for the same reason hid that the data reverse the
paper's ranking of nQi over alternating tapping; a criterion that passes on
any one of 288 combinations is a weak test; there is no outcome for a criterion
that can be decided only in part; one random generator per claim does not fit
scores that several claims share, and nQi was computed once with the seed of
`fig3-nqi-auc`; it does not say whether outputs the dataset already holds, here
`nqScore`, count as a reading, and they were treated as a variant; a notebook
header that shows outcomes would pass them to the round-1 verifier, so it lists
only which claims are tested or blocked; and the clock check does not apply to
files that each hold a single stream, so hold times and visit spacing were
checked instead.

---

In this dataset the paper's central result holds: the nQi score, recomputed from typing hold times, separates early Parkinson's disease from controls about as well as reported (AUC 0.777 against 0.81), also when trained on one cohort and tested on the other. The claim that nQi beats alternating finger tapping does not hold, because the deposited tapping scores separate the groups better than the paper reports. The group differences adjusted for sex, age and education, and the matching of groups on these, could not be tested, as the dataset lacks these variables. The nQi group means and margin over single key tapping hold only in part, as the exact method could not be recovered; cut-offs and clinical scores reproduce.

## End of run

16 turns, 1 minutes, $0.91 at API prices, result: success.
