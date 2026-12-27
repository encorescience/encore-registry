# erb-2018 · recorder · run 49506538394

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py erb-2018; ls transcripts/erb-2018/; ls summaries | head; grep -n -A12 '1CC5-0BE\|erb-2018' targets/dandisets.json | head -40
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [EBRAINS:1CC5-0BE](https://search.kg.ebrains.eu/instances/889aefd8-70ca-4f12-a6c1-fe844bbab084) | [Erb et al. 2018](https://doi.org/10.1093/cercor/bhy243) | 0 | 0 | 0 | 1 (+28) | [`erb-2018`](entries/erb-2018) |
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
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -20 README.md | grep -n '|' | head -3; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; grep -n -B3 -A12 '1CC5-0BE' targets/dandisets.json
```

```
<persisted-output>
Output too large (37.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8667d3b1-9c51-423c-a129-a7b381eb9a07/tool-results/bjvljzj3c.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8667d3b1-9c51-423c-a129-a7b381eb9a07/tool-results/bjvljzj3c.txt"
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
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m3 '^| ' README.md; cat tools/readme_row.py | head -80; grep -n -B3 -A15 '1CC5-0BE' targets/dandisets.json; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md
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
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 '1cc5\|erb' targets/dandisets.json | head -60; wc -l attempts/erb-2018-01.yaml claims/erb-2018.yaml transcripts/erb-2018/*report.md
```

```
3394-  },
3395-  {
3396-   "dandiset": "000574",
3397:   "name": "Dataset of human medial temporal lobe neurons, scalp and intracranial EEG during a verbal working memory task",
3398-   "published_version": "0.250815.1108",
3399-   "asset_count": 37,
3400-   "size_gb": 107.32,
3401-   "data_standards": [
3402-    "Neurodata Without Borders (NWB)"
3403-   ],
3404-   "species": [
3405-    "Homo sapiens - Human"
3406-   ],
3407-   "approaches": [
3408-    "electrophysiological approach"
3409-   ],
3410-   "papers": [
3411-    {
3412-     "doi": "10.1126/sciadv.aav3687",
3413:     "title": "Persistent hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory load",
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -rln '1CC5\|889aefd8' targets; cd transcripts/erb-2018; for f in claims-report claims-check-report author-report verifier-1-report author-revise-1-report verifier-2-report author-revise-2-report; do echo "=== $f"; cat $f.md; done
```

```
<persisted-output>
Output too large (33.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8667d3b1-9c51-423c-a129-a7b381eb9a07/tool-results/b57w8wn99.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8667d3b1-9c51-423c-a129-a7b381eb9a07/tool-results/b57w8wn99.txt"
}
```

```
1	contributors.yaml
2	crcns.json
3	dandisets.json
4	description_papers.yaml
5	dryad.json
6	ebrains.json
7	ebrains_choices.yaml
8	figshare.json
9	openneuro.json
10	osf.json
11	physionet.json
12	pilot.yaml
13	reuse.yaml
14	reuse_datasets.json
15	sparc.json
16	zenodo.json
17	targets/ebrains_choices.yaml
18	targets/ebrains.json
19	=== claims-report
20	I wrote `claims/erb-2018.yaml`. It has 34 claims, and the quote checker passes with no problems.
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 '1CC5' targets/ebrains.json | grep -n -i 'catalyst\|name\|version' ; head -60 claims/erb-2018.yaml; grep -n -v '^\s*-\?\s*\(claim\|outcome\|reason\|agrees\)' attempts/erb-2018-01.yaml | head -5; grep -n '^[a-z_]*:' attempts/erb-2018-01.yaml
```

```
3:133-   "name": "Homology and Specificity of Natural Sound-Encoding in Monkey Auditory Cortex",
6:136-   "published_version": "v1",
8:138-   "versions": [
# Claims for Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019), "Homology and
# Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex", Cerebral Cortex 29(9),
# 3636-3650 (doi:10.1093/cercor/bhy243), tested on EBRAINS dataset 10.25493/1CC5-0BE.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record, from the PDF supplied by a person, as extracted to
# paper/10.1093-cercor-bhy243.txt: main text, Materials and Methods, figure legends, and the
# supplement (bhy243_supplementary_material.pdf, the figures and legends of Supplementary Figures
# S1 to S8). The supplement holds figures and legends only; it adds no methods or statistics.
#
# Code: the paper links no analysis code. It names the software used: BrainVoyager QX and
# BrainVoyager 20 (preprocessing, cortex-based alignment, surface maps), the NSL Tools package
# (http://www.isr.umd.edu/Labs/NSL/Software.htm) and "customized Matlab code" (not provided) for the
# sound features, and GLMdenoise (Kay et al. 2013) for denoising. No repository was read.
#
# Data the paper used. Macaque: three adult rhesus monkeys (M1 to M3; 2 females; 6 to 8 years),
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p attempts/erb-2018-01.yaml; sed -n 701,760p attempts/erb-2018-01.yaml; grep -n -i 'catalyst' targets/ebrains.json | head -3; sed -n 125,175p targets/ebrains.json
```

```
schema_version: 3
id: erb-2018-01
datasets:
- archive: ebrains
  id: 1CC5-0BE
  version: v1
  doi: 10.25493/1CC5-0BE
  relation: primary
missing_datasets:
- archive: dryad
  id: np4hs
  name: 'Data from: Reconstructing the spectrotemporal modulations of real-life sounds from fMRI response patterns
    (Santoro et al. 2017)'
  why: Holds the stimulus sounds the paper cites, the human stimulation protocols and the human 7 T runs the
    paper reanalyses. Its downloads need a Dryad API token, which this run did not have; the registry stages
    Dryad files only for Dryad targets, and the paper is not yet listed on this dataset.
- archive: ebrains
  id: 9BGG-8QU
  name: Comparative analyses of Natural Sound-Encoding in Human and Monkey Auditory Cortex (v1)
  why: The paper's second deposit on EBRAINS (same Knowledge Graph project, its description names Erb et al.,
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/ebrains.json'))
d=d if isinstance(d,list) else d.get('datasets',d)
for e in d:
  if isinstance(e,dict) and e.get('id')=='1cc5-0be': print(e.get('catalystneuro'))"; sed -n 754,775p attempts/erb-2018-01.yaml; grep -n 'agrees: false' attempts/erb-2018-01.yaml | wc -l; grep -n '^  - id:\|^- id:' claims/erb-2018.yaml | head -40
```

```
verifications:
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier read the EBRAINS data proxy and bucket listing
    and each zip's central directory itself, read the descriptor, tried the Dryad API and website downloads
    (401 and 403), found the controlled-access dataset 10.25493/9BGG-8QU, and tested parse_name on synthetic
    names. Its report is transcripts/erb-2018/verifier-1-report.md. Its other points and the replies follow.
    Problem 4 (run counts not interpreted for O3). A cell after finding-run-counts now says that the deposit
    is neither the collected nor the analysed set, so O3(a) is not available and M2's 60 runs cannot be chosen
    as the paper's 20 lowest of 80; finding 3 says so too. Problem 6 (echo time left unresolved). No change,
    as the verifier found the wording appropriate and the field is cut in the file. Problem 7 (monkeyaud.NAME
    loose). The pattern now requires the monkey in the file name to be the folder's (a backreference); all
    187 runs still parse. Not checked, raw or preprocessed runs. Cell 13 now prints the centre-of-mass trace
    of one run per monkey (range 0.35 to 0.40 mm along y, largest shift between volumes 0.19 to 0.44 mm), reported
    as consistent with uncorrected motion, not as shown. Not checked, the contents of 9BGG-8QU. Its public
    metadata are now printed and its file list answers 401; it is listed under missing_datasets.
  results:
  - claim: fig1a-modulation-model-above-chance
[... 37 more lines not kept]
```

**Agent**

All 34 claims are blocked. Round 1 disagreed only on the reason for the 5 human-only claims, and round 2 agreed with all 34. Now writing the two files.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/erb-2018-01.md",
 "content": "# erb-2018, Erb et al. 2018\n\nNo claim could be tested. The one claim on the dataset alone, `figs4-myelin-a1`,\nis blocked for missing data, and the 28 claims that also use the stimulus\nsounds the paper deposited at Dryad (doi:10.5061/dryad.np4hs, `with_inputs`)\nare counted apart and are all blocked as `metadata_insufficient`; the five\nclaims on the human data alone (`data: elsewhere`) are blocked as `other`, as\nthis run had no access to Dryad. No outcome rests on an assumption, since no\nanalysis ran. The first verification round agreed with 29 of the 34 outcomes\nand gave the five human claims as blocked for missing data where the record\nhad `not_runnable`; the author changed them to `other`, not `data_missing`, as\nthe protocol does not allow it for data deposited elsewhere, and the second\nround withdrew its objection and agreed with all 34. Nothing was proposed after\nit, so there was no third round. It pins v1. The paper, Erb, Armendariz, De\nMartino, Goebel, Vanduffel and Formisano, \"Homology and Specificity of Natural\nSound-Encoding in Human and Monkey Auditory Cortex\" (Cerebral Cortex\n29(9):3636-3650), models contrast-agent fMRI responses of three awake macaques\nto 168 natural sounds with frequency and spectrotemporal modulation features,\ncompares them with 7 T human data of Santoro et al. 2014 and 2017, and reports\nhomologous topographies for frequency and for temporal and spectral\nmodulations, with posterior regions preferring fast temporal and coarse\nspectral modulations, and a species difference in which macaque decoding is\nmost accurate at fast rates (> 30 Hz) and human at about 3 Hz. The claims were\nwritten from the version of record and its supplement, which holds figures\nand legends only; the paper links no code, and 12 details are left open (O1 to\nO12), among them the core and belt mask, the movement rule for discarded runs\nand the pairing in the signed-rank tests. The claims check removed one claim,\non a control the paper takes from Santoro et al. 2017, and added\n`macaque-modulations-decodable`. Every macaque claim needs each voxel's\nresponse to each sound, and the dataset does not say which sound was played\nwhen; the sounds and the human stimulation protocols on Dryad answered HTTP 401\nfrom the API and 403 from the website without a token, so the macaque claims\nare blocked by this run's lack of Dryad access as well as by what the dataset\nlacks. Each sequence has one length in all three monkeys (243, 223, 232, 245,\n235 and 238 volumes for train1 to train6, 233 for test1 and test2), which a\nfixed protocol per sequence would give, but whether the Dryad Experiment 1\nprotocols fit the macaque runs was not checked. Round 1 found that the pinned\ninputs were never obtained, that `not_runnable` is not an allowed reason, that\nthe claims file says the paper names no archive for the human data though it\ncites the Dryad deposit, that the run counts were not interpreted, and a second\nEBRAINS dataset of the paper, 10.25493/9BGG-8QU; in reply the notes say the\nblocking rests on Dryad access too, a question went to a reader in\n`questions/erb-2018.yaml`, the run counts were interpreted, and 9BGG-8QU was\nlisted under `missing_datasets`. Round 2 found sentences the outputs did not\nsupport, among them that neither M1's nor M2's deposit is the analysed set,\nwhich holds for M2 only, and that the paper calls the macaque design identical\nto the human protocols on Dryad, which are those of Santoro et al. 2017, a\nstudy the paper does not name there; these were corrected. The author's run\ntook about 30 minutes (07:24 to about 07:54 UTC), and the notebook ran in 138 s\nat first, with peak memory 1.1 GB, and 116 s at the end. Nothing failed in the\nfinal run; an int16 overflow in reading headers and Dryad's paged file list\nwere fixed during development.\n\nThe dataset holds no stimulation protocols (major): the 187 functional runs\n(53, 77 and 57 for M1 to M3) are named by the sequence they used, but no file\ngives when each of the 168 sounds was played or which sound it was, and the\nNIfTI headers carry no extension and an empty description, so no response to a\nsound can be estimated. The anatomy is not in the dataset (major): the paper\nand the data descriptor describe T1-weighted MPRAGE images of each monkey (0.4\nmm, 12 to 15 averaged volumes), but every file is a 4-D functional run, there\nis no mask or ROI of the auditory fields, and the T2-weighted images behind\nFig. S4 are described nowhere. M2 has 77 runs where the paper reports 80\ncompleted and 60 analysed after excluding the 20 with the lowest t-values, and\nnothing marks which were analysed, so the paper's selection cannot be repeated\n(dropping 20 from 77 would leave 57) (major); M1 has 53 runs against 60\ncompleted, which may be the set left after the movement exclusion, for which\nthe paper gives no number, and M3 has 57 as reported. The file names give M1 4\ndays from 28 February to 10 March 2014 and M3 3 days, where the paper says 4\nconsecutive days. Every header's db_name field reads 'TR:2600.000 TE:18', so\nthe echo time begins with 18 ms, where the paper and the descriptor give 30 ms\n(minor). No run is deposited twice, and TR, slice count and voxel size match\nthe paper. The paper's second EBRAINS dataset, 9BGG-8QU, is controlled access,\nso whether it holds the protocols, anatomy or human data is not known. No\nquestions are put to the paper's authors; the open point for them is whether\nthe macaque runs used the same protocol files as the human runs.\n\nThe author's points on the protocol: a public `elsewhere` or `with_inputs`\nsource that needs credentials (Dryad) gets no staging when the target is on\nanother archive, and no blocked reason fits it cleanly; `missing_datasets` is\ndefined for the paper's datasets, but the reused human deposit was listed\nanyway; the author is to fill `where` with an archive but may not edit the\nclaims file, so it was left as written and Dryad named in the notes; the\nnotebook layout assumes some claims are tested, so the blocked outcomes point\nto the cells showing why; and the clock check allows for no events only\nimplicitly, and it was stated that it could not be done for any run.\n"
}
```

```
File created successfully at: docs/pilot-notes/erb-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/erb-2018-01.md",
 "content": "None of the paper's main findings could be tested in this data: not the homologous macaque and human maps of frequency and of temporal and spectral modulations, nor the species difference in which macaque auditory cortex decodes fast temporal modulations best and human cortex about 3 Hz. The dataset holds the macaque fMRI runs but no record of which sound was played when, so no response to a sound can be estimated. The sounds and the human data are on Dryad, which this run could not download. The anatomy is missing too, so the myelin map could not be tested either.\n"
}
```

```
File created successfully at: summaries/erb-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/erb-2018-01.md; grep -c -i 'rather\|—\|\*\*' docs/pilot-notes/erb-2018-01.md summaries/erb-2018-01.md; git status --short
```

```
101 summaries/erb-2018-01.md
docs/pilot-notes/erb-2018-01.md:0
summaries/erb-2018-01.md:0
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
?? docs/pilot-notes/erb-2018-01.md
?? scripts
?? summaries/erb-2018-01.md
```

**Agent**

I wrote both files and changed nothing else. The other untracked entries in the repository root (`.bashrc`, `.gitconfig`, `scripts` and so on) were already there from the sandbox, as the author's report also says; the workflow's commit should leave them out. `targets/dandisets.json` has no entry for this EBRAINS dataset, so the notes say nothing about a CatalystNeuro conversion.

# erb-2018, Erb et al. 2018

No claim could be tested. The one claim on the dataset alone, `figs4-myelin-a1`, is blocked for missing data, and the 28 claims that also use the stimulus sounds the paper deposited at Dryad (doi:10.5061/dryad.np4hs, `with_inputs`) are counted apart and are all blocked as `metadata_insufficient`; the five claims on the human data alone (`data: elsewhere`) are blocked as `other`, as this run had no access to Dryad. No outcome rests on an assumption, since no analysis ran. The first verification round agreed with 29 of the 34 outcomes and gave the five human claims as blocked for missing data where the record had `not_runnable`; the author changed them to `other`, not `data_missing`, as the protocol does not allow it for data deposited elsewhere, and the second round withdrew its objection and agreed with all 34. Nothing was proposed after it, so there was no third round. It pins v1. The paper, Erb, Armendariz, De Martino, Goebel, Vanduffel and Formisano, "Homology and Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex" (Cerebral Cortex 29(9):3636-3650), models contrast-agent fMRI responses of three awake macaques to 168 natural sounds with frequency and spectrotemporal modulation features, compares them with 7 T human data of Santoro et al. 2014 and 2017, and reports homologous topographies for frequency and for temporal and spectral modulations, with posterior regions preferring fast temporal and coarse spectral modulations, and a species difference in which macaque decoding is most accurate at fast rates (> 30 Hz) and human at about 3 Hz. The claims were written from the version of record and its supplement, which holds figures and legends only; the paper links no code, and 12 details are left open (O1 to O12), among them the core and belt mask, the movement rule for discarded runs and the pairing in the signed-rank tests. The claims check removed one claim, on a control the paper takes from Santoro et al. 2017, and added `macaque-modulations-decodable`. Every macaque claim needs each voxel's response to each sound, and the dataset does not say which sound was played when; the sounds and the human stimulation protocols on Dryad answered HTTP 401 from the API and 403 from the website without a token, so the macaque claims are blocked by this run's lack of Dryad access as well as by what the dataset lacks. Each sequence has one length in all three monkeys (243, 223, 232, 245, 235 and 238 volumes for train1 to train6, 233 for test1 and test2), which a fixed protocol per sequence would give, but whether the Dryad Experiment 1 protocols fit the macaque runs was not checked. Round 1 found that the pinned inputs were never obtained, that `not_runnable` is not an allowed reason, that the claims file says the paper names no archive for the human data though it cites the Dryad deposit, that the run counts were not interpreted, and a second EBRAINS dataset of the paper, 10.25493/9BGG-8QU; in reply the notes say the blocking rests on Dryad access too, a question went to a reader in `questions/erb-2018.yaml`, the run counts were interpreted, and 9BGG-8QU was listed under `missing_datasets`. Round 2 found sentences the outputs did not support, among them that neither M1's nor M2's deposit is the analysed set, which holds for M2 only, and that the paper calls the macaque design identical to the human protocols on Dryad, which are those of Santoro et al. 2017, a study the paper does not name there; these were corrected. The author's run took about 30 minutes (07:24 to about 07:54 UTC), and the notebook ran in 138 s at first, with peak memory 1.1 GB, and 116 s at the end. Nothing failed in the final run; an int16 overflow in reading headers and Dryad's paged file list were fixed during development.

The dataset holds no stimulation protocols (major): the 187 functional runs (53, 77 and 57 for M1 to M3) are named by the sequence they used, but no file gives when each of the 168 sounds was played or which sound it was, and the NIfTI headers carry no extension and an empty description, so no response to a sound can be estimated. The anatomy is not in the dataset (major): the paper and the data descriptor describe T1-weighted MPRAGE images of each monkey (0.4 mm, 12 to 15 averaged volumes), but every file is a 4-D functional run, there is no mask or ROI of the auditory fields, and the T2-weighted images behind Fig. S4 are described nowhere. M2 has 77 runs where the paper reports 80 completed and 60 analysed after excluding the 20 with the lowest t-values, and nothing marks which were analysed, so the paper's selection cannot be repeated (dropping 20 from 77 would leave 57) (major); M1 has 53 runs against 60 completed, which may be the set left after the movement exclusion, for which the paper gives no number, and M3 has 57 as reported. The file names give M1 4 days from 28 February to 10 March 2014 and M3 3 days, where the paper says 4 consecutive days. Every header's db_name field reads 'TR:2600.000 TE:18', so the echo time begins with 18 ms, where the paper and the descriptor give 30 ms (minor). No run is deposited twice, and TR, slice count and voxel size match the paper. The paper's second EBRAINS dataset, 9BGG-8QU, is controlled access, so whether it holds the protocols, anatomy or human data is not known. No questions are put to the paper's authors; the open point for them is whether the macaque runs used the same protocol files as the human runs.

The author's points on the protocol: a public `elsewhere` or `with_inputs` source that needs credentials (Dryad) gets no staging when the target is on another archive, and no blocked reason fits it cleanly; `missing_datasets` is defined for the paper's datasets, but the reused human deposit was listed anyway; the author is to fill `where` with an archive but may not edit the claims file, so it was left as written and Dryad named in the notes; the notebook layout assumes some claims are tested, so the blocked outcomes point to the cells showing why; and the clock check allows for no events only implicitly, and it was stated that it could not be done for any run.

---

None of the paper's main findings could be tested in this data: not the homologous macaque and human maps of frequency and of temporal and spectral modulations, nor the species difference in which macaque auditory cortex decodes fast temporal modulations best and human cortex about 3 Hz. The dataset holds the macaque fMRI runs but no record of which sound was played when, so no response to a sound can be estimated. The sounds and the human data are on Dryad, which this run could not download. The anatomy is missing too, so the myelin map could not be tested either.

## End of run

14 turns, 1 minutes, $0.72 at API prices, result: success.
