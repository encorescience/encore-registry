# jelsma-2025 · claims · run 52627771704

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls tools docs
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.ynirp.2025.100274.txt",
 "limit": 240
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.ynirp.2025.100274.txt",
 "offset": 241
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -oq "$OLDPWD/paper/10.1016-j.ynirp.2025.100274.supp-mmc1.docx" && ls -R word | head -40; python3 -I -c "
import re
s=open('word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:p>','\n',s);s=re.sub(r'</w:tc>',' | ',s)
print(re.sub(r'<[^>]+>','',s))"; cd - ; cat papers/datasets/jelsma-2025.yaml; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI.git code; cd code && git log -3 --format='%H %ad %s' && git ls-files | head -150; find . -name '*.m' -o -name '*.R' -o -name '*.Rmd' -o -name '*.md' -o -name '*.sh'| grep -v .git/ | xargs wc -l
```

```
a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 Mon Jun 30 14:51:34 2025 +0200 Update README.md
0f18aeea78c271bcda083edd3de382f3b3a4ead3 Thu Sep 5 15:59:54 2024 +0200 Merge pull request #7 from dvanblooijs/main
20e62e16683091e21b9cf8b820e2362bacdf9113 Thu Sep 5 15:58:35 2024 +0200  checked pull request and made some minor changes
.gitignore
LICENSE
R/STReEF04_Rmodel.R
README.md
matlab/STReEF_personalDataPath_example.m
matlab/STReEF_setLocalDataPath.m
matlab/external/peakfinder.m
matlab/functions/calculate_topology.m
matlab/functions/construct_connectivity.m
matlab/functions/detect_n1peak_ECoG_ccep.m
matlab/functions/detect_n1peak_sEEG_ccep.m
matlab/functions/intermodal_similarity.m
matlab/functions/jaccard.m
matlab/functions/load_ECoGdata.m
matlab/functions/load_derivatives_data.m
matlab/functions/plot_ccep.m
matlab/functions/preprocess_ECoG.m
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; file $TMPDIR/supp/word/media/*
```

```
/tmp/claude-1001
/tmp/claude-1001/supp/word/media/image1.png: PNG image data, 1335 x 1887, 8-bit/color RGBA, non-interlaced
/tmp/claude-1001/supp/word/media/image2.png: PNG image data, 1354 x 1915, 8-bit/color RGBA, non-interlaced
/tmp/claude-1001/supp/word/media/image3.png: PNG image data, 1375 x 1962, 8-bit/color RGBA, non-interlaced
/tmp/claude-1001/supp/word/media/image4.png: PNG image data, 1354 x 1915, 8-bit/color RGBA, non-interlaced
/tmp/claude-1001/supp/word/media/image5.png: PNG image data, 1375 x 1949, 8-bit/color RGBA, non-interlaced
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -200; cat docs/agents/*claims*.md | head -80; grep -n -i -A12 openneuro docs/archives.md | head -60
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
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 200,400p "$OLDPWD/schemas/claims.schema.json"; cat README.md R/STReEF04_Rmodel.R matlab/scripts/STReEF01_preprocessCCEP.m matlab/scripts/STReEF02_postprocessEC.m matlab/scripts/STReEF03_paramModel.m
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/59220a3d-e5a3-497c-96b7-c1050d742ef3/tool-results/bk3a6jdkz.txt

Preview (first 2KB):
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
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/matlab; for f in calculate_topology construct_connectivity intermodal_similarity jaccard ratio_SC_EC load_derivatives_data load_ECoGdata selectPatients rerefCCEPdata preprocess_ECoG; do echo "=== $f"; cat functions/$f.m; done
```

```
=== calculate_topology
function dataBase = calculate_topology(dataBase)

% INPUT:
% SC_matrix = network modality one
% EC_matrix = network modality two
% elec_info = information about the electrodes (tb_electrodes in BIDS)
% containing channel names and soz information
% elec_include = included electrodes

% OUTPUT:
%

% calculate degree, betweenness centrality, node proximity, and volume of electrode areas (VEA) from the effective and structural networks

for nSubj = 1:size(dataBase,2)

    ch = dataBase(nSubj).ch_select;
    SC_matrix = dataBase(nSubj).SC_matrix;
    EC_matrix = dataBase(nSubj).EC_matrix;
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/matlab; cat functions/detect_n1peak_ECoG_ccep.m; echo =======; diff functions/detect_n1peak_ECoG_ccep.m functions/detect_n1peak_sEEG_ccep.m; echo; cat functions/visualRating_ccep.m STReEF_setLocalDataPath.m STReEF_personalDataPath_example.m
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/59220a3d-e5a3-497c-96b7-c1050d742ef3/tool-results/bqwoffmxw.txt

Preview (first 2KB):
function [dataBase] = detect_n1peak_ECoG_ccep(dataBase, cfg)

% Function for detecting the the N1 peaks of CCEPs

% INPUTS:
% - database
%   Structure with metadata and averaged epoched data split into 
%   [channels x stimulations x time].
% - amplitude_thresh
%   Threshold factor that needs to be exceeded to detect a peak as
%   significant peak. This factor is multiplied by the minimal 
%   pre-stimulation standard deviation of 50 uV. 
%       * A standard deviation of 50uV, amplitude_thresh of 3.4 are 
%       recommended for a conservative algorithm
%       * A standard deviation of 50uV, amplitude_thresh of 2.6 are 
%       recommended for a more sensitive algorithm.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/matlab; cat functions/visual_topology.m scripts/STReEF05_Figure2.m scripts/STReEF05_Figure4.m scripts/STReEF06_FigureS1.m scripts/STReEF06_FigureS3.m; sed -n 60,140p scripts/STReEF06_FigureS4.m; sed -n 60,140p scripts/STReEF06_FigureS5.m; sed -n 1,100p scripts/STReEF05_Figure3.m; sed -n 1,106p scripts/STReEF05_Figure5.m
```

```
function T = visual_topology(vector_v1, vector_v2, soz, count)
% INPUT:
% vector_v1 = topology vector modality 1
% vector_v2 = topology vector modality 2
% soz = topology vector soz channels
% count = location in the figure/subject

% OUTPUT:
% T: figure with 1 subplots per patient
% black dots: the value of the topology measure outside the soz
% red dots: the value of the topology measure inside the soz
% orange line: the linear fit trough the data points
% 
% Visualize the correlation between a topology measure from structural and effective networks
marker = '.'; 

set(gcf,'renderer','Painters')
T = figure(1);
T.WindowState = 'maximized';
 
[... 923 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; cat README.md R/STReEF04_Rmodel.R; sed -n 40,194p matlab/scripts/STReEF01_preprocessCCEP.m
```

```
# umcuEpi_CCEP_DTI
This repository contains scripts to process CCEP and DTI data and compare both connectivities.

These codes were used to analyze the data (https://openneuro.org/datasets/ds005448) and generate all figures of this manuscript: S.B. Jelsma, M. Zijlmans, I.B. Heijink, F.W.A. Hoefnagels, M. Raemaekers, W.M. Otte, N.E.C. van Klink, D. van Blooijs,
Structural and effective brain connectivity in focal epilepsy, NeuroImage: Reports 2025 https://doi.org/10.1016/j.ynirp.2025.100274. (https://www.sciencedirect.com/science/article/pii/S266695602500042X)
#STReEF05_Rmodel
# This R code is developed for the manuscript 'Structural and
# Effective brain connectivity in focal epilepsy' by Jelsma et al. 

# author: Susanne Jelsma
# date: October 2021

# calculate the jaccard index, construct a linear multilevel model
-----------------------------------------------------------------------
 # SECTION 1 : calculate the jaccard index
-----------------------------------------------------------------------
  # install packages (only needed if you run this file for the first time)
  if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
BiocManager::install()
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 40,204p matlab/scripts/STReEF02_postprocessEC.m;  sed -n 40,116p matlab/scripts/STReEF03_paramModel.m; cat matlab/functions/visualRating_ccep.m
```

```
% housekeeping
clear sub_label

%% detected and visual checked CCEP data and BIDS electrodes information (electrodes.tsv and channels.tsv)

dataBase = load_derivatives_data(myDataPath,cfg);

disp('Data with detected and visually checked CCEP-N1s loaded')

%% merge runs

for nSubj = 1:size(dataBase,2)

    dataBase(nSubj).ccep.ch = dataBase(nSubj).metadata(1).ccep.ch;
    dataBase(nSubj).ccep.cc_stimsets = dataBase(nSubj).metadata(1).ccep.cc_stimsets;
    dataBase(nSubj).ccep.cc_stimchans = dataBase(nSubj).metadata(1).ccep.cc_stimchans;

    dataBase(nSubj).ccep.epoch_length = dataBase(nSubj).metadata(1).ccep.epoch_length;
    dataBase(nSubj).ccep.epoch_prestim = dataBase(nSubj).metadata(1).ccep.epoch_prestim;
    dataBase(nSubj).ccep.dir = dataBase(nSubj).metadata(1).ccep.dir;
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 40,207p matlab/functions/detect_n1peak_ECoG_ccep.m
```

```
% - While algorithm of van Blooijs detects both positive as negative peaks,
%   this algorithm only selects negative peaks
% - After validation the algorithm of van Blooijs used 125uV as amplitude threshold
%   and 100ms as n1 peak range, this algorithm performs best with 140 uV
%   and 80 ms. A reason for this possibly is the other ages of patients which are
%   used during validation. The first validation is done in only younger
%   (9yrs - 12 yrs.) patients, while later validation is also done in older
%   patients. Age seems to effect the characteristics of CCEPs and
%   therefore also the detection. 

% This version of the algorithm is validated in three patients 
% (age 9, 21 and 50) by S Jelsma. Validation done by comparing the 
% performance of the code and visual assesment. Algorithm optimized by 
% setting different parameters and comparing their performances. 

% FIXED PARAMETERS (that are validated by both van Blooijs & van der Aar):
% - sel = 20, which is how many samples around peak not considered as another peak
% - minSD = 50, minimum standard deviation (in uV) of prestimulus baseline

% original author: Dorien van Blooijs, UMC Utrecht, January 2018
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 40,209p matlab/functions/detect_n1peak_sEEG_ccep.m; cat matlab/STReEF_setLocalDataPath.m; sed -n 200,330p schemas/claims.schema.json
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
}
```

Result: no output.

```
% comparing their performances.(see master's thesis Susanne Jelsma
% 'Structural and effective brain networks in focal epilepsy')

% For sEEG, the following 
% parameters are advised (sensitivity of 81%, specificity of 93%):

% - amplitude threshold of 3.5*SD with a min of 56 uV (minSD * threshold = 16 uV * 3.5)
%   recommended
% - N1 peak range of (10 to) 100 ms is recommended
% - sel = 0, which is how many samples around peak not considered as another peak
% - minSD = 16, minimum standard deviation (in uV) of prestimulus baseline

% original author: Dorien van Blooijs, UMC Utrecht, January 2018
% modified by: Jaap van der Aar, Dora Hermes, Dorien van Blooijs, Giulio
% Castegnaro, UMC Utrecht, 2019
% Susanne Jelsma UMC Utrecht, 2024

%%
amplitude_thresh = cfg.amplitude_thresh;
n1_peak_range = cfg.n1_peak_range;
[... 341 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 60,200p tools/claims_check.py; grep -ln "docx" claims/*.yaml | head; grep -n "docx" -r tools/*.py tools/*.sh .github/workflows/papers.yml | head -20; cat /tmp/claude-1001/code/matlab/functions/visual_VEA.m | tail -20; grep -n "Type\|~\|corr" /tmp/claude-1001/code/matlab/functions/visual_topology_predictor.m
python3 - <<'E'
import numpy as np
from scipy import stats
s=np.array([37/104,4/71,4/61,15/67,11/58,14/44,4/47,9/50,21/68,11/47,4/58])
for a in (s,np.r_[s,0,0]):
  print(len(a),np.median(a),np.percentile(a,[25,75]),np.percentile(a,[25,75],method='hazen'))
print(sum([104,71,61,67,58,44,47,50,101,68,47,58,81]))
print(2*stats.t.sf(3.47,852),2*stats.t.sf(2.79,852),stats.t.ppf(.05,670))
E
```

```
Exit code 1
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
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds005448\"){name latestSnapshot{tag description{Name DatasetDOI Authors ReferencesAndLinks}}}}"}' | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/jelsma-2025.yaml <<'E'
# Claims for Jelsma et al. (2025), "Structural and effective brain connectivity in focal epilepsy",
# NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC12489785, open access JATS flattened to
# text), with its Methods, and the supplement (Multimedia component 1, a Word file: its text,
# legends and the images of Figures S1 to S5). The main figures were not supplied and no PDF was
# there, so main figures were read from their legends only: the per-patient Jaccard indices and
# ratios of Figure 4, the per-patient coefficients of Figure 6 and the t-values of the elimination
# steps in Figure 7A are not recorded here. The per-patient values quoted from Figures S1, S2, S4
# and S5 were read from the supplement's images.
#
# Code read: https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
# a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 ("the code" below). It holds the MATLAB detection of
# CCEPs (STReEF01), the building of the effective networks (STReEF02), the table for the model
# (STReEF03), the R script for the Jaccard test and the multilevel models (STReEF04) and the figure
# scripts (STReEF05, STReEF06). It does not hold the diffusion processing or the tractography. It
# reads its networks from a derivatives folder: per patient, <sub>_ses-1_Structural_Connectivity.mat
# (SC_matrix, VEA), <sub>_ses-1_Effective_Connectivity.mat (EC_matrix, ch_select, soz_select,
# x_select, y_select, z_select, modality) and <run>_N1sChecked.mat, and input_LMM_model.csv
# (subj, SCD, ECD, NP, SOZ, VEA). Whether the dataset holds these is for the author to find. This
# reader saw only the dataset's title on the archive ("STReEF").
#
# Data the paper used. 13 people with drug-resistant focal epilepsy (UMC Utrecht, RESPect database,
# 2018 to 2021), named STREEF01 to STREEF13 in the code, with a diffusion-weighted MRI (62
# directions, b = 1600, 2 mm), T1-weighted MRI, a CT after implantation, and intracranial EEG at
# 2048 Hz with single pulse electrical stimulation (SPES) of adjacent contact pairs (ten monophasic
# 1 ms pulses at 0.2 Hz; 8 or 4 mA for ECoG, 2 or 1 mA for sEEG). Table 1, as included electrodes
# (all electrodes), electrodes in the seizure onset zone (SOZ):
#   ECoG  1  104 (112) 37 | 2 71 (72) 4 | 3 61 (64) 4 | 4 67 (80) 15 | 5 58 (64) 11
#   sEEG  6  44 (67) 14 | 7 47 (88) 4 | 8 50 (78) 9 | 9 101 (121) SOZ not determined |
#         10 68 (90) 21 | 11 47 (89) 11 | 12 58 (103) 4 | 13 81 (142) SOZ not determined
# The included electrodes sum to 857, which agrees with the 852 degrees of freedom of the final
# model (857 nodes less five parameters).
#
# "The paper's networks", used by every criterion below, are one binary structural and one binary
# effective matrix per patient over the included electrodes.
# - Nodes. Electrodes not in the grey matter or with noisy signals are excluded (Methods, iEEG
#   recording and SPES). In the code (STReEF02), sEEG contacts marked screw, csf, or white matter
#   and not grey matter are excluded, ECoG contacts marked silicon are excluded, and so is any
#   contact with status bad in any run.
# - Structural (Methods, Structural connectivity). Each contact's area is the closest grey-white
#   boundary voxels, at most 64 (64 mm3), a shared voxel going to the nearest contact. Streamlines
#   come from anatomically constrained iFOD2 tractography in MRtrix3 (6000 seeds per voxel, FOD
#   threshold 0.15, maximal angle 70 degrees, length 4 to 400 mm; Dhollander response, two-tissue
#   MSMT-CSD). Two areas are connected when streamlines divided by the volume of the two areas
#   exceed 0.1. The code has no script for this and loads SC_matrix.
# - Effective (Methods, Effective connectivity). Epochs of -2 to 2 s, re-referenced to the median
#   of the 10% of signals with the lowest variance, averaged over the ten pulses, baseline median
#   subtracted. A CCEP is a peak 9 to 100 ms after the pulse, negative and above 2.6 baseline SD in
#   ECoG, of either sign and above 3.5 baseline SD in sEEG. Both contacts of the stimulated pair are
#   connected to each contact with a CCEP, and the matrix is made symmetric.
# - Where the Methods are silent, the code settles these: a floor on the baseline SD (50 uV in ECoG,
#   16 uV in sEEG), a baseline of -2 to -0.1 s, and a visual check in which a rater kept or rejected
#   every detected CCEP (visualRating_ccep.m). The networks were built from the checked CCEPs (the
#   variable "checked"). The Methods name only the automatic detector. The checked CCEPs are
#   therefore the paper's data, and networks from the detector alone are a variant.
# - A network rebuilt from the raw recordings or images is a check or a variant when the paper's own
#   matrices are at hand. If they are not, it is the author's to say how the rebuilt one differs.
#
# FDR correction. The Methods name the Benjamini-Hochberg procedure at 0.05 over the 13 patients.
# The code's figure scripts compare each p-value with its own rank / 13 x 0.05, without the
# step-up rule (a p-value above its line is dropped even when a larger one passes). The Methods are
# followed and the code's rule is a variant.
#
# Quartiles. The paper does not say how it computed them. With 13 patients the quantile definitions
# of MATLAB (prctile) and R (type 7) differ slightly. Both programs were used, so both are readings.
#
# Partial outcomes. The paper sets no rule for a count that comes out near its own. Where a claim is
# a count of patients, the criterion says what is taken as partial; that is a rule for judging, not
# a method of the paper.
schema_version: 2
paper: doi:10.1016/j.ynirp.2025.100274
claims:
- id: network-density
  statement: The structural networks are less dense than the effective networks (0.20 against
    0.23).
  source: Discussion, Strengths and limitations, paragraph 3 (last sentence); the same densities are
    given in Discussion, paragraph 3
  quote: the density of the structural connectivity was lower than the density of the effective
    connectivity (0.20 vs 0.23)
  expected:
  - quantity: density of the structural networks over the 13 patients
    value: 0.20
    tolerance: 0.02
  - quantity: density of the effective networks over the 13 patients
    value: 0.23
    tolerance: 0.023
  criterion: On the paper's networks (defined in the opening comment from the Methods and the code),
    the density is the sum of the binary matrix divided by N(N - 1), with N the number of included
    electrodes (Methods, equation 1.3). The paper does not say how the 13 densities are summarised.
    The readings are (a) the median over patients, as the paper summarises the Jaccard index and as
    the values it compares with from Parker et al. are given beside medians, and (b) the mean over
    patients. Reproduced when, under one reading, both values are within tolerance and the
    structural one is the lower. Partially reproduced when the structural value is the lower under
    both readings but no reading puts both within tolerance. The code (jaccard.m) divides by N
    squared when it computes the expected Jaccard index; shown as a variant.
- id: ji-median
  statement: The median inter-modal similarity between structural and effective connectivity,
    measured with the Jaccard index, is 0.25 (interquartile range 0.20 to 0.29).
  source: Results, Inter-modal similarity, paragraph 1; Figure 4A
  quote: The median inter-modal similarity, measured with the JI, between structural and effective
    connectivity, was 0.25 (interquartile range (IQR) = 0.20–0.29).
  expected:
  - quantity: median Jaccard index over the 13 patients
    value: 0.25
    tolerance: 0.025
  - quantity: Jaccard index, first quartile
    value: 0.20
    tolerance: 0.02
  - quantity: Jaccard index, third quartile
    value: 0.29
    tolerance: 0.029
  criterion: Per patient, the number of connections present in both networks divided by the number
    present in either (Methods, equation 1.1; jaccard.m in the code), on the paper's networks. The
    tolerance is 10% of each value, not the interquartile range, because that range describes the
    spread between patients and not the uncertainty of the median. The quartile definition is not
    given; the readings are (a) R's default (type 7) and (b) MATLAB's prctile. Reproduced when the
    median and, under one reading, both quartiles are within tolerance. Partially reproduced when
    only the median is.
- id: fig4a-ji-above-chance
  statement: In all 13 patients the Jaccard index is higher than expected by chance given the
    densities of the two networks (p < 0.0001).
  source: Results, Inter-modal similarity, paragraph 1; Figure 4A
  quote: The JI was higher (p < 0.0001) than expected by chance given the densities of the networks
    in all patients
  statistics:
  - test: Jaccard/Tanimoto similarity hypothesis test (R package 'jaccard')
    p: 0.0001
    p_relation: "<"
    corrected: FDR
    n: 13 patients, each tested
  criterion: Per patient, the expected index is dSC dEC / (dSC + dEC - dSC dEC), with d the
    densities (Methods, equation 1.2), and the test is the Jaccard/Tanimoto similarity test of Chung
    et al. (2019) from the R package 'jaccard' (Methods, Inter-modal similarity), run as in the
    code, jaccard.test.mca with accuracy 1e-05 and its other settings at their defaults
    (STReEF04_Rmodel.R), with FDR correction over patients. The paper does not say
    which entries of the symmetric matrices enter the test. The readings are (a) the whole matrix,
    with each pair twice and the diagonal, as the code passes it, and (b) each pair of electrodes
    once. Reproduced when, under both readings, the observed index exceeds the expected one and p <
    0.0001 in all 13 patients. Partially reproduced when that holds in more than half of the
    patients. The median expected index is reported beside the value the paper prints only in its
    abstract (0.1, interquartile range 0.07 to 0.17), which does not decide the outcome. The code
    takes the densities over N squared entries; shown as a variant.
- id: fig4b-seeg-more-effective
  statement: Among the connections present in only one of the two networks, all eight sEEG patients
    have more effective than structural connections.
  source: Results, Inter-modal similarity, paragraph 1; Figure 4B
  quote: In the set of difference connections, the ratio between structural and effective
    connections showed more effective connections in all sEEG patients
  criterion: Per patient, the base-10 logarithm of the number of structural-only connections divided
    by the number of effective-only connections (Methods, equation 1.4; ratio_SC_EC.m). Reproduced
    when it is below zero in all eight sEEG patients (6 to 13). Partially reproduced when it is
    below zero in five to seven of them. The paper reports no test.
- id: fig4b-ecog-ratio-varies
  statement: In the ECoG patients the balance between structural-only and effective-only connections
    differs from patient to patient.
  source: Figure 4B legend; Discussion, paragraph 3
  quote: For ECoG patients the ratio between structural and effective connections differed per
    patient.
  criterion: The ratio of fig4b-seeg-more-effective, in the five ECoG patients (1 to 5). The paper
    gives no measure or test of "differed". The sentence is set against the sEEG patients, who all
    have the same sign, so it is read as a lack of a common sign. Reproduced when the five
    ratios include both positive and negative values, not reproduced when all five have one
    sign. The five values and their range are reported either way.
- id: fig5-example-patients
  statement: ECoG patient 5 has a Jaccard index of 0.36, with similar numbers of effective-only and
    structural-only connections; ECoG patient 4 has a Jaccard index of 0.21, with more
    structural-only than effective-only connections.
  source: Figure 5A and 5B legend
  quote: ECoG patient 5 with a JI of 0.36. ... The ratio indicates that the number of only effective
    connections (green) is similar to that of only structural connections (blue). B ) ECoG patient 4
    with a JI of 0.21 ... The ratio indicates that the number of only structural connections (blue)
    is larger than the number of only effective connections.
  expected:
  - quantity: Jaccard index, patient 5
    value: 0.36
    tolerance: 0.036
  - quantity: Jaccard index, patient 4
    value: 0.21
    tolerance: 0.021
  criterion: Jaccard index as in ji-median and ratio as in fig4b-seeg-more-effective, for patients 5
    and 4 (STREEF05 and STREEF04; the code's Figure 3 script draws these two). The paper gives no
    bound for "similar". It contrasts the two patients, so patient 5 counts as similar when its
    ratio is closer to zero than that of patient 4. Reproduced when both indices are within
    tolerance, the ratio of patient 4 is above zero, and that of patient 5 is the closer to zero.
    Partially reproduced when both indices are within tolerance but a ratio is not as described, or
    when one index is. The number of connections of each kind is reported.
- id: fig6-degree-correlation
  statement: The structural connectivity degree of the nodes correlates positively with their
    effective connectivity degree in 9 of 13 patients; no correlation is found in ECoG patients 1
    and 4 and sEEG patients 10 and 12.
  source: Results, Network topology, paragraph 1; Figure 6; the four patients without a correlation
    are named in Discussion, paragraph 4
  quote: We observed a positive correlation between effective connectivity degree and structural
    connectivity degree in 9/13 patients
  expected:
  - quantity: patients with a significant positive correlation of structural and effective degree
    value: 9
    tolerance: 0
    unit: patients of 13
  criterion: Per patient, the degree of each included electrode is its number of connections in each
    network (Methods, equation 1.5), and Spearman's rho between the two degrees is tested across
    electrodes, two-sided as in the code (MATLAB corr, type Spearman), with Benjamini-Hochberg
    correction at 0.05 over the 13 patients (Methods, Network topology). A count is exact, so it has
    no tolerance. Reproduced when nine patients have a significant positive correlation. Partially
    reproduced when seven, eight or more than nine do. Which patients lack it is compared with the
    four the Discussion names and reported. The code's rule for the FDR correction is shown as a
    variant.
- id: figs5-betweenness-correlation
  statement: The betweenness centrality of effective and structural connectivity is correlated in
    four patients, three after FDR correction, so there is no consistent correlation at patient
    level.
  source: Results, Network topology, paragraph 1; Figure S5
  quote: We found a correlation between betweenness centrality of effective connectivity and
    structural connectivity for four patients. After FDR correction, three patients remained
    significant (3/13).
  expected:
  - quantity: patients with p < 0.05 before correction
    value: 4
    tolerance: 0
    unit: patients of 13
  - quantity: patients significant after FDR correction
    value: 3
    tolerance: 0
    unit: patients of 13
  criterion: Per patient, the betweenness centrality of each included electrode in each binary
    undirected network, the sum over pairs of other nodes of the share of their shortest paths that
    pass through it (Methods, equation 1.6; MATLAB centrality with 'betweenness' in the code), then
    Spearman's rho across electrodes, two-sided, and Benjamini-Hochberg correction at 0.05 over the
    13 patients. Counts are exact, so they have no tolerance, and are of either sign, as the Results
    state them. Reproduced when both counts match. Partially reproduced when they do not but fewer
    than seven patients, less than half, are significant after correction. The signs are reported,
    as the supplement disagrees with itself. The legend of Figure S5 says the correlation is
    positive in 3 of 5 ECoG patients, while the figure prints p < 0.05 with rs = -0.25 for patient
    1, rs = 0.39 for patients 2 and 5, and p = 0.047 with rs = 0.26 for patient 3. The code's rule
    for the FDR correction is shown as a variant.
- id: fig7-icc
  statement: Differences between patients account for a considerable part of the variance in the
    structural connectivity degree (intraclass correlation 0.37).
  source: Results, Network topology, paragraph 2
  quote: The ICC was 0.37, which indicates that the inter-patient variance caused a considerable
    amount of the variance in the data.
  expected:
  - quantity: intraclass correlation of the structural connectivity degree
    value: 0.37
    tolerance: 0.037
  criterion: The between-patient variance divided by the sum of the between-patient and
    within-patient variances (Methods, equation 1.7), from an intercept-only linear multilevel model
    of the structural degree with a random intercept per patient, fitted with lme4 (Methods, Network
    topology). The code fits it to the electrodes of all 13 patients with lmer's default
    estimation, SCD ~ 1 + (1|subj), which is followed. The sentence before it in the Results speaks
    of the eleven patients with a delineated SOZ, so the value for those eleven is shown as a
    variant. Settled by the expected value.
- id: fig7b-ecd-predicts-scd
  statement: At group level the effective connectivity degree is positively related to the
    structural connectivity degree after accommodating for node proximity (regression coefficient
    0.13, 95% CI 0.04 to 0.21, p = 0.0054).
  source: Results, Network topology, paragraph 2; Figure 7B
  quote: The effective connectivity degree was positively correlated to the structural connectivity
    degree after accommodating for node proximity with a regression coefficient (β) of 0.13, 95
    %-Confidence Interval (CI) [0.04, 0.21], t(852) = 2.79, p = 0.0054
  statistics:
  - test: linear multilevel model, coefficient of the effective connectivity degree
    statistic: t(852) = 2.79
    p: 0.0054
    ci:
      level: 0.95
      low: 0.04
      high: 0.21
    n: all included electrodes of 13 patients
  expected:
  - quantity: regression coefficient of the effective connectivity degree
    value: 0.13
    tolerance: 0.085
  criterion: The final model, fitted to the electrodes of all 13 patients (Figure 7B legend) with
    lme4 (Methods), the structural degree as dependent variable, the effective degree and node
    proximity as fixed effects and a random intercept per patient, SCD ~ 1 + ECD + NP + (1|subj)
    with lmer's defaults and unstandardised variables (STReEF04_Rmodel.R). Node proximity is the
    median Euclidean distance in mm from an electrode to the other included electrodes of the
    patient (Methods; calculate_topology.m). The p-value and interval come from the t-value with
    residual degrees of freedom, as the code's parameters package gives them and as t(852) shows.
    The tolerance is half the width of the reported confidence interval. Reproduced when the
    coefficient is within tolerance and positive with p < 0.05. Partially reproduced when it is
    positive and within tolerance but p is 0.05 or more. The t-value is reported beside 2.79.
- id: fig7b-np-predicts-scd
  statement: At group level node proximity is negatively related to the structural connectivity
    degree (regression coefficient -0.13, 95% CI -0.21 to -0.06), so nodes far from the others have
    fewer structural connections.
  source: Results, Network topology, paragraph 2; Figure 7B
  quote: The node proximity was negatively correlated to the structural connectivity degree with a
    regression coefficient (β) of −0.13, 95 %-CI [−0.21, −0.06], t(852) = −3.47, p < 0.0001
  statistics:
  - test: linear multilevel model, coefficient of the node proximity
    statistic: t(852) = -3.47
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.21
      high: -0.06
    n: all included electrodes of 13 patients
  expected:
  - quantity: regression coefficient of the node proximity
    value: -0.13
    tolerance: 0.075
    unit: connections per mm
  criterion: The same model as fig7b-ecd-predicts-scd. The tolerance is half the width of the
    reported confidence interval. Reproduced when the coefficient is within tolerance and negative
    with p < 0.05. Partially reproduced when it is negative and within tolerance but p is 0.05 or
    more. The t-value and p-value are reported. The printed p does not decide the outcome, as a
    two-sided test of t(852) = -3.47 gives about 0.0005 and not p < 0.0001.
- id: fig7b-model-r2
  statement: The final model's fixed effects explain little of the variance in the structural
    connectivity degree (marginal R2 0.04), and most of what the model explains comes with the
    differences between patients (conditional R2 0.42).
  source: Results, Network topology, paragraph 2
  quote: t(852) = 2.79, p = 0.0054, marginal R 2 = 0.04, conditional R 2 = 0.42
  expected:
  - quantity: marginal R2 of the final model
    value: 0.04
    tolerance: 0.005
  - quantity: conditional R2 of the final model
    value: 0.42
    tolerance: 0.042
  criterion: For the model of fig7b-ecd-predicts-scd. Neither the Methods nor the code says how the
    two values are computed. They are read in the usual sense of the terms for a random-intercept
    model, the variance of the fixed-effect predictions (marginal), or that plus the between-patient
    variance (conditional), divided by the sum of the fixed-effect, between-patient and residual
    variances. This is the only reading the terms allow, and it is an assumption. The tolerance of
    the marginal value is the rounding of a number printed to two decimals (0.005), which is wider
    than 10%. Settled by the expected values.
- id: fig7a-soz-vea-not-predictors
  statement: Neither the seizure onset zone nor the volume of the electrode contact areas is a
    significant predictor of the structural connectivity degree in the multilevel model.
  source: Results, Network topology, paragraph 2; Figure 7A
  quote: The volume of electrode areas (VEA) and SOZ nodes did not significantly influence this
    correlation nor were they correlated themselves to the structural connectivity degree
  criterion: A claim of absence, judged on the paper's test, the backward elimination of predictors
    in linear multilevel models of the structural degree (Methods, Network topology), in the eleven
    patients with a delineated SOZ (without 9 and 13; Results). As in STReEF04_Rmodel.R, step one is
    SCD ~ 1 + ECD + NP + SOZ + VEA + (1|subj) and, at each step, the predictor with the highest
    p-value is removed until all have p < 0.05, with p from the t-value and residual degrees of
    freedom. Reproduced when both VEA and SOZ are removed, so that neither has p < 0.05 at the step
    where it leaves. Not reproduced when either stays in the final model. The order of removal is
    compared with the paper's (VEA first, then SOZ; Figure 7A legend), and the coefficient, interval
    and t-value of each are reported. "Influence this correlation" would call for an interaction
    term, but the Methods and the code have none, so it is read as the predictor's own effect. The
    line drawn in Figure 7 is qt(0.05, 670) in the code, about 1.65, which is a two-sided p of 0.10;
    whether either t-value crosses it is shown as a variant. The paper itself says that its sample is too small
    to assess the SOZ reliably (Strengths and limitations, paragraph 1).
- id: fig7a-final-model-eleven-patients
  statement: In the eleven patients with a delineated seizure onset zone, the model left after
    elimination contains the effective connectivity degree, with a positive relation to the
    structural degree, and node proximity, with a negative one.
  source: Figure 7A legend
  quote: We included the eleven patients with a defined SOZ in these models. What can be seen is that
    the final model includes the effective connectivity degree and the node proximity, with
    respectively a positive and negative correlation.
  criterion: The last step of the elimination in fig7a-soz-vea-not-predictors, SCD ~ 1 + ECD + NP +
    (1|subj) in the eleven patients (model3 in STReEF04_Rmodel.R). Reproduced when ECD has a
    positive and NP a negative coefficient, each with p < 0.05. Partially reproduced when both signs
    hold but only one is significant. If the elimination ends in another model, that is reported and
    this model is still the one judged.
- id: figs1-np-structural-degree
  statement: Node proximity correlates negatively with the structural connectivity degree in 10 of
    13 patients; patient 1 shows a positive correlation and patients 6 and 11 show none.
  source: Supplement, paragraph 1; Figure S1
  quote: In 10/13 patients the node proximity was negatively correlated with the degree of
    structural networks. Patient 1 showed a significant positive correlation and patients 6 and 11
    showed no significant correlation.
  expected:
  - quantity: patients with a significant negative correlation
    value: 10
    tolerance: 0
    unit: patients of 13
  - quantity: patients with a significant positive correlation
    value: 1
    tolerance: 0
    unit: patients of 13
  criterion: Per patient, Spearman's rho across included electrodes between node proximity (as in
    fig7b-ecd-predicts-scd) and the structural degree, two-sided, with Benjamini-Hochberg correction
    at 0.05 over the 13 patients (supplement, paragraph 1 and Figure S1 legend). Counts are exact,
    so they have no tolerance. Reproduced when both counts match. Partially reproduced when they do
    not but at least seven patients have a significant negative correlation. The coefficients are
    reported beside those printed in Figure S1 (patients 1 to 13, 0.26, -0.44, -0.43, -0.54, -0.62,
    0.14, -0.46, -0.45, -0.34, -0.48, -0.25, -0.43, -0.35).
- id: figs2-np-effective-degree
  statement: Node proximity correlates negatively with the effective connectivity degree in 12 of 13
    patients; patient 6 shows no correlation.
  source: Supplement, paragraph 1; Figure S2
  quote: In 12/13 patients the node proximity was negatively correlated with the degree of effective
    networks. Patient 6 showed no significant correlation.
  expected:
  - quantity: patients with a significant negative correlation
    value: 12
    tolerance: 0
    unit: patients of 13
  criterion: As figs1-np-structural-degree, with the effective degree. Reproduced when twelve
    patients have a significant negative correlation. Partially reproduced when seven to eleven, or
    all 13, do. The coefficients are reported beside those printed in Figure S2 (patients 1 to 13,
    -0.54, -0.59, -0.76, -0.32, -0.75, 0.0013, -0.79, -0.86, -0.73, -0.55, -0.58, -0.38, -0.68).
- id: figs3-vea-distribution
  statement: Most electrode contact areas have a volume between 48 and 64 mm3, the maximum.
  source: Figure S3
  quote: Most electrode contact areas had a volume between 48 and 64 mm3.
  criterion: The volume of each included electrode's contact area (VEA) as the paper's structural
    networks define it, at most 64 mm3 (Methods, Structural connectivity), counted in bins of 16 mm3
    from 0 to 64 as in Figure S3 (visual_VEA.m). "Most" is read as more than half. The figure shows
    each patient and the legend speaks of the areas together, so the readings are (a) all areas
    of the 13 patients pooled and (b) each patient. Reproduced when more than half of the pooled
    areas are in the 48 to 64 bin, both ends included; the share in each patient is reported.
- id: figs4-vea-structural-degree
  statement: The volume of the electrode contact areas has no consistent correlation with the
    structural connectivity degree; it is uncorrelated in 11 of 13 patients, negatively correlated
    in patient 2 and positively in patient 9.
  source: Supplement, paragraph 2; Figure S4
  quote: In 11/13 patients the volume of electrode areas was not correlated with the degree of
    structural networks. Patient 2 showed a significant negative correlation and patients 9 showed a
    significant positive correlation.
  expected:
  - quantity: patients without a significant correlation
    value: 11
    tolerance: 0
    unit: patients of 13
  criterion: Per patient, Spearman's rho across included electrodes between VEA and the structural
    degree, two-sided, with Benjamini-Hochberg correction at 0.05 over the 13 patients (supplement,
    paragraph 2 and Figure S4 legend). The count is exact, so it has no tolerance. Reproduced when
    eleven patients have no significant correlation and the other two have opposite signs. Partially
    reproduced when the count differs but more than half of the patients have no significant
    correlation. Figure S4 prints rs = -0.53 for patient 2, 0.29 for patient 9, and p = 0.043 before
    correction for patient 6.
- id: soz-share-of-nodes
  statement: A median of 18% (interquartile range 7 to 25%) of the included nodes are in the seizure
    onset zone.
  source: Discussion, paragraph 6
  quote: A median of 18 % [IQR = 7–25 %] of the included nodes were SOZ nodes
  expected:
  - quantity: median share of included electrodes in the SOZ
    value: 18
    tolerance: 1.8
    unit: "%"
  - quantity: share in the SOZ, first quartile
    value: 7
    tolerance: 0.7
    unit: "%"
  - quantity: share in the SOZ, third quartile
    value: 25
    tolerance: 2.5
    unit: "%"
  criterion: Per patient, the included electrodes marked as SOZ divided by all included electrodes
    (Table 1 lists both counts). The paper does not say how patients 9 and 13, whose SOZ was not
    determined, enter. The readings are (a) the eleven patients with a delineated SOZ and (b) all 13
    with these two at zero, as the code's soz_select has them. The quartile definition is open as
    in ji-median. Reproduced when the median and both quartiles are within tolerance under one
    combination of readings. Partially reproduced when only the median is.
- id: soz-low-node-proximity
  statement: Nodes in the seizure onset zone often have a low node proximity, that is, many
    electrode contacts nearby.
  source: Supplement, paragraph 1; Figures S1 and S2
  quote: As expected, the nodes in de SOZ often had low node proximity.
  criterion: The paper shows this in the scatter plots only and gives no measure, threshold or test,
    so what "low" is compared with is open. Node proximity as in fig7b-ecd-predicts-scd, in the
    eleven patients with a delineated SOZ. The readings are (a) per patient, the median node
    proximity of the SOZ nodes is below that of the other nodes, in more than half of the patients,
    and (b) more than half of all SOZ nodes are below the median node proximity of their own
    patient's included nodes. Reproduced when both hold and not reproduced when neither does. When
    they differ, the outcome rests on an assumption about the reading.
E
python3 - <<'E'
import re
s=open('/tmp/claude-1001/supp/word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:p>','\n',s)
import html
open('/tmp/claude-1001/supp.txt','w').write(html.unescape(re.sub(r'<[^>]+>','',s)).replace('<',' < '))
import statistics as st
v=[37/104,4/71,4/61,15/67,11/58,14/44,4/47,9/50,21/68,11/47,4/58]
for a in (v,v+[0,0]): print(st.median(a),st.quantiles(a,n=4,method='inclusive'))
print(sum([104,71,61,67,58,44,47,50,101,68,47,58,81]))
E
python tools/claims_check.py claims/jelsma-2025.yaml paper/10.1016-j.ynirp.2025.100274.txt /tmp/claude-1001/supp.txt
grep -n -i "rather\|—" claims/jelsma-2025.yaml; git status --short; sed -n 9,14p matlab 2>/dev/null; grep -n "Discussion\|^## " paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/jelsma-2025.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('''"Most" is read as more than half. The figure shows
    each patient and the legend speaks of the areas together, so the readings are (a) all areas
    of the 13 patients pooled and (b) each patient. Reproduced when more than half of the pooled
    areas are in the 48 to 64 bin, both ends included; the share in each patient is reported.''',
'''"Most" is read as more than half. The legend
    speaks of the areas together, without naming patients, so it is judged on the areas of all 13
    patients pooled. Reproduced when more than half of them are in the 48 to 64 bin, both ends
    included. The share in each patient, which the figure shows, is reported.''')
r('''variances. This is the only reading the terms allow, and it is an assumption. The tolerance of''',
'''variances. The paper names no other definition, so an outcome here rests on this assumption. The tolerance of''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/jelsma-2025.yaml paper/10.1016-j.ynirp.2025.100274.txt /tmp/claude-1001/supp.txt
python tools/claims_check.py claims/jelsma-2025.yaml paper/10.1016-j.ynirp.2025.100274.txt
grep -c "^  criterion" claims/jelsma-2025.yaml; grep -c "^  statistics" claims/jelsma-2025.yaml; grep -c "^  expected" claims/jelsma-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jelsma-2025.yaml` with 20 claims. It passes the checker with 0 problems when the supplement's text is included.

**Supplement quotes:** five quotes (`figs1`, `figs2`, `figs3`, `figs4` and `soz-low-node-proximity`) come from the supplement, which is supplied only as a `.docx`. I extracted its text to a temporary file for the check. Run against the main `.txt` alone, the checker reports those five as not found, so the second reader needs to extract the supplement too.

**Text read**
- **Paper:** the PubMed Central full text (PMC12489785) with Methods, and the supplement's text and figure images.
- **Code:** `UMCU-EpiLAB/umcuEpi_CCEP_DTI` at commit a06c6e6.
- **Dataset:** I queried only its archive description (title "STReEF", version, authors), not its files.

**Claims:** all 20 have a quote and a criterion, 13 have expected values, and 3 have statistics. The statistics are the Jaccard test and the two coefficients of the final model. Tests used only to count patients are not recorded as statistics.

**Details the paper leaves open, and the readings named**

| Detail | Readings |
|---|---|
| Summary of network density | median or mean over patients |
| Quartile definition | R type 7 or MATLAB `prctile` |
| Entries used in the Jaccard test | whole symmetric matrix (as the code does) or each pair once |
| Share of nodes in the seizure onset zone (SOZ) | 11 patients, or all 13 with patients 9 and 13 counted as zero |
| "Low" node proximity of SOZ nodes | compared with non-SOZ nodes per patient, or with the patient's own median |
| Marginal and conditional R² | standard definition, marked as an assumption |
| "Similar" and "differed" in Figures 4B and 5 | no bound given; judged on the contrast the legends draw |

The rules for partial outcomes are mine, because the paper gives none.

**Where the code and paper differ**
- The code adds a visual check of every detected evoked response and a minimum baseline SD, which the Methods do not mention. I followed the code on both.
- Its FDR rule omits the Benjamini-Hochberg step-up. I followed the Methods and kept the code's rule as a variant.

**Inconsistencies in the paper, noted in the criteria**
- t(852) = −3.47 is printed with p < 0.0001, but it gives about 0.0005.
- The Figure S5 legend says three positive correlations, but the figure prints a negative one for patient 1.

**Missing**
- **Main figures and PDF:** neither was supplied. Per-patient values from Figures 4 and 6, and the elimination t-values in Figure 7A, are therefore not recorded.
- **Expected Jaccard index:** its median (0.1) appears only in the abstract, so it is reported but does not decide an outcome.
- **Tractography:** the linked code has no script for it, so the structural claims depend on the authors' own matrices or a full rebuild.

## End of run

28 turns, 3 minutes, $1.98 at API prices, result: success.
