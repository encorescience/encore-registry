# long-2026 · claims · run 48154419473

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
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
wc -l paper/*.txt; head -c 3000 paper/*.txt; cat papers/datasets/long-2026.yaml 2>/dev/null; grep -n "long-2026" -r papers/ | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt",
 "offset": 106,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt",
 "offset": 106,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt",
 "offset": 166,
 "limit": 190
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplement.*not \(read\|available\|in paper\)\|not available.*supplement\|without the supplement" claims/*.yaml | head; grep -n -i "supplement" docs/pilot-notes.md | head -30
```

```
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/arbabi-2023.yaml
claims/asari-2009.yaml
claims/blasing-2022.yaml
claims/boran-2019.yaml
claims/bouchard-2013.yaml
claims/chantranupong-2023.yaml
claims/doherty-2025.yaml
claims/du-2026.yaml
262:author's reading, such as numbers that appear only in a supplementary
271:PDFs (the six abstract-only papers with their supplements where they have
295:the units the attempt used, as its supplement shows.
305:any supplement the results rest on. An author who cannot read it stops
314:Methods, legends, supplement or the paper's code, and the criterion says
346:with supplements where the results rest on them. Which papers it holds, and which are missing, is in
```

**Agent calls Bash**

```bash
sed -n 255,320p docs/pilot-notes.md; head -30 claims/allen-2026.yaml; head -30 claims/du-2026.yaml
```

```
not findings of the paper but the registry's own checks that the dandiset
is the data behind the paper's tables, source data, code or deposits (the
link claims of step 6). They now say `kind: link` and are counted apart:
the README table and the dashboard's totals are of the paper's findings
only, and the links have a line of their own. And a finding with no quote
gave no sign of whether the paper states it at all. Every finding now has
either a quote or an `inferred` note saying why the statement is the
author's reading, such as numbers that appear only in a supplementary
table. Abstract-only papers are quoted from the abstract where it states the
finding. Every claim must come from and pertain to its paper, so five
claims that the paper's open text does not state were dropped, with their
outcomes: four of 001754 taken from the dandiset's description, and one of
000691 read from the paper's code (its method is now written out in the
claim that referred to it).

The full texts of the nine remaining papers were obtained on 2026-10-20 as
PDFs (the six abstract-only papers with their supplements where they have
one, the Cell paper of 000350, and version 1 of the two preprints), and
their claims were quoted from them; the manuscript quotes of 000067 were
also checked against the publisher's PDF. Of the 1,280 claims, 24 are
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/manolilab/Long_et_al_NatComms2026 && cd Long_et_al_NatComms2026 && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
b011f342c34af63369fa1fa9395b61f26fcecf2b Tue Jul 28 13:43:05 2026 -0500
./README.txt
./code/figure_extData11.m
./code/preprocessing/.DS_Store
./code/preprocessing/dff_preprocess_wrapper_withTrimming.m
./code/figure_extData4.m
./code/figure_1.m
./code/figure_3.m
./code/figure_extData7.m
./code/.DS_Store
./code/figure_extData8.m
./code/figure_extData6.m
./code/figure_4.m
./code/figure_2.m
./code/functions/getZScoredPhotTransitions_NoZScoreEdge.m
./code/functions/getBehaviorTimesInterp.m
./code/functions/filterBehavDurations.m
./code/functions/DataTransformMod.m
./code/functions/plotPPTBehWithShadedError.m
./code/functions/export_strike_transitions.m
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026 && cat README.txt; find . -type f -not -path './.git/*' -not -path '*LIBRA*' | sort; wc -l code/*.m code/functions/*.m code/preprocessing/*.m | tail -1
```

```
Code associated with Long et al., Nature Communications, 2026, “Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens” 

Setup
In Matlab, navigate to the Long_et_al_2026 folder. Add the folder and all subfolders to your path.

Preprocessing
You will need to download the raw data from the DANDI archive: https://dandiarchive.org/dandiset/001700

Place the files in the "data" --> "nwb" folder.

To reproduce the preprocessing steps from raw .mat files, navigate to the "preprocessing" folder. Open dff_preprocess_wrapper_withTrimming.m. The first section is the "Signal processing" section. This file sets up "preprocessBlocks" -- a cell containing the file names for raw .mat files, metadata for each file, the times (in seconds) used to trim photometry signals, and a boolean for whether the fitted data were inverted. The code at the bottom of the file then takes the raw mat files and performs deconvolution, FFT, and low pass filtering on the raw photometry signal. The beginning and/or end of the assay is trimmed. The red channel is then fit to the green channel, and dFF is calculated. An output file and quality control plots are generated. Note that some animals are duplicated in the preprocessBlocks cell for a given assay. This is due to technical issues, such as LED power being disrupted mid-assay which creates a jump in the signal or an assay being disrupted, yielding two files for one assay. In these cases, two output files are generated -- one for before the jump/disruption and one for after. Downstream analyses are not affected by having multiple output files. To run the code, uncomment lines for files you wish to run through preprocessing. Files produced from this script will be saved into the "reproduced" folder in the "preprocessing" directory.

The "Trace Exporting" section then takes the preprocessed photometry data and places it into a table containing metadata for downstream analysis. It also extract
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code && wc -l figure_*.m && cat figure_1.m
```

```
119 figure_1.m
   184 figure_2.m
    78 figure_3.m
   177 figure_4.m
   473 figure_extData11.m
   457 figure_extData12.m
   125 figure_extData4.m
   674 figure_extData5.m
   462 figure_extData6.m
   119 figure_extData7.m
   334 figure_extData8.m
   292 figure_extData9.m
  3494 total
% Figure 1 Neural data panels

% Load the data
scriptDir = fileparts(matlab.desktop.editor.getActiveFilename);
opth = fullfile(scriptDir,'reproduced');
load(fullfile(opth,"UCSF02_intro_metadata.mat"));

[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code && cat figure_2.m figure_3.m
```

```
% Figure 2 Neural data panels

% Load the data
scriptDir = fileparts(matlab.desktop.editor.getActiveFilename);
opth = fullfile(scriptDir,'reproduced');
load(fullfile(opth,"UCSF02_PPT_metadata.mat"));

% Setup
makePaperColors;
scol2 = [0.5 0.5 0.5];
groupIDs = ["F WT";"F MU";"M WT";"M MU";"M SPref"];
groups = ["F","WT";"F","MU";"M","WT";"M","MU"];

preWin = 2; % time before behavior onset to extract in seconds
postWin = 5; % time after behavior onset to extract in seconds
zWin = 2; % time from trace beginning with which to z score the signal. If zWin==preWin, the entire preWin period is used. If zWin<preWin, the time from trace beginning to zWin is used.
calcCutoff = 2; % time in seconds after behavior onset from which to calculate max, AUC, etc from the dF/F trace
assayName = "PPT"; % Indicate name of assay.
singleOrTransition = "single"; % Select "single" or "transition"

[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code && cat figure_4.m
```

```
% Figure 4 Neural data panels

% Load the data
scriptDir = fileparts(matlab.desktop.editor.getActiveFilename);
opth = fullfile(scriptDir,'reproduced');
load(fullfile(opth,"UCSF02_intro_metadata.mat"));

% Setup
makePaperColors;
groupIDs = ["F WT";"F MU";"M WT";"M MU";"M SPref"];
groups = ["F","WT";"F","MU";"M","WT";"M","MU"];

preWin = 2; % time before behavior onset to extract in seconds
postWin = 5; % time after behavior onset to extract in seconds
zWin = 2; % time from trace beginning with which to z score the signal. If zWin==preWin, the entire preWin period is used. If zWin<preWin, the time from trace beginning to zWin is used.
calcCutoff = 2; % time in seconds after behavior onset from which to calculate max, AUC, etc from the dF/F trace
assayName = "Intro"; % Indicate name of assay.
singleOrTransition = "single"; % Select "single" or "transition"
onOrOffset = "onset";

[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code/functions && cat makeLfData.m DataTransformModv2.m runLME.m | head -400
```

```
function [lfData,lfDataMale,lfDataFemale] = makeLfData(theseMetadata,groups,groupIDs,outliers,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,...
    behaviorTrans2,fromWhich,interEventInterval,ieiType,durationRange,durType,calcCutoff,onOrOffset,removeIeiTraces)
% This function makes desired traces and trace metrics as a long form table
% suitable for linear mixed effects models.

makePaperColors;

% Retrieve traces
lfData = table;

for ii = 1:4
    
    % Subset metadata
    thisTable = theseMetadata( ...
        theseMetadata.Sex == groups(ii,1) & ...
        theseMetadata.Genotype == groups(ii,2), :);    
    % Initialize accumulators
    acc = struct( ...
        'TransRed',[],'TransRedZd',[],'TransRaw',[],'TransZd',[], ...
        'Vole',{{}},'Time',[],'Duration',[],'NextBehTime',[], ...
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code/functions && cat transitionExportV2.m | head -250
```

```
function [TransRed,TransRedZd,Trans,TransZd,tstampsFinal,behsFinal,dursFinal,nextTime,prevBeh,prevPrevBeh,ieiPrevBeh,boutStrings,boutTstamps,boutDurs,behsOverTrace,decays]...
    = transitionExportV2(theseMetadata,ii,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,behaviorTrans2,fromWhich,interEventInterval,ieiType,durationRange,durType,calcCutoff,onOrOffset)
% This function grabs transitions and z scores each transition by the
% pre-behavior window.

behStringVar = sprintf('%s_FullBehString',assayName);
behaviorString = theseMetadata.(behStringVar){ii};
behTstampVar = sprintf('%s_RelBehTstamps',assayName);
behTstamps = theseMetadata.(behTstampVar){ii};
interventionVar = sprintf('%s_InterventionTimes',assayName);
intervTimes = theseMetadata.(interventionVar){ii};
redVar = sprintf('%s_Raw_Red_FullTrace',assayName');
redData = theseMetadata.(redVar){ii};
neuralDataVar = sprintf('%s_Raw_FullTrace',assayName);
neuralData = theseMetadata.(neuralDataVar){ii};
neuralTstampsVar = sprintf('%s_Raw_RelativeTstamps',assayName);
neuralTstamps = theseMetadata.(neuralTstampsVar){ii};

dropPoint = behaviorString=="Strike" | behaviorString=="Defensive strike" | behaviorString=="Assay start" | behaviorString=="Start assay" | behaviorString=="Aggression receipt" | behaviorString=="Ejaculate";  % For a list of state events only, we'll drop all point events
behaviorStatesOnly = behaviorString;  % Duplicate the behavior string so that point events can be dropped
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code/functions && sed -n 250,400p transitionExportV2.m | grep -n -i "zscore\|mean\|std\|zWin" ; grep -n -i "assayLength\|10800\|Partner\|Stranger\|outlier\|transitionExport\|PPTtransition" makeLfDataPPT.m | head -40
```

```
78:        thisMean = mean(thisTrans(1:zWinFs));
79:        thisMeanRed = mean(thisTransRed(1:zWinFs));
80:        thisSD = std(thisTrans(1:zWinFs));
81:        thisSDRed = std(thisTransRed(1:zWinFs));
82:        newTrans = (thisTrans-thisMean)./thisSD;
83:        newTransRed = (thisTransRed-thisMeanRed)./thisSDRed;
84:        newTransDecay = (thisTransDecay - thisMean)./thisSD;
149:        TransNanOffset = getZScoredPhotTransitions_NoZScore(tstampsOffset,neuralData,neuralTstamps,preWinFs,postWinFs);
150:        TransNanForDecayOffset = getZScoredPhotTransitions_NoZScore(tstampsOffset,neuralData,neuralTstamps,preWinFs,floor(specFs*120)); % For calculating decay times, pull out traces from preWin to 120 seconds post behavior.
1:function [lfData,lfDataMale,lfDataFemale] = makeLfDataPPT(theseMetadata,groups,groupIDs,outliers,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,...
11:% For simplicity, for TCT, partner will mean social chamber and stranger will mean block chamber
23:    % Partner
44:        if ismember(thisTable.ID{jj},outliers)
45:            warning(sprintf('%s has been excluded as an outlier.',thisTable.ID{jj}))
48:                = PPTtransitionExportV2(thisTable,jj,assayName,behaviorP,preWin,postWin,zWin, ...
79:    Stim = repelem("Partner",height(theseTransZd))';
82:    % Stranger
103:        if ismember(thisTable.ID{kk},outliers)
104:            warning(sprintf('%s has been excluded as an outlier.',thisTable.ID{kk}))
107:                = PPTtransitionExportV2(thisTable,kk,assayName,behaviorS,preWin,postWin,zWin, ...
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code/functions && sed -n 1,30p makeLfDataPPT.m; sed -n 140,200p makeLfDataPPT.m; grep -n "assayLength\|Partner\|Stranger\|Left\|Right\|behaviorP\b" PPTtransitionExportV2.m | head -30; cat decodePPT.m | head -40
```

```
function [lfData,lfDataMale,lfDataFemale] = makeLfDataPPT(theseMetadata,groups,groupIDs,outliers,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,...
    behaviorTrans2,fromWhich,interEventInterval,ieiType,durationRange,durType,calcCutoff,removeIeiTraces)
% This function makes desired traces and trace metrics as a long form table
% suitable for linear mixed effects models.

makePaperColors;
scol2 = [0.5 0.5 0.5];

lfData = table;

% For simplicity, for TCT, partner will mean social chamber and stranger will mean block chamber

behaviorP = behavior + " P";
behaviorS = behavior + " S";
behaviorTrans1P = behaviorTrans1 + " P";
behaviorTrans2P = behaviorTrans2 + " P";
behaviorTrans1S = behaviorTrans1 + " S";
behaviorTrans2S = behaviorTrans2 + " S";

for ii = 1:4
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "001700" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v "^./claims" | head;
```

```
./targets/description_papers.yaml
./targets/dandisets.json
./transcripts/li-2015/000010/author.md
./papers/match/001700.yaml
./papers/manifest.yaml
./papers/datasets/long-2026.yaml
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
    if '001700' in json.dumps(x)[:200]: print(json.dumps(x,indent=1)[:3000])
"; cat papers/match/001700.yaml | head -40
```

```
# Whether each paper DANDI:001700 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: '001700'
date: '2026-12-08'
papers:
- doi: 10.1038/s41467-026-76876-8
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:001700 and no other dataset.
```

**Agent calls Bash**

```bash
grep -n -A15 '001700' targets/dandisets.json | head -40
```

```
8620:   "dandiset": "001700",
8621-   "name": "Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
8622-   "published_version": "0.260729.2330",
8623-   "asset_count": 494,
8624-   "size_gb": 303.24,
8625-   "data_standards": [
8626-    "Neurodata Without Borders (NWB)"
8627-   ],
8628-   "species": [
8629-    "Microtus ochrogaster - Prairie voles"
8630-   ],
8631-   "approaches": [],
8632-   "papers": [
8633-    {
8634-     "doi": "10.1038/s41467-026-76876-8",
8635-     "title": "Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "^[a-z_]*:" claims/du-2026.yaml | head; grep -n "^  [a-z_]*:" claims/du-2026.yaml | sort -u -k2 | awk '{print $2}' | sort -u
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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000])"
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
cd $TMPDIR/Long_et_al_NatComms2026/code/functions && grep -n -i "robustfit\|fitlm\|lowpass\|designfilt\|butter\|filtfilt\|modfreq\|freq\|bandwidth\|downsample\|fs\b\|dff\s*=" preprocessData_withTrimming.m | head -40
```

```
35:Fs = data.streams.Fi1r.fs; % get sampling rate for data acquisition
54:freqRange = 100:5:500; % which frequencies to analyze
55:% Updating frequency range to include the modulation frequency of the green
57:freqRange = [freqRange(1:24) 217 freqRange(25:end)];
61:params.inclFreqWin = 8; % Number of frequency bins to average (on either side of peak freq)
62:params.filtCut = 100; % Cut off frequency for low pass filter of data
64:spectWindow = 2.^nextpow2(Fs .* params.winSize); % generate FFT window as a power of 2 in samples (converted from time)
75:if length(signalDat)/Fs > nrSec % if data length exceeds limit   
76:    [winStarts, winEnds, nrWindows, totBins] = generateFFTSegments(length(signalDat),spectWindow,spectOverlap,nrSec,Fs);
94:[allSigDat,spectFreqsSig,tstamps] = segSpectrogram(signalDat,winStarts,winEnds,spectWindow,spectOverlap,freqRange,Fs);
98:[allCtrlDat,spectFreqsCtrl,tstampsC] = segSpectrogram(controlDat,winStarts,winEnds,spectWindow,spectOverlap,freqRange,Fs);
100:%%% Make plots to show the frequencies present in the data
102:    plotSignalPSDs(allSigDat,allCtrlDat,spectFreqsSig,basename,fpath)
107:f1 = 217; % mod frequency of GCaMP channel, should be automatic
108:f2 = 320; % mod frequency of red channel, should be automatic
110:flocSig = find(spectFreqsSig==f1); % figure out indices of data corresponding to mod frequencies
111:flocCtrl = find(spectFreqsCtrl==f2);
113:% Demodulate by taking the mean of FFT values in the frequency band
115:signal = mean(abs(allSigDat((flocSig - params.inclFreqWin):(flocSig+params.inclFreqWin),:)),1);
116:control = mean(abs(allCtrlDat((flocCtrl - params.inclFreqWin):(flocCtrl+params.inclFreqWin),:)),1);
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Long_et_al_NatComms2026/code && mkdir -p $TMPDIR/mlx && cd $TMPDIR/mlx && unzip -o -q ../Long_et_al_NatComms2026/code/Markov_Analysis_release.mlx && python3 -c "
import re;t=open('matlab/document.xml').read();t=re.sub(r'<[^>]+>',' ',t);t=re.sub(r'\s+',' ',t);print(t[:6000])"; cat $TMPDIR/Long_et_al_NatComms2026/code/functions/makeMarkov.m | head -60
```

```
Markov Chain Analysis Intro Assay Continuous Time Markov Chains Permutation tests with F stats: Sex by Genotype thisFObs) | (thisFNull Multiple comparisons on sex by genotype comparisons Huddle transition multPs = NaN(1,4); % WT F vs. MU F a = squeeze(allMatsFWT(2,3,:)); b = squeeze(allMatsFMU(2,3,:)); [~,p1] = ttest2(a,b); multPs(1) = p1; % WT F vs. WT M a = squeeze(allMatsFWT(2,3,:)); b = squeeze(allMatsMWT(2,3,:)); [~,p1] = ttest2(a,b); multPs(2) = p1; % WT M vs. MU M a = squeeze(allMatsMWT(2,3,:)); b = squeeze(allMatsMUM(2,3,:)); [~,p1] = ttest2(a,b); multPs(3) = p1; % MU F vs. MU M a = squeeze(allMatsFMU(2,3,:)); b = squeeze(allMatsMUM(2,3,:)); [~,p1] = ttest2(a,b); multPs(4) = p1; % Correct p values multPs; multPsCorrected = pval_adjust(multPs,'sidak'); table(multPs,multPsCorrected)]]> Permutation test for ANOVA of BondedComp group thisFObs) | (thisFNull 
function [transitionsTable, probabilitiesTable, mc,meanMatrix,vertMatrix] = makeMarkov(states,assay,Table)
%This function calculates a Markov chain for the given sex
%and genotype table.
% Modified on 10/3/23 to limit behaviors to those within assay time limits

% Create the empty overall transition matrix
numstates = numel(states); % Number of elements
transitionMatrix = zeros(numstates); % Create the transition matrix
tMatrices = cell(1,height(Table));

behavSeq = strcat(assay,"_FullBehString");

for ii = 1:height(Table)
    % Extracting strings of behavior from one animal
    tMatrixForAverage = zeros(numstates); % Create an empty matrix for averaging later
    thisBehSeqRaw = Table.(behavSeq){ii}; % Pull out the string of behaviors

    % Limit behaviors to those within the assay bounds
    thisBehTime = Table.(strcat(assay,"_RelBehTstamps")){ii};
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mlx && python3 -c "
import re;t=open('matlab/document.xml').read();t=re.sub(r'<[^>]+>','\n',t);t=re.sub(r'\n\s*\n+','\n',t);print(t[:9000])" | grep -n -i "states\|permut\|10000\|ttest\|anova\|F =\|sidak\|normal\|sum(" | head -40; sed -n 60,120p $TMPDIR/Long_et_al_NatComms2026/code/functions/makeMarkov.m
```

```
4:Permutation tests with F stats: Sex by Genotype
12:[~,p1] = ttest2(a,b);
17:[~,p1] = ttest2(a,b);
22:[~,p1] = ttest2(a,b);
27:[~,p1] = ttest2(a,b);
31:multPsCorrected = pval_adjust(multPs,'sidak');
33:Permutation test for ANOVA of BondedComp group
        thisMatrix([5,7,8],:) = [];
        tMatrices{jj} = thisMatrix;
    end
elseif ~strcmp(assay,"PPT")
    transitionMatrix(:,[4,5,7,8]) = []; % Remove Mount, Def Rear, and Tussle and Intromit because they get called rarely.
    transitionMatrix([4,5,7,8],:) = []; % Remove Mount, def rear, and Tussle and intromit because they get called rarely.
    states([4,5,7,8]) = []; % Remove Mount and Tussle and intromit because they get called rarely.
    for jj = 1:length(tMatrices)
        thisMatrix = tMatrices{jj};
        thisMatrix(:,[4,5,7,8]) = [];
        thisMatrix([4,5,7,8],:) = [];
        tMatrices{jj} = thisMatrix;
    end
[... 34 more lines not kept]
```

**Agent**

I've read the paper and the code (repo b011f34). Now I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/long-2026.yaml",
 "content": "# Claims for Long, Hughes, Kumar et al. (2026), Nature Communications, \"Loss of oxytocin receptor\n# function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens\",\n# doi:10.1038/s41467-026-76876-8, tested on DANDI:001700.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. The version of record as open access JATS from Europe PMC (PMC13661945), flattened\n# to paper/10.1038-s41467-026-76876-8.txt: main text, Table 1, figure legends of Figures 1 to 5,\n# Methods, Data and Code availability. No PDF was supplied. Not under paper/ and not read: the\n# Supplementary Information (Supplementary Figures 1 to 12), Supplementary Data 1 / Supplementary\n# File 1 (the detailed statistics, the behavioral outliers and the transformation applied to each\n# behavioral data set), the behavior workbook Long_NatComms_BehaviorData.xlsx and the Source\n# Data. The main findings (Figures 1 to 4) rest on the main text and its legends, which give\n# their tests. Claims whose only support is a Supplementary Figure are quoted from the Results\n# sentence that states them and carry no statistics, since those are in the missing supplement;\n# their criteria use the Methods and code only.\n#\n# Code read. github.com/manolilab/Long_et_al_NatComms2026 (named in Code availability), commit\n# b011f342c34af63369fa1fa9395b61f26fcecf2b (2026-07-28). It holds MATLAB scripts for the neural\n# panels of Figures 1 to 4 (code/figure_1.m to figure_4.m) and of several Extended Data figures,\n# the preprocessing wrapper (code/preprocessing/dff_preprocess_wrapper_withTrimming.m and\n# functions/preprocessData_withTrimming.m), the trace export and statistics functions\n# (functions/makeLfData.m, makeLfDataPPT.m, transitionExportV2.m, PPTtransitionExportV2.m,\n# DataTransformModv2.m, runLME.m, comparePhotLines.m, makeMarkov.m), the Markov live script\n# (code/Markov_Analysis_release.mlx), MATLAB metadata tables, and the BORIS behavior scoring\n# files of every assay (data/video/<assay>/*.csv). It holds no code for the behavioral statistics\n# (run in Prism, Methods), the EMD or Poisson GLM tests, the per-animal regressions of Figures 3i\n# to 3k and 4l to 4o, or the survival regressions (run in R, Methods).\n#\n# The dataset. DANDI:001700, published version 0.260729.2330, titled as the paper, NWB, prairie\n# voles. By Data availability it holds the neural data, videos and associated metadata; the\n# behavior data are in the paper's supplementary workbook. The hand-scored behavior events the\n# neural analyses align to are also in the code repository's BORIS files; whether the NWB files\n# carry them is the author's to find. Where they do not, the BORIS files at the commit above are\n# the paper's own scoring (an input, data with_inputs).\n#\n# Data the paper used. Adult sexually naive prairie voles (Microtus ochrogaster), wild type (WT)\n# and Oxtr 1-/- (MU), both sexes; 76 animals, 31 rejected (Methods, Animals). GCaMP6m (with\n# tdTomato control) in the medial NAc, one optic fiber, TDT RZ5P photometry with sinusoidal\n# excitation (465 and 560 nm LEDs), behavior video at 20 frames per second. Assays per focal\n# vole (Fig. 1a; Methods, Behavior): Introduction to a naive WT opposite-sex partner (day 0, 30\n# min); Mating after estrus induction (48 h after introduction, 30 min); Partner preference test\n# (PPT, 3-chamber, 3 h; 6 h after pairing in females, day 5 in males); Separation and reunion\n# (1 h separation, 30 min reunion); Stranger rejection (novel opposite-sex vole, 20 min). Scored\n# behaviors (Table 1): non-AG sniff (\"Investigate\" in the code), AG sniff (\"Sniff\"), side-by-side\n# contact (\"Huddle\"), mount, intromission, strike, defensive strike, tussle, aggression receipt,\n# defensive rear; in the PPT also chamber entries and exits, with partner and stranger sides.\n# Group sizes for the introduction: WT female 8, MU female 9, WT male 11, MU male 9 (Fig. 1f).\n# Male PPT groups: WT 10, MU partner-preferring (PPref) 5, MU stranger-preferring (SPref) 3, and\n# one MU male with no preference (Fig. 3c); the code names the SPref males V5161, V5168 and\n# V5457 (makeLfData.m) and the no-preference male V3975 (figure_3.m).\n#\n# The neural method used by every photometry criterion below (\"the neural method\"), from the\n# Methods (Photometry Analysis; Photometry data) and the code, which agree on each point:\n# - Delta F/F. Lock-in demodulation of each channel by FFT (GCaMP modulated at 217 Hz, tdTomato\n#   at 320 Hz, the band of 8 bins on either side averaged), 8th-order IIR low-pass at 100 Hz,\n#   trimming, robust linear fit of tdTomato to GCaMP (robustfit), Delta F/F = (GCaMP - fit) / fit\n#   (preprocessData_withTrimming.m). Where the dataset holds the processed Delta F/F, it is used.\n# - Events. Onsets of the named behavior within the assay (1800 s for introduction, mating and\n#   reunion, 1200 s for stranger rejection, 10800 s for the PPT), dropping events during\n#   experimenter intervention. For social touch, only onsets preceded by at least 2 s of no\n#   interaction are kept (ieiType \"anyBehavior\" in transitionExportV2.m), and traces with a strike\n#   in the 2 s before are dropped. Chamber entries and exits use a 2 s interval between events of\n#   the same kind (ieiType \"thisBehavior\"). A PPT social bout is the onset of a non-AG sniff, AG\n#   sniff or side-by-side contact with the partner or the stranger (\"Affiliative\").\n# - Traces from -2 to 5 s, each z-scored to the mean and SD of its own -2 to 0 s; traces with\n#   missing samples dropped. Peak = maximum z from 0 to 2 s; AUC = trapz of z from 0 to 2 s over\n#   samples at 95.3674 Hz (makeLfData.m; so AUC is in z x samples, as Methods \"trapz\" implies).\n# - Statistics. Peak and AUC are Box-Cox transformed after adding |min| + 1, pooled over the\n#   table that the comparison uses (both sexes for Figure 1, females for Figure 2, the male\n#   groups for Figures 3 and 4); traces that are outliers (3 scaled MAD from the median, MATLAB\n#   isoutlier, on the transformed values) in both peak and AUC are removed. A linear mixed effects\n#   model, transformed value ~ fixed effects with interaction + (1|vole), effects coding, F tests\n#   from its ANOVA (runLME.m). Post hoc, pairwise LMEs between groups that share a level, Sidak\n#   corrected. Point-by-point PETH comparisons (the red lines) use an LME at each time point on\n#   Box-Cox transformed z values with Benjamini-Yekutieli correction.\n# - Animals left out of the neural analyses by the code: introduction B1669, V3974, V4064,\n#   V8546 (figure_1.m, figure_4.m); PPT V3974, V4011, B1661 (figure_2.m, figure_3.m); V3975\n#   (no preference) from the male PPT groups; and for Figure 4 the introduction data of V3974,\n#   V3975, V3977, V5488 and V1259 (males not represented in the PPT).\n# - Per-animal neural values are the mean of the Box-Cox transformed values (Methods).\n#\n# Open for every neural claim. Supplementary File 1, which holds the per-test details, is not\n# under paper/. Where the paper prints a statistic once for two panels (Figure 1o and 1p) the\n# criterion names it.\nschema_version: 2\npaper: doi:10.1038/s41467-026-76876-8\nclaims:\n- id: dataset-groups-link\n  kind: link\n  statement: The dataset holds the photometry recordings of the paper's groups, so that the trace\n    counts of Figure 1n can be rebuilt from it.\n  source: Figure 1 legend, panels f and n; Data availability\n  quote: Neural data, videos, and associated metadata are publicly available on the DANDI Archive\n  criterion: Count the focal voles of the introduction by sex and genotype, and rebuild the AG\n    sniff traces of Figure 1n with the neural method. The link holds (reproduced) when the\n    introduction has recordings for at least the animals of Figure 1f (WT female 8, MU female 9,\n    WT male 11, MU male 9) and the four trace counts are each within 10% of 393, 272, 358 and 435;\n    partially reproduced when the animals are present but the counts differ by more; not\n    reproduced when the groups cannot be formed.\n- id: fig1f-social-time-sex-by-genotype\n  statement: During the introduction, Oxtr 1-/- females spent less time in social bouts with a\n    novel male than WT females, while Oxtr 1-/- males spent more time in social bouts with a novel\n    female than WT males (a sex by genotype interaction).\n  source: Figure 1f; Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 3\n  quote: Compared to WT females, Oxtr 1−/− females exhibited less investigative and affiliative\n    (side-by-side) social interaction with males, reflected in both the total amount of time spent\n    in social interactions and the number of social bouts initiated\n  statistics:\n  - test: two-sided two-way ANOVA, Sex by Genotype, Sidak post hoc comparisons\n    statistic: F 1,33 = 40.42\n    p: 0.0001\n    p_relation: \"<\"\n    n: WT female 8, Oxtr 1-/- female 9, WT male 11, Oxtr 1-/- male 9 voles\n  criterion: Per vole, the percent of the 30 min introduction spent in social bouts (non-AG\n    sniff, AG sniff or side-by-side contact separated by less than 2 s of no interaction; Table 1,\n    Methods, Behavioral data analysis), from the start of the assay. A two-way ANOVA (sex,\n    genotype, interaction) with Sidak post hoc tests (Methods, Behavior data). Reproduced when the\n    interaction has p < 0.05, MU females are below WT females and MU males above WT males, each\n    by a Sidak-corrected post hoc test at p < 0.05; partially reproduced when the interaction and\n    one of the two post hoc differences hold. Open, as Supplementary File 1 is missing - which\n    animals were removed as behavioral outliers (3 scaled MAD on total social interaction,\n    Methods) and whether the data were log transformed; the readings are the raw percentages and\n    their log transform, each after the 3 MAD exclusion.\n- id: fig1g-i-behaviors-sex-by-genotype\n  statement: The sex by genotype interaction holds for each type of social touch during the\n    introduction, non-AG sniffing, AG sniffing and side-by-side contact, with Oxtr 1-/- females\n    lower than WT females and Oxtr 1-/- males showing increased social investigation.\n  source: Figure 1g to 1i; Results, Loss of Oxtr sex-specifically alters NAc neural responses,\n    paragraph 3\n  quote: In contrast, Oxtr 1−/− males displayed increased social investigation of female partners\n    when compared to WT males and Oxtr 1−/− females\n  statistics:\n  - about: non-AG sniffing, percent of assay time\n    test: two-way ANOVA, Sex by Genotype, Sidak post hoc comparisons\n    statistic: F 1,33 = 13.62\n    p: 0.0008\n  - about: AG sniffing, percent of assay time\n    test: two-sided two-way ANOVA, Sex by Genotype, Sidak post hoc comparisons\n    statistic: F 1,33 = 28.05\n    p: 0.0001\n    p_relation: \"<\"\n  - about: side-by-side contact, percent of assay time\n    test: two-sided two-way ANOVA, Sex by Genotype, Sidak post hoc comparisons\n    statistic: F 1,33 = 21.58\n    p: 0.0001\n    p_relation: \"<\"\n  criterion: For each behavior, per vole the percent of the introduction spent in it, and a\n    two-way ANOVA as in fig1f-social-time-sex-by-genotype, with the same open readings. Reproduced\n    when all three interactions have p < 0.05 and MU females are below WT females in each;\n    partially reproduced when one or two interactions hold. Male differences are reported.\n- id: fig1j-contact-breakdown\n  statement: The breakdown of social contact time into AG sniffing, non-AG sniffing and\n    side-by-side contact differs by sex, genotype and behavior (three-way interaction).\n  source: Figure 1j\n  quote: Mean breakdown of social contact by the percentage of contact time engaged in AG\n    sniffing, non-AG sniffing, and side-by-side contact (linear mixed effects model [LME], Sex by\n    Genotype by Behavior, p = 0.0045)\n  statistics:\n  - test: linear mixed effects model, Sex by Genotype by Behavior\n    p: 0.0045\n  criterion: Per vole, the percent of contact time in each of the three behaviors. An LME,\n    percent ~ sex x genotype x behavior + (1|vole). The paper does not say whether the\n    percentages were transformed or how the F test was formed; the readings are raw percentages\n    and Box-Cox transformed percentages, with the code's LME form (runLME.m). Reproduced when the\n    three-way interaction has p < 0.05 under the readings.\n- id: fig1k-bout-initiation-no-interaction\n  statement: The percentages of social bouts initiated with non-AG sniff, AG sniff or\n    side-by-side contact show no sex by genotype by behavior interaction.\n  source: Figure 1k\n  quote: Percentages of social bouts initiated with non-AG sniff, AG sniff, or side-by-side contact\n    (LME, Sex by Genotype by Behavior, P = 0.65)\n  statistics:\n  - test: linear mixed effects model, Sex by Genotype by Behavior\n    p: 0.65\n  criterion: A claim of absence. Per vole, the percent of social bouts whose first behavior is\n    each of the three. The paper's test, an LME with the three-way interaction and vole as random\n    effect, at alpha 0.05 (Methods, Statistics). Reproduced when the three-way interaction has\n    p >= 0.05; not reproduced when p < 0.05. The size of the interaction is reported either way.\n- id: fig1m-markov-ag-to-side-by-side\n  statement: Markov chain modeling shows that Oxtr 1-/- females are less likely than WT females to\n    transition from anogenital investigation to side-by-side contact during the introduction.\n  source: Figure 1l and 1m; Results, Loss of Oxtr sex-specifically alters NAc neural responses,\n    paragraph 3\n  quote: Markov chain modeling of behavior revealed that Oxtr 1−/− females were less likely than WT\n    females to transition from anogenital investigation to side-by-side contact\n  statistics:\n  - test: two-sided permutation test on F statistic, Sex by Genotype, Sidak-corrected post hoc t\n      tests\n    statistic: F 1,33 = 14.2\n    p: 0.011\n    corrected: Sidak\n  criterion: As the Methods (Markov chains) and makeMarkov.m do. Per vole, the sequence of scored\n    states in the first 30 min with intervention, assay start and point events removed, keeping\n    no interaction, non-AG sniff, AG sniff and side-by-side contact; counts of transitions\n    between successive events with self transitions set to zero, normalized by row to\n    probabilities. For the AG sniff to side-by-side probability, a two-way ANOVA F for sex by\n    genotype compared with 10,000 shuffles of the group labels, then post hoc two-sample t tests\n    (WT female against MU female and the other three pairs of Markov_Analysis_release.mlx), Sidak\n    corrected over the four. Reproduced when the permutation p < 0.05 and the female post hoc\n    comparison has corrected p < 0.05 with MU lower.\n- id: fig1n-p-ag-sniff-female-activity-lower\n  statement: At the onset of AG sniffs of a novel male, Oxtr 1-/- females show lower NAc peak\n    z-scored Delta F/F and AUC than WT females, while males show no genotype difference.\n  source: Figure 1n to 1p; Results, Loss of Oxtr sex-specifically alters NAc neural responses,\n    paragraph 4\n  quote: Oxtr 1−/− females exhibited decreased peak fluorescence and area under the curve (AUC) at\n    the onset of anogenital investigations of males, while males showed no differences in\n    activity in the NAc associated with this behavior\n  statistics:\n  - about: peak z-scored Delta F/F (Fig. 1o)\n    test: LME, Sex by Genotype, Sidak-corrected post hoc LMEs\n    statistic: F 1,901 = 7.14\n    p: 0.0077\n    n: WT female 393, Oxtr 1-/- female 272, WT male 358, Oxtr 1-/- male 435 traces\n  - about: AUC of z-scored Delta F/F (Fig. 1p)\n    test: LME, Sex by Genotype, Sidak-corrected post hoc LMEs\n    statistic: F 1,901 = 7.14\n    p: 0.0077\n  criterion: The neural method on AG sniff onsets in the introduction, both sexes and genotypes\n    pooled for the Box-Cox transform and the LME (sex x genotype + (1|vole)), as figure_1.m does.\n    The legend prints the same F and p for peak and AUC, so one of the two may be a copy; each\n    measure is judged on its own test. Reproduced when, for both peak and AUC, the sex by\n    genotype interaction has p < 0.05, the Sidak-corrected WT female against MU female LME has\n    p < 0.05 with MU lower (by median), and the WT male against MU male LME has p >= 0.05;\n    partially reproduced when this holds for one of the two measures.\n- id: fig1q-s-non-ag-sniff-no-difference\n  statement: NAc activity at the onset of non-AG sniffs during the introduction does not differ\n    by sex and genotype, in peak or AUC.\n  source: Figure 1q to 1s; Results, Loss of Oxtr sex-specifically alters NAc neural responses,\n    paragraph 4\n  quote: In contrast, activity associated with non-anogenital sniffs or social bouts initiated by\n    side-by-side contact did not differ between either male or female WT and Oxtr 1−/− voles\n  statistics:\n  - about: peak\n    test: LME, Sex by Genotype\n    statistic: F 1,1454 = 0.53\n    p: 0.47\n    n: WT female 269, Oxtr 1-/- female 160, WT male 219, Oxtr 1-/- male 257 traces\n  - about: AUC\n    test: LME, Sex by Genotype\n    statistic: F 1,1454 = 1.06\n    p: 0.30\n  criterion: A claim of absence. The neural method on non-AG sniff onsets in the introduction, the\n    paper's LME (sex x genotype + (1|vole)) at alpha 0.05 as figure_1.m does. Reproduced when the\n    sex by genotype interaction has p >= 0.05 for both peak and AUC; not reproduced when either\n    has p < 0.05. The side-by-side initiated bouts (Supplementary Fig. 4q to 4s) are not part of\n    this claim, as their figure is in the missing supplement. Effect sizes are reported.\n- id: survival-auc-predicts-latency-wt-males\n  statement: In a mixed effects survival regression, NAc AUC during a sniff-initiated bout\n    interacts with sex and genotype in predicting the latency to the next bout; higher AUC\n    predicts longer latencies in WT but not Oxtr 1-/- males, and no relationship is found in\n    females.\n  source: Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 5\n  quote: We found a significant sex by genotype by AUC interaction (see Supplementary Data 1\n    \"Statistics\"). Post hoc analyses revealed that increased AUC of NAc calcium activity\n    significantly predicted longer latencies in WT, but not Oxtr 1−/− , males. No relationship\n    between activity and latency to next behavior was identified in females.\n  criterion: As the Methods (Survival regressions) state. Per sniff-initiated bout of the\n    introduction, the Box-Cox transformed AUC (outliers removed as in the neural method) and the\n    latency to the next social bout; a mixed effects Cox regression of latency on sex x genotype\n    x AUC with vole as random effect; when the three-way term has p < 0.05, a model per sex of\n    genotype x AUC, and when that term is significant, a model per genotype of AUC, Sidak\n    corrected. Reproduced when the three-way term has p < 0.05, the WT male AUC term has\n    corrected p < 0.05 with longer latency (hazard ratio below 1) and the MU male term does not.\n    The R code is not released and Supplementary Data 1 is missing, so open are which bouts are\n    \"initiated by sniffing\" (readings (a) AG sniff onsets, the traces of Figure 1n; (b) AG and\n    non-AG sniff onsets) and how latency is measured (readings (i) from bout onset to the next\n    bout onset, the code's NextBehTime; (ii) from bout end to the next bout onset); every\n    combination is run.\n- id: supp5-female-reunion-ag-investigation\n  statement: WT females investigate a partner anogenitally less at reunion (day 4) than at the\n    introduction, while Oxtr 1-/- females show low anogenital investigation regardless of bonding,\n    and the genotypes do not differ after bonding.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    1; Supplementary Fig. 5b, 5c\n  quote: We found that WT females exhibited reduced anogenital investigation of a partner during\n    reunion compared to their first encounter (Supplementary Fig. 5b, c ). Oxtr 1−/− females showed\n    low levels of anogenital investigation regardless of bonding status, and WT and Oxtr 1−/−\n    females did not differ in levels of investigation of a partner following bonding.\n  criterion: Per female, percent of assay time in AG sniffing in the introduction and the reunion.\n    The test is in the missing supplement; the Methods name, for this design, a two-way repeated\n    measures ANOVA (genotype x assay) with Sidak post hoc comparisons (Methods, Behavior data).\n    Reproduced when WT females are lower at reunion than introduction (Sidak p < 0.05), MU females\n    show no such difference, and WT and MU do not differ at reunion; partially reproduced when\n    the WT decrease holds alone.\n- id: supp5d-female-side-by-side-reunion\n  statement: Both WT and Oxtr 1-/- females spend more time in side-by-side contact with the\n    partner at reunion than with the same male at the introduction.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    1; Supplementary Fig. 5d\n  quote: Similarly, both WT and Oxtr 1−/− females spent more time in affiliative side-by-side\n    contact with their familiar partner during reunion compared to the same male during the\n    introduction\n  criterion: Per female, percent of assay time in side-by-side contact in the introduction and\n    reunion; a two-way repeated measures ANOVA (genotype x assay) with Sidak post hoc tests, the\n    Methods' test for this design (the paper's test is in the missing supplement). Reproduced\n    when the reunion is higher in each genotype at Sidak p < 0.05; partially reproduced in one.\n- id: supp5e-g-female-non-ag-activity-reunion\n  statement: In both WT and Oxtr 1-/- females, NAc activity during non-AG sniffs of the partner is\n    higher at reunion than during the introduction.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    1; Supplementary Fig. 5e to 5g\n  quote: Activity in the NAc of both WT and Oxtr 1−/− females was higher during non-anogenital\n    investigations of familiar partners at the time of reunion than of novel partners during\n    introduction\n  criterion: The neural method on non-AG sniff onsets of females in the introduction and reunion,\n    pooled for the transform, LME transformed value ~ genotype x assay + (1|vole), Sidak post hoc\n    LMEs within genotype. Reproduced when, for peak or AUC, reunion exceeds introduction in both\n    genotypes at corrected p < 0.05; partially reproduced in one genotype. Whether the paper's\n    model also held the stranger rejection assay (Supplementary Fig. 5e shows three assays) is\n    open; the readings are the two-assay model and the three-assay model (introduction, reunion,\n    stranger), each run.\n- id: supp5h-q-female-activity-similar-after-bonding\n  statement: After bonding, WT and Oxtr 1-/- females show similar NAc activity with their\n    partners and with stranger males, despite the difference in AG sniff activity at the\n    introduction.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males,\n    paragraphs 1 and 2; Supplementary Fig. 5h to 5q\n  quote: WT and Oxtr 1−/− females exhibited similar patterns of activity in the NAc following\n    bonding ... Both WT and Oxtr 1−/− females did not differ in their neural responses to stranger\n    males after bonding\n  criterion: A claim of absence. The neural method on AG sniff and non-AG sniff onsets of females\n    at reunion and at stranger rejection; per behavior and assay, the Sidak-corrected post hoc\n    LME of WT against MU from the model of supp5e-g-female-non-ag-activity-reunion (both of its\n    readings). Reproduced when no WT against MU comparison at reunion or stranger rejection has\n    corrected p < 0.05; not reproduced when any does.\n- id: supp5c-female-stranger-ag-investigation\n  statement: WT females investigate a novel stranger male anogenitally less after bonding than\n    they did a novel partner at the introduction, while Oxtr 1-/- females show consistently low\n    chemosensory investigation.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    2; Supplementary Fig. 5c\n  quote: WT females exhibited reduced anogenital investigation of a novel male following bonding\n    (stranger), compared to when they were first paired with a novel male\n  criterion: Per female, percent of assay time in AG sniffing in the introduction and the stranger\n    rejection; a two-way repeated measures ANOVA (genotype x assay) with Sidak post hoc tests (the\n    Methods' test; the paper's is in the missing supplement). Reproduced when WT is lower at\n    stranger rejection at Sidak p < 0.05 and MU shows no difference.\n- id: supp6-female-mating-no-genotype-difference\n  statement: Loss of Oxtr does not affect females' mating or social behavior with the partner\n    during the mating assay.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    3; Supplementary Fig. 6a to 6f\n  quote: Loss of Oxtr did not affect females’ mating or social behaviors with the partner\n  criterion: A claim of absence. Per female, percent of the 30 min mating assay in mounting\n    receipt, intromission receipt, non-AG sniff, AG sniff and side-by-side contact, and their\n    counts. The panels and tests are in the missing supplement; the Methods' tests are a t test\n    (Welch when variances differ, Mann-Whitney when not normal after log transform) for\n    continuous measures and a generalized Poisson GLM for counts. Reproduced when no measure\n    differs by genotype at p < 0.05; not reproduced when one does.\n- id: supp6g-l-mounting-activity-decrease\n  statement: During mounting attempts, female NAc activity gradually falls below baseline, more\n    so in attempts that proceed to intromission than in those that do not.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    3; Supplementary Fig. 6g to 6l\n  quote: During mounting attempts, activity within the NAc gradually decreased below baseline, and\n    this decrease was greater during successful mounting attempts in which the male partner was\n    able to proceed to intromission compared to attempts after which intromission did not occur\n  criterion: The neural method on mount onsets of females in the mating assay, split into mounts\n    followed by intromission and those not (the code's saved tables \"Mounts and Trans to Mounts\n    with / without progress to Intromit\"), with the -2 to 5 s window. Reproduced when the mean z\n    trace over 0 to 5 s is below zero for both kinds and lower (AUC from 0 to 5 s, LME on kind +\n    (1|vole)) for mounts that proceed to intromission at p < 0.05. The window over which the\n    paper measured \"gradually decreased\" is in the missing supplement; the readings are 0 to 2 s\n    (the neural method's window) and 0 to 5 s.\n- id: supp6m-x-female-mating-side-by-side-activity\n  statement: During mating, Oxtr 1-/- females show higher NAc activity during side-by-side contact\n    than WT females, with no genotype difference for other social interactions.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    3; Supplementary Fig. 6m to 6x\n  quote: Oxtr 1−/− females showed higher levels of activity during side-by-side contact when\n    compared to WT animals, while no such differences were observed during any other social\n    interactions\n  criterion: The neural method on female onsets of side-by-side contact, non-AG sniff and AG\n    sniff in the mating assay, LME transformed value ~ genotype + (1|vole) per behavior.\n    Reproduced when, for peak or AUC, side-by-side contact is higher in MU at p < 0.05 and the\n    other behaviors show no genotype difference at p < 0.05.\n- id: fig2b-female-partner-preference\n  statement: Six hours after the introduction, females of both genotypes spend significantly more\n    of the PPT in social bouts with the partner than with the stranger.\n  source: Figure 2b; Results, Loss of Oxtr modulates neural and behavioral responses to novel\n    males, paragraph 4\n  quote: All females, regardless of genotype, interacted significantly more with their partner than\n    with the stranger\n  statistics:\n  - test: two-sided 2-way repeated measures ANOVA, main effect of Stimulus animal\n    statistic: F 1, 16 = 109.4\n    p: 0.0001\n    p_relation: \"<\"\n    n: WT 8, Oxtr 1-/- 10 voles\n  criterion: Per female, percent of the 3 h PPT in social bouts with partner and with stranger; a\n    two-way repeated measures ANOVA (genotype x stimulus animal), with the open readings of\n    fig1f-social-time-sex-by-genotype. Reproduced when the stimulus main effect has p < 0.05 with\n    partner higher, and partner exceeds stranger within each genotype by Sidak post hoc test.\n- id: fig2c-female-side-by-side-index-no-difference\n  statement: The side-by-side contact preference index of females does not differ between WT and\n    Oxtr 1-/- females; both prefer side-by-side contact with the partner.\n  source: Figure 2c; Results, Loss of Oxtr modulates neural and behavioral responses to novel\n    males, paragraph 4\n  quote: and displayed a clear preference to engage in affiliative side-by-side contact with their\n    partner\n  statistics:\n  - test: two-sided permutation test on Earth-Movers Distance\n    statistic: EMD = 0.079\n    p: 0.52\n    n: WT 8, Oxtr 1-/- 10 voles\n  expected:\n  - quantity: EMD between WT and Oxtr 1-/- side-by-side preference indices\n    value: 0.079\n    tolerance: 0.0079\n  criterion: Index per female = (partner - stranger) / (partner + stranger) of percent PPT time in\n    side-by-side contact (Methods, Behavior data). A claim of absence for the genotype\n    difference, on the paper's test, the EMD between the genotypes' index distributions against\n    10,000 shuffles of genotype labels, two-sided, alpha 0.05. Reproduced when p >= 0.05 and the\n    median index is above 0 in each genotype; not reproduced when p < 0.05. How the EMD is\n    computed on index values (one-dimensional Wasserstein distance on the raw values, the\n    standard choice) is not stated; the EMD value is reported against 0.079.\n- id: fig2d-e-female-stranger-chamber-entries\n  statement: Oxtr 1-/- females enter the stranger's chamber less often than the partner's, and\n    their chamber entry preference index differs from that of WT females, which enter both\n    chambers equally.\n  source: Figure 2d and 2e; Results, Loss of Oxtr modulates neural and behavioral responses to\n    novel males, paragraph 5; Discussion, paragraph 3\n  quote: Furthermore, Oxtr 1−/− females were less likely to enter the stranger male’s chamber\n  statistics:\n  - about: number of entries, genotype by chamber\n    test: generalized linear model with two-parameter Poisson distribution, Sidak-corrected post\n      hoc GLMs\n    statistic: Z 1,16 = −2.675\n    p: 0.0074\n    n: WT 8, Oxtr 1-/- 10 voles\n  - about: chamber entry preference index\n    test: two-sided permutation test on Earth-Movers Distance\n    statistic: EMD = 0.14\n    p: 0.01\n  criterion: Per female, the counts of entries into the partner and stranger chambers (more than\n    half the body across, Methods). A generalized Poisson GLM of count on genotype x chamber with\n    Sidak post hoc GLMs (Methods, Behavior data); the index of entries and the EMD permutation\n    test as in fig2c-female-side-by-side-index-no-difference. Reproduced when the genotype by\n    chamber term has p < 0.05 with MU entries to the stranger lower than to the partner, and the\n    EMD test has p < 0.05; partially reproduced when one holds. The software and whether the GLM\n    accounts for repeated counts per vole are not stated; the reading is a generalized Poisson\n    GLM without a random effect, as the Methods describe.\n- id: supp7c-female-stranger-side-by-side-avoidance\n  statement: Every WT female had at least two bouts of side-by-side contact with the stranger in\n    the PPT, while Oxtr 1-/- females avoided stranger males.\n  source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph\n    5; Supplementary Fig. 7c\n  quote: In contrast to WT females, all of which showed at least two bouts of side-by-side contact\n    with strangers, Oxtr 1−/− females avoided stranger males\n  criterion: Per female, the number of side-by-side contact bouts with the stranger in the PPT.\n    Reproduced when all 8 WT females have at least 2 and the MU females' counts are lower (the\n    Methods' count test, a generalized Poisson GLM, at p < 0.05).\n- id: fig2f-h-female-stranger-activity-lower\n  statement: In the PPT, Oxtr 1-/- females show lower NAc peak and AUC during social bouts with\n    the stranger than WT females, and lower than during their own bouts with the partner, while\n    partner-related activity is similar between genotypes.\n  source: Figure 2f to 2h; Results, Loss of Oxtr modulates neural and behavioral responses to\n    novel males, paragraphs 4 and 5\n  quote: Both peak and AUC of calcium activity in the NAc during interactions with the stranger male\n    were significantly decreased in Oxtr 1−/− females when compared to WT females, as well as Oxtr\n    1−/− females’ interactions with partners\n  statistics:\n  - about: peak\n    test: LME, Genotype by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 1,2015 = 5.53\n    p: 0.019\n    n: WT partner 539, WT stranger 444, Oxtr 1-/- partner 732, Oxtr 1-/- stranger 304 traces\n  - about: AUC\n    test: LME, Genotype by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 1,2015 = 7.22\n    p: 0.0073\n  criterion: The neural method on PPT social bout onsets of females, the female table transformed\n    and modeled (genotype x stimulus + (1|vole)) as figure_2.m does. Reproduced when, for both\n    peak and AUC, the interaction has p < 0.05, MU stranger is lower than WT stranger and lower\n    than MU partner (Sidak-corrected LMEs, p < 0.05), and WT partner against MU partner has\n    p >= 0.05; partially reproduced when this holds for one measure or when two of the three\n    post hoc results hold for both.\n- id: fig2i-k-partner-chamber-entry-auc\n  statement: Entry into the partner's chamber elicits a greater NAc AUC than entry into the\n    stranger's chamber in females, regardless of genotype.\n  source: Figure 2i to 2k; Results, Loss of Oxtr modulates neural and behavioral responses to\n    novel males, paragraph 5\n  quote: Entry into the partner chamber elicited greater total activity (AUC) than entry into the\n    stranger chamber, regardless of genotype\n  statistics:\n  - about: AUC, main effect of stimulus animal\n    test: LME, main effect of Stimulus animal\n    statistic: F 1,637 = 12.13\n    p: 0.00053\n    n: WT partner 184, WT stranger 182, Oxtr 1-/- partner 160, Oxtr 1-/- stranger 115 traces\n  - about: peak, genotype by stimulus animal\n    test: LME, Genotype by Stimulus animal\n    statistic: F 1,637 = 0.094\n    p: 0.76\n  criterion: The neural method on female PPT chamber entries (center to a side chamber, onset of\n    the chamber, 2 s interval between entries, no removal of traces for earlier events), as\n    figure_2.m does, LME genotype x stimulus + (1|vole). Reproduced when the AUC stimulus main\n    effect has p < 0.05 with partner higher and the genotype by stimulus term of the AUC model has\n    p >= 0.05.\n- id: fig2l-n-mutant-female-stranger-exit-activity\n  statement: Oxtr 1-/- females show greater NAc activity than WT females on leaving the stranger's\n    chamber.\n  source: Figure 2l to 2n (the Results cite Fig. 2j); Results, Loss of Oxtr modulates neural and\n    behavioral responses to novel males, paragraph 5\n  quote: however, Oxtr 1−/− females exhibited greater NAc activity upon leaving the stranger chamber\n    than WT females\n  statistics:\n  - about: peak\n    test: LME, Genotype by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 1,649 = 7.87\n    p: 0.0052\n    n: WT partner 187, WT stranger 195, Oxtr 1-/- partner 150, Oxtr 1-/- stranger 121 traces\n  - about: AUC\n    test: LME, Genotype by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 1,649 = 4.80\n    p: 0.029\n  criterion: The neural method on female PPT chamber exits (side chamber to center, onset of the\n    center), as figure_2.m does, LME genotype x stimulus + (1|vole). Reproduced when, for peak or\n    AUC, the interaction has p < 0.05 and MU stranger exits exceed WT stranger exits by the\n    Sidak-corrected LME at p < 0.05; partially reproduced when only the interactions hold.\n- id: supp8-male-mating-no-difference\n  statement: During mating, WT and Oxtr 1-/- males do not differ in mating or prosocial behavior,\n    related NAc activity, or the relation of neural activity to subsequent behavior.\n  source: Results, Loss of Oxtr disrupts NAc neural signatures of partner preference in male\n    prairie voles, paragraph 1; Supplementary Fig. 8a to 8m\n  quote: During mating, WT and Oxtr 1−/− males did not differ in their mating or prosocial\n    behavior, related NAc activity, or relationship of neural activity to subsequent behavior\n  criterion: A claim of absence. Behavior as in supp6-female-mating-no-genotype-difference for\n    males (mount, intromission, sniffs, side-by-side contact); neural activity with the neural\n    method on male onsets of mount, non-AG sniff, AG sniff and side-by-side contact in the mating\n    assay, LME genotype + (1|vole) per behavior. Reproduced when no behavior measure and no neural\n    peak or AUC differs by genotype at p < 0.05; not reproduced when one does. The survival part\n    is reported only, as its model for mating is in the missing supplement.\n- id: fig3b-male-partner-preference-disrupted\n  statement: In the day-5 PPT, loss of Oxtr disrupts male partner preference, with a genotype by\n    stimulus animal interaction in time spent in social bouts.\n  source: Figure 3b; Results, Loss of Oxtr disrupts NAc neural signatures of partner preference in\n    male prairie voles, paragraph 1\n  quote: In contrast to our observations in females, loss of Oxtr disrupted the display of partner\n    preference in males even after 5 days of cohabitation\n  statistics:\n  - test: two-sided 2-way repeated measures ANOVA, Genotype by Stimulus animal, Sidak-corrected post\n      hoc comparisons\n    statistic: F 1,17 = 4.926\n    p: 0.040\n    n: WT 10, Oxtr 1-/- 9 voles\n  criterion: Per male, percent of the 3 h PPT in social bouts with partner and stranger; a two-way\n    repeated measures ANOVA (genotype x stimulus animal) with Sidak post hoc tests, with the open\n    readings of fig1f-social-time-sex-by-genotype. Reproduced when the interaction has p < 0.05\n    and WT males show partner above stranger by the post hoc test while MU males do not.\n- id: fig3c-male-preference-index-distribution\n  statement: The distributions of the social interaction and side-by-side contact preference\n    indices differ between WT and Oxtr 1-/- males.\n  source: Figure 3c\n  quote: Left, social interaction preference index scores (two-sided permutation test on\n    Earth-Movers Distance [EMD], EMD = 0.64, p = 0.014). Right, side-by-side contact preference\n    index scores (two-sided permutation test on EMD, EMD = 0.068, p = 0.019)\n  statistics:\n  - about: social interaction preference index\n    test: two-sided permutation test on Earth-Movers Distance\n    statistic: EMD = 0.64\n    p: 0.014\n  - about: side-by-side contact preference index\n    test: two-sided permutation test on Earth-Movers Distance\n    statistic: EMD = 0.068\n    p: 0.019\n  criterion: Indices per male as in fig2c-female-side-by-side-index-no-difference, the EMD\n    permutation test of WT against MU (10,000 shuffles). Reproduced when both tests have p < 0.05;\n    partially reproduced when one does. The EMD values are reported against those printed; 0.64\n    and 0.068 differ by a factor of ten for indices on the same scale, so one may be misprinted,\n    and they are not used to judge.\n- id: fig3c-male-preference-subgroups\n  statement: Fifty-six percent of Oxtr 1-/- males prefer side-by-side contact with the partner\n    (index above 0.5) and 33% prefer the stranger (index below -0.5), while all WT males show\n    robust partner preference.\n  source: Figure 3c; Results, Loss of Oxtr disrupts NAc neural signatures of partner preference in\n    male prairie voles, paragraph 1\n  quote: Fifty-six percent of Oxtr 1−/− males preferred to engage in side-by-side contact with the\n    partner (index score >0.5, “partner-preferring”), while 33% spent little time with the partner\n    in favor of the stranger (index score <−0.5, “stranger-preferring,” Fig. 3c ). In contrast,\n    all WT males exhibited robust preference for partners.\n  expected:\n  - quantity: Oxtr 1-/- males with side-by-side preference index above 0.5\n    value: 56\n    tolerance: 5.6\n    unit: percent of 9\n  - quantity: Oxtr 1-/- males with side-by-side preference index below -0.5\n    value: 33\n    tolerance: 3.3\n    unit: percent of 9\n  criterion: Side-by-side preference index per male from the PPT scoring (Methods, Behavior data).\n    With 9 MU males the expected values are 5 and 3 animals. Reproduced when both counts match and\n    every WT male has an index above 0.5. \"Robust\" is read as index above 0.5, the paper's\n    threshold; WT indices are reported.\n- id: supp9c-f-male-chamber-transitions\n  statement: All males, regardless of genotype or preference, show greater NAc activity on\n    entering the partner's chamber than the stranger's, and greater activity on exiting the\n    stranger's chamber than the partner's.\n  source: Results, Loss of Oxtr disrupts NAc neural signatures of partner preference in male\n    prairie voles, paragraph 2; Supplementary Fig. 9c to 9f\n  quote: All males showed increased activity in the NAc upon entering the partner’s chamber versus\n    that of the stranger and, inversely, increased activity when exiting strangers’ versus\n    partners’ chambers\n  criterion: The neural method on male PPT chamber entries and exits, as figure_2.m does for\n    females, with the male groups (WT, PPref, SPref) and the LME group x stimulus + (1|vole).\n    Reproduced when, for peak or AUC, entries have a stimulus effect with partner higher and exits\n    a stimulus effect with stranger higher, each at p < 0.05, with no group by stimulus\n    interaction at p < 0.05. Whether the paper grouped males by genotype or by preference here is\n    in the missing supplement; both groupings are run.\n- id: fig3f-h-partner-activity-greater-wt-ppref\n  statement: In both WT and partner-preferring Oxtr 1-/- males, NAc activity is greater during\n    social bouts with the partner than with the stranger, and partner-preferring Oxtr 1-/- males\n    show higher partner-related activity than WT males.\n  source: Figure 3f to 3h; Results, Loss of Oxtr disrupts NAc neural signatures of partner\n    preference in male prairie voles, paragraph 2\n  quote: In both WT and partner-preferring Oxtr 1−/− males, activity was significantly greater\n    during social interactions with partners compared to social interactions with strangers (Fig.\n    3f–h , Supplementary Figs. 9g–p and 10a ). Moreover, partner-preferring Oxtr 1−/− males showed\n    even higher levels of activity in the NAc during social interactions with partners compared to\n    WT males (Fig. 3h ).\n  statistics:\n  - about: peak\n    test: LME, Group by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 2,3847 = 3.24\n    p: 0.039\n    n: WT partner 932, WT stranger 1193, PPref partner 296, PPref stranger 500, SPref partner 111,\n      SPref stranger 821 traces\n  - about: AUC\n    test: LME, Group by Stimulus animal, Sidak-corrected post hoc LMEs\n    statistic: F 2,3847 = 4.18\n    p: 0.015\n  criterion: The neural method on male PPT social bout onsets, groups WT, PPref and SPref (V3975\n    removed), transformed and modeled (group x stimulus + (1|vole)) as figure_3.m does.\n    Reproduced when the interaction has p < 0.05 for peak or AUC, partner exceeds stranger in WT\n    and in PPref (Sidak-corrected LMEs, p < 0.05, for peak or AUC), and PPref partner exceeds WT\n    partner in AUC at corrected p < 0.05; partially reproduced when the partner over stranger\n    results hold without the PPref over WT result.\n- id: fig3f-h-spref-minimal-difference\n  statement: Stranger-preferring Oxtr 1-/- males show minimal difference in NAc activity between\n    bouts with partner and stranger, and their partner-related activity is lower than that of\n    partner-preferring Oxtr 1-/- males.\n  source: Figure 3f to 3h; Results, Loss of Oxtr disrupts NAc neural signatures of partner\n    preference in male prairie voles, paragraph 3\n  quote: In contrast, stranger-preferring Oxtr 1−/− males showed minimal differences in activity in\n    the NAc when comparing interactions with partners or strangers ... Levels of activity during\n    interactions with partners were lower in stranger-preferring Oxtr 1−/− males when compared to\n    partner-preferring Oxtr 1−/− males\n  depends_on:\n  - fig3f-h-partner-activity-greater-wt-ppref\n  criterion: From the model of fig3f-h-partner-activity-greater-wt-ppref. Reproduced when SPref\n    partner against SPref stranger has Sidak-corrected p >= 0.05 for both peak and AUC, and SPref\n    partner is below PPref partner at corrected p < 0.05 for peak or AUC; partially reproduced\n    when one of the two holds.\n- id: fig3i-spref-smaller-difference-trend\n  statement: Individual stranger-preferring Oxtr 1-/- males tend to have a smaller difference\n    between mean partner- and stranger-related NAc activity than partner-preferring Oxtr 1-/-\n    males (a trend).\n  source: Figure 3i; Results, Loss of Oxtr disrupts NAc neural signatures of partner preference in\n    male prairie voles, paragraph 3\n  quote: Individual stranger-preferring Oxtr 1−/− males tended to have a smaller difference in mean\n    partner- versus mean stranger-related activity in the NAc when compared to partner-preferring\n    Oxtr 1−/− males ( p = 0.064 for peak and p = 0.077 for AUC, Fig. 3i )\n  statistics:\n  - about: peak difference\n    test: two-sided permutation test on F statistic\n    p: 0.064\n    n: WT 10, Oxtr 1-/- PPref 5, Oxtr 1-/- SPref 3 voles\n  - about: AUC difference\n    test: two-sided permutation test on F statistic\n    p: 0.077\n  depends_on:\n  - fig3f-h-partner-activity-greater-wt-ppref\n  criterion: Per male, the mean of Box-Cox transformed partner peak (or AUC) minus the mean for the\n    stranger (Methods, Photometry data), from the traces of fig3f-h-partner-activity-greater-wt-ppref;\n    one-way ANOVA F over WT, PPref and SPref against 10,000 shuffles of group labels. Trends are\n    considered at p < 0.07 (Methods, Statistics). Reproduced when SPref has the smallest mean\n    difference of the three groups and the permutation p < 0.1 for peak or AUC (the paper's\n    values lie between 0.05 and 0.1); not reproduced when SPref is not below PPref.\n- id: fig3j-k-mutant-auc-difference-predicts-interaction\n  statement: In Oxtr 1-/- males, the per-animal partner minus stranger AUC difference correlates\n    positively with time in social interaction with the partner and negatively with time with the\n    stranger; in WT males neither correlation holds.\n  source: Figure 3j and 3k; Results, Loss of Oxtr disrupts NAc neural signatures of partner\n    preference in male prairie voles, paragraph 3\n  quote: For Oxtr 1−/− males, the difference in partner- versus stranger-related activity in the\n    NAc strongly predicted the amount of social interaction displayed towards either female\n  statistics:\n  - about: Oxtr 1-/- males, AUC difference against partner interaction\n    test: Pearson correlation\n    statistic: r = 0.91\n    p: 0.0007\n  - about: Oxtr 1-/- males, AUC difference against stranger interaction\n    test: Pearson correlation\n    statistic: r = −0.96\n    p: 0.0001\n    p_relation: \"<\"\n  - about: WT males, partner\n    test: Pearson correlation\n    statistic: r = 0.19\n    p: 0.61\n  - about: WT males, stranger\n    test: Pearson correlation\n    statistic: r = 0.10\n    p: 0.78\n  expected:\n  - quantity: Oxtr 1-/- r, AUC difference against percent time with partner\n    value: 0.91\n    tolerance: 0.091\n  - quantity: Oxtr 1-/- r, AUC difference against percent time with stranger\n    value: -0.96\n    tolerance: 0.096\n  depends_on:\n  - fig3i-spref-smaller-difference-trend\n  criterion: Per male, the AUC difference of fig3i-spref-smaller-difference-trend against the\n    percent of PPT time in social interaction with partner and with stranger; Pearson correlation\n    per genotype. Whether the MU correlation includes the no-preference male V3975 is open (the r\n    of 0.91 with p = 0.0007 fits n of 8 or 9); readings with and without him are run. Reproduced\n    when, under one reading, both MU r are within tolerance with p < 0.05 and both WT\n    correlations have p >= 0.05.\n- id: supp11-male-chemoinvestigation-trajectories\n  statement: WT and Oxtr 1-/- males do not differ in how chemosensory investigation changes from\n    the introduction to the reunion or stranger rejection; all males increase side-by-side contact\n    with the partner at reunion, and NAc activity during non-AG sniffs of the partner is greater\n    at reunion than at the introduction regardless of genotype.\n  source: Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding,\n    paragraph 1; Supplementary Fig. 11a to 11n\n  quote: found no differences between WT and Oxtr 1−/− males (Supplementary Fig. 11a–d ). All males\n    displayed increased side-by-side contact with the familiar partner upon reunion compared to the\n    naïve partner during the introduction ... Regardless of Oxtr function, activity in the NAc was\n    greater during non-anogenital sniffs of female partners upon reunion compared to the\n    introduction\n  criterion: Behavior as in supp5-female-reunion-ag-investigation and\n    supp5d-female-side-by-side-reunion for males; neural activity as in\n    supp5e-g-female-non-ag-activity-reunion for males. Reproduced when no genotype by assay\n    interaction in AG or non-AG sniffing has p < 0.05, side-by-side contact is higher at reunion\n    in each genotype, and non-AG sniff peak or AUC is higher at reunion in each genotype (Sidak\n    p < 0.05); partially reproduced when two of the three hold.\n- id: fig4b-mutant-males-more-social-at-intro\n  statement: At the introduction, Oxtr 1-/- males engage in more social interaction with the new\n    female than WT males, with no difference between future partner- and stranger-preferring\n    Oxtr 1-/- males.\n  source: Figure 4b; Results, Loss of Oxtr regulates behavioral and neural trajectories of pair\n    bonding, paragraph 2\n  quote: Naïve Oxtr 1−/− males engage in more prosocial interactions when first introduced to a\n    female (Fig. 4b ). We found no difference in the total amount of social behaviors when we\n    compared partner- versus stranger-preferring Oxtr 1−/− males\n  statistics:\n  - about: WT against Oxtr 1-/- males\n    test: two-sided t test\n    statistic: t(15) = 3.62\n    p: 0.0028\n    n: WT 10, Oxtr 1-/- PPref 3, Oxtr 1-/- SPref 3 voles\n  criterion: Per male with both introduction and PPT data, percent of the introduction in social\n    interaction. Reproduced when MU exceeds WT by a two-sided t test at p < 0.05 and PPref against\n    SPref does not differ at p < 0.05 (the paper's test for that is in the missing supplement;\n    the Methods' permutation test on the F statistic over the three groups with Sidak post hoc\n    permutation tests is used). The t test's 15 degrees of freedom imply 17 animals while the\n    legend lists 16 (10 + 3 + 3); the readings are the 16 listed and these plus the no-preference\n    male V3975.\n- id: fig4c-intro-behavior-breakdown\n  statement: During the introduction, stranger-preferring Oxtr 1-/- males tend to spend more of\n    their interaction time in side-by-side contact, while partner-preferring Oxtr 1-/- males spend\n    more in anogenital investigation.\n  source: Figure 4c; Results, Loss of Oxtr regulates behavioral and neural trajectories of pair\n    bonding, paragraph 2\n  quote: Stranger-preferring Oxtr 1−/− males tended to spend more of their interaction time engaged\n    in highly affiliative side-by-side contact compared to partner-preferring Oxtr 1−/− males, who\n    spent more time engaged in anogenital investigation\n  statistics:\n  - test: two-sided 2-way repeated measures ANOVA with Geisser-Greenhouse correction, main effect of\n      Behavior\n    statistic: F 1.167,15.16 = 10.37\n    p: 0.0043\n  criterion: Per male (the 16 of fig4b-mutant-males-more-social-at-intro), percent of contact time\n    in AG sniffing, non-AG sniffing and side-by-side contact; two-way repeated measures ANOVA\n    (group x behavior) with Geisser-Greenhouse correction. Reproduced when the behavior main\n    effect has p < 0.05, SPref has the larger mean side-by-side share and PPref the larger mean AG\n    share. The paper calls the group difference a tendency, so no post hoc threshold is required;\n    the Sidak post hoc results are reported.\n- id: fig4e-intro-behavior-predicts-ppt\n  statement: In Oxtr 1-/- males, the share of introduction contact spent AG sniffing and spent in\n    side-by-side contact each predict the percent of PPT time in side-by-side contact with the\n    partner 5 days later, in opposite directions.\n  source: Figure 4d and 4e; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 2\n  quote: Thus, behavior exhibited by Oxtr 1−/− males during the first 30 min of interaction with a\n    female can predict patterns of partner preference 5 days later\n  statistics:\n  - about: AG sniffing share against PPT partner side-by-side\n    test: linear regression\n    statistic: R 2 = 0.86; F 1,5 = 29.55\n    p: 0.0029\n  - about: side-by-side share against PPT partner side-by-side\n    test: linear regression\n    statistic: R 2 = 0.76; F 1,4 = 12.93\n    p: 0.023\n  expected:\n  - quantity: R2, AG sniffing share against PPT partner side-by-side\n    value: 0.86\n    tolerance: 0.086\n  - quantity: R2, side-by-side share against PPT partner side-by-side\n    value: 0.76\n    tolerance: 0.076\n  criterion: Per Oxtr 1-/- male with both assays, x = percent of introduction contact time in AG\n    sniffing (or side-by-side contact), y = percent of PPT time in side-by-side contact with the\n    partner; ordinary least squares regression. The degrees of freedom imply 7 males for the AG\n    regression and 6 for the side-by-side one; which male is dropped from the second is not\n    stated (possibly a behavioral outlier listed in the missing supplement), so the readings are\n    all MU males with both assays, and each leave-one-out set of 6. Reproduced when, under a\n    reading, AG share has a positive slope and side-by-side share a negative slope, both with\n    p < 0.05 and R2 within tolerance; partially reproduced when the signs and p hold but R2 does\n    not. Sign of the slopes is from the Results (correlated in opposing directions) and the\n    Discussion (more chemoinvestigation with later partner preference).\n- id: fig4f-h-intro-non-ag-no-difference\n  statement: NAc activity at non-AG sniffs during the introduction is similar across WT, future\n    partner-preferring and future stranger-preferring Oxtr 1-/- males.\n  source: Figure 4f to 4h; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 3\n  quote: In contrast, activity in the NAc associated with non-anogenital investigation was similar\n    across all males\n  statistics:\n  - about: peak\n    test: LME\n    statistic: F 2,596 = 1.16\n    p: 0.31\n    n: WT 338, Oxtr 1-/- PPref 138, Oxtr 1-/- SPref 123 traces\n  - about: AUC\n    test: LME\n    statistic: F 2,596 = 1.35\n    p: 0.26\n  criterion: A claim of absence. The neural method on male non-AG sniff onsets in the\n    introduction, the males of figure_4.m (group from the PPT, LME group + (1|vole)), alpha 0.05.\n    Reproduced when the group effect has p >= 0.05 for both peak and AUC; not reproduced when\n    either has p < 0.05.\n- id: fig4i-k-intro-ag-activity-spref-higher\n  statement: During the introduction, NAc activity at AG sniffs is greater in Oxtr 1-/- males that\n    later prefer the stranger than in those that later prefer the partner.\n  source: Figure 4i to 4k; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 3\n  quote: During the earliest interactions with a partner, activity in the NAc associated with\n    anogenital investigation was greater in Oxtr 1−/− males that went on to prefer strangers\n    compared to those that went on to prefer partners\n  statistics:\n  - about: AUC\n    test: LME, Sidak-corrected post hoc LMEs\n    statistic: F 2,355 = 3.40\n    p: 0.035\n    n: WT 187, Oxtr 1-/- PPref 129, Oxtr 1-/- SPref 42 traces\n  - about: peak\n    test: LME\n    statistic: F 2,355 = 2.03\n    p: 0.13\n  criterion: The neural method on male AG sniff onsets in the introduction, as figure_4.m does\n    (group + (1|vole)). Reproduced when the AUC group effect has p < 0.05 and SPref exceeds PPref\n    by the Sidak-corrected LME at p < 0.05; partially reproduced when the AUC group effect holds\n    with SPref highest but the post hoc does not.\n- id: fig4l-m-intro-ag-activity-predicts-ppt-huddling\n  statement: In Oxtr 1-/- males but not WT males, mean NAc AUC at AG sniffs during the\n    introduction predicts side-by-side contact with the partner and with the stranger in the PPT 5\n    days later.\n  source: Figure 4l and 4m; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 3\n  quote: the mean neural activity following an anogenital sniff during initial interactions with a\n    female strongly correlated with affiliative side-by-side behavior displayed towards partners\n    and strangers 5 days later in individual Oxtr 1−/− , but not WT, males\n  statistics:\n  - about: Oxtr 1-/- partner\n    test: linear regression\n    statistic: R 2 = 0.95; F 1,4 = 83.04\n    p: 0.0008\n  - about: Oxtr 1-/- stranger\n    test: linear regression\n    statistic: R 2 = 0.72; F 1,4 = 10.07\n    p: 0.034\n  - about: WT partner\n    test: linear regression\n    statistic: R 2 = 0.074; F 1,8 = 0.64\n    p: 0.45\n  - about: WT stranger\n    test: linear regression\n    statistic: R 2 = 0.16; F 1,8 = 1.49\n    p: 0.26\n  expected:\n  - quantity: Oxtr 1-/- R2, AG sniff AUC against PPT partner side-by-side\n    value: 0.95\n    tolerance: 0.095\n  - quantity: Oxtr 1-/- R2, AG sniff AUC against PPT stranger side-by-side\n    value: 0.72\n    tolerance: 0.072\n  depends_on:\n  - fig4i-k-intro-ag-activity-spref-higher\n  criterion: Per male, the mean Box-Cox transformed AUC of the traces of\n    fig4i-k-intro-ag-activity-spref-higher (Methods, Photometry data) against percent PPT time in\n    side-by-side contact with partner and with stranger; OLS per genotype (6 MU, 10 WT). Reproduced\n    when both MU regressions have p < 0.05 with R2 within tolerance, partner slope negative and\n    stranger slope positive (Results, paragraph 4 of this section), and both WT regressions have\n    p >= 0.05; partially reproduced when the MU p and signs hold but an R2 does not.\n- id: fig4n-o-intro-activity-predicts-ppt-activity\n  statement: In Oxtr 1-/- males, NAc activity at AG sniffs during the introduction is strongly\n    inversely related to partner-related activity in the PPT 5 days later, with no such relation\n    in WT males.\n  source: Figure 4n and 4o; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 3\n  quote: Neural activity in the NAc of Oxtr 1−/− males was strongly inversely correlated between\n    early and late interactions with the same female ... We observed no correlation between early\n    and future partner-related activity in WT males\n  statistics:\n  - about: Oxtr 1-/- partner\n    test: linear regression\n    statistic: R 2 = 0.88; F 1,4 = 28.39\n    p: 0.006\n  - about: Oxtr 1-/- stranger\n    test: linear regression\n    statistic: R 2 = 0.09; F 1,4 = 0.40\n    p: 0.56\n  - about: WT partner\n    test: linear regression\n    statistic: R 2 = 0.32; F 1,8 = 3.73\n    p: 0.090\n  - about: WT stranger\n    test: linear regression\n    statistic: R 2 = 0.040; F 1,8 = 0.33\n    p: 0.58\n  expected:\n  - quantity: Oxtr 1-/- R2, introduction AG sniff AUC against PPT partner bout AUC\n    value: 0.88\n    tolerance: 0.088\n  depends_on:\n  - fig4i-k-intro-ag-activity-spref-higher\n  - fig3f-h-partner-activity-greater-wt-ppref\n  criterion: Per male, x as in fig4l-m-intro-ag-activity-predicts-ppt-huddling, y = mean Box-Cox\n    transformed AUC of PPT social bouts with the partner (and with the stranger) from\n    fig3f-h-partner-activity-greater-wt-ppref; OLS per genotype. Reproduced when the MU partner\n    regression has a negative slope, p < 0.05 and R2 within tolerance, and the WT partner\n    regression has p >= 0.05; partially reproduced when the MU sign and p hold without R2.\n- id: side-by-side-preceded-by-sniffs\n  statement: Most (73.8%) side-by-side contact events during the introductions are preceded by\n    sniff investigations.\n  source: Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding,\n    paragraph 4\n  quote: The majority (73.8%) of side-by-side events during introductions were preceded by sniff\n    investigations.\n  expected:\n    quantity: percent of side-by-side events preceded by a sniff\n    value: 73.8\n    tolerance: 7.38\n    unit: percent\n  criterion: Over the introductions, each side-by-side contact onset counted as preceded by a sniff\n    when the state event before it is a non-AG or AG sniff (the \"Investigate or Sniff\" to\n    \"Huddle\" transition of figure_4.m). Open are which introductions are pooled and what counts\n    as preceding. Readings (a) all introductions of both sexes; (b) male introductions only (the\n    paragraph is about males); (c) the males of Figure 4. Preceding is read (i) as the directly\n    preceding state event, and (ii) as within the same social bout (no gap of 2 s or more).\n    Reproduced when any reading is within tolerance.\n- id: fig4p-q-spref-more-side-by-side-at-intro\n  statement: Future stranger-preferring Oxtr 1-/- males spend more time in side-by-side contact,\n    in longer bouts, with the partner during the introduction than WT and partner-preferring\n    Oxtr 1-/- males.\n  source: Figure 4p and 4q; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 4\n  quote: We observed that stranger-preferring Oxtr 1−/− males spent significantly more time in\n    side-by-side contact and in longer bouts of this contact with partner females during initial\n    interactions than both WT males and partner-preferring Oxtr 1−/− males\n  statistics:\n  - about: percent of introduction time in side-by-side contact\n    test: two-sided permutation test on F statistic, Sidak-corrected post hoc permutation tests on t\n      statistic\n    p: 0.0062\n    n: WT 10, Oxtr 1-/- PPref 3, Oxtr 1-/- SPref 3 voles\n  - about: number of side-by-side contact events\n    test: GLM with 2-parameter Poisson distribution, Sidak-corrected post hoc GLMs\n    statistic: F 2,13 = 6.99\n    p: 0.030\n  criterion: Per male of Figure 4b, percent of the introduction in side-by-side contact; one-way\n    ANOVA F against 10,000 shuffles of the three group labels, then permutation t tests with\n    Sidak correction (Methods, Behavior data). Reproduced when the permutation p < 0.05 and SPref\n    exceeds both WT and PPref at corrected p < 0.05; partially reproduced when the omnibus holds\n    with SPref highest. Bout length (Fig. 4q, the per-animal 95th percentile of bout durations) is\n    reported, as the paper gives no test for it in the legend.\n- id: fig4r-t-transition-activity-spref-higher\n  statement: At the transition from sniffing to side-by-side contact during the introduction,\n    future stranger-preferring Oxtr 1-/- males show higher peak NAc activity.\n  source: Figure 4r to 4t; Results, Loss of Oxtr regulates behavioral and neural trajectories of\n    pair bonding, paragraph 4\n  quote: the transition from such sniffs to side-by-side contact during initial interactions was\n    associated with higher peak activity in the NAc in future stranger-preferring Oxtr 1−/− males\n  statistics:\n  - about: peak\n    test: LME, Sidak-corrected post hoc LMEs\n    statistic: F 2,274 = 4.34\n    p: 0.014\n    n: WT 97, Oxtr 1-/- PPref 98, Oxtr 1-/- SPref 82 traces\n  - about: AUC\n    test: LME, Sidak-corrected post hoc LMEs\n    statistic: F 2,274 = 3.15\n    p: 0.045\n  criterion: The neural method on the onsets of non-AG or AG sniffs directly followed by\n    side-by-side contact in male introductions, without the 2 s interval filter (as the legend\n    and figure_4.m say), the males of Figure 4, LME group + (1|vole). Reproduced when the peak\n    group effect has p < 0.05 and SPref exceeds at least one other group by the Sidak-corrected\n    LME at p < 0.05 with SPref the highest median; partially reproduced when the group effect\n    holds alone.\n- id: supp11y-bb-transition-activity-predicts-preference\n  statement: In Oxtr 1-/- males but not WT males, mean NAc responses at sniff to side-by-side\n    transitions during the introduction correlate with partner or stranger preference 5 days\n    later.\n  source: Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding,\n    paragraph 4; Supplementary Fig. 11y to 11bb\n  quote: Similarly, mean NAc neural responses at the onset of such transitions were strongly\n    correlated with patterns of preference for partners or strangers 5 days later in Oxtr 1−/− ,\n    but not WT, males\n  depends_on:\n  - fig4r-t-transition-activity-spref-higher\n  criterion: As in fig4l-m-intro-ag-activity-predicts-ppt-huddling, with the per-animal means of\n    the transition traces of fig4r-t-transition-activity-spref-higher (peak and AUC). Reproduced\n    when, for peak or AUC, at least one MU regression on PPT side-by-side contact (partner or\n    stranger) has p < 0.05 and no WT regression does.\n- id: supp12a-e-rest-activity-decrease\n  statement: NAc activity decreases below baseline during prolonged periods of quiet rest.\n  source: Methods, Photometry Analysis, paragraph 3; Supplementary Fig. 12a to 12e\n  quote: we observed that NAc activity decreased below baseline during prolonged periods of quiet\n    restfulness\n  criterion: As the Methods (Photometry data, paragraph 3) describe. Per rest onset, median raw\n    Delta F/F from -30 to 0 s and from 0 to 30 s; Box-Cox transformed; LME with time (pre against\n    post) and random effects of vole and trace; the per-animal mean change (post - pre) tested\n    against 0 by a two-tailed one-sample t test. Reproduced when post is lower in the LME at\n    p < 0.05 and the mean change is negative with p < 0.05. How a rest period is scored is in the\n    missing supplement; the reading is the onset of the scored \"No interaction\" states lasting at\n    least 30 s, the only scored state that can stand for rest, and the claim is blocked if the\n    dataset marks rest otherwise.\n- id: supp12f-m-assay-start-increase\n  statement: Across assays, NAc calcium signal rises around the introduction of the stimulus animal\n    or removal of barriers and decays to pre-assay levels within roughly 100 s.\n  source: Methods, Photometry Analysis, paragraph 3; Supplementary Fig. 12f, 12g\n  quote: across all assays, we observed a notable increase in calcium signal that often preceded the\n    introduction of the stimulus animal or removal of barriers ... This signal decayed to pre-assay\n    levels within roughly 100 s\n  expected:\n    quantity: time for the assay-start signal to return to pre-assay level\n    value: 100\n    tolerance: 10\n    unit: s\n  criterion: As the Methods (Photometry data, paragraph 3) describe. Per animal and assay, raw\n    Delta F/F from -10 to 180 s around assay start; at each time point Box-Cox transform the\n    values together with the pre-assay constant (the mean from -10 to 0 s, 0.0237 in the paper),\n    LME with vole as random effect against the constant, Benjamini-Yekutieli corrected.\n    Reproduced when the signal is significantly above the constant after assay start and the\n    last significant time point is within 100 +/- 10 s.\n- id: supp12o-r-tdtomato-no-motion-artifact\n  statement: The tdTomato control signal, extracted and z-scored as the GCaMP signal, shows little\n    change at the onset of sniffs or attacks, so the GCaMP responses are not motion artifacts.\n  source: Methods, Photometry Analysis, paragraph 4; Supplementary Fig. 12o to 12r\n  quote: This demonstrated there was little effect of motion at the onset of behaviors such as\n    sniffs or even behaviors that entail a great deal of movement, such as attacks\n  criterion: The neural method applied to the tdTomato channel (theseTransRedZd in makeLfData.m)\n    at AG sniff, non-AG sniff and strike onsets of the introduction. \"Little effect\" is not given\n    a number in the text read; the reading fixed here is that the mean z-scored tdTomato peak from\n    0 to 2 s is less than half the GCaMP peak for each behavior. Reproduced when that holds for\n    all three; partially reproduced for one or two. This threshold is a reading, not the paper's,\n    and the outcome rests on it.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/long-2026.yaml paper/10.1038-s41467-026-76876-8.txt; grep -n ": .*: " claims/long-2026.yaml | grep -v "^[0-9]*:#" | head; grep -n "—\|rather" claims/long-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^ \{4,\}[^-#].*: " claims/long-2026.yaml | grep -v "^\S*\s*[a-z_]*: " | head; python3 -c "
import yaml;d=yaml.safe_load(open('claims/long-2026.yaml'));c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"
```

```
48 48 27 48 8
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/long-2026.yaml",
 "old_string": "Open, as Supplementary File 1 is missing - which\n    animals",
 "new_string": "Supplementary File 1 is missing, so two details are open,\n    which animals"
}
```

```
The file claims/long-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/long-2026.yaml paper/10.1038-s41467-026-76876-8.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/long-2026.yaml`. The quote checker passes: 48 claims, 48 quotes, 52 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (Nat Commun, Europe PMC PMC13661945, JATS flattened to text): main text, Table 1, the legends of Figs 1 to 5, Methods, and data and code availability. There was no PDF. Several files are not under `paper/`:
- the Supplementary Information (Supp. Figs 1 to 12);
- Supplementary Data 1 / Supplementary File 1, which hold the detailed statistics, the behavioral outliers and the transform used for each data set;
- the behavior workbook `Long_NatComms_BehaviorData.xlsx`;
- the Source Data.

I went ahead because Figs 1 to 4, the main findings, are complete in the main text and legends.

**Code read.** github.com/manolilab/Long_et_al_NatComms2026 at commit b011f342 (2026-07-28). It has the MATLAB preprocessing, the neural scripts for Figs 1 to 4, the LME, Box-Cox and outlier functions, the Markov code, and BORIS scoring files for every assay. Several details the Methods leave open come from it:
- the modulation frequencies;
- AUC as `trapz` over samples at 95.37 Hz;
- the Box-Cox pooling table;
- the animals excluded from each figure;
- which voles are stranger-preferring (V5161, V5168, V5457) and the no-preference male (V3975).

The repository has no code for the behavioral statistics (Prism), the EMD or Poisson GLM tests, the per-animal regressions, or the R survival models.

**Claims.** 48 in total:
- 1 is a link claim (group sizes and Fig 1n trace counts);
- all 48 have quotes, none are inferred;
- 27 have statistics and 8 have expected values;
- all 48 have criteria.

**Details left open, with the readings named in each criterion:**
- **Behavioral outliers and transforms** (Supplementary File 1 missing): raw percentages or their log transform, each after the 3-MAD exclusion.
- **Figs 1o and 1p print the same F and p:** peak and AUC are each judged on their own test.
- **Survival regression:** a "sniff bout" is either an AG sniff onset or any sniff onset; latency runs either from onset to next onset or from end to next onset. Every combination is run.
- **Supp. Fig 5e reunion model:** a two-assay model or a three-assay model (adding stranger rejection).
- **Supp. 9c-f male grouping:** by genotype or by preference group.
- **Fig 3j-k:** with or without the no-preference male V3975.
- **Fig 4b:** t(15) implies 17 animals but the legend lists 16; both sets are run.
- **Fig 4e:** the degrees of freedom imply 7 and 6 animals; all mutant males, or each leave-one-out set of 6.
- **73.8% of side-by-side events preceded by sniffs:** pooled over all introductions, male only, or the Fig 4 males; and "preceded" as the directly preceding event or as within the same bout.
- **Supp. 6g-l mounting window:** 0 to 2 s or 0 to 5 s.
- **Supp. 12a-e rest periods:** read as scored "No interaction" lasting at least 30 s.
- **Supp. 12o-r "little effect" of motion:** a threshold I fixed myself (tdTomato peak below half the GCaMP peak). The paper gives no number, so that outcome rests on this choice.
- **Possible misprints:** the Fig 3c EMD values (0.64 against 0.068) are recorded but not used to judge.

**What claims lacked because of the missing supplement.** Fifteen claims stand on a Supplementary Figure: female reunion and mating, male mating, chamber transitions, trajectories, the transition correlations, and the Supp. 12 controls. They have Results quotes but no statistics, and their criteria use the test the Methods name for that kind of design. Behavioral outlier identities and transforms are also missing. The Results cite Fig 2j for chamber exits, but the legend puts exits in panels l to n; the claim notes this.

## End of run

35 turns, 6 minutes, $3.00 at API prices, result: success.
