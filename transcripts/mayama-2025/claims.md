# mayama-2025 · claims · run 49001115448

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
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
wc -l paper/*.txt; head -30 paper/*.txt; ls -t claims/*.yaml | head -3; cat papers/datasets/mayama-2025.yaml 2>/dev/null; grep -rn "mayama" papers/ | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "limit": 1100,
 "offset": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is the arXiv preprint (the page stamp reads v2, 29 Jul 2026; the file header says v1). Main text and Methods are present; next I'm reading the rest of the Methods and the supplement.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 1129,
 "limit": 1070
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement (Table S1, Figs. S1 to S4, theory note) are all there. Next I'm cloning the paper's code and looking at a recent claims file for the header format.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks code 2>&1 | tail -2; cd code && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -100
```

```
17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c Wed Jun 10 20:10:27 2026 +0900
./Fig3.py
./Fig2b.py
./utils.py
./LICENSE
./README.md
./SourceData.xlsx
./Fig5.py
./Fig2c-d.py
./Fig4.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
head -40 claims/zynudheen-2026.yaml; grep -l "runner\|GitHub Actions" claims/*.yaml | head -3
```

```
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
# and 2.10), the figure legends or the supplement, and the details they leave open are named in
# the criteria.
#
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README.md && wc -l *.py && cat utils.py
```

```
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20625936.svg)](https://doi.org/10.5281/zenodo.20625936)
\
This is a supplimentary material of "Brigding integrated information theory and the free-energy principle in living neuronal networks".
   51 Fig2b.py
  115 Fig2c-d.py
  171 Fig3.py
  239 Fig4.py
  408 Fig5.py
  336 utils.py
 1320 total
import numpy as np
import scipy.stats as st
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from mpl_toolkits.axes_grid1 import Divider, Size 
from mpl_toolkits.axes_grid1.mpl_axes import Axes
import pandas as pd
import seaborn as sns

plt.rcParams['text.usetex'] = False
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Fig2b.py Fig2c-d.py Fig3.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
from utils import formatted_ax

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
print(EXP_GLOB)
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
source_state_color = ['black', 'crimson', 'mediumblue', 'limegreen']

psth_all = []
exp_dirs = sorted(glob.glob(EXP_GLOB))
n_exps = len(exp_dirs)
for exp_id, exp_dir in enumerate(exp_dirs):
    psth = np.load(f'{exp_dir}/psth.npy')
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Fig4.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, plot_session_transitions, iqr, mutual_information
from multiprocessing import Pool

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256
Phi_R_color = 'mediumpurple'

exp_dirs = sorted(glob.glob(EXP_GLOB))
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Fig5.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, forest_plot_beta, Z_score_2d, corr_color, med_quan, _jitter, _count_pos, _count_sig, _finite
from multiprocessing import Pool
import statsmodels.api as sm

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256

exp_dirs = sorted(glob.glob(EXP_GLOB))
[... 390 more lines not kept]
```

**Agent**

The paper's code is read (GitHub commit 17fdaee: Fig2b, Fig2c-d, Fig3, Fig4, Fig5 and utils). Next, the complex-extraction code the paper links, and the dandiset's title and description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/JunKitazono/BidirectionallyConnectedCores bcc 2>&1|tail -2; cd bcc && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -50 && cat README* | head -80
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001611/ | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('draft_version',{}).get('name')); print(d.get('most_recent_published_version'))"; curl -s https://api.dandiarchive.org/api/dandisets/001611/versions/draft/info/ | python3 -c "import json,sys; d=json.load(sys.stdin)['metadata']; print(d.get('name')); print(d.get('description'))"
```

```
133c7edbd1f145113cac363acdff94f3298cff16 Tue May 13 16:15:45 2025 +0900
./Schematic.png
./coreness.m
./SetupGuide.pdf
./tools/lemon/hao_orlin_mincut_c.mexw64
./tools/lemon/nagamochi_ibaraki.m
./tools/lemon/nagamochi_ibaraki_c.cpp
./tools/lemon/hao_orlin_mincut_c.cpp
./tools/lemon/hao_orlin_mincut_c.mexmaci64
./tools/lemon/nagamochi_ibaraki_c.mexa64
./tools/lemon/hao_orlin_mincut.m
./tools/lemon/hao_orlin_mincut_c.mexa64
./tools/lemon/nagamochi_ibaraki_c.mexw64
./tools/lemon/nagamochi_ibaraki_c.mexmaci64
./tools/Violinplot/violinplot.m
./tools/Violinplot/test_cases/testviolinplot.m
./tools/Violinplot/README.md
./tools/Violinplot/example.png
./tools/Violinplot/Violin.m
./sortIndicesAccordingToHierarchicalStructure.m
[... 12 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/bcc && cat Readme.md | head -60; sed -n 1,80p coreness.m
```

```
# Bidirectionally connected cores
This toolbox contains MATLAB codes of the method for extracting bidirectionally connected cores from a network ([Kitazono et al., 2023](#Citation)).

The toolbox provides MATLAB codes that enable extracting network cores in which elements are strongly bidirectionally connected. We call the network cores “complexes”. This name and concept originate from integrated information theory of consciousness, although the specific definitions of complexes differ (Balduzzi & Tononi, 2008, PLoS CB; Oizumi et al., 2014, PLoS CB). The toolbox also provides tools for visualizing extracted complexes. 

To illustrate how the proposed method works, let us consider a network shown on the left in the Figure bellow as an example. The network consists of 10 nodes, A-J. The nodes BEFIJ are bidirectionally connected, while the nodes ACDGH are feed-forwardly connected. By using the method, we can extract network cores "complexes" from this network, which are shown by color shading. The subnetwork EFIJ (orange) is the complex with the strongest bidirectional connections. The subnetwork BEFIJ (light blue) is the complex with the 2nd strongest bidirectional connections. Thus, by using the proposed method, we can hierarchically decompose a network into complexes with bidirectional connections of different strengths. For more details, please read [Kitazono et al., 2023](#Citation). 

![Schematic](Schematic.png)

You can freely use this toolbox at your own risk. Comments, bug reports, and proposed improvements are always welcome.

### Citation
If you use this toolbox, please read and cite the following paper: </br>
- [J. Kitazono, Y. Aoki, M. Oizumi. (2023). Bidirectionally connected cores in a mouse connectome: Towards extracting the brain subnetworks essential for consciousness. *Cerebral Cortex*.](https://academic.oup.com/cercor/article-lookup/doi/10.1093/cercor/bhac143)


## Getting Started
Add path to the toolbox:</br>
`addpath(genpath('THE_FOLDER_WHERE_THE_
[... 40 more lines not kept]
```

**Agent**

Main code and the complex-extraction toolbox are read. Before writing, I'm checking how other claims files encode asymmetric tolerances, and what the checker validates.

**Agent calls Bash**

```bash
grep -h -A6 "^  expected:" claims/*.yaml | grep -E "^\s+[a-z_]+:" | sed 's/:.*//' | sort | uniq -c | sort -rn | head -20; sed -n 1,80p tools/claims_check.py
```

```
9756     value
   7858     tolerance
   5754   expected
   2527     unit
   1403   criterion
    714     quantity
    251   depends_on
     65   statement
     51   data
     23   where
     11   datasets
      1   statistics
      1   source
      1     test
      1     doi
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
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
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print(json.dumps(s['properties'].get('checks',''),indent=1)[:1500])"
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
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l -i "derivation\|theoretical\|no data" claims/*.yaml | head -5; grep -h -B3 -A8 -i "id: .*theor\|id: .*model-" claims/*.yaml | head -60; cd $TMPDIR/code && python3 -c "
import openpyxl; wb=openpyxl.load_workbook('SourceData.xlsx',read_only=True); print([ (ws.title, ws.max_row, ws.max_column) for ws in wb.worksheets])"
```

```
Exit code 1
claims/andrews-2024.yaml
claims/bellvila-2026.yaml
claims/bezaire-2016.yaml
claims/chan-2024.yaml
claims/chaunsali-2025.yaml
    and mean SU perform poorly in predicting PO 2"). Reproduced when the mean (and MUA)
    is not significant in both examples under (a), or in at least half of the experiments
    under (b), while their significant neuron is. The correlations are reported.
- id: fig4-mua-model-synchrony-needed
  statement: In a model MUA built from 90 surrogate units with random weights, a reference
    unit reaches a correlation of 0.6 with MUA only when at least 30% of neurons are
    partially synchronized (rho = 0.5); when 25% of the synchronized neurons are negatively
    correlated with the other 75%, at least 50% must be synchronized.
  source: Figure 4 legend; Methods, MUA analysis
  quote: found that at least 30 % of neurons should be partially synchronized neurons to have
    0.6 correlation between MUA and a reference single unit ... The model showed that in the
    case of partial synchronization, at least 50 % of neurons should be synchronized to get
--
    type into 2200 counts, is the input of every evoked model claim. Reproduced when all four
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && unzip -p SourceData.xlsx xl/workbook.xml | grep -o 'name="[^"]*"' | tr '\n' ' '
```

```
name="Fig2b" name="Fig2c" name="Fig2d" name="Fig3b" name="Fig3c" name="Fig3d" name="Fig3e" name="Fig3f" name="Fig3g" name="Fig4b" name="Fig4c" name="Fig4d" name="Fig4e" name="Fig4f" name="Fig4g" name="Fig4h" name="Fig4i" name="Fig5a" name="Fig5b" name="Fig5c" name="Fig5d" name="Fig5e" name="Fig5f" name="Fig5g" name="Fig5h" name="FigS1a" name="FigS1b" name="FigS2a" name="FigS2b" name="FigS2c" name="FigS2d" name="FigS3a" name="FigS3b" name="FigS3c" name="FigS3d" name="FigS4"
Shell cwd was reset to
```

**Agent**

I've read everything needed: the full text, Methods, supplement, the paper's code (commit 17fdaee) and the BidirectionallyConnectedCores toolbox (commit 133c7ed). Now I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/mayama-2025.yaml",
 "content": "# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, \"Bridging integrated information theory\n# and the free-energy principle in living neuronal networks\", arXiv preprint,\n# doi:10.48550/arxiv.2510.04084, on dandiset 001611.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-12,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).\n# The file header says \"arXiv v1\", but the page stamp of the text reads \"arXiv:2510.04084v2\n# [q-bio.NC] 29 Jul 2026\", so the text is version 2. It holds the main text, the Methods (sections\n# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,\n# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian\n# model). No figure page was opened; no number below is read from a figure.\n#\n# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_\n# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;\n# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),\n# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse\n# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py\n# (pairwise PhiR, normalisation of the min-cut values, main-complex size, coreness, IQR inside and\n# outside the main complex), Fig5.py (correlations, contrasts, regressions of Table S1 and Figs.\n# S1 to S4), utils.py (meta-analysis, first-against-last-session test, IQR, mutual information) and\n# SourceData.xlsx (one sheet per figure panel, Fig2b to FigS4). The code starts from derivatives\n# (neuronal_responses.npy, psth.npy, pref_spike_series) whose making from the spikes is not\n# published; the panel letters inside Fig4.py run one ahead of the paper's (its \"Fig4c\" is the\n# paper's Fig. 4b, and so on to \"Fig4j\" for Fig. 4i), while the sheets of SourceData.xlsx carry the\n# paper's letters. (2) For complex extraction the paper uses github.com/JunKitazono/\n# BidirectionallyConnectedCores (MATLAB, commit 133c7edb, 2025-05-13; HPC.m finds complexes and main\n# complexes by hierarchical min-cut partitioning, coreness.m gives each vertex the largest min-cut\n# weight of the complexes holding it). The paper's script that calls it on the PhiR matrices is not\n# published; Fig4.py loads its outputs (Phi_R_mc_multitemporal, coreness_multitemporal,\n# inside_main_complex_multitemporal).\n#\n# Data the paper used, as it reports them. Dissociated cortical cultures from E18 Wistar rat embryos\n# (sex not determined) on MaxOne HD-MEAs (26,400 electrodes, up to 1,024 recorded at 20 kHz); 12\n# cultures, 27 experiments, mean 18.4 +/- 6.96 DIV; experiments with severe noise were excluded\n# before analysis. The 32 electrodes with the largest spike amplitudes stimulated (odd amplitude\n# ranks carry o(1) to o(16), even ranks o(17) to o(32)); up to 992 other electrodes recorded. Two\n# hidden binary sources s(1), s(2), each Bernoulli 0.5 per trial; o(1) to o(16) carry s(1) with\n# probability 0.75 and s(2) with 0.25, o(17) to o(32) the reverse; each observation equal to 1 is a\n# biphasic pulse (positive first, 350 mV, 200 us). One experiment is 100 sessions of 256 trials at 1-s\n# intervals with 244 s of rest between sessions; all 2,700 sessions are analysed. Spikes were\n# detected after a 300 to 3000 Hz Butterworth band-pass at 5 SD below zero. Measured variables are\n# the spike times of each recorded electrode, the stimulation times and electrodes, and per trial the\n# two hidden source states and 32 observations. The dandiset's description says it holds the detected\n# spikes of 100 sessions for each of 27 experiments (2,700 files), with stimulation times,\n# stimulation electrodes and recorded electrodes. The paper's derivatives (neuronal responses, PSTH,\n# KLD, preferring electrodes, VFE, Bayesian surprise, accuracy, PhiR matrices, main-complex\n# membership, coreness) are on Zenodo, doi:10.5281/zenodo.19901678 and doi:10.5281/zenodo.20625764;\n# no claim needs them, but they can be used to check intermediate steps.\n#\n# Methods shared by the claims (each criterion names those it uses).\n#   M1. Evoked response r of an electrode in a trial is its spike count 10 to 300 ms after the\n#       stimulation (Methods 5.3). Trials are grouped by state, (s(1), s(2)) in (0,0), (1,0), (0,1),\n#       (1,1).\n#   M2. Preferring electrodes, per experiment (Methods 5.3). The mean r over all (1,0) trials of\n#       all 100 sessions minus the mean over all (0,1) trials; above 0 is s(1)-preferring, below 0\n#       s(2)-preferring. Open detail P. The code (Fig2c-d.py) also drops electrodes whose mean r over\n#       all trials of a session is 0 in any session. Readings (a) the Methods' rule alone (main, as\n#       the Methods come first), (b) the code's rule. Every claim that uses preferring electrodes is\n#       run under both.\n#   M3. FEP quantities (Methods 5.5, settled by Fig3.py). Per trial, x1 and x2 are the mean r over\n#       the s(1)- and s(2)-preferring electrodes; from each state's trials the state's session-1 mean\n#       is subtracted, then each session's mean shift from session 1 (the trend), then the values are\n#       z-scored over all sessions and trials, mapped by x/2 + 1/2 and clipped to [0, 1]. phi = ln of\n#       the mean x (and of 1 minus it) over sessions 1 to 10 for those sessions, and over the\n#       previous session for later ones. W1, W0 are logit of Hebbian sums with a prior of 3000/2 over\n#       3000 per entry, accumulated over the previous sessions only. Bayesian surprise, accuracy and\n#       VFE (surprise minus accuracy) per trial and source with eps = 1e-6 in the logs; a session's\n#       value is the sum over its 256 trials and both sources.\n#   M4. Response IQR (Methods 5.6, Fig3.py and Fig4.py). Network IQR per session, the IQR of x1 over\n#       the trials of each state (raw mean counts, before M3's normalisation), averaged over the 4\n#       states, the same for x2, and the two averaged. Electrode IQR, the IQR of the electrode's r\n#       over each state's trials, averaged over the 4 states.\n#   M5. PhiR graphs (Methods 5.7 and 5.8, settled by Fig4.py). Only stimulated trials ((s(1),\n#       s(2)) not (0,0)). Spikes of each preferring electrode at 1 ms in 10 to 300 ms (290 bins).\n#       For tau in 1, 2, 4, 8, 16, 32, 64 ms, sliding windows of width tau (step 1 ms), the window's\n#       spike sum binarised as above the electrode's median over all windows and trials of the\n#       session; transitions from each window to the next adjacent one (T - 2 tau + 1 per trial),\n#       pooled over trials into a 4 x 4 transition matrix per pair (rows never visited set to 0.25);\n#       PhiR = I(joint past; joint future) - I(X) - I(Y) + the minimum of the four single-pair\n#       mutual informations, natural logarithm.\n#   M6. Complexes (Methods 5.8). Min-cut weight Phi_mc of a vertex set; complexes and main\n#       complexes as defined there, found with HPC.m; per session and tau the largest Phi_mc of the\n#       main complexes, divided by the number of edges n(n - 1)/2 (n preferring electrodes); the\n#       session's Phi_mc is the maximum over tau; main-complex size (vertices in that main complex\n#       over n) and coreness (coreness.m, divided by n(n - 1)/2) at that tau. Open detail C. The\n#       script feeding HPC.m is not published; PhiR can be negative in principle and a min cut needs\n#       non-negative weights. Readings (a) PhiR as computed, (b) negative PhiR set to 0. Both are run\n#       where the graph has negative weights.\n#   M7. Change across sessions (utils.plot_session_transitions). Curves are the mean over the 27\n#       experiments of the change from session 1; the \"final session\" test is a two-sided Wilcoxon\n#       signed-rank test of session 100 against session 1 over the 27 experiments.\n#   M8. Meta-analysis (Methods 5.10, utils.forest_plot). Per experiment a Spearman rho over the 100\n#       sessions; Fisher z with variance (1 + rho^2/2)/(n - 3), n = 100; DerSimonian-Laird tau^2;\n#       random-effects pooled z, two-sided Z-test, back-transformed with tanh; Q and I^2 as in\n#       utils.forest_plot. Regression coefficients are pooled the same way with their squared\n#       standard errors (utils.forest_plot_beta).\n#   M9. Regressions (Methods 5.9, Fig5.py). Within each experiment, OLS with intercept of the\n#       z-scored session Phi_mc on z-scored Bayesian surprise and/or accuracy, with or without the\n#       z-scored session index t (z-scored by its own mean and SD over 1 to 100); the hill test\n#       regresses on t and t^2, where t^2 is the square of the z-scored t.\n#\n# Data from outside the dandiset. None of the claims needs outside data, except the link claim,\n# which compares with the paper's SourceData.xlsx in the code repository at commit 17fdaeeb, and the\n# two theory claims, which are derivations and use no data.\nschema_version: 2\npaper: doi:10.48550/arxiv.2510.04084\nclaims:\n- id: sourcedata-link\n  kind: link\n  statement: The 27 experiments of the dandiset are those of the paper, and the session-wise\n    network response IQR and Bayesian surprise computed from them agree with the values the paper\n    deposited in its Source Data.\n  source: Data availability; Code availability; SourceData.xlsx, sheet Fig3f, in the paper's code\n    repository at commit 17fdaeeb\n  data: with_inputs\n  criterion: The values of sheet Fig3f (experiment, session, resp_iqr, bs) are the comparison.\n    Network IQR (M4) and session Bayesian surprise (M3) are computed for each experiment of the\n    dandiset under preferring-electrode readings (a) and (b) of M2. Each dandiset experiment is\n    paired with the Source Data experiment whose 100 IQR values it matches best (the experiment\n    numbering is not given; Fig2b.py to Fig5.py number experiments by the sorted names of their\n    derivative folders). The link holds (reproduced) when, under one reading, the 27 pairs are one\n    to one and, for at least 25 of them, both IQR and Bayesian surprise agree within 1% in at least\n    95 of the 100 sessions; partially reproduced when 14 to 24 experiments agree; not reproduced\n    otherwise. These thresholds are set here (the paper gives none) to absorb rounding. The reading\n    under which the values match is reported, as it tells which rule of M2 the paper's numbers used.\n- id: fig2b-psth-peak\n  statement: Spike counts after stimulation, averaged over sessions, electrodes and experiments,\n    peak at about 100 to 200 ms, which fixes the 10 to 300 ms evoked-response window.\n  source: Figure 2b; Results, Perceptual inference by neuronal networks, paragraph 1; Methods 5.3\n  quote: Across electrodes and experiments, spike counts peaked around 100-200 ms post-stimulation;\n    thus, the number of spikes within a 10-300 ms window was defined as the evoked response\n  criterion: Per state, the PSTH at 1 ms bins from 10 to 980 ms after stimulation (the range\n    Fig2b.py plots), averaged over sessions and electrodes within an experiment and then over the 27\n    experiments, as in Fig2b.py. The PSTH's electrodes are open (psth.npy is made by unpublished\n    code). Readings (a) all recorded electrodes, (b) the preferring electrodes (M2). Reproduced when,\n    under one reading, the peak of the curve for each stimulated state lies between 100 and 200 ms.\n- id: preferring-electrode-counts\n  statement: Per experiment there were on average 352.0 s(1)-preferring, 353.1 s(2)-preferring and\n    287.7 non-preferring or inactive electrodes (n = 27).\n  source: Methods 5.3, paragraph 2\n  quote: The numbers of s(1)preferring, s(2)-preferring, and nonpreferring/inactive electrodes were\n    352.0 ± 359.3, 353.1 ± 347.5, and 287.7 ± 311.0, respectively (n = 27)\n  expected:\n  - quantity: mean number of s(1)-preferring electrodes per experiment\n    value: 352.0\n    tolerance: 35.2\n  - quantity: mean number of s(2)-preferring electrodes per experiment\n    value: 353.1\n    tolerance: 35.3\n  - quantity: mean number of non-preferring or inactive electrodes per experiment\n    value: 287.7\n    tolerance: 28.8\n  criterion: Electrodes classified by M2; non-preferring or inactive are the recorded electrodes\n    that are not preferring (the three counts add to about 993, the number recorded). Tolerances\n    are 10% of the means; the paper's SDs (359.3, 347.5, 311.0) describe the spread over\n    experiments and would admit any value, so they are not used. Reproduced when all three means\n    are within tolerance under one reading of M2 (a or b); the reading is reported.\n- id: fig2c-kld-increase\n  statement: Across electrodes, the KL divergence between the evoked spike-count distributions of\n    (1,0) and (0,1) trials increased significantly from the first to the final session.\n  source: Figure 2c; Results, Perceptual inference by neuronal networks, paragraph 2; Methods 5.4\n  quote: KLD significantly increased in the final session (Wilcoxon signed-rank test; final session,\n    n = 7,613 electrodes from 27 experiments, ****p = 2.7 × 10−144 < 0.001)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 2.7e-144\n    n: 7,613 electrodes from 27 experiments\n  expected:\n  - quantity: electrodes with a finite KLD in every session, over 27 experiments\n    value: 7613\n    tolerance: 761\n  criterion: As in Fig2c-d.py and Methods 5.4. Per experiment, session and recorded electrode,\n    lambda(1,0) and lambda(0,1) are the session's mean evoked counts (M1) in (1,0) and (0,1)\n    trials, and KLD = lambda(1,0) ln(lambda(1,0)/lambda(0,1)) + lambda(0,1) - lambda(1,0).\n    Electrodes with a zero lambda in any session are left out (the paper's \"converged\"\n    electrodes). The change of KLD from session 1 to session 100, pooled over the electrodes of all\n    experiments, is tested against zero by a two-sided Wilcoxon signed-rank test. Reproduced when\n    the median change is positive with p < 0.001 and the electrode count is within tolerance;\n    partially reproduced when the increase is significant but the count is outside tolerance.\n- id: fig2d-s1-selective-growth\n  statement: In s(1)-preferring electrodes, the mean evoked response grew more from the first to\n    the final session in trials with s(1) = 1 than in trials with s(1) = 0.\n  source: Figure 2d; Results, Perceptual inference by neuronal networks, paragraph 2\n  quote: Responses when s(1) = 1 grew significantly more than those when s(1) = 0 (Wilcoxon\n    signed-rank test; final session, n = 27, ***p = 2.5 × 10−3 < 0.005)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 2.5e-3\n    n: 27 experiments\n  criterion: As in Fig2c-d.py. Per experiment and session, the mean evoked count (M1) over the\n    s(1)-preferring electrodes (M2) and over trials with s(1) = 1 (states (1,0) and (1,1)), and over\n    trials with s(1) = 0; each minus its session-1 value. Session-100 changes with s(1) = 1 against\n    s(1) = 0, two-sided Wilcoxon signed-rank test over the 27 experiments. Reproduced when the\n    s(1) = 1 change is larger with p < 0.05 under the reading of M2 used (both are reported).\n  depends_on:\n  - preferring-electrode-counts\n- id: fig3bcd-vfe-down-bs-acc-up\n  statement: Across sessions variational free energy decreased while Bayesian surprise and accuracy\n    increased, each significantly by the final session; accuracy increased more than Bayesian\n    surprise, so VFE (surprise minus accuracy) fell.\n  source: Figure 3b to 3d; Results, Canonical neural network and variational Bayesian inference,\n    paragraph 1\n  quote: Across experiments, VFE decreased, whereas both Bayesian surprise and accuracy increased\n    significantly (Fig.3b-3d) ... Since accuracy increased more strongly than Bayesian surprise,\n    VFE-which is the latter minus the former-decreased across sessions\n  statistics:\n  - about: VFE, session 100 against session 1\n    test: Wilcoxon signed-rank test\n    p: 1.4e-3\n    n: 27 experiments\n  - about: Bayesian surprise, session 100 against session 1\n    test: Wilcoxon signed-rank test\n    p: 6.0e-4\n    n: 27 experiments\n  - about: accuracy, session 100 against session 1\n    test: Wilcoxon signed-rank test\n    p: 1.5e-8\n    n: 27 experiments\n  criterion: Session VFE, Bayesian surprise and accuracy by M3; each tested by M7. Reproduced when\n    VFE falls and both Bayesian surprise and accuracy rise from session 1 to session 100, each with\n    p < 0.05 by the Wilcoxon test, under one reading of M2; partially reproduced when two of the\n    three hold. The mean changes of the three and the p-values are reported.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig3e-source-specific-surprise\n  statement: Bayesian surprise is selectively larger for the source that is currently on, the s(1)\n    component in (1,0) trials and the s(2) component in (0,1) trials.\n  source: Figure 3e; Results, Canonical neural network and variational Bayesian inference,\n    paragraph 1\n  quote: For (1, 0), the s(1) Bayesian surprise was significantly greater than the s(2) Bayesian\n    surprise (two-sided binomial test on the sign of paired differences; k = 1,712, n = 2,700, p =\n    1.6 × 10−44). Conversely, for (0, 1), the s(2) Bayesian surprise was significantly greater\n    (k = 1,487, n = 2,700, p = 1.5 × 10−7)\n  statistics:\n  - about: (1,0) trials, s(1) against s(2) surprise\n    test: two-sided binomial test on the sign of paired differences\n    statistic: k = 1,712\n    p: 1.6e-44\n    n: 2,700 sessions\n  - about: (0,1) trials, s(2) against s(1) surprise\n    test: two-sided binomial test on the sign of paired differences\n    statistic: k = 1,487\n    p: 1.5e-7\n    n: 2,700 sessions\n  expected:\n  - quantity: sessions with s(1) surprise above s(2) surprise in (1,0) trials\n    value: 1712\n    tolerance: 171\n  - quantity: sessions with s(2) surprise above s(1) surprise in (0,1) trials\n    value: 1487\n    tolerance: 149\n  criterion: Per session, the mean over (1,0) trials of the per-trial Bayesian surprise of source 1\n    and of source 2 (M3; as Fig3.py's states_Bayesian_surprise), and the same over (0,1) trials.\n    The binomial test is not in the code; k is read as the number of sessions in which the\n    on-source's surprise is the larger, tested against 0.5 over 2,700 sessions (ties, if any, are\n    dropped, a standard choice). Reproduced when both tests give p < 0.05 in the stated direction\n    and both k are within tolerance; partially reproduced when the directions hold with p < 0.05\n    but a k is outside tolerance.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig3fg-iqr-tracks-surprise\n  statement: Session-wise Bayesian surprise is strongly and positively correlated with response\n    diversity, the session-wise IQR of evoked activity (meta-analytic mean rho 0.777).\n  source: Figure 3f and 3g; Results, Canonical neural network and variational Bayesian inference,\n    paragraph 1\n  quote: Moreover, Bayesian surprise was strongly coupled to response diversity quantified by the\n    session-wise interquartile range (IQR) of evoked activity (mean ρ = 0.777, 95% CI [0.679,\n    0.848]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.777, tau^2 = 0.298, Q = 626.7, I^2 = 95.9\n    p: 4.4e-22\n    ci:\n      level: 0.95\n      low: 0.679\n      high: 0.848\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, network response IQR against Bayesian surprise\n    value: 0.777\n    tolerance: 0.098\n  criterion: Network IQR by M4, session Bayesian surprise by M3, pooled by M8. The tolerance is the\n    distance to the farther bound of the paper's 95% CI, and the value must lie inside [0.679,\n    0.848]. Reproduced when the pooled rho is in that interval with p < 0.05; partially reproduced\n    when it is positive with p < 0.05 but outside the interval.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4b-phi-final-increase\n  statement: The session-wise integrated-information proxy Phi_mc (maximised over tau) was\n    significantly higher in the final session than in the first.\n  source: Figure 4b legend\n  quote: The final-session increase was significant (Wilcoxon signed-rank test; final session, n =\n    27, *p = 4.1 × 10−2 < 0.05)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 4.1e-2\n    n: 27 experiments\n  criterion: Phi_mc per session by M5 and M6, tested by M7. Reproduced when session 100 exceeds\n    session 1 with p < 0.05 under a reading of M2 and of C; the result under every reading is\n    reported.\n  depends_on:\n  - preferring-electrode-counts\n- id: figs4-phi-hill-shaped\n  statement: Phi_mc follows a hill-shaped, concave-down trajectory across sessions; the pooled\n    coefficient of squared session in within-experiment regressions is significantly negative.\n  source: Figure 4b; Results, Integrated information and informational cores, paragraphs 2 and 3;\n    Supplementary Figure S4\n  quote: The pooled coefficient is significantly negative ... The coefficient was negative in 21/27\n    experiments and significantly negative in 15/27 experiments. The estimated quadratic vertices\n    -βt/2βt2 were, after removing the effect of z-scoring of t, found to fall between sessions 1\n    and 100 in 17/27 experiments\n  statistics:\n  - test: random-effects meta-analysis of the t^2 coefficient, two-sided Z-test\n    statistic: beta = -0.222, Q = 1084.5, tau^2 = 0.0739, I^2 = 97.6\n    p: 3.7e-5\n    ci:\n      level: 0.95\n      low: -0.328\n      high: -0.117\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled standardized t^2 coefficient\n    value: -0.222\n    tolerance: 0.106\n  - quantity: experiments with a negative t^2 coefficient\n    value: 21\n    tolerance: 2.1\n  - quantity: experiments with a significantly negative t^2 coefficient (p < 0.05)\n    value: 15\n    tolerance: 1.5\n  - quantity: experiments whose vertex lies between sessions 1 and 100\n    value: 17\n    tolerance: 1.7\n  criterion: Session Phi_mc by M5 and M6, regressed by M9 on z-scored t and its square, the t^2\n    coefficients pooled by M8, as in Fig5.py. The vertex is -b1/(2 b2) mapped back to sessions by\n    the mean and SD of t. The tolerance of the pooled coefficient is the distance to the farther\n    bound of the paper's 95% CI; counts use 10%. Reproduced when the pooled coefficient is negative\n    with p < 0.05 and inside [-0.328, -0.117], and the three counts are within tolerance; partially\n    reproduced when the pooled coefficient is significantly negative but a value is outside\n    tolerance.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4c-hill-at-each-tau\n  statement: Qualitatively similar rise-and-fall trajectories of Phi_mc appear when each temporal\n    scale tau is analysed separately, so the hill shape is not only a product of choosing tau per\n    session.\n  source: Figure 4c; Results, Integrated information and informational cores, paragraph 2\n  quote: Qualitatively similar rise-and-fall patterns were also observed when each temporal scale\n    was analyzed separately (Fig.4c), suggesting that the trajectory was not solely driven by the\n    session-wise selection of τ\n  criterion: Phi_mc per session at each fixed tau (M5, M6 without the maximum over tau). The paper\n    shows the mean change from session 1 (M7) and gives no test. Measures set here from the paper's\n    own tools, (i) the mean-change curve peaks at an interior session (not in sessions 1 to 10 nor\n    91 to 100) and its session-100 value is below its peak, and (ii) the pooled t^2 coefficient of\n    the Supplementary Figure S4 method (M9, M8) is negative. The share of scales that must show it\n    is open. Readings (a) all seven scales, (b) a majority (at least 4 of 7). Reproduced when (i)\n    holds under reading (a) or (b); (ii) is reported alongside. The curves are reported for every\n    tau.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4d-main-complex-size-hill\n  statement: The size of the main complex, as a fraction of the graph, followed an expansion and\n    contraction across sessions similar to Phi_mc.\n  source: Figure 4d; Results, Integrated information and informational cores, paragraph 3\n  quote: Main-complex size followed a similar expansion-contraction profile (Fig.4d)\n  criterion: Main-complex size at the tau maximising Phi_mc (M6), as a change from session 1\n    averaged over experiments (M7, no test in the paper). Measures as in fig4c-hill-at-each-tau,\n    (i) the mean-change curve peaks at an interior session (not in sessions 1 to 10 nor 91 to 100)\n    and its session-100 value is below the peak, and (ii) the pooled t^2 coefficient by the\n    Supplementary Figure S4 method is negative. Reproduced when (i) holds; (ii) is reported.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4ef-phi-scales-with-size\n  statement: Phi_mc scaled positively with main-complex size (meta-analytic mean rho 0.286).\n  source: Figure 4e and 4f; Results, Integrated information and informational cores, paragraph 3\n  quote: scaled positively with maincomplex size (mean ρ = 0.286, 95% CI [0.077, 0.471]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.286, Q = 734.2, I^2 = 96.5, tau^2 = 0.318\n    p: 7.8e-3\n    ci:\n      level: 0.95\n      low: 0.077\n      high: 0.471\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, Phi_mc against main-complex size\n    value: 0.286\n    tolerance: 0.209\n  criterion: Phi_mc and main-complex size by M6, pooled by M8. The tolerance is the distance to the\n    farther bound of the paper's 95% CI. Reproduced when the pooled rho is positive with p < 0.05\n    and inside [0.077, 0.471]; partially reproduced when positive and significant but outside it.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4gh-iqr-tracks-coreness\n  statement: Response diversity increased with mean coreness; the session-wise mean electrode IQR\n    correlated positively with mean coreness (meta-analytic mean rho 0.709).\n  source: Figure 4g and 4h; Results, Integrated information and informational cores, paragraph 3\n  quote: Response diversity also increased with mean coreness (mean ρ = 0.709, 95% CI [0.531,\n    0.827]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.709, Q = 1239.2, I^2 = 97.9, tau^2 = 0.594\n    p: 3.4e-9\n    ci:\n      level: 0.95\n      low: 0.531\n      high: 0.827\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, mean electrode IQR against mean coreness\n    value: 0.709\n    tolerance: 0.178\n  criterion: Electrode IQR (M4) and normalised coreness (M6) of each preferring electrode, each\n    averaged over the preferring electrodes per session, as in Fig4.py (the legend says \"across\n    all electrodes\"; the graph holds only preferring electrodes), pooled by M8. The tolerance is\n    the distance to the farther bound of the paper's 95% CI. Reproduced when the pooled rho is\n    positive with p < 0.05 and inside [0.531, 0.827]; partially reproduced when positive and\n    significant but outside it.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig4i-iqr-inside-main-complex\n  statement: The mean response IQR of electrodes inside the main complex was significantly larger\n    than that of electrodes outside it.\n  source: Figure 4i legend; Results, Integrated information and informational cores, paragraph 3\n  quote: The mean IQR inside the main complex was significantly larger (Wilcoxon signed-rank test;\n    n = 2,700, ****p = 4.0×10−70 < 0.001)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 4.0e-70\n    n: 2,700 session pairs\n  criterion: Per session, the mean electrode IQR (M4) over preferring electrodes inside the main\n    complex (M6) and over those outside; the 2,700 session pairs pooled over experiments, two-sided\n    Wilcoxon signed-rank test, as in Fig4.py. Sessions whose main complex holds every vertex have\n    no outside value; the paper reports n = 2,700, so none is expected; any such session is dropped\n    and counted. Reproduced when inside exceeds outside with p < 0.001.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig5ab-phi-vfe-weak-positive\n  statement: Phi_mc showed a modest, heterogeneous but significantly positive correlation with\n    variational free energy across sessions (meta-analytic mean rho 0.360).\n  source: Figure 5a and 5b; Results, Integrated information during perceptual inference under the\n    FEP, paragraph 1\n  quote: accuracy and VFE showed more modest and heterogeneous positive associations (Φmc R -VFE\n    mean ρ = 0.360, 95% CI [0.013, 0.629]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.360, Q = 1996.6, I^2 = 98.7, tau^2 = 0.918\n    p: 4.2e-2\n    ci:\n      level: 0.95\n      low: 0.013\n      high: 0.629\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, VFE against Phi_mc\n    value: 0.360\n    tolerance: 0.347\n  criterion: Session VFE (M3) and Phi_mc (M6), pooled by M8. The tolerance is the distance to the\n    farther bound of the paper's 95% CI. Reproduced when the pooled rho is positive with p < 0.05\n    and inside [0.013, 0.629]; partially reproduced when it is positive and inside the interval but\n    p >= 0.05; not reproduced otherwise.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig5cd-phi-bayesian-surprise\n  statement: Phi_mc correlated strongly and positively with Bayesian surprise across sessions\n    (meta-analytic mean rho 0.886).\n  source: Figure 5c and 5d; Results, Integrated information during perceptual inference under the\n    FEP, paragraph 1\n  quote: Bayesian surprise showed the most robust positive association with Φmc R across\n    experiments ... Bayesian surprise mean ρ = 0.886, 95% CI [0.810, 0.933]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.886, Q = 1043.4, I^2 = 97.5, tau^2 = 0.532\n    p: 5.0e-23\n    ci:\n      level: 0.95\n      low: 0.810\n      high: 0.933\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, Bayesian surprise against Phi_mc\n    value: 0.886\n    tolerance: 0.076\n  criterion: Session Bayesian surprise (M3) and Phi_mc (M6), pooled by M8. The tolerance is the\n    distance to the farther bound of the paper's 95% CI. Reproduced when the pooled rho is positive\n    with p < 0.05 and inside [0.810, 0.933]; partially reproduced when positive and significant but\n    outside it.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig5ef-phi-accuracy-weak-positive\n  statement: Phi_mc showed a modest, heterogeneous but significantly positive correlation with\n    accuracy (meta-analytic mean rho 0.378), with negative correlations in 7 of 27 experiments.\n  source: Figure 5e and 5f; Results, Integrated information during perceptual inference under the\n    FEP, paragraph 1; Discussion 3.3\n  quote: Accuracy mean ρ = 0.378, 95% CI [0.029, 0.645], Q = 2027.4, I2 = 98.7, τ 2 = 0.942, and\n    p = 3.4×10−2 ... 7/27 experiments exhibited negative correlations\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.378, Q = 2027.4, I^2 = 98.7, tau^2 = 0.942\n    p: 3.4e-2\n    ci:\n      level: 0.95\n      low: 0.029\n      high: 0.645\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, accuracy against Phi_mc\n    value: 0.378\n    tolerance: 0.349\n  - quantity: experiments with a negative Spearman rho\n    value: 7\n    tolerance: 0.7\n  criterion: Session accuracy (M3) and Phi_mc (M6), pooled by M8. The tolerance of rho is the\n    distance to the farther bound of the paper's 95% CI; the count's 10% tolerance admits 7 alone.\n    Reproduced when the pooled rho is positive with p < 0.05 and inside [0.029, 0.645] and 7\n    experiments have rho < 0; partially reproduced when the pooled rho holds and the count is 5 to\n    9; not reproduced otherwise.\n  depends_on:\n  - preferring-electrode-counts\n- id: fig5-surprise-strongest\n  statement: Of the three FEP quantities, Bayesian surprise has the strongest and most consistent\n    association with Phi_mc; its associations with accuracy and VFE are weaker and more\n    heterogeneous.\n  source: Results, Integrated information during perceptual inference under the FEP, paragraph 1;\n    Figure 5b, 5d and 5f\n  quote: Thus, integrated information was most consistently associated with belief updating,\n    whereas its positive relationships with accuracy and VFE were weaker and more heterogeneous\n  criterion: From the three meta-analyses of fig5ab-phi-vfe-weak-positive,\n    fig5cd-phi-bayesian-surprise and fig5ef-phi-accuracy-weak-positive (M8). \"Strongest\" is read as\n    the larger pooled rho and \"more consistent\" as the smaller between-experiment tau^2, as the\n    paper reports both (0.886 and 0.532 against 0.360, 0.918 and 0.378, 0.942). Reproduced when the\n    Bayesian-surprise pooled rho exceeds both others and its tau^2 is below both; partially\n    reproduced when only the rho order holds. The number of experiments with rho > 0.3 for each\n    quantity (the colouring of Figure 5a, 5c, 5e) is reported.\n  depends_on:\n  - fig5ab-phi-vfe-weak-positive\n  - fig5cd-phi-bayesian-surprise\n  - fig5ef-phi-accuracy-weak-positive\n- id: tables1-regressions\n  statement: In within-experiment regressions of Phi_mc, Bayesian surprise had more consistent\n    positive coefficients than accuracy in univariate and multivariable models, with and without\n    session index, and models with Bayesian surprise explained more variance than models with\n    accuracy alone.\n  source: Supplementary Table S1 and Supplementary Figure S1; Results, Integrated information\n    during perceptual inference under the FEP, paragraph 2\n  quote: Bayesian surprise showed more consistent positive coefficients than accuracy in both\n    univariate and multivariable models, and models containing Bayesian surprise generally\n    accounted for more session-wise variation in Φmc R than the corresponding accuracy-only models\n  expected:\n  - quantity: median R^2, Phi ~ BS\n    value: 0.735\n    tolerance: 0.074\n  - quantity: median beta_BS, Phi ~ BS\n    value: 0.858\n    tolerance: 0.086\n  - quantity: experiments with beta_BS > 0, Phi ~ BS\n    value: 27\n    tolerance: 2.7\n  - quantity: experiments with p_BS < 0.05, Phi ~ BS\n    value: 27\n    tolerance: 2.7\n  - quantity: median R^2, Phi ~ Acc\n    value: 0.359\n    tolerance: 0.036\n  - quantity: median beta_Acc, Phi ~ Acc\n    value: 0.473\n    tolerance: 0.047\n  - quantity: experiments with beta_Acc > 0, Phi ~ Acc\n    value: 18\n    tolerance: 1.8\n  - quantity: experiments with p_Acc < 0.05, Phi ~ Acc\n    value: 22\n    tolerance: 2.2\n  - quantity: median R^2, Phi ~ BS + Acc\n    value: 0.809\n    tolerance: 0.081\n  - quantity: median beta_BS, Phi ~ BS + Acc\n    value: 0.829\n    tolerance: 0.083\n  - quantity: experiments with beta_BS > 0, Phi ~ BS + Acc\n    value: 26\n    tolerance: 2.6\n  - quantity: experiments with p_BS < 0.05, Phi ~ BS + Acc\n    value: 26\n    tolerance: 2.6\n  - quantity: median beta_Acc, Phi ~ BS + Acc\n    value: -0.124\n    tolerance: 0.012\n  - quantity: experiments with beta_Acc > 0, Phi ~ BS + Acc\n    value: 12\n    tolerance: 1.2\n  - quantity: experiments with p_Acc < 0.05, Phi ~ BS + Acc\n    value: 23\n    tolerance: 2.3\n  - quantity: median R^2, Phi ~ BS + t\n    value: 0.788\n    tolerance: 0.079\n  - quantity: median beta_BS, Phi ~ BS + t\n    value: 0.696\n    tolerance: 0.070\n  - quantity: experiments with beta_BS > 0, Phi ~ BS + t\n    value: 27\n    tolerance: 2.7\n  - quantity: experiments with p_BS < 0.05, Phi ~ BS + t\n    value: 27\n    tolerance: 2.7\n  - quantity: median R^2, Phi ~ Acc + t\n    value: 0.661\n    tolerance: 0.066\n  - quantity: median beta_Acc, Phi ~ Acc + t\n    value: 0.135\n    tolerance: 0.014\n  - quantity: experiments with beta_Acc > 0, Phi ~ Acc + t\n    value: 15\n    tolerance: 1.5\n  - quantity: experiments with p_Acc < 0.05, Phi ~ Acc + t\n    value: 19\n    tolerance: 1.9\n  - quantity: median R^2, Phi ~ BS + Acc + t\n    value: 0.838\n    tolerance: 0.084\n  - quantity: median beta_BS, Phi ~ BS + Acc + t\n    value: 0.685\n    tolerance: 0.069\n  - quantity: experiments with beta_BS > 0, Phi ~ BS + Acc + t\n    value: 27\n    tolerance: 2.7\n  - quantity: experiments with p_BS < 0.05, Phi ~ BS + Acc + t\n    value: 26\n    tolerance: 2.6\n  - quantity: median beta_Acc, Phi ~ BS + Acc + t\n    value: -0.106\n    tolerance: 0.011\n  - quantity: experiments with beta_Acc > 0, Phi ~ BS + Acc + t\n    value: 10\n    tolerance: 1.0\n  - quantity: experiments with p_Acc < 0.05, Phi ~ BS + Acc + t\n    value: 15\n    tolerance: 1.5\n  criterion: The six models of M9 per experiment, as in Fig5.py (statsmodels OLS; medians over the\n    27 experiments; p from the OLS t-test). Tolerances are 10% of each value (a count of 27 cannot\n    exceed 27). The pattern is that, in each model holding both, more experiments have beta_BS > 0\n    than beta_Acc > 0 and the median beta_BS exceeds the median beta_Acc; across models, the\n    median beta_BS exceeds the median beta_Acc of the matching single-predictor model (Phi ~ BS\n    against Phi ~ Acc, Phi ~ BS + t against Phi ~ Acc + t); and the median R^2 of Phi ~ BS exceeds\n    that of Phi ~ Acc, with and without t, and the difference R^2(BS) - R^2(Acc) is positive in\n    most experiments (Supplementary Figure S1a). Reproduced when the pattern holds and at least\n    80% of the 30 values are within tolerance; partially reproduced when the pattern holds with\n    fewer values within tolerance; not reproduced when the pattern fails.\n  depends_on:\n  - preferring-electrode-counts\n- id: figs2-surprise-coefficients-positive\n  statement: Pooled over experiments, the standardized Bayesian-surprise coefficient for Phi_mc was\n    positive in all four models that hold it, including those with accuracy and session index.\n  source: Supplementary Figure S2; Results, Integrated information during perceptual inference\n    under the FEP, paragraph 2\n  quote: The pooled Bayesian-surprise coefficient was positive in all models\n  statistics:\n  - about: Phi ~ BS\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.829, Q = 177.3, tau^2 = 0.010, I^2 = 85.3\n    p: 8.4e-309\n    ci:\n      level: 0.95\n      low: 0.785\n      high: 0.872\n  - about: Phi ~ BS + Acc\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.782, Q = 635.9, tau^2 = 0.061, I^2 = 95.9\n    p: 4.9e-55\n    ci:\n      level: 0.95\n      low: 0.684\n      high: 0.880\n  - about: Phi ~ BS + t\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.696, Q = 437.4, tau^2 = 0.060, I^2 = 94.1\n    p: 6.3e-43\n    ci:\n      level: 0.95\n      low: 0.596\n      high: 0.795\n  - about: Phi ~ BS + Acc + t\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.694, Q = 464.2, tau^2 = 0.078, I^2 = 94.4\n    p: 6.4e-34\n    ci:\n      level: 0.95\n      low: 0.582\n      high: 0.806\n  expected:\n  - quantity: pooled beta_BS, Phi ~ BS\n    value: 0.829\n    tolerance: 0.044\n  - quantity: pooled beta_BS, Phi ~ BS + Acc\n    value: 0.782\n    tolerance: 0.098\n  - quantity: pooled beta_BS, Phi ~ BS + t\n    value: 0.696\n    tolerance: 0.100\n  - quantity: pooled beta_BS, Phi ~ BS + Acc + t\n    value: 0.694\n    tolerance: 0.112\n  criterion: Coefficients and standard errors from the M9 models, pooled by M8 as in\n    utils.forest_plot_beta. Each tolerance is the distance to the farther bound of the paper's 95%\n    CI. Reproduced when all four pooled coefficients are positive with p < 0.05 and inside their\n    intervals; partially reproduced when all four are positive and significant but one or more lie\n    outside.\n  depends_on:\n  - preferring-electrode-counts\n- id: figs3-accuracy-coefficients-weaker\n  statement: The pooled standardized accuracy coefficient was weaker and more heterogeneous than\n    the Bayesian-surprise coefficient, not significant in three models and slightly negative in\n    the model with Bayesian surprise and session index.\n  source: Supplementary Figure S3; Results, Integrated information during perceptual inference\n    under the FEP, paragraph 2\n  quote: The pooled accuracy coefficient was weaker and more heterogeneous than the\n    Bayesian-surprise coefficient\n  statistics:\n  - about: Phi ~ Acc\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.252, Q = 328.3, tau^2 = 0.609, I^2 = 99.3\n    p: 9.5e-2\n    ci:\n      level: 0.95\n      low: -0.044\n      high: 0.548\n  - about: Phi ~ BS + Acc\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = -0.072, Q = 961.2, tau^2 = 0.093, I^2 = 97.3\n    p: 0.235\n    ci:\n      level: 0.95\n      low: -0.192\n      high: 0.047\n  - about: Phi ~ Acc + t\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = 0.020, Q = 1042.6, tau^2 = 0.149, I^2 = 97.5\n    p: 0.799\n    ci:\n      level: 0.95\n      low: -0.132\n      high: 0.172\n  - about: Phi ~ BS + Acc + t\n    test: random-effects meta-analysis, two-sided Z-test\n    statistic: beta = -0.106, Q = 560.8, tau^2 = 0.059, I^2 = 95.4\n    p: 3.5e-2\n    ci:\n      level: 0.95\n      low: -0.205\n      high: -0.008\n  expected:\n  - quantity: pooled beta_Acc, Phi ~ Acc\n    value: 0.252\n    tolerance: 0.296\n  - quantity: pooled beta_Acc, Phi ~ BS + Acc\n    value: -0.072\n    tolerance: 0.120\n  - quantity: pooled beta_Acc, Phi ~ Acc + t\n    value: 0.020\n    tolerance: 0.152\n  - quantity: pooled beta_Acc, Phi ~ BS + Acc + t\n    value: -0.106\n    tolerance: 0.099\n  criterion: As in figs2-surprise-coefficients-positive, for the accuracy coefficient. Each\n    tolerance is the distance to the farther bound of the paper's 95% CI. Reproduced when each\n    pooled accuracy coefficient is below the pooled Bayesian-surprise coefficient of the same\n    model (or, for the single-predictor models, of Phi ~ BS and Phi ~ BS + t), its tau^2 is above\n    the matching Bayesian-surprise tau^2, the first three are not significant (p >= 0.05) and all\n    four lie inside their intervals; partially reproduced when the order of coefficients holds\n    but a significance or interval condition fails.\n  depends_on:\n  - figs2-surprise-coefficients-positive\n- id: fig5gh-coreness-contrast-tracks-surprise-contrast\n  statement: The contrast in coreness between s(1)- and s(2)-preferring electrodes tracked the\n    contrast between source-specific Bayesian surprise (meta-analytic mean rho 0.441).\n  source: Figure 5g and 5h; Results, Integrated information during perceptual inference under the\n    FEP, paragraph 3\n  quote: Finally, the contrast in coreness between s(1)- and s(2)-preferring electrodes tracked the\n    contrast in source-specific Bayesian surprise (mean ρ = 0.441, 95% CI [0.275, 0.581]\n  statistics:\n  - test: random-effects meta-analysis of Spearman correlations, two-sided Z-test\n    statistic: mean rho = 0.441, Q = 611.3, I^2 = 95.7, tau^2 = 0.268\n    p: 5.9e-9\n    ci:\n      level: 0.95\n      low: 0.275\n      high: 0.581\n    n: 27 experiments of 100 sessions\n  expected:\n  - quantity: pooled Spearman rho, coreness contrast against Bayesian-surprise contrast\n    value: 0.441\n    tolerance: 0.166\n  criterion: As in Fig5.py. Bayesian-surprise contrast per session (S1 - S2)/(S1 + S2), S the sum\n    over trials of each source's surprise (M3); coreness contrast (C1 - C2)/(C1 + C2), C the mean\n    normalised coreness (M6) over s(1)- and over s(2)-preferring electrodes; pooled by M8. The\n    tolerance is the distance to the farther bound of the paper's 95% CI. Reproduced when the\n    pooled rho is positive with p < 0.05 and inside [0.275, 0.581]; partially reproduced when\n    positive and significant but outside it.\n  depends_on:\n  - preferring-electrode-counts\n- id: theory-shared-critical-mode\n  statement: In an Ising neural Bayesian model with a naive mean-field approximation, Bayesian\n    surprise and an atomic-partition integrated-information proxy are both amplified by the same\n    factor 1/(1 - lambda) near a positive critical mode, so they can covary.\n  source: Results, Theoretical interpretation, shared critical modes; Supplementary Note, Shared\n    amplification under positive near-critical modes\n  quote: Both quantities are therefore amplified by the same effective critical factor\n  data: elsewhere\n  where: No data; an analytical derivation in the Supplementary Note of the paper (arXiv\n    2510.04084v2, pages 36 to 42)\n  criterion: A derivation, not tested on data. It is checked, if at all, by following the algebra\n    of the Supplementary Note (mean-field susceptibility, second-order expansion of the KL\n    divergence, Lyapunov solution of the linear-Gaussian proxy) and confirming the two leading\n    terms near lambda = 1.\n- id: theory-hill-shaped-eigenvalue\n  statement: In the same model, the dominant eigenvalue, and with it the integrated-information\n    proxy, rises while learning strengthens effective coupling and falls once responses stabilise\n    toward plus or minus 1, giving a rise, a peak and a lower plateau.\n  source: Results, Theoretical interpretation, shared critical modes, last paragraph; Supplementary\n    Note, Hill-shaped trajectory of Phi through learning\n  quote: This provides a possible mechanism by which integrated information can rise during\n    connectivity development and fall after response stabilization\n  data: elsewhere\n  where: No data; an analytical derivation in the Supplementary Note of the paper (arXiv\n    2510.04084v2, pages 42 to 44)\n  criterion: A derivation, not tested on data. It may be checked on the one-dimensional example\n    of the Supplementary Note (m = tanh(Jm), lambda = J(1 - m^2)), where lambda rises with J up to\n    J = 1 and falls on the ordered branch.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/mayama-2025.yaml paper/10.48550-arxiv.2510.04084.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Four quotes need fixing: the count sentence uses "s(1)-preferring", and the Fig. 5 quotes ran across a "Φmc R –VFE:" label. I'm cutting those quotes at the label.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/mayama-2025.yaml'
s=open(p).read()
rep=[("quote: The numbers of s(1)preferring, s(2)-preferring, and nonpreferring/inactive electrodes were","quote: The numbers of s(1)-preferring, s(2)-preferring, and nonpreferring/inactive electrodes were"),
("accuracy and VFE showed more modest and heterogeneous positive associations (Φmc R -VFE\n    mean ρ = 0.360","accuracy and VFE showed more modest and heterogeneous positive associations ...\n    mean ρ = 0.360"),
("experiments ... Bayesian surprise mean ρ = 0.886","experiments ... mean ρ = 0.886"),
("  quote: Accuracy mean ρ = 0.378","  quote: mean ρ = 0.378")]
for a,b in rep:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/mayama-2025.yaml paper/10.48550-arxiv.2510.04084.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=claims/mayama-2025.yaml; grep -n "—" $f; grep -ni "rather" $f; python3 - <<'EOF'
import yaml,re
d=yaml.safe_load(open('claims/mayama-2025.yaml'))
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,f'{path}[{i}]')
    elif isinstance(o,str) and ': ' in o: print('COLON',path,o[:80])
walk(d)
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
EOF
git status --short
```

```
25 24 16 25 14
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
?? claims/mayama-2025.yaml
?? scripts
```

**Agent**

I wrote `claims/mayama-2025.yaml` and the quote checker passes it (`claims_check.py` reports 0 problems). Nothing is committed.

**Text read.** The arXiv preprint, from its PDF text, which includes the main text, Methods, data and code statements, and the supplement (Table S1, Figs. S1 to S4, and the Supplementary Note on the Ising model). The file header says v1, but the page stamp reads "v2, 29 Jul 2026", so I recorded it as v2. I opened no figure pages.

**Code read.**
- The paper's analysis code on GitHub (yunipoke/…, commit 17fdaeeb), which includes `SourceData.xlsx`.
- The complex-extraction toolbox the paper links, JunKitazono/BidirectionallyConnectedCores (commit 133c7edb).

**Claims.** 25 in total: 22 findings, 1 link claim and 2 theory claims.
- **Quotes:** 24 claims have one. The link claim has none.
- **Statistics:** 16 claims carry them, 57 values in all.
- **Expected values:** 14 claims, with tolerances from the paper's 95% CIs where it gives one, otherwise 10%.
- **Criteria:** all 25 have one.
- **Data:** 22 use the dandiset alone. The link claim compares the dandiset with the code repo's `SourceData.xlsx`. The two theory claims are derivations from the supplement and use no data.

**Details the paper leaves open, with the readings named:**
- **Preferring electrodes:** (a) the Methods' rule, the sign of the (1,0) minus (0,1) mean response (main reading); (b) the code's rule, which also drops electrodes whose mean response is zero in any session. Every dependent claim is run under both. The link claim and the electrode-count claim can show which one the paper used.
- **Electrodes behind the PSTH in Fig. 2b:** (a) all recorded electrodes; (b) only the preferring electrodes.
- **Negative ΦR edge weights before the min cut:** (a) used as computed; (b) set to 0. The script that feeds the toolbox is not published.
- **"Qualitatively similar" hill at each fixed τ (Fig. 4c):** the paper gives no test. A curve counts as a hill if it peaks at an interior session and ends below the peak, required (a) at all 7 scales or (b) at a majority. The Fig. S4 quadratic test is reported alongside. Fig. 4d (main-complex size) gets the same treatment.
- **Smaller choices set and named as such:**
  - The binomial test of Fig. 3e is not in the code: k is read as the number of sessions where the on-source's surprise is larger, with ties dropped.
  - Sessions whose main complex holds every electrode have no "outside" value; any such session is dropped and counted.
  - For the link claim, the matching thresholds and how experiments are paired are set by me.
  - What "strongest and most consistent" means in Fig. 5 is read as the larger pooled ρ and the smaller τ².

**Missing from the paper.** Nothing a claim needs is missing from the text. Two gaps in the code: the step that turns the spikes into the derivatives the scripts start from is not published, and neither is the script that runs complex extraction. The Methods and code fix their content, except for the open details above. The panel letters inside `Fig4.py` run one ahead of the paper's (its "Fig4c" is the paper's Fig. 4b); I noted this in the file's opening comment.

## End of run

26 turns, 5 minutes, $2.34 at API prices, result: success.
