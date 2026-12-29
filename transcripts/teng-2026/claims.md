# teng-2026 · claims · run 50724692534

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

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
wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76247-3.txt",
 "offset": 30,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76247-3.txt",
 "offset": 30,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Main text read; continuing to the Methods and supplement.

**Agent calls Bash**

```bash
grep -n "^## \|^# " paper/*.txt | sed -n '1,200p'; grep -n -i "github\|osf.io\|code availab\|data availab\|zenodo" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76247-3.txt",
 "offset": 150,
 "limit": 180
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk 'NR>329 && length($0)>0 {print NR": "substr($0,1,150)}' *.txt | sed -n '1,400p' | awk -F: '$1>390' | head -150
```

```
391: which consists of a cluster assignment prior, and a cluster distribution prior.
392: The cluster assignment prior describes the process by which each stimulus is
393: assigned to an existing or a new cluster, without knowing the values of the stimuli.
394: If the number of clusters at time t is Kt, then the assignment zt+1 of the incoming
395: stimulus takes on values in {1, . . . , Kt + 1}, with the Kt + 1’th being a newly created
396: cluster.
397: pR(zt+1 = k|zt) :=
398: � ̃nt,k
399: t+αt ,
400: k ≤Kt
401: αt
402: t+αt ,
403: k = Kt + 1 ,
404: αt := α0e−rKt,
405:  ̃nt,k := t
406: nβ
407: t,k
408: �Kt
409: k′=1 nβ
410: t,k′
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '330,390p' *.txt | cut -c1-200; grep -n "=== page\|^Fig\. S\|^Figure S\|^S[0-9]\|^[0-9]\+ [A-Z][a-z]" *.txt | head -120
```

```
##### Supplement: 41467_2026_76247_MOESM1_ESM.pdf (Supplementary Information; from the publisher's site, static-content.springer.com), extracted with PyMuPDF (dehyphenated, NFKC)

=== page 1 ===
Supplementary Information
Human learning of probability distributions is biased toward moderate
structural complexity
Tianyuan Teng,
Li Kevin Wenliang,
Hang Zhang
1 Mathematical model
Here we provide a detailed description of the computational framework used to model
participants’ behaviors. In each trial, given a sequence of stimuli (visual locations
or numeric literals) xT := [x1, x2, . . . , xT ], the participant reports a Gaussian mix-
ture in terms of the mixing weights, cluster means, and cluster variances, denoted by
φ := {wk, μk, Σk}K
k=1 where the variables are defined on mixed domains: K ∈N+,
w1:K ∈∆K (the K-probability simplex), μk ∈R ∀k ∈{1, . . . , K}, and Σk ∈R+ ∀k ∈
{1, . . . , K} are the variances. Note that the k’th component has properties described by
the triplet (wk, μk, Σk), and all K triplets of the Gaussian mixture are collected as an
unordered set, since the Gaussian mixture is invariant to the order of the cluster prop-
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '627,1220p' *.txt | awk 'length($0)>25' | cut -c1-250
```

```
of clusters may not converge toward the ground-truth, even using exact inference (an
infinite number of particles) and in the limit of infinite observations (T →∞).
The purpose of the aleatoric component is to construct a well-defined likelihood func-
tion by allowing randomness in reporting cluster properties on top of the estimate ˆφ in
the participant’s mind. In earlier model fitting, we found that, for some participants,
fitting the rational component alone can end up in a regime where the estimated num-
ber of clusters ˆK almost never matches the reported value, despite the randomness in
cluster assignment particles. The likelihood of data then became zero stochastically
during optimization. It thus became crucial to have a noise process to obtain more
robust and stable likelihood evaluation.
Compared to most other cognitive models, the difficulty here is the non-unique
dimensionality of and inter-dependencies within the behavioral variable: the dimen-
sionality depends on ˆK which necessarily affects cluster weights, means and variances.
Further, the cluster components are unordered sets, which require special care. As
such, we incorporate several processing stages in the aleatoric component to randomly
First, the participant “lapses” and commits to reporting  ̃Ki clusters according to:
where ε > 0 is a lapse parameter, and Kmax is the maximum number of reported
clusters seen in an experiment across participants.
Second, we assume that participants modify cluster properties to  ̃K clusters while
keeping the overall distribution roughly the same, giving lapsed properties  ̃φ.
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for n in 1487 1497 1917 1941 2191 2742; do sed -n "$n,$((n+12))p" *.txt | awk 'length($0)>20'; echo ----; done; sed -n '1037,1056p' *.txt; sed -n '2751,2788p' *.txt
```

```
∆AICs and prediction errors for all model variants for Experiment 1(A), Experiment 2(B)
and Experiment 3(C). In all panels, CRP is shown in blue. Green bars indicate models that differ
significantly from CRP on that metric (Wilcoxon signed-rank test, p < 0.05), while grey bars indicate
no significant difference.
original parameter values
recovered parameter values
Fig. S7 Parameter recovery. We simulated responses from the DEE model using 100 randomly
sampled parameter pairs, with trial settings identical to those in Experiment 2. The parameters
were drawn uniformly from the range defined by the minimum and maximum values of the fitted
----
Fig. S7 Parameter recovery. We simulated responses from the DEE model using 100 randomly
sampled parameter pairs, with trial settings identical to those in Experiment 2. The parameters
were drawn uniformly from the range defined by the minimum and maximum values of the fitted
parameters in Experiment 2. The noise levels in the final report of the cluster mean and standard
deviation (Equations (S11) and (S12)) were set to the median of the fitted σv and σm. We then
refitted the DEE model to each of the 100 simulated datasets and computed the correlation between
the true (generative) and recovered (fitted) parameters. The mean correlation between simulated and
recovered parameters was 0.76 ± 0.18 (SD across parameters), with mean linear slope of 0.98 ± 0.22
and mean intercept of 0.49 ± 0.75.
----
[... 92 more lines not kept]
```

**Agent**

Text, Methods and supplement are all present. The code is deposited in the same OSF project as the data, so I'll check how other claims files handled that, and look at the dataset's listing.

**Agent calls Bash**

```bash
cd  cat papers/datasets/teng-2026.yaml 2>/dev/null; grep -rl "nk5z7" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head; grep -l "osf" claims/*.yaml | head -5; grep -h -i "code.*same.*osf\|code.*deposited with\|not read.*dataset\|dataset's files" claims/*.yaml | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-026-76247-3
title: Human learning of probability distributions is biased toward moderate structural complexity
datasets:
- archive: osf
  id: nk5z7
  relation: primary
./targets/osf.json
./papers/triage.yaml
./papers/datasets/teng-2026.yaml
./papers/match/osf-nk5z7.yaml
./papers/manifest.yaml
claims/braunwarth-2026.yaml
claims/chen-2018.yaml
claims/elliott-2026.yaml
claims/garud-2026.yaml
claims/moffat-2025.yaml
# the reader does not open the dataset's files. It may settle details named as open below
# analysis; Data analysis). Any scripts inside the dataset were not read here, as dataset files.
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/match/osf-nk5z7.yaml | head -40; python3 -c "
import json;d=json.load(open('targets/osf.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'nk5z7' in json.dumps(t).lower(): print(json.dumps(t,indent=1)[:2000])
"; head -40 claims/garud-2026.yaml
```

```
# Whether each paper OSF:nk5z7 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: nk5z7
date: '2026-12-21'
papers:
- doi: 10.1038/s41467-026-76247-3
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OSF:4shqd
  verdict: primary
  by: agent
  reason: The paper's Data availability statement names this OSF project as holding all its human behavioral data, and the archive file list holds one data archive covering Experiments 1 to 8. OSF 4SHQD, also named, is only the pre-registration of Experiment 8.
  evidence:
  - source: Data availability
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '1056,1130p' *.txt; sed -n '750,770p;837,880p' *.txt
```

```
=== page 12 ===
1.7 Modeling of recognition bias in Experiments 4–7
Three models were developed to account for participants’ recognition bias. In each
trial, after observing a sample sequence xT of length T, n options were presented
(n = 4 in Experiments 4, 5, and 6; n = 2 in Experiment 7). The decision variable for
the i-th option is defined as:
di = log P(xT | optioni) + w · b(xT , optioni),
(S18)
where log P(xT | optioni) represents the likelihood of the samples under that option,
capturing the strength of evidence for the option. The term b(xT , optioni) indicates
the recognition bias associated with the i-th option, while w is a parameter that scales
the influence of this bias.
The probability of selecting each option is determined by a softmax function with
a lapse rate γ, which accounts for random choices due to inattention:
P(choose optioni) = (1 −γ)
edi/τ
�n
j edj/τ + γ
n.
(S19)
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md | head -20; sed -n '/^### 4. Lock/,$p' docs/protocol.md | head -0; grep -n "schema_version\|kind:" claims/*.yaml | grep "kind:" | awk '{print $NF}' | sort | uniq -c
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
    428 agent
      1 finding
    121 link
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 237,
 "limit": 65
}
```

```
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
255	     claims are the registry's checks, not findings of the paper, so the
256	     author adds them to the claims file; they are the only claims the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '1,60p' tools/claims_check.py; ls docs/ | head -30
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

[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000]); print([k for k in s['properties']])"; head -60 claims/zynudheen-2026.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 143 more lines not kept]
```

**Agent**

Plan is clear. Before writing, I'll look at Supplementary Fig. S3C in the PDF to see how the overlap ratio is scaled, since the text never defines it.

**Agent calls Bash**

```bash
cd $TMPDIR && which pdftoppm mutool; python3 -c "import fitz;print(fitz.__doc__)" 2>&1 | head -2
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76247-3.supp-41467_2026_76247_MOESM1_ESM.pdf",
 "pages": "16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk '/=== page 15 ===/,/=== page 18 ===/' *.txt | tr '\n' ' ' | cut -c1-3000; echo; grep -n -i "overlap" *.txt | cut -c1-200
```

```
=== page 15 === Fig. S2 Experiment 1 Full Results. A: The set of true distributions used in Experiments 1, 4, 5, 6, and 7. The true number of clusters was equally likely to be 1, 2, 3, or 4. All distributions were generated as described in Figure S5. Columns four to six are horizontally flipped versions of columns one to three, ensuring horizontal symmetry in the distribution set. B-E: Comparison between the empirical data and the simulated behavior of the fitted DEE model. B: Relative frequency of reported cluster numbers across different true cluster number conditions. C: Correlation between sample moments and reported moments. D: Change in reported cluster numbers as a function of the number of observed samples. E: Correlation between the reported properties of each cluster. 15  === page 16 === Fig. S3 Experiment 2 Full Results. A: The set of true distributions used in Experiment 2. The unimodal-symmetric subset includes (from left to right) a Gaussian distribution, a uniform-like Gaussian mixture, and a mixture distribution with two Gaussian clusters [from 7]. The unimodal- asymmetric subset comprises the first three distributions generated using the function family from [8], and the rightmost distribution sourced from [7]. The bimodal subset contains distributions from [9], [7], and [10] (left to right). The trimodal subset includes one distribution from [10] (leftmost) and three distributions from [11]. B-G: Comparison of empirical data with simulated behavior of the fitted DEE model. B: Relative frequency of reported cluster numbers across different true distribu- tion conditions. C: Overlap ratio between adjacent clusters. D: Inconsistency in participants’ reports across three comparison conditions: (1) different sample sequences from different distributions (”diff dis”), (2) different sample sequences from the same distribution (”same dis, diff samples”), and (3) identical sample sequences (”same dis, same samples”). Inconsistency is measured by: probabilit
[... 21 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/teng-2026.yaml",
 "content": "# Claims for Teng, Wenliang & Zhang (2026), Nature Communications, \"Human learning of probability\n# distributions is biased toward moderate structural complexity\", doi:10.1038/s41467-026-76247-3,\n# on OSF:nk5z7.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record: the open access JATS text from Europe PMC (PMC13547380; main\n# text, figure legends, Methods), and the Supplementary Information (41467_2026_76247_MOESM1_ESM.pdf,\n# text extracted with PyMuPDF; supplementary sections 1 and 2, legends of Figures S1 to S11, Table\n# S1, whose cells come out partly garbled). No PDF of the main article was supplied and no figure\n# page could be opened (no renderer was available), so no number below is read from a figure. The\n# Reporting Summary and the Peer Review file were not read.\n#\n# Code read. None. The Code availability statement links the same OSF project as the data\n# (doi:10.17605/OSF.IO/NK5Z7); the archive lists it as code/code_release_2026_June8.zip next to\n# data/data_for_release_exp1-8.zip. It is one of the dataset's files, which the reader does not\n# open, so no detail below is settled by code. The author may read it and settle from it the\n# details named as open, citing the file. The Methods say ANOVAs were run with the afex package in\n# R, post hoc tests with emmeans (Tukey-corrected), models in PyTorch on GPUs, Nelder-Mead from\n# NLopt. Experiment 8 was pre-registered at doi:10.17605/OSF.IO/4SHQD (not read).\n#\n# Data the paper used, as it reports them (Methods, Participants and Experiments 1 to 8). Eight\n# behavioral experiments, each on a different set of adult participants; all trials without\n# feedback. The archive's title and description (\"Economically expanding internal models in human\n# density estimation\"; one data archive for Experiments 1 to 8) say it holds all of them, with\n# processed data and the fitted model parameters (Data availability).\n# - Experiments 1 to 3, structured density estimation. Per trial, a sequence of samples, then a\n#   report of clusters (\"volcanoes\"), each with a mean, a weight and (Experiments 1 and 2) a\n#   standard deviation.\n#   Experiment 1, n = 21, on site. 12 distributions (SD about 5.3 cm; 1, 2, 3 or 4 Gaussian\n#   clusters, equally often), horizontally flipped on half the trials, mean jittered by -5.3 to\n#   +5.3 cm; 10 or 70 red dots per trial; 144 trials (12 x 2 flips x 2 sample sizes x 3 repeats).\n#   Experiment 2, 21 recruited, 1 excluded (slope of reported mean on true mean more than 3 SD\n#   below the mean slope), n = 20. 14 distributions from earlier studies (unimodal symmetric,\n#   unimodal asymmetric, bimodal, trimodal; SD 4.8 cm); 4 sequences each, half flipped, mean\n#   jittered by +-3.7 cm, each sequence shown twice; 20 samples; 112 trials.\n#   Experiment 3, n = 36, 18 per scale group (SD 100, mean in 300 to 500; SD 500, mean in 1500 to\n#   2500). Numeric samples; a Gaussian, a left-skewed and a right-skewed two-cluster mixture; 10\n#   or 70 samples; 24 trials. Reported the number of clusters (up to 9), each location and relative\n#   frequency (summing to 1), no widths.\n# - Experiments 4 to 8, distribution recognition. Per trial, samples, then a choice among option\n#   distributions; Experiments 4 to 7 use the 24 distributions of Experiment 1 (6 subsets of\n#   1 to 4 clusters with equal mean and SD; the options of a trial are the true distribution's\n#   subset).\n#   Experiment 4, n = 31, on site. Gray bars in groups of 5; N = 20, 40, 80 or 160; four density\n#   curve options; choice and confidence (high or low); 384 trials.\n#   Experiment 5, n = 33, on site. As Experiment 4, options shown as 150 samples each.\n#   Experiment 6, online, 80 recruited, 25 excluded, n = 55. Dots; N = 20, 60 or 160; 144 trials.\n#   Experiment 7, online, 80 recruited, 13 excluded, n = 67. Two options (true and a lure from the\n#   same subset); N = 20 or 160; 144 trials.\n#   Experiment 8, pre-registered, online, 245 recruited, 27 excluded and 2 lost, n = 216. True\n#   distribution always Gaussian, 50 samples; 13 trials (6 experimental with a likelihood-matched\n#   DEE-generated lure of 3 or 4 clusters, 6 control with the lowest-likelihood lure, 1\n#   comprehension check), in random order.\n#\n# Shared method details, and those the paper leaves open (each criterion says which it uses).\n#   A. ANOVAs are afex (R) on per-participant cell means (afex aggregates with the mean),\n#      post hoc tests emmeans with Tukey correction, all t-tests two-tailed (Methods, Statistical\n#      analysis). Sphericity correction is not stated; afex corrects with Greenhouse-Geisser by\n#      default, but the paper prints integer degrees of freedom. Readings: (a) uncorrected, (b)\n#      Greenhouse-Geisser corrected. Only factors with more than two levels are affected.\n#   B. Regression slopes are fitted per participant and then compared by t-tests (Methods,\n#      Statistical analysis, paragraph 2). Whether slopes are fitted over both sample sizes\n#      together or per sample size is not stated. Readings: (a) one slope per participant over\n#      all trials, (b) one per sample size, averaged. Ordinary least squares is a standard choice.\n#   C. Moments of a reported density are those of the reported Gaussian mixture (cluster means,\n#      standard deviations, weights normalized to sum 1); analytic moments are a standard choice,\n#      as numerical ones on a fine grid give the same values.\n#   D. The earth mover distance between true and reported densities is not defined further. The\n#      1-D form (integral of the absolute difference of the two cumulative distributions) on a\n#      fine grid over the screen range is a standard choice; the true density is the trial's\n#      generative distribution after jitter and flip.\n#   E. \"Overlap ratio between adjacent clusters\" (Figure 1E, Figure S3C, in %) is not defined.\n#      Readings: (a) the shared area of two adjacent weighted components (integral of their\n#      pointwise minimum) over the smaller component's weight, (b) the shared area of the two\n#      components each normalized to unit mass. Adjacent means neighbours in order of mean.\n#   F. Model fits (Methods, Model fitting; Supplement 1.3 and 1.4): maximum likelihood per\n#      participant, Nelder-Mead, 10 restarts from the previous optimum, repeated over 10 seeds,\n#      the best kept; log-likelihood from 10,000 simulations in fitting and 1 million for the final\n#      value; AIC for comparison; protected exceedance probability from group-level Bayesian model\n#      selection with -AIC/2 as the score. The deposit holds fitted parameters; readings for the\n#      model claims are (a) the deposited fits, (b) a refit by the paper's procedure.\nschema_version: 2\npaper: doi:10.1038/s41467-026-76247-3\nclaims:\n- id: methods-participants\n  statement: The analysed samples are 21, 20, 36 (18 per scale group), 31, 33, 55, 67 and 216\n    participants in Experiments 1 to 8.\n  source: Methods, Participants, paragraphs 1 and 2; Figure 1, 2, 3 and 4 legends; Results,\n    Validation in distribution recognition tasks, paragraphs 2 and 6\n  quote: Error bars indicate SEM across participants ( n = 31, 33, 55, 67 in experiments 4–7,\n    respectively)\n  expected:\n  - quantity: Experiment 1 participants\n    value: 21\n    tolerance: 0\n  - quantity: Experiment 2 participants after exclusion\n    value: 20\n    tolerance: 0\n  - quantity: Experiment 3 participants per scale group\n    value: 18\n    tolerance: 0\n  - quantity: Experiment 4 participants\n    value: 31\n    tolerance: 0\n  - quantity: Experiment 5 participants\n    value: 33\n    tolerance: 0\n  - quantity: Experiment 6 participants after exclusion\n    value: 55\n    tolerance: 0\n  - quantity: Experiment 7 participants after exclusion\n    value: 67\n    tolerance: 0\n  - quantity: Experiment 8 participants after exclusion\n    value: 216\n    tolerance: 0\n  criterion: Counts of participants are exact, so the tolerance is zero. Counted from the\n    deposited data per experiment. Where the deposit holds excluded participants, the paper's\n    exclusion rules are applied (Methods, Participants, Data exclusion); for Experiment 2 the one\n    participant whose slope of reported mean on true mean lies more than 3 SD below the mean\n    slope is removed. Trial counts per participant (144, 112, 24, 384, 384, 144, 144, 13) are\n    reported alongside.\n- id: exp1-density-error-below-permutation\n  statement: In Experiment 1 the earth mover distance between true and reported densities is\n    47.8% +- 5.3% (SD across participants) below a permutation baseline of shuffled pairs,\n    significant for every participant.\n  source: Results, Illusory perception of latent structures, paragraph 2\n  quote: was lower than a permutation baseline constructed from randomly shuffled pairs by 47.8% ±\n    5.3% (permutation test for each participant, p s < 0.001, ± denotes SD across participants)\n  statistics:\n  - test: permutation test for each participant\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 participants\n  expected:\n  - quantity: mean reduction of earth mover distance relative to the permutation baseline\n    value: 47.8\n    tolerance: 5.3\n    unit: \"%\"\n  criterion: Tolerance is the stated SD across participants. Earth mover distance as in detail D.\n    Per participant, the baseline is the mean distance over permutations that shuffle the\n    pairing of reported and true densities across that participant's trials; the reduction is 1\n    minus the mean true-pair distance over the baseline. The number of permutations is not\n    given; 10,000 is a standard choice (at least 1,000 are needed to reach p < 0.001). Whether\n    the shuffle is within sample-size condition or over all trials is not stated; both are run.\n    Reproduced when the mean reduction is within tolerance under one reading and every\n    participant has a permutation p < 0.001.\n- id: fig1b-emd-decreases-with-samples\n  statement: In Experiment 1 the earth mover distance between true and reported densities is\n    smaller with 70 than with 10 samples and depends on the true number of clusters, with no\n    interaction.\n  source: Results, Illusory perception of latent structures, paragraph 2; Figure 1B\n  quote: Moreover, this error decreased with the number of observed samples (Fig. 1 B,\n    repeated-measures ANOVA, effect of sample size, F (1,20) = 83.21, p < 0.001\n  statistics:\n  - about: sample size\n    test: repeated-measures ANOVA\n    statistic: F(1, 20) = 83.21, generalized eta squared 0.25\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 participants\n  - about: true cluster number\n    test: repeated-measures ANOVA\n    statistic: F(3, 60) = 15.12, generalized eta squared 0.12\n    p: 0.001\n    p_relation: \"<\"\n  - about: interaction\n    test: repeated-measures ANOVA\n    statistic: F(3, 60) = 0.89, generalized eta squared 0.01\n    p: 0.449\n  expected:\n  - quantity: F for sample size\n    value: 83.21\n    tolerance: 8.32\n  - quantity: F for true cluster number\n    value: 15.12\n    tolerance: 1.51\n  criterion: Earth mover distance as in detail D, averaged per participant over the trials of\n    each cell of sample size (10, 70) by true cluster number (1 to 4); a 2 x 4 repeated-measures\n    ANOVA (detail A, both readings). Reproduced when the distance is lower at 70 samples, both\n    main effects have p < 0.001 and the interaction has p >= 0.05 (the paper's test for its\n    absence); the F values are compared with their tolerances.\n- id: fig1c-moments-track-samples\n  statement: In Experiment 1 the mean, SD and skewness of the reported density each regress on\n    those of the presented samples with slopes greater than 0.\n  source: Results, Illusory perception of latent structures, paragraph 2; Figure 1C\n  quote: regression analyses of the moments, i.e., mean, standard deviation (sd), and skewness\n    (skew) of the reported density against those of samples show significantly greater-than-0\n    slopes (Fig. 1 C, p s < 0.001\n  statistics:\n  - test: t-tests of per-participant slopes against 0\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 participants\n  criterion: Per participant and moment, the OLS slope of the reported moment (detail C) on the\n    sample moment of the presented samples, over trials (detail B, both readings); population\n    skewness of the samples is a standard choice. Two-tailed one-sample t-test of the 21 slopes\n    against 0 (Methods, Statistical analysis). Reproduced when all three are positive with p <\n    0.001.\n- id: fig1c-slopes-fall-with-moment-order\n  statement: In Experiment 1 the regression slope is further from 1 for higher moments, the slope\n    for the mean exceeding that for SD, which exceeds that for skewness.\n  source: Results, Illusory perception of latent structures, paragraph 3; Figure 1C\n  quote: the regression slope was further from 1 for higher-order moments ( β mean > β sd , t (20)\n    = 6.29, p < 0.001, 95%CI = [0.18, 0.42], d = 1.53; β sd > β skew , t (20) = 3.21, p = 0.012,\n    95%CI = [0.03, 0.25], d = 0.71)\n  statistics:\n  - about: slope for mean against slope for SD\n    test: post hoc t-test\n    statistic: t(20) = 6.29, d = 1.53\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n    ci:\n      level: 0.95\n      low: 0.18\n      high: 0.42\n  - about: slope for SD against slope for skewness\n    test: post hoc t-test\n    statistic: t(20) = 3.21, d = 0.71\n    p: 0.012\n    corrected: Tukey\n    ci:\n      level: 0.95\n      low: 0.03\n      high: 0.25\n  expected:\n  - quantity: mean difference of slopes, mean minus SD\n    value: 0.30\n    tolerance: 0.12\n  - quantity: mean difference of slopes, SD minus skewness\n    value: 0.14\n    tolerance: 0.11\n  depends_on:\n  - fig1c-moments-track-samples\n  criterion: The expected differences are the midpoints of the reported 95% CIs, with the\n    half-widths as tolerance. Slopes as in fig1c-moments-track-samples (detail B, both readings).\n    The printed p = 0.012 for t(20) = 3.21 is larger than the uncorrected two-tailed value\n    (about 0.004), consistent with the Methods' Tukey correction over a set of post hoc tests;\n    the paper's procedure is read as a one-way repeated-measures ANOVA on slope with factor\n    moment (3 levels) and emmeans pairwise comparisons, Tukey-adjusted. Uncorrected paired\n    t-tests are shown as a variant. Reproduced when both differences are positive, significant\n    at 0.05 after correction, and within tolerance under one reading.\n- id: exp1-mostly-two-or-three-clusters\n  statement: In Experiment 1 participants reported 2 or 3 clusters on 79.0% +- 18.0% of trials and\n    1 cluster on 2.0% +- 2.5% (SD across participants).\n  source: Results, Illusory perception of latent structures, paragraph 4\n  quote: they tended to report 2–3 clusters (79.0% ± 18.0% among all trials), and rarely reported\n    1 cluster (2.0% ± 2.5% among all trials)\n  expected:\n  - quantity: mean percentage of trials with 2 or 3 reported clusters\n    value: 79.0\n    tolerance: 18.0\n    unit: \"%\"\n  - quantity: mean percentage of trials with 1 reported cluster\n    value: 2.0\n    tolerance: 2.5\n    unit: \"%\"\n  criterion: Tolerances are the stated SDs across participants. Per participant, the share of\n    all 144 trials with that number of reported clusters; mean over the 21 participants. A\n    cluster set to weight 0 was effectively removed (Methods, Experiment 1), so clusters of zero\n    weight are not counted; counting them is shown as a variant.\n- id: fig1d-more-clusters-with-more-samples\n  statement: In Experiment 1 participants reported more clusters with 70 than with 10 samples, and\n    the true cluster number and its interaction with sample size also had significant effects.\n  source: Results, Illusory perception of latent structures, paragraph 4; Figure 1D\n  quote: As participants observed more samples, instead of closing in on the true latent structure,\n    they reported more clusters (Fig. 1 D, F (1, 20) = 124.31, p < 0.001\n  statistics:\n  - about: sample size\n    test: repeated-measures ANOVA\n    statistic: F(1, 20) = 124.31, generalized eta squared 0.35\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 participants\n  - about: true cluster number\n    test: repeated-measures ANOVA\n    statistic: F(3, 60) = 12.05, generalized eta squared 0.04\n    p: 0.001\n    p_relation: \"<\"\n  - about: interaction of true cluster number and sample size\n    test: repeated-measures ANOVA\n    statistic: F(3, 60) = 6.23, generalized eta squared 0.01\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: F for sample size\n    value: 124.31\n    tolerance: 12.43\n  - quantity: F for true cluster number\n    value: 12.05\n    tolerance: 1.21\n  - quantity: F for the interaction\n    value: 6.23\n    tolerance: 0.62\n  criterion: Per participant, the mean number of reported clusters (zero-weight clusters not\n    counted, as in exp1-mostly-two-or-three-clusters) in each cell of sample size by true\n    cluster number; 2 x 4 repeated-measures ANOVA (detail A, both readings). Reproduced when the\n    mean is higher at 70 samples and all three effects have p < 0.001; F values are compared\n    with their tolerances.\n- id: fig1d-gaussian-overclustered-at-70\n  statement: With 70 samples, Experiment 1 participants reported more clusters when the true\n    distribution was a single Gaussian than when it had 2, 3 or 4 clusters.\n  source: Results, Illusory perception of latent structures, paragraph 4; Figure 1D\n  quote: for 70 samples, participants reported more clusters in the 1-cluster condition than the\n    2, 3, and 4-cluster conditions (post-hoc tests, 1- vs. 2-cluster condition, t (20) = 5.39, p <\n    0.001, 95%CI = [0.17, 0.54], d = 0.74; 1- vs. 3-cluster condition, t (20) = 4.12, p = 0.003,\n    95%CI = [0.10, 0.54], d = 0.67; 1- vs. 4-cluster condition, t (20) = 3.11, p = 0.025, 95%CI =\n    [0.02, 0.47], d = 0.51)\n  statistics:\n  - about: 1 against 2 clusters, 70 samples\n    test: post hoc t-test\n    statistic: t(20) = 5.39, d = 0.74\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n    ci:\n      level: 0.95\n      low: 0.17\n      high: 0.54\n  - about: 1 against 3 clusters, 70 samples\n    test: post hoc t-test\n    statistic: t(20) = 4.12, d = 0.67\n    p: 0.003\n    corrected: Tukey\n    ci:\n      level: 0.95\n      low: 0.10\n      high: 0.54\n  - about: 1 against 4 clusters, 70 samples\n    test: post hoc t-test\n    statistic: t(20) = 3.11, d = 0.51\n    p: 0.025\n    corrected: Tukey\n    ci:\n      level: 0.95\n      low: 0.02\n      high: 0.47\n  expected:\n  - quantity: mean difference in reported clusters, 1 minus 2 true clusters, 70 samples\n    value: 0.355\n    tolerance: 0.185\n  - quantity: mean difference in reported clusters, 1 minus 3 true clusters, 70 samples\n    value: 0.32\n    tolerance: 0.22\n  - quantity: mean difference in reported clusters, 1 minus 4 true clusters, 70 samples\n    value: 0.245\n    tolerance: 0.225\n  depends_on:\n  - fig1d-more-clusters-with-more-samples\n  criterion: Expected values are CI midpoints with half-widths as tolerance. From the ANOVA of\n    fig1d-more-clusters-with-more-samples, emmeans pairwise comparisons of true cluster number\n    within the 70-sample condition, Tukey-adjusted over the six pairs (Methods, Statistical\n    analysis; the printed p = 0.025 for t(20) = 3.11 fits a Tukey adjustment over four levels).\n    Reproduced when all three differences are positive with adjusted p < 0.05 and within\n    tolerance.\n- id: exp1-gaussian-three-clusters\n  statement: When the true distribution was a single Gaussian, Experiment 1 participants reported\n    on average 3.03 +- 0.55 clusters.\n  source: Results, Illusory perception of latent structures, paragraph 4; Figure 1D; Figure S2B\n  quote: The reported number of clusters was on average 3.03 ± 0.55 when the true distribution was\n    a single Gaussian\n  expected:\n    quantity: mean number of reported clusters, 1-cluster condition\n    value: 3.03\n    tolerance: 0.55\n  criterion: Tolerance is the stated spread (read as SD across participants, as the paragraph\n    above defines it). Per participant, the mean number of reported clusters over 1-cluster\n    trials, then the mean over participants. The paper does not say whether this pools both\n    sample sizes or is the 70-sample condition (the sentence follows the 70-sample post hoc\n    tests). Readings (a) both sample sizes, (b) 70 samples only. Reproduced when the value is\n    within tolerance under one reading.\n- id: fig1e-clusters-barely-overlap\n  statement: The clusters reported in Experiment 1 were almost non-overlapping, which makes the\n    reported marginal density bumpy.\n  source: Results, Illusory perception of latent structures, paragraph 4; Figure 1E\n  quote: Notably, the reported clusters were almost non-overlapping (Fig. 1 E). The tiling of the\n    non-overlapping clusters is associated with the bumpiness of the marginal density.\n  criterion: The paper gives no number or test, and the overlap ratio is not defined (detail E,\n    both readings). Per participant, the mean overlap ratio over adjacent cluster pairs in all\n    trials with at least two clusters. \"Almost non-overlapping\" is judged by a threshold the\n    paper does not give; 10% is chosen here. Reproduced when the median participant's mean\n    overlap ratio is below 10% under a reading; the full distribution and the same measure for\n    the true distributions' components are shown for scale.\n- id: fig1g-exp2-replicates\n  statement: In Experiment 2, with distributions from earlier studies, participants again reported\n    mixtures of 2 to 3 non-overlapping clusters, also when the true distribution was a Gaussian.\n  source: Results, Illusory perception of latent structures, paragraph 5; Figure 1G; Figure S3B\n    and S3C\n  quote: participants preferred to report the distribution as a mixture of 2–3 non-overlapping\n    clusters (Fig. 1 G, Fig. S3 BC), even when the true distribution was a Gaussian distribution\n  criterion: No number or test is given. Per participant, the share of trials with 2 or 3 reported\n    clusters over all trials, and over trials whose true distribution is the Gaussian (first\n    unimodal-symmetric distribution, Figure S3A), and the mean overlap ratio (detail E).\n    Reproduced when, over participants, the mean share of 2 or 3 clusters exceeds 50% for all\n    trials and for Gaussian trials, the mean number of clusters on Gaussian trials exceeds 1.5,\n    and the median overlap ratio is below 10%, under one reading of detail E. The 50%, 1.5 and\n    10% thresholds are chosen here, as the paper gives none.\n- id: exp2-twin-trials-more-consistent\n  statement: In Experiment 2 the number of clusters reported on a trial was closer to that of its\n    twin trial (same sequence) than to a trial with a different sequence from the same or from a\n    different distribution.\n  source: Results, Illusory perception of latent structures, paragraph 6; Figure S3D\n  quote: The reported cluster number of a specific trial was closer to its “twin” trial than to\n    that of a different sequence sampled from the same ( t (19) = 2.25, p = 0.036, 95%CI = [0.00,\n    0.05], d = 0.50) or a different ( t (19) = 5.19, p < 0.001, 95%CI = [0.05, 0.12], d = 1.16)\n    generative distribution\n  statistics:\n  - about: twin against same distribution, different sequence\n    test: paired t-test\n    statistic: t(19) = 2.25, d = 0.50\n    p: 0.036\n    ci:\n      level: 0.95\n      low: 0.00\n      high: 0.05\n    n: 20 participants\n  - about: twin against different distribution\n    test: paired t-test\n    statistic: t(19) = 5.19, d = 1.16\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.05\n      high: 0.12\n  expected:\n  - quantity: difference in probability of different cluster numbers, same distribution minus\n      twin\n    value: 0.025\n    tolerance: 0.025\n  - quantity: difference in probability of different cluster numbers, different distribution\n      minus twin\n    value: 0.085\n    tolerance: 0.035\n  criterion: Expected values are CI midpoints with half-widths as tolerance. The measure is the\n    probability of reporting different cluster numbers in a pair of trials (Figure S3D legend),\n    per participant and pair type. The printed p = 0.036 for t(19) = 2.25 is the uncorrected\n    two-tailed value, so the tests are read as uncorrected paired t-tests. Which non-twin pairs\n    enter is not stated; readings (a) all pairs of the participant's trials of that type, (b)\n    pairs matched to each twin pair, one per trial, drawn at random (averaged over 1,000 draws, a\n    standard choice). Reproduced when both differences are positive, p < 0.05, and within\n    tolerance under one reading.\n- id: exp2-same-number-54-percent\n  statement: Structure learning was noisy; for the same sample sequence Experiment 2 participants\n    reported the same number of clusters on only 54.1% +- 10.3% of trials.\n  source: Results, Illusory perception of latent structures, paragraph 6\n  quote: Meanwhile, participants’ structure learning was noisy ... they reported the same number of\n    clusters in only 54.1% ± 10.3% of the trials\n  expected:\n    quantity: mean percentage of twin pairs with the same reported cluster number\n    value: 54.1\n    tolerance: 10.3\n    unit: \"%\"\n  criterion: Tolerance is the stated spread across participants. Per participant, the share of\n    the 56 twin pairs with equal reported cluster numbers; mean over the 20 participants.\n- id: fig2b-numeric-overclustering\n  statement: In Experiment 3, with numeric samples, participants reported more clusters than the\n    true number in every condition, and more with 70 than with 10 samples.\n  source: Results, Modality generality and scale invariance, paragraph 1; Figure 2B\n  quote: participants reported more complex distributional structures for ground truth with simple\n    structures (i.e., reported more clusters than the true number of clusters, p < 0.001 for all\n    conditions), and this effect was stronger when observing more samples (Fig. 2 B, F (1, 34) =\n    120.12, p < 0.001\n  statistics:\n  - about: reported against true number of clusters, each condition\n    test: t-test\n    p: 0.001\n    p_relation: \"<\"\n    n: 36 participants\n  - about: sample size\n    test: mixed ANOVA\n    statistic: F(1, 34) = 120.12, generalized eta squared 0.31\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n    quantity: F for sample size\n    value: 120.12\n    tolerance: 12.01\n  criterion: True numbers are 1 for the Gaussian and 2 for the skewed mixtures (Methods,\n    Experiment 3). Per participant, the mean reported number of clusters per condition. The\n    test against the true number is not named; a two-tailed one-sample t-test of reported minus\n    true against 0 is read (Methods, all t-tests two-tailed). \"Conditions\" is read as (a)\n    distribution by sample size over both scale groups (6 tests), (b) distribution by sample\n    size by scale group (12 tests). The ANOVA has scale group between and sample size within\n    participants; whether distribution is a factor is not stated, readings (c) with it, (d)\n    averaged over it. Reproduced when every test has p < 0.001 with reported above true, and the\n    sample-size effect has p < 0.001 with more clusters at 70, under one reading of each.\n- id: fig2b-no-scale-effect-on-cluster-number\n  statement: The scale of the distribution (SD 100 or 500) did not change the number of clusters\n    reported in Experiment 3.\n  source: Results, Modality generality and scale invariance, paragraph 1; Figure 2B\n  quote: The distribution scale hardly affected latent structure learning, with negligible group\n    differences in reported cluster numbers (Fig. 2 B, F (1, 34) = 0.05, p = 0.831\n  statistics:\n  - test: mixed ANOVA, scale group effect\n    statistic: F(1, 34) = 0.05, generalized eta squared 0.00\n    p: 0.831\n    n: 18 participants per group\n  depends_on:\n  - fig2b-numeric-overclustering\n  criterion: A claim of absence, judged on the paper's test, the scale group main effect of the\n    ANOVA of fig2b-numeric-overclustering. Reproduced when p >= 0.05, not reproduced when p <\n    0.05; the group means and effect size are reported either way. The paper's design of the\n    ANOVA (with or without distribution as a factor) is not stated; both are run, and the\n    outcome is the one they give.\n- id: fig2c-distance-scales-with-distribution\n  statement: In Experiment 3 the distance between adjacent reported clusters grew with the scale\n    of the distribution, so that scale-normalized distances did not differ between scale groups.\n  source: Results, Modality generality and scale invariance, paragraph 1; Figure 2C\n  quote: or in scale-normalized distances between adjacent clusters (Fig. 2 C, F (1, 33) = 0.06, p\n    = 0.808\n  statistics:\n  - test: mixed ANOVA, scale group effect\n    statistic: F(1, 33) = 0.06, generalized eta squared 0.00\n    p: 0.808\n    n: 35 participants\n  criterion: A claim of absence, judged on the paper's test. Per trial with at least two\n    clusters, the distances between reported cluster locations adjacent in order, divided by the\n    distribution SD of the group (100 or 500); averaged per participant and cell. The participant\n    who reported one cluster on every 10-sample trial is excluded (Methods, Statistical\n    analysis). ANOVA with scale group between and sample size within (and distribution, as in\n    fig2b-numeric-overclustering, both readings). Reproduced when the group effect has p >=\n    0.05, not reproduced when p < 0.05. Unnormalized distances are shown, larger in the 5x group.\n- id: exp3-numeric-more-clusters-than-visual\n  statement: Participants reported more clusters in the numeric modality (Experiment 3) than in the\n    visual-spatial modality (matched condition of Experiment 1).\n  source: Results, Modality generality and scale invariance, paragraph 2\n  quote: Participants reported more clusters in the numeric modality compared to the visual-spatial\n    modality ( F (1, 55) = 4.96, p = 0.030\n  statistics:\n  - test: ANOVA, modality effect\n    statistic: F(1, 55) = 4.96, generalized eta squared 0.07\n    p: 0.03\n    n: 21 Experiment 1 and 36 Experiment 3 participants\n  expected:\n    quantity: F for modality\n    value: 4.96\n    tolerance: 0.5\n  criterion: ANOVA with modality between participants (21 + 36, matching the 55 error degrees of\n    freedom) on per-participant mean reported cluster numbers. \"Only the matched condition of\n    Experiment 1\" is not defined. Readings (a) Experiment 1 trials with one true cluster against\n    Experiment 3 Gaussian trials, (b) Experiment 1 one-cluster trials against all Experiment 3\n    trials, (c) Experiment 1 one- and two-cluster trials against all Experiment 3 trials; in each,\n    sample size (10, 70, used in both) as a within factor or averaged. Reproduced when, under one\n    reading, numeric is higher with p < 0.05 and F within tolerance.\n- id: fig3d-dee-best-model\n  statement: The Distorted Economical Expansion (DEE) model fits the structured density reports of\n    Experiments 1 to 3 better than the Chinese restaurant process (CRP) and the non-sequential\n    variational Gaussian mixture model, by AIC and protected exceedance probability.\n  source: Results, Modeling structure learning as a bounded-rational expansion process, paragraph\n    11; Figure 3D\n  quote: Model comparisons reveal that the DEE model outperforms notable alternatives—CRP and\n    non-sequential variational-GMM (Fig. 3 D\n  criterion: Model fits by detail F (both readings), with the parameters of Table S1. AIC = 2k -\n    2 log-likelihood per participant; delta AIC relative to the best of the compared models per\n    participant, averaged over participants (Figure 3D legend). Protected exceedance probability\n    by group-level Bayesian model selection with -AIC/2 (refs 74 to 76; the implementation is\n    not named, SPM's spm_BMS or an equivalent is a standard choice). Reproduced when, in each of\n    Experiments 1, 2 and 3, DEE has the lowest mean delta AIC and the highest protected\n    exceedance probability of the three models; partially reproduced when this holds in one or\n    two experiments. Whether Experiment 3 is one comparison or one per scale group is not stated;\n    both are shown.\n- id: figs6-crp-variants-not-better\n  statement: Of 11 CRP-based variants, only the DEE (economical expansion and distortion together)\n    improves reliably on the CRP; none of the variants outperforms DEE.\n  source: Supplementary Information 1.6.2, paragraph 1; Figure S6; Results, Modeling structure\n    learning as a bounded-rational expansion process, paragraph 11\n  quote: We also attempted to introduce alternative cognitive constraints to CRP, giving a total of\n    11 CRP-based variants (including CRP), none of which outperformed DEE (Fig. S6 )\n  statistics:\n  - test: Wilcoxon signed-rank test against CRP\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig3d-dee-best-model\n  criterion: The variants are those of Supplement 1.6.2 (Economic Only, Distorted Only, Merge\n    Cluster, Local MAP, Constant Variance, Fixed Mean, Fixed Mean Confidence, No Visual Noise, No\n    Distribution Prior, No Counting Prior), fitted as in detail F. Per participant, delta AIC; a\n    Wilcoxon signed-rank test of each model against CRP at p < 0.05 (Figure S6 legend).\n    Reproduced when, in each of Experiments 1 to 3, no variant has a lower mean AIC than DEE and\n    DEE's improvement over CRP is significant. The \"prediction errors\" of Figure S6 are not\n    defined in the text and are not judged.\n- id: fig3c-expansion-decays-weights-distorted\n  statement: Across Experiments 1 to 3 the fitted expansion decay r is greater than zero and the\n    distortion rate beta less than one.\n  source: Results, Modeling structure learning as a bounded-rational expansion process, paragraph\n    9; Figure 3C\n  quote: the fitted values of the important parameters r and β align with our theoretical\n    expectations ... r is greater than zero, indicating a reduced tendency toward creating new\n    clusters, while β is less than one\n  criterion: The paper reports no test. From the per-participant DEE fits (detail F, both\n    readings), in each experiment. Readings (a) the median over participants of r exceeds 0 and\n    of beta is below 1; (b) two-tailed one-sample t-tests (Methods, all t-tests two-tailed) of r\n    against 0 and beta against 1, p < 0.05 in the stated direction. Reproduced when both hold in\n    all three experiments under reading (a), and the result under (b) is reported; partially\n    reproduced when they hold in one or two experiments.\n- id: fig3c-relative-prior-width-one-third\n  statement: The fitted prior cluster width, relative to the scale of the distribution, is\n    consistent across modalities and experiments, at roughly one third of the SD of the marginal\n    density.\n  source: Results, Modeling structure learning as a bounded-rational expansion process, paragraph\n    10; Figure 3C\n  quote: After normalizing σ 0 relative to the overall distributional scale (termed r e l a t i v e\n    - σ 0 ), the fitted parameter showed high consistency across modalities and experiments, with\n    values roughly matching one-third of the standard deviation of the marginal density\n  expected:\n    quantity: relative prior cluster width (sigma0 over the SD of the true distribution)\n    value: 0.333\n    tolerance: 0.033\n  criterion: From the per-participant DEE fits (detail F), sigma0 is divided by the SD of the\n    experiment's distributions (5.3 cm, 4.8 cm, 100 or 500; Methods, Experiments 1 to 3). Whether\n    sigma0 is the prior SD (square root of Sigma0) is read from Supplement 1.1. Reproduced when\n    the median over participants is within tolerance in each experiment (and each Experiment 3\n    group); partially reproduced in some. Consistency is shown as the spread of the medians; the\n    paper sets no test for it.\n- id: fig3efg-dee-reproduces-behavior\n  statement: Behavior simulated from each participant's fitted DEE model reproduces the human\n    patterns, including the reported cluster number, the moments, the low overlap of clusters and\n    the covariation of cluster properties.\n  source: Results, Modeling structure learning as a bounded-rational expansion process, paragraph\n    9; Figure 3E to 3G; Figures S2, S3 and S4\n  quote: The DEE model accurately reproduces patterns of human density estimation across multiple\n    dimensions, not only in the metrics for which the loss function was optimized (e.g., reported\n    cluster number, Fig. 3 E) but also in the moments of the structured densities\n  depends_on:\n  - fig3d-dee-best-model\n  criterion: The paper gives no measure of agreement. Simulations use each participant's fitted\n    parameters on that participant's sequences, and the same analysis as the data (Supplement\n    1.5; for correlations between cluster properties, cluster reports more than 5 SD from the\n    distribution of reported means or widths are dropped). Measure chosen here, the paper giving\n    none. Per experiment, condition and measure (mean reported cluster number, the three moment\n    slopes, overlap ratio by detail E), the simulated group mean is compared with the human mean.\n    Reproduced when the simulated mean lies within 2 SEM (across participants) of the human mean\n    for at least 80% of these comparisons, and the human direction of the sample-size effect on\n    cluster number is reproduced in each experiment.\n- id: figs7-parameter-recovery\n  statement: DEE parameters can be recovered from simulated Experiment 2 data, with a mean\n    correlation of 0.76 +- 0.18 between true and recovered values, slope 0.98 +- 0.22 and\n    intercept 0.49 +- 0.75.\n  source: Figure S7 legend\n  quote: The mean correlation between simulated and recovered parameters was 0.76 ± 0.18 (SD\n    across parameters), with mean linear slope of 0.98 ± 0.22 and mean intercept of 0.49 ± 0.75\n  expected:\n  - quantity: mean correlation between generating and recovered parameters\n    value: 0.76\n    tolerance: 0.18\n  - quantity: mean slope\n    value: 0.98\n    tolerance: 0.22\n  - quantity: mean intercept\n    value: 0.49\n    tolerance: 0.75\n  criterion: Tolerances are the stated SDs across parameters. 100 parameter sets drawn uniformly\n    within the range of the fitted Experiment 2 parameters, report noise of means and SDs fixed at\n    the median fitted values, trials as in Experiment 2, refitted as in detail F (Figure S7\n    legend). Whether the 100 sets are joint draws of all parameters (\"parameter pairs\") is not\n    clear; joint draws of all free parameters are read. Needs the fitted Experiment 2 parameters\n    and the Experiment 2 sequences from the deposit.\n- id: fig4b-recognition-bias-two-three\n  statement: In Experiments 4 to 7, although the true distribution was equally likely to have 1 to\n    4 clusters, participants chose options with 2 or 3 clusters more often than options with 1 or\n    4.\n  source: Results, Validation in distribution recognition tasks, paragraph 2; Figure 4B\n  quote: participants exhibited a clear bias toward options with 2 to 3 clusters, with the\n    frequency of choosing 2 or 3 clusters greater than that of 1 or 4 clusters ( t -tests, p <\n    0.001 for all four experiments, Fig. 4 B)\n  statistics:\n  - test: t-tests, one per experiment\n    p: 0.001\n    p_relation: \"<\"\n    n: 31, 33, 55 and 67 participants in Experiments 4 to 7\n  criterion: Per participant, the frequency of choosing an option with 2 or 3 clusters and with 1\n    or 4 clusters over all trials; two-tailed paired t-test per experiment (Methods). Reproduced\n    when 2 or 3 is more frequent with p < 0.001 in all four experiments; partially reproduced in\n    two or three.\n- id: figs8a-accuracy-rises-with-samples\n  statement: In Experiments 4 to 7 recognition accuracy increased with the number of samples.\n  source: Results, Validation in distribution recognition tasks, paragraph 3; Figure S8A\n  quote: With more samples, participants were more likely to correctly identify the target option\n    (Fig. S8 A, all p < 0.002 for Experiments 4–7\n  statistics:\n  - test: t-tests of per-participant slopes against 0\n    p: 0.002\n    p_relation: \"<\"\n  criterion: Per participant, the slope of accuracy on the number of samples, tested against 0 by\n    a two-tailed t-test (Methods, Statistical analysis, paragraph 2). The predictor is not stated;\n    readings (a) the number of samples, (b) its base-2 logarithm, each by OLS on per-condition\n    accuracy. Reproduced when the mean slope is positive with p < 0.002 in all four experiments\n    under one reading.\n- id: exp7-lures-chosen-over-gaussian\n  statement: In Experiment 7 with 20 samples from a Gaussian, participants chose the bimodal lure\n    and the trimodal lure more often than the correct Gaussian option.\n  source: Results, Validation in distribution recognition tasks, paragraph 4; Figure S8E\n  quote: For Experiment 7 (two-alternative forced choice), participants had a larger probability of\n    choosing the lure option than the target option (bimodal lure vs. Gaussian, t (66) = 3.24, p =\n    0.002, 95%CI = [0.08, 0.33], d = 0.40; trimodal lure vs. Gaussian, t (66) = 3.13, p = 0.003,\n    95%CI = [0.07, 0.33], d = 0.39)\n  statistics:\n  - about: bimodal lure against Gaussian\n    test: t-test\n    statistic: t(66) = 3.24, d = 0.40\n    p: 0.002\n    ci:\n      level: 0.95\n      low: 0.08\n      high: 0.33\n    n: 67 participants\n  - about: trimodal lure against Gaussian\n    test: t-test\n    statistic: t(66) = 3.13, d = 0.39\n    p: 0.003\n    ci:\n      level: 0.95\n      low: 0.07\n      high: 0.33\n  expected:\n  - quantity: probability of choosing the bimodal lure minus that of choosing the Gaussian\n    value: 0.205\n    tolerance: 0.125\n  - quantity: probability of choosing the trimodal lure minus that of choosing the Gaussian\n    value: 0.20\n    tolerance: 0.13\n  criterion: Expected values are CI midpoints with half-widths as tolerance. Trials with a\n    Gaussian true distribution, 20 samples and a 2- (or 3-) cluster lure; per participant, the\n    choice probability of lure minus target; two-tailed paired t-test, uncorrected (the printed\n    p values are the uncorrected ones for these t). In a two-option trial this difference is 2f -\n    1 for f the lure choice share; a reading as f - 0.5 is shown as a variant. Reproduced when\n    both are positive with p < 0.01 and within tolerance under one reading.\n- id: exp5-exp6-lures-chosen-over-gaussian\n  statement: With 20 samples from a Gaussian and four options, participants chose the trimodal lure\n    over the Gaussian in Experiment 5 and the bimodal lure over the Gaussian in Experiment 6.\n  source: Results, Validation in distribution recognition tasks, paragraph 4; Figure S8C and S8D\n  quote: Participants were more likely to choose the trimodal lure over the correct Gaussian option\n    in Experiment 5 ( t (32) = 3.42, p = 0.002, 95%CI = [0.04, 0.15], d = 0.60) and the bimodal\n    lure over the Gaussian in Experiment 6 ( t (54) = 2.50, p = 0.015, 95%CI = [0.02, 0.17], d =\n    0.34)\n  statistics:\n  - about: Experiment 5, trimodal option against Gaussian\n    test: t-test\n    statistic: t(32) = 3.42, d = 0.60\n    p: 0.002\n    ci:\n      level: 0.95\n      low: 0.04\n      high: 0.15\n    n: 33 participants\n  - about: Experiment 6, bimodal option against Gaussian\n    test: t-test\n    statistic: t(54) = 2.50, d = 0.34\n    p: 0.015\n    ci:\n      level: 0.95\n      low: 0.02\n      high: 0.17\n    n: 55 participants\n  expected:\n  - quantity: Experiment 5, choice probability of the 3-cluster option minus the 1-cluster option\n    value: 0.095\n    tolerance: 0.055\n  - quantity: Experiment 6, choice probability of the 2-cluster option minus the 1-cluster option\n    value: 0.095\n    tolerance: 0.075\n  criterion: Expected values are CI midpoints with half-widths as tolerance. Trials with a\n    Gaussian true distribution and 20 samples; per participant, the probability of choosing the\n    lure option minus that of choosing the Gaussian; two-tailed paired t-test, uncorrected (the\n    printed p values match uncorrected tests). Reproduced when both differences are positive\n    with p < 0.05 and within tolerance.\n- id: exp4-bimodal-lure-not-significant\n  statement: In Experiment 4, with 20 samples from a Gaussian, the bimodal lure was chosen more\n    often than the Gaussian, but not significantly.\n  source: Results, Validation in distribution recognition tasks, paragraph 4; Figure S8B\n  quote: The probability of choosing the bimodal lure was also higher than the Gaussian in\n    Experiment 4, though the difference did not reach statistical significance\n  criterion: As in exp5-exp6-lures-chosen-over-gaussian, for Experiment 4 (two-tailed paired\n    t-test, alpha 0.05). Reproduced when the mean difference is positive and p >= 0.05; the\n    effect size is reported either way.\n- id: fig4c-dee-explains-recognition\n  statement: Using parameters fitted in Experiment 1, the DEE recognition model captures the bias\n    toward 2 to 3 clusters in Experiments 4 to 7 and fits choices better than the CRP and MLE\n    models.\n  source: Results, Validation in distribution recognition tasks, paragraph 5; Figure 4B and 4C;\n    Supplementary Information 1.7; Figure S8F\n  quote: We found that the DEE model successfully captured participants’ recognition biases toward\n    distributions with 2–3 clusters (Fig. 4 B) and provided better fitting of recognition choices\n    compared to the CRP and MLE models (Fig. 4 C)\n  depends_on:\n  - fig3d-dee-best-model\n  criterion: Models of Supplement 1.7 (decision variable S18, softmax with lapse S19, bias terms\n    S20 to S22); K preference for DEE and CRP is the mean over the 21 Experiment 1 participants of\n    the expected cluster number after T samples, by Monte Carlo from Equation S2 with their\n    fitted alpha and r (CRP, its fitted alpha). The likelihood of samples under each option is\n    the option density at the sample positions. Free parameters tau, gamma (and w), fitted per\n    participant by maximum likelihood; the optimizer is not stated (Nelder-Mead as in detail F is\n    a standard choice). The comparison measure is not settled; Figure S8F uses delta BIC, so\n    readings (a) AIC, (b) BIC, summed or averaged over participants. Reproduced when DEE has the\n    lowest score in all four experiments under one reading, and its simulated choices show a\n    higher share of 2 or 3 cluster choices than of 1 or 4; partially reproduced in two or three\n    experiments.\n- id: fig5-exp8-prefers-dee-lure\n  statement: In the pre-registered Experiment 8 participants preferred the DEE-generated lure over\n    the true Gaussian, although the two had about equal likelihood of producing the samples.\n  source: Results, Validation in distribution recognition tasks, paragraph 6; Figure 5; Methods,\n    Experiment 8, paragraph 3\n  quote: As hypothesized, participants significantly preferred the DEE-generated lure over the\n    ground truth ( t (215) = 8.71, p < 0.001, 95%CI = [0.22, 0.35], d = 0.59)\n  statistics:\n  - test: one-sample t-test against 50%\n    statistic: t(215) = 8.71, d = 0.59\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.22\n      high: 0.35\n    n: 216 participants\n  expected:\n    quantity: mean preference for the lure\n    value: 0.285\n    tolerance: 0.065\n  criterion: Expected value is the CI midpoint with the half-width as tolerance. Per participant,\n    the share f of the six experimental trials on which the multimodal option was chosen; a\n    two-tailed one-sample t-test against 0.5 (Methods, Experiment 8, paragraph 3). The scale of\n    the CI is not stated. Readings (a) 2f - 1, the choice probability of lure minus Gaussian, (b)\n    f - 0.5. Reproduced when f > 0.5 with p < 0.001 and the mean is within tolerance under one\n    reading.\n- id: exp8-experimental-above-control\n  statement: In Experiment 8 the preference for the multimodal option was stronger in experimental\n    trials (likelihood-matched lure) than in control trials (lowest-likelihood lure).\n  source: Results, Validation in distribution recognition tasks, paragraph 6; Figure S9C\n  quote: This preference was significantly stronger in experimental trials (with carefully\n    likelihood-matched options) compared to control trials where the multimodal lure had\n    substantially lower likelihood ( t (215) = 5.03, p < 0.001, 95%CI = [0.06, 0.13], d = 0.34\n  statistics:\n  - test: paired t-test\n    statistic: t(215) = 5.03, d = 0.34\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.06\n      high: 0.13\n    n: 216 participants\n  expected:\n    quantity: share of multimodal choices, experimental minus control\n    value: 0.095\n    tolerance: 0.035\n  criterion: Expected value is the CI midpoint with the half-width as tolerance. Per participant,\n    the share of multimodal choices in the six experimental and the six control trials; two-tailed\n    paired t-test (Methods, Experiment 8, paragraph 3). The comprehension trial is left out.\n    Reproduced when experimental exceeds control with p < 0.001 and the difference is within\n    tolerance.\n- id: fig5b-bias-from-first-trial\n  statement: In Experiment 8 the preference for the DEE-generated lure appeared already in the\n    first trial and persisted throughout the experiment.\n  source: Results, Validation in distribution recognition tasks, paragraph 6; Figure 5B\n  quote: This bias showed up even in the first trial (Fig. 5 B), which adds to the evidence that\n    its origin lies outside the laboratory.\n  depends_on:\n  - fig5-exp8-prefers-dee-lure\n  criterion: No test is given. Figure 5B has 13 bars with n from 97 to 110, read as the 13 trial\n    positions, each over the participants whose trial at that position was experimental (n = 97\n    at position 1). Per position, the share of those participants choosing the lure. Reproduced\n    when the share exceeds 0.5 at position 1 and at most positions; the counts per position are\n    compared with the legend's n as a check of the reading.\n"
}
```

```
File created successfully at: claims/teng-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/teng-2026.yaml paper/10.1038-s41467-026-76247-3.txt; grep -n "^[^#]*: .*: " claims/teng-2026.yaml | grep -v "^\s*#" | head; grep -n "^    [^ -].*: " claims/teng-2026.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml
d=yaml.safe_load(open('claims/teng-2026.yaml'))
def walk(x,p=''):
  if isinstance(x,dict):
    for k,v in x.items(): walk(v,p+'/'+str(k))
  elif isinstance(x,list):
    for i,v in enumerate(x): walk(v,p+'/'+str(i))
  elif isinstance(x,str) and (': ' in x or '—' in x or 'rather' in x.lower()): print(p, x[:80])
walk(d)
print(sum('statistics' in c for c in d['claims']), sum('criterion' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
"; grep -n "—\|rather" claims/teng-2026.yaml
```

```
/claims/17/quote Model comparisons reveal that the DEE model outperforms notable alternatives—CRP
18 32 18
554:  quote: Model comparisons reveal that the DEE model outperforms notable alternatives—CRP and
```

**Agent**

The only em dash is inside a verbatim quote; I'll cut around it with "..." so the file has none.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/teng-2026.yaml",
 "old_string": "outperforms notable alternatives—CRP and",
 "new_string": "outperforms notable alternatives ... CRP and"
}
```

```
The file claims/teng-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/teng-2026.yaml paper/10.1038-s41467-026-76247-3.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/teng-2026.yaml`. The quote checker passes: 32 claims, 32 quotes, 55 statistical values, 0 problems. Nothing is committed.

**Text read**
- The version of record, from the open-access Europe PMC text (PMC13547380): main text, figure legends and Methods.
- The Supplementary Information PDF, as extracted text: the model, the recognition models, the task instructions and the legends of Figs. S1 to S11. Table S1 comes out partly garbled.
- No PDF of the main article was supplied and no page could be rendered, so no number comes from a figure.
- **Code was not read.** The paper's code is in the same OSF project as the data (`code/code_release_2026_June8.zip`), so it counts as one of the dataset's files. The header says so, and that the author may use it to settle the details left open.

**Claims**
- 32 claims, all with quotes. 18 record statistics, 18 have expected values, and all 32 have a criterion.
- They cover:
  - the participant counts;
  - Experiment 1: density error against a permutation baseline, the error ANOVA, the moment slopes and their order, the 2–3 cluster bias, the effect of sample size on cluster number, the Gaussian post hoc tests, the 3.03 clusters for a single Gaussian, low overlap;
  - Experiment 2: the replication, twin-trial consistency, the 54.1% figure;
  - Experiment 3: over-clustering, no effect of scale on cluster number or on normalized distance, numeric versus visual;
  - modelling: DEE best by AIC and pxp, the 11 CRP variants, r > 0 and β < 1, relative σ0 ≈ 1/3, simulated behaviour, parameter recovery;
  - Experiments 4–8: the 2–3 cluster recognition bias, accuracy rising with samples, the lure tests in Experiments 4 to 7, the recognition-model comparison, the Experiment 8 lure preference, experimental versus control trials, and the bias already in the first trial.
- When a test gives a 95% CI, the expected value is the CI midpoint with the half-width as tolerance. Where the paper gives a spread across participants (such as 79.0% ± 18.0%), that spread is the tolerance, as the protocol says. The checks on p-values settle two points: the Experiment 1 post hoc tests are Tukey-corrected, and the Experiment 2, 5, 6 and 7 t-tests are uncorrected.

**Details the paper leaves open, with the readings named**
- **Sphericity:** afex corrects by default but the paper prints integer degrees of freedom, so the ANOVAs are run uncorrected and with Greenhouse-Geisser correction.
- **Slopes:** fitted over both sample sizes together, or per sample size and averaged.
- **Earth mover distance:** the grid and the number of permutations aren't given; a standard choice is named. The shuffle can be within each sample-size condition or across all trials.
- **Overlap ratio:** not defined. Two readings are named (shared area over the smaller cluster's weight, or over unit-mass components). The 10% threshold for "almost non-overlapping" is my choice and is stated as such.
- **3.03 clusters for a single Gaussian:** from both sample sizes pooled, or from 70 samples only.
- **Experiment 2 non-twin pairs:** all pairs of that type, or randomly matched pairs.
- **Experiment 3:** which conditions "all conditions" covers, whether distribution is a factor in the ANOVA, and what "only the matched condition of Experiment 1" means (three readings).
- **Accuracy against sample size:** the number of samples or its log₂.
- **Lure-preference measures (Experiments 7 and 8):** lure minus Gaussian choice probability (2f − 1), or f − 0.5.
- **Recognition-model comparison:** AIC or BIC, and the optimizer.
- **pxp implementation:** SPM's spm_BMS or an equivalent, a standard choice.
- **Model claims:** the deposited fitted parameters, or a refit by the paper's procedure.
- **r > 0 and β < 1:** the paper reports no test, so the group median is used, with one-sample t-tests shown alongside.
- **DEE reproducing behaviour:** the paper gives no measure of agreement. The within-2-SEM rule is a threshold I set.
- **Parameter recovery:** whether "parameter pairs" means joint draws of all free parameters.
- **Fig. 5B bars:** read as trial positions, with n = 97 at the first trial as a check on that reading.

**Missing from the paper**
- The ΔAIC, pxp and Fig. 4C values exist only in figures, which I couldn't open, so those model claims have no expected numbers.
- The "prediction errors" in Fig. S6 are not defined, and are not judged.

## End of run

30 turns, 6 minutes, $2.35 at API prices, result: success.
