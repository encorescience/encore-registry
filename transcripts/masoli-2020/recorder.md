# masoli-2020 · recorder · run 49814366704

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py masoli-2020; ls transcripts/masoli-2020/; wc -c attempts/masoli-2020-01.yaml claims/masoli-2020.yaml transcripts/masoli-2020/*; ls summaries | head
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:CHJG-7QC](https://search.kg.ebrains.eu/instances/7dc5d5d5-4323-41d6-bdfd-0b841cfe7000) | [Masoli et al. 2020](https://doi.org/10.1038/s42003-020-0953-x) | 3 | 1 | 4 | 12 (+1) | [`masoli-2020`](entries/masoli-2020) |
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
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
grep -m3 -B2 "^| Dataset\|^| Data" README.md | head; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo; cat summaries/alonso-2020-01.md summaries/adams-2017-01.md
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b54844b-c61c-48de-af6d-33375463292f/tool-results/ba65gfguz.txt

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

**Agent calls Bash**

```bash
cd transcripts/masoli-2020; for f in author-report.md author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md verifier-1-report.md verifier-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b54844b-c61c-48de-af6d-33375463292f/tool-results/b57gmv9ms.txt

Preview (first 2KB):
=== author-report.md
I did Author steps 1 to 5 and ran `handover` (step 6). `tools/entry.py check` reports 0 errors, and `all` passed from a clean environment in 820 s. I did not verify my own work and committed nothing. The handover is in `executed/masoli-2020/handover/`, the record in `attempts/masoli-2020-01.yaml`, and the entry in `entries/masoli-2020/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| passive-properties | not reproduced (Cm 3.17 pF is within tolerance; Rm 1.55 GOhm, Rs 43.5 MOhm and f VC 1.87 kHz are not) |
| fig1-subtype-proportions | not reproduced (17.9/64.3/17.9%; the required ordering fails) |
| fig1-early-stable-late-diverse | not reproduced (only 9 of 26 cells stay within 22% over the first 500 ms) |
| fig1c-finitial-linear | reproduced, `assumed: true` (holds with a -20 mV spike threshold, fails at 0 mV) |
| fig1d-accelerating-ifc-peak | reproduced |
| fig3a-kmeans-three-clusters | partially reproduced (k = 3 has to be imposed) |
| fig3a-accelerating-own-cluster | not reproduced |
| fig3b-ifc-by-subtype | reproduced |
| fig6b-models-late-adaptation | not reproduced (the mild adapting model's IFC is below the strong adapting one's) |
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b54844b-c61c-48de-af6d-33375463292f/tool-results/b57gmv9ms.txt"
}
```

```
1	=== author-report.md
2	I did Author steps 1 to 5 and ran `handover` (step 6). `tools/entry.py check` reports 0 errors, and `all` passed from a clean environment in 820 s. I did not verify my own work and committed nothing. The handover is in `executed/masoli-2020/handover/`, the record in `attempts/masoli-2020-01.yaml`, and the entry in `entries/masoli-2020/`.
3	
4	**1. Outcomes**
5	
6	| Claim | Outcome |
7	|---|---|
8	| passive-properties | not reproduced (Cm 3.17 pF is within tolerance; Rm 1.55 GOhm, Rs 43.5 MOhm and f VC 1.87 kHz are not) |
9	| fig1-subtype-proportions | not reproduced (17.9/64.3/17.9%; the required ordering fails) |
10	| fig1-early-stable-late-diverse | not reproduced (only 9 of 26 cells stay within 22% over the first 500 ms) |
11	| fig1c-finitial-linear | reproduced, `assumed: true` (holds with a -20 mV spike threshold, fails at 0 mV) |
12	| fig1d-accelerating-ifc-peak | reproduced |
13	| fig3a-kmeans-three-clusters | partially reproduced (k = 3 has to be imposed) |
14	| fig3a-accelerating-own-cluster | not reproduced |
15	| fig3b-ifc-by-subtype | reproduced |
16	| fig6b-models-late-adaptation | not reproduced (the mild adapting model's IFC is below the strong adapting one's) |
17	| fig7b-potassium-current-adaptation | not reproduced (the K+ difference is 0.6 to 2 pA, not 8; the 7.1 mV upstroke part holds) |
18	| fig2 ×2, fig3c/d/e, epsc-amplitude, ppr, fig8b, fig4 ×4, fig5 | blocked, `data_missing` |
19	| fig7a-cav22-ifc-correlation | blocked, `other` (the 150 models are not deposited) |
20	| fig8cd-model-sfc-sn | blocked, `not_runnable` (the published models contain no synapse) |
[... 276 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b54844b-c61c-48de-af6d-33375463292f/tool-results/ba65gfguz.txt"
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
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^| Data\|^| Dataset\|^|---" README.md | head -3; grep -n -B2 -A12 "CHJG-7QC" targets/dandisets.json; cat tools/readme_row.py | head -80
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
grep -n -i "chjg\|masoli" targets/dandisets.json | head; grep -n "^  - id:\|^    data:\|^    where:" claims/masoli-2020.yaml | head -80
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -rn -i "chjg\|7dc5d5d5" targets/ | head; ls targets; grep -n "id:\|data:" claims/masoli-2020.yaml | head -80
```

```
targets/ebrains_choices.yaml:34:  - 10.25493/CHJG-7QC
targets/ebrains.json:9048:   "id": "chjg-7qc",
targets/ebrains.json:9049:   "kg_id": "7dc5d5d5-4323-41d6-bdfd-0b841cfe7000",
targets/ebrains.json:9051:   "url": "https://search.kg.ebrains.eu/instances/7dc5d5d5-4323-41d6-bdfd-0b841cfe7000",
targets/ebrains.json:9052:   "doi": "10.25493/CHJG-7QC",
targets/ebrains.json:9056:    "10.25493/CHJG-7QC"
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
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9040,9075p targets/ebrains.json; sed -n 1,55p claims/masoli-2020.yaml
```

```
"relation": "IsDocumentedBy",
     "resource_type": "Preprint",
     "preprint": true
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "chjg-7qc",
   "kg_id": "7dc5d5d5-4323-41d6-bdfd-0b841cfe7000",
   "name": "Whole cell patch-clamp recordings of cerebellar granule cells",
   "url": "https://search.kg.ebrains.eu/instances/7dc5d5d5-4323-41d6-bdfd-0b841cfe7000",
   "doi": "10.25493/CHJG-7QC",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/CHJG-7QC"
   ],
   "released": "2020-03-24",
   "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
[... 71 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/masoli-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: masoli-2020-01
3	datasets:
4	- archive: ebrains
5	  id: CHJG-7QC
6	  version: v1
7	  doi: 10.25493/CHJG-7QC
8	  relation: primary
9	paper: doi:10.1038/s42003-020-0953-x
10	date: '2026-12-16'
11	entry: masoli-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 785 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "title\|abstract" claims/masoli-2020.yaml | head -30; grep -n -A4 "^  statement:" claims/masoli-2020.yaml | head -150
```

```
41:# The dataset's title and description on EBRAINS ("Whole cell patch-clamp recordings of
57:  statement: GrCs had a membrane capacitance of 3.1 pF, a membrane resistance of 1.1 GOhm and a
58-    series resistance of 22.8 MOhm, giving a cell plus electrode cutoff frequency of 2.6 kHz
59-    (n = 63).
60-  source: Methods, Experimental methods, Patch-clamp recordings and analysis, paragraph 2
61-  quote: The transients were reliably fitted with a bi-exponential function yielding membrane
--
92:  statement: Over 2 s current steps, 20.6% of GrCs were non-adapting, 66.7% adapting and 12.7%
93-    accelerating.
94-  source: Results, Different electroresponsive properties in cerebellar GrCs, paragraph 1;
95-    Discussion, paragraph 1
96-  quote: In some cells firing remained stable (non-adapting, 20.6%), in others it slowed-down or
--
121:  statement: All GrCs were silent at rest and their firing changed little over the first 500 ms
122-    of a step (less than about 20%), while over 2000 ms the change could exceed 80%.
123-  source: Results, Different electroresponsive properties in cerebellar GrCs, paragraph 1;
124-    Figure 1a and 1b
125-  quote: All recorded GrCs were silent at rest and their response frequency at 500 ms showed
--
142:  statement: In accelerating, adapting and non-adapting GrCs alike, the initial firing frequency
[... 130 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "summaries/masoli-2020-01.md",
 "content": "The paper's split of granule cells into non-adapting, adapting and accelerating subtypes did not hold up in this data: the subtype fractions, stable early firing and a separate cluster for accelerating cells did not reproduce, and k-means found three clusters only when three were imposed. The near-linear rise of initial firing with current and the accelerating cells' peak in firing acceleration did reproduce, the first only with a spike threshold the paper does not give. The mossy fiber filtering, synaptic and TRPM4 results could not be tested, as those recordings are not in the deposit, which holds 29 of the paper's 63 cells. In the four published models, the adaptation order and the K+ current behind adaptation did not reproduce.\n"
}
```

```
File created successfully at: summaries/masoli-2020-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/masoli-2020-01.md
```

```
120 summaries/masoli-2020-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/masoli-2020-01.md",
 "old_string": "the first only with a spike threshold the paper does not give.",
 "new_string": "the first only under a spike threshold the paper does not state."
}
```

```
The file summaries/masoli-2020-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/masoli-2020-01.md",
 "old_string": "as those recordings are not in the deposit, which holds",
 "new_string": "as those recordings are not deposited; the dataset holds"
}
```

```
The file summaries/masoli-2020-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/masoli-2020-01.md",
 "content": "# masoli-2020, Masoli et al. 2020\n\nThree claims reproduced on the dataset, one partially, four not reproduced and\ntwelve blocked, all for missing data; `fig8b-ppr-release-probability`, which\nalso needs the model's PPR/p curve (`with_inputs`), is counted apart and is\nblocked for missing data, and the four claims on the published models (`data:\nelsewhere`) are counted apart, with `fig6b-models-late-adaptation` and\n`fig7b-potassium-current-adaptation` not reproduced,\n`fig7a-cav22-ifc-correlation` blocked as `other` and `fig8cd-model-sfc-sn` as\n`not_runnable`. One outcome, `fig1c-finitial-linear`, rests on an assumption,\nthe -20 mV spike threshold. Both verification rounds agreed with all 25\noutcomes; the first verifier gave fig7a and fig8cd as blocked for missing data,\nwhich the protocol does not allow for claims on data elsewhere, and the second\naccepted the author's categories. Nothing was proposed after round 2, so there\nwas no third round. It pins version v1, the only version. The paper, Masoli,\nTognolina, Laforenza, Moccia and D'Angelo (Communications Biology,\ndoi:10.1038/s42003-020-0953-x), records cerebellar granule cells (GrCs) in\nslices from 18 to 24 day old rats and reports that under 2 s current steps they\nfall into non-adapting, adapting and accelerating subtypes, that k-means splits\nthe non-accelerating cells into three clusters, that the subtypes filter mossy\nfiber (MF) input differently, that accelerating cells carry TRPM4-like\ncurrents, and, in models, that Cav2.2 and K+ currents explain adaptation and\nthat release probability shapes the synaptic responses. The claims were written\nfrom the version of record and its supplement; the paper's code link, a live\npaper, holds no analysis code, only four optimized models and one example\nrecording per subtype. The dataset holds 29 of the paper's 63 cells with the\nstep protocol and 20 with the IV protocol, so only the excitability and passive\nclaims could be tested on it. The near-linear rise of f initial with current\nreproduces at -20 mV on the three example cells pooled (R2 0.836, within 0.90 ±\n0.09) and fails at 0 mV, the accelerating example's IFC peaks at 87.5% at 10\npA, and the subtypes' IFC converges at 20 pA, while their order at 10 pA holds\nby construction. The subtype fractions are 17.9/64.3/17.9%, with the ordering\nfailing in every reading; 55% to 67% of cells fail the 500 ms bound; the\nsilhouette never selects k = 3 with all fractions in tolerance, so k = 3 has\nto be imposed; and the accelerating cells do not form their own cluster. Of the\npassive properties only Cm (3.17 pF) is within tolerance, which is not\nevidence, as the fit does not resolve the fast transient in the 20 kHz files;\nRm is 1.55 GOhm in every variant against 1.1. In the four catalog models the\nmild adapting model adapts more than the strong adapting one (IFC -94.1%\nagainst -91.7% at 10 pA), and the K+ difference is 1.85 pA at the soma against\n8 ± 0.8, though the upstroke difference of 7.05 mV is within range. Every MF,\nEPSC, PPR, TRPM4 and immunofluorescence claim is blocked. Round 1 found that\nthe fit method biases Cm and Rs, that part (i) of fig3b holds by construction,\nthat no output showed the substituted model ids to be the paper's models, that\nthe strong adapting model's ISI ran to the end of the step, and that the EPSP\nfiles' clamp mode and the models' mechanism lists were never printed; in reply\na synthetic test and a charge-integral variant were added, the live paper's\nlinks and the catalog records were printed, the ISI was made a complete\ninterval, which changed the K+ differences but no outcome, and four questions\nwent to a reader in `questions/masoli-2020.yaml` (the 0 mV threshold, the\nunscaled 8 ± 1 count, the circular part of fig3b and the 100 ms windows of\nfig1-early). Round 2 found sentences the outputs did not support, among them\nthe run time and that leaving out one fit \"changes little\" when it moves Cm\nout of tolerance, which were corrected, and the ABF reader was then checked\nagainst pyabf, with a largest difference of 0. The author's session took about\n2 h 25 min (08:54 to 11:18 UTC), and the notebook ran in 14 min at first,\nabout 9 of them simulating the models, and in about 18 min at the end (123 s\nreading and 870 s simulating). The data proxy failed some requests at random,\nso the loader retries, and `nrnivmodl` was not on PATH in the clean\nenvironment, which was fixed.\n\nThe dataset holds part of the paper's recordings (major): 29 cells with the 2 s\nstep protocol of the paper's 63, 20 with the IV protocol, and no voltage-clamp\nEPSC trains, TRPM4 recordings or images. Of the four example recordings the\nlive paper names, the mild adapting 101018_0012 (and its IV run 101018_0011) is\nnot in the dataset, though the live paper's bucket holds it, and the other\nthree are dataset files byte for byte, 18gen16_0005 as 180116_0005. The 15 EPSP\nfiles hold 5 MF pulses at 50 Hz in 1.7 s sweeps, all in current clamp, as the\ndataset's description says, and the paper's MF protocol (1 s of background at\n5 to 80 Hz followed by 250 ms at 100 Hz, n = 26), on which all its SFC and S/N\nresults rest, is not in the dataset (major). In the step files the second\nchannel, 'leak1', is labelled pA but holds the membrane potential with an\noffset of about -60, and the injected current is on no channel, only in the\nprotocol's epoch table; in the IV files 'leak1' is the current channel scaled\nby 0.1, and neither channel is described (minor). The data descriptor gives\nthe recording temperature as 30 C and the ages as p18 to p25, where the paper\nsays 32 C and 18 to 24 days (minor). Of the paper's models only the four\noptimized ones are public, under catalog ids other than those the live paper\ngives, which return 404; the 150 models analysed for Figure 7a and the MF-GrC\nsynapse model are not deposited, the catalog zips hold no synapse, and the\nmodels' cdp5_CR.mod does not compile under NEURON 9, so NEURON 8.2.7 was used.\nThree questions are put to the paper's authors: how spikes were detected, as a\n0 mV and a -20 mV threshold give different spike counts in 129 of 481 sweeps;\nhow Cm, Rm and Rs were derived from the fit, when 14 of the 20 IV files are\nsampled at 20 kHz, too slow for the fast transient; and which k-means settings\nand which rule for the accelerating cells were used.\n\nThe author's points on the protocol: a claim on data elsewhere whose data are\npublic nowhere cannot be blocked as `data_missing`, as the checker rejects it,\nso `other` was used; it does not say whether a standard choice that the claims\nfile says should not change the outcome, and does (the 0 mV threshold), needs a\nreader, and both readings were run with one adopted as an assumption and a\nquestion for the authors; inputs must be pinned by a DOI or a commit, and the\nmodel zips and the live paper's trace, in an unversioned bucket, were pinned by\nMD5; its rule against writing files to disk conflicts with compiling NEURON\nmodels, which were compiled in a temporary directory and recorded as a\ndeviation; and it does not say how to judge a criterion that refers to the\nreading that reproduced another claim when none did, and every reading was run.\n"
}
```

```
File created successfully at: docs/pilot-notes/masoli-2020-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/masoli-2020-01.md; cat summaries/masoli-2020-01.md; grep -c "—\|rather" docs/pilot-notes/masoli-2020-01.md summaries/masoli-2020-01.md; git status --short
```

```
119 summaries/masoli-2020-01.md
The paper's split of granule cells into non-adapting, adapting and accelerating subtypes did not hold up in this data: the subtype fractions, stable early firing and a separate cluster for accelerating cells did not reproduce, and k-means found three clusters only when three were imposed. The near-linear rise of initial firing with current and the accelerating cells' peak in firing acceleration did reproduce, the first only under a spike threshold the paper does not state. The mossy fiber filtering, synaptic and TRPM4 results could not be tested, as those recordings are not deposited; the dataset holds 29 of the paper's 63 cells. In the four published models, the adaptation order and the K+ current behind adaptation did not reproduce.
docs/pilot-notes/masoli-2020-01.md:0
summaries/masoli-2020-01.md:0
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
?? docs/pilot-notes/masoli-2020-01.md
?? scripts
?? summaries/masoli-2020-01.md
```

**Agent**

# masoli-2020, Masoli et al. 2020

Three claims reproduced on the dataset, one partially, four not reproduced and
twelve blocked, all for missing data; `fig8b-ppr-release-probability`, which
also needs the model's PPR/p curve (`with_inputs`), is counted apart and is
blocked for missing data, and the four claims on the published models (`data:
elsewhere`) are counted apart, with `fig6b-models-late-adaptation` and
`fig7b-potassium-current-adaptation` not reproduced,
`fig7a-cav22-ifc-correlation` blocked as `other` and `fig8cd-model-sfc-sn` as
`not_runnable`. One outcome, `fig1c-finitial-linear`, rests on an assumption,
the -20 mV spike threshold. Both verification rounds agreed with all 25
outcomes; the first verifier gave fig7a and fig8cd as blocked for missing data,
which the protocol does not allow for claims on data elsewhere, and the second
accepted the author's categories. Nothing was proposed after round 2, so there
was no third round. It pins version v1, the only version. The paper, Masoli,
Tognolina, Laforenza, Moccia and D'Angelo (Communications Biology,
doi:10.1038/s42003-020-0953-x), records cerebellar granule cells (GrCs) in
slices from 18 to 24 day old rats and reports that under 2 s current steps they
fall into non-adapting, adapting and accelerating subtypes, that k-means splits
the non-accelerating cells into three clusters, that the subtypes filter mossy
fiber (MF) input differently, that accelerating cells carry TRPM4-like
currents, and, in models, that Cav2.2 and K+ currents explain adaptation and
that release probability shapes the synaptic responses. The claims were written
from the version of record and its supplement; the paper's code link, a live
paper, holds no analysis code, only four optimized models and one example
recording per subtype. The dataset holds 29 of the paper's 63 cells with the
step protocol and 20 with the IV protocol, so only the excitability and passive
claims could be tested on it. The near-linear rise of f initial with current
reproduces at -20 mV on the three example cells pooled (R2 0.836, within 0.90 ±
0.09) and fails at 0 mV, the accelerating example's IFC peaks at 87.5% at 10
pA, and the subtypes' IFC converges at 20 pA, while their order at 10 pA holds
by construction. The subtype fractions are 17.9/64.3/17.9%, with the ordering
failing in every reading; 55% to 67% of cells fail the 500 ms bound; the
silhouette never selects k = 3 with all fractions in tolerance, so k = 3 has
to be imposed; and the accelerating cells do not form their own cluster. Of the
passive properties only Cm (3.17 pF) is within tolerance, which is not
evidence, as the fit does not resolve the fast transient in the 20 kHz files;
Rm is 1.55 GOhm in every variant against 1.1. In the four catalog models the
mild adapting model adapts more than the strong adapting one (IFC -94.1%
against -91.7% at 10 pA), and the K+ difference is 1.85 pA at the soma against
8 ± 0.8, though the upstroke difference of 7.05 mV is within range. Every MF,
EPSC, PPR, TRPM4 and immunofluorescence claim is blocked. Round 1 found that
the fit method biases Cm and Rs, that part (i) of fig3b holds by construction,
that no output showed the substituted model ids to be the paper's models, that
the strong adapting model's ISI ran to the end of the step, and that the EPSP
files' clamp mode and the models' mechanism lists were never printed; in reply
a synthetic test and a charge-integral variant were added, the live paper's
links and the catalog records were printed, the ISI was made a complete
interval, which changed the K+ differences but no outcome, and four questions
went to a reader in `questions/masoli-2020.yaml` (the 0 mV threshold, the
unscaled 8 ± 1 count, the circular part of fig3b and the 100 ms windows of
fig1-early). Round 2 found sentences the outputs did not support, among them
the run time and that leaving out one fit "changes little" when it moves Cm
out of tolerance, which were corrected, and the ABF reader was then checked
against pyabf, with a largest difference of 0. The author's session took about
2 h 25 min (08:54 to 11:18 UTC), and the notebook ran in 14 min at first,
about 9 of them simulating the models, and in about 18 min at the end (123 s
reading and 870 s simulating). The data proxy failed some requests at random,
so the loader retries, and `nrnivmodl` was not on PATH in the clean
environment, which was fixed.

The dataset holds part of the paper's recordings (major): 29 cells with the 2 s
step protocol of the paper's 63, 20 with the IV protocol, and no voltage-clamp
EPSC trains, TRPM4 recordings or images. Of the four example recordings the
live paper names, the mild adapting 101018_0012 (and its IV run 101018_0011) is
not in the dataset, though the live paper's bucket holds it, and the other
three are dataset files byte for byte, 18gen16_0005 as 180116_0005. The 15 EPSP
files hold 5 MF pulses at 50 Hz in 1.7 s sweeps, all in current clamp, as the
dataset's description says, and the paper's MF protocol (1 s of background at
5 to 80 Hz followed by 250 ms at 100 Hz, n = 26), on which all its SFC and S/N
results rest, is not in the dataset (major). In the step files the second
channel, 'leak1', is labelled pA but holds the membrane potential with an
offset of about -60, and the injected current is on no channel, only in the
protocol's epoch table; in the IV files 'leak1' is the current channel scaled
by 0.1, and neither channel is described (minor). The data descriptor gives
the recording temperature as 30 C and the ages as p18 to p25, where the paper
says 32 C and 18 to 24 days (minor). Of the paper's models only the four
optimized ones are public, under catalog ids other than those the live paper
gives, which return 404; the 150 models analysed for Figure 7a and the MF-GrC
synapse model are not deposited, the catalog zips hold no synapse, and the
models' cdp5_CR.mod does not compile under NEURON 9, so NEURON 8.2.7 was used.
Three questions are put to the paper's authors: how spikes were detected, as a
0 mV and a -20 mV threshold give different spike counts in 129 of 481 sweeps;
how Cm, Rm and Rs were derived from the fit, when 14 of the 20 IV files are
sampled at 20 kHz, too slow for the fast transient; and which k-means settings
and which rule for the accelerating cells were used.

The author's points on the protocol: a claim on data elsewhere whose data are
public nowhere cannot be blocked as `data_missing`, as the checker rejects it,
so `other` was used; it does not say whether a standard choice that the claims
file says should not change the outcome, and does (the 0 mV threshold), needs a
reader, and both readings were run with one adopted as an assumption and a
question for the authors; inputs must be pinned by a DOI or a commit, and the
model zips and the live paper's trace, in an unversioned bucket, were pinned by
MD5; its rule against writing files to disk conflicts with compiling NEURON
models, which were compiled in a temporary directory and recorded as a
deviation; and it does not say how to judge a criterion that refers to the
reading that reproduced another claim when none did, and every reading was run.

---

The paper's split of granule cells into non-adapting, adapting and accelerating subtypes did not hold up in this data: the subtype fractions, stable early firing and a separate cluster for accelerating cells did not reproduce, and k-means found three clusters only when three were imposed. The near-linear rise of initial firing with current and the accelerating cells' peak in firing acceleration did reproduce, the first only under a spike threshold the paper does not state. The mossy fiber filtering, synaptic and TRPM4 results could not be tested, as those recordings are not deposited; the dataset holds 29 of the paper's 63 cells. In the four published models, the adaptation order and the K+ current behind adaptation did not reproduce.

## End of run

18 turns, 2 minutes, $1.12 at API prices, result: success.
