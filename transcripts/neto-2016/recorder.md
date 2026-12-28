# neto-2016 · recorder · run 49449725088

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py neto-2016; ls transcripts/neto-2016/; wc -w attempts/neto-2016-01.yaml claims/neto-2016.yaml transcripts/neto-2016/*; grep -n -A12 -i 'spe-2\|neto' targets/dandisets.json | head -40
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:spe-2](http://crcns.org/data-sets/methods/spe-2) | [Neto et al. 2016](https://doi.org/10.1152/jn.00103.2016) | 12 | 1 | 2 | 4 | [`neto-2016`](entries/neto-2016) |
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
cd  grep -n -m3 '^| Data' README.md; grep -n -B3 -A12 'spe-2' targets/dandisets.json | head -40; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md; do echo "== $f"; cat $f; done; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba5c07d8-2736-4bdf-a875-f92f22643769/tool-results/bs5s9yb03.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba5c07d8-2736-4bdf-a875-f92f22643769/tool-results/bs5s9yb03.txt"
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
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m2 'Reproduced\|reproduced |' README.md; grep -n -i -B2 -A15 'neto\|spe-2' targets/dandisets.json | head -50; cat summaries/adams-2017-01.md; echo; cat summaries/alasfour-2024-01.md
```

```
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.
```

**Agent calls Bash**

```bash
cd  grep -n '| Paper\|Dataset |' README.md | head; head -c 600 targets/dandisets.json; echo; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('targets',d)
import sys
items = it if isinstance(it,list) else list(it.values())
for x in items:
  if 'spe-2' in json.dumps(x) or 'neto' in json.dumps(x).lower(): print(json.dumps(x,indent=1))
"
```

```
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 3 more lines not kept]
```

**Agent**

No entry for CRCNS:spe-2 exists in `targets/dandisets.json` (it's a DANDI list), so there's no CatalystNeuro field to cite. Checking the row's column meaning and reading the sources now.

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/readme_row.py; grep -n 'Reproduced' README.md | head -3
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
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/neto-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: neto-2016-01
3	datasets:
4	- archive: crcns
5	  id: spe-2
6	  version: unversioned
7	  doi: 10.6080/K0CC0XW0
8	  relation: primary
9	paper: doi:10.1152/jn.00103.2016
10	date: 2026-12-14
11	entry: neto-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 686 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/neto-2016/author-report.md transcripts/neto-2016/author-revise-1-report.md transcripts/neto-2016/author-revise-2-report.md transcripts/neto-2016/verifier-1-report.md transcripts/neto-2016/verifier-2-report.md
```

```
I've finished the attempt on neto-2016 against CRCNS spe-2 and run the handover. `tools/entry.py check` passes, and the clean run of the notebook passed in 16 minutes. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| calib-zeroing-repeatability, calib-misalignment, calib-3mm-target-error | blocked: data_missing |
| test-pulse-nearest | blocked: data_missing |
| sample-counts | reproduced (22 neurons within 200 µm, 34 configurations, 3 beyond 200 µm, 11 dates with a pair within 200 µm) |
| fig2-example-pair | reproduced (51.0 µm, 4.02 mV, 442 spikes, 0.958 Hz, largest channel 18, closest channel 9) |
| negative-first-juxta-pairs | reproduced |
| table1-p2p-amplitudes | reproduced (34 of 34) |
| table1-distances | reproduced (33 of 34) |
| table1-juxta-spike-counts | reproduced (34 of 34, all exact) |
| fig3-distance-major-factor | reproduced (Spearman ρ −0.769 over all pairs, −0.713 within 200 µm) |
| large-spikes-within-50um | reproduced under reading (a); farthest large spike at 47.6 µm |
| amplitude-range-50-150um | reproduced (38.17 to 5.00 µV) |
| beyond-150-no-spike | not reproduced |
| fig4d-easy-detection | reproduced, resting on an assumption |
| fig4e-hard-detection | reproduced (36 of 150 events, 0.240; channel 9 ties for the largest count) |
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -60 claims/neto-2016.yaml; grep -n -E '^  - id:|^- id:|location:|statement:|source:|where:|figure:' claims/neto-2016.yaml | head -120
```

```
# Claims for Neto, Lopes, Frazao, Nogueira, Lacerda, Baiao, Aarts, Andrei, Musa, Fortunato,
# Barquinha & Kampff (2016), "Validating silicon polytrodes with paired juxtacellular recordings:
# method and dataset", J Neurophysiol 116:892-903, doi:10.1152/jn.00103.2016, on CRCNS data set
# spe-2 (doi:10.6080/K0CC0XW0).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The version of record, open access in PubMed Central (PMC5002440), full text from
# Europe PMC's JATS XML: Introduction, Materials and Methods, Results, Discussion and the legends
# of Figures 1 to 6. Supplemental Table 1 (Table_1.xlsx, one row per paired-recording with
# distance, distance error, P2P amplitude, AP from bregma, depth, ADC channel and gain, juxta
# threshold, juxta spike count and the extracellular and pipette coordinates) was read from the
# PMC open-data file. The four supplemental movies (alignment, test pulse, two JTA movies) were
# not read; claim test-pulse-nearest rests on Movie S2 and quotes the Results. No PDF was
# supplied, so the figures were not opened; every number used below is printed in the text, a
# legend or Table 1. Fig. 5C's electrode identities (needed for claim fig5c-propagation-velocity)
# are only in the figure and could not be read.
#
# Code read. The paper links "analysis code" at www.kampff-lab.org/validating-electrodes, which
# now returns 404. The data set's description links the authors' code in
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -E '^  data:|^- id:|^  kind:' claims/neto-2016.yaml; sed -n 60,82p claims/neto-2016.yaml; sed -n 157,162p claims/neto-2016.yaml; sed -n 278,282p claims/neto-2016.yaml; sed -n 333,337p claims/neto-2016.yaml; sed -n 353,357p claims/neto-2016.yaml; sed -n 466,476p claims/neto-2016.yaml; ls questions/neto-2016.yaml && grep -c 'id:' questions/neto-2016.yaml
```

```
83:- id: calib-zeroing-repeatability
104:- id: calib-misalignment
128:- id: calib-3mm-target-error
143:- id: test-pulse-nearest
157:- id: sample-counts
191:- id: fig2-example-pair
224:- id: negative-first-juxta-pairs
239:- id: table1-p2p-amplitudes
250:- id: table1-distances
267:- id: table1-juxta-spike-counts
278:- id: fig3-distance-major-factor
293:- id: large-spikes-within-50um
313:- id: amplitude-range-50-150um
333:- id: beyond-150-no-spike
353:- id: fig4d-easy-detection
383:- id: fig4e-hard-detection
406:- id: fig5c-propagation-velocity
427:- id: fig5e-localized-signature
442:- id: fig6-depth-range
466:- id: sensitive-neurons-per-site
[... 59 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "summaries/neto-2016-01.md",
 "content": "The paper's central result, that extracellular spike amplitude falls with a neuron's distance from the polytrode, with large spikes only close to it, held up in this data, as did its table of spike counts, amplitudes and distances. The claim that neurons 150 um or more away show no spike did not hold: one at that distance has a 23 uV spike, which the paper's own table lists. The Figure 4 example of easy spike detection missed by one event on its channel, and the paper does not give the probe layout its detection software used. The propagation velocity and the localized signature on the 128-channel probe held. The calibration of the setup could not be tested, as its measurements are not in the dataset.\n"
}
```

```
File created successfully at: summaries/neto-2016-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/neto-2016-01.md
```

```
125 summaries/neto-2016-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/neto-2016-01.md",
 "content": "The paper's central result, that extracellular spike amplitude falls with a neuron's distance from the polytrode, with large spikes only close to it, held up in this data, as did its per-pair table. The claim that neurons 150 um or more away show no spike did not hold: one at that distance has a 23 uV spike, which the paper's own table lists. The Figure 4 example of easy spike detection missed by one event on its channel; the paper does not give the probe layout its detection software used. The propagation velocity and the localized 128-channel signature held. The setup's calibration could not be tested, as its measurements are not in the dataset.\n"
}
```

```
The file summaries/neto-2016-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/neto-2016-01.md
```

```
114 summaries/neto-2016-01.md
```

**Agent**

The summary is done at 114 words. Next I'm writing the notes.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/neto-2016-01.md",
 "content": "# neto-2016, Neto et al. 2016\n\nTwelve claims reproduced on the dataset, one partially, two not reproduced and\nfour blocked, all four for missing data; `sensitive-neurons-per-site`, a\ncalculation on published cell densities (`data: elsewhere`), is counted apart\nand reproduced (10.47 and 15.71 neurons per site). Two outcomes rest on an\nassumption: `fig4e-hard-detection`, that channel 9's count, shared with four\nother channels, counts as the largest, and `fig5e-localized-signature`, that\nthe criterion's neighbouring pairs need only one site in the group. The first\nverification round agreed with all 20 outcomes but held that\n`fig4d-easy-detection` passed only under a probe adjacency graph the claims\nfile does not name; in reply the author changed it to not reproduced. The\nsecond round agreed with all 20, and nothing was proposed after it, so there\nwas no third round. CRCNS has no versions, so the record gives the data set as\nunversioned, with DOI 10.6080/K0CC0XW0. The paper, Neto, Lopes, Frazao et al.,\n\"Validating silicon polytrodes with paired juxtacellular recordings: method and\ndataset\" (J Neurophysiol 116:892-903), records neurons in the cortex of\nanaesthetised rats with a juxtacellular pipette and a 32- or 128-channel\nsilicon polytrode at measured distances, and reports a calibration of the two\nmanipulators, that distance is the major factor in extracellular amplitude,\nthat large spikes are seen only within 50 um and no spike at 150 um or more,\nhow SpikeDetekt detects the juxtacellular spikes on the probe, a propagation\nvelocity of 0.55 m/s and a localized signature on the 128-channel probe. The\nclaims were written from the version of record and its Supplemental Table 1\nwithout its figures and movies; the authors' scripts were read at commit\nf138cf5, and the SpikeDetekt parameter and probe files are not among them. The\nthree calibration claims and the test pulse claim are blocked, as neither the\ncalibration measurements nor a test pulse recording is in the data set, and a\nscreen of all 272 ADC channels (158,560 one-second windows) finds no 20 Hz\ntrains of steps. The 34 pairs give Table 1's juxtacellular spike counts\nexactly, its JTA amplitudes for all 34 (to the fourth decimal on the\n32-channel probe, within 0.59 uV on the 128-channel probe) and its distances\nfor 33 of 34, with the reference point marked on each ReadMe's drawing;\ndistance and amplitude give a Spearman rho of -0.769 (n = 34).\n`beyond-150-no-spike` is not reproduced: 2015_09_09_Pair6.0 at 150.2 um has a\n23.4 uV spike, and 2014_11_13_Pair3.0 at 171.9 um has 6.56 uV, above the\nlargest of its 20 time-shifted controls (4.34 uV). `fig4d-easy-detection` is\nnot reproduced because under both of the criterion's graphs channel 13 has 388\nevents in the 0 ms bin against channel 18's 387; under the graph of the\nauthors' prb generator, a variant, channel 18 is largest, and which channel\ncomes first also changes with SpikeDetekt settings the paper does not give.\n`fig5c-propagation-velocity` reproduces at 0.545 m/s on sites 29 and 21, read\nfrom Fig. 5B and Fig. 2D in the supplement, and `fig6-depth-range` is partial\nbecause of one depth listed at 4,853.2 um. Round 1 also found that the fig5c\npass rested on a tie-break between sites, that fig5e's criterion read\nliterally would give partial, that the match on animals rested on counting\ndates, and that a single 50 ms shift was weak as a noise floor; in reply the\nsites were read from the figures, 19 more shifts, the test pulse screen and a\ncolumn by column comparison of DataSummary.xlsx with the paper's Table_1.xlsx\nwere added, and three questions went to a reader in `questions/neto-2016.yaml`.\nRound 2 asked that fig4e and fig5e be marked as assumed, which they were, found\nthat a SpikeDetekt variant changing only the extraction window tested no\nstability, and it was replaced by one joining components across gaps of up to\n3 samples, under which channel 18 is largest alone, and found sentences the\noutputs did not support, among them that amplitudes and distances were\nrecovered exactly, which were corrected. The author's session took about 1 h\n30 min, and the notebook, which streams 34 tar.gz archives (80 GB), ran in\nabout 16 minutes at first and 38.8 min at the end. The first full run failed\nwhen fsspec cut a request at 300 s, and in the last revision two of four runs\nfailed downloading the supplement from Europe PMC, which now retries.\n\nThe 2014_10_10_Pair2.0 row of the paper's 35-row Table 1 (65.96 um, 12.4 uV,\n997 spikes, the only 2014_10_10 neuron within 200 um) is neither among the 34\narchives nor in DataSummary.xlsx, and the data description says 22 neurons\nwhere the paper says 23 without naming the missing pair. All the findings are\nminor. DataSummary.xlsx and Table 1 give a depth of 4,853.2 um for\n2015_09_03_Pair6.0, which equals minus the pipette Z of Pair6.1 of the same\nneuron, and the distance listed for 2015_09_03_Pair6.1 (68.5 um) does not\nfollow from its coordinates, which give 54.8 um, but follows with the pipette\nZ of Pair6.0. The ReadMe of 2014_10_17_Pair2.0 gives 66 um where DataSummary,\nTable 1 and the coordinates give 97.7 um, and two ReadMes name a closest\nelectrode the coordinates do not give. The point on the probe that the\ncoordinates refer to is given only as a red marker on each ReadMe's drawing,\nand it changes between recording dates; the tip's distance from the sites is\ngiven nowhere, and for 2013_12_20_Pair1.0 the drawing marks the tip while the\nlisted distance is the one from the lowest site. The eight recordings of 2013\nto March 2014 are float32 with no voltage step in their ReadMe, and only the\ncode in Software.docx implies microvolts. The 128-channel recordings hold 128\nchannels, but the probe map omits channel 17. In two pairs the ADC file holds\n60 more samples than the amplifier file. The authors' 128-channel script sets\na juxtacellular gain of 50 where Table 1 gives 100, and filters at 5,000 Hz\nwhere the Methods give 14,250 Hz; Table 1 follows the 100 and the 5,000 Hz,\nand the distance code uses a 25 um pitch where the Methods give 22.5 um. The\nrepository's call of the prb generator stops with a TypeError, so the .prb\nfile the authors ran is not in it, and their find_peaks keeps the least\nnegative minimum for a negative threshold, which Table 1's 416.3 uV for\n2015_09_03_Pair9.0 follows. In the paper, the Results say no neuron at 150 um\nor more showed a spike, but Table 1 lists 2015_09_09_Pair6.0 at 150.2 um with\n23.5 uV, and the text does not name the two sites of Fig. 5C. One question is\nput to the paper's authors: which .prb file and parameters were used for the\n32-channel SpikeDetekt runs.\n\nThe author's points on the protocol: docs/archives/crcns.md covers zip files\nonly, where this data set is tar.gz, which was streamed start to end; fsspec's\nHTTP client cuts any request at 300 s, which is worth a line in crcns.md; the\nentry check forbids `imread`, but the reference points are drawings inside the\nReadMe files, which were decoded with pymupdf; the paper's Table 1 is under\n`paper/`, which the notebook may not read, so DataSummary.xlsx was used; it\ndoes not say whether a reading taken from the paper's code can be added to\nthose a criterion lists; and SpikeDetekt writes temporary files, against \"no\nfiles on disk\", so it was given a temporary directory deleted after each run.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  git status --short; grep -c -E '—|rather' docs/pilot-notes/neto-2016-01.md summaries/neto-2016-01.md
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
?? docs/pilot-notes/neto-2016-01.md
?? scripts
?? summaries/neto-2016-01.md
docs/pilot-notes/neto-2016-01.md:0
summaries/neto-2016-01.md:0
```

**Agent**

I wrote the two new files, `docs/pilot-notes/neto-2016-01.md` and `summaries/neto-2016-01.md`, and changed nothing else. The dataset, CRCNS:spe-2, has no entry in `targets/dandisets.json`, which lists only DANDI datasets. So there was no `catalystneuro` field to check, and the findings paragraph does not open with the CatalystNeuro sentence. The other untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and others) were already there before this run.

# neto-2016, Neto et al. 2016

Twelve claims reproduced on the dataset, one partially, two not reproduced and four blocked, all four for missing data; `sensitive-neurons-per-site`, a calculation on published cell densities (`data: elsewhere`), is counted apart and reproduced (10.47 and 15.71 neurons per site). Two outcomes rest on an assumption: `fig4e-hard-detection`, that channel 9's count, shared with four other channels, counts as the largest, and `fig5e-localized-signature`, that the criterion's neighbouring pairs need only one site in the group. The first verification round agreed with all 20 outcomes but held that `fig4d-easy-detection` passed only under a probe adjacency graph the claims file does not name; in reply the author changed it to not reproduced. The second round agreed with all 20, and nothing was proposed after it, so there was no third round. CRCNS has no versions, so the record gives the data set as unversioned, with DOI 10.6080/K0CC0XW0. The paper, Neto, Lopes, Frazao et al., "Validating silicon polytrodes with paired juxtacellular recordings: method and dataset" (J Neurophysiol 116:892-903), records neurons in the cortex of anaesthetised rats with a juxtacellular pipette and a 32- or 128-channel silicon polytrode at measured distances, and reports a calibration of the two manipulators, that distance is the major factor in extracellular amplitude, that large spikes are seen only within 50 um and no spike at 150 um or more, how SpikeDetekt detects the juxtacellular spikes on the probe, a propagation velocity of 0.55 m/s and a localized signature on the 128-channel probe. The claims were written from the version of record and its Supplemental Table 1 without its figures and movies; the authors' scripts were read at commit f138cf5, and the SpikeDetekt parameter and probe files are not among them. The three calibration claims and the test pulse claim are blocked, as neither the calibration measurements nor a test pulse recording is in the data set, and a screen of all 272 ADC channels (158,560 one-second windows) finds no 20 Hz trains of steps. The 34 pairs give Table 1's juxtacellular spike counts exactly, its JTA amplitudes for all 34 (to the fourth decimal on the 32-channel probe, within 0.59 uV on the 128-channel probe) and its distances for 33 of 34, with the reference point marked on each ReadMe's drawing; distance and amplitude give a Spearman rho of -0.769 (n = 34). `beyond-150-no-spike` is not reproduced: 2015_09_09_Pair6.0 at 150.2 um has a 23.4 uV spike, and 2014_11_13_Pair3.0 at 171.9 um has 6.56 uV, above the largest of its 20 time-shifted controls (4.34 uV). `fig4d-easy-detection` is not reproduced because under both of the criterion's graphs channel 13 has 388 events in the 0 ms bin against channel 18's 387; under the graph of the authors' prb generator, a variant, channel 18 is largest, and which channel comes first also changes with SpikeDetekt settings the paper does not give. `fig5c-propagation-velocity` reproduces at 0.545 m/s on sites 29 and 21, read from Fig. 5B and Fig. 2D in the supplement, and `fig6-depth-range` is partial because of one depth listed at 4,853.2 um. Round 1 also found that the fig5c pass rested on a tie-break between sites, that fig5e's criterion read literally would give partial, that the match on animals rested on counting dates, and that a single 50 ms shift was weak as a noise floor; in reply the sites were read from the figures, 19 more shifts, the test pulse screen and a column by column comparison of DataSummary.xlsx with the paper's Table_1.xlsx were added, and three questions went to a reader in `questions/neto-2016.yaml`. Round 2 asked that fig4e and fig5e be marked as assumed, which they were, found that a SpikeDetekt variant changing only the extraction window tested no stability, and it was replaced by one joining components across gaps of up to 3 samples, under which channel 18 is largest alone, and found sentences the outputs did not support, among them that amplitudes and distances were recovered exactly, which were corrected. The author's session took about 1 h 30 min, and the notebook, which streams 34 tar.gz archives (80 GB), ran in about 16 minutes at first and 38.8 min at the end. The first full run failed when fsspec cut a request at 300 s, and in the last revision two of four runs failed downloading the supplement from Europe PMC, which now retries.

The 2014_10_10_Pair2.0 row of the paper's 35-row Table 1 (65.96 um, 12.4 uV, 997 spikes, the only 2014_10_10 neuron within 200 um) is neither among the 34 archives nor in DataSummary.xlsx, and the data description says 22 neurons where the paper says 23 without naming the missing pair. All the findings are minor. DataSummary.xlsx and Table 1 give a depth of 4,853.2 um for 2015_09_03_Pair6.0, which equals minus the pipette Z of Pair6.1 of the same neuron, and the distance listed for 2015_09_03_Pair6.1 (68.5 um) does not follow from its coordinates, which give 54.8 um, but follows with the pipette Z of Pair6.0. The ReadMe of 2014_10_17_Pair2.0 gives 66 um where DataSummary, Table 1 and the coordinates give 97.7 um, and two ReadMes name a closest electrode the coordinates do not give. The point on the probe that the coordinates refer to is given only as a red marker on each ReadMe's drawing, and it changes between recording dates; the tip's distance from the sites is given nowhere, and for 2013_12_20_Pair1.0 the drawing marks the tip while the listed distance is the one from the lowest site. The eight recordings of 2013 to March 2014 are float32 with no voltage step in their ReadMe, and only the code in Software.docx implies microvolts. The 128-channel recordings hold 128 channels, but the probe map omits channel 17. In two pairs the ADC file holds 60 more samples than the amplifier file. The authors' 128-channel script sets a juxtacellular gain of 50 where Table 1 gives 100, and filters at 5,000 Hz where the Methods give 14,250 Hz; Table 1 follows the 100 and the 5,000 Hz, and the distance code uses a 25 um pitch where the Methods give 22.5 um. The repository's call of the prb generator stops with a TypeError, so the .prb file the authors ran is not in it, and their find_peaks keeps the least negative minimum for a negative threshold, which Table 1's 416.3 uV for 2015_09_03_Pair9.0 follows. In the paper, the Results say no neuron at 150 um or more showed a spike, but Table 1 lists 2015_09_09_Pair6.0 at 150.2 um with 23.5 uV, and the text does not name the two sites of Fig. 5C. One question is put to the paper's authors: which .prb file and parameters were used for the 32-channel SpikeDetekt runs.

The author's points on the protocol: docs/archives/crcns.md covers zip files only, where this data set is tar.gz, which was streamed start to end; fsspec's HTTP client cuts any request at 300 s, which is worth a line in crcns.md; the entry check forbids `imread`, but the reference points are drawings inside the ReadMe files, which were decoded with pymupdf; the paper's Table 1 is under `paper/`, which the notebook may not read, so DataSummary.xlsx was used; it does not say whether a reading taken from the paper's code can be added to those a criterion lists; and SpikeDetekt writes temporary files, against "no files on disk", so it was given a temporary directory deleted after each run.

---

The paper's central result, that extracellular spike amplitude falls with a neuron's distance from the polytrode, with large spikes only close to it, held up in this data, as did its per-pair table. The claim that neurons 150 um or more away show no spike did not hold: one at that distance has a 23 uV spike, which the paper's own table lists. The Figure 4 example of easy spike detection missed by one event on its channel; the paper does not give the probe layout its detection software used. The propagation velocity and the localized 128-channel signature held. The setup's calibration could not be tested, as its measurements are not in the dataset.

## End of run

17 turns, 2 minutes, $0.98 at API prices, result: success.
