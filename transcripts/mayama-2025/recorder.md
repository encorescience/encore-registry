# mayama-2025 · recorder · run 49054115181

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/mayama-2025/; python tools/readme_row.py mayama-2025; grep -n -A12 '"001611"' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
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
verifier-1.md
verifier-2-report.md
verifier-2.md
| [001611](https://dandiarchive.org/dandiset/001611) | [Mayama et al. 2025](https://doi.org/10.48550/arxiv.2510.04084) | 7 | 0 | 0 | 15 | [`mayama-2025`](entries/mayama-2025) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8129,8150p targets/dandisets.json; head -n 3 README.md | cat; grep -n "| Dandiset\|^| ---" README.md | head -3; cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85070181-f6dc-42e8-8f8c-e61b82db1a4a/tool-results/bphcw8mq5.txt

Preview (first 2KB):
    "electrophysiological approach"
   ],
   "papers": [
    {
     "doi": "10.48550/arxiv.2510.04084",
     "title": "Bridging integrated information theory and the free-energy principle in living neuronal networks",
     "relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": true,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "001616",
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85070181-f6dc-42e8-8f8c-e61b82db1a4a/tool-results/bphcw8mq5.txt | sed -n 25,400p; grep -n "^| Dandiset" README.md
```

```
Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m3 "^| " README.md; cat docs/pilot-notes/alvarez-estevez-2022-01.md; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
# alvarez-estevez-2022, Alvarez-Estevez et al. 2022

Ten claims reproduced, two partially, two not reproduced and seven blocked,
all seven for missing data. One outcome, `kappa-apneas-hypopneas`, rests on an
assumption: that the dataset's "Central hypopnea" events count as hypopneas.
The first verification round agreed with 19 of the 21 outcomes and gave
`icc-trend` and `icc-sleep-indices` as not reproduced where the record had
partially reproduced; the author took both, as each criterion's partial clause
rules out partial when the WASO part fails. The second round agreed with all
21, and nothing was proposed after it, so there was no third round. It pins
version 1.0.0 of the PhysioNet record, the only version; the paper cites none
and deposited its scorings as its own supplement S5, which was not read. The
paper, Alvarez-Estevez and Rijsman (PLOS ONE, 2022), has 12 sleep technicians
score 20 PSGs, 5 for each of sleep staging, leg movements, respiratory events
and EEG arousals, once manually and once semi-automatically, and reports the
time each takes, the inter-scorer Cohen's kappa and the ICCs of the derived
indices. The claims were written from the version of record without its
supplements, and no code was read. The sample claim reproduces, though its
ages and sex come from subject-info.txt, a copy of Table 1's group summaries.
Every kappa claim reproduces, with the paper's medians and interquartile
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "Reproduced\|Blocked\|header" tools/readme_row.py | head; wc -l attempts/mayama-2025-01.yaml claims/mayama-2025.yaml transcripts/mayama-2025/*-report.md
```

```
707 attempts/mayama-2025-01.yaml
   853 claims/mayama-2025.yaml
    46 transcripts/mayama-2025/author-report.md
    32 transcripts/mayama-2025/author-revise-1-report.md
    21 transcripts/mayama-2025/author-revise-2-report.md
    20 transcripts/mayama-2025/claims-check-report.md
    27 transcripts/mayama-2025/claims-report.md
    61 transcripts/mayama-2025/verifier-1-report.md
    71 transcripts/mayama-2025/verifier-2-report.md
  1838 total
```

**Agent calls Bash**

```bash
cat tools/readme_row.py | head -60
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
 "file_path": "attempts/mayama-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: mayama-2025-01
3	datasets:
4	- archive: dandi
5	  id: '001611'
6	  version: 0.260611.0634
7	  doi: 10.48324/dandi.001611/0.260611.0634
8	  relation: primary
9	paper: doi:10.48550/arxiv.2510.04084
10	date: 2026-12-12
11	entry: mayama-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 688 more lines not kept]
```

**Agent calls Bash**

```bash
head -80 claims/mayama-2025.yaml; grep -n "^  - id:\|^- id:\|    data:\|    kind:\|    figure:\|    source:\|  location" claims/mayama-2025.yaml | head -120
```

```
# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
# and the free-energy principle in living neuronal networks", arXiv preprint,
# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
# model). No figure page was opened; no number below is read from a figure.
#
# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;
# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),
# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse
# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py
# (pairwise PhiR, normalisation of the min-cut values, main-complex size, coreness, IQR inside and
# outside the main complex), Fig5.py (correlations, contrasts, regressions of Table S1 and Figs.
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 80,320p claims/mayama-2025.yaml; sed -n 814,853p claims/mayama-2025.yaml
```

```
#       PhiR = I(joint past; joint future) - I(X) - I(Y) + the minimum of the four single-pair
#       mutual informations, natural logarithm.
#   M6. Complexes (Methods 5.8). Min-cut weight Phi_mc of a vertex set; complexes and main
#       complexes as defined there, found with HPC.m; per session and tau the largest Phi_mc of the
#       main complexes, divided by the number of edges n(n - 1)/2 (n preferring electrodes); the
#       session's Phi_mc is the maximum over tau; main-complex size (vertices in that main complex
#       over n) and coreness (coreness.m, divided by n(n - 1)/2) at that tau. Open detail C. The
#       script feeding HPC.m is not published; PhiR can be negative in principle and a min cut needs
#       non-negative weights. Readings (a) PhiR as computed, (b) negative PhiR set to 0. Both are run
#       where the graph has negative weights.
#   M7. Change across sessions (utils.plot_session_transitions). Curves are the mean over the 27
#       experiments of the change from session 1; the "final session" test is a two-sided Wilcoxon
#       signed-rank test of session 100 against session 1 over the 27 experiments.
#   M8. Meta-analysis (Methods 5.10, utils.forest_plot). Per experiment a Spearman rho over the 100
#       sessions; Fisher z with variance (1 + rho^2/2)/(n - 3), n = 100; DerSimonian-Laird tau^2;
#       random-effects pooled z, two-sided Z-test, back-transformed with tanh; Q and I^2 as in
#       utils.forest_plot. Regression coefficients are pooled the same way with their squared
#       standard errors (utils.forest_plot_beta).
#   M9. Regressions (Methods 5.9, Fig5.py). Within each experiment, OLS with intercept of the
#       z-scored session Phi_mc on z-scored Bayesian surprise and/or accuracy, with or without the
[... 261 more lines not kept]
```

**Agent**

Now the reports.

**Agent calls Bash**

```bash
cd transcripts/mayama-2025; for f in author-report.md claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-report.md
I've finished the author steps 1 to 5, and the entry passes `check` and a clean `run`. The notebook ran in 736 s (12.3 min), so the analysis is done and nothing was cut short for time. The handover is built in `executed/mayama-2025/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key number |
|---|---|---|
| sourcedata-link (with inputs) | reproduced | 27 of 27 experiments equal the paper's Source Data in 100 of 100 sessions, under the code's preferring rule |
| fig2b-psth-peak | reproduced | late maxima at 96 and 112 ms (all electrodes; the curve is identical to the Source Data) |
| preferring-electrode-counts | reproduced | 352.0 / 353.1 / 287.7 |
| fig2c-kld-increase | reproduced | n = 7,613, p = 2.66e-144 |
| fig2d-s1-selective-growth | reproduced | p = 0.00247 |
| fig3bcd-vfe-down-bs-acc-up | reproduced | p = 0.0014 / 0.0006 / 1.5e-08 |
| fig3e-source-specific-surprise | reproduced | k = 1,712 and 1,487 |
| fig3fg-iqr-tracks-surprise | reproduced | pooled rho 0.777 [0.679, 0.848] |
| 15 Φ_mc / main-complex / coreness claims (Fig. 4, 5, S1–S4, Table S1) | blocked, `too_large` | ΦR alone about 15.2 h; one hierarchical partition about 3.4 h, and 18,900 graphs need one |
| theory-shared-critical-mode (elsewhere, no data) | reproduced | numerical check of the algebra; B/(2A*Φ) goes to 0.993 as λ* goes to 0.998 |
| theory-hill-shaped-eigenvalue (elsewhere, no data) | reproduced | the 1-D example peaks at J = 1 |

## 2. What was found about the dataset
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/mayama-2025; cat verifier-1-report.md verifier-2-report.md
```

```
**A. Outcomes** (25 claims in the claims file)

| Claim | My outcome | Reason |
|---|---|---|
| sourcedata-link | reproduced | Under reading (b) of M2, all 27 pairs are one to one, with experiment number equal to Source Data number. IQR and Bayesian surprise (BS) agree within 1% in 100/100 sessions for all 27; the largest relative error is 3e-5 (cell 22). Under reading (a) only 4/27 agree, so the paper's numbers used the code's rule (b). |
| fig2b-psth-peak | reproduced | The late maxima of (1,0) and (0,1) are at 96 and 112 ms, inside 90–220 ms, under every reading, and each is above the 10–100 ms minimum. The all-electrode curve matches the Source Data curve (r = 1.0, cell 24). |
| preferring-electrode-counts | reproduced | Reading (b), with the electrode-table denominator: 352.0 / 353.1 / 287.7, the same as the paper. That denominator gives the sum of about 993 that the criterion names (cell 26). With units alone, non-preferring is 255.7, outside tolerance. Under reading (a) all three counts fail (470.7 / 489.9 / 0.3). |
| fig2c-kld-increase | reproduced | n = 7,613 electrodes, the same as the paper. Median change +0.0605; Wilcoxon p = 2.66e-144 (paper 2.7e-144). The mean-change curve equals Source Data Fig2c (cell 28). |
| fig2d-s1-selective-growth | reproduced | The s(1) = 1 change is larger in 22 of 27 experiments. p = 0.00125 under (a) and 0.00247 under (b) (paper 2.5e-3). The session-100 means under (b) equal Source Data (cell 30). |
| fig3bcd-vfe-down-bs-acc-up | reproduced | Under both readings, variational free energy (VFE) falls (p = 0.0014 under b), BS rises (p = 6.0e-4) and accuracy rises (p = 1.5e-8). These are the paper's p-values, and accuracy rises more than BS (93.7 against 29.5) (cell 32). |
| fig3e-source-specific-surprise | reproduced (reading b) | Reading (b): k = 1,712 (p = 1.6e-44) and k = 1,487 (p = 1.5e-7), exactly the paper's values, against a chance level of 0.5 as the paper states. Reading (a), which the claims file names as main: the (0
[... 121 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/mayama-2025-01.md",
 "content": "# mayama-2025, Mayama et al. 2025\n\nSeven claims reproduced on the dataset and fifteen blocked, all fifteen as too\nlarge to run; none was partially or not reproduced. The link claim\n`sourcedata-link`, that the dandiset's 27 experiments are the paper's and give\nthe network IQR and Bayesian surprise of its Source Data, is counted apart and\nreproduced, and so are the two theory claims, derivations with no data (`data:\nelsewhere`), each checked numerically. Two outcomes rest on an assumption:\n`fig3e-source-specific-surprise` and `preferring-electrode-counts`, on the\ncode's rule for preferring electrodes (reading (b) of M2), and the second also\non counting the 32 stimulation electrodes as inactive. The first verification\nround agreed with all 25 outcomes; in reply fig3e was marked as resting on an\nassumption and the timing of the blocked claims was measured, not\nextrapolated. The second round agreed with all 25 and asked that\n`preferring-electrode-counts` be marked as resting on an assumption, which it\nnow is. Nothing was proposed after it, so there was no third round. It pins\nversion 0.260611.0634, the only published version; the paper cites none. The\npaper, Mayama, Akita, Shimizu, Takano and Takahashi, \"Bridging integrated\ninformation theory and the free-energy principle in living neuronal networks\"\n(arXiv 2510.04084, read as v2), stimulates dissociated rat cortical cultures\non HD-MEAs with two hidden binary sources over 100 sessions of 256 trials in\neach of 27 experiments, and reports that evoked responses grow selective for\nthe sources, that variational free energy falls while Bayesian surprise and\naccuracy rise, that surprise tracks response diversity, that an\nintegrated-information proxy Phi_mc rises along a hill-shaped course and\ntracks main-complex size, coreness and Bayesian surprise, and, in a\nSupplementary Note, that an Ising model amplifies surprise and Phi by a shared\ncritical mode. The claims were written from the preprint's text without its\nfigures and from the paper's code and Source Data at commit 17fdaeeb; the\nscript that turns spikes into the code's derivatives and the one that runs\ncomplex extraction are not published. Every claim on Figures 2 and 3\nreproduces: 7,613 electrodes with KLD rising from session 1 to 100 (Wilcoxon\np = 2.66e-144), VFE falling (p = 0.0014) while surprise (p = 0.0006) and\naccuracy (p = 1.5e-08) rise, k = 1,712 and 1,487 for source-specific surprise,\nand a pooled rho of 0.777 [0.679, 0.848] for IQR against surprise, the paper's\nvalues. Under the Methods' rule for preferring electrodes, the main reading of\nthe claims file, the (0,1) part of fig3e fails (k = 1,363, p = 0.63) and the\nelectrode counts are 470.7 and 489.9. The fifteen claims on Phi_mc, main\ncomplexes and coreness (Figures 4 and 5, Figures S1 to S4, Table S1) need\npairwise PhiR at 7 scales and a hierarchical min-cut partition for each of\n18,900 graphs, estimated at 254 h of partition and 15.1 h of PhiR on one core,\nat best 67 h on the runner's 4 cores. HPC.m and coreness.m were transcribed\nand, run on every session of the six experiments with fewest preferring\nelectrodes, give the Source Data's Phi_mc within 1% in 600 of 600 sessions,\nthe main-complex size in 599 and the mean coreness in 600; those six do not\ntest claims that pool 27 experiments. Round 1 found that Methods 5.3 do not\ndescribe the rule the paper's numbers use, that the criterion's total of about\n993 counts the stimulation electrodes, that the timing rested on one min cut,\nthat negative PhiR was checked on one graph and that the theory check took\nthe second-order KL expansion as given; in reply the notebook said so, two\nquestions went to a reader in `questions/mayama-2025.yaml`, the partition was\ntranscribed and timed, negative PhiR was counted in sessions 1 and 100 of all\n27 experiments (26 of 54 sessions have some, at most 0.84% of pairs), and the\nexact 8-unit Ising model was enumerated. Round 2 found timing figures from an\nearlier run and sentences the outputs did not support, on the PSTH's\nelectrodes, the clock check and values said to be recomputed exactly, which\nwere corrected. The author's notebook ran in 736 s (12.3 min) at first, and\nthe session took about 52 minutes; after round 1 the main notebook took 32 min\nand the companion 20 min. One development run hit a MemoryError from a wrong\narray shape passed to the KLD function, fixed before the clean run.\n\nThe paper's numbers follow its code's rule for preferring electrodes, which\nalso drops electrodes whose mean response is 0 in any session, a condition\nMethods 5.3 do not state: under the Methods' rule only 4 of 27 experiments\nmatch the Source Data, against 27 of 27 under the code's, and the (0,1) result\nof Figure 3e is lost (p = 0.63). The 287.7 non-preferring or inactive\nelectrodes of Methods 5.3 count the 32 stimulation electrodes, which the\nMethods say were not recorded; the files hold on average 960.9 recorded\nelectrodes, and over these alone the count is 255.7. The membership of the\nmain complex behind Figure 4i comes from an unpublished script, and with the\ntranscribed partition the IQR inside and outside the main complex agrees with\nthe Source Data in only 0 to 22 of 100 sessions per experiment, although\nmain-complex size and mean IQR agree. The trial and spike times are in\nmilliseconds, where the trial table says seconds and NWB defines spike times\nin seconds (minor). The subject age is P0D for cultures from E18 cortex\nrecorded at 8 to 35 days in vitro, which are given only in the subject\ndescription (minor). All 27 experiments, 2,700 sessions and 12 cultures are\nthere, no recording is deposited twice, the six pairs of experiments that\nstarted at the same minute are separate recordings, and the trial table and\nthe spikes share one clock; the archive holds the spikes but none of the\npaper's derivatives. Two questions are put to the paper's authors: whether\nthe code's rule for preferring electrodes is the one intended, and how the\nmain-complex membership was extracted and in which electrode order.\n\nThe author's points on the protocol: it does not say how to handle a claim\nwith no data at all, and the two theory claims were checked numerically as\ntheir criteria allow; it does not say whether the notebook must show the\ntiming behind a `too_large` estimate, and a timing cell was added that all\nfifteen blocked outcomes point to; a claim that no run of any length could\ncompute is not a case of blocked for time, and it was recorded as\n`too_large` with the per-unit timings; and it does not say whether code that\nwas only read, or used only to time a step, belongs under `inputs`, where it\nwas listed with that stated.\n"
}
```

```
File created successfully at: docs/pilot-notes/mayama-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/mayama-2025-01.md",
 "content": "The paper's findings on how the cultures learn held up in this data: responses grew more selective for the stimulated source, free energy fell while Bayesian surprise and accuracy rose, and surprise tracked response diversity. The source-specific surprise result rests on the code's rule for choosing preferring electrodes, which the Methods do not describe; under the Methods' rule it fails. None of the integrated-information findings could be tested, among them the hill-shaped rise of Phi and its link to Bayesian surprise. Computing them was estimated at about 254 hours on one core, far beyond what one run allows, though the pipeline matched the published values on the six smallest experiments.\n"
}
```

```
File created successfully at: summaries/mayama-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/mayama-2025-01.md; grep -c "—\|rather" docs/pilot-notes/mayama-2025-01.md summaries/mayama-2025-01.md; git status --short
```

```
110 summaries/mayama-2025-01.md
docs/pilot-notes/mayama-2025-01.md:0
summaries/mayama-2025-01.md:0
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
?? docs/pilot-notes/mayama-2025-01.md
?? scripts
?? summaries/mayama-2025-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/mayama-2025-01.md",
 "old_string": "on the six smallest experiments.",
 "new_string": "on the six experiments it was run on."
}
```

```
The file summaries/mayama-2025-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files and changed nothing else. The untracked dotfiles and `scripts` at the repository root (`.bashrc`, `.gitconfig`, `.mcp.json` and others) are not from this run, and the author's reports say the same. Check them before the workflow commits.

`docs/pilot-notes/mayama-2025-01.md`:

# mayama-2025, Mayama et al. 2025

Seven claims reproduced on the dataset and fifteen blocked, all fifteen as too large to run; none was partially or not reproduced. The link claim `sourcedata-link`, that the dandiset's 27 experiments are the paper's and give the network IQR and Bayesian surprise of its Source Data, is counted apart and reproduced, and so are the two theory claims, derivations with no data (`data: elsewhere`), each checked numerically. Two outcomes rest on an assumption: `fig3e-source-specific-surprise` and `preferring-electrode-counts`, on the code's rule for preferring electrodes (reading (b) of M2), and the second also on counting the 32 stimulation electrodes as inactive. The first verification round agreed with all 25 outcomes; in reply fig3e was marked as resting on an assumption and the timing of the blocked claims was measured, not extrapolated. The second round agreed with all 25 and asked that `preferring-electrode-counts` be marked as resting on an assumption, which it now is. Nothing was proposed after it, so there was no third round. It pins version 0.260611.0634, the only published version; the paper cites none. The paper, Mayama, Akita, Shimizu, Takano and Takahashi, "Bridging integrated information theory and the free-energy principle in living neuronal networks" (arXiv 2510.04084, read as v2), stimulates dissociated rat cortical cultures on HD-MEAs with two hidden binary sources over 100 sessions of 256 trials in each of 27 experiments, and reports that evoked responses grow selective for the sources, that variational free energy falls while Bayesian surprise and accuracy rise, that surprise tracks response diversity, that an integrated-information proxy Phi_mc rises along a hill-shaped course and tracks main-complex size, coreness and Bayesian surprise, and, in a Supplementary Note, that an Ising model amplifies surprise and Phi by a shared critical mode. The claims were written from the preprint's text without its figures and from the paper's code and Source Data at commit 17fdaeeb; the script that turns spikes into the code's derivatives and the one that runs complex extraction are not published. Every claim on Figures 2 and 3 reproduces: 7,613 electrodes with KLD rising from session 1 to 100 (Wilcoxon p = 2.66e-144), VFE falling (p = 0.0014) while surprise (p = 0.0006) and accuracy (p = 1.5e-08) rise, k = 1,712 and 1,487 for source-specific surprise, and a pooled rho of 0.777 [0.679, 0.848] for IQR against surprise, the paper's values. Under the Methods' rule for preferring electrodes, the main reading of the claims file, the (0,1) part of fig3e fails (k = 1,363, p = 0.63) and the electrode counts are 470.7 and 489.9. The fifteen claims on Phi_mc, main complexes and coreness (Figures 4 and 5, Figures S1 to S4, Table S1) need pairwise PhiR at 7 scales and a hierarchical min-cut partition for each of 18,900 graphs, estimated at 254 h of partition and 15.1 h of PhiR on one core, at best 67 h on the runner's 4 cores. HPC.m and coreness.m were transcribed and, run on every session of the six experiments with fewest preferring electrodes, give the Source Data's Phi_mc within 1% in 600 of 600 sessions, the main-complex size in 599 and the mean coreness in 600; those six do not test claims that pool 27 experiments. Round 1 found that Methods 5.3 do not describe the rule the paper's numbers use, that the criterion's total of about 993 counts the stimulation electrodes, that the timing rested on one min cut, that negative PhiR was checked on one graph and that the theory check took the second-order KL expansion as given; in reply the notebook said so, two questions went to a reader in `questions/mayama-2025.yaml`, the partition was transcribed and timed, negative PhiR was counted in sessions 1 and 100 of all 27 experiments (26 of 54 sessions have some, at most 0.84% of pairs), and the exact 8-unit Ising model was enumerated. Round 2 found timing figures from an earlier run and sentences the outputs did not support, on the PSTH's electrodes, the clock check and values said to be recomputed exactly, which were corrected. The author's notebook ran in 736 s (12.3 min) at first, and the session took about 52 minutes; after round 1 the main notebook took 32 min and the companion 20 min. One development run hit a MemoryError from a wrong array shape passed to the KLD function, fixed before the clean run.

The paper's numbers follow its code's rule for preferring electrodes, which also drops electrodes whose mean response is 0 in any session, a condition Methods 5.3 do not state: under the Methods' rule only 4 of 27 experiments match the Source Data, against 27 of 27 under the code's, and the (0,1) result of Figure 3e is lost (p = 0.63). The 287.7 non-preferring or inactive electrodes of Methods 5.3 count the 32 stimulation electrodes, which the Methods say were not recorded; the files hold on average 960.9 recorded electrodes, and over these alone the count is 255.7. The membership of the main complex behind Figure 4i comes from an unpublished script, and with the transcribed partition the IQR inside and outside the main complex agrees with the Source Data in only 0 to 22 of 100 sessions per experiment, although main-complex size and mean IQR agree. The trial and spike times are in milliseconds, where the trial table says seconds and NWB defines spike times in seconds (minor). The subject age is P0D for cultures from E18 cortex recorded at 8 to 35 days in vitro, which are given only in the subject description (minor). All 27 experiments, 2,700 sessions and 12 cultures are there, no recording is deposited twice, the six pairs of experiments that started at the same minute are separate recordings, and the trial table and the spikes share one clock; the archive holds the spikes but none of the paper's derivatives. Two questions are put to the paper's authors: whether the code's rule for preferring electrodes is the one intended, and how the main-complex membership was extracted and in which electrode order.

The author's points on the protocol: it does not say how to handle a claim with no data at all, and the two theory claims were checked numerically as their criteria allow; it does not say whether the notebook must show the timing behind a `too_large` estimate, and a timing cell was added that all fifteen blocked outcomes point to; a claim that no run of any length could compute is not a case of blocked for time, and it was recorded as `too_large` with the per-unit timings; and it does not say whether code that was only read, or used only to time a step, belongs under `inputs`, where it was listed with that stated.

`summaries/mayama-2025-01.md`:

The paper's findings on how the cultures learn held up in this data: responses grew more selective for the stimulated source, free energy fell while Bayesian surprise and accuracy rose, and surprise tracked response diversity. The source-specific surprise result rests on the code's rule for choosing preferring electrodes, which the Methods do not describe; under the Methods' rule it fails. None of the integrated-information findings could be tested, among them the hill-shaped rise of Phi and its link to Bayesian surprise. Computing them was estimated at about 254 hours on one core, far beyond what one run allows, though the pipeline matched the published values on the six experiments it was run on.

## End of run

16 turns, 1 minutes, $0.91 at API prices, result: success.
