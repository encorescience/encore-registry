# bakker-2025 · claims · run 48276862699

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; cat claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (74.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c93381ac-b630-4722-8646-f6978b4e1ca2/tool-results/bgnr19yl3.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper claims tools
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 485 more lines not kept]
```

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1117-1.nph.12.s1.s14606.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; f=10.1117-1.nph.12.s1.s14606.txt; sed -n 1070,1100p $f; grep -n "^## \|Table\|Fig. 1[234]\|Kolmogorov" $f | sed -n 1,200p | awk -F: '$1>1069'
```

```
8.77E−01

9.79E−01

Response strength increase

MackSkillings

7.63E−01

9.79E−01

## Appendix H: Correlation Matrices Without GSR

Correlation matrices over all three acquisitions and all three modalities, without GSR ( Fig. 12 ).

Correlation matrices of GCaMP (a), HbO (b), and HbR (c). Rows depict different acquisitions (A1, A2, and A3 for weeks 3, 4, and 5 after surgery, respectively). The first column shows the average correlation between seeds of the CaCl group, the second column shows that of the Sham group, and the third column shows the difference between Sham and CaCl (CaCl minus Sham average correlation). Differences were not significant (see Table 3 in Appendix J for statistics).

Correlation matrices of GCaMP (a), HbO (b), and HbR (c). Rows depict different acquisitions (A1, A2, and A3 for weeks 3, 4, and 5 after surgery, respectively). The first column shows the average correlation between seeds of the CaCl group, the second column shows that of the Sham group, and the third column shows the difference between Sham and CaCl (CaCl minus Sham average correlation). Differences were not significant (see Table 3 in Appendix J for statistics).

[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=paper/10.1117-1.nph.12.s1.s14606.txt; sed -n 2433,2470p $f | tr '\n' ' '; echo; sed -n 2880,2899p $f; cat papers/datasets/bakker-2025.yaml 2>/dev/null; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and appendices are all present. Next I'll read the linked code (github.com/marl1bakker/CaCl_P2).

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/marl1bakker/CaCl_P2 && cd CaCl_P2 && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1 Mon Nov 11 13:04:50 2024 -0500
./README.md
./USGui/parameters.mat
./USGui/results_US_CaCl.csv
./USGui/project_US_CaCl.mat
./USGui/mmread/libavbin.so
./USGui/mmread/mexDDGrab.mexw64
./USGui/mmread/mexDDGrab.cpp
./USGui/mmread/mmread.m
./USGui/mmread/avbin64.dll
./USGui/mmread/FFGrab.mexmaci
./USGui/mmread/FFGrab.cpp
./USGui/mmread/libavbin.so.64
./USGui/mmread/FFGrab.mexglx
./USGui/mmread/FFGrab.mexw32
./USGui/mmread/processFrame.m
./USGui/mmread/license.txt
./USGui/mmread/mexDDGrab.mexw32
./USGui/mmread/avbin.dll
./USGui/mmread/libavbin.so.32
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2 && find . -type f -name '*.m' -not -path './.git/*' -not -path './USGui/mmread/*' | sed -n 1,300p | tail -n +60; cat README.md | head -50
```

```
./MarleenP2/Single Subject Plots/ExampleData_NoFilt.m
./MarleenP2/Single Subject Plots/ExampleData_GCaMP_HbO_HbR.m
./MarleenP2/Single Subject Plots/HemoCompute_nofilt.m
./MarleenP2/deconvolution.m
./MarleenP2/DVARS.m
./MarleenP2/Pipeline_CaCl_GCaMP.m
./MarleenP2/dftregistration.m
./MarleenP2/Preprocessing_Pipeline_speckle/RightvsLeft_MakeTable.m
./MarleenP2/Preprocessing_Pipeline_speckle/Masks_and_ROI.m
./MarleenP2/Preprocessing_Pipeline_speckle/Preprocessing_Pipeline_speckle.m
./MarleenP2/Preprocessing_Pipeline_speckle/Pipeline_speckle.m
./MarleenP2/Preprocessing_Pipeline_speckle/CalculateBFI.m
./MarleenP2/Preprocessing_Pipeline_speckle/CoregistrationManual_speckle.m
./MarleenP2/Preprocessing_Pipeline_speckle/Speckle_analysis.m
./MarleenP2/Preprocessing_Pipeline_speckle/RightvsLeft_Plot.m
./MarleenP2/Preprocessing_Pipeline_speckle/Coregistration_speckle.m
Will need Labeo package Umit-master: https://github.com/LabeoTech/ and matnwb-master: https://github.com/NeurodataWithoutBorders/matnwb/releases

Example data is available on dandiarchive.org: https://doi.org/10.48324/dandi.001210/0.241111.1757 

[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001210/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('draft_version',{}).get('name'))"; curl -s https://api.dandiarchive.org/api/dandisets/001210/versions/draft/info/ | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m.get('description'));print(m.get('assetsSummary',{}).get('numberOfSubjects'), m.get('assetsSummary',{}).get('numberOfFiles'))"
```

Result: the fetched text is not kept.

**Agent**

The dandiset's description names this paper; the code README calls it "Example data" (the archive summary lists 1 subject, 3 files). Now reading the analysis code.

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && wc -l Pipeline_CaCl_GCaMP.m GeneralFunctions/GetAverageCurves.m GeneralFunctions/NumberOfActivations.m GeneralFunctions/GetAverageCurves_random.m Pipeline_CaCl_GCaMP/StatsNVC.m Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m Pipeline_CaCl_GCaMP/SingleSubjectCorrMatrix.m Pipeline_CaCl_GCaMP/CorrMatricesStats.m Pipeline_CaCl_GCaMP/CorrMatricesStatsA1A2A3.m Pipeline_CaCl_GCaMP/GetTimecourses.m GeneralFunctions/GetSeeds.m Preprocessing_Pipeline_CaCl_GCaMP/MarkMovedFrames.m Preprocessing_Pipeline_CaCl_GCaMP/MakeOutlierMask.m GeneralFunctions/MovementStats.m Pipeline_CaCl_GCaMP/plotNVCAllAcq.m; cat Pipeline_CaCl_GCaMP.m
```

```
98 Pipeline_CaCl_GCaMP.m
   455 GeneralFunctions/GetAverageCurves.m
   366 GeneralFunctions/NumberOfActivations.m
   358 GeneralFunctions/GetAverageCurves_random.m
    34 Pipeline_CaCl_GCaMP/StatsNVC.m
   141 Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m
    65 Pipeline_CaCl_GCaMP/SingleSubjectCorrMatrix.m
   140 Pipeline_CaCl_GCaMP/CorrMatricesStats.m
   192 Pipeline_CaCl_GCaMP/CorrMatricesStatsA1A2A3.m
   204 Pipeline_CaCl_GCaMP/GetTimecourses.m
   175 GeneralFunctions/GetSeeds.m
   130 Preprocessing_Pipeline_CaCl_GCaMP/MarkMovedFrames.m
   222 Preprocessing_Pipeline_CaCl_GCaMP/MakeOutlierMask.m
   136 GeneralFunctions/MovementStats.m
   514 Pipeline_CaCl_GCaMP/plotNVCAllAcq.m
  3230 total
% Do first:
% Preprocessing_Pipeline_CaCl_GCaMP
% Umit_Pipeline_CaCl_GCaMP

[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && find . -name 'plotNVCinRS*' -o -name 'significance_matrix*' -o -name 'StatsNVCinRS*' -o -name 'CorrMatricesAllAcq*' -o -name 'CombinedMovementPlot*'; ls NVC_in_RS_sham
```

```
./GeneralFunctions/CombinedMovementPlot.m
./Pipeline_CaCl_GCaMP/CorrMatricesAllAcq.m
./NVC_in_RS_sham/significance_matrix.m
./NVC_in_RS_sham/StatsNVCinRS.asv
./NVC_in_RS_sham/plotNVCinRS_random.asv
./NVC_in_RS_sham/plotNVCinRS.m
./NVC_in_RS_sham/StatsNVCinRS.m
./NVC_in_RS_sham/plotNVCinRS_random.m
Brainmap_specs.m
StatsNVCinRS.asv
StatsNVCinRS.m
plotNVCinRS.m
plotNVCinRS_random.asv
plotNVCinRS_random.m
significance_matrix.m
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && cat GeneralFunctions/GetAverageCurves.m
```

```
% note: would have been better to integrate NumberOfActivations function as
% well but I was too lazy. Fix if need to redo. (Does not give a problem,
% will only take twice as long unecessarily).

function GetAverageCurves(DataFolder, datanamefluocurves, NVCname, datanameactivations, datanamehbo, datanamehbr, incl_random)
%% set up
if( ~strcmp(DataFolder(end), filesep) )
    DataFolder = [DataFolder filesep];
end

if ~exist('datanameactivations', 'var')
    datanameactivations = 'hemoCorr_fluo';
end

if ~exist('datanamefluocurves', 'var')
    datanamefluocurves = 'hemoCorr_fluo';
    %     datanamefluocurves = 'fluo_nofilt';
end

if ~exist('NVCname', 'var') && matches(datanamefluocurves, 'hemoCorr_fluo')
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && cat NVC_in_RS_sham/StatsNVCinRS.m; cat NVC_in_RS_sham/plotNVCinRS.m | head -250
```

```
% load('/media/mbakker/GDrive/P2/GCaMP/NVC/Sham_RS/allSpecs.mat', 'allSpecs');


function StatsNVCinRS(SaveDir, allSpecs, type, Acq)

if ~exist('Acq', 'var')
    Acq = 'A1';
end

if ~exist('SaveDir', 'var')
    SaveDir = '/media/mbakker/GDrive/P2/GCaMP/';
elseif ~matches(SaveDir(end), filesep)
    SaveDir = [SaveDir filesep];
end

if ~exist('allSpecs', 'var')
    load([SaveDir 'NVC/Sham_RS/allSpecs_' type '_' Acq '.mat'], 'allSpecs');
end

specs = {'GCaMPPeak', 'HbOPeak','HbRPeak', 'GCaMP_Increase', 'HbO_Increase', 'HbR_Decrease', ...
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2/Pipeline_CaCl_GCaMP && cat StatsNVCinCaClvsSham.m; grep -n "RecordingOverview\|Acq\|'R'\|Right\|ROI" plotNVCAllAcq.m | head -60
```

```
% ROIs can be 'R' or 'BigROI'

function StatsNVCinCaClvsSham(ROIs, allSpecs)

if ~exist('ROIs', 'var')
    ROIs = 'R';
end

if ~exist("allSpecs", 'var')
    load(['/media/mbakker/GDrive/P2/GCaMP/NVC/allSpecs_' ROIs '.mat'], 'allSpecs');
end


specs = {'GCaMPPeak', 'HbOPeak','HbRPeak', 'GCaMP_Increase', 'HbO_Increase', 'HbR_Decrease', ...
    'DelaySec', 'ResponseStrength', 'Strength_Increase'};
Acqs = {'A1', 'A2', 'A3'};


%% make good tables
for indacq = 1:size(Acqs,2)
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && cat Pipeline_CaCl_GCaMP/SingleSubjectCorrMatrix.m Pipeline_CaCl_GCaMP/CorrMatricesStats.m; sed -n 1,80p Pipeline_CaCl_GCaMP/CorrMatricesStatsA1A2A3.m
```

```
function SingleSubjectCorrMatrix(DataFolder, Overwrite)

if( ~strcmp(DataFolder(end), filesep) )
    DataFolder = [DataFolder filesep];
end

if ~exist('Overwrite', 'var')
    Overwrite = 0 ;
end

if exist([DataFolder 'CorrMatrix.tiff'], 'file') && Overwrite == 0
    disp([DataFolder ' CorrMatrix already made, exited function'])
    return
end

% Make correlation matrix
if exist([DataFolder 'AllRoisFluo.mat'], 'file')
    load([DataFolder 'AllRoisFluo.mat']);
else
    disp('Timecourses not calculated yet. Run GetTimecourses for acquisition')
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && cat Pipeline_CaCl_GCaMP/GetTimecourses.m | grep -v "^\s*%" | head -150
```

```
function GetTimecourses(DataFolder, dataname, manualinput, GSR)
    option = 'centroids';

if ~exist('manualinput', 'var')
    manualinput = 0;
end

if( ~strcmp(DataFolder(end), filesep) )
    DataFolder = [DataFolder filesep];
end

if ~exist('dataname', 'var')
    dataname = 'hemoCorr_fluo';
end

if ~exist([DataFolder dataname '.dat'], 'file')
    error([dataname ' could not be found, function exited'])
elseif ~exist([DataFolder 'Seeds.mat'], 'file') && manualinput == 0
    error('Cannot do timecourses, have to run GetSeeds first')
elseif ~exist([DataFolder 'Seeds.mat'], 'file')
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && grep -n "corr(\|MovMask\|OutlierFrames\|timecourses_\|allcorrmatrices\s*=" -r --include=*.m . | grep -v "^\s*%" | head -40; grep -v "^\s*%" GeneralFunctions/GetSeeds.m | grep -n "centroid\|radius\|strel\|disk\|Mask\." | head -30
```

```
./Example_data_pipeline.m:78:% This will give you the variable "MovMask.mat". If you open it, you can
./Example_data_pipeline.m:81:load([SaveFolder 'MovMask.mat'])
./Example_data_pipeline.m:83:plot(MovMask)
./Example_data_pipeline.m:86:clear MovMask
./Example_data_pipeline.m:333:% timecourses_hemoCorr_fluo_centroids.mat or similar.
./Example_data_pipeline.m:408:datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', ...
./Example_data_pipeline.m:409:    'timecourses_HbO_centroids.mat', 'timecourses_HbR_centroids.mat',...
./Example_data_pipeline.m:410:    'timecourses_hemoCorr_fluo_centroids_GSR.mat', ...
./Example_data_pipeline.m:411:    'timecourses_HbO_centroids_GSR.mat', 'timecourses_HbR_centroids_GSR.mat'};
./Example_data_pipeline.m:413:% datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', ...
./Example_data_pipeline.m:414:%     'timecourses_hemoCorr_fluo_centroids_GSR.mat'};
./Example_data_pipeline.m:416:% datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', 'timecourses_hemoCorr_fluo_centroids_GSR.mat'};
./Example_data_pipeline.m:421:    load([SaveFolder 'MovMask.mat'], 'MovMask');
./Example_data_pipeline.m:422:    Timecourses = Timecourses .* MovMask; 
./Example_data_pipeline.m:423:    load([SaveFolder 'OutlierMask.mat'], 'OutlierFrames');
./Example_data_pipeline.m:424:    Timecourses = Timecourses .* OutlierFrames;
./Example_data_pipeline.m:430:    data = corr(Timecourses', 'rows','pairwise');
./DANDI_NWB_conversion.m:164:                load([DataFolder 'MovMask.mat'], 'MovMask')
./DANDI_NWB_conversion.m:167:                    'data', MovMask, ...
./DANDI_NWB_conversion.m:195:                MovMask = readnwb.processing.get('behavior').nwbdatainterface.get('Position').spatialseries.get('SpatialSeries').data.load;
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && sed -n 400,440p Example_data_pipeline.m; sed -n 80,175p GeneralFunctions/GetSeeds.m | grep -v "^\s*%"; grep -n "corr\|MovMask\|Outlier" Pipeline_CaCl_GCaMP/CorrMatricesAllAcq.m Pipeline_CaCl_GCaMP/CombinedCorrMatrix.m | head
```

```
%% Figure 6A
% Correlation matrices
% These figures will differ from the ones in the paper because you are now
% plotting for only one acquisition, whereas the one in the paper is the
% average of all mice (in a certain group).

load('[removed: a home directory path]/P2_scripts/MarleenP2/NL.mat'); % CHANGE to fit your own path

datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', ...
    'timecourses_HbO_centroids.mat', 'timecourses_HbR_centroids.mat',...
    'timecourses_hemoCorr_fluo_centroids_GSR.mat', ...
    'timecourses_HbO_centroids_GSR.mat', 'timecourses_HbR_centroids_GSR.mat'};

% datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', ...
%     'timecourses_hemoCorr_fluo_centroids_GSR.mat'};

% datatypes = {'timecourses_hemoCorr_fluo_centroids.mat', 'timecourses_hemoCorr_fluo_centroids_GSR.mat'};
for ind = 1:size(datatypes,2)
    figure
    load(datatypes{ind})
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && grep -v "^\s*%" GeneralFunctions/NumberOfActivations.m | sed -n 1,400p | grep -n "imfreq\|window\|2\*\|30\|match\|perc\|mean(\|sum(\|Group\|rand\|RecordingOverview\|Acq" | head -70
```

```
13:load('[removed: a home directory path]/P2_scripts/MarleenP2/RecordingOverview.mat', 'RecordingOverview');
14:Recordings = [RecordingOverview.A1; RecordingOverview.A2; RecordingOverview.A3];
15:Mice = [RecordingOverview.Mouse; RecordingOverview.Mouse; RecordingOverview.Mouse];
16:SaveDirs = [RecordingOverview.SaveDirectory; RecordingOverview.SaveDirectory;RecordingOverview.SaveDirectory;];
18:if matches(type,'normal') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations.mat', 'file') 
20:    ActsTable.Acq = cellstr(ActsTable.Acq);
21:elseif matches(type,'random') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations_random.mat', 'file') 
22:    load('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations_random.mat', 'ActsTable')
23:    ActsTable.Acq = cellstr(ActsTable.Acq);
26:if matches(type, 'normal') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches.mat', 'file')
28:    PercTable.Acq = cellstr(PercTable.Acq);
29:elseif matches(type,'random') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches_random.mat', 'file')
30:    load('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches_random.mat', 'PercTable')
31:    PercTable.Acq = cellstr(PercTable.Acq);
38:    Acq = {DataFolder(fs(end-1)+1:fs(end)-1)};
45:    if matches(type, 'normal')
47:        do_act_perc = 1;
48:    elseif matches(type, 'random')
50:        do_act_perc = 1;
53:    disp([Mouse ' ' Acq{1}])
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && grep -v "^\s*%" GeneralFunctions/NumberOfActivations.m | sed -n 236,330p; grep -n "perc\|mean\|Match" Pipeline_CaCl_GCaMP/plotNrOfActivations.m | head -40
```

```
end
                end

            end


            temp = zeros(512*512,1);
            temp(fluo_detected.match>0) = 1;
            temp(fluo_detected.dontmatch>0) = 1;
            fluo_detected.match(temp == 0) = NaN;

            temp = zeros(512*512,1);
            temp(hbo_detected.match>0) = 1;
            temp(hbo_detected.dontmatch>0) = 1;
            hbo_detected.match(temp == 0) = NaN;

            Percentage_fluo = reshape(fluo_detected.match./(fluo_detected.match+fluo_detected.dontmatch), 512, 512);
            Percentage_hbo = reshape(hbo_detected.match./(hbo_detected.match+hbo_detected.dontmatch), 512, 512);

            clear hbo_detected fluo_detected
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && sed -n 1,62p Pipeline_CaCl_GCaMP/plotNrOfActivations.m | grep -v "^\s*$"
```

```
function plotNrOfActivations(Acq)
% get data
try
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations.mat', 'ActsTable')
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches_random.mat', 'PercTable')
    PercTable_random = PercTable;
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches.mat', 'PercTable')
catch
    disp('Tables not found, run NumberOfActivations first!')
    return
end
if ~exist('Acq', 'var')
    Acq = 'A1';
end
Tables.Activities = ActsTable(matches(ActsTable.Acq, Acq),:);
Tables.Percentages = PercTable(matches(PercTable.Acq, Acq),:);
Tables.Perc_random = PercTable_random(matches(PercTable_random.Acq, Acq),:);
clear PercTable_random PercTable ActsTable
%% tables in right format
tablesorts = fieldnames(Tables);
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && grep -v "^\s*%" GeneralFunctions/NumberOfActivations.m | sed -n 90,140p; grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/MarkMovedFrames.m | grep -n "15\|thresh\|3000\|imfreq\|>" | head; grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/MakeOutlierMask.m | sed -n 45,125p
```

```
if do_nr_act == 1 || do_act_perc == 1
        datatypes = {'hemoCorr_fluo', 'HbO'};

        for inddata = 1:size(datatypes,2)
            datanameactivations = datatypes{inddata};

            fid = fopen([DataFolder datanameactivations '.dat']);
            dF = fread(fid, inf, '*single');
            dF = reshape(dF, 512,512,[]);
            fclose(fid);

            load([DataFolder 'OutlierMask.mat'], 'OutlierFrames', 'OutlierPixels');
            seps = strfind(DataFolder, filesep);
            load([DataFolder(1:seps(end-2)) 'ROImasks_data.mat'], 'img_info');
            mask = img_info.logical_mask;

            dF = reshape(dF, 512*512, []);
            dF = dF .* OutlierFrames;
            dF = reshape(dF, 512, 512, []);
            dF = dF .* OutlierPixels.(datanameactivations);
[... 114 more lines not kept]
```

**Agent**

Code read: the detection, NVC parameters, statistics, seeds and correlation steps are all in the repository. I'll check the over-time test, then write the file.

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && sed -n 80,192p Pipeline_CaCl_GCaMP/CorrMatricesStatsA1A2A3.m | grep -v "^\s*%" | grep -v "^\s*$" | head -70; grep -n "kruskal\|Group\|GCaMP" GeneralFunctions/CombinedMovementPlot.m | head -20
```

```
[h1, ~] = kstest(seedpairtable.A1);
        [h2, ~] = kstest(seedpairtable.A2);
        [h3, ~] = kstest(seedpairtable.A2);
        if h1+h2+h3 > 0
            dofriedman = 1;
        else
            dofriedman = 0;
        end
        [p1] = vartestn(seedpairtable.A1, 'Display', 'off');
        [p2] = vartestn(seedpairtable.A2, 'Display', 'off');
        [p3] = vartestn(seedpairtable.A3, 'Display', 'off');
        if p1 < 0.05 || p2 < 0.05 || p3 < 0.05
            dofriedman = 1;
        end
        clear h1 h2 h3 p1 p2 p3
        if dofriedman
            if anynan(table2array(seedpairtable(:,2:end)))
                nanind = find(isnan(seedpairtable.A1)+isnan(seedpairtable.A2)+isnan(seedpairtable.A3)); %find the nan
                seedpairtable(nanind,:) = []; %get rid of mice with nan
            end
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "written by an agent" claims/*.yaml | head -3; f=$(grep -l "written by an agent" claims/*.yaml | head -1); sed -n 1,40p $f; grep -n "open\|readings" $f | head -10; sed -n 1,40p tools/claims_check.py
```

```
claims/alvarez-estevez-2022.yaml
claims/bezaire-2016.yaml
claims/chan-2024.yaml
# Claims for Alvarez-Estevez and Rijsman (2022), PLOS ONE, doi:10.1371/journal.pone.0275530, on
# PhysioNet psg-ipa.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9522290, JATS
# flattened to paper/10.1371-journal.pone.0275530.txt). Main text, Methods, Results, Tables 1 to
# 4, figure legends and Discussion. No PDF was supplied; Figures 1 and 2 are bar plots of the
# medians that Tables 2 and 3 print, so they were not needed. The reference list is not in the
# extracted text. The supporting files were not supplied: S1 Appendix (scoring time per
# recording and per scorer, Tables A1-A4, Figs A1-A4), S2 Appendix (kappa per recording, Tables
# B1-B8), S3 Appendix (index ICC per recording, with paired Wilcoxon and Brown-Forsythe tests,
# Tables C1-C10), S4 Appendix (correlation analyses validating the selection of recordings) and
# S5 (the scoring EDF+ annotation files, ZIP). The paper's main results are all in Tables 2 to 4
# of the main text, which aggregate over the five recordings of each task, so claims were
# written for them; the per-recording results of S1 to S3 and the selection check of S4 have no
# claims, as their numbers were not available.
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));
import pprint
c=s['\$defs'] if '\$defs' in s else s.get('definitions')
print(list(s['properties'].keys()))
for k,v in c.items(): print(k, list(v.get('properties',{}).keys()), v.get('required'))
" 2>&1 | head -30; sed -n 1,80p claims/alvarez-estevez-2022.yaml | sed -n 40,80p
```

```
['schema_version', 'dataset', 'paper', 'claims', 'checks']
expected ['quantity', 'value', 'tolerance', 'unit'] ['quantity', 'value']
statistic ['about', 'test', 'statistic', 'p', 'p_relation', 'corrected', 'ci', 'n'] None
#
# Methods fixed by the paper (Analysis methods):
#   - Kappa. Time inside TIB cut into non-overlapping mini-epochs, 30 s for sleep staging (5
#     classes), 0.5 s for the other tasks (binary, event present if the mini-epoch overlaps an
#     event the scorer marked). Cohen's kappa for each of the 66 pairs of the 12 scorers, per
#     recording, so 330 values per task. For leg movements, the kappas of the left and right leg
#     channels are averaged per pair and recording before the test.
#   - Diagnostic indices. Per scorer and recording (60 per task). SE, SOL and WASO for sleep
#     staging; AHI, AI, HI and ODI for respiratory events; ArI for arousals; LMI and PLMI per
#     WASM2016 for leg movements. Agreement by ICC(A,1), two-way, absolute, single measures
#     (McGraw and Wong), with 95% CI.
#   - Tests. Paired Wilcoxon signed-rank test, alpha 0.05, manual against semi-automatic, on the
#     330 matched kappa values and on the 60 matched scoring times per task. Effect size by
#     Cohen's D; positive when the manual value is larger. ICC differences tested against the
#     null r0 set to the manual ICC.
#   - Summaries. Median and interquartile range; gain factor is the ratio of the manual and
#     semi-automatic median times.
[... 24 more lines not kept]
```

**Agent**

I have what I need from the paper and code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/bakker-2025.yaml",
 "content": "# Claims for Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,\n# doi:10.1117/1.nph.12.s1.s14606, on DANDI:001210.\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC11792086, JATS\n# flattened to paper/10.1117-1.nph.12.s1.s14606.txt). Main text, Methods, Results, Discussion,\n# figure legends and Appendices A to K, which hold the paper's supplementary figures and tables\n# (Table 1 A and B, Table 2, the Table 3 and 4 legends). No PDF was supplied. The p- and q-values\n# of Tables 3 and 4 are flattened into a long list in the text and were not used cell by cell;\n# their legends and the Results state the outcome. Figures were not seen; the claims that rest\n# on a figure quote its legend or the Results sentence that cites it.\n#\n# Code read: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1\n# (2024-11-11), the MATLAB code the Methods link. It holds the preprocessing (MarkMovedFrames,\n# MakeOutlierMask, Coregistration, ClusterRois), seeds and timecourses (GetSeeds, GetTimecourses,\n# CorrMatricesAllAcq), event detection and NVC parameters (GeneralFunctions/GetAverageCurves.m,\n# GetSpecs inside it; NumberOfActivations.m), the statistics (NVC_in_RS_sham/StatsNVCinRS.m,\n# Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m, CorrMatricesStats.m, CorrMatricesStatsA1A2A3.m,\n# CombinedMovementPlot.m), the ultrasound GUI (USGui) and the NWB conversion for DANDI\n# (DANDI_NWB_conversion.m). The hemodynamic correction and the Beer-Lambert computation are run\n# through Labeo's umIT package (Umit_Pipeline_CaCl_GCaMP.m), which is not in the repository and\n# was not read. The README calls the DANDI data \"Example data\" and says the NWB files are\n# converted back to .dat and .mat files for the pipeline.\n#\n# Data the paper used: 34 C57BL/6J mice (16 male, 18 female); the right common carotid artery\n# treated with 0.3 M CaCl2 (CaCl group, n = 15) or 0.9% NaCl (Sham, n = 17); the paper does not\n# say what became of the other two. GCaMP6s by tail-vein AAV (PHP.eB, hSyn). Awake, head-fixed on\n# a treadmill, resting state, simultaneous GCaMP and intrinsic optical imaging (blue 472 nm\n# excitation, green 535 nm and red 620 nm reflectance), 15 Hz per color, 512 x 512 pixels, 10 min\n# (9000 frames) per acquisition; three acquisitions A1, A2, A3 on days 22 to 25, 29 to 32 and 35\n# to 39 after surgery. Measured variables: hemodynamically corrected GCaMP dF/F, HbO, HbR (HbT =\n# HbO + HbR, baselines 60 and 40 uM), treadmill movement, and an Allen atlas fit pooled into\n# left and right visual (V), sensory (S), motor (M), retrosplenial (R) and auditory regions\n# (auditory left out). One mouse had no GCaMP expression (left out of GCaMP analyses, so CaCl\n# n = 14 there); one mouse's hemodynamics are left out of A2 and A3 and another's of A3.\n# Ultrasound (M-mode, 30 MHz) of the right carotid on 7 CaCl and 6 Sham mice. The dandiset's\n# title and description name this paper; its archive summary lists 1 subject and 3 files, so it\n# may hold one mouse's three acquisitions only. Which claims it can test is the author's to\n# find. Every claim uses the paper's own recordings (data: dataset).\n#\n# Methods fixed by the paper and its code (cited in the criteria as \"the common method\"):\n#   - Frames. Moved frames from the treadmill, plus 1 s before and after, are excluded (Methods,\n#     Movement and outlier removal; MarkMovedFrames.m). Outlier frames, where the whole-brain\n#     mean of GCaMP, HbO or HbR departs more than 3 SD from its mean, are excluded\n#     (MakeOutlierMask.m, isoutlier \"mean\"). Pixels flagged as spatial outliers (scaled median\n#     rule) on 1000 frames or more are excluded; a pixel is kept only if it passes for GCaMP, HbO\n#     and HbR (MakeOutlierMask.m; GetAverageCurves.m).\n#   - Spontaneous events (Methods, Neurovascular coupling; GetAverageCurves.m). Per pixel, z-score\n#     of the GCaMP dF/F over the recording (outlier frames and pixels masked), threshold z >= 1.95;\n#     each frame's binary map closed then opened (bwmorph, inf); only onset frames (above\n#     threshold, not above in the previous frame) count; onsets in moved or outlier frames are\n#     dropped, as are onsets within 5 s of the start or 10 s of the end. HbO events the same way on\n#     HbO.\n#   - Event-locked curves. Per pixel, GCaMP, HbO, HbR and HbT from 5 s before to 10 s after each\n#     onset (226 frames at 15 Hz), averaged over that pixel's events; then averaged over the\n#     pixels of the whole brain, of an ROI (pooled atlas region) or of a hemisphere, so that every\n#     pixel weighs the same (code type \"normal\").\n#   - NVC parameters (Methods, NVC in Sham; GetSpecs in GetAverageCurves.m; StatsNVCinRS.m), on\n#     the ROI-averaged curve of each mouse. GCaMP peak, the first local maximum at or after the\n#     detection frame (GCaMP is stored around 1 and the code subtracts 1). HbO peak, the first\n#     local maximum at or after the GCaMP peak. HbR peak, the first local maximum of HbR at or\n#     after the GCaMP peak. GCaMP and HbO increase, the peak minus the last local minimum at or\n#     before it. HbR decrease, the HbR peak minus the first local minimum after the minimum that\n#     precedes the HbR peak. Delay, HbO peak frame minus GCaMP peak frame, over 15 Hz. Response\n#     strength, HbO peak over GCaMP peak in percent; strength of increase, HbO increase over\n#     GCaMP increase in percent.\n#   - Statistics between ROIs, Sham, A1 (StatsNVCinRS.m). Per parameter, Anderson-Darling on all\n#     mouse by ROI values pooled; if normal, repeated-measures ANOVA over the 8 ROIs with Mauchly's\n#     test, Greenhouse-Geisser when sphericity fails (p < 0.05); otherwise Friedman. BH FDR over\n#     the 9 p-values gives q. Where q < 0.05, pairwise Tukey-Kramer (MATLAB multcompare on the\n#     repeated-measures model, or on the Friedman ranks).\n#   - Statistics CaCl against Sham (StatsNVCinCaClvsSham.m), right hemisphere, A1 to A3. Per\n#     parameter, Anderson-Darling pooled; if normal, mixed repeated-measures ANOVA (A1-A3 ~\n#     Group), the between-group term, Greenhouse-Geisser when Mauchly fails; otherwise\n#     Mack-Skillings (Pingel's mackskill, group as treatment, acquisition as block). BH FDR over\n#     the 9 p-values.\n#   - Resting state networks (Results, Resting State Networks; GetSeeds.m, GetTimecourses.m,\n#     CorrMatricesAllAcq.m, CorrMatricesStats.m, CorrMatricesStatsA1A2A3.m). Seeds are 3 x 3\n#     pixels at the centroid of each of the 8 ROIs (outlier pixels removed), the seed timecourse\n#     the mean over those pixels; moved and outlier frames set missing; Pearson correlation with\n#     pairwise deletion over the first 9000 frames; no GSR in the main analysis (GSR, when used,\n#     regresses the brain-mean signal out of every pixel). Fisher z (atanh). Group comparison per\n#     seed pair, Mann-Whitney U (ranksum) per modality and acquisition, BH FDR over the 28 pairs.\n#     Over time, Friedman over A1 to A3 per seed pair with both groups pooled and mice with a\n#     missing acquisition dropped, BH FDR over the 28 pairs.\n#\n# Details the paper and code leave open, with the readings named in the criteria:\n#   - The group summary that \"highest\", \"lower\" or \"larger\" refers to in Figure 3 and Figure 6.\n#     The boxplots show medians; the correlation matrices show means. Readings: (a) median over\n#     mice; (b) mean over mice. Named in each claim that needs it.\n#   - How \"about 10 times more often\" is computed (fig8ab-gcamp-more-events). Readings named in\n#     that claim.\n#   - \"Strong\" and \"weak\" correlation and \"much higher\" connectivity (Figure 6A) have no\n#     threshold in the paper. The criteria compare the named seed pairs with the other pairs, as\n#     stated in each claim; this is a choice made here, not the paper's.\n#   - Which mice: the paper's mouse identifiers are not given; the code's RecordingOverview.mat\n#     lists them. A dataset with fewer mice tests the group claims on fewer animals; the author\n#     says so.\nschema_version: 2\ndataset:\n  archive: dandi\n  id: \"001210\"\npaper: doi:10.1117/1.nph.12.s1.s14606\nclaims:\n- id: fig2-nvc-present-rest\n  statement: In the resting state, spontaneous GCaMP activations are followed by an increase in\n    HbO and a decrease in HbR, in every Sham mouse, in the whole-brain average at the first\n    acquisition.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;\n    Figure 2A and 2B\n  quote: As expected, we found neurovascular coupling to be present in the resting state, with a\n    typical increase in HbO and a decrease in HbR after spontaneous GCaMP activity. As seen in Fig.\n    2(a) [and Fig. 10(a) in Appendix E ], all mice show similar dynamics.\n  data: dataset\n  criterion: Sham mice, A1, whole-brain event-locked curves by the common method (opening\n    comment; GetAverageCurves.m). For each mouse, the HbO peak after the GCaMP peak minus the HbO\n    value at the GCaMP detection frame, and the HbR value at the HbO peak frame minus the HbR\n    value at the detection frame. Reproduced when the HbO change is positive and the HbR change\n    negative in every mouse tested; partially reproduced when both hold in the group mean curve\n    and in most mice but not all. The paper gives no test; the per-mouse values are reported.\n- id: fig2b-hbo-delay-1s\n  statement: HbO and HbT follow the GCaMP curve with a delay of about 1 s, while HbR follows an\n    inverse pattern.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;\n    Figure 2B; Discussion, General NVC Observations, paragraph 1\n  quote: The HbO and HbT timecourses follow a very similar pattern as GCaMP, delayed by ∼ 1 s ,\n    whereas the HbR timecourse shows an inverse pattern\n  data: dataset\n  expected:\n  - quantity: delay from GCaMP peak to HbO peak, whole brain, Sham A1\n    value: 1.0\n    tolerance: 0.25\n    unit: s\n  criterion: Sham mice, A1, whole brain, delay as defined in GetSpecs (HbO peak frame minus GCaMP\n    peak frame, over 15 Hz). The tolerance is 0.25 s, wider than 10%, because the paper states\n    the value only as approximate (\"∼ 1 s\", \"roughly 1 s\") and the frame step is 0.067 s.\n    Readings for the group value, (a) median of the per-mouse delays; (b) mean; (c) the delay of\n    the group-average curve. Reproduced when one reading is within tolerance and the HbR curve\n    reaches a minimum after the GCaMP peak (inverse pattern) in the group-average curve.\n- id: fig2-back-to-baseline-5s\n  statement: Both hemodynamic and GCaMP signals are back around baseline within 5 s of a\n    spontaneous GCaMP activation.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;\n    Figure 2B\n  quote: Both hemodynamic and GCaMP signals are back around baseline within 5 s.\n  data: dataset\n  criterion: Sham mice, A1, group-average whole-brain curves (common method). \"Around baseline\"\n    is not defined in the paper; here, the absolute value of each signal at +5 s is below 25% of\n    its absolute peak deviation within 0 to 5 s, a choice made here. Reproduced when this holds\n    for GCaMP, HbO and HbR.\n- id: fig2a-gcamp-dip-and-undershoot\n  statement: The GCaMP signal tends to decrease before a quick peak and shows an undershoot after\n    the peak before returning to baseline.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;\n    Figure 2A\n  quote: The GCaMP signal tends to decrease before showing a quick peak. After the peak, the GCaMP\n    shows an undershoot.\n  data: dataset\n  criterion: Sham mice, A1, whole-brain GCaMP event-locked curve (common method), values relative\n    to the mean over -5 to -3 s. Reproduced when, in the group-average curve, the last local\n    minimum before the peak is below that reference and the first local minimum after the peak\n    is below it as well; the number of mice showing each is reported.\n- id: fig10-unfiltered-similar\n  statement: The oscillations of the event-locked curves are not a filtering effect; unfiltered\n    data give very similar curves.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;\n    Figure 10B to 10D (Appendix E)\n  quote: To exclude the possibility of the oscillations being caused by a filtering effect on the\n    data, the same analysis was done on unfiltered data, showing very similar results\n  data: dataset\n  criterion: As in plotNVCinRS.m type \"nofilt\", events detected on the filtered, corrected GCaMP\n    and curves taken from the unfiltered fluorescence (fluo_nofilt) and unfiltered HbO and HbR\n    where the dataset holds them. Reproduced when the unfiltered group-average whole-brain curves\n    show the pre-peak dip and post-peak undershoot of GCaMP (as in fig2a-gcamp-dip-and-undershoot)\n    and an HbO peak after the GCaMP peak, and the Pearson correlation of filtered and unfiltered\n    group curves over -5 to 10 s is at least 0.8 for each signal (a threshold chosen here, the\n    paper says only \"very similar\").\n  depends_on:\n  - fig2a-gcamp-dip-and-undershoot\n- id: table1-nvc-differs-between-areas\n  statement: In Sham mice at the first acquisition, all nine NVC parameters differ significantly\n    between the eight brain areas.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 3;\n    Table 1A (Appendix D)\n  quote: Statistical testing showed a significant difference between brain areas for all 9\n    parameters [ Table 1 (A) in Appendix D ].\n  statistics:\n  - about: GCaMP peak\n    test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    p: 5.02e-12\n    corrected: FDR (Benjamini-Hochberg), q = 2.17E-11\n    n: 17 Sham mice, 8 ROIs\n  - about: HbO peak\n    test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    p: 1.52e-09\n    corrected: FDR (Benjamini-Hochberg), q = 2.28E-09\n    n: 17 Sham mice, 8 ROIs\n  - about: HbR peak\n    test: Friedman\n    p: 2.27e-12\n    corrected: FDR (Benjamini-Hochberg), q = 2.04E-11\n    n: 17 Sham mice, 8 ROIs\n  - about: GCaMP increase\n    test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    p: 7.23e-12\n    corrected: FDR (Benjamini-Hochberg), q = 2.17E-11\n    n: 17 Sham mice, 8 ROIs\n  - about: HbO increase\n    test: Friedman\n    p: 3.66e-11\n    corrected: FDR (Benjamini-Hochberg), q = 8.22E-11\n    n: 17 Sham mice, 8 ROIs\n  - about: HbR decrease\n    test: repeated-measures ANOVA\n    p: 1.94e-06\n    corrected: FDR (Benjamini-Hochberg), q = 1.94E-06\n    n: 17 Sham mice, 8 ROIs\n  - about: delay\n    test: Friedman\n    p: 2.93e-09\n    corrected: FDR (Benjamini-Hochberg), q = 3.76E-09\n    n: 17 Sham mice, 8 ROIs\n  - about: response strength\n    test: Friedman\n    p: 4.85e-08\n    corrected: FDR (Benjamini-Hochberg), q = 5.45E-08\n    n: 17 Sham mice, 8 ROIs\n  - about: response strength increase\n    test: Friedman\n    p: 7.22e-10\n    corrected: FDR (Benjamini-Hochberg), q = 1.30E-09\n    n: 17 Sham mice, 8 ROIs\n  data: dataset\n  criterion: Sham mice, A1, the nine parameters per mouse and ROI (common method, GetSpecs), and\n    per parameter the test chosen as in StatsNVCinRS.m (Anderson-Darling, Mauchly,\n    Greenhouse-Geisser, else Friedman), BH FDR over the nine. Reproduced when q < 0.05 for all\n    nine; partially reproduced for five to eight; the test chosen for each parameter is reported\n    beside the paper's.\n- id: fig3c-gcamp-right-higher-than-left\n  statement: For every region, the right hemisphere shows a significantly higher GCaMP peak, and\n    a higher GCaMP increase, than its left homotopic counterpart.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 4;\n    Figure 3C; Table 1B; Discussion, Left versus right brain area differences\n  quote: First, when looking at the detected spontaneous activation of GCaMP and the increase of\n    GCaMP, we see that, in all regions of interest, the right version showed a significantly\n    higher peak than its left homotopic counterpart.\n  statistics:\n  - about: GCaMP peak, ML against MR, RL against RR, SL against SR, VL against VR\n    test: Tukey-Kramer post hoc after repeated-measures ANOVA\n    p: 0.05\n    p_relation: \"<\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: Sham mice, A1, GCaMP peak and GCaMP increase per mouse and ROI (common method); the\n    post hoc as in StatsNVCinRS.m. Table 1B gives, for peak, p = 4.65E-04 (M), 4.21E-03 (R),\n    3.24E-05 (S), 1.54E-04 (V), and for increase 9.71E-04, 2.89E-02, 1.16E-04, 2.21E-03.\n    Reproduced when, for all four homotopic pairs and both parameters, the right value is higher\n    (group median, or mean, the two readings) and the post hoc p < 0.05; partially reproduced\n    when this holds for the peak in all four pairs but not for every increase pair, or for at\n    least two pairs of each.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig3c-motor-lowest-gcamp-peak\n  statement: Within each hemisphere the motor region has a significantly lower GCaMP peak than the\n    other regions, a difference that disappears when measured by the GCaMP increase.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 4;\n    Figure 3C; Table 1B\n  quote: The left motor region was significantly lower than all other left GCaMP peaks, and the\n    same was true for the right motor region compared with the other right regions of interest.\n    This significance disappeared when measured by the amount of increase.\n  data: dataset\n  criterion: Sham mice, A1, GCaMP peak and increase per mouse and ROI, post hoc as in\n    StatsNVCinRS.m. The paper's own Table 1B does not fully support the text, ML against VL has p\n    = 0.270 for the peak, and for the increase ML against SL (0.0166), MR against SR (1.43E-05) and\n    MR against VR (0.0386) stay below 0.05; this is recorded, not corrected. Reproduced when, in\n    each hemisphere, the motor peak is lowest (median or mean) and its post hoc p < 0.05 against\n    all three other same-side regions, and none of these six comparisons is significant for the\n    increase. Partially reproduced when the motor peak is lowest in both hemispheres and\n    significantly lower than at least two of the three other regions on each side, whatever the\n    increase shows. The post hoc p-values are reported beside Table 1B's.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig3c-hbo-sensory-visual-higher\n  statement: The sensory and visual areas show a larger HbO influx than the motor and\n    retrosplenial areas; by HbO increase, every sensory and visual area differs significantly from\n    every motor and retrosplenial area except the right retrosplenial area.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 5;\n    Figure 3C; Table 1B\n  quote: In general, the sensory and visual areas show an increased HbO influx compared with the\n    motor and retrosplenial areas, where all sensory and visual areas except for the right\n    retrosplenial area differ significantly from all motor and retrosplenial areas when measured\n    by the HbO increase.\n  statistics:\n  - about: HbO increase, the 12 pairs of SL, SR, VL, VR against ML, MR, RL\n    test: Tukey-Kramer post hoc after Friedman\n    p: 0.05\n    p_relation: \"<\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: Sham mice, A1, HbO increase per mouse and ROI (common method); Friedman post hoc as\n    in StatsNVCinRS.m (multcompare on Friedman ranks, Tukey-Kramer). In Table 1B the 12 pairs of\n    SL, SR, VL, VR against ML, MR, RL all have p < 0.05 and the 4 pairs with RR do not. Reproduced\n    when at least 10 of those 12 pairs have p < 0.05 with the sensory or visual value higher\n    (median or mean), and no fewer than 10 of the 12 are higher; partially reproduced for 6 to 9.\n    The four RR pairs are reported.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig3c-hbr-retrosplenial-highest\n  statement: The retrosplenial area shows the highest HbR peak and the largest HbR decrease;\n    retrosplenial regions have a higher HbR peak than sensory and visual regions.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 6;\n    Figure 3C; Table 1B; Abstract (Results)\n  quote: The retrosplenial area shows the highest peak in HbR, as well as the largest decrease.\n  statistics:\n  - about: HbR peak, RL and RR against SL, SR, VL, VR (8 pairs)\n    test: Tukey-Kramer post hoc after Friedman\n    p: 0.05\n    p_relation: \"<\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: Sham mice, A1, HbR peak and HbR decrease per mouse and ROI (common method, the code's\n    definitions); post hoc as in StatsNVCinRS.m. In Table 1B all 8 HbR-peak pairs of RL or RR\n    against SL, SR, VL, VR have p < 0.05. Reproduced when the two retrosplenial ROIs have the two\n    highest HbR peaks and are among the three largest HbR decreases (median over mice, or mean,\n    the two readings), and at least 6 of the 8 HbR-peak pairs are significant with retrosplenial\n    higher. Partially reproduced when the post hoc part holds but the ranking does not.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig3c-no-hemisphere-difference-hemodynamics\n  statement: Neither HbO nor HbR shows a difference between homotopic left and right regions, in\n    peak or in increase or decrease, unlike GCaMP.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 6;\n    Discussion, Left versus right brain area differences, paragraph 2; Table 1B\n  quote: Interestingly, neither HbO nor HbR results seem to show a difference between hemispheres,\n    whereas this difference is very apparent in the GCaMP data.\n  statistics:\n  - about: HbO peak, HbO increase, HbR peak, HbR decrease, the four homotopic pairs\n    test: Tukey-Kramer post hoc\n    p: 0.05\n    p_relation: \">\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: A claim of absence, judged on the paper's test, the post hoc of StatsNVCinRS.m on\n    HbO peak, HbO increase, HbR peak and HbR decrease (Sham, A1), at p < 0.05. Reproduced when none\n    of the 16 homotopic comparisons (ML-MR, RL-RR, SL-SR, VL-VR for four parameters) is\n    significant; not reproduced when any is. The right minus left median of each is reported.\n- id: fig3c-delay-retrosplenial-longest\n  statement: The delay from the GCaMP peak to the HbO peak is longest in the retrosplenial area and\n    differs significantly from the shorter delays of the sensory and visual areas; the motor\n    region does not differ significantly from any other region.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 7;\n    Figure 3C; Table 1B\n  quote: The delay of the HbO peak compared with the GCaMP peak is the longest in the\n    retrosplenial area and differed significantly from the shorter delays of the sensory and\n    visual areas. The motor region did not differ significantly from any of the other regions.\n  statistics:\n  - about: delay, RL and RR against SL, SR, VL, VR (8 pairs)\n    test: Tukey-Kramer post hoc after Friedman\n    p: 0.05\n    p_relation: \"<\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: Sham mice, A1, delay per mouse and ROI (GetSpecs), post hoc as in StatsNVCinRS.m.\n    Reproduced when the two retrosplenial ROIs have the longest delays (median or mean), at least\n    6 of the 8 retrosplenial against sensory or visual pairs have p < 0.05, and none of the 13\n    pairs involving ML or MR has p < 0.05 (Table 1B, all 0.0547 or above). Partially reproduced\n    when the retrosplenial part holds but a motor pair is significant.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig3c-strength-homotopic-differences\n  statement: NVC strength differs between the homotopic sensory regions and between the\n    homotopic visual regions, by peaks and by increases, and between the homotopic motor regions\n    by increase, with stronger NVC in the left regions, mirroring the GCaMP differences.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 8;\n    Discussion, Left versus right brain area differences, paragraph 2; Table 1B\n  quote: The strength of the neurovascular coupling shows significant differences between the\n    homotopic regions of the sensory and visual areas, both when measured at the peaks and when\n    measured by increases. Furthermore, the homotopic regions of the motor cortex show a\n    significant difference when measured by increase.\n  statistics:\n  - about: response strength, SL-SR and VL-VR\n    test: Tukey-Kramer post hoc after Friedman\n    p: 0.0177\n    n: 17 Sham mice\n  - about: response strength increase, SL-SR, VL-VR and ML-MR\n    test: Tukey-Kramer post hoc after Friedman\n    p: 0.05\n    p_relation: \"<\"\n    n: 17 Sham mice\n  data: dataset\n  criterion: Sham mice, A1, response strength and strength of increase per mouse and ROI\n    (GetSpecs, StatsNVCinRS.m), post hoc as there. Table 1B gives SL-SR 1.77E-02 and VL-VR\n    1.77E-02 for strength, and SL-SR 3.72E-05, VL-VR 1.10E-02, ML-MR 4.31E-02 for strength of\n    increase. Reproduced when these five comparisons have p < 0.05 with the left value higher\n    (median or mean); partially reproduced for three or four.\n  depends_on:\n  - table1-nvc-differs-between-areas\n- id: fig4b-hbo-detected-curves\n  statement: Around spontaneous HbO activations the hemodynamic response is larger and the GCaMP\n    response smaller than around GCaMP activations, and HbO rises before the GCaMP curve departs\n    from zero.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous HbO Activation, paragraph 2;\n    Figure 4A and 4B\n  quote: Comparing the average curves around the detected spontaneous HbO increase, a larger\n    hemodynamic but smaller GCaMP response can be seen. Furthermore, the oscillating effect of HbO\n    has disappeared in favor of an increase of HbO before the GCaMP curve shows a clear divergence\n    from zero.\n  data: dataset\n  criterion: Sham mice, A1, whole brain. Curves locked to HbO events detected as GCaMP events are\n    (common method, plotNVCinRS.m type \"HbO\"); GCaMP peak taken as the last local maximum before\n    the HbO peak (GetSpecs, HbO branch). Reproduced when, in the group-average curves, the HbO\n    peak is larger and the GCaMP peak smaller than in the GCaMP-locked curves, and HbO at the\n    GCaMP peak frame is already above its value 2 s earlier; partially reproduced when the size\n    comparison holds but the timing does not.\n- id: fig8cd-detection-matches\n  statement: Over the whole brain, a detected spontaneous HbO activation is preceded within 2 s by\n    a detected GCaMP activation in 50.5% of cases (Sham 49.6%, CaCl 51.5%), and a detected GCaMP\n    activation is followed within 2 s by a detected HbO activation 10.8% of the time (Sham 10.6%,\n    CaCl 11.1%).\n  source: Results, Neurovascular Coupling in Sham, Spontaneous HbO Activation, paragraph 2;\n    Figure 8C and 8D (Appendix B)\n  quote: On average, over the whole brain, a detected spontaneous HbO activation was preceded by a\n    GCaMP spike that went over the detection threshold in 50.5% of the cases (Sham: 49.6%, CaCl:\n    51.5%). On the other hand, detected spontaneous GCaMP activations were followed by a detected\n    HbO activation 10.8% of the time (Sham: 10.6%, CaCl: 11.1%)\n  data: dataset\n  expected:\n  - quantity: HbO activations preceded by GCaMP activation, all mice\n    value: 50.5\n    tolerance: 5.05\n    unit: \"%\"\n  - quantity: HbO activations preceded by GCaMP activation, Sham\n    value: 49.6\n    tolerance: 4.96\n    unit: \"%\"\n  - quantity: HbO activations preceded by GCaMP activation, CaCl\n    value: 51.5\n    tolerance: 5.15\n    unit: \"%\"\n  - quantity: GCaMP activations followed by HbO activation, all mice\n    value: 10.8\n    tolerance: 1.08\n    unit: \"%\"\n  - quantity: GCaMP activations followed by HbO activation, Sham\n    value: 10.6\n    tolerance: 1.06\n    unit: \"%\"\n  - quantity: GCaMP activations followed by HbO activation, CaCl\n    value: 11.1\n    tolerance: 1.11\n    unit: \"%\"\n  criterion: A1, as in NumberOfActivations.m and plotNrOfActivations.m. Events per pixel by the\n    common method for GCaMP and HbO. For each pixel, the fraction of GCaMP onsets with an HbO\n    onset in the same frame or the next 30 frames (2 s), and the fraction of HbO onsets with a\n    GCaMP onset in the 30 frames before or the same frame; onsets too close to the recording edge\n    to have a full 2 s window are skipped; pixels without both kinds of event left out. Per mouse,\n    the mean over whole-brain pixels; the group value is the mean over mice (both groups for\n    \"all\"). Reproduced when the six values are within tolerance; partially reproduced when the\n    two \"all mice\" values are and some group values are not.\n- id: fig8ef-random-matches\n  statement: With randomly timed activations (same number per pixel), random GCaMP timepoints are\n    followed by HbO activations 5.1% of the time (Sham 5.2%, CaCl 5.0%) and random HbO timepoints\n    are preceded by GCaMP activations 25.8% of the time (Sham 25.7%, CaCl 26.0%), below the\n    observed matches.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous HbO Activation, paragraph 2;\n    Figure 8E and 8F (Appendix B)\n  quote: For these random cases, random GCaMP timepoints were followed by HbO activations 5.1 % of\n    the time (Sham: 5.2%, CaCl: 5.0%), whereas random HbO timepoints were preceded by GCaMP\n    activations 25.8% [Sham: 25.7%, CaCl: 26.0%\n  data: dataset\n  expected:\n  - quantity: random GCaMP timepoints followed by HbO activation, all mice\n    value: 5.1\n    tolerance: 0.51\n    unit: \"%\"\n  - quantity: random GCaMP timepoints followed by HbO activation, Sham\n    value: 5.2\n    tolerance: 0.52\n    unit: \"%\"\n  - quantity: random GCaMP timepoints followed by HbO activation, CaCl\n    value: 5.0\n    tolerance: 0.5\n    unit: \"%\"\n  - quantity: random HbO timepoints preceded by GCaMP activation, all mice\n    value: 25.8\n    tolerance: 2.58\n    unit: \"%\"\n  - quantity: random HbO timepoints preceded by GCaMP activation, Sham\n    value: 25.7\n    tolerance: 2.57\n    unit: \"%\"\n  - quantity: random HbO timepoints preceded by GCaMP activation, CaCl\n    value: 26.0\n    tolerance: 2.6\n    unit: \"%\"\n  criterion: As fig8cd-detection-matches, with each pixel's onsets replaced by the same number of\n    frames drawn uniformly at random over the recording (NumberOfActivations.m type \"random\",\n    round(rand*(N-1))+1, duplicates collapsing), matched against the real onsets of the other\n    signal. The random seed is a standard choice that cannot change the outcome much; the mean of\n    10 draws is reported with its range. Reproduced when the six values are within tolerance and\n    both random \"all mice\" values are below the observed ones of fig8cd-detection-matches.\n  depends_on:\n  - fig8cd-detection-matches\n- id: fig8ab-gcamp-more-events\n  statement: GCaMP crossed the detection threshold about 10 times more often than HbO.\n  source: Results, Neurovascular Coupling in Sham, Spontaneous HbO Activation, paragraph 2;\n    Figure 8A and 8B (Appendix B)\n  quote: GCaMP crossed the threshold ∼ 10 times more often than HbO\n  data: dataset\n  expected:\n  - quantity: ratio of GCaMP to HbO detected activations, whole brain, A1\n    value: 10\n    tolerance: 2.5\n  criterion: A1, numbers of onsets summed over whole-brain pixels per mouse, as in\n    NumberOfActivations.m (Figure 8A and 8B). The tolerance is 25% because the paper gives the\n    ratio as approximate (\"∼ 10 times\"). The paper does not say how the ratio is formed; readings\n    (a) ratio of the group means of the counts; (b) mean of the per-mouse ratios; (c) median of\n    the per-mouse ratios; all mice, or Sham only. Reproduced when a reading is within tolerance.\n- id: fig9-ultrasound-diameter-change\n  statement: The right carotid artery of CaCl mice shows significantly less diameter change during\n    the heart pressure pulse than that of Sham mice.\n  source: Results, Neurovascular Coupling with Rigidified Artery, paragraph 1; Figure 9B (Appendix\n    C); Methods, Statistics, Ultrasound\n  quote: Ultrasound measurements on the diameter change of the right carotid artery were done on a\n    subset of the mice and showed significantly less diameter change during the heart pressure\n    pulse for the CaCl group\n  statistics:\n  - test: two-sample t-test\n    p: 0.04\n    n: 7 CaCl and 6 Sham mice\n  data: dataset\n  criterion: M-mode diameter change (maximum minus minimum of the diameter averaged over 2 to 3\n    heartbeat cycles), per mouse, as in the Methods (Ultrasound imaging) and USGui. Two-sample\n    t-test, CaCl against Sham. Reproduced when p < 0.05 with CaCl smaller.\n- id: table2-nvc-no-group-difference\n  statement: None of the nine NVC parameters in the right hemisphere differs between CaCl and Sham\n    mice over the three acquisitions.\n  source: Results, Neurovascular Coupling with Rigidified Artery, paragraph 1; Figure 5; Table 2\n    (Appendix G)\n  quote: Statistics show no significant difference between CaCl and Sham groups, and thus, no\n    post-hoc analysis was performed\n  statistics:\n  - about: GCaMP peak\n    test: repeated-measures ANOVA\n    p: 0.944\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n    n: 14 CaCl and 17 Sham mice\n  - about: HbO peak\n    test: repeated-measures ANOVA\n    p: 0.491\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: HbR peak\n    test: Mack-Skillings\n    p: 0.34\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: GCaMP increase\n    test: repeated-measures ANOVA\n    p: 0.979\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: HbO increase\n    test: repeated-measures ANOVA\n    p: 0.715\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: HbR decrease\n    test: Mack-Skillings\n    p: 0.543\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: delay\n    test: Mack-Skillings\n    p: 0.434\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: response strength\n    test: Mack-Skillings\n    p: 0.877\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  - about: response strength increase\n    test: Mack-Skillings\n    p: 0.763\n    corrected: FDR (Benjamini-Hochberg), q = 0.979\n  data: dataset\n  criterion: A claim of absence, judged on the paper's test, StatsNVCinCaClvsSham.m, on the\n    right-hemisphere parameters (GetSpecs on the \"Right\" hemisphere mask of GetAverageCurves.m)\n    of A1 to A3; per parameter, the group term of the mixed repeated-measures ANOVA or the\n    Mack-Skillings test as the code's assumption checks choose, BH FDR over nine. Reproduced when\n    no parameter has q < 0.05; not reproduced when any does. Group medians per acquisition are\n    reported.\n- id: fig11-nvc-no-group-difference-areas\n  statement: The NVC parameters of the individual brain areas show no visible difference between\n    CaCl and Sham mice over the three acquisitions.\n  source: Figure 11 (Appendix F); Discussion, Calcium Rigidification Effect\n  quote: However, the neurovascular coupling showed no significant difference in any of the\n    measured parameters as an effect of rigidification of the carotid artery.\n  data: dataset\n  criterion: The paper reports statistics for the right hemisphere only (Table 2); for the eight\n    areas it shows boxplots (plotNVCAllAcq.m \"BigROI\") without a test. As a variant of\n    table2-nvc-no-group-difference, the same test is run per area; the claim is judged as there,\n    on the right hemisphere, and the per-area results are reported without deciding the outcome.\n  depends_on:\n  - table2-nvc-no-group-difference\n- id: fig6a-rsn-homotopic-retrosplenial-visual\n  statement: In all modalities homotopic seeds are strongly correlated, the two retrosplenial seeds\n    in particular; retrosplenial and visual seeds are strongly correlated with each other, and\n    visual and motor seeds weakly.\n  source: Results, Resting State Networks, paragraph 1; Figure 6A\n  quote: Homotopic seeds were strongly correlated, with the retrosplenial seeds in particular\n    showing a strong correlation in all modalities ... Retrosplenial and visual areas also tend to\n    be strongly correlated to each other, whereas weaker connectivity was found between visual and\n    motor areas.\n  data: dataset\n  criterion: Seed correlation matrices by the common method (GetSeeds, CorrMatricesAllAcq; no\n    GSR), A1, the mean over mice of each group as in Figure 6A, for GCaMP, HbO and HbR. Thresholds\n    are not in the paper; here, per modality and group, (1) the mean of the 4 homotopic pairs\n    exceeds the mean of the 24 other pairs; (2) RL-RR is among the 3 highest of the 28 pairs; (3)\n    the mean of the 4 retrosplenial-visual pairs exceeds the mean of the 4 visual-motor pairs.\n    Reproduced when all three hold in all three modalities for both groups; partially reproduced\n    when they hold in at least two modalities.\n- id: fig6a-hbr-higher-connectivity\n  statement: The general connectivity between seeds is much higher in HbR than in GCaMP or HbO.\n  source: Results, Resting State Networks, paragraph 1; Figure 6A\n  quote: The general connectivity between seeds derived from HbR is much higher than that in GCaMP\n    or HbO.\n  data: dataset\n  criterion: As fig6a-rsn-homotopic-retrosplenial-visual (A1, no GSR), the mean of the 28\n    off-diagonal correlations. Readings, (a) in the group-average matrices; (b) per mouse, HbR\n    higher than both GCaMP and HbO in most mice. Reproduced when HbR is higher than both in each\n    group under a reading; the per-modality means are reported.\n- id: fig6a-sensory-motor-gcamp-stronger\n  statement: Sensory and motor seeds are strongly correlated in GCaMP but much more weakly in the\n    hemodynamic signals.\n  source: Results, Resting State Networks, paragraph 1; Figure 6A; Discussion, Resting State\n    Networks in Sham, paragraph 2\n  quote: Interestingly, where sensory and motor seeds measured with GCaMP showed a strong\n    correlation, this correlation was a lot weaker in the hemodynamic components.\n  data: dataset\n  criterion: As fig6a-rsn-homotopic-retrosplenial-visual (A1, no GSR, group-average matrices).\n    The paper does not say which sensory-motor pairs; readings, (a) the ipsilateral pairs SL-ML\n    and SR-MR; (b) all four sensory-motor pairs. Reproduced when, under a reading and in both\n    groups, the mean sensory-motor correlation in GCaMP exceeds that in HbO and in HbR, and in\n    GCaMP it is above the median of the 28 GCaMP pairs. The Fisher-z differences per mouse are\n    reported.\n- id: table4-rsn-stable-over-time\n  statement: The correlation matrices are robust over time, with no significant difference over\n    the three acquisitions.\n  source: Results, Resting State Networks, paragraph 1; Table 4 (Appendix K)\n  quote: Last, the correlation matrices were very robust over time, with no significant difference\n    over the three acquisitions ( Table 4 in Appendix K ).\n  statistics:\n  - test: Friedman test per seed pair, A1 to A3\n    p: 0.05\n    p_relation: \">\"\n    corrected: FDR (Benjamini-Hochberg) over 28 seed pairs, q-values\n  data: dataset\n  criterion: A claim of absence, judged on the paper's test, CorrMatricesStatsA1A2A3.m (no GSR).\n    Per modality and seed pair, Fisher-z correlations of all mice of both groups with all three\n    acquisitions, Friedman over A1 to A3, BH FDR over the 28 pairs. Reproduced when no q < 0.05 in\n    any modality; not reproduced when any is. Uncorrected p < 0.05 counts are reported.\n- id: table3-rsn-no-group-difference\n  statement: No seed pair correlation differs between CaCl and Sham mice in any acquisition or\n    modality; before FDR only two GCaMP pairs at the third acquisition had p < 0.05 (RR-SR p =\n    0.049, SL-SR p = 0.028), both q = 0.554 after FDR.\n  source: Results, Resting State Networks, paragraph 2; Figure 6B; Table 3 (Appendix J)\n  quote: Statistics show no significant differences in any of the ROI pairs between the two groups\n    in any of the three acquisition times and modalities ( Tables 3 and 4 in Appendix J ). Even\n    before multiple testing correction (FDR), only two seed pairs of GCaMP data showed a p -value\n    below 0.05 in acquisition 3\n  statistics:\n  - about: GCaMP A3, RR-SR\n    test: Mann-Whitney U\n    p: 0.049\n    corrected: FDR (Benjamini-Hochberg), q = 0.554\n  - about: GCaMP A3, SL-SR\n    test: Mann-Whitney U\n    p: 0.028\n    corrected: FDR (Benjamini-Hochberg), q = 0.554\n  data: dataset\n  criterion: A claim of absence, judged on the paper's test, CorrMatricesStats.m (no GSR). Per\n    modality (GCaMP, HbO, HbR), acquisition (A1 to A3) and seed pair, Mann-Whitney U on Fisher-z\n    correlations, CaCl against Sham, BH FDR over the 28 pairs. Reproduced when no q < 0.05 in the\n    nine modality and acquisition sets; not reproduced when any is. The pairs with uncorrected p\n    < 0.05 are reported beside the paper's two.\n- id: fig13-gsr-same-conclusion\n  statement: Correlation matrices computed with global signal regression lead to the same\n    conclusion as those without.\n  source: Discussion, Resting State Networks in Sham, paragraph 3; Figure 13 (Appendix I)\n  quote: However, as global factors such as changes in LED intensity can confound the data,\n    correlation matrices after GSR are shown in Fig. 13 in Appendix I . The results for both\n    methods come to the same conclusion.\n  data: dataset\n  criterion: As table3-rsn-no-group-difference and table4-rsn-stable-over-time, on timecourses\n    after GSR (GetTimecourses.m, GSR = 1, the brain-mean regressed out per pixel). The paper gives\n    no table for GSR. Reproduced when neither test finds any q < 0.05 after GSR.\n  depends_on:\n  - table3-rsn-no-group-difference\n  - table4-rsn-stable-over-time\n- id: fig7-movement-no-group-difference\n  statement: The number of frames with movement does not differ between CaCl and Sham groups at\n    any acquisition.\n  source: Methods, Statistics, Movement; Figure 7 (Appendix A)\n  quote: Movement did not differ significantly between groups in the GCaMP acquisitions (A1: p =\n    0.37 , A2: p = 0.39 , A3: p = 0.32 ), as tested with Kruskal–Wallis tests.\n  statistics:\n  - about: A1\n    test: Kruskal-Wallis\n    p: 0.37\n  - about: A2\n    test: Kruskal-Wallis\n    p: 0.39\n  - about: A3\n    test: Kruskal-Wallis\n    p: 0.32\n  data: dataset\n  criterion: A claim of absence, judged on the paper's test. Per mouse and acquisition, the number\n    of frames marked as moving from the treadmill (MovMask, before the 1 s padding is the reading\n    of Figure 7's \"frames where the mouse was moving\"; with the padding as a variant); a\n    Kruskal-Wallis test of CaCl against Sham per acquisition (CombinedMovementPlot.m). Reproduced\n    when p >= 0.05 at all three; not reproduced when any is below.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2 && grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/MarkMovedFrames.m | sed -n 40,100p; grep -n "Movement\|sum(\|MovMask" GeneralFunctions/CombinedMovementPlot.m | head
```

```
AnalogIN = [AnalogIN; tmp];
end

TreadmillFull = AnalogIN(:,5);

CamTrigger = AnalogIN(:,1);
CamTrigger(CamTrigger > 4) = 5;
CamTrigger(CamTrigger < 1) = 0;
if CamTrigger(1) == 5
    firstzero = find(CamTrigger == 0, 1);
    StartAcq = firstzero + find(CamTrigger(firstzero:end) == 5, 1);
else 
    StartAcq = find(CamTrigger == 5, 1);
end

TreadmillFull = TreadmillFull(StartAcq:end);

clear aiFilesList AnalogIN data ind tmp firstzero 

TreadmillFull = TreadmillFull - median(TreadmillFull);
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='claims/bakker-2025.yaml'
s=open(p).read()
old="""    of frames marked as moving from the treadmill (MovMask, before the 1 s padding is the reading
    of Figure 7's "frames where the mouse was moving"; with the padding as a variant); a
    Kruskal-Wallis test"""
new="""    of frames marked as moved in MovMask (MarkMovedFrames.m, treadmill signal above 0.01 after
    removing its median, padded by 1 s each side; the count without the padding is shown as a
    variant, since Figure 7 says "frames where the mouse was moving"); a Kruskal-Wallis test"""
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
grep -n ": .*: \|^    .*[^\"]: " claims/bakker-2025.yaml | grep -v "^\S*#" | head -30
```

```
132:    value: 1.0
133:    tolerance: 0.25
134:    unit: s
190:    test: repeated-measures ANOVA, Greenhouse-Geisser corrected
191:    p: 5.02e-12
192:    corrected: FDR (Benjamini-Hochberg), q = 2.17E-11
193:    n: 17 Sham mice, 8 ROIs
195:    test: repeated-measures ANOVA, Greenhouse-Geisser corrected
196:    p: 1.52e-09
197:    corrected: FDR (Benjamini-Hochberg), q = 2.28E-09
198:    n: 17 Sham mice, 8 ROIs
200:    test: Friedman
201:    p: 2.27e-12
202:    corrected: FDR (Benjamini-Hochberg), q = 2.04E-11
203:    n: 17 Sham mice, 8 ROIs
205:    test: repeated-measures ANOVA, Greenhouse-Geisser corrected
206:    p: 7.23e-12
207:    corrected: FDR (Benjamini-Hochberg), q = 2.17E-11
208:    n: 17 Sham mice, 8 ROIs
210:    test: Friedman
[... 10 more lines not kept]
```

**Agent**

Better check: parse YAML and find scalar values containing ": ".

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/bakker-2025.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(path, '|', x[:80])
walk(d)
print(len(d['claims']))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
    node = self.compose_sequence_node(anchor)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/bakker-2025.yaml'
lines=open(p).read().split('\n')
out=[]
i=0
targets=('a detected spontaneous HbO activation was preceded','random GCaMP timepoints were followed','Movement did not differ significantly')
while i<len(lines):
    l=lines[i]
    if l.startswith('  quote: ') and any(t in l or (i+1<len(lines) and t in lines[i+1]) for t in targets):
        out.append('  quote: >-'); out.append('    '+l[len('  quote: '):]); i+=1
        while i<len(lines) and lines[i].startswith('    ') : out.append(lines[i]); i+=1
        continue
    out.append(l); i+=1
open(p,'w').write('\n'.join(out))
EOF
grep -n "quote: >-" -A1 claims/bakker-2025.yaml
```

```
423:  quote: >-
424-    On average, over the whole brain, a detected spontaneous HbO activation was preceded by a
--
469:  quote: >-
470-    For these random cases, random GCaMP timepoints were followed by HbO activations 5.1 % of
--
702:  quote: >-
703-    Movement did not differ significantly between groups in the GCaMP acquisitions (A1: p =
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/bakker-2025.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and (': ' in x or '—' in x or 'rather' in x): print(path, '|', x[:80])
walk(d)
c=d['claims'];print(len(c), sum('quote' in x for x in c), sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c))
EOF
python tools/claims_check.py claims/bakker-2025.yaml paper/10.1117-1.nph.12.s1.s14606.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def .*value\|forms\|E-\|e-\|NOT FOUND" tools/claims_check.py | head -30
```

```
7:confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
28:INLINE = (r"</?(italic|bold|sup|sub|sc|underline|xref|ext-link|named-content|inline-formula|mml:[a-z]+"
63:def printed_forms(v: float) -> set[str]:
64:    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
90:                print("QUOTE NOT FOUND", c["id"])
97:                if not any(f in t for f in printed_forms(v) for t in texts):
98:                    print("VALUE NOT FOUND (confirm by reading)", c["id"], v)
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py",
 "offset": 60,
 "limit": 45
}
```

```
60	    return False
61	
62	
63	def printed_forms(v: float) -> set[str]:
64	    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
65	    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
66	    if 0 < abs(v) < 1:
67	        m, e = f"{v:.3e}".split("e")
68	        m, e = f"{float(m):g}", str(int(e))
69	        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
70	        if m == "1":
71	            out.add(f"10{e}")
72	    if 0 < abs(v) < 0.001:
73	        plain = f"{v:.12f}".rstrip("0")
74	        out |= {plain, plain.lstrip("0")}
75	    return {f.lower() for f in out}
76	
77	
78	def check(claims_path: Path, paper_paths: list[Path]) -> int:
79	    doc = yaml.safe_load(claims_path.read_text())
[... 25 more lines not kept]
```

**Agent**

I wrote `claims/bakker-2025.yaml`: 27 claims. It parses, matches the schema, and every quote matches the text word for word. The checker still exits non-zero on 8 p-values (details below). Nothing is committed.

**Text read**
- The version of record, open access, from Europe PMC (PMC11792086, JATS flattened). It includes the Methods, figure legends and Appendices A to K, which are the paper's supplement (Tables 1A, 1B and 2 in full).
- No PDF was supplied. The cells of Tables 3 and 4 are flattened into a long list, so I relied on their legends and the Results sentences that state their outcome.
- Code: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe. It settled the event detection, how each of the nine coupling parameters is defined, the choice of test for each, the FDR step, the seeds (3×3 pixels at each region's centroid), the correlation and frame exclusion, and the matching within 2 s.
- The hemodynamic correction and the HbO/HbR computation run through Labeo's umIT package, which is not in that repository; I did not read it.

**Counts**
- 27 claims, all with quotes.
- 12 have statistics.
- All 27 have criteria; 4 also have expected values: the ~1 s HbO delay, the matched-activation percentages, the random-timing percentages, and the ~10× ratio of GCaMP to HbO events.

**Checker result.** The 8 flagged values are Table 2's p-values and one Table 1B value (1.77E−02). They are printed in a form like `9.44E−01`, which the checker cannot match. I checked each one against the tables by reading.

**Details the paper leaves open, and the readings named**
- **Group summary for "highest/lower/larger" (Figs 3C, 6A):** median over mice, or mean.
- **The ~1 s delay:** median of per-mouse delays, mean, or the delay of the group-average curve. The tolerance is 0.25 s because the paper gives the value only as approximate.
- **"~10 times more often":** ratio of group means, mean of per-mouse ratios, or median of per-mouse ratios; all mice or Sham only. Tolerance 25%, for the same reason.
- **Which sensory–motor pairs:** the two same-side pairs, or all four.
- **"Higher connectivity" in HbR:** compared on the group-average matrix, or per mouse.
- **Movement counts:** moved frames with the 1 s padding the code adds, or without it as a variant.
- **No threshold in the paper:** "strong/weak correlation", "back around baseline", the dip and undershoot shape, and "very similar" unfiltered curves. The thresholds in those criteria are mine, and each criterion says so.

**Gaps and inconsistencies in the paper**
- **Motor-cortex claim vs its own table:** the text says the motor region's GCaMP peak is lower than every other region on its side. Table 1B gives p = 0.27 for left motor vs left visual. It also says this difference "disappeared" when measured by the increase, but three increase comparisons stay below 0.05. Both are recorded in that claim's criterion.
- **Unexplained mice:** 34 mice are listed, but the groups add up to 15 CaCl + 17 Sham. The paper never says what happened to the other 2.
- **No tests for some findings:** the per-area group comparison (Fig 11) and the GSR result have no statistics in the paper.
- **The dataset may be small:** the archive summary lists 1 subject and 3 files, and the code's README calls the DANDI data "Example data". If so, the group claims can't be tested there. I left that for the author to establish and did not look at the data.

## End of run

35 turns, 5 minutes, $2.50 at API prices, result: success.
