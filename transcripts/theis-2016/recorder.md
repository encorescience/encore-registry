# theis-2016 · recorder · run 49261549667

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py theis-2016; ls transcripts/theis-2016/; cat attempts/theis-2016-01.yaml; cat claims/theis-2016.yaml
```

```
<persisted-output>
Output too large (97.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ce98236-be94-4896-b743-4f205e837979/tool-results/b76en7km1.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:cai-3](http://crcns.org/data-sets/methods/cai-3) | [Theis et al. 2016](https://doi.org/10.1016/j.neuron.2016.04.014) | 5 | 6 | 3 | 9 | [`theis-2016`](entries/theis-2016) |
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
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -30 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ce98236-be94-4896-b743-4f205e837979/tool-results/bajbaxl1m.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ce98236-be94-4896-b743-4f205e837979/tool-results/bajbaxl1m.txt"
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
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ce98236-be94-4896-b743-4f205e837979/tool-results/b76en7km1.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	| [CRCNS:cai-3](http://crcns.org/data-sets/methods/cai-3) | [Theis et al. 2016](https://doi.org/10.1016/j.neuron.2016.04.014) | 5 | 6 | 3 | 9 | [`theis-2016`](entries/theis-2016) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author-revise-3-report.md
13	author-revise-3.md
14	author.md
15	claims-check-report.md
16	claims-check.md
17	claims-report.md
18	claims.md
19	verifier-1-report.md
20	verifier-1.md
[... 797 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ce98236-be94-4896-b743-4f205e837979/tool-results/b76en7km1.txt",
 "offset": 818,
 "limit": 80
}
```

```
818	  - claim: stm-insensitive-k-m
819	    agrees: true
820	    outcome: blocked
821	    reason: Yes on the label (other), no on the stated reason. The proposal's reason quotes a number this run no longer
822	      prints. The proposal cites dataset 1 at 41 minutes. Main cell 26 of the re-executed notebook prints 66 min for
823	      dataset 1 and 129 min for dataset 2, because its STM folds took 1708 s against 1084 s in round 2 (main cell 13).
824	      That puts dataset 1 above the 60-minute notebook limit the record cites. "Too large" is still not supported; the
825	      16 grid models are independent and can be split across notebooks. Main cell 26's dataset 3 estimate of 26 min
826	      matched the actual run of 1425 s (checks cell 8), so the estimates are sound. The main notebook itself ran 62.7
827	      min (cell 28), so the limit is not a hard stop. The block is therefore a choice (other), but the reason should
828	      give this run's figures. Checks cell 9 and the record also misquote checks cell 8; dataset 4 smallest p is
829	      0.0312, not 0.0156; dataset 3 span is 0.0262 and 2 SEM is 0.0099; dataset 3 has two significant pairs, not
830	      three; and the two-sided variant leaves no pair on dataset 4. Neither reading holds on datasets 3 or 4 in either
831	      run.
832	    response: Changed to blocked, other. The final run of this revision moved the figures again (the fits are not
833	      bit-identical between runs). Main cell 26 now prints 56 minutes for dataset 1 and 109 for dataset 2, so dataset
834	      1 fits the 60-minute limit and dataset 2 does not; in both runs the grid could be split across notebooks. Checks
835	      cell 8 now prints dataset 4 span 0.0186 against 2 SEM 0.0120 with smallest p 0.0156 (two pairs, one remaining
836	      two-sided), and dataset 3 span 0.0255 against 2 SEM 0.0099 with one pair (p = 0.0164). The notes and checks
837	      cell 9 quote this run and say what the verifier's run gave. Neither reading holds 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -E "^- id:|^  id:|^    source:|^  source:|^  statement:|^  where:|^  location:" claims/theis-2016.yaml | head -100; grep -n -B2 -A12 'cai-3' targets/dandisets.json
```

```
98:- id: table1-datasets
99:  statement: The benchmark comprises 90 traces from 73 neurons with more than 100,000 spikes, in
103:  source: Results, Benchmarking spike inference algorithms on experimental data, paragraph 1;
178:- id: fig2a-stm-best-correlation
179:  statement: On each of the four anesthetized or ex vivo datasets, the STM reconstructs the true
182:  source: Results, Supervised learning sets benchmark, paragraph 2; Figure 2a
194:- id: fig2b-stm-best-information-gain
195:  statement: On each of the four anesthetized or ex vivo datasets, the STM gains more information
197:  source: Results, Supervised learning sets benchmark, paragraph 2; Figure 2b
204:- id: stm-correlation-improvement
205:  statement: Across all 75 recordings, the median improvement in correlation of the STM over its
208:  source: Results, Supervised learning sets benchmark, paragraph 2
253:- id: stm-information-improvement
254:  statement: The STM explains 6.8 (5.0 to 7.7) percent points more of the marginal entropy than
256:  source: Results, Supervised learning sets benchmark, paragraph 2
292:- id: figs1-auc-similar
293:  statement: In AUC the STM performs about the same as SI08 and PP13, with median differences of
295:  source: Results, Supervised learning sets benchmark, paragraph 3; Figure S1
324:- id: figs1-stm-svm-auc
325:  statement: An SVM trained on the STM's features (STM+) reaches a higher AUC than SI08 on three of
[... 53 more lines not kept]
```

**Agent**

I've read the five most recent notes, the attempt record and the claims list. Next I'm checking the dataset's entry in the targets file and the reports.

**Agent calls Bash**

```bash
cd  grep -n -i -E 'cai-3|theis' targets/dandisets.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));
items=d if isinstance(d,list) else d.get('dandisets',d)
print(type(d), len(items))
for x in (items if isinstance(items,list) else items.values()):
  s=json.dumps(x)
  if 'cai-3' in s or 'theis' in s.lower(): print(json.dumps(x,indent=1))
"; wc -w transcripts/theis-2016/*-report.md
```

```
<class 'dict'> 5
  824 transcripts/theis-2016/author-report.md
  703 transcripts/theis-2016/author-revise-1-report.md
  576 transcripts/theis-2016/author-revise-2-report.md
  509 transcripts/theis-2016/author-revise-3-report.md
  445 transcripts/theis-2016/claims-check-report.md
  676 transcripts/theis-2016/claims-report.md
 1673 transcripts/theis-2016/verifier-1-report.md
 1549 transcripts/theis-2016/verifier-2-report.md
 1002 transcripts/theis-2016/verifier-3-report.md
 7957 total
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d.keys()))
for k,v in d.items():
  if not isinstance(v,(list,dict)): print(k,v)
  else: print(k,type(v),len(v), json.dumps(v if isinstance(v,dict) else v[:1])[:600])
"; grep -c crcns targets/dandisets.json
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
schema_version 1
generated 2026-12-08T09:25:19+00:00
source https://api.dandiarchive.org/api
counts <class 'dict'> 5 {"public_dandisets": 691, "with_a_paper": 374, "with_a_published_version": 325, "papers": 387, "converted_by_catalystneuro": 52}
targets <class 'list'> 374 [{"dandiset": "000003", "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "published_version": "0.261122.2143", "asset_count": 101, "size_gb": 1887.65, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Mus musculus - House mouse"], "approaches": ["behavioral approach", "electrophysiological approach"], "papers": [{"doi": "10.1016/j.neuron.2016.12.011", "title": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "relation": "IsDescribedBy", "resource_type": "JournalArticle"
0
```

**Agent**

The dataset is from CRCNS, and the targets file only lists DANDI datasets, so it has no entry for cai-3 and no `catalystneuro` field. I'll leave out the conversion sentence. Now reading the reports.

**Agent calls Bash**

```bash
cd transcripts/theis-2016; for f in author-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-report.md
I finished steps 1 to 5 of the Author section for theis-2016 and ran the handover (step 6). Four claims were tested; the other 18 are blocked, mostly because the paper's six competing algorithms could not be run. `python tools/entry.py check` and `all` report 0 errors and both notebooks pass. The handover package is in `executed/theis-2016/handover/`. Nothing is committed.

One error is still in the entry. The notebook header and the `spikeinf.py` docstring say the paper's model library (cmt) "does not build here". That was never tried: the `cmt` on PyPI turned out to be an unrelated package, and I did not try building the original from source. Fixing the text would have needed a fresh 64-minute run, which did not fit before the deadline. The attempt record states the correction (fig4-stm-better-than-lnp deviations), so it can be fixed in the revision round.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| table1-datasets | not reproduced: the data set holds 60 recordings of 50 cells against the paper's 90 traces of 73 neurons; rates also differ for datasets 2 and 5 |
| fig3-correlation-decays-with-bin-width | reproduced, but only the STM of the paper's seven algorithms was run; LNP, both networks and the raw trace agree |
| fig4-stm-better-than-lnp | partially reproduced: significant on datasets 1–3, not on dataset 4 (6 traces; p = 0.078 for correlation, 0.5 for information gain) |
| fig4-nn-marginal-gain | reproduced under reading (b), where the network's gain stays inside 2 SEM; reading (a) fails, since some one-sided tests are significant |
| stm-insensitive-k-m | blocked, too_large: run on dataset 4 only, where neither reading holds; datasets 1–3 would take about 341 min |
| fig5a, fig5b (training set size) | blocked, too_large: about 29.6 h estimated |
| fig7f-motion-no-impairment | blocked, data_missing: there is no ball velocity in the files |
| fig2a, fig2b, stm-correlation-improvement, stm-information-improvement, figs1-auc-similar, f
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/theis-2016; for f in claims-report.md claims-check-report.md verifier-1-report.md; do echo "=== $f"; cat $f; done
```

```
=== claims-report.md
I wrote `claims/theis-2016.yaml` with 23 claims. The quote checker reports 23 claims, 23 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Main paper:** the accepted author manuscript from PubMed Central (PMC4888799), with Results, Discussion, Methods, the legends of Figures 1 to 8, and Tables 1 and 2.
- **Supplement:** the publisher's Supplemental Information (mmc1.pdf), read as text: the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.
- **Code:** github.com/lucastheis/c2s at commit 9f12398. It holds only the STM method (the paper's new algorithm): preprocessing, training, leave-one-cell-out and evaluation. It has no code for the other algorithms, the figures, the statistics, the training-set-size analysis or the simulations.

**Counts**
- 23 claims, all with quotes and all with criteria.
- 3 claims have statistics: 6 entries, all 95% confidence intervals (the correlation, information-gain and AUC differences). These give the 12 values the checker counted.
- 8 claims have expected values.
- One claim is `data: elsewhere`: the Svoboda lab data, which by its description is CRCNS cai-1. The paper gives no identifier for it.
- The simulated-data claim (Fig. 8b) does not use the dataset.

**Details left open, and the readings named**
1. **Competitor algorithms.** The parameter grids for VP10 (54 sets), YF06 (66 sets), OD13 and SI08 are not listed, and the paper published no code for PP13, YF06 or SI08. Readings: (a) public implementations of the same methods with grids over the named parameters; (b) compare against VP10, VP09 and OD13 only.
2. **"Next best competitor"** in the Wilcoxon test is read as the one with the highest mean in that dataset.
3. **"Across all recordings"** is read as the 75 traces pooled. For the information-gain improvement the summary is open: (a) median of per-trace differences; (b) pooled relative gain, bootstrapped; (c) mean of the per-dataset differences.
4. 
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/theis-2016; sed -n '/\*\*B/,$p' verifier-2-report.md; echo ======; sed -n '1,200p' verifier-3-report.md | tail -40
```

```
======
**Verifier report, round 3: theis-2016-01 (CRCNS cai-3)**

The claims file has 24 claims and the attempt record gives 24 outcomes. Six of them carry a `proposed` change, and I reviewed only those six. Cell indices refer to the re-executed notebooks.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| stm-correlation-improvement | blocked, methods_underspecified (now not_reproduced) | Yes | — | Competitors cell 11 gives medians of +0.178 [0.133, 0.201] over SI08 and +0.248 [0.215, 0.263] over PP13, and both come from the data. Competitors cell 8 shows the two substitutes are not what the paper describes. The paper (Results, paragraph 2) calls SI08 and PP13 the STM's "two closest competitors". Here they rank fourth and fifth of five on every dataset, below YF06 and VP10. The paper's 0.12 and 33% imply an SI08 correlation of about 0.36. Here the median is about 0.29 (61% relative). So the result measures the substitutes, and PP13, YF06 and SI08 were not published with the paper. Read literally, the criterion still accepts substitutes: open detail 1, reading (a), allows public implementations, and "blocked" is reserved for when there are none. The block is therefore a judgement beyond the letter of the criterion. I accept it because the paper's own text shows the substitutes fail its description. |
| stm-information-improvement | blocked, methods_underspecified (now partially_reproduced) | Yes, with a caveat | — | Competitors cell 14 gives 6.2, 7.1 and 7.4 percent points over SI08, inside 5.0 to 7.7, and 18.5, 16.7 and 17.1 over PP13 (AR(1): 16.1 to 14.3), outside 8.1 to 12.1. The reason is the same as for stm-correlation-improvement. Caveat: the proposal blocks a claim whose SI08 half matched. That is the opposite of choosing to reach a result, but the match over SI08 cannot be taken as evidence for the paper with a substitute this weak in correlation. |
| figs1-auc-similar | blocked, methods_underspecified (now not_
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/theis-2016; grep -n -i -E "^\*\*|^#|critical|severity|rating" verifier-2-report.md | head -40
```

```
1:**Verifier report, round 2: theis-2016-01 (CRCNS cai-3)**
3:### 1. Outcomes
34:### 2. Text against outputs
36:**Main notebook**
51:**Checks notebook**
60:**Competitors notebook**
71:**Attempt record notes** (beyond those above)
83:**README**: "about 61 minutes", "about 40 minutes" and "about 35 minutes": the printed run times are 42.6, 25.6 and 20.9 min.
85:**Round-1 reasons in the record**: the `verifications` block restates them faithfully and in substance as I gave them.
87:### 3. Round-1 points
101:**Still open and bearing on a conclusion:**
108:### 4. Critical findings
110:No finding in the attempt record is rated `critical`. The others check out:
115:- Finding 4 has no severity, which is appropriate for `methods_unavailable`.
117:I agree with all these ratings.
```

**Agent calls Bash**

```bash
cd  sed -n 897,1000p claims/theis-2016.yaml 2>/dev/null; sed -n 20,97p claims/theis-2016.yaml
```

```
# It holds the STM method: c2s/c2s.py with preprocess (robust linear detrending with a three-scale
# Gaussian scale mixture, normalisation to the 5th and 80th percentiles, scipy.signal.resample to
# 100 Hz), train (1000 ms windows, PCA keeping 95% of the variance, STM with 3 components and 2
# quadratic features, 4 models averaged geometrically), predict, and evaluate (correlation, AUC and
# information gain after summing non-overlapping groups of 10 ms bins); scripts c2s-leave-one-out.py
# (holds out all traces sharing a cell_num together, so the segments of one cell are never split
# between training and test) and c2s-evaluate.py (default bin factors 1, 2, 3, 4, 5, 10, 15, 20,
# 25, 30, 40, 50 of 10 ms, that is 10 to 500 ms; results per trace, unweighted by default). It
# holds no code for the other algorithms, the figures, the statistics, the training-set-size
# analysis or the simulations. The other algorithms come from the paper's footnotes and Methods:
# VP10 https://github.com/jovo/fast-oopsi, VP09 https://github.com/jovo/smc-oopsi, OD13
# http://www.commsp.ee.ic.ac.uk/%7Epld/software//ca_transient.zip; PP13 and YF06 were Matlab code
# "provided by the authors", and SI08 was re-implemented by the paper's authors; none of these
# three is published by the paper.
#
# Data the paper used (Table 1; Results, Benchmarking spike inference algorithms; Methods and
# Supplementary Experimental Procedures). Simultaneous two-photon calcium imaging and loose-patch
# (juxtacellular) spike recordings, spikes extracted by thresholding, all resampled to 100 Hz.
# Dataset 1, V1 layer 2/3 of anesthetized mice, OGB-1, 3D AOD scanning at 322.5 +- 53.2 Hz, 16
# neurons, 19,876 spikes. Dataset 2, anesthetized V1, OGB-1, 2D galvo at 11.8 +- 0.9 Hz, 31
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "spike.triggered|STM \(" claims/theis-2016.yaml | head -5; sed -n 1,19p claims/theis-2016.yaml | tail -8; sed -n 87,107p transcripts/theis-2016/verifier-2-report.md
```

```
59:# percentile is 0 and the 80th is 1. STM (Methods, Supervised learning; c2s train and
# Figures 2 to 8 could not be read; no claim rests on a value read from a figure. The supplement
# PDF could not be rendered here, so the algorithm subsets named only in the legends of Figures
# 6, 7 and S5 ("see legend for color code") are not known (open detail 4 below).
# Figure numbering in the manuscript text is off by one for the artificial data: the Results
# cite "Fig. 7" for them, the Discussion and the legends make them Figure 8; the claims use
# Figure 8.
#
# Code: the paper links https://github.com/lucastheis/c2s (read at commit 9f12398a33a1, 2016-12-23).
### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Competitors never attempted | Largely resolved: four of six now run. VP09 and OD13 rest only on a PATH check, with no install attempt. |
| 2. Compute estimates | Fixed in the notebook (cell 26) and dataset 3 was run. The record and text still quote the old, larger figures, and dataset 1 at 41 min was affordable. |
| 3. STM under-convergence | Unresolved, but disclosed. It does not change an outcome. |
| 4. Two-condition SEM | Resolved: variant shown and the outcome marked assumed. The text miscounts it (section 2). |
| 5. k-m test direction and correction | Resolved (two-sided and Bonferroni variants). |
| 6. Lag | Resolved (discussed; minor finding). |
| 7. Dataset 4 spike times | Resolved (finding). |
[... 9 more lines not kept]
```

**Agent**

I have what I need. The verdict: 5 reproduced, 6 partial, 3 not reproduced and 9 blocked. A third verification round agreed with all six proposed changes. Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/theis-2016-01.md",
 "content": "# theis-2016, Theis et al. 2016\n\nFive claims reproduced, six partially, three not reproduced and nine blocked,\nthree as `methods_underspecified`, two as too large to run, two as not\nrunnable, one for missing data and one, `stm-insensitive-k-m`, for other\nreasons; `figs6-svoboda-on-par`, on the Svoboda lab data (CRCNS cai-1,\n`data: elsewhere`), is counted apart and is blocked, as those data were not\nloaded. Twelve outcomes rest on an assumption, most on reading (a) of open\ndetail 1, that public implementations or rebuilds from the Methods stand in\nfor the competing algorithms, and `figs1-stm-svm-auc` is seed sensitive. The\nfirst verification round agreed with 6 of the 24 outcomes: it gave 16 claims\nthe record had blocked as not runnable as blocked by choice, since no\ncompetitor had been tried, `stm-insensitive-k-m` as blocked for other reasons\nwhere the record had too large, and `fig3-correlation-decays-with-bin-width`\nas partially reproduced where the record had reproduced; the author ran four\ncompetitors and kept the last as reproduced. The second round agreed with 21\nof 24 and gave `stm-insensitive-k-m`, `fig6-generalization` and\n`fig7de-awake-generalization` as blocked for other reasons where the record\nhad too large; the author ran the two generalization claims and proposed six\nchanges, and a third round reviewed those six and agreed with all of them. The\ndata set is unversioned and pinned as such, with the MD5 of its data.zip\nchecked. The paper, Theis, Berens, Froudarakis et al., \"Benchmarking Spike Rate\nInference in Population Calcium Imaging\" (Neuron 90(3), 471-482), compares\nspike inference algorithms on five datasets of simultaneous two-photon calcium\nimaging and loose-patch spike recordings, and reports that its supervised\nmodel, the STM, beats six published algorithms in correlation and information\ngain on the four anesthetized and ex vivo datasets, that it generalizes to new\ndatasets and to awake data, that a neural network gains little over it, and\nthat performance on simulated data does not predict performance on real data.\nThe claims were written from the accepted manuscript in PubMed Central and the\nsupplement read as text, without the figures. The paper's code (c2s) holds\nonly the STM, which was re-implemented in numpy, as c2s needs the C++ library\ncmt, and stopped at 200 L-BFGS iterations against c2s's 3000; VP10 and the\npublished successor of PP13 were run through OASIS (oasis-deconv 0.3.2), YF06\nand SI08 were rebuilt from the Methods, and VP09 and OD13, Matlab code only,\nwere not run. The STM is best in information gain on all four datasets and in\ncorrelation on three, with YF06 at 0.432 against the STM's 0.428 on dataset 3.\nTrained on the other three datasets it has the highest mean correlation and\ninformation gain on each, but on the awake dataset 5 YF06 is above it on all 9\ntraces (0.376 against 0.316, p = 0.002). The networks' gain stays within the\nfigure's error bar, though only with the three-model error bar, and the STM is\nabove the LNP model everywhere but not significantly on dataset 4 (6 traces).\nOn dataset 1 the STM's correlation reaches 0.4 at 21.1 ms against the paper's\n17. The three claims on the size of the STM's lead over SI08 and PP13 are\nblocked: the paper calls them its two closest competitors, but the substitutes\nreach a mean correlation of 0.268 to 0.381 and 0.142 to 0.257 against the\nSTM's 0.428 to 0.499, so the result measures the substitutes; the third round\naccepted the block as a judgement beyond the letter of the criterion. The\ntraining-set claims were estimated at about 14.6 h, the K and M grid was run\non datasets 4 and 3, where neither reading holds, and datasets 1 and 2 were\nleft out by choice, and the simulated-data claims need VP09 and OD13. Round 1\nalso found the compute estimates overstated, the STM under-converged and the\nnetworks' outcome resting on the error bar; round 2 found numbers the outputs\ndid not print, among them a fold time of 1768 s, and that the substitutes are\nfar weaker than the paper's; in reply SI08 and STM+ were run under five seeds,\nwhich made `figs1-stm-svm-auc` seed sensitive. The STM fits are not\nbit-identical between runs, so third decimals moved from round to round. The\nauthor's session took about 3 h 10 min, with 64 minutes for the first full\nrun. The full run of round 1 did not finish within the 2-hour command limit,\nand in round 2 a background run was killed by the sandbox, which lost about\n110 minutes, so only the changed notebooks were re-executed; in the final\nrevision the four notebooks were run one after another in the foreground (58,\n33, 35 and 12 minutes) and the run stamp was written by hand with the tool's\nown hash functions.\n\nThe data set holds 60 recordings of 50 cells (63,322 spikes), against the 90\ntraces of 73 neurons (more than 100,000 spikes) of the paper's Table 1, fewer\nin each of the five datasets (major): its descriptor (version 0.8, 2016) says\nthe rest was set aside as the test set of a competition and would be released\nwhen it ended, and it is not in the bucket, which holds one data.zip. Every\ncomparison runs on fewer cells, and the rates of dataset 2 (1.82 against 2.47\nspikes/s) and dataset 5 (5.79 against 4.87) differ from the paper's. The awake\ndataset 5 has no ball velocity or motion annotation, so the moving and\nstationary periods of Figure 7f cannot be told apart (major). In three dataset\n4 recordings `spike_times` holds 41 spikes that the binned `spikes` train does\nnot, 35 before the start of the calcium trace (down to -1483 ms) and 6 after\nits end, so counting from the times gives 8527 spikes for dataset 4 and from\nthe trains 8486 (minor). In 15 of the 27 recordings of datasets 2 and 4 the\ncross-correlation of spikes with calcium increments peaks 40 to 80 ms before\nthe spikes, which the descriptor does not explain; it does not affect the\npaper's 1 s windows (minor). No recording is deposited twice. In the paper,\nthe awake claim gives 75 traces from 70 cells for the training data where\nTable 1 gives 67 cells, and the Results cite Figure 7 for the artificial data\nof Figure 8. One question is put to the paper's authors: which of the six\ncompeting algorithms they would release, as PP13, YF06 and SI08 were not\npublished with the paper, and which hyperparameter grids they searched.\n\nThe author's points on the protocol: the rule of one generator per claim does\nnot fit model fits shared by several claims, and the seed of\n`fig4-stm-better-than-lnp` was used for them; running every fit under five\nseeds would cost five times the compute, so seeds were varied on dataset 4\nonly; it does not say how to block a claim whose software is unpublished or\nMatlab only when the Methods describe it; when a criterion is met on any one\ndataset and only some datasets could be run and fail, no outcome fits; the\n60-minute notebook limit forced the work into several notebooks; and writing\nthe conclusions as markdown in the notebook makes a long notebook need two full\nruns.\n"
}
```

```
File created successfully at: docs/pilot-notes/theis-2016-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/theis-2016-01.md",
 "content": "The paper's central result, that its supervised STM model infers spikes from calcium better than published algorithms, largely held up against the four of six competitors that could be run: it was best in information gain on all four anesthetized and ex vivo datasets, in correlation on three, and stayed best when trained on other datasets. On the awake data it did not, as a rebuilt YF06 beat it on all 9 traces. The size of its lead over SI08 and PP13, which the paper calls its closest competitors, could not be tested, because the stand-ins built here are much weaker than the paper's. The training-set and simulated-data analyses were not run. The data set holds 60 of the paper's 90 recordings, the rest withheld for a competition.\n"
}
```

```
File created successfully at: summaries/theis-2016-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/theis-2016-01.md; grep -c -E "—|rather|\*\*" summaries/theis-2016-01.md docs/pilot-notes/theis-2016-01.md; git status --short
```

```
128 summaries/theis-2016-01.md
summaries/theis-2016-01.md:0
docs/pilot-notes/theis-2016-01.md:0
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
?? docs/pilot-notes/theis-2016-01.md
?? scripts
?? summaries/theis-2016-01.md
```

**Agent**

The summary is 128 words, over the 120 limit, so I'm shortening it.

**Agent calls Write**

```json
{
 "file_path": "summaries/theis-2016-01.md",
 "content": "The paper's central result, that its supervised STM model infers spikes from calcium better than published algorithms, largely held up against the four of six competitors that could be run: it was best in information gain on all four anesthetized and ex vivo datasets, in correlation on three, and stayed best when trained on other datasets. On the awake data it did not, as a rebuilt YF06 beat it on all 9 traces. Its lead over SI08 and PP13, the paper's closest competitors, could not be tested, because the stand-ins built here are much weaker than the paper's. The training-set and simulated-data analyses were not run. The data set holds 60 of the paper's 90 recordings.\n"
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/theis-2016-01.md
```

```
116 summaries/theis-2016-01.md
```

**Agent**

The summary also uses more than two numbers, so I'm cutting them down.

**Agent calls Write**

```json
{
 "file_path": "summaries/theis-2016-01.md",
 "content": "The paper's central result, that its supervised STM model infers spikes from calcium better than published algorithms, largely held up against the competitors that could be run: it was best in information gain on every anesthetized and ex vivo dataset, in correlation on all but one, and stayed best when trained on other datasets. On the awake data it did not, as a rebuilt YF06 beat it on every trace. Its lead over SI08 and PP13, the paper's closest competitors, could not be tested, because the stand-ins built here are much weaker than the paper's, and two Matlab-only algorithms were not run. The training-set and simulated-data analyses were not run either. The data set holds 60 of the paper's 90 recordings.\n"
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/theis-2016-01.md
```

```
121 summaries/theis-2016-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/theis-2016-01.md",
 "old_string": "The training-set and simulated-data analyses were not run either.",
 "new_string": "The training-set and simulated-data analyses were not run."
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/theis-2016-01.md
```

```
120 summaries/theis-2016-01.md
```

**Agent**

Still at 120 words, so one more cut to get under the limit.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/theis-2016-01.md",
 "old_string": "On the awake data it did not, as a rebuilt YF06 beat it on every trace.",
 "new_string": "On the awake data it did not: a rebuilt YF06 beat it on every trace."
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/theis-2016-01.md",
 "old_string": "because the stand-ins built here are much weaker",
 "new_string": "as the stand-ins built here are much weaker"
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/theis-2016-01.md",
 "old_string": "largely held up against the competitors that could be run",
 "new_string": "largely held up against the competitors run"
}
```

```
The file summaries/theis-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/theis-2016-01.md; cat summaries/theis-2016-01.md
```

```
116 summaries/theis-2016-01.md
The paper's central result, that its supervised STM model infers spikes from calcium better than published algorithms, largely held up against the competitors run: it was best in information gain on every anesthetized and ex vivo dataset, in correlation on all but one, and stayed best when trained on other datasets. On the awake data it did not: a rebuilt YF06 beat it on every trace. Its lead over SI08 and PP13, the paper's closest competitors, could not be tested, as the stand-ins built here are much weaker than the paper's, and two Matlab-only algorithms were not run. The training-set and simulated-data analyses were not run. The data set holds 60 of the paper's 90 recordings.
```

**Agent**

I wrote the notes in `docs/pilot-notes/theis-2016-01.md` and the summary in `summaries/theis-2016-01.md`; nothing else was changed and nothing is committed. `targets/dandisets.json` has no entry for CRCNS cai-3, so there is no `catalystneuro` field and the notes leave out the conversion sentence.

# theis-2016, Theis et al. 2016

Five claims reproduced, six partially, three not reproduced and nine blocked, three as `methods_underspecified`, two as too large to run, two as not runnable, one for missing data and one, `stm-insensitive-k-m`, for other reasons; `figs6-svoboda-on-par`, on the Svoboda lab data (CRCNS cai-1, `data: elsewhere`), is counted apart and is blocked, as those data were not loaded. Twelve outcomes rest on an assumption, most on reading (a) of open detail 1, that public implementations or rebuilds from the Methods stand in for the competing algorithms, and `figs1-stm-svm-auc` is seed sensitive. The first verification round agreed with 6 of the 24 outcomes: it gave 16 claims the record had blocked as not runnable as blocked by choice, since no competitor had been tried, `stm-insensitive-k-m` as blocked for other reasons where the record had too large, and `fig3-correlation-decays-with-bin-width` as partially reproduced where the record had reproduced; the author ran four competitors and kept the last as reproduced. The second round agreed with 21 of 24 and gave `stm-insensitive-k-m`, `fig6-generalization` and `fig7de-awake-generalization` as blocked for other reasons where the record had too large; the author ran the two generalization claims and proposed six changes, and a third round reviewed those six and agreed with all of them. The data set is unversioned and pinned as such, with the MD5 of its data.zip checked. The paper, Theis, Berens, Froudarakis et al., "Benchmarking Spike Rate Inference in Population Calcium Imaging" (Neuron 90(3), 471-482), compares spike inference algorithms on five datasets of simultaneous two-photon calcium imaging and loose-patch spike recordings, and reports that its supervised model, the STM, beats six published algorithms in correlation and information gain on the four anesthetized and ex vivo datasets, that it generalizes to new datasets and to awake data, that a neural network gains little over it, and that performance on simulated data does not predict performance on real data. The claims were written from the accepted manuscript in PubMed Central and the supplement read as text, without the figures. The paper's code (c2s) holds only the STM, which was re-implemented in numpy, as c2s needs the C++ library cmt, and stopped at 200 L-BFGS iterations against c2s's 3000; VP10 and the published successor of PP13 were run through OASIS (oasis-deconv 0.3.2), YF06 and SI08 were rebuilt from the Methods, and VP09 and OD13, Matlab code only, were not run. The STM is best in information gain on all four datasets and in correlation on three, with YF06 at 0.432 against the STM's 0.428 on dataset 3. Trained on the other three datasets it has the highest mean correlation and information gain on each, but on the awake dataset 5 YF06 is above it on all 9 traces (0.376 against 0.316, p = 0.002). The networks' gain stays within the figure's error bar, though only with the three-model error bar, and the STM is above the LNP model everywhere but not significantly on dataset 4 (6 traces). On dataset 1 the STM's correlation reaches 0.4 at 21.1 ms against the paper's 17. The three claims on the size of the STM's lead over SI08 and PP13 are blocked: the paper calls them its two closest competitors, but the substitutes reach a mean correlation of 0.268 to 0.381 and 0.142 to 0.257 against the STM's 0.428 to 0.499, so the result measures the substitutes; the third round accepted the block as a judgement beyond the letter of the criterion. The training-set claims were estimated at about 14.6 h, the K and M grid was run on datasets 4 and 3, where neither reading holds, and datasets 1 and 2 were left out by choice, and the simulated-data claims need VP09 and OD13. Round 1 also found the compute estimates overstated, the STM under-converged and the networks' outcome resting on the error bar; round 2 found numbers the outputs did not print, among them a fold time of 1768 s, and that the substitutes are far weaker than the paper's; in reply SI08 and STM+ were run under five seeds, which made `figs1-stm-svm-auc` seed sensitive. The STM fits are not bit-identical between runs, so third decimals moved from round to round. The author's session took about 3 h 10 min, with 64 minutes for the first full run. The full run of round 1 did not finish within the 2-hour command limit, and in round 2 a background run was killed by the sandbox, which lost about 110 minutes, so only the changed notebooks were re-executed; in the final revision the four notebooks were run one after another in the foreground (58, 33, 35 and 12 minutes) and the run stamp was written by hand with the tool's own hash functions.

The data set holds 60 recordings of 50 cells (63,322 spikes), against the 90 traces of 73 neurons (more than 100,000 spikes) of the paper's Table 1, fewer in each of the five datasets (major): its descriptor (version 0.8, 2016) says the rest was set aside as the test set of a competition and would be released when it ended, and it is not in the bucket, which holds one data.zip. Every comparison runs on fewer cells, and the rates of dataset 2 (1.82 against 2.47 spikes/s) and dataset 5 (5.79 against 4.87) differ from the paper's. The awake dataset 5 has no ball velocity or motion annotation, so the moving and stationary periods of Figure 7f cannot be told apart (major). In three dataset 4 recordings `spike_times` holds 41 spikes that the binned `spikes` train does not, 35 before the start of the calcium trace (down to -1483 ms) and 6 after its end, so counting from the times gives 8527 spikes for dataset 4 and from the trains 8486 (minor). In 15 of the 27 recordings of datasets 2 and 4 the cross-correlation of spikes with calcium increments peaks 40 to 80 ms before the spikes, which the descriptor does not explain; it does not affect the paper's 1 s windows (minor). No recording is deposited twice. In the paper, the awake claim gives 75 traces from 70 cells for the training data where Table 1 gives 67 cells, and the Results cite Figure 7 for the artificial data of Figure 8. One question is put to the paper's authors: which of the six competing algorithms they would release, as PP13, YF06 and SI08 were not published with the paper, and which hyperparameter grids they searched.

The author's points on the protocol: the rule of one generator per claim does not fit model fits shared by several claims, and the seed of `fig4-stm-better-than-lnp` was used for them; running every fit under five seeds would cost five times the compute, so seeds were varied on dataset 4 only; it does not say how to block a claim whose software is unpublished or Matlab only when the Methods describe it; when a criterion is met on any one dataset and only some datasets could be run and fail, no outcome fits; the 60-minute notebook limit forced the work into several notebooks; and writing the conclusions as markdown in the notebook makes a long notebook need two full runs.

---

The paper's central result, that its supervised STM model infers spikes from calcium better than published algorithms, largely held up against the competitors run: it was best in information gain on every anesthetized and ex vivo dataset, in correlation on all but one, and stayed best when trained on other datasets. On the awake data it did not: a rebuilt YF06 beat it on every trace. Its lead over SI08 and PP13, the paper's closest competitors, could not be tested, as the stand-ins built here are much weaker than the paper's, and two Matlab-only algorithms were not run. The training-set and simulated-data analyses were not run. The data set holds 60 of the paper's 90 recordings.

## End of run

28 turns, 2 minutes, $1.28 at API prices, result: success.
