# zynudheen-2026 · recorder · run 49003513678

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/zynudheen-2026/; python tools/readme_row.py zynudheen-2026; grep -n -A12 '"002133"' targets/dandisets.json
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
| [002133](https://dandiarchive.org/dandiset/002133) | [Zynudheen et al. 2026](https://doi.org/10.3389/fphys.2026.1898182) | 8 | 2 | 2 | 0 | [`zynudheen-2026`](entries/zynudheen-2026) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 10470,10500p targets/dandisets.json; grep -n -m3 '^| Dandiset\|^|---' README.md; grep -n -B2 -m1 'readme_row\|Reproduced' README.md | head; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md; do echo "=== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dadd03b0-5f30-49cc-b662-fdf0f3011e96/tool-results/bw7sq4ahi.txt

Preview (first 2KB):
    "electrophysiological approach"
   ],
   "papers": [
    {
     "doi": "10.3389/fphys.2026.1898182",
     "title": "Form informs function: innervation patterns of projection neurons correspond to response profiles of mushroom body output neurons during olfactory-visual integration",
     "relation": "IsPublishedIn",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  }
 ]
}
=== docs/pilot-notes/adams-2017-01.md
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dadd03b0-5f30-49cc-b662-fdf0f3011e96/tool-results/bw7sq4ahi.txt | sed -n 15,400p; wc -w docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md
```

```
}
=== docs/pilot-notes/adams-2017-01.md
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
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m2 -i 'reproduced' README.md | head -3; cat docs/pilot-notes/alvarez-estevez-2022-01.md; cat attempts/zynudheen-2026-01.yaml
```

```
<persisted-output>
Output too large (46.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dadd03b0-5f30-49cc-b662-fdf0f3011e96/tool-results/bsde039ms.txt

Preview (first 2KB):
21:with the methods available to it. **A "not reproduced" or "partially
22:reproduced" outcome is not a finding that the paper is wrong.** It can come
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
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/zynudheen-2026-01.yaml claims/zynudheen-2026.yaml transcripts/zynudheen-2026/*-report.md; sed -n 1,30p README.md | grep -n '|'
```

```
653 attempts/zynudheen-2026-01.yaml
   413 claims/zynudheen-2026.yaml
    57 transcripts/zynudheen-2026/author-report.md
    24 transcripts/zynudheen-2026/author-revise-1-report.md
    23 transcripts/zynudheen-2026/author-revise-2-report.md
    18 transcripts/zynudheen-2026/claims-check-report.md
    37 transcripts/zynudheen-2026/claims-report.md
    43 transcripts/zynudheen-2026/verifier-1-report.md
    62 transcripts/zynudheen-2026/verifier-2-report.md
  1330 total
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zynudheen-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: zynudheen-2026-01
3	datasets:
4	- archive: dandi
5	  id: "002133"
6	  version: 0.261207.1523
7	  doi: 10.48324/dandi.002133/0.261207.1523
8	  relation: primary
9	paper: doi:10.3389/fphys.2026.1898182
10	date: 2026-12-12
11	entry: zynudheen-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 634 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A3 'Dandiset |\|^| Dandiset' README.md | head -20
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/readme_row.py; grep -n -E '^- id:|^  id:|data:|figure|central|abstract' claims/zynudheen-2026.yaml | head -60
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
[... 84 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zynudheen-2026.yaml"
}
```

```
1	# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
2	# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
3	# correspond to response profiles of mushroom body output neurons during olfactory-visual
4	# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
6	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
9	# text, Methods, figure legends; the article carries a correction note saying the changes do not
10	# touch the scientific content), the text of the publisher's PDF for the displayed equations the
11	# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
12	# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
13	# opened (no renderer was available); no number below is read from a figure.
14	#
15	# Code read. None. The paper links no analysis or model code; its Data availability statement says
16	# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
17	# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
18	# and 2.10), the figure legends or the supplement, and the details they leave open are named in
19	# the criteria.
20	#
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/zynudheen-2026; for f in author-report.md claims-report.md claims-check-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dadd03b0-5f30-49cc-b662-fdf0f3011e96/tool-results/bavxhrumr.txt

Preview (first 2KB):
=== author-report.md
I've done steps 1 to 6 of the Author protocol for `zynudheen-2026`. Seven claims reproduced without resting on an assumption, six depend on a method choice the paper leaves open, and the response categories are not reproduced under any reading. The entry passes `python tools/entry.py all` from a clean environment, and the handover is built in `executed/zynudheen-2026/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Assumed |
|---|---|---|
| methods-units-bees | reproduced (146 units / 45 bees; exactly 140 / 43 in the Table S2 bees) | no |
| supp-table-s2-depth | reproduced (108.3 to 226.1 µm, matches Table S2 bee by bee) | no |
| fig3c-response-categories | not reproduced (31 bimodal units against the paper's 15 to 18; at most 1 of 5 shares within tolerance under any reading) | no |
| methods-compound-responders | partially reproduced (2 of 4 counts) | yes |
| fig4a-bimodal-enhancement-suppression | reproduced | yes |
| fig4b-bimodal-latency | reproduced, with one row per unit (latency averaged over the two stimulus sets) | yes |
| fig5a-unimodal-contrast-counts | partially reproduced (counts 18 / 20 / 26 against 17 / 29 / 24) | yes |
| fig5a-unimodal-both-directions | reproduced | yes |
| fig5b-unimodal-light-latency | reproduced (p = 0.157) | no |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dadd03b0-5f30-49cc-b662-fdf0f3011e96/tool-results/bavxhrumr.txt"
}
```

```
1	=== author-report.md
2	I've done steps 1 to 6 of the Author protocol for `zynudheen-2026`. Seven claims reproduced without resting on an assumption, six depend on a method choice the paper leaves open, and the response categories are not reproduced under any reading. The entry passes `python tools/entry.py all` from a clean environment, and the handover is built in `executed/zynudheen-2026/handover/`. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Assumed |
7	|---|---|---|
8	| methods-units-bees | reproduced (146 units / 45 bees; exactly 140 / 43 in the Table S2 bees) | no |
9	| supp-table-s2-depth | reproduced (108.3 to 226.1 µm, matches Table S2 bee by bee) | no |
10	| fig3c-response-categories | not reproduced (31 bimodal units against the paper's 15 to 18; at most 1 of 5 shares within tolerance under any reading) | no |
11	| methods-compound-responders | partially reproduced (2 of 4 counts) | yes |
12	| fig4a-bimodal-enhancement-suppression | reproduced | yes |
13	| fig4b-bimodal-latency | reproduced, with one row per unit (latency averaged over the two stimulus sets) | yes |
14	| fig5a-unimodal-contrast-counts | partially reproduced (counts 18 / 20 / 26 against 17 / 29 / 24) | yes |
15	| fig5a-unimodal-both-directions | reproduced | yes |
16	| fig5b-unimodal-light-latency | reproduced (p = 0.157) | no |
17	| fig5c-unimodal-odour-latency | reproduced (p = 0.123) | yes |
18	| fig5bc-light-faster | reproduced | no |
19	| fig3a-phasic-responses | not reproduced | yes |
20	| figs2, fig7, fig8 (model, simulated from the paper's equations, `data: elsewhere`) | reproduced; none depend on the seed | no |
[... 252 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/zynudheen-2026-01.md",
 "content": "# zynudheen-2026, Zynudheen et al. 2026\n\nEight claims reproduced on the dataset, two partially, two not reproduced and\nnone blocked; the three model claims, which use no recorded data and were\nsimulated from the paper's printed equations and Table S1 (`data: elsewhere`),\nare counted apart, and all three reproduced. Eight outcomes rest on an\nassumption, most on the kernel the files describe for the authors' script\n(alpha, standard deviation 20*sqrt(2) ms) and on the response test read as a\n5 sigma crossing in 0 to 0.4 s (R(b)), and `figs2-kc-basal-ring-compound` on\n\"only during the compound\" read as \"in the compound condition\". The first\nverification round agreed with all 15 outcomes but raised problems that bore\non them; in reply no outcome changed, and the second round agreed with all 15.\nNothing was proposed after it, so there was no third round. It pins version\n0.261207.1523; the other published version, 0.261207.1508, holds the same\nassets with only the contributor order changed. The paper, Aliyam Veetil\nZynudheen, Nicolaidou, Groh, Dürr, Rössler and Strube-Bloss, \"Form informs\nfunction: innervation patterns of projection neurons correspond to response\nprofiles of mushroom body output neurons during olfactory-visual integration\"\n(Frontiers in Physiology), records 140 units from 43 restrained honeybees with\na tetrode in the ventral vertical lobe of the mushroom body during two lights,\ntwo odours and two light-odour compounds, sorts them into unimodal light,\nunimodal odour, bimodal and non-responsive MBONs, reports enhancement and\nsuppression of compound responses in bimodal and unimodal MBONs, that the\nlight latency dominates the compound latency in bimodal MBONs, and models the\ncircuit with A3d-MBON and A3v-KC inhibition. The claims were written from the\nversion of record and its supplement; no figure could be rendered, the paper\nlinks no code, and the kernel width, the response test, the AUC window and how\nthe two stimulus sets enter the latency tests are left open. The unit and bee\ncounts reproduce (146 included units from 45 bees, and 140 in the 43 bees of\nTable S2), and the depths match Table S2 for all 43 bees. The response\ncategories are not reproduced under any reading: the adopted one gives 24\nunimodal light (17.1%), 37 unimodal odour (26.4%), 31 bimodal (22.1%), 38\nnon-responsive (27.1%) and 10 compound only, every R(b) reading gives 30 or 31\nbimodal units against the paper's 15 to 18, and R(a) leaves 68 to 110 units\nnon-responsive. The compound responders are partial (2 of 4 counts), and so\nthe later claims are tested on 27 bimodal units where the paper has 15.\nEnhancement and suppression in bimodal MBONs reproduce (18.5% of contrasts in\nthe band), as do both directions in unimodal MBONs, the unchanged light and\nodour latencies of unimodal MBONs (p = 0.157 and p = 0.123) and light being\nfaster than odour (median 0.031 s against 0.174 s). The bimodal latency claim\nreproduces only in 4 of 30 combinations of readings, at p = 0.0009 against the\ncriterion's 0.001, and rests on the kernel, R(b) and the own-element\nselection. The unimodal contrast counts are partial (18, 20 and 26 against 17,\n29 and 24), and the phasic claim fails as the tonic share is not higher with\nan odour under the adopted kernel. Round 1 found that the claims file's\nsingle-trial sigma variant had not been run, that R(b) lets chance crossings\nthrough, that the selected groups match none of the paper's sizes, and that\nthe bimodal latency and odour latency outcomes rest on readings; in reply the\nsingle-trial variant was run (118 to 137 of 140 units non-responsive), a\nshifted-onset control showed that chance accounts for about 5 of the 31\nbimodal units, a per-unit table found that in 22 of the 31 the weaker\nmodality's peak is at most 1.5 times the threshold, the either-compound\nselection was added, under which the bimodal latency claim fails (p = 0.0030),\nand the basal ring Kenyon cell's response after the compound's offset was\nshown and became a question. Round 2 found sentences the outputs did not\nsupport, among them that every reading gives 30 or 31 bimodal units and that\nthe stored rates give the same categories, which were corrected. The author's\nsession ran from 13:16 to about 15:30 UTC, of which an hour was lost when\n`tools/entry.py check` hung on a regex that backtracks on a short tuple of\ntwo-digit integers; the notebook ran in 481 s at first, with peak memory 0.45\nGB, and 552 s after the first revision.\n\nThe dataset holds 45 bees and 146 units marked included_in_analysis, where the\npaper analyses 140 units from 43 bees; bee038 (4 included units) and bee039\n(2) are not in Supplementary Table S2, and nothing in the files or the\ndandiset metadata says they are outside the paper's analysis (minor). Every\nsession presented eight stimuli, also green light and geraniol, in 80 trials\nover 83 minutes, where the paper describes six stimuli, 60 trials and about\n70 minutes; the files label the extra stimuli correctly (minor). The Methods\ngive a recording depth of 100 to 200 um, while Table S2 and the files give\n108.3 to 226.1 um, with four bees deeper than 200 um. The rate computed from\nthe spike times matches the authors' stored rates at r = 0.9999, the stored\nrates give nearly the same categories (24, 38, 31, 37 and 10), and no unit was\ndeposited twice. Four questions are put to the paper's authors: how a\nresponse was detected, with the kernel width, the computation of sigma and\nwhether data_analysis_sample.m is the paper's script, over which window the\nAUC was computed, how the two stimulus sets entered the latency tests and the\n70 unimodal contrasts, and whether the model's basal ring Kenyon cell responds\nafter the compound's offset.\n\nThe author's points on the protocol: the checker's long-literal regex\nbacktracks exponentially and needs fixing; the protocol has one rule for\nreadings of an ambiguous number and another for open method details, which\nthe claims file names in one criterion, and \"any reading\" was applied to the\nrows, sets and pairs and adoption as an assumption to the kernel, response\ntest and AUC window; it does not say whether the dataset's own description of\nthe authors' code can supply a method detail, which was used as the basis of\nan assumption; `data: elsewhere` assumes another archive where the model\nclaims have no data, and the paper's equations were listed as an input by its\nDOI; the rule that a mismatch between files and paper is about the data fits\npoorly when the paper omits something, and it was followed; and it covers\nonly indirectly using an outcome such as 70% non-responsive units as evidence\nagainst a reading.\n"
}
```

```
File created successfully at: docs/pilot-notes/zynudheen-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
mkdir -p summaries && cat > summaries/zynudheen-2026-01.md <<'EOF'
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
EOF
wc -w summaries/zynudheen-2026-01.md; ls summaries | head -3; git -C  status --short
```

```
111 summaries/zynudheen-2026-01.md
README.md
adams-2017-01.md
alasfour-2024-01.md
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
?? docs/pilot-notes/zynudheen-2026-01.md
?? scripts
?? summaries/zynudheen-2026-01.md
```

**Agent**

I wrote both files and changed nothing else; nothing is committed. The untracked dotfiles at the repository root were already there before I started.

**docs/pilot-notes/zynudheen-2026-01.md**

# zynudheen-2026, Zynudheen et al. 2026

Eight claims reproduced on the dataset, two partially, two not reproduced and none blocked; the three model claims, which use no recorded data and were simulated from the paper's printed equations and Table S1 (`data: elsewhere`), are counted apart, and all three reproduced. Eight outcomes rest on an assumption, most on the kernel the files describe for the authors' script (alpha, standard deviation 20*sqrt(2) ms) and on the response test read as a 5 sigma crossing in 0 to 0.4 s (R(b)), and `figs2-kc-basal-ring-compound` on "only during the compound" read as "in the compound condition". The first verification round agreed with all 15 outcomes but raised problems that bore on them; in reply no outcome changed, and the second round agreed with all 15. Nothing was proposed after it, so there was no third round. It pins version 0.261207.1523; the other published version, 0.261207.1508, holds the same assets with only the contributor order changed. The paper, Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler and Strube-Bloss, "Form informs function: innervation patterns of projection neurons correspond to response profiles of mushroom body output neurons during olfactory-visual integration" (Frontiers in Physiology), records 140 units from 43 restrained honeybees with a tetrode in the ventral vertical lobe of the mushroom body during two lights, two odours and two light-odour compounds, sorts them into unimodal light, unimodal odour, bimodal and non-responsive MBONs, reports enhancement and suppression of compound responses in bimodal and unimodal MBONs, that the light latency dominates the compound latency in bimodal MBONs, and models the circuit with A3d-MBON and A3v-KC inhibition. The claims were written from the version of record and its supplement; no figure could be rendered, the paper links no code, and the kernel width, the response test, the AUC window and how the two stimulus sets enter the latency tests are left open. The unit and bee counts reproduce (146 included units from 45 bees, and 140 in the 43 bees of Table S2), and the depths match Table S2 for all 43 bees. The response categories are not reproduced under any reading: the adopted one gives 24 unimodal light (17.1%), 37 unimodal odour (26.4%), 31 bimodal (22.1%), 38 non-responsive (27.1%) and 10 compound only, every R(b) reading gives 30 or 31 bimodal units against the paper's 15 to 18, and R(a) leaves 68 to 110 units non-responsive. The compound responders are partial (2 of 4 counts), and so the later claims are tested on 27 bimodal units where the paper has 15. Enhancement and suppression in bimodal MBONs reproduce (18.5% of contrasts in the band), as do both directions in unimodal MBONs, the unchanged light and odour latencies of unimodal MBONs (p = 0.157 and p = 0.123) and light being faster than odour (median 0.031 s against 0.174 s). The bimodal latency claim reproduces only in 4 of 30 combinations of readings, at p = 0.0009 against the criterion's 0.001, and rests on the kernel, R(b) and the own-element selection. The unimodal contrast counts are partial (18, 20 and 26 against 17, 29 and 24), and the phasic claim fails as the tonic share is not higher with an odour under the adopted kernel. Round 1 found that the claims file's single-trial sigma variant had not been run, that R(b) lets chance crossings through, that the selected groups match none of the paper's sizes, and that the bimodal latency and odour latency outcomes rest on readings; in reply the single-trial variant was run (118 to 137 of 140 units non-responsive), a shifted-onset control showed that chance accounts for about 5 of the 31 bimodal units, a per-unit table found that in 22 of the 31 the weaker modality's peak is at most 1.5 times the threshold, the either-compound selection was added, under which the bimodal latency claim fails (p = 0.0030), and the basal ring Kenyon cell's response after the compound's offset was shown and became a question. Round 2 found sentences the outputs did not support, among them that every reading gives 30 or 31 bimodal units and that the stored rates give the same categories, which were corrected. The author's session ran from 13:16 to about 15:30 UTC, of which an hour was lost when `tools/entry.py check` hung on a regex that backtracks on a short tuple of two-digit integers; the notebook ran in 481 s at first, with peak memory 0.45 GB, and 552 s after the first revision.

The dataset holds 45 bees and 146 units marked included_in_analysis, where the paper analyses 140 units from 43 bees; bee038 (4 included units) and bee039 (2) are not in Supplementary Table S2, and nothing in the files or the dandiset metadata says they are outside the paper's analysis (minor). Every session presented eight stimuli, also green light and geraniol, in 80 trials over 83 minutes, where the paper describes six stimuli, 60 trials and about 70 minutes; the files label the extra stimuli correctly (minor). The Methods give a recording depth of 100 to 200 um, while Table S2 and the files give 108.3 to 226.1 um, with four bees deeper than 200 um. The rate computed from the spike times matches the authors' stored rates at r = 0.9999, the stored rates give nearly the same categories (24, 38, 31, 37 and 10), and no unit was deposited twice. Four questions are put to the paper's authors: how a response was detected, with the kernel width, the computation of sigma and whether data_analysis_sample.m is the paper's script, over which window the AUC was computed, how the two stimulus sets entered the latency tests and the 70 unimodal contrasts, and whether the model's basal ring Kenyon cell responds after the compound's offset.

The author's points on the protocol: the checker's long-literal regex backtracks exponentially and needs fixing; the protocol has one rule for readings of an ambiguous number and another for open method details, which the claims file names in one criterion, and "any reading" was applied to the rows, sets and pairs and adoption as an assumption to the kernel, response test and AUC window; it does not say whether the dataset's own description of the authors' code can supply a method detail, which was used as the basis of an assumption; `data: elsewhere` assumes another archive where the model claims have no data, and the paper's equations were listed as an input by its DOI; the rule that a mismatch between files and paper is about the data fits poorly when the paper omits something, and it was followed; and it covers only indirectly using an outcome such as 70% non-responsive units as evidence against a reading.

**summaries/zynudheen-2026-01.md**

Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.

## End of run

14 turns, 1 minutes, $0.85 at API prices, result: success.
