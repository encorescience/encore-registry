# berg-2018 · recorder · run 51850958504

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/l; for f in $(cat $TMPDIR/l); do echo "=== $f"; cat $f; done; ls -la transcripts/berg-2018 summaries | head -50; python tools/readme_row.py berg-2018; wc attempts/berg-2018-01.yaml claims/berg-2018.yaml transcripts/berg-2018/*
```

**Agent calls Bash**

```bash
cat claims/berg-2018.yaml; grep -n -i -B12 -A25 'nf5dr6c' targets/dandisets.json
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aedb5a5c-4f55-47fc-ac63-cdde8168e55b/tool-results/bbxjgluam.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/berg-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: berg-2018-01
3	datasets:
4	- archive: dryad
5	  id: nf5dr6c
6	  version: '3987'
7	  doi: 10.5061/dryad.nf5dr6c
8	  relation: primary
9	paper: doi:10.7554/elife.34963
10	date: '2026-12-25'
11	entry: berg-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1303 more lines not kept]
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aedb5a5c-4f55-47fc-ac63-cdde8168e55b/tool-results/bnzwp5je8.txt

Preview (first 2KB):
# Claims for van den Berg & Ma (2018), "A resource-rational theory of set size effects in human
# visual working memory", eLife 7:e34963, doi:10.7554/eLife.34963, on DRYAD:nf5dr6c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by Europe PMC (PMC6110611, open access JATS flattened to text,
# paper/10.7554-elife.34963.txt), with main text, figure legends, Tables 1 to 4, Materials and
# methods, Appendix 1 and the legend of Figure 2-figure supplement 1. No PDF was supplied, so the
# figures themselves were not seen, and any number printed only inside a figure is not used.
#
# Code: NOT read. The paper links one source, "Matlab code for model fitting and simulations", in
# the same Dryad deposit as the data (one zip file). Opening it would have shown the reader the
# dataset's files, so it was left closed. The details marked OPEN below are open in the text; where
# the deposited code settles one, the author follows the code and cites it (protocol, Reader, step 2).
#
# The data the paper used (Table 1). Nine published delayed-estimation experiments. A subject sees
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/berg-2018/author-report.md"
}
```

```
1	The attempt on berg-2018 is finished and recorded. Of 37 claims, 20 are reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. The entry locks, passes its check with 0 errors, runs from a clean environment, and is handed over. I have not verified my own work or committed anything.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome | Main numbers (paper) |
6	|---|---|---|
7	| theory-resource-falls-with-set-size | reproduced | holds for all 9 parameter sets |
8	| fig2de-example-set-size-effect | reproduced | 10.0, 7.1, 5.1, 3.7 at N = 1, 2, 4, 8 |
9	| fig2bc-e5-errors-widen | reproduced | variance 0.048 to 0.553 |
10	| fig3b-model-accounts-for-set-size | reproduced | by trend; strict s.e.m. overlap only in E3 and E4 |
11	| fig3a-best-and-worst-fits | partial | S10 of E6 worst with 25 or more bins; S4 of E4 never best |
12	| table2-parameters-e1-e7 | partial | 16 of 21 means within tolerance |
13	| aic-power-law | reproduced | 5.57 (5.27) |
14	| aic-fixed-resource | partial | 16.85 (13.9 ± 1.4) |
15	| aic-equal-precision-variants | partial, assumed | 46.05 (43.0); -4.09 (2.0) |
16	| aic-variable-precision-needed | reproduced, assumed | 108.5 (110) |
17	| aic-nonparametric | reproduced | 3.24 (3.49) |
18	| fig3c-resource-estimates-match | reproduced | r = 0.974, median ratio 0.976 |
19	| aic-parameter-free-cost | reproduced | 13.95, 24.25, 19.44 (14.0, 24.4, 19.5) |
20	| fig2s1-excluded-data-sets | reproduced | by trend, in all four sets |
[... 57 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aedb5a5c-4f55-47fc-ac63-cdde8168e55b/tool-results/bbxjgluam.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	=== docs/pilot-notes/adams-2017-01.md
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 563 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p claims/berg-2018.yaml
```

```
#   E6 van den Berg et al. 2012, color (scroll response), N 1 to 8, equal, 13 subjects
#   E7 Bays et al. 2009 in Table 1 (the text discusses it with Bays 2014), orientation, N 2, 4, 8,
#      one cued item three times as likely to be probed as any other, 7 subjects
#   E8 Emrich et al. 2017, color, N 4, unequal, 20 subjects
#   E9 Emrich et al. 2017, color, N 6, unequal, 20 subjects
# That is 67 subjects in E1-E6 and 47 in E7-E9. The paper says its deposit holds the data of E1-E7
# only. E8 and E9 come from Emrich et al. (2017), and the paper names no archive for them. Claims
# that pool E7 with E8 and E9 are marked `with_inputs`; claims on E8 or E9 alone are `elsewhere`.
# Four more data sets of the benchmark set (van den Berg et al. 2014) appear only in Figure
# 2-figure supplement 1.
#
# Methods shared by the criteria, cited there by letter.
#
# [M] The resource-rational model (Equations 10 to 13; Appendix 1). An error follows a Von Mises
#   distribution with mean 0 and concentration kappa, where J = kappa*I1(kappa)/I0(kappa) is the
#   resource (Fisher information), inverted numerically. J varies over trials with a gamma
#   distribution of mean Jbar and variability tau. The behavioral cost is |error|^beta. For each
#   item, Jbar_optimal minimizes p_i * (expected behavioral cost at Jbar, tau) + lambda * Jbar, with
#   alpha fixed at 1. Free parameters are beta, lambda, tau. In E1-E6 p_i = 1/N.
#   Gamma parameter: the text calls tau a "shape parameter" but adds that larger tau means more
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p claims/berg-2018.yaml | cut -c1-400; grep -n -i -B12 -A25 'nf5dr6c' targets/dandisets.json
```

```
comparisons of the rational model with its alternatives.
  source: Table 3 and its legend; Results, Model fits to data from delayed-estimation experiments with
    equal probing probabilities, paragraph 6
  quote: In all comparisons, these differences have opposite signs, which means that the AIC-based
    results are consistent with the cross-validation results
  depends_on:
  - aic-power-law
  - aic-fixed-resource
  - aic-variable-precision-needed
  - aic-nonparametric
  - aic-parameter-free-cost
  - aic-sims-cost
  expected:
  - {quantity: cross-validated log likelihood difference against power law, value: 2.59, tolerance: 0.39}
  - {quantity: cross-validated log likelihood difference against fixed resource, value: 8.4, tolerance: 1.0}
  - {quantity: cross-validated log likelihood difference against unconstrained, value: -1.26, tolerance: 0.49}
  - {quantity: cross-validated log likelihood difference against equal precision, value: 56, tolerance: 4.7}
  - {quantity: cross-validated log likelihood difference against absolute-error cost, value: 7.1, tolerance: 1.4}
  - {quantity: cross-validated log likelihood difference against squared-error cost, value: 12.2, tolerance: 2.0}
  - {quantity: cross-validated log likelihood difference against minus-cosine cost, value: 9.8, tolerance: 1.8}
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/berg-2018; for f in transcripts/berg-2018/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cut -c1-900 $f;; esac; done
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aedb5a5c-4f55-47fc-ac63-cdde8168e55b/tool-results/bssvjz7da.txt

Preview (first 2KB):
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
=== transcripts/berg-2018/author-revise-1-report.md
Round 1 of the revision is done. The entry re-runs cleanly in about 7 minutes, the check gives 0 errors, and the conclusions match the new outputs. Nothing is committed.
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aedb5a5c-4f55-47fc-ac63-cdde8168e55b/tool-results/bssvjz7da.txt"
}
```

```
1	author-report.md
2	author-revise-1-report.md
3	author-revise-1.md
4	author-revise-2-report.md
5	author-revise-2.md
6	author.md
7	claims-check-report.md
8	claims-check.md
9	claims-report.md
10	claims.md
11	verifier-1-report.md
12	verifier-1.md
13	verifier-2-report.md
14	verifier-2.md
15	=== transcripts/berg-2018/author-revise-1-report.md
16	Round 1 of the revision is done. The entry re-runs cleanly in about 7 minutes, the check gives 0 errors, and the conclusions match the new outputs. Nothing is committed.
17	
18	## Outcomes
19	No outcome changed, and the verifier agreed with all 37: 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. For the three claims that need only E8 or E9, the verifier gave the block reason as `data_missing`. I kept `other`, because the entry check refuses `data_missing` when the claims file marks a claim `elsewhere`. The responses in the record say so.
20	
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'nf5dr6c' -r targets | cut -c1-600; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(x):
    if isinstance(x,dict):
        if 'nf5dr6c' in json.dumps({k:v for k,v in x.items() if isinstance(v,str)}).lower(): print(json.dumps(x)[:3000])
        for k,v in x.items():
            if 'nf5dr6c' in str(k).lower(): print(k,json.dumps(v)[:3000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
cat tools/readme_row.py; grep -n '| Dataset\|not in the' README.md | head; cat summaries/README.md summaries/a[dl]*.md summaries/berg-2020-01.md; grep -ln 'Dryad\|DRYAD' docs/pilot-notes/*.md | head -5; git status --short | head
```

```
targets/dryad.json:2916:   "id": "nf5dr6c",
targets/dryad.json:2918:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.nf5dr6c",
targets/dryad.json:2919:   "doi": "10.5061/dryad.nf5dr6c",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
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
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2905,2950p targets/dryad.json; grep -c catalystneuro targets/dryad.json; grep -n -A8 -i "title" claims/berg-2018.yaml | head -5; grep -L "converted by CatalystNeuro" $(grep -l "^.*Dryad" docs/pilot-notes/*.md) | head -5; head -3 docs/pilot-notes/knierim-2000-02.md; cat summaries/a[nr]*.md | head -8
```

```
{
     "doi": "10.1038/s41598-024-70996-1",
     "title": "The importance of including both sexes in preclinical sleep studies and analyses",
     "relation": "primary_article",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "nf5dr6c",
   "name": "A resource-rational theory of set size effects in human visual working memory",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.nf5dr6c",
   "doi": "10.5061/dryad.nf5dr6c",
   "published_version": "3987",
   "version_number": 1,
   "published": "2018-08-16",
   "license": "https://spdx.org/licenses/CC0-1.0.html",
   "asset_count": 1,
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2950,2956p targets/dryad.json
cat > $TMPDIR/n.py <<'E'
import textwrap
paras=["""Nineteen claims reproduced on the dataset, five partially, one not reproduced and two blocked as `methods_underspecified`; the six claims that also use the data of Emrich et al. (2017) for experiments E8 and E9 (`with_inputs`) are counted apart, all blocked for missing data, as are the four on data elsewhere, with `fig2s1-excluded-data-sets`, tested on the public benchmark set on GitHub, reproduced and three on E8 and E9 alone blocked. Two outcomes, `aic-equal-precision-variants` and `aic-variable-precision-needed`, rest on the assumption that the paper's trial likelihood has no floor, as the Methods write it, where the deposited code floors it at 0.001. Both verification rounds agreed with all 37 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 3987, the only version. The paper, van den Berg and Ma, "A resource-rational theory of set size effects in human visual working memory" (eLife 7:e34963), proposes that the resource given to each item in working memory minimizes the sum of an expected behavioral cost and a neural cost, and fits this model to nine published delayed-estimation experiments (E1 to E9). The claims were written from the full text at Europe PMC without the figures, as no PDF was supplied, and the deposited Matlab code was left unread until the attempt. The theory, the simulations of Figures 2 and 5 and most of the model comparisons on the 67 subjects of E1 to E6 reproduce, with fits made in Python in place of Bayesian optimisation in Matlab: the AIC advantage over the power-law model is 5.57 against 5.27 ± 0.70, that of the non-parametric model 3.24 against 3.49 ± 0.93, and the three parameter-free costs lose by 13.95, 24.25 and 19.44 against 14.0, 24.4 and 19.5. Total resource is higher at set size 3 than at 1 and 6 (BF+0 7.38e+03 and 701; the first is about 1400 times smaller than the paper's), and the set size where it peaks (3.52 ± 0.18) and the predicted peak probability (0.358 ± 0.026) are the paper's values. That the model accounts well for the data (`fig3b-model-accounts-for-set-size`, `fig2s1-excluded-data-sets` and `fig4a-e7-model-fit`) holds only on the lenient reading, a positive correlation of fitted and observed means, which the fixed-resource and equal-precision models also meet in E1 to E6; overlap of the s.e.m. ranges at every set size holds for both statistics in E3 and E4 only. The advantage over the fixed-resource model is 16.85 against 13.9 ± 1.4, 16 of the 21 parameter means of Table 2 are within the paper's s.e.m., subject S10 of E6 is the worst fitted but S4 of E4 never the best, and in E7 circular variance fails to fall at one step of probability, from 1/4 to 3/10, so these claims are partial. Without variable precision the rational model beats the power law by 4.09 where the paper has the power law ahead by 2.0 ± 1.7. The causes of the E2 parameters, the larger fixed-resource difference and this opposite sign were not found. With the floor, `aic-equal-precision-variants` would be not reproduced and `aic-variable-precision-needed` (108.50 against 110 ± 10) partially reproduced; the author had run both readings before settling the main one, and the record says so. `fig6-binary-feedback` is not reproduced, as at the legend's lambda of 0.08 no feedback threshold gets any resource, while at the 0.0082 of the deposited script the claim would be reproduced. `aic-sims-cost` is blocked because the cost function of Sims (2015) is cited and not printed, is not in the deposited code, and the publisher's page refused automated access; `table3-cross-validation` depends on it, though its other seven comparisons are all within the paper's s.e.m. Round 1 found that the conclusions did not say how far they rested on the floor and on the lenient reading, and that some fits of the stand-in for the Sims cost had not converged; in reply the caveats were added, the same test was run on four other models and the stand-in was refitted. Round 2 found that the record claimed variants for `fig2s1-excluded-data-sets` that had not been run, and other sentences the outputs did not support; the variants were run, with the same verdicts, and the sentences corrected. The author's work ran from 16:41 to 18:16 UTC, one hour of it lost to a shell command left waiting for input, and the notebook takes about 5 minutes.""",
"""The files of E2 to E6 each hold 15 entries, where the experiments have 8, 12, 6, 13 and 13 subjects: the 23 entries beyond those counts (7, 3, 9, 2 and 2) are exact copies of subjects of E1 or E3, and nothing in the files says so (critical). The first entries, up to the counts of Table 1, are the right ones and match the public benchmark set trial by trial, and the paper's averages did not include the copies. The data of E8 and E9, 40 of the paper's 114 subjects, are not in the deposit (major); the paper says the deposit holds E1 to E7, the code says the other two could not be published for legal reasons, and no public copy was found, so nine claims cannot be tested. The zip does not describe its variables, nor say that errors are in radians or that the orientation errors of E4 and E7 are already doubled to -pi to pi (minor). The deposited code and the paper disagree in four places: the lambda of Figure 6, where the two points typed into `create_fig_6.m` (1.025 and 0.96) are close to those the model gives at 0.0082 (1.015 and 0.949), so the legend is the likely misprint; `create_fig_3A_bottom.m`, which says it plots the best-fitting subject but calls the worst-fitting one; the likelihood floor, which the Methods do not mention and which changes four of the five mean AIC differences of the equal-precision models by 6.4 to 15.2 points; and the starting points of the fits, 25 random points that lie on one line through the parameter space where the Methods describe a coarse grid. In the paper, Table 1 gives Bays et al. (2009) as the source of E7 where the data file names Bays (2014), and the text calls tau a shape parameter where it acts as a scale parameter. Three questions are put to the paper's authors: whether the equal-precision models were fitted with the likelihood floor, which cost function of Sims (2015), parameter ranges and code were used, and whether the 0.08 in the legend of Figure 6 is a misprint of 0.0082.""",
"""The author's points on the protocol: the check forbids `data_missing` for claims marked `elsewhere` even when the data are not public, and `other` was used; it does not say whether code that adds a step the Methods omit is a disagreement or an open detail, and it was treated as a disagreement with both run; the dependency rule blocks the whole of `table3-cross-validation` although seven of its eight parts could be tested, and their results went in the notes; no blocking reason fits an equation in a paper that cannot be accessed, and `methods_underspecified` was used; the check rejects the documented Dryad staging path as a plain string, so it was built from parts; it does not cover a claim that fails only because of a likely misprint in the paper, and `not_reproduced` was kept with the variant shown; and the notebook header stays in the handover, where the verifier sees its statement that the likelihood floor changes two outcomes."""]
open('docs/pilot-notes/berg-2018-01.md','w').write("# berg-2018, van den Berg et al. 2018\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in paras)+"\n")
s="""The paper's main findings on set size held up in this data: resource per item falls with set size, total resource peaks at intermediate set sizes, and the resource-rational model fits slightly better than a power law and clearly better than a fixed resource. That the model accounts well for the errors held only on a lenient test that rival models also pass. Precision rising with probing probability held in part in the one deposited experiment, and the pooled tests, including guessing on rarely probed items, could not be run because two experiments are not public. The simulated U-shaped effect of feedback threshold did not reproduce at the printed parameter, probably a misprint, but appears with the deposited code's value."""
open('summaries/berg-2018-01.md','w').write(s+"\n"); print(len(s.split()))
E
python $TMPDIR/n.py; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/berg-2018-01.md summaries/berg-2018-01.md; tail -c 50 summaries/adams-2017-01.md | xxd | tail -1; git status --short docs summaries; cat docs/pilot-notes/berg-2018-01.md
```

```
],
   "catalystneuro": []
  },
  {
   "id": "v15dv420w",
   "name": "Denervated mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following entorhinal cortex lesion",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.v15dv420w",
120
00000030: 2e0a                                     ..
?? docs/pilot-notes/berg-2018-01.md
?? summaries/berg-2018-01.md
# berg-2018, van den Berg et al. 2018

Nineteen claims reproduced on the dataset, five partially, one not reproduced
and two blocked as `methods_underspecified`; the six claims that also use the
data of Emrich et al. (2017) for experiments E8 and E9 (`with_inputs`) are
counted apart, all blocked for missing data, as are the four on data elsewhere,
with `fig2s1-excluded-data-sets`, tested on the public benchmark set on GitHub,
reproduced and three on E8 and E9 alone blocked. Two outcomes,
`aic-equal-precision-variants` and `aic-variable-precision-needed`, rest on the
[... 92 more lines not kept]
```

**Agent**

The drafts are in place. I'm tightening a few phrases that said slightly more than the records do, and cutting the summary to under 120 words.

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
p=__import__('os').environ['TMPDIR']+'/n.py'
s=open(p).read()
for a,b in [
("that of the non-parametric model 3.24 against 3.49 ± 0.93,","the non-parametric model leads the rational one by 3.24 against 3.49 ± 0.93,"),
("and the set size where it peaks (3.52 ± 0.18)","and with the non-parametric fit the set size where it peaks (3.52 ± 0.18)"),
("which the fixed-resource and equal-precision models also meet in E1 to E6; overlap of the s.e.m. ranges at every set size holds for both statistics in E3 and E4 only.","which the fixed-resource and equal-precision models also meet in E1 to E6; the strict reading, overlap of the s.e.m. ranges at every set size, holds in E1 to E6 for E3 and E4 only, and among the four benchmark sets for the Rademaker et al. data only."),
("subject S10 of E6 is the worst fitted but","subject S10 of E6 is the worst fitted with 25 or more histogram bins but"),
("Round 1 found that the conclusions did not say how far they rested on the floor and on the lenient reading, and that some fits of the stand-in for the Sims cost had not converged;","Round 1 asked that the conclusions carry the caveats on the floor, the lenient reading and the Figure 6 parameter, and found some fits of a stand-in for the Sims cost slightly unconverged;"),
("The simulated U-shaped effect of feedback threshold did not reproduce at the printed parameter, probably a misprint, but appears with the deposited code's value.","The simulated U-shaped effect of feedback threshold did not reproduce at the printed parameter, a likely misprint, but does with the deposited code's value."),
("That the model accounts well for the errors held only on a lenient test that rival models also pass.","Its good account of the errors held only on a lenient test that rival models also pass."),
]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/f.py && python $TMPDIR/n.py; cat docs/pilot-notes/berg-2018-01.md summaries/berg-2018-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/berg-2018-01.md summaries/berg-2018-01.md; git status --short docs summaries attempts claims entries
```

```
118
# berg-2018, van den Berg et al. 2018

Nineteen claims reproduced on the dataset, five partially, one not reproduced
and two blocked as `methods_underspecified`; the six claims that also use the
data of Emrich et al. (2017) for experiments E8 and E9 (`with_inputs`) are
counted apart, all blocked for missing data, as are the four on data elsewhere,
with `fig2s1-excluded-data-sets`, tested on the public benchmark set on GitHub,
reproduced and three on E8 and E9 alone blocked. Two outcomes,
`aic-equal-precision-variants` and `aic-variable-precision-needed`, rest on the
assumption that the paper's trial likelihood has no floor, as the Methods write
it, where the deposited code floors it at 0.001. Both verification rounds
agreed with all 37 outcomes, and nothing was proposed after the second, so
there was no third round. It pins version 3987, the only version. The paper,
van den Berg and Ma, "A resource-rational theory of set size effects in human
visual working memory" (eLife 7:e34963), proposes that the resource given to
each item in working memory minimizes the sum of an expected behavioral cost
and a neural cost, and fits this model to nine published delayed-estimation
experiments (E1 to E9). The claims were written from the full text at Europe
PMC without the figures, as no PDF was supplied, and the deposited Matlab code
[... 87 more lines not kept]
```

**Agent**

# berg-2018, van den Berg et al. 2018

Nineteen claims reproduced on the dataset, five partially, one not reproduced and two blocked as `methods_underspecified`; the six claims that also use the data of Emrich et al. (2017) for experiments E8 and E9 (`with_inputs`) are counted apart, all blocked for missing data, as are the four on data elsewhere, with `fig2s1-excluded-data-sets`, tested on the public benchmark set on GitHub, reproduced and three on E8 and E9 alone blocked. Two outcomes, `aic-equal-precision-variants` and `aic-variable-precision-needed`, rest on the assumption that the paper's trial likelihood has no floor, as the Methods write it, where the deposited code floors it at 0.001. Both verification rounds agreed with all 37 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 3987, the only version. The paper, van den Berg and Ma, "A resource-rational theory of set size effects in human visual working memory" (eLife 7:e34963), proposes that the resource given to each item in working memory minimizes the sum of an expected behavioral cost and a neural cost, and fits this model to nine published delayed-estimation experiments (E1 to E9). The claims were written from the full text at Europe PMC without the figures, as no PDF was supplied, and the deposited Matlab code was left unread until the attempt. The theory, the simulations of Figures 2 and 5 and most of the model comparisons on the 67 subjects of E1 to E6 reproduce, with fits made in Python in place of Bayesian optimisation in Matlab: the AIC advantage over the power-law model is 5.57 against 5.27 ± 0.70, the non-parametric model leads the rational one by 3.24 against 3.49 ± 0.93, and the three parameter-free costs lose by 13.95, 24.25 and 19.44 against 14.0, 24.4 and 19.5. Total resource is higher at set size 3 than at 1 and 6 (BF+0 7.38e+03 and 701; the first is about 1400 times smaller than the paper's), and with the non-parametric fit the set size where it peaks (3.52 ± 0.18) and the predicted peak probability (0.358 ± 0.026) are the paper's values. That the model accounts well for the data (`fig3b-model-accounts-for-set-size`, `fig2s1-excluded-data-sets` and `fig4a-e7-model-fit`) holds only on the lenient reading, a positive correlation of fitted and observed means, which the fixed-resource and equal-precision models also meet in E1 to E6; the strict reading, overlap of the s.e.m. ranges at every set size, holds in E1 to E6 for E3 and E4 only, and among the four benchmark sets for the Rademaker et al. data only. The advantage over the fixed-resource model is 16.85 against 13.9 ± 1.4, 16 of the 21 parameter means of Table 2 are within the paper's s.e.m., subject S10 of E6 is the worst fitted with 25 or more histogram bins but S4 of E4 never the best, and in E7 circular variance fails to fall at one step of probability, from 1/4 to 3/10, so these claims are partial. Without variable precision the rational model beats the power law by 4.09 where the paper has the power law ahead by 2.0 ± 1.7. The causes of the E2 parameters, the larger fixed-resource difference and this opposite sign were not found. With the floor, `aic-equal-precision-variants` would be not reproduced and `aic-variable-precision-needed` (108.50 against 110 ± 10) partially reproduced; the author had run both readings before settling the main one, and the record says so. `fig6-binary-feedback` is not reproduced, as at the legend's lambda of 0.08 no feedback threshold gets any resource, while at the 0.0082 of the deposited script the claim would be reproduced. `aic-sims-cost` is blocked because the cost function of Sims (2015) is cited and not printed, is not in the deposited code, and the publisher's page refused automated access; `table3-cross-validation` depends on it, though its other seven comparisons are all within the paper's s.e.m. Round 1 asked that the conclusions carry the caveats on the floor, the lenient reading and the Figure 6 parameter, and found some fits of a stand-in for the Sims cost slightly unconverged; in reply the caveats were added, the same test was run on four other models and the stand-in was refitted. Round 2 found that the record claimed variants for `fig2s1-excluded-data-sets` that had not been run, and other sentences the outputs did not support; the variants were run, with the same verdicts, and the sentences corrected. The author's work ran from 16:41 to 18:16 UTC, one hour of it lost to a shell command left waiting for input, and the notebook takes about 5 minutes.

The files of E2 to E6 each hold 15 entries, where the experiments have 8, 12, 6, 13 and 13 subjects: the 23 entries beyond those counts (7, 3, 9, 2 and 2) are exact copies of subjects of E1 or E3, and nothing in the files says so (critical). The first entries, up to the counts of Table 1, are the right ones and match the public benchmark set trial by trial, and the paper's averages did not include the copies. The data of E8 and E9, 40 of the paper's 114 subjects, are not in the deposit (major); the paper says the deposit holds E1 to E7, the code says the other two could not be published for legal reasons, and no public copy was found, so nine claims cannot be tested. The zip does not describe its variables, nor say that errors are in radians or that the orientation errors of E4 and E7 are already doubled to -pi to pi (minor). The deposited code and the paper disagree in four places: the lambda of Figure 6, where the two points typed into `create_fig_6.m` (1.025 and 0.96) are close to those the model gives at 0.0082 (1.015 and 0.949), so the legend is the likely misprint; `create_fig_3A_bottom.m`, which says it plots the best-fitting subject but calls the worst-fitting one; the likelihood floor, which the Methods do not mention and which changes four of the five mean AIC differences of the equal-precision models by 6.4 to 15.2 points; and the starting points of the fits, 25 random points that lie on one line through the parameter space where the Methods describe a coarse grid. In the paper, Table 1 gives Bays et al. (2009) as the source of E7 where the data file names Bays (2014), and the text calls tau a shape parameter where it acts as a scale parameter. Three questions are put to the paper's authors: whether the equal-precision models were fitted with the likelihood floor, which cost function of Sims (2015), parameter ranges and code were used, and whether the 0.08 in the legend of Figure 6 is a misprint of 0.0082.

The author's points on the protocol: the check forbids `data_missing` for claims marked `elsewhere` even when the data are not public, and `other` was used; it does not say whether code that adds a step the Methods omit is a disagreement or an open detail, and it was treated as a disagreement with both run; the dependency rule blocks the whole of `table3-cross-validation` although seven of its eight parts could be tested, and their results went in the notes; no blocking reason fits an equation in a paper that cannot be accessed, and `methods_underspecified` was used; the check rejects the documented Dryad staging path as a plain string, so it was built from parts; it does not cover a claim that fails only because of a likely misprint in the paper, and `not_reproduced` was kept with the variant shown; and the notebook header stays in the handover, where the verifier sees its statement that the likelihood floor changes two outcomes.

**Summary (`summaries/berg-2018-01.md`)**

The paper's main findings on set size held up in this data: resource per item falls with set size, total resource peaks at intermediate set sizes, and the resource-rational model fits slightly better than a power law and clearly better than a fixed resource. Its good account of the errors held only on a lenient test that rival models also pass. Precision rising with probing probability held in part in the one deposited experiment, and the pooled tests, including guessing on rarely probed items, could not be run because two experiments are not public. The simulated U-shaped effect of feedback threshold did not reproduce at the printed parameter, a likely misprint, but does with the deposited code's value.

(Not part of either file: `targets/dandisets.json` has no entry for this dataset. I read its entry in `targets/dryad.json`, where `catalystneuro` is empty, so the notes carry no conversion sentence.)

## End of run

14 turns, 1 minutes, $1.24 at API prices, result: success.
