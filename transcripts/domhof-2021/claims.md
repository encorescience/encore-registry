# domhof-2021 · claims · run 49489417409

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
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
cat papers/datasets/domhof-2021.yaml; grep -l "^  datasets:\|^datasets:" claims/*.yaml | head; wc -l paper/*.txt; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00202.txt",
 "offset": 40,
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00202.txt",
 "offset": 40,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00202.txt",
 "offset": 190,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00202.txt",
 "offset": 310,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00202.txt",
 "offset": 470,
 "limit": 450
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and all three supplements are present. Next I'll look up the dataset descriptions in the repo and try to read the linked code.

**Agent calls Bash**

```bash
grep -ril "3pmm-fpw\|f9dp-wcq" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head -20
```

```
./targets/ebrains_choices.yaml
./targets/ebrains.json
./papers/match/ebrains-3pmm-fpw.yaml
./papers/match/ebrains-f9dp-wcq.yaml
./papers/manifest.yaml
./papers/datasets/domhof-2021.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-3pmm-fpw.yaml papers/match/ebrains-f9dp-wcq.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if '3pmm' in s.lower() or 'f9dp' in s.lower(): print(json.dumps(t,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:3pmm-fpw names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 3pmm-fpw
date: '2026-12-15'
papers:
- doi: 10.1162/netn_a_00202
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper names DOI 10.25493/81EV-ZVT as its connectome data, which is the 2021 first version of this same EBRAINS dataset (same title and authors); this v1.2 holds the connectomes of the same 200 HCP subjects for the paper's 19 parcellations plus Julich-Brain, which the paper does not use. The paper's findings rest on these empirical connectomes, though v1.2 files may differ in detail from the 2021 release.
  evidence:
  - source: Methods
    quote: The source code of our analyses and connectome data have been made available elsewhere
[... 178 more lines not kept]
```

**Agent**

Both datasets are described. Now the paper's code repository.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 120 git clone -q https://jugit.fz-juelich.de/inm7/public/parcellation-modelling.git pm 2>&1 | tail -3; cd pm 2>/dev/null && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -80
```

```
92db8083424c98bec852166ef8d1f56cd36c2e4e Fri Jun 25 07:13:41 2021 +0000
./2Data/ReadMe.md
./3AnalysisVisualization/DatasetBuilders.py
./3AnalysisVisualization/FigureCode.py
./3AnalysisVisualization/GraphTheoryMetrics.py
./3AnalysisVisualization/SubjectIDList.txt
./3AnalysisVisualization/DataSheetAtlas.py
./3AnalysisVisualization/Figures.ipynb
./3AnalysisVisualization/.gitkeep
./3AnalysisVisualization/LouvainFunctions.py
./3AnalysisVisualization/AtlasResultsDefinition.py
./3AnalysisVisualization/IllustrationGammaParameters.py
./1GeneralCode/2DetermineBOLD/RetrieveBOLDSignals.sh
./1GeneralCode/2DetermineBOLD/DetermineOscillationFrequencies.py
./1GeneralCode/4AnalysisScripts/ExtractMaxSimFCs.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/LouvainFunctions.py
./1GeneralCode/4AnalysisScripts/ExtractMaxima.py
./1GeneralCode/SubjectIDList.txt
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && wc -l $(find . -type f -not -path './.git/*' -name '*.py' -o -name '*.md' -not -path './.git/*') && cat ReadMe.md 2Data/ReadMe.md && cat 1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b4bacd1-410e-4529-b54b-ab2b45c2849c/tool-results/b9ywrgmh2.txt

Preview (first 2KB):
   157 ./2Data/ReadMe.md
   124 ./3AnalysisVisualization/DatasetBuilders.py
  2941 ./3AnalysisVisualization/FigureCode.py
   495 ./3AnalysisVisualization/GraphTheoryMetrics.py
   348 ./3AnalysisVisualization/DataSheetAtlas.py
   205 ./3AnalysisVisualization/LouvainFunctions.py
   630 ./3AnalysisVisualization/AtlasResultsDefinition.py
    69 ./3AnalysisVisualization/IllustrationGammaParameters.py
   278 ./1GeneralCode/2DetermineBOLD/DetermineOscillationFrequencies.py
   149 ./1GeneralCode/4AnalysisScripts/ExtractMaxSimFCs.py
   265 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py
   479 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py
   205 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/LouvainFunctions.py
   175 ./1GeneralCode/4AnalysisScripts/ExtractMaxima.py
   560 ./1GeneralCode/3ModelSimulation/ElectricalModel-CouplingDelay.py
   454 ./1GeneralCode/3ModelSimulation/PhaseOscillator.py
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b4bacd1-410e-4529-b54b-ab2b45c2849c/tool-results/b9ywrgmh2.txt"
}
```

```
1	   157 ./2Data/ReadMe.md
2	   124 ./3AnalysisVisualization/DatasetBuilders.py
3	  2941 ./3AnalysisVisualization/FigureCode.py
4	   495 ./3AnalysisVisualization/GraphTheoryMetrics.py
5	   348 ./3AnalysisVisualization/DataSheetAtlas.py
6	   205 ./3AnalysisVisualization/LouvainFunctions.py
7	   630 ./3AnalysisVisualization/AtlasResultsDefinition.py
8	    69 ./3AnalysisVisualization/IllustrationGammaParameters.py
9	   278 ./1GeneralCode/2DetermineBOLD/DetermineOscillationFrequencies.py
10	   149 ./1GeneralCode/4AnalysisScripts/ExtractMaxSimFCs.py
11	   265 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py
12	   479 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py
13	   205 ./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/LouvainFunctions.py
14	   175 ./1GeneralCode/4AnalysisScripts/ExtractMaxima.py
15	   560 ./1GeneralCode/3ModelSimulation/ElectricalModel-CouplingDelay.py
16	   454 ./1GeneralCode/3ModelSimulation/PhaseOscillator.py
17	   621 ./1GeneralCode/3ModelSimulation/SupportLibraries/simulationlibs.py
18	    23 ./1GeneralCode/3ModelSimulation/SupportLibraries/setup.py
19	   763 ./1GeneralCode/3ModelSimulation/SupportLibraries/analysislibs.py
20	   142 ./ReadMe.md
[... 780 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && sed -n 1,265p 1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py | grep -v '^\s*$' | grep -v '^\s*#' | head -150; echo ======; cat 3AnalysisVisualization/DatasetBuilders.py
```

```
from GraphTheoryMetrics import graph_analyse_all
import argparse
import numpy as np
import os
import sys
parser = argparse.ArgumentParser(
    description="Executable for the graph analysis of connectomes"
)
parser.add_argument("main_path", type=str, help="Path to the main data")
parser.add_argument("atlas", type=str, help='Atlas name ("[n_regions]-[name]")')
parser.add_argument("dataset", type=str, help="Dataset name", choices=["HCP"])
parser.add_argument("subject", type=str, help="ID of the subject to consider")
args, unknown = parser.parse_known_args()
if not os.path.exists(args.main_path):
    raise ValueError("Path " + args.main_path + " does not exist!")
elif args.main_path[-1] != "/":
    args.main_path += "/"
if not os.path.exists(args.main_path + args.atlas):
    raise ValueError(
        "Atlas "
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && grep -n "^def \|median\|svd\|pearsonr\|Bonferroni\|bonferroni\|0.05\|lstsq\|LinearRegression\|r2\|zscore\|fill_diagonal\|axis=" 3AnalysisVisualization/FigureCode.py | head -250
```

```
17:def atlas_correlation_table(atlases):
45:        # Retrieve the total dataset and determine the median across data variables and quantiles across fitting qualities
52:        m_x = X.mean(axis=0)
53:        s_x = X.std(axis=0)
118:def atlas_legend(atlas_names, atlas_colours):
157:def between_atlas_correlations(
183:    # Retrieve the total dataset and determine the median across data variables and quantiles across fitting qualities
188:        X[a, :] = np.median(
189:            X_temp[num_subjects[a] * 4 : num_subjects[a + 1] * 4, :], axis=0
191:        Y[a, :] = np.median(
192:            Y_temp[num_subjects[a] * 4 : num_subjects[a + 1] * 4, :], axis=0
214:    m_x = X.mean(axis=0)
215:    s_x = X.std(axis=0)
220:    U, s, loadings = np.linalg.svd(X)
222:    np.fill_diagonal(S, s)
230:    # Determine the regression and variance explained between the scores and the median fits
237:    # Determine the regression performance and variance explained between the scores and the median fits under varying PC numbers
364:def emp_characteristics_extended(atlases, colours):
451:                xerr=np.expand_dims(SC_data[x][a, (0, 2)], axis=1),
463:                xerr=np.expand_dims(PL_data[x][a, (0, 2)], axis=1),
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && sed -n 157,260p 3AnalysisVisualization/FigureCode.py; echo =====; sed -n 1270,1300p 3AnalysisVisualization/FigureCode.py; sed -n 1400,1470p 3AnalysisVisualization/FigureCode.py
```

```
def between_atlas_correlations(
    atlases, regress_granularities=False, sign_inverse=False
):
    """
    Function that plots the regressions between the data variables and maxima across
    atlases using the mean.
    
    Input:
    - atlases (list with AtlasResults variables)

    Optional input:
    - regress_granularities (boolean determining whether the effect of granularity should be regressed out)
    - sign_inverse (boolean determining whether to inverse the sign of the scores and
      loadings; defaults to False)

    Output:
    - fig (figure handle of data figure)
    - axs (axes handle of data figure)
    """

[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && grep -n "def determine_similarity" -A40 1GeneralCode/3ModelSimulation/SupportLibraries/analysislibs.py | grep -v '^\S*-\s*$'; echo ====; sed -n 1846,1910p 3AnalysisVisualization/FigureCode.py; echo ====; sed -n 2191,2256p 3AnalysisVisualization/FigureCode.py
```

```
293:def determine_similarity(mat1, mat2, measure="Pearson"):
294-    """
295-    Function that determines the similarity between 2 input matrices. Additionally, the
296-    measure can be defined. The output comprises the similarity measure.
298-    Input:
299-    - mat1 (NumPy array with the first matrix)
300-    - mat2 (NumPy array with the second matrix)
301-    - measure (string indicating the measure to be used; defaults to "Pearson")
303-    Output:
304-    - similarity (the similarity measure as a float)
305-    """
307-    # Check the types of the input variables
308-    check_type(mat1, np.ndarray, "mat1", "numpy array")
309-    check_type(mat2, np.ndarray, "mat2", "numpy array")
310-    check_type(measure, str, "measure", "string")
312-    # Determine the shapes of the matrices
313-    shape_mat1 = np.shape(mat1)
314-    shape_mat2 = np.shape(mat2)
316-    # Perform checks on the shapes
317-    if shape_mat1[0] != shape_mat1[1]:
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && grep -n "sim_empFC\|fill_diagonal\|concat\|REST\|Counts\|Lengths\|EmpCorrFC" 3AnalysisVisualization/AtlasResultsDefinition.py | head -40; echo ===; sed -n 1620,1680p 3AnalysisVisualization/FigureCode.py; echo ===; sed -n 517,560p 3AnalysisVisualization/FigureCode.py
```

```
39:                "/EmpCorrFC_REST1-LR.csv",
40:                "/EmpCorrFC_REST1-RL.csv",
41:                "/EmpCorrFC_REST2-LR.csv",
42:                "/EmpCorrFC_REST2-RL.csv",
43:                "/EmpCorrFC_concatenated.csv",
134:                    if session == "REST1-LR":
136:                    elif session == "REST1-RL":
138:                    elif session == "REST2-LR":
140:                    elif session == "REST2-RL":
146:                    if mat_type == "EmpCorrFC":
192:        self.sim_empFC = [[]] * len(subjects)
209:            self.sim_empFC[s] = [[]] * num_FC
211:                self.sim_empFC[s][f] = data[:, f + 6]
248:                "-MaxSimCorrFC_REST1-LR.csv",
249:                "-MaxSimCorrFC_REST1-RL.csv",
250:                "-MaxSimCorrFC_REST2-LR.csv",
251:                "-MaxSimCorrFC_REST2-RL.csv",
252:                "-MaxSimCorrFC_concatenated.csv",
340:            counts_paths, np.repeat("/Counts.csv", len(subjects))
346:            lengths_paths, np.repeat("/Lengths.csv", len(subjects))
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && sed -n 200,265p 1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py | grep -v '^\s*$'; grep -n "detrend\|zscore\|corrcoef\|fill_diagonal\|np.mean(C\|counts /\|lengths /\|Counts\|norm" 1GeneralCode/3ModelSimulation/ElectricalModel-CouplingDelay.py 1GeneralCode/3ModelSimulation/PhaseOscillator.py 1GeneralCode/3ModelSimulation/SupportLibraries/simulationlibs.py | head -40
```

```
#%% Load in the matrices
# Load in the counts matrix
counts = np.loadtxt(counts_path)
counts -= np.diag(np.diag(counts))
# Load in the lengths matrix
lengths = np.loadtxt(lengths_path)
lengths -= np.diag(np.diag(lengths))
# Load in the empirical FC matrices
empFCs = []
for FC_path in empFC_paths:
    empFCs.append(np.loadtxt(FC_path))
    empFCs[-1] -= np.diag(np.diag(empFCs[-1]))
# Load in the phase FC matrices
phaseFCs = []
for FC_path in phaseFC_paths:
    phaseFCs.append(np.loadtxt(FC_path))
    phaseFCs[-1] -= np.diag(np.diag(phaseFCs[-1]))
# Load in the electrical FC matrices
EFCs = []
for FC_path in EFC_paths:
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h "^    [a-z_]*:" claims/*.yaml | sed 's/:.*//' | sort | uniq -c | sort -rn | head -30; grep -h "^  [a-z_]*:" claims/*.yaml | sed 's/:.*//' | sort | uniq -c | sort -rn | head -30; head -40 claims/arbabi-2023.yaml; sed -n 1,60p tools/claims_check.py
```

```
18042     value
  17987     tolerance
  11266     p
   8794     test
   8349     unit
   5512     n
   4669     statistic
   3495     p_relation
   1389     corrected
    815     ci
    756     quantity
     56     doi
      8     https
      4     http
      2     transitions
      2     recording
      2     range
      2     
      1     width
      1     trials
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "datasets" -B2 -A6 claims/arbabi-2023.yaml | sed -n 1,40p; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
1-# Claims for Arbabi, Jiang, Howard, Inoue, Gonzalez, Felsky & Tripathy (2023), "Investigating
2-# microglia-neuron crosstalk by characterizing microglial contamination in human and mouse
3:# patch-seq datasets", iScience 26: 107329, doi:10.1016/j.isci.2023.107329, tested on DANDI:000020
4-# (mouse visual cortex Patch-seq, Gouwens et al. 2020) and DANDI:000209 (human MTG Patch-seq,
5-# Berg et al. 2021).
6-# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
7-# protocol as stated in docs/protocol.md (version pilot-20, Reader).
8-#
9-# Text read. The version of record, open access JATS from Europe PMC (PMC10374462), in
--
30-# made them is not in the repository. None of the data files were opened here.
31-#
32:# The datasets, from their archive descriptions. DANDI:000020, "Patch-seq recordings from mouse
33-# visual cortex", whole-cell Patch-seq recordings from the Allen Institute released June 2020, mostly
34-# GABAergic interneurons with a few layer 2/3 glutamatergic neurons. DANDI:000209,
35-# "20211223_AIBS_Patchseq_human", the Allen human Patch-seq upload of December 2021. The paper names
36-# these two as the sources of its raw human and mouse traces (STAR Methods, Electrophysiology
37-# analyses). They hold the electrophysiology only. The transcriptomes, the contamination scores, the
38-# t-type labels and the donor histology are outside them, so claims on electrophysiology are
--
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000])"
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
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && grep -n "freq_column\|PeakFreqs\|0\.01\|0\.1\b\|0\.07\|noise\|seed\|t_sim\|dt\b\|= np.arange\|np.linspace" 1GeneralCode/3ModelSimulation/PhaseOscillator.py | head -30; grep -n "0\.0[1-9]\|0\.1\|nperseg\|noverlap\|hamming" 1GeneralCode/2DetermineBOLD/DetermineOscillationFrequencies.py | head
```

```
31:    "/p/scratch/cjinm71/Domhof/ATLAS/2EmpiricalBOLD/DATASET/SUBJECT/PeakFreqs.csv"
58:freq_column = 21
65:# Noise specifications (type, amplitude, time constant, seed)
66:noise_type = 2  # 0: no noise, 1: uniformly distributed noise, 2: Gaussian white noise
67:noise_amp = 0.170
68:noise_tau = 0.000  # Included in case of including temporally correlated noise
69:random_seed = 1
92:    # Initialize random seed
93:    np.random.seed(random_seed)
123:    slibs.check_type(freq_column, int, "freq_column", "integer")
127:    # Check noise specifications
128:    slibs.check_type(noise_type, int, "noise_type", "integer")
129:    slibs.check_type(noise_amp, float, "noise_amp", "float")
130:    slibs.check_type(noise_tau, float, "noise_tau", "float")
131:    slibs.check_type(random_seed, int, "random_seed", "integer")
142:    time_stamps = np.arange(0, n_steps + 1) * time_step
143:    time_stamps_save = np.arange(index_save, n_steps + 1, rate_dsampling) * time_step
146:    coupling_array = np.linspace(coupling_i, coupling_f, coupling_n)
147:    delay_array = np.linspace(delay_i, delay_f, delay_n)
186:    omegas = slibs.freqs_reader(n_osc, freq_column, omega_mean, omega_std, path_freqs)
[... 14 more lines not kept]
```

**Agent**

I have what I need from paper and code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/domhof-2021.yaml",
 "content": "# Claims for Domhof, Jung, Eickhoff & Popovych (2021), \"Parcellation-induced variation of empirical\n# and simulated brain connectomes at group and subject levels\", Network Neuroscience 5(3) 798-830,\n# doi:10.1162/netn_a_00202, tested on EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. The version of record, open access JATS from Europe PMC (PMC8567834), in\n# paper/10.1162-netn_a_00202.txt: main text, Methods, figure legends 1 to 10, Tables 1 and 2, and the\n# three supplements as extracted from their PDFs (s001 Supplementary Data Sheet, s002 Supplementary\n# Method, s003 Supplementary Results, Figures S1 to S10). The equations are not in the text; their\n# definitions were read from the code. Numbers shown only in figures (the R2 values of Figure 4, 9\n# and 10, the bars of Figure 8A) could not be read: no main-text PDF was supplied, and the supplement\n# PDFs are figure legends only. Claims on them carry the text's statements and criteria, not values.\n#\n# Code read. jugit.fz-juelich.de/inm7/public/parcellation-modelling at commit 92db808 (2021-06-25).\n# 1GeneralCode holds the SC reconstruction shell scripts, the BOLD extraction and natural frequency\n# code (DetermineOscillationFrequencies.py), the two model simulations (PhaseOscillator.py,\n# ElectricalModel-CouplingDelay.py, with C++ integration in SupportLibraries), the grid maxima\n# (ExtractMaxima.py) and the graph analysis (GraphAnalysis.py, GraphTheoryMetrics.py,\n# LouvainFunctions.py). 3AnalysisVisualization holds the figure code (FigureCode.py, Figures.ipynb),\n# the data loading (AtlasResultsDefinition.py) and the group dataset builder (DatasetBuilders.py).\n# 2Data holds only a ReadMe; it says the paper's derived data (simulated FCs, grid results, graph\n# analysis tables) \"can be distributed by the authors on request\". They are in neither dataset.\n#\n# Method fixed by the code where the Methods are silent (cited in criteria as \"the code\"):\n# - Diagonals of SC, PL and every FC are set to 0 before the graph analysis (GraphAnalysis.py).\n# - Degree = row sum. SC uses raw streamline counts; FC uses arctanh of the positive elements\n#   (negative set to 0). A gamma distribution is fitted by scipy.stats.gamma.fit with loc fixed at 0\n#   to the nonzero degrees; the KS statistic is computed on all degrees (degree_gamma_fit).\n# - Closeness centrality of PL = 1 / mean shortest path length (NetworkX weighted Dijkstra, PL as\n#   edge weight), gamma fit as above; global efficiency = mean of 1 / shortest path length;\n#   characteristic path length = mean shortest path length. For FC the edge lengths are\n#   1 / arctanh(positive FC) (graph_analyse_all).\n# - Clustering = networkx.average_clustering with weight (Onnela form, weights over the max).\n# - Modularity = Rubinov and Sporns (2011) signed modularity maximized with the authors' Louvain\n#   implementation (modified_louvain, LouvainFunctions.py), applied to the raw SC and to the raw\n#   signed FC matrix.\n# - rho_SC,FC and the goodness-of-fit = Pearson correlation of the upper triangles (k = 1) of raw\n#   SC counts and FC, or of simulated and empirical FC (determine_similarity).\n# - Empirical FC per session = Pearson correlation of linearly detrended, z-scored parcel BOLD time\n#   series; four sessions (REST1-LR, REST1-RL, REST2-LR, REST2-RL) per subject.\n# - Group value per parcellation = median over subjects for SC and PL metrics (200 values) and\n#   median over subject-session pairs for FC metrics, rho_SC,FC and goodness-of-fit (800 values;\n#   build_paper_dataset). Figure 6 (maxima_correlations) takes the median over all five FCs per\n#   subject, the four sessions and the concatenated one (1000 values); this is named where it\n#   matters.\n# - The neural mass model's goodness-of-fit is that of its Balloon-Windkessel BOLD output\n#   (bold_results in the code).\n# - Granularity regression = least squares fit of y = a/N + b over the 19 parcellations (numpy\n#   polyfit on 1/N), residuals kept.\n#\n# The data the paper used. 200 unrelated healthy HCP S1200 subjects (96 male, 28.5 +- 3.5 years;\n# subject list in the code, SubjectIDList.txt), each with one dwMRI-based whole-brain tractography\n# (10M streamlines) giving an SC (streamline counts) and a PL (mean streamline length) matrix per\n# parcellation, and four ICA-FIX resting-state fMRI sessions of 1200 volumes at TR 720 ms giving four\n# empirical FCs per parcellation. 19 cortical parcellations (Table 1), with N from 31 to 210 parcels.\n# Two models (Kuramoto phase oscillators; Wilson-Cowan neural mass with Balloon-Windkessel BOLD)\n# simulated per subject, session FC, parcellation and model over a 64 x 48 grid of global coupling\n# and delay.\n#\n# The datasets, from their archive descriptions. EBRAINS:3PMM-FPW (v1.2, 2025), \"Parcellation-based\n# structural and resting-state functional brain connectomes of a healthy cohort\", holds individual\n# SC and FC connectomes of 200 HCP subjects for 20 parcellations (the paper's 19 and one more). The\n# paper names its connectome data as doi:10.25493/81EV-ZVT, the first version of this dataset; v1.2\n# may differ in detail. EBRAINS:F9DP-WCQ (v1.0, 2022), \"Parcellation-based resting-state\n# blood-oxygen-level-dependent (BOLD) signals of a healthy cohort\", holds the parcel BOLD time series\n# of the same 200 subjects for 20 parcellations. Claims on SC and PL rest on ebrains-3pmm-fpw. Claims\n# on empirical FC rest on either: the FC matrices in ebrains-3pmm-fpw, or FC computed from the BOLD\n# signals in ebrains-f9dp-wcq as the Methods say; both are listed. Claims on the models need SC and\n# PL (3pmm-fpw), the BOLD signals for the natural frequencies of the phase model (f9dp-wcq) and the\n# empirical FC, and a rerun of the simulations with the paper's code (19 x 200 x 4 x 2 grid searches\n# of 3072 points); no simulated output is deposited.\n#\n# Open details that apply to many claims. (1) Whether the empirical FC is taken from the deposited\n# FC matrices or recomputed from the BOLD signals; both readings, which should agree. (2) The\n# Louvain optimization is stochastic in node order; the code's modified_louvain is used as is.\n# (3) Model noise seeds; the code uses random_seed = 1; a standard choice that cannot be matched\n# exactly, as the C++ noise generator is platform-specific.\nschema_version: 2\npaper: doi:10.1162/netn_a_00202\nclaims:\n- id: table1-parcel-counts\n  kind: link\n  statement: The datasets hold, for the 200 subjects, connectomes and BOLD signals for the 19\n    parcellations of Table 1, with the parcel counts the paper gives after its image processing.\n  source: Table 1; Supplementary Method; Materials and Methods, Extraction of Empirical Connectomes,\n    paragraph 1\n  quote: Empirical connectomes were extracted for 200 (96 males, age 28.5 ± 3.5 years) healthy,\n    unrelated subjects from the HCP S1200 release dataset\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  expected:\n  - {quantity: parcels, atlas 1 MIST, value: 31, tolerance: 0}\n  - {quantity: parcels, atlas 2 MIST, value: 56, tolerance: 0}\n  - {quantity: parcels, atlas 3 MIST, value: 103, tolerance: 0}\n  - {quantity: parcels, atlas 4 MIST, value: 167, tolerance: 0}\n  - {quantity: parcels, atlas 5 Craddock, value: 38, tolerance: 0}\n  - {quantity: parcels, atlas 6 Craddock, value: 56, tolerance: 0}\n  - {quantity: parcels, atlas 7 Craddock, value: 108, tolerance: 0}\n  - {quantity: parcels, atlas 8 Craddock, value: 160, tolerance: 0}\n  - {quantity: parcels, atlas 9 Shen 2013, value: 79, tolerance: 0}\n  - {quantity: parcels, atlas 10 Shen 2013, value: 156, tolerance: 0}\n  - {quantity: parcels, atlas 11 Schaefer, value: 100, tolerance: 0}\n  - {quantity: parcels, atlas 12 Schaefer, value: 200, tolerance: 0}\n  - {quantity: parcels, atlas 13 Harvard-Oxford, value: 48, tolerance: 0}\n  - {quantity: parcels, atlas 14 Harvard-Oxford, value: 96, tolerance: 0}\n  - {quantity: parcels, atlas 15 Desikan-Killiany, value: 70, tolerance: 0}\n  - {quantity: parcels, atlas 16 von Economo-Koskinas, value: 86, tolerance: 0}\n  - {quantity: parcels, atlas 17 AAL v2, value: 92, tolerance: 0}\n  - {quantity: parcels, atlas 18 Destrieux, value: 150, tolerance: 0}\n  - {quantity: parcels, atlas 19 Brainnetome, value: 210, tolerance: 0}\n  criterion: Parcel counts are integers fixed by the atlas images, so the tolerance is 0. Reproduced\n    when each of the 19 parcellations is present in both datasets with the matrix size or number of\n    time series of Table 1, for 200 subjects, with four resting-state sessions of 1200 volumes per\n    subject in the BOLD dataset. The twentieth parcellation of the datasets is not used. The\n    subjects are matched to the code's SubjectIDList.txt where the datasets give HCP identifiers.\n- id: gamma-better-than-gaussian\n  statement: On average the gamma distribution fits the degree and closeness centrality\n    distributions better than the Gaussian distribution.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 1;\n    Supplementary Data Sheet\n  quote: Nevertheless, we on average obtained better fit with the gamma distribution for all\n    approximated network metrics than with the Gaussian distribution.\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Per subject (and session for FC) and parcellation, the KS statistic of the gamma fit\n    (scipy gamma.fit, loc 0, as in degree_gamma_fit and closeness_centrality_fit) and of a normal fit\n    (scipy norm.fit; the code read has no normal fit, so this is a standard choice) for SC degree,\n    PL closeness centrality and FC degree. The Data Sheet fits the distributions pooled across the\n    200 subjects; the per-subject fit is the other reading. Reproduced when, under either reading,\n    the gamma KS is lower than the normal KS on average over parcellations for each of the three\n    metrics.\n- id: fig2a-sc-degree-shape-range\n  statement: The median shape parameter of the SC degree distribution ranges across parcellations\n    from 1.1 for the von Economo-Koskinas atlas (16) to 8.1 for Craddock with 56 parcels (6).\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 2; Figure 2A\n  quote: The shape parameter of the degree distribution of the empirical SC, for instance, had a\n    median value ranging from 1.1 for the von Economo-Koskinas atlas (atlas index 16) to 8.1 for the\n    Craddock parcellation with 56 parcels (atlas index 6)\n  datasets:\n  - ebrains-3pmm-fpw\n  depends_on:\n  - table1-parcel-counts\n  expected:\n  - quantity: median SC degree shape, atlas 16\n    value: 1.1\n    tolerance: 0.11\n  - quantity: median SC degree shape, atlas 6\n    value: 8.1\n    tolerance: 0.81\n  criterion: Shape from the gamma fit to the nonzero SC degrees with loc fixed at 0, as in the code;\n    median over the 200 subjects. Reproduced when both values are within tolerance and atlases 16\n    and 6 have the lowest and highest medians of the 19.\n- id: fig2-sc-pl-shape-scale-opposing\n  statement: Across parcellations the scale parameter moves opposite to the shape parameter, both\n    for the SC degree distribution and for the PL closeness centrality distribution.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 2; Figure\n    2A-B, 2E-F\n  quote: Its scale parameters exhibited an opposing trend with respect to the variation of the\n    parcellation when compared with the shape parameters ... This opposing trend was also observed\n    for the shape parameter and scale parameters describing the closeness centrality distribution of\n    the empirical PL matrix\n  datasets:\n  - ebrains-3pmm-fpw\n  depends_on:\n  - table1-parcel-counts\n  criterion: The paper gives no test. Over the 19 parcellations, the Pearson correlation of the\n    median shape with the median scale (medians over subjects). Fixed here as a standard choice,\n    reproduced when the correlation is negative for both SC degree and PL closeness centrality;\n    shown also with Spearman correlation.\n- id: fig2cd-sc-modularity-clustering-granularity\n  statement: The modularity of the empirical SC increases with the number of parcels while its\n    clustering coefficient decreases.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 2; Figure\n    2C-D\n  quote: The modularities derived from the empirical SC matrix showed an increasing trend when the\n    number of parcels grew ( Figure 2C ). On the other hand, the clustering coefficients showed an\n    opposing trend\n  datasets:\n  - ebrains-3pmm-fpw\n  depends_on:\n  - table1-parcel-counts\n  criterion: Median over subjects per parcellation. Reproduced when, across the 19 parcellations,\n    the median SC modularity correlates positively and the median SC clustering coefficient\n    negatively with N (the Pearson correlation with 1/N, as in Figures 4 and 7A, has the opposite\n    signs). Figure 7A reports both as significant with 1/N; see fig7a-granularity-correlations.\n- id: fig2gh-pl-efficiency-pathlength-opposing\n  statement: The global efficiency and the characteristic path length of the PL matrix vary in\n    opposite directions across parcellations, and neither these nor the SC degree distribution\n    parameters depend simply on granularity.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraphs 2 and 3;\n    Figure 2A-B, 2E-H\n  quote: Simple dependencies on the granularity were found neither for the parameters of the degree\n    distribution ( Figure 2A – B ) nor for the graph-theoretical metrics derived from the empirical PL\n    matrix ( Figure 2E – H ) ... the global efficiency and characteristic path length of the PL\n    matrix also exhibited opposing trends\n  datasets:\n  - ebrains-3pmm-fpw\n  depends_on:\n  - table1-parcel-counts\n  criterion: Medians over subjects per parcellation. Reproduced when the Pearson correlation across\n    the 19 parcellations of median PL global efficiency with median PL characteristic path length is\n    negative, and none of SC degree shape, SC degree scale, PL closeness shape, PL closeness scale,\n    PL global efficiency and PL characteristic path length correlates with 1/N significantly at the\n    Bonferroni level of Figure 7A (two-sided p < 0.05/136, 17 degrees of freedom, as in\n    maxima_measure_correlations).\n- id: fig3-fc-granularity\n  statement: For the empirical FC, the degree scale parameter, the modularity and the clustering\n    coefficient depend mostly on granularity, with modularity and clustering in opposite\n    directions, while the characteristic path length shows no general trend.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 4; Figure\n    3B-E\n  quote: The scale parameter, on the other hand, seemed to mostly depend on the granularity (number\n    of brain regions) of the parcellations ( Figure 3B ). Just as with the SC matrix, the modularity\n    and the clustering coefficient of the FC matrix exhibited opposing trends, and again appeared to\n    mostly depend on the granularity ( Figure 3C – D ). The characteristic path length calculated\n    from the empirical FC did not exhibit such a general trend\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Medians over the 800 subject-session values per parcellation. Reproduced when FC degree\n    scale, FC modularity and FC clustering each correlate with 1/N at the Bonferroni level of Figure\n    7A (two-sided p < 0.05/136, 17 degrees of freedom), modularity and clustering with opposite\n    signs, and FC characteristic path length does not.\n- id: fig3a-fc-shape-atlases-5-11\n  statement: The FC degree shape parameter varies across parcellations much as for SC, with notably\n    larger values for Craddock 38 (5) and Schaefer 100 (11).\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 4; Figure 3A\n  quote: though using the Craddock parcellation with 38 parcels (atlas index 5) and the Schaefer\n    parcellation with 100 parcels (atlas index 11) did result in some notably larger values for this\n    statistic\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Medians over the 800 subject-session values. Reproduced when atlases 5 and 11 have the\n    two largest median FC degree shapes of the 19; partially reproduced when they are both among the\n    largest four. The comparison with SC (\"similar variations\") is reported as the Pearson\n    correlation of SC and FC median shapes across parcellations, not judged.\n- id: fig4-granularity-inverse-better\n  statement: Modelling the granularity effect as linear in the number of parcels does not explain\n    more variance than the inverse relationship, and for many measures explains less.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 5; Figure 4\n  quote: 'A linear treatment of the granularity effect did not lead to higher explained variances,\n    and for many measures it even resulted in lower coefficients of determination.'\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: For the 14 empirical measures of Figure 4A-N (medians over subjects, or subject-session\n    pairs for FC measures), the R2 of a least squares line on 1/N against that on N. \"Many\" is not\n    defined; fixed here as at least half. Reproduced when the R2 on N exceeds that on 1/N for few\n    measures (at most 3 of 14, a margin fixed here) and is lower for at least 7 of 14.\n- id: fig4-granularity-residuals\n  statement: After regressing out granularity, the modularity and clustering residuals vary less\n    across parcellations than the raw values, while the other measures keep differences of the same\n    magnitude.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 6; Figures\n    S3 to S5\n  quote: As expected, the residuals of the modularities and clustering coefficients exhibited\n    differences between brain atlases that had a lower scale than the raw data ... The other\n    residuals still exhibited differences across parcellations of the same magnitude\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Residuals of y = a/N + b fitted to the 19 medians, as in the code. Ratio of the\n    standard deviation of the residuals to that of the raw medians, per measure. The paper gives no\n    threshold; fixed here, reproduced when the ratio is below 0.5 for SC and FC modularity and\n    clustering and above 0.7 for at least 7 of the other 10 measures. The ratios are reported.\n- id: fig5-subject-correlations-across-parcellations\n  statement: Across subjects, the correlation of a metric between pairs of parcellations is highest\n    for PL global efficiency and characteristic path length, FC modularity, clustering and path\n    length and rho_SC,FC, and lower for the degree and closeness distribution parameters and SC\n    modularity and clustering.\n  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 7; Figure 5\n  quote: We found that these correlations were highest for the global efficiency and characteristic\n    path length of the empirical PL matrix ( Figure 5D ), for the modularity, clustering coefficient,\n    and characteristic path length of the empirical FC matrices ( Figure 5F , G ), and for the\n    correlation between empirical SC and FC ( Figure 5G ). Such correspondences were generally lower\n    for the parameters of the degree and closeness centrality distributions\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Per metric, the Pearson correlation across subjects between each pair of the 19\n    parcellations (Methods, Analysis of interparcellation variations), summarized by the median of\n    the 171 pair correlations. The vectors for FC metrics and rho_SC,FC are open; readings (a) 800\n    subject-session values, (b) the 200 subject means over sessions. Reproduced when, under either\n    reading, every metric of the high group (PL efficiency, PL path length, FC modularity, FC\n    clustering, FC path length, rho_SC,FC) has a higher median than every metric of the low group\n    (SC degree shape and scale, PL closeness shape and scale, FC degree shape and scale, SC\n    modularity, SC clustering); partially reproduced when the mean of the high group exceeds that of\n    the low group.\n- id: fig5ef-craddock38-lower\n  statement: For the empirical FC, the Craddock 38 parcellation (5) stands out with lower\n    across-subject correlations with the other parcellations.\n  source: Results, Parcellation-Induced Heterogeneity of Modeling Results, paragraph 4; Figure 5E-F\n  quote: For the empirical FC matrices, the Craddock atlas with 38 parcels could however be\n    distinguished in this respect ( Figure 5E – F , atlas index 5)\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig5-subject-correlations-across-parcellations\n  criterion: As in fig5-subject-correlations-across-parcellations. For each of FC degree shape, FC\n    degree scale, FC modularity and FC clustering, the mean correlation of atlas 5 with the other\n    18. Reproduced when atlas 5 has the lowest mean of the 19 for at least three of the four metrics.\n- id: fig6a-gof-heterogeneity-top-atlases\n  statement: The goodness-of-fit varies strongly across parcellations, and MIST 31, Desikan-Killiany,\n    von Economo-Koskinas and AAL give the highest fits for both models.\n  source: Results, Parcellation-Induced Heterogeneity of Modeling Results, paragraph 1; Figure 6A\n  quote: Here, the MIST parcellation with 31 parcels, the Desikan-Killiany atlas, the von\n    Economo-Koskinas atlas, and the AAL atlas yielded the highest goodness-of-fits independently of\n    the model type ( Figure 6A , atlas indices 1, 16, 17, and 18, respectively)\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: Goodness-of-fit per subject and session FC is the maximum over the 64 x 48 grid of the\n    Pearson correlation of simulated and empirical FC upper triangles, with the grids, durations and\n    steps of the Methods (Implementation, simulation, and parameter variation) and Table 2, run with\n    the paper's code. Median per parcellation and model, over 800 subject-session values (Figure 7\n    code) or over 1000 values including the concatenated FC (Figure 6 code). The text names the\n    atlases and gives indices that disagree with Table 1 (Desikan-Killiany is 15, von\n    Economo-Koskinas 16, AAL 17, Destrieux 18); readings (a) atlases 1, 15, 16, 17 by name, (b)\n    atlases 1, 16, 17, 18 by index. Reproduced when, under one reading, the four atlases are the four\n    highest medians for both models; partially reproduced when at least three of the four are in\n    the top four for both models.\n- id: fig6c-model-agreement\n  statement: Across parcellations, the median goodness-of-fit of the phase oscillator model\n    regressed on that of the neural mass model gives a coefficient of determination of 0.88.\n  source: Results, Parcellation-Induced Heterogeneity of Modeling Results, paragraph 2; Figure 6C\n  quote: This resulted in a regression with a coefficient of determination of 0.88 ( Figure 6C ),\n    suggesting a model-independent impact of a given brain parcellation on the (group-averaged)\n    goodness-of-fit\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  expected:\n  - quantity: R2 of phase against neural mass median goodness-of-fit across 19 parcellations\n    value: 0.88\n    tolerance: 0.088\n  criterion: Goodness-of-fit as in fig6a-gof-heterogeneity-top-atlases. R2 of the least squares\n    line over the 19 parcellations. The medians are taken over 1000 values per parcellation, as in\n    the Figure 6 code (maxima_correlations), or over the 800 session values; reproduced when R2 is\n    within tolerance under either.\n- id: fig4op-gof-granularity\n  statement: The median goodness-of-fit correlates only moderately with 1/N, much less for the phase\n    model than for the neural mass model, and after removing granularity the residuals vary as much\n    as the original data while the agreement between models increases.\n  source: Results, Parcellation-Induced Heterogeneity of Modeling Results, paragraph 2; Figure 4O-P,\n    Figures S5O-P and S6C\n  quote: The corresponding plots exhibited moderate correlations ( Figure 4O – P ), where the impact\n    of granularity on the fitting results for the phase model is much smaller than that for the\n    neural mass model ... In addition, the agreement between models was further enhanced\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6c-model-agreement\n  criterion: Medians as in fig6c-model-agreement. Reproduced when the R2 of median goodness-of-fit on\n    1/N is lower for the phase model than for the neural mass model, the neural mass R2 is below 0.7\n    (\"moderate\" is not defined; 0.7 is fixed here), and after removing a/N + b from both models'\n    medians the R2 between the two models' residuals exceeds 0.88 (or the value found in\n    fig6c-model-agreement). The ratio of residual to raw standard deviation is reported.\n- id: fig6b-subject-gof-correlations\n  statement: Subject goodness-of-fit patterns correlate relatively highly across many parcellation\n    pairs, within and across models, but less for the Schaefer and Harvard-Oxford atlases.\n  source: Results, Parcellation-Induced Heterogeneity of Modeling Results, paragraph 4; Figure 6B\n  quote: The results showed relatively high correspondence of the fitting patterns across individual\n    subjects for many of the parcellation combinations for the same as well as for different models\n    ... Nevertheless, we also observed generally lower correlations for the Schaefer and also the\n    Harvard-Oxford atlases, both within and across models ( Figure 6B , atlas indices 11–14)\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  criterion: The 38 x 38 Pearson correlation matrix of goodness-of-fit vectors across subjects for\n    every parcellation and model, as in maxima_correlations (vectors of 1000 values with the\n    concatenated FC, or 800 without; both shown). Reproduced when, for each model, the mean\n    correlation of each of atlases 11 to 14 with the other 37 vectors is below the median of\n    those means over the other 15 atlases, and the median off-diagonal correlation among the other\n    15 atlases is positive.\n- id: fig7a-granularity-correlations\n  statement: Across parcellations, 1/N correlates significantly with the median modularity and\n    clustering coefficient of both SC and FC, the FC degree scale parameter and rho_SC,FC.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraph 1; Figure 7A\n  quote: This in particular concerned the correlations of the inverted number of parcels with the\n    subject medians of the modularities and clustering coefficients of both the empirical SC and FC,\n    the scale parameters of the degree distributions of the empirical FC, and the correlations\n    between empirical SC and FC\n  statistics:\n  - test: Pearson correlation across parcellations, two-sided\n    p: 0.05\n    p_relation: <\n    corrected: Bonferroni\n    n: 19 parcellations\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - table1-parcel-counts\n  criterion: The 15 group medians of build_paper_dataset (1/N, 13 metrics, rho_SC,FC; SC and PL\n    medians over subjects with SC values repeated per session, FC over subject-session pairs). The\n    significance bound of maxima_measure_correlations is used, two-sided p < 0.05 Bonferroni\n    corrected over 136 pairs of 17 variables (with the two goodness-of-fit medians), 17 degrees of\n    freedom. Reproduced when all six correlations pass; partially reproduced for four or five.\n- id: fig7a-metric-gof-correlations\n  statement: The SC degree scale parameter and rho_SC,FC correlate significantly with the median\n    goodness-of-fit of both models across parcellations, and FC modularity anticorrelates\n    significantly with the neural mass fit but not with the phase fit.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraph 1; Figure 7A\n  quote: Furthermore, the scale parameters of the degree distributions of the empirical SC and the\n    structure-function relationship between the empirical SC and FC exhibited significant\n    correlations with the fitting results for both models. Interestingly, the modularity of the\n    empirical FC significantly anticorrelated with fitting results for the neural mass model (i.e.,\n    smaller modularity implies better fitting), but not for the phase model\n  statistics:\n  - test: Pearson correlation across parcellations, two-sided\n    p: 0.05\n    p_relation: <\n    corrected: Bonferroni\n    n: 19 parcellations\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  - fig7a-granularity-correlations\n  criterion: As in fig7a-granularity-correlations, with the median goodness-of-fit over 800\n    subject-session values (build_paper_dataset). Reproduced when the four correlations of SC degree\n    scale and rho_SC,FC with both models pass the bound, FC modularity with the neural mass fit is\n    negative and passes, and FC modularity with the phase fit does not pass (judged on the paper's\n    bound as a claim of absence; its size is reported).\n- id: fig7d-pc1-variance\n  statement: The first principal component of the 15 z-scored group-level measures explains 48% of\n    their variance across parcellations, and the second a further 35%.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraphs 2 and 3; Figure 7D\n  quote: The first principal component (PC1) extracted from the group-averaged graph-theoretical\n    statistics was found to explain 48% of the variance in the data variables across parcellations\n    ... The second principal component (PC2) explained an additional 35% of the variance\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig7a-granularity-correlations\n  expected:\n  - quantity: variance explained by PC1\n    value: 48\n    tolerance: 4.8\n    unit: '%'\n  - quantity: additional variance explained by PC2\n    value: 35\n    tolerance: 3.5\n    unit: '%'\n  criterion: The 19 x 15 matrix of medians, z-scored per column with the population standard\n    deviation (numpy std, as in between_atlas_correlations), decomposed by numpy.linalg.svd; variance\n    fraction s_k^2 / sum s^2.\n- id: fig7c-pc1-explains-gof\n  statement: PC1 scores explain about 19% of the interparcellation variance of the median\n    goodness-of-fit for the phase oscillators and 49% for the neural mass model.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraph 2; Figure 7C\n  quote: We found that this PC explained about 19% and 49% of the interparcellation variance in the\n    goodness-of-fit for the phase oscillators and the neural mass models, respectively\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig7d-pc1-variance\n  - fig6a-gof-heterogeneity-top-atlases\n  expected:\n  - quantity: R2 of PC1 scores against median phase goodness-of-fit\n    value: 19\n    tolerance: 1.9\n    unit: '%'\n  - quantity: R2 of PC1 scores against median neural mass goodness-of-fit\n    value: 49\n    tolerance: 4.9\n    unit: '%'\n  criterion: Squared Pearson correlation of PC1 scores with the 19 median goodness-of-fit values\n    (800 subject-session values per parcellation), as in between_atlas_correlations. Reproduced when\n    both are within tolerance; partially reproduced when the neural mass value exceeds the phase\n    value but one is outside tolerance.\n- id: fig7e-two-pcs-explain-gof\n  statement: With PC1 and PC2 as regressors the explained variance of the median goodness-of-fit\n    rises to 77% for the phase oscillator and 81% for the neural mass model, and more PCs explain\n    more.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraph 3; Figure 7E\n  quote: This improved the association between the data variables and the goodness-of-fit to 77% and\n    81% of explained variance for the phase oscillator and neural mass model, respectively\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig7c-pc1-explains-gof\n  expected:\n  - quantity: R2 of two-PC regression, phase\n    value: 77\n    tolerance: 7.7\n    unit: '%'\n  - quantity: R2 of two-PC regression, neural mass\n    value: 81\n    tolerance: 8.1\n    unit: '%'\n  criterion: Least squares on the first k PC scores without intercept, R2 as the squared correlation\n    of fitted and observed medians, as in between_atlas_correlations. Reproduced when both two-PC\n    values are within tolerance and R2 does not decrease with k from 1 to 5.\n- id: figs7-granularity-removed-pc1\n  statement: After regressing granularity out of all quantities, PC1 alone gives about the same\n    association with the goodness-of-fit as two PCs did before, and the difference between models is\n    inverted and reduced.\n  source: Results, Interparcellation Variations of Empirical Connectomes and Modeling Results,\n    paragraph 3; Figure S7\n  quote: they demonstrate that after the removal of the granularity effect already the first\n    principal component sufficed to get approximately the same associations between the data\n    variables and the goodness-of-fit as observed in Figure 7 for two PCs. Also the difference\n    between models was inverted and reduced.\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig7e-two-pcs-explain-gof\n  criterion: As in between_atlas_correlations with regress_granularities, 1/N dropped and a/N + b\n    removed from the other 14 medians and both goodness-of-fit medians before z-scoring and SVD.\n    \"Approximately the same\" is not defined; fixed here as within 10 percentage points. Reproduced\n    when the PC1-only R2 is within 10 points of the two-PC values found in\n    fig7e-two-pcs-explain-gof for both models, and the phase R2 is at least the neural mass R2 with\n    a gap smaller than the gap before removal.\n- id: figs8-subject-rho-negative\n  statement: Within parcellations, individual metrics show no clear correlation with the subjects'\n    goodness-of-fit except rho_SC,FC, which correlates negatively with it for most parcellations.\n  source: Results, Interindividual Differences of Empirical Connectomes and Modeling Results,\n    paragraph 1; Figure S8\n  quote: found no clear correspondences except for the structure-function relationship ρ SC , FC\n    (Figure S8). It is interesting to observe here that ρ SC , FC correlated negatively with the\n    goodness-of-fit of the models to the empirical data for most of the considered parcellations\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  criterion: Per parcellation and model, the Pearson correlation over the 800 subject-session pairs\n    of each of the 14 metrics with goodness-of-fit. Reproduced when rho_SC,FC correlates negatively\n    for at least 10 of 19 parcellations in each model and has the largest median absolute\n    correlation of the 14 metrics in each model.\n- id: figs9a-subject-pc1-weak\n  statement: Within each parcellation, PC1 of the subjects' z-scored metrics explains less than 3% of\n    the between-subject variance of the goodness-of-fit.\n  source: Results, Interindividual Differences of Empirical Connectomes and Modeling Results,\n    paragraph 2; Figure S9A\n  quote: The obtained results showed that the amount of variance in the modeling results across\n    subjects explained by PC1 was low (<3%; see Figure S9A in the Supplementary Results )\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  criterion: Per parcellation, the 800 x 14 matrix (Methods, Detection of within-parcellation,\n    between-subject correlations; SC metrics repeated over sessions), z-scored, PC1 by SVD as in\n    within_atlas_supplemental, R2 of PC1 scores with goodness-of-fit. Reproduced when R2 is below 3%\n    for all 19 parcellations and both models, with the 10% tolerance (below 3.3%).\n- id: fig8a-multivariate-subject-regression\n  statement: Multivariate regression of subject goodness-of-fit on the z-scored metrics explains a\n    variable amount of variance, highest for von Economo-Koskinas, AAL and Brainnetome but below 40%,\n    practically none for Schaefer and Harvard-Oxford, and in most cases more for the phase model.\n  source: Results, Interindividual Differences of Empirical Connectomes and Modeling Results,\n    paragraph 3; Figure 8A\n  quote: The strongest influences of the empirical connectomes on the interindividual variations in\n    the goodness-of-fit were observed for the von Economo-Koskinas, AAL, and Brainnetome atlases\n    (indices 16, 17, and 19 in Figure 8A , respectively), which however still did not exceed 40% of\n    explained variance\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  criterion: Per parcellation and model, OLS of z-scored goodness-of-fit on the 14 z-scored metrics\n    over 800 subject-session pairs without intercept, R2 as the squared correlation of fitted and\n    observed values, as in within_atlas_correlations. \"Practically none\" is not defined; fixed here\n    as R2 below 5%. Reproduced when the maximum R2 over parcellations and models is below 40%\n    (with tolerance, 44%), the three highest R2 per model include at least two of atlases 16, 17 and\n    19, atlases 11 to 14 have R2 below 5% in both models, and the phase R2 exceeds the neural mass R2\n    for at least 10 of 19 parcellations. Partially reproduced when the bound and two of the three\n    other parts hold.\n- id: fig8d-coefficients-inconsistent\n  statement: The regression coefficients of the subject-level regressions are little consistent\n    between parcellations and between models.\n  source: Results, Interindividual Differences of Empirical Connectomes and Modeling Results,\n    paragraph 3; Figure 8B-D\n  quote: We observed low consistency between parcellations and between models regarding the\n    regression coefficients assigned to the corresponding data variable by this multivariate\n    regression analysis\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig8a-multivariate-subject-regression\n  criterion: The 38 x 38 Pearson correlation matrix of the 14-coefficient vectors from\n    fig8a-multivariate-subject-regression, as in within_atlas_correlations. \"Low consistency\" is not\n    defined; fixed here, reproduced when the median off-diagonal correlation is below 0.5 and the\n    median correlation between the two models for the same parcellation is below 0.5.\n- id: fig9-simulated-empirical-fc-group\n  statement: Across parcellations the median network properties of the best-fit simulated FC relate\n    to those of the empirical FC, except the characteristic path length, which has low R2 for both\n    models; the FC degree scale is explained better with the phase model, and modularity and path\n    length better with the neural mass model.\n  source: Results, Network Properties of Simulated Functional Connectomes, paragraph 2; Figure 9\n  quote: only the characteristic path length exhibited low coefficients of determinations for both\n    models ( Figure 9E – H , M – P ) ... More variance in the scale parameters of the degree\n    distributions of the simulated FC across parcellations could be explained by that of the\n    empirical FC when the phase oscillators rather than the neural mass models were used ... The\n    opposite is true for the modularity and characteristic path length\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig6a-gof-heterogeneity-top-atlases\n  criterion: The simulated FC at the grid maximum per subject and session (ExtractMaxSimFCs.py),\n    analysed like the empirical FC; medians over 800 values per parcellation; R2 of the least\n    squares line of simulated on empirical medians across the 19 parcellations for degree shape,\n    degree scale, modularity and characteristic path length. \"Low\" is not defined; fixed here as R2\n    below 0.3. Reproduced when path length R2 is below 0.3 for both models, shape, scale and\n    modularity have R2 of at least 0.3 for at least one model, scale R2 is higher for phase than\n    for neural mass, and modularity and path length R2 are higher for neural mass.\n- id: fig10-simulated-empirical-fc-subjects\n  statement: Within parcellations, across subjects, the simulated FC corresponds best to the\n    empirical FC in modularity and characteristic path length, no model is generally better, and\n    the models can differ by around 20% of explained variance for a parcellation.\n  source: Results, Network Properties of Simulated Functional Connectomes, paragraph 3; Figure 10\n  quote: revealed that the highest correspondences between the network properties of the empirical\n    and simulated FC could be found for the modularity and characteristic path length ( Figure 10G\n    – H ). No general patterns could be found as to which model led to higher explained variances\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  depends_on:\n  - fig9-simulated-empirical-fc-group\n  expected:\n  - quantity: largest difference in R2 between models for one parcellation and metric\n    value: 20\n    tolerance: 2\n    unit: percentage points\n  criterion: Per parcellation, model and metric, R2 of simulated on empirical values over 800\n    subject-session pairs. Reproduced when the median R2 over parcellations and models of modularity\n    and of path length both exceed those of degree shape and scale, the phase R2 exceeds the\n    neural mass R2 in between 25% and 75% of the 76 parcellation and metric cases (a band fixed here\n    for \"no general pattern\"), and the largest model difference is within tolerance of 20 points.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/{quantity: parcels, atlas /{quantity: parcels in atlas /; s/p_relation: <$/p_relation: "<"/' claims/domhof-2021.yaml && python tools/claims_check.py claims/domhof-2021.yaml paper/10.1162-netn_a_00202.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. One quote contains the word "rather", which the instructions forbid, so I'll cut it out of that quote.

**Agent calls Bash**

```bash
grep -n "rather\|—" claims/domhof-2021.yaml
```

```
631:    empirical FC when the phase oscillators rather than the neural mass models were used ... The
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/domhof-2021.yaml",
 "old_string": "    empirical FC when the phase oscillators rather than the neural mass models were used ... The",
 "new_string": "    empirical FC when the phase oscillators ... The"
}
```

```
The file claims/domhof-2021.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/domhof-2021.yaml paper/10.1162-netn_a_00202.txt; grep -c "rather" claims/domhof-2021.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/domhof-2021.yaml`. The quote checker reports 28 claims, 28 quotes, 2 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Main text:** the version of record, open-access JATS from Europe PMC (PMC8567834), with the Methods, figure legends and Tables 1 and 2.
- **Supplements:** all three, extracted from their PDFs: s001 (Data Sheet), s002 (Supplementary Method) and s003 (Supplementary Results, Figures S1 to S10).
- **Code:** the paper's repository, `jugit.fz-juelich.de/inm7/public/parcellation-modelling`, at commit 92db808. Where the Methods are silent, the code settled the metric definitions, the removal of matrix diagonals, how the medians are taken, the PCA and regression, and the significance bound for Figure 7A. The header comment lists each of these.

**Claims**
- **Counts:** 28 in total: 27 findings and 1 link (the parcel counts of Table 1). Every claim has a quote.
- **Statistics:** recorded on 2 claims, both from Figure 7A (two-sided p < 0.05, Bonferroni corrected). The paper reports no other tests.
- **Expected values:** on 8 claims: the parcel counts; the SC degree shape range of 1.1 to 8.1; R² = 0.88 between the two models; principal component variance of 48% and 35%; variance explained of 19% and 49% with one component and 77% and 81% with two; and the model difference of about 20%.
- **Criteria:** all 28 claims have one.
- **Datasets:** SC and PL claims rest on `ebrains-3pmm-fpw` only. FC and model claims list both datasets.

**Details the paper leaves open, and the readings named**
- **Empirical FC source:** the deposited FC matrices, or FC recomputed from the BOLD signals in F9DP-WCQ.
- **Median for the goodness-of-fit:** over 800 subject-session values (the Figure 7 code), or over 1000 values that include the concatenated FC (the Figure 6 code).
- **Top atlases in Figure 6A:** the names and the indices in the text disagree with Table 1. One reading takes atlases 1, 15, 16 and 17 by name; the other takes 1, 16, 17 and 18 by index.
- **Figure 5 vectors for FC metrics:** 800 subject-session values, or 200 per-subject means.
- **Gamma against Gaussian fit:** fitted on the subjects pooled (as the Data Sheet does) or per subject. The Gaussian fit is not in the code, so scipy's `norm.fit` is a standard choice.
- **Undefined words:** "moderate", "many", "low", "practically none", "approximately the same" and "no general pattern" have no number in the paper. I fixed thresholds for them and marked each one as fixed by me, not by the paper.
- **Random elements:** the Louvain node order and the model noise seed. The code's settings are used (seed 1).

**Missing from the paper or the data**
- **Values shown only in figures:** the R² values of Figures 4, 9 and 10 and the bars of Figure 8A could not be read. There is no main-text PDF, and the supplement PDFs contain only figure legends. Those claims carry the text's statements and criteria, without numbers.
- **Simulation outputs:** the simulated FCs and goodness-of-fit values are in neither dataset. The code's ReadMe says they are "on request". Every model claim needs the simulations rerun with the paper's code: 19 parcellations × 200 subjects × 4 sessions × 2 models, each a grid of 3072 points.
- **Dataset versions:** 3PMM-FPW is v1.2, while the paper cites v1 (doi:10.25493/81EV-ZVT), so the files may differ in detail. Both datasets also hold a twentieth parcellation that the paper does not use.

## End of run

31 turns, 4 minutes, $2.29 at API prices, result: success.
