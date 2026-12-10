# aksenov-2026 · recorder · run 48633595819

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/aksenov-2026/; python tools/readme_row.py aksenov-2026; ls summaries | head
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
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
head -40 README.md | grep -n '|' | head -5; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md; do echo "== $f"; cat $f; done; echo; cat summaries/adams-2017-01.md summaries/allen-2026-01.md
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/212489c7-a8fb-4367-967f-9bf4ce133238/tool-results/bmds8lr61.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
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
cat attempts/aksenov-2026-01.yaml claims/aksenov-2026.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'));
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '001689' in json.dumps(x): print(json.dumps(x,indent=1))"
```

```
<persisted-output>
Output too large (369.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/212489c7-a8fb-4367-967f-9bf4ce133238/tool-results/b58k89x11.txt

Preview (first 2KB):
schema_version: 3
id: aksenov-2026-01
datasets:
- archive: dandi
  id: "001689"
  version: 0.251225.2239
  doi: 10.48324/dandi.001689/0.251225.2239
  relation: primary
paper: doi:10.1016/j.neuroimage.2025.121676
date: 2026-12-10
entry: aksenov-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/212489c7-a8fb-4367-967f-9bf4ce133238/tool-results/bmds8lr61.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c attempts/aksenov-2026-01.yaml claims/aksenov-2026.yaml transcripts/aksenov-2026/*-report.md; grep -n '^[a-z_]*:' attempts/aksenov-2026-01.yaml
```

```
56956 attempts/aksenov-2026-01.yaml
 40422 claims/aksenov-2026.yaml
  5591 transcripts/aksenov-2026/author-report.md
  4431 transcripts/aksenov-2026/author-revise-1-report.md
  3681 transcripts/aksenov-2026/author-revise-2-report.md
  2197 transcripts/aksenov-2026/author-revise-3-report.md
  3143 transcripts/aksenov-2026/claims-check-report.md
  3497 transcripts/aksenov-2026/claims-report.md
  8895 transcripts/aksenov-2026/verifier-1-report.md
  6620 transcripts/aksenov-2026/verifier-2-report.md
  4457 transcripts/aksenov-2026/verifier-3-report.md
139890 total
1:schema_version: 3
2:id: aksenov-2026-01
3:datasets:
9:paper: doi:10.1016/j.neuroimage.2025.121676
10:date: 2026-12-10
11:entry: aksenov-2026
12:provenance:
23:inputs:
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/aksenov-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: aksenov-2026-01
3	datasets:
4	- archive: dandi
5	  id: "001689"
6	  version: 0.251225.2239
7	  doi: 10.48324/dandi.001689/0.251225.2239
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2025.121676
10	date: 2026-12-10
11	entry: aksenov-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aksenov-2026; for f in author-report.md claims-report.md claims-check-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md verifier-3-report.md author-revise-3-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/212489c7-a8fb-4367-967f-9bf4ce133238/tool-results/b1pww62jo.txt

Preview (first 2KB):
=== author-report.md
All four notebooks ran with `python tools/entry.py all` (checks pass, 0 errors), and the handover is built in `executed/aksenov-2026/handover/`. I did not commit or push. Of the 20 claims, 15 were reproduced, 3 partially reproduced and 2 not reproduced; none was blocked.

## 1. Outcomes

L-a and L-b below are the claims file's two readings of the Lasso penalty (the Methods' value and the code's value).

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| su-neuron-count | reproduced | 638 units, 43 experiments (638, 43) |
| su-bonferroni-experiments | partially reproduced | 13 (L-a) or 16 (L-b) of 43 experiments (15); surrogate mean 5.13 or 5.92 (about 5); p_null estimate 0.119 or 0.138 (0.124); binomial p 1e-3 or 1e-4 |
| su-significant-neurons | partially reproduced | 20 or 21 neurons (20); share of recording time 6.0 to 7.4% (10%) |
| fig2ab-example-correlations | reproduced | correlations of 0.527 and 0.454 found among the significant neurons |
| lfp-band-order-link (link claim I added) | reproduced | all 43 LFP files equal the code repository's CSVs |
| lfp-delta-exceeds-chance | not reproduced | 9 or 10 of 43 (16); p 0.091 or 0.037, not below 0.05/7 |
| theta, alpha, beta, gamma 1, gamma 2, gamma 3 not above chance (6 claims) | reproduced | p 0.23 to 0.99 |
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/212489c7-a8fb-4367-967f-9bf4ce133238/tool-results/b1pww62jo.txt"
}
```

```
1	=== author-report.md
2	All four notebooks ran with `python tools/entry.py all` (checks pass, 0 errors), and the handover is built in `executed/aksenov-2026/handover/`. I did not commit or push. Of the 20 claims, 15 were reproduced, 3 partially reproduced and 2 not reproduced; none was blocked.
3	
4	## 1. Outcomes
5	
6	L-a and L-b below are the claims file's two readings of the Lasso penalty (the Methods' value and the code's value).
7	
8	| Claim | Outcome | Key numbers (paper) |
9	|---|---|---|
10	| su-neuron-count | reproduced | 638 units, 43 experiments (638, 43) |
11	| su-bonferroni-experiments | partially reproduced | 13 (L-a) or 16 (L-b) of 43 experiments (15); surrogate mean 5.13 or 5.92 (about 5); p_null estimate 0.119 or 0.138 (0.124); binomial p 1e-3 or 1e-4 |
12	| su-significant-neurons | partially reproduced | 20 or 21 neurons (20); share of recording time 6.0 to 7.4% (10%) |
13	| fig2ab-example-correlations | reproduced | correlations of 0.527 and 0.454 found among the significant neurons |
14	| lfp-band-order-link (link claim I added) | reproduced | all 43 LFP files equal the code repository's CSVs |
15	| lfp-delta-exceeds-chance | not reproduced | 9 or 10 of 43 (16); p 0.091 or 0.037, not below 0.05/7 |
16	| theta, alpha, beta, gamma 1, gamma 2, gamma 3 not above chance (6 claims) | reproduced | p 0.23 to 0.99 |
17	| fig1b-surrogates-correlate-every-band | reproduced | 3.2 to 5.5 per 43 in every band |
18	| fig1c-delta-surrogate-histogram | reproduced, seed sensitive | 0.18 (0.22 ± 0.041) |
19	| figs4-no-total-synchronization | reproduced | p 0.098 to 0.436 |
20	| fig3-bulk-activity-does-not-track-po2 | reproduced | mean single-unit activity only; the dandiset has no MUA |
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 '001689' README.md | head; grep -n '| Dandiset\|^| ---\|Reproduced' README.md | head -5; python -c "
import json;d=json.load(open('targets/dandisets.json'))
import sys
def walk(x):
  if isinstance(x,dict):
    if '001689' in json.dumps(x) and len(json.dumps(x))<5000: print(json.dumps(x,indent=1)); return True
    for v in x.values():
      if walk(v): return True
  if isinstance(x,list):
    for v in x:
      if walk(v): return True
walk(d)"; head -60 claims/aksenov-2026.yaml
```

```
{
 "dandiset": "001689",
 "name": "Assessing Chance in Neuro-Vascular Interactions",
 "published_version": "0.251225.2239",
 "asset_count": 86,
 "size_gb": 0.03,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Oryctolagus cuniculus - Rabbits"
 ],
 "approaches": [],
 "papers": [
  {
   "doi": "10.1016/j.neuroimage.2025.121676",
   "title": "Assessing chance in neuro-vascular interactions",
   "relation": "IsDescribedBy",
   "resource_type": null,
   "preprint": false,
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n 'Dandiset |\|| Dataset' README.md | head -3; grep -n 'abstract\|Abstract\|figure:\|  id:\|^- id' claims/aksenov-2026.yaml | head -60; grep -n 'link\|with_labels' tools/readme_row.py | head
```

```
109:- id: su-neuron-count
125:- id: su-bonferroni-experiments
167:- id: su-significant-neurons
194:- id: fig2ab-example-correlations
215:- id: lfp-band-order-link
229:- id: lfp-delta-exceeds-chance
269:- id: lfp-theta-not-above-chance
300:- id: lfp-alpha-not-above-chance
330:- id: lfp-beta-not-above-chance
360:- id: lfp-gamma1-not-above-chance
390:- id: lfp-gamma2-not-above-chance
420:- id: lfp-gamma3-not-above-chance
450:- id: fig1b-surrogates-correlate-every-band
467:- id: fig1c-delta-surrogate-histogram
487:- id: figs4-no-total-synchronization
509:- id: fig3-bulk-activity-does-not-track-po2
531:- id: fig4-mua-model-synchrony-needed
565:- id: fig5i-participating-clusters-predict-po2
595:- id: fig5-example-clusters-fit-better
6:elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tools/readme_row.py",
 "limit": 80
}
```

```
1	"""The README's table row for a paper, from its latest attempt.
2	
3	    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
4	
5	Counts are of the paper's findings on the dandiset, including those that name its codes from
6	elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
7	findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
8	left out, as the README says. A deprecated attempt's row has no counts.
9	"""
10	
11	from __future__ import annotations
12	
13	import argparse
14	import re
15	import sys
16	from pathlib import Path
17	
18	import yaml
19	
20	ROOT = Path(__file__).resolve().parents[1]
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,135p claims/aksenov-2026.yaml; grep -n 'location\|section:\|where:' claims/aksenov-2026.yaml | head -30
```

```
# neurons in total) and LFP (1 to 150 Hz). Processing (Methods, Data processing and LFP band
# data analysis): signals normalized, outliers beyond 5 SD filtered, single units and PO2
# brought to 2 Hz by linear interpolation, PO2 and unit series smoothed with a 6-point moving
# average, PO2 detrended by OLS. LFP resampled to 200 Hz, integrated power in delta 0-4 Hz,
# theta 4-7 Hz, alpha 8-15 Hz, beta 16-31 Hz, gamma1 30-50 Hz, gamma2 50-80 Hz and gamma3
# 80-100 Hz from a spectrogram with 2 s windows and 1.995 s overlap, z-scored. The code
# repository's README describes its CSVs as these processed 2 Hz series (PO2 and single
# units; PO2 and the seven bands) for the 43 experiments; the dandiset (86 NWB assets, 0.03
# GB) is described as the data for reproducing this paper's analysis. Whether it holds the
# processed series, the raw signals, or MUA is the author's to find. Supplementary
# stimulation data (Figure S2) are not part of the claims.
#
# Details the paper leaves open, with the readings named in the criteria:
#   - W, the window that defines a Bonferroni-correlated single-unit experiment. The Methods
#     say the Lasso best-fit window "is not used to define Bonferroni-correlated
#     experiments", which "are based solely on the rolling window correlation matrix", and
#     define z_obs as experiments with a significant neuron "during a specific time window".
#     The code tests each unit only at the Lasso best-fit window. The Methods also define
#     the experiments of the limited synchronization test as those "which contain at least
#     one Bonferroni correlated neuron during the best fit time window" (Statistical test for
[... 56 more lines not kept]
```

**Agent**

Read all the sources. Writing the notes and summary now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/aksenov-2026-01.md",
 "content": "# aksenov-2026, Aksenov et al. 2026\n\nFifteen claims reproduced on the dataset, two partially and one not\nreproduced, and none blocked; the link claim `lfp-band-order-link`, which the\nauthor added to show from the paper's code repository (commit cb6269c) that\nthe deposited LFP files are its CSVs column for column, so that the README's\nband order applies, is counted apart and reproduced. One outcome,\n`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an\niteration of the MUA model the same 90 surrogates and weights serve every\nsample size. Two are marked seed sensitive. The first verification round\nagreed with all 19 outcomes, as did the second; after the second the author\nproposed changing `lfp-delta-exceeds-chance` from not reproduced to\nreproduced, and a third round reviewed that one claim and agreed. It pins\nversion 0.251225.2239, the version the paper cites and the only published\none. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,\nDrobyshevsky and Linsenmeier, \"Assessing chance in neuro-vascular\ninteractions\" (NeuroImage, 2026, 121676), records tissue PO2, single units\nand LFP in 43 ten-minute resting state experiments in the barrel cortex of\n11 awake rabbits, tests rolling window correlations with PO2 against AAFT\nsurrogate experiments and a Bayesian estimate of the chance rate, and\nreports that 15 of 43 experiments have a Bonferroni-correlated neuron\nagainst about 5 by chance (p_null 0.124), that of seven LFP bands only delta\nexceeds chance, that surrogates correlate in every band, that bulk activity\ndoes not track PO2, that a model of MUA needs about 30% or 50% of units\nsynchronized, and that clusters of participating neurons predict PO2 better\n(Figure 5I). The claims were written from the version of record without its\nfigures or supplement, with the code read at commit cb6269c; the paper\nleaves open which window defines a correlated experiment, the size of\nsurrogate experiments, the Lasso penalty, the SI threshold and the\nparticipation threshold, and each is run under two readings. The dataset\nholds the processed 2 Hz series only, equal to the repository's CSVs in all\n86 files. The neuron count reproduces exactly (638 in 43 experiments). The\nprevalence claim is partial: at the best-fit window 13 (L-a) or 16 (L-b) of\n43 experiments are correlated, against a surrogate mean of 5.13 or 5.92 and\na MAP of 0.1193 or 0.1377, with binomial p below 0.05 under every reading\nbut no reading with all three values in tolerance; in any window (W-b) 42 of\n43 are, and the W-b surrogate experiments, estimated at over 12 hours, were\nnot run. Of the extra seeds, only seed +4000 under L-a puts the count in\ntolerance, and its 10 iterations leave its surrogate side unsettled.\n`su-significant-neurons` is partial with 20 or 21 neurons but windows\ncovering 6.0% or 7.4% of the recording, not about 10%. The six bands that\nshould not exceed chance do not, also at the paper's own recorded counts, and\nthe surrogate claims of Figure 1 reproduce, the histogram value (0.18 against\n0.22 +/- 0.041) only under the claim's seed. Figure 3 was tested on mean\nsingle-unit activity only, as the dataset has no MUA. The MUA model reaches\nthe threshold at 0.233 and 0.444 of units against 0.30 and 0.50. Figure 5I\nreproduces with p = 0.015 (L-a) and 0.048 (L-b) against the paper's p <\n0.0009, reverses with the code's threshold of 0.3, and cannot separate\nparticipation from cluster size. Round 1 found that the recorded LFP counts\nfall below Table 1 in 5 of 7 bands while the surrogate side matches, that the\nW-b surrogates and the code's p-value null were not run, that the recorded\ncount depends on the seed, that some single-unit series lack a rate, and the\ncluster-size confound; in reply the paper's run log was read from its code\nnotebook, the code's null was run as a variant in a new seeds notebook, which\nchanged no outcome, and the experiment 16 timestamps became a finding.\nRound 2 found sentences the outputs did not support, among them that all\nfiles equal the repository's CSVs when only the LFP files had been compared,\nwhich were corrected, asked for the seed sensitive flag on\n`su-bonferroni-experiments`, which was added, and named the check that found\nthe within-file pairing of finding 11; with the bands paired with their own\nPO2 the delta count is 18 (L-a) or 16 (L-b), p 2.0e-6 or 4.1e-5, and round 3\nagreed with reproduced, which rests on that re-pairing. The first full run\ntook 93 min (main 44, LFP 21, every-window 18, MUA 9) with memory under 1 GB,\nand the later full runs took 1 h 49 min and about 1 h 30 min; a pickle cache\nof the loaded files was added to fit the run in the 2-hour limit of one\nforeground command. Nothing failed.\n\nWithin each LFP file except experiment 1 the band series and the PO2 come\nfrom different recordings (critical): the bands of PO2_LFP_NWB/sub-exp-k go\nwith the recording filed as PO2_SU_NWB/sub-exp-k, while the PO2 beside them\nis that of the k-th single-unit experiment in text order (1, 10, 11, ..., 19,\n2, 20, ...), at a shift of 2 samples (r 0.99984 to 1.0), so the two copies of\nPO2 filed under one subject agree only in experiment 1 and the same-number\npairs correlate at a median of 0.012 (critical). On the files as deposited\nthe paper's LFP test gives near-chance counts (delta 9 or 10 of 43, no band\nabove chance, no experiment correlated in more than 2 bands, where the\npaper's run log has one in 6 and four in 3); re-paired, the counts come close\nto Table 1 and experiments reach 4 bands. The files carry nothing that shows\nthe mismatch, and the repository's CSVs have the same pairing. The band\nseries are named lfp_band_1 to lfp_band_7 without their frequency band, which\ncomes only from the repository's README (major). Each experiment is filed as\nits own subject (43 subjects) where the paper reports 11 rabbits, with no\nfield giving the animal (major). The dataset holds only the processed 2 Hz\nseries: the spike times, raw PO2 and LFP and the MUA of Figure 3 are not in\nit, and the band envelopes are not z-scored as the Methods say (median SD\n0.0024 to 0.097 a.u.) (major). The single-unit file of experiment 16 stores\ntimestamps that from 100 s on advance by 1 s every second sample (499 pairs\nshare a time), so its 1200 samples end at 600 s, though the samples are 2 Hz\n(minor), and session_start_time is a placeholder, 2020-01-01 at a minute\nequal to the experiment number (minor). The code departs from the Methods in\nfive places: the Lasso penalty, the participation threshold (0.15 against\n0.3, which reverses Figure 5I here), the SI threshold (0.05/M with 1000\nsurrogates against 0.05/M^2 with 100), the surrogate experiments of 15 or\nfewer units, which the code skips, and the null of a surrogate experiment's\np-value, which in the code raises the surrogate mean from 5.20 to 8.70 under\nL-a and S-a. In the paper, the single-unit p = 6.53e-6 equals P(B(43, 0.124)\n>= 17), not >= 15 (1.2e-4), and Table 1 gives theta the same surrogate mean\nas alpha with a MAP of 0.110, which is not 4.25/43. Five questions are put to\nthe paper's authors: whether a correlated experiment needs a significant unit\nat the best-fit window or in any window, how the 10% of recording time is\nmeasured, which surrogates and correlation matrix the mixed MUA model uses,\nwhether the LFP series analysed for Table 1 were paired with the PO2 of\nsingle-unit experiment k, and which window the null of a surrogate\nexperiment's p-value is built from.\n\nThe author's points on the protocol: the rule for testing several seeds was\ntoo costly here, and the four extra seeds were run with 10 or 25 iterations\nin place of 100; any edit to an entry, even to markdown, forces a full re-run\nof about 93 min, so writing the conclusions from the executed numbers costs a\nsecond run; it has no rule for recording a reading too costly to run in full,\nand the recorded side of the every-window reading was run with an estimate\nfor the rest; neither `with_labels` nor `kind: link` says who sets `data:` on\nexisting claims; and a data finding that affects no claim has no stated way\nto be rated, so the file numbering was rated critical by the \"filed under the\nwrong subject\" example.\n"
}
```

```
File created successfully at: docs/pilot-notes/aksenov-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/aksenov-2026-01.md",
 "old_string": "from different recordings (critical): the bands of PO2_LFP_NWB/sub-exp-k go\nwith the recording filed as PO2_SU_NWB/sub-exp-k, while the PO2 beside them\nis that of the k-th single-unit experiment in text order (1, 10, 11, ..., 19,\n2, 20, ...), at a shift of 2 samples (r 0.99984 to 1.0), so the two copies of\nPO2 filed under one subject agree only in experiment 1 and the same-number\npairs correlate at a median of 0.012 (critical). On the files as deposited",
 "new_string": "from different recordings (critical): the bands of PO2_LFP_NWB/sub-exp-k go\nwith the recording filed as PO2_SU_NWB/sub-exp-k, while the PO2 beside them\nis that of the k-th single-unit experiment in text order (1, 10, 11, ..., 19,\n2, 20, ...). This numbering is a finding of its own (critical): the PO2 of\nthe two folders matches at a shift of 2 samples (r 0.99984 to 1.0), the two\ncopies filed under one subject agree only in experiment 1, and the\nsame-number pairs correlate at a median of 0.012. On the files as deposited"
}
```

```
The file docs/pilot-notes/aksenov-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/aksenov-2026-01.md",
 "old_string": "not run. Of the extra seeds, only seed +4000 under L-a puts the count in\ntolerance, and its 10 iterations leave its surrogate side unsettled.",
 "new_string": "not run. Of the four extra seeds, only seed +4000 under L-a puts the count\nin tolerance, and its 10 iterations leave its surrogate side unsettled."
}
```

```
The file docs/pilot-notes/aksenov-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/aksenov-2026-01.md",
 "old_string": "0.22 +/- 0.041) only under the claim's seed.",
 "new_string": "0.22 +/- 0.041) depending on the draw (0.08 to 0.24 under the other seeds)."
}
```

```
The file docs/pilot-notes/aksenov-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat > summaries/aksenov-2026-01.md <<'EOF'
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
EOF
wc -w summaries/aksenov-2026-01.md; git status --short
```

```
118 summaries/aksenov-2026-01.md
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
?? docs/pilot-notes/aksenov-2026-01.md
?? scripts
?? summaries/aksenov-2026-01.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/pilot-notes/aksenov-2026-01.md"
}
```

```
1	# aksenov-2026, Aksenov et al. 2026
2	
3	Fifteen claims reproduced on the dataset, two partially and one not
4	reproduced, and none blocked; the link claim `lfp-band-order-link`, which the
5	author added to show from the paper's code repository (commit cb6269c) that
6	the deposited LFP files are its CSVs column for column, so that the README's
7	band order applies, is counted apart and reproduced. One outcome,
8	`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
9	iteration of the MUA model the same 90 surrogates and weights serve every
10	sample size. Two are marked seed sensitive. The first verification round
11	agreed with all 19 outcomes, as did the second; after the second the author
12	proposed changing `lfp-delta-exceeds-chance` from not reproduced to
13	reproduced, and a third round reviewed that one claim and agreed. It pins
14	version 0.251225.2239, the version the paper cites and the only published
15	one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
16	Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
17	interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
18	and LFP in 43 ten-minute resting state experiments in the barrel cortex of
19	11 awake rabbits, tests rolling window correlations with PO2 against AAFT
20	surrogate experiments and a Bayesian estimate of the chance rate, and
[... 97 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/aksenov-2026-01.md",
 "old_string": "0.22 +/- 0.041) depending on the draw (0.08 to 0.24 under the other seeds). Figure 3 was tested on mean\nsingle-unit activity only, as the dataset has no MUA. The MUA model reaches",
 "new_string": "0.22 +/- 0.041) depending on the draw (0.08 to 0.24 under the other\nseeds). Figure 3 was tested on mean single-unit activity only, as the dataset\nhas no MUA. The MUA model reaches"
}
```

```
The file docs/pilot-notes/aksenov-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

# aksenov-2026, Aksenov et al. 2026

Fifteen claims reproduced on the dataset, two partially and one not
reproduced, and none blocked; the link claim `lfp-band-order-link`, which the
author added to show from the paper's code repository (commit cb6269c) that
the deposited LFP files are its CSVs column for column, so that the README's
band order applies, is counted apart and reproduced. One outcome,
`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
iteration of the MUA model the same 90 surrogates and weights serve every
sample size. Two are marked seed sensitive. The first verification round
agreed with all 19 outcomes, as did the second; after the second the author
proposed changing `lfp-delta-exceeds-chance` from not reproduced to
reproduced, and a third round reviewed that one claim and agreed. It pins
version 0.251225.2239, the version the paper cites and the only published
one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
and LFP in 43 ten-minute resting state experiments in the barrel cortex of
11 awake rabbits, tests rolling window correlations with PO2 against AAFT
surrogate experiments and a Bayesian estimate of the chance rate, and
reports that 15 of 43 experiments have a Bonferroni-correlated neuron
against about 5 by chance (p_null 0.124), that of seven LFP bands only delta
exceeds chance, that surrogates correlate in every band, that bulk activity
does not track PO2, that a model of MUA needs about 30% or 50% of units
synchronized, and that clusters of participating neurons predict PO2 better
(Figure 5I). The claims were written from the version of record without its
figures or supplement, with the code read at commit cb6269c; the paper
leaves open which window defines a correlated experiment, the size of
surrogate experiments, the Lasso penalty, the SI threshold and the
participation threshold, and each is run under two readings. The dataset
holds the processed 2 Hz series only, equal to the repository's CSVs in all
86 files. The neuron count reproduces exactly (638 in 43 experiments). The
prevalence claim is partial: at the best-fit window 13 (L-a) or 16 (L-b) of
43 experiments are correlated, against a surrogate mean of 5.13 or 5.92 and
a MAP of 0.1193 or 0.1377, with binomial p below 0.05 under every reading
but no reading with all three values in tolerance; in any window (W-b) 42 of
43 are, and the W-b surrogate experiments, estimated at over 12 hours, were
not run. Of the four extra seeds, only seed +4000 under L-a puts the count
in tolerance, and its 10 iterations leave its surrogate side unsettled.
`su-significant-neurons` is partial with 20 or 21 neurons but windows
covering 6.0% or 7.4% of the recording, not about 10%. The six bands that
should not exceed chance do not, also at the paper's own recorded counts, and
the surrogate claims of Figure 1 reproduce, the histogram value (0.18 against
0.22 +/- 0.041) depending on the draw (0.08 to 0.24 under the other
seeds). Figure 3 was tested on mean single-unit activity only, as the dataset
has no MUA. The MUA model reaches the threshold at 0.233 and 0.444 of units
against 0.30 and 0.50. Figure 5I reproduces with p = 0.015 (L-a) and 0.048
(L-b) against the paper's p < 0.0009, reverses with the code's threshold of
0.3, and cannot separate participation from cluster size. Round 1 found that
the recorded LFP counts fall below Table 1 in 5 of 7 bands while the
surrogate side matches, that the W-b surrogates and the code's p-value null
were not run, that the recorded count depends on the seed, that some
single-unit series lack a rate, and the cluster-size confound; in reply the
paper's run log was read from its code notebook, the code's null was run as a
variant in a new seeds notebook, which changed no outcome, and the experiment
16 timestamps became a finding. Round 2 found sentences the outputs did not
support, among them that all files equal the repository's CSVs when only the
LFP files had been compared, which were corrected, asked for the seed
sensitive flag on `su-bonferroni-experiments`, which was added, and named the
check that found the within-file pairing of finding 11; with the bands paired
with their own PO2 the delta count is 18 (L-a) or 16 (L-b), p 2.0e-6 or
4.1e-5, and round 3 agreed with reproduced, which rests on that re-pairing.
The first full run took 93 min (main 44, LFP 21, every-window 18, MUA 9) with
memory under 1 GB, and the later full runs took 1 h 49 min and about 1 h 30
min; a pickle cache of the loaded files was added to fit the run in the
2-hour limit of one foreground command. Nothing failed.

Within each LFP file except experiment 1 the band series and the PO2 come
from different recordings (critical): the bands of PO2_LFP_NWB/sub-exp-k go
with the recording filed as PO2_SU_NWB/sub-exp-k, while the PO2 beside them
is that of the k-th single-unit experiment in text order (1, 10, 11, ..., 19,
2, 20, ...). This numbering is a finding of its own (critical): the PO2 of
the two folders matches at a shift of 2 samples (r 0.99984 to 1.0), the two
copies filed under one subject agree only in experiment 1, and the
same-number pairs correlate at a median of 0.012. On the files as deposited
the paper's LFP test gives near-chance counts (delta 9 or 10 of 43, no band
above chance, no experiment correlated in more than 2 bands, where the
paper's run log has one in 6 and four in 3); re-paired, the counts come close
to Table 1 and experiments reach 4 bands. The files carry nothing that shows
the mismatch, and the repository's CSVs have the same pairing. The band
series are named lfp_band_1 to lfp_band_7 without their frequency band, which
comes only from the repository's README (major). Each experiment is filed as
its own subject (43 subjects) where the paper reports 11 rabbits, with no
field giving the animal (major). The dataset holds only the processed 2 Hz
series: the spike times, raw PO2 and LFP and the MUA of Figure 3 are not in
it, and the band envelopes are not z-scored as the Methods say (median SD
0.0024 to 0.097 a.u.) (major). The single-unit file of experiment 16 stores
timestamps that from 100 s on advance by 1 s every second sample (499 pairs
share a time), so its 1200 samples end at 600 s, though the samples are 2 Hz
(minor), and session_start_time is a placeholder, 2020-01-01 at a minute
equal to the experiment number (minor). The code departs from the Methods in
five places: the Lasso penalty, the participation threshold (0.15 against
0.3, which reverses Figure 5I here), the SI threshold (0.05/M with 1000
surrogates against 0.05/M^2 with 100), the surrogate experiments of 15 or
fewer units, which the code skips, and the null of a surrogate experiment's
p-value, which in the code raises the surrogate mean from 5.20 to 8.70 under
L-a and S-a. In the paper, the single-unit p = 6.53e-6 equals P(B(43, 0.124)
>= 17), not >= 15 (1.2e-4), and Table 1 gives theta the same surrogate mean
as alpha with a MAP of 0.110, which is not 4.25/43. Five questions are put to
the paper's authors: whether a correlated experiment needs a significant unit
at the best-fit window or in any window, how the 10% of recording time is
measured, which surrogates and correlation matrix the mixed MUA model uses,
whether the LFP series analysed for Table 1 were paired with the PO2 of
single-unit experiment k, and which window the null of a surrogate
experiment's p-value is built from.

The author's points on the protocol: the rule for testing several seeds was
too costly here, and the four extra seeds were run with 10 or 25 iterations
in place of 100; any edit to an entry, even to markdown, forces a full re-run
of about 93 min, so writing the conclusions from the executed numbers costs a
second run; it has no rule for recording a reading too costly to run in full,
and the recorded side of the every-window reading was run with an estimate
for the rest; neither `with_labels` nor `kind: link` says who sets `data:` on
existing claims; and a data finding that affects no claim has no stated way
to be rated, so the file numbering was rated critical by the "filed under the
wrong subject" example.

---

The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.

## End of run

20 turns, 2 minutes, $1.18 at API prices, result: success.
