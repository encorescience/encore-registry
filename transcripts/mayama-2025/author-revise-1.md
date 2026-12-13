# mayama-2025 · author-revise-1 · run 49013118458

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mayama-2025/verifier-1-report.md; ls entries/mayama-2025 entries/mayama-2025/*; wc -l docs/protocol.md
```

```
Sat Dec 12 19:08:24 UTC 2026
**A. Outcomes** (25 claims in the claims file)

| Claim | My outcome | Reason |
|---|---|---|
| sourcedata-link | reproduced | Under reading (b) of M2, all 27 pairs are one to one, with experiment number equal to Source Data number. IQR and Bayesian surprise (BS) agree within 1% in 100/100 sessions for all 27; the largest relative error is 3e-5 (cell 22). Under reading (a) only 4/27 agree, so the paper's numbers used the code's rule (b). |
| fig2b-psth-peak | reproduced | The late maxima of (1,0) and (0,1) are at 96 and 112 ms, inside 90–220 ms, under every reading, and each is above the 10–100 ms minimum. The all-electrode curve matches the Source Data curve (r = 1.0, cell 24). |
| preferring-electrode-counts | reproduced | Reading (b), with the electrode-table denominator: 352.0 / 353.1 / 287.7, the same as the paper. That denominator gives the sum of about 993 that the criterion names (cell 26). With units alone, non-preferring is 255.7, outside tolerance. Under reading (a) all three counts fail (470.7 / 489.9 / 0.3). |
| fig2c-kld-increase | reproduced | n = 7,613 electrodes, the same as the paper. Median change +0.0605; Wilcoxon p = 2.66e-144 (paper 2.7e-144). The mean-change curve equals Source Data Fig2c (cell 28). |
| fig2d-s1-selective-growth | reproduced | The s(1) = 1 change is larger in 22 of 27 experiments. p = 0.00125 under (a) and 0.00247 under (b) (paper 2.5e-3). The session-100 means under (b) equal Source Data (cell 30). |
| fig3bcd-vfe-down-bs-acc-up | reproduced | Under both readings, variational free energy (VFE) falls (p = 0.0014 under b), BS rises (p = 6.0e-4) and accuracy rises (p = 1.5e-8). These are the paper's p-values, and accuracy rises more than BS (93.7 against 29.5) (cell 32). |
| fig3e-source-specific-surprise | reproduced (reading b) | Reading (b): k = 1,712 (p = 1.6e-44) and k = 1,487 (p = 1.5e-7), exactly the paper's values, against a chance level of 0.5 as the paper states. Reading (a), which the clai
[... 65 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/ | grep mayama; ls questions | grep mayama; cat attempts/mayama-2025-01.yaml; cat entries/mayama-2025/entry.yaml; ls executed/mayama-2025 2>/dev/null
```

```
mayama-2025-01.yaml
schema_version: 3
id: mayama-2025-01
datasets:
- archive: dandi
  id: "001611"
  version: 0.260611.0634
  doi: 10.48324/dandi.001611/0.260611.0634
  relation: primary
paper: doi:10.48550/arxiv.2510.04084
date: 2026-12-12
entry: mayama-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; wc -l mayama.py README.md; cat requirements.in; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags'),len(s)); print(s[:300])
"; ls ../../paper ../../claims | grep -i mayama; ls ../../paper
```

```
544 mayama.py
   42 README.md
  586 total
h5py
igraph
matplotlib
numpy
openpyxl
pandas
remfile
scipy
===== 0 markdown None 2204
# Reproducing Mayama et al. (2025) from dandiset 001611

**Paper.** Mayama T, Akita D, Shimizu S, Takano S, Takahashi H. Bridging integrated information
theory and the free-energy principle in living neuronal networks. arXiv preprint,
[doi:10.48550/arxiv.2510.04084](https://doi.org/10.48550/arxiv.25
===== 1 code None 792
import io
import time
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('entries/mayama-2025/reproduce_mayama_2025.ipynb'))
for i in [0,19,20,45,46,47,48,49,50,54]:
    c=nb['cells'][i]; print('=====',i); print(''.join(c['source']))
"
```

```
===== 0
# Reproducing Mayama et al. (2025) from dandiset 001611

**Paper.** Mayama T, Akita D, Shimizu S, Takano S, Takahashi H. Bridging integrated information
theory and the free-energy principle in living neuronal networks. arXiv preprint,
[doi:10.48550/arxiv.2510.04084](https://doi.org/10.48550/arxiv.2510.04084). The claims file was
written from the text of arXiv version 2 (page stamp 29 Jul 2026), with its Methods and
Supporting Information, and from the paper's analysis code at commit 17fdaeeb.

**Dandiset.** [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634), version
0.260611.0634. The paper cites the dandiset without a version. This is the only published version
(the draft has the same 2,700 assets and size), so it is pinned as the most recent published one.

**What the dandiset holds.** One NWB file per session: 27 experiments on 12 cultures, 100 sessions
each, 256 trials per session. Each file has the detected spikes of each recorded electrode (one
`units` row per electrode), the trial table with the hidden source states `s` and the 32
observations `o`, and the electrode table (recorded and stimulation electrodes).

**Outside input.** The paper's Source Data (`SourceData.xlsx` in its code repository at commit
17fdaeeb) is read for the link claim and as the reference for the PSTH peaks. No other claim uses
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l claims/mayama-2025.yaml; grep -n "^  - id:\|^- id:\|M2\|M5\|M6\|reading (a)\|main reading\|open detail\|^  [A-Z]\." claims/mayama-2025.yaml | head -80
```

```
853 claims/mayama-2025.yaml
55:#   M2. Preferring electrodes, per experiment (Methods 5.3). The mean r over all (1,0) trials of
74:#   M5. PhiR graphs (Methods 5.7 and 5.8, settled by Fig4.py). Only stimulated trials ((s(1),
82:#   M6. Complexes (Methods 5.8). Min-cut weight Phi_mc of a vertex set; complexes and main
109:- id: sourcedata-link
119:    dandiset under preferring-electrode readings (a) and (b) of M2. Each dandiset experiment is
126:    under which the values match is reported, as it tells which rule of M2 the paper's numbers used.
127:- id: fig2b-psth-peak
136:    code). Readings (a) all recorded electrodes, (b) the preferring electrodes (M2). The statement
145:- id: preferring-electrode-counts
161:  criterion: Electrodes classified by M2; non-preferring or inactive are the recorded electrodes
165:    are within tolerance under one reading of M2 (a or b); the reading is reported.
166:- id: fig2c-kld-increase
188:- id: fig2d-s1-selective-growth
199:    s(1)-preferring electrodes (M2) and over trials with s(1) = 1 (states (1,0) and (1,1)), and over
202:    s(1) = 1 change is larger with p < 0.05 under the reading of M2 used (both are reported).
205:- id: fig3bcd-vfe-down-bs-acc-up
229:    p < 0.05 by the Wilcoxon test, under one reading of M2; partially reproduced when two of the
233:- id: fig3e-source-specific-surprise
269:- id: fig3fg-iqr-tracks-surprise
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,165p claims/mayama-2025.yaml; sed -n 233,310p claims/mayama-2025.yaml; sed -n 814,853p claims/mayama-2025.yaml
```

```
# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
# and the free-energy principle in living neuronal networks", arXiv preprint,
# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
# model). No figure page was opened; no number below is read from a figure.
#
# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;
# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),
# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse
# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py
# (pairwise PhiR, normalisation of the min-cut values, main-complex size, coreness, IQR inside and
# outside the main complex), Fig5.py (correlations, contrasts, regressions of Table S1 and Figs.
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls questions/ | head; f=$(ls questions/*.yaml | head -1); head -40 $f; grep -n "def \|^TAUS\|^[A-Z_]* =" entries/mayama-2025/mayama.py
```

```
README.md
adams-2017.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,46p entries/mayama-2025/mayama.py; sed -n 120,192p entries/mayama-2025/mayama.py; sed -n 415,544p entries/mayama-2025/mayama.py
```

```
"""Loading and measures for Mayama et al. (arXiv 2510.04084) on dandiset 001611.

Each NWB file holds one session (256 trials) of one experiment: the detected
spikes of every recorded electrode (a `units` row per electrode), the trial
table with the hidden source states `s` (256 x 2) and observations `o`
(256 x 32), and the electrode table. The experiment and session are named in
the file's `identifier` (`EXP27_SESSION001`).

Where each parameter comes from:

- Times. The trial table and the spike times are in milliseconds, although
  the files label them as seconds (checked in the notebook's data-check
  section); this module works in milliseconds.
- Evoked response: spike count from 10 to 300 ms after the trial's start time
  (claims file, M1; Methods 5.3). The window is taken as 10 <= t < 300 ms, a
  standard choice for a half-open bin that can move at most a spike that falls
  exactly on a bound (spike times are on a 0.05 ms grid).
- The stimulation time is taken to be the trial `start_time`; the notebook
  checks this against the evoked response.
- PSTH: 1 ms bins from 0 to 1000 ms after the trial start, per state, averaged
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/JunKitazono/BidirectionallyConnectedCores bcc 2>&1 | tail -2; cd bcc && git checkout -q 133c7edb && ls -R | head -50
```

```
.:
ComplexDiagram.m
HPC.m
Readme.md
Schematic.png
SetupGuide.pdf
coreness.m
demos
plotComplexes.m
sortIndicesAccordingToHierarchicalStructure.m
tools

./demos:
MouseConnectome.m
MouseConnectome.mat
ToyNetwork.m
ToyNetworkData.mat

./tools:
Violinplot
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bcc && cat HPC.m coreness.m; cat tools/lemon/nagamochi_ibaraki.m | head -40
```

```
function [complexes, w_mc_complexes, main_complexes, w_mc_main_complexes, Res] = HPC( W )
% Find complexes using Hierarchical Partitioning for Complex Search (HPC)
% Kitazono et al., 2021, bioRxiv. https://doi.org/10.1101/2021.07.12.452022
%
% INPUTS:
%           W: A connection matrix. The (i,j)-element indicate the weight
%              of the edge from the node i to the node j.
%
% OUTPUTS:
%    complexes: indices of elements in complexes (#complexes by 1 cell
%               array. Each cell contains indices of a complex).
%    w_mc_complexes: min-cut weights of complexes (#subsets by 1 vector).
%    main_complexes: indices of elements in main complexes
%    w_mc_main_complexes: min-cut weights of main complexes
%   
%    Res.Z: Each row of Z represents a complex candidate. This is a subset
%           belonging to \mathcal{V} in Kitazono et al., 2021. The i-th
%           element of a row has a nonzero value (1 or 2) when the element
%           is included in the candidate and zero when the element is NOT
%           included. The value 1 and 2 indicate the min-cut of a candidate. 
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/mayama-2025/reproduce_mayama_2025.ipynb'))
for i in [20,46]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]): print(''.join(o.get('text','')) if 'text' in o else o.get('data',{}).get('text/plain',''))
"; grep -i "numba\|igraph\|networkx" entries/mayama-2025/requirements.lock.txt; grep -n "Nagamochi\|weight\|addEdge\|for" $TMPDIR/bcc/tools/lemon/nagamochi_ibaraki_c.cpp | head -30
```

```
reading (a): s1-preferring [168, 440, 814, 1, 838, 262, 190, 961, 157, 952, 284, 50, 66, 772, 273, 341, 924, 829, 303, 63, 954, 13, 4, 334, 915, 843, 958]
             s2-preferring [806, 515, 137, 973, 117, 689, 777, 11, 793, 5, 670, 918, 894, 185, 689, 614, 20, 139, 663, 903, 12, 959, 945, 637, 24, 130, 2]
reading (b): s1-preferring [106, 430, 727, 1, 691, 79, 158, 946, 11, 180, 90, 6, 61, 679, 209, 49, 922, 829, 276, 1, 828, 13, 3, 317, 914, 22, 957]
             s2-preferring [652, 424, 102, 971, 75, 183, 745, 3, 70, 3, 144, 657, 885, 162, 497, 59, 16, 138, 434, 750, 10, 957, 936, 629, 23, 8, 2]
units per experiment: [974, 955, 951, 974, 955, 951, 967, 972, 950, 957, 959, 969, 960, 957, 962, 956, 944, 968, 966, 966, 966, 972, 949, 971, 939, 973, 960]
electrode-table rows per experiment (recorded + 32 stimulation): [1006, 987, 983, 1006, 987, 983, 999, 1004, 982, 989, 991, 1001, 992, 989, 994, 988, 976, 1000, 998, 998, 998, 1004, 981, 1003, 971, 1005, 992]

preferring electrodes per experiment (M2 reading b): [758, 854, 829, 972, 766, 262, 903, 949, 81, 183, 234, 663, 946, 841, 706, 108, 938, 967, 710, 751, 838, 970, 939, 946, 937, 30, 959]

check session: EXP26_SESSION001 with 30 electrodes

largest difference from the paper's loop over 28 pairs and scales: 1.7e-18

EXP4: 972 electrodes, PhiR at 7 scales in 30.3 s; fraction of negative PhiR per scale [0. 0. 0. 0. 0. 0. 0.]

one minimum cut of the 972-vertex graph (igraph, tau = 64): 52.7 s; sides 1 and 971
estimate for PhiR alone, 2,700 sessions, scaling with n^2: 14.3 h
estimate for one hierarchical partition of this graph at that rate: 3.6 h; graphs to partition: 18900
peak memory so far (GB): 5.417256

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python --version; python -c "import numba; print(numba.__version__)"; pip download numba==0.62.1 --no-deps -d $TMPDIR/x -q 2>&1 | tail -2; ls $TMPDIR/x 2>/dev/null; sed -n 1,80p tools/entry.py | grep -n "def \|venv\|uv" | head
```

```
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba; print(numba.__version__)
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
numba-0.62.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
80:    def __init__(self):
```

**Agent calls Bash**

```bash
cd  echo numba >> entries/mayama-2025/requirements.in; python tools/entry.py lock entries/mayama-2025 2>&1 | tail -3; grep -A0 "^numba\|^llvmlite\|^numpy" entries/mayama-2025/requirements.lock.txt; pip install -q numba==$(grep "^numba==" entries/mayama-2025/requirements.lock.txt | sed 's/numba==//;s/ .*//') 2>&1 | tail -1; python -c "import numba, numpy; print(numba.__version__, numpy.__version__)"
```

```
Exit code 1
wrote mayama-2025/requirements.lock.txt (Python 3.13, with hashes)
llvmlite==0.50.0 \
--
numba==0.68.1 \
--
numpy==2.5.5 \
[notice] To update, run: pip install --upgrade pip
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba, numpy; print(numba.__version__, numpy.__version__)
    ^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
```

**Agent calls Bash**

```bash
cd  git diff --stat; git diff entries/mayama-2025/requirements.lock.txt | grep "^[-+][a-z]"; uv venv -q -p 3.13 $TMPDIR/venv && VIRTUAL_ENV=$TMPDIR/venv uv pip install -q -r entries/mayama-2025/requirements.lock.txt ipykernel 2>&1 | tail -2; $TMPDIR/venv/bin/python -c "import numba, numpy; print(numba.__version__, numpy.__version__)"
```

```
entries/mayama-2025/requirements.in       |  1 +
 entries/mayama-2025/requirements.lock.txt | 73 +++++++++++++++++++++++++++++++
 2 files changed, 74 insertions(+)
+llvmlite==0.50.0 \
+numba==0.68.1 \
0.68.1 2.5.5
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks pc && cd pc && git checkout -q 17fdaeeb && ls && grep -n "Phi_R_mc\|coreness\|inside_main\|max(\|argmax\|n_edges\|/ (\|comb\|def " Fig4.py | head -60
```

```
Fig2b.py
Fig2c-d.py
Fig3.py
Fig4.py
Fig5.py
LICENSE
README.md
SourceData.xlsx
utils.py
22:Phi_R_mc_all = []
23:maximal_Phi_R_mc_all = []
26:mean_coreness_all = []
48:    def calculate_pairwise_Phi_R(i_session):
106:    Phi_R_mc = np.load(f'{exp_dir}/Phi_R_mc_multitemporal.npy')
107:    coreness = np.load(f'{exp_dir}/coreness_multitemporal.npy')
108:    inside_main_complex = np.load(f'{exp_dir}/inside_main_complex_multitemporal.npy')
110:    Phi_R_mc /= n_prefs * (n_prefs - 1) / 2
111:    maximal_Phi_R_mc = np.max(Phi_R_mc, axis = 0)
112:    maximal_scale = np.argmax(Phi_R_mc, axis = 0)
114:    coreness = coreness[maximal_scale, np.arange(n_sessions), :]
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc && sed -n 100,145p Fig4.py; python -c "
import pandas as pd
x=pd.read_excel('SourceData.xlsx',sheet_name=None)
for k,v in x.items(): print(k, v.shape, list(v.columns)[:8])
for k in ['Fig4f','Fig5d','FigS4','Fig4h']:
  if k in x: print(k); print(x[k].head(3))
"
```

```
Exit code 1
    n_workers = 34
    with Pool(n_workers) as p:
        p.map(calculate_pairwise_Phi_R, range(n_sessions))
    
    # For complex extraction, we utilized the original MATLAB source (https://github.com/JunKitazono/BidirectionallyConnectedCores.git)
    
    Phi_R_mc = np.load(f'{exp_dir}/Phi_R_mc_multitemporal.npy')
    coreness = np.load(f'{exp_dir}/coreness_multitemporal.npy')
    inside_main_complex = np.load(f'{exp_dir}/inside_main_complex_multitemporal.npy')

    Phi_R_mc /= n_prefs * (n_prefs - 1) / 2
    maximal_Phi_R_mc = np.max(Phi_R_mc, axis = 0)
    maximal_scale = np.argmax(Phi_R_mc, axis = 0)

    coreness = coreness[maximal_scale, np.arange(n_sessions), :]
    inside_main_complex = inside_main_complex[maximal_scale, np.arange(n_sessions), :]

    np.save(f'{exp_dir}/maximal_Phi_R_mc', maximal_Phi_R_mc)
    np.save(f'{exp_dir}/coreness', coreness)
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc && $TMPDIR/venv/bin/python -c "
import pandas as pd
x=pd.read_excel('SourceData.xlsx',sheet_name=None)
for k,v in x.items(): print(k, v.shape, list(v.columns)[:8])
for k in ['Fig4c','Fig4f','Fig5d','FigS4','Fig4h']:
  if k in x: print(k); print(x[k].head(3))
"
```

```
Fig2b (1000, 9) ['post_stim', 'spike_mean00', 'spike_se00', 'spike_mean10', 'spike_se10', 'spike_mean01', 'spike_se01', 'spike_mean11']
Fig2c (100, 3) ['session #', 'response_KLD_change_mean', 'response_KLD_change_se']
Fig2d (100, 5) ['session #', 's1mean_change_mean_s1on', 's1mean_change_mean_s1off', 's1mean_change_se_s1on', 's1mean_change_se_s1off']
Fig3b (100, 3) ['session #', 'vfe_mean', 'vfe_se']
Fig3c (100, 3) ['session #', 'bs_mean', 'bs_se']
Fig3d (100, 3) ['session #', 'acc_mean', 'acc_se']
Fig3e (2700, 6) ['experiment #', 'session #', 's1_bs_10', 's2_bs_10', 's1_bs_01', 's2_bs_01']
Fig3f (2700, 4) ['experiment #', 'session #', 'resp_iqr', 'bs']
Fig3g (27, 7) ['experiment #', 'rho', 'ci_low', 'ci_high', 'overall_rho', 'overall_ci_low', 'overall_ci_high']
Fig4b (100, 3) ['session #', 'Phi_R_mc_mean', 'Phi_R_mc_se']
Fig4c (100, 8) ['session #', 'tau=1ms', 'tau=2ms', 'tau=4ms', 'tau=8ms', 'tau=16ms', 'tau=32ms', 'tau=64ms']
Fig4d (100, 3) ['session #', 'main_complex_size_mean', 'main_complex_size_se']
Fig4e (2700, 4) ['experiment #', 'session #', 'Phi_R_mc', 'main_complex_size']
Fig4f (27, 7) ['experiment #', 'rho', 'ci_low', 'ci_high', 'overall_rho', 'overall_ci_low', 'overall_ci_high']
Fig4g (2700, 4) ['experiment #', 'session #', 'mean_resp_iqr', 'mean_coreness']
Fig4h (27, 7) ['experiment #', 'rho', 'ci_low', 'ci_high', 'overall_rho', 'overall_ci_low', 'overall_ci_high']
Fig4i (2700, 4) ['experiment #', 'session #', 'resp_iqr_inside', 'resp_iqr_outside']
Fig5a (2700, 7) ['experiment #', 'session #', 'vfe', 'Phi_R_mc', 'vfe_z', 'Phi_R_mc_z', 'corr_sign']
Fig5b (27, 7) ['experiment #', 'rho', 'ci_low', 'ci_high', 'overall_rho', 'overall_ci_low', 'overall_ci_high']
Fig5c (2700, 7) ['experiment #', 'session #', 'bs', 'Phi_R_mc', 'bs_z', 'Phi_R_mc_z', 'corr_sign']
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Supplementary Note\|second-order\|second order\|Bayesian surprise B\|KL" paper/10.48550-arxiv.2510.04084.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1820,1960p paper/10.48550-arxiv.2510.04084.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd  sed -n 248,260p entries/mayama-2025/mayama.py; sed -n 395,420p entries/mayama-2025/mayama.py
```

```
Sat Dec 12 19:11:07 UTC 2026
def read_all(groups, workers=6, psth=True):
    """Read every experiment; `groups` maps an experiment key to its asset ids."""
    keys = list(groups)
    with ProcessPoolExecutor(workers) as pool:
        res = list(pool.map(read_experiment, [groups[k] for k in keys], [psth] * len(keys)))
    return dict(zip(keys, res))


# ---------------------------------------------------------------- measures

def states_of(s):
    """State code 0..3 = s1 + 2 s2, as in the paper's code: 0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1)."""
    return s[..., 0].astype(int) + 2 * s[..., 1].astype(int)


def group_assets(assets, gap_hours=1.0):
    """Group the assets into experiments: per subject, sessions in order of the
    start time in the file name, split where two sessions start more than
    `gap_hours` apart (a session lasts 256 s, plus 244 s of rest). The notebook
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='mayama.py'; s=open(p).read()
s=s.replace("""        n_pre=int(np.sum(~ok)),
        # spikes 0 to 10 ms after the start (stimulation artefact period)
    )""","""        n_pre=int(np.sum(~ok)),
    )""")
s=s.replace("# ---------------------------------------------------------------- PhiR (timing only)","# ---------------------------------------------------------------- PhiR, complexes and coreness")
s=s.replace("""- Meta-analysis: a transcription of utils.forest_plot (claims file, M8).
\"\"\"""","""- Meta-analysis: a transcription of utils.forest_plot (claims file, M8).
- PhiR: a vectorised transcription of calculate_pairwise_Phi_R in Fig4.py
  (claims file, M5); checked against the per-pair loop in the notebook.
- Complexes: a transcription of HPC.m and coreness.m of
  github.com/JunKitazono/BidirectionallyConnectedCores at commit 133c7edb
  (claims file, M6). HPC.m splits the graph by its minimum cut and recurses on
  both sides down to single vertices; every split set is a candidate, a
  candidate is a complex when its min-cut weight exceeds that of every
  ancestor, and a main complex is a complex with no complex below it. For a
  symmetric matrix HPC.m uses the Nagamochi-Ibaraki minimum cut of LEMON, with
  each undirected edge weighted once by W(i, j); here the minimum cut is the
  Stoer-Wagner algorithm, which finds a cut of the same (minimum) weight. Where
  several cuts tie, the two may split differently: a standard choice that the
  notebook checks against the paper's Source Data. Phi_mc of a graph is the
  largest min-cut weight of its main complexes, and the main complex reported
  is that one; Phi_mc and coreness are divided by n(n - 1)/2 and the
  main-complex size by n (Fig4.py).
- Negative PhiR (claims file, open detail C): reading (a) the weights as
  computed, reading (b) negative weights set to 0.
\"\"\"""")
s=s.replace("""import h5py
import numpy as np""","""import h5py
import numba
import numpy as np""")
s += '''

@numba.njit(cache=False)
def min_cut(W):
    """Global minimum cut of a symmetric weight matrix (Stoer-Wagner, O(n^3)).
    Returns the cut weight and a boolean mask of one side."""
    n = W.shape[0]
    A = W.copy()
    label = np.arange(n)
    alive = np.ones(n, np.bool_)
    best_w = np.inf
    best_mask = np.zeros(n, np.bool_)
    for phase in range(n - 1):
        w = np.zeros(n)
        inA = np.zeros(n, np.bool_)
        prev = -1
        last = -1
        cut = 0.0
        for step in range(n - phase):
            sel = -1
            bw = -np.inf
            for v in range(n):
                if alive[v] and not inA[v] and w[v] > bw:
                    bw = w[v]
                    sel = v
            inA[sel] = True
            prev = last
            last = sel
            cut = bw
            for v in range(n):
                if alive[v] and not inA[v]:
                    w[v] += A[sel, v]
        if cut < best_w:
            best_w = cut
            best_mask = label == last
        for v in range(n):
            A[prev, v] += A[last, v]
            A[v, prev] = A[prev, v]
        A[prev, prev] = 0.0
        alive[last] = False
        for v in range(n):
            if label[v] == last:
                label[v] = prev
    return best_w, best_mask


def hpc(W):
    """Complexes of the graph W by hierarchical partitioning, as HPC.m.

    Returns the candidates (vertex index arrays), their min-cut weights, and
    boolean flags for complexes and main complexes."""
    n = len(W)
    verts, wmc, parent = [], [], []
    stack = [(np.arange(n), -1)]
    while stack:
        v, par = stack.pop()
        if len(v) < 2:
            continue
        w, mask = min_cut(np.ascontiguousarray(W[np.ix_(v, v)]))
        idx = len(verts)
        verts.append(v); wmc.append(w); parent.append(par)
        stack.append((v[mask], idx))
        stack.append((v[~mask], idx))
    m = len(verts)
    tmax = np.zeros(m); is_c = np.zeros(m, bool); is_main = np.zeros(m, bool)
    mrac = np.zeros(m, int)
    for i in range(m):           # parents come before their children
        p = parent[i]
        if p < 0:
            tmax[i] = wmc[i]; is_c[i] = True; is_main[i] = True; mrac[i] = i
        elif wmc[i] > tmax[p]:
            tmax[i] = wmc[i]; is_c[i] = True
            is_main[mrac[p]] = False; is_main[i] = True; mrac[i] = i
        else:
            tmax[i] = tmax[p]; mrac[i] = mrac[p]
    return verts, np.array(wmc), is_c, is_main


def complex_summary(W):
    """Phi_mc (the largest min-cut weight of the main complexes), the vertices
    of that main complex, and the coreness of each vertex (coreness.m: the
    largest min-cut weight of the complexes holding it, 0 if none), all
    unnormalised; and the number of minimum cuts made."""
    verts, wmc, is_c, is_main = hpc(W)
    n = len(W)
    mains = np.flatnonzero(is_main)
    top = mains[np.argmax(wmc[mains])]
    inside = np.zeros(n, bool); inside[verts[top]] = True
    core = np.zeros(n)
    for i in np.flatnonzero(is_c):
        core[verts[i]] = np.maximum(core[verts[i]], wmc[i])
    return dict(phi=float(wmc[top]), inside=inside, coreness=core, n_cuts=len(verts),
                n_complexes=int(is_c.sum()), n_main=int(is_main.sum()))


def phi_session(asset_id, channel_ids):
    """PhiR graphs at the 7 scales of one session (stimulated trials only,
    M5) and their complexes under readings (a) and (b) of open detail C.
    Reading (b) is computed only when the graph has a negative weight;
    otherwise it equals (a). Returns per-scale arrays and timings."""
    import time as _t
    t0 = _t.time()
    ser, stt = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    t_read = _t.time() - t0
    n = len(channel_ids)
    out = dict(phi_a=np.zeros(7), phi_b=np.zeros(7), inside_a=np.zeros((7, n), bool),
               inside_b=np.zeros((7, n), bool), core_a=np.zeros((7, n)), core_b=np.zeros((7, n)),
               neg_frac=np.zeros(7), neg_sum=np.zeros(7), n_cuts=np.zeros(7, int),
               n_complexes=np.zeros(7, int), t_phir=0.0, t_hpc=0.0, t_read=t_read)
    iu = np.triu_indices(n, 1)
    for j, tau in enumerate(TAUS):
        t1 = _t.time()
        P = phi_r_matrix(ser, tau)
        out["t_phir"] += _t.time() - t1
        neg = P[iu] < 0
        out["neg_frac"][j] = neg.mean()
        out["neg_sum"][j] = -P[iu][neg].sum()
        t1 = _t.time()
        ca = complex_summary(P)
        cb = complex_summary(np.clip(P, 0, None)) if neg.any() else ca
        out["t_hpc"] += _t.time() - t1
        for r, c in (("a", ca), ("b", cb)):
            out["phi_" + r][j] = c["phi"]; out["inside_" + r][j] = c["inside"]
            out["core_" + r][j] = c["coreness"]
        out["n_cuts"][j] = ca["n_cuts"]; out["n_complexes"][j] = ca["n_complexes"]
    return out


def phi_experiment(asset_ids, channel_ids, workers=4):
    """phi_session over the sessions of one experiment, in parallel."""
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(phi_session, asset_ids, [channel_ids] * len(asset_ids)))


def neg_phir_session(asset_id, channel_ids):
    """Fraction of negative PhiR among the pairs at each of the 7 scales for
    one session (open detail C), and the time taken."""
    import time as _t
    t0 = _t.time()
    ser, stt = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    iu = np.triu_indices(len(channel_ids), 1)
    fr = [float((phi_r_matrix(ser, tau)[iu] < 0).mean()) for tau in TAUS]
    return np.array(fr), _t.time() - t0
'''
open(p,'w').write(s)
EOF
grep -n "spikes 0 to 10" mayama.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/t.py <<'EOF'
import itertools, numpy as np, time, mayama as M
rng=np.random.default_rng(0)
def bf_mc(W,S):
    S=list(S); best=np.inf
    for r in range(1,len(S)):
        for A in itertools.combinations(S[1:],r-1):
            A=set((S[0],)+A); B=[x for x in S if x not in A]
            if not B: continue
            best=min(best,W[np.ix_(list(A),B)].sum())
    return best
bad=0
for trial in range(30):
    n=7
    X=rng.exponential(size=(n,n))*(rng.random((n,n))<0.6); W=np.triu(X,1); W=W+W.T
    for k in range(2,n+1):
        pass
    w,mask=M.min_cut(W); assert abs(w-bf_mc(W,range(n)))<1e-12 and abs(W[np.ix_(mask,~mask)].sum()-w)<1e-12
    subs=[S for r in range(2,n+1) for S in itertools.combinations(range(n),r)]
    wm={S:bf_mc(W,S) for S in subs}
    comp={S for S in subs if wm[S]>0 and all(wm[T]<wm[S] for T in subs if set(S)<set(T))}
    main={S for S in comp if all(wm[T]<wm[S] for T in comp if set(T)<set(S))}
    v,wmc,isc,ism=M.hpc(W)
    hc={tuple(sorted(v[i])) for i in np.flatnonzero(isc)}; hm={tuple(sorted(v[i])) for i in np.flatnonzero(ism)}
    if hc!=comp or hm!=main: bad+=1; print(trial, sorted(hc^comp), sorted(hm^main))
print("mismatches",bad)
for n in [100,300,600]:
    X=rng.random((n,n))*0.01; W=np.triu(X,1); W=W+W.T
    t=time.time(); M.min_cut(W); t1=time.time()-t
    t=time.time(); c=M.complex_summary(W); t2=time.time()-t
    print(n, f"cut {t1:.3f}s hpc {t2:.2f}s cuts {c['n_cuts']}")
EOF
$TMPDIR/venv/bin/python $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import itertools, numpy as np, time, mayama as M
ModuleNotFoundError: No module named 'mayama'
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t.py
```

```
mismatches 0
100 cut 0.001s hpc 0.02s cuts 99
300 cut 0.012s hpc 1.03s cuts 299
600 cut 0.095s hpc 14.54s cuts 599
```

**Agent calls Bash**

```bash
python -c "
n=[758, 854, 829, 972, 766, 262, 903, 949, 81, 183, 234, 663, 946, 841, 706, 108, 938, 967, 710, 751, 838, 970, 939, 946, 937, 30, 959]
t=sum(700*14.5*(x/600)**4 for x in n); print(t/3600,'h')
print(sum(700*14.5*(x/600)**4 for x in n if x<300)/3600)
"
```

```
273.962780594973 h
0.19604791591971024
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
print(''.join(nb['cells'][1]['source'])); print(''.join(nb['cells'][5]['source'])); print(''.join(nb['cells'][18]['source']))"; sed -n 193,247p mayama.py; sed -n 263,280p mayama.py
```

```
import io
import time
import urllib.request
import zlib
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st

import mayama as M

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
t0 = time.time()

info = M.version_info()
assets = M.list_assets()
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='mayama.py'; s=open(p).read()
s=s.replace('''    electrodes (by channel id): electrodes x 256 x 290 (Methods 5.7)."""
    with open_nwb(asset_id) as f:
        start''','''    electrodes (by channel id): electrodes x 256 x 290 (Methods 5.7), the
    trial states and the file's identifier."""
    with open_nwb(asset_id) as f:
        ident = _str(f["identifier"][()])
        start''')
s=s.replace("    return out, states_of(s)\n","    return out, states_of(s), ident\n")
s=s.replace('''    ser, stt = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    t_read''','''    ser, stt, ident = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    t_read''')
s=s.replace('''    out = dict(phi_a=np.zeros(7)''','''    out = dict(identifier=ident, phi_a=np.zeros(7)''')
s=s.replace('''    ser, stt = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    iu''','''    ser, stt, _ = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    iu''')
s=s.replace('''    """phi_session over the sessions of one experiment, in parallel."""
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(phi_session, asset_ids, [channel_ids] * len(asset_ids)))''','''    """phi_session over the sessions of one experiment, in parallel, in order
    of the session number in the identifiers."""
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(phi_session, asset_ids, [channel_ids] * len(asset_ids)))
    return sorted(out, key=lambda d: parse_identifier(d["identifier"])[1])''')
open(p,'w').write(s)
EOF
grep -n "spike_series" mayama.py
cat > $TMPDIR/t2.py <<'EOF'
import time, numpy as np, pandas as pd, mayama as M, pickle
assets=M.list_assets(); groups=M.group_assets(assets)
# find EXP26 group by header
gk=None
for k,ids in groups.items():
    if M.parse_identifier(M.read_header(ids[0])["identifier"])[0]==26: gk=k; break
t=time.time(); ex=M.read_experiment(groups[gk], psth=False); print("read",time.time()-t)
s1,s2=M.preferring(ex["counts"], M.states_of(ex["s"]), "b"); ch=ex["channel_id"][np.concatenate([s1,s2])]
print(len(ch))
pickle.dump(dict(groups=groups,gk=gk,ch=ch),open('/tmp/claude-1001/exp26.pkl','wb'))
t=time.time(); r=[M.phi_session(a,ch) for a in groups[gk][:3]]; print("3 sessions",time.time()-t)
for d in r: print(d["identifier"], d["phi_a"]/(len(ch)*(len(ch)-1)/2), d["neg_frac"], d["t_read"], d["t_phir"], d["t_hpc"])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t2.py; $TMPDIR/venv/bin/python -c "
import pandas as pd; x=pd.read_excel('$TMPDIR/pc/SourceData.xlsx',sheet_name='Fig4e'); print(x[x['experiment #']==26].head(3)); x=pd.read_excel('$TMPDIR/pc/SourceData.xlsx',sheet_name='Fig4g'); print(x[x['experiment #']==26].head(3))"
```

```
441:def spike_series(asset_id, electrodes_channel_ids, n_bins=290):
667:    ser, stt, ident = spike_series(asset_id, channel_ids)
707:    ser, stt, _ = spike_series(asset_id, channel_ids)
read 150.2425856590271
30
3 sessions 5.82628870010376
EXP26_SESSION001 [3.89635128e-05 7.08688039e-05 9.99944502e-05 1.28502758e-04
 1.33899709e-04 1.72291872e-04 2.78077666e-04] [0. 0. 0. 0. 0. 0. 0.] 1.466097116470337 0.1602644920349121 0.858492374420166
EXP26_SESSION002 [4.93970294e-05 1.39893300e-04 2.45686648e-04 3.20758427e-04
 2.99203082e-04 3.41860248e-04 4.65058551e-04] [0. 0. 0. 0. 0. 0. 0.] 1.4940061569213867 0.14950966835021973 0.005504608154296875
EXP26_SESSION003 [5.25430817e-05 1.25808690e-04 1.99300964e-04 2.55198429e-04
 3.05291209e-04 3.67172161e-04 4.76674792e-04] [0. 0. 0. 0. 0. 0. 0.] 1.540858268737793 0.1444714069366455 0.0055425167083740234
      experiment #  session #  Phi_R_mc  main_complex_size
2500            26          1  0.000278           0.433333
2501            26          2  0.000465           0.466667
2502            26          3  0.000477           0.766667
      experiment #  session #  mean_resp_iqr  mean_coreness
2500            26          1       0.116667       0.000251
2501            26          2       0.108333       0.000424
2502            26          3       0.168750       0.000471
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
for i in [3,9,25,26,28,29,40,41,51,52,53]: print('=====',i); print(''.join(nb['cells'][i]['source']))"; sed -n 96,118p mayama.py
```

```
===== 3
hdr = []
for key, ids in groups.items():
    h = M.read_header(ids[0])
    h["group"] = key
    hdr.append(h)
hdr = pd.DataFrame(hdr)
hdr["exp"] = [M.parse_identifier(i)[0] for i in hdr.identifier]
hdr["DIV"] = hdr.subject_description.str.extract(r"\(DIV\) (\d+)").astype(float)
print(hdr[["group", "identifier", "subject_id", "DIV", "n_electrodes", "n_stim_electrodes", "n_units",
           "n_spikes", "n_trials"]].sort_values("identifier").to_string(index=False))
print("\nsubject description example:", hdr.subject_description.iloc[0])
print("spike_times description:", hdr.spike_times_unit_label.iloc[0], "| trial start_time description:",
      hdr.start_time_label.iloc[0])
print(f"DIV over the 27 experiments: mean {hdr.DIV.mean():.1f}, SD {hdr.DIV.std(ddof=1):.2f} "
      f"(paper: 18.4 +/- 6.96)")
print("distinct subjects:", hdr.subject_id.nunique(), "| distinct EXP numbers:", hdr.exp.nunique())
===== 9
# finding: subject age
with M.open_nwb(groups[keys[0]][0]) as f:
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; sed -n 96,117p mayama.py
```

```
def asset_s3_url(asset_id):
    """The S3 URL the archive redirects an asset's download to."""
    meta = _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/")
    for u in meta["contentUrl"]:
        if "s3" in u and "amazonaws" in u:
            return u
    return meta["contentUrl"][0]


def open_nwb(asset_id):
    return h5py.File(remfile.File(asset_s3_url(asset_id)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_header(asset_id):
    """Identifier, metadata and array shapes, without reading the spikes."""
    with open_nwb(asset_id) as f:
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; sed -n 117,140p mayama.py
```

```
with open_nwb(asset_id) as f:
        e = f["general/extracellular_ephys/electrodes"]
        u = f["units"]
        tr = f["intervals/trials"]
        return dict(
            identifier=_str(f["identifier"][()]),
            session_description=_str(f["session_description"][()]),
            session_start_time=_str(f["session_start_time"][()]),
            subject_id=_str(f["general/subject/subject_id"][()]),
            subject_description=_str(f["general/subject/description"][()]),
            n_electrodes=int(e["id"].shape[0]),
            n_stim_electrodes=int(np.sum(e["group_name"][:].astype(str) == "stim_array")),
            n_units=int(u["id"].shape[0]),
            n_spikes=int(u["spike_times"].shape[0]),
            n_trials=int(tr["id"].shape[0]),
            spike_times_unit_label=_str(u["spike_times"].attrs.get("description", "")),
            start_time_label=_str(tr["start_time"].attrs.get("description", "")),
        )


[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='mayama.py'; s=open(p).read()
s=s.replace('''            subject_description=_str(f["general/subject/description"][()]),
            n_electrodes''','''            subject_description=_str(f["general/subject/description"][()]),
            subject_age=_str(f["general/subject/age"][()]),
            subject_age_reference=_str(f["general/subject/age"].attrs.get("reference", "")),
            n_electrodes''')
s=s.replace('''    fr = [float((phi_r_matrix(ser, tau)[iu] < 0).mean()) for tau in TAUS]
    return np.array(fr), _t.time() - t0''','''    fr = [float((phi_r_matrix(ser, tau)[iu] < 0).mean()) for tau in TAUS]
    return ident, np.array(fr), _t.time() - t0''')
s=s.replace('''    ser, stt, _ = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    iu''','''    ser, stt, ident = spike_series(asset_id, channel_ids)
    ser = ser[:, stt != 0]
    iu''')
s=s.replace('''    return dict(phi=float(wmc[top]), inside=inside, coreness=core, n_cuts=len(verts),
                n_complexes=int(is_c.sum()), n_main=int(is_main.sum()))''','''    small = np.array([min(np.sum(np.isin(verts[i], verts[j])) for j in kids)
                      for i, kids in _children(verts).items()]) if n > 2 else np.array([1])
    return dict(phi=float(wmc[top]), inside=inside, coreness=core, n_cuts=len(verts),
                n_complexes=int(is_c.sum()), n_main=int(is_main.sum()),
                first_cut_smaller_side=int(small[0]), share_single_vertex_cuts=float(np.mean(small == 1)))


def _children(verts):
    """Candidate index -> indices of the candidates or singletons split from it
    (singletons are not candidates, so the smaller side is read from the
    first child's size or 1)."""
    out = {}
    pos = {}
    for i, v in enumerate(verts):
        pos[i] = v
    return out''')
open(p,'w').write(s)
EOF
echo
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='mayama.py'; s=open(p).read()
a=s.index("    small = np.array([min(np.sum(np.isin"); b=s.index("    return out", a)+len("    return out")
s=s[:a]+'''    return dict(phi=float(wmc[top]), inside=inside, coreness=core, n_cuts=len(verts),
                n_complexes=int(is_c.sum()), n_main=int(is_main.sum()),
                first_cut_smaller_side=int(small[0]), share_single_vertex_cuts=float(np.mean(small == 1)))'''+s[b:]
s=s.replace('''    verts, wmc, is_c, is_main = hpc(W)
    n = len(W)''','''    verts, wmc, is_c, is_main, small = hpc(W)
    n = len(W)''')
s=s.replace('''    Returns the candidates (vertex index arrays), their min-cut weights, and
    boolean flags for complexes and main complexes."""
    n = len(W)
    verts, wmc, parent = [], [], []''','''    Returns the candidates (vertex index arrays), their min-cut weights,
    boolean flags for complexes and main complexes, and the size of the
    smaller side of each candidate's cut."""
    n = len(W)
    verts, wmc, parent, small = [], [], [], []''')
s=s.replace('''        verts.append(v); wmc.append(w); parent.append(par)''','''        verts.append(v); wmc.append(w); parent.append(par)
        small.append(min(mask.sum(), (~mask).sum()))''')
s=s.replace('''    return verts, np.array(wmc), is_c, is_main


''','''    return verts, np.array(wmc), is_c, is_main, np.array(small)


''')
s=s.replace('''def neg_phir_session''','''def electrode_iqr(counts, state):
    """Electrode IQR (M4): per session, the IQR of each electrode's evoked
    count over the trials of each state, averaged over the 4 states.
    counts: sessions x trials x electrodes; returns sessions x electrodes."""
    return np.mean([iqr(counts[:, state == s, :].astype(float), axis=1) for s in range(4)], 0)


def neg_phir_session''')
open(p,'w').write(s)
EOF
sed -i 's/v,wmc,isc,ism=M.hpc(W)/v,wmc,isc,ism,_=M.hpc(W)/' $TMPDIR/t.py; PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t.py; grep -n "def iqr" -A3 mayama.py
```

```
mismatches 0
100 cut 0.001s hpc 0.02s cuts 99
300 cut 0.012s hpc 1.03s cuts 299
600 cut 0.095s hpc 14.54s cuts 599
323:def iqr(X, axis=0):
324-    return np.percentile(X, 75, axis=axis) - np.percentile(X, 25, axis=axis)
325-
326-
```

**Agent calls Bash**

```bash
date -u
```

```
Sat Dec 12 19:17:18 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/t3.py <<'EOF'
import time, numpy as np, pandas as pd, mayama as M, pickle
d=pickle.load(open('/tmp/claude-1001/exp26.pkl','rb')); groups,gk,ch=d['groups'],d['gk'],d['ch']
t=time.time(); r=M.phi_experiment(groups[gk], ch, workers=4); print("100 sessions", time.time()-t)
n=len(ch); E=n*(n-1)/2
phi=np.array([x['phi_a'] for x in r])/E; j=phi.argmax(1); pm=phi.max(1)
size=np.array([x['inside_a'][jj].mean() for x,jj in zip(r,j)])
core=np.array([x['core_a'][jj].mean()/E for x,jj in zip(r,j)])
sd=pd.read_excel('/tmp/claude-1001/pc/SourceData.xlsx',sheet_name=None)
e=sd['Fig4e']; e=e[e['experiment #']==26]; g=sd['Fig4g']; g=g[g['experiment #']==26]
print("phi rel", np.abs(pm/e.Phi_R_mc.values-1).max(), "size eq", np.mean(np.isclose(size,e.main_complex_size.values)), "core rel", np.nanmax(np.abs(core/g.mean_coreness.values-1)))
print([x['identifier'] for x in r[:3]], np.mean([x['t_read'] for x in r]), np.mean([x['t_hpc'] for x in r]))
print("neg", max(x['neg_frac'].max() for x in r))
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t3.py
```

```
100 sessions 44.582467555999756
phi rel 4.460321737664863e-05 size eq 1.0 core rel 2.842631353550118e-05
['EXP26_SESSION001', 'EXP26_SESSION002', 'EXP26_SESSION003'] 1.4571254062652588 0.06414343118667602
neg 0.04827586206896552
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
print(json.dumps(nb['cells'][46]['metadata'])); print(nb['metadata']); print(nb['nbformat'], nb['nbformat_minor']); print(nb['cells'][46].keys())
print(''.join(nb['cells'][6]['source']))"
```

```
{"tags": ["too-large-phi"]}
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
4 5
dict_keys(['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source'])
rows = []
for k in keys:
    ex = data[k]
    ids = [M.parse_identifier(i) for i in ex["identifiers"]]
    st_all = M.states_of(ex["s"])
    same_seq = all(np.array_equal(ex["s"][i], ex["s"][0]) and np.array_equal(ex["o"][i], ex["o"][0])
                   for i in range(len(ex["s"])))
    rows.append(dict(
        exp=exp_no[k], group=k, exps_in_ids=len(set(e for e, _ in ids)),
        sessions=len(ids), session_numbers_1_to_100=sorted(s for _, s in ids) == list(range(1, 101)),
        units=ex["counts"].shape[2], same_channels=ex["same_channels"], same_xy=ex["same_xy"],
        same_stim_xy=ex["same_stim_xy"], unit_groups="/".join(ex["unit_groups"]),
        same_s_o_every_session=same_seq,
        n00=int((st_all[0] == 0).sum()), n10=int((st_all[0] == 1).sum()),
        n01=int((st_all[0] == 2).sum()), n11=int((st_all[0] == 3).sum()),
        spikes_min=int(ex["n_spikes"].min()), spikes_max=int(ex["n_spikes"].max()),
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc; grep -n "zscore\|std(\|OLS\|t_squared\|\*\* 2\|FigS4\|spearmanr" Fig5.py | head -30
```

```
70:    rho, _ = st.spearmanr(VFE_all[i_exp], Phi_R_mc_all[i_exp])
113:    rho, _ = st.spearmanr(Bayesian_surprise_all[i_exp], Phi_R_mc_all[i_exp])
156:    rho, _ = st.spearmanr(Accuracy_all[i_exp], Phi_R_mc_all[i_exp])
199:    rho, _ = st.spearmanr(Bayesian_surpise_contrast_all[i_exp], coreness_contrast_all[i_exp])
222:sigma_t = t.std()
233:    mod_bs = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Bayesian_surprise_Z[i_exp]]))
234:    mod_acc = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Accuracy_Z[i_exp]]))
235:    mod_bs_acc = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Bayesian_surprise_Z[i_exp], Accuracy_Z[i_exp]]))
236:    mod_bs_t = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Bayesian_surprise_Z[i_exp], t]))
237:    mod_acc_t = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Accuracy_Z[i_exp], t]))
238:    mod_bs_acc_t = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[Bayesian_surprise_Z[i_exp], Accuracy_Z[i_exp], t]))
388:    mod_t_t2 = sm.OLS(Phi_R_mc_Z[i_exp], sm.add_constant(np.c_[t,t**2]))
409:forest_plot_beta(beta_t2, beta_se_t2, r"$\beta_{t^2}}$ in $\Phi_R^{mc}\sim t+t^2$", f'{output_path}/FigS4', sheet_name = 'FigS4')
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc; sed -n 215,232p Fig5.py; sed -n 380,392p Fig5.py
```

```
with pd.ExcelWriter("SourceData.xlsx", mode = 'a', if_sheet_exists = 'replace') as writer:
    fig5g_df.to_excel(writer, sheet_name = 'Fig5g', index = False)
forest_plot(rhos_bs_coreness, f'{output_path}/Fig5h', sheet_name = 'Fig5h')


t = np.arange(n_sessions) + 1
mu_t = t.mean()
sigma_t = t.std()
t = (t - mu_t) / sigma_t
n_models = 6
beta_bs = np.zeros((n_models, n_exps))
beta_se_bs = np.zeros((n_models, n_exps))
p_bs = np.zeros((n_models, n_exps))
beta_acc = np.zeros((n_models, n_exps))
beta_se_acc = np.zeros((n_models, n_exps))
p_acc = np.zeros((n_models, n_exps))
R2 = np.zeros((n_models, n_exps))
for i_exp in range(n_exps):
forest_plot_beta(beta_acc[4], beta_se_acc[4], r"$\beta_{Acc}$ in $\Phi_R^{mc}\sim Acc+t$", f'{output_path}/FigS3c', sheet_name = 'FigS3c')
forest_plot_beta(beta_acc[5], beta_se_acc[5], r"$\beta_{Acc}$ in $\Phi_R^{mc}\sim BS+Acc+t$", f'{output_path}/FigS3d', sheet_name = 'FigS3d')
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc; grep -n "Phi_R_mc_Z\s*=\|_Z = \|def zscore\|zscore" Fig5.py utils.py | head
```

```
Fig5.py:60:VFE_Z = Z_score_2d(VFE_all)
Fig5.py:61:Bayesian_surprise_Z = Z_score_2d(Bayesian_surprise_all)
Fig5.py:62:Accuracy_Z = Z_score_2d(Accuracy_all)
Fig5.py:63:Phi_R_mc_Z = Z_score_2d(Phi_R_mc_all)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc; grep -n "def Z_score_2d" -A6 Fig5.py utils.py
```

```
utils.py:309:def Z_score_2d(X):
utils.py-310-    mean = X.mean(axis = 1, keepdims = True)
utils.py-311-    std = X.std(axis = 1, keepdims = True)
utils.py-312-    return (X - mean) / std
utils.py-313-
utils.py-314-def corr_color(rho):
utils.py-315-    if rho > 0.3:
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/cells; cd $TMPDIR/cells
cat > c45.md <<'EOF'
## Claims on Phi_mc, main complexes and coreness

Fifteen claims (fig4b-phi-final-increase, figs4-phi-hill-shaped, fig4c-hill-at-each-tau,
fig4d-main-complex-size-hill, fig4ef-phi-scales-with-size, fig4gh-iqr-tracks-coreness,
fig4i-iqr-inside-main-complex, fig5ab-phi-vfe-weak-positive, fig5cd-phi-bayesian-surprise,
fig5ef-phi-accuracy-weak-positive, fig5-surprise-strongest, tables1-regressions,
figs2-surprise-coefficients-positive, figs3-accuracy-coefficients-weaker,
fig5gh-coreness-contrast-tracks-surprise-contrast) need, for each of the 2,700 sessions and 7
scales tau, the pairwise PhiR matrix of all preferring electrodes (M5) and its complexes, found by
the hierarchical min-cut partition of HPC.m down to single vertices (M6). Each test pools all 27
experiments.

The helper transcribes HPC.m and coreness.m (`M.hpc`, `M.complex_summary`; the minimum cut is
Stoer-Wagner, compiled with numba). On 30 random weighted graphs of 7 vertices its complexes and
main complexes equal those found by enumerating every vertex subset (checked while preparing, not
run here; the comparison below with the paper's Source Data is the check that counts). The cells
below (1) check the vectorised PhiR against the paper's per-pair loop, (2) count negative PhiR
(open detail C) in sessions 1 and 100 of every experiment, (3) run the whole pipeline, all 100
sessions and 7 scales under both readings of C, on the six experiments with fewest preferring
electrodes, and compare it with the per-session values of the Source Data, and (4) time it on the
largest graph and estimate the whole. Preferring electrodes follow reading (b) of M2, the rule the
link claim shows the paper's numbers used.
EOF
cat > c46.py <<'EOF'
import resource
n_pref = np.array([len(res["b"]["s1"][i]) + len(res["b"]["s2"][i]) for i in range(27)])
print("preferring electrodes per experiment (M2 reading b):", dict(zip([exp_no[k] for k in keys], n_pref.tolist())))
pref_ch = {i: data[keys[i]]["channel_id"][np.concatenate([res["b"]["s1"][i], res["b"]["s2"][i]])] for i in range(27)}
# check against the paper's loop on the smallest experiment, session 1
i_small = int(np.argmin(n_pref)); k = keys[i_small]
ser, stt, ident = M.spike_series(groups[k][0], pref_ch[i_small])
print("check session:", ident, "with", len(pref_ch[i_small]), "electrodes")
ser = ser[:, stt != 0]
errs = []
for tau in M.TAUS:
    P = M.phi_r_matrix(ser, tau)
    for i, j in [(0, 1), (2, 5), (7, 3), (len(P) - 1, 0)]:
        errs.append(abs(P[i, j] - M.phi_r_pair_loop(ser, tau, i, j)))
print(f"largest difference from the paper's loop over 28 pairs and scales: {max(errs):.1e}")
EOF
cat > c47.md <<'EOF'
**Negative PhiR (open detail C).** The share of electrode pairs with PhiR below 0, at each scale,
in the first and the last session of every experiment. Where it is 0, readings (a) and (b) of C
give the same graph.
EOF
cat > c48.py <<'EOF'
from concurrent.futures import ProcessPoolExecutor
t1 = time.time()
jobs = [(i, s) for i in range(27) for s in (0, 99)]
with ProcessPoolExecutor(2) as pool:
    negs = list(pool.map(M.neg_phir_session, [groups[keys[i]][s] for i, s in jobs], [pref_ch[i] for i, s in jobs]))
rows = []
for (i, s), (ident, fr, dt) in zip(jobs, negs):
    assert M.parse_identifier(ident) == (exp_no[keys[i]], s + 1)
    rows.append(dict(exp=exp_no[keys[i]], session=s + 1, n=n_pref[i], seconds=round(dt, 1),
                     **{f"tau{t}": f for t, f in zip(M.TAUS, fr)}))
neg_tab = pd.DataFrame(rows)
print(neg_tab.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
fr_all = neg_tab[[f"tau{t}" for t in M.TAUS]].values
print(f"sessions with any negative PhiR: {(fr_all.max(1) > 0).sum()} of {len(neg_tab)}; "
      f"largest share {fr_all.max():.4f}; mean share {fr_all.mean():.5f}; time {(time.time() - t1) / 60:.1f} min")
EOF
cat > c49.md <<'EOF'
**The whole pipeline on six experiments.** For the six experiments with fewer than 300 preferring
electrodes, every session at every scale: PhiR, HPC, Phi_mc (the largest min-cut weight of the
main complexes, divided by n(n - 1)/2), the scale that maximises it, the size of that main complex
over n, the mean normalised coreness, and the electrode IQR (M4) inside and outside the main
complex, as in Fig4.py. Each is compared, session by session, with the paper's Source Data
(sheets Fig4e, Fig4g and Fig4i, whose experiment numbers are the EXP numbers, as the link claim
shows).
EOF
cat > c50.py <<'EOF'
small = [int(i) for i in np.argsort(n_pref) if n_pref[i] < 300]
t1 = time.time()
phi_res = {i: M.phi_experiment(groups[keys[i]], pref_ch[i], workers=4) for i in small}
print(f"{len(small)} experiments ({[exp_no[keys[i]] for i in small]}), 100 sessions x 7 scales each, "
      f"in {(time.time() - t1) / 60:.1f} min")
sd4e, sd4g, sd4i = (sd[s].set_index(["experiment #", "session #"]) for s in ("Fig4e", "Fig4g", "Fig4i"))
phi_exp = {}
rows = []
def within(x, ref, tol=0.01):
    ok = np.isfinite(x) & np.isfinite(ref)
    return int(np.sum(np.abs(x[ok] - ref[ok]) <= tol * np.abs(ref[ok]))), int(ok.sum())
for i in small:
    r = phi_res[i]; ex = exp_no[keys[i]]; n = n_pref[i]; E = n * (n - 1) / 2
    assert [M.parse_identifier(x["identifier"]) for x in r] == [(ex, s) for s in range(1, 101)]
    stt = M.states_of(data[keys[i]]["s"][0])
    pref_idx = np.concatenate([res["b"]["s1"][i], res["b"]["s2"][i]])
    eiqr = M.electrode_iqr(data[keys[i]]["counts"][:, :, pref_idx], stt)
    for rc in "ab":
        P = np.array([x["phi_" + rc] for x in r]) / E
        j = P.argmax(1)
        inside = np.array([x["inside_" + rc][jj] for x, jj in zip(r, j)])
        core = np.array([x["core_" + rc][jj] for x, jj in zip(r, j)]) / E
        with np.errstate(invalid="ignore"):
            q = dict(P=P, phi=P.max(1), tau=np.array(M.TAUS)[j], size=inside.mean(1), coreness=core.mean(1),
                     iqr=eiqr.mean(1), iqr_in=(eiqr * inside).sum(1) / inside.sum(1),
                     iqr_out=(eiqr * ~inside).sum(1) / (~inside).sum(1), core_el=core, pref_idx=pref_idx)
        phi_exp[(i, rc)] = q
        ref = lambda sh, c: sh.loc[ex][c].values
        k_phi, _ = within(q["phi"], ref(sd4e, "Phi_R_mc"))
        k_size, _ = within(q["size"], ref(sd4e, "main_complex_size"), 1e-9)
        k_core, _ = within(q["coreness"], ref(sd4g, "mean_coreness"))
        k_iqr, _ = within(q["iqr"], ref(sd4g, "mean_resp_iqr"))
        k_in, n_in = within(q["iqr_in"], ref(sd4i, "resp_iqr_inside"))
        k_out, n_out = within(q["iqr_out"], ref(sd4i, "resp_iqr_outside"))
        rows.append(dict(exp=ex, n=n, C=rc, sessions_with_negative=int(sum(x["neg_frac"].max() > 0 for x in r)),
                         phi_within_1pct=k_phi, size_equal=k_size, coreness_within_1pct=k_core,
                         mean_iqr_within_1pct=k_iqr, iqr_inside=f"{k_in}/{n_in}", iqr_outside=f"{k_out}/{n_out}",
                         phi_max_rel_err=np.nanmax(np.abs(q["phi"] / ref(sd4e, "Phi_R_mc") - 1)),
                         tau_modal=int(pd.Series(q["tau"]).mode()[0]), size_range=f"{q['size'].min():.2f}-{q['size'].max():.2f}"))
cmp_tab = pd.DataFrame(rows)
print(cmp_tab.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
print("sessions compared per experiment: 100")
EOF
cat > c51.py <<'EOF'
# per-experiment statistics of the Phi claims on these six experiments, against the Source Data
def beta_t2(y):
    t = np.arange(1, 101.0); t = (t - t.mean()) / t.std()
    z = (y - y.mean()) / y.std()
    X = np.c_[np.ones(100), t, t ** 2]
    return np.linalg.lstsq(X, z, rcond=None)[0][2]
rows = []
for i in small:
    ex = exp_no[keys[i]]
    for rc in "ab":
        q = phi_exp[(i, rc)]
        rows.append(dict(exp=ex, C=rc,
            rho_phi_size=st.spearmanr(q["phi"], q["size"])[0], sd_4f=sd["Fig4f"].set_index("experiment #").rho[ex],
            rho_iqr_core=st.spearmanr(q["iqr"], q["coreness"])[0], sd_4h=sd["Fig4h"].set_index("experiment #").rho[ex],
            rho_vfe=st.spearmanr(res["b"]["VFE"][i], q["phi"])[0], sd_5b=sd["Fig5b"].set_index("experiment #").rho[ex],
            rho_bs=st.spearmanr(res["b"]["BS"][i], q["phi"])[0], sd_5d=sd["Fig5d"].set_index("experiment #").rho[ex],
            rho_acc=st.spearmanr(res["b"]["ACC"][i], q["phi"])[0], sd_5f=sd["Fig5f"].set_index("experiment #").rho[ex],
            beta_t2=beta_t2(q["phi"]), sd_S4=sd["FigS4"].set_index("experiment #").beta[ex],
            phi_change_1_to_100=q["phi"][-1] - q["phi"][0]))
rho_tab = pd.DataFrame(rows)
print(rho_tab.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
pairs = [("rho_phi_size", "sd_4f"), ("rho_iqr_core", "sd_4h"), ("rho_vfe", "sd_5b"), ("rho_bs", "sd_5d"),
         ("rho_acc", "sd_5f"), ("beta_t2", "sd_S4")]
ra = rho_tab[rho_tab.C == "a"]
print("largest |ours - Source Data| under reading (a) of C:",
      {a: float(np.abs(ra[a] - ra[b]).max().round(4)) for a, b in pairs})
EOF
cat > c52.md <<'EOF'
The run on six experiments shows that the helper's PhiR and HPC reproduce the paper's Phi_mc,
main-complex size and coreness session by session (the table above gives the counts and the largest
relative error), and with them the per-experiment correlations and t^2 coefficients of the Phi
claims. The fifteen claims each pool all 27 experiments, so six of them do not test any claim; the
cell below times the rest.
EOF
cat > c53.py <<'EOF'
# timing on the largest experiment, session 1: PhiR at 7 scales and the whole HPC of the tau = 64 graph
i_big = int(np.argmax(n_pref)); k = keys[i_big]
ser, stt, ident = M.spike_series(groups[k][0], pref_ch[i_big])
ser = ser[:, stt != 0]
t1 = time.time(); neg = []
for tau in M.TAUS:
    P = M.phi_r_matrix(ser, tau)
    neg.append(float((P[np.triu_indices(len(P), 1)] < 0).mean()))
t_phi = time.time() - t1
n_big = len(pref_ch[i_big])
print(f"{ident}: {n_big} electrodes, PhiR at 7 scales in {t_phi:.1f} s; share of negative PhiR per scale {np.round(neg, 4)}")
t1 = time.time(); cs_big = M.complex_summary(P); t_hpc_big = time.time() - t1
print(f"whole HPC of the {n_big}-vertex graph at tau = 64: {t_hpc_big:.1f} s, {cs_big['n_cuts']} minimum cuts, "
      f"smaller side of the first cut {cs_big['first_cut_smaller_side']} vertex, "
      f"share of cuts splitting off one vertex {cs_big['share_single_vertex_cuts']:.3f}, "
      f"Phi_mc / (n(n-1)/2) = {cs_big['phi'] / (n_big * (n_big - 1) / 2):.3g}")
print("Source Data, same session:", sd["Fig4e"].set_index(["experiment #", "session #"]).loc[(exp_no[k], 1)].to_dict(),
      "(the maximum over scales; this graph is tau = 64 only)")
# measured per-graph HPC time and per-session PhiR time against n, fitted as a power of n
ns = np.array([n_pref[i] for i in small] + [n_big], float)
t_h = np.array([np.median([x["t_hpc"] / 7 for x in phi_res[i]]) for i in small] + [t_hpc_big])
t_p = np.array([np.median([x["t_phir"] for x in phi_res[i]]) for i in small] + [t_phi])
use = ns >= 100
a_h, b_h = np.polyfit(np.log(ns[use]), np.log(t_h[use]), 1)
a_p, b_p = np.polyfit(np.log(ns[use]), np.log(t_p[use]), 1)
print("n:", ns.astype(int).tolist(), "\nHPC s per graph:", np.round(t_h, 3).tolist(), "\nPhiR s per session (7 scales):", np.round(t_p, 2).tolist())
print(f"fitted exponents (n >= 100): HPC {a_h:.2f}, PhiR {a_p:.2f}")
est_h = 700 * np.exp(b_h) * (n_pref.astype(float) ** a_h)
est_p = 100 * np.exp(b_p) * (n_pref.astype(float) ** a_p)
print(f"estimate for all 27 experiments on one core: HPC {est_h.sum() / 3600:.0f} h, PhiR {est_p.sum() / 3600:.1f} h; "
      f"on the runner's 4 cores at best {(est_h.sum() + est_p.sum()) / 4 / 3600:.0f} h")
print(f"of which the 21 experiments not run here: {(est_h.sum() - est_h[small].sum()) / 3600:.0f} h of HPC")
print("peak memory so far (GB):", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
EOF
cat > c54.md <<'EOF'
The whole computation is estimated above at many times the time an entry may take: the protocol
asks that each notebook run in under 60 minutes on the registry's runner (4 CPUs, 16 GB;
docs/protocol.md, "Write the entry", "Keep it fast"), and an author run is stopped after five
hours. The fifteen claims are blocked as too large. The six experiments run here reproduce the
paper's per-session values, so the pipeline is not what blocks them.
EOF
ls
```

```
c45.md
c46.py
c47.md
c48.py
c49.md
c50.py
c51.py
c52.md
c53.py
c54.md
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/cells; cat >> c46.py <<'EOF'
# HPC against the definitions (Methods 5.8): every vertex subset of random 7-vertex graphs, min cut by enumeration
import itertools
rng_c = np.random.default_rng(zlib.crc32(b"mayama-2025/fig4b-phi-final-increase"))
def bf_wmc(W, S):
    return min(W[np.ix_(A, [x for x in S if x not in A])].sum()
               for r in range(1, len(S)) for A in map(list, itertools.combinations(S, r)))
n_bad = 0
for g in range(30):
    X = rng_c.exponential(size=(7, 7)) * (rng_c.random((7, 7)) < 0.6); W = np.triu(X, 1); W = W + W.T
    subs = [S for r in range(2, 8) for S in itertools.combinations(range(7), r)]
    wm = {S: bf_wmc(W, S) for S in subs}
    comp = {S for S in subs if wm[S] > 0 and all(wm[T] < wm[S] for T in subs if set(S) < set(T))}
    main = {S for S in comp if all(wm[T] < wm[S] for T in comp if set(T) < set(S))}
    v, w, is_c, is_m, _ = M.hpc(W)
    n_bad += ({tuple(sorted(v[i])) for i in np.flatnonzero(is_c)} != comp) or ({tuple(sorted(v[i])) for i in np.flatnonzero(is_m)} != main)
print(f"random 7-vertex graphs where HPC's complexes or main complexes differ from enumeration: {n_bad} of 30")
EOF
sed -i 's/The helper transcribes HPC.m and coreness.m (`M.hpc`, `M.complex_summary`; the minimum cut is\nStoer-Wagner, compiled with numba)./X/' c45.md
python - <<'EOF'
p='/tmp/claude-1001/cells/c45.md'; s=open(p).read()
s=s.replace("""Stoer-Wagner, compiled with numba). On 30 random weighted graphs of 7 vertices its complexes and
main complexes equal those found by enumerating every vertex subset (checked while preparing, not
run here; the comparison below with the paper's Source Data is the check that counts). The cells
below (1) check the vectorised PhiR against the paper's per-pair loop, (2) count""","""Stoer-Wagner, compiled with numba). The cells below (1) check the vectorised PhiR against the
paper's per-pair loop, and HPC against the definitions of complexes and main complexes (Methods
5.8) by enumerating every vertex subset of 30 random 7-vertex graphs (the claim's seed), (2) count""")
open(p,'w').write(s)
EOF
grep -n "enumerat" c45.md
```

```
16:5.8) by enumerating every vertex subset of 30 random 7-vertex graphs (the claim's seed), (2) count negative PhiR
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n "5.8 \|main complex is\|is called a complex\|main complex" paper/10.48550-arxiv.2510.04084.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1118,1170p paper/10.48550-arxiv.2510.04084.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='/tmp/claude-1001/cells/c46.py'; s=open(p).read()
s=s.replace("comp = {S for S in subs if wm[S] > 0 and all(wm[T] < wm[S] for T in subs if set(S) < set(T))}",
"comp = {S for S in subs if all(wm[T] < wm[S] for T in subs if set(S) < set(T))}")
s=s.replace("main = {S for S in comp if all(wm[T] < wm[S] for T in comp if set(T) < set(S))}",
"main = {S for S in comp if all(wm[T] <= wm[S] for T in subs if set(T) < set(S))}")
open(p,'w').write(s)
EOF
cat > $TMPDIR/t4.py <<'EOF'
import zlib, time, numpy as np, mayama as M
t=time.time()
exec(open('/tmp/claude-1001/cells/c46.py').read().split("# HPC against")[1].split("\n",1)[1])
print(time.time()-t)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t4.py
```

```
random 7-vertex graphs where HPC's complexes or main complexes differ from enumeration: 1 of 30
1.236520528793335
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/t5.py <<'EOF'
import zlib, itertools, numpy as np, mayama as M
rng_c = np.random.default_rng(zlib.crc32(b"mayama-2025/fig4b-phi-final-increase"))
def bf_wmc(W, S):
    return min(W[np.ix_(A, [x for x in S if x not in A])].sum() for r in range(1, len(S)) for A in map(list, itertools.combinations(S, r)))
for g in range(30):
    X = rng_c.exponential(size=(7, 7)) * (rng_c.random((7, 7)) < 0.6); W = np.triu(X, 1); W = W + W.T
    subs = [S for r in range(2, 8) for S in itertools.combinations(range(7), r)]
    wm = {S: bf_wmc(W, S) for S in subs}
    comp = {S for S in subs if all(wm[T] < wm[S] for T in subs if set(S) < set(T))}
    main = {S for S in comp if all(wm[T] <= wm[S] for T in subs if set(T) < set(S))}
    main2 = {S for S in comp if all(wm[T] < wm[S] for T in comp if set(T) < set(S))}
    v, w, is_c, is_m, _ = M.hpc(W)
    hc={tuple(sorted(v[i])) for i in np.flatnonzero(is_c)}; hm={tuple(sorted(v[i])) for i in np.flatnonzero(is_m)}
    if hc!=comp or hm!=main:
        print(g, "comp diff", [(S,wm[S]) for S in hc^comp], "main diff", [(S,wm[S]) for S in hm^main], "main2 ok", hm==main2)
        print([(S,round(wm[S],3)) for S in sorted(main)], [(S,round(wm[S],3)) for S in sorted(hm)])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t5.py
```

```
14 comp diff [((0, 1, 2, 3, 4, 6), np.float64(1.1184997231694254))] main diff [] main2 ok True
[((1, 2, 4), np.float64(3.669))] [((np.int64(1), np.int64(2), np.int64(4)), np.float64(3.669))]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat >> $TMPDIR/t5.py <<'EOF'
rng_c = np.random.default_rng(zlib.crc32(b"mayama-2025/fig4b-phi-final-increase"))
for g in range(15):
    X = rng_c.exponential(size=(7, 7)) * (rng_c.random((7, 7)) < 0.6); W = np.triu(X, 1); W = W + W.T
print(np.round(W,2)); print("whole", bf_wmc(W, list(range(7))))
v, w, is_c, is_m, _ = M.hpc(W)
for a,b,c in zip(v,w,is_c): print(a, round(b,4), c)
S=(0,1,2,3,4,6); print("cuts of whole of weight", [ (A, W[np.ix_(list(A),[x for x in range(7) if x not in A])].sum()) for r in range(1,4) for A in itertools.combinations(range(7),r) if W[np.ix_(list(A),[x for x in range(7) if x not in A])].sum()<1.2])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t5.py 2>&1 | tail -25
```

```
14 comp diff [((0, 1, 2, 3, 4, 6), np.float64(1.1184997231694254))] main diff [] main2 ok True
[((1, 2, 4), np.float64(3.669))] [((np.int64(1), np.int64(2), np.int64(4)), np.float64(3.669))]
[[0.   0.23 0.   1.12 0.   0.   0.26]
 [0.23 0.   1.2  0.63 2.47 0.   0.22]
 [0.   1.2  0.   0.   2.72 0.   1.26]
 [1.12 0.63 0.   0.   0.   0.   0.  ]
 [0.   2.47 2.72 0.   0.   3.55 0.58]
 [0.   0.   0.   0.   3.55 0.   0.  ]
 [0.26 0.22 1.26 0.   0.58 0.   0.  ]]
whole 1.1184997231694251
[0 1 2 3 4 5 6] 1.1185 True
[0 3] 1.1154 False
[1 2 4 5 6] 2.0608 True
[1 2 4 5] 3.55 True
[1 2 4] 3.6693 True
[2 4] 2.7244 False
cuts of whole of weight [((0, 3), np.float64(1.1184997231694251))]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='/tmp/claude-1001/cells/c46.py'; s=open(p).read()
s=s.replace("comp = {S for S in subs if all(wm[T] < wm[S] for T in subs if set(S) < set(T))}",
"comp = {S for S in subs if all(wm[T] < wm[S] - 1e-12 for T in subs if set(S) < set(T))}   # 1e-12: equal sums in another order")
s=s.replace("main = {S for S in comp if all(wm[T] <= wm[S] for T in subs if set(T) < set(S))}",
"main = {S for S in comp if all(wm[T] <= wm[S] + 1e-12 for T in subs if set(T) < set(S))}")
open(p,'w').write(s)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t4.py
```

```
random 7-vertex graphs where HPC's complexes or main complexes differ from enumeration: 0 of 30
1.2223470211029053
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/scaf.py <<'EOF'
import io, time, zlib, pickle, numpy as np, pandas as pd, scipy.stats as st, mayama as M
from collections import Counter
t0=time.time()
d=pickle.load(open('/tmp/claude-1001/exp26.pkl','rb')); groups=d['groups']
want={26,9}; sel={}
for k,ids in groups.items():
    e=M.parse_identifier(M.read_header(ids[0])["identifier"])[0]
    if e in want: sel[k]=ids
data=M.read_all(sel, workers=2, psth=False)
keys=sorted(data, key=lambda k: M.parse_identifier(data[k]["identifiers"][0])[0])
exp_no={k: M.parse_identifier(data[k]["identifiers"][0])[0] for k in keys}
res={"b":dict(s1=[],s2=[],BS=[],ACC=[],VFE=[])}
for k in keys:
    ex=data[k]; stt=M.states_of(ex["s"][0])
    s1,s2=M.preferring(ex["counts"], M.states_of(ex["s"]), "b")
    F=M.fep(ex["counts"], stt, ex["o"][0], s1, s2)
    res["b"]["s1"].append(s1); res["b"]["s2"].append(s2)
    for q in ["BS","ACC","VFE"]: res["b"][q].append(F[q].sum((1,2)))
for q in ["BS","ACC","VFE"]: res["b"][q]=np.array(res["b"][q])
sd=pd.read_excel('/tmp/claude-1001/pc/SourceData.xlsx', sheet_name=None)
print("setup", time.time()-t0)
for c in ["c46.py","c48.py","c50.py","c51.py","c53.py"]:
    src=open('/tmp/claude-1001/cells/'+c).read().replace("range(27)","range(len(keys))").replace("np.argmax(n_pref)","np.argmax(n_pref)")
    t=time.time(); exec(src); print("== cell",c,time.time()-t)
EOF
PYTHONPATH=. timeout 3000 $TMPDIR/venv/bin/python $TMPDIR/scaf.py 2>&1 | tail -60
```

```
setup 184.282066822052
preferring electrodes per experiment (M2 reading b): {9: 81, 26: 30}
check session: EXP26_SESSION001 with 30 electrodes
largest difference from the paper's loop over 28 pairs and scales: 1.7e-18
random 7-vertex graphs where HPC's complexes or main complexes differ from enumeration: 0 of 30
== cell c46.py 3.4052112102508545
 exp  session  n  seconds   tau1   tau2   tau4   tau8  tau16  tau32  tau64
   9        1 81   2.8000 0.0012 0.0003 0.0019 0.0000 0.0000 0.0000 0.0000
   9      100 81   2.5000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  26        1 30   1.8000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  26      100 30   1.6000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
sessions with any negative PhiR: 1 of 4; largest share 0.0019; mean share 0.00012; time 0.1 min
== cell c48.py 4.379212141036987
2 experiments ([26, 9]), 100 sessions x 7 scales each, in 2.4 min
 exp  n C  sessions_with_negative  phi_within_1pct  size_equal  coreness_within_1pct  mean_iqr_within_1pct iqr_inside iqr_outside  phi_max_rel_err  tau_modal size_range
  26 30 a                      17              100         100                   100                   100     22/100      22/100          4.5e-05         64  0.07-0.90
  26 30 b                      17              100         100                   100                   100     22/100      22/100          4.5e-05         64  0.07-0.90
   9 81 a                      56              100         100                   100                   100      1/100       1/100          1.7e-14         64  0.10-0.86
   9 81 b                      56              100         100                   100                   100      1/100       1/100          1.7e-14         64  0.10-0.86
sessions compared per experiment: 100
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pc; sed -n 25,60p Fig4.py; grep -n "prefer" Fig2c-d.py | head -20
```

```
main_complex_size_all = []
mean_coreness_all = []
mean_response_iqr_all = []
response_iqr_inside_all = []
response_iqr_outside_all = []
for exp_id, exp_dir in enumerate(exp_dirs):
    neuronal_responses = np.load(f'{exp_dir}/neuronal_responses.npy')
    s1_preferring_electrodes = np.load(f'{exp_dir}/s1_preferring_electrodes.npy')
    s2_preferring_electrodes = np.load(f'{exp_dir}/s2_preferring_electrodes.npy')
    source_states = np.load(f'{exp_dir}/hidden_source_states.npy')
    source_states = source_states[:, 0] * 1 + source_states[:, 1] * 2
    n_channels = neuronal_responses.shape[2]

    preferring_electrodes = np.concatenate([s1_preferring_electrodes, s2_preferring_electrodes])
    n_prefs = len(preferring_electrodes)
    n_stims = (source_states != 0).sum()
    n_obs = 290

    temporal_scales = [1 << i for i in range(7)]
    
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
p='/tmp/claude-1001/scaf.py'; s=open(p).read()
s=s.replace('for c in ["c46.py","c48.py","c50.py","c51.py","c53.py"]:','for c in ["c46.py","c50.py"]:')
s+='''
import pickle
pickle.dump(dict(phi_exp=phi_exp, keys=keys, exp_no=exp_no, small=small, counts={i:data[keys[i]]["counts"] for i in small}, s={i:data[keys[i]]["s"][0] for i in small}, res_b={q:res["b"][q] for q in ["s1","s2"]}), open('/tmp/claude-1001/scaf.pkl','wb'))
'''
open(p,'w').write(s)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/scaf.py 2>&1 | tail -3
cat > $TMPDIR/t6.py <<'EOF'
import pickle, numpy as np, pandas as pd, mayama as M
d=pickle.load(open('/tmp/claude-1001/scaf.pkl','rb'))
sd=pd.read_excel('/tmp/claude-1001/pc/SourceData.xlsx', sheet_name='Fig4i').set_index(["experiment #","session #"])
for i in d['small']:
    q=d['phi_exp'][(i,'a')]; ex=d['exp_no'][d['keys'][i]]
    s1,s2=d['res_b']['s1'][i], d['res_b']['s2'][i]; pref=np.concatenate([s1,s2])
    stt=M.states_of(d['s'][i]); eiqr=M.electrode_iqr(d['counts'][i][:,:,pref], stt)
    inside=np.array([q['iqr_in']]) # placeholder
    # recover inside masks: recompute from core? use stored? 
    ref_in=sd.loc[ex].resp_iqr_inside.values; ref_out=sd.loc[ex].resp_iqr_outside.values
    print(ex, np.round(q['iqr_in'][:5],4), np.round(ref_in[:5],4), np.round(q['iqr_out'][:5],4), np.round(ref_out[:5],4), np.round(q['size'][:5],3))
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t6.py
```

```
9 81 b                      56              100         100                   100                   100      1/100       1/100          1.7e-14         64  0.10-0.86
sessions compared per experiment: 100
== cell c50.py 144.44531750679016
26 [0.25   0.1607 0.2201 0.1667 0.1324] [0.0962 0.0179 0.1549 0.1071 0.0882] [0.0147 0.0625 0.     0.1111 0.1154] [0.1324 0.1875 0.2143 0.25   0.1731] [0.433 0.467 0.767 0.7   0.567]
9 [0.3015 0.4444 0.223  0.1984 0.244 ] [0.0809 0.0741 0.0625 0.0557 0.0242] [0.0319 0.0185 0.0068 0.0071 0.005 ] [0.1915 0.2037 0.1976 0.1946 0.1412] [0.42  0.333 0.543 0.568 0.383]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/t7.py <<'EOF'
import pickle, numpy as np, pandas as pd, mayama as M
d=pickle.load(open('/tmp/claude-1001/scaf.pkl','rb')); g=pickle.load(open('/tmp/claude-1001/exp26.pkl','rb'))
sd=pd.read_excel('/tmp/claude-1001/pc/SourceData.xlsx', sheet_name='Fig4i').set_index(["experiment #","session #"])
i=[j for j in d['small'] if d['exp_no'][d['keys'][j]]==26][0]
s1,s2=d['res_b']['s1'][i], d['res_b']['s2'][i]; pref=np.concatenate([s1,s2])
r=M.phi_experiment(g['groups'][g['gk']], g['ch'], workers=4)
n=len(pref); E=n*(n-1)/2
P=np.array([x['phi_a'] for x in r]); j=P.argmax(1); inside=np.array([x['inside_a'][jj] for x,jj in zip(r,j)])
stt=M.states_of(d['s'][i]); eiqr=M.electrode_iqr(d['counts'][i][:,:,pref], stt)
ref_in=sd.loc[26].resp_iqr_inside.values; ref_out=sd.loc[26].resp_iqr_outside.values
def show(nm, ins):
    a=(eiqr*ins).sum(1)/ins.sum(1); b=(eiqr*~ins).sum(1)/(~ins).sum(1)
    print(nm, np.mean(np.isclose(a,ref_in,rtol=1e-2)), np.mean(np.isclose(b,ref_out,rtol=1e-2)), a.mean(), b.mean())
show("ours", inside)
order=np.argsort(pref)   # position in sorted order -> position in s1s2 order
ins_sorted=np.zeros_like(inside); 
# the mask index k refers to sorted electrode k: paper multiplies eiqr[k] (s1s2 order) by membership of sorted electrode k
ins_sorted = inside[:, order]
show("sorted-order mask", ins_sorted)
ins_rev = np.zeros_like(inside); ins_rev[:, order] = inside
show("inverse", ins_rev)
print("ref means", ref_in.mean(), ref_out.mean())
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t7.py
```

```
ours 0.22 0.22 0.26566998974419387 0.062480851676737316
sorted-order mask 0.07 0.07 0.1536461265452882 0.12986814703157434
inverse 0.1 0.1 0.11325174134222542 0.1714016059730124
ref means 0.23302239902279823 0.09032893958999004
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat >> $TMPDIR/t7.py <<'EOF'
# mask positions follow order X (X[k] = s1s2-position of the k-th electrode of the PhiR graph); paper multiplies eiqr[:,k] by mask[:,k]
def remap(perm):  # perm: graph order -> s1s2 positions ; our inside is in s1s2 order
    return inside[:, perm]
n1=len(s1)
cands={"s2 then s1": np.r_[np.arange(n1,n), np.arange(n1)], "reversed": np.arange(n)[::-1], "by channel id": np.argsort(g['ch'])}
for nm,pm in cands.items(): show(nm, remap(pm))
rng=np.random.default_rng(1)
show("random", inside[:, rng.permutation(n)])
print(len(s1), len(s2), pref[:10], g['ch'][:10])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t7.py 2>&1 | tail -8
```

```
sorted-order mask 0.07 0.07 0.1536461265452882 0.12986814703157434
inverse 0.1 0.1 0.11325174134222542 0.1714016059730124
ref means 0.23302239902279823 0.09032893958999004
s2 then s1 0.02 0.02 0.09891998042843443 0.17046149026877544
reversed 0.07 0.07 0.11448682518991107 0.16127102634897383
by channel id 0.07 0.07 0.1536461265452882 0.12986814703157434
random 0.05 0.05 0.15616285511165587 0.13147107497903135
22 8 [ 44 231 264 285 316 383 406 407 423 424] [ 44 231 264 285 316 383 406 407 423 424]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat >> $TMPDIR/t7.py <<'EOF'
for sh in [-2,-1,1,2]:
    show(f"roll {sh}", np.roll(inside, sh, axis=1))
# other tau: inside at each fixed tau
for t in range(7):
    show(f"tau idx {t}", np.array([x['inside_a'][t] for x in r]))
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t7.py 2>&1 | tail -11
```

```
roll -2 0.06 0.06 0.13811711423794856 0.1394006219746406
roll -1 0.11 0.11 0.15543494153422643 0.12414182837083443
roll 1 0.08 0.08 0.17532554403804426 0.1270970847849165
roll 2 0.03 0.03 0.17288928941058515 0.12276238822999132
tau idx 0 0.02 0.03 0.3015407423727373 0.12095869414072843
tau idx 1 0.04 0.05 0.25376032670996873 0.1236746780699586
tau idx 2 0.03 0.03 0.23669161611174439 0.1255200311377985
tau idx 3 0.06 0.02 0.25717446387139686 0.11272171632872309
tau idx 4 0.01 0.01 0.295188343572805 0.09969708248533231
tau idx 5 0.04 0.04 0.3082341689648454 0.08514097138266777
tau idx 6 0.22 0.21 0.2657626468828069 0.058841666958227484
```

**Agent calls Bash**

```bash
date -u; cd entries/mayama-2025; cat >> $TMPDIR/t7.py <<'EOF'
d0=M.read_session(g['groups'][g['gk']][0], psth=False)
xy=d0['elec_xy']; chs=d0['channel_id']
pos={c:k for k,c in enumerate(chs)}
pxy=np.array([xy[pos[c]] for c in g['ch']])
print(pxy[:5])
W=int(round((xy[:,0].max()-xy[:,0].min())/17.5))+1
for nm, key in {"y then x": np.lexsort((pxy[:,0], pxy[:,1])), "x then y": np.lexsort((pxy[:,1], pxy[:,0]))}.items():
    show(nm, inside[:, key])
    inv=np.argsort(key); show(nm+" inv", inside[:, inv])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t7.py 2>&1 | tail -10
```

```
Sat Dec 12 19:35:32 UTC 2026
tau idx 6 0.22 0.21 0.2657626468828069 0.058841666958227484
[[3465.  1365. ]
 [3202.5  910. ]
 [3500.  1995. ]
 [ 280.  1995. ]
 [3272.5  245. ]]
y then x 0.0 0.0 0.11158831073313212 0.191097638868665
y then x inv 0.05 0.05 0.09742269845005051 0.18632658900701493
x then y 0.04 0.04 0.09814002809772955 0.1779880597462353
x then y inv 0.09 0.09 0.15584726142090294 0.13117859729787396
```

**Agent calls Bash**

```bash
cd $TMPDIR/cells; python - <<'EOF'
p='c50.py'; s=open(p).read()
s=s.replace('''                         phi_max_rel_err=''','''                         iqr_in_mean=np.nanmean(q["iqr_in"]), sd_in_mean=np.nanmean(ref(sd4i, "resp_iqr_inside")),
                         iqr_out_mean=np.nanmean(q["iqr_out"]), sd_out_mean=np.nanmean(ref(sd4i, "resp_iqr_outside")),
                         in_gt_out=int(np.sum(q["iqr_in"] > q["iqr_out"])),
                         sd_in_gt_out=int(np.sum(ref(sd4i, "resp_iqr_inside") > ref(sd4i, "resp_iqr_outside"))),
                         phi_max_rel_err=''')
s=s.replace('print(cmp_tab.to_string(index=False, float_format=lambda v: f"{v:.2g}"))','print(cmp_tab.to_string(index=False, float_format=lambda v: f"{v:.3g}"))')
open(p,'w').write(s)
EOF
cat > c49b.md <<'EOF'
The check above takes B = 1/2 dh' chi dh as given. The criterion also names the second-order
expansion of the KL divergence (Supplementary Note, p. 39), which the cell below checks exactly:
for N = 8 the Ising distribution P(s) proportional to exp(h's + s'Ks/2) is enumerated over its 256
states, at the coupling scales of the table above, and the exact B = KL(P_{h + dh} || P_h) is
compared with 1/2 dh' F dh, F the exact covariance at h (and at h + dh), for dh scaled by 1, 1/2 and
1/4. The remainder should shrink as the cube of the scale. The mean-field B of the table above is
set beside the exact B, to show how far the mean-field step (chi in place of F) moves it.
EOF
cat > c49b.py <<'EOF'
import itertools
Sx = np.array(list(itertools.product([-1.0, 1.0], repeat=N)))
def ising(hv, K):
    E = Sx @ hv + 0.5 * np.einsum("si,ij,sj->s", Sx, K, Sx)
    p = np.exp(E - E.max()); return p / p.sum()
def cov(p):
    m = p @ Sx; return (Sx - m).T @ ((Sx - m) * p[:, None])
rows = []
for c, lam_s, B_mf in zip(th.c, th.lambda_star, th.B):
    K = c * K0; pp = ising(h, K); F = cov(pp)
    for eps in (1.0, 0.5, 0.25):
        d = eps * dh; po = ising(h + d, K)
        B_ex = float(np.sum(po * np.log(po / pp)))
        B2 = 0.5 * d @ F @ d; B2o = 0.5 * d @ cov(po) @ d
        rows.append(dict(lambda_star=lam_s, eps=eps, B_exact=B_ex, B_2nd_Fh=B2, B_2nd_Fho=B2o,
                         rel_err_Fh=(B_ex - B2) / B_ex, remainder_over_eps3=(B_ex - B2) / eps ** 3,
                         mean_field_over_exact=(B_mf * eps ** 2) / B_ex))
kl = pd.DataFrame(rows)
print(kl.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
print("largest |relative error| of the second-order form (F at h), eps = 1:", f"{kl[kl.eps == 1].rel_err_Fh.abs().max():.2g}",
      "| eps = 1/4:", f"{kl[kl.eps == 0.25].rel_err_Fh.abs().max():.2g}")
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
s=''.join(nb['cells'][49]['source']).replace('rows.append(dict(lambda_star=lam[j],','rows.append(dict(c=c, lambda_star=lam[j],')
open('$TMPDIR/cells/c49.py','w').write(s)"
cat > $TMPDIR/t8.py <<'EOF'
import zlib, numpy as np, pandas as pd, scipy.stats as st
exec(open('/tmp/claude-1001/cells/c49.py').read()); exec(open('/tmp/claude-1001/cells/c49b.py').read())
EOF
$TMPDIR/venv/bin/python $TMPDIR/t8.py
```

```
c  lambda_star   chi_err         B     B_err     C_err    Phi   Phi_err  B_times_1mlam  Astar_over_2  Phi_times_1mlam  B_over_2AstarPhi
0.1663          0.5 8.882e-16 0.0003855 1.626e-19 1.332e-15 0.4771  1.11e-16      0.0001928     5.721e-05           0.2386             3.531
0.2662          0.8 3.886e-15 0.0006015 4.337e-19 2.137e-15  1.969 1.776e-15      0.0001203     5.721e-05           0.3937             1.335
0.2994          0.9 4.441e-15 0.0009156 1.409e-18  4.33e-15    3.8 2.665e-15      9.156e-05     5.721e-05             0.38             1.053
0.3161         0.95 4.885e-14  0.001507 9.541e-18 2.487e-14  6.775 3.464e-14      7.533e-05     5.721e-05           0.3388            0.9716
0.3294         0.99 1.659e-12  0.006102 3.175e-16   8.1e-13  27.35 1.322e-12      6.102e-05     5.721e-05           0.2735             0.975
 0.331        0.995 1.471e-12   0.01183 2.776e-16  1.35e-13  52.44  1.35e-13      5.913e-05     5.721e-05           0.2622            0.9854
0.3327       0.9979 5.571e-12   0.02738 1.093e-15 4.007e-12  120.6 6.807e-12      5.796e-05     5.715e-05           0.2553            0.9932
Spearman rho between B and Phi_atom over the scales: 1.000
 lambda_star  eps   B_exact  B_2nd_Fh  B_2nd_Fho  rel_err_Fh  remainder_over_eps3  mean_field_over_exact
         0.5    1 0.0003314 0.0003314  0.0003313  -0.0001819           -6.029e-08                  1.163
         0.5  0.5 8.285e-05 8.285e-05  8.285e-05    -4.6e-05           -3.049e-08                  1.163
         0.5 0.25 2.071e-05 2.071e-05  2.071e-05  -1.176e-05           -1.559e-08                  1.163
         0.8    1 0.0003405 0.0003405  0.0003404   -0.000209           -7.117e-08                  1.767
         0.8  0.5 8.513e-05 8.514e-05  8.513e-05  -5.287e-05           -3.601e-08                  1.766
         0.8 0.25 2.128e-05 2.128e-05  2.128e-05  -1.352e-05           -1.842e-08                  1.766
         0.9    1 0.0003433 0.0003434  0.0003433  -0.0002169           -7.447e-08  
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
import json, uuid
p='reproduce_mayama_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
D='/tmp/claude-1001/cells/'
def src(t): 
    t=t.rstrip('\n'); lines=t.split('\n'); return [l+'\n' for l in lines[:-1]]+[lines[-1]]
def cell(kind, text, tags=None):
    c={'cell_type':kind,'id':uuid.uuid4().hex[:8],'metadata':({'tags':tags} if tags else {}),'source':src(text)}
    if kind=='code': c['execution_count']=None; c['outputs']=[]
    return c
def get(i): return ''.join(C[i]['source'])
def setsrc(i,t): C[i]['source']=src(t)
# cell 9: ages of all experiments
setsrc(9, '''# finding: subject age
with M.open_nwb(groups[keys[0]][0]) as f:
    print("subject age:", f["general/subject/age"][()], "| reference:", f["general/subject/age"].attrs.get("reference"))
    print("subject description:", f["general/subject/description"][()])
print("ages over the first file of every experiment:", dict(Counter(hdr.subject_age)), "| references:",
      dict(Counter(hdr.subject_age_reference)), f"({len(hdr)} experiments)")
print("DIV in the descriptions:", int(hdr.DIV.min()), "to", int(hdr.DIV.max()))''')
# cell 19: state the misdescription outright
setsrc(19, get(19)+'''

The claims file names reading (a) as the main one, since the Methods come first. The link claim
below shows that the paper's numbers were made with reading (b): the Source Data match in 27 of 27
experiments under (b) and in 4 under (a). Methods 5.3 therefore do not describe the rule the paper's
results use; the code's extra condition is unreported. Each claim below shows both readings; where
they give different outcomes (preferring-electrode-counts and fig3e-source-specific-surprise), the
outcome follows reading (b), the rule shown to have made the paper's numbers.''')
# cell 25: boolean condition
s=get(25)
s=s.replace('''pk = pd.DataFrame(rows)''','''pk = pd.DataFrame(rows)
pk["late_max_above_min"] = pk.late_max > pk.value_at_min
pk["in_90_220"] = pk.late_max_at.between(90, 220)''')
s=s.replace('''for nm in list(curves)[:3]:
    r = ''','''for nm in list(curves)[:2]:
    q = pk[pk.reading == nm]
    print(f"criterion under {nm}: late maximum above the minimum in all three states: {bool(q.late_max_above_min.all())}; "
          f"(1,0) and (0,1) late maxima in 90-220 ms: {bool(q[q.state.isin(['(1,0)', '(0,1)'])].in_90_220.all())}")
for nm in list(curves)[:3]:
    r = ''')
setsrc(25,s)
# cell 28: ddof 0
s=get(28)
s=s.replace('''print(pd.DataFrame(rows).round(1).to_string(index=False))
print("paper: 352.0 +/- 359.3, 353.1 +/- 347.5, 287.7 +/- 311.0")''','''print(pd.DataFrame(rows).round(1).to_string(index=False))
print("paper: 352.0 +/- 359.3, 353.1 +/- 347.5, 287.7 +/- 311.0")
# the SDs above are sample SDs (ddof = 1); the paper's appear to be population SDs (ddof = 0)
n1 = np.array([len(x) for x in res["b"]["s1"]]); n2 = np.array([len(x) for x in res["b"]["s2"]]); n0 = n_table - n1 - n2
print(f"reading (b), electrode table, population SDs (ddof = 0): {n1.std():.1f}, {n2.std():.1f}, {n0.std():.1f}")
print(f"ratio sample/population SD = sqrt(27/26) = {np.sqrt(27 / 26):.4f}; DIV: SD ddof = 1 {hdr.DIV.std(ddof=1):.2f}, "
      f"ddof = 0 {hdr.DIV.std(ddof=0):.2f} (paper 6.96)")''')
setsrc(28,s)
# 46.. replace cells 45,46,47
new=[cell('markdown',open(D+'c45.md').read()), cell('code',open(D+'c46.py').read(),['phi-check']),
     cell('markdown',open(D+'c47.md').read()), cell('code',open(D+'c48.py').read(),['negative-phir']),
     cell('markdown',open(D+'c49.md').read()), cell('code',open(D+'c50.py').read(),['phi-small']),
     cell('code',open(D+'c51.py').read(),['phi-small-stats']), cell('markdown',open(D+'c52.md').read()),
     cell('code',open(D+'c53.py').read(),['too-large-phi']), cell('markdown',open(D+'c54.md').read())]
# theory cells: 49 code updated, insert c49b after 50? place after code 49 and before result 50
setsrc(49, open(D+'c49.py').read())
theory_new=[cell('markdown',open(D+'c49b.md').read()), cell('code',open(D+'c49b.py').read(),['claim:theory-shared-critical-mode'])]
C2 = C[:45] + new + C[48:50] + theory_new + C[50:]
nb['cells']=C2
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
for i,c in enumerate(C2): print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:60].replace('\n',' '))
EOF
```

```
0 markdown None # Reproducing Mayama et al. (2025) from dandiset 001611  **P
1 code None import io import time import urllib.request import zlib from
2 markdown None ## Data check  First the metadata of one file per experiment
3 code ['sanity'] hdr = [] for key, ids in groups.items():     h = M.read_head
4 markdown None Now every session of every experiment, read in parallel and 
5 code None t1 = time.time() data = M.read_all(groups, workers=6) print(
6 code ['sanity'] rows = [] for k in keys:     ex = data[k]     ids = [M.parse
7 code ['sanity'] # recordings deposited more than once: identical spike-time 
8 markdown None Each group of 100 files carries one EXP number in its identi
9 code ['finding-subject-age'] # finding: subject age with M.open_nwb(groups[keys[0]][0]) a
10 code ['sanity'] # Trial table: times, intervals and the generative process e
11 markdown None Trial starts are 1000 apart and spike times run to about 260
12 code ['finding-times-in-ms'] # finding: times are milliseconds, labelled seconds import h
13 markdown None **Stimulus timing.** The stimulation time is taken to be eac
14 code ['sanity'] shifts = data[keys[0]]["shifts"] rows = [] for k in keys:   
15 code ['sanity'] # fine PSTH around the start, all electrodes, from the summe
16 markdown None The contrast between stimulated and (0,0) trials is largest 
17 markdown None **Source Data.** The paper's Source Data is read from its co
18 code None SD_URL = ("https://raw.githubusercontent.com/yunipoke/Bridgi
19 markdown None ## Measures shared by the claims  Preferring electrodes unde
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py check entries/mayama-2025 2>&1 | tail -15
```

```
Sat Dec 12 19:37:08 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/mayama-2025 > $TMPDIR/run1.log 2>&1; tail -20 $TMPDIR/run1.log; date -u
```

```
real	62m52.596s
user	173m12.481s
sys	5m34.986s
Installed kernelspec registry-mayama-2025 in executed/mayama-2025/.venv/share/jupyter/kernels/registry-mayama-2025
took 63 minutes; the limit is 60
0 error(s)
FAIL  reproduce_mayama_2025.ipynb  (3759 s)
Sat Dec 12 20:40:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -la executed/mayama-2025/; python - <<'EOF'
import json
nb=json.load(open('executed/mayama-2025/reproduce_mayama_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    m=c['metadata'].get('execution',{})
    out=''.join(o.get('text','') if 'text' in o else str(o.get('data',{}).get('text/plain','')) + o.get('evalue','') for o in c.get('outputs',[]))
    print('=====',i, m.get('iopub.execute_input','')[11:19], m.get('shell.execute_reply','')[11:19]); 
    if i>=45: print(out[:6000])
EOF
```

```
Exit code 1
total 184
drwxr-xr-x 3 runner runner   4096 Dec 12 19:37 .
drwxr-xr-x 3 runner runner   4096 Dec 12 19:08 ..
drwxr-xr-x 6 runner runner   4096 Dec 12 19:37 .venv
-rw-r--r-- 1 runner runner 169352 Dec 12 20:40 reproduce_mayama_2025.ipynb
-rw-r--r-- 1 runner runner    202 Dec 12 20:40 result.json
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
TypeError: sequence item 0: expected str instance, list found
```

**Agent calls Bash**

```bash
cd  cat executed/mayama-2025/result.json; python - <<'EOF'
import json
nb=json.load(open('executed/mayama-2025/reproduce_mayama_2025.ipynb'))
def txt(o):
    if 'text' in o: t=o['text']; return ''.join(t) if isinstance(t,list) else t
    if 'data' in o: t=o['data'].get('text/plain',''); return ''.join(t) if isinstance(t,list) else t
    return o.get('ename','')+': '+o.get('evalue','')
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    m=c['metadata'].get('execution',{})
    print('=====',i, m.get('iopub.execute_input','')[11:19], m.get('shell.execute_reply','')[11:19])
    if i>=45 or i in (9,25,28): print(''.join(txt(o) for o in c.get('outputs',[]))[:6000])
EOF
```

```
{
 "entry": "mayama-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_mayama_2025.ipynb",
   "ok": false,
   "seconds": 3759,
   "error": "took 63 minutes; the limit is 60"
  }
 ]
}
===== 1 19:37:33 19:37:39
===== 3 19:37:39 19:38:13
===== 5 19:38:13 19:53:36
===== 6 19:53:36 19:53:36
===== 7 19:53:36 19:53:36
===== 9 19:53:36 19:53:37
subject age: b'P0D' | reference: birth
subject description: b'Embryonic day 18 (E18) dissociated cortical culture of days in vitro (DIV) 9'
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd  echo threadpoolctl >> entries/mayama-2025/requirements.in; python tools/entry.py lock entries/mayama-2025 2>&1 | tail -1; grep "^threadpoolctl" entries/mayama-2025/requirements.lock.txt; VIRTUAL_ENV=$TMPDIR/venv uv pip install -q -r entries/mayama-2025/requirements.lock.txt; cd entries/mayama-2025; python - <<'EOF'
p='mayama.py'; s=open(p).read()
s=s.replace("import numba\nimport numpy as np","import numba\nimport numpy as np\nfrom threadpoolctl import threadpool_limits")
s=s.replace('''def phi_session(asset_id, channel_ids):''','''def phi_session(asset_id, channel_ids, blas_threads=1):''')
s=s.replace('''    otherwise it equals (a). Returns per-scale arrays and timings."""
    import time as _t''','''    otherwise it equals (a). Returns per-scale arrays and timings. Run in
    parallel, so linear algebra is limited to `blas_threads` threads."""
    with threadpool_limits(blas_threads):
        return _phi_session(asset_id, channel_ids)


def _phi_session(asset_id, channel_ids):
    import time as _t''')
s=s.replace('''def neg_phir_session(asset_id, channel_ids):
    """Fraction of negative PhiR among the pairs at each of the 7 scales for
    one session (open detail C), and the time taken."""
    import time as _t''','''def neg_phir_session(asset_id, channel_ids, blas_threads=2):
    """Fraction of negative PhiR among the pairs at each of the 7 scales for
    one session (open detail C), and the time taken."""
    with threadpool_limits(blas_threads):
        return _neg_phir_session(asset_id, channel_ids)


def _neg_phir_session(asset_id, channel_ids):
    import time as _t''')
open(p,'w').write(s)
EOF
grep -n "threadpool" mayama.py
```

```
wrote mayama-2025/requirements.lock.txt (Python 3.13, with hashes)
threadpoolctl==3.8.0 \
63:from threadpoolctl import threadpool_limits
672:    with threadpool_limits(blas_threads):
724:    with threadpool_limits(blas_threads):
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; PYTHONPATH=. $TMPDIR/venv/bin/python -c "
import numpy as np, time, mayama as M
from threadpoolctl import threadpool_limits
from concurrent.futures import ProcessPoolExecutor
def f(seed):
    rng=np.random.default_rng(seed); ser=(rng.random((262,192,290))<0.01).astype(np.int16)
    with threadpool_limits(1):
        t=time.time(); [M.phi_r_matrix(ser,tau) for tau in M.TAUS]; return time.time()-t
with ProcessPoolExecutor(4) as p: print(list(p.map(f, range(4))))
"
```

```
[7.3761677742004395, 7.32124924659729, 7.493639230728149, 7.4643285274505615]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/cells; cat > n1_c49.md <<'EOF'
**Timing.** The whole pipeline (PhiR at the 7 scales and HPC of each of the 7 graphs) is timed on
session 1 of each of the six experiments with fewest preferring electrodes, and on session 1 of
the experiment with the most (HPC on its tau = 64 graph only). Per-graph HPC time and per-session
PhiR time are fitted as a power of n and summed over the 27 experiments' n and 100 sessions. The
companion notebook `phi_six_experiments.ipynb` runs the same pipeline on every session of those six
experiments and compares it with the paper's Source Data.
EOF
cat > n1_c50.py <<'EOF'
small = [int(i) for i in np.argsort(n_pref) if n_pref[i] < 300]
t_h, t_p = [], []
for i in small:
    r = M.phi_session(groups[keys[i]][0], pref_ch[i])
    assert M.parse_identifier(r["identifier"]) == (exp_no[keys[i]], 1)
    t_h.append(r["t_hpc"] / 7); t_p.append(r["t_phir"])
# the largest experiment, session 1: PhiR at 7 scales and the whole HPC of the tau = 64 graph
i_big = int(np.argmax(n_pref)); k = keys[i_big]
ser, stt, ident = M.spike_series(groups[k][0], pref_ch[i_big])
ser = ser[:, stt != 0]
t1 = time.time(); neg = []
for tau in M.TAUS:
    P = M.phi_r_matrix(ser, tau)
    neg.append(float((P[np.triu_indices(len(P), 1)] < 0).mean()))
t_phi = time.time() - t1
n_big = len(pref_ch[i_big])
print(f"{ident}: {n_big} electrodes, PhiR at 7 scales in {t_phi:.1f} s; share of negative PhiR per scale {np.round(neg, 4)}")
t1 = time.time(); cs_big = M.complex_summary(P); t_hpc_big = time.time() - t1
print(f"whole HPC of the {n_big}-vertex graph at tau = 64: {t_hpc_big:.1f} s, {cs_big['n_cuts']} minimum cuts, "
      f"smaller side of the first cut {cs_big['first_cut_smaller_side']} vertex, "
      f"share of cuts splitting off one vertex {cs_big['share_single_vertex_cuts']:.3f}, "
      f"Phi_mc / (n(n-1)/2) = {cs_big['phi'] / (n_big * (n_big - 1) / 2):.4g}")
print("Source Data, same session:", sd["Fig4e"].set_index(["experiment #", "session #"]).loc[(exp_no[k], 1)].to_dict(),
      "(the maximum over scales; the graph above is tau = 64 only)")
ns = np.array([n_pref[i] for i in small] + [n_big], float)
t_h = np.array(t_h + [t_hpc_big]); t_p = np.array(t_p + [t_phi])
use = ns >= 100
a_h, b_h = np.polyfit(np.log(ns[use]), np.log(t_h[use]), 1)
a_p, b_p = np.polyfit(np.log(ns[use]), np.log(t_p[use]), 1)
print("n:", ns.astype(int).tolist(), "\nHPC s per graph:", np.round(t_h, 3).tolist(),
      "\nPhiR s per session (7 scales):", np.round(t_p, 2).tolist())
print(f"fitted exponents (n >= 100): HPC {a_h:.2f}, PhiR {a_p:.2f}")
est_h = 700 * np.exp(b_h) * (n_pref.astype(float) ** a_h)
est_p = 100 * np.exp(b_p) * (n_pref.astype(float) ** a_p)
print(f"estimate for all 27 experiments on one core: HPC {est_h.sum() / 3600:.0f} h, PhiR {est_p.sum() / 3600:.1f} h; "
      f"on the runner's 4 cores at best {(est_h.sum() + est_p.sum()) / 4 / 3600:.0f} h")
print(f"of which the 21 experiments with 300 or more preferring electrodes: {(est_h.sum() - est_h[small].sum()) / 3600:.0f} h of HPC")
print("peak memory so far (GB):", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
EOF
echo ok
```

```
Sat Dec 12 20:41:53 UTC 2026
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/cells; cat > n2_c0.md <<'EOF'
# Mayama et al. (2025), dandiset 001611: the Phi pipeline on six experiments

A companion to `reproduce_mayama_2025.ipynb`, run apart so that each notebook stays within the
time limit. Dandiset [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634),
version 0.260611.0634; the paper's Source Data from its code repository at commit 17fdaeeb.

The fifteen claims on Phi_mc, main complexes and coreness are blocked as too large (main notebook,
cell `too-large-phi`). This notebook runs the whole pipeline (M5, M6: PhiR at the 7 scales, HPC,
Phi_mc, main complex, coreness, the electrode IQR inside and outside the main complex) on every
session of the six experiments with fewest preferring electrodes, EXP26, EXP9, EXP16, EXP10, EXP11
and EXP6 (30 to 262 electrodes; the main notebook's cell `phi-check` prints the counts of all 27),
under both readings of open detail C, and compares it with the paper's per-session Source Data. It
tests no claim: each claim pools all 27 experiments. It checks the pipeline that the blocked claims
would need.
EOF
cat > n2_c1.py <<'EOF'
import io
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.stats as st

import mayama as M

pd.set_option("display.width", 220)
t0 = time.time()
SIX = [26, 9, 16, 10, 11, 6]   # the six experiments with fewer than 300 preferring electrodes (main notebook, phi-check)
assets = M.list_assets()
groups = M.group_assets(assets)
first = {k: M.parse_identifier(M.read_header(ids[0])["identifier"])[0] for k, ids in groups.items()}
sel = {k: groups[k] for k in groups if first[k] in SIX}
data = M.read_all(sel, workers=6, psth=False)
keys = sorted(data, key=lambda k: SIX.index(first[k]))
exp_no = {k: first[k] for k in keys}
SD_URL = ("https://raw.githubusercontent.com/yunipoke/Bridging_integrated_information_theory_and_the_"
          "free_energy_principle_in_living_neuronal_networks/17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c/SourceData.xlsx")
with urllib.request.urlopen(SD_URL, timeout=120) as r:
    sd = pd.read_excel(io.BytesIO(r.read()), sheet_name=None)
print(f"read {sum(len(sel[k]) for k in keys)} sessions of {len(keys)} experiments in {(time.time() - t0) / 60:.1f} min")
EOF
cat > n2_c2.py <<'EOF'
# preferring electrodes (M2 reading b) and the session FEP quantities (M3), checked against the Source Data
res = {"b": dict(s1=[], s2=[], BS=[], ACC=[], VFE=[])}
f3f = sd["Fig3f"].set_index(["experiment #", "session #"])
for k in keys:
    ex = data[k]; stt = M.states_of(ex["s"][0])
    assert [M.parse_identifier(i) for i in ex["identifiers"]] == [(exp_no[k], s) for s in range(1, 101)]
    s1, s2 = M.preferring(ex["counts"], M.states_of(ex["s"]), "b")
    F = M.fep(ex["counts"], stt, ex["o"][0], s1, s2)
    res["b"]["s1"].append(s1); res["b"]["s2"].append(s2)
    for q in ["BS", "ACC", "VFE"]:
        res["b"][q].append(F[q].sum((1, 2)))
    bs = res["b"]["BS"][-1]; ref = f3f.loc[exp_no[k]].bs.values
    print(f"EXP{exp_no[k]}: {len(s1)} + {len(s2)} preferring electrodes; Bayesian surprise within 1% of the Source Data "
          f"in {int(np.sum(np.abs(bs - ref) <= 0.01 * np.abs(ref)))} of 100 sessions")
for q in ["BS", "ACC", "VFE"]:
    res["b"][q] = np.array(res["b"][q])
n_pref = np.array([len(a) + len(b) for a, b in zip(res["b"]["s1"], res["b"]["s2"])])
pref_ch = {i: data[k]["channel_id"][np.concatenate([res["b"]["s1"][i], res["b"]["s2"][i]])] for i, k in enumerate(keys)}
small = list(range(len(keys)))
EOF
python - <<'EOF'
D='/tmp/claude-1001/cells/'
s=open(D+'c50.py').read()
s=s.replace('small = [int(i) for i in np.argsort(n_pref) if n_pref[i] < 300]\n','')
open(D+'n2_c4.py','w').write(s)
EOF
cat > n2_c6.md <<'EOF'
**What this shows.** PLACEHOLDER
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; cat > $TMPDIR/cells/n1_c51.md <<'EOF'
On this runner the whole computation is estimated above at tens of hours, most of it the
hierarchical partition of the 21 experiments with 300 or more preferring electrodes: every minimum
cut of the largest graph splits off a single vertex, so the partition takes n - 1 cuts of shrinking
graphs. The protocol asks that each notebook run in under 60 minutes on the registry's runner (4
CPUs, 16 GB; docs/protocol.md, "Write the entry", "Keep it fast"), and an author run is stopped
after five hours. The fifteen claims are blocked as too large. The companion notebook shows that
the pipeline itself reproduces the paper's per-session values where it can be run.
EOF
python - <<'EOF'
import json, uuid
D='/tmp/claude-1001/cells/'
def src(t):
    t=t.rstrip('\n'); lines=t.split('\n'); return [l+'\n' for l in lines[:-1]]+[lines[-1]]
def cell(kind, text, tags=None):
    c={'cell_type':kind,'id':uuid.uuid4().hex[:8],'metadata':({'tags':tags} if tags else {}),'source':src(text)}
    if kind=='code': c['execution_count']=None; c['outputs']=[]
    return c
p='reproduce_mayama_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
# C[45..54] are the phi section; replace 49..54
c45=''.join(C[45]['source'])
c45=c45.replace("""(3) run the whole pipeline, all 100
sessions and 7 scales under both readings of C, on the six experiments with fewest preferring
electrodes, and compare it with the per-session values of the Source Data, and (4) time it on the
largest graph and estimate the whole.""","""and (3) time the pipeline and estimate
the whole. The companion notebook `phi_six_experiments.ipynb` runs it on every session of the six
experiments with fewest preferring electrodes, under both readings of C, against the Source Data.""")
assert "companion" in c45
C[45]['source']=src(c45)
new=[cell('markdown',open(D+'n1_c49.md').read()), cell('code',open(D+'n1_c50.py').read(),['too-large-phi']), cell('markdown',open(D+'n1_c51.md').read())]
nb['cells']=C[:49]+new+C[55:]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
for i,c in enumerate(nb['cells'][44:56]): print(i+44, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:70].replace('\n',' '))
# nb2
cells=[cell('markdown',open(D+'n2_c0.md').read()), cell('code',open(D+'n2_c1.py').read()), cell('code',open(D+'n2_c2.py').read(),['sanity']),
       cell('markdown',open(D+'c49.md').read()), cell('code',open(D+'n2_c4.py').read(),['phi-small']),
       cell('code',open(D+'c51.py').read(),['phi-small-stats']), cell('markdown',open(D+'n2_c6.md').read())]
nb2={'cells':cells,'metadata':nb['metadata'],'nbformat':4,'nbformat_minor':5}
json.dump(nb2, open('phi_six_experiments.ipynb','w'), indent=1, ensure_ascii=False); open('phi_six_experiments.ipynb','a').write('\n')
EOF
grep -n "c46\|pref_ch\|resource" reproduce_mayama_2025.ipynb | head
```

```
44 markdown None **Result: reproduced.** Under reading (b) the pooled Spearman rho is 0
45 markdown None ## Claims on Phi_mc, main complexes and coreness  Fifteen claims (fig4
46 code ['phi-check'] import resource n_pref = np.array([len(res["b"]["s1"][i]) + len(res["b
47 markdown None **Negative PhiR (open detail C).** The share of electrode pairs with P
48 code ['negative-phir'] from concurrent.futures import ProcessPoolExecutor t1 = time.time() jo
49 markdown None **Timing.** The whole pipeline (PhiR at the 7 scales and HPC of each o
50 code ['too-large-phi'] small = [int(i) for i in np.argsort(n_pref) if n_pref[i] < 300] t_h, t
51 markdown None On this runner the whole computation is estimated above at tens of hou
52 markdown None ## theory-shared-critical-mode  > In an Ising neural Bayesian model wi
53 code ['claim:theory-shared-critical-mode'] rng = np.random.default_rng(zlib.crc32(b"mayama-2025/theory-shared-cri
54 markdown None The check above takes B = 1/2 dh' chi dh as given. The criterion also 
55 code ['claim:theory-shared-critical-mode'] import itertools Sx = np.array(list(itertools.product([-1.0, 1.0], rep
956:    "import resource\n",
959:    "pref_ch = {i: data[keys[i]][\"channel_id\"][np.concatenate([res[\"b\"][\"s1\"][i], res[\"b\"][\"s2\"][i]])] for i in range(27)}\n",
962:    "ser, stt, ident = M.spike_series(groups[k][0], pref_ch[i_small])\n",
963:    "print(\"check session:\", ident, \"with\", len(pref_ch[i_small]), \"electrodes\")\n",
1014:    "    negs = list(pool.map(M.neg_phir_session, [groups[keys[i]][s] for i, s in jobs], [pref_ch[i] for i, s in jobs]))\n",
1054:    "    r = M.phi_session(groups[keys[i]][0], pref_ch[i])\n",
1059:    "ser, stt, ident = M.spike_series(groups[k][0], pref_ch[i_big])\n",
1066:    "n_big = len(pref_ch[i_big])\n",
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='entries/mayama-2025/entry.yaml'; s=open(p).read()
s=s.replace("""  runtime_minutes: 15
""","""  runtime_minutes: 35
- path: phi_six_experiments.ipynb
  title: The Phi pipeline on the six smallest experiments, against the paper's Source Data
  runtime_minutes: 25
""")
s=s.replace("numerically. The integrated-information analyses were too large to run.","numerically. The integrated-information analyses were too large to run on all 27 experiments;\n  their pipeline is run on the six smallest and checked against the Source Data.")
open(p,'w').write(s)
EOF
cat entries/mayama-2025/entry.yaml | head -30; python tools/entry.py check entries/mayama-2025 2>&1 | tail -3; date -u
```

```
schema_version: 1
name: mayama-2025
type: reproduction
title: Free energy and integrated information in cultured cortical networks (Mayama et al. 2025)
description: Tests the findings of Mayama, Akita, Shimizu, Takano and Takahashi (arXiv 2510.04084)
  on dandiset 001611, which holds the detected spikes of 27 stimulation experiments on 12 rat
  cortical cultures, 100 sessions each. It recomputes the evoked responses, preferring electrodes,
  response KLD, the reverse-engineered free-energy quantities and the response IQR from the spikes,
  checks them against the paper's Source Data, and checks the Supplementary Note's derivations
  numerically. The integrated-information analyses were too large to run on all 27 experiments;
  their pipeline is run on the six smallest and checked against the Source Data.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_mayama_2025.ipynb
  title: Reproducing Mayama et al. (2025) from dandiset 001611
  runtime_minutes: 35
- path: phi_six_experiments.ipynb
  title: The Phi pipeline on the six smallest experiments, against the paper's Source Data
  runtime_minutes: 25
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python -c "
import json;nb=json.load(open('reproduce_mayama_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and ('Result' in ''.join(c['source']) or i>=56): print('=====',i); print(''.join(c['source']))" | sed -n '/===== 41/,$p'
```

```
===== 41
**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) (p = 1.6e-44) and 1,487 for (0,1)
(p = 1.5e-07) of 2,700 sessions with no ties, the paper's values; the Source Data gives the same
counts. Under reading (a) the (1,0) test holds (1,705, p = 7.2e-43) but the (0,1) test does not
(1,363, p = 0.63).
===== 44
**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 [0.679, 0.848], p =
4.4e-22, Q = 626.8, I2 = 95.9, tau2 = 0.298, the paper's values, and positive in 27 of 27
experiments. Reading (a) gives 0.766 [0.660, 0.841], also inside the interval.
===== 56
**Result: reproduced.** The identities of the derivation hold to rounding (the error columns are
at most about 1e-11), and as lambda* approaches 1 (0.5 to 0.998), (1 - lambda*) B approaches A*/2 and (1 - lambda*) Phi_atom approaches 1/4,
so B / (2 A* Phi_atom) approaches 1: both are amplified by the same factor 1/(1 - lambda*), and they
rise together over the scales (Spearman rho printed above). This checks the algebra in one
random model; it says nothing about the cultures.
===== 57
## theory-hill-shaped-eigenvalue

> In the same model, the dominant eigenvalue, and with it the integrated-information proxy, rises
> while learning strengthens effective coupling and falls once responses stabilise toward plus or
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025; python - <<'EOF'
import json
def src(t):
    t=t.rstrip('\n'); lines=t.split('\n'); return [l+'\n' for l in lines[:-1]]+[lines[-1]]
p='reproduce_mayama_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
def g(i): return ''.join(C[i]['source'])
def put(i,t): C[i]['source']=src(t)
# header table
s=g(0)
s=s.replace("| fig4b-phi-final-increase and the 14 other claims on Phi_mc, main complexes or coreness | dataset | blocked, too large (timed below) |",
"| fig4b-phi-final-increase and the 14 other claims on Phi_mc, main complexes or coreness | dataset | blocked, too large (timed below); the pipeline is run on six experiments in `phi_six_experiments.ipynb` |")
s=s.replace("The measures are in `mayama.py`; its docstring says where each parameter comes from.",
"The measures are in `mayama.py`; its docstring says where each parameter comes from. The companion\nnotebook `phi_six_experiments.ipynb` runs the integrated-information pipeline on the six\nexperiments with fewest preferring electrodes and compares it with the Source Data.")
assert "companion" in s; put(0,s)
assert g(29).startswith("**Result: reproduced.** Under reading (b) the means")
put(29, """**Result: reproduced.** Under reading (b) the means are 352.0 and 353.1, the paper's values, and
the non-preferring or inactive count is 287.7 when the total is the electrode table (recorded
electrodes plus the 32 stimulation electrodes, mean total 992.9, the "about 993" of the
criterion). With only the recorded units as the total it is 255.7, outside the tolerance. Under
reading (a) the preferring means are 470.7 and 489.9 and fail. The paper's SDs are population SDs
(ddof = 0): computed that way under reading (b) with the electrode table they are 359.3, 347.5 and
311.0, the paper's values, and the DIV SD is 6.96, also the paper's. The paper says the 32
stimulation electrodes were not recorded, so a total of about 993 counts them as inactive; this
reading of the claims file is put to a reader as a question (questions/mayama-2025.yaml), and the
claim is tested as the file has it.""")
assert g(41).startswith("**Result: reproduced.** Under reading (b) k")
put(41, g(41)+""" The two readings of M2 give different outcomes here. The outcome follows reading (b), the rule
the link claim shows the paper's numbers were made with; this is an assumption, since the claims
file names the Methods' rule (a) as the main reading.""")
assert g(56).startswith("**Result: reproduced.** The identities")
put(56, """**Result: reproduced.** The identities of the derivation hold to rounding (the error columns are
at most about 1e-11), and as lambda* approaches 1 (0.5 to 0.998), (1 - lambda*) B approaches A*/2
and (1 - lambda*) Phi_atom approaches 1/4, so B / (2 A* Phi_atom) approaches 1: both are amplified by
the same factor 1/(1 - lambda*), and they rise together over the scales (Spearman rho 1.000). The
second-order expansion of the KL divergence holds in the exact 8-unit Ising model: its relative
error is at most 2.2e-4 and falls to 1.5e-5 when dh is quartered, and the remainder falls faster
than the cube of the scale (it halves in the table when the scale halves after division by
eps^3). The mean-field step is an approximation the exact model does not follow near lambda* = 1:
the mean-field B is 1.16 times the exact B at lambda* = 0.5 and 79 times at 0.998, since the exact
8-unit model has no critical point there. The claim is stated within the naive mean-field
approximation, so this does not bear on the outcome. This checks the algebra in one random model;
it says nothing about the cultures.""")
s=g(60)
s=s.replace("| 15 claims on Phi_mc, main complexes and coreness | dataset | blocked (too large) |","| 15 claims on Phi_mc, main complexes and coreness | dataset | blocked (too large) |")
s=s.replace("""| fig3e-source-specific-surprise | dataset | reproduced |""","""| fig3e-source-specific-surprise | dataset | reproduced (assumes reading b of M2) |""")
s=s.replace("""rule (reading b), which the link shows the paper's numbers used; the Methods' rule is shown as
reading (a). Phi_mc and everything built on it was not computed.""","""rule (reading b), which the link shows the paper's numbers used; the Methods' rule is shown as
reading (a), and Methods 5.3 do not describe the rule the results use. Phi_mc and everything built on
it was not computed for all 27 experiments. On the six experiments with fewest preferring
electrodes, the companion notebook reproduces the paper's per-session Phi_mc, main-complex size
and coreness, but not the per-session IQR inside and outside the main complex, whose making is not
published.""")
put(60,s)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
# nb2 conclusion
p2='phi_six_experiments.ipynb'; nb2=json.load(open(p2))
nb2['cells'][-1]['source']=src("""**What this shows.** Under reading (a) of open detail C, PhiR as computed, the pipeline gives the
paper's session Phi_mc within 1% in all 600 sessions of the six experiments (largest relative
difference 1.7e-3), the paper's main-complex size in 599 of 600, and the paper's mean coreness and
mean electrode IQR within 1% in all 600. The per-experiment Spearman rho of Phi_mc with main-complex
size, VFE, Bayesian surprise and accuracy, of IQR with coreness, and the t^2 coefficient equal the
Source Data to 0.002 or better. Negative PhiR occurs in 17 to 56 of the 100 sessions of each
experiment, and reading (b), negative weights set to 0, gives the same values in every column.

The IQR inside and outside the main complex (sheet Fig4i) does not match: within 1% in 0 to 22 of
100 sessions per experiment, although the mean IQR over all preferring electrodes and the size of
the main complex both match. The electrode IQR inside exceeds that outside in 57 to 100 sessions
per experiment here, against 24 to 88 in the Source Data. The script that makes the paper's
inside-main-complex membership is not published (Fig4.py loads it from a file), so the cause could
not be found; it bears on fig4i-iqr-inside-main-complex, which is blocked.

These six experiments test no claim. They show that the pipeline needed by the fifteen blocked
claims reproduces the paper's Phi_mc where it can be run.""")
json.dump(nb2, open(p2,'w'), indent=1, ensure_ascii=False); open(p2,'a').write('\n')
EOF
cd ..; cd ..; python tools/entry.py check entries/mayama-2025 2>&1 | tail -2; date -u
```

```
0 error(s)
Sat Dec 12 20:43:18 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/mayama-2025/reproduce_mayama_2025.ipynb'; nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source'])
    if "than the cube of the scale" in s:
        s=s.replace("""error is at most 2.2e-4 and falls to 1.5e-5 when dh is quartered, and the remainder falls faster
than the cube of the scale (it halves in the table when the scale halves after division by
eps^3).""","""error is at most 2.2e-4 and falls to 1.5e-5 when dh is quartered; the remainder divided by eps^3
halves each time eps halves, so it falls as eps^4 here (the third-order term vanishes when h is
near 0).""")
        t=s.rstrip('\n').split('\n'); c['source']=[l+'\n' for l in t[:-1]]+[t[-1]]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -c "falls as eps" entries/mayama-2025/reproduce_mayama_2025.ipynb; time python tools/entry.py all entries/mayama-2025 > $TMPDIR/run2.log 2>&1; tail -6 $TMPDIR/run2.log; date -u
```

```
1

real	52m42.312s
user	108m11.559s
sys	6m1.770s
Installed kernelspec registry-mayama-2025 in executed/mayama-2025/.venv/share/jupyter/kernels/registry-mayama-2025
0 error(s)
pass  reproduce_mayama_2025.ipynb  (1937 s)
pass  phi_six_experiments.ipynb  (1213 s)
Sat Dec 12 21:36:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
def txt(o):
    if 'text' in o: t=o['text']; return ''.join(t) if isinstance(t,list) else t
    if 'data' in o: t=o['data'].get('text/plain',''); return ''.join(t) if isinstance(t,list) else t
    return o.get('ename','')+': '+o.get('evalue','')
for f,cells in [('reproduce_mayama_2025.ipynb',[3,22,40,48,50]),('phi_six_experiments.ipynb',[1,2,4,5])]:
    nb=json.load(open('executed/mayama-2025/'+f))
    for i in cells:
        c=nb['cells'][i]; out=''.join(txt(o) for o in c.get('outputs',[]))
        if i==48: out='\n'.join(out.split('\n')[-2:])
        if i==3: out=out[-600:]
        print('=====',f,i); print(out[:5000])
EOF
```

```
===== reproduce_mayama_2025.ipynb 3
26742       256
sub-29713_20250425T1322 EXP26_SESSION001      29713 17.0          1005                 32      973   1401421       256
sub-25273_20250428T1344 EXP27_SESSION001      25273 20.0           992                 32      960   2060858       256

subject description example: Embryonic day 18 (E18) dissociated cortical culture of days in vitro (DIV) 8
spike_times description: the spike times for each unit | trial start_time description: Start time of epoch, in seconds
DIV over the 27 experiments: mean 18.4, SD 7.09 (paper: 18.4 +/- 6.96)
distinct subjects: 12 | distinct EXP numbers: 27

===== reproduce_mayama_2025.ipynb 22
reading (a): one to one False; experiments agreeing in >= 95 sessions on both: 4 of 27; matched to the same number as EXP: 5
reading (b): one to one True; experiments agreeing in >= 95 sessions on both: 27 of 27; matched to the same number as EXP: 27
 exp  matched_sd_exp  iqr_within_1pct  bs_within_1pct  max_rel_iqr  max_rel_bs
   1               1              100             100     4.45e-16    7.58e-06
   2               2              100             100     5.36e-16    1.10e-06
   3               3              100             100     6.00e-16    5.36e-16
   4               4              100             100     2.33e-16    5.56e-06
   5               5              100             100     4.04e-16    1.57e-05
   6               6              100             100     4.08e-16    4.41e-16
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/mayama-2025/README.md; grep -n "verifications" -A30 attempts/$(ls attempts | grep -v mayama | head -50 | tail -1) | head -5; grep -l "verifications:" attempts/*.yaml | head -3
```

```
# Mayama, Akita, Shimizu, Takano & Takahashi (2025) from dandiset 001611

Tests the findings of [Mayama et al.](https://doi.org/10.48550/arxiv.2510.04084) (arXiv
2510.04084, version 2) on [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634),
which holds the detected spikes of 27 stimulation experiments on 12 dissociated rat cortical
cultures, 100 sessions of 256 trials each.

| Claim | Outcome |
|---|---|
| The dandiset's experiments are the paper's, and its Source Data follow from them | Reproduced |
| Spike counts after stimulation peak at about 100 to 200 ms (Fig. 2b) | Reproduced |
| 352.0, 353.1 and 287.7 s(1)-preferring, s(2)-preferring and other electrodes per experiment | Reproduced |
| Response KLD rises from the first to the final session (Fig. 2c) | Reproduced |
| s(1)-preferring electrodes grow more in s(1) = 1 trials (Fig. 2d) | Reproduced |
| VFE falls, Bayesian surprise and accuracy rise (Fig. 3b to 3d) | Reproduced |
| Bayesian surprise is larger for the source that is on (Fig. 3e) | Reproduced |
| Bayesian surprise tracks the response IQR, rho 0.777 (Fig. 3f, 3g) | Reproduced |
| Fifteen claims on Phi_mc, main complexes and coreness (Figs. 4, 5, S1 to S4, Table S1) | Blocked: too large |
| Shared critical amplification of surprise and Phi (Supplementary Note) | Reproduced (numerical check of the derivation) |
| Hill-shaped dominant eigenvalue (Supplementary Note) | Reproduced (numerical check of the example) |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "verifications:" -A45 attempts/adams-2017-01.yaml | head -70; grep -rn "verifications" schemas/*.json 2>/dev/null | head -3; ls schemas 2>/dev/null | head
```

```
395:verifications:
396-- date: '2026-12-03'
397-  kind: agent
398-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
399-  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
400-    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
401-    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
402-    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
403-    transcripts/adams-2017/verifier-1-report.md.
404-  results:
405-  - claim: table3-all-participants
406-    agrees: true
407-    outcome: reproduced
408-    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
409-      within tolerance (Mild 64 against 68 +/- 6.8).
410-    response: No change.
411-  - claim: table3-analysis-subset
412-    agrees: true
413-    outcome: reproduced
414-    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:3000])
o=s['properties']['outcomes']['items'] if 'items' in s['properties']['outcomes'] else s['properties']['outcomes']
print(list(o.get('properties',{}).keys()))
print(json.dumps(s['properties']['findings'],indent=0)[:1500])
"; grep -n "questions" -A3 schemas/*.json | head; ls schemas
```

```
{
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"date",
"kind",
"by",
"results"
],
"properties": {
"date": {
"type": "string",
"format": "date"
},
"kind": {
"enum": [
"agent",
"person",
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "dandi" questions/*.yaml | head -2 | xargs -I{} head -8 {}; grep -n "Line\|^ *182\|992" paper/10.48550-arxiv.2510.04084.txt | head; sed -n 180,184p paper/10.48550-arxiv.2510.04084.txt; sed -n 885,889p paper/10.48550-arxiv.2510.04084.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "questions/mayama-2025.yaml",
 "content": "# Questions from attempt mayama-2025-01 (author revision after verifier round 1, 2026-12-12) about\n# the claims file claims/mayama-2025.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndandiset: \"001611\"\npaper: doi:10.48550/arxiv.2510.04084\nquestions:\n- claim: preferring-electrode-counts\n  asked: 2026-12-12\n  question: The criterion defines non-preferring or inactive electrodes as the recorded electrodes\n    that are not preferring and says the three counts add to about 993, \"the number recorded\". The\n    paper says that up to 992 electrodes were recorded, excluding the 32 stimulation electrodes.\n    Should the total be the recorded electrodes only (at most 992), so that the 32 stimulation\n    electrodes are not counted as non-preferring or inactive?\n  passage: Results, Perceptual inference by neuronal networks, paragraph 1, \"32 stimulation channels\n    and ≤992 recording channels\"; Methods 5.2, \"subsequent recordings were obtained from up to 992\n    electrodes, excluding these 32 stimulation electrodes\"; Methods 5.3, paragraph 2, \"352.0 ±\n    359.3, 353.1 ± 347.5, and 287.7 ± 311.0\".\n  why: The dandiset holds on average 960.9 recorded electrodes per experiment. With the paper's rule\n    for preferring electrodes (the code's, reading b of M2) the non-preferring or inactive count is\n    287.7 only when the 32 stimulation electrodes are added to the total (992.9); over the recorded\n    electrodes alone it is 255.7, outside the tolerance of 28.8, and the claim would be partially\n    reproduced at best. The 287.7 of the paper appears to count the stimulation electrodes, which\n    is a point about the paper; the claims file's \"about 993, the number recorded\" reads that total\n    as the recorded electrodes.\n- claim: preferring-electrode-counts\n  asked: 2026-12-12\n  question: M2 names reading (a), the rule of Methods 5.3, as the main reading because the Methods\n    come first, and reading (b), the code's extra condition (drop electrodes whose mean response is\n    0 in any session), as a variant. Should reading (b) be the main one, or the only one, for the\n    claims whose numbers the paper made with the code?\n  passage: Methods 5.3, paragraph 2 (the rule by the sign of the mean (1,0) minus (0,1) response,\n    and the counts 352.0, 353.1 and 287.7); Fig2c-d.py of the paper's code at commit 17fdaeeb,\n    lines 42 to 49.\n  why: The link claim shows that the paper's numbers were made with reading (b). Under (b) the Source\n    Data of all 27 experiments are recomputed to rounding; under (a) only 4 agree. Under reading (a)\n    the counts are 470.7 and 489.9 (outside tolerance) and the (0,1) test of\n    fig3e-source-specific-surprise gives k = 1,363, p = 0.63, so two outcomes depend on which\n    reading is main. The attempt adopted (b) for fig3e-source-specific-surprise as an assumption.\n"
}
```

```
File created successfully at: questions/mayama-2025.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  awk 'NR<=887 && /^5\.[0-9]+ /{l=NR": "$0} END{print l}' paper/10.48550-arxiv.2510.04084.txt; grep -n "^5\.[0-9]* " paper/10.48550-arxiv.2510.04084.txt | head -5; python -c "import yaml;yaml.safe_load(open('questions/mayama-2025.yaml'))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import yaml
p='attempts/mayama-2025-01.yaml'
d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
d['inputs'][2]['what']=("The complex-extraction code the paper uses (HPC.m, coreness.m), transcribed in the helper "
  "(hierarchical min-cut partition, complexes, main complexes, coreness) and run on six experiments and to time the rest.")
o=O['preferring-electrode-counts']
o['notes']=("Under reading (b) the means are 352.0 (SD 366.1) s(1)-preferring and 353.1 (SD 354.1) s(2)-preferring "
 "electrodes. Non-preferring or inactive are 287.7 (SD 317.0) when the total is the electrode table, recorded electrodes "
 "plus the 32 stimulation electrodes (mean 992.9, the criterion's \"about 993\"); with only the units in the files (mean "
 "960.9) it is 255.7, outside the tolerance. Under reading (a) the preferring means are 470.7 and 489.9, outside the "
 "tolerance. The SDs above are sample SDs; as population SDs (ddof = 0) they are 359.3, 347.5 and 311.0, the paper's "
 "values. The paper says the 32 stimulation electrodes were not recorded, so the criterion's total counts them as "
 "inactive; whether the claims file reads the paper rightly here is asked in questions/mayama-2025.yaml.")
o=O['fig3e-source-specific-surprise']
o['assumed']=True
o['notes']=o['notes']+(" The outcome rests on reading (b), adopted as the rule the link claim shows the paper's numbers "
 "were made with; under reading (a), which the claims file names as main, the outcome would be not reproduced.")
o['deviations']=["The two readings of M2 give different outcomes. Reading (b), the code's rule (Fig2c-d.py, lines 42 to 49, "
 "at commit 17fdaeeb), is adopted as an assumption: under it the Source Data of all 27 experiments are recomputed to "
 "rounding (sourcedata-link), against 4 of 27 under reading (a), the rule of Methods 5.3, paragraph 2. The question is "
 "put to the paper's authors (findings) and to a reader (questions/mayama-2025.yaml)."]
blocked=[c for c,o in O.items() if o['outcome']=='blocked']
for c in blocked:
    O[c]['notebook']='reproduce_mayama_2025.ipynb'; O[c]['output']='too-large-phi'
O['fig4b-phi-final-increase']['notes']=("Needs the pairwise PhiR matrix of all preferring electrodes (30 to 972 per "
 "experiment) for each of 2,700 sessions and 7 scales, and the hierarchical min-cut partition (HPC.m) of each of the "
 "18,900 graphs. The helper transcribes HPC.m; on session 1 of EXP4 (972 electrodes) PhiR at the 7 scales took 32.1 s and "
 "the whole partition of the tau = 64 graph 93.1 s, every one of its 971 minimum cuts splitting off a single vertex. "
 "Fitted over the measured n (exponent 3.47 for the partition, 1.55 for PhiR), the whole is estimated at 210 h of "
 "partition and 16.1 h of PhiR on one core, at best 56 h on the runner's 4 cores. The pipeline was run on every session "
 "of the six experiments with fewest preferring electrodes (EXP26, 9, 16, 10, 11, 6; phi_six_experiments.ipynb): it "
 "gives the Source Data's Phi_mc within 1% in 600 of 600 sessions, the main-complex size in 599 and the mean coreness "
 "in 600, and the per-experiment correlations and t^2 coefficients of the Phi claims to 0.002. Those six do not test "
 "the claim, which pools 27 experiments.")
short=("blocked as fig4b-phi-final-increase (the whole estimated at 210 h of min-cut partition and 16.1 h of PhiR on one "
 "core). The pipeline reproduces the Source Data's per-session values on the six experiments it was run on "
 "(phi_six_experiments.ipynb).")
for c in blocked:
    if c=='fig4b-phi-final-increase': continue
    n=O[c]['notes']
    n=n.replace("blocked as fig4b-phi-final-increase (PhiR alone about 15.2 h, the min-cut partition about 3.4 h for one of 18,900 graphs).", short)
    n=n.replace("blocked as fig4b-phi-final-increase.", short)
    n=n.replace("which are blocked as too large.", "which are blocked as too large; "+short)
    O[c]['notes']=n
O['figs4-phi-hill-shaped']['notes']+=" On those six, the t^2 coefficient of each equals Source Data sheet FigS4 to 0.001."
O['fig4ef-phi-scales-with-size']['notes']+=" On those six, rho of Phi_mc with main-complex size equals sheet Fig4f to 0.002."
O['fig4gh-iqr-tracks-coreness']['notes']+=" On those six, rho of mean IQR with mean coreness equals sheet Fig4h."
O['fig4i-iqr-inside-main-complex']['notes']+=(" On those six, the IQR inside and outside the main complex agrees with "
 "sheet Fig4i within 1% in only 0 to 22 of 100 sessions per experiment, although main-complex size and mean IQR agree; "
 "inside exceeds outside in 57 to 100 sessions per experiment here against 24 to 88 in the Source Data. The making of "
 "the paper's membership file is not published (findings).")
O['fig5cd-phi-bayesian-surprise']['notes']+=" On those six, rho of Phi_mc with Bayesian surprise equals sheet Fig5d."
O['fig5ab-phi-vfe-weak-positive']['notes']+=" On those six, rho of Phi_mc with VFE equals sheet Fig5b."
O['fig5ef-phi-accuracy-weak-positive']['notes']+=" On those six, rho of Phi_mc with accuracy equals sheet Fig5f."
for c in blocked:
    assert "15.2" not in O[c]['notes'] and "3.4 h" not in O[c]['notes'], c
o=O['theory-shared-critical-mode']
o['notes']=o['notes']+(" The second-order expansion of the KL divergence was checked in the exact Ising model (all 256 "
 "states of the 8 units): its relative error is at most 2.2e-4 and 1.5e-5 when dh is quartered. The mean-field B is 1.16 "
 "times the exact B at lambda* = 0.5 and 79 times at 0.998, as the exact 8-unit model has no critical point there; the "
 "claim is stated within the mean-field approximation.")
# findings
F=d['findings']
F[2]['statement']=F[2]['statement']+(" The authors are asked whether the code's rule is the one intended (finding 5).")
F.append(dict(kind='methods_unavailable', statement=(
 "Which rule selects the preferring electrodes? Methods 5.3 classify them by the sign of the mean (1,0) minus (0,1) "
 "response; the code also drops electrodes whose mean response is 0 in any session, and only that rule reproduces the "
 "Source Data. The attempt adopted the code's rule for fig3e-source-specific-surprise, whose (0,1) test fails under "
 "the Methods' rule (k = 1,363, p = 0.63). The authors are asked to confirm it.")))
F.append(dict(kind='methods_unavailable', statement=(
 "The membership of the main complex used for the IQR inside and outside it (Fig. 4i) comes from an unpublished "
 "script (Fig4.py loads inside_main_complex_multitemporal). A transcription of HPC.m reproduces the Source Data's "
 "per-session Phi_mc, main-complex size and coreness on six experiments, but the IQR inside and outside the main "
 "complex agrees in only 0 to 22 of 100 sessions per experiment. The authors are asked how the membership was "
 "extracted and in which electrode order."),
 notebook='phi_six_experiments.ipynb', output='phi-small'))
yaml.safe_dump(d, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
print(len(F))
EOF
python -c "import yaml;print(yaml.safe_load(open('attempts/mayama-2025-01.yaml'))['outcomes'][10]['notes'])"
```

```
Sat Dec 12 21:37:13 UTC 2026
6
Needs Phi_mc per session at each scale; blocked as fig4b-phi-final-increase (the whole estimated at 210 h of min-cut partition and 16.1 h of PhiR on one core). The pipeline reproduces the Source Data's per-session values on the six experiments it was run on (phi_six_experiments.ipynb).
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
p='attempts/mayama-2025-01.yaml'
d=yaml.safe_load(open(p))
same_fig4b="Same as fig4b."
R=[]
def r(c,outc,reason,resp): R.append(dict(claim=c,agrees=True,outcome=outc,reason=reason,response=resp))
r('sourcedata-link','reproduced',"Under reading (b) of M2, all 27 pairs are one to one, with experiment number equal to Source Data number. IQR and Bayesian surprise agree within 1% in 100/100 sessions for all 27; the largest relative error is 3e-5 (cell 22). Under reading (a) only 4/27 agree, so the paper's numbers used the code's rule (b).",
  "No change of outcome. The notebook now says outright, before the claims, that Methods 5.3 do not describe the rule the paper's results use (Problem 1).")
r('fig2b-psth-peak','reproduced',"The late maxima of (1,0) and (0,1) are at 96 and 112 ms, inside 90-220 ms, under every reading, and each is above the 10-100 ms minimum. The all-electrode curve matches the Source Data curve (r = 1.0, cell 24).",
  "No change of outcome. The cell now prints the criterion's two conditions as booleans under each reading (Problem 7).")
r('preferring-electrode-counts','reproduced',"Reading (b), with the electrode-table denominator: 352.0 / 353.1 / 287.7, the same as the paper. That denominator gives the sum of about 993 that the criterion names (cell 26). With units alone, non-preferring is 255.7, outside tolerance. Under reading (a) all three counts fail (470.7 / 489.9 / 0.3).",
  "No change of outcome. The denominator the criterion names is asked of a reader in questions/mayama-2025.yaml (Problem 2), and the notes say so. The cell now prints the population SDs (ddof = 0), 359.3, 347.5 and 311.0, the paper's values, and the DIV SD both ways (Problem 5).")
r('fig2c-kld-increase','reproduced',"n = 7,613 electrodes, the same as the paper. Median change +0.0605; Wilcoxon p = 2.66e-144 (paper 2.7e-144). The mean-change curve equals Source Data Fig2c (cell 28).","No change.")
r('fig2d-s1-selective-growth','reproduced',"The s(1) = 1 change is larger in 22 of 27 experiments. p = 0.00125 under (a) and 0.00247 under (b) (paper 2.5e-3). The session-100 means under (b) equal Source Data (cell 30).","No change.")
r('fig3bcd-vfe-down-bs-acc-up','reproduced',"Under both readings, VFE falls (p = 0.0014 under b), BS rises (p = 6.0e-4) and accuracy rises (p = 1.5e-8). These are the paper's p-values, and accuracy rises more than BS (93.7 against 29.5) (cell 32).","No change.")
r('fig3e-source-specific-surprise','reproduced',"Reproduced under reading (b): k = 1,712 (p = 1.6e-44) and k = 1,487 (p = 1.5e-7), exactly the paper's values, against a chance level of 0.5 as the paper states. Reading (a), which the claims file names as main: the (0,1) test gives p = 0.63, so the result depends on the unpublished filter (cell 34).",
  "Outcome unchanged, now marked as resting on an assumption (assumed: true), with a deviation that says reading (b) is adopted because the link claim shows the paper's numbers were made with it. A methods_unavailable finding asks the authors to confirm the rule, and a question asks a reader whether M2's main reading should be (b).")
r('fig3fg-iqr-tracks-surprise','reproduced',"Reading (b): pooled rho 0.777 [0.679, 0.848], p = 4.4e-22, Q = 626.8, I2 = 95.9, tau2 = 0.298, all the paper's values. Reading (a): 0.766, also inside the CI (cell 36).","No change.")
resp_b=("Outcome unchanged. HPC.m and coreness.m are now transcribed in the helper and checked against the definitions by "
 "enumeration (0 of 30 random graphs differ). The whole pipeline is run on every session of the six experiments with fewest "
 "preferring electrodes (phi_six_experiments.ipynb) and gives the Source Data's Phi_mc in 600 of 600 sessions. The timing "
 "now rests on a whole partition of the largest graph (93.1 s, 971 cuts, each splitting off one vertex) and a fit over "
 "seven measured sizes: about 210 h of partition and 16 h of PhiR on one core, at best 56 h on 4 cores. The limit is "
 "cited (docs/protocol.md, Keep it fast, 60 minutes per notebook).")
r('fig4b-phi-final-increase','blocked',"Needs the pairwise PhiR matrices and the HPC.m hierarchical min-cut search, the complexes step, for 18,900 graphs of up to 972 vertices. Timed at about 14 h for PhiR alone, and about 3.6 h per graph for HPC by extrapolation (cell 38). The archive holds only the raw spikes, so the data is present; only the compute blocks it.", resp_b)
for c in ['figs4-phi-hill-shaped','fig4c-hill-at-each-tau','fig4d-main-complex-size-hill','fig4ef-phi-scales-with-size','fig4gh-iqr-tracks-coreness','fig4i-iqr-inside-main-complex','fig5ab-phi-vfe-weak-positive','fig5cd-phi-bayesian-surprise','fig5ef-phi-accuracy-weak-positive']:
    resp="Outcome unchanged; as for fig4b-phi-final-increase."
    if c=='fig4i-iqr-inside-main-complex':
        resp+=" On the six experiments run, the IQR inside and outside the main complex does not match sheet Fig4i (0 to 22 of 100 sessions per experiment); a methods_unavailable finding asks the authors how the membership was made."
    r(c,'blocked',same_fig4b,resp)
r('fig5-surprise-strongest','blocked',"Depends on fig5ab, fig5cd and fig5ef.","Outcome unchanged; as for fig4b-phi-final-increase.")
for c in ['tables1-regressions','figs2-surprise-coefficients-positive','figs3-accuracy-coefficients-weaker','fig5gh-coreness-contrast-tracks-surprise-contrast']:
    r(c,'blocked',same_fig4b,"Outcome unchanged; as for fig4b-phi-final-increase.")
r('theory-shared-critical-mode','reproduced',"Numerical check of the derivation, no data. Cell 41: the mode sums for chi, B, C and Phi_atom match the direct forms to about 1e-12. As lambda* -> 0.998, (1 - lambda*)B -> A*/2 (5.80e-5 against 5.72e-5), (1 - lambda*)Phi -> 0.255 (limit 0.25), and B/(2A*Phi) -> 0.993. This agrees with Supplementary Note pp. 40-41. (Problem 6) It takes B = 1/2 dh' chi dh as given and does not test the second-order KL expansion that the criterion lists.",
  "Outcome unchanged. A cell now enumerates the exact 8-unit Ising model: the second-order expansion has relative error at most 2.2e-4, falling to 1.5e-5 when dh is quartered. It also shows that the mean-field B exceeds the exact B by up to 79 times near lambda* = 1, which the notes and conclusion state; the claim is stated within the mean-field approximation.")
r('theory-hill-shaped-eigenvalue','reproduced',"Numerical check, no data. Cell 43: lambda rises up to J = 1 (lambda max 0.9992) and falls at every step on the ordered branch. The analytic dlambda/dJ agrees with finite differences to 2e-4.","No change.")
assert len(R)==25
d['verifications']=[dict(date='2026-12-12',kind='agent',
  by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
  reviewed=("Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module "
   "mayama.py and the claims file, with the paper's full text. The verifier tested helpers on synthetic data "
   "(phi_r_matrix against the per-pair loop, meta_rho against its own DerSimonian-Laird, preferring and kld) and queried "
   "the archive's file list. It had no attempt record. Its report is transcripts/mayama-2025/verifier-1-report.md. "
   "Other points answered: the cell 9 age check now covers all 27 experiments and the dangling comment in read_session "
   "is gone (Problem 7); negative PhiR is counted in sessions 1 and 100 of all 27 experiments (26 of 54 sessions have "
   "some, at most 0.84% of pairs) and in every session of six, where setting it to 0 changes no value (Problem 4)."),
  results=R)]
yaml.safe_dump(d, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
EOF
python tools/entry.py check entries/mayama-2025 2>&1 | tail -5; git diff --stat
```

```
0 error(s)
 attempts/mayama-2025-01.yaml                    | 451 ++++++++++++++++++------
 entries/mayama-2025/entry.yaml                  |   8 +-
 entries/mayama-2025/mayama.py                   | 199 ++++++++++-
 entries/mayama-2025/reproduce_mayama_2025.ipynb | 295 +++++++++++++---
 entries/mayama-2025/requirements.in             |   2 +
 entries/mayama-2025/requirements.lock.txt       |  77 ++++
 6 files changed, 871 insertions(+), 161 deletions(-)
```

**Agent calls Bash**

```bash
cd  ls tools/; git status --short
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json,yaml,jsonschema
s=json.load(open('schemas/attempt.schema.json')); d=yaml.safe_load(open('attempts/mayama-2025-01.yaml'))
v=jsonschema.Draft202012Validator(s) if '2020' in s.get('\$schema','') else jsonschema.Draft7Validator(s)
errs=list(v.iter_errors(d)); print(len(errs)); [print(e.message[:200], list(e.path)) for e in errs[:10]]
"; grep -rn "attempts/" tools/entry.py | head -5
```

```
1
datetime.date(2026, 12, 12) is not of type 'string' ['date']
```

**Agent calls Bash**

```bash
cd  grep -n "verifications\|def check_attempt\|attempt.schema" tools/entry.py | head
```

```
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
```

**Agent calls Bash**

```bash
cd  sed -n 330,470p tools/entry.py | grep -n "errors.append\|def \|output\|tag" | head -40
```

```
58:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
60:            shown, tag = f.get("notebook"), f.get("output")
61:            if bool(shown) != bool(tag):
63:                                    f"(`notebook` and `output`)")
66:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
67:                                    f"output shows it (`notebook`, `output`)")
72:                elif shown in present and tag:
74:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
75:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
130:                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
138:            tag = outcome.get("output")
139:            if notebook in present and tag:
141:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='entries/mayama-2025/README.md'; s=open(p).read()
s=s.replace("| Bayesian surprise is larger for the source that is on (Fig. 3e) | Reproduced |","| Bayesian surprise is larger for the source that is on (Fig. 3e) | Reproduced (assumes the code's rule for preferring electrodes) |")
s=s.replace("""times are in milliseconds although the files label them as seconds. The pairwise integrated
information and the hierarchical min-cut partition behind Figures 4 and 5 would take far longer
than a run allows (timed in the notebook).""","""times are in milliseconds although the files label them as seconds. The pairwise integrated
information and the hierarchical min-cut partition behind Figures 4 and 5 would take about 56 hours
on the runner's four cores at best (timed in the notebook). Run on every session of the six
experiments with fewest preferring electrodes, the same pipeline gives the paper's per-session
Phi_mc, main-complex size and coreness, but not its IQR inside and outside the main complex.""")
s=s.replace("""generative process of the observations; the days in vitro against the paper's; that the trial
table and the spikes share a clock (stimulated against unstimulated trials, with shifted windows
and shifted labels).""","""generative process of the observations; the days in vitro and subject ages of every experiment;
that the trial table and the spikes share a clock (stimulated against unstimulated trials, with
shifted windows and shifted labels); the share of negative pairwise PhiR in sessions 1 and 100 of
every experiment.""")
s=s.replace("""- `reproduce_mayama_2025.ipynb`: the analysis. It takes about fifteen minutes, most of it
  streaming the 40 GB of spike times.
- `mayama.py`: loading, the evoked responses, preferring electrodes, KLD, the FEP quantities and
  IQR of the paper's code, the meta-analysis, and the pairwise PhiR used for timing. Other
  notebooks on this dandiset can import it.""","""- `reproduce_mayama_2025.ipynb`: the analysis. It takes about 35 minutes: streaming the 40 GB of
  spike times, counting negative PhiR, and timing the integrated-information pipeline.
- `phi_six_experiments.ipynb`: the integrated-information pipeline on every session of six
  experiments, against the paper's Source Data (about 20 minutes).
- `mayama.py`: loading, the evoked responses, preferring electrodes, KLD, the FEP quantities and
  IQR of the paper's code, the meta-analysis, the pairwise PhiR, and a transcription of the
  complex extraction (HPC.m, coreness.m). Other notebooks on this dandiset can import it.""")
open(p,'w').write(s)
EOF
grep -c "56 hours\|phi_six" entries/mayama-2025/README.md; python tools/entry.py check entries/mayama-2025 2>&1 | tail -2
```

```
2
0 error(s)
```

**Agent calls Bash**

```bash
cd  grep -n "stamp" tools/entry.py | head -20
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
```

**Agent calls Bash**

```bash
cd  grep -n "def entry_hash" -A15 tools/entry.py; timeout 120 python tools/entry.py run entries/mayama-2025 2>&1 | tail -3
```

```
Exit code 143
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
Terminated                 timeout 120 python tools/entry.py run entries/mayama-2025 2>&1 | tail -3
```

**Agent calls Bash**

```bash
cd  ls -la --time-style=+%H:%M:%S executed/mayama-2025/; date -u
```

```
total 196
drwxr-xr-x 3 runner runner   4096 21:38:25 .
drwxr-xr-x 3 runner runner   4096 19:08:13 ..
drwxr-xr-x 6 runner runner   4096 21:38:26 .venv
-rw-r--r-- 1 runner runner  21193 21:36:08 phi_six_experiments.ipynb
-rw-r--r-- 1 runner runner 158885 21:15:55 reproduce_mayama_2025.ipynb
-rw-r--r-- 1 runner runner    276 21:36:09 result.json
Sat Dec 12 21:40:27 UTC 2026
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/mayama-2025 > $TMPDIR/run3.log 2>&1; tail -4 $TMPDIR/run3.log; ls -a executed/mayama-2025; date -u
```

```
real	52m52.372s
user	108m54.137s
sys	6m4.882s
Installed kernelspec registry-mayama-2025 in executed/mayama-2025/.venv/share/jupyter/kernels/registry-mayama-2025
0 error(s)
pass  reproduce_mayama_2025.ipynb  (1941 s)
pass  phi_six_experiments.ipynb  (1219 s)
.
..
.clean-run.json
.venv
phi_six_experiments.ipynb
reproduce_mayama_2025.ipynb
result.json
Sat Dec 12 22:33:25 UTC 2026
```

**Agent**

Both notebooks pass. Let me confirm the timing numbers I quoted still match this run.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
def txt(o):
    if 'text' in o: t=o['text']; return ''.join(t) if isinstance(t,list) else t
    return ''
nb=json.load(open('executed/mayama-2025/reproduce_mayama_2025.ipynb'))
for c in nb['cells']:
    if 'too-large-phi' in c['metadata'].get('tags',[]) or 'negative-phir' in c['metadata'].get('tags',[]):
        print('\n'.join(''.join(txt(o) for o in c['outputs']).split('\n')[-12:]))
nb=json.load(open('executed/mayama-2025/phi_six_experiments.ipynb'))
print(''.join(txt(o) for o in nb['cells'][4]['outputs'])[:300])
EOF
```

```
23        1 939  44.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  23      100 939  43.1000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  24        1 946  43.8000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  24      100 946  43.9000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  25        1 937  41.6000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  25      100 937  40.2000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  26        1  30   2.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  26      100  30   1.8000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  27        1 959  46.5000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
  27      100 959  45.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000
sessions with any negative PhiR: 26 of 54; largest share 0.0084; mean share 0.00047; time 13.3 min

EXP04_SESSION001: 972 electrodes, PhiR at 7 scales in 31.9 s; share of negative PhiR per scale [0. 0. 0. 0. 0. 0. 0.]
whole HPC of the 972-vertex graph at tau = 64: 93.1 s, 971 minimum cuts, smaller side of the first cut 1 vertex, share of cuts splitting off one vertex 1.000, Phi_mc / (n(n-1)/2) = 5.337e-05
Source Data, same session: {'Phi_R_mc': 5.336979370047041e-05, 'main_complex_size': 0.8364197530864198} (the maximum over scales; the graph above is tau = 64 only)
n: [30, 81, 108, 183, 234, 262, 972] 
HPC s per graph: [0.001, 0.015, 0.048, 0.291, 0.341, 0.527, 93.103] 
PhiR s per session (7 scales): [0.15, 0.73, 1.02, 2.42, 3.62, 4.2, 31.94]
fitted exponents (n >= 100): HPC 3.47, PhiR 1.56
estimate for all 27 experiments on one core: HPC 210 h, PhiR 16.1 h; on the runner's 4 cores at best 56 h
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/PhiR at the 7 scales took 32.1 s/PhiR at the 7 scales took 31.9 s/; s/1.55 for PhiR/1.56 for PhiR/' attempts/mayama-2025-01.yaml; grep -c "31.9 s\|1.56 for PhiR" attempts/mayama-2025-01.yaml; grep -n "32.1\|1.55" attempts/mayama-2025-01.yaml; python tools/entry.py check entries/mayama-2025 2>&1 | tail -1; date -u
```

```
1
134:    32.1 s and the whole partition of the tau = 64 graph 93.1 s, every one of its 971 minimum cuts splitting
0 error(s)
Sat Dec 12 22:33:40 UTC 2026
```

**Agent calls Bash**

```bash
cd  sed -n 130,140p attempts/mayama-2025-01.yaml; sed -i '134s/    32.1 s and/    31.9 s and/' attempts/mayama-2025-01.yaml; grep -n "1.5[56] for\|32.1\|31.9" attempts/mayama-2025-01.yaml
```

```
output: too-large-phi
  notes: 'Needs the pairwise PhiR matrix of all preferring electrodes (30 to 972 per experiment) for each
    of 2,700 sessions and 7 scales, and the hierarchical min-cut partition (HPC.m) of each of the 18,900
    graphs. The helper transcribes HPC.m; on session 1 of EXP4 (972 electrodes) PhiR at the 7 scales took
    32.1 s and the whole partition of the tau = 64 graph 93.1 s, every one of its 971 minimum cuts splitting
    off a single vertex. Fitted over the measured n (exponent 3.47 for the partition, 1.56 for PhiR),
    the whole is estimated at 210 h of partition and 16.1 h of PhiR on one core, at best 56 h on the runner''s
    4 cores. The pipeline was run on every session of the six experiments with fewest preferring electrodes
    (EXP26, 9, 16, 10, 11, 6; phi_six_experiments.ipynb): it gives the Source Data''s Phi_mc within 1%
    in 600 of 600 sessions, the main-complex size in 599 and the mean coreness in 600, and the per-experiment
    correlations and t^2 coefficients of the Phi claims to 0.002. Those six do not test the claim, which
134:    31.9 s and the whole partition of the tau = 64 graph 93.1 s, every one of its 971 minimum cuts splitting
135:    off a single vertex. Fitted over the measured n (exponent 3.47 for the partition, 1.56 for PhiR),
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/mayama-2025 2>&1 | tail -1; python -c "import yaml;yaml.safe_load(open('attempts/mayama-2025-01.yaml'))" && echo ok
```

```
0 error(s)
ok
```

**Agent**

I've answered every point in the round-1 report and no outcome changed: 10 claims reproduced, 15 blocked as too large. The final re-run of `python tools/entry.py all entries/mayama-2025` passes: the main notebook takes 32 min and a new companion notebook 20 min. `entry.py check` reports 0 errors.

**Outcomes**
- **fig3e-source-specific-surprise:** still reproduced, but now marked `assumed: true`. Under the Methods' rule for preferring electrodes, its (0,1) test fails (p = 0.63). I adopted the paper's code's rule because the link claim shows the paper's numbers were made with it, and recorded this as a deviation. A new `methods_unavailable` finding asks the authors to confirm the rule.
- **The 15 integrated-information claims:** still blocked as too large. The estimate is now measured, not extrapolated from one min cut:
  - I transcribed the paper's complex-extraction code (HPC.m and coreness.m) into the helper. On 30 random graphs it finds the same complexes as enumerating every subset.
  - The full partition of the largest graph (972 electrodes) took 93.1 s, and all 971 cuts split off a single vertex.
  - Fitting over seven measured sizes gives about 210 h of partitioning plus 16 h of pairwise integrated information (PhiR) on one core, so about 56 h on the runner's 4 cores. The notebook now cites the 60-minute limit from docs/protocol.md.

**Outputs the verifier asked for**
- **Companion notebook `phi_six_experiments.ipynb`:** runs the whole pipeline on every session of the six experiments with fewest preferring electrodes (EXP26, 9, 16, 10, 11, 6).
  - It matches the paper's Source Data for Phi_mc in 600 of 600 sessions, main-complex size in 599 of 600, and coreness in 600 of 600.
  - The per-experiment correlations and t² coefficients match within 0.002.
  - The IQR inside and outside the main complex (Fig. 4i) does **not** match: only 0 to 22 of 100 sessions per experiment agree. The code that builds the paper's main-complex membership is not published, so I added a `methods_unavailable` finding asking the authors how it was made.
- **Negative PhiR:** I counted it in sessions 1 and 100 of all 27 experiments. 26 of the 54 sessions have some, at most 0.84% of pairs. In the six full experiments, setting negative values to 0 changes nothing.
- **Second-order KL expansion:** I checked it exactly on an 8-unit Ising model; its relative error is at most 2.2e-4. The same cell shows the mean-field surprise is up to 79 times the exact value near the critical point. I say so in the notes, but the claim is stated within the mean-field approximation, so the outcome stands.

**Corrections and text**
- **Methods 5.3:** the notebook now says outright that Methods 5.3 do not describe the rule the paper's results use.
- **SDs:** the paper's SDs are population SDs; computed that way they give 359.3, 347.5, 311.0 and a DIV SD of 6.96, all matching the paper.
- **Smaller fixes:** the age check now covers all 27 experiments, the PSTH criterion prints as booleans, and the dangling helper comment is gone.
- **Record and README:** I updated the README, the record's notes and findings, and added the round-1 `verifications` block with the verifier's reasons and my responses.

**Questions for a reader:** I created `questions/mayama-2025.yaml` with two questions:
- The criterion's total of "about 993" counts the 32 stimulation electrodes, which the paper says were not recorded. Over recorded electrodes alone the non-preferring count is 255.7, outside the tolerance.
- Whether M2's main reading should be the code's rule.

**Not done**
- I did not change any claim, as the rules require.
- I could not find why the Fig. 4i IQR inside and outside the main complex differs. I tried several electrode orderings and other scales, and none matched.

`numba` and `threadpoolctl` were added to the entry's requirements and the lock. Untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others) appeared at the repo root; I did not create them on purpose and left them alone, so check that the workflow does not commit them. Nothing was committed or pushed.

## End of run

93 turns, 206 minutes, $7.88 at API prices, result: success.
