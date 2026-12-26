# kong-2021 · recorder · run 51862254721

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls -la transcripts/kong-2021 summaries | head -40; python tools/readme_row.py kong-2021; cat attempts/kong-2021-01.yaml
```

```
<persisted-output>
Output too large (147.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/br5r3cnmb.txt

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
cat claims/kong-2021.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '2z34tmpn0' in json.dumps(o) and not any(isinstance(v,(dict,list)) and '2z34tmpn0' in json.dumps(v) for v in o.values()): print(json.dumps(o,indent=1))
        else:
            for k,v in o.items():
                if '2z34tmpn0' in k: print(k,json.dumps(v,indent=1))
                w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (74.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/b2g3la86x.txt

Preview (first 2KB):
# Claims for Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files. The dataset (Dryad 2z34tmpn0) was known only by the title the paper's reference gives it,
# "BA-dHPC simultaneous recording", which points to the recordings of Figures 1 and 2.
#
# Text read: the version of record, JATS XML from PubMed Central (PMC8500711) flattened to text, with
# the main text, the Methods, Appendix 1 and all figure, figure supplement and appendix legends. No
# PDF was supplied, so no figure was seen and values shown only in a plot are not recorded here.
# Supplementary file 1 (tables 1A to 1F) was NOT supplied; only its captions are in the text. The
# findings below are stated, with their p-values, in the main text and legends, so they do not need
# it. Table 1F names the test behind each p-value, so the test is open wherever a legend does not
# name it (T1 to T4 below). Tables 1B to 1D hold the place cells' firing properties, of which no
# claim is made, and 1E the coordinates.
#
# Code read, both linked by the paper. (1) KimLab-UW/Crosscorrelation, commit f016d43 (program.py,
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kong-2021; for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/b70lugiol.txt

Preview (first 2KB):
=== author-report.md
The attempt on Kong et al. (2021) is complete: of 55 claims, 24 are reproduced, 9 partially reproduced, 3 not reproduced and 19 blocked. Sixteen outcomes rest on a stated assumption. The entry is locked, passes the check, runs from a clean environment and is handed over for verification. I did not verify my own work, and nothing is committed or pushed.

## 1. Outcomes

"(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1-pair-counts | reproduced (A) | 1987 pairs, 644 eligible, 207 synchronous |
| fig1e-presurge-synchrony | reproduced (A) | 75 pairs, 11.6% |
| fig1g-postsurge-synchrony | partial (A) | 132 pairs, but 14.0% against the printed 18% |
| figs1c-few-pairs-in-both-epochs | reproduced (A) | 7 pairs, 3.4% |
| figs1def-pellet-pairs | reproduced (A) | 98, 82, 176, 31 |
| fig1eg-directionality | reproduced (A) | 37/38 and 58/74 |
| figs1gh-synchrony-epoch-specific | reproduced | p < 0.001 in all four groups |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do wc -w $f; done;  head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/br5r3cnmb.txt
```

```
1134 docs/pilot-notes/adams-2017-01.md
1230 docs/pilot-notes/aimon-2019-01.md
1255 docs/pilot-notes/alasfour-2024-01.md
1196 docs/pilot-notes/allen-2026-01.md
1459 docs/pilot-notes/alonso-2020-01.md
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
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/b70lugiol.txt
```

```
=== author-report.md
The attempt on Kong et al. (2021) is complete: of 55 claims, 24 are reproduced, 9 partially reproduced, 3 not reproduced and 19 blocked. Sixteen outcomes rest on a stated assumption. The entry is locked, passes the check, runs from a clean environment and is handed over for verification. I did not verify my own work, and nothing is committed or pushed.

## 1. Outcomes

"(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1-pair-counts | reproduced (A) | 1987 pairs, 644 eligible, 207 synchronous |
| fig1e-presurge-synchrony | reproduced (A) | 75 pairs, 11.6% |
| fig1g-postsurge-synchrony | partial (A) | 132 pairs, but 14.0% against the printed 18% |
| figs1c-few-pairs-in-both-epochs | reproduced (A) | 7 pairs, 3.4% |
| figs1def-pellet-pairs | reproduced (A) | 98, 82, 176, 31 |
| fig1eg-directionality | reproduced (A) | 37/38 and 58/74 |
| figs1gh-synchrony-epoch-specific | reproduced | p < 0.001 in all four groups |
| figs1i-direction-proportions | reproduced | p = 0.45 |
| fig2b-ba-cell-types | partial | labels match exactly; the published rule gives 44, 52, 51, 103 |
| fig2d-place-cell-types | reproduced (A) | 213, 25, 81 |
| fig2d-distal-correlation-lower | reproduced | p = 0.0062 and 0.0003 |
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/b70lugiol.txt; echo; echo =====TARGET; tail -c 3000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141f4755-d47a-4f14-88ad-0a5a0453764e/tool-results/b2g3la86x.txt
```

```
exclusion of robot attempts cannot be applied or checked.** Cell 4 finds 338 and 339 activations over 30 days, against 331 over 32 days in the paper. The notebook reports the mismatch.
10. **[does not affect a conclusion] Selection statements are missing from the cells I was given.** The claims file asks the notebook to say that selection favours fig1e, fig1g, figs1gh and figs2-4eh. Cells 16, 21 and 43 do not. The text may be in the removed cells.
11. **[does not affect a conclusion] Small samples and concentration in one rat.** The pre-surge distal Robot group is 5 cells, all from HAB20 (cell 33). The KS choice has almost no power at that size.

**Checks that passed.** On synthetic input, `three_types` (Dunn) agreed with scikit-posthocs and `repeated` (ANOVA) with statsmodels. The windows in `classify_ba` and the lag limits behaved as specified. Most deposited Z-scores equal `ba_z`, which supports its SD convention. I found no invented values and no misreading of the paper in the claims file that changes an outcome.

## C. What I could not check

- **README text.** It is cited for the fill colours, units and sheet meanings but never printed. Printing it would settle these.
- **Column headers of the place cell and stimulation tables.** Cell 54 shows only the first four. The full lists would confirm that no theta, stimulation-rate or responsiveness columns exist (figs2-2d, fig4e, fig4j, figs4-1gh).
- **Meaning of the blank Peak Z-scores.** A selection using `z_background`, plus a listing of the blank pairs, would show how far each Figure 1 and Figure 2 outcome depends on them.
- **Peak Position against computed lag.** A count of disagreements per epoch would close B8.
- **The 25 cm rule.** Type counts and Figure 2D tests with a cut-off of 18 pixels would test the 3 cm pixel inference.
- **Duplicates.** `correlograms` drops repeated pair names without reporting how many or whether the copies agree.
- **Upstream steps.** Shift correction, spike sorting, map making (O1 
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py kong-2021; ls summaries | head -5; for f in summaries/{adams-2017-01,alasfour-2024-01,allen-2026-01}.md; do cat $f; echo; done; grep -n -i -A25 "2z34tmpn0" targets/dandisets.json | cut -c1-600 | head -60; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
git status --short
```

```
| [DRYAD:2z34tmpn0](https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpn0) | [Kong et al. 2021](https://doi.org/10.7554/elife.72040) | 23 | 10 | 3 | 19 | [`kong-2021`](entries/kong-2021) |
README.md
adams-2017-01.md
aimon-2019-01.md
alasfour-2024-01.md
allen-2026-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.

The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/kong-2021-01.yaml'))
for k,v in d.items():
    if k not in('claims','outcomes','results','findings','verification'): print('##',k,':',str(v)[:3500])
    else: print('##',k,type(v),len(v), list(v[0]) if isinstance(v,list) else list(v)[:5])
print(yaml.dump(d.get('findings'),width=200,sort_keys=False))
E
```

```
## schema_version : 3
## id : kong-2021-01
## datasets : [{'archive': 'dryad', 'id': '2z34tmpn0', 'version': '142139', 'doi': '10.5061/dryad.2z34tmpn0', 'relation': 'primary'}]
## paper : doi:10.7554/elife.72040
## date : 2026-12-25
## entry : kong-2021
## provenance : {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/51844827568'}}
## inputs : [{'what': "The paper's program for selecting synchronous pairs (program.py), read to settle which Z-score, peak position and firing rates the selection uses. No data or values were taken from it.", 'source': 'https://github.com/KimLab-UW/Crosscorrelation at commit f016d43afc82c855ecf0603ca52a881b9895689e'}, {'what': 'The description of the Kolmogorov-Smirnov normality test in GraphPad Prism 8, read to settle how the test the Methods name computes its p-value. No data were taken from it.', 'source': 'https://www.graphpad.com/guides/prism/8/statistics/stat_choosing_a_normality_test.htm'}]
## outcomes <class 'list'> 55 ['claim', 'outcome', 'blocked_by', 'notes']
## findings <class 'list'> 19 ['kind', 'severity', 'statement', 'notebook', 'output']
## verifications : [{'date': '2026-12-25', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. Its report is transcripts/kong-2021/verifier-1-report.md. Points of the report not tied to one claim. B2 and B8, blank Peak Z-scores and Peak Position, are explained and shown in the data check. B5, the KS test is now corrected in every claim. B6, the open readings are carried through. B9, robot attempts within 10 s cannot be left out of averaged tab
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/kong-2021.yaml'))
print({k:str(v)[:800] for k,v in d.items() if k!='claims'})
for c in d['claims']: print(c['id'],'|',c.get('data'),c.get('source') or c.get('location') or c.get('figure'),'|',str(c.get('statement') or c.get('claim'))[:330])
E
```

```
{'schema_version': '2', 'paper': 'doi:10.7554/elife.72040', 'checks': '[{\'date\': datetime.date(2026, 12, 25), \'kind\': \'agent\', \'model\': \'claude-opus-5-6\', \'ready\': True, \'changes\': [\'Header M5. Added that robot attempts within 10 s of the previous activation are left out, since the Methods (Behavioral procedure for the simultaneous recording) exclude them from the analysis and M5 did not say so.\', \'Header O4, fig1-pair-counts, figs1def-pellet-pairs. Added reading (c), above 0.1 Hz in all four epochs, which "the average firing rate during each epoch" (Results, Spike synchrony, paragraph 1) allows.\', \'Header T2. Said where one-way ANOVA between cell types comes from (caption of Supplementary file 1B), since the Methods list one-way ANOVA only as repeated measures.\', \'Header, inconsistencies, and figs2-3e-more-pairs-after-surge. Goodness of fit gives all four pr'}
fig1b-success-rate | None Results, Foraging behavior under a predatory risk; Figure 1B, left | Rats always obtained the pellet before and after the robot session (100% success) and almost never during it (3.6%).
fig1b-foraging-latency | None Results, Foraging behavior under a predatory risk; Figure 1B, right | Rats took longer to reach the pellet area in the robot session (5.53 s) than in the pre-robot (2.73 s) and post-robot (2.97 s) sessions.
fig1-pair-counts | None Results, Spike synchrony between BA and dHPC units, paragraph 2 | Of 1999 simultaneously recorded BA-dHPC pairs, 714 met the minimum firing rate, and about 30% of these (210) were synchronous before or after the robot surge.
fig1e-presurge-synchrony | None Results, Spike synchrony between BA and dHPC units, paragraph 2; Figure 1E | Eighty pairs (11.2%) were synchronous in the 2.5 s before the robot surge, and the same pairs did not show correlated firing after the surge or before the pellet was taken.
fig1g-postsurge-synchrony | None Results, Spike synchrony between BA and dHPC units, paragraph 2; Figure 1G | Another 130 pai
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rliE "2z34tmpn0|elife.72040" targets | head; ls targets; python - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
print(d['source'],d['counts']); print(json.dumps(d['targets'][0])[:900])
print({str(t.get('archive')) for t in d['targets']})
for t in d['targets']:
    if 'ryad' in json.dumps(t).lower()[:300] or 'kong' in json.dumps(t).lower(): print(json.dumps(t)[:300]); break
a=yaml.safe_load(open('attempts/kong-2021-01.yaml'))
for o in a['outcomes']: print(o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),'|',str(o.get('notes'))[:900])
for v in a['verifications']:
    print({k:w for k,w in v.items() if k!='results'}); print([r for r in v['results'] if not r['agrees']])
E
```

```
targets/dryad.json
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
https://api.dandiarchive.org/api {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}
{"dandiset": "000003", "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "published_version": "0.261122.2143", "asset_count": 101, "size_gb": 1887.65, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Mus musculus - House mouse"], "approaches": ["behavioral approach", "electrophysiological approach"], "papers": [{"doi": "10.1016/j.neuron.2016.12.011", "title": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "relation": "IsDescribedBy", "resource_type": "JournalArticle", "preprint": false}], "catalystneuro": ["contributor Baker, Cody of CatalystNeuro"]}
{'None'}
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/kong-2021.yaml; grep -rn -i "title" claims/kong-2021.yaml entries/kong-2021/*.md entries/kong-2021/*.yaml | head; ls entries/kong-2021; grep -l -i dryad docs/pilot-notes/*.md | head -4; ls -a transcripts/kong-2021; git log --oneline -3 -- entries/kong-2021
```

```
# Claims for Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files. The dataset (Dryad 2z34tmpn0) was known only by the title the paper's reference gives it,
# "BA-dHPC simultaneous recording", which points to the recordings of Figures 1 and 2.
#
# Text read: the version of record, JATS XML from PubMed Central (PMC8500711) flattened to text, with
# the main text, the Methods, Appendix 1 and all figure, figure supplement and appendix legends. No
# PDF was supplied, so no figure was seen and values shown only in a plot are not recorded here.
# Supplementary file 1 (tables 1A to 1F) was NOT supplied; only its captions are in the text. The
# findings below are stated, with their p-values, in the main text and legends, so they do not need
# it. Table 1F names the test behind each p-value, so the test is open wherever a legend does not
# name it (T1 to T4 below). Tables 1B to 1D hold the place cells' firing properties, of which no
# claim is made, and 1E the coordinates.
#
# Code read, both linked by the paper. (1) KimLab-UW/Crosscorrelation, commit f016d43 (program.py,
# dialog.py, window.py): reads a NeuroExplorer export of cross-correlograms and selects pairs by
# firing rate, peak Z-score and peak position. Its built-in example uses Z > 3 and a peak position
# between -0.1 and 0.1 s, keeps pairs whose two cells each fire at 0.1 Hz or more in the session
# tested, and plots lags from -0.5 to 0.5 s in 10 ms bins. (2) KimLab-UW/Behavioral_Analysis, commit
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml,collections
d=json.load(open('targets/dryad.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '2z34tmpn0' in v for v in o.values()): print(json.dumps(o,indent=1)[:3000]); return
        o=list(o.values())
    if isinstance(o,list):
        for v in o: w(v)
w(d)
a=yaml.safe_load(open('attempts/kong-2021-01.yaml'))
print(sum(bool(o.get('assumed')) for o in a['outcomes']))
print({k for k in a})
for o in a['outcomes']:
    if len(str(o.get('notes')))>900: print(o['claim'],o['notes'][900:])
E
sed -n '/alonso-2020, Alonso/,$p' docs/pilot-notes/alonso-2020-01.md; sed -n 1,20p docs/pilot-notes/azimi-2020-01.md; cat entries/kong-2021/entry.yaml | head -40; awk '{print length}' docs/pilot-notes/a*.md | sort -n | tail -1
```

```
{
 "id": "2z34tmpn0",
 "name": "Simultaneous single-unit recording from the basal amygdala and dorsal hippocampus",
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.2z34tmpn0",
 "doi": "10.5061/dryad.2z34tmpn0",
 "published_version": "142139",
 "version_number": 7,
 "published": "2021-09-27",
 "license": "https://spdx.org/licenses/CC0-1.0.html",
 "asset_count": 7,
 "size_gb": 0.021,
 "data_standards": [
  "Excel",
  "text"
 ],
 "files": [
  {
   "path": "BA_simultaneous_results.xlsx",
   "size": 264809,
   "file_id": 1044497,
[... 215 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`. Its entry is in `targets/dryad.json`, where `catalystneuro` is empty, so the conversion sentence is left out. I'm writing the two files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Twenty-three claims reproduced on the dataset, ten partially, three not reproduced and 19 blocked, all 19 for missing data. Sixteen outcomes rest on an assumption, most on the Z-score that defines a synchronous pair, the epoch in which both cells must fire above 0.1 Hz, the counting of a place cell once per group or the corrected Kolmogorov-Smirnov (KS) test. The first verification round agreed with 54 of the 55 outcomes and gave `figs2-3d-both-directions-remap` as partially reproduced where the record had not reproduced; the author kept it, and in reply to another point of the round changed `fig4c-stimulation-remaps-distal` from reproduced to partially reproduced. The second round agreed with all 55, and nothing was proposed after it, so there was no third round. It pins version 142139. The paper, Kong, Kim, Park, Zweifel, Huh, Cho and Kim, "'Fearful-place' coding in the amygdala-hippocampal network" (eLife, 2021), records basal amygdala (BA) and dorsal hippocampal (dHPC) cells in rats that leave a nest for a pellet guarded by a surging robot, and reports that BA-dHPC pairs fire in synchrony around the surge, that place cells with fields far from the nest (distal cells) remap under the threat, more so when synchronous with BA cells that respond to the robot (Robot cells), and that optogenetic stimulation of the BA makes rats flee and disrupts distal place cells in the same way. The claims were written from the version of record without its figures or Supplementary file 1, whose table 1F names the test behind each p-value, so many tests are left open; the paper's two code repositories were read, and neither holds the place map program or the statistics. The claims on synchrony, on place cell stability and on its link to Robot cells could be tested from the deposited tables; those on foraging behaviour, theta power, the optogenetic experiments of Figure 3 and all of Appendix 1 but the running speeds could not. With the peak Z-score exported by NeuroExplorer, which the paper's program uses, 75 pairs are synchronous before the surge and 133 after it, against 80 and 130, with 7 in both epochs; with Z from all 100 bins of the correlogram the sum is 253 and the Figure 1 counts fall outside tolerance. The share after the surge is 14.1% of the 944 eligible pairs, against the printed 18%, so `fig1g-postsurge-synchrony` is partial. Distal cells are less stable than nest and proximal cells between the pre-robot and robot sessions (p = 0.0062 and 0.0003, the paper's values), and stability falls with distance from the nest (r = -0.2203). The link to Robot cells is weaker: the gradient in Robot-paired cells has the reported size (r = -0.2532) with p = 0.079, distal cells paired with Robot cells have lower spatial correlation at p = 0.037 before the surge (5 cells, all from one rat) and p = 0.073 after it, and neither direction of synchrony reaches p < 0.05 on its own. In rats that fled from BA stimulation, the peak distance is larger in distal than in nest cells (p < 0.0001), but spatial correlation differs at p = 0.22 with the test the corrected KS test picks, where the parametric test gives 0.0395, as printed. The class labels give the paper's BA cell counts exactly, but the published rule applied to the rates gives the deposited class for 164 of 250 cells. Round 1 found that the Figure 1 counts depend on the source of the Z-score, that pairs with a blank Z-score counted as not synchronous, that five outcomes turn on the definition of peak distance, that the place cell cut-offs were fitted to the authors' fill colours, and that the uncorrected KS test had been justified in part by its returning the printed p-values; in reply the corrected test, as Prism computes it, was used in every claim, which moved `fig4c-stimulation-remaps-distal`, pairs were selected on the exported peak position, which added one, and more readings were carried through. Round 2 found sentences the outputs did not support and assumptions that were not marked, which were corrected, and a wrong correlogram bin that had entered a figure is now left out. The author asked a reader no questions. The author's work took 38 minutes and the notebook ran in 32 s; one command, reading the author's own earlier output, was denied, and that output was regenerated another way.""",
"""The deposit holds processed tables only: no spike times, tracking, place maps, field potentials, trial events or behaviour, nothing of Figure 3, and of Appendix 1 only the relative speeds, which blocks 19 claims and leaves every step before the tables unchecked (major). The `peakdistance` columns are two-dimensional distances in map pixels, with no unit, definition or pixel size given, while the Methods describe a distance in cm along the x-axis (major). The deposited distance gives the paper's printed values and the distance along x does not; `figs2-2b-robot-post-gradient`, `figs2-2c-pre-post-gradient`, `fig4d-stimulation-gradient`, `figs4-1d-stimulation-against-post` and `figs4-1kl-no-effect-other-sessions` would be reproduced with the deposited one. The five class sheets of `BA_simultaneous_results.xlsx` mix two scales with nothing marking which is which: of 774 cell-sessions, 471 are Z-scores, 287 are firing rates in Hz and 16 are neither (major). The Robot and nonRobot blocks of `BA-dHPC_firing_rates.xlsx` do not follow the paper's definition or the class labels, with Robot+Pellet cells in both and interneurons among them (major). Peak Z-score and Peak Position are blank for many pairs, only where a correlogram is flat or several bins share the highest value, and the README does not say why; counting those that reach Z > 3 gives 111 pairs before the surge and 156 after it. The README says four correlogram sheets hold the significant pairs where they hold all 2101 (the paper has 1999); five pairs on the final lists do not meet the paper's rules; for 17 of 145 dHPC cells the histograms disagree with the rate in the correlogram export by more than 0.01 Hz, by up to 2.2 Hz; the correlograms imply 338 robot activations over 30 days and 302 pellets, against 331 over 32 days and 309; one bin of one correlogram holds 2459.18 where the exported maximum is 32.73; one pair has two columns with different values; and one cell in each stimulation table never exceeds the paper's 2 Hz limit (all minor). In the paper, the 18% share after the surge takes as its denominator the 714 pairs eligible before it, the legend of Figure 4-figure supplement 1D has its two r values swapped, and two differences in spatial correlation printed for supplement 1E are not in the deposited data (p = 1.00). Five questions are put to the paper's authors: which peak distance was meant and how large a map pixel is, which mean and SD define the Z-score and whether tied pairs were meant to be left out, how place cells were grouped for Figures 2F to 2H, which test gave each p-value and whether the KS test was corrected, and how the BA cells were classified.""",
"""The author's points on the protocol: the Dryad page tells notebooks to read a staged directory under `/tmp/dryad` that the entry check rejects as a quoted path; the rule against reading local paths makes no exception for staged archives; it does not say what to do when the criterion follows the Methods but the paper's printed values come from another deposited measure; nor whether matching deposited labels that are the paper's own result reproduces a count; "reproduced under any reading" covers only the readings a criterion lists, and for a reading the author found, step 1.6 was used and the outcome marked as assumed; the claims file lets the KS test choose between tests without saying whether it is corrected; and unmarked mixed scales fit both `critical` and `major` in the severity guide, and `major` was used."""]
w=lambda p:textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/kong-2021-01.md','w').write('# kong-2021, Kong et al. 2021\n\n'+'\n\n'.join(map(w,P))+'\n')
S="""The paper's findings that distal place cells remap when rats face a robot threat, and that largely different amygdala-hippocampal cell pairs fire in synchrony before and after its surge, held up in this data. The link between the two held only in part: distal cells synchronous with robot-responsive amygdala cells were less stable, but significantly so only before the surge, in groups the paper does not fully define. Amygdala stimulation shifted the peak firing positions of distal cells, while their lower spatial correlation was significant only under one choice of test, which the paper's text leaves open. The effects of threat and stimulation on foraging, and on theta power, could not be tested because the dataset holds neither behaviour nor field potentials."""
print(len(S.split()))
open('summaries/kong-2021-01.md','w').write(S+'\n')
t=open('docs/pilot-notes/kong-2021-01.md').read()
print(len(t.split()),'—' in t+S,'rather' in t+S,'**' in t+S)
E
python $TMPDIR/n.py; tail -c 50 summaries/allen-2026-01.md | xxd | tail -1; git status --short docs summaries; cat docs/pilot-notes/kong-2021-01.md
```

```
122
1309 False False False
00000030: 2e0a                                     ..
?? docs/pilot-notes/kong-2021-01.md
?? summaries/kong-2021-01.md
# kong-2021, Kong et al. 2021

Twenty-three claims reproduced on the dataset, ten partially, three not
reproduced and 19 blocked, all 19 for missing data. Sixteen outcomes rest on an
assumption, most on the Z-score that defines a synchronous pair, the epoch in
which both cells must fire above 0.1 Hz, the counting of a place cell once per
group or the corrected Kolmogorov-Smirnov (KS) test. The first verification
round agreed with 54 of the 55 outcomes and gave
`figs2-3d-both-directions-remap` as partially reproduced where the record had
not reproduced; the author kept it, and in reply to another point of the round
changed `fig4c-stimulation-remaps-distal` from reproduced to partially
reproduced. The second round agreed with all 55, and nothing was proposed after
it, so there was no third round. It pins version 142139. The paper, Kong, Kim,
Park, Zweifel, Huh, Cho and Kim, "'Fearful-place' coding in the
amygdala-hippocampal network" (eLife, 2021), records basal amygdala (BA) and
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; s=open(p).read()
R=[("but spatial correlation differs at p = 0.22 with the test the corrected KS test picks, where the parametric test gives 0.0395, as printed.","but their lower spatial correlation is not significant (p = 0.22) in the test the corrected KS test picks, where the parametric test gives 0.0395, close to the printed 0.039; in the rats that did not flee distal cells are as stable as the others, as reported."),
("the sum is 253 and the Figure 1 counts fall outside","the sum is 253 and most Figure 1 counts fall outside"),
("all of Appendix 1 but the running speeds could not.","all of Appendix 1 but the running speeds could not, nor could two on finer firing responses."),
("The effects of threat and stimulation on foraging, and on theta power, could not be tested because the dataset holds neither behaviour nor field potentials.","Effects on foraging and theta power could not be tested, as the dataset holds neither behaviour nor field potentials.")]
for a,b in R:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/p.py && python $TMPDIR/n.py && cat summaries/kong-2021-01.md && grep -n "p =$" docs/pilot-notes/kong-2021-01.md; sed -n 5,75p docs/pilot-notes/kong-2021-01.md; git status --short | grep -v '^??'
```

```
116
1339 False False False
The paper's findings that distal place cells remap when rats face a robot threat, and that largely different amygdala-hippocampal cell pairs fire in synchrony before and after its surge, held up in this data. The link between the two held only in part: distal cells synchronous with robot-responsive amygdala cells were less stable, but significantly so only before the surge, in groups the paper does not fully define. Amygdala stimulation shifted the peak firing positions of distal cells, while their lower spatial correlation was significant only under one choice of test, which the paper's text leaves open. Effects on foraging and theta power could not be tested, as the dataset holds neither behaviour nor field potentials.
35:than nest and proximal cells between the pre-robot and robot sessions (p =
assumption, most on the Z-score that defines a synchronous pair, the epoch in
which both cells must fire above 0.1 Hz, the counting of a place cell once per
group or the corrected Kolmogorov-Smirnov (KS) test. The first verification
round agreed with 54 of the 55 outcomes and gave
`figs2-3d-both-directions-remap` as partially reproduced where the record had
not reproduced; the author kept it, and in reply to another point of the round
changed `fig4c-stimulation-remaps-distal` from reproduced to partially
reproduced. The second round agreed with all 55, and nothing was proposed after
it, so there was no third round. It pins version 142139. The paper, Kong, Kim,
Park, Zweifel, Huh, Cho and Kim, "'Fearful-place' coding in the
amygdala-hippocampal network" (eLife, 2021), records basal amygdala (BA) and
dorsal hippocampal (dHPC) cells in rats that leave a nest for a pellet guarded
by a surging robot, and reports that BA-dHPC pairs fire in synchrony around the
surge, that place cells with fields far from the nest (distal cells) remap
under the threat, more so when synchronous with BA cells that respond to the
robot (Robot cells), and that optogenetic s
[... 55 more lines not kept]
```

**Agent**

I wrote the notes in `docs/pilot-notes/kong-2021-01.md` and the summary in `summaries/kong-2021-01.md`. No other file is changed, and nothing is committed.

- **Dataset entry:** the dataset is not in `targets/dandisets.json`. I used its entry in `targets/dryad.json`, where the `catalystneuro` field is empty, so the notes do not open with a CatalystNeuro sentence. The paper's title also comes from that entry.
- **Untracked files:** `git status` also lists several dotfiles and `scripts`, which I did not create. The author's report calls them sandbox placeholders, so the workflow should stage only the two new files.

## Notes

# kong-2021, Kong et al. 2021

Twenty-three claims reproduced on the dataset, ten partially, three not reproduced and 19 blocked, all 19 for missing data. Sixteen outcomes rest on an assumption, most on the Z-score that defines a synchronous pair, the epoch in which both cells must fire above 0.1 Hz, the counting of a place cell once per group or the corrected Kolmogorov-Smirnov (KS) test. The first verification round agreed with 54 of the 55 outcomes and gave `figs2-3d-both-directions-remap` as partially reproduced where the record had not reproduced; the author kept it, and in reply to another point of the round changed `fig4c-stimulation-remaps-distal` from reproduced to partially reproduced. The second round agreed with all 55, and nothing was proposed after it, so there was no third round. It pins version 142139. The paper, Kong, Kim, Park, Zweifel, Huh, Cho and Kim, "'Fearful-place' coding in the amygdala-hippocampal network" (eLife, 2021), records basal amygdala (BA) and dorsal hippocampal (dHPC) cells in rats that leave a nest for a pellet guarded by a surging robot, and reports that BA-dHPC pairs fire in synchrony around the surge, that place cells with fields far from the nest (distal cells) remap under the threat, more so when synchronous with BA cells that respond to the robot (Robot cells), and that optogenetic stimulation of the BA makes rats flee and disrupts distal place cells in the same way. The claims were written from the version of record without its figures or Supplementary file 1, whose table 1F names the test behind each p-value, so many tests are left open; the paper's two code repositories were read, and neither holds the place map program or the statistics. The claims on synchrony, on place cell stability and on its link to Robot cells could be tested from the deposited tables; those on foraging behaviour, theta power, the optogenetic experiments of Figure 3 and all of Appendix 1 but the running speeds could not, nor could two on finer firing responses. With the peak Z-score exported by NeuroExplorer, which the paper's program uses, 75 pairs are synchronous before the surge and 133 after it, against 80 and 130, with 7 in both epochs; with Z from all 100 bins of the correlogram the sum is 253 and most Figure 1 counts fall outside tolerance. The share after the surge is 14.1% of the 944 eligible pairs, against the printed 18%, so `fig1g-postsurge-synchrony` is partial. Distal cells are less stable than nest and proximal cells between the pre-robot and robot sessions (p = 0.0062 and 0.0003, the paper's values), and stability falls with distance from the nest (r = -0.2203). The link to Robot cells is weaker: the gradient in Robot-paired cells has the reported size (r = -0.2532) with p = 0.079, distal cells paired with Robot cells have lower spatial correlation at p = 0.037 before the surge (5 cells, all from one rat) and p = 0.073 after it, and neither direction of synchrony reaches p < 0.05 on its own. In rats that fled from BA stimulation, the peak distance is larger in distal than in nest cells (p < 0.0001), but their lower spatial correlation is not significant (p = 0.22) in the test the corrected KS test picks, where the parametric test gives 0.0395, close to the printed 0.039; in the rats that did not flee distal cells are as stable as the others, as reported. The class labels give the paper's BA cell counts exactly, but the published rule applied to the rates gives the deposited class for 164 of 250 cells. Round 1 found that the Figure 1 counts depend on the source of the Z-score, that pairs with a blank Z-score counted as not synchronous, that five outcomes turn on the definition of peak distance, that the place cell cut-offs were fitted to the authors' fill colours, and that the uncorrected KS test had been justified in part by its returning the printed p-values; in reply the corrected test, as Prism computes it, was used in every claim, which moved `fig4c-stimulation-remaps-distal`, pairs were selected on the exported peak position, which added one, and more readings were carried through. Round 2 found sentences the outputs did not support and assumptions that were not marked, which were corrected, and a wrong correlogram bin that had entered a figure is now left out. The author asked a reader no questions. The author's work took 38 minutes and the notebook ran in 32 s; one command, reading the author's own earlier output, was denied, and that output was regenerated another way.

The deposit holds processed tables only: no spike times, tracking, place maps, field potentials, trial events or behaviour, nothing of Figure 3, and of Appendix 1 only the relative speeds, which blocks 19 claims and leaves every step before the tables unchecked (major). The `peakdistance` columns are two-dimensional distances in map pixels, with no unit, definition or pixel size given, while the Methods describe a distance in cm along the x-axis (major). The deposited distance gives the paper's printed values and the distance along x does not; `figs2-2b-robot-post-gradient`, `figs2-2c-pre-post-gradient`, `fig4d-stimulation-gradient`, `figs4-1d-stimulation-against-post` and `figs4-1kl-no-effect-other-sessions` would be reproduced with the deposited one. The five class sheets of `BA_simultaneous_results.xlsx` mix two scales with nothing marking which is which: of 774 cell-sessions, 471 are Z-scores, 287 are firing rates in Hz and 16 are neither (major). The Robot and nonRobot blocks of `BA-dHPC_firing_rates.xlsx` do not follow the paper's definition or the class labels, with Robot+Pellet cells in both and interneurons among them (major). Peak Z-score and Peak Position are blank for many pairs, only where a correlogram is flat or several bins share the highest value, and the README does not say why; counting those that reach Z > 3 gives 111 pairs before the surge and 156 after it. The README says four correlogram sheets hold the significant pairs where they hold all 2101 (the paper has 1999); five pairs on the final lists do not meet the paper's rules; for 17 of 145 dHPC cells the histograms disagree with the rate in the correlogram export by more than 0.01 Hz, by up to 2.2 Hz; the correlograms imply 338 robot activations over 30 days and 302 pellets, against 331 over 32 days and 309; one bin of one correlogram holds 2459.18 where the exported maximum is 32.73; one pair has two columns with different values; and one cell in each stimulation table never exceeds the paper's 2 Hz limit (all minor). In the paper, the 18% share after the surge takes as its denominator the 714 pairs eligible before it, the legend of Figure 4-figure supplement 1D has its two r values swapped, and two differences in spatial correlation printed for supplement 1E are not in the deposited data (p = 1.00). Five questions are put to the paper's authors: which peak distance was meant and how large a map pixel is, which mean and SD define the Z-score and whether tied pairs were meant to be left out, how place cells were grouped for Figures 2F to 2H, which test gave each p-value and whether the KS test was corrected, and how the BA cells were classified.

The author's points on the protocol: the Dryad page tells notebooks to read a staged directory under `/tmp/dryad` that the entry check rejects as a quoted path; the rule against reading local paths makes no exception for staged archives; it does not say what to do when the criterion follows the Methods but the paper's printed values come from another deposited measure; nor whether matching deposited labels that are the paper's own result reproduces a count; "reproduced under any reading" covers only the readings a criterion lists, and for a reading the author found, step 1.6 was used and the outcome marked as assumed; the claims file lets the KS test choose between tests without saying whether it is corrected; and unmarked mixed scales fit both `critical` and `major` in the severity guide, and `major` was used.

## Summary

The paper's findings that distal place cells remap when rats face a robot threat, and that largely different amygdala-hippocampal cell pairs fire in synchrony before and after its surge, held up in this data. The link between the two held only in part: distal cells synchronous with robot-responsive amygdala cells were less stable, but significantly so only before the surge, in groups the paper does not fully define. Amygdala stimulation shifted the peak firing positions of distal cells, while their lower spatial correlation was significant only under one choice of test, which the paper's text leaves open. Effects on foraging and theta power could not be tested, as the dataset holds neither behaviour nor field potentials.

## End of run

15 turns, 1 minutes, $1.01 at API prices, result: success.
