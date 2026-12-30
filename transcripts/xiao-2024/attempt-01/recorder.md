# xiao-2024 · recorder · run 48545374790

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py xiao-2024; ls transcripts/xiao-2024/; wc -c attempts/xiao-2024-01.yaml claims/xiao-2024.yaml transcripts/xiao-2024/*
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [000628](https://dandiarchive.org/dandiset/000628) | [Xiao et al. 2024](https://doi.org/10.1038/s41593-024-01631-5) | 8 | 2 | 3 | 3 (+12) | [`xiao-2024`](entries/xiao-2024) |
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
for f in docs/pilot-notes/adams-2017-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md; do echo "=== $f"; cat $f; done; head -n 30 README.md | grep -n '|' | head; ls summaries | head; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff7d4942-4cda-452b-b9a0-1bf3f8b85f30/tool-results/b5ci1yni2.txt

Preview (first 2KB):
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
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/xiao-2024; for f in author-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff7d4942-4cda-452b-b9a0-1bf3f8b85f30/tool-results/bh0sxvjys.txt

Preview (first 2KB):
=== author-report.md
I finished steps 1 to 6 of the Author protocol and ran `handover`. Of the 29 claims, 13 were tested and 16 are blocked. The entry passes `check`, and a clean `all` run passed: the notebook took 28 minutes, with 1.5 GB peak memory per worker. The quote checker found 0 problems in the claims file. I verified nothing myself, as the protocol asks, and committed nothing.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| code-db-link (link claim I added) | reproduced | 679/679 sessions matched; 98.8% of the code's visually selective units are also selected here |
| dataset-scale | reproduced | 679 sessions, 13 monkeys, 883.4 h, 4.56 M fixations during presentations |
| areas-per-monkey | not reproduced | CIT 9 and AIT 8 monkeys, paper says 8 and 7; V4, V1, V2 and PIT match |
| presentation-design | reproduced | 418 sessions with 1.5-s presentations, 487 with 16×16 dva images |
| fig1cde-eye-movements | reproduced | fixation 275.8±48.5 ms, saccade 49.7±4.7 ms, 5.42±0.93 dva |
| fig1g-fr-follows-presentation | partially reproduced | rates rise after onset in all 6 areas, but the full criterion holds in only 2 |
| fig3b-visually-selective | reproduced | 26,261/63,734 (41.2%); with the code's unit rule 27,024/66,745 |
| fig3c-gaze-specific | reproduced | 96.4% higher for return fixations, 66.1% significantly |
| fig3e-example-neuron | reproduced | 0.562 / 0.281 / 0.594 / 0.341 (plain pairs); all within tolerance under all five seeds |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff7d4942-4cda-452b-b9a0-1bf3f8b85f30/tool-results/b5ci1yni2.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 483 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff7d4942-4cda-452b-b9a0-1bf3f8b85f30/tool-results/bh0sxvjys.txt"
}
```

```
1	=== author-report.md
2	I finished steps 1 to 6 of the Author protocol and ran `handover`. Of the 29 claims, 13 were tested and 16 are blocked. The entry passes `check`, and a clean `all` run passed: the notebook took 28 minutes, with 1.5 GB peak memory per worker. The quote checker found 0 problems in the claims file. I verified nothing myself, as the protocol asks, and committed nothing.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Key numbers |
7	|---|---|---|
8	| code-db-link (link claim I added) | reproduced | 679/679 sessions matched; 98.8% of the code's visually selective units are also selected here |
9	| dataset-scale | reproduced | 679 sessions, 13 monkeys, 883.4 h, 4.56 M fixations during presentations |
10	| areas-per-monkey | not reproduced | CIT 9 and AIT 8 monkeys, paper says 8 and 7; V4, V1, V2 and PIT match |
11	| presentation-design | reproduced | 418 sessions with 1.5-s presentations, 487 with 16×16 dva images |
12	| fig1cde-eye-movements | reproduced | fixation 275.8±48.5 ms, saccade 49.7±4.7 ms, 5.42±0.93 dva |
13	| fig1g-fr-follows-presentation | partially reproduced | rates rise after onset in all 6 areas, but the full criterion holds in only 2 |
14	| fig3b-visually-selective | reproduced | 26,261/63,734 (41.2%); with the code's unit rule 27,024/66,745 |
15	| fig3c-gaze-specific | reproduced | 96.4% higher for return fixations, 66.1% significantly |
16	| fig3e-example-neuron | reproduced | 0.562 / 0.281 / 0.594 / 0.341 (plain pairs); all within tolerance under all five seeds |
17	| fig3h-gaze-specific-dynamics | reproduced | holds in every area |
18	| ed2a-within-between | reproduced | holds with areas pooled; between-presentation pairs fail in PIT only |
19	| ed2bc-zeroth-vs-nonzeroth | partially reproduced | same-image r is 0.272 against 0.35; the other three values and both tests hold |
20	| fig4a-spatial-precision | partially reproduced | in V1 and PIT the 0.5-dva value is highest, by less than the bootstrap m.a.d. |
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m3 '^| Dandiset\|^|---\|^| DANDI' README.md; sed -n 1,80p tools/readme_row.py; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '000628' in json.dumps(x)[:300]: print(json.dumps(x,indent=1))
"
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
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A25 '000628' targets/dandisets.json | head -60; grep -n -A3 '^| Dandiset\|^| Data' README.md | head
```

```
3734-   "catalystneuro": []
3735-  },
3736-  {
3737:   "dandiset": "000628",
3738-   "name": "Extracellular recording along macaque ventral visual pathway during natural image free viewing",
3739-   "published_version": "0.240501.1912",
3740-   "asset_count": 2037,
3741-   "size_gb": 52.74,
3742-   "data_standards": [
3743-    "Neurodata Without Borders (NWB)"
3744-   ],
3745-   "species": [
3746-    "Macaca mulatta - Rhesus monkey",
3747-    "Macaca nemestrina - Pigtail macaque"
3748-   ],
3749-   "approaches": [
3750-    "behavioral approach"
3751-   ],
3752-   "papers": [
3753-    {
[... 9 more lines not kept]
```

**Agent**

Sources gathered so far: the outcome row is 8 reproduced, 2 partial, 3 not reproduced, 3 blocked (+12), and the dataset was not converted by CatalystNeuro. Now reading the attempt record and claims.

**Agent calls Read**

```json
{
 "file_path": "attempts/xiao-2024-01.yaml"
}
```

```
1	schema_version: 3
2	id: xiao-2024-01
3	datasets:
4	- archive: dandi
5	  id: "000628"
6	  version: 0.240501.1912
7	  doi: 10.48324/dandi.000628/0.240501.1912
8	  relation: primary
9	paper: doi:10.1038/s41593-024-01631-5
10	date: 2026-12-10
11	entry: xiao-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 884 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p claims/xiao-2024.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/xiao-2024.yaml'))
print([k for k in d if k!='claims'])
for c in d['claims']:
    print(c['id'], c.get('data'), c.get('kind'), '|', str(c.get('statement') or c.get('claim'))[:300].replace('\n',' '))
    print('   src:', str(c.get('source') or c.get('where') or '')[:100])
E
```

```
# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
# responses in macaque visual cortex follow eye movements during natural vision",
# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
# result rests on it. No PDF was provided and no figure page was opened; no number below is read
# from a figure.
#
# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per
# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset
# files; they were not opened.
#
[... 99 more lines not kept]
```

**Agent**

Next I write the notes and the summary.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/xiao-2024-01.md",
 "content": "# xiao-2024, Xiao et al. 2024\n\nEight claims reproduced on the dataset, two partially, three not reproduced and\nthree blocked, all three for time (`other`); the twelve claims that also use\noutside inputs (`with_inputs`) are counted apart and are all blocked, the seven\nface-neuron claims for time and the five model claims as `not_runnable`, and\nthe link claim `code-db-link`, which the author added, is reproduced. No\noutcome is marked as resting on an assumption. The first verification round\nagreed with 28 of the 29 outcomes and gave `fig1g-fr-follows-presentation` as\nnot reproduced where the record had partially reproduced; the author took it,\nand in the same revision tested `fig4c-no-integration`, until then blocked for\ntime, which was not reproduced. The second round agreed with all 29, and\nnothing was proposed after it, so there was no third round. It pins version\n0.240501.1912; the paper cites no version, and all five published versions\nhave the same 2,037 assets and byte count. The paper, Xiao, Sharma, Kreiman and\nLivingstone, \"Feature-selective responses in macaque visual cortex follow eye\nmovements during natural vision\" (Nature Neuroscience, 2024), records from V1,\nV2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural images (679\nsessions, 883 h, 4.6 million fixations), and reports that face neurons and\nvisually selective neurons respond to what lies at the current fixation, as\nmeasured by return-fixation self-consistency, with a precision down to 0.25 dva\nand no integration across fixations, that latencies after fixation onset are\nmostly positive with limited evidence for predictive remapping, and that\nimage-computable models built on a ViT predict per-fixation responses and map\nretinotopic RFs with no perisaccadic expansion. The claims were written from\nthe version of record (the open access text from Europe PMC with the Extended\nData legends) without its figures, and the paper's code was read at commit\n8b0c4af, whose `db/` tables are the attempt's outside input. The scale,\npresentation design and eye movement claims reproduce (fixations 275.8 +/- 48.5\nms, saccades 49.7 +/- 4.7 ms and 5.42 +/- 0.93 dva), and so do the\ngaze-specificity results: 26,257 of 63,734 units (41.2%) are visually\nselective, 96.4% of them have higher return than same-image self-consistency\nand 65.7% significantly so, the example neuron's four values hold under all\nfive seeds, and current-return exceeds previous-return self-consistency after\nfixation onset, and the reverse before it, in every area and within and between\npresentations. `ed2bc-zeroth-vs-nonzeroth` is partial, as the same-image r is\n0.276 against 0.35, and r ranges from 0.25 to 0.68 with the minimum pair count\nand the reading of nonzeroth; `fig4a-spatial-precision` is partial, as in V1\nand PIT the value at 0.5 dva is the highest, by less than the bootstrap m.a.d.\n`fig1g-fr-follows-presentation` is not reproduced: rates rise after onset in\nevery area, but the criterion's separate CIs hold only in V2 and PIT, and in V1\nthe rise is not significant (0.018, -0.045 to 0.076) and the rate does not\nreturn to baseline. In `fig4c-no-integration` return, same-image and distant\nself-consistency are ordered in all 30 windows only in V4 and CIT, and the CIs\nare apart in at most 17 of 30 windows; whether the claims file's first-to-last\nreading of the drop fits the paper went to a reader in\n`questions/xiao-2024.yaml`, though the outcome does not depend on it.\n`areas-per-monkey` fails on the code's region table, which gives CIT in 9\nmonkeys and AIT in 8 against 8 and 7. The latency claims and the matched-saccade\ncontrol of `fig5hi-no-individual-feature-prediction` were not run in the time,\nthough the data allow them, and the model claims need ViT-large features whose\ncache the code's README puts at about 200 GB, beyond the runner's 84 GB of free\ndisk, on 4 CPUs without a GPU. Round 1 found that the per-unit tests used 1,000\npermutations where the code uses 10,000, that the reading of nonzeroth\nfixations and the pair counts behind ed2bc were not checked, that the code's\ntime-course reading was not run, that the raster start time and the unit of the\npresentation positions were not checked, and that sessions where no clock check\npassed were kept; in reply the fig3c test moved to 10,000 permutations, the\ncode's reading of nonzeroth was cited and minimum-count variants added, the\ncode's time-course reading was run, and the raster rate became a finding. Round\n2 found sentences the outputs did not support, among them that the unit counts\nmatched the paper (66,745 and 63,734 against 66,260) and the count of fig4c\nunits judged, which were corrected, and asked about Re200908, a large session\nwith no established clock; in reply the sessions without an established clock\nwere scanned over offsets of -10 to 10 s, which gave a new finding, and fig1g,\nfig3h, fig4a and fig4c were run without the 11 sessions, with the same\noutcomes. The author's work ran from about 02:15 to 04:07 UTC, and the notebook\ntook 28 minutes at first, with 1.5 GB peak memory per worker, and 44.7 min at\nthe end. In the first revision the first full run timed out at 60 minutes, and\nthe analysis was made faster and the permutation counts split before the run\nthat passed.\n\nThe raster files have no electrodes table, device, electrode group, array or\nregion, and the descriptions of the rasters and unit names are \"TODO\" (major),\nso the region of each unit, which every per-area analysis needs, comes only from\nthe paper's code. In three sessions of monkey Re (Re200908, Re200911 and\nRe200923; 373 min, 64 units each) neither image onsets nor fixations evoke a\nresponse at any offset from -10 to 10 s, and the files do not show whether the\narrays were unresponsive or the rasters run on another clock than the\nbehaviour. The dandiset names sessions by date and time where the code names\nthem by date with a suffix, and 19 sessions can be matched to the code's names\nonly by assuming the suffixes follow time order. Some fixation positions lie\nthousands of dva from the screen centre: in 22 sessions 877 saccades exceed 100\ndva, up to 15,497 dva. The spike rasters give a rate of 0.001, the row spacing\nin seconds, where NWB's rate is in Hz, so a 0.94-h session read as stored would\nspan 107 years. The presentation positions carry no unit, though their range\n(-11 to 11 in x, -8.5 to 8.5 in y) is consistent with dva, and the images are\nnot in the dandiset but on OSF. In the paper, CIT is reported in eight monkeys\nand AIT in seven, where the code's array table gives nine and eight. No\nquestion is put to the paper's authors.\n\nThe author's points on the protocol: the seed rule expects one generator per\nclaim section, while one pass over the sessions serves several claims here, so\na per-session generator from the fig3b seed was used and recorded as a\ndeviation; permutation tests under five seeds would multiply the runtime by\nfive, so the extra seeds re-draw the pairs and use a t-test P; there is no\n`blocked_by` reason for not implemented in time, and `other` was used; the\nprotocol has the author add link claims and their `depends_on` entries while\nonly reader runs write the claims file; the entry check that forbids reading\nfigures would also block reading the face-ROI PNG masks, which are data inputs;\nthere is no clock-check recipe for continuous free viewing, and two checks were\nused; some criteria have no partial rule; `not_runnable` asks to say what was\ntried, and the model was not tried; and the prompt gave a start time of 02:05\nwhere `date -u` read 02:15.\n"
}
```

```
File created successfully at: docs/pilot-notes/xiao-2024-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/xiao-2024-01.md",
 "old_string": "return to baseline. In `fig4c-no-integration` return, same-image and distant\nself-consistency are ordered in all 30 windows only in V4 and CIT, and the CIs",
 "new_string": "return to baseline. `fig4c-no-integration` is not reproduced: return, same-image\nand distant self-consistency are ordered in all 30 windows only in V4 and CIT,\nand the CIs"
}
```

```
The file docs/pilot-notes/xiao-2024-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/xiao-2024-01.md",
 "content": "The paper's central result, that feature-selective neurons from V1 to AIT respond to what lies at the current fixation during free viewing, held up in this data: 41.2% of units were visually selective (the paper reports 40.7%), and responses were gaze-specific in every area. Two other main-figure findings did not reproduce as tested: the ordering of return, same-image and distant fixations that argues against integration across fixations held throughout presentations only in V4 and CIT, and firing rates rose with each image everywhere but separated from baseline only in V2 and PIT, under a criterion that asks for non-overlapping confidence intervals across monkeys. The face-neuron, latency and predictive remapping results were not run within the agent's time limit, though the data allow them, and the ViT model analyses needed more disk and compute than the runner had. Spatial precision, recording scale and eye-movement statistics largely matched.\n"
}
```

```
File created successfully at: summaries/xiao-2024-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/xiao-2024-01.md; grep -c '—\|rather' summaries/xiao-2024-01.md docs/pilot-notes/xiao-2024-01.md; git status --short
```

```
146 summaries/xiao-2024-01.md
summaries/xiao-2024-01.md:0
docs/pilot-notes/xiao-2024-01.md:0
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
?? docs/pilot-notes/xiao-2024-01.md
?? scripts
?? summaries/xiao-2024-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/xiao-2024-01.md",
 "content": "The paper's central result, that feature-selective neurons from V1 to AIT respond to what lies at the current fixation during free viewing, held up: 41.2% of units were visually selective (paper 40.7%), with gaze-specific responses in every area. The evidence against integration across fixations did not reproduce as tested, holding throughout presentations only in V4 and CIT. Firing rates rose with each image in every area but cleared the criterion's non-overlapping confidence intervals only in V2 and PIT. The face-neuron, latency and remapping results were not run within the agent's time limit, though the data allow them, and the ViT model analyses needed more disk and compute than the runner had. Spatial precision, recording scale and eye movements largely matched.\n"
}
```

```
The file summaries/xiao-2024-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/xiao-2024-01.md; cat docs/pilot-notes/xiao-2024-01.md
```

```
120 summaries/xiao-2024-01.md
# xiao-2024, Xiao et al. 2024

Eight claims reproduced on the dataset, two partially, three not reproduced and
three blocked, all three for time (`other`); the twelve claims that also use
outside inputs (`with_inputs`) are counted apart and are all blocked, the seven
face-neuron claims for time and the five model claims as `not_runnable`, and
the link claim `code-db-link`, which the author added, is reproduced. No
outcome is marked as resting on an assumption. The first verification round
agreed with 28 of the 29 outcomes and gave `fig1g-fr-follows-presentation` as
not reproduced where the record had partially reproduced; the author took it,
and in the same revision tested `fig4c-no-integration`, until then blocked for
time, which was not reproduced. The second round agreed with all 29, and
nothing was proposed after it, so there was no third round. It pins version
0.240501.1912; the paper cites no version, and all five published versions
have the same 2,037 assets and byte count. The paper, Xiao, Sharma, Kreiman and
Livingstone, "Feature-selective responses in macaque visual cortex follow eye
movements during natural vision" (Nature Neuroscience, 2024), records from V1,
V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural images (679
sessions, 883 h, 4.6 million fixations), and reports that face neurons and
[... 86 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/xiao-2024-01.md",
 "old_string": "and the CIs\nare apart in at most 17 of 30 windows; whether the claims file's first-to-last\nreading of the drop fits the paper went to a reader in\n`questions/xiao-2024.yaml`, though the outcome does not depend on it.",
 "new_string": "and the CIs are apart in at most 17 of 30 windows; whether the claims file's\nfirst-to-last reading of the drop fits the paper went to a reader in\n`questions/xiao-2024.yaml`, though the outcome does not depend on it."
}
```

```
The file docs/pilot-notes/xiao-2024-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/xiao-2024-01.md",
 "old_string": "Spatial precision, recording scale and eye movements largely matched.",
 "new_string": "Recording scale, eye movements and most of the spatial precision result matched."
}
```

```
The file summaries/xiao-2024-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -i 's/ were not run within the agent/ were not run in the agent/; s/ needed more disk and compute than the runner had/ needed more disk and compute than the runner has/' summaries/xiao-2024-01.md; sed -i 's/needed more disk and compute than the runner has/needed more disk and compute than the runner had/' summaries/xiao-2024-01.md; wc -w summaries/xiao-2024-01.md
```

```
123 summaries/xiao-2024-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/xiao-2024-01.md",
 "content": "The paper's central result, that feature-selective neurons from V1 to AIT respond to what lies at the current fixation during free viewing, held up: 41.2% of units were visually selective (paper 40.7%), with gaze-specific responses in every area. The evidence against integration across fixations did not reproduce as tested, holding throughout presentations only in V4 and CIT, while fine spatial precision held in most areas. Firing rates rose with each image in every area but cleared the criterion's non-overlapping confidence intervals only in V2 and PIT. The face-neuron, latency and remapping results were not run in the agent's time limit, though the data allow them, and the ViT model analyses needed more disk and compute than the runner had.\n"
}
```

```
The file summaries/xiao-2024-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/xiao-2024-01.md; git status --short docs summaries
```

```
119 summaries/xiao-2024-01.md
?? docs/pilot-notes/xiao-2024-01.md
?? summaries/xiao-2024-01.md
```

**Agent**

# xiao-2024, Xiao et al. 2024

Eight claims reproduced on the dataset, two partially, three not reproduced and
three blocked, all three for time (`other`); the twelve claims that also use
outside inputs (`with_inputs`) are counted apart and are all blocked, the seven
face-neuron claims for time and the five model claims as `not_runnable`, and
the link claim `code-db-link`, which the author added, is reproduced. No
outcome is marked as resting on an assumption. The first verification round
agreed with 28 of the 29 outcomes and gave `fig1g-fr-follows-presentation` as
not reproduced where the record had partially reproduced; the author took it,
and in the same revision tested `fig4c-no-integration`, until then blocked for
time, which was not reproduced. The second round agreed with all 29, and
nothing was proposed after it, so there was no third round. It pins version
0.240501.1912; the paper cites no version, and all five published versions
have the same 2,037 assets and byte count. The paper, Xiao, Sharma, Kreiman and
Livingstone, "Feature-selective responses in macaque visual cortex follow eye
movements during natural vision" (Nature Neuroscience, 2024), records from V1,
V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural images (679
sessions, 883 h, 4.6 million fixations), and reports that face neurons and
visually selective neurons respond to what lies at the current fixation, as
measured by return-fixation self-consistency, with a precision down to 0.25 dva
and no integration across fixations, that latencies after fixation onset are
mostly positive with limited evidence for predictive remapping, and that
image-computable models built on a ViT predict per-fixation responses and map
retinotopic RFs with no perisaccadic expansion. The claims were written from
the version of record (the open access text from Europe PMC with the Extended
Data legends) without its figures, and the paper's code was read at commit
8b0c4af, whose `db/` tables are the attempt's outside input. The scale,
presentation design and eye movement claims reproduce (fixations 275.8 +/- 48.5
ms, saccades 49.7 +/- 4.7 ms and 5.42 +/- 0.93 dva), and so do the
gaze-specificity results: 26,257 of 63,734 units (41.2%) are visually
selective, 96.4% of them have higher return than same-image self-consistency
and 65.7% significantly so, the example neuron's four values hold under all
five seeds, and current-return exceeds previous-return self-consistency after
fixation onset, and the reverse before it, in every area and within and between
presentations. `ed2bc-zeroth-vs-nonzeroth` is partial, as the same-image r is
0.276 against 0.35, and r ranges from 0.25 to 0.68 with the minimum pair count
and the reading of nonzeroth; `fig4a-spatial-precision` is partial, as in V1
and PIT the value at 0.5 dva is the highest, by less than the bootstrap m.a.d.
`fig1g-fr-follows-presentation` is not reproduced: rates rise after onset in
every area, but the criterion's separate CIs hold only in V2 and PIT, and in V1
the rise is not significant (0.018, -0.045 to 0.076) and the rate does not
return to baseline. `fig4c-no-integration` is not reproduced: return, same-image
and distant self-consistency are ordered in all 30 windows only in V4 and CIT,
and the CIs are apart in at most 17 of 30 windows; whether the claims file's
first-to-last reading of the drop fits the paper went to a reader in
`questions/xiao-2024.yaml`, though the outcome does not depend on it.
`areas-per-monkey` fails on the code's region table, which gives CIT in 9
monkeys and AIT in 8 against 8 and 7. The latency claims and the matched-saccade
control of `fig5hi-no-individual-feature-prediction` were not run in the time,
though the data allow them, and the model claims need ViT-large features whose
cache the code's README puts at about 200 GB, beyond the runner's 84 GB of free
disk, on 4 CPUs without a GPU. Round 1 found that the per-unit tests used 1,000
permutations where the code uses 10,000, that the reading of nonzeroth
fixations and the pair counts behind ed2bc were not checked, that the code's
time-course reading was not run, that the raster start time and the unit of the
presentation positions were not checked, and that sessions where no clock check
passed were kept; in reply the fig3c test moved to 10,000 permutations, the
code's reading of nonzeroth was cited and minimum-count variants added, the
code's time-course reading was run, and the raster rate became a finding. Round
2 found sentences the outputs did not support, among them that the unit counts
matched the paper (66,745 and 63,734 against 66,260) and the count of fig4c
units judged, which were corrected, and asked about Re200908, a large session
with no established clock; in reply the sessions without an established clock
were scanned over offsets of -10 to 10 s, which gave a new finding, and fig1g,
fig3h, fig4a and fig4c were run without the 11 sessions, with the same
outcomes. The author's work ran from about 02:15 to 04:07 UTC, and the notebook
took 28 minutes at first, with 1.5 GB peak memory per worker, and 44.7 min at
the end. In the first revision the first full run timed out at 60 minutes, and
the analysis was made faster and the permutation counts split before the run
that passed.

The raster files have no electrodes table, device, electrode group, array or
region, and the descriptions of the rasters and unit names are "TODO" (major),
so the region of each unit, which every per-area analysis needs, comes only from
the paper's code. In three sessions of monkey Re (Re200908, Re200911 and
Re200923; 373 min, 64 units each) neither image onsets nor fixations evoke a
response at any offset from -10 to 10 s, and the files do not show whether the
arrays were unresponsive or the rasters run on another clock than the
behaviour. The dandiset names sessions by date and time where the code names
them by date with a suffix, and 19 sessions can be matched to the code's names
only by assuming the suffixes follow time order. Some fixation positions lie
thousands of dva from the screen centre: in 22 sessions 877 saccades exceed 100
dva, up to 15,497 dva. The spike rasters give a rate of 0.001, the row spacing
in seconds, where NWB's rate is in Hz, so a 0.94-h session read as stored would
span 107 years. The presentation positions carry no unit, though their range
(-11 to 11 in x, -8.5 to 8.5 in y) is consistent with dva, and the images are
not in the dandiset but on OSF. In the paper, CIT is reported in eight monkeys
and AIT in seven, where the code's array table gives nine and eight. No
question is put to the paper's authors.

The author's points on the protocol: the seed rule expects one generator per
claim section, while one pass over the sessions serves several claims here, so
a per-session generator from the fig3b seed was used and recorded as a
deviation; permutation tests under five seeds would multiply the runtime by
five, so the extra seeds re-draw the pairs and use a t-test P; there is no
`blocked_by` reason for not implemented in time, and `other` was used; the
protocol has the author add link claims and their `depends_on` entries while
only reader runs write the claims file; the entry check that forbids reading
figures would also block reading the face-ROI PNG masks, which are data inputs;
there is no clock-check recipe for continuous free viewing, and two checks were
used; some criteria have no partial rule; `not_runnable` asks to say what was
tried, and the model was not tried; and the prompt gave a start time of 02:05
where `date -u` read 02:15.

---

The paper's central result, that feature-selective neurons from V1 to AIT respond to what lies at the current fixation during free viewing, held up: 41.2% of units were visually selective (paper 40.7%), with gaze-specific responses in every area. The evidence against integration across fixations did not reproduce as tested, holding throughout presentations only in V4 and CIT, while fine spatial precision held in most areas. Firing rates rose with each image in every area but cleared the criterion's non-overlapping confidence intervals only in V2 and PIT. The face-neuron, latency and remapping results were not run in the agent's time limit, though the data allow them, and the ViT model analyses needed more disk and compute than the runner had.

## End of run

21 turns, 2 minutes, $1.19 at API prices, result: success.
