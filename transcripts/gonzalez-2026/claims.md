# gonzalez-2026 · claims · run 48158556418

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; ls papers/datasets/ | grep gonz; cat papers/datasets/gonzalez-2026.yaml
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 141 more lines not kept]
```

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
 "offset": 198
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt",
 "offset": 198,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10481-z.txt",
 "offset": 318
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper text is complete: main text, Methods and Extended Data legends. Next I'll read the linked code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/joaqgonzar/pCCA-Hippocampus && cd pCCA-Hippocampus && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -50
```

```
ff579297beb12a3bbe86dde12b7dc39857315d54 Mon May 11 18:46:53 2026 -0400
./pCCA_simulation.ipynb
./load_dataset.ipynb
./pCCA_example_CA1-CA3-RSC.ipynb
./README.md
./load_dataset_dandi_colab.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/pCCA-Hippocampus && cat README.md && python3 - <<'EOF'
import json
for f in ['pCCA_example_CA1-CA3-RSC.ipynb','load_dataset.ipynb','load_dataset_dandi_colab.ipynb']:
    nb=json.load(open(f))
    print('=====',f)
    for c in nb['cells']:
        src=''.join(c['source'])
        print('---',c['cell_type']); print(src[:3000])
EOF
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6bb78f8f-93da-44f1-bf2f-565a06b7b16e/tool-results/b2x6odpof.txt

Preview (first 2KB):
# pCCA-Hippocampus
Codes and Examples to apply partial canonical correlation analysis (pCCA) on neuronal population recordings. 
Papers applying this code: (doi:10.1038/s41586-026-10481-z).

Examples \& Tutorials:

Four  notebooks are provided showing: 
1) How to load data from the hippocampal-neocortical DANDI set on a local machine;
2) How to load data from the hippocampal-neocortical DANDI set on a colab notebook straight from DANDI server;
3) How to run pCCA on a simple Poisson spiking network (colab notebook);
4) how to run pCCA on real spiking data collected from CA3-CA1-RSC areas during novel maze learning on mice (jupyter notebook to be run locally).
   
All recordings can be downloaded from: 
https://dandiarchive.org/dandiset/001695

Installation
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6bb78f8f-93da-44f1-bf2f-565a06b7b16e/tool-results/b2x6odpof.txt",
 "offset": 50
}
```

```
50	New York University
51	===== pCCA_example_CA1-CA3-RSC.ipynb
52	--- markdown
53	### Install partial_CCA if not done before
54	--- code
55	pip install partial_CCA
56	--- markdown
57	## Load necessary libraries and define some helpful functions
58	--- code
59	import os
60	import numpy as np
61	import pandas as pd
62	from pynwb import NWBHDF5IO
63	from matplotlib import pyplot as plt
64	from scipy import signal
65	from scipy import stats
66	import scipy
67	
68	def get_spike_matrix(spike_times, start, stop, srate, srate_resample):
69	    num_units = spike_times.shape[0]
[... 1003 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && pip download partial_CCA --no-deps -q -d pcca_pkg 2>&1 | tail -3; ls pcca_pkg
```

```
partial_cca-0.1.0-py3-none-any.whl
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/pcca_pkg && python3 -m zipfile -e partial_cca-0.1.0-py3-none-any.whl x && find x -name "*.py" | xargs cat
```

```
# mypackage/__init__.py
from .functions import PartialCCA

__all__ = ["PartialCCA"]import matplotlib.pyplot as plt
import numpy as np
import scipy.io
from matplotlib import gridspec
from scipy.stats import pearsonr
from sklearn.base import BaseEstimator, TransformerMixin
from scipy import stats

class PartialCCA(BaseEstimator, TransformerMixin):

    # Joaquin Gonzalez, Buzsaki lab, Chen Lab.
    
    def __init__(self, regularization=1e-3):
        self.regularization = regularization

    def fit(self, X, Y, Z = None, verbose=True):

[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001695/versions/draft/info/ | python3 -c "import json,sys; d=json.load(sys.stdin); m=d['metadata']; print(m['name']); print(m.get('description')); print(m.get('assetsSummary',{}).get('numberOfSubjects'), m.get('assetsSummary',{}).get('numberOfFiles'))"
```

Result: the fetched text is not kept.

**Agent**

Code read (repo at commit ff57929, plus the `partial_CCA` 0.1.0 package it installs). Now checking the file format details before writing.

**Agent calls Bash**

```bash
head -60 claims/thompson-2026.yaml; grep -n "def \|required\|allowed\|KEYS\|keys" tools/claims_check.py | head -40
```

```
# Claims for Thompson & Gold (2026), "Limitations of pupil diameter as a proxy for modes of
# locus coeruleus activity", on dandiset 002034.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the eLife Reviewed Preprint, version 1 (2 October 2026, not revised), full text as
# served by the publisher's HTML: main text, figure legends, Materials and Methods, and the
# legends of Supplemental Figures 1 and 2 (the only supplement; it holds figures, no tables). No
# PDF was supplied and no figure image was read.
#
# Code read: https://github.com/lwthompson2/Thompson2026_LCPupilAnalysis, commit cf3c0b7
# (2026-10-19), linked under Data availability. MATLAB. It rebuilds the trial tables from the
# NWB files of this dandiset (Code/helpers/build_tables_from_nwb.m), restricts them to the
# manuscript's sessions and units (Code/include_lists/*.csv, apply_manuscript_filter.m),
# computes drift residuals and per-unit statistics (prepare_figure_analysis_tables.m), draws
# Figure 2 and the supplements (PaperFigures/), and prints the statistics
# (compute_manuscript_stats.m). Its README names dandiset 002034 version 0.261019.2146. The
# repository also holds Code/Results/manuscript_stats_nwb.txt, the printed output of that code
# on the dandiset. Some of its values differ from the paper's (for example Figure 2 row 1, Oz
# p = 0.000521 against the paper's 8.6e-4; row 6, Ci p = 0.0105 against 0.008; 50 Ci sessions
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,140p tools/claims_check.py; grep -n "kind:\|data: \|inferred:" claims/thompson-2026.yaml | head -20; grep -rh "^  kind:\|^  data:" claims/*.yaml | sort | uniq -c
```

```
return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
        if m == "1":
            out.add(f"10{e}")
    if 0 < abs(v) < 0.001:
        plain = f"{v:.12f}".rstrip("0")
        out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas 2>/dev/null || grep -rn "def schema" tools/*.py | head; f=$(ls schemas/claims* 2>/dev/null | head -1); [ -n "$f" ] && cat $f | head -200
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,330p schemas/claims.schema.json
```

```
"then": {
              "required": [
                "where"
              ]
            }
          }
        ]
      }
    },
    "checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
[... 111 more lines not kept]
```

**Agent**

I have the paper, code and dataset description. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/gonzalez-2026.yaml",
 "content": "# Claims for Gonzalez, Voroslakos et al. (2026), \"Subspace communication in the\n# hippocampal-retrosplenial axis\", Nature, doi:10.1038/s41586-026-10481-z, on dandiset 001695.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the accepted author manuscript in PubMed Central (PMC13317024, JATS flattened to\n# text): main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to\n# 20, and the statement of data and code availability. In this text the main figure legends\n# sit under \"Supplementary Material\". No PDF was supplied, so no figure image was read; the\n# values plotted in the figures (p-values printed on panels, medians, dimensionality) are not\n# available to this reader, and only the numbers the text prints are recorded. Supplementary\n# Table 1 (maze shapes, rooms and runs per mouse) is not in the text; no claim rests on it.\n#\n# Code read: https://github.com/joaqgonzar/pCCA-Hippocampus, commit ff57929 (2026-05-11),\n# linked under Code availability, and the package it installs, partial_CCA 0.1.0 (PyPI). The\n# repository holds four notebooks: two that load this dandiset (local and streamed), one that\n# runs pCCA on the Poisson simulation, and pCCA_example_CA1-CA3-RSC.ipynb, which runs pCCA on\n# one novel-maze session (sub-M02), computes the angles between the CA1-CA3 and CA1-RSC\n# subspaces and the correlation of CA1 weight magnitudes, and projects the maze subspaces onto\n# the first post-maze NREM episode. The code for the other analyses (Gini, rotations within\n# subspaces, RNN, UMAP, structure index, peer prediction, replay, cross-correlograms, odor and\n# Allen analyses) is not in the repository. What the code fixes is cited below as \"code\".\n#\n# Dataset: \"High-density extracellular recordings (Neuropixels/SiNAPS) of Hippocampal-Cortical\n# dynamics during spatial behavior\": Neuropixels 2.0 sessions (CA3, CA1, RSC) with pre-rest,\n# novel maze or two-maze navigation and post-rest; a subset with head-fixed odor stimulation;\n# head-fixed SiNAPS sessions (DG, CA3, CA2, CA1). Sorted units, LFP from ripple-detection\n# channels, position, speed, sleep states and ripple times. The Allen Institute data of\n# Figure 3d and Extended Data Figure 13 are not in it.\n#\n# Data the paper used.\n# - SiNAPS: 1024-channel probe, head-fixed on a treadmill, spontaneous activity, 3 sessions\n#   from 2 mice, about 2 h each; DG, CA3, CA2, CA1. Pyramidal cells used: 191 CA1, 42 CA2,\n#   41 CA3, 56 DG.\n# - Neuropixels 2.0, freely moving, 4 mice, 12 novel-maze sessions (3 per mouse): home-cage\n#   pre-sleep (about 2 h), novel linear maze with water at both ends (30 to 60 min), home-cage\n#   post-sleep. Pyramidal cells used: 1171 CA1, 676 CA3, 708 RSC (layers 5/6).\n# - Neuropixels 2.0 two-maze sessions: 3 mice, 3 sessions; pre-sleep, maze 1 (30 trials, X and\n#   O cue enclosure), under 5 min in the home cage, maze 2 in a changed context, post-sleep.\n#   Pyramidal cells used: 272 CA1, 74 CA3, 119 RSC.\n# - Neuropixels 2.0 head-fixed odor sessions (monomolecular odorants, exhalation-triggered,\n#   aligned to the first inhalation), in animals also run in the maze (Extended Data Fig. 10a).\n#   Number of sessions not given.\n# - Allen Brain Observatory Neuropixels Visual Coding, functional connectivity sessions\n#   (natural movie, 60 repeats); CA1, CA3, V1. Public, outside this dataset.\n# - Measured: spike times of sorted units with cell class (pyramidal, narrow and wide\n#   interneuron; RSC pyramidal and narrow), soma position along the shank, position (25 Hz) and\n#   speed, sleep states (WAKE, NREM, REM), ripple times, CA1 LFP.\n# - The Poisson network simulation (Extended Data Fig. 4) validates the method; it uses no\n#   recorded data and has no claim here.\n#\n# Method fixed here for every claim unless the claim says otherwise.\n# - Cells (Methods, Preprocessing; code): putative pyramidal cells only. In RSC the code keeps\n#   every unit that is not a narrow interneuron.\n# - Spike trains (code; Results, Identifying input and output hippocampal subspaces, para 2):\n#   counts in 0.8 ms bins (1250 Hz), convolved with a Gaussian window of 200 ms (250 samples)\n#   with 2.5 ms standard deviation, scaled to rate, cells with zero variance dropped, z-scored\n#   per cell. The Methods (Preprocessing single unit spiking) give a 10 ms standard deviation\n#   instead; the Results and the code agree on 2.5 ms, so 2.5 ms is the main reading and 10 ms\n#   a variant. The paper states its major results hold at 0.8, 8 and 40 ms bins (Extended Data\n#   Fig. 20).\n# - Maze epoch (code): the span of the position timestamps of the maze, time bins with speed\n#   above 2.5 cm/s only (speed repeated from 25 Hz to 1250 Hz). The Methods do not say which\n#   maze bins enter pCCA; the code settles it.\n# - pCCA (Methods, Partial canonical correlation analysis; partial_CCA 0.1.0): X and Y are\n#   regressed on Z by least squares (pseudo-inverse), covariances of the residuals with a ridge\n#   of 1e-3 on the diagonal, eigenvectors of Sxx^-1 Sxy Syy^-1 Syx give the X weights (unit\n#   norm), Y weights from Syy^-1 Syx Wx (unit norm), dimensions ordered by canonical\n#   correlation. In the Neuropixels data the conditioning set Z is the third region (code:\n#   CA1-CA3 conditioned on RSC, CA1-RSC on CA3; CA3-RSC conditioned on CA1 by the same rule).\n#   For SiNAPS, with four regions, the paper says only that other recorded populations are\n#   removed; readings (a) Z is all other recorded regions together, (b) Z is one other region.\n#   Reading (a) follows \"the influence of other recorded populations\" and is the main one.\n# - Significant dimensions (Methods, Surrogate analysis; partial_CCA surrogate_test): 100\n#   surrogates, each circularly shifting the first population (X, CA1 when CA1 is in the\n#   pair) by a random number of bins, refitting pCCA and keeping its first canonical\n#   correlation; a dimension is significant when fewer than 5% of surrogate values exceed its\n#   correlation.\n# - Best subspace (Figure 3a legend; Results, Sleep replay, para 1): the first pCCA dimension.\n# - Weight magnitude of a cell (Figure 1e legend): its largest absolute weight over the\n#   significant dimensions. The code takes the absolute value of the largest signed weight\n#   (np.abs(np.max(w, axis=1))); that is a variant.\n# - Members and non-members (Results, Subspace membership, para 1; Figure 3a legend): cells\n#   with absolute weight above the 75th percentile and below the 25th percentile of their\n#   region's weights in that subspace, first dimension unless the claim says all significant\n#   dimensions. Percentiles are taken per session and region (the paper computes subspaces per\n#   session); pooling across sessions before the cut is a variant.\n# - Principal angles (Methods, Rotation between subspaces; code): weight columns of the\n#   significant dimensions normalised, orthonormalised by QR, scipy.linalg.subspace_angles;\n#   the largest angle unless the claim says the smallest.\n# - Sleep (Results, Sleep replay; code): pre- and post-maze NREM are the NREM intervals of the\n#   sleep state table before the maze start and after the maze end; ripples are the ripple\n#   intervals within them. Projections W'X use activity z-scored within the sleep epoch, as in\n#   the code, and the subspace correlation is the Pearson correlation of the two projections.\n#   The code's demonstration uses only the first post-maze NREM episode; all NREM bins of the\n#   epoch concatenated is the main reading, as the Results speak of NREM sleep as a whole.\n# - Statistics (Methods, Statistics): Wilcoxon signed-rank for paired data, rank-sum for\n#   unpaired, Kolmogorov-Smirnov for distributions, Page's L for trends, P < 0.05. Where a\n#   legend gives no test, the claim uses the one the Statistics section assigns to the design.\n#\n# Inconsistencies in the text, recorded where a claim uses them: the burst ISI is 6 ms in the\n# Results and 9 ms in the Methods; the RNN is trained 500 epochs (Methods) or 200 steps (Figure\n# 1i legend); Figure 1g pools 13 sessions from 6 mice though 3 SiNAPS and 12 novel-maze\n# sessions are described; the one-sample t-test for CA1-CA3 during pre-maze ripples (P = 0.001)\n# is significant though the sentence before it calls the pre-maze values not different from\n# zero except CA1-RSC during ripples; Figure 3a and 5b legends cite Extended Data Figs. 7 and 12\n# for analyses that are in Extended Data Figs. 11 and 17.\nschema_version: 2\npaper: doi:10.1038/s41586-026-10481-z\nclaims:\n- id: methods-cell-counts\n  statement: The subspace analyses used 1171 CA1, 676 CA3 and 708 RSC pyramidal cells in the\n    12 novel-maze Neuropixels 2.0 sessions (97.6, 56.3 and 59 per session); 272 CA1, 74 CA3\n    and 119 RSC in the 3 two-maze sessions; and 191 CA1, 42 CA2, 41 CA3 and 56 DG in the 3\n    SiNAPS sessions.\n  source: Methods, Preprocessing single unit spiking, paragraph 2\n  quote: For Neuropixels 2.0 recordings on novel maze sessions we employed a total of 1171 CA1\n    pyramidal cells (97.6 ± 12.3 cells per session), 676 CA3 pyramidal cells (56.3 ± 12.7 cells\n    per session), and 708 RSC pyramidal cells (59 ± 8.4 cells per session).\n  expected:\n  - quantity: CA1 pyramidal cells, novel maze, all sessions\n    value: 1171\n    tolerance: 117\n  - quantity: CA3 pyramidal cells, novel maze, all sessions\n    value: 676\n    tolerance: 68\n  - quantity: RSC pyramidal cells, novel maze, all sessions\n    value: 708\n    tolerance: 71\n  - quantity: CA1 pyramidal cells, two-maze sessions\n    value: 272\n    tolerance: 27\n  - quantity: CA3 pyramidal cells, two-maze sessions\n    value: 74\n    tolerance: 7.4\n  - quantity: RSC pyramidal cells, two-maze sessions\n    value: 119\n    tolerance: 12\n  - quantity: CA1 pyramidal cells, SiNAPS\n    value: 191\n    tolerance: 19\n  - quantity: CA2 pyramidal cells, SiNAPS\n    value: 42\n    tolerance: 4.2\n  - quantity: CA3 pyramidal cells, SiNAPS\n    value: 41\n    tolerance: 4.1\n  - quantity: DG pyramidal cells, SiNAPS\n    value: 56\n    tolerance: 5.6\n  criterion: Counts of units labelled pyramidal in each region and session group. RSC is\n    counted two ways, (a) units labelled pyramidal, (b) units not labelled narrow interneuron\n    (code). Cells dropped for zero variance in the maze epoch are reported but not removed.\n    Reproduced when every count is within tolerance under one reading; partially reproduced\n    when the novel-maze counts are and others are not.\n- id: fig1e-weight-overlap\n  statement: Cells with large weights in one communication subspace tend to have large weights\n    in the others; the weight magnitudes of the same cells in different subspaces (for example\n    CA1 in CA1-CA3 and CA1-RSC) are positively correlated for every pair tested.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 3; Figure 1e\n  quote: Neurons with large weight magnitudes in one subspace tended to have large weights in\n    others as well, yielding positive correlations in subspace contributions across all tested\n    pairs\n  statistics:\n  - test: Pearson correlation\n    p: 1.0e-20\n    p_relation: \"<\"\n    n: cells pooled; all pairs of subspaces shown in Figure 1e\n  criterion: For each region with two or more partners (CA1 with DG, CA3, CA2 in SiNAPS and with\n    CA3, RSC in Neuropixels; CA3 and RSC in Neuropixels), each cell's weight magnitude in each\n    subspace over its significant dimensions (Figure 1e legend), and the Pearson correlation\n    of the magnitudes of the same cells between every pair of subspaces. The legend does not\n    say whether cells are pooled across sessions or tested per session; readings (a) cells\n    pooled across sessions of a recording type, (b) per session. Reproduced when every pair\n    gives r > 0 with p < 0.05 under reading (a), or in most sessions under reading (b). The\n    paper's bound of P < 1e-20 is reported against, not required.\n- id: fig1f-gini-decrease\n  statement: The inequality (sparsity) of subspace weight magnitudes, measured by the Gini\n    coefficient, decreases monotonically from CA3 to CA1 to RSC.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 3; Figure 1f\n  quote: This analysis revealed a significant, monotonic decrease in sparsity from CA3 to CA1 and\n    from CA1 to RSC\n  statistics:\n  - test: Page's L test\n    p: 0.05\n    p_relation: \"<\"\n    n: 12 novel-maze Neuropixels 2.0 sessions\n  criterion: Novel-maze Neuropixels sessions. Gini coefficient of a region's weight magnitudes,\n    G = sum((2i - N - 1) x_i) / (N^2 m) over ranked magnitudes, multiplied by N/(N - 1)\n    (Methods, Subspace weight magnitude inequality). The paper does not say which subspace's\n    weights are used for each region; readings (a) CA3 weights from CA1-CA3, CA1 weights from\n    both CA1-CA3 and CA1-RSC (averaged per session), RSC weights from CA1-RSC; (b) as (a) with\n    CA1 from CA1-CA3 only; (c) as (a) with CA1 from CA1-RSC only; and for each, magnitudes over\n    all significant dimensions or the first dimension. Page's L test for the order CA3 > CA1 >\n    RSC across sessions. Reproduced when p < 0.05 under a reading and the session medians fall\n    in that order.\n- id: fig1g-rotation-within-vs-across\n  statement: The largest principal angle between two CA1 subspaces with different partners\n    (DG, CA3, CA2, RSC) is larger than the angle within one subspace computed on different\n    parts of the recording, and the across-subspace angles approach orthogonality.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Figure 1g\n  quote: These within-subspace angles were consistently smaller than those measured between CA1\n    subspaces associated with different partners (DG, CA3, CA2, RSC), which approached\n    orthogonality\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: 13 sessions from 6 mice, SiNAPS and Neuropixels combined\n  criterion: Per session, the across angle is the largest principal angle between the CA1\n    weights of two subspaces with different partners, over their significant dimensions,\n    averaged over the pairs of subspaces; the within angle is averaged over the session's\n    subspaces (Figure 1g legend). The within angle follows the Methods (Rotation between\n    subspaces): pCCA on a window of half the session from 100 starting points, the largest angle\n    each time, the median of their sines, then the arcsine. What the half-window subspace is\n    compared with is open; readings (a) the subspace of the complementary half, (b) the\n    subspace of the whole session, (c) the first against the second half only (Results). The\n    legend's 13 sessions do not match the 15 described; all SiNAPS and novel-maze sessions with\n    at least one significant dimension in two CA1 subspaces are used, and the count is\n    reported. Reproduced when within < across in a signed-rank test with p < 0.05 under a\n    reading. The median across angle is reported for \"approached orthogonality\", which the\n    paper gives no number for.\n- id: ed5a-min-angle\n  statement: The within- against across-subspace difference holds also with the smallest\n    principal angle.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Extended Data\n    Figure 5a\n  quote: Similar results were obtained using the minimum principal angle\n  depends_on:\n  - fig1g-rotation-within-vs-across\n  criterion: As fig1g-rotation-within-vs-across with the smallest angle in place of the largest,\n    on the novel-maze Neuropixels sessions (Extended Data Fig. 5a legend). Reproduced when\n    within < across with signed-rank p < 0.05 under the reading used there.\n- id: ed5b-ca3-rsc-rotation\n  statement: CA3 and RSC subspaces with different partners are also more rotated relative to\n    each other than the same subspace computed on different parts of the recording.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Extended Data\n    Figure 5b\n  quote: the same within- versus across-subspace distinction was observed for CA3 and RSC\n  depends_on:\n  - fig1g-rotation-within-vs-across\n  criterion: As fig1g-rotation-within-vs-across, novel-maze Neuropixels sessions, for the CA3\n    weights of CA3-CA1 against CA3-RSC and the RSC weights of RSC-CA1 against RSC-CA3.\n    Reproduced when, in each region, within < across with signed-rank p < 0.05.\n- id: ed5c-hippocampus-rotates-more\n  statement: With the number of neurons matched across regions, the angle between a region's\n    two subspaces is larger in the hippocampus, CA1 in particular, than in RSC.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Extended Data\n    Figure 5c\n  quote: Comparing rotations across regions, while matching the number of neurons in each region,\n    revealed a greater capacity of hippocampal regions, particularly CA1, to reconfigure\n    overlapping neuron pools compared to RSC\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: 10 sessions in 4 mice for CA3 against CA1 or RSC; 12 sessions in 4 mice for CA1 against\n      RSC\n  criterion: Novel-maze Neuropixels sessions. Per session, each region subsampled to the smallest\n    region's count, 100 times; the largest angle between the region's two subspaces (CA1 in\n    CA1-CA3 and CA1-RSC; CA3 in CA3-CA1 and CA3-RSC; RSC in RSC-CA1 and RSC-CA3), averaged over\n    subsamples (Extended Data Fig. 5c legend; the Methods say median of sines then arcsine,\n    a variant). Signed-rank tests CA1 against RSC and CA3 against RSC. Reproduced when CA1 >\n    RSC with p < 0.05; CA3 > RSC is reported. The legend's 10 sessions for CA3 comparisons\n    are taken to be those with significant dimensions in both CA3 subspaces; the count is\n    reported.\n- id: ed6-cca-same-rotation\n  statement: Standard CCA without conditioning on a third area gives comparable results, so\n    subspace rotations are not produced by the conditioning; pCCA correlations are smaller than\n    CCA correlations.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Methods,\n    Partial canonical correlation analysis, last paragraph; Extended Data Figure 6\n  quote: Comparable results were obtained using standard CCA without conditioning on a third area\n  depends_on:\n  - fig1g-rotation-within-vs-across\n  criterion: Novel-maze Neuropixels sessions, pCCA and CCA (same code with Z left out). (1) The\n    largest angle between CA1-CA3 and CA1-RSC from CCA is, like pCCA, closer to 90 than the\n    within angle (signed-rank p < 0.05); (2) cell weight magnitudes from pCCA and CCA are\n    positively correlated (Pearson p < 0.05); (3) the first canonical correlation is smaller\n    for pCCA than for CCA (signed-rank p < 0.05, Methods). Reproduced when all three hold.\n- id: ed7-feedforward-lags\n  statement: Time-lagged pCCA shows a feedforward order along CA3 to CA1 to RSC during maze\n    behaviour; CA3 leads CA1, CA1 leads RSC and CA3 leads RSC.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 5; Extended Data\n    Figure 7a,b\n  quote: pCCA time-lagged analysis confirmed that subspaces exhibited a feedforward organization\n    along the CA3 → CA1 → RSC axis during maze behavior\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: significant subspace dimensions pooled across animals and sessions\n  criterion: Novel-maze Neuropixels sessions. One population shifted against the other and pCCA\n    refitted at each lag (Methods, Partial canonical correlation analysis, paragraph 4). The lag\n    range and step are not given; the -40 to 40 ms window of Extended Data Fig. 3f is used, in\n    0.8 ms steps, with a variant in 8 ms steps. The asymmetry measure is open; readings (a) the\n    correlation at each positive lag minus that at the mirrored negative lag, averaged over the\n    window, per significant dimension; (b) the sign of the lag of peak correlation per\n    dimension. Signed-rank test of the asymmetries against zero for each pair. Reproduced when\n    all three pairs lead in the stated direction with p < 0.05 under a reading.\n- id: fig1i-rnn-rotation\n  statement: An RNN trained to predict RSC subspace activity from CA3 subspace activity rotates\n    its input and output subspaces as it learns (loss falls as rotation grows), and an RNN whose\n    input and output weights are held fixed learns worse.\n  source: Results, Identifying input and output hippocampal subspaces, paragraph 6; Figure 1h,i\n  quote: Disabling this rotation, while leaving recurrent weight dynamics unchanged, significantly\n    impaired learning performance\n  statistics:\n  - about: learnable against fixed input and output weights, test loss\n    test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: one RNN per novel-maze session\n  criterion: Per novel-maze session (Methods, RNN model), a Keras SimpleRNN (32 tanh units) with\n    linear readout, weights drawn from U(-1, 1), Adam on mean squared error, learning rate\n    reduced on plateau from 0.01 to 0.00001, 75% train and 25% test. Open details. Inputs and\n    targets; readings (a) the CA3 and RSC projections of the CA3-RSC subspace (pCCA conditioned\n    on CA1), significant dimensions; (b) the CA3 projection of CA1-CA3 and the RSC projection of\n    CA1-RSC. Training length; 500 epochs (Methods) or 200 steps (Figure 1i legend). Sequence\n    length and the \"partially aligned\" initialisation are not given; contiguous windows of 100\n    bins and plain U(-1, 1) initialisation are used as standard choices. Rotation is the\n    largest principal angle between the column spaces of the input kernel transposed and the\n    output kernel in the hidden space. Reproduced when (1) test loss is lower for learnable\n    than fixed input and output weights in a signed-rank test with p < 0.05 and (2) loss and\n    rotation are negatively correlated over training (Pearson, p < 0.05, in most sessions).\n- id: fig2c-weights-across-mazes\n  statement: In the two-maze sessions, single-cell subspace weight magnitudes in CA1, CA3 and RSC\n    are correlated between subspaces computed separately in maze 1 and maze 2 (Pearson R =\n    0.46).\n  source: Results, Subspace rotations support context-dependent communication, paragraph 2;\n    Figure 2c legend\n  quote: Single neuron maximum subspace weight magnitudes in CA1, CA3, and RSC were correlated\n    between the two mazes (Pearson correlation R=0.46)\n  expected:\n  - quantity: Pearson R of cell weight magnitudes, maze 1 against maze 2\n    value: 0.46\n    tolerance: 0.046\n  statistics:\n  - test: Pearson correlation\n    p: 0.05\n    p_relation: \"<\"\n    n: cells of CA1, CA3 and RSC pooled, 3 two-maze sessions\n  criterion: Two-maze sessions; pCCA fitted separately in maze 1 and maze 2 (speed above 2.5\n    cm/s), magnitudes over significant dimensions. The legend's \"maximum\" weight magnitude\n    allows readings (a) one value per cell and subspace (CA1 twice), pooled; (b) one value per\n    cell, the largest over all subspaces the cell belongs to. Pearson R over cells pooled across\n    regions and sessions. Reproduced when R is within tolerance and p < 0.05 under a reading;\n    partially reproduced when R is positive and significant but outside tolerance.\n- id: fig2d-cross-maze-generalization\n  statement: Subspace correlations projected from one maze to the other drop below the\n    cross-validated within-maze correlations, to the level of multiunit activity correlations.\n  source: Results, Subspace rotations support context-dependent communication, paragraph 2;\n    Figure 2d\n  quote: When we projected the subspace computed in one maze onto the other, correlations\n    significantly decreased compared to within-maze correlations and were indistinguishable from\n    those observed in multiunit activity\n  statistics:\n  - about: different mazes against same maze, rho max minus MUA correlation\n    test: Wilcoxon rank-sum\n    p: 0.05\n    p_relation: \"<\"\n    n: 6 projections (2 per session, 3 sessions from 3 mice) against 12 sessions from 4 mice\n  criterion: Measure (Figure 2d legend; Methods, Projection of maze subspaces); the Pearson\n    correlation of the first-dimension projections in the target data minus the correlation of\n    the two regions' multiunit sums (pyramidal cells summed with equal weights). Different\n    mazes; subspaces from maze 1 projected to maze 2 and back, two values per two-maze session.\n    Same maze; novel-maze sessions, pCCA on half the trials projected onto the other half and\n    back, averaged per session; a trial is one run from one water well to the other, and the\n    halves are (a) first and second half of trials, (b) alternate trials, (a) being the\n    legend's. Pairs CA1-CA3, CA1-RSC and CA3-RSC, each tested. (1) Decrease; rank-sum,\n    different < same, p < 0.05. (2) Indistinguishable from MUA, a claim of absence whose test the\n    paper does not name; a signed-rank test of the six differences against zero (Methods,\n    paired data), with p >= 0.05 meaning not distinguishable. Reproduced when (1) and (2) hold\n    for CA1-CA3 and CA1-RSC; the effect sizes are reported.\n- id: ed8de-rates-and-information-stable\n  statement: Firing rates and the mutual information carried by each subspace stay the same\n    across the two mazes despite place-field remapping.\n  source: Results, Subspace rotations support context-dependent communication, paragraph 2;\n    Extended Data Figure 8d,e\n  quote: firing rates and the total amount of information transferred through each maze\n    communication subspace remained constant across both environments\n  criterion: A claim of absence. Two-maze sessions. (1) Firing rates; Pearson correlation of log\n    rates of the same cells in the two mazes (Extended Data Fig. 8d), and a signed-rank test of\n    maze 1 against maze 2 rates. (2) Mutual information MI = -1/2 sum log(1 - rho_i^2) over the\n    canonical correlations (Methods, Mutual information); the legend does not say over which\n    dimensions, readings (a) significant dimensions, (b) all; signed-rank test maze 1 against\n    maze 2 per subspace pair (three sessions, so the test cannot reach 0.05 and only the\n    differences are reported). Reproduced when rates do not differ (signed-rank p >= 0.05) and\n    are correlated (r > 0, p < 0.05), and the MI differences are small relative to MI (under\n    10% median absolute change, a threshold the paper does not give, recorded as an\n    assumption).\n- id: ed9-weights-not-spatial\n  statement: Subspace weights are not determined by place field location; only a minority of\n    subspace dimensions carry spatial information above weight-shuffle chance.\n  source: Results, Subspace rotations support context-dependent communication, paragraph 3;\n    Extended Data Figure 9\n  quote: decoding the animal’s position from projected subspace activity revealed that only a\n    minority of subspace dimensions carried spatial information above chance levels\n  criterion: Novel-maze sessions, significant dimensions of CA1-CA3, CA1-RSC and CA3-RSC.\n    (1) Projected activity (Methods, Spatial information of pCCA projected activity); the R^2 of\n    the linear correlation of each dimension's projection with position, against 100\n    projections with shuffled weights; a dimension is spatial when its R^2 exceeds 95% of the\n    surrogates. Projections at 40 ms bins with speed above 2.5 cm/s (as for UMAP); the binning\n    is not given. (2) Weights (Methods, Spatial information of pCCA weights); place field peak\n    from 50-bin rate maps (40 ms bins, speed above 2.5 cm/s, 12.5 cm Gaussian smoothing),\n    mean weight magnitude in 5 track bins, entropy of the normalised histogram against 100\n    circular shifts of the tuning curves, spatial when below the 5th percentile. Reproduced when\n    fewer than half of the significant dimensions are spatial by (1), and by (2).\n- id: ed10-odor-vs-maze\n  statement: Subspace dimensionality and first-dimension correlation are comparable between maze\n    navigation and head-fixed odor presentation.\n  source: Results, Subspace rotations support context-dependent communication, paragraph 3;\n    Extended Data Figure 10b\n  quote: subspace dimensionality and correlation were comparable between animals navigating a\n    novel maze and animals passively exposed to odorants during head-fixed awake recordings\n  criterion: A claim of absence. Neuropixels odor sessions (whole odor block, all bins, as no\n    speed rule is given for head-fixed data) against novel-maze sessions; number of significant\n    dimensions and first canonical correlation per subspace pair. The legend names no test;\n    readings (a) rank-sum, odor sessions against maze sessions (unpaired); (b) signed-rank when\n    the same animal has both (Extended Data Fig. 10a, \"in the same animal\"), session values\n    averaged per animal. Reproduced when neither measure differs (p >= 0.05) under the test the\n    data allow; effect sizes reported.\n- id: ed10d-odor-specificity\n  statement: CA1 and CA3 neurons show higher odor specificity than RSC neurons.\n  source: Extended Data Figure 10d legend\n  quote: CA1 and CA3 showed higher odor-specificity in the spiking profiles, compared to RSC\n    neurons\n  statistics:\n  - test: rank-sum\n    p: 0.05\n    p_relation: \"<\"\n  criterion: The odor specificity index and the response window are not defined in the paper or\n    the code. Readings (a) a lifetime sparseness of a cell's mean responses to the odors,\n    relative to clean air, in the first second after the first inhalation; (b) the largest\n    normalised response divided by the sum of absolute normalised responses. Rank-sum CA1\n    against RSC and CA3 against RSC. Reproduced when both hold under a reading; the author may\n    block it as methods underspecified.\n- id: fig3b-members-fire-more\n  statement: During pre-maze NREM sleep, subspace members fire at higher rates than non-members\n    in every region.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 2; Figure 3b\n  quote: Member neurons fired at significantly higher rates than non-members across all areas\n  criterion: Novel-maze sessions, members and non-members from the maze first dimension (RSC\n    from CA1-RSC, CA3 from CA1-CA3, CA1 from (a) CA1-CA3 and (b) CA1-RSC; the paper does not say,\n    Figure 3a shows CA1-CA3). Firing rate over all pre-maze NREM time. Rank-sum members against\n    non-members, cells pooled across sessions per region (Methods, Statistics, unpaired).\n    Reproduced when members fire more with p < 0.05 in CA1, CA3 and RSC under a reading.\n- id: fig3b-members-burst-more\n  statement: In the hippocampus but not in RSC, subspace members burst more than non-members\n    during pre-maze NREM sleep.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 2; Figure 3b\n  quote: In the hippocampus, but not in RSC, subspace members exhibited more bursts, defined as\n    events with interspike intervals <6 ms\n  depends_on:\n  - fig3b-members-fire-more\n  criterion: Members and non-members as in fig3b-members-fire-more. The burst ISI is 6 ms in the\n    Results and 9 ms in the Methods (Cell Type Classification); both are run. The burst index is\n    not defined; readings (a) the fraction of spikes in bursts, (b) bursts per second. Rank-sum\n    members against non-members, cells pooled per region. Reproduced when members burst more\n    with p < 0.05 in CA1 and CA3 and the RSC test gives p >= 0.05 (the absence part, judged on\n    the rank-sum) under a reading.\n- id: fig3c-members-deep\n  statement: Subspace membership is more likely for pyramidal cells in the deeper sublayer, in\n    CA3, CA1 and RSC.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 4; Figure 3c\n  quote: Membership probability was higher for neurons located in deeper sublayers in all three\n    regions\n  criterion: Novel-maze sessions, members and non-members as in fig3b-members-fire-more. Soma\n    position along the shank relative to the region's midplane, the mean position of all\n    pyramidal cells of that region on that shank (Figure 3c legend). Which direction along the\n    shank is deep is not stated; readings (a) anatomical; CA1 deep is toward stratum oriens\n    (dorsal, away from the tip), RSC deep is toward the white matter (ventral, toward the tip),\n    CA3 deep is toward stratum oriens as identified from its position relative to the CA1 layer;\n    (b) the sign of Extended Data Fig. 20b, where member depth is negative. Rank-sum of member\n    against non-member positions per region. Reproduced when members lie deeper with p < 0.05\n    in all three regions under a reading.\n- id: fig3d-deep-spatial-superficial-odor\n  statement: In CA1-CA3 subspaces, spatial navigation recruits deep CA1 cells preferentially,\n    while odor processing favours superficial CA1 cells.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 5; Figure 3d\n  quote: spatial and visual contexts preferentially recruited deep CA1 neurons into communication\n    subspaces, whereas odor processing favored superficial CA1 subspace membership\n  statistics:\n  - test: Wilcoxon rank-sum\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig3c-members-deep\n  criterion: CA1 weights of the CA1-CA3 subspace, magnitudes over all significant dimensions\n    (Figure 3d legend, spatial and odor), novel-maze and odor sessions. CA1 cells deep or\n    superficial by their side of the CA1 midplane, with the direction fixed as in\n    fig3c-members-deep. Rank-sum of deep against superficial weight magnitudes, cells pooled per\n    condition. Reproduced when deep > superficial (p < 0.05) for navigation and superficial >\n    deep (p < 0.05) for odor.\n- id: fig3d-visual-deep\n  statement: In the Allen Institute visual coding data, CA1-CA3 subspaces recruit deep CA1 cells\n    preferentially.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 5; Figure 3d; Extended Data Figure 13\n  quote: spatial and visual contexts preferentially recruited deep CA1 neurons into communication\n    subspaces\n  data: elsewhere\n  where: Allen Brain Observatory Neuropixels Visual Coding, functional connectivity sessions\n    (allensdk, visual_coding_neuropixels)\n  criterion: Allen functional connectivity sessions with CA1 and CA3 units, natural movie\n    epochs. First dimension (Figure 3d legend, visual). The conditioning set is not stated;\n    readings (a) V1, (b) none (CCA). Deep and superficial CA1 cells split at the midpoint of the\n    pyramidal layer from the ripple-triggered CSD. Rank-sum of deep against superficial weight\n    magnitudes. Reproduced when deep > superficial with p < 0.05.\n- id: ed13-allen-ca1-v1\n  statement: In the Allen data, CA1 weights in CA1-V1 and CA1-CA3 subspaces are correlated (R =\n    0.215), and the two subspaces are rotated relative to each other.\n  source: Extended Data Figure 13c,d legend\n  quote: Significant correlation between CA1 subspace weights for CA1–V1 and CA1–CA3 pairs (R =\n    0.215)\n  data: elsewhere\n  where: Allen Brain Observatory Neuropixels Visual Coding, functional connectivity sessions\n    (allensdk, visual_coding_neuropixels)\n  expected:\n  - quantity: Pearson R of CA1 weight magnitudes, CA1-V1 against CA1-CA3\n    value: 0.215\n    tolerance: 0.0215\n  statistics:\n  - about: subspace rotation, CA1-CA3 against CA1-V1\n    test: paired test\n    p: 0.0001\n    p_relation: \"<\"\n  criterion: Allen sessions as in fig3d-visual-deep, pCCA CA1-CA3 conditioned on V1 and CA1-V1\n    conditioned on CA3. (1) Pearson R of CA1 weight magnitudes over cells pooled, within\n    tolerance with p < 0.05. (2) The legend's rotation test is a paired test against an\n    unstated reference; read as across against within angles, signed-rank p < 0.0001.\n    Reproduced when both hold.\n- id: ed11a-first-dimension-variance\n  statement: The first subspace dimension explains more of the local variance than the other\n    dimensions.\n  source: Results, Subspace membership correlates with firing patterns and anatomical location,\n    paragraph 1; Extended Data Figure 11a\n  quote: generally explained more of the local variance compared to the other dimensions\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n  criterion: Novel-maze sessions. Variance of each projection W'X of the local z-scored activity\n    (Methods, Variance explained by pCCA weights), per subspace and region; per session the\n    first dimension's variance minus the mean over the other significant dimensions. Signed-rank\n    against zero. Reproduced when positive with p < 0.05 for CA1 in CA1-CA3 and CA1-RSC.\n- id: fig4c-members-preserve-manifold\n  statement: UMAP embeddings of CA1 subspace members keep the spatial and temporal structure of\n    the full CA1 manifold, while non-members do not; members align better with the full manifold\n    and have higher spatial and temporal structure indices.\n  source: Results, CA1 subspace members support task-encoding manifolds, paragraph 1; Figure\n    4b,c\n  quote: subspace members preserved the spatial and temporal structure present in the full CA1\n    manifold, while non-members did not display spatially or temporally organized structure\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: novel-maze sessions\n  criterion: Novel-maze sessions, CA1 members and non-members of the first dimension of CA1-CA3\n    and of CA1-RSC (Figure 4b, c). Spike counts in 40 ms bins with speed above 2.5 cm/s,\n    smoothed with a 500 ms wide Gaussian (the standard deviation is not given; 500 ms is read as\n    the window and its sixth as the standard deviation, a variant takes 500 ms as the standard\n    deviation), z-scored; UMAP to 3 dimensions. The hyperparameters are \"those employed\n    previously\" (reference 104, not in the text); umap defaults with n_neighbors 15 and\n    min_dist 0.1 are a standard choice and recorded as an assumption. Alignment; scipy\n    procrustes of each subset embedding to the full embedding, score 1 minus disparity. Structure\n    index (reference 105) for position and for trial number, with 10 bins and k = 15 neighbours,\n    standard choices. Signed-rank members against non-members over sessions. Reproduced when\n    members are higher on all three measures with p < 0.05 for at least one of the two subspaces.\n- id: ed14c-subsampled-members\n  statement: Spike trains of members subsampled to match firing rates still align better and\n    carry more spatiotemporal structure than those of non-members.\n  source: Results, CA1 subspace members support task-encoding manifolds, paragraph 2; Extended\n    Data Figure 14c,d\n  quote: subsampled spike trains of members still showed better alignment and higher\n    spatiotemporal structure than those of non-members\n  depends_on:\n  - fig4c-members-preserve-manifold\n  criterion: As fig4c-members-preserve-manifold, with every cell's spikes randomly subsampled to\n    the spike count of a firing-rate quantile of the population (cells below it kept whole;\n    Extended Data Fig. 12a legend), at the quartiles. Reproduced when members exceed\n    non-members in alignment and spatial structure index (signed-rank p < 0.05) at each\n    quantile tested.\n- id: ed16-place-field-stability\n  statement: Members and non-members have similar normalised place fields along the track, but\n    members have more stable place fields within a session.\n  source: Results, CA1 subspace members support task-encoding manifolds, paragraph 2; Extended\n    Data Figure 16\n  quote: the normalized place fields of members and non-members were similar along the track (\n    Extended Data Fig. 16a , b , c ), but differed in their stability; subspace members showed\n    significantly more stable place fields within a session compared to non-members\n  statistics:\n  - about: stability, members against non-members\n    test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n  criterion: Novel-maze sessions, members and non-members over all significant dimensions\n    (Extended Data Fig. 16 legend), regions CA1 (both subspaces), CA3 and RSC. Rate maps in 2.5\n    cm bins, 40 ms bins with speed above 5 cm/s, left and right runs apart, 12.5 cm Gaussian\n    smoothing (Methods, Place tuning curves). (1) Similarity, a claim of absence on the paper's\n    test; rank-sum of the normalised tuning-curve entropy, members against non-members, cells\n    pooled, p >= 0.05. (2) Stability; per cell the mean Pearson R of single-trial rate vectors\n    over all pairs of trials, averaged per session for members and non-members, signed-rank,\n    members higher with p < 0.05. Reproduced when (1) and (2) hold in CA1.\n- id: fig4e-peer-prediction\n  statement: Upstream subspace members predict the activity of downstream member neurons better\n    than upstream non-members and better than position, and within CA1 members predict each\n    other better than non-members predict each other.\n  source: Results, CA1 subspace members support task-encoding manifolds, paragraph 3; Figure 4e\n  quote: Subspace members of the upstream area predicted spike times of the downstream member\n    neurons better than non-members and importantly better than space alone\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.01\n    p_relation: \"<\"\n    n: sessions; each comparison marked P < 0.01 or P < 0.001\n  criterion: Novel-maze sessions, first dimension, CA3 to CA1 (CA1-CA3) and CA1 to RSC (CA1-RSC).\n    Spike counts in 40 ms bins with speed above 2.5 cm/s, 500 ms Gaussian smoothing (as in\n    fig4c); ordinary least squares, 80% random train and 20% test (Methods, Peer prediction).\n    For each downstream member, R^2 on the test set from (a) upstream members, (b) upstream\n    non-members, (c) position; within CA1, a CA1 member from the other members against from\n    non-members. Whether the random split is by bin or by block is not given; by bin is the\n    Methods' reading, contiguous blocks a variant. R^2 averaged over cells per session,\n    signed-rank over sessions. Reproduced when members > non-members and members > position\n    with p < 0.05 in both directions and within CA1.\n- id: fig5b-post-sleep-reactivation\n  statement: Maze subspaces projected onto sleep show higher correlation in post-maze than in\n    pre-maze NREM sleep; during ripples the increase is pronounced for CA1-CA3 but not for\n    CA1-RSC.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 1; Figure 5b\n  quote: Subspace projections from the best maze subspace (the pCCA component accounting for the\n    strongest interregional correlation) exhibited a significant increase in correlation during\n    post-maze NREM sleep compared to pre-maze NREM sleep\n  criterion: Novel-maze sessions, first dimension of CA1-CA3 and CA1-RSC from the maze, projected\n    onto pre- and post-maze NREM and onto ripple intervals within them (method fixed in the\n    opening comment). The test is not named; paired, so signed-rank over sessions (Methods,\n    Statistics). Reproduced when post > pre in NREM with p < 0.05 for both pairs, post > pre\n    during ripples with p < 0.05 for CA1-CA3, and the CA1-RSC ripple test gives p >= 0.05.\n    Partially reproduced when the NREM increase holds and the ripple pattern does not.\n- id: fig5b-pre-sleep-near-zero\n  statement: Pre-maze correlations of the projected maze subspaces are low and not different from\n    zero, except CA1-RSC during ripples (one-sample t-tests; CA1-CA3 NREM t(9) = 0.58, P = 0.57;\n    CA1-RSC NREM t(11) = 1.95, P = 0.07; CA1-CA3 ripples t(9) = -4.56, P = 0.001; CA1-RSC ripples\n    t(11) = 2.54, P = 0.02).\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 1\n  quote: The low correlations observed during pre-maze sleep were not statistically different from\n    zero, except for CA1-RSC during ripples\n  statistics:\n  - about: CA1-CA3, pre-maze NREM\n    test: one-sample t-test against zero\n    statistic: S(9) = 0.58\n    p: 0.57\n    n: 10 sessions\n  - about: CA1-RSC, pre-maze NREM\n    test: one-sample t-test against zero\n    statistic: S(11) = 1.95\n    p: 0.07\n    n: 12 sessions\n  - about: CA1-CA3, pre-maze ripples\n    test: one-sample t-test against zero\n    statistic: S(9) = −4.56\n    p: 0.001\n    n: 10 sessions\n  - about: CA1-RSC, pre-maze ripples\n    test: one-sample t-test against zero\n    statistic: S(11) = 2.54\n    p: 0.02\n    n: 12 sessions\n  expected:\n  - quantity: t, CA1-CA3 pre-maze NREM\n    value: 0.58\n    tolerance: 0.058\n  - quantity: t, CA1-RSC pre-maze NREM\n    value: 1.95\n    tolerance: 0.195\n  - quantity: t, CA1-CA3 pre-maze ripples\n    value: -4.56\n    tolerance: 0.456\n  - quantity: t, CA1-RSC pre-maze ripples\n    value: 2.54\n    tolerance: 0.254\n  depends_on:\n  - fig5b-post-sleep-reactivation\n  criterion: As fig5b-post-sleep-reactivation, one-sample t-test of the pre-maze session values\n    against zero. The degrees of freedom imply 10 sessions for CA1-CA3 and 12 for CA1-RSC; the\n    rule that drops two sessions for CA1-CA3 is not stated, readings (a) sessions with at least\n    one significant CA1-CA3 dimension, (b) all 12, with the count reported. The sentence calls\n    the CA1-CA3 ripple value not different from zero though its printed P is 0.001; the claim\n    follows the printed statistics. Reproduced when the four t values are within tolerance\n    under a reading; partially reproduced when their signs and the significance pattern (p <\n    0.05 only for the two ripple tests) match.\n- id: ed17c-weights-stable-ca1-rsc\n  statement: Subspaces fitted on pre- and post-maze sleep have first-dimension weights more\n    correlated between pre and post for CA1-RSC than for CA1-CA3.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 2; Extended Data Figure\n    17b,c\n  quote: Subspace weights (for the first maze subspace dimension) were significantly more\n    correlated between pre and post for the CA1-RSC subspace compared to the CA1-CA3 subspace\n  criterion: Novel-maze sessions, pCCA fitted on pre-maze NREM and on post-maze NREM. Per\n    session, the Pearson correlation of absolute first-dimension weights pre against post,\n    CA1 weights, with a variant including the partner region's weights. The test is not named;\n    paired by session, signed-rank (Methods, Statistics), CA1-RSC greater than CA1-CA3 with p <\n    0.05, sessions with both pairs fitted.\n- id: ed17d-ca1-ca3-aligns-after-maze\n  statement: Sleep subspaces of CA1-CA3, but not of CA1-RSC, are more aligned with the maze\n    subspace in post-maze than in pre-maze sleep.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 2; Extended Data Figure\n    17d\n  quote: We found that CA1-CA3 subspaces, but not CA1-RSC, were significantly more aligned with\n    the maze subspace during post experience sleep compared to pre-experience sleep\n  depends_on:\n  - ed17c-weights-stable-ca1-rsc\n  criterion: Smallest principal angle between the maze subspace and the pre-maze or post-maze\n    NREM subspace over all significant dimensions (Extended Data Fig. 17d legend), CA1 weights,\n    with a variant over the partner region's weights. Signed-rank pre against post per pair.\n    Reproduced when the CA1-CA3 post angle is smaller with p < 0.05 and the CA1-RSC test gives\n    p >= 0.05.\n- id: fig5d-replay-and-subspace-correlation\n  statement: Replay events are more likely when the CA1-CA3 subspace correlation of the sleep\n    event is high, while events with high CA1-RSC subspace correlation have lower replay fidelity\n    than those with low correlation.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 3; Figure 5c,d\n  quote: Replay events were significantly more likely to occur when the corresponding sleep\n    epochs exhibited high CA1–CA3 subspace correlation\n  statistics:\n  - about: replay score distributions, high against low subspace correlation events\n    test: Kolmogorov-Smirnov\n    p: 0.05\n    p_relation: \"<\"\n  - about: session mean sequence scores, high against low\n    test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: sessions with median decoding error under 20 cm\n  criterion: Novel-maze sessions (Methods, Place tuning curves and trajectory replay analysis).\n    Bayesian decoder from maze runs, 2.5 cm bins, 40 ms bins with speed above 5 cm/s, left and\n    right decoders, 12.5 cm smoothing, cells of all regions and types with SMI > 0.05, sessions\n    with median error under 20 cm; Poisson likelihood with a flat prior (standard, not stated).\n    Candidate events in post-maze NREM where population rate exceeds mean + 2 SD (rate in 10 ms\n    bins, standard choice), 50 to 500 ms, 10 ms bins; weighted correlation, z-scored against\n    100 circular shifts of each cell's tuning curve, averaged over the two decoders. Event\n    subspace correlation; Pearson of the first-dimension projections within the event.\n    Open details. (a) Events: all candidates, or those overlapping a ripple (the legend says\n    SPW-R events). (b) High and low; split at the session median of event correlation, or the\n    top and bottom quartiles. Reproduced when, under one reading, CA1-CA3 high events have\n    higher scores (KS p < 0.05 and signed-rank p < 0.05) and CA1-RSC high events have lower\n    scores (KS p < 0.05 or signed-rank p < 0.05).\n- id: fig5e-population-ccg\n  statement: Over whole sleep sessions, CA3-CA1 population cross-correlations rise after the maze\n    (0 to 30 ms) while CA1-RSC correlations fall (0 to 50 ms).\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 4; Figure 5e\n  quote: While overall CA3-CA1 correlations increased during the post-experience period (0–30\n    ms), CA1-RSC correlations instead decreased compared to the pre-maze period (0–50 ms\n  criterion: Novel-maze sessions, pyramidal pairs CA3 to CA1 and CA1 to RSC. Cross-correlograms\n    at 1 ms, normalised as (CCG - slow)/n with the slow part from a partially hollow Gaussian\n    (10 ms SD, hollow fraction 0.6) and n the source spike count (Methods, Cross-correlation\n    analysis); CCG extent of plus and minus 100 ms (standard choice). Epochs; readings (a) the\n    entire pre- and post-sleep sessions (Results), (b) their NREM only. Integrated over 0 to 30\n    ms and 0 to 50 ms, averaged per session; signed-rank post against pre. Reproduced when CA3\n    to CA1 rises and CA1 to RSC falls, each with p < 0.05, under a reading.\n- id: fig5f-member-ccg\n  statement: CA3-CA1 spike correlations rise after the maze only among subspace members; in\n    CA1-RSC, member pairs do not change while CA1 non-member to RSC member correlations fall.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 4; Figure 5f\n  quote: Spike correlations between CA3 and CA1 pyramidal neurons were selectively enhanced after\n    the maze experience, but only among subspace members\n  statistics:\n  - test: Wilcoxon signed-rank\n    p: 0.05\n    p_relation: \"<\"\n    n: sessions\n  depends_on:\n  - fig5e-population-ccg\n  criterion: As fig5e-population-ccg, pairs grouped by the source cell (member or non-member,\n    first dimension of the maze CA1-CA3 or CA1-RSC subspace) with the target a member. Reproduced\n    when (1) CA3 member to CA1 member rises (p < 0.05) and CA3 non-member to CA1 member does not\n    (p >= 0.05), (2) CA1 member to RSC member does not change (p >= 0.05) and CA1 non-member to\n    RSC member falls (p < 0.05), under the reading used in fig5e.\n- id: ed17g-rsc-rates-stable\n  statement: RSC firing rates do not change between pre- and post-maze sleep.\n  source: Results, Sleep replay of learning-induced subspaces, paragraph 4; Extended Data Figure\n    17g\n  quote: RSC firing rates remained stable across pre- and post-experience sleep epochs\n  criterion: A claim of absence on the paper's test. Mean firing rate of RSC pyramidal cells per\n    session, pre against post sleep (entire epochs, NREM as a variant), Wilcoxon signed-rank\n    (Extended Data Fig. 17g legend). Reproduced when p >= 0.05; the change is reported.\n- id: ed15-sorting-quality\n  statement: Subspace members are not worse isolated than non-members, so the member findings are\n    not an effect of sorting quality.\n  source: Results, CA1 subspace members support task-encoding manifolds, paragraph 1; Extended\n    Data Figure 15\n  quote: Across regions, subspace membership is not associated with systematic degradation of\n    unit isolation quality\n  criterion: Members and non-members of CA1-CA3 and CA1-RSC, per region. Refractory violation\n    rate (Hill's method, 1.5 ms) and presence ratio (500 s bins) (Methods, Sorting quality\n    metrics); rank-sum. A claim of absence; reproduced when members are not significantly\n    worse (higher violations or lower presence ratio, p < 0.05) in any region; amplitude and\n    noise are reported, as the legend allows differences there.\n- id: ed3b-weights-across-bins\n  statement: Subspace weights computed at different time bins are correlated, so membership does\n    not depend on the bin size.\n  source: Extended Data Figure 3b legend\n  quote: Note cell memberships are consistent irrespective of the time bin used\n  criterion: Novel-maze sessions, first dimension of CA1-CA3 and CA1-RSC computed at 0.8, 8 and\n    40 ms bins (Methods, last paragraph of Partial canonical correlation analysis), smoothing as\n    in the opening comment. Pearson correlation of absolute weights between bin sizes, per\n    session. Reproduced when every comparison is positive with p < 0.05 in most sessions.\n"
}
```

```
File created successfully at: claims/gonzalez-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/gonzalez-2026.yaml paper/10.1038-s41586-026-10481-z.txt; grep -n ": " claims/gonzalez-2026.yaml | grep -v "^[0-9]*:#" | grep -vE "^[0-9]+: *(- )?[a-z_]+: " | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python3 - <<'EOF'
p='gonzalez-2026.yaml'; s=open(p).read()
s=s.replace("subspaces): pCCA on a window","subspaces); pCCA on a window")
s=s.replace("(a) Events: all candidates","(a) Events; all candidates")
open(p,'w').write(s)
EOF
cd .. && python tools/claims_check.py claims/gonzalez-2026.yaml paper/10.1038-s41586-026-10481-z.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/gonzalez-2026.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/gonzalez-2026.yaml'));c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"
```

```
37 18 37 4
```

**Agent**

I wrote `claims/gonzalez-2026.yaml` and did not commit it. The quote checker reports 37 claims, 37 quotes, 22 statistical values and 0 problems.

**Text read.** I read the accepted author manuscript from PubMed Central (PMC13317024): main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 20, and the data and code statements. There was no PDF, so I read no figure image. I also read the code repository the paper links to (github.com/joaqgonzar/pCCA-Hippocampus at commit ff57929) and the `partial_CCA` 0.1.0 package it installs.

**Claims.**
- **Quotes:** all 37 claims have one.
- **Statistics:** 18 claims have them. Most p-values are bounds such as "< 0.05" because the exact values are printed only on the figures. Exact values are recorded for the four pre-sleep one-sample t-tests, and the bound is "< 1e-20" for the Fig. 1e correlations.
- **Expected values:** 4 claims have them: the cell counts, R = 0.46 (Fig. 2c), R = 0.215 (Extended Data Fig. 13) and the t values.
- **Criteria:** every claim has one.
- **Data elsewhere:** the 2 claims on the Allen visual coding data are marked `data: elsewhere`.

**Details the paper or its code settles.** pCCA is fitted on maze time bins where speed is above 2.5 cm/s. The pCCA ridge is 1e-3. The third region is used as the conditioning set. The surrogate test circularly shifts the first population. Principal angles are computed after a QR step. Sleep subspaces are projected using activity z-scored within the sleep epoch.

**Details left open, with the readings named.**
- **Smoothing kernel:** 2.5 ms standard deviation (Results and code, the main reading) or 10 ms (Methods, a variant).
- **Conditioning set for the four-region SiNAPS recordings:** all other regions together, or one region.
- **Weight magnitude:** largest absolute weight (Fig. 1e legend), or the absolute value of the largest signed weight (code, a variant).
- **Which subspace supplies each region's weights:** for the Gini coefficient, and for CA1 in the member analyses.
- **Within-subspace angle reference:** the complementary half, the whole session, or first against second half. Fig. 1g pools 13 sessions, but 15 are described.
- **Lag asymmetry measure and lag range** for the time-lagged analysis.
- **RNN:** which inputs and targets; 500 epochs (Methods) or 200 steps (Fig. 1i legend); sequence length; the "partially aligned" initialisation.
- **Fig. 2c:** one weight magnitude per cell and subspace, or one per cell.
- **Fig. 2d:** how trials are split into halves. The test behind "indistinguishable from multiunit activity" is not named.
- **Bursts:** ISI under 6 ms (Results) or 9 ms (Methods). The burst index is not defined.
- **Fig. 3c:** which direction along the probe shank counts as "deep" in each region.
- **Manifold analyses:** UMAP hyperparameters (taken from a cited paper not in the text) and structure-index settings; I used standard choices, recorded as assumptions.
- **Replay:** all candidate events or only those overlapping ripples; high and low correlation split at the median or at quartiles.
- **Cross-correlograms:** whole sleep sessions or NREM only.
- **Fig. 5b:** 10 sessions for CA1-CA3 against 12 for CA1-RSC.
- **Odor specificity index:** not defined. I named two readings, and the author may block this claim as underspecified.

**Missing or inconsistent in the paper.**
- **Figure values:** with no figure images, panel p-values, medians and dimensionality could not be recorded.
- **Supplementary Table 1:** not in the text; no claim needed it.
- **Remapping between mazes (Extended Data Fig. 8b,c):** I gave it no claim, because the text does not say which way the comparison against the surrogate goes.
- **Most analysis code:** the repository has no code for the Gini coefficient, within-subspace angles, RNN, UMAP, peer prediction, replay, cross-correlograms, odor or Allen analyses.
- **Contradiction:** the text says pre-maze correlations are not different from zero, yet prints P = 0.001 for CA1-CA3 during ripples. The claim follows the printed statistics.
- **Legend cross-references:** the Fig. 3a and Fig. 5b legends point to the wrong Extended Data figures. This is noted in the opening comment.

## End of run

23 turns, 5 minutes, $2.22 at API prices, result: success.
