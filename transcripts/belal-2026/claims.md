# belal-2026 · claims · run 49088559452

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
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
cd  cat claims/fouke-2025.yaml | head -250; ls papers/datasets/ | grep belal; cat papers/datasets/belal-2026.yaml; wc -c paper/*.txt; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 28,200p claims/fouke-2025.yaml; cat papers/datasets/belal-2026.yaml; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the protocol and format; now reading the paper text.

**Agent calls Bash**

```bash
cd  head -60 claims/chehade-2026.yaml; grep -n "code\|github" claims/chehade-2026.yaml | head
```

```
# Claims for Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann & Chu (2026),
# "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism",
# bioRxiv preprint, doi:10.64898/2026.05.29.728524, tested on DANDI:002042.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-12, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the bioRxiv preprint, version 1, as served by PubMed Central (PMC13252005, flattened
# JATS, paper/10.64898-2026.05.29.728524.txt): main text, Material and Methods, figure legends.
# Supplement 1 (Key Resource Table, xlsx) and Supplement 2 (Supplementary Figure legends 1 to 7,
# docx) are in the same text file. No PDF was supplied; the figures themselves were not seen, so
# what a panel shows is taken from the text, the legends and the Source Data Table.
#
# The legends point to a "Source Data Table" for "Detailed numbers and statistics". It and the
# code are in the paper's Zenodo deposit. The Key Resource Table cites doi:10.5281/zenodo.20213678
# (published 2026); the Data and code availability statement cites doi:10.5281/zenodo.18295485,
# which now resolves to a later version (doi:10.5281/zenodo.24798336, 2026-12-03) made for a
# revised manuscript with another title. Version 20213678, the one contemporary with this text,
# was read. From it were read Readme.docx, "MATLAB codes.zip" (rusboost.m,
# cohen_kappa_within_group.mlx, spectral_clustering_allages.mlx,
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.06.17.732978.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.64898-2026.06.17.732978.txt').read()
i=t.find('Stereotaxic brain surgery')
print(t[i:i+40000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5bcfb9c5-d48f-4364-9d56-a124a8d5852a/tool-results/bxspl03mn.txt"
}
```

```
1	Stereotaxic brain surgery: Mice were anesthetized using a precision isoflurane vaporizer (SomnoSuite, Kent Scientific Corporation), a small-animal anesthesia system specifically designed for rodent procedures. Anesthesia was confirmed by the absence of reflexive responses to toe or tail pinch and the onset of complete immobility, accompanied by a stable respiratory rate of approximately one deep gasp per second, indicative of sufficient isoflurane-induced sedation for surgical manipulation. The animal was then secured in a stereotaxic frame (Model 940, David Kopf Instruments) equipped with a Cunningham adaptor (Harvard Apparatus) to ensure consistent anesthesia delivery throughout the procedure. Following anesthetic induction, perioperative analgesia was provided. Pre-operatively, mice received a single subcutaneous loading dose of meloxicam (2 mg/kg; Meloxivet, Dechra, 5 mg/ml; NDC 17033–051-10), diluted per Northwestern University Center for Comparative Medicine (CCM) veterinary recommendations. The local anesthetic bupivacaine (2 mg/kg; Bupivacaine Hydrochloride Injection, 0.5%, 5 mg/ml, Eugia US; NDC 55150–0250-50) was infiltrated at the incision site. Post-operatively, mice received a single dose of extended-release buprenorphine (1 mg/kg; Buprenorphine ER, 0.5 mg/ml, Wedgewood Connect; NDC 79926–057-17). When buprenorphine ER was unavailable, meloxicam was continued at a maintenance dose of 1 mg/kg every 24 h for 1–2 days. The scalp was then sterilized, the fur removed, and an incision made to expose the skull. A small craniotomy was drilled at the targeted stereotaxic coordinates for the DLS: anterior-posterior (AP) +0.7 mm relative to bregma, medial-lateral (ML) −2.3 mm, and dorsal-ventral (DV) −3.30 mm from the dura. These coordinates were determined using the Allen Mouse Brain Atlas (online version 1, 2008; RRID:SCR_002978; http://mouse.brain-map.org/static/atlas ). For viral injections, approximately 600 nL of adeno-associated virus (AAV) was loaded int
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.64898-2026.06.17.732978.txt').read()
i=t.find('Figure 1. Bath application')
print(t[i:])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5bcfb9c5-d48f-4364-9d56-a124a8d5852a/tool-results/by22ds2pf.txt"
}
```

```
1	Figure 1. Bath application of gabazine reduced ChI-evoked PSCs in SPNs. (a) Schematic of viral injection of Chronos into the DLS of ChAT-Cre X Drd1-tdTomato mouse. (b) Confocal image of a coronal striatal section showing selective expression of Chronos in cholinergic interneurons (green) and tdTomato in dSPNs (orange). (c) Circuit diagram depicting the cholinergic control of GABAergic microcircuit targeting SPNs. (d) Representative PSCs recorded in a dSPN in response to activation of ChIs (whole-field LED, 5 ms) under control conditions and after bath application of gabazine (10 μM). (e) Semi-log box plots of PSC amplitudes in dSPNs (n = 10, 6 animals) and iSPNs (n = 6, 6 animals) showing reduced responses by gabazine (Wilcoxon signed-rank test: dSPN, V = 0, p = 0.00391; iSPN, V = 0, p = 0.03125). (f) Semi-log box plots of charge transfer for the same cells showing reduced charge transfer by gabazine (Wilcoxon signed-rank test: dSPN, V = 55, p = 0.00391; iSPN, V = 21, p = 0.03125). On this and subsequent figures, all relevant scale bars are illustrated and labeled in the corresponding panel. Figure 2. ChI-evoked PSCs were similar in iSPNs and dSPNs. (a) Circuit diagram depicting the cholinergic–GABAergic microcircuit onto SPNs. (b) Representative gabazine-sensitive PSC recorded from a dSPN and (c) iSPN in response to activation of ChIs (whole-field LED, 5 ms), composed of fast- and slow-decaying components. Inset, semi-logarithmic scale. (d) Semi-log box plots of PSC amplitudes and total charge transfer in dSPNs (n = 10, 6 animals) and iSPNs (n = 6, 6 animals) showing no difference between cell types (Wilcoxon rank-sum test: amplitude, W = 42, p = 0.21978; charge transfer, W = 18, p = 0.21978). (e) Scatter plot of slow-decaying versus fast-decaying amplitudes in dSPNs and iSPNs showing consistently larger slow-decaying responses. (f) Semi-log box plots of fitted decay time constants for fast- and slow-decaying components in dSPNs (n = 10, 6 animals) and iSPNs (n =
[... 906 more lines not kept]
```

**Agent**

Full text, Methods, figure legends and supplement (Figs S1 to S6) are present. Next, the paper's analysis code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/vernonclarke/analysis_Belal2026 && cd analysis_Belal2026 && git log -1 --format='%H %ad' && find . -path ./.git -prune -o -type f -print | head -100 && du -sh .
```

```
ff4ef821be97fed85f690779911ce33df5163451 Fri Aug 28 08:51:09 2026 -0500
./.gitignore
./PYTHON instructions.md
./Paper analysis/images/Figure 8 P 40 TH control.tif
./Paper analysis/images/Figure 3 NDNF-FLP X A2a eGFP -Chrimson td tomato.tif
./Paper analysis/images/Figure 1 ChAT-Cre X Drd1-tdTomato-Chronos GFP.tif
./Paper analysis/images/Figure 8 P 40 TH MCI .tif
./Paper analysis/images/Figure 3 NDNF-FLP X A2a eGFP -Chrimson td tomato low mag.tif
./Paper analysis/images/Figure 10 NPY-Cre X Drd1-tdTomato-FLEX-Chronos-GFP.tif
./Paper analysis/Figure 8/xlsx/ChAT-Flp X Ndufs2 fl-fl X DAT-Cre-MCI-PARK full.xlsx
./Paper analysis/Figure 8/xlsx/Control for MCI-Park.xlsx
./Paper analysis/Figure 8/xlsx/Figure 8 amplitude.csv
./Paper analysis/Figure 8/xlsx/Figure 8 statistics.csv
./Paper analysis/Figure 8/xlsx/Figure 8 ctrl.csv
./Paper analysis/Figure 8/xlsx/Figure 8 test single examples.csv
./Paper analysis/Figure 8/xlsx/Figure 8.xlsx
./Paper analysis/Figure 8/xlsx/ChAT-Flp X Ndufs2 fl-fl X DAT-Cre-MCI-PARK.xlsx
./Paper analysis/Figure 8/xlsx/Figure 8 charge transfer.csv
./Paper analysis/Figure 8/xlsx/Figure 8 tau 2 components.csv
./Paper analysis/Figure 8/xlsx/Figure 8 test.csv
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/analysis_Belal2026 && ls; ls "Paper analysis"; find . -path ./.git -prune -o -type f \( -name "*.R" -o -name "*.md" -o -name "*.py" -o -name "*.ipynb" -o -name "*.qmd" \) -print | grep -v "/svg/"
```

```
Curve Fitting Equations.md
Fluorescence Biosensor Imaging instructions.md
LICENSE
Non-linear Curve Fitting instructions.md
PYTHON instructions.md
Paper analysis
Python functions
R functions
README.md
RNAscope instructions.md
RNAscope notebooks
environment.yml
examples
requirements.txt
Figure 1
Figure 10
Figure 11
Figure 2
Figure 3
Figure 3B
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && cat README.md; for f in Figure*/README.md; do echo "=== $f"; cat "$f"; done
```

```
## Processed datasets and figure outputs

**Cholinergic interneuron control of intrastriatal GABAergic circuits targeting spiny
projection neurons is disrupted in Parkinson's disease models**

Belal M, Perez-Rosello T, Guven E.B, Kocaturk S, Xie Z, Ilijic E, Tkatch T, Li J, Dauer W,
Assous M, Tepper J.M, Clarke V.R.J, Surmeier D.J

This folder contains processed data spreadsheets and SVG figure panels generated from the raw
electrophysiology, imaging and in-situ-hybridisation recordings

## Raw data and analysis code availability

- Raw NWB data are available from the DANDI Archive as `DANDI:001832`  
  `https://doi.org/10.48324/dandi.001832/0.260611.2102`

- Analysis code is available on GitHub  
  `https://github.com/vernonclarke/analysis_Belal2026`

- The analysis code is archived on Zenodo  
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis/Figure 1" && wc -l *.R && cat "Figure 1 data processing from downloaded dandiset.R"
```

```
147 Figure 1 analysis.R
  218 Figure 1 data processing from downloaded dandiset.R
  143 Figure 1 graphs.R
  508 total
# ==============================================
# EXTRACT FIGURE 1 SUMMARY DATA FROM DANDI NWB FILES
# ==============================================

rm(list = ls(all = TRUE))
graphics.off()

root_dir <- Sys.getenv('ANALYSIS_ROOT', unset = file.path(if (.Platform$OS.type == 'windows') { user_profile <- Sys.getenv('USERPROFILE'); if (nzchar(user_profile)) user_profile else file.path('C:/Users', Sys.getenv('USERNAME')) } else path.expand('~'), 'Documents', 'Repositories', 'analysis_Belal2026'))

source(file.path(root_dir, 'R functions', 'setup.R'))
load_required_packages(c('jsonlite', 'reticulate', 'readABF', 'yaml'))

env_name <- 'NWBenv'
if (!env_name %in% reticulate::conda_list()$name) {
  reticulate::conda_create(env_name, python_version = '3.11')
  reticulate::conda_install(env_name, packages = c('pip', 'pynwb', 'numpy'), channel = 'conda-forge')
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026" && grep -n "load_nwb_averages" -A60 "R functions/ABF2NWB_functions.R" | head -120; cat "Paper analysis/Figure 1/Figure 1 analysis.R"
```

```
377:load_nwb_averages <- function(nwb_filepath) {
378-  
379-  py$nwb_filepath <- nwb_filepath
380-  
381-  py_run_string("
382-from pynwb import NWBHDF5IO
383-import numpy as np
384-import json
385-
386-io = NWBHDF5IO(nwb_filepath, 'r')
387-nwb = io.read()
388-
389-baseline = float(nwb.processing['icephys']['baseline_duration'].data[0])
390-stim_time = float(nwb.processing['icephys']['stimulation_time'].data[0])
391-samplingIntervalInSec = float(nwb.processing['icephys']['samplingIntervalInSec'].data[0])
392-
393-# Decode level_column_mapping
394-level_mapping_raw = nwb.processing['icephys']['level_column_mapping'].data[:]
395-level_mapping_json = ''.join([chr(int(c)) for c in level_mapping_raw])
396-level_column_mapping = json.loads(level_mapping_json)
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026" && sed -n 437,470p "R functions/ABF2NWB_functions.R"; grep -n "^peak.fun\|^charge_fun\|^load_data2\|peak.fun <-\|charge_fun <-" -r "R functions"
```

```
traces_subset <- level_traces[idx1:nrow(level_traces), , drop = FALSE]
    baselines <- colMeans(traces_subset[1:idx2, , drop = FALSE])
    baseline_corrected <- sweep(traces_subset, 2, baselines)
    rowMeans(baseline_corrected)
  })
  
  colnames(trace_averages) <- level_names
  
  # return as data.frame (analogous to out1$`single examples`[-1])
  as.data.frame(trace_averages)
}


indices2traces <- function(indices, nmax=5) {
  indices <- sort(unique(indices))
  n_indices <- length(indices)
  if (n_indices == 0) return(list())
  # Calculate non-overlapping group sizes (distance from previous index)
  possible_sizes <- sapply(seq_along(indices), function(i) {
    if (i == 1) {
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/R functions" && sed -n 2749,2790p "nNLS functions.R"; sed -n 7775,7840p "nNLS functions.R"
```

```
peak.fun <- function(y, dt, stimulation_time, baseline, smooth=5){
  
  idx1 <- (stimulation_time - baseline) / dt
  idx2 <- baseline / dt

  y1 <- y[idx1:length(y)]

  window_idx <- smooth/dt
  y1 <- y1 - mean(y1[0:idx2])
  return(moving_avg(y1, n = smooth)) 
}



raw_plot <- function(response, dt=0.1, stimulation_time=0, baseline=0, smooth=5, y_abline=0.1, height=5, width=5){

    y <- response

    if (all(is.na(y[(which(!is.na(y))[length(which(!is.na(y)))] + 1):length(y)]))) {
      y <- y[!is.na(y)]
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/R functions" && grep -n "source(\|^peak.fun\|^charge_transfer_fun\|^moving_avg" *.R | head -20
```

```
ABF2NWB_functions.R:1531:peak.fun2 <- function(y, dt, stimulation_time, baseline, detection_window=200, smooth=5){
ABF2NWB_functions.R:1567:moving_avg <- function(y, n = 5) {
nNLS functions.R:2627:moving_avg <- function(y, n = 5) {
nNLS functions.R:2749:peak.fun <- function(y, dt, stimulation_time, baseline, smooth=5){
nNLS functions.R:7751:charge_transfer_fun <- function(x, y, tmax=NULL, fc=300, dt=0.1, baseline=40, filter=TRUE, width=5, height=5, bg='transparent', filename='trace.svg', showplot=FALSE, save=FALSE){
nNLS functions.R:11084:peak.fun2 <- function(y, dt, stimulation_time, baseline, detection_window=200, smooth=5){
setup.R:25:source(file.path(repo_root, 'R functions', 'nNLS functions.R'))
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/R functions" && sed -n 2627,2640p "nNLS functions.R"; sed -n 7751,7775p "nNLS functions.R"; cat setup.R | head -60
```

```
moving_avg <- function(y, n = 5) {
  sign <- sign_fun(y)
  y <- y * sign
  y_length <- length(y)
  result <- rep(NA, y_length)
  
  for (i in 1:y_length) {
    # Determine the start and end indices for the window
    start_idx <- max(1, i - floor(n / 2))
    end_idx <- min(y_length, i + floor(n / 2))
    
    # Calculate the mean for the current window
    result[i] <- mean(y[start_idx:end_idx], na.rm = TRUE)
  }
charge_transfer_fun <- function(x, y, tmax=NULL, fc=300, dt=0.1, baseline=40, filter=TRUE, width=5, height=5, bg='transparent', filename='trace.svg', showplot=FALSE, save=FALSE){

  idx1 <- baseline / dt
  y <- y - mean(y[1:idx1])

  if (filter) {
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026" && sed -n 2640,2650p "R functions/nNLS functions.R"; grep -n "wilcox\|p.adjust\|holm" "Paper analysis/Figure 1/Figure 1 graphs.R"; cat "Paper analysis/Figure 2/Figure 2 ChAT-Cre X tdTomato.R" | head -150
```

```
}
  
  return(max(result) * sign)
}

# load_data2 <- function(wd, name) {
#   # Create the file path
#   file_path <- file.path(wd, paste0(name, '.', 'xlsx'))
  
#   # Load the Excel file
#   workbook <- openxlsx::loadWorkbook(file_path)
49:stats_summary <- MCwilcox(formula=amplitude ~ cell_type*condition + Error(s), df=amplitude_SPN)
86:stats_summary <- rbind(stats_summary, MCwilcox(formula=charge_transfer ~ cell_type*condition + Error(s), df=area_SPN))
# ==============================================
# ANALYSE DATA FROM XLSX FILES
# Performs fits to averaged traces
# ==============================================

rm(list = ls(all = TRUE))
graphics.off()
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && grep -n "MCwilcox\|wilcox\|p.adjust\|holm\|stats_summary <-\|rbind(stats" */*graphs.R | grep -v "^\s*#" | head -60; grep -n "^MCwilcox" -A80 "../R functions/nNLS functions.R" | head -130
```

```
Figure 1/Figure 1 graphs.R:49:stats_summary <- MCwilcox(formula=amplitude ~ cell_type*condition + Error(s), df=amplitude_SPN)
Figure 1/Figure 1 graphs.R:86:stats_summary <- rbind(stats_summary, MCwilcox(formula=charge_transfer ~ cell_type*condition + Error(s), df=area_SPN))
Figure 10/Figure 10 graphs.R:130:stats_summary <- MCwilcox(formula=amplitude ~ cell_type*condition, df=amplitude_SPN)
Figure 10/Figure 10 graphs.R:173:stats_summary <- rbind(stats_summary, MCwilcox(formula=charge_transfer ~ cell_type*condition, df=area_SPN))
Figure 10/Figure 10 graphs.R:214:# MCwilcox(formula=amplitude ~ condition*cell_type, df=amplitude_2component_SPN[amplitude_2component_SPN$kinetics=='fast',])
Figure 10/Figure 10 graphs.R:215:# MCwilcox(formula=amplitude ~ kinetics*cell_type + Error(s), df=amplitude_2component_SPN[amplitude_2component_SPN$condition=='ctrl',-3])
Figure 10/Figure 10 graphs.R:218:stats_summary1 <- MCwilcox(formula=amplitude ~ cell_type*condition, df=amplitude_2component_SPN[amplitude_2component_SPN$kinetics=='fast',])
Figure 10/Figure 10 graphs.R:219:stats_summary1 <- rbind(stats_summary1, MCwilcox(formula=amplitude ~ cell_type*condition, df=amplitude_2component_SPN[amplitude_2component_SPN$kinetics=='slow',]))
Figure 10/Figure 10 graphs.R:337:# MCwilcox(formula=amplitude ~ condition*cell_type, df=area_2component_SPN[area_2component_SPN$kinetics=='fast',])
Figure 10/Figure 10 graphs.R:338:# MCwilcox(formula=amplitude ~ kinetics*cell_type + Error(s), df=area_2component_SPN[area_2component_SPN$condition=='ctrl',-3])
Figure 10/Figure 10 graphs.R:341:stats_summary1 <- rbind(stats_summary1, MCwilcox(formula=charge_transfer ~ cell_type*condition, df=area_2component_SPN[area_2component_SPN$kinetics=='fast',]))
Figure 10/Figure 10 graphs.R:342:stats_summary1 <- rbind(stats_summary1, MCwilcox(formula=charge_transfer ~ cell_type*condition, df=area_2component_SPN[area_2component_SPN$kinetics=='slow',]))
Figure 10/Figure 10 graphs.R:430:stats_summary1 <- rbind(stats_summary1
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026" && sed -n 8700,8900p "R functions/nNLS functions.R" | grep -v "^\s*$" | head -170
```

```
colnames(contr) <- cell.levels
    }
    pairwise.contrast <- apply(contr, 1, function(x){
      nonzero <- sort(as.numeric(x[x!=0]))
      length(nonzero)==2 && all(nonzero==c(-1,1))
    })
    if (any(!pairwise.contrast)){
      stop('each row of contr must contain one -1, one 1 and zeros elsewhere')
    }
    results <- vector('list', nrow(contr))
    for (i in seq_len(nrow(contr))){
      negative.cell <- cell.levels[contr[i,]==-1]
      positive.cell <- cell.levels[contr[i,]==1]
      keep <- cell %in% c(negative.cell, positive.cell)
      test.data <- analysis.data[keep,,drop=FALSE]
      test.data$.cell <- factor(as.character(cell[keep]), levels=c(negative.cell, positive.cell))
      negative.data <- test.data[test.data$.cell==negative.cell,,drop=FALSE]
      positive.data <- test.data[test.data$.cell==positive.cell,,drop=FALSE]
      paired <- FALSE
      if (!is.null(subject_var)){
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis/Figure 9" && cat "xlsx/Figure 9 statistics.csv"; echo; cat "xlsx/Figure 9 additional statistics.csv"; sed -n 195,240p "Figure 9 graphs.R"
```

```
"parameter","comparison","contrast","n","test","alternative","test stat","stat","p value","p adjusted"
"amplitude","within cell_type dSPN (unpaired)","control vs 6OHDA","10 vs 9","Wilcoxon rank sum exact test","two.sided","W",6,0.000649505293468142,0.00259802117387257
"amplitude","within cell_type iSPN (unpaired)","control vs 6OHDA","6 vs 5","Wilcoxon rank sum exact test","two.sided","W",0,0.00432900432900433,0.012987012987013
"amplitude","within condition control (unpaired)","dSPN vs iSPN","10 vs 6","Wilcoxon rank sum exact test","two.sided","W",33,0.792457542457542,1
"amplitude","within condition 6OHDA (unpaired)","dSPN vs iSPN","9 vs 5","Wilcoxon rank sum exact test","two.sided","W",18,0.606393606393606,1
"charge_transfer","within cell_type dSPN (unpaired)","control vs 6OHDA","10 vs 9","Wilcoxon rank sum exact test","two.sided","W",77,0.0076208621100262,0.0228625863300786
"charge_transfer","within cell_type iSPN (unpaired)","control vs 6OHDA","6 vs 5","Wilcoxon rank sum exact test","two.sided","W",30,0.00432900432900433,0.0173160173160173
"charge_transfer","within condition control (unpaired)","dSPN vs iSPN","10 vs 6","Wilcoxon rank sum exact test","two.sided","W",23,0.492257742257742,0.984515484515485
"charge_transfer","within condition 6OHDA (unpaired)","dSPN vs iSPN","9 vs 5","Wilcoxon rank sum exact test","two.sided","W",28,0.518481518481518,0.984515484515485
"tau","within cell_type dSPN (unpaired)","ctrl vs 6OHDA","10 vs 8","Wilcoxon rank sum exact test","two.sided","W",44,0.761826408885232,1
"tau","within cell_type iSPN (unpaired)","ctrl vs 6OHDA","6 vs 4","Wilcoxon rank sum exact test","two.sided","W",11,0.914285714285714,1
"tau","within condition ctrl (unpaired)","dSPN vs iSPN","10 vs 6","Wilcoxon rank sum exact test","two.sided","W",39,0.367632367632368,1
"tau","within condition 6OHDA (unpaired)","dSPN vs iSPN","8 vs 4","Wilcoxon rank sum exact test","two.sided","W",15,0.933333333333333,1
"tau","within cell_type dSPN (unpaired)","ctrl vs 6OHDA","10 vs 9"
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && for f in "Figure 2/xlsx/Figure 2 statistics.csv" "Figure 3/xlsx/Figure 3 statistics.csv" "Figure 8/xlsx/Figure 8 statistics.csv" "Figure 10/xlsx/Figure 10 additional statistics.csv" "Figure 11/xlsx/Figure 11 statistics.csv" "Figure S5/xlsx/Figure S5 statistics.csv"; do echo "== $f"; cut -d, -f1-4,8-10 "$f"; done; ls "Figure 3B/xlsx" "Figure 2/xlsx" "Figure 7/xlsx"
```

```
== Figure 2/xlsx/Figure 2 statistics.csv
"parameter","comparison","contrast","n","stat","p value","p adjusted"
"amplitude","within cell_type (unpaired)","dSPN vs iSPN","10 vs 6",42,0.21978021978022,0.21978021978022
"charge_transfer","within cell_type (unpaired)","dSPN vs iSPN","10 vs 6",18,0.21978021978022,0.21978021978022
"tau","within condition fast (unpaired)","dSPN vs iSPN","10 vs 6",31,0.957792207792208,1
"tau","within condition slow (unpaired)","dSPN vs iSPN","10 vs 6",30,1,1
"tau","within cell_type dSPN (paired)","fast vs slow","10",0,0.001953125,0.00390625
"tau","within cell_type iSPN (paired)","fast vs slow","6",0,0.03125,0.03125
== Figure 3/xlsx/Figure 3 statistics.csv
"parameter","comparison","contrast","n","stat","p value","p adjusted"
"amplitude","within condition (unpaired)","ctrl vs test","7 vs 10",19,0.133072809543398,0.133072809543398
"charge_transfer","within condition (unpaired)","ctrl vs test","7 vs 10",60,0.0135746606334842,0.0135746606334842
"charge_transfer","within kinetics fast (unpaired)","ctrl vs test","7 vs 10",23,0.269847799259564,0.269847799259564
"charge_transfer","within kinetics slow (unpaired)","ctrl vs test","7 vs 10",62,0.00678733031674208,0.0135746606334842
"charge_transfer","within condition ctrl (paired)","fast vs slow","7",0,0.015625,0.015625
"charge_transfer","within condition test (paired)","fast vs slow","10",1,0.00390625,0.0078125
"tau","within kinetics fast (unpaired)","ctrl vs test","7 vs 10",18,0.108802961744138,0.217605923488276
"tau","within kinetics slow (unpaired)","ctrl vs test","7 vs 10",40,0.669066227889757,0.669066227889757
"tau","within condition ctrl (paired)","fast vs slow","7",0,0.015625,0.015625
"tau","within condition test (paired)","fast vs slow","10",0,0.001953125,0.00390625
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis/Figure 7" && grep -v "^\s*#" "Figure 7 analysis and stats.R" | grep -v "^\s*$" | head -150
```

```
rm(list = ls(all = TRUE))
graphics.off()
plotsave <- FALSE
root_dir <- Sys.getenv('ANALYSIS_ROOT', unset = file.path(if (.Platform$OS.type == 'windows') { user_profile <- Sys.getenv('USERPROFILE'); if (nzchar(user_profile)) user_profile else file.path('C:/Users', Sys.getenv('USERNAME')) } else path.expand('~'), 'Documents', 'Repositories', 'analysis_Belal2026'))
source(file.path(root_dir, 'R functions', 'setup.R'))
load_required_packages(c('bayesplot', 'brms', 'lme4', 'parallel', 'robustlmm', 'sciplot'))
identifier <- 'Figure 7'
paths <- make_paths(identifier)
analysis_path <- paths$analysis_path
xlsx_path <- paths$xlsx_path
svg_path <- paths$svg_path
setwd(analysis_path)
name <- 'results'
d <- load_data2(wd=paste0(analysis_path, '/xlsx'), name=name)[[1]]
names(d)[names(d) == "(F1-F0)/F0"] <- "dff"
single_examples <- load_data2(wd=paste0(analysis_path, '/xlsx'), name='single_examples')[[1]]
d$SliceID <- as.numeric(factor(with(d, paste(Animal, Slice, sep = '_'))))
d$Condition <- factor(d$Condition, levels = c('Control', 'MCI-Park'))
options(contrasts=c('contr.sum', 'contr.poly'))
model <- lmerTest::lmer(dff ~ Condition + (1 | SliceID), data = d)
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026" && python3 - <<'EOF'
import json
for p in ["Paper analysis/Figure 7/Figure 7 analysis.ipynb","Paper analysis/Figure 7/Figure 7 reanalysis.ipynb"]:
    nb=json.load(open(p))
    print("=====",p, len(nb['cells']))
    for c in nb['cells']:
        if c['cell_type']=='markdown':
            print("MD:", ''.join(c['source'])[:600])
        else:
            s=''.join(c['source'])
            print("CODE:", s[:1500])
        print('--')
EOF
```

```
===== Paper analysis/Figure 7/Figure 7 analysis.ipynb 16
MD: # Reproducing Figure 7: GRABACh3.0 Acetylcholine Biosensor Analysis

This notebook reproduces Figure 7 from **Belal et al. 2026** 

**Dataset**: DANDI:001832/0.260611.2102

**Analysis approach**:
- **Biosensor**: GRABACh3.0 genetically encoded acetylcholine indicator
- **Stimulation**: Single-pulse electrical stimulation to evoke acetylcholine release

--
MD: ## Figure 7 Analysis Procedure

This notebook reproduces the GRABACh3.0 acetylcholine biosensor analysis for Figure 7 using the downloaded NWB files from `DANDI:001832/0.260611.2102`.

The notebook first finds the repository root by searching upward for `Python functions/master_functions.py`. This means the notebook can be opened from inside `Paper analysis/Figure 7/` or from the repository root, and the helper functions should still load correctly.

All NWB input data are loaded from:

[... 614 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis/Figure 11" && grep -v "^\s*#" RNAscope_analysis.R | grep -v "^\s*$" | grep -n "rlmer\|lmer\|count\|field\|Animal\|sample\|B <-\|set.seed\|hemisphere\|condition\|subset\|cell_type" | head -50
```

```
11:cell_type <- 'NDNF'
12:cell_type <- 'TH'
13:if (cell_type == 'NDNF') {
21:} else if (cell_type == 'TH') {
30:  stop("cell_type must be 'NDNF' or 'TH'")
40:RNAscope_data  <- RNAscope_data[order(RNAscope_data$condition,
41:                                      RNAscope_data$cell_type,
42:                                      RNAscope_data$hemisphere,
45:cell_data <- subset(RNAscope_data, cell_type == cell_marker)
46:stats_summary <- MCwilcox(formula=count ~ condition, df=cell_data)
47:df <- subset(RNAscope_data, cell_type == cell_marker)
48:df$Animal <- sub('^(L\\d+).*', '\\1', as.character(df$slice_id))
49:df$Group <- ifelse(df$hemisphere == 'UL', 'Control', '6OHDA')
50:df$Animal <- factor(df$Animal)
53:df$var <- df$count
55:model <- lmerTest::lmer(var ~ Group + (1 | Animal/field), data = df)
57:lmer_sum <- summary(model)
60:fe$model <- 'lmer: var ~ Group + (1 | Animal/field)'
65:name <- paste0('RNAscope_', cell_type)
70:  df$Animal  <- factor(df$Animal)
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git ls-remote https://github.com/vernonclarke/msNEURON_Belal2026 HEAD; cd analysis_Belal2026 && grep -n "BIC\|mahal\|covMcd" "R functions/nNLS functions.R" | head -15; grep -rn "BIC\|mahal\|outlier" "Paper analysis"/*/*.R | head
```

```
003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4	HEAD
458:    return(list(output = df_output, fits = output$fits, fits.se = output$fits.se, gof = output$gof, AIC = output$AIC, BIC = output$BIC, model.message = output$model.message, sign=sign, traces=traces))
571:#   BIC <- df * log(n) - 2 * loglik
573:#   c(AIC=AIC, BIC=BIC)
584:#   BIC <- k * log(n) - 2 * loglik
586:#   c(AIC=AIC, BIC=BIC)
595:  BIC <- df * log(n) - 2 * loglik
597:  c(AIC=AIC, BIC=BIC)
646:    list(fits=fits, fits.se=fits.se, acceptance.rate=acceptance.rate, MLE.fun.fit=l.fit$fit, MLE.fun.fit.se=l.fit$fit.se, MLE.fun.var=l.fit$var, MLE.fun.int=l.fit$int, MLE.fun.converge=l.fit$converge, MLE.fun.convergence.attempts=attempts, gof=gof.se, AIC=msc[1], BIC=msc[2])
648:    list(fits=fits, fits.se=fits.se, gof=gof.se, AIC=msc[1], BIC=msc[2], model.info=l.fit$converge, model.message=l.fit$converge)
822:  list(fits=fits, fits.se=fits.se, gof=gof.se, AIC=msc[1], BIC=msc[2], model.info=model$info, model.message=model$message)
879:#   BIC <- rep(NA, N.repeat)
893:#       BIC[iii] <- output1$BIC
903:#   list(fits = fits[ind, ], fits.se = fits.se[ind, ], gof = gof.se[ind], AIC = AIC[ind], BIC = BIC[ind], model.info = model.info[ind], model.message = model.message[ind], convergence.attempts = convergence.attempts[ind])
943:#   list(fits=unname(fits), fits.se=unname(fits.se), gof=gof.se, AIC=msc[1], BIC=msc[2], model.info=model$convInfo$stopCode, model.message=model$convInfo$stopMessage)
991:  list(fits=unname(fits), fits.se=unname(fits.se), gof=gof.se, AIC=msc[1], BIC=msc[2], model.info=model$convInfo$stopCode, model.message=model$convInfo$stopMessage)
Paper analysis/Figure 3B/Figure 3B analysis.R:129:out1$BIC < out1a$BIC 
Paper analysis/Figure 3B/Figure 3B analysis.R:130:out2$BIC < out2a$BIC 
Paper analysis/Figure 3B/Figure 3B analysis.R:131:out3$BIC < out3a$BIC 
Paper analysis/Figure 3B/Figure 3B analysis.R:132:out4$BIC < out4a$BIC 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001832/ | python3 -c "import json,sys; d=json.load(sys.stdin); m=d.get('most_recent_published_version') or d.get('draft_version'); print(m.get('name'), m.get('version'))"; curl -s "https://api.dandiarchive.org/api/dandisets/001832/versions/draft/" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/claims_check.py; grep -n "data:" claims/*.yaml | awk '{print $NF}' | sort | uniq -c; grep -n "kind:" claims/*.yaml | awk '{print $NF}' | sort | uniq -c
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

[... 80 more lines not kept]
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
import json;s=json.load(open('schemas/claims.schema.json'));t=json.dumps(s,indent=1);print(t[6000:12000])"
```

```
required": [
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
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,180p claims/chehade-2026.yaml; grep -n "where:" claims/*.yaml | grep -i "github\|simulat\|model" | head -5
```

```
#     group effect is read from frequency ~ group + age + (1 | mouse/age); Fig. 3 uses frequency ~
#     group * age * celltype + (1 | mouse/age) fitted separately for non-reaching and reaching, with
#     the 8 group contrasts (age by cell type) BH-corrected together; Fig. 4E and the CSp version
#     use log(difference); Fig. 4F uses -log(-difference); Fig. 4G, 4H use log(SD); Supp. Fig. 2
#     uses log(AUC); all with (1 | mouse/age). Age-specific group contrasts by emmeans with
#     Kenward-Roger df, then p.adjust "fdr" (Benjamini-Hochberg) across the four ages.
#   - Fig. 7C (Figure7_CoefficientCurvesAnalysis.R): per age and cluster, mgcv gamm of the
#     absolute weight on y ~ group + s(Time, k = 10) + s(Time, by = ordered group, k = 10), random
#     intercept for mouse, corAR1 within mouse, REML; 40 time points from -1 to 1 s; group term
#     p-value; difference curve MitoPark minus control with pointwise 1.96 x SE bands.
#   - The quantile mixed models of Supp. Fig. 3 are not in the deposit; 01_Compute_Correlations.R
#     only computes the pairwise Pearson correlations (cor, complete observations) of the traces of
#     the tdTomato-labelled cells ("red") in the longest reaching period and the longest inactive
#     period, and records the period's length.
#   - The peri-event classification, Ca2+ event detection and denoising were run on the Inscopix
#     IDEAS platform; no code for them is in the deposit.
#
# Data the paper used, as it reports them:
#   - MitoPark mice (DAT-Cre/+; Tfam fl/fl) and littermate controls. The Source Data Table lists
#     up to 15 control and 13 MitoPark mice (Fig. 1B), with fewer at some ages (for example 7 to 13
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && grep -n "detection_window=\|smooth=\|GABAzine'\]\|'GABAzine'\|tmax=\|filter=" */*.R | grep -v "^\s*#" | grep -v "function(" | head -40
```

```
Figure 1/Figure 1 analysis.R:65:      peak.fun(y=y[1:idx], dt=dt, stimulation_time=stimulation_time, baseline=baseline, smooth=smooth)
Figure 1/Figure 1 analysis.R:73:conditions <- c('control', 'GABAzine', 'Mecamylamine')
Figure 1/Figure 1 analysis.R:74:peak_args <- list(stimulation_time=stimulation_time, baseline=baseline, detection_window=250, dt=dt, smooth=50)
Figure 1/Figure 1 analysis.R:78:           baseline=peak_args$baseline, detection_window=peak_args$detection_window, 
Figure 1/Figure 1 analysis.R:79:           dt=peak_args$dt, smooth=peak_args$smooth)))
Figure 1/Figure 1 analysis.R:84:           baseline=peak_args$baseline, detection_window=peak_args$detection_window, 
Figure 1/Figure 1 analysis.R:85:           dt=peak_args$dt, smooth=peak_args$smooth)))
Figure 1/Figure 1 analysis.R:90:  -charge_fun(data_list=dSPN_data, condition=cond, baseline=baseline, filter=FALSE)))
Figure 1/Figure 1 analysis.R:94:  -charge_fun(data_list=iSPN_data, condition=cond, baseline=baseline, filter=FALSE)))
Figure 1/Figure 1 data processing from downloaded dandiset.R:132:      summary[[iii]][[ii]][, 'control'] - summary[[iii]][[ii]][, 'GABAzine'],
Figure 1/Figure 1 graphs.R:43:amplitude_dSPN <- create_df(dSPN_amplitude, levels = list(condition = c('ctrl', 'GABAzine'), cell_type = 'dSPN'))
Figure 1/Figure 1 graphs.R:44:amplitude_iSPN <- create_df(iSPN_amplitude, levels = list(condition = c('ctrl', 'GABAzine'), cell_type = 'iSPN'), 
Figure 1/Figure 1 graphs.R:80:area_dSPN <- create_df(dSPN_area, levels = list(condition = c('ctrl', 'GABAzine'), cell_type = 'dSPN'), var_name = 'charge_transfer')
Figure 1/Figure 1 graphs.R:81:area_iSPN <- create_df(iSPN_area, levels = list(condition = c('ctrl', 'GABAzine'), cell_type = 'iSPN'), var_name = 'charge_transfer',
Figure 1/Figure 1 graphs.R:113:dSPNs_egs <- dSPN_data[[ii]][, colnames(dSPN_data[[ii]]) %in% c('time', 'control', 'GABAzine')]
Figure 1/Figure 1 graphs.R:120:iSPNs_egs <- iSPN_data[[ii]][, colnames(iSPN_data[[ii]]) %in% c('time'
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && grep -n "amplitude <-\|_amplitude <-\|area <-\|_area <-\|peak\b\|peaks <-\|areas <-" "Figure 2/Figure 2 graphs.R" "Figure 9/Figure 9 graphs.R" "Figure 2/Figure 2 ChAT-Cre X tdTomato.R" | head -20; sed -n 100,125p "Figure 3B/Figure 3B data processing from downloaded dandiset.R"
```

```
Figure 2/Figure 2 graphs.R:68:#          A1 τrise τdecay tpeak r20_80 d80_20  delay half_width    area1       A1  τrise  τdecay  tpeak r20_80  d80_20  delay half_width     area1
Figure 2/Figure 2 graphs.R:81:#        A1 τrise τdecay tpeak r20_80 d80_20  delay half_width    area1       A1  τrise  τdecay  tpeak r20_80  d80_20  delay half_width     area1
Figure 2/Figure 2 graphs.R:222:area_2component_SPN$area <- area_2component_SPN$area/1e3
Figure 2/Figure 2 graphs.R:387:#       Afast τrise τdecay tpeak r20_80 d80_20  delay half_width     area    Aslow  τrise  τdecay  tpeak r20_80  d80_20  delay half_width      area
Figure 2/Figure 2 graphs.R:400:#     Afast τrise τdecay tpeak r20_80 d80_20  delay half_width     area    Aslow  τrise  τdecay  tpeak r20_80  d80_20  delay half_width      area
Figure 9/Figure 9 graphs.R:72:#          A1  τrise τdecay  tpeak r20_80 d80_20  delay half_width     area1       A1  τrise  τdecay   tpeak r20_80  d80_20  delay half_width     area1
Figure 9/Figure 9 graphs.R:85:#        A1  τrise τdecay  tpeak r20_80 d80_20  delay half_width   area1       A1   τrise  τdecay   tpeak r20_80  d80_20  delay half_width     area1
Figure 9/Figure 9 graphs.R:97:#         A1 τrise τdecay tpeak r20_80 d80_20  delay half_width    area1       A1  τrise  τdecay  tpeak r20_80  d80_20  delay half_width     area1
Figure 9/Figure 9 graphs.R:106:#        A1  τrise τdecay  tpeak r20_80 d80_20  delay half_width   area1      A1   τrise  τdecay   tpeak r20_80  d80_20  delay half_width    area1
Figure 9/Figure 9 graphs.R:616:#       Afast  τrise τdecay  tpeak r20_80 d80_20  delay half_width      area    Aslow  τrise  τdecay   tpeak r20_80  d80_20  delay half_width      area
Figure 9/Figure 9 graphs.R:629:#     Afast  τrise τdecay  tpeak r20_80 d80_20  delay half_width    area    Aslow   τrise  τdecay   tpeak r20_80  d80_20  delay half_width      area
Figure 9/Figure 9 graphs.R:641:#      Afast τrise τdecay tpeak r20_80 d80_20  delay half_width     area    Aslow  τrise  τd
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/analysis_Belal2026/Paper analysis" && sed -n 20,66p "Figure 2/Figure 2 graphs.R" | grep -v "^#"
```

```
svg_path <- paths$svg_path

if (!dir.exists(svg_path)) {
  dir.create(svg_path, recursive = TRUE)
}
datasets <- c('ChAT-Cre X tdTomato',  # D1 dSPN
            'ChAT-Cre X De eGFP')     # D2 iSPN

datasets_clean <- sub('_nwb$', '', datasets)
datasets2 <- gsub('(?<!\\bX)\\s+|\\s+(?!X\\b)|-', '_', datasets_clean, perl = TRUE)


loaded_objects <- list()

for (ii in 1:length(datasets)) {
  # Get the list of objects in the environment before loading
  objects_before <- ls()
  
  # Load the .RData file
  load(file = file.path(analysis_path, paste0(datasets[ii], '.RData')))
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --depth 1 https://github.com/vernonclarke/msNEURON_Belal2026 && cd msNEURON_Belal2026 && git log -1 --format='%H %ad' && du -sh . && find . -path ./.git -prune -o -type f -print | grep -v "\.svg$\|\.mod$\|\.swc$\|\.json$\|\.pkl\|\.npy\|\.png\|\.c$\|\.o$" | head -60 && cat README.md | head -80
```

```
003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4 Thu Oct 8 15:52:06 2026 -0500
127M	.
./analysis notebooks/sim2257 analysis.ipynb
./analysis notebooks/sim28111 iSPN analysis.ipynb
./analysis notebooks/sim2710 iSPN analysis.ipynb
./analysis notebooks/sim22712 analysis.ipynb
./analysis notebooks/sim2813 dSPN analysis.ipynb
./analysis notebooks/sim2919 iSPN analysis.ipynb
./analysis notebooks/sim28111 dSPN analysis.ipynb
./analysis notebooks/sim29119 iSPN analysis.ipynb
./analysis notebooks/sim29111 dSPN analysis.ipynb
./analysis notebooks/sim2717 iSPN analysis.ipynb
./analysis notebooks/sim2418 iSPN analysis.ipynb
./analysis notebooks/sim2511 iSPN analysis.ipynb
./analysis notebooks/sim2712 iSPN analysis.ipynb
./analysis notebooks/sim2713 iSPN analysis.ipynb
./analysis notebooks/sim2911 dSPN analysis.ipynb
./analysis notebooks/example analysis.ipynb
./analysis notebooks/sim29111 iSPN analysis.ipynb
./analysis notebooks/sim29113 dSPN analysis.ipynb
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/msNEURON_Belal2026 && awk '/## Figure mapping/,/## Downsampling/' README.md | head -80
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/msNEURON_Belal2026 && grep -n -i "figure" README.md | head -50; ls; head -60 simulations.md
```

```
7:It also provides the `Python` code used to analyse the resulting `NEURON + Python` output to generate all graph and figure outputs.
66:- [Figure mapping](#figure-mapping)
68:- [Figure simulations](./simulations.md)
144:The following sections explain the initial set up required and instructions to create simulations subsequently used to generate figures.
305:   Code should run and generate raw data used to generate figures.
307:   If option `save = True` in the Notebook then the raw figures and pickled data are stored in a subdirectory within the main one.
322:├── figure map.json
450:## Figure Mapping
452:The file `figure map.json` links each manuscript figure panel to the simulation notebook, analysis notebook, and simulation identifiers used to generate it.
454:All simulations are run from the notebooks listed below. Each notebook generates a family of simulation output files. The entries below list the simulation IDs used for each figure.
456:- **Figure 4**: iSPN, subthreshold clustered glutamatergic input with fast synaptic or slow extrasynaptic GABAergic input, under control conditions and M<sub>1</sub> receptor activation.  
460:- **Figure 5**: iSPN, suprathreshold clustered glutamatergic input with fast synaptic or slow extrasynaptic GABAergic input, under control conditions and M<sub>1</sub> receptor activation.  
464:- **Figure 6**: dSPN, slow extrasynaptic GABAergic interaction with subthreshold and suprathreshold clustered glutamatergic input, under control conditions and M<sub>1</sub> receptor activation.  
468:- **Figure S1**: Passive membrane properties, morphology, input resistance, conductance density, rheobase, and spike output for dSPN and iSPN models under control conditions and K<sub>v</sub>7 blockade.  
472:- **Figure S2**: iSPN, varying the number of glutamatergic synapses with fixed fast synaptic or slow extrasynaptic GABAergic input, under control conditions and M<sub>1</sub> receptor activation.  
476:- **Figure S3**: iSPN, varying the numb
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/msNEURON_Belal2026 && sed -n 450,490p README.md; head -c 3000 "figure map.json"
```

```
## Figure Mapping

The file `figure map.json` links each manuscript figure panel to the simulation notebook, analysis notebook, and simulation identifiers used to generate it.

All simulations are run from the notebooks listed below. Each notebook generates a family of simulation output files. The entries below list the simulation IDs used for each figure.

- **Figure 4**: iSPN, subthreshold clustered glutamatergic input with fast synaptic or slow extrasynaptic GABAergic input, under control conditions and M<sub>1</sub> receptor activation.  
  Simulation notebooks: `sim225xx downsample.ipynb`, `sim227xx downsample.ipynb`  
  Simulations: `sim2256`, `sim22512`, `sim2257`, `sim22513`, `sim2276`, `sim22712`, `sim2277`, `sim22713`

- **Figure 5**: iSPN, suprathreshold clustered glutamatergic input with fast synaptic or slow extrasynaptic GABAergic input, under control conditions and M<sub>1</sub> receptor activation.  
  Simulation notebooks: `sim281xx downsample.ipynb`, `sim291xx downsample.ipynb`  
  Simulations: `sim2811`, `sim2819`, `sim28111`, `sim28119`, `sim2911`, `sim2919`, `sim29111`, `sim29119`

- **Figure 6**: dSPN, slow extrasynaptic GABAergic interaction with subthreshold and suprathreshold clustered glutamatergic input, under control conditions and M<sub>1</sub> receptor activation.  
  Simulation notebooks: `sim227xx downsample.ipynb`, `sim291xx downsample.ipynb`  
  Simulations: `sim2276`, `sim22712`, `sim2277`, `sim22713`, `sim2911`, `sim2913`, `sim29111`, `sim29113`

- **Figure S1**: Passive membrane properties, morphology, input resistance, conductance density, rheobase, and spike output for dSPN and iSPN models under control conditions and K<sub>v</sub>7 blockade.  
  Simulation notebooks: `passive tune downsample.ipynb`, `passive tune IR downsample.ipynb`  
[... 35 more lines not kept]
```

**Agent**

I have what I need from the paper and both code repositories. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/belal-2026.yaml",
 "content": "# Claims for Belal, Perez-Rosello, Guven, Kocaturk, Xie, Ilijic, Tkatch, Li, Dauer, Assous, Tepper,\n# Clarke & Surmeier (2026), \"Cholinergic interneuron control of GABAergic circuits targeting spiny\n# projection neurons is disrupted in parkinsonian models\", bioRxiv preprint,\n# doi:10.64898/2026.06.17.732978, tested on DANDI:001832.\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-13, protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the bioRxiv preprint, version 1 (posted 22 June 2026), as served by PubMed Central\n# (PMC13320840, flattened text, paper/10.64898-2026.06.17.732978.txt): main text, Methods, figure\n# legends of Figures 1 to 11. Supplement 1 (NIHPP2026.06.17.732978v1-supplement-1.pdf, legends and\n# panels of Figures S1 to S6) is in the same text file and was read there. The PDF of the main\n# figures was not supplied, so what a main panel shows is taken from the text and the legends.\n# Several Results sentences cite panel letters that differ from the legends (Figure 9; see the\n# claims).\n#\n# Code read:\n#   - Analysis code, github.com/vernonclarke/analysis_Belal2026 at commit\n#     ff4ef821be97fed85f690779911ce33df5163451 (archived as doi:10.5281/zenodo.20658501). One folder\n#     per figure (Figures 1, 2, 3, 3B for panels 3g-l, 7, 8, 9, 10, 11 with S6, and S5), each with a\n#     \"data processing from downloaded dandiset\" script that reads the DANDI NWB files, fit\n#     scripts, a \"graphs\" script that runs the tests, the processed spreadsheets and the statistics\n#     tables (README.md per folder). Shared functions are in \"R functions/nNLS functions.R\" and\n#     \"R functions/ABF2NWB_functions.R\"; the imaging and RNAscope helpers are in \"Python functions\".\n#     The NWB files for each figure are found through FigureMappings in the dandiset's\n#     dataset_description/dataset_description.json, as the scripts do.\n#   - Simulation code, github.com/vernonclarke/msNEURON_Belal2026 at commit\n#     003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4 (archived as doi:10.5281/zenodo.20705696). A NEURON\n#     8.2.6 and Python model of an iSPN and a dSPN; \"figure map.json\" and the README list the\n#     simulation identifiers and notebooks for Figures 4 to 6 and S1 to S4. Its notebooks and\n#     outputs were not run or opened beyond the README and the figure map.\n#\n# What the analysis code settles, used below:\n#   - Per-cell traces (load_nwb_averages). For each recording the sweeps of each condition (the\n#     \"level_column_mapping\" in the NWB processing module \"icephys\", for example control and\n#     GABAzine) are baseline-subtracted (mean over the stored baseline_duration before the stored\n#     stimulation_time) and averaged. The gabazine-sensitive PSC is the control average minus the\n#     gabazine average (Figure 1 and Figure 3B data processing scripts). Sampling interval 0.1 ms.\n#   - Peak amplitude (peak.fun, moving_avg). Trace baseline 100 ms before the stimulus; peak is the\n#     extreme of a centred 50-sample (5 ms) moving average within 250 ms of the stimulus (Figure 1\n#     analysis.R, Figure 11 analysis.R). Amplitudes are negative currents; the figures plot\n#     absolute values.\n#   - Charge transfer (charge_transfer_fun). Trapezoid integral of the baseline-subtracted trace\n#     from the end of the baseline to the end of the trace (Figure 1, unfiltered) or to a set time\n#     (tmax 900 ms in Figure 3, 400 ms in Figure 11), sign reversed.\n#   - Two-component fits (analyse_PSC). Each averaged gabazine-sensitive trace is fitted with the\n#     sum of two product functions A(1 - exp(-t/T1))exp(-t/T2) (Methods, Statistics); fast and\n#     slow component peak amplitude, decay T2 and area are taken from the fit. The fit settings\n#     are chosen per recording in each figure's fit scripts (fit window \"fit.limits\", method\n#     BF.LM or MLE, decay limits, latency limit), and the one- against two-component BIC\n#     comparisons are made in the scripts for some recordings (Figures 3B, 8). These per-recording\n#     settings are the paper's and are used as written.\n#   - Tests (MCwilcox). wilcox.test, two-sided, exact when available. With two factors the\n#     function runs the comparisons within each level of each factor and applies Holm's method\n#     separately to the unpaired and the paired tests of one call. So in Figure 9 and 10 the\n#     control against 6-OHDA tests for dSPN and iSPN are adjusted together with the dSPN against\n#     iSPN tests within each condition (four unpaired tests per measure); in Figure 1 the two\n#     paired gabazine tests are adjusted together. The p-values the legends print are these\n#     adjusted values.\n#   - Figure 7 (Figure 7 analysis.ipynb, Figure 7 analysis and stats.R). dF/F per trial with a PMT\n#     background of 144 subtracted and F0 the mean over the 1 s before the stimulus; trials\n#     averaged per ROI (animal, slice, ROI); response is the maximum of the averaged dF/F trace;\n#     robustlmm rlmer(dff ~ Condition + (1 | SliceID)) with sum contrasts; cluster bootstrap over\n#     slices, 9,999 resamples, seed 42; two-sided p = 2 x min(share of estimates < 0, share > 0).\n#   - Figure 11b and S6 (RNAscope_analysis.R). Counts per cell; the unlesioned hemisphere (\"UL\") is\n#     the control group and the lesioned hemisphere the 6-OHDA group, in the same mice; animal from\n#     the slice identifier; rlmer(count ~ Group + (1 | Animal/field)); cluster bootstrap over\n#     animals keeping their fields, 1,999 resamples, seed 42; p as for Figure 7.\n#\n# Data the paper used, as it reports it:\n#   - Ex vivo coronal slices (300 um) of dorsolateral striatum from male mice; whole-cell voltage\n#     clamp at -80 mV, CsMeSO3 internal, room temperature, 10 kHz sampling, 2 kHz filter;\n#     glutamatergic and GABA-B antagonists in the bath; PSCs evoked once per minute by a single\n#     5-ms whole-field LED pulse. SPNs identified by Drd1a-tdTomato (dSPN), Drd2-eGFP or\n#     A2a-eGFP (iSPN).\n#   - Figures 1 and 2: ChAT-Cre x Drd1a-tdTomato and ChAT-Cre x Drd2-eGFP mice, Chronos in ChIs;\n#     control and gabazine (10 uM) in each cell; 10 dSPNs (6 animals), 6 iSPNs (6 animals).\n#   - Figure 3a-f: six-month-old ChAT-Cre x A2a-eGFP mice; GABA-A delta subunit knockdown (gRNA\n#     plus SaCas9 AAVs) against controls (gRNA only); 7 control cells (6 animals), 10 knockdown\n#     cells (6 animals). Results says four weeks after injection, Methods five weeks.\n#   - Figure 3g-l: Ndnf-FlpO x A2a-eGFP mice, Chrimson in NGFIs; one group, no comparison; the\n#     legend gives no n (the code fits 8 recordings).\n#   - Figures 4 to 6 and S1 to S4: simulations only.\n#   - Figure 7: GRAB-ACh3.0 two-photon imaging (21.26 frames/s) in slices from P40 MCI-Park\n#     (DAT-Cre x Ndufs2 fl/fl) and littermate control mice injected at P25; single 1-ms, 0.3 mA\n#     electrical pulse; three trials per ROI. The paper gives no n.\n#   - Figure 8: P40 MCI-Park x ChAT-Flp mice and controls, Chrimson in ChIs; SPNs; TH\n#     immunostaining. The legend gives no n (the code's statistics table has 8 control and 6\n#     MCI-Park cells).\n#   - Figure 9: ChAT-Cre x Drd1a-tdTomato or Drd2-eGFP mice, Chronos in ChIs, unilateral 6-OHDA in\n#     the medial forebrain bundle, four weeks; cylinder test; dSPN control 10 cells (5 animals),\n#     6-OHDA 9 (3); iSPN control 6 (4), 6-OHDA 5 (4).\n#   - Figure 10: NPY-Cre x Drd1a-tdTomato or Drd2-eGFP mice, Chronos in NPY interneurons, 6-OHDA\n#     or not; dSPN control 13 cells (5 animals), 6-OHDA 8 (3); iSPN control 6 (2), 6-OHDA 9 (3).\n#   - Figure 11: RNAscope of Chrnb2 with Ndnf or Th probes in ChAT-Cre mice four weeks after\n#     unilateral 6-OHDA, lesioned against unlesioned side, 39 to 45 cells from four mice per\n#     condition; and ChAT-Cre x Ndnf-FlpO mice, Chronos in ChIs, recordings from NGFIs, control 7\n#     cells (4 animals), 6-OHDA 11 cells (3 animals).\n#   - Figure S5: an independent study (Rutgers and Cardiff authors) in ChAT-ChR2-eYFP mice with\n#     6-OHDA in the SNc, saline on the other side, 32 to 34 C, CsCl internal, 2-ms blue light\n#     every 30 s; 21 control and 21 6-OHDA cells (9 animals each).\n# DANDI:001832 is titled \"Cholinergic interneuron control of intrastriatal GABAergic circuits\n# targeting spiny projection neurons is disrupted in Parkinson's disease models\" and its\n# description says it holds all raw and primary-processed data underlying this study. The Data\n# availability statement says the neurophysiology, imaging and RNAscope data are in it. Whether it\n# holds the TH immunostaining images and the cylinder test scores is the author's to find. Cleaned\n# and summary data are also on Zenodo (doi:10.5281/zenodo.20029446) and in the analysis\n# repository; they are the paper's own processed data and are not the data a claim is tested on.\nschema_version: 2\npaper: doi:10.64898/2026.06.17.732978\nclaims:\n- id: fig1ef-gabazine-reduces-chi-psc\n  statement: Gabazine (10 uM) significantly reduced the amplitude and the charge transfer of\n    ChI-evoked PSCs in both dSPNs and iSPNs.\n  source: Results, Optogenetic stimulation of ChIs evokes a complex synaptic response, paragraph 1;\n    Figure 1e-f\n  quote: The amplitude and the area of the ChI-evoked PSCs were significantly reduced by gabazine in\n    both iSPNs and dSPNs\n  statistics:\n  - about: amplitude, dSPN, control against gabazine\n    test: Wilcoxon signed-rank test\n    statistic: V = 0\n    p: 0.00391\n    corrected: Holm\n    n: 10 dSPNs, 6 animals\n  - about: amplitude, iSPN, control against gabazine\n    test: Wilcoxon signed-rank test\n    statistic: V = 0\n    p: 0.03125\n    corrected: Holm\n    n: 6 iSPNs, 6 animals\n  - about: charge transfer, dSPN, control against gabazine\n    test: Wilcoxon signed-rank test\n    statistic: V = 55\n    p: 0.00391\n    corrected: Holm\n    n: 10 dSPNs, 6 animals\n  - about: charge transfer, iSPN, control against gabazine\n    test: Wilcoxon signed-rank test\n    statistic: V = 21\n    p: 0.03125\n    corrected: Holm\n    n: 6 iSPNs, 6 animals\n  criterion: Per cell, the averaged control and gabazine traces, peak amplitude and charge transfer\n    as in Figure 1 analysis.R (header). For each cell type and measure, a two-sided paired\n    Wilcoxon signed-rank test of control against gabazine, Holm-adjusted across the two cell types\n    within a measure (Methods, Statistics; Figure 1 graphs.R). Reproduced when all four adjusted\n    p-values are below 0.05 with the gabazine values smaller in magnitude; partially reproduced when\n    two or three are.\n- id: fig2d-dspn-ispn-psc-similar\n  statement: The gabazine-sensitive ChI-evoked PSCs in dSPNs and iSPNs did not differ in amplitude\n    or total charge transfer.\n  source: Results, Optogenetic stimulation of ChIs evokes a complex synaptic response, paragraph 2;\n    Figure 2d\n  quote: Interestingly, the PSCs evoked in iSPNs and dSPNs were very similar\n  statistics:\n  - about: amplitude, dSPN against iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 42\n    p: 0.21978\n    n: 10 dSPNs (6 animals) and 6 iSPNs (6 animals)\n  - about: charge transfer, dSPN against iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 18\n    p: 0.21978\n    n: 10 dSPNs (6 animals) and 6 iSPNs (6 animals)\n  criterion: A claim of absence, judged on the paper's test (Figure 2d legend; Figure 2 graphs.R).\n    Per cell, the gabazine-sensitive trace (control minus gabazine); peak amplitude and charge\n    transfer as in the per-cell fit scripts of Figure 2. Two-sided Wilcoxon rank-sum test of dSPN\n    against iSPN for each measure. Reproduced when neither test has p < 0.05; not reproduced when\n    either does. The medians of each group are reported either way.\n- id: fig2e-slow-component-larger\n  statement: In both iSPNs and dSPNs the absolute amplitude of the slow component of the\n    ChI-evoked PSC was typically larger than that of the fast, nominally THI-mediated component.\n  source: Results, Optogenetic stimulation of ChIs evokes a complex synaptic response, paragraph 2;\n    Figure 2e\n  quote: The absolute amplitude of the slow PSC typically was larger than that of the fast, nominally\n    THI-mediated PSC in both iSPNs and dSPNs\n  criterion: The paper reports no test. Fast and slow component amplitudes from the two-component\n    fits of Figure 2 (Figure 2 ChAT-Cre X tdTomato.R and ChAT-Cre X De eGFP.R, settings per\n    recording as written there). Reproduced when, in each cell type, the slow component's absolute\n    amplitude exceeds the fast one's in more than half of the cells. The paired Wilcoxon\n    signed-rank test of fast against slow within each cell type, Holm-adjusted, which Figure 2\n    graphs.R computes (stats_summary1) but the paper does not print, is reported as well.\n- id: fig2f-decay-similar-dspn-ispn\n  statement: The decay time constants of the fast and of the slow components were similar in iSPNs\n    and dSPNs.\n  source: Results, Optogenetic stimulation of ChIs evokes a complex synaptic response, paragraph 2;\n    Figure 2f\n  quote: Furthermore, the PSC decay time constants for the fast and slow components were similar in\n    iSPNs and dSPNs\n  statistics:\n  - about: fast decay time constant, dSPN against iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 31\n    p: 1\n    corrected: Holm\n    n: 10 dSPNs and 6 iSPNs\n  - about: slow decay time constant, dSPN against iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 30\n    p: 1\n    corrected: Holm\n    n: 10 dSPNs and 6 iSPNs\n  criterion: A claim of absence, judged on the paper's test (Figure 2f legend; Figure 2 graphs.R).\n    Decay T2 of each component from the Figure 2 fits; two-sided Wilcoxon rank-sum of dSPN against\n    iSPN for the fast and for the slow component, Holm-adjusted as MCwilcox does. Reproduced when\n    neither adjusted p is below 0.05; not reproduced when either is. Medians are reported.\n- id: disc-fast-slow-decay-order-of-magnitude\n  statement: The decay time constants of the fast and slow components differed by about an order\n    of magnitude in both iSPNs and dSPNs.\n  source: Discussion, paragraph 2; Figure 2f\n  quote: The decay time constants fitted to fast and slow currents differed by approximately an order\n    of magnitude (facilitating their separation) in both iSPNs and dSPNs\n  criterion: Decay T2 of each component from the Figure 2 fits. For each cell type, the ratio of the\n    median slow decay to the median fast decay. \"Approximately an order of magnitude\" is read as a\n    ratio from 5 to 20 (within a factor of two of 10); the per-cell ratio's median is shown as a\n    second reading. Reproduced when the ratio is in that range in both cell types under either\n    reading; partially reproduced when in one.\n- id: disc-relative-amplitudes-similar\n  statement: The relative amplitudes of the fast and slow components did not differ significantly\n    between iSPNs and dSPNs.\n  source: Discussion, paragraph 2; Figure 2e\n  quote: the relative amplitudes of the two components did not significantly differ between iSPNs and\n    dSPNs\n  criterion: A claim of absence; the paper prints no test for it. The test is the paper's test for\n    independent between-group comparisons (Methods, Statistics), a two-sided Wilcoxon rank-sum\n    test of dSPN against iSPN at 0.05. \"Relative amplitude\" is not defined; the readings are (a)\n    the slow amplitude as a fraction of the sum of the two absolute amplitudes, (b) the ratio of\n    slow to fast absolute amplitude, both from the Figure 2 fits. They rank cells the same way, so\n    the test gives one result. Reproduced when p >= 0.05; not reproduced when p < 0.05.\n- id: fig3d-delta-kd-reduces-charge\n  statement: GABA-A delta subunit knockdown in the striatum reduced the total charge transfer of\n    the ChI-evoked PSC in SPNs.\n  source: Results, The slow component of ChI-evoked GABAA currents included those mediated by\n    extrasynaptic receptors, paragraph 1; Figure 3d\n  quote: In these mice, the total charge transfer by ChI-evoked PSCs was reduced\n  statistics:\n  - about: charge transfer, control against delta knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 60\n    p: 0.01357\n    n: 7 control cells (6 animals) and 10 knockdown cells (6 animals)\n  criterion: Per cell, charge transfer of the averaged PSC integrated to 900 ms as in Figure 3\n    CRISPR ctrl analysis.R and KD analysis.R. Two-sided Wilcoxon rank-sum test of control against\n    knockdown (Figure 3 CRISPR graphs.R). Reproduced when p < 0.05 with the knockdown smaller.\n- id: fig3d-delta-kd-amplitude-unchanged\n  statement: GABA-A delta subunit knockdown did not change the peak amplitude of the ChI-evoked\n    PSC.\n  source: Figure 3d legend\n  quote: showing reduced total charge transfer with no change in maximum amplitude\n  statistics:\n  - about: amplitude, control against delta knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 19\n    p: 0.13307\n    n: 7 control cells (6 animals) and 10 knockdown cells (6 animals)\n  criterion: A claim of absence, judged on the paper's test, the two-sided Wilcoxon rank-sum test\n    of peak amplitude, control against knockdown (Figure 3d legend; Figure 3 CRISPR graphs.R).\n    Reproduced when p >= 0.05; not reproduced when p < 0.05. Medians reported.\n- id: fig3e-delta-kd-slow-not-fast\n  statement: Delta subunit knockdown reduced the slow component of the ChI-evoked PSC but not the\n    fast component.\n  source: Results, The slow component of ChI-evoked GABAA currents included those mediated by\n    extrasynaptic receptors, paragraph 1; Figure 3e\n  quote: it became clear that the amplitude of the slow but not the fast component of the PSC was\n    reduced by δ subunit knockdown\n  statistics:\n  - about: fast component charge transfer, control against knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 23\n    p: 0.26985\n    n: 7 control and 10 knockdown cells\n  - about: slow component charge transfer, control against knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 62\n    p: 0.01357\n    corrected: Holm\n    n: 7 control and 10 knockdown cells\n  criterion: The Results say amplitude; the legend of Figure 3e and Figure 3 CRISPR graphs.R test the\n    charge transfer (area) of each fitted component, and the printed statistics are those. Main\n    reading, from the legend and the code - each component's fitted area; two-sided Wilcoxon\n    rank-sum, control against knockdown, per component, Holm-adjusted within the call as MCwilcox\n    does. Second reading, from the Results - each component's fitted peak amplitude, same test.\n    Reproduced when, under a reading, the slow component is significantly smaller in the knockdown\n    (p < 0.05) and the fast component is not (p >= 0.05, judged as a claim of absence). The fast\n    component part is judged on the main reading alone; the second reading is shown.\n- id: fig3f-delta-kd-kinetics-unchanged\n  statement: Delta subunit knockdown did not alter the decay kinetics of the fast or slow\n    components.\n  source: Results, The slow component of ChI-evoked GABAA currents included those mediated by\n    extrasynaptic receptors, paragraph 1; Figure 3f\n  quote: However, the kinetics of the fast and slow components were not altered\n  statistics:\n  - about: fast decay, control against knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 18\n    p: 0.21761\n    corrected: Holm\n  - about: slow decay, control against knockdown\n    test: Wilcoxon rank-sum test\n    statistic: W = 40\n    p: 0.66907\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test (Figure 3f legend; Figure 3 CRISPR\n    graphs.R), two-sided Wilcoxon rank-sum of each component's decay T2, control against\n    knockdown, Holm-adjusted within the call. Reproduced when neither adjusted p is below 0.05.\n- id: fig3jl-ngfi-evoked-psc-slow\n  statement: PSCs evoked in SPNs by optogenetic activation of NDNF-expressing NGFIs were typically\n    larger than 100 pA and dominated by a slow component.\n  source: Results, The slow component of ChI-evoked GABAA currents included those mediated by\n    extrasynaptic receptors, paragraph 2; Figure 3j-k\n  quote: The NGFI-evoked PSCs in SPNs were typically greater than 100 pA and dominated by a slow\n    current\n  criterion: No test; one group (Figure 3B README). Per cell, the gabazine-sensitive trace, peak\n    amplitude and two-component fit as in Figure 3B analysis.R (settings per recording as written,\n    including the recording fitted with a slow component only). Reproduced when the median absolute\n    peak amplitude exceeds 100 pA and the slow component's absolute amplitude exceeds the fast\n    one's in more than half of the cells (a cell with no fast component counts as slow-dominated);\n    partially reproduced when one of the two holds.\n- id: fig3l-ngfi-slow-matches-chi-slow\n  statement: The slow component of the NGFI-evoked PSC was kinetically similar to the slow\n    component of the ChI-evoked PSC.\n  source: Results, The slow component of ChI-evoked GABAA currents included those mediated by\n    extrasynaptic receptors, paragraph 2; Figure 3l\n  quote: dominated by a slow current that was kinetically similar to the slow component deconstructed\n    from ChI-evoked currents\n  depends_on:\n  - fig3jl-ngfi-evoked-psc-slow\n  criterion: The paper names no comparison group or test. The ChI-evoked slow decays are read as\n    those of Figure 2 (dSPN and iSPN pooled, 16 cells), the control of the healthy-mouse\n    experiments; the Figure 3 CRISPR control cells (7) are a second reading. Similarity is judged\n    with the paper's between-group test (Methods, Statistics), a two-sided Wilcoxon rank-sum of\n    slow decay T2, as a claim of absence. Reproduced when p >= 0.05 under the main reading and the\n    NGFI median slow decay lies within the range of the ChI-evoked slow decays; not reproduced\n    otherwise. The second reading is shown.\n- id: fig4cd-fast-gaba-augments-subthreshold\n  statement: In the model iSPN under control conditions, fast distributed GABAergic input that\n    preceded a subthreshold clustered glutamatergic input augmented the glutamatergic\n    depolarization, with a narrow window of modest attenuation when glutamate came first, and no\n    NMDA receptor-dependent dendritic spike at any interval.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 3; Figure\n    4c-d\n  quote: when the glutamatergic input trailed the fast GABAergic synaptic input, it was augmented by\n    the depolarization produced by the opening of GABA A Rs ... NMDAR-dependent dendritic spikes were\n    not observed at any temporal interval in control simulations\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure 4 in \"figure map.json\"\n  criterion: Rerun or read the Figure 4 simulations named in the figure map (control, fast GABA,\n    11 glutamatergic spines, 12 synapses of 1000 pS). With the dendritic PSP amplitude normalized to\n    glutamate alone (Figure 4d), reproduced when the ratio exceeds 1 for some positive Delta t\n    (GABA first), falls below 1 for some negative Delta t, and no dendritic spike occurs at any\n    Delta t in control.\n- id: fig4cd-m1-enhances-fast-gaba-window\n  statement: With simulated M1 receptor modulation (Kir2, Kv4 and Kv7 halved) of the iSPN, fast\n    GABAergic input produced a window of about 60 ms with a several-fold increase in the\n    glutamatergic depolarization, and dendritic spikes occurred also briefly when glutamate led.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 4; Figure\n    4c-d\n  quote: In this state, there was a temporal window of about 60 msec in which there was a several fold\n    increase in the depolarization produced by the glutamatergic synapses\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure 4 in \"figure map.json\"\n  expected:\n    quantity: width of the Delta t window with several-fold enhancement, fast GABA, M1 modulation\n    value: 60\n    tolerance: 6\n    unit: ms\n  criterion: From the Figure 4d simulations with M1 modulation, the window is the span of Delta t\n    over which the dendritic PSP ratio (to glutamate alone) is at least \"several fold\". The\n    threshold is open; readings 2-fold and 3-fold. Reproduced when the width under one reading is\n    within tolerance and at least one negative Delta t gives a dendritic spike.\n- id: figs2-m1-lowers-spike-threshold\n  statement: In the model iSPN with fast or slow GABAergic input, M1 receptor modulation lowered the\n    number of glutamatergic synapses needed for a dendritic spike from 11 to 9.\n  source: Figure S2b and S2d legends; Results, ChI engagement of GIs modulates SPN dendritic\n    integration, paragraphs 4 and 5\n  quote: M1 receptor activation lowers dendritic spike threshold from NGLUT = 11 to 9\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure S2 in \"figure map.json\"\n  expected:\n  - quantity: dendritic spike threshold, control\n    value: 11\n    tolerance: 0\n    unit: glutamatergic synapses\n  - quantity: dendritic spike threshold, M1 modulation\n    value: 9\n    tolerance: 0\n    unit: glutamatergic synapses\n  criterion: Zero tolerance because the simulation is deterministic and the count is an integer.\n    The dendritic spike threshold is the smallest NGLUT giving a dendritic spike in the Figure S2\n    simulations. Reproduced when both thresholds match for the fast and the slow GABA simulations;\n    partially reproduced when they match for one.\n- id: fig4ef-slow-gaba-broad-window\n  statement: Slow, NGFI-like GABAergic input in the model iSPN gave a much longer augmentation\n    window, and with M1 modulation a coincidence window of roughly 200 ms, about three times that\n    of the fast input.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 5; Figure\n    4e-f\n  quote: creating a broad ‘coincidence’ window of roughly 200 msec (~3X that of the fast GABAergic\n    input)\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure 4 in \"figure map.json\"\n  depends_on:\n  - fig4cd-m1-enhances-fast-gaba-window\n  expected:\n  - quantity: coincidence window, slow GABA, M1 modulation\n    value: 200\n    tolerance: 20\n    unit: ms\n  - quantity: ratio of slow to fast coincidence window\n    value: 3\n    tolerance: 0.3\n  criterion: Window measured as in fig4cd-m1-enhances-fast-gaba-window, under the same threshold\n    readings, on the slow GABA simulations (170 receptors of 25 pS). Reproduced when, under one\n    reading, both values are within tolerance; the Delta t grid of the figure is 30 ms, which\n    limits the resolution and is reported.\n- id: fig5d-fast-gaba-suppresses-spikes\n  statement: With suprathreshold clustered glutamatergic input at four sites, fast distributed\n    GABAergic input that trailed the glutamate suppressed somatic spiking over a window of roughly\n    80 ms in the model iSPN, and M1 modulation prevented this suppression.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 6; Figure\n    5c-d\n  quote: there was roughly an 80 msec time window in which a trailing GABAergic input suppressed spike\n    generation; M 1 R modulation blunted this effect and prevented spike suppression\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure 5 in \"figure map.json\"\n  expected:\n    quantity: Delta t window with fewer somatic spikes than glutamate alone, fast GABA, control\n    value: 80\n    tolerance: 8\n    unit: ms\n  criterion: From the Figure 5d simulations, the window is the span of Delta t with fewer somatic\n    spikes than glutamate alone (three spikes, Results). Reproduced when the control window is\n    within tolerance and, with M1 modulation, no Delta t gives fewer spikes than glutamate alone.\n- id: figs3-gaba-synapse-threshold\n  statement: In the model iSPN the GABAergic PSP grew and somatic impedance fell with the number of\n    fast GABAergic synapses; spike inhibition began at about 20 synapses, and M1 modulation removed\n    it even at 50 synapses.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 6; Figure\n    S3a-b\n  quote: the threshold for the inhibition of somatic spiking was about 20 synapses\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure S3 in \"figure map.json\"\n  expected:\n    quantity: number of fast GABAergic synapses at which somatic spiking is first reduced, control\n    value: 20\n    tolerance: 2\n    unit: synapses\n  criterion: From the Figure S3 fast-synapse simulations (Delta t = -30 ms). Reproduced when the\n    threshold is within tolerance, the PSP rises and the impedance falls monotonically with synapse\n    number, and with M1 modulation the spike count equals that with glutamate alone at every\n    synapse number simulated.\n- id: fig5ef-slow-gaba-suppresses-more\n  statement: Slow distributed GABAergic input inhibited dendritic and somatic spikes in the model\n    iSPN more robustly and over a broader window than fast input, including when the GABA preceded\n    the glutamate, and M1 modulation attenuated this inhibition.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 7; Figure\n    5e-f and S3c-d\n  quote: Not surprisingly, the slow GABAergic input more robustly inhibited dendritic and somatic\n    spikes than the more transient, fast GABAergic synapses\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figures 5 and S3 in \"figure\n    map.json\"\n  depends_on:\n  - fig5d-fast-gaba-suppresses-spikes\n  criterion: From the Figure 5d and 5f simulations (40 nS total GABA conductance in both).\n    Reproduced when, in control, the slow input's suppression window is wider than the fast\n    input's, the slow input gives the lower minimum spike count, some negative Delta t (GABA after\n    glutamate onset is positive; negative is GABA first, by the paper's definition t GLUT - t GABA\n    < 0 meaning GABA preceded) reduces spiking, and M1 modulation raises the minimum spike count.\n- id: figs4-dspn-m1-no-effect-fast\n  statement: In the model dSPN, fast GABAergic input boosted subthreshold glutamatergic responses\n    much as in the iSPN, but muscarinic modulation (Kv7 only) did not significantly change the\n    interaction.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 8; Figure\n    S4c-d\n  quote: As a consequence, mAChR signaling did not significantly modify the interaction between the\n    fast GABAergic and glutamatergic inputs\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure S4 in \"figure map.json\"\n  criterion: The simulations are deterministic, so \"not significantly\" has no test. From the Figure\n    S4d simulations, reproduced when the dendritic PSP ratio curves with and without M1 modulation\n    differ by less than 10% of the control ratio at every Delta t and neither condition gives a\n    dendritic spike; the 10% bound is the registry's default tolerance, not the paper's.\n- id: fig6-dspn-slow-gaba\n  statement: In the model dSPN, slow GABAergic input enhanced trailing subthreshold glutamatergic\n    input without a notable effect of M1 modulation, and inhibited suprathreshold spiking most when\n    the GABA PSP slightly trailed the glutamate (5 to 20 ms), with only modest attenuation by M1\n    modulation.\n  source: Results, ChI engagement of GIs modulates SPN dendritic integration, paragraph 9; Figure\n    6c-f\n  quote: but was most profound when the slow GABAergic PSP slightly trailed the glutamatergic input\n    (5–20 msec)\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure 6 in \"figure map.json\"\n  expected:\n    quantity: range of Delta t (t GLUT - t GABA, glutamate first is negative) with the lowest spike\n      count\n    value: -12.5\n    tolerance: 8.25\n    unit: ms\n  criterion: The range 5 to 20 ms of GABA after glutamate is Delta t from -20 to -5 ms; with the\n    protocol's widening by 10% of each bound, -22 to -4.5 ms (value and tolerance above encode that\n    interval). Reproduced when the Delta t of the minimum spike count in control lies in it, the\n    subthreshold PSP ratio exceeds 1 for some positive Delta t, and with M1 modulation the minimum\n    spike count is no lower than in control.\n- id: figs1-model-rheobase\n  statement: The model iSPN had a lower rheobase than the model dSPN (129 against 155 pA).\n  source: Figure S1 legend, panels d and l\n  quote: increased excitability / reduced rheobase (iSPN vs dSPN: +129 pA vs +155 pA)\n  data: elsewhere\n  where: GitHub vernonclarke/msNEURON_Belal2026 at commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4\n    (Zenodo doi:10.5281/zenodo.20705696); simulations listed for Figure S1 in \"figure map.json\"\n  expected:\n  - quantity: iSPN rheobase\n    value: 129\n    tolerance: 12.9\n    unit: pA\n  - quantity: dSPN rheobase\n    value: 155\n    tolerance: 15.5\n    unit: pA\n- id: fig7c-ach-release-elevated-mcipark\n  statement: Electrically evoked ACh release, measured with GRAB-ACh3.0, was larger in DLS slices\n    from prodromal (P40) MCI-Park mice than in controls.\n  source: Results, In models of early-stage PD, ChI release of ACh was elevated, paragraph 2; Figure\n    7c\n  quote: Although similar in kinetics, the amplitude of the ACh transient was significantly larger in\n    prodromal MCI-Park striata\n  statistics:\n  - test: robust linear mixed-effects model, cluster bootstrap\n    p: 0.04620\n    n: not given in the paper; 9,999 bootstrap resamples\n  criterion: dF/F and peak per ROI, and the model and bootstrap, as in Figure 7 analysis.ipynb and\n    Figure 7 analysis and stats.R (header). Reproduced when the MCI-Park fixed effect is positive\n    with bootstrap p < 0.05. The Methods' imaging paragraph names an unpaired t-test on the ROI\n    values; it is shown as a variant, as is the non-robust lmer.\n- id: fig7b-ach-transient-time-course\n  statement: The evoked GRAB-ACh3.0 response rose rapidly and returned to baseline within a few\n    seconds in both control and MCI-Park slices.\n  source: Results, In models of early-stage PD, ChI release of ACh was elevated, paragraph 2; Figure\n    7b\n  quote: The evoked fluorescence response rose rapidly and fell back to baseline within a few seconds\n    in both control and prodromal MCI-Park striata\n  criterion: No measure is given. ROI-averaged dF/F traces as in Figure 7 analysis.ipynb, averaged\n    over ROIs per group. \"Fell back to baseline within a few seconds\" is read as the group trace\n    falling below (a) 10% of its peak, or (b) two SDs of its 1-s pre-stimulus baseline, within 5 s\n    of the stimulus (acquisition lasts at least 5 s after it, Methods). Reproduced when, under one\n    reading, this holds in both groups.\n- id: fig8a-mcipark-th-loss\n  statement: At P40, striatal TH immunoreactivity is virtually absent in MCI-Park mice.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 1; Figure 8a\n  quote: In these prodromal MCI-Park mice, striatal expression of tyrosine hydroxylase (TH) is\n    virtually gone\n  criterion: The paper shows example sections and no quantification. If the dandiset holds the TH\n    images, the mean background-subtracted TH fluorescence over the striatum of the MCI-Park\n    section, relative to the control section imaged alike, is computed; \"virtually gone\" is read\n    as below 10% of control. Reproduced when it is.\n- id: fig8d-mcipark-chi-psc-reduced\n  statement: In prodromal MCI-Park mice, ChI stimulation evoked significantly smaller PSCs in SPNs,\n    in both peak amplitude and total charge transfer, than in controls.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 2; Figure 8d\n  quote: Unexpectedly, optogenetic stimulation of ChIs in tissue from prodromal MCI-Park mice produced\n    significantly smaller PSCs (both peak and total charge transfer) in SPNs than the same\n    stimulation did in controls\n  statistics:\n  - about: amplitude, control against MCI-Park\n    test: Wilcoxon rank-sum test\n    statistic: W = 0\n    p: 0.00067\n    n: not given in the legend; 8 control and 6 MCI-Park cells in the code's statistics table\n  - about: charge transfer, control against MCI-Park\n    test: Wilcoxon rank-sum test\n    statistic: W = 48\n    p: 0.00067\n    n: not given in the legend; 8 control and 6 MCI-Park cells in the code's statistics table\n  criterion: Per cell, peak amplitude and charge transfer as in Figure 8 ctrl.R and test.R; two-sided\n    Wilcoxon rank-sum, control against MCI-Park (Figure 8 graphs.R). Reproduced when both p < 0.05\n    with MCI-Park smaller; partially reproduced when one.\n- id: fig8e-mcipark-both-components-smaller\n  statement: Both the fast and the slow components of the ChI-evoked PSC were significantly smaller\n    in MCI-Park SPNs.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 2; Figure 8e\n  quote: the amplitude of both fast and slow components of the PSC were significantly smaller in\n    prodromal MCI-Park SPNs\n  criterion: The paper prints no test. Fast and slow fitted amplitudes from Figure 8 ctrl.R and\n    test.R; the test Figure 8 graphs.R runs (stats_summary1, MCwilcox amplitude by condition and\n    kinetics), a two-sided Wilcoxon rank-sum of control against MCI-Park within each component,\n    Holm-adjusted with the other unpaired tests of the call. Reproduced when both components are\n    significantly smaller (adjusted p < 0.05); partially reproduced when one is.\n- id: fig8f-mcipark-kinetics-unchanged\n  statement: The decay kinetics of the ChI-evoked PSC components were unchanged in MCI-Park mice.\n  source: Figure 8f legend; Results, In PD models, ChI activation of GI circuits coupled to SPNs was\n    disrupted, paragraph 2\n  quote: Semi-log box plots of decay time constants in control and MCI-Park conditions showing no\n    change in kinetics\n  statistics:\n  - about: fast decay, control against MCI-Park\n    test: Wilcoxon rank-sum test\n    statistic: W = 15\n    p: 0.56477\n    corrected: Holm\n  - about: slow decay, control against MCI-Park\n    test: Wilcoxon rank-sum test\n    statistic: W = 29\n    p: 0.57276\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test, two-sided Wilcoxon rank-sum of each\n    component's decay T2, control against MCI-Park, Holm-adjusted as in Figure 8 graphs.R (one\n    MCI-Park cell has a slow component only). Reproduced when neither adjusted p is below 0.05.\n- id: fig9-cylinder-test-lesion\n  statement: Mice with successful 6-OHDA lesions used the impaired (contralateral) forelimb for 5 to\n    30% of wall contacts in the cylinder test, and mice with strong asymmetry (below 30%) had a\n    profound loss of striatal TH immunoreactivity.\n  source: Methods, 6-OHDA lesioning; Results, In PD models, ChI activation of GI circuits coupled to\n    SPNs was disrupted, paragraph 3; Figure 9b\n  quote: Mice with successful 6-OHDA lesions typically showed impaired limb usage ranging from 5% to\n    30%\n  expected:\n    quantity: contralateral forelimb use in lesioned mice, range 5 to 30% widened by 10% of each\n      bound\n    value: 18.75\n    tolerance: 14.25\n    unit: percent\n  criterion: The value and tolerance encode the interval 4.5 to 33%. If the dandiset holds the\n    cylinder scores of the lesioned mice, the percentage is contralateral over all forelimb\n    contacts (Methods; whether contacts with both paws count in the denominator is open, readings\n    with and without them). Reproduced when, under one reading, the scores of the lesioned mice\n    whose recordings enter Figures 9 to 11 lie in the interval, \"typically\" read as at least\n    three quarters of them.\n- id: fig9e-6ohda-chi-psc-amplitude-reduced\n  statement: After 6-OHDA lesion, ChI stimulation evoked much smaller GABAergic PSCs in both dSPNs\n    and iSPNs.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 3; Figure 9e\n  quote: In agreement with the experiments in MCI-Park mice, optogenetic stimulation of ChIs in ex\n    vivo brain slices from lesioned mice produced much smaller GABAergic PSCs in both iSPNs and dSPNs\n  statistics:\n  - about: amplitude, dSPN, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 6\n    p: 0.00260\n    corrected: Holm\n    n: control 10 cells (5 animals), 6-OHDA 9 cells (3 animals)\n  - about: amplitude, iSPN, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 0\n    p: 0.01299\n    corrected: Holm\n    n: control 6 cells (4 animals), 6-OHDA 5 cells (4 animals)\n  criterion: Per cell, gabazine-sensitive peak amplitude as in the Figure 9 per-condition fit\n    scripts; two-sided Wilcoxon rank-sum, control against 6-OHDA, per cell type, Holm-adjusted\n    over the four unpaired tests of the call (Figure 9 graphs.R). Reproduced when both adjusted p <\n    0.05 with 6-OHDA smaller; partially reproduced when one.\n- id: fig9f-6ohda-chi-psc-charge-reduced\n  statement: After 6-OHDA lesion, the total charge transfer of ChI-evoked PSCs was reduced in both\n    dSPNs and iSPNs.\n  source: Figure 9f legend; statistics printed in the Figure 9g legend\n  quote: Semi-log box plots of total charge transfer for the same cells showing reduced responses\n    after 6-OHDA\n  statistics:\n  - about: charge transfer, dSPN, control against 6-OHDA (printed under panel g)\n    test: Wilcoxon rank-sum test\n    statistic: W = 77\n    p: 0.02286\n    corrected: Holm\n    n: control 10 cells, 6-OHDA 9 cells\n  - about: charge transfer, iSPN, control against 6-OHDA (printed under panel g)\n    test: Wilcoxon rank-sum test\n    statistic: W = 30\n    p: 0.01732\n    corrected: Holm\n    n: control 6 cells, 6-OHDA 5 cells\n  criterion: The legend prints no test under panel f and prints W = 77 and W = 30 under the scatter\n    of panel g. The code's statistics table (Figure 9/xlsx/Figure 9 statistics.csv) gives exactly\n    these values for total charge transfer, so they are recorded here. Per cell, charge transfer\n    as in the Figure 9 fit scripts; test and adjustment as in fig9e. Reproduced when both adjusted p\n    < 0.05 with 6-OHDA smaller; partially reproduced when one.\n- id: fig9g-6ohda-both-components-smaller\n  statement: After 6-OHDA lesion both the fast and the slow components of the ChI-evoked PSC were\n    smaller.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 3 (cites Fig. 9h); Figure 9g legend\n  quote: Both the fast and slow components of the PSC were smaller in 6-OHDA lesioned striata\n  criterion: The Results cite Fig. 9h, but the component amplitudes are the scatter of panel g\n    (legend), and the statistics printed there are those of total charge transfer (see fig9f). The\n    paper thus gives no test of the components. The test is the one Figure 9 graphs.R runs\n    (stats_summary1) - fast and slow fitted amplitudes, two-sided Wilcoxon rank-sum, control\n    against 6-OHDA within each cell type, Holm-adjusted over the four unpaired tests per component\n    (Figure 9 additional statistics.csv). Reproduced when all four (two components, two cell types)\n    are significant with 6-OHDA smaller; partially reproduced when the components are smaller in\n    one cell type only or one component in both. The component charge transfers, which the same\n    script tests, are shown as a variant.\n- id: fig9h-6ohda-kinetics-unchanged\n  statement: The decay kinetics of the ChI-evoked PSC components were not discernibly changed by\n    6-OHDA lesion.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 3 (cites Fig. 9i); Figure 9h legend\n  quote: but the kinetics of the responses were not discernibly different\n  statistics:\n  - about: fast decay, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 44\n    p: 1\n    corrected: Holm\n  - about: fast decay, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 11\n    p: 1\n    corrected: Holm\n  - about: slow decay, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 48\n    p: 1\n    corrected: Holm\n  - about: slow decay, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 17\n    p: 1\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test (Figure 9h legend; Figure 9 graphs.R),\n    two-sided Wilcoxon rank-sum of decay T2, control against 6-OHDA, per component and cell type,\n    Holm-adjusted per component over the four unpaired tests of the call. Cells with one fitted\n    component enter that component only. Reproduced when no adjusted p is below 0.05.\n- id: figs5-independent-6ohda-reduced\n  statement: In an independent study (ChAT-ChR2-eYFP mice, 6-OHDA in the SNc), ChI-evoked PSCs in\n    SPNs were also reduced in amplitude and charge transfer after the lesion.\n  source: Results, In PD models, ChI activation of GI circuits coupled to SPNs was disrupted,\n    paragraph 3; Figure S5d\n  quote: Semi-log box plots of PSC amplitude and charge transfer in SPNs (control: n = 21, 9 animals;\n    6-OHDA: n = 21, 9 animals) showing reduced responses after 6-OHDA\n  statistics:\n  - about: amplitude, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 39\n    p: 6.3e-7\n    n: 21 control cells (9 animals), 21 6-OHDA cells (9 animals)\n  - about: charge transfer, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 404\n    p: 4.3e-7\n    n: 21 control cells (9 animals), 21 6-OHDA cells (9 animals)\n  criterion: Per cell, peak amplitude and charge transfer as in Figure S5 ctrl.R and 6OHDA.R; two-sided\n    Wilcoxon rank-sum, control against 6-OHDA (Figure S5 graphs.R). Reproduced when both p < 0.05\n    with 6-OHDA smaller.\n- id: figs5-independent-kinetics-unchanged\n  statement: In the independent study the decay kinetics of the fast and slow components were not\n    changed by 6-OHDA.\n  source: Figure S5f legend\n  quote: box plots of fast and slow decay time constants in SPNs showing no change in kinetics\n  statistics:\n  - about: fast decay\n    test: Wilcoxon rank-sum test\n    statistic: W = 240\n    p: 0.31292\n    corrected: Holm\n  - about: slow decay\n    test: Wilcoxon rank-sum test\n    statistic: W = 188\n    p: 0.76828\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test (Figure S5f legend; Figure S5 graphs.R),\n    two-sided Wilcoxon rank-sum of each component's decay, Holm-adjusted. Reproduced when neither\n    adjusted p is below 0.05.\n- id: fig10ef-npy-psc-unchanged\n  statement: PSCs evoked in dSPNs and iSPNs by optogenetic activation of NPY interneurons (LTSIs and\n    NGFIs) were not changed in amplitude or charge transfer by 6-OHDA lesion.\n  source: Results, Coupling of GIs to SPNs was not altered in PD models, paragraph 1; Figure 10e-f\n  quote: Somewhat surprisingly, the PSCs evoked in iSPNs and dSPNs by optogenetic activation of LTSIs\n    and NGFIs were unaltered by the 6-OHDA lesion\n  statistics:\n  - about: amplitude, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 55\n    p: 1\n    corrected: Holm\n    n: control 13 cells (5 animals), 6-OHDA 8 cells (3 animals)\n  - about: amplitude, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 40\n    p: 0.57862\n    corrected: Holm\n    n: control 6 cells (2 animals), 6-OHDA 9 cells (3 animals)\n  - about: charge transfer, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 30\n    p: 0.36376\n    corrected: Holm\n  - about: charge transfer, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 8\n    p: 0.10230\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test (Figure 10e-f legends; Figure 10\n    graphs.R), two-sided Wilcoxon rank-sum, control against 6-OHDA, per cell type and measure,\n    Holm-adjusted over the four unpaired tests of each call. Reproduced when no adjusted p is below\n    0.05; not reproduced when any is. Medians reported.\n- id: fig10g-npy-components-unchanged\n  statement: After 6-OHDA lesion, the fast (largely LTSI) and slow (NGFI) components of NPY\n    interneuron-evoked PSCs were similar in amplitude and charge transfer to controls.\n  source: Results, Coupling of GIs to SPNs was not altered in PD models, paragraph 1; Figure 10g\n  quote: Both the fast component, which was largely attributable to LTSIs, and the slow component,\n    which was NGFI-dependent, were similar in amplitude and charge transfer\n  criterion: A claim of absence; the paper prints no test for the components. The test is the one\n    Figure 10 graphs.R runs (stats_summary1) - fitted fast and slow amplitudes and charge\n    transfers, two-sided Wilcoxon rank-sum, control against 6-OHDA within each cell type,\n    Holm-adjusted over the four unpaired tests of each call. Reproduced when no adjusted p for a\n    control against 6-OHDA comparison is below 0.05; not reproduced when any is.\n- id: fig10h-npy-kinetics-unchanged\n  statement: The decay kinetics of the fast and slow components of NPY interneuron-evoked PSCs were\n    not changed by 6-OHDA lesion.\n  source: Results, Coupling of GIs to SPNs was not altered in PD models, paragraph 1; Figure 10h\n  quote: In agreement with this conclusion, the kinetics of the fast and slow components of the PSC\n    were unaltered by lesioning\n  statistics:\n  - about: fast decay, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 34\n    p: 0.84104\n    corrected: Holm\n  - about: fast decay, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 26\n    p: 1\n    corrected: Holm\n  - about: slow decay, dSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 33\n    p: 0.73867\n    corrected: Holm\n  - about: slow decay, iSPN\n    test: Wilcoxon rank-sum test\n    statistic: W = 23\n    p: 1\n    corrected: Holm\n  criterion: A claim of absence, judged on the paper's test (Figure 10h legend; Figure 10 graphs.R),\n    two-sided Wilcoxon rank-sum of decay T2, control against 6-OHDA, per component and cell type,\n    Holm-adjusted as there. Reproduced when no adjusted p is below 0.05.\n- id: fig11b-beta2-reduced-ndnf\n  statement: Chrnb2 (nAChR beta2 subunit) mRNA grain counts in NDNF-expressing NGFIs were modestly\n    but significantly reduced on the 6-OHDA-lesioned side.\n  source: Results, The attenuation in ChI coupling was attributable to suppression of GI nAChRs,\n    paragraph 1; Figure 11b\n  quote: Grain counts for the β2 subunit probe were modestly, but significantly, reduced in tissue\n    from 6-OHDA lesioned mice\n  statistics:\n  - test: robust linear mixed-effects model, cluster bootstrap\n    p: 0.00400\n    n: 39 to 45 cells per condition from four mice; 1,999 bootstrap resamples\n  criterion: Per-cell Chrnb2 counts in NDNF cells, lesioned against unlesioned side; model and\n    bootstrap as in RNAscope_analysis.R (header). Reproduced when the 6-OHDA fixed effect is\n    negative with bootstrap p < 0.05. The counts are manual (Methods); the dandiset's counts are\n    used as deposited and are not recounted.\n- id: figs6-beta2-reduced-th\n  statement: Chrnb2 mRNA counts in TH-expressing interneurons were also reduced after 6-OHDA lesion.\n  source: Figure S6b legend\n  quote: demonstrating reduced expression following 6-OHDA\n  statistics:\n  - test: robust linear mixed-effects model, cluster bootstrap\n    p: 0.0005\n    p_relation: \"<\"\n    n: 1,999 bootstrap resamples\n  criterion: As fig11b-beta2-reduced-ndnf for the TH cells. Reproduced when the 6-OHDA fixed effect\n    is negative with bootstrap p < 0.05.\n- id: figs6-beta2-reduction-similar-th-ndnf\n  statement: The reduction in beta2 subunit expression was similar in NDNF and TH interneurons.\n  source: Results, The attenuation in ChI coupling was attributable to suppression of GI nAChRs,\n    paragraph 1; Figure S6\n  quote: The reduction in β2 subunit expression was similar in NDNF and TH interneurons\n  depends_on:\n  - fig11b-beta2-reduced-ndnf\n  - figs6-beta2-reduced-th\n  criterion: The paper gives no test. Readings, (a) the relative reduction (fixed effect divided by\n    the control-side mean) in TH cells is within a factor of two of that in NDNF cells, (b) in a\n    combined robust mixed model of both cell types with a group by cell type interaction, fitted\n    and bootstrapped as in RNAscope_analysis.R, the interaction is not significant at 0.05.\n    Reproduced when both readings hold; partially reproduced when one does.\n- id: fig11f-ngfi-chi-charge-reduced-amplitude-not\n  statement: In NGFIs, ChI-evoked PSCs after 6-OHDA lesion had a significantly smaller total charge\n    transfer but no significant reduction in peak amplitude.\n  source: Results, The attenuation in ChI coupling was attributable to suppression of GI nAChRs,\n    paragraph 2; Figure 11f\n  quote: Although the peak current evoked by stimulation of ChIs was not significantly reduced, the\n    total charge transfer was\n  statistics:\n  - about: amplitude, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 17\n    p: 0.05556\n    n: control 7 cells (4 animals), 6-OHDA 11 cells (3 animals)\n  - about: charge transfer, control against 6-OHDA\n    test: Wilcoxon rank-sum test\n    statistic: W = 68\n    p: 0.00591\n    n: control 7 cells (4 animals), 6-OHDA 11 cells (3 animals)\n  criterion: Per cell, peak amplitude (5-ms moving average within 250 ms) and charge transfer to 400\n    ms, as in Figure 11 analysis.R; two-sided Wilcoxon rank-sum, control against 6-OHDA (Figure 11\n    graphs.R). The amplitude part is a claim of absence judged on this test. Reproduced when charge\n    transfer is significantly smaller (p < 0.05) and amplitude is not (p >= 0.05); partially\n    reproduced when only the charge transfer part holds.\n- id: fig11-ngfi-currents-decay-faster\n  statement: After 6-OHDA lesion, ChI-evoked currents in NGFIs decayed more rapidly.\n  source: Results, The attenuation in ChI coupling was attributable to suppression of GI nAChRs,\n    paragraph 2; Figure 11d-e\n  quote: the total charge transfer was, as the currents decayed more rapidly\n  depends_on:\n  - fig11f-ngfi-chi-charge-reduced-amplitude-not\n  criterion: The paper gives no measure or test of decay, and Figure 11 analysis.R fits no time\n    constants. Readings, (a) charge transfer divided by absolute peak amplitude per cell (an\n    effective decay time), (b) the decay T2 of a single product-function fit per cell, fitted as in\n    the SPN analyses with the analyse_PSC function. The test is the paper's between-group test, a\n    two-sided Wilcoxon rank-sum, control against 6-OHDA. Reproduced when, under a reading, the\n    6-OHDA cells decay faster with p < 0.05; the outcome rests on the reading.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Fixing two problems found on re-reading: the paper's Delta t sign convention is internally inconsistent (affects fig5ef), and the Fig 6 interval encoding was off.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/belal-2026.yaml",
 "old_string": "  criterion: From the Figure 5d and 5f simulations (40 nS total GABA conductance in both).\n    Reproduced when, in control, the slow input's suppression window is wider than the fast\n    input's, the slow input gives the lower minimum spike count, some negative Delta t (GABA after\n    glutamate onset is positive; negative is GABA first, by the paper's definition t GLUT - t GABA\n    < 0 meaning GABA preceded) reduces spiking, and M1 modulation raises the minimum spike count.",
 "new_string": "  criterion: From the Figure 5d and 5f simulations (40 nS total GABA conductance in both). The\n    paper's sign of Delta t is inconsistent (see the header note on Delta t), so \"GABA preceded the\n    glutamate\" is judged as suppression on the side of Delta t = 0 where the fast input in Figure\n    5d gave none. Reproduced when, in control, the slow input's suppression window is wider than\n    the fast input's, the slow input gives the lower minimum spike count, the slow window extends\n    to that side of Delta t = 0, and M1 modulation raises the minimum spike count; partially\n    reproduced when all but the last part hold."
}
```

```
The file claims/belal-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/belal-2026.yaml",
 "old_string": "    value: -12.5\n    tolerance: 8.25\n    unit: ms\n  criterion: The range 5 to 20 ms of GABA after glutamate is Delta t from -20 to -5 ms; with the\n    protocol's widening by 10% of each bound, -22 to -4.5 ms (value and tolerance above encode that\n    interval).",
 "new_string": "    value: -13.25\n    tolerance: 8.75\n    unit: ms\n  criterion: The range 5 to 20 ms of GABA after glutamate is Delta t from -20 to -5 ms by the\n    formula Delta t = t GLUT - t GABA (header note on Delta t); with the protocol's widening by 10%\n    of each bound, -22 to -4.5 ms (value and tolerance above encode that interval)."
}
```

```
The file claims/belal-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/belal-2026.yaml",
 "old_string": "  - quantity: dSPN rheobase\n    value: 155\n    tolerance: 15.5\n    unit: pA\n",
 "new_string": "  - quantity: dSPN rheobase\n    value: 155\n    tolerance: 15.5\n    unit: pA\n  criterion: Rheobase is the minimum positive current step that causes an action potential from\n    the resting potential (Figure S1d legend), from the Figure S1 simulations. Reproduced when both\n    values are within tolerance and the iSPN value is the lower.\n"
}
```

```
The file claims/belal-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/belal-2026.yaml",
 "old_string": "#\n# Data the paper used, as it reports it:",
 "new_string": "#\n# Delta t in the simulations. The Methods and figure legends define Delta t = t GLUT - t GABA, so a\n# positive Delta t means GABA came first; the Figure S2 legend agrees (\"Delta t = +10 ms; i.e.\n# glutamate activity follows GABAergic input\"), as does the Figure 4 text, where augmentation by\n# trailing glutamate is at positive Delta t. The Methods sentence \"negative values indicate that\n# GABAergic activation preceded glutamatergic input\" and the Figure 5f sentence (\"GABAergic input\n# preceded the glutamatergic input (i.e. t GLUT - t GABA < 0)\") say the opposite. The formula is\n# used below; the criteria that depend on which side GABA leads say how they treat it.\n#\n# Data the paper used, as it reports it:"
}
```

```
The file claims/belal-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/belal-2026.yaml paper/10.64898-2026.06.17.732978.txt; echo EXIT $?; grep -n ": " claims/belal-2026.yaml | grep -v "^\s*[0-9]*:\s*#" | grep -vE "^[0-9]+:\s*(- )?[a-z_]+: " | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/belal-2026.yaml'
s=open(p).read()
s=s.replace("quote: increased excitability / reduced rheobase (iSPN vs dSPN: +129 pA vs +155 pA)",
 "quote: increased excitability / reduced rheobase (iSPN vs dSPN ... +129 pA vs +155 pA)")
s=s.replace("""  quote: Semi-log box plots of PSC amplitude and charge transfer in SPNs (control: n = 21, 9 animals;
    6-OHDA: n = 21, 9 animals) showing reduced responses after 6-OHDA""",
"""  quote: Semi-log box plots of PSC amplitude and charge transfer in SPNs (control ... 9 animals)
    showing reduced responses after 6-OHDA""")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/belal-2026.yaml paper/10.64898-2026.06.17.732978.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather\| -- " claims/belal-2026.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/belal-2026.yaml'));c=d['claims']
print(len(c), sum('quote' in x for x in c), sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c), sum(x.get('data')=='elsewhere' for x in c))"; git status --short
```

```
43 43 20 43 8 10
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
?? claims/belal-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/belal-2026.yaml` and the quote checker passes: 43 claims, 43 quotes, 43 statistical values, 0 problems. Nothing is committed.

**What I read**
- **Paper:** the bioRxiv preprint, version 1 (posted 22 June 2026), as served by PubMed Central (PMC13320840). That covers the main text, Methods and the legends for Figures 1 to 11.
- **Supplement:** Supplement 1 (legends and panels for Figures S1 to S6), which is in the same text file. No PDF of the main figures was supplied, so what a main panel shows comes from the text and legends.
- **Analysis code:** github.com/vernonclarke/analysis_Belal2026 at commit ff4ef82.
- **Simulation code:** github.com/vernonclarke/msNEURON_Belal2026 at commit 003dbfe. I read only its README and figure map; I did not run or open the notebooks.

**The claims**
- All 43 have quotes; none needed an `inferred` note.
- 20 record the paper's statistics and 8 have expected values. All 43 have criteria.
- 10 are simulation claims (Figures 4 to 6 and S1 to S4), marked `data: elsewhere` and pointing to the simulation repository.
- The rest are slice recordings (Figures 1 to 3 and 8 to 11, and S5), imaging (Figure 7), RNAscope (Figure 11b and S6), TH staining and the cylinder test.

**What the code settles**
- How per-cell traces are averaged, and how peak amplitude and charge transfer are measured.
- The two-component fits, whose settings are chosen by hand for each recording in the paper's scripts and are used as written.
- The Holm-correction families, which explain the adjusted p-values the legends print.
- The Figure 7 dF/F measure, and the robust mixed models with cluster bootstrap for Figures 7, 11b and S6.

**Places where the paper contradicts itself, and the reading chosen**
- **Figure 9 panel letters:** the Results cite panels 9h and 9i where the legends describe 9g and 9h. The statistics printed under the 9g scatter (W = 77 and W = 30) match the code's tests of total charge transfer, so they are recorded under 9f.
- **Figure 3e:** the Results say the slow component's amplitude fell; the legend and code test each component's charge transfer. The legend and code reading is the main one and amplitude is the second.
- **Figure 7 test:** the imaging Methods name an unpaired t-test, while the Statistics section, legend and code use a robust mixed model. The model is the main test and the t-test a variant.
- **Simulation timing sign:** the formula Delta t = t GLUT - t GABA (glutamate time minus GABA time) and the Figure S2 legend disagree with one Methods sentence and the Figure 5f sentence about which sign means GABA came first. The formula is used, and the Figure 5f criterion is written so it does not depend on the sign.
- **Knockdown timing:** the Results say four weeks after injection, the Methods five. This is noted in the file only.

**Details the paper leaves open, with the readings named**
- **Two simulation coincidence windows (about 60 and 200 ms):** whether "several-fold" means a 2-fold or 3-fold increase.
- **"Approximately an order of magnitude" between fast and slow decay times:** a ratio of 5 to 20, using the ratio of medians or the median of per-cell ratios.
- **Similar relative amplitudes of the two components in dSPNs and iSPNs:** the slow component as a fraction of the total, or the slow-to-fast ratio.
- **NGFI slow decay matching the ChI-evoked slow decay:** compared with the Figure 2 cells or with the Figure 3 knockdown controls.
- **ACh transient returning to baseline:** below 10% of peak, or within 2 SD of baseline, within 5 s.
- **TH "virtually gone":** below 10% of control.
- **Cylinder test:** whether touches with both paws count in the denominator.
- **β2 reduction similar in NDNF and TH cells:** relative reduction within a factor of two, or a non-significant interaction in a combined model.
- **Faster decay of NGFI currents after lesion:** charge divided by amplitude, or a single product-function fit. The code fits neither.
- **Component tests with no printed statistics (Figures 2e, 8e, 9 components, 10g):** judged on the tests the paper's own scripts compute.

**Missing from the paper**
- No sample sizes for Figure 7, for Figure 8 (the code's table has 8 control and 6 MCI-Park cells), or for Figure 3j-l (the code fits 8 recordings).
- No test for several statements: the components in Figures 8e, 9 and 10g, the similar NDNF and TH β2 reduction, and the faster NGFI decay.
- Whether the dandiset holds the TH images and cylinder scores is left for the author to find.

## End of run

50 turns, 7 minutes, $4.13 at API prices, result: success.
