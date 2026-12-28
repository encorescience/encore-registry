# perrenoud-2022 · claims · run 50848898419

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/; wc -l paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0270981.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0270981.txt",
 "offset": 315
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplementary legends are present. Next I'll check the dataset record and look for any linked code.

**Agent calls Bash**

```bash
cat papers/datasets/perrenoud-2022.yaml 2>/dev/null; ls DRYAD-37pvmcvp1 dryad-37pvmcvp1 2>/dev/null; grep -rl "37pvmcvp1" --include=*.yaml --include=*.json . 2>/dev/null | grep -v transcripts | head; grep -n -i "github\|code\|availab" paper/*.txt | head; unzip -l paper/*.docx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-37pvmcvp1.yaml; python3 -c "
import json;d=json.load(open('targets/dryad.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if '37pvmcvp1' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; cd $TMPDIR && rm -rf s10 && mkdir s10 && cd s10 && unzip -q paper/*.docx && python3 -c "
import openpyxl;wb=openpyxl.load_workbook('word/embeddings/Microsoft_Excel_Worksheet.xlsx')
for ws in wb:
  for r in ws.iter_rows(values_only=True):
    if any(c is not None for c in r): print(r)
"
```

Result: not kept, because it reads the paper's text.

**Agent**

The analysis code is on Zenodo (10.5281/zenodo.6723946), linked from the Dryad record. I'll read the S1 Table and then try to fetch that code.

**Agent calls Bash**

```bash
cd $TMPDIR/s10 && mkdir -p x && cd x && unzip -o -q ../word/embeddings/Microsoft_Excel_Worksheet.xlsx && cat xl/sharedStrings.xml | sed 's/<[^>]*>/ /g' | tr -s ' '; echo; sed 's/<row/\n<row/g' xl/worksheets/sheet1.xml | sed 's/<c r="\([A-Z0-9]*\)"[^>]*>\(<f>[^<]*<\/f>\)\?<v>\([^<]*\)<\/v>/ \1=\3/g; s/<[^>]*>//g'
```

```
VGluT1 NOS1 PV CR NPY SOM CCK 


 B1=0 C1=1 D1=2 E1=3 F1=4 G1=5 H1=6
 A2=0 C2=9.0968947975357928E-2 D2=0.39802471950693774 E2=9.8232745075192973E-3 F2=0.78419122940161912 G2=0.47202080912902211 H2=0.60477285448590035
 A3=1 B3=9.09689479753579E-2 D3=0.54280245375737324 E3=0.89434904029975781 F3=0.39802471950693796 G3=0.50551008735101766 H3=0.52290323451267073
 A4=2 B4=0.39802471950693796 C4=0.54280245375737324 E4=0.14406073723221224 F4=9.0968947975357928E-2 G4=0.50551008735101766 H4=0.33790401910300516
 A5=3 B5=9.8232745075192973E-3 C5=0.89434904029975781 D5=0.14406073723221224 F5=1 G5=0.73458581069947937 H5=0.46421431277103142
 A6=4 B6=0.78419122940161912 C6=0.39802471950693774 D6=9.0968947975357706E-2 E6=1 G6=0.15032345547866832 H6=0.60477285448590035
 A7=5 B7=0.94982259734912566 C7=0.88967320071795331 D7=0.88967320071795331 E7=0.37348825146063636 F7=0.89273122088992052 H7=0.72762813399421322
 A8=6 B8=0.60477285448590035 C8=0.52290323451267051 D8=0.33790401910300494 E8=0.46421431277103165 F8=0.60477285448590035 G8=0.27689516337746189
Shell cwd was reset to
```

**Agent calls Bash**

```bash
curl -sS -L "https://zenodo.org/api/records/6723946" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),d['metadata'].get('publication_date'));print(d['metadata'].get('description','')[:1500]);[print(f['key'],f['size'],f['links']['self']) for f in d['files']];print(d['metadata'].get('related_identifiers'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for f in Script2__ParameterSets_Fig2f.m Utilities.zip Script1__Clustering_Fig2abcde_Fig3a.m Script5__ClusteringCortex_Fig4ab.m JunctionPotentialCalculator.m Script4__PCALoadingTest_Fig3e.m Script6__CortexVsGyrus_Fig4cd_Fig5.m Script3__AllvsGAD_FigS5.m; do curl -sS -L -o $f "https://zenodo.org/api/records/6723946/files/$f/content"; done; unzip -o -q Utilities.zip -d util; ls -R; curl -sSL https://zenodo.org/api/records/6723946 | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['id'],d.get('doi'),d['metadata'].get('version'),d.get('revision'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Script1__Clustering_Fig2abcde_Fig3a.m Script2__ParameterSets_Fig2f.m
```

```
% clear, close all
chInputFolder   = 'D:\Perrenoud_Hilus_Dryad'; % < ---- CHANGE TO LOCAL PATH
cd(chInputFolder);
addpath(genpath('Utilities'))
chInputFile     = 'Input_Matrix_Hilus';
chOutputFolder  = 'Figures'
chSubFolder     = '1__Clustering_Fig2abcde_Fig3a';
% db1SizFig       = [100, 100, 1600, 900];
db1SizFig       = [50, 50, 1250, 600];

% Loads all the data
[~, cNEURONS]   = xlsread(fullfile(chInputFolder, chInputFile), 'A2:A149');
[~, cLABELS]    = xlsread(fullfile(chInputFolder, chInputFile), 'B1:AA1');
db2DataAll      = xlsread(fullfile(chInputFolder, chInputFile), 'B2:AA149');
% for iPar = 1:length(cLABELS); fprintf('%d : %s\r', iPar, cLABELS{iPar}); end

% Construct the parameter matrix
in1Idx      = [1:22 24:25]; %Loads the parameters
cPAR        = cLABELS(in1Idx);
db2Data     = db2DataAll(:, in1Idx);
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Script3__AllvsGAD_FigS5.m Script4__PCALoadingTest_Fig3e.m
```

```
clear, close all
chInputFolder   = 'D:\Perrenoud_Hilus_Dryad'; % < ---- CHANGE TO LOCAL PATH
cd(chInputFolder);
addpath(genpath('Utilities'))
chInputFile     = 'Input_Matrix_Hilus';
chOutputFolder  = 'Figures';
chSubFolder     = '3__AllvsGAD_FigS5';
% db1SizFig       = [100, 100, 1600, 900];
db1SizFig       = [50, 50, 1250, 600];

% Loads all the data
[~, cNEURONS]   = xlsread(fullfile(chInputFolder, chInputFile), 'A2:A149');
[~, cLABELS]    = xlsread(fullfile(chInputFolder, chInputFile), 'B1:AA1');
db2DataAll      = xlsread(fullfile(chInputFolder, chInputFile), 'B2:AA149');
% for iPar = 1:length(cLABELS); fprintf('%d : %s\r', iPar, cLABELS{iPar}); end

% Construct the parameter matrix
in1Idx      = [1:22 24:25]; %Loads the parameters
cPAR        = cLABELS(in1Idx);
db2Data     = db2DataAll(:, in1Idx);
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/util/Utilities && cat ClusterDist.m PCAPermTest.m AssociationTest.m BinomialTest2.m SortClusterBySize.m
```

```
function [db1Dist] = ClusterDist(db2Tree, inNCluMax)

% Determines the number of nodes and observation
inNNode = size(db2Tree, 1);
inNObs  = inNNode + 1;

db1Dist = zeros(1, min(inNNode, inNCluMax - 1));
for iNde = 1:length(db1Dist - 1)
    % We start a the topmost node which is the last of the tree and compute
    % the height of the node
    inIdx       = inNNode - iNde + 1; 
    dbD_Nde     = db2Tree(inIdx, 3);
    
    % We then find the height of the subnodes at the end each branch of the node
    inIdx_B1    = db2Tree(inIdx, 1); % Index of the node at the end of branch 1;
    if inIdx_B1 > inNObs, dbD_B1 = db2Tree(inIdx_B1 - inNObs, 3); 
    else, dbD_B1 = 0; end % Height of the node
    inIdx_B2    = db2Tree(inIdx, 2); % Index of the node at the end of branch 2;
    if inIdx_B2 > inNObs, dbD_B2 = db2Tree(inIdx_B2 - inNObs, 3); 
    else, dbD_B2 = 0; end % Height of the node
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Script5__ClusteringCortex_Fig4ab.m | head -120; echo ======; cat Script6__CortexVsGyrus_Fig4cd_Fig5.m
```

```
clear, close all
chInputFolder   = 'D:\Perrenoud_Hilus_Dryad'; % < ---- CHANGE TO LOCAL PATH
cd(chInputFolder);
addpath(genpath('Utilities'))
chInputFile_1   = 'Input_Matrix_Hilus';
chInputFile_2   = 'Input_Matrix_Cortex300';
chOutputFolder  = 'Figures';
chSubFolder     = '5__ClusteringCortex_Fig4ab';
% db1SizFig       = [100, 100, 1600, 900];
db1SizFig       = [50, 50, 1250, 600];

% Loads all the data
[~, cNEURONS]   = xlsread(fullfile(chInputFolder, chInputFile_1), 'A2:A149');
[~, cLABELS]    = xlsread(fullfile(chInputFolder, chInputFile_1), 'B1:AA1');
db2DataAll      = xlsread(fullfile(chInputFolder, chInputFile_1), 'B2:AA149');
% for iPar = 1:length(cLABELS); fprintf('%d : %s\r', iPar, cLABELS{iPar}); end

% Construct the parameter matrix
in1Idx      = [1:22 24:25]; %Loads the parameters
cPAR        = cLABELS(in1Idx);
[... 451 more lines not kept]
```

**Agent**

Script 6 runs the cortex-vs-hilus tests twice, with all parameters and without columns 1 and 9 (RMP and Csat), and drops the selecting marker columns from each subset. Last, the test utilities.

**Agent calls Bash**

```bash
cd $TMPDIR/code/util/Utilities && cat PCAAngleTest.m CentroidMahalDistTest.m MahalanobisD.m PCACentroidDistTest.m ClusterMeanSil.m | head -300; sed -n 120,400p ../../Script5__ClusteringCortex_Fig4ab.m | grep -n -i "ranksum\|binomial\|fprintf(hFID, '%s\|Mean\|SEM" | head -30
```

```
function [dbPC_DotP_Test, dbPVal, db1CI, db2Score_H0, db2Score_Test, ...
    db1VarExp_H0, db1VarExp_Test] = PCAAngleTest(db2Mat_H0, db2Mat_Test, inNIter)

%Deals with optional arguments
narginchk(1, 3)
if nargin < 3, inNIter = 10000; end

% Checks that the input is properly formatted
[inNObs_H0, inNPar] = size(db2Mat_H0);
[inNObs_Tst, inNPar_Tst] = size(db2Mat_Test);
if inNPar_Tst ~= inNPar
    error('db2MatH0 and db2MatTest must have the same number of columns');
end
if inNObs_Tst > inNObs_H0/2
    error('db2MatH0 must have at least twice as many rows (observations) as db2MatTest');
end
if mod(inNIter, 1) ~= 0 || inNIter <= 0
    error('inNIter must be a positive integer')
end

[... 170 more lines not kept]
```

**Agent**

The code settles most method details. I have enough to write the claims; first a quick look at how recent claims files record open details.

**Agent calls Bash**

```bash
ls -t claims/*.yaml | head -5; f=$(ls -t claims/*.yaml | head -1); head -60 $f; grep -h -o "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30; grep -h -o "^- [a-z_]*:\|^    [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30; sed -n 1,80p tools/claims_check.py
```

```
claims/zynudheen-2026.yaml
claims/zhuang-2025.yaml
claims/zhu-2023.yaml
claims/zhu-2022.yaml
claims/zemel-2023.yaml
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
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "archive: dryad" claims/*.yaml | head -2 | xargs -I{} sed -n '/^schema_version/,/^claims/p' {}; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=0)[:3500])"
```

```
schema_version: 2
dataset:
  archive: dryad
  id: bvq83bkk9
  doi: 10.5061/dryad.bvq83bkk9
paper: doi:10.1098/rspb.2024.2556
claims:
schema_version: 2
dataset:
  archive: dryad
  id: 4j0zpc8hz
  doi: 10.5061/dryad.4j0zpc8hz
paper: doi:10.1093/plphys/kiad565
claims:
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "Claims proposed for one target (a dataset and one of its papers)",
"description": "Draft. To be revised after the pilot.",
"type": "object",
"additionalProperties": false,
[... 124 more lines not kept]
```

**Agent**

I have what I need: the full text, the S1 Table, and the Zenodo code (8 Matlab scripts plus utilities). Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/perrenoud-2022.yaml",
 "content": "# Claims for Perrenoud, Leclerc, Geoffroy, Vitalis, Lambolez, Gallopin & Cauly (2022), PLoS ONE,\n# \"Molecular and electrophysiological features of GABAergic neurons in the dentate gyrus reveal\n# limited homology with cortical interneurons\", doi:10.1371/journal.pone.0270981, on Dryad\n# dataset 37pvmcvp1 (doi:10.5061/dryad.37pvmcvp1).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, open access JATS text from Europe PMC (PMC9269967): main text,\n# Materials and methods, Results, figure legends, and the legends of the supplementary figures S1\n# to S9 (the S figures are images; no number below is read from them). S1 Table\n# (pone.0270981.s010.docx) was read from its embedded worksheet: binomial p-values for every\n# directed pair of the markers VGluT1, NOS1, PV, CR, NPY, SOM and CCK in hilar cluster 3. The\n# extracted text lacks the Data Availability statement; the dataset record names this paper. No\n# PDF page was opened.\n#\n# Code read. Zenodo record 10.5281/zenodo.6723946 (revision 2, published 2022-06-27), linked from\n# the Dryad record and marked there as the source of these data: Matlab scripts\n# Script1__Clustering_Fig2abcde_Fig3a.m, Script2__ParameterSets_Fig2f.m, Script3__AllvsGAD_FigS5.m,\n# Script4__PCALoadingTest_Fig3e.m, Script5__ClusteringCortex_Fig4ab.m,\n# Script6__CortexVsGyrus_Fig4cd_Fig5.m, JunctionPotentialCalculator.m, and Utilities.zip\n# (ClusterDist, PCAPermTest, PCAAngleTest, CentroidMahalDistTest, MahalanobisD, AssociationTest,\n# BinomialTest2, SortClusterBySize and others). The scripts read Input_Matrix_Hilus.xlsx and\n# Input_Matrix_Cortex300.xlsx, two of the dataset's files. No code for the histology counts is\n# published (the Methods name an IGOR PRO 6 procedure).\n#\n# Data the paper used, as it reports them.\n#   Histology. GAD67-GFP knock-in mice, P50 (the Methods say eight mice; the legends say n = 7\n#   mice per marker), immunostained for NeuN, CR, PV, SOM, NPY, NOS1 and VIP. For each mouse and\n#   marker a rostral (called ventral once in the Methods), median and caudal coronal slice; the\n#   GCL outer blade, hilar outer half, hilar inner half and GCL inner blade each cut into 8 depth\n#   bins, 32 bins in all (numbered 0 to 31 in the S1 legend, 1 to 32 in the Fig 1 legend). Cell\n#   counts and bin areas give densities. CR was not counted in the GCL bins; NeuN only in the\n#   hilus. The dataset's CellCounts_Histology.xlsx is described as holding these counts.\n#   Patch clamp with single-cell RT-PCR. 147 hilar neurons from horizontal slices of C57BL/6 mice\n#   aged 2 to 3 months, and 300 cortical interneurons from the barrel cortex of P14 to P17 mice,\n#   each with 16 electrophysiological parameters (RMP, Rm, tau m, Cm, sag ratio, rheobase or first\n#   spike delay, Asat, tau sat, msat, Csat or Fmax, spike amplitude A1, duration D1, AHP amplitude\n#   and latency, amplitude reduction, duration increase) and boolean detection of VGluT1, GAD65,\n#   GAD67, NOS1, PV, CR, NPY, VIP, SOM and CCK. Cells with fewer than two markers were excluded\n#   before the sample. The analyses use 24 parameters, the 16 electrophysiological ones and VGluT1,\n#   GAD (GAD65 or GAD67), NOS1, PV, CR, NPY, SOM and CCK; the code loads columns 1 to 22 and 24 to\n#   25 of the hilar matrix (B to AA), with GAD in column 18 of the loaded set. GABAergic hilar cells\n#   are those with GAD = 1 (51). Cortical cells with VIP (column 23 of the cortical matrix) are\n#   removed, leaving 268, and that column is dropped.\n#\n# Methods common to the clustering claims, from the Methods and the code (Script1, Script2,\n# Script5). Parameters z-scored within the population clustered (Matlab zscore, sample SD; a\n# constant column becomes zeros). Ward linkage on Euclidean distance. The number of clusters is\n# the k (2 to 10) that maximizes the shorter of the two branch lengths below the (k-1)th highest\n# node (Thorndike's method, utility ClusterDist). Ward clusters are renumbered by size, smallest\n# first (SortClusterBySize), and k-means is started at their centroids (Matlab kmeans, one start,\n# default batch and online phases). Silhouettes with Euclidean distance. Random seed 1984.\n# Open details shared by several claims:\n#   K. Matlab kmeans runs an online update phase after the batch phase; a reimplementation may\n#      lack it. Readings (a) batch then online phase as Matlab, (b) batch (Lloyd) phase only. The\n#      outcome is the one both give.\n#   P. Whether RMP and Csat are in the parameter set of the cortex against hilus tests (Fig 4D,\n#      Fig 5, the PC1 variance). The Results say they \"were excluded from the parameter sets for\n#      subsequent analyses\"; Script6 runs both sets ('All' and 'NoRMP_NoCSat', which drops loaded\n#      columns 1 and 9), and Fig 5's text says \"using all electrophysiological and molecular\n#      parameters\". Readings (a) without RMP and Csat (main, from the Results), (b) all parameters.\n#   N. Resampling iterations. The Methods and Discussion say 10000, the Results and legends of\n#      Fig 3E, 4D and 5 say 1000; the code's default is 10000. Use 10000 (code) and show 1000 as a\n#      variant; it cannot change a p below 0.001 into one above 0.05.\nschema_version: 2\npaper: doi:10.1371/journal.pone.0270981\nclaims:\n- id: histo-gad-fraction-hilus\n  statement: GABAergic (GAD67-GFP) cells make up 40% of hilar NeuN-labelled neurons.\n  source: Results, GAD expression among neurons of the hilus and granular cell layer, paragraph 2;\n    S1F Fig\n  quote: GABAergic cells represented 40% of hilar neurons ( S1F Fig ).\n  expected:\n  - quantity: GFP-positive fraction of hilar NeuN-positive neurons\n    value: 40\n    tolerance: 4\n    unit: percent\n  criterion: Hilar bins only (8 to 23 in the 0 to 31 numbering of the S1 legend), rostral, median\n    and caudal slices together. The paper does not say how the fraction is pooled. Readings (a)\n    GFP and NeuN double-labelled counts over NeuN counts, pooled over mice and slices; (b) the\n    mean over mice of each mouse's fraction; (c) the ratio of summed densities. Reproduced when\n    one reading falls within tolerance.\n- id: histo-neun-even-gad-subgranular\n  statement: NeuN-labelled cells are evenly distributed through the hilus, while GABAergic neurons\n    are preferentially located near the subgranular layer.\n  source: Results, GAD expression among neurons of the hilus and granular cell layer, paragraph 2;\n    S1B to S1E Fig\n  quote: We found that NeuN-labeled cells were evenly distributed throughout the hilus ( S1 Fig ).\n    However, GABAergic neurons were preferentially located near the subgranular layer\n  criterion: The paper shows this in density histograms and reports no test, so the measure is\n    fixed here, not by the paper. Densities per bin (count over bin area) averaged over mice and\n    slices, hilar bins 8 to 23. GFP density in the hilar bins next to the GCL (8 and 23) is\n    compared with the central hilar bins (12 to 19), and the same ratio is computed for NeuN.\n    Reproduced when the GFP edge-to-centre ratio exceeds the NeuN ratio and the NeuN ratio lies\n    within 0.8 to 1.25 (no strong gradient). Per-bin profiles are shown for both.\n- id: histo-pv-fraction\n  statement: PV-immunoreactive cells make up 43% of GABAergic neurons in the GCL and 22% in the\n    hilus, and are concentrated near the GCL-hilus border.\n  source: Results, Distribution of the classical markers, paragraph 2; Fig 1B and S2B Fig\n  quote: GABAergic neurons expressing PV were found at all depths of the GCL and hilus but were more\n    concentrated near the GCL-hilus border (Figs 1B and S2B ). PV neurons represented 43% of\n    GABAergic neurons in the GCL and 22% in the hilus.\n  expected:\n  - quantity: PV-positive fraction of GFP cells, GCL\n    value: 43\n    tolerance: 4.3\n    unit: percent\n  - quantity: PV-positive fraction of GFP cells, hilus\n    value: 22\n    tolerance: 2.2\n    unit: percent\n  criterion: GCL is bins 0 to 7 and 24 to 31, hilus bins 8 to 23. The fractions are judged under\n    the pooling readings (a) to (c) of histo-gad-fraction-hilus; reproduced when both values fall\n    within tolerance under one reading. Concentration near the border, which the paper shows\n    without a test, is judged by the PV and GFP double-labelled density in bins 7, 8, 23 and 24\n    exceeding that in the central hilar bins 12 to 19, averaged over mice and slices.\n- id: histo-som-deep-hilus\n  statement: SOM-expressing GABAergic neurons are denser away from the GCL; about 80% of hilar SOM\n    neurons lie in the deep hilus (bins 10 to 21), and SOM neurons make up 27% of GABAergic\n    neurons in the hilus and 8% in the GCL.\n  source: Results, Distribution of the classical markers, paragraph 2; Fig 1C and S2C Fig\n  quote: Conversely, the density of SOM-expressing neurons was higher away from the GCL (Figs 1C and\n    S2C ). About 80% of SOM hilar neurons were found in the deep hilus (bins 10–21). SOM expressing\n    neurons represented 27% of GABAergic neurons in the hilus and 8% in the granular cell layer.\n  expected:\n  - quantity: fraction of hilar SOM-positive GABAergic cells in bins 10 to 21\n    value: 80\n    tolerance: 8\n    unit: percent\n  - quantity: SOM-positive fraction of GFP cells, hilus\n    value: 27\n    tolerance: 2.7\n    unit: percent\n  - quantity: SOM-positive fraction of GFP cells, GCL\n    value: 8\n    tolerance: 0.8\n    unit: percent\n  criterion: Pooling readings (a) to (c) of histo-gad-fraction-hilus. The bins named \"10–21\" are\n    not tied to a numbering. Readings (i) bins 10 to 21 in the 0 to 31 numbering of the S1\n    legend; (ii) bins 10 to 21 in the 1 to 32 numbering of the Fig 1 legend (9 to 20 in 0 to 31).\n    Reproduced when all three values fall within tolerance under one combination of readings.\n- id: histo-nos1-npy-fraction\n  statement: NOS1 is found in 35% of hilar and 31% of GCL GABAergic neurons, and NPY in 60% of\n    hilar and 31% of GCL GABAergic neurons; both follow the distribution of the GABAergic\n    population.\n  source: Results, Distribution of the classical markers, paragraph 2; Fig 1D and 1E, S3 Fig\n  quote: NOS1 and NPY expression followed the distribution of the overall GABAergic population ( Fig\n    1D and 1E ). 35% of GABAergic neurons were immunolabeled for NOS1 in the hilus and 31% in the\n    GCL ... NPY was expressed in 60% of hilar GABAergic neurons and 31% of GABAergic neurons\n    expressed NPY in the GCL\n  expected:\n  - quantity: NOS1-positive fraction of GFP cells, hilus\n    value: 35\n    tolerance: 3.5\n    unit: percent\n  - quantity: NOS1-positive fraction of GFP cells, GCL\n    value: 31\n    tolerance: 3.1\n    unit: percent\n  - quantity: NPY-positive fraction of GFP cells, hilus\n    value: 60\n    tolerance: 6\n    unit: percent\n  - quantity: NPY-positive fraction of GFP cells, GCL\n    value: 31\n    tolerance: 3.1\n    unit: percent\n  criterion: Pooling readings (a) to (c) of histo-gad-fraction-hilus; reproduced when all four\n    values fall within tolerance under one reading. Following the GABAergic distribution is shown\n    by the per-bin double-labelled densities against GFP densities; the paper gives no test, and\n    the correlation over the 32 bins of each marker's mean density with the GFP mean density is\n    reported as a descriptive measure fixed here.\n- id: histo-rostrocaudal\n  statement: CR neurons are denser in the rostral hilus than in the median and caudal hilus, and\n    NOS1 neurons are less dense in the caudal hilus.\n  source: Results, Distribution of the classical markers, paragraph 2; S2A Fig and S3A Fig\n  quote: CR neurons were denser in the rostral hilus compared to median and caudal hilus ( S2A Fig\n    ) ... The density of NOS1 neurons was lower in the caudal hilus ( S3A Fig ).\n  criterion: The paper shows this in histograms with no test. Hilar densities (bins 8 to 23) per\n    mouse and slice position, CR counted over all CR-positive cells (the black outline of S2A4) and\n    NOS1 over NOS1 and GFP double-labelled cells. Reproduced when the mean over mice of the\n    rostral CR density exceeds both the median and the caudal one, and the caudal NOS1 density is\n    below both the rostral and the median one. Paired Wilcoxon tests across mice are shown as a\n    variant, not part of the judgement, as the paper reports none.\n- id: histo-vip-rare\n  statement: VIP is virtually absent from the GCL and hilus; VIP-labelled cells are under 4% of\n    GABAergic cells across the dentate gyrus.\n  source: Results, Distribution of the classical markers, paragraph 2 (online data)\n  quote: Finally, we found that VIP was virtually not expressed in the GCL and hilus. VIP labeled\n    neurons accounted for less than 4% of GABAergic cells across the dentate gyrus (online data).\n  expected:\n  - quantity: VIP-positive fraction of GFP cells, GCL and hilus\n    value: 4\n    tolerance: 0\n    unit: percent\n  criterion: The paper reports a bound. All 32 bins and the three slice positions; pooling readings\n    (a) to (c) of histo-gad-fraction-hilus. Reproduced when the fraction is below 4% under one\n    reading. The tolerance is 0 because the paper gives a bound, not an estimate.\n- id: hilus-sample-composition\n  statement: Of 147 harvested hilar neurons, 96 expressed VGluT1 together with CR (60.4%) and CCK\n    (56.3%), as mossy cells do, and VIP was found in only 2 of 147.\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 3\n  quote: We harvested 147 hilar neurons ... Ninety-six neurons expressed VGlut1, together with CR\n    (60.4%) and CCK (56.3%), which is characteristics of glutamatergic mossy cells. According to\n    our immunohistochemical data, we also found that VIP was rarely expressed in hilar neurons (2\n    out of 147).\n  expected:\n  - quantity: hilar neurons\n    value: 147\n    tolerance: 0\n    unit: cells\n  - quantity: glutamatergic hilar neurons\n    value: 96\n    tolerance: 0\n    unit: cells\n  - quantity: CR detection among them\n    value: 60.4\n    tolerance: 6.04\n    unit: percent\n  - quantity: CCK detection among them\n    value: 56.3\n    tolerance: 5.63\n    unit: percent\n  - quantity: hilar neurons with VIP\n    value: 2\n    tolerance: 0\n    unit: cells\n  criterion: Counts are rows of the hilar matrix meeting a stated criterion, so their tolerance is\n    0. Which 96 cells are meant is open. Readings (a) the cells without GAD (147 minus 51), as\n    Script3 computes the marker percentages for ~bl1GAD; (b) the cells with VGluT1 = 1, as the\n    text says. Reproduced when, under one reading, the count is 96 and both percentages are within\n    tolerance.\n- id: hilus-51-gabaergic\n  statement: The hilar sample holds 51 GABAergic neurons (expressing GAD65 and/or GAD67).\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 4\n  quote: We found 51 GABAergic neurons in our sample (i.e. expressing GAD65 and/or GAD67).\n  expected:\n  - quantity: hilar GABAergic neurons\n    value: 51\n    tolerance: 0\n    unit: cells\n  criterion: Rows with GAD = 1 (loaded column 18, as in the code); GAD65 or GAD67 shown as a check.\n    Tolerance 0, as this is a count of rows meeting a stated criterion.\n- id: fig2abc-three-clusters\n  statement: Ward clustering of the 51 hilar GABAergic neurons on 16 electrophysiological and 8\n    molecular parameters, cut at the maximal distance step, gives 3 clusters; k-means started at\n    the Ward centroids reassigns one cell; the mean silhouette is 0.294 and every silhouette is\n    positive.\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 4; Fig 2A to 2C, S4 Fig\n  quote: To delineate clusters in the dendrogram, we set a cutoff at the maximal distance step in\n    the tree ... This identified 3 main clusters ... This only resulted in the reassignment of one\n    cell ( Fig 2B ) ... The mean silhouette value across GABAergic neurons was 0.294. Positive\n    values of silhouette were observed for all neurons\n  expected:\n  - quantity: number of clusters\n    value: 3\n    tolerance: 0\n    unit: clusters\n  - quantity: cells reassigned by k-means\n    value: 1\n    tolerance: 0\n    unit: cells\n  - quantity: mean silhouette\n    value: 0.294\n    tolerance: 0.0294\n  depends_on:\n  - hilus-51-gabaergic\n  criterion: Methods common to the clustering claims (header), as Script1 runs them on the GAD\n    population. Reproduced when the cut gives 3 clusters, the mean silhouette is within tolerance,\n    no silhouette is negative, and the Ward and k-means partitions differ by one cell; partially\n    reproduced when the cluster count and silhouette hold but the reassignment count differs. The\n    k-means readings of open detail K are both run.\n- id: fig2d-pca\n  statement: On the first two principal components of the hilar GABAergic neurons, cluster 1 is\n    strongly separated from the rest while clusters 2 and 3 lie in closer continuity; the two\n    components explain 37.2% of the variance.\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 4; Fig 2D\n  quote: The projection of our sample along the first and second order principal components\n    indicated a strong separation between cluster 1 and the rest of the data ( Fig 2D ). However,\n    clusters 2 and 3 seemed to lie in closer continuity. Together the first and second principal\n    components accounted for 37.2% of the sample variance.\n  expected:\n  - quantity: variance explained by PC1 and PC2\n    value: 37.2\n    tolerance: 3.72\n    unit: percent\n  depends_on:\n  - fig2abc-three-clusters\n  criterion: PCA of the z-scored GAD population on the 24 parameters (Matlab pca, as Script1).\n    The separation is shown visually in the paper; the measure is fixed here. In the PC1-PC2\n    plane, the distance between the centroids of clusters 1 and 3 and of clusters 1 and 2, each\n    divided by the pooled within-cluster SD, is compared with that between clusters 2 and 3.\n    Reproduced when the variance explained is within tolerance and both cluster 1 separations\n    exceed the cluster 2 to 3 separation.\n- id: fig2e-scrambling\n  statement: Scrambling one parameter at a time lowers clustering quality significantly for 10 of\n    the 16 electrophysiological parameters but, among the molecular ones, only for CR, NPY, SOM\n    and the glutamatergic marker VGluT1.\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 5; Fig 2E\n  quote: Scrambling resulted in a significant decrease in clustering quality for 10 out of 16\n    electrophysiological parameters. Surprisingly however, only 3 markers of interneuron\n    significantly impacted clustering CR, NPY and SOM (together with the glutamatergic marker\n    VGlut1).\n  expected:\n  - quantity: significant electrophysiological parameters\n    value: 10\n    tolerance: 1\n    unit: parameters\n  depends_on:\n  - fig2abc-three-clusters\n  criterion: As Script1. For each parameter, 1000 permutations of its z-scored values across the\n    51 cells; each permuted matrix is clustered by k-means started at the original Ward centroids,\n    and its mean silhouette taken on the permuted matrix. A parameter is significant when the 95th\n    percentile of the permuted mean silhouettes is below the original mean silhouette. Reproduced\n    when 9 to 11 electrophysiological parameters are significant (10% tolerance, rounded) and the\n    significant molecular parameters are exactly VGluT1, CR, NPY and SOM; partially reproduced when\n    the molecular set differs by one marker. The code's hard-coded significant set (Script2, loaded\n    columns 1 to 6, 11, 13, 15 and 16, and 17, 21, 22, 23) is compared with the result.\n- id: fig2f-parameter-subsets\n  statement: Clustering with only the significant parameters gives the same grouping as the full\n    set; electrophysiological or molecular parameters alone lower the mean silhouette (0.234 and\n    0.104) and reassign 14 and 12 neurons; significant electrophysiological parameters alone\n    reassign 15 neurons, and the four significant markers alone only 5.\n  source: Results, Clustering of hilar GABAergic neurons, paragraph 5; Fig 2F\n  quote: Using all significant parameters ( Fig 2E ) resulted in the same grouping of interneurons as\n    with the full parameter set ... Using electrophysiological or molecular parameters in isolation\n    resulted in a decrease in clustering quality (mean silhouette, Electrophysiological 0.234,\n    Molecular 0.104) and in the reassignment of 14 and 12 neurons respectively ... (\n    Fig 2F , 5 th column, 15 reassigned cells). However, clustering based exclusively on the four\n    significant molecular markers VGlut1, CR, SOM and NPY resulted in the reassignment of only 5\n    neurons.\n  expected:\n  - quantity: reassigned, significant parameters\n    value: 0\n    tolerance: 0\n    unit: cells\n  - quantity: reassigned, electrophysiological\n    value: 14\n    tolerance: 1.4\n    unit: cells\n  - quantity: reassigned, molecular\n    value: 12\n    tolerance: 1.2\n    unit: cells\n  - quantity: reassigned, significant electrophysiological\n    value: 15\n    tolerance: 1.5\n    unit: cells\n  - quantity: reassigned, significant molecular\n    value: 5\n    tolerance: 0.5\n    unit: cells\n  - quantity: mean silhouette, electrophysiological\n    value: 0.234\n    tolerance: 0.0234\n  - quantity: mean silhouette, molecular\n    value: 0.104\n    tolerance: 0.0104\n  depends_on:\n  - fig2e-scrambling\n  criterion: As Script2. Each subset is z-scored on its own within the 51 cells, clustered with\n    Ward and k-means forced to 3 clusters, and each full-set cluster is mapped to the subset\n    cluster holding most of its cells; a reassignment is a cell whose mapped cluster differs.\n    Subsets are the code's (significant set from Script2, or from fig2e-scrambling as a variant).\n    The silhouette is open. Readings (a) mean silhouette of the subset partition computed on the\n    full 24-parameter data (the code's \"Original parameter set\"); (b) computed on the subset's own\n    parameters; each with the partition at the subset's Thorndike cluster count (as the code's\n    silhouette) and at 3 clusters. Reproduced when the five reassignment counts are within\n    tolerance and both silhouettes are within tolerance under one reading; partially reproduced\n    when the counts hold and the silhouettes do not.\n- id: fig3a-cluster1-mossy-like\n  statement: Hilar cluster 1 has 7 cells with high detection of VGluT1 (85.7%), CR (85.7%) and CCK\n    (71.4%), a more depolarized RMP (-51.1 +- 1.5 mV) and longer spikes (D1 1.30 +- 0.08 ms) than\n    cluster 2.\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 1; Fig 3A, S5 Fig\n  quote: Cluster 1 consisted of 7 cells characterized by their high single-cell detection rate of\n    mRNAs for VGluT1 (85.7%), CR (85.7%) and CCK (71.4; Fig 3A ) ... They showed higher resting\n    membrane potential (RMP -51.1 +- 1.5 mV, >Cluster 2, p = 0.035) and longer spike duration\n    (D1 1.30 +- 0.08 ms, >Cluster 2, p = 0.040)\n  statistics:\n  - about: RMP, cluster 1 against cluster 2\n    test: Mann-Whitney U-test\n    p: 0.035\n    n: 7 and 14 cells\n  - about: D1, cluster 1 against cluster 2\n    test: Mann-Whitney U-test\n    p: 0.04\n    n: 7 and 14 cells\n  expected:\n  - quantity: cluster 1 cells\n    value: 7\n    tolerance: 0.7\n    unit: cells\n  - quantity: VGluT1 detection\n    value: 85.7\n    tolerance: 8.57\n    unit: percent\n  - quantity: CR detection\n    value: 85.7\n    tolerance: 8.57\n    unit: percent\n  - quantity: CCK detection\n    value: 71.4\n    tolerance: 7.14\n    unit: percent\n  - quantity: RMP mean\n    value: -51.1\n    tolerance: 1.5\n    unit: mV\n  - quantity: D1 mean\n    value: 1.30\n    tolerance: 0.08\n    unit: ms\n  depends_on:\n  - fig2abc-three-clusters\n  criterion: Clusters are the k-means clusters of fig2abc-three-clusters, numbered by Ward size,\n    smallest first. Means with SEM as tolerance (the paper's stated spread). Reproduced when the\n    values are within tolerance and two-sided Mann-Whitney (ranksum, as Script2) gives cluster 1\n    above cluster 2 at p < 0.05 for RMP and D1.\n- id: figs6-cluster1-with-glutamatergic\n  statement: In a Ward clustering of all 147 hilar neurons, 6 of the 7 cluster 1 cells fall in\n    the branch of glutamatergic neurons, while all cluster 2 and 3 cells fall in the other branch.\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 1; S6 Fig\n  quote: We found that most of the cells in cluster 1 (6 out of 7) segregated with glutamatergic\n    neurons, confirming that they likely correspond to mossy cells expressing small amounts of GAD\n    enzymes.\n  expected:\n  - quantity: cluster 1 cells in the glutamatergic branch\n    value: 6\n    tolerance: 0\n    unit: cells\n  depends_on:\n  - fig3a-cluster1-mossy-like\n  criterion: As Script3. The 147 cells z-scored on the 24 parameters, Ward linkage, cut into 2\n    branches. The glutamatergic branch is the one where most cells lack GAD (S6B). Reproduced when\n    6 of the 7 cluster 1 cells and none of the cluster 2 or 3 cells fall in it.\n- id: fig3a-cluster2-som-npy\n  statement: Hilar cluster 2 has 14 cells, all expressing NPY and SOM, with high input resistance\n    (480.6 +- 52.3 MOhm), time constant (90.730 +- 8.124 ms) and capacitance (200.0 +- 14.3 pF),\n    delayed firing at rheobase (534.0 +- 37.4 ms) and a larger adaptation amplitude than cluster\n    3 (35.6 +- 9.3 Hz).\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 2; Fig 3A, S5 Fig\n  quote: Cluster 2 neurons included 14 neurons expressing NPY (100%) and SOM (100%, Fig 3A ). These\n    neurons tended to display high input resistance (Rm 480.6 +- 52.3 MOhms), membrane time\n    constant (tic 90.730 +- 8.124 ms) and membrane capacitance (Cm 200.0 +- 14.3 pF). They also\n    often exhibited delayed firing at rheobase (1 st spike delay 534.0 +- 37.4 ms) and a high\n    amplitude of adaptation at saturation (Asat 35.6 +- 9.3 Hz, >Cluster 3 (p = 0.040)).\n  statistics:\n  - about: Asat, cluster 2 against cluster 3\n    test: Mann-Whitney U-test\n    p: 0.04\n    n: 14 and 30 cells\n  expected:\n  - quantity: cluster 2 cells\n    value: 14\n    tolerance: 1.4\n    unit: cells\n  - quantity: NPY detection\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: SOM detection\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: Rm mean\n    value: 480.6\n    tolerance: 52.3\n    unit: MOhm\n  - quantity: tau m mean\n    value: 90.73\n    tolerance: 8.124\n    unit: ms\n  - quantity: Cm mean\n    value: 200.0\n    tolerance: 14.3\n    unit: pF\n  - quantity: first spike delay mean\n    value: 534.0\n    tolerance: 37.4\n    unit: ms\n  - quantity: Asat mean\n    value: 35.6\n    tolerance: 9.3\n    unit: Hz\n  depends_on:\n  - fig2abc-three-clusters\n  criterion: As fig3a-cluster1-mossy-like (means with SEM as tolerance). Reproduced when the values\n    are within tolerance and Asat is higher in cluster 2 than cluster 3 by two-sided Mann-Whitney\n    at p < 0.05. The Discussion gives 15 cells for this cluster; 14 is used, as 7 + 14 + 30 = 51.\n- id: fig3a-cluster3-heterogeneous\n  statement: Hilar cluster 3 has 30 cells expressing various markers at low detection rates, most\n    often CCK (53.3%), NPY (33.3%), PV (30.0%) and NOS1 (30.0%).\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 3; Fig 3A\n  quote: Finally, cluster 3 neurons consisted of 30 neurons expressing various classical markers of\n    interneuron, at low single-cell detection rates ( Fig 3A ) ... The most widely expressed\n    markers in cluster 3 were CCK (53.3%), NPY (33.3%), PV (30.0%) and NOS1 (30.0%).\n  expected:\n  - quantity: cluster 3 cells\n    value: 30\n    tolerance: 3\n    unit: cells\n  - quantity: CCK detection\n    value: 53.3\n    tolerance: 5.33\n    unit: percent\n  - quantity: NPY detection\n    value: 33.3\n    tolerance: 3.33\n    unit: percent\n  - quantity: PV detection\n    value: 30.0\n    tolerance: 3.0\n    unit: percent\n  - quantity: NOS1 detection\n    value: 30.0\n    tolerance: 3.0\n    unit: percent\n  depends_on:\n  - fig2abc-three-clusters\n- id: s1table-no-marker-association\n  statement: No pair of classical interneuron markers is co-expressed above chance in hilar\n    cluster 3.\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 3; S1 Table\n  quote: No marker pair was co-expressed above chance level ( S1 Table ).\n  inferred: S1 Table lists one p-value per directed marker pair; the only value below 0.05 is\n    VGluT1 with CR (p = 0.0098), VGluT1 not being a classical interneuron marker. The claim is\n    read as covering NOS1, PV, CR, NPY, SOM and CCK.\n  depends_on:\n  - fig3a-cluster3-heterogeneous\n  criterion: A claim of absence, judged on the paper's test as the code runs it (AssociationTest,\n    called in Script1). For each pair (A, B) within cluster 3, the detection rate of B in cells\n    with A against cells without A, by a two-sided two-proportion z-test with pooled variance, p\n    = 2(1 - Phi(|z|)), uncorrected, alpha 0.05, both directions. Reproduced when no pair among\n    NOS1, PV, CR, NPY, SOM and CCK has p < 0.05; not reproduced when any does. The full table,\n    VGluT1 included, is compared with S1 Table.\n- id: fig3e-correlational-structure\n  statement: A permutation test on the variance of principal component eigenvalues finds no\n    correlational structure in marker expression in clusters 1 and 3, and a significant one in\n    cluster 2.\n  source: Results, Properties of hilar GABAergic interneuron clusters, paragraph 4; Fig 3E\n  quote: When performing this procedure on classical interneurons markers in cluster 3, we found\n    that the variance of PC eigenvalue was not different from H0 ( Fig 3E2 ) ... However, a strong\n    correlational exists between markers in cluster 2 as demonstrated by the corresponding\n    significant higher distribution of the PC eigen value variance.\n  depends_on:\n  - fig2abc-three-clusters\n  criterion: As Script4 and PCAPermTest. Within each cluster, the GAD-population z-scores are\n    z-scored again (constant columns become zeros); the statistic is the variance of the PCA\n    percent explained; the null is 10000 permutations (open detail N) of each column\n    independently; p is the fraction of permuted values above the observed, significant at p <\n    0.05. The parameter set is open. Readings (a) the 8 molecular parameters (the code's 'Mol'\n    set; Methods \"the values of each molecular marker\"); (b) the six classical markers NOS1, PV,\n    CR, NPY, SOM and CCK (\"classical interneurons markers\"); (c) all 24 parameters (the set of the\n    code's worked example). Clusters 1 and 3 are claims of absence and are judged on reading (a)\n    alone; reproduced when neither has p < 0.05 and cluster 2 has p < 0.05; the other readings are\n    shown as variants.\n- id: cortex-sample-268\n  statement: The cortical comparison sample has 300 barrel cortex interneurons, of which 268\n    remain after removing VIP-expressing cells.\n  source: Results, Hilar and cortical GABAergic interneurons do not belong to the same neuronal\n    classes, paragraph 2\n  quote: we compared our sample of hilar GABAergic neurons to a sample of 300 cortical interneurons\n    from the barrel region of the mouse primary somatosensory cortex ... VIP-expressing neurons\n    were excluded from this cortical sample, resulting in a set of 268 cells.\n  expected:\n  - quantity: cortical interneurons after VIP exclusion\n    value: 268\n    tolerance: 0\n    unit: cells\n  criterion: Rows of the cortical matrix with VIP (column 23) not equal to 1, as Script5. Tolerance\n    0, a count of rows meeting a stated criterion.\n- id: fig4ab-cortex-four-clusters\n  statement: Clustering the 268 cortical interneurons gives four clusters, SOM and CR adapting\n    cells (18), SOM and NPY adapting cells (68), NPY cells with delayed firing (69, putative\n    neurogliaform) and fast-spiking PV cells (113).\n  source: Results, Hilar and cortical GABAergic interneurons do not belong to the same neuronal\n    classes, paragraph 3; Fig 4A and 4B, S7 Fig\n  quote: This identified four clusters of cortical neurons ( Fig 4A ). Cortical cluster 1 and 2\n    stemmed from the same branch in the dendrogram and consisted of adapting neurons (msat\n    Cluster 1 -21.7 +- 3.3 Hz/s; Cluster 2 -26.74 +- 2.06 Hz/s) expressing SOM (66.7% and 85.3%\n    respectively). In cluster 1 (18 neurons) SOM expression was associated with CR (100%), while\n    it was associated with NPY in cluster 2 (85.3%; 68 neurons). Cluster 3 comprised 69 neurons\n    expressing NPY (82.6%) ... These neurons showed a marked adaptation (msat -24.55 +- 1.48\n    Hz/s) and delayed firing at rheobase (1 st spike delay 283.8 +- 25.6 s) ... Finally, cluster\n    4 included 113 neurons expressing PV (93.8%) and having short action potentials (D1 0.52 +-\n    0.01 ms) and high firing rates at saturation (CSat 190.8 +- 4.1 Hz; S7 Fig )\n  expected:\n  - quantity: cluster 1 cells\n    value: 18\n    tolerance: 1.8\n    unit: cells\n  - quantity: cluster 1 SOM detection\n    value: 66.7\n    tolerance: 6.67\n    unit: percent\n  - quantity: cluster 1 CR detection\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: cluster 1 msat\n    value: -21.7\n    tolerance: 3.3\n    unit: Hz/s\n  - quantity: cluster 2 cells\n    value: 68\n    tolerance: 6.8\n    unit: cells\n  - quantity: cluster 2 SOM detection\n    value: 85.3\n    tolerance: 8.53\n    unit: percent\n  - quantity: cluster 2 NPY detection\n    value: 85.3\n    tolerance: 8.53\n    unit: percent\n  - quantity: cluster 2 msat\n    value: -26.74\n    tolerance: 2.06\n    unit: Hz/s\n  - quantity: cluster 3 cells\n    value: 69\n    tolerance: 6.9\n    unit: cells\n  - quantity: cluster 3 NPY detection\n    value: 82.6\n    tolerance: 8.26\n    unit: percent\n  - quantity: cluster 3 msat\n    value: -24.55\n    tolerance: 1.48\n    unit: Hz/s\n  - quantity: cluster 3 first spike delay\n    value: 283.8\n    tolerance: 25.6\n    unit: ms\n  - quantity: cluster 4 cells\n    value: 113\n    tolerance: 11.3\n    unit: cells\n  - quantity: cluster 4 PV detection\n    value: 93.8\n    tolerance: 9.38\n    unit: percent\n  - quantity: cluster 4 D1\n    value: 0.52\n    tolerance: 0.01\n    unit: ms\n  - quantity: cluster 4 Csat\n    value: 190.8\n    tolerance: 4.1\n    unit: Hz\n  depends_on:\n  - cortex-sample-268\n  criterion: As Script5. The 268 cells z-scored on the 24 parameters, Ward linkage, cut at 4\n    clusters (the code fixes 4; the Thorndike count from ClusterDist is reported), k-means\n    started at the Ward centroids (open detail K). The code does not sort cortical clusters by\n    size, so clusters are matched to the paper's numbering by their marker profile (CR and SOM;\n    SOM and NPY; NPY; PV). Means with SEM as tolerance. The first spike delay is printed in s,\n    read as ms (the hilar delays are in ms and 283.8 s exceeds the 800 ms pulse). Reproduced when\n    all values are within tolerance; partially reproduced when the four clusters with their\n    marker profiles are found but some values fall outside.\n- id: figs8-rmp-csat-bias\n  statement: For every marker-defined set (GAD, PV, SOM, NPY), hilar and cortical neurons differ\n    very significantly in RMP and in firing rate at saturation (Csat), taken as a sample-wise bias.\n  source: Results, Hilar and cortical GABAergic interneurons do not belong to the same neuronal\n    classes, paragraph 5; S8 Fig\n  quote: We found that for all sets, there was a very significant difference in resting membrane\n    potential (RMP) and firing rate at saturation (Csat).\n  statistics:\n  - test: Mann-Whitney rank-sum test\n    p: 0.05\n    p_relation: \"<\"\n    n: hilar and cortical neurons of each marker set\n  depends_on:\n  - cortex-sample-268\n  criterion: As Script6 ('All' parameter group). For each set, cortical and hilar cells with GAD\n    and the marker, each parameter compared by two-sided rank-sum test. \"Very significant\" has no\n    threshold in the paper. Readings (a) RMP and Csat p < 0.05 in all four sets; (b) p < 0.001 in\n    all four sets; (c) RMP and Csat are the two smallest p-values of each set (they are shown\n    first and in red in S8). Reproduced under reading (a) with the p-values and ranks reported;\n    readings (b) and (c) are shown.\n- id: figs8-twelve-differences\n  statement: Excluding RMP and Csat, 12 parameters differ significantly between hilar and cortical\n    GABAergic neurons.\n  source: Results, Hilar and cortical GABAergic interneurons do not belong to the same neuronal\n    classes, paragraph 6; S8 Fig\n  quote: Parameter wise comparisons revealed 12 significant differences between hilar and cortical\n    GABAergic neurons (Excluding RMP and Csat, S8 Fig ).\n  statistics:\n  - test: Mann-Whitney rank-sum test\n    p: 0.05\n    p_relation: \"<\"\n    n: 268 cortical and 51 hilar GABAergic neurons\n  expected:\n  - quantity: parameters differing at p < 0.05\n    value: 12\n    tolerance: 1.2\n    unit: parameters\n  depends_on:\n  - cortex-sample-268\n  criterion: As Script6, GAD set. The 21 parameters left after removing GAD, RMP and Csat, each\n    compared by two-sided rank-sum test, uncorrected; a difference is p < 0.05 (the code's count in\n    the S8 panel title). Reproduced when the count is 11 to 13.\n- id: fig4c-projection\n  statement: Projected on the first two principal components of the cortical sample, cortical\n    clusters 1 and 2 and hilar cluster 2 (SOM) occupy a similar region, while hilar cluster 3\n    spans the territories of cortical clusters 2, 3 and 4 and its marker expression is not tied\n    to subregions.\n  source: Results, Hilar and cortical GABAergic interneurons do not belong to the same neuronal\n    classes, paragraph 6; Fig 4C\n  quote: Cortical clusters 1 (SOM-CR) and 2 (SOM-NPY) and hilar cluster 2 (SOM-NPY) occupied a\n    similar region of the parameter space, confirming their potential homology. By contrast, hilar\n    cluster 3 seemed to span across the territories occupied by cortical cluster 2 (SOM-NPY), 3\n    (NPY) and 4 (PV). Interestingly however, marker expression in hilar cluster 3 did not seem\n    associated with specific subregions ( Fig 4C , bottom-right).\n  depends_on:\n  - fig4ab-cortex-four-clusters\n  - fig3a-cluster3-heterogeneous\n  criterion: Projection as Script5 (cortical PCA on cortex-z-scored data; hilar cells z-scored to\n    the cortical mean and SD, NaN set to 0, and projected on the cortical coefficients, all 24\n    parameters). The paper judges by eye; the measure is fixed here. Each hilar cell is assigned\n    the cortical cluster whose PC1-PC2 centroid is nearest. Reproduced when most hilar cluster 2\n    cells are assigned to cortical cluster 1 or 2, hilar cluster 3 cells are assigned to each of\n    cortical clusters 2, 3 and 4 (at least 10% of them to each), and within hilar cluster 3 the\n    PV, NOS1, NPY and CCK cells do not differ in PC1 or PC2 (Kruskal-Wallis, p >= 0.05).\n- id: fig4d-pc1-misaligned\n  statement: The first principal components of hilar and cortical GABAergic neurons are close to\n    orthogonal, a cosine far lower than expected for 51 neurons drawn from the cortical population\n    (p < 0.001).\n  source: Results, Hilar and cortical GABAergic interneurons diversify along distinct axes,\n    paragraph 1; Fig 4D\n  quote: We found that the cosine angle between the first PCs of hilar and cortical neurons was\n    close to zero, indicating near orthogonality. This value was very significantly different from\n    the expected cosine value under H0 ( Fig 4D2 ).\n  statistics:\n  - test: resampling test (51 cortical neurons resampled)\n    p: 0.001\n    p_relation: \"<\"\n    n: 268 cortical and 51 hilar GABAergic neurons\n  depends_on:\n  - cortex-sample-268\n  - hilus-51-gabaergic\n  criterion: As Script6 and PCAAngleTest, GAD set, GAD column removed, parameter set by open detail\n    P. Both samples z-scored to the cortical mean and SD; reference is PC1 of all 268 cortical\n    cells; the statistic is the absolute dot product of the reference with PC1 of the hilar cells;\n    the null is 10000 (open detail N) draws of 51 cortical cells without replacement, statistic\n    the absolute dot product of the reference with the draw's PC1; p is the fraction of null\n    values below the observed; seed 1949. Reproduced when p < 0.001 under reading P(a); the\n    cosine is reported. \"Close to zero\" has no threshold in the paper; it is read as a cosine\n    below 0.5 (an angle above 60 degrees), and the claim is partially reproduced when p < 0.001\n    but the cosine is 0.5 or more. Reading P(b) is shown.\n- id: pc1-variance-explained\n  statement: The first principal components explain 23.8% of the variance of hilar and 22.1% of\n    cortical interneurons.\n  source: Results, CCK, NOS1 and PV label different interneurons, paragraph 1\n  quote: Here, the first PCs accounted for 23.8% and 22.1% of the variance hilar and cortical\n    interneurons respectively.\n  expected:\n  - quantity: PC1 variance explained, hilar\n    value: 23.8\n    tolerance: 2.38\n    unit: percent\n  - quantity: PC1 variance explained, cortical\n    value: 22.1\n    tolerance: 2.21\n    unit: percent\n  depends_on:\n  - fig4d-pc1-misaligned\n  criterion: From PCAAngleTest on the GAD set, where the hilar data are scaled by the cortical\n    SD before PCA. Readings P(a) and P(b) for the parameter set, and for the hilar scaling (i)\n    cortical mean and SD (code) and (ii) the hilar sample's own z-scores. Reproduced when both\n    values fall within tolerance under one combination.\n- id: fig5-mahalanobis\n  statement: For every marker (GAD, NOS1, PV, NPY, SOM, CCK) the Mahalanobis distance between the\n    centroids of hilar and cortical neurons exceeds the null distribution (p < 0.001); it is\n    smallest for NPY (2.57) and SOM (3.05) and largest for CCK (4.77), NOS1 (4.00) and PV (3.90).\n  source: Results, CCK, NOS1 and PV label different interneurons, paragraph 2; Fig 5A\n  quote: For all markers, we found that Mahalanobis distances were greater than expected under the\n    null hypothesis ( Fig 5A2 ). Distances were smaller for NPY and SOM (2.57 and 3.05\n    respectively). By contrast, distances were the greatest for CCK (4.77), NOS1 (4.00) and PV\n    (3.90, Fig 5A2 ).\n  statistics:\n  - test: resampling test of centroid Mahalanobis distance\n    p: 0.001\n    p_relation: \"<\"\n    n: cortical and hilar neurons expressing each marker\n  expected:\n  - quantity: NPY distance\n    value: 2.57\n    tolerance: 0.257\n  - quantity: SOM distance\n    value: 3.05\n    tolerance: 0.305\n  - quantity: CCK distance\n    value: 4.77\n    tolerance: 0.477\n  - quantity: NOS1 distance\n    value: 4.00\n    tolerance: 0.4\n  - quantity: PV distance\n    value: 3.90\n    tolerance: 0.39\n  depends_on:\n  - cortex-sample-268\n  - hilus-51-gabaergic\n  criterion: As Script6 and CentroidMahalDistTest. For each marker, cortical and hilar cells with\n    GAD and the marker; the GAD and marker columns removed; parameter set by open detail P. Both\n    samples z-scored to the cortical subset's mean and SD; the distance is the Mahalanobis distance\n    of the hilar centroid from the cortical subset centroid, with the cortical subset's\n    covariance (nancov); the null is 10000 (open detail N) draws, without replacement, of as many\n    cortical cells as there are hilar cells with the marker; p is the fraction of null distances\n    above the observed; seed 1949. Reproduced when all six p are below 0.001 and the five\n    distances are within tolerance under one reading of P; partially reproduced when the p-values\n    hold and the order (NPY and SOM below PV, NOS1 and CCK) holds but some values fall outside.\n- id: fig5bc-centroid-axis\n  statement: Projected on the cortical principal components and on the axis joining their\n    centroids, hilar and cortical neurons expressing CCK, NOS1, PV, NPY or SOM show a substantial\n    difference in distribution for every marker.\n  source: Results, CCK, NOS1 and PV label different interneurons, paragraph 2; Fig 5B and 5C\n  quote: As expected, we found a substantial qualitative difference between the distribution of\n    hilar and cortical neurons, for all markers.\n  depends_on:\n  - fig5-mahalanobis\n  criterion: Projection on the centroid-centroid axis as Script6 (CCAxeProjection), parameter set\n    by open detail P. The paper calls the difference qualitative and gives no test; the measure is\n    fixed here. Reproduced when, for each of the five markers, the hilar and cortical projections\n    differ by a two-sided rank-sum test at p < 0.05.\n"
}
```

```
File created successfully at: claims/perrenoud-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/perrenoud-2022.yaml paper/10.1371-journal.pone.0270981.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Fixing the five quotes (restoring the colons inside double-quoted strings) and moving the S1 Table note into the criterion.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='claims/perrenoud-2022.yaml'
s=open(p).read()
rep={
"""  quote: Scrambling resulted in a significant decrease in clustering quality for 10 out of 16
    electrophysiological parameters. Surprisingly however, only 3 markers of interneuron
    significantly impacted clustering CR, NPY and SOM (together with the glutamatergic marker
    VGlut1).""":
"""  quote: "Scrambling resulted in a significant decrease in clustering quality for 10 out of 16
    electrophysiological parameters. Surprisingly however, only 3 markers of interneuron
    significantly impacted clustering: CR, NPY and SOM (together with the glutamatergic marker
    VGlut1).\"""",
"""    resulted in a decrease in clustering quality (mean silhouette, Electrophysiological 0.234,
    Molecular 0.104)""":
"""    resulted in a decrease in clustering quality (mean silhouette, Electrophysiological: 0.234,
    Molecular: 0.104)""",
"""    (RMP -51.1 +- 1.5 mV, >Cluster 2, p = 0.035) and longer spike duration
    (D1 1.30 +- 0.08 ms, >Cluster 2, p = 0.040)""":
"""    (RMP: -51.1 +- 1.5 mV, >Cluster 2, p = 0.035) and longer spike duration
    (D1: 1.30 +- 0.08 ms, >Cluster 2, p = 0.040)""",
"""    neurons tended to display high input resistance (Rm 480.6 +- 52.3 MOhms), membrane time
    constant (tic 90.730 +- 8.124 ms) and membrane capacitance (Cm 200.0 +- 14.3 pF). They also
    often exhibited delayed firing at rheobase (1 st spike delay 534.0 +- 37.4 ms) and a high
    amplitude of adaptation at saturation (Asat 35.6 +- 9.3 Hz, >Cluster 3 (p = 0.040)).""":
"""    neurons tended to display high input resistance (Rm: 480.6 +- 52.3 MOhms), membrane time
    constant (tic: 90.730 +- 8.124 ms) and membrane capacitance (Cm: 200.0 +- 14.3 pF). They also
    often exhibited delayed firing at rheobase (1 st spike delay: 534.0 +- 37.4 ms) and a high
    amplitude of adaptation at saturation (Asat: 35.6 +- 9.3 Hz, >Cluster 3 (p = 0.040)).""",
"""    stemmed from the same branch in the dendrogram and consisted of adapting neurons (msat
    Cluster 1 -21.7 +- 3.3 Hz/s; Cluster 2 -26.74 +- 2.06 Hz/s) expressing SOM""":
"""    stemmed from the same branch in the dendrogram and consisted of adapting neurons (msat:
    Cluster 1: -21.7 +- 3.3 Hz/s; Cluster 2: -26.74 +- 2.06 Hz/s) expressing SOM""",
"""    expressing NPY (82.6%) ... These neurons showed a marked adaptation (msat -24.55 +- 1.48
    Hz/s) and delayed firing at rheobase (1 st spike delay 283.8 +- 25.6 s) ... Finally, cluster
    4 included 113 neurons expressing PV (93.8%) and having short action potentials (D1 0.52 +-
    0.01 ms) and high firing rates at saturation (CSat 190.8 +- 4.1 Hz; S7 Fig )""":
"""    expressing NPY (82.6%) ... These neurons showed a marked adaptation (msat: -24.55 +- 1.48
    Hz/s) and delayed firing at rheobase (1 st spike delay: 283.8 +- 25.6 s) ... Finally, cluster
    4 included 113 neurons expressing PV (93.8%) and having short action potentials (D1: 0.52 +-
    0.01 ms) and high firing rates at saturation (CSat: 190.8 +- 4.1 Hz; S7 Fig )""",
"""  inferred: S1 Table lists one p-value per directed marker pair; the only value below 0.05 is
    VGluT1 with CR (p = 0.0098), VGluT1 not being a classical interneuron marker. The claim is
    read as covering NOS1, PV, CR, NPY, SOM and CCK.
""":"",
"""    NOS1, PV, CR, NPY, SOM and CCK has p < 0.05; not reproduced when any does. The full table,
    VGluT1 included, is compared with S1 Table.""":
"""    NOS1, PV, CR, NPY, SOM and CCK has p < 0.05; not reproduced when any does. S1 Table lists
    one p-value per directed pair, VGluT1 included; its only value below 0.05 is VGluT1 with CR
    (0.0098), VGluT1 not being a classical interneuron marker, so the claim is read as covering
    the six classical markers. The full table is compared with S1 Table.""",
}
for a,b in rep.items():
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/perrenoud-2022.yaml paper/10.1371-journal.pone.0270981.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The file's line breaks differ from my patterns, so nothing was written. I'll make the edits directly.

**Agent calls Grep**

```json
{
 "pattern": "RMP -51|Rm 480|tic 90|1 st spike delay 5|Asat 35|msat$|Cluster 1 -21|msat -24|delay 283|D1 0.52|CSat 190|clustering CR|Electrophysiological 0.234|D1 1.30|^  inferred|VGluT1 included|0.01 ms\\)|Hz/s\\) and|Molecular 0.104",
 "path": "claims/perrenoud-2022.yaml",
 "output_mode": "content"
}
```

```
302:    significantly impacted clustering CR, NPY and SOM (together with the glutamatergic marker
327:    resulted in a decrease in clustering quality (mean silhouette, Electrophysiological 0.234,
328:    Molecular 0.104) and in the reassignment of 14 and 12 neurons respectively ... (
373:    (71.4%), a more depolarized RMP (-51.1 +- 1.5 mV) and longer spikes (D1 1.30 +- 0.08 ms) than
378:    membrane potential (RMP -51.1 +- 1.5 mV, >Cluster 2, p = 0.035) and longer spike duration
379:    (D1 1.30 +- 0.08 ms, >Cluster 2, p = 0.040)
444:    neurons tended to display high input resistance (Rm 480.6 +- 52.3 MOhms), membrane time
445:    constant (tic 90.730 +- 8.124 ms) and membrane capacitance (Cm 200.0 +- 14.3 pF). They also
446:    often exhibited delayed firing at rheobase (1 st spike delay 534.0 +- 37.4 ms) and a high
447:    amplitude of adaptation at saturation (Asat 35.6 +- 9.3 Hz, >Cluster 3 (p = 0.040)).
526:  inferred: S1 Table lists one p-value per directed marker pair; the only value below 0.05 is
536:    VGluT1 included, is compared with S1 Table.
580:    stemmed from the same branch in the dendrogram and consisted of adapting neurons (msat
581:    Cluster 1 -21.7 +- 3.3 Hz/s; Cluster 2 -26.74 +- 2.06 Hz/s) expressing SOM (66.7% and 85.3%
584:    expressing NPY (82.6%) ... These neurons showed a marked adaptation (msat -24.55 +- 1.48
585:    Hz/s) and delayed firing at rheobase (1 st spike delay 283.8 +- 25.6 s) ... Finally, cluster
586:    4 included 113 neurons expressing PV (93.8%) and having short action potentials (D1 0.52 +-
587:    0.01 ms) and high firing rates at saturation (CSat 190.8 +- 4.1 Hz; S7 Fig )
601:  - quantity: cluster 1 msat
617:  - quantity: cluster 2 msat
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
p='claims/perrenoud-2022.yaml'
L=open(p).read().split('\n')
targets={'fig2e-scrambling','fig2f-parameter-subsets','fig3a-cluster1-mossy-like','fig3a-cluster2-som-npy','fig4ab-cortex-four-clusters'}
subs=[('clustering CR, NPY','clustering: CR, NPY'),('Electrophysiological 0.234','Electrophysiological: 0.234'),('Molecular 0.104','Molecular: 0.104'),
('(RMP -51.1','(RMP: -51.1'),('(D1 1.30 +- 0.08 ms, >','(D1: 1.30 +- 0.08 ms, >'),('(Rm 480','(Rm: 480'),('(tic 90','(tic: 90'),('(Cm 200','(Cm: 200'),
('delay 534','delay: 534'),('(Asat 35','(Asat: 35'),('neurons (msat','neurons (msat:'),('Cluster 1 -21','Cluster 1: -21'),('Cluster 2 -26','Cluster 2: -26'),
('(msat -24','(msat: -24'),('delay 283','delay: 283'),('(D1 0.52','(D1: 0.52'),('(CSat 190','(CSat: 190')]
cur=None;i=0;out=[]
while i<len(L):
    l=L[i]
    m=re.match(r'- id: (\S+)',l)
    if m: cur=m.group(1)
    if cur in targets and l.startswith('  quote: '):
        j=i+1
        while L[j].startswith('    '): j+=1
        block=L[i:j]
        for a,b in subs: block=[x.replace(a,b) for x in block]
        block[0]='  quote: "'+block[0][len('  quote: '):]
        block[-1]=block[-1]+'"'
        assert not any('"' in x[1:-1] for x in block[1:-1])
        out+=block;i=j;continue
    out.append(l);i+=1
s='\n'.join(out)
a="""  inferred: S1 Table lists one p-value per directed marker pair; the only value below 0.05 is
    VGluT1 with CR (p = 0.0098), VGluT1 not being a classical interneuron marker. The claim is
    read as covering NOS1, PV, CR, NPY, SOM and CCK.
"""
assert a in s; s=s.replace(a,'')
a="""The full table,
    VGluT1 included, is compared with S1 Table."""
assert a in s
s=s.replace(a,"""S1 Table lists one
    p-value per directed pair, VGluT1 included; its only value below 0.05 is VGluT1 with CR
    (0.0098), VGluT1 not being a classical interneuron marker, so the claim is read as covering
    the six classical markers. The full table is compared with S1 Table.""")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/perrenoud-2022.yaml paper/10.1371-journal.pone.0270981.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes: 28 claims, 28 quotes, 0 problems. Last, a style scan and the counts for the report.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/perrenoud-2022.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/perrenoud-2022.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d))"; git status --short
```

```
28 28 6 7 27 20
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
?? claims/perrenoud-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/perrenoud-2022.yaml` with 28 claims, and `tools/claims_check.py` passes it with 0 problems. Nothing is committed.

**Text read.** The version of record, from Europe PMC's open access text (PMC9269967): main text, Methods, figure legends and the legends of supplementary figures S1 to S9. S1 Table (the `.docx`) was read from its embedded worksheet. No PDF page was opened; S1 to S9 are images, so no number comes from them. The extracted text has no Data Availability statement.

**Code read.** Zenodo 10.5281/zenodo.6723946 (revision 2), which the Dryad record links: 6 analysis scripts in Matlab, a junction-potential script, and a folder of helper functions. It settles most method details: z-scoring, Ward clustering then k-means, the rule for the number of clusters, the scrambling and permutation tests, the PC1 cosine and Mahalanobis resampling, and the random seeds. No code is published for the histology counts.

**Counts.**
- 28 claims, all with quotes. 27 have criteria; one is settled by its expected values alone.
- 20 claims have expected values.
- 6 claims record statistics, 7 entries in all: Mann-Whitney tests between clusters (p = 0.035, 0.040, 0.040), the S8 rank-sum tests, and the resampling tests at p < 0.001.
- Every claim uses this dataset: the hilar and cortical input matrices and the histology counts.

**Details the paper leaves open, with the readings named:**
- **How histology fractions are pooled:** pooled counts, the mean of each mouse's fraction, or a ratio of summed densities.
- **SOM "deep hilus" bins 10–21:** the legends number bins two ways, 0 to 31 (S1) and 1 to 32 (Fig 1).
- **The "96 VGluT1" hilar cells:** the cells without GAD (as the code computes it) or the cells with VGluT1 = 1 (as the text says).
- **Fig 2F silhouettes:** computed on all parameters or on the subset's own parameters, and at the subset's own cluster count or at 3 clusters.
- **Fig 3E parameter set:** the 8 molecular parameters (main), the 6 classical markers, or all 24 parameters.
- **RMP and Csat in the cortex-vs-hilus tests:** excluded (main, from the Results) or included. The code runs both, and Fig 5's text says "all parameters".
- **Number of resampling iterations:** the Methods, Discussion and code say 10000; the Results and legends say 1000. 10000 is used, with 1000 as a variant.
- **k-means implementation:** with Matlab's online update phase or batch only.
- **"Very significant" (S8):** read as p < 0.05, p < 0.001, or RMP and Csat having the two smallest p-values.
- **"Close to zero" cosine (Fig 4D):** read as a cosine below 0.5.
- **Hilar scaling for the PC1 variance figures (23.8% and 22.1%):** to the cortical mean and SD (code) or the hilar sample's own z-scores.
- **Claims the paper judges by eye, measure fixed by me:** the NeuN and GAD depth gradient, the rostrocaudal densities, the cluster separation in Fig 2D, the Fig 4C projection, and the Fig 5B/C distributions. Each is marked as not taken from the paper.

**Inconsistencies in the paper, recorded in the file:**
- The Methods say 8 mice; the legends say 7 per marker.
- The Discussion gives 15 cells for the SOM-NPY cluster; the Results give 14, which sums to 51.
- Cortical cluster 3's first-spike delay is printed in seconds; I read it as ms.
- The code fixes the cortical cluster count at 4 and does not sort cortical clusters by size, so clusters are matched to the paper's numbering by marker profile.

**Missing from the paper:**
- The source of VIP "<4%" is "online data", not shown in the paper.
- There is no histology code.
- No sentence gives the Mahalanobis distance for the full GAD set, so it has no expected value.

The full text and the supplement the results rest on were both present.

## End of run

25 turns, 6 minutes, $2.39 at API prices, result: success.
