# aerts-2018 · claims · run 52826300147

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0083-18.2018.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/aerts-2018.yaml; grep -rl ds001226 --include=*.yaml . | head; head -60 claims/ali-2023.yaml
```

```
total 80
drwxr-xr-x  2 runner runner  4096 Dec 30 20:11 .
drwxr-xr-x 20 runner runner  4096 Dec 30 20:12 ..
-rw-r--r--  1 runner runner 71490 Dec 30 20:11 10.1523-eneuro.0083-18.2018.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/eneuro.0083-18.2018
title: Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain
datasets:
- archive: openneuro
  id: ds001226
  relation: primary
./papers/datasets/aerts-2018.yaml
./papers/match/openneuro-ds001226.yaml
./papers/manifest.yaml
# Claims for "Best Parameters of Heart Rate Variability for Assessing Autonomic Responses to Brief
# Rectal Distention in Patients with Irritable Bowel Syndrome" (Sensors, 2023),
# doi:10.3390/s23198128 (ali-2023), whose data are in SPARC:406.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
[... 55 more lines not kept]
```

**Agent**

The full text has the Methods in it. Next is the linked code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for r in haerts/The-Virtual-Brain-Tumor-Patient BrainModes/The-Hybrid-Virtual-Brain; do git clone -q https://github.com/$r 2>&1; done; for d in */; do echo "== $d"; git -C $d log --format='%H %ad %s' | head -5; git -C $d ls-files | head -150; done; wc -c The-Virtual-Brain-Tumor-Patient/* 2>/dev/null
```

```
== The-Hybrid-Virtual-Brain/
84c2b8441749a266ea3b522aa7def645aed7063e Wed Apr 3 09:43:13 2024 +0200 Delete MATLAB/data directory
32725314bd32841df23a85cbce2646d3621ada1a Mon Oct 18 16:11:48 2021 +0200 input file naming scheme updated
3ef9ae0e3320b958da5be563c0d192fdb85c0276 Mon Oct 18 12:15:01 2021 +0200 numerical instability checks
6410a9240f2e5bb83aae00c6ae1db5299c9c62d6 Mon Oct 18 12:14:14 2021 +0200 update numerical instability
f585140b4b91aacc48e991301211d9213067a49d Fri Jul 9 09:42:38 2021 +0200 Update README.md
C/TVBii.c
C/TVBii_update.c
LICENSE
MATLAB/computeGAWs_fast_timescale.m
MATLAB/computeGAWs_fast_timescale_agg.m
MATLAB/computeGAWs_slow_timescale_agg.m
MATLAB/compute_alpha_regressor.m
MATLAB/extract_statevars.m
MATLAB/generate_artificial_input.m
MATLAB/generate_hybrid_model_input.m
MATLAB/generate_input_SC.m
MATLAB/postprocess_simulation_results.m
README.md
== The-Virtual-Brain-Tumor-Patient/
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/The-Virtual-Brain-Tumor-Patient; cmp PSE.m PSE_SanChecks.m; cmp ModelFit_SanChecks.R SanChecks_ModelFit.R; cat README.md GTA_SC.m SanChecks_Ji.R SanChecks_ModelFit.R TVBii_*.sh regression_models.R
```

```
# The-Virtual-Brain-Tumor-Patient
Code used for postprocessing analyses in manuscript "Modeling brain dynamics in brain tumor patients using The Virtual Brain" (Aerts et al. 2018; eNeuro, 5 (3) ENEURO.0083-18.2018; DOI: https://doi.org/10.1523/ENEURO.0083-18.2018).

(1) Run TVBii code (for TVBii code see Schirner et al. 2018 eLife, https://elifesciences.org/articles/28927, https://github.com/BrainModes/The-Hybrid-Virtual-Brain)
* TVBii_initiate.sh
* TVBii_run.sh

(2) Perform parameter space exploration to identify optimal model parameters
* PSE.m

(3) Sanity checks model parameters:
* PSE_SanChecks.m: basic checks 
* SanChecks_Ji.R: evaluate relationship between Ji, in-strength and ROI size
* ModelFit_SanChecks.R: evaluate model fit

(4) Postprocessing:
* GTA_SC.m: compute structural network topology measures
* descriptives.R: descriptive analyses
* regression_models.R: assess associations between fitted model parameters, structural network topology measures and cognitive performance measures
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/The-Virtual-Brain-Tumor-Patient/descriptives.R
```

```
###################################################################################################################
###                                                                                                             ###
###                 MODELING BRAIN DYNAMICS IN BRAIN TUMOR PATIENTS USING THE VIRTUAL BRAIN                     ###
###               ==============================================================================                ###
###                                       PART 1: DESCRIPTIVE ANALYES                                           ###
###                                                                                                             ###
### Created by Hannelore Aerts                                                                                  ###
### Date last update: 09/02/2018                                                                                ###
### --> use Ji corrected for ROI size only, not ROI size + in-strength                                          ###
###################################################################################################################

library(corrplot)

### Read in data and prepare for analyses ------------------------------------------------------------------------#

setwd("[removed: a home directory path]/Documents/ANALYSES/TVB_global2")
results=read.table(file="RESULTS_ALL.csv", header=TRUE, sep=",")

str(results)
results$subID = as.character(results$subID)
[... 700 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/The-Virtual-Brain-Tumor-Patient/PSE.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% TVB parameter space exploration + checks on modeling parameters
% 
% Written by Hannelore Aerts 
% (UGent, Faculty of Psychology, Department of Data Analysis)
% Date last modification: 05/02/2018
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% Settings
scale = 68;
thr = {'thrA', 'thrR'};
dist_metric = {'Len', 'Log'};

%% Loop over all subjects
main='[removed: a home directory path]/Documents/ANALYSES/TVB_global2/subjects/';
sublist=dir(main); 
n=length(sublist);

for sub=1:n
    for tt = 1:2
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/The-Hybrid-Virtual-Brain; cat README.md; wc -l C/*; git log --format='%h %ad %s' -- C | cat; grep -nE "atof|fscanf|float +[A-Za-z_]+ *=|define|TR|J_i|FIC|w_p|seed" C/TVBii.c | head -150
```

```
# The-Hybrid-Virtual-Brain

# Update: Please use updated version TVBii_update.c to address numerical instability leading to accumulation of machine precision errors on some machines. In the updated version simple checks were added that re-set the state of synaptic gating back to its plausible range between 0 and 1 if it leaves this range.


Quick instructions

1. Compile the C code with a compiler with support for SSE instructions enabled. I found the following combination of flags yields good performance (in terms of simulation speed) with the GNU C compiler

gcc  -Wall -std=c99 -msse2 -O3 -ftree-vectorize -ffast-math -funroll-loops -fomit-frame-pointer -m64 -lm TVBii.c -o tvb


2. Create a folder “input” and a folder “output” in the folder where the newly created program binary is stored.


3. Create input files for each subject-specific brain model using the MATLAB script 'generate_input_SC.m' and store them in the folder 'input'. For each subject three input files are required. They contain (i) connection strengths, (ii) connection lengths (unit: mm), and (iii) the node-ids of the connected nodes in files (i) and (ii). The MATLAB script converts structural connectivity from a matrix representation (strengths matrix and delay matrix) into a list format that can be read by the hybrid model program. In addition, the user needs to supply a file of floating point values separated by whitespaces that contains the time series (sampled at 1000 Hz, format: regions x time steps [rows x columns]) that are to be injected into the model populations. These files must also be stored in the folder 'input'. To compute the input time series, the provided [empirical EEG source activity](https://osf.io/mndt8/), which is sampled at 200 Hz, must be upsampled to 1000 Hz using the script [generate_hybrid_model_input.m](https://github.com/BrainModes/The-Hybrid-Virtual-Brain/blob/master/MATLAB/generate_hybrid_model_input.m). Different types of input were considered during the experimenta
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
grep -niE "title|description|name" papers/match/openneuro-ds001226.yaml | cut -c1-600 | head; grep -n "ds001226" -B3 -A8 papers/manifest.yaml | cut -c1-300 | head -40
python3 - <<'E'
try:
    from scipy.stats import f,t,chi2
    for a in [(3,140,6.34),(2,33,.32),(1,34,1.20),(2,33,3.44),(2,33,2.72),(2,33,1.27),(2,33,5.27),(2,33,1.42),(2,32,.13),(2,31,.35),(2,32,.17),(2,32,.38),(2,33,3.94),(2,33,.57),(2,33,1.26)]: print(a, round(f.sf(a[2],a[0],a[1]),4))
    for tt,d in [(4.42,32),(2.67,21),(4.23,18),(2.62,18),(1.27,18),(.61,18)]: print(tt,d,2*t.sf(tt,d))
    for x,d in [(15.11,1),(2.29,1),(14.4,2),(6.51,2)]: print(x,d,chi2.sf(x,d))
except ImportError as e: print(e)
E
grep -hE "tolerance" -B2 claims/a*.yaml | grep -c tolerance; grep -n "stated spread\|the paper's SD\|stated SD" claims/a*.yaml | head
```

```
1:# Whether each paper OpenNeuro:ds001226 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
12:    title_in_text: true
13:    names_this: false
14:    names_others: []
18:    The paper says all its data are at OpenNeuro under the name BTC_preop, which is this dataset's name.
19:    The groups (11 glioma, 14 meningioma, 11 control) and the MRI scans match the archive's description.
22:    quote: All data used for this study are publicly available at OpenNeuro under the name BTC_preop
5890-    source: Nature Communications, open access (CC BY 4.0), with Supplementary Information
5891-    pdf: true
5892-    supplements: 1
5893:  openneuro-ds001226:
5894-  - doi: 10.1523/eneuro.0083-18.2018
5895-    status: stored
5896-    version: as served by PubMed Central
5897-    source: PubMed Central (PMC6001263, JATS)
5898-    pdf: false
5899-    supplements: 0
5900-  openneuro-ds001339:
5901-  - doi: 10.1371/journal.pone.0196503
No module named 'scipy'
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/The-Hybrid-Virtual-Brain; sed -n 225,300p C/TVBii.c; sed -n 895,971p C/TVBii.c; cat MATLAB/generate_input_SC.m | head -60
```

```
//Get starting time
    time_t start = time(NULL);
    
    // Check input arguments
    if (argc != 4 || atoi(argv[3]) > 8  || atoi(argv[3]) < 0) {
        printf( "\n ERROR: Too few/many or wrong arguments. Terminating... \n\n");
        exit(0);
    }
    
    // Open output files and switch between different types of input activity
    char outputfolder[100];memset(outputfolder, 0, 100*sizeof(char));
    char subject_file[100];memset(subject_file, 0, 100*sizeof(char));
    strcpy(subject_file,"input/");strcat(subject_file,argv[2]);
    switch (atoi(argv[3])) {
        case 0:
            strcat(subject_file,"_fullextinp1000.txt");
            strcpy(outputfolder,"full");
            break;
        case 1:
            strcat(subject_file,"_fullextinprandperm1000.txt");
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/aerts-2018.yaml <<'E'
# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text from PubMed Central (PMC6001263, JATS flattened, in
# paper/10.1523-eneuro.0083-18.2018.txt): main text, Methods, Table 1, all figure legends and the
# published review synthesis. No PDF was supplied, so no figure was seen. Two extended data items
# were not supplied. Table 1-1 (a TIF) shows the percentage of voxels of each tumor node that the
# tumor affected; no result is computed from it, as the Methods define tumor nodes in words.
# Extended Data 1 (a ZIP) is the code, which was read from the repositories the paper names.
#
# Code read (called "the code" below).
# - github.com/haerts/The-Virtual-Brain-Tumor-Patient, commit
#   0e720abef9d5f6e8d6b9e6e4d5bcfed0d1e623c7. TVBii_run.sh (simulation settings), PSE.m (model fit,
#   optimal G, median J, region size correction, the four variants of Figure 2), GTA_SC.m (graph
#   metrics), descriptives.R (group tests, covariates), regression_models.R (Figures 5 and 6),
#   SanChecks_ModelFit.R (Figure 2). It holds no data, but comments in the scripts print a few
#   results (the Tukey table of Figure 2, some Kolmogorov-Smirnov tests, r values for Figure 6).
# - github.com/BrainModes/The-Hybrid-Virtual-Brain, commit
#   84c2b8441749a266ea3b522aa7def645aed7063e. C/TVBii.c and C/TVBii_update.c, the simulator.
# Not in either repository: the MRI preprocessing scripts, the script that writes the simulator's
# input (Generate_TVBii_Input_v4.m), the binary tvbii_linux, and the test of region size.
#
# The dataset, by its name only: the paper says its data are on OpenNeuro as BTC_preop. No file or
# file list was opened.
#
# Data the paper used, as it reports them. 36 people tested once, the day before the patients'
# surgery, at Ghent University Hospital: 11 glioma patients (GLI), 14 meningioma patients (MEN) and
# 11 healthy partners (CON). Table 1 gives sex, age, handedness, tumor side, place, size and
# histology for each patient (PAT01 to PAT31, with gaps). Siemens 3T, 32-channel coil.
# - T1 MPRAGE, 1 mm.
# - Resting-state fMRI, eyes closed, 42 interleaved slices, 3 mm. TR 2100 ms for the first 4 CON,
#   5 MEN and 2 GLI, then 2400 ms for the rest.
# - Multishell diffusion MRI, 101 directions, b = 0, 700, 1200 and 2800 s/mm2, 2.5 mm, and two b = 0
#   images with reversed phase encoding.
# - Tumor masks drawn on the T1. CANTAB scores (MOT, RVP, SSP, RTI, SOC), state anxiety (STAI),
#   Edinburgh handedness. One GLI has no CANTAB scores and one MEN has no RVP score.
#
# METHOD BLOCKS, cited by the criteria. Matrices, masks or scores the authors deposited, if the
# dataset has them, are used first, and the steps that made them are then not repeated.
#
# M1 Imaging (Methods, "MRI data preprocessing").
# - Regions: 68 Desikan-Killiany cortical regions from FreeSurfer recon-all. Glioma T1s first have
#   the lesion filled from the other hemisphere (BCBtoolkit, enantiomorphic).
# - FC: FSL FEAT (MCFLIRT, slice timing, BET, grand-mean scaling, 100 s high-pass), regions brought to
#   fMRI space by the inverse of epi_reg, mean time series per region, Pearson r, Fisher z. No
#   smoothing, nuisance regression or scrubbing is described, so none is applied.
# - SC: MRtrix3 and FSL (dwidenoise, mrdegibbs, eddy, topup, bias correction, dwi2response dhollander,
#   group average responses, multi-tissue CSD, mtnormalise, ACT with dynamic seeding, 30 million
#   streamlines, SIFT to 7.5 million, tck2connectome streamline counts). Weights below 5 set to 0,
#   then all divided by 75,000.
#
# M2 Simulation (Methods, "Computational modeling"; settings from TVBii_run.sh). Reduced Wong-Wang
# model (Deco et al., 2014), one excitatory and one inhibitory population per region, coupled by
# the subject's SC times G. J_NMDA 0.15, w_plus 1.40, starting J_i 1.0, sigma 0.01, up to 10,000 FIC
# iterations, seed 42, transmission velocity 999999.99, so no delays. J_i is tuned at every G so
# that each excitatory population fires at about 3 Hz. Balloon-Windkessel BOLD at the subject's TR.
# 420 s (TR 2.1 s) or 480 s (TR 2.4 s) are simulated and the last 180 volumes are used (PSE.m), which
# is about the length of the scan. G from 0.01 to 3 in steps of 0.015 (200 values; PSE.m skips the
# first, 0.01, which is noted and not expected to matter).
#
# M3 Model fit and parameters (Methods; PSE.m). Fit is the Pearson r between the upper triangles of
# the Fisher z simulated and empirical FC. The optimal G has the highest fit. J values are those at
# the optimal G: J brain is the median over 68 regions, J tumor the median over tumor regions, J
# non-tumor the median over the others. CON have J brain in place of both.
# Tumor regions: GLI, any region of the individual parcellation with at least 1 voxel in the tumor
# mask. MEN, T1 and mask taken to MNI space (FLIRT, 12 DOF), any region of the fsaverage atlas in
# MNI space with at least 1 voxel in the mask.
#
# M4 Region size correction (Results, paragraph on Figure 3; PSE.m, last section). In each subject, J_i
# of the 68 regions is regressed on region size alone and the medians of M3 are taken over the
# residuals. PSE.m fits no intercept (regress(Ji, X), X the size only). The text is silent, so the
# code is followed; a fit with an intercept is shown as a variant.
#
# M5 Graph metrics (Methods, "Graph theory analysis"; GTA_SC.m). Brain Connectivity Toolbox on the
# thresholded, normalized, weighted SC. Global efficiency is efficiency_wei(SC). Modularity is the
# highest Q of 100 runs of community_louvain (default gamma). Participation coefficient is
# participation_coef on that partition, averaged over regions.
# Each metric is regressed over all 36 subjects on age, sex, handedness, lesion volume, the DWI
# intensity normalization factor, fMRI motion, fMRI TR (a factor) and STAI, main effects only
# (Methods, "Accounting for Covariates"; descriptives.R, part 5). Residuals are z-scored with the
# mean and SD of the CON residuals.
#
# M6 Cognitive scores (Methods; descriptives.R, part 5). Reaction time is RTI five-choice reaction
# time (RTI_fiveRT), sustained attention is RVP A', planning accuracy is SOC problems solved in
# minimum moves, working memory is SSP span length. Each is regressed on motivation (1000 / mean
# MOT latency), STAI, sex, age and lesion volume over all subjects with a score, and residuals are
# z-scored on CON. Lesion volume is the number of 1 mm3 voxels in the mask; CON must have the value
# 0, as the code keeps them in the fits. Reaction time is not sign-flipped, so higher is slower.
#
# M7 Associations (Methods, "Statistical analyses"; regression_models.R). Multiple linear regression
# of a model parameter on the three graph metrics together, or on the four cognitive scores
# together. Each t and p is that of one coefficient. eta squared is type 3 (lsr etaSquared). G uses
# all subjects; J tumor and J non-tumor use the 25 patients, corrected by M4. Subjects lacking a
# score drop out. The printed t and p agree with 32 (G), 21 (graph metrics, patients) and 18
# (cognition, 23 patients) residual degrees of freedom.
#
# M8 Tests. Group tests are one-way over CON, MEN and GLI, by ANOVA, or Kruskal-Wallis where the
# paper used it (it says the choice followed the normality of the residuals). Levene's test is
# leveneTest of the R package car with its default, deviations from the group median. The paper
# states no significance level; 0.05 is taken from its use (0.044 is accepted, 0.081 is "a trend").
#
# DETAILS THE PAPER LEAVES OPEN, cited by the criteria.
# O1 The simulator. TVBii_run.sh passes 11 parameters to a binary that is not public. The linked C
#    code is the hybrid version, which reads 3 parameters, sets J_NMDA to 0 and replaces it by
#    injected EEG. Readings (a) another published implementation of the same model and FIC tuning, with
#    the settings of M2; (b) the linked C code with the J_NMDA terms restored, no injected input
#    and the settings of M2. The equations are the same. The maximum number of FIC iterations may
#    be cut if every region reaches about 3 Hz.
# O2 Region size. The code reads it from a table (RoiSize) whose origin is not given; the text says
#    "region size" and "larger cortical areas". Readings (a) number of voxels, or volume, of the
#    region in the subject's parcellation; (b) its cortical surface area from FreeSurfer. The unit
#    does not matter.
# O3 The units of the comparison of tumor with non-tumor regions. No code is given. Readings (a) all
#    regions of the 25 patients pooled, tumor against non-tumor; (b) all regions of the 36
#    subjects pooled, with those of CON as non-tumor; (c) one mean per patient and kind of region.
# O4 Average CON parameters (Figure 2A). Readings (a) mean G over the 11 CON and one J for all
#    regions, the mean over CON of J brain, by analogy with O5; (b) mean G and, for each region, the
#    mean J_i over CON; (c) mean G with J_i tuned again on each SC.
# O5 "Individually optimized model parameters" on the average SC (Figure 2B). A comment in PSE.m
#    settles it as the subject's optimal G and the subject's median J for all regions. The
#    region-wise J_i is shown as a variant. The average SC is the mean of the 11 CON matrices (PSE.m).
# O6 TR of the simulations on the average SC (Figure 2C). PSE.m uses one set of 200 simulations for
#    all subjects and does not say its TR. Readings (a) each subject's TR; (b) 2.1 s for all; (c)
#    2.4 s for all.
# O7 fMRI motion covariate, called fmri_MD in the code and "motion" in the text. Readings (a) mean
#    relative displacement from MCFLIRT; (b) mean absolute displacement from MCFLIRT.
# Standard choices, not expected to change an outcome: a symmetric SC with a zero diagonal, the
# random seeds of tractography and community detection. Manual FreeSurfer edits (two MEN, two GLI)
# and hand-drawn masks cannot be repeated from the text.
#
# Findings not given a claim, as the paper gives no number or method for them: J_i depends strongly
# on a region's number of connections; TR had "a very limited impact" on the exploration of G in two
# unnamed subjects; sustained attention's link with J tumor is "mainly driven by a few outlying
# observations" (noted under fig6-sustained-attention-j-tumor).
schema_version: 2
dataset:
  archive: openneuro
  id: ds001226
paper: doi:10.1523/eneuro.0083-18.2018
claims:
- id: link-participants
  kind: link
  statement: The dataset's participants are those of the paper, 11 glioma patients, 14 meningioma
    patients and 11 controls, with the ages and sexes the paper gives.
  source: Methods, Participants, paragraph 3; Table 1
  quote: We collected data from 11 glioma patients (mean age 47.5 y, SD = 11.3; 4 females), 14
    meningioma patients (mean age 60.4 y, SD = 12.3; 11 females), and 11 healthy partners (mean age
    58.6 y, SD = 10.3; 4 females)
  criterion: Patients are matched by subject ID to Table 1 (PAT01 to PAT31), and histology in Table 1
    gives the group (meningioma is MEN, all other types are GLI). The link holds (reproduced) when
    the dataset has 25 patients and 11 controls, every patient ID of Table 1 is present, and sex and
    age, where the dataset gives them, agree with Table 1 (age within 1 year). Partially reproduced
    when the counts hold but up to three patients disagree or are missing. Group mean ages are
    reported beside the paper's.
- id: model-fit-mean
  statement: After tuning, the link-wise correlation between simulated and empirical functional
    connectivity averages 0.33 across subjects (SD 0.09).
  source: Results, Model fit of personalized virtual brain models, paragraph 1
  quote: After tuning the model parameters, the link-wise Pearson correlation between the upper
    triangular part of the simulated and empirical functional connectivity matrices was on average
    0.33 across subjects (SD = 0.09)
  expected:
    quantity: mean over 36 subjects of the highest Pearson r between simulated and empirical FC
    value: 0.33
    tolerance: 0.09
  criterion: The tolerance is the paper's SD. Methods M1 to M3, simulator O1. Reproduced when the
    mean over the 36 subjects is within tolerance. The SD is reported.
- id: model-fit-tracks-sc-fc
  statement: Subjects whose simulated connectivity fits better also have a higher correlation between
    structural and empirical functional connectivity (r = 0.68).
  source: Results, Model fit of personalized virtual brain models, paragraph 1
  quote: The obtained correlations between simulated and empirical functional connectivity in turn
    correlated with the correlation coefficients between the subject's structural and empirical
    functional connectivity (Pearson's r (SC-FC emp , FC emp -FC sim ) = 0.68, 95% CI 0.45–0.82, p <
    0.0001)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.68
    p: 0.0001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.45
      high: 0.82
    n: 36 subjects
  expected:
    quantity: Pearson r over subjects between SC-FCemp correlation and FCemp-FCsim correlation
    value: 0.68
    tolerance: 0.23
  criterion: Methods M1 to M3, simulator O1. A subject's SC-FC correlation is the Pearson r between the
    upper triangles of the normalized SC weights, not log-transformed, and the Fisher z empirical FC
    (PSE.m). The two values are correlated over the 36 subjects (cor.test in descriptives.R). The
    tolerance is the larger side of the paper's confidence interval, which is not symmetric, so the
    interval itself decides. Reproduced when r is between 0.45 and 0.82 with p < 0.05.
- id: model-fit-no-group-difference
  statement: The fit between simulated and empirical connectivity does not differ between controls,
    meningioma patients and glioma patients.
  source: Results, Model fit of personalized virtual brain models, paragraph 1
  quote: No significant differences in prediction accuracy of empirical functional connectivity were
    found between healthy controls, meningioma patients, and glioma patients ( F (2,33) = 0.32, p =
    0.73)
  statistics:
  - test: one-way ANOVA
    statistic: F(2,33) = 0.32
    p: 0.73
    n: 11 CON, 14 MEN and 11 GLI
  criterion: A claim of absence. Fit from M1 to M3 (simulator O1), one-way ANOVA on group (M8).
    Reproduced when p is 0.05 or more, not reproduced when it is below. The group means are given.
- id: model-fit-no-lesion-size-effect
  statement: The fit between simulated and empirical connectivity does not depend on lesion size.
  source: Results, Model fit of personalized virtual brain models, paragraph 1
  quote: No significant differences in prediction accuracy of empirical functional connectivity were
    found ... or according to lesion size ( F (1,34) = 1.20, p = 0.28)
  statistics:
  - test: ANOVA with lesion size as continuous predictor
    statistic: F(1,34) = 1.20
    p: 0.28
    n: 36 subjects
  criterion: A claim of absence. Fit from M1 to M3 (simulator O1), linear model of fit on tumor volume
    in cm3 (descriptives.R, aov_PSE1x). The 34 residual degrees of freedom show that all 36 subjects
    are in, so controls have volume 0. Reproduced when p is 0.05 or more, not reproduced when it is
    below. The slope is given, and the fit in patients alone is shown as a variant.
- id: fig2-optimization-improves-fit
  statement: How the model parameters and the structural matrix are chosen changes how well empirical
    connectivity is predicted; individual optimization contributes significantly.
  source: Results, Model fit of personalized virtual brain models, paragraph 2; Figure 2
  quote: Additional analyses demonstrated that individual optimization of the modeling parameters
    significantly contributed to the prediction of subjects' FC (ANOVA F (3, 140) = 6.34, p = 0.0005
  statistics:
  - test: one-way ANOVA over four modeling variants
    statistic: F(3,140) = 6.34
    p: 0.0005
    n: 36 subjects in each of 4 variants
  criterion: Four fits per subject. (A) individual SC with average CON parameters (O4). (B) average CON
    SC with the subject's parameters from the individual SC (O5). (C) average CON SC with G optimized
    on it (O6). (D) individual SC and parameters (M3). One-way ANOVA of the 144 values on variant,
    with subjects not modeled as repeated, as the 140 degrees of freedom and SanChecks_ModelFit.R
    show. Methods M1 to M3, simulator O1. Reproduced when p < 0.05 and the mean of D is above those
    of A and B, under the readings of O4 and O6.
- id: fig2-individual-beats-average-parameters
  statement: Fits with individually optimized parameters on the individual matrix are higher than fits
    with average control parameters (by 0.06) and than fits with individual parameters moved to the
    average control matrix (by 0.07).
  source: Results, Model fit of personalized virtual brain models, paragraph 2; Figure 2A, 2B and 2D
  quote: prediction accuracies were significantly lower ( diff = 0.06, p = 0.010 for "Indiv SC; Indiv
    params, optimized on indiv SC" [ Fig. 2 D ] vs. "Indiv SC, CON average params" [ Fig. 2 A ]; diff =
    0.07, p = 0.006 for "Indiv SC; Indiv params, optimized on indiv SC" [ Fig. 2 D ] vs. "CON average
    SC; Indiv params, optimized on indiv SC" [ Fig. 2 B ] )
  statistics:
  - about: D against A
    test: post hoc Tukey test
    p: 0.01
    corrected: Tukey
    n: 36 subjects in each of 4 variants
  - about: D against B
    test: post hoc Tukey test
    p: 0.006
    corrected: Tukey
    n: 36 subjects in each of 4 variants
  depends_on:
  - fig2-optimization-improves-fit
  expected:
  - quantity: mean fit of variant D minus variant A
    value: 0.06
    tolerance: 0.051
  - quantity: mean fit of variant D minus variant B
    value: 0.07
    tolerance: 0.051
  criterion: Tukey's HSD after the ANOVA of fig2-optimization-improves-fit, same variants and readings.
    The tolerance is the half-width of the 95% family-wise intervals printed in SanChecks_ModelFit.R
    (0.063, 0.011 to 0.114, and 0.066, 0.014 to 0.117). Reproduced when both differences are within
    tolerance with Tukey p < 0.05; partially reproduced when that holds for one of them.
- id: fig2-average-sc-as-good
  statement: Once parameters are optimized on the matrix that is used, the average control matrix
    predicts individual connectivity as well as the individual matrix does.
  source: Results, Model fit of personalized virtual brain models, paragraph 2; Figure 2C and 2D
  quote: the highest similarity between individuals' simulated and empirical FC was obtained when
    model parameters were individually tuned on the individual or control average SC matrix ( diff =
    0.007, p = 0.984
  statistics:
  - about: D against C
    test: post hoc Tukey test
    p: 0.984
    corrected: Tukey
    n: 36 subjects in each of 4 variants
  depends_on:
  - fig2-optimization-improves-fit
  criterion: A claim of absence. Tukey's HSD after the ANOVA of fig2-optimization-improves-fit, variant
    D against variant C (O6). Reproduced when Tukey p is 0.05 or more, not reproduced when it is
    below. The difference (0.007 in the paper) is given.
- id: fig3a-j-tumor-more-variable
  statement: Median local inhibitory strength varies more between patients in tumor regions than
    between controls in whole healthy brains, marginally so.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3A
  quote: Results revealed that median local inhibitory connection strengths were marginally more
    variable in tumor regions compared to healthy brains (Levene's test of equality of variances F
    (2,33) = 3.44, p = 0.044)
  statistics:
  - test: Levene's test of equality of variances
    statistic: F(2,33) = 3.44
    p: 0.044
    n: 11 CON, 14 MEN and 11 GLI
  criterion: J tumor in MEN and GLI and J brain in CON (M1 to M3, simulator O1), not corrected for
    region size. Levene's test over the three groups (M8). Reproduced when p < 0.05 and the SD is
    larger in both patient groups than in CON; partially reproduced when p < 0.05 and it is larger in
    one. Levene's test with deviations from the mean is shown as a variant.
- id: fig3a-j-tumor-mean-trend
  statement: Mean local inhibitory strength tends to be higher in tumor regions than in healthy
    brains, without reaching significance.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3A
  quote: a trend toward increased group means in tumor regions was observed, although this difference
    did not reach statistical significance (ANOVA F (2,33) = 2.72, p = 0.081)
  statistics:
  - test: one-way ANOVA
    statistic: F(2,33) = 2.72
    p: 0.081
    n: 11 CON, 14 MEN and 11 GLI
  criterion: The values of fig3a-j-tumor-more-variable, one-way ANOVA on group (M8). Reproduced when p
    is 0.05 or more and the means of MEN and GLI are both above that of CON. Partially reproduced when
    p is 0.05 or more but only one patient mean is higher. Not reproduced when p < 0.05 or neither
    mean is higher.
- id: fig3b-j-nontumor-no-difference
  statement: Outside the tumor, median local inhibitory strength does not differ between patients and
    controls when region size is not taken into account.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3B
  quote: In healthy brain regions, median local inhibitory connection weights did not differ between
    patients and controls ( Fig. 3 B ; ANOVA F (2,33) = 1.27, p = 0.293)
  statistics:
  - test: one-way ANOVA
    statistic: F(2,33) = 1.27
    p: 0.293
    n: 11 CON, 14 MEN and 11 GLI
  criterion: A claim of absence. J non-tumor in MEN and GLI and J brain in CON (M1 to M3, simulator O1),
    one-way ANOVA on group (M8). Reproduced when p is 0.05 or more, not reproduced when it is below.
    The group means are given.
- id: region-strength-size-correlation
  statement: A region's in-strength in the structural network is strongly correlated with its size (r
    = 0.80).
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1
  quote: Given the high dependence between region in-strength and size ( r = 0.80), we regressed out
    only the effect of region size
  expected:
    quantity: correlation between region in-strength and region size
    value: 0.80
    tolerance: 0.08
  criterion: In-strength is the sum of a region's normalized SC weights (M1), size as in O2. The paper
    does not say over what r is taken. Readings (i) Pearson r over all 68 x 36 regions pooled; (ii)
    the mean over subjects of the r over 68 regions; (iii) r over 68 regions of values averaged over
    subjects. Reproduced when r is within tolerance under one of them.
- id: tumor-regions-larger
  statement: Regions affected by a tumor are larger than regions that are not.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1
  quote: tumor regions were significantly larger compared to non-tumor regions (Kruskal-Wallis X 2 (1)
    = 15.11, p = 0.0001)
  statistics:
  - test: Kruskal-Wallis test
    statistic: X2(1) = 15.11
    p: 0.0001
  criterion: Tumor regions from M3, size from O2, Kruskal-Wallis test of size in tumor against
    non-tumor regions, units from O3. Reproduced when p < 0.05 with the median size higher in tumor
    regions, under the readings of O2 and O3.
- id: tumor-regions-similar-connections
  statement: The number of connections per region does not differ between tumor and non-tumor regions.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1
  quote: the number of connections per cortical area were not significantly different in tumor regions
    compared to non-tumor regions ( X 2 (1) = 2.29, p = 0.130)
  statistics:
  - test: Kruskal-Wallis test
    statistic: X2(1) = 2.29
    p: 0.13
  criterion: A claim of absence, by a Kruskal-Wallis test of tumor against non-tumor regions, units from
    O3. The passage equates the number of connections with "in-/out-strength", so the measure is the
    sum of a region's normalized SC weights (M1); the number of non-zero links is shown as a
    variant. Reproduced when p is 0.05 or more, not reproduced when it is below. All units of O3 are
    shown; if they disagree, pooled patient regions (O3 a) are the closest to the words.
- id: fig3c-corrected-j-tumor-lower
  statement: Corrected for region size, median local inhibitory strength is much lower in tumor regions
    than in healthy brains.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3C
  quote: Results now revealed opposite effects ( Fig. 3 C ), with median local inhibitory connection
    strengths that are much lower (Kruskal–Wallis X 2 (2) = 14.4, p = 0.0007)
  statistics:
  - test: Kruskal-Wallis test
    statistic: X2(2) = 14.4
    p: 0.0007
    n: 11 CON, 14 MEN and 11 GLI
  criterion: Size-corrected J tumor in MEN and GLI and size-corrected J brain in CON (M1 to M4,
    simulator O1, size O2). Kruskal-Wallis test over the three groups (M8). Reproduced when p < 0.05
    and the medians of MEN and GLI are both below that of CON; partially reproduced when p < 0.05 and
    one of them is.
- id: fig3c-corrected-j-tumor-more-variable
  statement: Corrected for region size, median local inhibitory strength is more variable in tumor
    regions than in healthy brains.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3C
  quote: and more variable (Levene's test of equality of variances F (2,33) = 5.27, p = 0.010) in tumor
    regions compared to healthy regions/brains
  statistics:
  - test: Levene's test of equality of variances
    statistic: F(2,33) = 5.27
    p: 0.01
    n: 11 CON, 14 MEN and 11 GLI
  criterion: The values of fig3c-corrected-j-tumor-lower, Levene's test over the three groups (M8).
    Reproduced when p < 0.05 and the SD is larger in both patient groups than in CON; partially
    reproduced when p < 0.05 and it is larger in one. Deviations from the mean are shown as a variant.
- id: fig3d-corrected-j-nontumor-higher
  statement: Corrected for region size, median local inhibitory strength in patients' non-tumor regions
    is higher than in healthy controls.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3D
  quote: local inhibitory connection strengths in non-tumor regions were now also increased
    (Kruskal–Wallis X 2 (2) = 6.51, p = 0.039) compared to healthy controls
  statistics:
  - test: Kruskal-Wallis test
    statistic: X2(2) = 6.51
    p: 0.039
    n: 11 CON, 14 MEN and 11 GLI
  criterion: Size-corrected J non-tumor in MEN and GLI and size-corrected J brain in CON (M1 to M4,
    simulator O1, size O2). Kruskal-Wallis test over the three groups (M8). Reproduced when p < 0.05
    and the medians of MEN and GLI are both above that of CON; partially reproduced when p < 0.05 and
    one of them is.
- id: fig3e-g-no-difference
  statement: The optimal global coupling parameter does not differ between the three groups.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1; Figure 3E
  quote: With regard to the global coupling parameter ( Fig. 3 E ), no significant group differences
    were apparent ( F (2,33) = 1.42, p = 0.26)
  statistics:
  - test: one-way ANOVA
    statistic: F(2,33) = 1.42
    p: 0.26
    n: 11 CON, 14 MEN and 11 GLI
  criterion: A claim of absence. Optimal G per subject (M1 to M3, simulator O1), one-way ANOVA on group
    (M8). Reproduced when p is 0.05 or more, not reproduced when it is below. The group means are
    given.
- id: fig4a-cognition-no-difference
  statement: Reaction time, sustained attention, planning accuracy and spatial span, corrected for
    covariates, do not differ between glioma patients, meningioma patients and controls.
  source: Results, Comparison of structural network topology and cognitive performance between brain
    tumor patients and controls, paragraph 1; Figure 4A
  quote: results of one-way ANOVA tests showed no significant group differences between glioma
    patients, meningioma patients, and healthy controls in any of the cognitive domains assessed ( F
    (2,32) = 0.13, p = 0.88 for reaction time; F (2,31) = 0.35, p = 0.71 for sustained attention; F
    (2,32) = 0.17, p = 0.84 for planning accuracy; F (2,32) = 0.38, p = 0.69 for spatial span length)
  statistics:
  - about: reaction time
    test: one-way ANOVA
    statistic: F(2,32) = 0.13
    p: 0.88
    n: 35 subjects
  - about: sustained attention
    test: one-way ANOVA
    statistic: F(2,31) = 0.35
    p: 0.71
    n: 34 subjects
  - about: planning accuracy
    test: one-way ANOVA
    statistic: F(2,32) = 0.17
    p: 0.84
    n: 35 subjects
  - about: spatial span length
    test: one-way ANOVA
    statistic: F(2,32) = 0.38
    p: 0.69
    n: 35 subjects
  criterion: A claim of absence. Corrected scores from M6, one-way ANOVA on group for each (M8).
    Reproduced when all four p values are 0.05 or more, not reproduced when any is below. No
    correction for the four tests is described.
- id: fig4b-participation-coefficient-higher-glioma
  statement: The participation coefficient of the structural network differs between groups and is
    higher in glioma patients than in controls.
  source: Results, Comparison of structural network topology and cognitive performance between brain
    tumor patients and controls, paragraph 1; Figure 4B, right
  quote: a significant group difference was found in the participation coefficient ( F (2,33) = 3.94, p
    = 0.029; Fig. 4 B , right). Post hoc (Tukey) testing revealed that participation coefficients
    were higher in glioma patients compared to healthy controls ( p = 0.026)
  statistics:
  - about: three groups
    test: one-way ANOVA
    statistic: F(2,33) = 3.94
    p: 0.029
    n: 11 CON, 14 MEN and 11 GLI
  - about: GLI against CON
    test: post hoc Tukey test
    p: 0.026
    corrected: Tukey
    n: 11 GLI and 11 CON
  criterion: Corrected mean participation coefficient (M1, M5, motion O7), one-way ANOVA on group, then
    Tukey's HSD. Reproduced when the ANOVA has p < 0.05 and GLI is above CON with Tukey p < 0.05, under
    the readings of O7. Partially reproduced when only one of the two tests has p < 0.05 with GLI
    above CON.
- id: fig4b-efficiency-modularity-no-difference
  statement: Global efficiency and modularity of the structural network do not differ between groups.
  source: Results, Comparison of structural network topology and cognitive performance between brain
    tumor patients and controls, paragraph 1; Figure 4B, left and middle
  quote: Group differences in global efficiency and modularity were not significant ( F (2,33) = 0.57, p
    = 0.57 for global efficiency; F (2,33) = 1.26, p = 0.30 for modularity
  statistics:
  - about: global efficiency
    test: one-way ANOVA
    statistic: F(2,33) = 0.57
    p: 0.57
    n: 11 CON, 14 MEN and 11 GLI
  - about: modularity
    test: one-way ANOVA
    statistic: F(2,33) = 1.26
    p: 0.3
    n: 11 CON, 14 MEN and 11 GLI
  criterion: A claim of absence. Corrected global efficiency and modularity (M1, M5, motion O7), one-way
    ANOVA on group for each (M8). Reproduced when both p values are 0.05 or more, not reproduced when
    either is below.
- id: fig5-g-global-efficiency
  statement: Subjects whose structural network has a higher global efficiency need a lower global
    coupling (r = -0.67).
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 1; Figure 5, left
  quote: global efficiency of the structural network was significantly associated with the global
    scaling factor ( t = –4.42, p < 0.001, η 2 = 0.34) ... higher values of global efficiency were
    associated with lower values of both modeling parameters, as illustrated in Fig. 5 (Pearson's r =
    –0.67 and –0.45 for the global coupling parameter and the feedback inhibition control parameter,
    respectively)
  statistics:
  - test: multiple linear regression, coefficient of global efficiency
    statistic: t = -4.42, eta squared = 0.34
    p: 0.001
    p_relation: "<"
    n: 36 subjects
  expected:
    quantity: Pearson r between corrected global efficiency and G over 36 subjects
    value: -0.67
    tolerance: 0.067
  criterion: Regression of G on the three corrected graph metrics over all subjects (M7; M1 to M3, M5,
    simulator O1, motion O7), and the plain Pearson r of G with corrected global efficiency
    (regression_models.R, Figure 5). Reproduced when the coefficient of global efficiency is negative
    with p < 0.05 and r is within tolerance. Partially reproduced when only the coefficient holds.
- id: fig5-j-nontumor-global-efficiency
  statement: In patients, a higher global efficiency goes with lower size-corrected local inhibition in
    non-tumor regions (r = -0.45).
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 1; Figure 5, right
  quote: global efficiency of the structural network was significantly associated with ... the median
    feedback inhibition control parameter across non-tumor regions in brain tumor patients (corrected
    for region size; t = –2.67, p = 0.014, η 2 = 0.25)
  statistics:
  - test: multiple linear regression, coefficient of global efficiency
    statistic: t = -2.67, eta squared = 0.25
    p: 0.014
    n: 25 patients
  expected:
    quantity: Pearson r between corrected global efficiency and size-corrected J non-tumor in patients
    value: -0.45
    tolerance: 0.045
  criterion: Regression of size-corrected J non-tumor on the three corrected graph metrics in the 25
    patients (M7; M1 to M5, simulator O1, size O2, motion O7), and the plain Pearson r with corrected
    global efficiency. Reproduced when the coefficient of global efficiency is negative with p < 0.05
    and r is within tolerance. Partially reproduced when only the coefficient holds.
- id: j-tumor-not-related-to-efficiency
  statement: Global efficiency is not related to local inhibition in the regions directly affected by
    the tumor.
  source: Discussion, Predictors of individual biophysical model parameters, paragraph 5
  quote: decreased global efficiency was found to be related to increased inhibition of excitatory
    neuronal populations in regions distant from the tumor, but not in those directly affected by the
    tumor
  criterion: A claim of absence, for which the paper prints no statistic. Regression of size-corrected
    J tumor on the three corrected graph metrics in the 25 patients (M7, lm_JiTres_GTA in
    regression_models.R; M1 to M5, simulator O1, size O2, motion O7). Reproduced when the coefficient
    of global efficiency has p of 0.05 or more, not reproduced when it is below.
- id: no-modularity-participation-association
  statement: No model parameter is associated with modularity or the participation coefficient.
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 1
  quote: No significant associations were found between the modeling parameters and modularity or
    participation coefficient
  criterion: A claim of absence, for which the paper prints no statistic. The coefficients of modularity
    and participation coefficient in the regressions on the graph metrics (M7; M1 to M5, simulator
    O1, size O2, motion O7) of G in all subjects and of size-corrected J tumor and J non-tumor in
    patients, the parameters the paper reports in this section. Reproduced when all six p values are
    0.05 or more, not reproduced when any is below. The code also fits J brain and the uncorrected J
    values; these are shown as variants.
- id: fig6-reaction-time-j-tumor
  statement: In patients, size-corrected local inhibition in tumor regions is negatively associated
    with reaction time.
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 2; Figure 6, top left
  quote: a significant negative association was found between the median feedback inhibition control
    parameter across tumor regions (corrected for region size) and patients' reaction time ( t = −4.23,
    p = 0.001, η 2 = 0.44)
  statistics:
  - test: multiple linear regression, coefficient of reaction time
    statistic: t = -4.23, eta squared = 0.44
    p: 0.001
    n: 23 patients
  criterion: Regression of size-corrected J tumor on the four corrected cognitive scores in patients
    (M7; M1 to M4, M6, simulator O1, size O2). Reproduced when the coefficient of reaction time is
    negative with p < 0.05. The n of 23 is read from the two patients the Methods say lack scores.
    Figure 6 leaves out PAT31 as an outlier (comment in regression_models.R) while the regression
    keeps it; the regression without PAT31 is shown as a variant. The Discussion says that patients
    who did worse had higher values, which for a slower reaction time would be the opposite sign; the
    Results and the code are followed.
- id: fig6-sustained-attention-j-tumor
  statement: In patients, size-corrected local inhibition in tumor regions is negatively associated
    with sustained attention.
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 2; Figure 6, bottom left
  quote: a significant negative association was found between the median feedback inhibition control
    parameter across tumor regions (corrected for region size) and patients' ... sustained attention (
    t = −2.62, p = 0.018, η 2 = 0.17; Fig. 6 , left)
  statistics:
  - test: multiple linear regression, coefficient of sustained attention
    statistic: t = -2.62, eta squared = 0.17
    p: 0.018
    n: 23 patients
  criterion: The regression of fig6-reaction-time-j-tumor. Reproduced when the coefficient of sustained
    attention is negative with p < 0.05. The paper warns that this link is mainly driven by a few
    outlying observations but does not name them or a rule, so the scatter is shown and no point is
    removed.
- id: fig6-j-nontumor-no-cognition
  statement: Size-corrected local inhibition in non-tumor regions is not associated with reaction time
    or sustained attention.
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 2; Figure 6, right
  quote: In contrast, these associations were absent in non-tumor regions ( t = 1.27, p = 0.222, η 2 =
    0.07 for reaction time; t = 0.61, p = 0.549, η 2 = 0.02 for sustained attention
  statistics:
  - about: reaction time
    test: multiple linear regression, coefficient of reaction time
    statistic: t = 1.27, eta squared = 0.07
    p: 0.222
    n: 23 patients
  - about: sustained attention
    test: multiple linear regression, coefficient of sustained attention
    statistic: t = 0.61, eta squared = 0.02
    p: 0.549
    n: 23 patients
  criterion: A claim of absence. Regression of size-corrected J non-tumor on the four corrected cognitive
    scores in patients (M7; M1 to M4, M6, simulator O1, size O2). Reproduced when both coefficients
    have p of 0.05 or more, not reproduced when either is below.
- id: no-working-memory-association
  statement: No model parameter is associated with working memory capacity (spatial span length).
  source: Results, Modeling parameters are associated with structural network topology and cognitive
    performance, paragraph 2
  quote: No significant associations were found between individual modeling parameters and working memory
    capacity or spatial span length
  criterion: A claim of absence, for which the paper prints no statistic. The coefficient of spatial span
    in the regressions on the four cognitive scores (M7; M1 to M4, M6, simulator O1, size O2) of G in
    all subjects and of size-corrected J tumor and J non-tumor in patients. Reproduced when all three
    p values are 0.05 or more, not reproduced when any is below. The sentence names one measure
    twice, as span length is the working memory score; planning accuracy, the fourth score, may have
    been meant, and its coefficients are shown as a variant.
- id: tr-simulated-fc-similar
  statement: Simulating a subject's BOLD at the other of the two repetition times gives nearly the same
    functional connectivity (average r = 0.97).
  source: Methods, Accounting for Covariates of No Immediate Interest, paragraph 3
  quote: Results showed that the similarity between the upper triangular part of both simulated FC
    matrices per subject was rather high (average Pearson correlation across subject = 0.97, SD =
    0.025)
  expected:
    quantity: mean over subjects of the Pearson r between FC simulated at TR 2.1 s and at TR 2.4 s
    value: 0.97
    tolerance: 0.025
  criterion: The tolerance is the paper's SD. For each subject two simulations at the optimal G (M2, M3,
    simulator O1), one with each TR, and the Pearson r between the upper triangles of the two FC
    matrices. Open, whether the simulated duration changed with TR. Readings (a) 420 s at 2.1 s and
    480 s at 2.4 s, as TVBii_run.sh ties them; (b) the subject's own duration for both. In each the
    last 180 volumes are used, or all that remain after the first 20 when fewer. Reproduced when the
    mean is within tolerance under one reading.
- id: modular-decomposition-stable
  statement: The modular decomposition of the structural networks is stable over repeated runs (average
    stability 90.25%).
  source: Methods, Graph theory analysis, paragraph 2
  quote: Results showed relatively high stability (average across subjects = 90.25%, SD = 7.47%)
  expected:
    quantity: mean over subjects of the stability of the modular decomposition
    value: 90.25
    tolerance: 7.47
    unit: "%"
  criterion: The tolerance is the paper's SD. The 100 partitions per subject of M5 (M1 for the SC). The
    text counts "how often any 2 nodes were grouped within the same module" and averages over nodes;
    the code does not include this step. Readings (a) the share of runs in which a pair is together,
    averaged over all pairs; (b) the same, averaged over the pairs that share a module in the
    partition with the highest Q; (c) the share of runs in which a pair has its more frequent state,
    together or apart, averaged over all pairs. Reproduced when the mean over the 36 subjects is
    within tolerance under one reading.
E
python tools/claims_check.py claims/aerts-2018.yaml paper/10.1523-eneuro.0083-18.2018.txt
grep -nE "—|\brather\b" claims/aerts-2018.yaml; git status --short; awk 'length>104' claims/aerts-2018.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/aerts-2018.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

The file passes the checker. One quote still contains "rather", so I'll cut around it. I'll also check the degrees of freedom I stated in the header.

**Agent calls Bash**

```bash
sed -i '654s/was rather high/was ... high/' claims/aerts-2018.yaml && sed -n 650,656p claims/aerts-2018.yaml
python tools/claims_check.py claims/aerts-2018.yaml paper/10.1523-eneuro.0083-18.2018.txt; grep -ncw rather claims/aerts-2018.yaml
python3 -c "
from math import gamma,pi,sqrt
def p(t,d):
    c=gamma((d+1)/2)/sqrt(d*pi)/gamma(d/2);n=200000;h=(200-t)/n
    return 2*h*sum(c*(1+(t+(i+.5)*h)**2/d)**(-(d+1)/2) for i in range(n))
for t,d in [(4.42,32),(2.67,21),(4.23,18),(2.62,18),(1.27,18),(.61,18)]: print(t,d,round(p(t,d),4))"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/aerts-2018.yaml` with 31 claims. The checker finds every quote and printed p-value or CI bound, with 0 problems. I did not open any dataset files or listings.

**Text read**
- **Paper:** PubMed Central full text (PMC6001263), including Methods, Table 1, legends and the review synthesis. There was no PDF, so I saw no figures.
- **Extended data not supplied:** Table 1-1 is an image that no result is computed from. Extended Data 1 is the code, which I read on GitHub instead:
  - `haerts/The-Virtual-Brain-Tumor-Patient` at `0e720ab`
  - `BrainModes/The-Hybrid-Virtual-Brain` at `84c2b84`

**Counts**

| Item | Claims |
|---|---|
| Total | 31 (30 findings, 1 link to Table 1) |
| With a quote | 31 |
| With statistics | 23 |
| With expected values | 8 |
| With a criterion | 31 |

**Details left open, with the readings named**
- **Simulator:** the binary they ran is not public, and the linked C code is a different (hybrid) version. Readings: another published implementation of the same model, or the linked code with its NMDA terms restored.
- **Region size:** voxel count or volume, or cortical surface area.
- **Tumor against non-tumor regions:** patient regions pooled, all subjects' regions pooled, or one mean per patient and kind of region.
- **Average control parameters (Figure 2A):** one J for all regions, a mean J per region, or J tuned again.
- **TR for average-matrix simulations (Figure 2C):** each subject's own, 2.1 s or 2.4 s.
- **fMRI motion covariate:** mean relative or mean absolute displacement.
- **Single-claim details:** what r = 0.80 is computed over (three readings), how modular stability is defined (three), and the simulated duration when TR is swapped (two).

The code settled several other points, including region size regression without an intercept, median-centred Levene's tests, and the last 180 simulated volumes.

**Missing from the paper**
- **No statistic printed:** three claims of absence have none. They are J tumor with global efficiency, modularity and participation coefficient, and working memory.
- **No significance level stated:** I took 0.05 from how the paper uses its p-values.
- **Not repeatable from the text:** the manual FreeSurfer edits and hand-drawn tumor masks.
- **Left without a claim:** three remarks with no number or method, listed in the file's header.

**Inconsistencies in the paper, noted in the criteria**
- The Discussion's reading of the reaction time result has the opposite sign to the Results. I followed the Results and the code.
- Figure 6 leaves out PAT31 for reaction time, but the regression keeps that patient.
- The working memory sentence names the same measure twice.

## End of run

17 turns, 4 minutes, $1.78 at API prices, result: success.
