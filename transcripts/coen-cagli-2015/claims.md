# coen-cagli-2015 · claims · run 49172940835

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools
```

```
<persisted-output>
Output too large (57.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/81ac0d79-29c6-452d-9cf0-5bdec0eb233a/tool-results/btx2zaij4.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 506 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *; head -40 10.1038-nn.4128.txt; cat pvc-8.data-description.txt | head -50
```

```
5689344 10.1038-nn.4128.supp-NIHMS721927-supplement-1.doc
 172927 10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf
 124767 10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf
 125243 10.1038-nn.4128.txt
  10079 pvc-8.data-description.txt
6122360 total
DOI: 10.1038/nn.4128
Version: author manuscript, PMC4624479 (PMC author manuscript, available for text mining)
Source: NCBI PMC efetch (JATS XML)
Stored: 2026-12-08
Extracted: JATS XML flattened
------------------------------------------------------------------------
Flexible Gating of Contextual Influences in Natural Vision

Identical sensory inputs can be perceived as strikingly different when embedded in distinct contexts. Neural responses to simple stimuli are also modulated by context, but the contribution of this modulation to the processing of natural sensory input is unclear. We measured surround suppression, a quintessential contextual influence, in macaque primary visual cortex with natural images. We found suppression strength varied substantially for different images. This variability was not well explained by existing descriptions of surround suppression, but it was predicted by Bayesian inference about statistical dependencies in images. In this framework, surround suppression was flexible: it was recruited when the image was inferred to contain redundancies, and substantially reduced in strength otherwise. Our results thus reveal a surprising gating of a basic, widespread cortical computation, by inference about the statistics of natural input.

The contextual modulation of perceptual and neural responses is ubiquitous in cognition and sensory processing 1 – 3 : how a stimulus is perceived or valued depends strongly on which other stimuli are currently present, or have recently been encountered. Contextual effects underlie phenomena as varied as visual saliency 4 , 5 and illusions 1 , 6 , adaptation aftereffects 2 , multisensory integration 7 and value encoding of multiple alternatives 8 .

A paradigmatic
[... 77 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "offset": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -l 10.1038-nn.4128.txt; grep -n "^##\|^=====\|^-----" 10.1038-nn.4128.txt
```

```
2859 10.1038-nn.4128.txt
6:------------------------------------------------------------------------
21:## RESULTS
25:## Variability of surround modulation with natural images
33:## Variability in surround suppression eludes existing models
47:## A principled account of surround suppression
59:## Flexible surround suppression
71:## Surround suppression is stronger for homogeneous images
79:## Comparing surround suppression for images, across neurons
87:## What determines image homogeneity?
93:## DISCUSSION
111:## Methods
113:## Animal preparation and data collection
119:## Visual stimuli and presentation
135:## Characterization of neuronal responses
143:## Inclusion criteria
147:## Standard normalization model
157:## Inference about homogeneity
165:## Flexible normalization model
169:## Model fitting
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "offset": 40,
 "limit": 245
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 285,340p 10.1038-nn.4128.txt; echo ----; sed -n 1845,1900p 10.1038-nn.4128.txt; grep -n -i "table\|github\|code avail\|http" 10.1038-nn.4128.txt | head -40
```

```
##### Supplement: NIHMS721927-supplement-2.pdf (Supplementary material; from PubMed Central's open-data files of PMC4624479 (pmc-oa-opendata)), extracted with PyMuPDF (dehyphenated, NFKC)

=== page 1 ===
Supplementary information 
Flexible Gating of Contextual Influences in Natural Vision  
R. Coen-Cagli, A. Kohn, O. Schwartz 
 
 
Supplementary Table 1 ................................................................................................................... 2 
Supplementary Modeling ................................................................................................................ 3 
1. 
Bayesian model and image statistics................................................................................... 3 
2. 
Image homogeneity and center-surround similarity ........................................................... 7 
 
 
 

=== page 2 ===
2 
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 340,420p 10.1038-nn.4128.txt; echo -----; sed -n 870,920p 10.1038-nn.4128.txt
```

```
<0.0001 
0.48, 0.64 
<0.0001 
1.24, 
1.58 
<0.0001 
Most phase-
sensitive units  
63 
0.69, 0.55 
<0.0001 
0.47, 0.61 
<0.0001 
1.45, 
1.61 
0.02 
Filter 
properties 
from gratings 
41 
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1900,2000p 10.1038-nn.4128.txt; sed -n 2740,2775p 10.1038-nn.4128.txt
```

```
SECTION & 
PARAGRAPH #
EXACT 
VALUE
DEFINED?
SECTION & 
PARAGRAPH #
REPORTED?
SECTION & 
PARAGRAPH #
EXACT VALUE
SECTION & 
PARAGRAPH #
VALUE
SECTION & 
PARAGRAPH #
example
1a 
one-way 
ANOVA
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,200p pvc-8.data-description.txt
```

```
- images: a cell array of images (the first 540 are natural, alternating one small one big; the 
remaining images are gratings). Further details about the images and gratings parameters are 
provided in the associated Matlab code described below. 
 
Notes: 
 
- The images were centered inside the aggregate receptive field of the array, therefore images 
were not well centered for some individual channels (typically 50-75%); the RF position relative to 
image center is included with the data files, as explained above. Spike sorting was performed 
only on well-centered channels.  
 

Page 2 of 2 
- Preprocessing for the original publication included shifting the spike trains by 50 ms, to account 
for response latency. This has not been performed on the data provided here, but is illustrated in 
the associated Matlab script.  
 
- RF_SPATIAL is not available (set to NaN) for files 08 to 10 
 
- RF_TUNING and P_HOMOG are not available (set to NaN) for non-centered neurons 
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2000,2740p 10.1038-nn.4128.txt | grep -v "^\s*$" | tr '\n' '|' | head -c 15000
```

```
ion. Last |paragrap|h.|Arithmetic mean |+/- 68% |confidence |interval|Meth|ods/ |Chara|cteriz|ation |of |neuro|nal |respo|nses. |First |paragr|aph.|+|-|1b|270|Images|Methods/ |Visual |stimuli |and |presentat|ion. |Paragrap|h 3.|Geometric mean |+/- standard |deviation|Figure |1 |captio|n|+|-|1b|Permutation |test for |Spearman |correlation |different |from 0.|Results|/ |Variabi|lity of |surrou|nd |modul|ation |with |natural |images|. |Paragr|aph 2.|207|Neurons|Results/ |Variability |of |surround |modulati|on with |natural |images. |Paragrap|h 2|Spearman's |correlation |coefficient|Result|s/ |Variab|ility of |surrou|nd |modul|ation |with |natura|l |image|s. |Paragr|aph 2|p=6*10-11|Results/ |Variabilit|y of |surround |modulati|on with |natural |images. |Paragrap|h 2|+|-|1c|38,591|207 neurons times |270 images per |neuron, minus |cases not passing |the inclusion |criteria (Methods/|Characterization of |neuronal |responses)|Results/ |Variability |of |surround |modulati|on with |natural |images. |Last |Paragrap|h.|Geometric mean |+/- 68% |confidence |interval|Result|s/ |Variab|ility of |surrou|nd |modul|ation |with |natura|l |image|s. Last |paragr|aph.|=== page 3 ===|3|nature neuroscience  |  reporting checklist|April 2015|+|-|3a|Bootstrap |paired t-test |for |modulation |ratio at high |surround |drive |smaller than |at low |surround |drive.|Results|/ |Variabi|lity in |surrou|nd |suppre|ssion is |not |well |captur|ed by |divisiv|e |normal|ization. |Paragr|aph 5|126|Neurons|Methods/ |Inclusion |criteria. |Geometric mean|Result|s/ |Variab|ility in |surrou|nd |suppr|ession |is not |well |captur|ed by |divisiv|e |norma|lizatio|n. |Paragr|aph 5|p<4*10-5|Results/ |Variabilit|y in |surround |suppress|ion is not |well |captured |by |divisive |normaliz|ation. |Paragrap|h 5|+|-|3b|Bootstrap |paired t-test |for |modulation |ratio at high |surround |drive |smaller than |at low |surround |drive.|Results|/ |Surrou|nd |suppre|ssion is |strong|er for |homog|eneous |natural |images|. |Para
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; sed -n 1,80p tools/claims_check.py; grep -n "kind\|data:" claims/*.yaml | awk -F: '{print $3,$4}' | sort | uniq -c | sort -rn | head -20
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "archive: crcns" claims/*.yaml | head -3; grep -n -A3 "^dataset:" $(grep -l "archive: crcns" claims/*.yaml | head -1); grep -n "with_inputs\|with_labels" docs/protocol.md | head; python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:4000])"
```

```
claims/bruno-2017.yaml
claims/deweese-2004.yaml
claims/eyherabide-2008.yaml
75:dataset:
76-  archive: crcns
77-  id: apl-1
78-  doi: 10.6080/K0SN074B
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
288:   - The notes of a `with_inputs` claim say which side a difference comes
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[4000:12000])"; sed -n 240,260p docs/protocol.md; head -30 claims/bruno-2017.yaml
```

```
will be judged. Written before the analysis is run.",
      "type": "string"
     },
     "depends_on": {
      "description": "Ids of claims in this file whose result this one uses.",
      "type": "array",
      "items": {
       "type": "string",
       "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
      }
     },
     "data": {
      "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
      "enum": [
       "dataset",
       "with_labels",
       "with_inputs",
       "elsewhere"
      ]
     },
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/coen-cagli-2015.yaml 2>/dev/null; ls claims/ | grep -i coen
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/nn.4128
title: Flexible gating of contextual influences in natural vision
datasets:
- archive: crcns
  id: pvc-8
  relation: primary
```

**Agent calls Bash**

```bash
sed -n 420,870p 10.1038-nn.4128.txt 2>/dev/null || true; cd paper; sed -n 420,870p 10.1038-nn.4128.txt | grep -v "^\s*$" | awk 'length>25' | head -120
```

```
Theory 38, 587-607, 1992; Portilla and Simoncelli, Int J Comp Vis 40, 49-70, 2000) and defined the filter 
outputs—k and s, as explained in the Methods—as the dot product between an image and the filters.  
When the filters are applied to homogeneous images, their outputs are dependent, because of global 
properties of the image. In this case, the filter outputs k and s are generated in the MGSM by multiplying 
local Gaussian variables by the same positive, scalar random variable denoted by ν (termed the mixer). 
The local Gaussian variables—κ and σ , with the same dimensionality as k and s—capture the strength 
of local image features in the RF and surround, respectively. Thus, the RF and surround filter outputs are 
While the dependencies between the elements of κ and σ are fully described by a covariance matrix 
, the joint probability distribution of the elements of k and s also have a variance dependence, 
because the multiplication by the common mixer ν scales both variances similarly. This variance 
(“bowtie”) dependence is a hallmark feature of applying V1-like filters to natural images (Schwartz and 
Simoncelli, Nat Neurosci 4, 819-825, 2001; Wainwright et al., Appl Comput Harmon Anal 11, 89-123, 
When the filters are applied to heterogeneous images, the filters’ outputs are independent. In this 
case, the filter outputs are generated as follows: 
where u is a mixer variable independent of ν , and κ and σ are described by two separate 
Inference in the Bayesian model and divisive surround normalization  
To specify the relation between the Bayesian model and the response of a neuron to an image, we 
assumed that V1 neurons aim to compute an optimal estimate of the local content of the image inside the 
RF, and thus to remove redundancy with the representation of nearby filters. This assumption is steeped 
in a rich literature that has argued that cortex tries to achieve an efficient representation by reducing 
[... 46 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/coen-cagli-2015.yaml",
 "content": "# Claims for Coen-Cagli, Kohn & Schwartz (2015), \"Flexible gating of contextual influences in\n# natural vision\", Nature Neuroscience 18, 1648-1655, doi:10.1038/nn.4128, on CRCNS data set pvc-8\n# (doi:10.6080/K0SB43P8).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-13,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the accepted author manuscript (PMC4624479, NIHMS721927), JATS XML flattened to text\n# under paper/: main text, Methods and figure legends; the supplementary .doc (legends and text of\n# Supplementary Figures 1 to 7); the Supplementary Information PDF (Supplementary Table 1 and\n# Supplementary Modeling 1 and 2); and the Nature Neuroscience reporting checklist (supplement 3),\n# which names the test and n for each figure. The version of record was not read. The data set's\n# description (paper/pvc-8.data-description.txt) was read only to know what it holds; no claim\n# comes from it.\n#\n# Code: the paper links none. The reporting checklist says \"Custom Matlab code was used to analyze\n# the data and to train the Bayesian model\" and \"The custom code can be provided upon request\". The\n# only link in the supplement is the natural image database used to train the Bayesian model\n# (http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip), which is data, not code.\n# So every method below comes from the Methods, legends, supplement and checklist alone.\n#\n# Data the paper used (Results, paragraph 1; Methods): 207 V1 neurons (well-isolated single units\n# and small multi-unit clusters) from Utah arrays (10 x 10 electrodes) in 3 anesthetized, paralyzed\n# adult male Macaca fascicularis; receptive fields 2 to 3 degrees from the fovea, lower visual\n# field. Stimuli, 100 ms each, then 200 ms gray, 20 repeats, pseudo-random order, monocular: 270\n# natural images, each shown small (50 px circular window, 1.04 deg) and large (150 px, 3.1 deg, in\n# one animal; 320 px, 6.7 deg, in two), mean pixel 116 and RMS contrast 0.6; and static gratings\n# (size series of 7 diameters 0.33 to 6.25 deg at 4 orientations and 1 cyc/deg; 16 orientations\n# and 8 spatial frequencies 0.25 to 7.26 cyc/deg at 1 deg; all at 4 phases). The response R is the\n# mean rate 50 to 150 ms after onset; spontaneous rate from the last 50 ms of the blank after each\n# image. 126 of the 207 neurons, those with evidence of surround modulation, carry most analyses\n# (Figs 2, 3, 5, 6, 7). Two further experiments (Supplementary Figs 2c and 5) recorded 91 neurons\n# in 1 animal with surround-rotated, morphed, white-noise and phase-scrambled images.\n#\n# Method fixed by the paper and used throughout: MR = R_large / R_small (raw rates), taken only for\n# images whose R_small is at least 1 SD above the spontaneous rate; NMR = MR / MR_grating, with\n# MR_grating from the most preferred static grating; averages of MR and NMR are geometric means\n# and tests are on their logarithms; error bars are 68% bootstrap intervals (10,000 resamples);\n# tests are bootstrap t-tests with 25,000 resamples, paired and one-sided except Figs 6b and 7e\n# (unpaired, two-sided), Fig. 1b uses a two-tailed permutation test; no correction for multiple\n# comparisons (checklist). An image is homogeneous for a neuron when the MGSM posterior\n# probability of homogeneity exceeds 0.5 (Methods, Flexible normalization model).\n#\n# Details the paper leaves open, named again in the criteria that need them:\n# - Which SD the 1 SD response criterion uses (the spontaneous rate's SD across trials, or the\n#   small-image response's SD across trials), and whether the spontaneous rate is per image or\n#   pooled over all blanks.\n# - How MR is handled when R_large is 0 (log undefined).\n# - Which grating gives MR_grating (the size series offers no 1 deg size; see fig1b).\n# - Whether geometric means are over neurons (per-neuron means first) or over pooled cases.\n# - The resampling of each cell's images \"to match the proportion of homogeneous and heterogeneous\n#   cases in natural images for the filters representing that cell\" (Methods, Visual stimuli,\n#   paragraph 4): which analyses it enters is not said, and it needs the MGSM run on the training\n#   database.\n# - Model fitting: the mean-variance scaling of the Gaussian likelihood, the optimizer and its\n#   starting points, and the exact oracle log-likelihood.\n# - The inclusion test that selects the 126 neurons (\"explained better\" by which measure).\n# - Which animal used the 150 px surround and which used the annular-grating centering criterion.\nschema_version: 2\npaper: doi:10.1038/nn.4128\nclaims:\n- id: fig1-mean-mr\n  statement: Enlarging natural images suppresses V1 responses on average; the geometric mean\n    modulation ratio (MR) for images that evoked a measurable response is 0.71 (68% c.i. 0.70 to\n    0.73) over 207 neurons.\n  source: Results, Variability of surround modulation with natural images, paragraph 2; Figure 1\n  quote: The geometric mean MR for natural images which evoked a measurable response was 0.71\n  statistics:\n  - test: bootstrap 68% confidence interval\n    ci:\n      level: 0.68\n      low: 0.70\n      high: 0.73\n    n: 207 neurons\n  expected:\n    quantity: geometric mean MR, natural images\n    value: 0.71\n    tolerance: 0.02\n  criterion: Tolerance is the paper's 68% interval (its far bound, 0.73, is 0.02 from the value).\n    Neurons are the 207 meeting the Methods' inclusion criteria (RF centered, and a response above\n    spontaneous to at least 4 small images). R is the mean rate 50 to 150 ms after onset, the\n    spontaneous rate the last 50 ms of the blank; an image enters when R_small is at least 1 SD\n    above spontaneous (Methods, Characterization of neuronal responses). Open, and each run\n    (a) SD of the spontaneous rate across trials or (b) SD of the small-image response across\n    trials; geometric mean (c) over neurons of each neuron's geometric mean MR, as n = 207\n    neurons suggests, or (d) over all pooled neuron and image cases; cases with R_large of 0\n    (e) dropped or (f) set to one spike in 20 trials (0.5 spikes/s). Reproduced when any reading\n    gives a value within tolerance.\n- id: fig1b-grating-correlation\n  statement: Across neurons, the mean MR for natural images is correlated with the MR measured\n    with the preferred grating (Spearman rho 0.42, permutation test p < 0.0001).\n  source: Results, Variability of surround modulation with natural images, paragraph 2; Figure 1b\n  quote: Across neurons, the mean MR for images was related to that measured with a preferred\n    grating (Spearman’s ρ = 0.42; permutation test p < 0.0001; Fig. 1b )\n  statistics:\n  - test: two-tailed permutation test of Spearman correlation\n    statistic: Spearman rho = 0.42\n    p: 0.0001\n    p_relation: \"<\"\n    n: 207 neurons\n  expected:\n    quantity: Spearman rho, mean image MR against preferred-grating MR\n    value: 0.42\n    tolerance: 0.042\n  depends_on:\n  - fig1-mean-mr\n  criterion: Image MR per neuron as in fig1-mean-mr. MR_grating is \"the suppression measured with\n    the most preferred static grating\" (Methods) at \"the preferred orientation and spatial\n    frequency\" windowed to 1 degree or 6.7 degrees (Figure 1 legend), averaged over the 4 phases.\n    The size series (1 cyc/deg) has no 1 deg size, so the readings are (a) large = the 6.25 deg\n    size-series grating at the preferred orientation, small = the 1 deg orientation or spatial\n    frequency series grating at the preferred orientation and spatial frequency; (b) both from\n    the size series at the preferred orientation, small = the size nearest 1 deg (0.89 or 1.44\n    deg), large = 6.25 deg. Reproduced when, under a reading, rho is within tolerance and the\n    two-tailed permutation test gives p < 0.0001.\n- id: fig1c-nmr\n  statement: Normalized MR (MR divided by the preferred-grating MR) varies widely across images,\n    from about 0.1 to 10, with a geometric mean of 1.48 (c.i. 1.47 to 1.49) over 38,591 neuron\n    and image cases, so suppression by images is typically weaker than by the preferred grating.\n  source: Results, Variability of surround modulation with natural images, paragraph 3; Figure 1c\n  quote: The NMR revealed strong variations in the suppression strength across images, with values\n    varying from 10-fold weaker than that provided by gratings ( NMR = 10) to 10-fold stronger (\n    NMR = 0.1). The geometric mean NMR was 1.48 (c.i. [1.47 1.49]\n  statistics:\n  - test: bootstrap 68% confidence interval\n    ci:\n      level: 0.68\n      low: 1.47\n      high: 1.49\n    n: 38,591 neuron and image cases\n  expected:\n  - quantity: geometric mean NMR\n    value: 1.48\n    tolerance: 0.01\n  - quantity: number of neuron and image cases\n    value: 38591\n    tolerance: 3859\n  depends_on:\n  - fig1b-grating-correlation\n  criterion: Tolerance of the mean is the paper's 68% interval. Cases are every neuron and image\n    pair passing the response criterion among the 207 neurons (checklist, \"207 neurons times 270\n    images per neuron, minus cases not passing the inclusion criteria\"). The readings of\n    fig1-mean-mr (SD, zero responses) and of fig1b-grating-correlation (which grating) apply.\n    Reproduced when, under one reading, the geometric mean and the count are within tolerance and\n    NMR values span at least 0.1 to 10.\n- id: fig1c-significant-weaker\n  statement: When an image's NMR differs significantly from 1, suppression is almost always weaker\n    than with the preferred grating (91.5% of 17,200 such cases).\n  source: Results, Variability of surround modulation with natural images, paragraph 3; Figure 1c\n    legend\n  quote: Further, when the NMR value was significantly different from 1 (black bars in Figure 1c ),\n    suppression was always weaker than with a preferred grating (91.5% of 17,200 cases)\n  expected:\n  - quantity: fraction of significant cases with NMR above 1\n    value: 0.915\n    tolerance: 0.0915\n  - quantity: number of cases with NMR significantly different from 1\n    value: 17200\n    tolerance: 1720\n  depends_on:\n  - fig1c-nmr\n  criterion: Significance at p < 0.05 (Figure 1c legend). The per-case test is not named. Under\n    the Methods' rule (bootstrap t-tests, 25,000 samples, on logarithms) the readings are (a) an\n    unpaired two-sided bootstrap t-test of the log trial responses, image pair against preferred\n    grating pair, on the log of the trial-resampled MR ratio; (b) a bootstrap of trials giving a\n    95% interval of log NMR that excludes 0. Reproduced when, under one reading, both numbers are\n    within tolerance (the fraction capped at 1).\n- id: sel-126-modulated\n  statement: Of the 207 neurons, 126 show evidence of surround modulation with natural images,\n    their responses being explained better by a model with surround modulation than by one\n    without.\n  source: Methods, Inclusion criteria; Results, Variability in surround suppression eludes\n    existing models, paragraph 2\n  quote: The 126 neurons on which the majority of our analyses were based ( Figs. 2 ,3,5,6,7), met\n    the additional criterion that they showed evidence of surround modulation with natural images\n  expected:\n    quantity: neurons with surround modulation\n    value: 126\n    tolerance: 12.6\n  depends_on:\n  - fig2-standard-model\n  - fig5b-flexible-better\n  criterion: The comparison model without surround modulation is read as the center model of\n    Supplementary Figure 1 (the numerator of eq. (1), no normalization), or as eq. (1) with\n    gamma = 0. The measure is not named; the readings are (a) the cross-validated prediction\n    quality of the better of the standard and flexible models exceeds that of the no-surround\n    model; (b) the same with the fitted log-likelihood on all images; (c) a likelihood-ratio\n    test at p < 0.05 of the better surround model against the no-surround model (gamma = 0,\n    nested). Reproduced when one reading gives a count within tolerance.\n- id: fig2-standard-model\n  statement: The standard divisive normalization model, with an image-dependent surround,\n    accounts for only about half of the explainable variance in responses to large images; its\n    mean cross-validated prediction quality is 0.53 (c.i. 0.46 to 0.58).\n  source: Results, Variability in surround suppression eludes existing models, paragraph 4;\n    Figure 2b; Figure 5b\n  quote: We found that the standard normalization model accounted for only about half of the\n    explainable variance in the responses to large images, on average. The mean prediction\n    quality was 0.53 (c.i. [0.46 0.58])\n  statistics:\n  - test: bootstrap 68% confidence interval\n    ci:\n      level: 0.68\n      low: 0.46\n      high: 0.58\n    n: 126 neurons\n  expected:\n    quantity: mean prediction quality, standard model\n    value: 0.53\n    tolerance: 0.07\n  depends_on:\n  - fig1-mean-mr\n  criterion: Tolerance is the paper's 68% interval (its far bound is 0.07 from the value). The\n    model is eq. (1), R = alpha (E_RF / (sigma + beta E_k + gamma E_s))^n, from the Methods\n    (Standard normalization model, Model fitting, Model comparison). Filters are steerable\n    pyramid quadrature pairs, chosen per neuron by exhaustive search over the 144 filters\n    (orientation 0, 45, 90, 135 deg; bandwidth 45, 22.5, 11.25 deg; frequency 1/12, 1/24, 1/48\n    cyc/px; four sizes), size within 25% of the area-summation peak; E_k from 4 orientations at\n    the RF; E_s from 8 surround pairs on a clock face with orientation matched image by image to\n    the dominant orientation in the RF. Parameters fit by maximum likelihood (Gaussian, variance\n    scaling with the mean) to all images that drove the cell; filters fixed and parameters\n    refit for leave-one-pair-out cross-validation; prediction quality (L - L_null) / (L_oracle -\n    L_null) averaged over held-out pairs, then over the 126 neurons. Open, and each run (a)\n    variance proportional to the mean with the factor fit, or (b) variance equal to the mean;\n    oracle (c) the Gaussian log-likelihood with the observed image means as predictions, or (d)\n    that likelihood corrected for the sampling error of the means. How the dominant RF\n    orientation is found and the surround filter distance (proportional to RF size, slight\n    overlap) are not given numerically; a standard choice (the orientation with the largest\n    quadrature energy among the four, and a distance of one filter diameter) is used and\n    recorded. Reproduced when a reading gives a mean within tolerance.\n- id: fig3a-surround-drive\n  statement: Images giving the strongest surround drive suppress only slightly more than those\n    giving the weakest (mean MR 0.53 against 0.62, p < 0.0001), and images one SD above against\n    one SD below the mean drive do not differ (0.58 for both, p = 0.73).\n  source: Results, Variability in surround suppression eludes existing models, paragraph 5;\n    Figure 3a,b\n  quote: For each cell, we compared the MR for the half of images providing the strongest surround\n    drive with the half providing weakest drive, and found only slightly stronger suppression with\n    greater drive ( Fig. 3a,b ; mean MR 0.53 for strong drive vs 0.62 for weak drive; p < 0.0001)\n  statistics:\n  - about: strongest against weakest half of images\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 126 neurons\n  - about: one SD above against one SD below the mean drive\n    test: bootstrap paired t-test, one-sided\n    p: 0.73\n    n: 126 neurons\n  expected:\n  - quantity: mean MR, strong surround drive\n    value: 0.53\n    tolerance: 0.053\n  - quantity: mean MR, weak surround drive\n    value: 0.62\n    tolerance: 0.062\n  - quantity: mean MR, drive beyond one SD, above and below\n    value: 0.58\n    tolerance: 0.058\n  depends_on:\n  - fig2-standard-model\n  - sel-126-modulated\n  criterion: Surround drive is the root mean square of the outputs of the neuron's surround filters\n    (Figure 3 legend), from the filters of fig2-standard-model. MR per neuron is the geometric\n    mean over the images in each group, then the geometric mean over 126 neurons; tests on log\n    MR. The split is a median split in the Results and below against above the average in the\n    legend; both are run. Reproduced when, under one split, the two means are within tolerance\n    and the paired one-sided bootstrap t-test gives p < 0.0001, and the one SD comparison gives\n    p > 0.05.\n- id: fig6a-homogeneous-more-suppressive\n  statement: Across neurons, images inferred homogeneous are more suppressive than those inferred\n    heterogeneous (mean MR 0.47 against 0.62, p < 0.0001).\n  source: Results, Surround suppression is stronger for homogeneous images, paragraph 1; Figure 6a\n  quote: We found that homogeneous images were significantly more suppressive than heterogeneous\n    ones ( Fig. 6a ; mean MR = 0.47 vs. 0.62; p < 0.0001)\n  statistics:\n  - test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 126 neurons\n  expected:\n  - quantity: mean MR, homogeneous images\n    value: 0.47\n    tolerance: 0.047\n  - quantity: mean MR, heterogeneous images\n    value: 0.62\n    tolerance: 0.062\n  depends_on:\n  - sel-126-modulated\n  criterion: An image is homogeneous for a neuron when the MGSM posterior of eq. (2), with the\n    neuron's filters, exceeds 0.5. MR per neuron is the geometric mean over the images of each\n    class, then the geometric mean over 126 neurons; test on log MR. Open, and each run (a) all\n    of a neuron's responsive images; (b) images resampled to match the proportion of homogeneous\n    cases in natural images for that neuron's filters (Methods, Visual stimuli, paragraph 4),\n    which needs the MGSM run on the training database and is skipped, as recorded, when that is\n    not available. Reproduced when a reading gives both means within tolerance and p < 0.0001.\n- id: fig6b-per-neuron\n  statement: The difference between homogeneous and heterogeneous images is significant in 40 of\n    126 neurons, and among these suppression is stronger for homogeneous images in 80%.\n  source: Results, Surround suppression is stronger for homogeneous images, paragraph 1; Figure 6b\n  quote: The difference in suppression strength between image classes was statistically\n    significant in 40/126 neurons ... Among those neurons, suppression was stronger for\n    homogeneous images in 80% of cases\n  expected:\n  - quantity: neurons with a significant difference\n    value: 40\n    tolerance: 4\n  - quantity: fraction of those with stronger suppression for homogeneous images\n    value: 0.8\n    tolerance: 0.08\n  depends_on:\n  - fig6a-homogeneous-more-suppressive\n  criterion: Per neuron, an unpaired two-sided bootstrap t-test (Methods, Statistical analysis;\n    25,000 samples) of log MR over images, homogeneous against heterogeneous. The threshold is not\n    stated for this panel; p < 0.05, the level in the Figure 1c legend, is used and recorded.\n    The image readings of fig6a-homogeneous-more-suppressive apply. Reproduced when a reading\n    gives both numbers within tolerance.\n- id: homogeneity-beats-drive\n  statement: The difference in suppression between homogeneous and heterogeneous images (32%) is\n    larger than that between strong and weak surround drive (17%), p = 0.009.\n  source: Results, Surround suppression is stronger for homogeneous images, paragraph 2\n  quote: The difference in suppression between homogeneous and heterogeneous images was\n    significantly larger than that between images providing strong compared to weak surround\n    drive (32% for homogeneity vs. 17% difference for drive shown in Fig 3a ; p = 0.009)\n  statistics:\n  - test: bootstrap paired t-test, one-sided\n    p: 0.009\n    n: 126 neurons\n  expected:\n  - quantity: suppression difference, homogeneity\n    value: 32\n    tolerance: 3.2\n    unit: percent\n  - quantity: suppression difference, surround drive\n    value: 17\n    tolerance: 1.7\n    unit: percent\n  depends_on:\n  - fig3a-surround-drive\n  - fig6a-homogeneous-more-suppressive\n  criterion: The percentages match the ratio of geometric means minus 1 (0.62/0.47 and 0.62/0.53),\n    so the difference is MR_heterogeneous / MR_homogeneous - 1 and MR_weak / MR_strong - 1. The\n    test compares, per neuron, the log ratio for homogeneity with the log ratio for drive, by the\n    paired one-sided bootstrap t-test. The readings of fig3a-surround-drive and\n    fig6a-homogeneous-more-suppressive apply. Reproduced when both percentages are within\n    tolerance and p < 0.05.\n- id: fig3b-drive-within-class\n  statement: For homogeneous images, strong surround drive suppresses 63% more than weak drive (MR\n    0.38 against 0.62, p < 0.0001); for heterogeneous images drive has little influence (MR 0.68\n    against 0.58, p = 0.002).\n  source: Results, Surround suppression is stronger for homogeneous images, paragraph 2; Figure 3b\n  quote: for homogeneous images—when the surround is engaged—suppression was 63% stronger for\n    images providing strong drive than those providing weak drive ( Fig. 3b , blue; MR of 0.38 vs.\n    0.62, p < 0.0001). For heterogeneous images, surround drive had little influence on\n    suppression strength (red bars; MR of 0.68 vs. 0.58, p = 0.002)\n  statistics:\n  - about: homogeneous images, strong against weak drive\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 126 neurons\n  - about: heterogeneous images, strong against weak drive\n    test: bootstrap paired t-test, one-sided\n    p: 0.002\n    n: 126 neurons\n  expected:\n  - quantity: mean MR, homogeneous, strong drive\n    value: 0.38\n    tolerance: 0.038\n  - quantity: mean MR, homogeneous, weak drive\n    value: 0.62\n    tolerance: 0.062\n  - quantity: mean MR, heterogeneous, strong drive\n    value: 0.68\n    tolerance: 0.068\n  - quantity: mean MR, heterogeneous, weak drive\n    value: 0.58\n    tolerance: 0.058\n  depends_on:\n  - fig3a-surround-drive\n  - fig6a-homogeneous-more-suppressive\n  criterion: Strong against weak drive within each class, as in fig3a-surround-drive. The order of\n    \"0.68 vs. 0.58\" is read as strong then weak, as in the sentence before; the other order is\n    shown as a variant. Whether the split is made within each class or over all images is open;\n    both are run, with each split of fig3a-surround-drive. The direction of the one-sided test\n    for heterogeneous images is not stated; the side the means point to is used and recorded.\n    Reproduced when, under a reading, the four means are within tolerance and both tests give\n    p within an order of magnitude of the reported values or below.\n- id: fig5b-flexible-better\n  statement: The flexible normalization model, which mutes the surround for images inferred\n    heterogeneous, improves cross-validated prediction quality by 32% over the standard model\n    (0.69 against 0.53, p < 0.0001), with no added fitted parameters.\n  source: Results, Flexible surround suppression, paragraph 3; Figure 5b\n  quote: Across neurons, the flexible model improved prediction quality by 32% (0.53 for standard,\n    0.69 for flexible, p < 0.0001\n  statistics:\n  - test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 126 neurons\n  expected:\n  - quantity: mean prediction quality, flexible model\n    value: 0.69\n    tolerance: 0.069\n  - quantity: mean prediction quality, standard model\n    value: 0.53\n    tolerance: 0.07\n  depends_on:\n  - fig2-standard-model\n  criterion: As fig2-standard-model, with E_s multiplied by a gate of 1 when the image's\n    posterior of homogeneity (eq. (2)) exceeds 0.5 and 0 otherwise (Methods, Flexible\n    normalization model); same filters and free parameters. The readings of\n    fig2-standard-model apply. Reproduced when a reading gives both means within tolerance and\n    flexible above standard at p < 0.0001.\n- id: fig5b-balanced-tertile\n  statement: The flexible model's advantage is largest for neurons driven by a balanced mix of\n    homogeneous and heterogeneous images; improvement is 20% (p < 0.0001) and 11% (p = 0.03) in\n    the mostly heterogeneous and mostly homogeneous tertiles, and 100% (0.27 against 0.54, p <\n    0.0001) in the balanced tertile.\n  source: Results, Flexible surround suppression, paragraph 4; Figure 5a,b\n  quote: For the tertiles of neurons with mostly heterogeneous or homogeneous images the\n    improvement was, respectively, 20% ... and 11% ... for the balanced tertile there was a 100%\n    improvement (0.27 vs. 0.54, p < 0.0001)\n  statistics:\n  - about: mostly heterogeneous tertile\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n  - about: mostly homogeneous tertile\n    test: bootstrap paired t-test, one-sided\n    p: 0.03\n  - about: balanced tertile\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n  - quantity: improvement, mostly heterogeneous tertile\n    value: 20\n    tolerance: 2\n    unit: percent\n  - quantity: improvement, mostly homogeneous tertile\n    value: 11\n    tolerance: 1.1\n    unit: percent\n  - quantity: prediction quality, standard model, balanced tertile\n    value: 0.27\n    tolerance: 0.027\n  - quantity: prediction quality, flexible model, balanced tertile\n    value: 0.54\n    tolerance: 0.054\n  depends_on:\n  - fig5b-flexible-better\n  criterion: Neurons sorted by the proportion of their effective images inferred homogeneous and\n    cut into three equal tertiles (42 each); the low tertile is mostly heterogeneous, the high\n    mostly homogeneous, the middle balanced. Improvement is mean flexible over mean standard\n    prediction quality minus 1 in each tertile. Whether ties at tertile edges go up or down is\n    open and cannot matter beyond one neuron. Reproduced when the balanced tertile's improvement\n    is the largest of the three, its two means are within tolerance with p < 0.0001, and the\n    other two improvements are within tolerance; partially reproduced when the balanced tertile\n    has the largest significant improvement but some values miss tolerance.\n- id: fig7d-same-image-across-neurons\n  statement: The same image suppresses more in neurons for which it is inferred homogeneous than\n    in those for which it is inferred heterogeneous (average NMR 1.32 against 1.58, p < 0.0001,\n    139 images).\n  source: Results, Comparing surround suppression for images, across neurons, paragraph 2; Figure\n    7d\n  quote: For the full set of images, suppression was also stronger when an image was inferred to be\n    homogeneous than heterogeneous ( Fig. 7d ; average NMR = 1.32 vs. 1.58, p < 0.0001)\n  statistics:\n  - test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 139 images\n  expected:\n  - quantity: average NMR, image inferred homogeneous\n    value: 1.32\n    tolerance: 0.132\n  - quantity: average NMR, image inferred heterogeneous\n    value: 1.58\n    tolerance: 0.158\n  - quantity: images classified both ways by at least 5% of neurons\n    value: 139\n    tolerance: 13.9\n  depends_on:\n  - fig1c-nmr\n  - sel-126-modulated\n  criterion: Per image, the geometric mean NMR over the neurons for which it is homogeneous and\n    over those for which it is heterogeneous, among the 126 neurons; only images classified in\n    both ways by at least 5% of neurons (Figure 7 legend); paired one-sided bootstrap t-test on\n    log NMR over images. Open, and each run (a) 5% of all 126 neurons, or (b) 5% of the neurons\n    for which the image passes the response criterion; the resampling readings of\n    fig6a-homogeneous-more-suppressive and the grating readings of fig1b-grating-correlation.\n    Reproduced when a reading gives all three values within tolerance and p < 0.0001.\n- id: fig7e-per-image\n  statement: The difference is significant for 30 of 139 images, and for 25 of these 30 (83%)\n    suppression is stronger when the image is inferred homogeneous.\n  source: Results, Comparing surround suppression for images, across neurons, paragraph 2; Figure\n    7e\n  quote: The difference in suppression was significant for 30/139 individual images, and\n    suppression was stronger when the inference was homogeneous in 83% of the cases (25/30; Fig.\n    7e )\n  expected:\n  - quantity: images with a significant difference\n    value: 30\n    tolerance: 3\n  - quantity: fraction of those more suppressive when homogeneous\n    value: 0.83\n    tolerance: 0.083\n  depends_on:\n  - fig7d-same-image-across-neurons\n  criterion: Per image, an unpaired two-sided bootstrap t-test (25,000 samples) of log NMR over\n    neurons, homogeneous against heterogeneous. The threshold is not stated; p < 0.05, the level\n    in the Figure 1c legend, is used and recorded. The readings of\n    fig7d-same-image-across-neurons apply. Reproduced when a reading gives both numbers within\n    tolerance.\n- id: fig7c-example-image\n  statement: For the example image of Figure 7a, normalized suppression is stronger in neurons for\n    which it is inferred homogeneous (NMR 0.86, c.i. 0.76 to 0.98) than in those for which it is\n    inferred heterogeneous (1.69, c.i. 1.39 to 2.01).\n  source: Results, Comparing surround suppression for images, across neurons, paragraph 2; Figure\n    7a,c\n  quote: normalized suppression was significantly stronger in neurons for which the image was\n    inferred homogeneous ... average NMR of 0.86, c.i. [0.76 0.98] vs. 1.69, c.i. [1.39 2.01]\n  statistics:\n  - about: NMR, image inferred homogeneous\n    test: bootstrap 68% confidence interval\n    ci:\n      level: 0.68\n      low: 0.76\n      high: 0.98\n  - about: NMR, image inferred heterogeneous\n    test: bootstrap 68% confidence interval\n    ci:\n      level: 0.68\n      low: 1.39\n      high: 2.01\n  expected:\n  - quantity: geometric mean NMR, homogeneous neurons\n    value: 0.86\n    tolerance: 0.12\n  - quantity: geometric mean NMR, heterogeneous neurons\n    value: 1.69\n    tolerance: 0.32\n  depends_on:\n  - fig1c-nmr\n  criterion: Tolerances are the paper's 68% intervals (far bound from the value). The paper does\n    not give the image's index; it is identified by matching the stimulus images to the image in\n    Figure 7a, and the claim is not tested when no image matches unambiguously. Reproduced when\n    both means are within tolerance.\n- id: supp-table1-robustness\n  statement: The main results hold in subsets of neurons and in the full population; flexible over\n    standard prediction quality, homogeneous over heterogeneous MR and NMR remain significant in\n    the least and most phase-sensitive halves, the well-isolated single units, with filters from\n    gratings, and in all 207 neurons.\n  source: Supplementary Table 1 and its legend\n  quote: All reported results were thus robust to any of the selection criteria used\n  statistics:\n  - about: full population, prediction quality flexible against standard\n    p: 0.0001\n    n: 207 neurons\n  - about: full population, MR homogeneous against heterogeneous\n    p: 0.0001\n    p_relation: \"<\"\n    n: 207 neurons\n  - about: full population, NMR homogeneous against heterogeneous\n    p: 0.005\n    n: 207 neurons\n  - about: most well-isolated single units, prediction quality\n    p: 0.004\n    n: 30 neurons\n  - about: most well-isolated single units, MR\n    p: 0.002\n    n: 30 neurons\n  - about: most well-isolated single units, NMR\n    p: 0.005\n    n: 30 neurons\n  - about: most phase-sensitive half, NMR\n    p: 0.02\n    n: 63 neurons\n  expected:\n  - quantity: full population, prediction quality flexible\n    value: 0.58\n    tolerance: 0.058\n  - quantity: full population, prediction quality standard\n    value: 0.5\n    tolerance: 0.05\n  - quantity: full population, MR homogeneous\n    value: 0.57\n    tolerance: 0.057\n  - quantity: full population, MR heterogeneous\n    value: 0.69\n    tolerance: 0.069\n  - quantity: full population, NMR homogeneous\n    value: 1.35\n    tolerance: 0.135\n  - quantity: full population, NMR heterogeneous\n    value: 1.47\n    tolerance: 0.147\n  - quantity: least phase-sensitive half, prediction quality flexible\n    value: 0.69\n    tolerance: 0.069\n  - quantity: least phase-sensitive half, prediction quality standard\n    value: 0.51\n    tolerance: 0.051\n  - quantity: least phase-sensitive half, MR homogeneous\n    value: 0.48\n    tolerance: 0.048\n  - quantity: least phase-sensitive half, MR heterogeneous\n    value: 0.64\n    tolerance: 0.064\n  - quantity: least phase-sensitive half, NMR homogeneous\n    value: 1.24\n    tolerance: 0.124\n  - quantity: least phase-sensitive half, NMR heterogeneous\n    value: 1.58\n    tolerance: 0.158\n  - quantity: most phase-sensitive half, prediction quality flexible\n    value: 0.69\n    tolerance: 0.069\n  - quantity: most phase-sensitive half, prediction quality standard\n    value: 0.55\n    tolerance: 0.055\n  - quantity: most phase-sensitive half, MR homogeneous\n    value: 0.47\n    tolerance: 0.047\n  - quantity: most phase-sensitive half, MR heterogeneous\n    value: 0.61\n    tolerance: 0.061\n  - quantity: most phase-sensitive half, NMR homogeneous\n    value: 1.45\n    tolerance: 0.145\n  - quantity: most phase-sensitive half, NMR heterogeneous\n    value: 1.61\n    tolerance: 0.161\n  - quantity: most well-isolated single units, prediction quality flexible\n    value: 0.74\n    tolerance: 0.074\n  - quantity: most well-isolated single units, prediction quality standard\n    value: 0.64\n    tolerance: 0.064\n  - quantity: most well-isolated single units, MR homogeneous\n    value: 0.43\n    tolerance: 0.043\n  - quantity: most well-isolated single units, MR heterogeneous\n    value: 0.57\n    tolerance: 0.057\n  - quantity: most well-isolated single units, NMR homogeneous\n    value: 1.14\n    tolerance: 0.114\n  - quantity: most well-isolated single units, NMR heterogeneous\n    value: 1.5\n    tolerance: 0.15\n  depends_on:\n  - fig5b-flexible-better\n  - fig6a-homogeneous-more-suppressive\n  - fig7d-same-image-across-neurons\n  - supp-fig6-phase-insensitive\n  criterion: Each row repeats fig5b-flexible-better, fig6a-homogeneous-more-suppressive and\n    fig7d-same-image-across-neurons on its subset, with their readings. Phase-sensitive halves\n    are the median split of the 126 neurons by F1/F0 (supp-fig6-phase-insensitive); single units\n    are those with waveform SNR > 2.75 (Kelly et al. 2007), tested only if waveforms or SNR are\n    available; the full population is the 207 neurons. The filters-from-gratings row is\n    supp-fig7-grating-filters. Per row, reproduced when all three comparisons are significant at\n    p < 0.05 in the paper's direction; the values are compared with tolerance and reported. The\n    claim is reproduced when every testable row is, partially reproduced when most are.\n- id: supp-fig7-grating-filters\n  statement: With filters chosen from grating tuning measurements in place of fitted filters (41\n    neurons), homogeneous images still suppress more than heterogeneous ones (MR 0.41 against\n    0.62; NMR 0.93 against 1.53), and the flexible model still beats the standard (0.70 against\n    0.51).\n  source: Supplementary Figure 7 legend; Supplementary Table 1, row Filter properties from gratings\n  quote: Together, these analyses show that the importance of image homogeneity for explaining\n    suppression does not depend in any way on fitting filters to responses\n  statistics:\n  - about: prediction quality, flexible against standard\n    p: 0.0001\n    p_relation: \"<\"\n    n: 41 neurons\n  - about: MR, homogeneous against heterogeneous\n    p: 0.0001\n    p_relation: \"<\"\n    n: 41 neurons\n  - about: NMR, homogeneous against heterogeneous\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n  - quantity: prediction quality, flexible\n    value: 0.7\n    tolerance: 0.07\n  - quantity: prediction quality, standard\n    value: 0.51\n    tolerance: 0.051\n  - quantity: MR, homogeneous\n    value: 0.41\n    tolerance: 0.041\n  - quantity: MR, heterogeneous\n    value: 0.62\n    tolerance: 0.062\n  - quantity: NMR, homogeneous\n    value: 0.93\n    tolerance: 0.093\n  - quantity: NMR, heterogeneous\n    value: 1.53\n    tolerance: 0.153\n  - quantity: neurons included\n    value: 41\n    tolerance: 4.1\n  depends_on:\n  - fig6a-homogeneous-more-suppressive\n  criterion: Orientation preference from a von Mises fit to the 16 small-grating orientations;\n    preferred spatial frequency and RF size as the peaks of the measured tuning curves at the\n    grating orientation nearest the preferred one; filters matched to these (Supplementary Figure\n    7 legend). The inclusion rule for the 41 neurons (agreement of filter outputs with tuning) is\n    an equation lost from the extracted text, so it is open; the readings are (a) a correlation\n    between filter and measured orientation and spatial frequency tuning above a threshold\n    chosen to give about 41 neurons, recorded as such, and (b) all 126 neurons. The homogeneity\n    inference then needs the MGSM with the new filters, trained on the outside image database,\n    as in supp-modeling-heuristic. Reproduced when the three comparisons are significant (p <\n    0.05) in the paper's direction; the values are reported against tolerance.\n  data: with_inputs\n- id: supp-fig1-center-model\n  statement: A center model without normalization predicts responses barely better than the null\n    model (mean prediction quality 0.13, c.i. 0.06 to 0.21), and the flexible model outperforms\n    the standard model for every alternative surround and normalization form tested (p < 0.0001).\n  source: Supplementary Figure 1 legend\n  quote: For this model, the prediction quality was on average 0.13 (c.i.=[0.06 0.21])\n  statistics:\n  - about: center model prediction quality\n    ci:\n      level: 0.68\n      low: 0.06\n      high: 0.21\n    n: 126 neurons\n  - about: flexible against standard, every surround variant\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 126 neurons\n  expected:\n    quantity: mean prediction quality, center model\n    value: 0.13\n    tolerance: 0.08\n  depends_on:\n  - fig2-standard-model\n  criterion: Tolerance is the paper's 68% interval (far bound 0.08 from the value). The center model\n    is the numerator of eq. (1); the six variants are those of the Supplementary Figure 1 legend\n    (narrow ori and sf; narrow ori, broad sf; broad ori, narrow sf; broad ori and sf;\n    location-based gains; Lp norm; free exponents), fit and cross-validated as in\n    fig2-standard-model. Reproduced when the center model's mean is within tolerance and the\n    flexible model beats the standard at p < 0.0001 in at least the main and four filter\n    variants; partially reproduced when the center model holds and the flexible model wins in\n    most variants.\n- id: supp-fig3-random-gating\n  statement: A flexible model with random inference about homogeneity is no better than the\n    standard model (prediction quality 0.5, c.i. 0.42 to 0.56; p = 0.41).\n  source: Supplementary Figure 3 legend\n  quote: we also verified that a flexible model with random inference about image homogeneity was\n    not better than the standard normalization model (prediction quality 0.5, c.i. [0.42 0.56];\n    p=0.41 for the comparison to the standard model)\n  statistics:\n  - test: bootstrap paired t-test, one-sided\n    p: 0.41\n    ci:\n      level: 0.68\n      low: 0.42\n      high: 0.56\n    n: 126 neurons\n  depends_on:\n  - fig5b-flexible-better\n  criterion: A claim of absence, judged on the paper's test, the paired one-sided bootstrap t-test\n    of random-gate against standard prediction quality over 126 neurons at p < 0.05. The random\n    gate is open; the readings are (a) each image's gate shuffled across that neuron's images,\n    keeping the proportion homogeneous, and (b) gates drawn at random with probability 0.5. The\n    mean prediction quality is reported against 0.5 either way.\n- id: supp-fig2a-probabilities-bimodal\n  statement: Inferred probabilities of homogeneity for the experimental images are usually near 0\n    or 1, which justified a binary gate; using the probability itself as the gate did not improve\n    predictions.\n  source: Supplementary Figure 2a legend; Results, Flexible surround suppression, paragraph 1\n  quote: Because we found that images were usually inferred to be homogeneous with a probability\n    either near 1 or near 0\n  depends_on:\n  - fig5b-flexible-better\n  criterion: Over all neuron and image pairs of the 126 neurons, the distribution of the posterior\n    of eq. (2). \"Near\" is not defined; the readings are within 0.1 of 0 or 1, and within 0.05.\n    Reproduced when, under a reading, more than half of the values are near 0 or 1, and a\n    flexible model gated by the probability does not exceed the binary model's prediction\n    quality by a paired one-sided bootstrap t-test at p < 0.05.\n- id: supp-fig2c-continuous-gating\n  statement: In an added experiment (91 neurons, 1 animal) with surround-rotated and morphed\n    images of intermediate inferred homogeneity, suppression increases gradually, roughly\n    linearly, with the probability of homogeneity, while surround drive barely changes.\n  source: Supplementary Figure 2c,d legend; Results, Surround suppression is stronger for\n    homogeneous images, paragraph 3\n  quote: Suppression of V1 neurons increased gradually as the probability of homogeneity increased\n  criterion: Images are the 10 most often homogeneous and 10 most often heterogeneous experimental\n    images, with the surround rotated by 15, 30 and 90 deg and morphs at weights 0.25, 0.5 and\n    0.75 (legend). Average NMR per bin of inferred probability, with a weighted least-squares\n    line. The bins and weights are not given; the readings are bins at the stimulus\n    manipulations' levels, and five equal-width probability bins, each weighted by inverse\n    variance. Reproduced when the slope of NMR on probability is negative with its 68% interval\n    excluding zero, and the slope of surround drive on probability is not; not tested if the\n    added experiment is not in the dataset.\n- id: supp-fig5-noise-and-scrambling\n  statement: Images lacking natural higher-order structure suppress weakly; white noise images\n    give MR 0.96 against 0.26 for preferred gratings, and phase-scrambling the surround of\n    homogeneous images raises MR from 0.34 to 0.82 (both p < 0.0001).\n  source: Supplementary Figure 5a,b legend; Results, What determines image homogeneity?, paragraph\n    2\n  quote: White noise images result in much weaker suppression than preferred gratings (MR noise =\n    0.96; MR gratings = 0.26; p<0.0001) ... Suppression was substantially weaker in the\n    phase-scrambled images (MR phase-scrambled = 0.82; MR natural = 0.34; p<0.0001)\n  statistics:\n  - about: white noise against preferred grating\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 91 neurons, 1 animal\n  - about: phase-scrambled against natural\n    test: bootstrap paired t-test, one-sided\n    p: 0.0001\n    p_relation: \"<\"\n    n: 91 neurons, 1 animal\n  expected:\n  - quantity: MR, white noise\n    value: 0.96\n    tolerance: 0.096\n  - quantity: MR, preferred grating\n    value: 0.26\n    tolerance: 0.026\n  - quantity: MR, phase-scrambled surround\n    value: 0.82\n    tolerance: 0.082\n  - quantity: MR, natural images\n    value: 0.34\n    tolerance: 0.034\n  criterion: From the added experiment of Supplementary Figure 5 (10 white noise images and 10\n    natural images with phase-scrambled surround, each at 6.7 deg and windowed to 1 deg). MR as\n    in fig1-mean-mr, geometric mean over neurons; tests on log MR. Reproduced when the four\n    means are within tolerance and both tests give p < 0.0001; not tested if the experiment is\n    not in the dataset.\n- id: supp-fig6-phase-insensitive\n  statement: Most neurons show little sensitivity to grating phase (low F1/F0), consistent with\n    modeling the RF with a quadrature pair.\n  source: Supplementary Figure 6 legend\n  quote: Most cells showed little phase modulation, consistent with our use of a quadrature pair to\n    represent the RF\n  criterion: F1/F0 is the amplitude of the first harmonic over the mean response across the four\n    phases (0, 90, 180, 270 deg) of the static grating whose orientation and spatial frequency\n    evoked the strongest response (legend). The neurons are the 126 of the main analyses, or all\n    207; both are run. The legend calls values of 1 or larger phase-sensitive; reproduced when\n    more than half of the neurons have F1/F0 below 1 under either set.\n- id: supp-modeling-heuristic\n  statement: The full Bayesian inference of homogeneity is approximated by a heuristic in which the\n    surround is gated by the product of RF and surround filter outputs divided by their sum.\n  source: Results, What determines image homogeneity?, paragraph 1; Supplementary Figure 4;\n    Supplementary Modeling 2\n  quote: We found that the full inference in our framework can be approximated by a heuristic, in\n    which the strength of the surround is gated by the product of RF and surround filter outputs\n    divided by their sum\n  data: elsewhere\n  where: natural image database of the Schwartz lab, http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip\n    (named in Supplementary Modeling 1)\n  criterion: A property of the trained MGSM alone, with no recordings. The MGSM is trained by EM\n    on patches of the named database with a neuron's filters; the map of the posterior over\n    center and surround energies is compared with the heuristic's map. The paper gives no\n    number for the agreement; reproduced when the two maps' 0.5 contours separate the same\n    regions for most of the plane, judged by the fraction of grid points classified alike\n    (above 0.9 is read as reasonable, a threshold recorded as chosen here).\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && sed -i 's/fig2-standard-model. the six variants are/X/; s/is the numerator of eq. (1); the six variants are/is the numerator of eq. (1); the seven variants are/' claims/coen-cagli-2015.yaml && python tools/claims_check.py claims/coen-cagli-2015.yaml paper/10.1038-nn.4128.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather\|Rather" claims/coen-cagli-2015.yaml; grep -c "criterion:" claims/coen-cagli-2015.yaml; grep -c "statistics:" claims/coen-cagli-2015.yaml
```

```
350:  quote: for homogeneous images—when the surround is engaged—suppression was 63% stronger for
25
17
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "  quote: for homogeneous images—when the surround is engaged—suppression was 63% stronger for",
 "new_string": "  quote: suppression was 63% stronger for"
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/coen-cagli-2015.yaml paper/10.1038-nn.4128.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/coen-cagli-2015.yaml`. The quote checker reports 25 claims, 25 quotes, 40 statistical values and 0 problems. Nothing is committed.

**What I read**
- The accepted author manuscript (PMC4624479, NIHMS721927): main text, Methods and figure legends. I did not read the version of record.
- Supplement 1 (.doc): Supplementary Figures 1 to 7.
- Supplement 2 (PDF): Supplementary Table 1 and Supplementary Modeling 1 and 2.
- Supplement 3: the reporting checklist, which gives the test and n for each figure.
- The paper links no code. The checklist says "The custom code can be provided upon request", so every method in the criteria comes from the text. The only link in the supplement is the natural-image database used to train the Bayesian homogeneity model (Schwartz lab `standard.zip`).

**Claims**
- All 25 have quotes and criteria; none needed an `inferred` note. 17 claims carry statistics, 40 values in all.
- The claims cover:
  - Fig. 1: mean suppression ratio 0.71, correlation with gratings ρ 0.42, normalized ratio 1.48, and 91.5% of significant cases weaker than gratings.
  - Selection of the 126 surround-modulated neurons.
  - Standard model prediction quality 0.53.
  - Surround drive (Fig. 3a and 3b).
  - Flexible model 0.69 against 0.53, and the tertile split.
  - Homogeneous images more suppressive: Fig. 6a and 6b, and 32% against 17%.
  - Fig. 7c, 7d and 7e.
  - Supplementary Table 1, and Supplementary Figs 1, 2a, 2c, 3, 5, 6 and 7.
  - The heuristic from Supplementary Modeling.
- One claim (filters chosen from gratings) is `with_inputs` and one (the heuristic) is `elsewhere`, because both need the model trained on that outside database. The rest use the dataset.

**Details the paper leaves open, and the readings I named**
- **Response criterion:** which SD is meant by "1 SD above spontaneous". Either the SD of the spontaneous rate or the SD of the small-image response.
- **Zero large-image response** (the ratio's log is undefined): drop those cases, or set the rate to 0.5 spikes/s.
- **Geometric mean:** over neurons, or over all neuron-and-image cases pooled.
- **Which grating gives the grating ratio:** the size series has no 1° size. Either the 1° orientation/frequency grating against the 6.25° size grating, or the size nearest 1° against 6.25°.
- **Per-case test in Fig. 1c:** a bootstrap t-test, or a bootstrap interval.
- **Strong vs weak surround drive:** a median split (Results) or above vs below the mean (legend). The order of "0.68 vs. 0.58" and the direction of that one-sided test are also open.
- **Resampling to natural-image proportions:** with or without it. "With" needs the outside training database.
- **Model fit:**
  - Likelihood variance: proportional to the mean with the factor fit, or equal to the mean.
  - Oracle log-likelihood: two forms.
  - Dominant RF orientation and surround filter distance: given no number, so a standard choice is used and recorded.
- **Selecting the 126 neurons:** cross-validated quality, fitted likelihood, or a likelihood-ratio test against a model without surround.
- **Fig. 7d image filter:** "5% of neurons" means 5% of all neurons or of the responsive ones.
- **Smaller undefined details:**
  - Significance threshold for Fig. 6b and 7e: 0.05 is used.
  - What counts as "near" 0 or 1: within 0.1 or within 0.05.
  - Bins in Supplementary Fig. 2c.
  - The random gate in Supplementary Fig. 3.
- **Which animal** had the 150 px surround and which used the annular-grating centering rule: not stated.

**What a claim needed and the paper lacks**
- **Code:** none is linked.
- **Supplementary Fig. 7:** the rule that admits its 41 neurons is an equation lost in the extracted text.
- **Fig. 7c:** the example image's index is not given. It has to be found by matching Fig. 7a, and the claim is not tested if no image matches clearly.
- **Single-unit row of Supplementary Table 1:** needs waveform SNR, which the paper does not report per neuron.
- **Supplementary Figs 2c and 5:** these come from an extra experiment (91 neurons, 1 animal). Their claims are marked as not tested if that experiment is not in the dataset.

## End of run

24 turns, 4 minutes, $1.74 at API prices, result: success.
