# gonzalez-2026 · claims-check · run 48161304700

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ claims/ | head -50; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 83,200p docs/protocol.md; ls paper/; wc -c paper/*; cat claims/gonzalez-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 110,200p docs/protocol.md; ls paper/; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/gonzalez-2026.yaml paper/10.1038-s41586-026-10481-z.txt; cat claims/gonzalez-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/gonzalez-2026.yaml"
}
```

```
1	# Claims for Gonzalez, Voroslakos et al. (2026), "Subspace communication in the
2	# hippocampal-retrosplenial axis", Nature, doi:10.1038/s41586-026-10481-z, on dandiset 001695.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the accepted author manuscript in PubMed Central (PMC13317024, JATS flattened to
7	# text): main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to
8	# 20, and the statement of data and code availability. In this text the main figure legends
9	# sit under "Supplementary Material". No PDF was supplied, so no figure image was read; the
10	# values plotted in the figures (p-values printed on panels, medians, dimensionality) are not
11	# available to this reader, and only the numbers the text prints are recorded. Supplementary
12	# Table 1 (maze shapes, rooms and runs per mouse) is not in the text; no claim rests on it.
13	#
14	# Code read: https://github.com/joaqgonzar/pCCA-Hippocampus, commit ff57929 (2026-05-11),
15	# linked under Code availability, and the package it installs, partial_CCA 0.1.0 (PyPI). The
16	# repository holds four notebooks: two that load this dandiset (local and streamed), one that
17	# runs pCCA on the Poisson simulation, and pCCA_example_CA1-CA3-RSC.ipynb, which runs pCCA on
18	# one novel-maze session (sub-M02), computes the angles between the CA1-CA3 and CA1-RSC
19	# subspaces and the correlation of CA1 weight magnitudes, and projects the maze subspaces onto
20	# the first post-maze NREM episode. The code for the other analyses (Gini, rotations within
[... 793 more lines not kept]
```

**Agent**

Checker passes (37 claims, 0 problems). Now reading the paper to check each claim.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt",
 "offset": 199,
 "limit": 245
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt",
 "offset": 199,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt",
 "offset": 289,
 "limit": 155
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the whole paper. Next I'll try to verify the code citations against the linked repository.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 60 git clone -q https://github.com/joaqgonzar/pCCA-Hippocampus 2>&1 | tail -2; cd pCCA-Hippocampus 2>/dev/null && git log -1 --format='%h %ad' && ls
```

```
ff57929 Mon May 11 18:46:53 2026 -0400
README.md
load_dataset.ipynb
load_dataset_dandi_colab.ipynb
pCCA_example_CA1-CA3-RSC.ipynb
pCCA_simulation.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/pCCA-Hippocampus && python - <<'EOF'
import json
nb=json.load(open('pCCA_example_CA1-CA3-RSC.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        print('----'); print(''.join(c['source']))
EOF
```

```
----
pip install partial_CCA
----
import os
import numpy as np
import pandas as pd
from pynwb import NWBHDF5IO
from matplotlib import pyplot as plt
from scipy import signal
from scipy import stats
import scipy

def get_spike_matrix(spike_times, start, stop, srate, srate_resample):
    num_units = spike_times.shape[0]
    
    # 1. Replicate your original 'time' calculation exactly
    # Original: time = (stop*srate)-(start*srate)
    total_high_res_samples = int((stop * srate) - (start * srate)) + 1
    new_bin = int(srate / srate_resample)
    
[... 340 more lines not kept]
```

**Agent**

Code matches the header (2.5 ms SD kernel, speed > 2.5 cm/s, conditioning, weight magnitude). Checking the partial_CCA package quickly.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 90 pip download -q --no-deps partial_CCA==0.1.0 -d pcca 2>&1 | tail -2; ls pcca; cd pcca && for f in *; do case $f in *.whl) python -m zipfile -e $f x;; *.tar.gz) tar xzf $f -C . ;; esac; done; find . -name "*.py" | xargs grep -n "1e-3\|roll\|randint\|percentile\|0.05\|n_surr\|range(" | head -40
```

```
partial_cca-0.1.0-py3-none-any.whl
./x/partial_CCA/functions.py:13:    def __init__(self, regularization=1e-3):
./x/partial_CCA/functions.py:88:        for i in range(self.weights_x_.shape[1]):
./x/partial_CCA/functions.py:104:            for i in range(proj_x.shape[0])
./x/partial_CCA/functions.py:107:    def surrogate_test(self, X, Y, Z = None, n_surrogates = 100):    
./x/partial_CCA/functions.py:114:        for surrogates in range(n_surrogates):
./x/partial_CCA/functions.py:115:            shift_val = np.random.randint(1, X.shape[0])
./x/partial_CCA/functions.py:116:            X_roll = np.roll(X,shift = shift_val,axis = 0) # circular shift
./x/partial_CCA/functions.py:119:                temp_model.fit(X_roll, Y, verbose = False)
./x/partial_CCA/functions.py:121:                temp_model.fit(X_roll, Y, Z)
./x/partial_CCA/functions.py:127:            p_value.append(np.sum(r_surr>comp)/n_surrogates)
Shell cwd was reset to
```

**Agent**

Package matches the header too. Checking the schema for statistics entries without a p-value.

**Agent calls Bash**

```bash
grep -n "statistic\|'p'\|\"p\"\|required\|allowed\|KEYS\|keys" tools/claims_check.py | head -60
```

```
92:        for s in c.get("statistics", []):
93:            for v in [s.get("p")] + ([s["ci"]["low"], s["ci"]["high"]] if "ci" in s else []):
101:          f"{values} statistical values, {problems} problems")
```

**Agent calls Bash**

```bash
sed -n 1,100p tools/claims_check.py; ls schemas 2>/dev/null; grep -rln "p_relation" --include=*.json --include=*.py . | head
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

[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s,indent=1)[:6000])"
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
import json;s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['\$defs']['statistic'],indent=1)); print(json.dumps(s['properties'].get('checks'),indent=1)[:2500])"
```

```
{
 "type": "object",
 "additionalProperties": false,
 "anyOf": [
  {
   "required": [
    "p"
   ]
  },
  {
   "required": [
    "ci"
   ]
  }
 ],
 "properties": {
  "about": {
   "description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
   "type": "string"
  },
[... 98 more lines not kept]
```

**Agent**

Schema requires a p in every statistics entry. Fig. 2c prints no p, so its statistics entry has to go. Applying the edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    n: 12 novel-maze Neuropixels 2.0 sessions\n  criterion: Novel-maze Neuropixels sessions. Gini coefficient",
 "new_string": "    n: Neuropixels 2.0 sessions, number not given\n  criterion: Novel-maze Neuropixels sessions (the Results say only \"Neuropixels 2.0\n    recordings\"; adding the 3 two-maze sessions, maze 1, is a variant). Gini coefficient"
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    a variant). Signed-rank tests CA1 against RSC and CA3 against RSC. Reproduced when CA1 >\n    RSC with p < 0.05; CA3 > RSC is reported.",
 "new_string": "    a variant). Signed-rank tests CA1 against RSC, CA3 against RSC and CA3 against CA1 (the\n    legend lists all three). Reproduced when CA1 > RSC with p < 0.05; the CA3 comparisons are\n    reported."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "  criterion: Novel-maze Neuropixels sessions, pCCA and CCA (same code with Z left out). (1) The\n    largest angle between CA1-CA3 and CA1-RSC from CCA is, like pCCA, closer to 90 than the\n    within angle (signed-rank p < 0.05);",
 "new_string": "  criterion: Novel-maze Neuropixels sessions, pCCA and CCA (same code with Z left out). (1) The\n    largest angle between CA1-CA3 and CA1-RSC from CCA (Extended Data Fig. 6d, which plots it\n    beside the pCCA angle and shows no within angle). What \"comparable\" is judged against is\n    open; readings (a) the CCA across angle exceeds the within angle of\n    fig1g-rotation-within-vs-across (signed-rank p < 0.05), (b) the CCA and pCCA across angles\n    per session, with their difference reported; (1) holds under (a), and (b) is reported;"
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    bins and plain U(-1, 1) initialisation are used as standard choices. Rotation is the\n    largest principal angle between the column spaces of the input kernel transposed and the\n    output kernel in the hidden space. Reproduced when (1) test loss is lower for learnable\n    than fixed input and output weights in a signed-rank test with p < 0.05 and (2) loss and\n    rotation are negatively correlated over training (Pearson, p < 0.05, in most sessions).",
 "new_string": "    bins and plain U(-1, 1) initialisation are used as standard choices. The rotation measure\n    is not defined in the paper or the code; the largest principal angle between the column\n    spaces of the input kernel transposed and the output kernel in the hidden space is used and\n    recorded as an assumption. The legend's correlation of loss and rotation names no\n    coefficient; Pearson over training epochs is a standard choice. Reproduced when (1) test\n    loss is lower for learnable than fixed input and output weights in a signed-rank test with\n    p < 0.05 and (2) loss and rotation are negatively correlated over training (p < 0.05, in\n    most sessions)."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    tolerance: 0.046\n  statistics:\n  - test: Pearson correlation\n    p: 0.05\n    p_relation: \"<\"\n    n: cells of CA1, CA3 and RSC pooled, 3 two-maze sessions\n  criterion:",
 "new_string": "    tolerance: 0.046\n  criterion:"
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    legend's. Pairs CA1-CA3, CA1-RSC and CA3-RSC, each tested. (1) Decrease; rank-sum,\n    different < same, p < 0.05. (2) Indistinguishable from MUA, a claim of absence whose test the\n    paper does not name; a signed-rank test of the six differences against zero (Methods,\n    paired data), with p >= 0.05 meaning not distinguishable. Reproduced when (1) and (2) hold\n    for CA1-CA3 and CA1-RSC; the effect sizes are reported.",
 "new_string": "    legend's. The legend does not name the pairs; its n = 6 means one value per pair and\n    projection, not pairs pooled. Pairs CA1-CA3, CA1-RSC and CA3-RSC (the three of Extended Data\n    Fig. 20a), each tested. (1) Decrease; rank-sum, different < same, p < 0.05. (2)\n    Indistinguishable from MUA, a claim of absence whose test the paper does not name; a\n    signed-rank test of the six differences against zero (Methods, paired data), with p >= 0.05\n    meaning not distinguishable. Reproduced when (1) and (2) hold for every pair; partially\n    reproduced when they hold for some; the effect sizes are reported."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "  criterion: Novel-maze sessions, significant dimensions of CA1-CA3, CA1-RSC and CA3-RSC.\n    (1) Projected",
 "new_string": "  criterion: Significant dimensions of CA1-CA3, CA1-RSC and CA3-RSC. Which sessions is open\n    (the legend's title names the two-maze experiments, the Methods do not say); readings (a)\n    novel-maze sessions, (b) two-maze sessions, each maze apart. (1) Projected"
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    (Methods, Variance explained by pCCA weights), per subspace and region; per session the\n    first dimension's variance minus the mean over the other significant dimensions.",
 "new_string": "    (Methods, Variance explained by pCCA weights), per subspace and region; per session the\n    first dimension's variance minus the mean over the remaining dimensions, read as (a) the\n    other significant dimensions, (b) all other dimensions (the legend says \"the remaining\n    subspaces\")."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    min_dist 0.1 are a standard choice and recorded as an assumption. Alignment; scipy\n    procrustes of each subset embedding to the full embedding, score 1 minus disparity. Structure\n    index (reference 105) for position and for trial number, with 10 bins and k = 15 neighbours,\n    standard choices. Signed-rank members against non-members over sessions. Reproduced when\n    members are higher on all three measures with p < 0.05 for at least one of the two subspaces.",
 "new_string": "    min_dist 0.1 are a standard choice and recorded as an assumption. Alignment; scipy\n    procrustes of each subset embedding to the full embedding (Methods); the score is not\n    defined, 1 minus disparity is a standard choice. Structure index (reference 105) for\n    position and for trial number, with 10 bins and k = 15 neighbours, standard choices.\n    Signed-rank members against non-members over sessions. Reproduced when members are higher\n    on all three measures with p < 0.05 for at least one of the two subspaces and higher in\n    alignment for both (Extended Data Fig. 20c reports alignment for CA1-CA3 and CA1-RSC)."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    Extended Data Fig. 12a legend), at the quartiles. Reproduced when members exceed\n    non-members in alignment and spatial structure index (signed-rank p < 0.05) at each\n    quantile tested.",
 "new_string": "    Extended Data Fig. 12a legend). The quantiles are not given; the quartiles are a standard\n    choice. Reproduced when members exceed non-members in alignment and in the spatial and\n    temporal structure indices (the statement's \"spatiotemporal structure\"; signed-rank p <\n    0.05) at each quantile tested."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    Methods' reading, contiguous blocks a variant. R^2 averaged",
 "new_string": "    Methods' reading, contiguous blocks a variant. How position enters the regression is not\n    given; readings (a) linearised position as one regressor, (b) one indicator per spatial bin\n    (2.5 cm, as in the place tuning curves). R^2 averaged"
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "  statement: Pre-maze correlations of the projected maze subspaces are low and not different from\n    zero, except CA1-RSC during ripples (one-sample t-tests; CA1-CA3 NREM t(9) = 0.58, P = 0.57;\n    CA1-RSC NREM t(11) = 1.95, P = 0.07; CA1-CA3 ripples t(9) = -4.56, P = 0.001; CA1-RSC ripples\n    t(11) = 2.54, P = 0.02).",
 "new_string": "  statement: Pre-maze correlations of the projected maze subspaces are low; the paper calls them\n    not different from zero except CA1-RSC during ripples, and prints one-sample t-tests against\n    zero of S(9) = 0.58, P = 0.57 (CA1-CA3 NREM), S(11) = 1.95, P = 0.07 (CA1-RSC NREM), S(9) =\n    -4.56, P = 0.001 (CA1-CA3 ripples) and S(11) = 2.54, P = 0.02 (CA1-RSC ripples), so the\n    CA1-CA3 ripple value is also significant, below zero."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    top and bottom quartiles. Reproduced when, under one reading, CA1-CA3 high events have\n    higher scores (KS p < 0.05 and signed-rank p < 0.05) and CA1-RSC high events have lower\n    scores (KS p < 0.05 or signed-rank p < 0.05).",
 "new_string": "    top and bottom quartiles. Reproduced when, under one reading, CA1-CA3 high events have\n    higher scores and CA1-RSC high events have lower scores, each with KS p < 0.05 and\n    signed-rank p < 0.05 (Figure 5d gives both tests for both pairs); partially reproduced when\n    one of the two tests holds for a pair."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    entire pre- and post-sleep sessions (Results), (b) their NREM only. Integrated over 0 to 30\n    ms and 0 to 50 ms, averaged per session; signed-rank post against pre. Reproduced when CA3\n    to CA1 rises and CA1 to RSC falls, each with p < 0.05, under a reading.",
 "new_string": "    entire pre- and post-sleep sessions (Results), (b) their NREM only. Integrated over 0 to 30\n    ms and 0 to 50 ms. Figure 5e pools all pairs across sessions and names no test; units of\n    the test (i) pairs pooled, signed-rank post against pre over pairs, (ii) averaged per\n    session, signed-rank over sessions (as in Figure 5f). Reproduced when CA3 to CA1 rises and\n    CA1 to RSC falls, each with p < 0.05, under a reading."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    40 ms bins (Methods, last paragraph of Partial canonical correlation analysis), smoothing as\n    in the opening comment.",
 "new_string": "    40 ms bins (Methods, last paragraph of Partial canonical correlation analysis). The\n    smoothing at 8 and 40 ms is not given; readings (a) the 2.5 ms SD kernel of the opening\n    comment (negligible at those bins), (b) the 10 ms SD of the Methods."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/gonzalez-2026.yaml",
 "old_string": "    magnitudes. Reproduced when deep > superficial with p < 0.05.",
 "new_string": "    magnitudes. Reproduced when deep > superficial with p < 0.05. The Extended Data Fig. 13\n    title says deep CA1 cells favour hippocampal but not visual subspaces; the same test on\n    CA1-V1 weights is reported."
}
```

```
The file claims/gonzalez-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now adding claims for two Results findings that have none (Extended Data Figs. 8c and 12), and the checks entry.

**Agent calls Bash**

```bash
cat >> claims/gonzalez-2026.yaml <<'EOF'
- id: ed12-subsampled-weights
  statement: Subsampling each cell's spikes to a population firing-rate quantile leaves the
    cells' subspace weight magnitudes similar, so membership is not a consequence of firing rate.
  source: Results, Subspace membership correlates with firing patterns and anatomical location,
    paragraph 3; Extended Data Figure 12
  quote: subsampling spikes related to different quantiles yielded similar subspace weight
    magnitudes
  criterion: Novel-maze sessions. Each cell's spikes randomly subsampled to the spike count at
    the i-th quantile of the population, cells below it kept whole (Extended Data Fig. 12a
    legend); the quantiles are not given, the quartiles are a standard choice. pCCA refitted;
    each cell's maximum absolute weight over all significant dimensions (legend, all subspaces)
    before and after, Pearson correlation over cells (Extended Data Fig. 12b). Whether cells are
    pooled or tested per session is not given; readings (a) pooled per region and subspace, (b)
    per session. Reproduced when every correlation is positive with p < 0.05 under (a), or in
    most sessions under (b).
- id: ed8c-two-maze-remapping
  statement: Place fields remap between the two mazes; population vector correlations between
    maze 1 and maze 2 tuning curves are compared with surrogates made by circularly shifting the
    maze 2 tuning curves.
  source: Results, Subspace rotations support context-dependent communication, paragraph 2;
    Extended Data Figure 8b,c
  quote: Despite the expected remapping between mazes
  criterion: Two-maze sessions, all analysed cells pooled. Tuning curves per maze; the bins are
    not given for this panel, readings (a) 50 bins, speed above 2.5 cm/s, both directions
    (Methods, Spatial information of pCCA weights), (b) 2.5 cm bins, speed above 5 cm/s, left
    and right runs apart (Methods, Place tuning curves). Population vector correlation per
    position bin between mazes, against 100 circular shifts of each cell's maze 2 tuning curve,
    rank-sum real against surrogate (legend). The text gives no direction or size; the claim is
    judged as remapping when the real correlations are low (median under 0.5, a threshold the
    paper does not give, recorded as an assumption), and the rank-sum result is reported either
    way.
checks:
- date: '2026-12-08'
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1f-gini-decrease, n said 12 novel-maze sessions; the Results say only Neuropixels 2.0 recordings, so the n now says the number is not given and the criterion adds the two-maze sessions as a variant.
  - ed5c-hippocampus-rotates-more, the legend lists CA3 against CA1 among its tests; added it to the comparisons reported.
  - ed6-cca-same-rotation, part (1) compared the CCA across angle with a within angle that Extended Data Fig. 6d does not show; it is now named as one reading of "comparable", with the CCA against pCCA angle reported as the other.
  - fig1i-rnn-rotation, the rotation measure and the Pearson coefficient were presented as the paper's; neither is defined in the paper or the code, so they are now named as an assumption and a standard choice.
  - fig2c-weights-across-mazes, removed the statistics entry with p < 0.05; the paper prints R = 0.46 and no p-value or test result for this panel.
  - fig2d-cross-maze-generalization, the criterion required only CA1-CA3 and CA1-RSC with no basis in the paper; the legend names no pairs, so all three pairs of Extended Data Fig. 20a are required, with partial reproduction when some hold.
  - ed9-weights-not-spatial, fixed the sessions as novel-maze though the legend title names the two-maze experiments; the session set is now named as open with both readings.
  - ed11a-first-dimension-variance, the legend compares the first dimension with "the remaining subspaces"; added the reading with all other dimensions beside the significant ones.
  - fig4c-members-preserve-manifold, named 1 minus Procrustes disparity as a standard choice (the Methods do not define the score), and required alignment to hold for both subspaces, as Extended Data Fig. 20c reports it for CA1-CA3 and CA1-RSC.
  - ed14c-subsampled-members, the statement says spatiotemporal structure but the criterion left out the temporal structure index; added it. Named the quartiles as a standard choice.
  - fig4e-peer-prediction, how position enters the regression is not given; named it as open with two readings.
  - fig5b-pre-sleep-near-zero, the statement printed the statistics as t(9) and t(11) where the paper prints S(9) and S(11), and asserted all but one value were not different from zero while listing P = 0.001 for CA1-CA3 ripples; the statement now gives the paper's notation and states the inconsistency.
  - fig5d-replay-and-subspace-correlation, the criterion accepted either test for CA1-RSC but both for CA1-CA3, with no basis in the paper; Figure 5d gives both tests for both pairs, so both are required, with partial reproduction when one holds.
  - fig5e-population-ccg, Figure 5e pools pairs across sessions and names no test; added pairs pooled as a reading beside per-session averages.
  - ed3b-weights-across-bins, the smoothing at 8 and 40 ms bins is not given; named it as open.
  - fig3d-visual-deep, the Extended Data Fig. 13 title says deep CA1 cells favour hippocampal but not visual subspaces; the CA1-V1 test is now reported.
  - Added ed12-subsampled-weights, a Results finding (Extended Data Fig. 12) with no claim.
  - Added ed8c-two-maze-remapping, the remapping between mazes stated in the Results (Extended Data Fig. 8b,c) with no claim.
  - Checked the header's code citations against pCCA-Hippocampus ff57929 and partial_CCA 0.1.0; kernel (250 samples, SD 2.5 ms), 0.8 ms bins, speed above 2.5 cm/s, conditioning, RSC cell rule, ridge 1e-3, 100 surrogates shifting X, QR then subspace_angles and np.abs(np.max(w)) all match.
  - Open, several claims record p < 0.05 where the paper says only "significant" (P < 0.05 being its stated threshold); kept as the bound the paper implies.
  - Open, ed8de-rates-and-information-stable and ed8c-two-maze-remapping rest on thresholds the paper does not give (10% MI change, median PV correlation 0.5), recorded as assumptions; the paper gives no test for either.
  - Open, ed10d-odor-specificity has no definition of its index in the paper or code and may be blocked as methods underspecified.
  - Open, the 13 sessions from 6 mice of Figure 1g do not match the 15 sessions described; the rule is not stated.
EOF
python tools/claims_check.py claims/gonzalez-2026.yaml paper/10.1038-s41586-026-10481-z.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/gonzalez-2026.yaml; grep -nE "^\s+[^#].*[^\"']: " claims/gonzalez-2026.yaml | grep -vE "^\s*[0-9]+:\s*-?\s*[a-z_]+: " | head; git diff --stat
```

```
claims/gonzalez-2026.yaml | 166 ++++++++++++++++++++++++++++++++++------------
 1 file changed, 123 insertions(+), 43 deletions(-)
```

**Agent**

The claims file for `gonzalez-2026` is fit for an attempt. I set `ready: true` in the new check entry; nothing is committed or pushed.

**Checker:** at the start it gave `37 claims, 37 quotes, 22 statistical values, 0 problems`. After my edits it gives `claims/gonzalez-2026.yaml: 39 claims, 39 quotes, 21 statistical values, 0 problems`.

I compared the file's code citations with the paper's repository (pCCA-Hippocampus, commit ff57929) and the package it installs (partial_CCA 0.1.0). They match: bin width, smoothing kernel, speed cut, which region is conditioned on, the RSC cell rule, ridge, surrogate test, angle computation and the weight-magnitude formula.

**Changes, by claim:**
- **fig1f-gini-decrease:** the sample size said 12 novel-maze sessions, but the Results say only "Neuropixels 2.0 recordings". It now says the number is not given, with the two-maze sessions added as a variant.
- **ed5c-hippocampus-rotates-more:** added the CA3 against CA1 test, which the legend lists.
- **ed6-cca-same-rotation:** the panel does not show the within-subspace angle that part (1) compared against. "Comparable" is now named as open, with two readings.
- **fig1i-rnn-rotation:** the rotation measure and the Pearson coefficient were presented as the paper's. Neither the paper nor the code defines them, so they are now marked as an assumption and a standard choice.
- **fig2c-weights-across-mazes:** removed the p < 0.05 entry. The paper prints only R = 0.46 for this panel.
- **fig2d-cross-maze-generalization:** the criterion required only two of the three region pairs, with no basis in the paper. It now requires all three, with partial reproduction when some hold.
- **ed9-weights-not-spatial:** which sessions to use is now open. The legend title names the two-maze experiments; the file had fixed novel-maze sessions.
- **ed11a-first-dimension-variance:** added the reading "all other dimensions" from the legend's "remaining subspaces".
- **fig4c-members-preserve-manifold:** the alignment score is now named as a standard choice. Alignment must hold for both subspaces, as Extended Data Fig. 20c reports.
- **ed14c-subsampled-members:** added the temporal structure index, since the statement says "spatiotemporal". The quartiles are named as a standard choice.
- **fig4e-peer-prediction:** how position enters the regression is now open, with two readings.
- **fig5b-pre-sleep-near-zero:** the statement used t(9) where the paper prints S(9). It also called the values not different from zero while listing P = 0.001. It now uses the paper's notation and states the inconsistency.
- **fig5d-replay-and-subspace-correlation:** the CA1-RSC pair could pass on either test while CA1-CA3 needed both, with no basis in the paper. Both tests are now required for both pairs.
- **fig5e-population-ccg:** added "all pairs pooled" as a reading, since the panel pools pairs across sessions and names no test.
- **ed3b-weights-across-bins:** the smoothing at the 8 and 40 ms bins is now named as open.
- **fig3d-visual-deep:** the Extended Data Fig. 13 title says deep CA1 cells favour hippocampal but not visual subspaces, so the same test on the CA1-V1 subspace is now reported.
- **New claims:** `ed12-subsampled-weights` (Extended Data Fig. 12) and `ed8c-two-maze-remapping` (Extended Data Fig. 8b,c). Both are findings stated in the Results that had no claim.

**Still open (recorded in the check entry):**
- Several claims record p < 0.05 where the paper says only "significant". I kept these as the bound its stated threshold implies.
- Two claims rest on thresholds the paper does not give, recorded as assumptions: a 10% change in information for `ed8de-rates-and-information-stable`, and a median correlation of 0.5 for `ed8c-two-maze-remapping`.
- `ed10d-odor-specificity` uses an index that neither the paper nor the code defines. The author may block it as methods underspecified.
- Figure 1g's "13 sessions from 6 mice" does not match the 15 sessions the paper describes, and no rule explains the difference.

## End of run

35 turns, 4 minutes, $1.82 at API prices, result: success.
