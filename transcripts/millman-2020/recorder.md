# millman-2020 · recorder · run 48754530338

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py millman-2020; ls transcripts/millman-2020/ attempts/ | grep -i millman; ls transcripts/millman-2020/
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [000039](https://dandiarchive.org/dandiset/000039) | [Millman et al. 2020](https://doi.org/10.7554/elife.55130) | 11 | 3 | 10 | 0 | [`millman-2020`](entries/millman-2020) |
millman-2020-01.yaml
millman-2020-02.yaml
transcripts/millman-2020/:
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
reconcile-report.md
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; grep -n -B3 "| Dandiset" README.md | head; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d4d4cb5-52a9-44f6-a0a5-99dc780a2e1e/tool-results/b8e9pkz4l.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d4d4cb5-52a9-44f6-a0a5-99dc780a2e1e/tool-results/b8e9pkz4l.txt"
}
```

```
1	=== adams-2017-01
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
[... 517 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs/pilot-notes | grep -i -E "millman|knierim"; grep -n "readme_row\|Reproduced\|| Paper" README.md | head; cat summaries/adams-2017-01.md; echo; cat attempts/millman-2020-02.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'));
items=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (items if isinstance(items,list) else items.values()):
  if '000039' in json.dumps(x): print(json.dumps(x,indent=1))
"
```

```
<persisted-output>
Output too large (354.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d4d4cb5-52a9-44f6-a0a5-99dc780a2e1e/tool-results/b87hzgeob.txt

Preview (first 2KB):
knierim-2000-01.md
knierim-2000-02.md
knierim-2000-03.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

schema_version: 3
id: millman-2020-02
datasets:
- archive: dandi
  id: 000039
  version: 0.230223.1216
  doi: 10.48324/dandi.000039/0.230223.1216
  relation: primary
paper: doi:10.7554/elife.55130
date: '2026-12-10'
entry: millman-2020
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/millman-2020-02.yaml"
}
```

```
1	schema_version: 3
2	id: millman-2020-02
3	datasets:
4	- archive: dandi
5	  id: 000039
6	  version: 0.230223.1216
7	  doi: 10.48324/dandi.000039/0.230223.1216
8	  relation: primary
9	paper: doi:10.7554/elife.55130
10	date: '2026-12-10'
11	entry: millman-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 736 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/millman-2020-02.yaml",
 "offset": 757,
 "limit": 460
}
```

```
757	  - claim: fig4c-sst-glm-terms
758	    agrees: true
759	    outcome: partially_reproduced
760	    reason: 'Cell 69: the high-contrast and dir0 terms are non-zero everywhere. At least 6 running × direction terms
761	      appear only in the statsmodels fit, and there the named terms are never the largest. The O2 variant was not
762	      run (Problem 6).'
763	    response: 'Fitted the Sst model without the 250 um session; the pattern is the same (statsmodels: all 8 running
764	      by direction terms, con40xrun +0.73 above direction 0 +0.26). Outcome unchanged.'
765	  - claim: fig4d-cux2-glm-terms
766	    agrees: true
767	    outcome: not_reproduced
768	    reason: 'Cell 70: at most 3 of 8 direction terms are non-zero under every reading, so even the partial clause
769	      fails.'
770	    response: No change.
771	  - claim: fig5c-model-reproduces-tuning
772	    agrees: true
773	    outcome: reproduced
774	    reason: 'ssn cell 4: VIP at input 80 is below its zero-input rate for all 6 directions. The VIP maximum is at
775	      0° and input 9.5, below the SST peak input (80).'
776	    response: No change.
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json;d=json.load(open('targets/dandisets.json'))
def walk(x):
  if isinstance(x,dict):
    if str(x.get('id',x.get('identifier','')))=='000039' or x.get('dandiset')=='000039': print(json.dumps(x,indent=1)); return
    for v in x.values(): walk(v)
  elif isinstance(x,list):
    for v in x: walk(v)
walk(d)
E
cat transcripts/millman-2020/author-report.md
```

```
{
 "dandiset": "000039",
 "name": "Allen Institute \u2013 Contrast tuning in mouse visual cortex with calcium imaging",
 "published_version": "0.230223.1216",
 "asset_count": 100,
 "size_gb": 22.61,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "House mouse"
 ],
 "approaches": [
  "electrophysiological approach",
  "microscopy approach; cell population imaging",
  "behavioral approach"
 ],
 "papers": [
  {
   "doi": "10.7554/elife.55130",
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m3 -B2 "Reproduced\|reproduced |" README.md | head -20; cd transcripts/millman-2020; wc -w *-report.md; cat author-revise-1-report.md author-revise-2-report.md reconcile-report.md
```

```
923 author-report.md
  643 author-revise-1-report.md
  562 author-revise-2-report.md
  410 claims-check-report.md
  719 claims-report.md
  631 reconcile-report.md
 1835 verifier-1-report.md
 1259 verifier-2-report.md
 6982 total
Round 1 is done. Ten outcomes changed. The entry re-ran cleanly with `python tools/entry.py all entries/millman-2020`: the main notebook took 1720 s and the model notebook 514 s, and `check` reports 0 errors. I checked the executed outputs against every revised conclusion and the record, and they match.

**Outcomes that changed**
- **fig2d-vip-suppressed-by-contrast: partially reproduced → reproduced.** The verifier was right that the legend reading had been run without the family-wise correction the legend asks for. With a Bonferroni correction over each line's cells, Vip is 0.111 and the other lines are 0.006 to 0.018, so the criterion holds. Holm's correction and Bonferroni over all 1495 cells give the same answer, and so do all five seeds. The verifier had marked this claim not reproduced.
- **Partially reproduced → not reproduced:** fig2c-vip-greatest-bias, fig2e-pyramidal-layer-progression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast, fig4-glm-sparse-weights, fig5d, fig5i and fig5jl. None of these criteria defines a partial case, and each fails, so I took the verifier's reading. Each claim's notes say which parts still hold.
- **fig5g stays blocked.** I ran the fourth reading of G(0) the verifier suggested, 30·√(2/π). It puts the transition at 54 at every scale below the critical one, and a finer scale grid puts the critical weight at −0.629 to −0.635. But 30·√(2π), which is the sum of the code's own connection profile, puts the transition at 3 to 5. The only thing favouring the new reading is that it matches the figure, so I adopted neither. The question for the authors now lists all four readings.

**Added or corrected**
- **Cells with no events:** these now get p = 1. Neither t
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "000039" README.md; grep -n -m2 "^| Dandiset\|^| Dataset\|^|---" README.md; sed -n 1,80p tools/readme_row.py; grep -n "^- id:\|^  id:\|data:\|^  figure\|link\|^[a-z_]*:" claims/millman-2020.yaml | head -80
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
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,98p claims/millman-2020.yaml; cat transcripts/millman-2020/claims-report.md transcripts/millman-2020/claims-check-report.md
```

```
# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
# were read.
#
# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
# claim takes an expected value from them.
#
# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
# license"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),
# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and
# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, "updated to python 3.7"), adds
# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/millman-2020; cat verifier-1-report.md verifier-2-report.md
```

```
**A. Outcomes (31 claims in the claims file)**

| Claim | My outcome | Reason |
|---|---|---|
| manifest-sessions | reproduced | Cell 15: all 35 of 35 manifest VISp sessions are found with matching genotype and depth. Mouse counts match per line (Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3, Ntsr1 4). |
| fig2a-majority-responsive | reproduced | Cell 19: the pooled fraction is 0.645 under the Methods test and 0.647 under the code's. 5 of 6 lines are above 0.5 (Ntsr1 0.444). Stable across the five seeds. |
| fig2b-vip-low-contrast-front-to-back | not_reproduced | Cell 21: 0.706 of 34 responsive Vip cells count (0.667 with the code's test), below the 75% floor. No responsive Vip cell peaks at 45°. The variant gives 0.882, which is reported only. |
| fig2c-vip-greatest-bias | not_reproduced | Cell 24: Vip has the largest r_bias under every reading. Its direction is −26.3° at 5% and −42.7° at 10%, outside the criterion's 22.5° bound under every reading and both O1/O2 variants. |
| fig2s1a-vip-bias-consistent | not_reproduced | Cell 27: the counts match (6 sessions, 3 mice). Only 3 of 6 session vector sums lie within 45° (−47°, −63°, and an undefined angle with r=0 from n=2). Partial needs 5 of 6. |
| fig2s1b-running-not-direction-selective | reproduced | Cell 29: the Vip mean is 0.124 under reading (a) and 0.125 under (b), against chance 0.125 with balanced classes, so within 0.05. Same for all seeds and all lines. |
| fig2d-vip-suppressed-by-contrast | not_reproduced | Cell 31: Vip has the largest fraction under both readings. Code reading: Vip 0.190 is short of 2 × Cux2 (0.098). Legend reading: Cux2 0.160 and Rbp4 0.154 exceed 10%. See B3. |
| fig2s2-vip-fluorescence-suppression | reproduced | Cell 33: n = 63 (expected 63 ± 6.3). Reading (a): +0.149 ± 0.024 at 5% and −0.042 ± 0.012 at 80%. Reading (b) passes as well. |
| fig2e-vip-low-sst-high | reproduced | Cell 37: Vip LP 0.941. Sst HP 0.952 to 0.968 under both readings, all seeds and both O2 variants. |
| fig2e-pyramidal-l
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "source:\|statement:" claims/millman-2020.yaml | head -70
```

```
87:  statement: The dandiset holds the VISp sessions the paper's code analyses, by Cre line Vip 6
90:  source: Data availability; targeted_manifest.csv at commit 2994d41 of AllenInstitute/Contrast_Analysis
99:  statement: The majority of imaged neurons are responsive to the grating set, by the bootstrapped
101:  source: Results and discussion, paragraph 3; Figure 2a
111:  statement: Virtually all responsive VIP neurons respond only at low contrast (below 20%) to
113:  source: Results and discussion, paragraph 3; Figure 2b
125:  statement: VIP neurons have the greatest population direction bias of the six Cre lines, measured
127:  source: Results and discussion, paragraph 3; Figure 2c
139:  statement: The front-to-back direction of the VIP bias is consistent across all Vip mice, in each
141:  source: Results and discussion, paragraph 3; Figure 2, figure supplement 1A
159:  statement: The VIP direction bias does not come from direction-selective running, as the grating
161:  source: Results and discussion, paragraph 3; Figure 2, figure supplement 1B
174:  statement: High contrast gratings significantly suppress the activity of a substantial fraction of
176:  source: Results and discussion, paragraph 3; Figure 2d
190:  statement: Averaged over all 63 VIP neurons, dF/F rises during low contrast gratings and falls
192:  source: Figure 2, figure supplement 2
211:  statement: By model selection among rising, falling and band-pass sigmoid contrast response
214:  source: Results and discussion, paragraph 4; Figure 2e
229:  statement: Contrast preference of pyramidal neurons varies with layer, from a mixture of low and
232:  source: Results and discussion, paragraph 4; Figure 2e and 2f
[... 42 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/millman-2020-02.md",
 "content": "# millman-2020, Millman et al. 2020, second attempt\n\nEleven claims reproduced on the dataset, three partially and ten not\nreproduced, with none blocked; the six claims on the paper's network model,\nrun from its published code (`data: elsewhere`), are counted apart, with two\nreproduced, three not reproduced and `fig5g-isn-transition-and-critical-weight`\nblocked as `methods_underspecified`, and the link claim `manifest-sessions`,\nthat the dandiset holds the 35 VISp sessions of the code's manifest, is\nreproduced. Three outcomes rest on an assumption:\n`fig2d-vip-suppressed-by-contrast`, that the legend's family-wise error is\ntaken over each line's cells, `fig5i-gain-enhancement-low-input`, that the\nchange in the rates marks the critical VIP-to-SST weight, and\n`fig5jl-pv-sst-ratio-robust`, on a rule for a discontinuous change. The first\nverification round agreed with 21 of the 31 outcomes. In nine it gave not\nreproduced where the record had partially reproduced, as those criteria have\nno partial case, and the author took all nine; for `fig2d-vip-suppressed-by-contrast`\nit gave not reproduced, as the legend reading had been run without the\nlegend's family-wise correction, and with that correction the author changed\nthe outcome from partially reproduced to reproduced. The second round agreed\nwith all 31, and nothing was proposed after it, so there was no third round.\nThis is the second attempt on the paper. A blind reconciliation with\nmillman-2020-01 found all seven of its findings still present and 13 outcomes\nchanged: eight only in label, where both attempts fail the same part and the\nearlier one called it partially reproduced, `fig5g` by reading, and the four\nGLM claims, which the earlier run had left out for time. It pins version\n0.230223.1216, whose files are identical to those of 0.210902.2328. The paper,\nMillman, Ocker, Caldejon et al., \"VIP interneurons in mouse primary visual\ncortex selectively enhance responses to weak but specific stimuli\" (eLife\n9:e55130), images six Cre lines (Vip, Sst, Cux2, Rorb, Rbp4, Ntsr1) in mouse\nV1 under drifting gratings at six contrasts and eight directions, and reports\nthat VIP neurons respond to low contrast front-to-back motion and are\nsuppressed by high contrast, that SST neurons prefer high contrast, that\npyramidal contrast preference shifts with layer, that running enhances low\ncontrast responses, sparse GLM weights per line (Figure 4), and a network\nmodel in which the VIP-to-SST connection raises pyramidal gain at weak input.\nThe claims were written from the version of record without a PDF, so values\nshown only inside figures could not be read, and from the code at c7ddda1 and\n2994d41, whose manifest and duplicate list are inputs to the attempt. The\nresponsive fraction (0.645 of 1495 cells), the low contrast preference of Vip\n(0.941) and high contrast preference of Sst (0.968), the suppression of Vip by\nhigh contrast (Vip 0.111 against 0.006 to 0.018), the Rorb mixture and five of\nthe six Figure 3 running claims reproduce. The Vip direction claims do not:\n24 of 34 responsive Vip cells (0.706) peak at low contrast and near 0 degrees,\nthe Vip bias, though the largest of the six lines, points to -26.3 degrees at\n5%, outside the criterion's 22.5, and 3 of 6 sessions lie within 45 degrees.\nThe layer progression holds in order, but Rbp4 (0.714) and Ntsr1 (0.811) stay\nbelow the 0.9 the criterion sets for almost exclusively. In the GLM, Cux2 keeps\n5 to 10 terms under every reading against 10.8 to 16.5, and statsmodels' fit\nat maxiter 200, as the code calls it, has not converged. In the model the\npyramidal and PV gains peak at inputs 5.6 and 5.7, not at the VIP peak of 9.5,\nthe gain increase rises to scale 0.6 and then falls, and the rates change\nfirst at a PV ratio of 0.97, not near 0.8; for `fig5g` four readings of the\ngarbled formula for G give different transitions, and only 30 sqrt(2/pi)\ngives the figure's 54.0. Round 1 found the missing family-wise correction,\nthe untried fourth reading of G, a bifurcation rule too coarse for the grid, a\ncell without events counted as responsive, the code's responsive cells not\nrun for several claims, and an unconverged GLM; in reply these were run or\nfixed, and only `fig2d` changed beyond the labels. Round 2 found stale numbers\nin four claims' notes, a README sentence on trial counts that the outputs\ncontradicted, and that the duplicate-ROI finding would be critical once its\ncheck was a notebook output; the check was added and the finding raised to\ncritical, which no verifier has yet reviewed. The main notebook took 54 of its\n60 minutes at first and the model notebook 16, and 3242 s and 1080 s at the\nend; the DANDI API returned 503 for a while, so files are streamed from S3 by\nblob id, and the first full run of the second revision failed on a missing\nnewline in an edited cell, which cost about an hour.\n\nThe files do not mark the ROIs imaged in an earlier session (critical): the\npaper's code drops them with a list published only in its repository, 21 ROIs\nin 4 sessions and 17 of the 80 Vip ROIs, so an analysis that pools sessions\ncounts 80 Vip cells where the paper has 63, and neither cell_id nor position\nshows which ROIs are repeats. Session 795892214 is labelled VISp in its\nimaging plane, but the manifest lists it as VISpm and the file's own subject\ndescription reads VISpm, so a selection of V1 sessions by the files' metadata\ntakes it in (major). The epoch table's start_time and stop_time are described\nas seconds but hold frame indices (minor). The two event series have no\ndescription and are named against their content, `true_false_events` holding\nthe event magnitudes the code uses and `dff_events` a dense signal that\ncorrelates 0.905 with DfOverF, and both are in lumens (minor). Running speed\nholds values down to -880 cm/s and up to 395 cm/s and about 0.3% to 0.5% NaN\nframes (minor), and the 720-trial sessions hold 11 to 15 trials of each\ncondition and 26 to 30 blank trials against the Methods' 15 to 24 and 30\n(minor). In the paper and its code, the three sessions of mouse 765991985,\nwhose genotype carries both Cux2-CreERT2 and Camk2a-CreERT2, are kept under\nCamk2a-CreERT2, so VISp session 789682189 is left out of the Cux2 analyses\nwithout mention; the Methods give a squared-error GLM where the code fits a\nPoisson likelihood that stops before convergence, so the number of non-zero\nterms depends on the iteration limit; and the code's responsiveness test,\nvector sum and session resampling differ from the Methods. Three questions are\nput to the paper's authors: how the E-E stability of Figure 5g and 5j was\ncomputed, how the bifurcation near 0.8 was identified, and which test and\nfamily gave the fractions of Figure 2d.\n\nThe author's points on the protocol: a finding cell cannot be added after the\nfull run without running everything again; a claim with a range as its\nexpected value needs one measured number where the result is one count per\nline, and the median of the three lines was recorded; five seeds on the\n200,000-shuffle tests were too slow, so only cells near the threshold were\ndrawn again; editing a conclusion or `runtime_minutes` after the run forces\nthe entry to run again; and the harness left an empty\n`entries/millman-2020/.claude/.cc-writes` directory that the session could not\nremove.\n"
}
```

```
File created successfully at: docs/pilot-notes/millman-2020-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/millman-2020-02.md",
 "old_string": "high contrast (Vip 0.111 against 0.006 to 0.018), the Rorb mixture and five of\nthe six Figure 3 running claims reproduce. The Vip direction claims do not:\n24 of 34 responsive Vip cells (0.706) peak at low contrast and near 0 degrees,\nthe Vip bias",
 "new_string": "high contrast (Vip 0.111 against 0.006 to 0.018), the Rorb mixture and four of\nthe six Figure 3 running claims reproduce; the Sst and Rorb running claims do\nnot. The Vip direction claims do not either: 24 of 34 responsive Vip cells\n(0.706) peak at 5 or 10% and at 0, 45 or 315 degrees, the Vip bias"
}
```

```
The file docs/pilot-notes/millman-2020-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/millman-2020-02.md",
 "content": "The paper's contrast findings largely held up in this data: VIP neurons prefer low contrast and are suppressed by high contrast, SST neurons prefer high contrast, and running enhances low contrast responses most in VIP and layer 2/3 cells. The front-to-back direction preference of VIP neurons did not, as their bias points between 0 and 315 degrees, and only 0.706 of responsive VIP cells meet the low contrast, front-to-back criterion. The sparse GLM weights of Figure 4 did not reproduce, and the paper's code stops that fit before it converges. In the network model, the tuning and the shift from PV to SST inhibition held, the gain and stability results did not, and the inhibition-stabilized transition could not be tested because its formula is garbled in the text. Deeper pyramidal layers were not almost exclusively high contrast preferring.\n"
}
```

```
File created successfully at: summaries/millman-2020-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/millman-2020-02.md",
 "content": "Most of the paper's contrast findings held up in this data: VIP neurons prefer low contrast and are suppressed by high contrast, SST neurons prefer high contrast, and running enhances low contrast responses most in VIP and layer 2/3 cells. The front-to-back direction preference of VIP neurons did not, as their population bias points away from front-to-back and only 0.706 of responsive VIP cells meet the criterion. The sparse GLM weights did not reproduce, and the paper's code stops that fit before it converges. In the network model, the tuning and the shift from PV to SST inhibition held, the gain and stability results did not, and the stability transition could not be tested because its formula is garbled in the text.\n"
}
```

```
The file summaries/millman-2020-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/millman-2020-02.md docs/pilot-notes/millman-2020-02.md; grep -c "—\|rather" summaries/millman-2020-02.md docs/pilot-notes/millman-2020-02.md; git status --short
```

```
122 summaries/millman-2020-02.md
1224 docs/pilot-notes/millman-2020-02.md
1346 total
summaries/millman-2020-02.md:0
docs/pilot-notes/millman-2020-02.md:0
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
?? docs/pilot-notes/millman-2020-02.md
?? scripts
?? summaries/millman-2020-02.md
```

**Agent calls Bash**

```bash
cd  sed -i 's/ and only 0.706 of/ and 0.706 of/; s/stops that fit before it converges/stops that fit before convergence/; s/In the network model, the tuning/In the network model the tuning/' summaries/millman-2020-02.md; wc -w summaries/millman-2020-02.md; cat summaries/millman-2020-02.md
```

```
120 summaries/millman-2020-02.md
Most of the paper's contrast findings held up in this data: VIP neurons prefer low contrast and are suppressed by high contrast, SST neurons prefer high contrast, and running enhances low contrast responses most in VIP and layer 2/3 cells. The front-to-back direction preference of VIP neurons did not, as their population bias points away from front-to-back and 0.706 of responsive VIP cells meet the criterion. The sparse GLM weights did not reproduce, and the paper's code stops that fit before convergence. In the network model the tuning and the shift from PV to SST inhibition held, the gain and stability results did not, and the stability transition could not be tested because its formula is garbled in the text.
```

**Agent calls Bash**

```bash
cd  sed -i 's/their population bias points away from front-to-back/their bias points off front-to-back/' summaries/millman-2020-02.md; wc -w summaries/millman-2020-02.md
```

```
118 summaries/millman-2020-02.md
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/millman-2020-02.md; echo; cat summaries/millman-2020-02.md
```

```
# millman-2020, Millman et al. 2020, second attempt

Eleven claims reproduced on the dataset, three partially and ten not
reproduced, with none blocked; the six claims on the paper's network model,
run from its published code (`data: elsewhere`), are counted apart, with two
reproduced, three not reproduced and `fig5g-isn-transition-and-critical-weight`
blocked as `methods_underspecified`, and the link claim `manifest-sessions`,
that the dandiset holds the 35 VISp sessions of the code's manifest, is
reproduced. Three outcomes rest on an assumption:
`fig2d-vip-suppressed-by-contrast`, that the legend's family-wise error is
taken over each line's cells, `fig5i-gain-enhancement-low-input`, that the
change in the rates marks the critical VIP-to-SST weight, and
`fig5jl-pv-sst-ratio-robust`, on a rule for a discontinuous change. The first
verification round agreed with 21 of the 31 outcomes. In nine it gave not
reproduced where the record had partially reproduced, as those criteria have
no partial case, and the author took all nine; for `fig2d-vip-suppressed-by-contrast`
it gave not reproduced, as the legend reading had been run without the
legend's family-wise correction, and with that correction the author changed
the outcome from partially reproduced to reproduced. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round.
[... 84 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/millman-2020-02.md",
 "old_string": "(0.706) peak at 5 or 10% and at 0, 45 or 315 degrees, the Vip bias, though the largest of the six lines, points to -26.3 degrees at\n5%, outside the criterion's 22.5, and 3 of 6 sessions lie within 45 degrees.",
 "new_string": "(0.706) peak at 5 or 10% and at 0, 45 or 315 degrees; the Vip bias is the\nlargest of the six lines but points to -26.3 degrees at 5%, outside the\ncriterion's 22.5; and 3 of 6 sessions lie within 45 degrees."
}
```

```
The file docs/pilot-notes/millman-2020-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote two new files, `docs/pilot-notes/millman-2020-02.md` and `summaries/millman-2020-02.md`, and changed nothing else. The summary is 118 words. Nothing is committed. The working tree also shows some untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others); I left them alone.

# millman-2020, Millman et al. 2020, second attempt

Eleven claims reproduced on the dataset, three partially and ten not reproduced, with none blocked; the six claims on the paper's network model, run from its published code (`data: elsewhere`), are counted apart, with two reproduced, three not reproduced and `fig5g-isn-transition-and-critical-weight` blocked as `methods_underspecified`, and the link claim `manifest-sessions`, that the dandiset holds the 35 VISp sessions of the code's manifest, is reproduced. Three outcomes rest on an assumption: `fig2d-vip-suppressed-by-contrast`, that the legend's family-wise error is taken over each line's cells, `fig5i-gain-enhancement-low-input`, that the change in the rates marks the critical VIP-to-SST weight, and `fig5jl-pv-sst-ratio-robust`, on a rule for a discontinuous change. The first verification round agreed with 21 of the 31 outcomes. In nine it gave not reproduced where the record had partially reproduced, as those criteria have no partial case, and the author took all nine; for `fig2d-vip-suppressed-by-contrast` it gave not reproduced, as the legend reading had been run without the legend's family-wise correction, and with that correction the author changed the outcome from partially reproduced to reproduced. The second round agreed with all 31, and nothing was proposed after it, so there was no third round. This is the second attempt on the paper. A blind reconciliation with millman-2020-01 found all seven of its findings still present and 13 outcomes changed: eight only in label, where both attempts fail the same part and the earlier one called it partially reproduced, `fig5g` by reading, and the four GLM claims, which the earlier run had left out for time. It pins version 0.230223.1216, whose files are identical to those of 0.210902.2328. The paper, Millman, Ocker, Caldejon et al., "VIP interneurons in mouse primary visual cortex selectively enhance responses to weak but specific stimuli" (eLife 9:e55130), images six Cre lines (Vip, Sst, Cux2, Rorb, Rbp4, Ntsr1) in mouse V1 under drifting gratings at six contrasts and eight directions, and reports that VIP neurons respond to low contrast front-to-back motion and are suppressed by high contrast, that SST neurons prefer high contrast, that pyramidal contrast preference shifts with layer, that running enhances low contrast responses, sparse GLM weights per line (Figure 4), and a network model in which the VIP-to-SST connection raises pyramidal gain at weak input. The claims were written from the version of record without a PDF, so values shown only inside figures could not be read, and from the code at c7ddda1 and 2994d41, whose manifest and duplicate list are inputs to the attempt. The responsive fraction (0.645 of 1495 cells), the low contrast preference of Vip (0.941) and high contrast preference of Sst (0.968), the suppression of Vip by high contrast (Vip 0.111 against 0.006 to 0.018), the Rorb mixture and four of the six Figure 3 running claims reproduce; the Sst and Rorb running claims do not. The Vip direction claims do not either: 24 of 34 responsive Vip cells (0.706) peak at 5 or 10% and at 0, 45 or 315 degrees; the Vip bias is the largest of the six lines but points to -26.3 degrees at 5%, outside the criterion's 22.5; and 3 of 6 sessions lie within 45 degrees. The layer progression holds in order, but Rbp4 (0.714) and Ntsr1 (0.811) stay below the 0.9 the criterion sets for almost exclusively. In the GLM, Cux2 keeps 5 to 10 terms under every reading against 10.8 to 16.5, and statsmodels' fit at maxiter 200, as the code calls it, has not converged. In the model the pyramidal and PV gains peak at inputs 5.6 and 5.7, not at the VIP peak of 9.5, the gain increase rises to scale 0.6 and then falls, and the rates change first at a PV ratio of 0.97, not near 0.8; for `fig5g` four readings of the garbled formula for G give different transitions, and only 30 sqrt(2/pi) gives the figure's 54.0. Round 1 found the missing family-wise correction, the untried fourth reading of G, a bifurcation rule too coarse for the grid, a cell without events counted as responsive, the code's responsive cells not run for several claims, and an unconverged GLM; in reply these were run or fixed, and only `fig2d` changed beyond the labels. Round 2 found stale numbers in four claims' notes, a README sentence on trial counts that the outputs contradicted, and that the duplicate-ROI finding would be critical once its check was a notebook output; the check was added and the finding raised to critical, which no verifier has yet reviewed. The main notebook took 54 of its 60 minutes at first and the model notebook 16, and 3242 s and 1080 s at the end; the DANDI API returned 503 for a while, so files are streamed from S3 by blob id, and the first full run of the second revision failed on a missing newline in an edited cell, which cost about an hour.

The files do not mark the ROIs imaged in an earlier session (critical): the paper's code drops them with a list published only in its repository, 21 ROIs in 4 sessions and 17 of the 80 Vip ROIs, so an analysis that pools sessions counts 80 Vip cells where the paper has 63, and neither cell_id nor position shows which ROIs are repeats. Session 795892214 is labelled VISp in its imaging plane, but the manifest lists it as VISpm and the file's own subject description reads VISpm, so a selection of V1 sessions by the files' metadata takes it in (major). The epoch table's start_time and stop_time are described as seconds but hold frame indices (minor). The two event series have no description and are named against their content, `true_false_events` holding the event magnitudes the code uses and `dff_events` a dense signal that correlates 0.905 with DfOverF, and both are in lumens (minor). Running speed holds values down to -880 cm/s and up to 395 cm/s and about 0.3% to 0.5% NaN frames (minor), and the 720-trial sessions hold 11 to 15 trials of each condition and 26 to 30 blank trials against the Methods' 15 to 24 and 30 (minor). In the paper and its code, the three sessions of mouse 765991985, whose genotype carries both Cux2-CreERT2 and Camk2a-CreERT2, are kept under Camk2a-CreERT2, so VISp session 789682189 is left out of the Cux2 analyses without mention; the Methods give a squared-error GLM where the code fits a Poisson likelihood that stops before convergence, so the number of non-zero terms depends on the iteration limit; and the code's responsiveness test, vector sum and session resampling differ from the Methods. Three questions are put to the paper's authors: how the E-E stability of Figure 5g and 5j was computed, how the bifurcation near 0.8 was identified, and which test and family gave the fractions of Figure 2d.

The author's points on the protocol: a finding cell cannot be added after the full run without running everything again; a claim with a range as its expected value needs one measured number where the result is one count per line, and the median of the three lines was recorded; five seeds on the 200,000-shuffle tests were too slow, so only cells near the threshold were drawn again; editing a conclusion or `runtime_minutes` after the run forces the entry to run again; and the harness left an empty `entries/millman-2020/.claude/.cc-writes` directory that the session could not remove.

---

Most of the paper's contrast findings held up in this data: VIP neurons prefer low contrast and are suppressed by high contrast, SST neurons prefer high contrast, and running enhances low contrast responses most in VIP and layer 2/3 cells. The front-to-back direction preference of VIP neurons did not, as their bias points off front-to-back and 0.706 of responsive VIP cells meet the criterion. The sparse GLM weights did not reproduce, and the paper's code stops that fit before convergence. In the network model the tuning and the shift from PV to SST inhibition held, the gain and stability results did not, and the stability transition could not be tested because its formula is garbled in the text.

## End of run

22 turns, 2 minutes, $1.40 at API prices, result: success.
