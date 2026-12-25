# dalley-2026 · recorder · run 51774504184

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee /dev/stderr | xargs tail -n +1; python tools/readme_row.py dalley-2026; ls -la transcripts/dalley-2026 summaries | head -60; wc attempts/dalley-2026-01.yaml claims/dalley-2026.yaml transcripts/dalley-2026/*.md; grep -n -B3 -A25 '002018' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/dalley-2026.yaml; head -c 600 docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/dalley-2026-01.yaml"
}
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7d6c37f-ed20-4000-88dd-df5db972837f/tool-results/buryeabnh.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
==> docs/pilot-notes/adams-2017-01.md <==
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

```
<persisted-output>
Output too large (117.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7d6c37f-ed20-4000-88dd-df5db972837f/tool-results/bxc8avtvv.txt

Preview (first 2KB):
# Claims for Dalley, Walling-Bell, Miller et al. (2026), Cell Reports 45, 118269, "Human neocortical
# glutamatergic neurons revealed through multimodal profiling", doi:10.1016/j.celrep.2026.118269,
# on DANDI:002018.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record with its supplement (Figures S1 to S12 and their legends), from
# the supplied PDFs and their extracted text. Figures 2 to 7, S3, S5, S6, S8 to S12 were seen as
# rendered pages. Tables S1 (cells), S2 (full statistics) and S3 (feature tables and descriptions)
# are separate files that were not supplied. The claims rest on the text, the legends and the
# figures; where a figure prints a p-value that the extracted text lacks, "about" says it was read
# from the figure, and the quote checker cannot find it.
#
# What the writer saw of the dataset: its title, description and archive summary only (human,
# NWB, current and voltage clamp series, 163 files from 59 subjects). No file or file list was
# opened. The summary is far below the paper's cell count, so the dataset may hold a part of the
[... 13 more lines not kept]
```

```
1	schema_version: 3
2	id: dalley-2026-01
3	datasets:
4	- archive: dandi
5	  id: 002018
6	  version: 0.261117.2218
7	  doi: 10.48324/dandi.002018/0.261117.2218
8	  relation: primary
9	paper: doi:10.1016/j.celrep.2026.118269
10	date: 2026-12-25
11	entry: dalley-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/dalley-2026-01.yaml",
 "offset": 1881
}
```

```
1881	    agrees: true
1882	    outcome: blocked
1883	    reason: The deposit has 19 of 267 L4 IT cells, and expression is held at NEMO.
1884	  - claim: figs10c-np-a-type
1885	    agrees: true
1886	    outcome: blocked
1887	    reason: No L5/6 NP patch.
1888	    response: The ratio is now computed for the five of the seven files where it can be read, four of
1889	      them at +70 mV.
1890	  - claim: res-morphology-no-covariate-effect
1891	    agrees: false
1892	    outcome: not_reproduced
1893	    reason: 'T5: the code''s own lobe test (temporal against other) gives q 0.023. Axon paradigm gives
1894	      q 0.0029 and axon lobe 0.048. There are few hits, but the criterion requires none. B14: T5 prints
1895	      no outcome.'
1896	    response: Changed to not reproduced. The criterion asks for no significant feature in any of the code's
1897	      tests. That both lobe tests count is recorded as an assumption. The cell now prints an outcome.
1898	  - claim: fig2a-laminar-distribution
1899	    agrees: true
1900	    outcome: reproduced
[... 614 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7d6c37f-ed20-4000-88dd-df5db972837f/tool-results/buryeabnh.txt",
 "allow_large": true
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	==> docs/pilot-notes/adams-2017-01.md <==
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
[... 606 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/dalley-2026; cat transcripts/dalley-2026/author-report.md
```

```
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
The attempt on DANDI:002018 is finished: entry, attempt record and handover package are written, and the entry check gives 0 errors. Of the paper's 100 claims, 40 are reproduced, 9 partially reproduced, 8 not reproduced and 43 blocked. The dataset holds only 163 of the paper's 1044 recorded cells, and none of its 15 L5 ET cells.

I added one link claim, that the files are the paper's cells, and it holds. I committed nothing and did not verify my own work.

## 1. Outcomes

[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
head -n 110 claims/dalley-2026.yaml; grep -nE '^ *- id:|source:|^ *(statement|claim):' claims/dalley-2026.yaml | head -c 28000; head -n 3 docs/pilot-notes/knierim-2000-02.md; ls summaries | tail -n 4; for f in $(ls -t summaries | head -n 3); do cat summaries/$f; done
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7d6c37f-ed20-4000-88dd-df5db972837f/tool-results/b6p0qlo0e.txt

Preview (first 2KB):
# Claims for Dalley, Walling-Bell, Miller et al. (2026), Cell Reports 45, 118269, "Human neocortical
# glutamatergic neurons revealed through multimodal profiling", doi:10.1016/j.celrep.2026.118269,
# on DANDI:002018.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record with its supplement (Figures S1 to S12 and their legends), from
# the supplied PDFs and their extracted text. Figures 2 to 7, S3, S5, S6, S8 to S12 were seen as
# rendered pages. Tables S1 (cells), S2 (full statistics) and S3 (feature tables and descriptions)
# are separate files that were not supplied. The claims rest on the text, the legends and the
# figures; where a figure prints a p-value that the extracted text lacks, "about" says it was read
# from the figure, and the quote checker cannot find it.
#
# What the writer saw of the dataset: its title, description and archive summary only (human,
# NWB, current and voltage clamp series, 163 files from 59 subjects). No file or file list was
# opened. The summary is far below the paper's cell count, so the dataset may hold a part of the
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7d6c37f-ed20-4000-88dd-df5db972837f/tool-results/b6p0qlo0e.txt",
 "allow_large": true
}
```

```
1	# Claims for Dalley, Walling-Bell, Miller et al. (2026), Cell Reports 45, 118269, "Human neocortical
2	# glutamatergic neurons revealed through multimodal profiling", doi:10.1016/j.celrep.2026.118269,
3	# on DANDI:002018.
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-25, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record with its supplement (Figures S1 to S12 and their legends), from
8	# the supplied PDFs and their extracted text. Figures 2 to 7, S3, S5, S6, S8 to S12 were seen as
9	# rendered pages. Tables S1 (cells), S2 (full statistics) and S3 (feature tables and descriptions)
10	# are separate files that were not supplied. The claims rest on the text, the legends and the
11	# figures; where a figure prints a p-value that the extracted text lacks, "about" says it was read
12	# from the figure, and the quote checker cannot find it.
13	#
14	# What the writer saw of the dataset: its title, description and archive summary only (human,
15	# NWB, current and voltage clamp series, 163 files from 59 subjects). No file or file list was
16	# opened. The summary is far below the paper's cell count, so the dataset may hold a part of the
17	# cells; no criterion was fitted to that.
18	#
19	# Code read: github.com/AllenInstitute/human_patchseq_excitatory at commit
20	# a80766e28a480cd151761df6d50de6663987419d (2026-11-10). It holds the statistics notebooks
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py; cd transcripts/dalley-2026; cat author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md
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
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/dalley-2026/verifier-1-report.md
```

```
Exit code 1
cat: transcripts/dalley-2026/verifier-1-report.md: No such file or directory
```

**Agent calls Bash**

```bash
cat transcripts/dalley-2026/verifier-2-report.md; python - <<'E'
import yaml,collections
a=yaml.safe_load(open('attempts/dalley-2026-01.yaml'));c=yaml.safe_load(open('claims/dalley-2026.yaml'))
cl={x['id']:x for x in c['claims']}
print(cl['link-cells-to-labels'].keys(), [k for k in c])
d=collections.defaultdict(list)
for o in a['outcomes']:
  x=cl[o['claim']]; d[(x.get('data'),bool(x.get('inputs')),o['outcome'],o.get('blocked_by'))].append(o['claim'])
for k,v in d.items(): print(k,len(v),v)
print('assumed',[o['claim'] for o in a['outcomes'] if o.get('assumed')])
for i in cl: print(i,'|',str(cl[i].get('claim') or cl[i].get('statement'))[:230].replace('\n',' '))
E
```

```
Exit code 1
cat: transcripts/dalley-2026/verifier-2-report.md: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/dalley-2026-01.yaml'
```

**Agent calls Bash**

```bash
cd  && cat transcripts/dalley-2026/verifier-1-report.md
```

```
## A. Outcomes

There are 101 claims in the claims file. `recordings.ipynb` tests 23 and lists 43 as blocked. `published_tables.ipynb` tests 35. "R" means `recordings.ipynb` and "T" means `published_tables.ipynb`; numbers are cell indices. "Draws" are the notebook's random samples of deposit size from the paper's own table.

### Tested in `recordings.ipynb`

| Claim | My outcome | Reason |
|---|---|---|
| link-cells-to-labels | reproduced | R5: 163 unique cells. Date, age and sex agree for 100%, and donors map one to one. Rheobase is within 1% for 98.8% of cells against 4.3% when shuffled. All 30 files that name their cell match. |
| figs3-subclass-drives-ephys | partially_reproduced | R16, type II: subclass wins for paradigm (17/22), medical condition (22/22) and lobe (19/22). Laboratory has one level, so 4 of 4 is impossible. |
| fig2e-ephys-top-features | reproduced | R18: rheobase ranks first (eta2 0.38) in every version. Only 8 of 9 subclasses are present, and just 49 of 100 draws pass. |
| fig2f-l6b-ap | not_reproduced | R20: L6b is first only on width. It ranks 6 and 6 on medians, and 5 and 8 on averaged waveforms. n = 3, so this is weak evidence. |
| fig2f-fastest-firing | reproduced | R22: L4 IT 16 Hz and L5/6 NP 15.5 Hz are the top two. All four Dunn q ≤ 0.0034. |
| figs5e-np-accommodation | reproduced | R24: the adaptation index is above 0 in 20/20 cells. The ISI ratio is 1.08, below L2/3 IT and L4 IT (q ≤ 0.00012). |
| fig2f-l6it-slowest | reproduced | R26: L6 IT is lowest in every F-I bin and in the median (4 Hz). L5 ET, which is lower in the paper's table, is absent. |
| fig2e-passive-subclass | reproduced | R28: q = 2e-8 and 3e-9; ETA ranks 4 and 3. |
| figs10c-np-latency | partially_reproduced | R30: highest median (351 ms). It exceeds L2/3 IT and L5 IT, but not L4 IT (q 0.072). See B2. |
| figs5g-l23-widest-range | not_reproduced | R33: at the deciding seed, L5 IT 2.59 exceeds L2/3 IT 2.10. Three of five other seeds and the "more than 3 cells" varia
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/dalley-2026/verifier-2-report.md; python - <<'E'
import yaml,collections
a=yaml.safe_load(open('attempts/dalley-2026-01.yaml'));c=yaml.safe_load(open('claims/dalley-2026.yaml'))
cl={x['id']:x for x in c['claims']}
d=collections.defaultdict(list)
for o in a['outcomes']:
  x=cl[o['claim']]; d[(x.get('kind'),x.get('data'),o['outcome'],o.get('blocked_by'))].append(o['claim'])
for k,v in d.items(): print(k,len(v),v)
print('assumed',[o['claim'] for o in a['outcomes'] if o.get('assumed')])
E
cat summaries/README.md
```

```
# Verifier report, round 2: dalley-2026-01

R = `recordings.ipynb` and T = `published_tables.ipynb`, with cell indices as handed over this round. I checked against printed outputs and code. I did not re-run anything or open any recordings. `docs/protocol.md` was not among my materials.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 101 claims, with the same ids. The record gives 47 reproduced, 10 partially reproduced, 11 not reproduced and 33 blocked. Without the registry's own link check, that is 46, 10, 11 and 33 of 100, as the README says.

**I agree with all 101 stated outcomes**, with these remarks.

**Outcomes changed since round 1**

| Claim | Now | My view |
|---|---|---|
| `fig1d-lobes`, `res-acute-culture` | reproduced | Agree, under reading (a) only (R18). |
| `fig5h-l5it-fi-slope` | reproduced | Agree. It is fragile, and the record says so (R92). |
| `fig6f-l6-passive-top` | reproduced | Agree (R107). |
| `res-morphology-no-covariate-effect` | not reproduced | Agree (T5). |
| `fig3m-l3-ephys-top-features` | partially reproduced | Agree. I had blocked it. ETA sets no minimum group, and 3 of 4 features are in the top four (R26). |
| `fig3m-l3-updown-ratio` | partially reproduced | Agree. The order holds, with q 0.16 (R27). |
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Twelve claims reproduced on the dataset, eight partially, nine not reproduced and 20 blocked, all for missing data; the 16 claims that also use the authors' reconstructions, expression data or macaque and mouse tables (`with_inputs`) are counted apart, with one reproduced, two partially and 13 blocked, as are the 35 claims on morphology, spatial data and cell counts alone (`data: elsewhere`), with 33 reproduced and two not reproduced, and the link claim `link-cells-to-labels`, which the author added and which reproduced. Nine outcomes rest on an assumption, among them that the undefined membrane time constant is the IPFX value and that the paper's features were computed without the sweep criteria of its Methods. The first verification round agreed with 96 of the 101 outcomes; it gave `fig1d-lobes`, `res-acute-culture`, `fig5h-l5it-fi-slope` and `fig6f-l6-passive-top` as reproduced where the record had blocked, and `res-morphology-no-covariate-effect` as not reproduced where it had partially reproduced, and the author took all five. Six more claims moved from blocked to tested when one rule for the two was written down in reply. The second round agreed with all 101, and no outcome changed after it, so there was no third round. It pins version 0.261117.2218, the only published version. The paper, Dalley, Walling-Bell, Miller et al., "Human neocortical glutamatergic neurons revealed through multimodal profiling" (Cell Reports 45, 118269), samples 1504 glutamatergic neurons from neurosurgical human cortex with patch-seq, assigns them to nine subclasses and 39 of 42 supertypes, and reports that these differ in firing, passive properties and dendrites, that random forests predict subclass from either modality, that potassium currents go with spike kinetics in L4 IT cells, and how L5 IT and L5 ET cells differ between human, macaque and mouse. The claims were written from the version of record, its supplementary figures and the paper's code; Tables S1 to S3 were not supplied. The dataset holds 163 of the paper's 1044 cells with electrophysiology, so claims on firing and passive properties could be tested on few cells, and those on L5 ET cells, potassium currents, most classifiers and combined features could not. Types, depths and the other species' values come from the tables in the paper's repository, and the 35 claims tested on those tables alone check the paper's statistics, not its measurements; `fig1d-lobes` and `res-acute-culture` also rest on the metadata table and use no recording. On the recordings, rheobase has the largest effect size across subclasses (eta squared 0.384), L4 IT and L5/6 NP cells fire fastest (medians 16 and 15.5 Hz), all 20 L5/6 NP cells have a positive adaptation index, time constant and input resistance rank first and second in layer 6, and human L5 IT cells have higher input resistance than macaque ones (177 against 117 MOhm) and lower sag. Some reproduced outcomes are weak: `fig4e-l4it4-broad-ap` rests on two cells, `figs6d-l3-burst` on 13, and L5 ET, which fires more slowly than L6 IT in the paper's table, is absent from `fig2f-l6it-slowest`. Most outcomes that are not reproduced say little about the paper, as the notebook's random draws of the same size from the paper's own table also usually fail (94 of 100 for `figs8b-l2-l3-ephys`, 71 of 100 for `figs10d-np-ap-depth`), and the d' outcomes are close to what shuffled labels give in L2/3 IT. `figs10d-l5it-depth-ap` is different, since the paper's full table shows no significant change of spike features with depth either (smallest q 0.27). Four partial outcomes would be not reproduced on a strict reading of criteria that name no partial result. Round 1 found the line between tested and blocked uneven, d' mostly noise at this sample size and the current axis of the paper's F-I table misread; in reply the axis was fixed, shuffled labels and the layer 5 supertype classifier were run, and a question on the current binning of Figure 2F went to a reader in `questions/dalley-2026.yaml`. Round 2 found sentences the outputs did not support, which were corrected, and the metadata listing it asked for showed that every file names its cell. The first clean run took 21.5 min and the last 46 and 12 min for the two notebooks; the first full run of the first revision failed when GitHub returned 503 errors for about two minutes, and was repeated with longer retries.

881 of the paper's 1044 cells with electrophysiology are not in the dataset, among them all 15 L5 ET cells, 385 of 413 L2/3 IT cells and 248 of 267 L4 IT cells, and the description does not say that the dataset is a part or how the cells were chosen (major). No metadata field gives the paper's cell_id or specimen_id, or a cell type, depth, lobe or slice paradigm; the paper's name of the cell is in the files but in no documented place, in 30 as the source script's file name and in the other 133 only in a path in the acquisition log, two of them with one zero more, so a cell's type can be had only by matching that name to a table in the paper's repository, which the description does not mention (major). The link holds for all 163 files: recording date, age, sex and donor grouping agree for every one, and rheobase is within 1% of the paper's table in 98.8%. Seven files hold nucleated-patch voltage clamp, one of them from an L4 IT cell, where the paper's potassium current figures use 26 L4 IT and two L5/6 NP cells, and none holds the patch surface area by which the paper divides the currents (major). 41 files hold current clamp sampled at 200 kHz where the paper states 50 kHz, with the rate given correctly, and every session description is the word PLACEHOLDER (minor). In the paper's repository, the supertype column of `ephys_features.csv` disagrees with the metadata table for 958 of 1044 cells, though the notebooks take the labels from the metadata. Missing values were imputed within each subclass, which carries the label the classifiers predict: on the paper's own table accuracy is 0.895, and 0.756 when the imputation ignores the label. The code uses the human layer 1 border (248 um) for macaque and mouse too, which gives the paper's 60% of macaque L5 IT cells reaching layer 1; with the macaque border (204 um) it is 50%, and macaque no longer differs from human. The F-I slope and ISI adaptation ratio of the published table do not follow the Methods, and the F-I code bins the stimulus current itself where the legend of Figure 2F says current above rheobase. The paper gives the layer 6 classifier's accuracy as 86% in the Results and 0.895 in the legend, and says L5 ET input resistance is greater in human and macaque than in mouse where Figure 7E shows it lower. Seven findings put questions to the paper's authors: the definitions of F-I slope and adaptation ratio, which of these conflicting statements is meant, how the time constant was computed, the sum of squares of Figure S3, the lobe test behind the statement of no morphological difference, the comparison for enriched orexin receptor expression, and which current axis Figure 2F shows.

The author's points on the protocol: it takes seeds from the claim, but the claims file fixes seed 42, which was left to decide with the five protocol seeds shown beside it; it has no rule for when a partial dataset is too small to test a claim, and minimum cell counts were set; the rule that blocked `figs8a-sag-depth` and `figs8a-rmp-interaction`, that at least 5 of 100 same-size samples from the paper's table must pass at least in part, was adopted after that check was seen; it puts the Methods first but does not say what to do when the paper's own table shows they were not followed, and for the sweep criteria the table was followed; some criteria define no partial outcome, and the protocol's general definition was used; it does not say how to treat claims about the composition of the paper's sample when the deposit is a subset; and the criterion of a link claim can only be written after the matching rule is found, so it is not blind.
E
{ echo "# dalley-2026, Dalley et al. 2026"; echo; fold -s -w 80 $TMPDIR/n.txt | sed 's/ $//'; } > docs/pilot-notes/dalley-2026-01.md
cat > summaries/dalley-2026-01.md <<'E'
The paper's main findings could be tested only in part, because the dataset holds 163 of its 1044 recorded cells. In these recordings the subclasses differ as reported in rheobase, firing rate and passive properties, and human L5 IT neurons have higher input resistance and lower sag than macaque ones. The dendritic differences between types and prediction of subclass from morphology also held up, but on the authors' published feature tables, not this dataset. Several differences between supertypes within a layer did not reproduce or did so only in part, most likely because few cells of each type are present. The findings on L5 ET electrophysiology, potassium currents in L4 IT neurons and subclass prediction from electrophysiology could not be tested, as the needed cells are missing.
E
wc -w summaries/dalley-2026-01.md docs/pilot-notes/*-2026-01.md | tail -n 12
grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/dalley-2026-01.md summaries/dalley-2026-01.md
git status --short; cat docs/pilot-notes/dalley-2026-01.md
```

```
1515 docs/pilot-notes/su-2026-01.md
  1398 docs/pilot-notes/tanmy-2026-01.md
  1239 docs/pilot-notes/teng-2026-01.md
  1781 docs/pilot-notes/thompson-2026-01.md
  1213 docs/pilot-notes/tuna-2026-01.md
  1302 docs/pilot-notes/wakhloo-2026-01.md
  1664 docs/pilot-notes/watters-2026-01.md
  1648 docs/pilot-notes/xiao-2026-01.md
  1053 docs/pilot-notes/yang-2026-01.md
  1219 docs/pilot-notes/zhong-2026-01.md
  1110 docs/pilot-notes/zynudheen-2026-01.md
 86793 total
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 115 more lines not kept]
```

**Agent**

The notes are in place. I'm trimming the summary to under 120 words and correcting one phrase in the notes, because a few of those 35 claims use sources beyond the repository's tables.

**Agent calls Bash**

```bash
cat > summaries/dalley-2026-01.md <<'E'
The main findings that this data could test at the subclass level held up, but many could not be tested, as it holds only 163 of the paper's 1044 recorded cells. Subclasses differ as reported in rheobase, firing rate and passive properties, and human L5 IT neurons have higher input resistance and lower sag than macaque ones. Dendritic differences between types and subclass prediction from morphology also held up, but on the authors' published tables, not this dataset. Several electrical differences between supertypes within a layer reproduced only in part or not at all, most likely because few cells of each type are present. L5 ET electrophysiology, potassium currents in L4 IT neurons and subclass prediction from electrophysiology could not be tested, as the needed cells are missing.
E
python - <<'E'
import re,textwrap
p='docs/pilot-notes/dalley-2026-01.md'
h,*ps=open(p).read().strip().split('\n\n')
ps=[' '.join(x.split('\n')) for x in ps]
a="and the 35 claims tested on those tables alone check the paper's statistics, not its measurements;"
assert a in ps[0]
ps[0]=ps[0].replace(a,"and the 35 claims tested without the dataset, nearly all on those tables, check the paper's statistics, not its measurements;")
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(x,80,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
E
wc -w summaries/dalley-2026-01.md docs/pilot-notes/dalley-2026-01.md; ls -la scripts; git status --short -- docs summaries attempts claims entries; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/dalley-2026-01.md summaries/dalley-2026-01.md; cat docs/pilot-notes/dalley-2026-01.md
```

```
128 summaries/dalley-2026-01.md
1365 docs/pilot-notes/dalley-2026-01.md
1493 total
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 10:57 scripts
?? docs/pilot-notes/dalley-2026-01.md
?? summaries/dalley-2026-01.md
# dalley-2026, Dalley et al. 2026

Twelve claims reproduced on the dataset, eight partially, nine not reproduced
and 20 blocked, all for missing data; the 16 claims that also use the authors'
reconstructions, expression data or macaque and mouse tables (`with_inputs`) are
counted apart, with one reproduced, two partially and 13 blocked, as are the 35
claims on morphology, spatial data and cell counts alone (`data: elsewhere`),
with 33 reproduced and two not reproduced, and the link claim
`link-cells-to-labels`, which the author added and which reproduced. Nine
outcomes rest on an assumption, among them that the undefined membrane time
constant is the IPFX value and that the paper's features were computed without
the sweep criteria of its Methods. The first verification round agreed with 96
of the 101 outcomes; it gave `fig1d-lobes`, `res-acute-culture`,
`fig5h-l5it-fi-slope` and `fig6f-l6-passive-top` as reproduced where the record
[... 96 more lines not kept]
```

**Agent**

The summary is still 128 words, so I'm cutting it once more.

**Agent calls Bash**

```bash
cat > summaries/dalley-2026-01.md <<'E'
The main findings on subclasses that this data could test held up, but many could not be tested, as it holds only 163 of the paper's 1044 recorded cells. Subclasses differ as reported in rheobase, firing rate and passive properties, and human L5 IT neurons have higher input resistance and lower sag than macaque ones. Dendritic differences and subclass prediction from morphology also held up, but on the authors' published tables, not this dataset. Several electrical differences between supertypes within a layer reproduced only in part or not at all, most likely because few cells of each type are present. L5 ET electrophysiology, potassium currents in L4 IT neurons and subclass prediction from electrophysiology were untestable, as the needed cells are missing.
E
wc -w summaries/dalley-2026-01.md
```

```
122 summaries/dalley-2026-01.md
```

**Agent calls Bash**

```bash
sed -i "s/The main findings on subclasses that this data could test held up, but many could not be tested, as it holds only 163/The main subclass findings that could be tested held up, but many could not be tested, as this dataset holds only 163/; s/ or not at all, most likely because few cells of each type are present/ or not at all, most likely because each type has few cells/; s/, but on the authors' published tables, not this dataset/, but only on the authors' published tables/" summaries/dalley-2026-01.md; wc -w summaries/dalley-2026-01.md; cat summaries/dalley-2026-01.md; git status --short -- docs summaries attempts claims entries
```

```
117 summaries/dalley-2026-01.md
The main subclass findings that could be tested held up, but many could not be tested, as this dataset holds only 163 of the paper's 1044 recorded cells. Subclasses differ as reported in rheobase, firing rate and passive properties, and human L5 IT neurons have higher input resistance and lower sag than macaque ones. Dendritic differences and subclass prediction from morphology also held up, but only on the authors' published tables. Several electrical differences between supertypes within a layer reproduced only in part or not at all, most likely because each type has few cells. L5 ET electrophysiology, potassium currents in L4 IT neurons and subclass prediction from electrophysiology were untestable, as the needed cells are missing.
?? docs/pilot-notes/dalley-2026-01.md
?? summaries/dalley-2026-01.md
```

**Agent**

# dalley-2026, Dalley et al. 2026

Twelve claims reproduced on the dataset, eight partially, nine not reproduced and 20 blocked, all for missing data; the 16 claims that also use the authors' reconstructions, expression data or macaque and mouse tables (`with_inputs`) are counted apart, with one reproduced, two partially and 13 blocked, as are the 35 claims on morphology, spatial data and cell counts alone (`data: elsewhere`), with 33 reproduced and two not reproduced, and the link claim `link-cells-to-labels`, which the author added and which reproduced. Nine outcomes rest on an assumption, among them that the undefined membrane time constant is the IPFX value and that the paper's features were computed without the sweep criteria of its Methods. The first verification round agreed with 96 of the 101 outcomes; it gave `fig1d-lobes`, `res-acute-culture`, `fig5h-l5it-fi-slope` and `fig6f-l6-passive-top` as reproduced where the record had blocked, and `res-morphology-no-covariate-effect` as not reproduced where it had partially reproduced, and the author took all five. Six more claims moved from blocked to tested when one rule for the two was written down in reply. The second round agreed with all 101, and no outcome changed after it, so there was no third round. It pins version 0.261117.2218, the only published version. The paper, Dalley, Walling-Bell, Miller et al., "Human neocortical glutamatergic neurons revealed through multimodal profiling" (Cell Reports 45, 118269), samples 1504 glutamatergic neurons from neurosurgical human cortex with patch-seq, assigns them to nine subclasses and 39 of 42 supertypes, and reports that these differ in firing, passive properties and dendrites, that random forests predict subclass from either modality, that potassium currents go with spike kinetics in L4 IT cells, and how L5 IT and L5 ET cells differ between human, macaque and mouse. The claims were written from the version of record, its supplementary figures and the paper's code; Tables S1 to S3 were not supplied. The dataset holds 163 of the paper's 1044 cells with electrophysiology, so claims on firing and passive properties could be tested on few cells, and those on L5 ET cells, potassium currents, most classifiers and combined features could not. Types, depths and the other species' values come from the tables in the paper's repository, and the 35 claims tested without the dataset, nearly all on those tables, check the paper's statistics, not its measurements; `fig1d-lobes` and `res-acute-culture` also rest on the metadata table and use no recording. On the recordings, rheobase has the largest effect size across subclasses (eta squared 0.384), L4 IT and L5/6 NP cells fire fastest (medians 16 and 15.5 Hz), all 20 L5/6 NP cells have a positive adaptation index, time constant and input resistance rank first and second in layer 6, and human L5 IT cells have higher input resistance than macaque ones (177 against 117 MOhm) and lower sag. Some reproduced outcomes are weak: `fig4e-l4it4-broad-ap` rests on two cells, `figs6d-l3-burst` on 13, and L5 ET, which fires more slowly than L6 IT in the paper's table, is absent from `fig2f-l6it-slowest`. Most outcomes that are not reproduced say little about the paper, as the notebook's random draws of the same size from the paper's own table also usually fail (94 of 100 for `figs8b-l2-l3-ephys`, 71 of 100 for `figs10d-np-ap-depth`), and the d' outcomes are close to what shuffled labels give in L2/3 IT. `figs10d-l5it-depth-ap` is different, since the paper's full table shows no significant change of spike features with depth either (smallest q 0.27). Four partial outcomes would be not reproduced on a strict reading of criteria that name no partial result. Round 1 found the line between tested and blocked uneven, d' mostly noise at this sample size and the current axis of the paper's F-I table misread; in reply the axis was fixed, shuffled labels and the layer 5 supertype classifier were run, and a question on the current binning of Figure 2F went to a reader in `questions/dalley-2026.yaml`. Round 2 found sentences the outputs did not support, which were corrected, and the metadata listing it asked for showed that every file names its cell. The first clean run took 21.5 min and the last 46 and 12 min for the two notebooks; the first full run of the first revision failed when GitHub returned 503 errors for about two minutes, and was repeated with longer retries.

881 of the paper's 1044 cells with electrophysiology are not in the dataset, among them all 15 L5 ET cells, 385 of 413 L2/3 IT cells and 248 of 267 L4 IT cells, and the description does not say that the dataset is a part or how the cells were chosen (major). No metadata field gives the paper's cell_id or specimen_id, or a cell type, depth, lobe or slice paradigm; the paper's name of the cell is in the files but in no documented place, in 30 as the source script's file name and in the other 133 only in a path in the acquisition log, two of them with one zero more, so a cell's type can be had only by matching that name to a table in the paper's repository, which the description does not mention (major). The link holds for all 163 files: recording date, age, sex and donor grouping agree for every one, and rheobase is within 1% of the paper's table in 98.8%. Seven files hold nucleated-patch voltage clamp, one of them from an L4 IT cell, where the paper's potassium current figures use 26 L4 IT and two L5/6 NP cells, and none holds the patch surface area by which the paper divides the currents (major). 41 files hold current clamp sampled at 200 kHz where the paper states 50 kHz, with the rate given correctly, and every session description is the word PLACEHOLDER (minor). In the paper's repository, the supertype column of `ephys_features.csv` disagrees with the metadata table for 958 of 1044 cells, though the notebooks take the labels from the metadata. Missing values were imputed within each subclass, which carries the label the classifiers predict: on the paper's own table accuracy is 0.895, and 0.756 when the imputation ignores the label. The code uses the human layer 1 border (248 um) for macaque and mouse too, which gives the paper's 60% of macaque L5 IT cells reaching layer 1; with the macaque border (204 um) it is 50%, and macaque no longer differs from human. The F-I slope and ISI adaptation ratio of the published table do not follow the Methods, and the F-I code bins the stimulus current itself where the legend of Figure 2F says current above rheobase. The paper gives the layer 6 classifier's accuracy as 86% in the Results and 0.895 in the legend, and says L5 ET input resistance is greater in human and macaque than in mouse where Figure 7E shows it lower. Seven findings put questions to the paper's authors: the definitions of F-I slope and adaptation ratio, which of these conflicting statements is meant, how the time constant was computed, the sum of squares of Figure S3, the lobe test behind the statement of no morphological difference, the comparison for enriched orexin receptor expression, and which current axis Figure 2F shows.

The author's points on the protocol: it takes seeds from the claim, but the claims file fixes seed 42, which was left to decide with the five protocol seeds shown beside it; it has no rule for when a partial dataset is too small to test a claim, and minimum cell counts were set; the rule that blocked `figs8a-sag-depth` and `figs8a-rmp-interaction`, that at least 5 of 100 same-size samples from the paper's table must pass at least in part, was adopted after that check was seen; it puts the Methods first but does not say what to do when the paper's own table shows they were not followed, and for the sweep criteria the table was followed; some criteria define no partial outcome, and the protocol's general definition was used; it does not say how to treat claims about the composition of the paper's sample when the deposit is a subset; and the criterion of a link claim can only be written after the matching rule is found, so it is not blind.

---

The main subclass findings that could be tested held up, but many could not be tested, as this dataset holds only 163 of the paper's 1044 recorded cells. Subclasses differ as reported in rheobase, firing rate and passive properties, and human L5 IT neurons have higher input resistance and lower sag than macaque ones. Dendritic differences and subclass prediction from morphology also held up, but only on the authors' published tables. Several electrical differences between supertypes within a layer reproduced only in part or not at all, most likely because each type has few cells. L5 ET electrophysiology, potassium currents in L4 IT neurons and subclass prediction from electrophysiology were untestable, as the needed cells are missing.

## End of run

18 turns, 2 minutes, $1.61 at API prices, result: success.
