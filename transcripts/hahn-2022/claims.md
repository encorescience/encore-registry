# hahn-2022 · claims · run 50856740993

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
wc -l paper/*.txt; head -30 paper/10.7554-elife.66761.txt; cat papers/datasets/hahn-2022.yaml 2>/dev/null; ls targets 2>/dev/null | head; grep -rl "qfttdz0gh" --include=*.yaml . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,400p paper/10.7554-elife.66761.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.66761.txt",
 "offset": 30,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '149,400p' paper/10.7554-elife.66761.txt | cut -c1-6000 | grep -v "^$" | awk 'length < 6000' | head -150; echo; grep -n "^## " paper/10.7554-elife.66761.txt | sed -n '1,200p' | awk -F: '$1>149'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; sed -n '243,250p' 10.7554-elife.66761.txt; grep -n -i "github\|gitlab\|zenodo\|osf.io" 10.7554-elife.66761.txt | head; grep -n "Supplement: elife" 10.7554-elife.66761.txt; ls ../papers/match/; cat ../papers/match/dryad-qfttdz0gh.yaml
```

```
## Parameterizing juggling performance

We evaluated the juggling performance by counting consecutive catches based on the video material. We used the number of three-ball cascades (i.e., three catches in a row, Figure 2A, B ) as index for juggling performance by dividing the number of consecutive catches by three. We opted for three-ball cascades as a performance index because we considered three consecutive catches as the criteria for the motor task to qualify as juggling ( Boyke et al., 2008 ; Draganski et al., 2004 ). Because juggling is a complex motor task where it is unlikely to reach ceiling level performance, we were interested in the progression of the learning process and how it is influenced by task proficiency. Therefore, we calculated a first-degree polynomial fit using the least-squares method to parameterize the learning curve ( m , slope) per performance test block ( Figure 2A, B , black lines and Figure 2C, D ), using the formula:

Next, we calculated the intercept c according to the following formula:

Finally, task proficiency ( y 1 , Figure 2E ) was estimated at the first time point of each performance test as

369:##### Supplement: elife-66761-supp1.docx (Supplementary file 1. Supplemental statistical data, analyses and sleep architecture; from PubMed Central's open-data files of PMC8860438 (pmc-oa-opendata))
000003.yaml
000007.yaml
000008.yaml
000039.yaml
000041.yaml
000044.yaml
000045.yaml
000053.yaml
000055.yaml
000056.yaml
000059.yaml
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; sed -n '369,$p' paper/10.7554-elife.66761.txt | grep -v "^$" | paste -sd'|' | sed 's/|Table /\n\nTable /g' | head -c 30000; echo; python -c "
import json;d=json.load(open('targets/dryad.json'))
import sys
items=d if isinstance(d,list) else d.get('datasets',d)
for x in (items if isinstance(items,list) else items.values()):
  if 'qfttdz0gh' in json.dumps(x): print(json.dumps(x,indent=1)[:3000])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/dryad.json'))
for x in d:
  if x.get('id')=='qfttdz0gh':
    print({k:v for k,v in x.items() if k not in ('files',)})
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    if x.get('id')=='qfttdz0gh':
       ^^^^^
AttributeError: 'str' object has no attribute 'get'
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/dryad.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else '')
it = d['datasets'] if isinstance(d,dict) and 'datasets' in d else d
for x in (it if isinstance(it,list) else []):
  if isinstance(x,dict) and x.get('id')=='qfttdz0gh':
    print({k:v for k,v in x.items() if k!='files'})
"
```

```
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/dryad.json'))
print(list(d))
for k,v in d.items():
  if isinstance(v,list):
    for x in v:
      if isinstance(x,dict) and x.get('id')=='qfttdz0gh':
        print({a:b for a,b in x.items() if a!='files'})
"
```

```
['schema_version', 'archive', 'generated', 'source', 'note', 'counts', 'targets']
{'id': 'qfttdz0gh', 'name': 'Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in adolescents and adults', 'url': 'https://datadryad.org/dataset/doi:10.5061/dryad.qfttdz0gh', 'doi': '10.5061/dryad.qfttdz0gh', 'published_version': '164296', 'version_number': 5, 'published': '2022-02-16', 'license': 'https://spdx.org/licenses/CC0-1.0.html', 'asset_count': 1, 'size_gb': 0.0022, 'data_standards': ['zip'], 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.7554/elife.66761', 'title': 'Slow oscillation–spindle coupling strength predicts real-life gross-motor learning in adolescents and adults', 'relation': 'primary_article', 'resource_type': 'JournalArticle', 'preprint': False}, {'doi': '10.1101/2021.01.21.427606', 'title': 'Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in adolescents and adults', 'relation': 'preprint', 'resource_type': 'Preprint', 'preprint': True}], 'catalystneuro': []}
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py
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

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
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
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print([k for k in s['properties']])"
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
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "dryad" claims/*.yaml | head -3; grep -L "^dataset:" claims/*.yaml | head -2 | xargs -I{} sh -c 'head -40 {}'
```

```
claims/allen-2026.yaml
claims/browe-2023.yaml
claims/brudner-2026.yaml
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
[... 63 more lines not kept]
```

**Agent**

I've read the paper, the Methods and Supplementary file 1. The paper's scripts are deposited inside the Dryad dataset itself, so I won't open them. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/hahn-2022.yaml",
 "content": "# Claims for Hahn, Bothe, Heib, Schabus, Helfrich & Hoedlmoser (2022), eLife 11:e66761,\n# \"Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in\n# adolescents and adults\", doi:10.7554/elife.66761, on Dryad doi:10.5061/dryad.qfttdz0gh.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record as served by Europe PMC (PMC8860438, open access JATS,\n# flattened to paper/10.7554-elife.66761.txt): main text, Materials and methods, the legends of\n# Figures 1 to 3 and of Figure 2-figure supplement 1 and Figure 3-figure supplements 1 to 4, and\n# Supplementary file 1 (elife-66761-supp1.docx, Tables 1 to 8, flattened into the same text). No\n# PDF was supplied, so the figures were not seen. The three display equations of \"Parameterizing\n# juggling performance\" (slope, intercept, task proficiency) were lost in extraction; the\n# sentences around them and the Figure 2C legend fix them as an ordinary least-squares line over\n# the blocks of a test, with task proficiency its value at x = 1.\n#\n# Code: the paper links no repository. Its Data availability says the \"preprocessed data and\n# scripts to replicate the main conclusions and figures\" are in the Dryad dataset itself. Readers\n# do not open the dataset's files, so these scripts were not read; no criterion below rests on\n# them. The author may read them and, where they settle a detail named open here, say so.\n# Software named (Key resources table, Data analyses): FieldTrip 20161016, EEGLAB 13_4_4b,\n# CircStat 2012 (circ_r), IRASA (Wen and Liu, 2016), Somnolyzer 24x7, MATLAB, RStudio.\n#\n# Data the paper used, as it reports them (Participants, Experimental design, PSG and sleep\n# staging). 28 adolescents (one of 29 excluded for prior juggling; 13.11 +- 0.79 years; 23 male)\n# and 41 young adults (22.24 +- 2.15 years; 25 male), none with juggling experience, split into a\n# sleep-first group (17 adolescents, 25 adults) and a wake-first group (11 adolescents, 16\n# adults). One hour of video-instructed juggling training, then three performance tests, each of\n# 3-min blocks (3 blocks for adolescents, 5 for adults; 9 and 15 blocks in all), separated by a\n# sleep and a wake retention interval in the order of the group. Two adolescents missed the third\n# test. Performance per block is the number of three-ball cascades (consecutive catches divided\n# by three). A psychomotor vigilance task (PVT, reaction time) before each test. PSG (F3, Fz, F4,\n# C3, Cz, C4, P3, Pz, P4, O1, O2, mastoids, EMG, EOG) in an adaptation night and in the learning\n# night of the sleep interval, for all except the adult wake-first group (so 28 adolescents and\n# 25 adults have sleep data); adolescents ambulatory at 512 Hz (Alphatrace), adults in the lab at\n# 500 Hz (Neuroscan); staged in 30-s epochs; re-referenced to the common average for analysis.\n# Coupling correlations use the sleep-first group only (17 adolescents and 25 adults). The\n# dataset is described as the behavioral and electrophysiological preprocessed data; which of\n# the measures below (block counts, PVT times, spectra, event counts, coupling strength per\n# electrode, both nights) it holds is for the author to find.\n#\n# Method fixed by the paper and used below.\n# - Learning curve: slope m of a least-squares line of cascades on block number within a\n#   performance test; task proficiency: the line's value at x = 1, the first block (Methods,\n#   Parameterizing juggling performance; Figure 2C legend). Change after the first retention\n#   interval is post minus pre (test 2 minus test 1).\n# - Spectra: EEG z-normalized in time, FFT with a Hanning window on 15 s of NREM2 and NREM3 in 1-s\n#   steps, 0.1 to 30 Hz; IRASA fractal component with resampling factors 1.1 to 1.9 in 0.05 steps,\n#   median over pairs; oscillatory residual is spectrum minus fractal. Individual SO peak (<2 Hz)\n#   and spindle peak (10 to 17 Hz) as the highest peak in range, per subject and electrode.\n# - Spindles: band-pass at the individual peak +-2 Hz, Hilbert amplitude, 200-ms moving average,\n#   above the 75th percentile for 0.5 to 3 s; epochs +-2.5 s around the positive spindle peak.\n#   SOs: high-pass 0.16 Hz, low-pass 2 Hz, zero crossings 0.8 to 2 s apart, amplitude above the\n#   75th percentile; epochs +-2.5 s around the negative peak. Events z-normalized in time. Only\n#   NREM3, and only spindles with an SO in a 2.5-s window.\n# - Coupling strength: 2 Hz low-pass of the z-normalized spindle epoch, Hilbert phase at the\n#   spindle peak, 1 minus circular variance (circ_r) over a subject's events, per electrode.\n# - Statistics (Statistical analyses): mixed ANOVAs; cluster-based permutation tests (Monte\n#   Carlo, cluster alpha 0.05, max size criterion, 1000 iterations, critical alpha 0.05\n#   two-sided), with the minimum number of neighbouring electrodes set to zero; Spearman\n#   correlations, cluster-corrected by turning rho into t-values (p < 0.05) and clustering in\n#   space; robust regression for trend lines; effect sizes partial eta squared, Cohen's d\n#   averaged over the cluster's data points, and mean rho over the cluster's electrodes.\n#\n# Open details, named again in the claims that rest on them.\n# - The sphericity correction behind the fractional degrees of freedom of the block ANOVAs is not\n#   named; readings Greenhouse-Geisser or Huynh-Feldt.\n# - The electrode neighbourhood used for clustering is not given; with the minimum number of\n#   neighbours at zero, readings (a) a 10-20 neighbour template such as FieldTrip's, (b) no\n#   neighbours, each electrode its own cluster (a max-statistic correction over 11 electrodes).\n#   The t-test of the cluster test is not named for group comparisons; independent-samples t is\n#   the reading the design allows.\n# - The filters (type, order) of the spindle band-pass and the 2 Hz low-pass are not given.\n# - \"Co-occurred in a 2.5-s time window (+-~2 SO cycles around the spindle peak)\" can be read as\n#   an SO trough within +-2.5 s or within +-1.25 s of the spindle peak.\n# - How outliers were removed (Figure 2-figure supplement 1D, Figure 3-figure supplement 2F, G)\n#   is not stated.\n# - The sleep architecture covariates of Figure 3-figure supplement 3 and the SO and spindle\n#   measures of Figure 3-figure supplement 4A are shown only in the figures.\nschema_version: 2\npaper: doi:10.7554/elife.66761\nclaims:\n- id: sample\n  statement: 28 adolescents and 41 adults entered the analyses; 17 adolescents and 25 adults were\n    in the sleep-first group and 11 adolescents and 16 adults in the wake-first group, and PSG was\n    recorded for all but the adult wake-first group.\n  source: Materials and methods, Participants, paragraph 1\n  quote: We randomly divided adolescents and adults into a sleep-first (adolescents ... N = 17 ...\n    adults ... N = 25 ... and a wake-first group (adolescents ... N = 11 ... adults ... N = 16\n  expected:\n  - quantity: adolescents analysed\n    value: 28\n    tolerance: 0\n  - quantity: adults analysed\n    value: 41\n    tolerance: 0\n  - quantity: adolescents, sleep-first\n    value: 17\n    tolerance: 0\n  - quantity: adults, sleep-first\n    value: 25\n    tolerance: 0\n  - quantity: adolescents, wake-first\n    value: 11\n    tolerance: 0\n  - quantity: adults, wake-first\n    value: 16\n    tolerance: 0\n  criterion: Counts of participants are exact, so the tolerance is zero. Reproduced when the\n    dataset's subjects, after the exclusion the paper names (one adolescent with prior juggling\n    experience), give these counts per age and condition group.\n- id: fig2a-adolescents-improve\n  statement: Adolescents improved their juggling performance over the nine blocks, with no\n    overall difference between the sleep-first and wake-first groups and no group by block\n    interaction.\n  source: Results, Behavioral results, paragraph 1; Figure 2A\n  quote: Adolescents improved their juggling performance over the course of all nine blocks\n    ... There was neither an overall difference in performance between the sleep-first and\n    wake-first groups ... nor did they differ over the course of the juggling blocks\n  statistics:\n  - about: block effect\n    test: mixed ANOVA\n    statistic: F(3.957, 94.962) = 6.948\n    p: 0.001\n    p_relation: \"<\"\n    n: 26 adolescents (the two who missed the third test are not in the degrees of freedom)\n  - about: group effect\n    test: mixed ANOVA\n    statistic: F(1, 24) = 1.002\n    p: 0.327\n  - about: group by block interaction\n    test: mixed ANOVA\n    statistic: F(3.957, 94.962) = 1.148\n    p: 0.339\n  expected:\n  - quantity: partial eta squared, block effect\n    value: 0.23\n    tolerance: 0.023\n  criterion: Mixed ANOVA (Methods, Statistical analyses) of cascades per block, between factor\n    condition group, repeated factor block (9 levels), adolescents with all nine blocks. The\n    sphericity correction is not named; readings Greenhouse-Geisser or Huynh-Feldt. Reproduced\n    when the block effect has p < 0.001 and, as claims of absence judged on the same ANOVA, the\n    group effect and the interaction have p >= 0.05. The F values and corrected degrees of freedom\n    are reported against the paper's.\n- id: fig2b-adults-improve\n  statement: Adults improved their juggling performance over the 15 blocks regardless of group,\n    with no overall difference between the sleep-first and wake-first groups.\n  source: Results, Behavioral results, paragraph 1; Figure 2B\n  quote: adults improved in performance across all 15 blocks ... regardless of group ... there was\n    no overall difference in performance between the sleep-first and wake-first groups in adults\n  statistics:\n  - about: block effect\n    test: mixed ANOVA\n    statistic: F(4.673, 182.241) = 11.967\n    p: 0.001\n    p_relation: \"<\"\n    n: 41 adults\n  - about: group by block interaction\n    test: mixed ANOVA\n    statistic: F(4.673, 182.241) = 0.529\n    p: 0.742\n  - about: group effect\n    test: mixed ANOVA\n    statistic: F(1, 39) = 1.398\n    p: 0.244\n  expected:\n  - quantity: partial eta squared, block effect\n    value: 0.24\n    tolerance: 0.024\n  criterion: As fig2a-adolescents-improve, for the 41 adults and 15 blocks. Reproduced when the\n    block effect has p < 0.001 and the group effect and interaction have p >= 0.05.\n- id: proficiency-matches-first-block\n  statement: The estimated task proficiency agrees closely with the observed performance in the\n    first block of a test (rho 0.98 for test 1 and 0.97 for test 2).\n  source: Results, Behavioral results, paragraph 2\n  quote: the estimated task proficiency was comparable to the observed values in the corresponding\n    first juggling block (performance test 1 ... rho s = 0.98, p < 0.001; performance test 2 ...\n    rho s = 0.97, p < 0.001\n  statistics:\n  - about: performance test 1\n    test: Spearman rank correlation\n    statistic: rho = 0.98\n    p: 0.001\n    p_relation: \"<\"\n  - about: performance test 2\n    test: Spearman rank correlation\n    statistic: rho = 0.97\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Spearman rho, test 1\n    value: 0.98\n    tolerance: 0.02\n  - quantity: Spearman rho, test 2\n    value: 0.97\n    tolerance: 0.03\n  criterion: Task proficiency as fixed in the opening comment, against the cascades of block 1 of\n    the same test, Spearman correlation. The tolerance is capped at the distance to 1, as rho\n    cannot exceed 1. The sample is not stated; readings (a) all 69 participants, (b) the 67 with\n    an ANOVA entry in Figure 2D and E. Reproduced when under one reading both rho are within\n    tolerance with p < 0.001.\n- id: fig2d-learning-curve-steeper-after-sleep\n  statement: Regardless of age, the juggling learning curve became steeper after a retention\n    interval of sleep than after one of wakefulness (performance test by condition group\n    interaction).\n  source: Results, Behavioral results, paragraph 2; Figure 2D; Supplementary file 1, Table 3\n  quote: showed a significant interaction between performance test and condition group ... This\n    result indicates that regardless of age, the juggling learning curve becomes steeper after\n    sleep than after wakefulness\n  statistics:\n  - test: mixed ANOVA, performance test by condition group interaction\n    statistic: F(1, 65) = 4.868\n    p: 0.031\n    n: 69 participants (28 adolescents, 41 adults)\n  expected:\n  - quantity: partial eta squared, interaction\n    value: 0.07\n    tolerance: 0.007\n  criterion: Mixed ANOVA (Methods, Statistical analyses) of the learning curve, between factors\n    condition group and age group, repeated factor performance test (pre and post the first\n    retention interval). Reproduced when the interaction has p < 0.05 and the sleep-first group's\n    post minus pre change in slope is larger than the wake-first group's.\n- id: fig2d-no-other-effects\n  statement: No other main effect or interaction of the learning-curve ANOVA was significant.\n  source: Results, Behavioral results, paragraph 2; Supplementary file 1, Table 3\n  quote: No other interactions or main effects were significant\n  statistics:\n  - about: performance test\n    test: mixed ANOVA\n    statistic: F(1, 65) = 1.812\n    p: 0.183\n  - about: condition group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 0.082\n    p: 0.775\n  - about: age group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 0.992\n    p: 0.323\n  - about: condition group by age group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 0.238\n    p: 0.627\n  - about: performance test by age group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 0.026\n    p: 0.873\n  - about: three-way interaction\n    test: mixed ANOVA\n    statistic: F(1, 65) = 0.093\n    p: 0.761\n  depends_on:\n  - fig2d-learning-curve-steeper-after-sleep\n  criterion: A claim of absence, judged on the ANOVA of fig2d-learning-curve-steeper-after-sleep.\n    Reproduced when all six other effects have p >= 0.05; not reproduced when any is below. The F\n    values are reported either way.\n- id: fig2e-proficiency-condition-by-age\n  statement: Task proficiency before and after the first retention interval showed a condition\n    group by age group interaction (adult sleep-first better than wake-first, adolescent\n    sleep-first worse), while the performance test by condition interaction was not significant.\n  source: Results, Behavioral results, paragraph 2; Figure 2E; Supplementary file 1, Table 4\n  quote: we found a significant interaction between condition and age group ... showing that the\n    adult sleep-first group had better overall task proficiency than the wake-first group, whereas\n    the adolescent sleep-first group was worse than the wake-first group. The interaction\n    (performance test × condition group) did not reach significance\n  statistics:\n  - about: condition group by age group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 5.210\n    p: 0.026\n  - about: performance test by condition group\n    test: mixed ANOVA\n    statistic: F(1, 65) = 1.882\n    p: 0.175\n  expected:\n  - quantity: partial eta squared, condition by age\n    value: 0.07\n    tolerance: 0.007\n  criterion: The same mixed ANOVA as fig2d-learning-curve-steeper-after-sleep, on task\n    proficiency. Reproduced when the condition by age interaction has p < 0.05 with the directions\n    stated (adult sleep-first mean over both tests above adult wake-first, adolescent sleep-first\n    below adolescent wake-first), and the performance test by condition interaction has p >= 0.05\n    (a claim of absence on the same test).\n- id: table5-morning-steeper-learning-curve\n  statement: Performance tests in the evening have flatter learning curves than those in the\n    morning, in a linear mixed model with age group and time of day as fixed effects and subjects\n    as random effects.\n  source: Results, Behavioral results, paragraph 3; Supplementary file 1, Table 5A\n  quote: performance tests in the morning might be characterized by a steeper learning curve than\n    the evening tests. We confirmed this observation using a linear mixed model\n  statistics:\n  - about: time of day (evening), learning curve, all performance tests\n    test: linear mixed model (fitlme, maximum likelihood)\n    statistic: Beta = -1.129, t(202) = -2.885\n    p: 0.004\n    ci:\n      level: 0.95\n      low: -1.901\n      high: -0.357\n    n: 69 subjects, all performance tests\n  - about: age group (adult), learning curve, all performance tests\n    test: linear mixed model\n    statistic: Beta = -0.991, t(202) = -2.043\n    p: 0.042\n    ci:\n      level: 0.95\n      low: -1.948\n      high: -0.035\n  expected:\n  - quantity: time of day (evening) coefficient on learning curve\n    value: -1.129\n    tolerance: 0.772\n  criterion: Model learning curve ~ age group + time of day + (1|subject) over all performance\n    tests, maximum likelihood, reference coding with adolescents and morning as reference\n    (Supplementary file 1, Table 5 note). The tolerance is half the width of the reported 95%\n    interval. Reproduced when the evening coefficient is negative with p < 0.05 and within\n    tolerance.\n- id: pvt-no-circadian-effect\n  statement: PVT reaction times showed no circadian effect, neither between the sleep-first and\n    wake-first groups before the tests around the first retention interval nor between evening\n    and morning tests.\n  source: Results, Behavioral results, paragraph 3; Figure 2-figure supplement 1C; Supplementary\n    file 1, Table 5E\n  quote: we did not find evidence for a circadian effect on sensitive psychomotor vigilance task\n    reaction times. Neither when comparing sleep-first and wake-first groups ... nor when\n    specifically probing evening and morning performance tests\n  statistics:\n  - about: group, PVT before tests pre and post the first retention interval\n    test: ANOVA\n    statistic: F(1,67) = 1.87\n    p: 0.18\n    n: 69 participants, adolescents and adults collapsed\n  - about: performance test\n    test: ANOVA\n    statistic: F(1,67) = 1.06\n    p: 0.31\n  - about: group by performance test\n    test: ANOVA\n    statistic: F(1,67) = 0.35\n    p: 0.55\n  - about: time of day (evening), PVT mean reaction time, all tests\n    test: linear mixed model\n    statistic: Beta = -1.107, t(202) = -0.238\n    p: 0.812\n  criterion: A claim of absence, judged on the paper's tests. (1) Mixed ANOVA of mean PVT\n    reaction time, between factor group, repeated factor test (before test 1 and test 2), all\n    69 participants. (2) Linear mixed model PVT ~ age group + time of day + (1|subject) over all\n    tests. Reproduced when the group, test and interaction effects of (1) and the time-of-day\n    effect of (2) all have p >= 0.05; not reproduced when any is below.\n- id: table6-time-of-day-and-sleep\n  statement: With time of day and sleep after learning as fixed effects, neither predicts the\n    learning curve, while task proficiency is better in evening tests and tends to benefit from\n    sleep after learning.\n  source: Results, Behavioral results, paragraph 3; Supplementary file 1, Table 6\n  quote: Results for learning curve were inconclusive for both fixed effects ... Task proficiency\n    was overall better in the evening performance tests ... and additionally trended to benefit\n    from sleep after learning\n  statistics:\n  - about: learning curve, time of day (evening)\n    test: linear mixed model\n    statistic: Beta = -1.008, t(202) = -1.625\n    p: 0.106\n    ci:\n      level: 0.95\n      low: -2.231\n      high: 0.215\n  - about: learning curve, sleep after learning\n    test: linear mixed model\n    statistic: Beta = 0.172, t(202) = 0.268\n    ci:\n      level: 0.95\n      low: -1.093\n      high: 1.437\n  - about: task proficiency, time of day (evening)\n    test: linear mixed model\n    statistic: Beta = 5.751, t(202) = 2.252\n    p: 0.011\n    ci:\n      level: 0.95\n      low: 1.310\n      high: 10.192\n  - about: task proficiency, sleep after learning\n    test: linear mixed model\n    statistic: Beta = 3.795, t(202) = 1.672\n    p: 0.096\n    ci:\n      level: 0.95\n      low: -0.680\n      high: 8.271\n  expected:\n  - quantity: time of day (evening) coefficient on task proficiency\n    value: 5.751\n    tolerance: 4.441\n  - quantity: sleep after learning coefficient on task proficiency\n    value: 3.795\n    tolerance: 4.476\n  criterion: Models y ~ time of day + sleep after learning + (1|subject) over all performance\n    tests, maximum likelihood, with sleep after learning coding test 2 of the sleep-first group\n    and test 3 of the wake-first group (Supplementary file 1, Table 6). Tolerances are half the\n    width of the reported 95% intervals. Reproduced when for task proficiency the evening\n    coefficient is positive with p < 0.05 and the sleep coefficient positive with p < 0.10, both\n    within tolerance, and for the learning curve neither effect has p < 0.05. The paper's p =\n    0.011 does not match its t(202) = 2.252 (two-sided p near 0.025); the p computed is reported\n    against both.\n- id: fig2f-proficiency-vs-learning-curve\n  statement: The change in task proficiency across the first retention interval correlates\n    strongly and negatively with the change in learning curve, and the relation persists after\n    outlier removal.\n  source: Results, Behavioral results, paragraph 4; Figure 2F; Figure 2-figure supplement 1D\n  quote: we confirmed a strong negative correlation between the change (postretention values −\n    preretention values) in task proficiency and the change in learning curve after the retention\n    interval ... rho s = −0.71, p < 0.001), which also remained strong after outlier removal\n  statistics:\n  - test: Spearman rank correlation\n    statistic: rho = -0.71\n    p: 0.001\n    p_relation: \"<\"\n    n: whole sample, adolescents and adults collapsed\n  expected:\n  - quantity: Spearman rho\n    value: -0.71\n    tolerance: 0.071\n  criterion: Changes are test 2 minus test 1 of slope and of task proficiency (opening comment).\n    The Results say \"after the retention interval\" (the first, for every participant); the legend\n    says \"overnight change\". Readings (a) the first retention interval for all 69 participants;\n    (b) the sleep interval of each participant (test 2 minus 1 for sleep-first, test 3 minus 2\n    for wake-first, among those with a third test). Reproduced when under one reading rho is\n    within tolerance with p < 0.001. The outlier rule of Figure 2-figure supplement 1D is not\n    stated; that panel is not tested beyond reporting rho after removing points beyond 3 scaled\n    median absolute deviations from the median, a standard choice named as an assumption.\n- id: fig3s1a-power-higher-adolescents\n  statement: NREM spectral power from 0.1 to 20 Hz was higher in adolescents than in adults, and\n    the offset of the fractal (1/f) component was higher in adolescents.\n  source: Results, Electrophysiological results, paragraph 1; Figure 3-figure supplement 1A\n  quote: Spectral power was elevated in adolescents as compared to adults across the whole tested\n    frequency range ... cluster test ... p < 0.001, d = 1.88) ... adolescents exhibited a higher\n    offset of fractal component on the y -axis than adults ... cluster test ... p < 0.001, d =\n    1.99\n  statistics:\n  - about: power spectrum at Cz\n    test: cluster-based permutation test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: cluster\n    n: 28 adolescents and 25 adults\n  - about: fractal component\n    test: cluster-based permutation test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: cluster\n  expected:\n  - quantity: Cohen's d, power cluster\n    value: 1.88\n    tolerance: 0.188\n  - quantity: Cohen's d, fractal cluster\n    value: 1.99\n    tolerance: 0.199\n  criterion: Spectra and IRASA as fixed in the opening comment, NREM2 and NREM3, at Cz, adolescents\n    (both groups) against adult sleep-first (Methods, Participants), cluster test over frequency\n    0.1 to 20 Hz with the settings of Statistical analyses. Reproduced when a cluster with\n    adolescents higher has p < 0.001 for each of power and fractal component; the d values are\n    compared with tolerance as secondary.\n- id: fig3a-topography\n  statement: Both age groups show the expected topography of the 1/f-corrected amplitudes, with\n    stronger frontal SO and pronounced centroparietal spindles.\n  source: Results, Electrophysiological results, paragraph 1; Figure 3A legend\n  quote: we observed the expected spatial amplitude topography with stronger frontal SO and\n    pronounced centroparietal spindles for both age groups\n  criterion: No test is reported. From the oscillatory residual, per subject and electrode, the\n    amplitude at the individual SO peak (<2 Hz) and spindle peak (10 to 17 Hz) (Methods,\n    Establishing sleep oscillations). Reproduced when, in each age group, the mean SO amplitude\n    over F3, Fz, F4 exceeds that over P3, Pz, P4 and O1, O2, and the mean spindle amplitude over\n    C3, Cz, C4, P3, Pz, P4 exceeds that over F3, Fz, F4 and O1, O2. The grouping of electrodes is\n    a reading of \"frontal\" and \"centroparietal\", the only one the 10-20 montage allows.\n- id: fig3s1b-spindle-frequency-faster-adults\n  statement: The individual spindle peak frequency is faster in adults than in adolescents at all\n    but the occipital electrodes, with high variability within both groups.\n  source: Results, Electrophysiological results, paragraph 2; Figure 3-figure supplement 1B\n  quote: we found the expected systematic spindle frequency increase in a frontoparietal cluster\n    from adolescence to adulthood ... cluster test ... p = 0.002, d = −0.87\n  statistics:\n  - test: cluster-based permutation test over electrodes\n    p: 0.002\n    corrected: cluster\n    n: 28 adolescents and 25 adults\n  expected:\n  - quantity: Cohen's d, cluster (adolescents minus adults)\n    value: -0.87\n    tolerance: 0.087\n  criterion: Spindle peak as the highest residual peak in 10 to 17 Hz per subject and electrode\n    (Methods). Cluster test over the 11 electrodes; the neighbourhood is open (opening comment).\n    Reproduced when a cluster with adults faster has p < 0.05 and includes the frontal, central\n    and parietal electrodes and neither O1 nor O2.\n- id: fig3s1c-cooccurrence\n  statement: SO-spindle co-occurrence is higher in NREM3 than in NREM2 and higher in adults than in\n    adolescents.\n  source: Figure 3-figure supplement 1C legend; Supplementary file 1, Table 2\n  quote: Event co-occurrence is higher in NREM3 ... as well as in adults\n  statistics:\n  - about: sleep stage\n    test: mixed ANOVA\n    statistic: F(1, 51) = 1209.09\n    p: 0.001\n    p_relation: \"<\"\n    n: 53 subjects (28 adolescents, 25 adults)\n  - about: age group\n    test: mixed ANOVA\n    statistic: F(1, 51) = 11.35\n    p: 0.001\n  expected:\n  - quantity: partial eta squared, sleep stage\n    value: 0.96\n    tolerance: 0.04\n  - quantity: partial eta squared, age group\n    value: 0.18\n    tolerance: 0.018\n  - quantity: NREM3 co-occurrence at C4, adolescents (percent)\n    value: 47.359\n    tolerance: 8.030\n  - quantity: NREM3 co-occurrence at C4, adults (percent)\n    value: 53.745\n    tolerance: 11.424\n  criterion: Co-occurrence rate per subject and stage as the share of spindles with an SO in the\n    2.5-s window (readings +-2.5 s or +-1.25 s, opening comment). ANOVA with between factor age\n    group and repeated factor stage. The electrode is not stated for the ANOVA; Table 2 gives C4.\n    Readings (a) C4, (b) the mean over electrodes. Tolerances on the percentages are the SDs of\n    Table 2; the eta squared for stage is capped at 1. Reproduced when under one reading both\n    effects have p <= 0.001 in the stated direction.\n- id: fig3b-spindle-locked-amplitude\n  statement: In z-normalized spindle-peak-locked averages, adolescents and adults do not differ in\n    amplitude around the spindle peak, but differ from -1.4 to -0.8 s and 0.4 to 1.5 s, which the\n    paper attributes to more precise coupling in adults.\n  source: Results, Electrophysiological results, paragraph 6; Figure 3B\n  quote: we found no amplitude differences around the spindle peak (point of SO-phase readout)\n    between adolescents and adults using cluster-based random permutation testing ... the\n    significant differences in amplitude from −1.4 to −0.8 s (p = 0.023, d = −0.73) and 0.4–1.5 s\n    (p < 0.001, d = 1.1\n  statistics:\n  - about: cluster -1.4 to -0.8 s\n    test: cluster-based permutation test over time\n    p: 0.023\n    corrected: cluster\n  - about: cluster 0.4 to 1.5 s\n    test: cluster-based permutation test over time\n    p: 0.001\n    p_relation: \"<\"\n    corrected: cluster\n  expected:\n  - quantity: Cohen's d, early cluster\n    value: -0.73\n    tolerance: 0.073\n  - quantity: Cohen's d, late cluster\n    value: 1.1\n    tolerance: 0.11\n  criterion: NREM3 co-occurring spindle epochs, z-normalized, averaged per subject, cluster test\n    over time between adolescents and adults. The electrode is not stated; Figure\n    3-figure supplement 1 uses Cz as representative and Figure 3C shows C4; readings Cz or C4.\n    Reproduced when under one reading no cluster covers the spindle peak (0 s) and clusters with\n    p < 0.05 fall within 0.2 s of the two reported windows with the reported signs of d.\n- id: fig3s1ef-so-modulates-spindles\n  statement: An SO component underlies the spindle-locked averages, and spindle-band power in\n    SO-trough-locked time-frequency maps falls at the down-state and rises at the up-state in both\n    age groups.\n  source: Results, Electrophysiological results, paragraphs 4 and 5; Figure 3-figure supplement 1E\n    and F\n  quote: spindle activity decreased during the negative peak of the SO (‘down-state’) but increased\n    during the positive peak (‘up-state’)\n  criterion: No test is reported. Time-frequency maps of NREM3 SO-trough-locked epochs (-2 to 2 s,\n    500-ms Hanning window in 50-ms steps, 5 to 30 Hz in 0.5 Hz steps, z-scored against a\n    bootstrapped -2 to -1.5 s baseline; Methods, Time-frequency analyses). Reproduced when, in\n    each age group, the mean z of 11 to 16 Hz at the trough (0 s) is lower than at the following\n    positive peak of the subject-averaged SO, and the 2 Hz low-pass of the spindle-locked average\n    shows an SO cycle around the spindle peak. The electrode is not named; readings Cz or C4.\n- id: fig3c-coupling-stronger-adults\n  statement: Adults have higher SO-spindle coupling strength than adolescents in a centroparietal\n    cluster (at C4, 0.133 against 0.071).\n  source: Results, Electrophysiological results, paragraph 6; Figure 3C; Supplementary file 1,\n    Table 2\n  quote: As expected, adults had a higher coupling strength in a centroparietal cluster than\n    adolescents ( Figure 3C ; cluster test ... p < 0.001, d = 0.88\n  statistics:\n  - about: cluster over electrodes\n    test: cluster-based permutation test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: cluster\n    n: 28 adolescents and 25 adults\n  - about: C4\n    test: independent t-test\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Cohen's d, cluster\n    value: 0.88\n    tolerance: 0.088\n  - quantity: coupling strength at C4, adolescents\n    value: 0.071\n    tolerance: 0.038\n  - quantity: coupling strength at C4, adults\n    value: 0.133\n    tolerance: 0.051\n  criterion: Coupling strength as fixed in the opening comment (NREM3, learning night). Cluster\n    test over the 11 electrodes, adolescents (both groups) against adult sleep-first;\n    neighbourhood open. Tolerances on the C4 means are the SDs of Table 2. Reproduced when a\n    cluster with adults higher has p < 0.001 and contains central and parietal electrodes, and\n    the C4 means are within tolerance.\n- id: fig3d-coupling-predicts-proficiency\n  statement: In the sleep-first group, higher coupling strength in the learning night correlates\n    with a larger overnight gain in task proficiency, in a central cluster.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 1; Figure 3D\n  quote: We identified a significant central cluster ( Figure 3D ; mean rho = 0.37, p = 0.017),\n    indicating that participants with a more consistent SO–spindle interplay have stronger\n    overnight improvements in task proficiency\n  statistics:\n  - test: cluster-corrected Spearman correlation\n    statistic: mean rho = 0.37\n    p: 0.017\n    corrected: cluster\n    n: 42 sleep-first participants (17 adolescents, 25 adults)\n  expected:\n  - quantity: mean rho over the cluster\n    value: 0.37\n    tolerance: 0.037\n  criterion: Sleep-first participants only (Methods, Participants); task proficiency post minus\n    pre the first retention interval; Spearman rho per electrode, turned into t-values, clustered\n    in space at p < 0.05 with 1000 permutations (Methods, Statistical analyses); neighbourhood\n    open. Reproduced when a positive cluster has p < 0.05, includes C4 and lies over central\n    electrodes, and its mean rho is within tolerance.\n- id: fig3e-coupling-predicts-flatter-curve\n  statement: In the sleep-first group, higher coupling strength at C4 correlates with a flatter\n    learning curve after sleep.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 2; Figure 3E\n  quote: we observed a significant cluster-corrected correlation at C4 ( Figure 3E ; rho s = −0.45,\n    p = 0.039, cluster-corrected), showing that participants with a more precise SO–spindle\n    coupling exhibit a flatter learning curve overnight\n  statistics:\n  - test: cluster-corrected Spearman correlation\n    statistic: rho = -0.45\n    p: 0.039\n    corrected: cluster\n    n: 42 sleep-first participants\n  expected:\n  - quantity: Spearman rho at C4\n    value: -0.45\n    tolerance: 0.045\n  criterion: As fig3d-coupling-predicts-proficiency, with the change in learning curve (post minus\n    pre). Reproduced when a negative cluster containing C4 has p < 0.05 and rho at C4 is within\n    tolerance.\n- id: fig3s2cd-effects-in-each-age-group\n  statement: Computed separately for adolescents and adults, coupling strength at C4 relates\n    positively to the overnight change in task proficiency and negatively to the change in\n    learning curve in each group.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 3; Figure\n    3-figure supplement 2C and D\n  quote: when computing the correlational analyses separately for adolescents and adults, we\n    identified highly similar effects at electrode C4 for task proficiency ... and learning curve\n    ... in each group\n  depends_on:\n  - fig3d-coupling-predicts-proficiency\n  - fig3e-coupling-predicts-flatter-curve\n  criterion: No values are printed; the legend says cluster-corrected correlations, with Spearman\n    at C4 uncorrected shown. Within the 17 sleep-first adolescents and the 25 adults separately,\n    Spearman rho at C4. \"Highly similar effects\" can be read as (a) the same sign as the pooled\n    effect (positive for proficiency, negative for learning curve) in both groups, or (b) that\n    and a cluster containing C4 at p < 0.05 in both. Reproduced under (b); partially reproduced\n    under (a) alone; not reproduced when a sign differs.\n- id: fig3s2e-nrem2-included\n  statement: The coupling-behavior correlations at C4 hold when coupled spindles in NREM2 are\n    included with those in NREM3.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 3; Figure\n    3-figure supplement 2E\n  quote: our results remained consistent when including coupled spindle events in NREM2\n  depends_on:\n  - fig3d-coupling-predicts-proficiency\n  - fig3e-coupling-predicts-flatter-curve\n  criterion: Coupling strength recomputed over co-occurring events of NREM2 and NREM3. Reproduced\n    when the cluster tests of fig3d and fig3e each give a cluster containing C4 at p < 0.05 with\n    the same signs.\n- id: fig3s2fg-outlier-removal\n  statement: After outlier removal, coupling strength still correlates with the overnight change\n    in task proficiency (central cluster, mean rho 0.35) and with the change in learning curve at\n    C4 (rho -0.44).\n  source: Figure 3-figure supplement 2F and G legends\n  quote: we found a significant central cluster (mean rho = 0.35, p = 0.029, cluster-corrected)\n    after outlier removal ... we found a significant correlation at C4 (rho = −0.44, p = 0.047,\n    cluster-corrected\n  statistics:\n  - about: task proficiency\n    test: cluster-corrected Spearman correlation\n    statistic: mean rho = 0.35\n    p: 0.029\n    corrected: cluster\n  - about: learning curve\n    test: cluster-corrected Spearman correlation\n    statistic: rho = -0.44\n    p: 0.047\n    corrected: cluster\n  expected:\n  - quantity: mean rho, task proficiency cluster\n    value: 0.35\n    tolerance: 0.035\n  - quantity: rho at C4, learning curve\n    value: -0.44\n    tolerance: 0.044\n  depends_on:\n  - fig3d-coupling-predicts-proficiency\n  - fig3e-coupling-predicts-flatter-curve\n  criterion: The paper does not say how outliers were found. Readings (a) points beyond 3 scaled\n    median absolute deviations from the median of either variable; (b) beyond 1.5 interquartile\n    ranges from the quartiles (boxplot rule); (c) beyond 3 SD from the mean. Reproduced when\n    under one reading both clusters have p < 0.05 with the stated signs and the rho values are\n    within tolerance. Each reading's number of removed subjects is reported.\n- id: partial-age-and-pvt\n  statement: The coupling-behavior correlations hold when age or the PVT reaction time before the\n    test after sleep is partialled out.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 4; Figure\n    3-figure supplement 3\n  quote: we used cluster-corrected partial correlations to confirm their independence of age\n    differences (task proficiency ... mean rho = 0.40, p = 0.017; learning curve ... rho s =\n    −0.47, p = 0.049) ... (task proficiency ... mean rho = 0.37, p = 0.025; learning curve ...\n    rho s = −0.49, p = 0.040\n  statistics:\n  - about: age partialled, task proficiency\n    test: cluster-corrected partial Spearman correlation\n    statistic: mean rho = 0.40\n    p: 0.017\n    corrected: cluster\n  - about: age partialled, learning curve\n    test: cluster-corrected partial Spearman correlation\n    statistic: rho = -0.47\n    p: 0.049\n    corrected: cluster\n  - about: PVT partialled, task proficiency\n    test: cluster-corrected partial Spearman correlation\n    statistic: mean rho = 0.37\n    p: 0.025\n    corrected: cluster\n  - about: PVT partialled, learning curve\n    test: cluster-corrected partial Spearman correlation\n    statistic: rho = -0.49\n    p: 0.040\n    corrected: cluster\n  expected:\n  - quantity: mean rho, age partialled, task proficiency\n    value: 0.40\n    tolerance: 0.04\n  - quantity: rho, age partialled, learning curve\n    value: -0.47\n    tolerance: 0.047\n  - quantity: mean rho, PVT partialled, task proficiency\n    value: 0.37\n    tolerance: 0.037\n  - quantity: rho, PVT partialled, learning curve\n    value: -0.49\n    tolerance: 0.049\n  depends_on:\n  - fig3d-coupling-predicts-proficiency\n  - fig3e-coupling-predicts-flatter-curve\n  criterion: Partial rank correlations (Methods, Statistical analyses), clustered as in fig3d.\n    Age in years as the covariate; PVT as the mean reaction time before the performance test\n    after sleep. Reproduced when all four clusters have p < 0.05 with the stated signs and the\n    rho values are within tolerance. The learning-curve rho is read at C4, as in Figure 3E.\n- id: fig3s3-s4a-other-covariates\n  statement: The coupling-behavior correlations remain stable when sleep architecture or SO and\n    spindle event measures are partialled out.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 4; Figure\n    3-figure supplement 3; Figure 3-figure supplement 4A\n  quote: Further, we also confirmed that our correlations are not influenced by individual\n    differences in SO and spindle event parameters\n  depends_on:\n  - fig3d-coupling-predicts-proficiency\n  - fig3e-coupling-predicts-flatter-curve\n  criterion: The covariates are shown only in the figures, which were not seen. The readings the\n    text allows are the measures of Supplementary file 1, Table 7, at C4: sleep architecture (time\n    in bed, total sleep time, sleep onset latency, sleep efficiency, minutes and percent of NREM1,\n    NREM2, NREM3, REM, wake after sleep onset) and event measures (SO number and density, spindle\n    number and density, co-occurrence number and percent). Each is partialled out in turn.\n    Reproduced when, for every covariate, the partial correlation keeps a cluster containing C4\n    at p < 0.05 with the original sign for both behavioral measures; partially reproduced when\n    this fails for at most two covariates.\n- id: fig3s4b-coupling-not-event-number\n  statement: Coupling strength from 200 resampled events correlates with the original estimate, so\n    coupling strength is not driven by spindle event number when at least 200 events are present.\n  source: Figure 3-figure supplement 4B legend\n  quote: Spearman correlation between resampled coupling strength ( N = 200, 100 iterations) and\n    original observation of coupling strength\n  criterion: No value is printed. Per subject at C4, coupling strength of 200 events drawn at\n    random, averaged over 100 draws, against the coupling strength of all events, Spearman across\n    subjects. Drawing with or without replacement is not stated; both are run. Reproduced when\n    rho > 0 with p < 0.05 under both.\n- id: fig3s2h-coupling-trait\n  statement: Coupling strength in the adaptation night correlates with that in the learning night\n    (mean rho 0.55 across channels).\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 5; Figure\n    3-figure supplement 2H\n  quote: coupling strength is highly correlated between the two measurements (mean rho across all\n    channels = 0.55\n  expected:\n  - quantity: mean Spearman rho over the 11 electrodes\n    value: 0.55\n    tolerance: 0.055\n  criterion: Spearman rho per electrode between the two nights' coupling strength, across all\n    subjects with both nights, averaged over electrodes. Reproduced when within tolerance.\n- id: fig3s2i-no-state-effect\n  statement: The change in coupling strength from adaptation to learning night does not correlate\n    with the overnight change in task proficiency or learning curve.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 5; Figure\n    3-figure supplement 2I\n  quote: We found no significant cluster-corrected correlations between coupling strength change\n    and task proficiency—as well as learning curve change\n  depends_on:\n  - fig3s2h-coupling-trait\n  criterion: A claim of absence on the paper's test, the cluster-corrected Spearman correlation of\n    fig3d, in the sleep-first group, of learning night minus adaptation night coupling strength\n    with each behavioral change. Reproduced when no cluster has p < 0.05 for either; not\n    reproduced when one does. The largest rho is reported either way.\n- id: fig3s2a-adolescent-wake-first-proficiency\n  statement: Adolescents of the wake-first group had higher task proficiency after the sleep\n    interval than those of the sleep-first group, reflecting their additional performance test.\n  source: Figure 3-figure supplement 2A legend\n  quote: Adolescents in the wake-first group had higher task proficiency given the additional\n    juggling performance test, which also reflects additional training\n  statistics:\n  - test: t-test\n    statistic: t(23) = -2.24\n    p: 0.034\n  criterion: Task proficiency of the test after sleep (test 2 for sleep-first, test 3 for\n    wake-first), two-sample t-test. The degrees of freedom (23) imply 25 adolescents, not the 28\n    or the 26 with a third test; the paper does not say who is left out. Readings (a) Student's t\n    on the 26 with a third test; (b) Welch's t on the same. Reproduced when under one reading the\n    wake-first mean is higher with p < 0.05.\n- id: fig3s2b-adolescent-groups-same-coupling\n  statement: Coupling strength did not differ between adolescents of the sleep-first and\n    wake-first groups.\n  source: Results, SO-spindle coupling tracks gross-motor learning, paragraph 1; Figure\n    3-figure supplement 2B; Supplementary file 1, Table 8\n  quote: we found no differences in electrophysiological parameters (i.e., coupling strength,\n    event detection) between the adolescents of the wake-first and sleep-first groups\n  statistics:\n  - about: coupling strength at C4\n    test: independent t-test\n    p: 0.515\n    n: 17 sleep-first and 11 wake-first adolescents\n  criterion: A claim of absence on the paper's tests. The cluster test over electrodes (legend of\n    Figure 3-figure supplement 2B) finds no cluster with p < 0.05, and the t-test at C4 has p >=\n    0.05. Reproduced when both hold; not reproduced when either finds a difference. Means at C4\n    (Table 8, 0.067 and 0.077) are reported.\n- id: table1-learning-night-architecture\n  statement: Compared with the adaptation night, the learning night had longer total sleep time,\n    higher sleep efficiency, less NREM1 and wake after sleep onset, and more REM.\n  source: Supplementary file 1, Table 1\n  inferred: Read from Supplementary file 1, Table 1 (paired t-tests, both age groups); no\n    sentence of the text states it.\n  expected:\n  - quantity: total sleep time, adaptation night (min)\n    value: 471.283\n    tolerance: 40.029\n  - quantity: total sleep time, learning night (min)\n    value: 483.915\n    tolerance: 29.737\n  - quantity: sleep efficiency, learning night (percent)\n    value: 95.524\n    tolerance: 2.802\n  criterion: Paired t-tests over subjects with both nights (Table 1). Tolerances are the SDs the\n    table gives. Reproduced when the learning night is higher in total sleep time (p <= 0.001),\n    sleep efficiency (p < 0.001) and REM minutes (p < 0.01), and lower in NREM1 minutes (p <\n    0.01) and wake after sleep onset (p < 0.001).\n- id: table2-age-architecture\n  statement: Adolescents had more NREM3 and less NREM1 and NREM2 than adults in the learning night,\n    and more detected SOs and spindles.\n  source: Supplementary file 1, Table 2\n  inferred: Read from Supplementary file 1, Table 2 (independent t-tests, learning night, C4 for\n    event measures); no sentence of the text states it.\n  expected:\n  - quantity: NREM3 percent, adolescents\n    value: 58.660\n    tolerance: 12.476\n  - quantity: NREM3 percent, adults\n    value: 28.444\n    tolerance: 9.230\n  - quantity: SO number at C4, adolescents\n    value: 3499.107\n    tolerance: 340.288\n  - quantity: SO number at C4, adults\n    value: 1855.280\n    tolerance: 632.753\n  - quantity: spindle number at C4, adolescents\n    value: 3506.571\n    tolerance: 742.618\n  - quantity: spindle number at C4, adults\n    value: 1439.080\n    tolerance: 580.892\n  criterion: Independent t-tests, 28 adolescents against 25 adults. Tolerances are the SDs the\n    table gives. Reproduced when NREM3 percent, SO number and spindle number are higher and NREM1\n    and NREM2 percent lower in adolescents, each with p < 0.001, and the means are within\n    tolerance.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/hahn-2022.yaml paper/10.7554-elife.66761.txt; grep -n "—\|rather" claims/hahn-2022.yaml; python - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/hahn-2022.yaml'))
print(len(d['claims']))
E
grep -nE "^\s*[a-z_]+: [^\"'].*: " claims/hahn-2022.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'E'
p='hahn-2022.yaml'; s=open(p).read()
s=s.replace("Table 7, at C4: sleep architecture (time","Table 7, at C4, namely sleep architecture (time")
s=s.replace("and task proficiency—as well as learning curve change","and task proficiency-as well as learning curve change")
open(p,'w').write(s)
E
cd .. && grep -nE ": [^\"'|>].*: " claims/hahn-2022.yaml | grep -v "^[0-9]*:#" ; python tools/claims_check.py claims/hahn-2022.yaml paper/10.7554-elife.66761.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/hahn-2022.yaml'))['claims']
print(sum('statistics' in c for c in d), sum('criterion' in c for c in d), sum('expected' in c for c in d), sum('inferred' in c for c in d))"; grep -c "—\|rather" claims/hahn-2022.yaml; git status --short
```

```
21 32 21 2
0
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
?? claims/hahn-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/hahn-2022.yaml`. The quote checker reports 32 claims, 30 quotes, 58 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC8860438, open access), including the main text, Methods, all figure legends with the figure supplements, and Supplementary file 1 (Tables 1 to 8). There was no PDF, so I saw no figures. The three equations for slope, intercept and task proficiency were lost when the text was extracted. The Figure 2C legend and the sentences around them fix what they compute: a least-squares line over the blocks of a test, with task proficiency as its value at the first block.

**Code:** the paper links no repository. It says its scripts are in the Dryad dataset itself, and I may not open the dataset's files, so I read no code. The author may read them and say which open details they settle.

**Claims:** 32 in total.
- **Quotes:** 30 have a quote. The other 2 are marked `inferred` because they come only from Supplementary Tables 1 and 2.
- **Statistics:** 21 claims carry the paper's statistics.
- **Expected values:** 21 claims have expected values. Where the paper gives a confidence interval or a standard deviation, that is the tolerance; otherwise it is 10%.
- **Criteria:** all 32 have one.
- **Coverage:** the claims cover the juggling ANOVAs and mixed models (Figure 2, Tables 3 to 6), the PVT checks, and the spectral, spindle-frequency, co-occurrence and coupling-strength comparisons between age groups (Figure 3 and its supplement 1). They also cover the coupling–behaviour correlations (Figure 3D, 3E) and their controls (per age group, NREM2 included, outlier removal, partial correlations, resampling, trait vs state).

**Details the paper leaves open, with the readings named:**
- **Sphericity correction** behind the fractional degrees of freedom: Greenhouse-Geisser or Huynh-Feldt.
- **Electrode neighbourhood for cluster tests:** a 10-20 neighbour template, or no neighbours (each electrode its own cluster).
- **Co-occurrence window:** an SO within ±2.5 s or ±1.25 s of the spindle peak.
- **Figure 2F sample:** the first retention interval for all 69 participants, or each participant's sleep interval.
- **Outlier rule:** 3 scaled median absolute deviations, 1.5 interquartile ranges, or 3 SD.
- **Electrode for Figure 3B, the time–frequency maps and the co-occurrence ANOVA:** Cz or C4, and C4 or the mean over electrodes for the ANOVA.
- **Sample for the proficiency vs first-block correlation:** all 69 participants, or the 67 in the ANOVAs.
- **Resampling in Figure 3–figure supplement 4B:** with or without replacement.
- **"Highly similar effects" in each age group:** the same sign only, or the same sign plus a significant cluster.
- **Covariates in Figure 3–figure supplements 3 and 4A:** read as the Table 7 measures, each partialled out in turn.
- **Filter types and orders** for the spindle band-pass and the 2 Hz low-pass are not given.

**Inconsistencies in the paper, noted in the claims:**
- Table 6 prints p = 0.011 for t(202) = 2.252, which gives a two-sided p near 0.025.
- The t(23) in Figure 3–figure supplement 2A implies 25 adolescents, and the paper does not say who was left out.

**Missing from the paper:** nothing that stops a claim. The figures themselves could not be seen. Three things a claim needed are not given:
- the covariates of Figure 3–figure supplement 3, shown only in the figure;
- the outlier rule;
- the scripts, which sit in the dataset.

## End of run

22 turns, 4 minutes, $1.76 at API prices, result: success.
