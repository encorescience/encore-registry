# belal-2026 · recorder · run 49226537081

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py belal-2026; ls transcripts/belal-2026/; cat attempts/belal-2026-01.yaml; grep -n -A12 '"001832"' targets/dandisets.json
```

```
<persisted-output>
Output too large (75.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c600134b-4533-4f5b-8fb1-d72001f48ffd/tool-results/bhf3y02cy.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [001832](https://dandiarchive.org/dandiset/001832) | [Belal et al. 2026](https://doi.org/10.64898/2026.06.17.732978) | 28 | 1 | 2 | 2 | [`belal-2026`](entries/belal-2026) |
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
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c600134b-4533-4f5b-8fb1-d72001f48ffd/tool-results/bhf3y02cy.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	| [001832](https://dandiarchive.org/dandiset/001832) | [Belal et al. 2026](https://doi.org/10.64898/2026.06.17.732978) | 28 | 1 | 2 | 2 | [`belal-2026`](entries/belal-2026) |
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
[... 795 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c600134b-4533-4f5b-8fb1-d72001f48ffd/tool-results/bhf3y02cy.txt",
 "offset": 816,
 "limit": 470
}
```

```
816	      frame itself; a real one-frame rise could not be told from a stimulus artifact.
817	    response: 'Outcome kept. A per-ROI time-to-peak table and the mean dF/F in the frames around the stimulus
818	      are now printed: the peak is in the first frame at or after the stimulus in 29 of 30 and 19 of 26
819	      ROIs, and the response decays over several frames after it.'
820	  - claim: fig8a-mcipark-th-loss
821	    agrees: true
822	    outcome: blocked
823	    reason: The assets are 184 icephys, 164 ophys, 4 RNAscope, a figure-metadata NWB and dataset_description.json.
824	      None hold TH immunostaining.
825	    response: No change.
826	  - claim: fig8d-mcipark-chi-psc-reduced
827	    agrees: true
828	    outcome: reproduced
829	    reason: W=0 and W=48, p=0.00067 for both. Same as the paper's statistics.
830	    response: No change.
831	  - claim: fig8e-mcipark-both-components-smaller
832	    agrees: true
833	    outcome: reproduced
834	    reason: p_holm=0.0013 for both components, all seeds.
835	    response: No change.
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/readme_row.py; grep -n -B3 -A3 '| Dandiset' README.md | head -20; grep -n -A25 '"001832"' targets/dandisets.json | grep -n -A3 catalyst; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; ls summaries | head; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c600134b-4533-4f5b-8fb1-d72001f48ffd/tool-results/b1152nm1s.txt

Preview (first 2KB):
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
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c600134b-4533-4f5b-8fb1-d72001f48ffd/tool-results/b1152nm1s.txt"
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
[... 563 more lines not kept]
```

**Agent**

Gathered the attempt record and five recent notes. Now the claims file, catalystneuro field, and reports.

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
L=d if isinstance(d,list) else d.get('dandisets',d)
for e in (L if isinstance(L,list) else L.values()):
    if isinstance(e,dict) and e.get('dandiset')=='001832':
        print({k:v for k,v in e.items() if k not in ('description',)})
c=yaml.safe_load(open('claims/belal-2026.yaml'))
print({k:v for k,v in c.items() if k!='claims'})
for x in c['claims']:
    print(x['id'], x.get('data','dataset'), '|', x.get('source', x.get('figure','')), '|', str(x.get('statement',''))[:160])
E
wc -w transcripts/belal-2026/*-report.md
```

```
{'schema_version': 2, 'paper': 'doi:10.64898/2026.06.17.732978', 'checks': [{'date': datetime.date(2026, 12, 13), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['fig3e-delta-kd-slow-not-fast, statistics - marked the fast component p (0.26985) as Holm-corrected. Figure 3 statistics.csv shows it is the adjusted value of the same call as the slow test, and the Methods say adjusted values are reported throughout.', 'disc-relative-amplitudes-similar, criterion - named the per-component dSPN against iSPN amplitude tests that Figure 2 graphs.R runs as a variant. The Discussion contrasts relative with absolute amplitudes, so they do not decide the claim.', 'fig5d-fast-gaba-suppresses-spikes, criterion - the M1 comparison is now with glutamate alone under M1 modulation. The control count of three spikes does not apply to the modulated cell.', 'figs4-dspn-m1-no-effect-fast, criterion - added a check that fast GABA boosts the subthreshold response (ratio above 1 at some positive Delta t). The statement claims this and the criterion did not test it.', 'fig9-cylinder-test-lesion, criterion - marked the three-quarters reading of "typically" as the registry\'s. Also noted that the TH-loss part of the statement rests on an example section and is tested only if TH images are deposited.', 'fig9g-6ohda-both-components-smaller, criterion - judged on direction (all four medians lower) with the Holm-adjusted tests from Figure 9 graphs.R reported. The old criterion required four significant tests, but the Results say only "smaller", with no significance and no printed test. The code\'s own table (Figure 9 additional statistics.csv) gives adjusted p = 0.052 for the iSPN fast amplitude, so the old criterion asked more than the paper claims.', 'fig10g-npy-components-unchanged, source - added that the Results sentence cites Fig. 10c-f. The scatter of panel g shows the components.', 'figs6-beta2-reduction-similar-th-ndnf, criterion - replaced "partially reproduced when
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 9140,9200p targets/dandisets.json | grep -n -i -A3 'catalyst\|contributor'; cd transcripts/belal-2026; for f in author-report.md verifier-1-report.md author-revise-1-report.md; do echo "=== $f"; cat $f; done
```

```
2:   "catalystneuro": [
3:    "conversion code at https://github.com/catalystneuro/meletis-lab-to-nwb",
4:    "contributor Weigl, Szonja of CatalystNeuro"
5-   ]
6-  },
7-  {
--
34:   "catalystneuro": []
35-  },
36-  {
37-   "dandiset": "001833",
--
54:   "catalystneuro": []
55-  },
56-  {
57-   "dandiset": "001836",
=== author-report.md
I've done steps 1 to 5 of the Author protocol and built the handover (step 6). `python tools/entry.py check` passes with 0 errors, and the final clean run (`entry.py all`) passed in 39 min, with outputs identical to the run before it. Nothing is committed.

Files: `entries/belal-2026/` (notebook, `belal.py` with the port of the paper's R code, `belal_settings.py`, README, lock), `attempts/belal-2026-01.yaml`, and the handover in `executed/belal-2026/handover/`.
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'))
def walk(x):
    if isinstance(x,dict):
        if x.get('dandiset')=='001832': print(x.get('catalystneuro'), x.get('contributors','')); return
        for v in x.values(): walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
walk(d)"; cd transcripts/belal-2026; for f in verifier-2-report.md author-revise-2-report.md verifier-3-report.md author-revise-3-report.md; do echo "=== $f"; cat $f; done
```

```
[] 
=== verifier-2-report.md
**Verifier report, round 2: Belal et al. 2026 on DANDI:001832 (0.260611.2102)**

The claims file has 44 claims and the attempt record has 44 outcomes: 30 reproduced, 1 partially reproduced, 3 not reproduced and 10 blocked (2 `data_missing`, 8 `too_large`). The headers of both notebooks and the README give the same counts. Main notebook cells are "M" and simulation notebook cells are "S".

### 1. Outcomes

I agree with all 26 electrophysiology outcomes, the 2 imaging outcomes, the 3 RNAscope outcomes and the 2 `data_missing` blocks. My round-1 reasons still hold, and the new printouts in M15, M17 and M112 do not change any of them. Two have caveats:

- **disc-fast-slow-decay-order-of-magnitude** (partially reproduced, M33): I agree this is what the port gives. But the dSPN part that passes (8.0 and 11.4) depends on the port's dSPN fast decays, and those differ from the paper's (17.75 against 6.69 ms; 4 of 10 within 10%, M17). With the paper's own fits all four ratios are out of range (M17). The record says this, so the outcome is not evidence for the claim.
- **fig7c-ach-release-elevated-mcipark** (reproduced, M108): I agree with caveats. The model is still lmer in place of rlmer. The per-ROI peaks also match the paper's Figure 7 table in only 7 of 30 and 8 of 26 ROIs (M112), so the port's dF/F differs from the paper's. The port's p is 0.018; the paper's is 0.046; the slice means give 0.15.

The simulation outcomes:

| Claim | Agree? | Why |
|---|---|---|
| figs1-model-rheobase | yes | S14: iSPN brackets 117 to 140 pA, dSPN 141 to 170 pA, both inside tolerance; at 140 pA the iSPN fires and the dSPN does not. |
| fig4cd-fast-gaba-augments-subthreshold (assumed) | yes, with a caveat | S8: P2/P1 falls to 0.971 at Δt −10 ms; P3/P1 never falls below 1 (lowest 0.999996); no dendritic peak above −43.26 mV. The assumption is stated, but it is contestable: the Figure 4d legend plots the "resultant PSP amplitude … normalized to control", which read
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/belal-2026.yaml; grep -n -i 'title\|journal\|bioRxiv\|author' claims/belal-2026.yaml | head; cat summaries/alonso-2020-01.md summaries/allen-2026-01.md
```

```
# Claims for Belal, Perez-Rosello, Guven, Kocaturk, Xie, Ilijic, Tkatch, Li, Dauer, Assous, Tepper,
# Clarke & Surmeier (2026), "Cholinergic interneuron control of GABAergic circuits targeting spiny
# projection neurons is disrupted in parkinsonian models", bioRxiv preprint,
# doi:10.64898/2026.06.17.732978, tested on DANDI:001832.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-13, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the bioRxiv preprint, version 1 (posted 22 June 2026), as served by PubMed Central
# (PMC13320840, flattened text, paper/10.64898-2026.06.17.732978.txt): main text, Methods, figure
# legends of Figures 1 to 11. Supplement 1 (NIHPP2026.06.17.732978v1-supplement-1.pdf, legends and
# panels of Figures S1 to S6) is in the same text file and was read there. The PDF of the main
# figures was not supplied, so what a main panel shows is taken from the text and the legends.
# Several Results sentences cite panel letters that differ from the legends (Figure 9; see the
# claims).
#
# Code read:
#   - Analysis code, github.com/vernonclarke/analysis_Belal2026 at commit
#     ff4ef821be97fed85f690779911ce33df5163451 (archived as doi:10.5281/zenodo.20658501). One folder
#     per figure (Figures 1, 2, 3, 3B for panels 3g-l, 7, 8, 9, 10, 11 with S6, and S5), each with a
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 100,125p claims/belal-2026.yaml; grep -n -i 'elsewhere\|with_inputs' claims/belal-2026.yaml | head -5; grep -n -i 'duration\|took\|run time\|started' attempts/belal-2026-01.yaml | head
```

```
#     6-OHDA 9 (3); iSPN control 6 (4), 6-OHDA 5 (4).
#   - Figure 10: NPY-Cre x Drd1a-tdTomato or Drd2-eGFP mice, Chronos in NPY interneurons, 6-OHDA
#     or not; dSPN control 13 cells (5 animals), 6-OHDA 8 (3); iSPN control 6 (2), 6-OHDA 9 (3).
#   - Figure 11: RNAscope of Chrnb2 with Ndnf or Th probes in ChAT-Cre mice four weeks after
#     unilateral 6-OHDA, lesioned against unlesioned side, 39 to 45 cells from four mice per
#     condition; and ChAT-Cre x Ndnf-FlpO mice, Chronos in ChIs, recordings from NGFIs, control 7
#     cells (4 animals), 6-OHDA 11 cells (3 animals).
#   - Figure S5: an independent study (Rutgers and Cardiff authors) in ChAT-ChR2-eYFP mice with
#     6-OHDA in the SNc, saline on the other side, 32 to 34 C, CsCl internal, 2-ms blue light
#     every 30 s; 21 control and 21 6-OHDA cells (9 animals each).
# DANDI:001832 is titled "Cholinergic interneuron control of intrastriatal GABAergic circuits
# targeting spiny projection neurons is disrupted in Parkinson's disease models" and its
# description says it holds all raw and primary-processed data underlying this study. The Data
# availability statement says the neurophysiology, imaging and RNAscope data are in it. Whether it
# holds the TH immunostaining images and the cylinder test scores is the author's to find. Cleaned
# and summary data are also on Zenodo (doi:10.5281/zenodo.20029446) and in the analysis
# repository; they are the paper's own processed data and are not the data a claim is tested on.
schema_version: 2
paper: doi:10.64898/2026.06.17.732978
claims:
[... 15 more lines not kept]
```

**Agent**

I have what I need. Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "summaries/belal-2026-01.md",
 "content": "The paper's main recording results hold up in this data: ChI-evoked GABAergic currents are similar in dSPNs and iSPNs, delta subunit knockdown cuts their slow component, and both parkinsonian models shrink them without changing kinetics, while NPY interneuron input is unchanged. Elevated acetylcholine release in MCI-Park slices and reduced Chrnb2 in neurogliaform interneurons also reproduce. Two component claims did not: the slow component is larger than the fast in only 4 of 10 dSPNs, and the neurogliaform slow decay is longer than the ChI-evoked one, on fits that vary between random starts. Most model simulations were too long to run, and two model thresholds miss by one grid step, as the paper does not say how it counts threshold. TH staining and cylinder-test scores are not deposited.\n"
}
```

```
File created successfully at: summaries/belal-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/belal-2026-01.md
```

```
127 summaries/belal-2026-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/belal-2026-01.md",
 "content": "The paper's main recording results hold up in this data: ChI-evoked GABAergic currents are similar in dSPNs and iSPNs, delta subunit knockdown cuts their slow component, and both parkinsonian models shrink them without changing kinetics, while NPY interneuron input is unchanged. Elevated acetylcholine release in MCI-Park slices and reduced Chrnb2 in neurogliaform interneurons also reproduce. Two component claims did not: the slow component is larger than the fast in only 4 of 10 dSPNs, and the neurogliaform slow decay is longer than the ChI-evoked one. Most model simulations were too long to run, and two model thresholds miss by one grid step, as the paper does not define threshold. TH staining and cylinder-test scores are not deposited.\n"
}
```

```
The file summaries/belal-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/belal-2026-01.md
```

```
117 summaries/belal-2026-01.md
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/belal-2026-01.md",
 "content": "# belal-2026, Belal et al. 2026\n\nTwenty-eight claims reproduced on the dataset, one partially, two not\nreproduced and two blocked, both for missing data; the eleven simulation\nclaims, run on the paper's NEURON model from its GitHub repository (`data:\nelsewhere`), are counted apart, with two reproduced, two not reproduced and\nseven blocked as too large to run. Three outcomes rest on an assumption:\n`fig11-ngfi-currents-decay-faster`, on charge over peak as the measure of\ndecay, `fig4cd-fast-gaba-augments-subthreshold`, on the P2/P1 ratio, and\n`figs2-m1-lowers-spike-threshold`, on a dendritic peak above -40 mV counted as\na spike; `disc-fast-slow-decay-order-of-magnitude` is seed sensitive. The first\nverification round agreed with all 33 outcomes on the dataset but not with the\neleven simulation claims, blocked as `not_runnable`, which is not an allowed\nreason, without any attempt to run the model; in reply the model was run, three\nclaims were decided and eight blocked as too large. The second round agreed\nwith 43 of the 44 outcomes and held that `figs3-gaba-synapse-threshold` was not\ntoo large at an estimated 0.8 h; the author ran it in part and proposed not\nreproduced, and a third round reviewed that one claim and agreed. It pins\nversion 0.260611.2102, the only published version. The paper, Belal,\nPerez-Rosello, Guven et al., \"Cholinergic interneuron control of GABAergic\ncircuits targeting spiny projection neurons is disrupted in parkinsonian\nmodels\" (bioRxiv preprint), reports that optogenetic stimulation of cholinergic\ninterneurons (ChIs) evokes gabazine-sensitive PSCs in dSPNs and iSPNs with a\nfast and a slow component, that GABA-A delta subunit knockdown reduces the slow\ncomponent and that NGFI-evoked PSCs are slow, models in an iSPN and a dSPN how\nfast and slow GABA shape dendritic integration, and reports that ChI-evoked PSCs\nshrink in MCI-Park and 6-OHDA mice while NPY interneuron coupling does not, that\nACh release is elevated in prodromal MCI-Park slices, and that Chrnb2 mRNA falls\nin NDNF and TH interneurons. The claims were written from the preprint and its\nsupplement as text, without the figure PDF, and from the analysis code at\nff4ef821, whose fit settings the attempt transcribes and whose R functions it\nports, with the R fits replaced by bounded least squares in scipy. Most\nstatistics match the paper's printed W, V and p exactly. `fig2e-slow-component-larger`\nis not reproduced, as the slow component is larger in 4 of 10 dSPNs (the\npaper's own per-cell amplitudes give 5 of 10), and\n`fig3l-ngfi-slow-matches-chi-slow` is not reproduced, with an NGFI slow decay\nof 294.8 ms against 149.7 ms, p = 0.018. The order-of-magnitude claim is\npartial on the port's fits, whose dSPN fast decays differ from the paper's\n(median 17.75 against 6.69 ms), and with the paper's fits it would be not\nreproduced. `robustlmm::rlmer` could not be run, as R cannot be installed in the\nentry's locked Python environment, so the mixed models of Figures 7, 11 and S6\nare fitted by REML; for fig7c this gives p = 0.018 against the paper's 0.046,\nand the per-ROI peaks are within 1% of the paper's table in only 7 of 30 and 8\nof 26 ROIs. The model ran under NEURON 9.0.1 in place of 8.2.6. Its dendritic\nspike thresholds are 12 and 10 synapses against the paper's 11 and 9, and\nspiking first falls at 24 GABA synapses against about 20; both match the paper\nif its thresholds are read as the last value before the change, and that\nreading is put to a reader. Round 1 found that the port's fast decays differ\nfrom the paper's, that rlmer was replaced, that the nested mixed-model\noptimizer stops short of the optimum, and that the claim counts were wrong; in\nreply the paper's per-cell tables and the Figure 7 per-ROI peaks were printed\nbeside the port's, but the fits and the optimizer were not reworked for lack of\ntime, as building the simulation notebook took 2.3 hours. Round 2 found\nrun-time estimates in the too-large notes carried over from an earlier run,\nwhich were replaced by the printed values. The author's run took from 09:19 to\nabout 12:57 UTC, with three full runs of 39 min and peak memory 0.74 GB; an\nearly timing run of the fits took 38 min, so a coarse-then-full search was\nadded, and one fit (sub-m23316014) fails under one of the five seeds. The main\nnotebook took 56 min after round 1 and 65 min in one later run, so the last run\nwas given a limit of 80 min, where it took 54 min and the simulation notebook 47.\n\nThe TH immunostaining of Figures 8a and 9b and the cylinder-test scores used to\nselect lesioned mice are not in the dandiset, which holds 184 icephys, 164\nimaging and 4 RNAscope files (major); the analysis repository holds two example\nTH TIFFs, which were not used. Otherwise the recordings, group membership and\ncounts match the paper's code exactly, and the port's peak amplitudes match the\npaper's per-cell tables to within 1% in every cell but one. Each icephys file is\nits own subject and no file names the animal, so the paper's animal counts\ncannot be checked. The electrode metadata give a 5000 Hz low-pass filter where\nthe session descriptions and the Methods give 2 kHz, and the GRAB-ACh imaging\nfiles give 19.465 Hz where the Methods give 21.26 frames per second. The Figure\n3 CRISPR files name their only pharmacological level 'intensity 20 %' and omit\nthe A2a-eGFP reporter, and the Figure 3B files give Drd2-eGFP or Drd1a-eGFP\nwhere the paper names A2a-eGFP mice. The RNAscope table holds 77 and 90 NDNF\ncells where the Methods give 39 to 45 per condition; the paper's code uses all\n167, so the Methods' count is the likely error. In the paper's code, Figure S5\ntakes its baseline from the 100 ms after the stimulus and integrates from 100 to\n600 ms, which is not the total charge transfer the legend describes, though the\ncomparison keeps its direction with a pre-stimulus baseline (p = 4.9e-05). The\ntwo-component fits behind Figures 2, 3, 8 to 10 and S5 are not unique: different\nrandom starts give different decompositions for 33 cells. One question is put to\nthe paper's authors: which measure of decay Figure 11 means, as charge over peak\ngives p = 0.027 and a one-component fit p = 0.056.\n\nThe author's points on the protocol: it takes seeds per claim where one fit's\nrandom starts feed several claims, and each group's fits were seeded from the\nfirst claim that uses them; it gives no guidance on repeating expensive\nmulti-start fits under five seeds, which made the run five times longer; any\nedit to the entry, the README included, forces a full rerun; it does not say\nwhether a substitute for software with no equivalent is an assumption, a\ndeviation or a block, and a deviation was recorded; no blocked category fits a\nclaim left untested for lack of agent time; it does not say whether data in the\npaper's code repository count as deposited; the clock check assumes spikes and\ntrial tables, and voltage-clamp averages were checked before and after the\nstimulus with a shifted control; and the rule for findings about data fits\npoorly when the files and the code agree but the Methods differ.\n"
}
```

```
File created successfully at: docs/pilot-notes/belal-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -n -i '—\|rather' docs/pilot-notes/belal-2026-01.md summaries/belal-2026-01.md; git status --short
```

```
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
?? docs/pilot-notes/belal-2026-01.md
?? scripts
?? summaries/belal-2026-01.md
```

**Agent**

I wrote `docs/pilot-notes/belal-2026-01.md` and `summaries/belal-2026-01.md` and changed no other file; nothing is committed. The other untracked items at the repository root (`.bashrc`, `.gitconfig`, `.idea`, `scripts` and so on) were not created by me. The author's last report says they are sandbox mounts and should not be committed.

# belal-2026, Belal et al. 2026

Twenty-eight claims reproduced on the dataset, one partially, two not reproduced and two blocked, both for missing data; the eleven simulation claims, run on the paper's NEURON model from its GitHub repository (`data: elsewhere`), are counted apart, with two reproduced, two not reproduced and seven blocked as too large to run. Three outcomes rest on an assumption: `fig11-ngfi-currents-decay-faster`, on charge over peak as the measure of decay, `fig4cd-fast-gaba-augments-subthreshold`, on the P2/P1 ratio, and `figs2-m1-lowers-spike-threshold`, on a dendritic peak above -40 mV counted as a spike; `disc-fast-slow-decay-order-of-magnitude` is seed sensitive. The first verification round agreed with all 33 outcomes on the dataset but not with the eleven simulation claims, blocked as `not_runnable`, which is not an allowed reason, without any attempt to run the model; in reply the model was run, three claims were decided and eight blocked as too large. The second round agreed with 43 of the 44 outcomes and held that `figs3-gaba-synapse-threshold` was not too large at an estimated 0.8 h; the author ran it in part and proposed not reproduced, and a third round reviewed that one claim and agreed. It pins version 0.260611.2102, the only published version. The paper, Belal, Perez-Rosello, Guven et al., "Cholinergic interneuron control of GABAergic circuits targeting spiny projection neurons is disrupted in parkinsonian models" (bioRxiv preprint), reports that optogenetic stimulation of cholinergic interneurons (ChIs) evokes gabazine-sensitive PSCs in dSPNs and iSPNs with a fast and a slow component, that GABA-A delta subunit knockdown reduces the slow component and that NGFI-evoked PSCs are slow, models in an iSPN and a dSPN how fast and slow GABA shape dendritic integration, and reports that ChI-evoked PSCs shrink in MCI-Park and 6-OHDA mice while NPY interneuron coupling does not, that ACh release is elevated in prodromal MCI-Park slices, and that Chrnb2 mRNA falls in NDNF and TH interneurons. The claims were written from the preprint and its supplement as text, without the figure PDF, and from the analysis code at ff4ef821, whose fit settings the attempt transcribes and whose R functions it ports, with the R fits replaced by bounded least squares in scipy. Most statistics match the paper's printed W, V and p exactly. `fig2e-slow-component-larger` is not reproduced, as the slow component is larger in 4 of 10 dSPNs (the paper's own per-cell amplitudes give 5 of 10), and `fig3l-ngfi-slow-matches-chi-slow` is not reproduced, with an NGFI slow decay of 294.8 ms against 149.7 ms, p = 0.018. The order-of-magnitude claim is partial on the port's fits, whose dSPN fast decays differ from the paper's (median 17.75 against 6.69 ms), and with the paper's fits it would be not reproduced. `robustlmm::rlmer` could not be run, as R cannot be installed in the entry's locked Python environment, so the mixed models of Figures 7, 11 and S6 are fitted by REML; for fig7c this gives p = 0.018 against the paper's 0.046, and the per-ROI peaks are within 1% of the paper's table in only 7 of 30 and 8 of 26 ROIs. The model ran under NEURON 9.0.1 in place of 8.2.6. Its dendritic spike thresholds are 12 and 10 synapses against the paper's 11 and 9, and spiking first falls at 24 GABA synapses against about 20; both match the paper if its thresholds are read as the last value before the change, and that reading is put to a reader. Round 1 found that the port's fast decays differ from the paper's, that rlmer was replaced, that the nested mixed-model optimizer stops short of the optimum, and that the claim counts were wrong; in reply the paper's per-cell tables and the Figure 7 per-ROI peaks were printed beside the port's, but the fits and the optimizer were not reworked for lack of time, as building the simulation notebook took 2.3 hours. Round 2 found run-time estimates in the too-large notes carried over from an earlier run, which were replaced by the printed values. The author's run took from 09:19 to about 12:57 UTC, with three full runs of 39 min and peak memory 0.74 GB; an early timing run of the fits took 38 min, so a coarse-then-full search was added, and one fit (sub-m23316014) fails under one of the five seeds. The main notebook took 56 min after round 1 and 65 min in one later run, so the last run was given a limit of 80 min, where it took 54 min and the simulation notebook 47.

The TH immunostaining of Figures 8a and 9b and the cylinder-test scores used to select lesioned mice are not in the dandiset, which holds 184 icephys, 164 imaging and 4 RNAscope files (major); the analysis repository holds two example TH TIFFs, which were not used. Otherwise the recordings, group membership and counts match the paper's code exactly, and the port's peak amplitudes match the paper's per-cell tables to within 1% in every cell but one. Each icephys file is its own subject and no file names the animal, so the paper's animal counts cannot be checked. The electrode metadata give a 5000 Hz low-pass filter where the session descriptions and the Methods give 2 kHz, and the GRAB-ACh imaging files give 19.465 Hz where the Methods give 21.26 frames per second. The Figure 3 CRISPR files name their only pharmacological level 'intensity 20 %' and omit the A2a-eGFP reporter, and the Figure 3B files give Drd2-eGFP or Drd1a-eGFP where the paper names A2a-eGFP mice. The RNAscope table holds 77 and 90 NDNF cells where the Methods give 39 to 45 per condition; the paper's code uses all 167, so the Methods' count is the likely error. In the paper's code, Figure S5 takes its baseline from the 100 ms after the stimulus and integrates from 100 to 600 ms, which is not the total charge transfer the legend describes, though the comparison keeps its direction with a pre-stimulus baseline (p = 4.9e-05). The two-component fits behind Figures 2, 3, 8 to 10 and S5 are not unique: different random starts give different decompositions for 33 cells. One question is put to the paper's authors: which measure of decay Figure 11 means, as charge over peak gives p = 0.027 and a one-component fit p = 0.056.

The author's points on the protocol: it takes seeds per claim where one fit's random starts feed several claims, and each group's fits were seeded from the first claim that uses them; it gives no guidance on repeating expensive multi-start fits under five seeds, which made the run five times longer; any edit to the entry, the README included, forces a full rerun; it does not say whether a substitute for software with no equivalent is an assumption, a deviation or a block, and a deviation was recorded; no blocked category fits a claim left untested for lack of agent time; it does not say whether data in the paper's code repository count as deposited; the clock check assumes spikes and trial tables, and voltage-clamp averages were checked before and after the stimulus with a shifted control; and the rule for findings about data fits poorly when the files and the code agree but the Methods differ.

---

The paper's main recording results hold up in this data: ChI-evoked GABAergic currents are similar in dSPNs and iSPNs, delta subunit knockdown cuts their slow component, and both parkinsonian models shrink them without changing kinetics, while NPY interneuron input is unchanged. Elevated acetylcholine release in MCI-Park slices and reduced Chrnb2 in neurogliaform interneurons also reproduce. Two component claims did not: the slow component is larger than the fast in only 4 of 10 dSPNs, and the neurogliaform slow decay is longer than the ChI-evoked one. Most model simulations were too long to run, and two model thresholds miss by one grid step, as the paper does not define threshold. TH staining and cylinder-test scores are not deposited.

## End of run

17 turns, 2 minutes, $1.25 at API prices, result: success.
