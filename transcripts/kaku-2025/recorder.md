# kaku-2025 · recorder · run 48921658547

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py kaku-2025; ls transcripts/kaku-2025/ summaries/ | head -50; cat attempts/kaku-2025-02.yaml
```

```
<persisted-output>
Output too large (106.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bcan4uvm6.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [001619](https://dandiarchive.org/dandiset/001619) | [Kaku et al. 2025](https://doi.org/10.1101/2025.01.27.635041) | 13 | 6 | 5 | 21 (+1) | [`kaku-2025`](entries/kaku-2025) |
summaries/:
README.md
adams-2017-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
andreassen-2022-01.md
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/kaku-2025-02.yaml; ls transcripts/kaku-2025/; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done
```

```
<persisted-output>
Output too large (142.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bvssin16g.txt

Preview (first 2KB):
schema_version: 3
id: kaku-2025-02
datasets:
- archive: dandi
  id: 001619
  version: 0.251027.1953
  doi: 10.48324/dandi.001619/0.251027.1953
  relation: primary
paper: doi:10.1101/2025.01.27.635041
date: '2026-12-11'
entry: kaku-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bvssin16g.txt"
}
```

```
1	schema_version: 3
2	id: kaku-2025-02
3	datasets:
4	- archive: dandi
5	  id: 001619
6	  version: 0.251027.1953
7	  doi: 10.48324/dandi.001619/0.251027.1953
8	  relation: primary
9	paper: doi:10.1101/2025.01.27.635041
10	date: '2026-12-11'
11	entry: kaku-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 791 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bvssin16g.txt",
 "offset": 812,
 "limit": 700
}
```

```
812	      a variant with medians is shown, and the open details are asked of the authors (finding 12).'
813	  - claim: ed2-rats-similar
814	    agrees: true
815	    outcome: blocked
816	    reason: The archive has no rat data.
817	    response: No change.
818	  - claim: ed1bc-licks-pause-at-swallows
819	    agrees: true
820	    outcome: not_reproduced
821	    reason: 'Cell 35: the 0-100 ms lick probability is higher after swallows (0.0308 vs 0.0212) and lower in only
822	      4 of 90 sessions. The pooled histogram shows a pause from -80 to +20 ms instead. The 0-100 ms window misses
823	      the pause the data show, and the detector also requires a lick within 0.25 s after the airflow peak, which
824	      biases that window towards licks (problems 6 and 3; a claims-file issue).'
825	    response: 'Outcome unchanged, as the criterion gives it. The window is asked of a reader in questions/kaku-2025.yaml;
826	      the notes and the conclusion say that the detector''s lick rule favours licks in the window. An airflow-video
827	      check was added to the notebook''s clock section: it shows no session-specific offset, but cannot exclude
828	      one shared by all sessions.'
829	  - claim: fig1k-rhythms-follow-swallow-at-fixed-latency
830	    agrees: true
831	    outcome: reproduced
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bvssin16g.txt",
 "offset": 1511,
 "limit": 700
}
```

```
1511	    note: In earlier_findings.ipynb (cell earlier-finding-4) the unit_location text is opposite to the side ccf_x gives
1512	      when read with x increasing to the right for 99.5% of 260,249 units in the 316 files with matching histology
1513	      lengths (99.3% in the earlier count); the text follows the sign of the insertion's ml_location in every file.
1514	  - finding: 5
1515	    status: still_present
1516	    now: 16
1517	    note: In earlier_findings.ipynb (cell earlier-finding-5) the 3D idx matches the DLC trial in 154 sessions and the
1518	      trial minus one in 19 sessions of 15 subjects, with a median correlation of 0.983 at the best offset, the same
1519	      counts as the earlier attempt.
1520	  - finding: 6
1521	    status: still_present
1522	    now: 5
1523	    note: This attempt's finding 5 reports that the 3D tracking has no description of its axes or units, and its finding
1524	      4 that the trial tables hold no lickport target per trial, the two parts of the earlier statement; its question
1525	      13 asks which sign of x is the mouse's left.
1526	  - finding: 7
1527	    status: still_present
1528	    now: 3
1529	    note: Both report that every trial of the trials table starts and stops at 0 while spikes, airflow and tracking
1530	      are stored from each trial's start, so trials cannot be placed in session time.
[... 666 more lines not kept]
```

**Agent**

Now the reports, the claims file, the dandisets entry and other repeat-attempt headings.

**Agent calls Bash**

```bash
head -n 1 docs/pilot-notes/*-02.md docs/pilot-notes/*-03.md 2>/dev/null; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (items if isinstance(items,list) else items.values()):
    if '001619' in json.dumps(x): print(json.dumps(x,indent=1))
" ; ls docs/pilot-notes | grep kaku; wc -w transcripts/kaku-2025/*report.md
```

```
<persisted-output>
Output too large (281.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ce5e46ae-31b7-4bc6-bc57-fdbaf8de0cad/tool-results/bwnzq1x2v.txt

Preview (first 2KB):
==> docs/pilot-notes/amjad-2025-02.md <==
# amjad-2025, Amjad et al. 2025, second attempt

==> docs/pilot-notes/arbabi-2023-02.md <==
# arbabi-2023, Arbabi et al. 2023, second attempt

==> docs/pilot-notes/asari-2009-02.md <==
# asari-2009, Asari et al. 2009, second attempt

==> docs/pilot-notes/calvigioni-2023-02.md <==
# calvigioni-2023, Calvigioni et al. 2023, second attempt

==> docs/pilot-notes/chen-2026-02.md <==
# 001933 again, Chen et al. 2026, under pilot-7 (2026-10-15)

==> docs/pilot-notes/choi-2025-02.md <==
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A25 '"001619"' targets/dandisets.json | head -60; ls docs/pilot-notes | grep kaku; wc -w transcripts/kaku-2025/*report.md; cat docs/pilot-notes/amjad-2025-02.md
```

```
8168-  },
8169-  {
8170:   "dandiset": "001619",
8171-   "name": "A brainstem map of orofacial rhythms",
8172-   "published_version": "0.251027.1953",
8173-   "asset_count": 335,
8174-   "size_gb": 130.08,
8175-   "data_standards": [
8176-    "Neurodata Without Borders (NWB)"
8177-   ],
8178-   "species": [
8179-    "Mus musculus - House mouse"
8180-   ],
8181-   "approaches": [
8182-    "behavioral approach",
8183-    "electrophysiological approach"
8184-   ],
8185-   "papers": [
8186-    {
8187-     "doi": "10.1101/2025.01.27.635041",
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kaku-2025; cat author-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md reconcile-report.md
```

```
I've finished all 45 claims: 13 reproduced, 6 partially reproduced, 10 not reproduced and 19 blocked (48 outcomes, since this count includes the 3 link claims). The entry is at `entries/kaku-2025`, the record at `attempts/kaku-2025-02.yaml`, and the handover is built. The notebook ran cleanly in 36.8 minutes and `entry.py check` reports 0 errors. Nothing is committed.

## 1. Outcomes

| claim | outcome |
|---|---|
| code-dataset-link | reproduced (20,109 units against 20,300) |
| fig1d-lick-breath-frequencies | partially reproduced (both means match within lick bouts; breathing range does not) |
| fig1f-inspiration-between-licks | not reproduced (26.4% of inspirations fall inside a tongue protrusion) |
| fig1g-lick-delayed-before-slow-breath | partially reproduced (p = 0.00045 over sessions, but 4 mice not positive) |
| fig1f-licking-mode-switch | not reproduced (lick-to-inspiration latency varies 62% across groups, criterion 20%) |
| fig1i-breath-delayed-before-slow-lick | reproduced |
| ed1-unidirectional-models-fail | blocked (other: not run in time) |
| ed2-rats-similar | blocked (data missing) |
| ed1bc-licks-pause-at-swallows | not reproduced |
| fig1k, fig1l-lick-cycle-prolonged (33.45 ms), fig1n-breath-interval-preserved, fig1n-breath-cycle-prolonged (47.99 ms) | reproduced |
| fig1l-lick-interval-preserved | not reproduced |
| units-count, region-spike-rates | partially reproduced |
| fig2-licking-breathing-tuned-counts | partially reproduced (3,521 / 1,007 / 179 under the Methods reading; other readings fall outside) |
| fig2-swallow-modulated-counts | not reproduced |
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m3 -B3 'Kaku et al' README.md | head; grep -n -A3 '^| Dandiset\|^| dataset\|^|.*eproduced' README.md | head -8; sed -n 1,80p tools/readme_row.py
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
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('claims/kaku-2025.yaml'))
print([k for k in d if k!='claims'])
for c in d['claims']:
    print(c['id'], c.get('kind',''), c.get('data','dataset'), '|', (c.get('figure') or c.get('source') or c.get('where') or ''), '|', str(c.get('statement',''))[:230].replace('\n',' '))
E
head -c 5000 claims/kaku-2025.yaml
```

```
['schema_version', 'dataset', 'paper', 'checks']
code-dataset-link link dataset | Code availability; the dandiset description; README of NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe | The dandiset is the data the paper's analysis code reads, so that the code's choices fixed in this file apply to it.
fig1d-lick-breath-frequencies  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 2; Figure 1d | Mice licked at 6.23 +- 2 Hz (95% range 3.59 to 8.91 Hz) and breathed at lower frequencies, 4.02 +- 1.24 Hz (95% range 2.12 to 7.17 Hz).
fig1f-inspiration-between-licks  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 2; Figure 1f | Inspiration always occurred between licks and never coincided with licking; licking preceded inspiration at a fixed latency.
fig1g-lick-delayed-before-slow-breath  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 2; Figure 1g | For breath cycles with two licks, the second lick was delayed preceding a slower breath compared to a fast breath, in all mice (one-sample t-test, two-tailed, p < 0.001), so breathing influences the licking rhythm.
fig1f-licking-mode-switch  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 3; Figure 1f | During slow breathing, licking frequency increased abruptly to add licks within the breathing cycle (1, 2, 3 or 4 licks between breaths), keeping the fixed lick latency before the next inspiration, so licking shifted between modes
fig1i-breath-delayed-before-slow-lick  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 4; Figure 1i | Inspirations following licking were significantly delayed for slower licking frequencies, anticipating the next lick (one-sample t-test, two-tailed, p < 0.001), so licking influences breathing.
ed1-unidirectional-models-fail  dataset | Results, Coordination of breathing, licking, and swallowing, paragraph 4; Extended Data Figure 1d-i; Methods,
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/kaku-2025; grep -n '^#\|^[0-9]*\.\s\*\*\|^\*\*' verifier-1-report.md | head -60; echo ----; sed -n 1,40p verifier-2-report.md; echo ----; sed -n 1,25p verifier-3-report.md
```

```
1:**Verifier report: Kaku, Liu et al. 2025 on DANDI:001619 (0.251027.1953), round 1**
5:### A. Outcomes
49:### B. Problems
51:1. **[affects a conclusion]** `near_prebotc` / `above_amb`, cell 48. The AMB region is built from the positions of the 63 units the files label AMB: |ML| 1320–1500 µm and "ventral" meaning deeper than the deepest AMB unit (6760 µm). The O3 reading in the claims file uses the AMB structure's own extent, which the Allen annotation volume gives directly. This proxy leaves 13 quality units "near preBötC" in the whole dataset. That box decides fig2f, ed8bc, fig4e/f O2(b) and the proxy results for fig4d/g/h.
52:2. **[affects a conclusion]** Cells 59–65. Fig4d/g/h are tested on the dandiset's multi-directional sessions. ED Fig 12c, and the claims-file header itself, place the simultaneous recordings in the cued task. The notebook never checks whether they are in the archive. This is also a claims-file issue: its criteria ask for these tests on data the paper says came from elsewhere.
53:3. **[affects a conclusion]** Cells 7–8. The clock check only covers spikes against jaw video; airflow against video is never checked. Two outputs fit an airflow–video offset: the lick pause sits at −80 to +20 ms around swallow onset (cell 35), and 26% of inspirations fall inside a protrusion (cell 27). Either finding would also fit real behaviour, so the effect on fig1f-inspiration, fig1f-mode-switch latencies and ed1bc is uncertain.
54:4. **[affects a conclusion]** `movement_timing` / `detect_swallows`. `tongue_on_all` is not debounced. There are 285,579 intervals above 20 Hz or below 1 Hz, and mice DL028–DL035 have mean "lick" rates of about 37 Hz (cell 25). DL023 and DL028–DL035 have no session with ≥ 20 swallows (cell 35, by-mouse list), probably because the detector's 3.5–13 Hz lick-frequency rule fails on flicker. This may bias the samples for fig2-swallow-modulated-counts, fig2h, ed6e and fig1l/n. Flicker also enters ed1bc's onset histograms.
55:5. **[does no
[... 75 more lines not kept]
```

**Agent**

I have what I need: the record, the claims, all reports and the dataset entry (`catalystneuro` is empty). Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/kaku-2025-02.md",
 "content": "# kaku-2025, Kaku et al. 2025, second attempt\n\nThirteen claims reproduced on the dataset, six partially, five not reproduced\nand 21 blocked, 18 for missing data, one as `methods_underspecified`, one as\n`metadata_insufficient` and one as too large to run; `fig3b-licking-units-in-premotor-regions`,\nwhich also needs the premotor maps of reference 43 (`with_inputs`), is counted\napart and blocked for missing data, `fig3a-premotor-regions`, on those maps\nalone (`data: elsewhere`), is blocked as `other`, and the link claim\n`code-dataset-link` is reproduced (20,109 units pass the code's filter against\n20,300). Three outcomes rest on an assumption: `ed8e-licking-units-protrusion`,\non the bottom-view 2D tongue position, and `fig4e-licking-units-anticipate-breath`\nand `fig4f-breathing-units-anticipate-lick`, on judging the paper's recordings\nover all sessions. The first verification round agreed with 42 of the 48\noutcomes; it gave `fig4d-simultaneous-recordings`, both `fig4g` claims and\n`fig4h-fewer-correlations-outside-oscillator` as blocked for missing data, which\nthe author took, `ed8bc-prebotc-inspiration-phase` as not reproduced, and\n`region-spike-rates` as not reproduced where the record had partially\nreproduced, which the author kept with the disagreement recorded. The second\nround agreed with 46 of 48, still held `region-spike-rates` as not reproduced\nand would block `ed1-unidirectional-models-fail`; the author proposed that\nchange, and a third round reviewed that one claim and agreed, so the rounds\nagree on every outcome but `region-spike-rates`. It pins version 0.251027.1953.\nThe paper, Kaku, Liu et al., \"A brainstem map of orofacial rhythms\" (bioRxiv\npreprint, v1), records 20,300 brainstem units with Neuropixels probes in 31\nmice licking in a multi-directional task, with airflow for breathing and\nDeepLabCut tracking of jaw and tongue, and reports how licking, breathing and\nswallowing are coordinated, maps of units tuned to each, a licking premotor\nnetwork that generates rhythm, coupled licking and breathing oscillators, and\ndescending control at lick initiation. The claims were written from the\npreprint v1 and its Extended Data legends, with the methods fixed by the\npaper's code (NuoLiLabBCM/KakuEtAl2025 at fbc0abe), which was ported to the NWB\nfiles. Of Figure 1, the breath delayed before a slower lick, the latencies\nafter a swallow and the prolonged lick and breath cycles (33.45 and 47.99 ms)\nreproduce, and the breath interval across a swallow is preserved; but 26.41%\nof inspirations within lick bouts fall inside a tongue protrusion, against 5%\n(41.29% to 41.47% at chance), the lick-to-inspiration latency spreads by 62%\nacross the licking modes where the criterion allows 20%, 4 of 20 mice give no\npositive lick delay before a slow breath, the lick interval across a swallow\nis not preserved (+120.5 ms) and the lick pause at swallows falls before the\ncriterion's window. Of Figure 2, the locations of licking and breathing units\nreproduce, the tuned-unit counts only under the significance reading that\ncounts every unit with MI > 0.6, and the swallow-modulated counts not at all;\nthe anticipation of the other rhythm by licking and breathing units (Figure\n4e-f) reproduces over all sessions. The cued task, the photostimulation, the\nrats, the raw videos and the simultaneous recordings of Figure 4d-h are not in\nthe dandiset, so Figures 3 to 5 apart from Figure 4e-f cannot be tested, and\nthe GLM of Extended Data Fig 7 would take about 11.3 hours. Round 1 found that\nthe region near the preBotzinger complex was built from the 63 units labelled\nAMB, that the simultaneous recordings belong to the cued task, that airflow\nwas not checked against video, that tongue detections flicker, and that\n`ed1`, `ed7` and `ed8i` were testable; in reply the regions were taken from the\nAllen CCF 2017 annotation volume, which moved `fig2f-breathing-units-location`\nand `ed8bc` from blocked to reproduced and `fig2h-swallow-units-location` to\npartially reproduced, `fig4f` moved to reproduced, the models of `ed1` were\nsimulated, and a clock check, a chance level and a flicker finding were added.\nRound 2 found that the text did not match the printed outputs for 11 outcomes;\nthe copy it read came from an earlier run of the same code, three new runs\nagreed with each other and with the text, and the cause of the difference was\nnot established. The blind reconciliation with `kaku-2025-01` found six\noutcomes changed, two by the label of a criterion with no partial outcome,\nthree by the reading of a method, and `fig2h` by an error in this attempt,\nwhich runs only one of the two swallow modulation readings the criterion\nneeds; all 15 earlier findings are still present, and the seven this attempt\nlacked were added as findings 14 to 20. The notebook ran in 36.8 minutes at\nfirst and about 49 minutes at the end; in development one run crashed on the\nmismatched histology lengths, which found that finding, and a full pass was\nkilled at 50 minutes with nothing saved.\n\nThe spike index of every unit is stored as the start of its spikes, not the\nend the NWB convention gives (critical): a standard reader such as pynwb gives\nevery unit the spikes of the unit before it, the first unit none, and drops the\nlast unit's spikes, and only the per-trial counts of the 'unit and trial pairs'\ntable show the right reading (34 of 34 files checked). The idx field of the 3D\ntracking is the trial number minus one in 19 sessions of 15 subjects, which\nthe files do not say (critical). In 19 of 335 files the CCF position and\nregion columns are longer than the units table, so the 971 quality units in\nthem have no position or region (major). The files hold the multi-directional\nlicking task only, with no trial types, lickport target, cues or stimulation\nmarkers, and none of the cued task, the photostimulation, the rat recordings,\nthe raw videos or the simultaneous recordings of Figure 4d-h (major). The\n'left'/'right' text of the unit locations puts 99.5% of 260,249 units on the\nside opposite to the one ccf_x gives if it increases to the right, and the\nfiles name neither the CCF axes nor their direction (major). Every trial\nstarts and stops at 0, so trials cannot be placed in session time; the CCF\ncolumns and the 3D tracking carry no axes or units, so which sign of x is the\nmouse's left is unknown; region names are full Allen names without acronyms;\nthe subject age reads P210W to P303W and the stimulus 'photostim' in all 335\nfiles; there are 335 probe files where the paper reports 339 insertions; the\ntwo files of each two-probe session hold the same airflow and tracking; and in\n8 mice (DL028 to DL035) the tongue likelihoods flicker within single\nprotrusions, giving licking rates of 36 to 43 Hz and no session with 20\nswallows, while in six mice (DL029 to DL034) the airflow peaks later against\nthe tongue, so a per-mouse offset of 20 to 30 ms cannot be excluded (all\nminor). Eight questions are put to the paper's authors: how the preBotzinger\ncomplex and the posterior-dorsal IRN/PARN were delimited and which 43\nrecordings are the simultaneous ones, the cross-correlation method the Results\ncite but the preprint lacks, which filter and significance test gave the\nFigure 2 counts, the window of the lick pause at swallows, the details of the\nsimulations of Extended Data Fig 1d-i, how full tongue protrusion was found\nand the axes of the 3D tracking, how the swallow modulation index is\nnormalised, and whether the unequal peak windows of Figures 1g and 4e were\ncompared with a random split.\n\nThe author's points on the protocol: the claims file blocks a claim whose\nreadings disagree where step 1.6 allows an assumption, and the claims file was\nfollowed; a finding added after the run forces a full re-run of about 35\nminutes, so finding cells should be written before the final run; no blocked\nreason fits a claim not run for lack of time, and `other` was used; data held\nelsewhere with no identifier has no blocked reason, and `other` was used; and\nseed checks over thousands of per-unit resamples are practical only inside the\nsingle pass, where all five seeds were computed.\n"
}
```

```
File created successfully at: docs/pilot-notes/kaku-2025-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/kaku-2025-02.md",
 "content": "In this dataset the brainstem maps of licking and breathing units and the anticipation of each rhythm by the other's neurons hold up, while the coordination of licking, breathing and swallowing holds up only in part. Breaths are delayed before slower licks and swallows prolong the ongoing lick and breath cycles, as reported. But 26% of inspirations within lick bouts fall during a tongue protrusion, where the paper says never, and the lick-to-inspiration latency is not fixed across licking modes. The counts of swallow-modulated units do not match under any reading of the method. The premotor network, the photostimulation and cued-task results and the simultaneous oscillator recordings could not be tested, as those data are not in the dandiset.\n"
}
```

```
File created successfully at: summaries/kaku-2025-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/kaku-2025-02.md; grep -c -i 'rather\|—\|\*\*' summaries/kaku-2025-02.md docs/pilot-notes/kaku-2025-02.md; git status --short
```

```
119 summaries/kaku-2025-02.md
summaries/kaku-2025-02.md:0
docs/pilot-notes/kaku-2025-02.md:0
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
?? docs/pilot-notes/kaku-2025-02.md
?? scripts
?? summaries/kaku-2025-02.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/kaku-2025-02.md",
 "old_string": "lick and breath cycles, as reported.",
 "new_string": "lick and breath cycles."
}
```

```
The file summaries/kaku-2025-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files and changed nothing else. Some files I did not create are untracked at the repository root (`.bashrc`, `.gitconfig`, `.vscode`, `scripts` and others); the reconcile report notes these too, and they should stay out of the commit.

## docs/pilot-notes/kaku-2025-02.md

# kaku-2025, Kaku et al. 2025, second attempt

Thirteen claims reproduced on the dataset, six partially, five not reproduced and 21 blocked: 18 for missing data, one as `methods_underspecified`, one as `metadata_insufficient` and one as too large to run. `fig3b-licking-units-in-premotor-regions` also needs the premotor maps of reference 43 (`with_inputs`), so it is counted apart; it is blocked for missing data. `fig3a-premotor-regions`, on those maps alone (`data: elsewhere`), is blocked as `other`, and the link claim `code-dataset-link` is reproduced (20,109 units pass the code's filter against 20,300). Three outcomes rest on an assumption: `ed8e-licking-units-protrusion`, on the bottom-view 2D tongue position, and `fig4e-licking-units-anticipate-breath` and `fig4f-breathing-units-anticipate-lick`, on judging the paper's recordings over all sessions. The first verification round agreed with 42 of the 48 outcomes; it gave `fig4d-simultaneous-recordings`, both `fig4g` claims and `fig4h-fewer-correlations-outside-oscillator` as blocked for missing data, which the author took, `ed8bc-prebotc-inspiration-phase` as not reproduced, and `region-spike-rates` as not reproduced where the record had partially reproduced, which the author kept with the disagreement recorded. The second round agreed with 46 of 48, still held `region-spike-rates` as not reproduced and would block `ed1-unidirectional-models-fail`; the author proposed that change, and a third round reviewed that one claim and agreed, so the rounds agree on every outcome but `region-spike-rates`. It pins version 0.251027.1953.

The paper, Kaku, Liu et al., "A brainstem map of orofacial rhythms" (bioRxiv preprint, v1), records 20,300 brainstem units with Neuropixels probes in 31 mice licking in a multi-directional task, with airflow for breathing and DeepLabCut tracking of jaw and tongue. It reports how licking, breathing and swallowing are coordinated, maps of units tuned to each, a licking premotor network that generates rhythm, coupled licking and breathing oscillators, and descending control at lick initiation. The claims were written from the preprint v1 and its Extended Data legends, with the methods fixed by the paper's code (NuoLiLabBCM/KakuEtAl2025 at fbc0abe), which was ported to the NWB files.

Of Figure 1, the breath delayed before a slower lick, the latencies after a swallow and the prolonged lick and breath cycles (33.45 and 47.99 ms) reproduce, and the breath interval across a swallow is preserved. But 26.41% of inspirations within lick bouts fall inside a tongue protrusion, against 5% (41.29% to 41.47% at chance). The lick-to-inspiration latency spreads by 62% across the licking modes where the criterion allows 20%, 4 of 20 mice give no positive lick delay before a slow breath, the lick interval across a swallow is not preserved (+120.5 ms), and the lick pause at swallows falls before the criterion's window. Of Figure 2, the locations of licking and breathing units reproduce, the tuned-unit counts only under the significance reading that counts every unit with MI > 0.6, and the swallow-modulated counts not at all. The anticipation of the other rhythm by licking and breathing units (Figure 4e-f) reproduces over all sessions. The cued task, the photostimulation, the rats, the raw videos and the simultaneous recordings of Figure 4d-h are not in the dandiset, so Figures 3 to 5 apart from Figure 4e-f cannot be tested, and the GLM of Extended Data Fig 7 would take about 11.3 hours.

Round 1 found that:
- the region near the preBotzinger complex was built from the 63 units labelled AMB;
- the simultaneous recordings belong to the cued task;
- airflow was not checked against video;
- tongue detections flicker;
- `ed1`, `ed7` and `ed8i` were testable.

In reply the regions were taken from the Allen CCF 2017 annotation volume, which moved `fig2f-breathing-units-location` and `ed8bc` from blocked to reproduced and `fig2h-swallow-units-location` to partially reproduced. `fig4f` moved to reproduced, the models of `ed1` were simulated, and a clock check, a chance level and a flicker finding were added. Round 2 found that the text did not match the printed outputs for 11 outcomes. The copy it read came from an earlier run of the same code; three new runs agreed with each other and with the text, and the cause of the difference was not established.

The blind reconciliation with `kaku-2025-01` found six outcomes changed: two because of how a criterion with no partial outcome was labelled, three because of how a method was read, and `fig2h` because of an error in this attempt, which runs only one of the two swallow modulation readings the criterion needs. All 15 earlier findings are still present, and the seven this attempt lacked were added as findings 14 to 20. The notebook ran in 36.8 minutes at first and about 49 minutes at the end. In development one run crashed on the mismatched histology lengths, which found that finding, and a full pass was killed at 50 minutes with nothing saved.

The spike index of every unit is stored as the start of its spikes, not the end the NWB convention gives (critical). A standard reader such as pynwb gives every unit the spikes of the unit before it, the first unit none, and drops the last unit's spikes; only the per-trial counts of the 'unit and trial pairs' table show the right reading (34 of 34 files checked). The idx field of the 3D tracking is the trial number minus one in 19 sessions of 15 subjects, which the files do not say (critical). In 19 of 335 files the CCF position and region columns are longer than the units table, so the 971 quality units in them have no position or region (major). The files hold the multi-directional licking task only, with no trial types, lickport target, cues or stimulation markers, and none of the cued task, the photostimulation, the rat recordings, the raw videos or the simultaneous recordings of Figure 4d-h (major). The 'left'/'right' text of the unit locations puts 99.5% of 260,249 units on the side opposite to the one ccf_x gives if it increases to the right, and the files name neither the CCF axes nor their direction (major).

The minor findings:
- every trial starts and stops at 0, so trials cannot be placed in session time;
- the CCF columns and the 3D tracking carry no axes or units, so which sign of x is the mouse's left is unknown;
- region names are full Allen names without acronyms;
- the subject age reads P210W to P303W and the stimulus 'photostim' in all 335 files;
- there are 335 probe files where the paper reports 339 insertions;
- the two files of each two-probe session hold the same airflow and tracking;
- in 8 mice (DL028 to DL035) the tongue likelihoods flicker within single protrusions, giving licking rates of 36 to 43 Hz and no session with 20 swallows;
- in six mice (DL029 to DL034) the airflow peaks later against the tongue, so a per-mouse offset of 20 to 30 ms cannot be excluded.

Eight questions are put to the paper's authors:
1. How were the preBotzinger complex and the posterior-dorsal IRN/PARN delimited, and which 43 recordings are the simultaneous ones?
2. What is the cross-correlation method the Results cite but the preprint lacks?
3. Which filter and significance test gave the Figure 2 counts?
4. Over what window was the lick pause at swallows measured?
5. What are the details of the simulations of Extended Data Fig 1d-i?
6. How was full tongue protrusion found, and what are the axes of the 3D tracking?
7. How is the swallow modulation index normalised?
8. Were the unequal peak windows of Figures 1g and 4e compared with a random split?

The author's points on the protocol:
- The claims file blocks a claim whose readings disagree where step 1.6 allows an assumption; the claims file was followed.
- A finding added after the run forces a full re-run of about 35 minutes, so finding cells should be written before the final run.
- No blocked reason fits a claim not run for lack of time; `other` was used.
- Data held elsewhere with no identifier has no blocked reason; `other` was used.
- Seed checks over thousands of per-unit resamples are practical only inside the single pass, where all five seeds were computed.

## summaries/kaku-2025-02.md

In this dataset the brainstem maps of licking and breathing units and the anticipation of each rhythm by the other's neurons hold up, while the coordination of licking, breathing and swallowing holds up only in part. Breaths are delayed before slower licks and swallows prolong the ongoing lick and breath cycles. But 26% of inspirations within lick bouts fall during a tongue protrusion, where the paper says never, and the lick-to-inspiration latency is not fixed across licking modes. The counts of swallow-modulated units do not match under any reading of the method. The premotor network, the photostimulation and cued-task results and the simultaneous oscillator recordings could not be tested, as those data are not in the dandiset.

## End of run

16 turns, 2 minutes, $1.40 at API prices, result: success.
