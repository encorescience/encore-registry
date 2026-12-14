# rauscher-2026 · claims · run 48349072602

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; wc -c paper/*; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02239-7.txt",
 "offset": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -l paper/*.txt; grep -n "^## " paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02239-7.txt",
 "offset": 40,
 "limit": 170
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02239-7.txt",
 "offset": 210,
 "limit": 275
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02239-7.txt",
 "offset": 484,
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods, Extended Data legends and supplement are all present. Next I'll read the linked code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/NIL-NeuroScience/Neuromodulation && cd Neuromodulation && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
d7e38e8336433545442f68ce943c1d6b683c63aa Fri Feb 6 10:16:03 2026 -0500
./colors/c_pupil.m
./colors/c_ACh.m
./colors/cmpbwr.m
./colors/cmpbbr.m
./colors/cmp/cmpInf.mat
./colors/cmp/cmpVir.mat
./colors/cmp/cmpwinf.mat
./colors/cmp/cmpBWR.mat
./colors/cmp/cmpwvir.mat
./colors/cmp/cmpBBR.mat
./colors/cmpinf.m
./colors/c_Orange.m
./colors/c_HbT.m
./colors/c_matBlue.m
./colors/c_GRAB.m
./colors/c_Ca.m
./colors/c_Yellow.m
./colors/c_darkCyan.m
./colors/cmpvir.m
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && cat README.md docs/Data.md MAIN.m | head -400
```

```
[Home](README.md) | [Data Download](docs/Data.md)

# Neuromodulation

author - Bradley Rauscher ([removed: an e-mail address])

This repository contains code to analyze widefield cortical imaging data. 
Types of analysis include estimation of convolution kernels, regression, 
and functional connectivity analysis. Published datasets can be found at 
[https://dandiarchive.org/dandiset/001543
](https://dandiarchive.org/dandiset/001543). The supporting function 
f_extractNWB.m can be used to load and extract variables from .nwb files.

<div align="center">
<img src="docs/images/Ca_HbT.gif" width="400"/>
</div>

Used in:
[Rauscher et al. 2024. "Neurovascular Impulse Response Function (IRF) 
during spontaneous activity differentially reflects intrinsic 
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && sed -n 400,800p MAIN.m; cat signal_processing/f_bpf.m Figures/plot_types/f_kstest.m Figures/plot_types/f_SRtest.m Figures/plot_types/f_lme.m connectivity/f_funConGram.m
```

```
ds = 32, ...
            method = 'direct', ...
            maxThreads = numThreads);
        
        % estimate double IRF model - varying weights
        [unfiltered.IRFx2.perf, unfiltered.IRFx2.IRF, ...
            unfiltered.IRFx2.params] = f_2alphaDeconvolve(HbT, rfp_HD, ...
            globalNE .* ones(size(rfp_HD, [1, 2])), win * fs, ...
            brain_mask, ...
            ds = ds, ...
            method = 'direct', ...
            maxThreads = numThreads);
        unfiltered.IRFx2.params.A = unfiltered.IRFx2.params.A * ...
            sum(unfiltered.IRFx2.IRF(:, 1));
        unfiltered.IRFx2.params.B = unfiltered.IRFx2.params.B * ...
            sum(unfiltered.IRFx2.IRF(:, 2));
    end
    
    %% shuffled NE
    
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && cat IRF_modeling/f_1xIRF.m IRF_modeling/f_LR_varWeights.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%                               f_1xIRF
% author - Brad Rauscher (created 2024)
% 
% Performs deconvolution of HbT by applying a single double alpha function 
% convolution kernel to Ca.
% 
% INPUTS: f_1xIRF(HbT, Ca, win, brain_mask, _)
%   HbT: HbT video
%   Ca: Ca video
%   win: window to use for IRF kernel (frames) [t1 t2]
%   brain_mask: mask of brain exposure (2D NaN image). Leave empty if no
%       mask is needed
% 
% OPTIONAL INPUTS:
%   ds: downsampling kernel (int; default 1)
%   maxThreads: maximum number of cores to use (default 4)
%   initialParams: initial timing parameters to use (default defined 
%       below)
%   corrWin: window for performance over time [t1 t2]. Leave empty to not
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && cat Figures/MAIN_plotFigures.m | head -150; wc -l Figures/*.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%                             MAIN_plotFigures
% author - Brad Rauscher (created 2024)
% 
% Plots figures for data generated from main.m
% 
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% setup paths
parentDir = f_path();
addPaths(parentDir);

dataPath = fullfile(parentDir, 'analysis');
savePath = fullfile(parentDir, 'results');

% load and organize data
[log, order, settings, Fig1, Fig2, Fig3, Behavior, Hb_model, ...
    unfiltered, shuffled, NE_reg, spectra, FC_fr, GRAB_FC] = ...
    f_organizeData(dataPath);

[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && cat Figures/plotFig1.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%                               plotFig1
% author - Brad Rauscher (created 2024)
% 
% Plots figure panels for Figure 1. Must run MAIN_plotFigures.m first.
% 
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

close all

% calculate subject averages
tmp_data = struct;
tmp_data.inv_perf = f_regImages(Fig1.inv_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.SSp_perf = f_regImages(Fig1.SSp_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.var_perf = f_regImages(Fig1.var_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.inv_IRF = cat(2, Fig1.inv_IRF{:});
tmp_data.SSp_IRF = cat(2, Fig1.SSp_IRF{:});
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && grep -v "^\s*$" Figures/plotFig2.m | grep -v -E "^\s*(color|xlim|ylim|clim|cmp|colorbar|exportgraphics|Resolution|BackgroundColor|saveas)"
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%                               plotFig2
% author - Brad Rauscher (created 2024)
% 
% Plots figure panels for Figure 2. Must run MAIN_plotFigures.m first.
% 
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
close all
% calculate subject averages
NE_order = order(NE_Idx);
tmp_data = struct;
tmp_data.s_LR_perf = f_regImages(shuffled.LR_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.s_IRFx2_perf = f_regImages(shuffled.IRFx2_perf, ...
    refParcellation, settings.allen_masks, 0) .* BM;
tmp_data.g_LR_perf = f_regImages(Fig2.LR_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.g_IRFx2_perf = f_regImages(Fig2.IRFx2_perf, refParcellation, ...
    settings.allen_masks, 0) .* BM;
tmp_data.LR_A = f_regImages(Fig2.LR_A, refParcellation, ...
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && sed -n 1,140p IRF_modeling/f_2alphaDeconvolve.m | grep -v "^%" ; grep -n "fmincon\|lb\|win(1)\|win(2)" IRF_modeling/f_2alphaDeconvolve.m IRF_modeling/f_1xIRF_varWeights.m | head -40; cat IRF_modeling/f_HemCorrGram.m | grep -v "^%"
```

```
function [r, IRF, outParams, conv_Ca, conv_NE] = ...
    f_2alphaDeconvolve(HbT, Ca, NE, win, brain_mask, varargin)

p = inputParser;
addParameter(p, 'ds', 1);
addParameter(p, 'corrWin', []);
addParameter(p, 'maxThreads', 4);
addParameter(p, 'initialParam', 10 * [0.1, -1, 0.5, 0.53]);
addParameter(p, 'method', 'fft');

parse(p,varargin{:});

maxNumCompThreads(p.Results.maxThreads);

if isempty(brain_mask)
    brain_mask = ones(size(Ca, [1, 2]));
end

if ~ismember(p.Results.method,{'fft', 'direct'})
    error("'method' value must be 'direct' or 'fft'.");
[... 131 more lines not kept]
```

**Agent**

Code read so far: MAIN.m fits the models per run; the plotting scripts average across runs, then subjects, over the standard FOV mask (`plotBM`). Now Fig. 3 and the Extended Data scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && grep -v "^\s*$" Figures/plotFig3.m | grep -v -E "^\s*(color|xlim|ylim|clim|cmp|colorbar|exportgraphics|Resolution|BackgroundColor|saveas|plot\(|nexttile|axis|hold)" | head -300
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%                               plotFig3
% author - Brad Rauscher (created 2024)
% 
% Plots figure panels for Figure 3. Must run MAIN_plotFigures.m first.
% 
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
close all
% calculate subject averages
NE_order = order(NE_Idx);
subAvg.Fig3.lowNE_FC_Ca = NaN(12, 12, M_NE);
subAvg.Fig3.lowNE_FC_HbT = NaN(12, 12, M_NE);
subAvg.Fig3.highNE_FC_Ca = NaN(12, 12, M_NE);
subAvg.Fig3.highNE_FC_HbT = NaN(12, 12, M_NE);
subAvg.Fig3.FC_Ca_HbT_vs_GRAB = NaN(M_NE, 1);
subAvg.Fig3.FC_Ca_vs_GRAB = NaN(12, 12, M_NE);
subAvg.Fig3.FC_HbT_vs_GRAB = NaN(12, 12, M_NE);
for i = 1 : M_NE
    subAvg.Fig3.lowNE_FC_Ca(:, :, i) = mean(cat(3, ...
        Fig3.lowNE_Ca{NE_order(i).Runs}), 3, 'omitnan');
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && grep -n -E "^%%|barData|f_kstest|f_SRtest|f_lme|mean\(|Idx|corr" Figures/plotFigE2.m | head -120
```

```
1:%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
8:%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
13:NE_order = order(NE_Idx);
57:        mean(cat(2, Behavior.XC.gfp_HD_HbT{order(i).Runs}), 2);
59:        mean(cat(2, Behavior.XC.rfp_HD_HbT{order(i).Runs}), 2);
61:        mean(cat(2, Behavior.XC.rfp_HD_gfp_HD{order(i).Runs}), 2);
62:    subAvg.FigE2.R_rfp_HD_gfp_HD(:, :, i) = mean( ...
64:    subAvg.FigE2.R_behavior(:, :, i) = mean( ...
66:    subAvg.FigE2.SPG_rfp_HD(:, i) = mean( ...
68:    subAvg.FigE2.SPG_gfp_HD(:, i) = mean( ...
70:    subAvg.FigE2.SPG_HbT(:, i) = mean( ...
72:    subAvg.FigE2.COH_rfp_HD_gfp_HD(:, i) = mean( ...
74:    subAvg.FigE2.COH_rfp_HD_HbT(:, i) = mean( ...
76:    subAvg.FigE2.COH_gfp_HD_HbT(:, i) = mean( ...
78:    subAvg.FigE2.PHI_rfp_HD_gfp_HD(:, i) = mean( ...
80:    subAvg.FigE2.PHI_rfp_HD_HbT(:, i) = mean( ...
82:    subAvg.FigE2.PHI_gfp_HD_HbT(:, i) = mean( ...
84:    subAvg.FigE2.NE_IRF_perf(:, :, i) = mean( ...
86:    subAvg.FigE2.GRAB_conn(:, :, i) = mean( ...
89:        subAvg.FigE2.NE_IRF(:, i) = mean( ...
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && sed -n 290,395p MAIN.m; sed -n 40,98p Figures/plotFigE2.m; sed -n 240,260p Figures/plotFigE2.m
```

```
f_hemCoherence(gfp_HD, HbT, fs, comb_mask, Behavior.tapers);
    [Behavior.COH.gfp_HbT, Behavior.PHI.gfp_HbT] = f_hemCoherence( ...
        gfp, HbT, fs, comb_mask, Behavior.tapers);
    [Behavior.COH.rfp_HD_gfp_HD, Behavior.PHI.rfp_HD_gfp_HD] = ...
        f_hemCoherence(rfp_HD, gfp_HD, fs, comb_mask, Behavior.tapers);
    
    % xcorr
    [Behavior.XC.rfp_HD_HbT, Behavior.XC.lag] = f_hemLag(rfp_HD, ...
        HbT_low, fs * 10, comb_mask);
    [Behavior.XC.gfp_HD_HbT] = f_hemLag( ...
        gfp_HD, HbT_low, fs * 10, comb_mask);
    [Behavior.XC.gfp_HbT] = f_hemLag( ...
        gfp, HbT_low, fs * 10, comb_mask);
    [Behavior.XC.rfp_HD_gfp_HD] = f_hemLag( ...
        rfp_HD, gfp_HD, fs * 10, comb_mask);
    
    % correlation
    Behavior.R.rfp_HD_low_gfp_HD_low = f_corr( ...
        f_bpf(rfp_HD, [0, 0.5], fs, 3), f_bpf(gfp_HD, [0, 0.5], fs, 3), 3);
    Behavior.R.rfp_HD_low_HbT_low = f_corr( ...
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && grep -n -E "^%%|barData|f_kstest|f_SRtest|f_lme|Runs|PPA|pre|post|load|region|mean\(" Figures/plotFigE6.m | head -80; echo ----; grep -n -E "^%%|barData|f_lme|f_corr|mean\(" Figures/plotFigE9.m | head -40
```

```
1:%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
8:%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
12:% load data
16:load(filePath);
18:load(fullfile(parentDir, 'Figures/plot_types/refAllen.mat'));
95:                        mean(runData.IRFx1.var.IRF .* ...
132:    subAvg.FigE6.IRFx1.perf(:, :, idx) = mean( ...
134:    subAvg.FigE6.IRFx1_var.perf(:, :, idx) = mean( ...
138:    subAvg.FigE6.IRFx1.IRF(:, idx) = mean(comb.IRFx1.IRF(:, tIdx), 2);
139:    subAvg.FigE6.IRFx1_var.IRF(:, :, idx) = mean( ...
142:    subAvg.FigE6.SPC.HbT(:, idx) = mean(comb.SPC.HbT(:, tIdx), 2);
143:    subAvg.FigE6.COH.Ca_HbT(:, idx) = mean(comb.COH.Ca_HbT(:, tIdx), 2);
144:    subAvg.FigE6.COH.Ca_HbT_allen(:, :, idx) = mean( ...
146:    subAvg.FigE6.XC.Ca_HbT(:, idx) = mean(comb.XC.Ca_HbT(:, tIdx), 2);
149:subAvg.post = subAvg.FigE6;
156:    subAvg.FigE6.IRFx1.perf(:, :, idx) = mean( ...
158:    subAvg.FigE6.IRFx1_var.perf(:, :, idx) = mean( ...
162:    subAvg.FigE6.IRFx1.IRF(:, idx) = mean(comb.IRFx1.IRF(:, tIdx), 2);
163:    subAvg.FigE6.IRFx1_var.IRF(:, :, idx) = mean( ...
166:    subAvg.FigE6.SPC.HbT(:, idx) = mean(comb.SPC.HbT(:, tIdx), 2);
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && sed -n 10,60p Figures/plotFigE6.m; sed -n 527,594p Figures/plotFigE6.m
```

```
close all

% load data
parentDir = f_path();
filePath = fullfile(parentDir, ...
    'Figures/results/Blocker/blocker_metadata.mat');
load(filePath);

load(fullfile(parentDir, 'Figures/plot_types/refAllen.mat'));
savePath = fullfile(parentDir, 'results');

fig_savePath = fullfile(savePath, 'ExtDataFig6');
[~, ~, ~] = mkdir(fig_savePath);

% order metadata
[E6_sessions, E6_ImagingOrder, E6_log] = f_orderMeta(metadata);

% create placeholder matrices

n_fr = numel(metadata.Thy1_302.d24_11_18.Run01.fr);
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/zynudheen-2026.yaml; grep -l "Provenance\|written by an agent" claims/*.yaml | head -3; sed -n 1,80p tools/claims_check.py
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
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; sed -n 60,200p claims/zynudheen-2026.yaml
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
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/rauscher-2026.yaml 2>/dev/null; grep -n "rauscher" papers/keys.yaml; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:3000])"
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-026-02239-7
title: The neurovascular impulse response function differentially reflects intrinsic neuromodulation across
  cortical regions
datasets:
- archive: dandi
  id: '001543'
  relation: primary
207:  10.1038/s41593-026-02239-7: rauscher-2026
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
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -i -B1 -A1 "tolerance.*SEM\|SEM.*tolerance\|the stated SEM\|± *SEM" claims/*.yaml | head -30
```

```
unit: ms
  criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
    the same side in one fly, from fig5-turning-components-r), the cross-correlation
--
  source: Supplementary Table 5
  inferred: Numbers from Supplementary Table 5 (weekly means ± SEM); no sentence of the Results
    states them.
--
    unit: uatm
  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
    Means over the weekly measurements in the deposited carbonate chemistry, PCO2 as the deposit's
--
  statement: For animal 489 the linear slope of the epoch 4 ramp in contralateral (OL_L) trials is
    12.25 (12.25 ± 0.88, mean ± SEM, in Fig. 4B; 12.25 ± 0.76 in Fig. 1N).
  source: Results, Ramping neural activity reflects temporal accumulation..., paragraph 2; Fig. 4B
--
    window) and over 0 to 1.8 s; these coincide unless the extremes fall after 1 s, and both are
    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
    claim is reproduced when the slope matches under any reading; the notebook shows all.
--
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && grep -v "^%" utility_functions/f_organizeData.m | head -80; grep -rn -i "pupil" --include=*.m . | grep -v -i "Figures/plotFig\|colors" | head -20; grep -n "sleep\|exclude\|discard" -ri --include=*.m . | head
```

```
function [log, order, settings, Fig1, Fig2, Fig3, Behavior, Hb_model, ...
    unfiltered, shuffled, NE_reg, spectra, FC_fr, GRAB_FC] = ...
    f_organizeData(path)

files = dir(path);
files(1:2) = [];

log = struct('Mouse',[],'Date',[],'GRAB',[],'Run',[],'iRun',[]);

settings = struct;
Fig1 = struct;
Fig2 = struct;
Fig3 = struct;
Behavior = struct;
Hb_model = struct;
unfiltered = struct;
shuffled = struct;
NE_reg = struct;
spectra = struct;
FC_fr = struct;
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Neuromodulation && sed -n 170,260p IRF_modeling/f_2alphaDeconvolve.m; grep -n "Fig2\.\(LR\|IRFx2\)_\(A\|B\|IRF\|tA\|tB\|perf\)" utility_functions/f_organizeData.m
```

```
[], options);
end

%% pixel-wise LR

hrf1 = f_alpha_IRF(params(1), params(3), 0.5, 1, 0, win);
hrf2 = f_alpha_IRF(params(2), params(4), 0.5, 1, 0, win);

conv_Ca = f_3Dconvolve(Ca ./ std(Ca, 0, 3), hrf1, win, brain_mask);
conv_NE = f_3Dconvolve(NE ./ std(NE, 0, 3), hrf2, win, brain_mask);

LR = f_hemRegress(HbT ./ std(HbT, 0, 3), ...
    cat(4, conv_Ca, conv_NE), brain_mask);

outParams = struct;
outParams.tA = params(1);
outParams.tB = params(2);
outParams.tauA = params(3);
outParams.tauB = params(4);
outParams.A = LR(:, :, 1);
[... 65 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/rauscher-2026.yaml",
 "content": "# Claims for Rauscher, Doran, Herrema, Chai, Bloniasz et al. (2026), Nature Neuroscience, \"The\n# neurovascular impulse response function differentially reflects intrinsic neuromodulation across\n# cortical regions\", doi:10.1038/s41593-026-02239-7, on dandiset 001543.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The accepted author manuscript in PubMed Central (PMC13196791, JATS flattened): main\n# text, Methods, the Extended Data legends (Extended Data Figs. 1 to 10) and the main figure\n# legends (Figs. 1 to 3, printed in that text under \"Supplementary Material\"), and the\n# Supplementary Information PDF (Supplementary Fig. 1, Supplementary Movies 1 and 2 legends,\n# Supplementary Tables 1 and 2). No PDF of the main article was available, so no figure was\n# viewed; no number below is read from a figure. Which panels of Fig. 1f, Fig. 2k, Extended Data\n# Figs. 3q and 5o carry significance stars, and which region pairs of Fig. 3g,h carry \"+\" marks,\n# cannot be read from the text; the criteria say so where it matters.\n#\n# Code read. https://github.com/NIL-NeuroScience/Neuromodulation, commit d7e38e8 (2026-02-06), the\n# repository the Code Availability statement links. MAIN.m fits every model per 10-min run from the\n# NWB files (f_extractNWB.m): Figure 1 (f_1xIRF.m, f_1xIRF_varWeights.m), Figure 2\n# (f_LR_varWeights.m, f_2alphaDeconvolve.m), Figure 3 (f_funConGram.m), HbO/HbR, unfiltered,\n# shuffled NE, NE regression, frequency-band FC and spectra. Figures/plotFig*.m average across runs\n# per mouse, then across mice, compute the bars as the mean over the standard FOV mask (refBM with\n# columns 1 to 300 set to NaN, the right hemisphere) and run the tests (f_SRtest.m: MATLAB signrank;\n# f_kstest.m: MATLAB kstest2; f_lme.m: fitlme, Data ~ Group + (1|Mouse)). The blocker experiment\n# (Extended Data Fig. 6) is plotted by plotFigE6.m from a file (blocker_metadata.mat) whose\n# producing script is not in the repository. The code does not exclude any run: every NWB file in\n# the folder is analysed.\n#\n# Data the paper used, as it reports them. Adult Thy1-jRGECO1a GP8.20 mice, head-fixed and awake,\n# chronic glass windows over the dorsal cortex, wide-field imaging at 10 Hz (four channels: jRGECO1a\n# for Ca2+, GRAB-NE3.1 or GRAB-ACh3.0, and 525/625 nm reflectance giving HbO, HbR and HbT), in\n# 10-min runs; face camera (eye pupil diameter, whisking) and an accelerometer under the bed.\n# Supplementary Table 1 lists 8 ACh mice (Thy1_110, 152, 153, 207, 211, 260, 293, 296), 8 NE mice\n# (Thy1_280, 288, 301, 302, 306, 307, 332, 335), Thy1_215 (NE, 2-photon only per Supplementary\n# Table 2) and 3 C57BL/6 GRAB-NE-mutant mice (B6_247, 248, 251). Supplementary Table 2: the ACh and\n# NE cohort have 16 mice and 164 sessions, the NE cohort 114 sessions, the ACh cohort 50; the\n# Fig. 3 and Extended Data Figs. 7 and 9 legends give n = 123 sessions for the NE cohort. The\n# blocker experiment (prazosin, propranolol, atipamezole, IP) used Thy1_301, 302 and 307, 5\n# baseline and 18 post-injection sessions. 2-photon imaging (Extended Data Fig. 4) of GRAB-NE,\n# jRGECO1a and Alexa 680 dextran in penetrating arterioles of Thy1_215, 8 sessions. Measured\n# variables: hemodynamically corrected dF/F of Ca2+ and GRAB (rfp_HD, gfp_HD), HbO, HbR, HbT,\n# pupil, whisking, accelerometer, brain mask, vessel mask and 12 Allen region masks (MOp, MOs,\n# SSp-bfd, SSp-tr, SSp-ll, SSp-ul, SSp-un, VISpm, VISrl, VISam, VISa, VISp, in that order in the\n# code). The text prints SSp-ll as \"SSp-II\" in places.\n#\n# Methods common to the claims, from the Methods and the code (each criterion cites these by letter):\n#   P. Preprocessing. HbT (and HbO, HbR) low-pass filtered below 0.5 Hz, Butterworth order 6\n#      applied forward and backward (f_bpf.m: butter(6) and filtfilt; the Methods say \"6th-order\n#      Butterworth\"). Signals divided pixel-wise by their standard deviation in time. Ca2+ is the\n#      hemodynamically corrected jRGECO1a signal; NE is the corrected GRAB-NE signal averaged over\n#      the brain mask with large vessels excluded (global NE; MAIN.m).\n#   M. Models (Methods, Global IRF, Variant IRF, Linear regression and Double IRF sections; code\n#      files above). Global IRF: Eq. 2, a two-alpha-function 10-s kernel fitted with fmincon (MSE)\n#      on 4x4-binned pixels; SSp IRF the same, fitted on SSp-tr and SSp-ll pixels only. Variant IRF:\n#      timing shared, A and B per pixel, 32x32 binning for the fit, then pixel-wise regression.\n#      Linear regression: Eq. 3, Ca2+ and NE (both low-passed below 0.5 Hz) shifted by global lags\n#      tA in 0 to 10 s and tB in -5 to 10 s, A and B per pixel. Double IRF: Eq. 4 to 6, one alpha\n#      function each for Ca2+ and NE, kernel from -5 to 10 s, t0A in 0 to 10 s; Ca2+ not filtered in\n#      the code. Performance is the pixel-wise Pearson r between predicted and measured HbT over the\n#      whole 10-min run, at full resolution.\n#   F. Aggregation (Methods, Global IRF section and Statistics; plotFig1.m, plotFig2.m). Pixel maps\n#      registered to the Allen atlas and to the standard FOV (right hemisphere; left-only subjects\n#      mirrored), averaged over runs within a mouse, then across mice; a subject's performance is\n#      the mean of its map over the standard FOV; values are mean +- SEM across mice.\n#   S. Statistics (Methods, Statistics & Reproducibility; f_SRtest.m, f_kstest.m, f_lme.m).\n#      Global, SSp and Variant compared by paired two-sided Wilcoxon signed-rank (MATLAB signrank;\n#      for n = 16 MATLAB uses the normal approximation). Groups of different subjects by\n#      two-sample two-sided Kolmogorov-Smirnov, p as MATLAB kstest2 computes it (asymptotic, with\n#      the sqrt(nm/(n+m)) small-sample correction); an exact p would differ for small n (for 3\n#      against 3 fully separated values, exact p = 0.1, kstest2 gives 0.033). FC low against high\n#      NE: per region pair, fitlme Data ~ Group + (1|Mouse) on per-run matrices, p of the group term.\n#   W. Sliding windows. Fig. 1g: 15-s window, step 3 s (MAIN.m corrWin = [15, 3]). Fig. 3: 30-s\n#      window, step 6 s (Methods and MAIN.m). The NE value of a window is, by the Methods, the mean\n#      global NE within the window; the code instead takes a moving mean over the step length (3 s\n#      or 6 s) at the window centre. The Methods reading is the main one, the code's a variant.\n#   N. Low and high NE: global NE below its 30th and above its 70th percentile within each run,\n#      over the window values (Methods, FC Analysis; MAIN.m computes the percentiles per run).\n#   R. Runs. The Methods exclude periods of putative sleep and \"runs where there were little\n#      fluctuations in pupil diameter\", with no threshold; the code excludes nothing. Readings: (a)\n#      every run in the dandiset for the mice of Supplementary Table 2; (b) the runs per figure that\n#      Supplementary Table 2 counts, if the dandiset marks them. Session counts are reported.\n#   H. Region masks are the 12 Allen masks stored with each run (the code uses them as given).\nschema_version: 2\npaper: doi:10.1038/s41593-026-02239-7\nclaims:\n- id: methods-cohorts-sessions\n  statement: The study imaged 16 Thy1-jRGECO1a mice in the mesoscope, 8 expressing GRAB-ACh and 8\n    expressing GRAB-NE, with 164 sessions in all, 114 in the NE cohort and 50 in the ACh cohort.\n  source: Supplementary Table 1; Supplementary Table 2; Methods, Statistics & Reproducibility\n  inferred: Counts from Supplementary Tables 1 and 2 (figure-specific subject information); no\n    sentence of the text states them together.\n  expected:\n  - quantity: mice, ACh and NE cohorts\n    value: 16\n    tolerance: 0\n  - quantity: sessions, ACh and NE cohorts\n    value: 164\n    tolerance: 16.4\n  - quantity: sessions, NE cohort\n    value: 114\n    tolerance: 11.4\n  - quantity: sessions, ACh cohort\n    value: 50\n    tolerance: 5\n  criterion: Count mice by sensor and 10-min runs per mouse in the mesoscopic data (opening comment,\n    R). The NE cohort session count can be read as 114 (Supplementary Table 2) or 123 (the Fig. 3,\n    Extended Data Fig. 7 and 9 legends); both are compared. The mouse count must match exactly;\n    session counts within tolerance under one reading.\n- id: fig1c-global-irf-poor\n  statement: A global, stationary IRF convolved with Ca2+ predicts HbT poorly, with a mean\n    correlation of 0.32 +- 0.02 across 16 mice.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 1;\n    Figure 1c and 1f; Extended Data Fig. 1a\n  quote: Applying a classical hemodynamic response model, where a global (stationary in space and\n    time) IRF (see Methods ), is convolved with the neuronal variable ( Ca 2 + ) to return the\n    hemodynamic variable (HbT), produced poor results\n  expected:\n  - quantity: Global IRF model performance, mean r over the standard FOV, mean across mice\n    value: 0.32\n    tolerance: 0.02\n  criterion: Global IRF model per run (opening comment, P, M), performance aggregated as in F over\n    the 16 ACh and NE mice. Reproduced when the mean is within tolerance.\n- id: fig1d-ssp-irf-tradeoff\n  statement: An IRF estimated from the medial somatosensory regions (SSp-tr and SSp-ll), where the\n    global model performs best, improves the fit there but lowers it elsewhere, giving an overall\n    performance of 0.29 +- 0.03.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 1;\n    Figure 1d and 1f; Extended Data Fig. 1b\n  quote: Estimating the IRF for the medial part of the somatosensory regions of interest (ROI), where\n    the model's performance was better compared to other regions, further improved the fit for that\n    ROI but at the cost of reduced accuracy elsewhere\n  statistics:\n  - about: Global, SSp and Variant IRF model performance\n    test: paired, two-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 16 mice\n  expected:\n  - quantity: SSp IRF model performance, mean r over the standard FOV, mean across mice\n    value: 0.29\n    tolerance: 0.03\n  depends_on:\n  - fig1c-global-irf-poor\n  criterion: SSp IRF and Global IRF models per run (P, M), aggregated per mouse as in F. Three\n    parts. (1) Overall performance within tolerance. (2) In the Global model, the mean r over\n    SSp-tr and SSp-ll pixels exceeds the mean over the rest of the standard FOV, in the mean across\n    mice. (3) The SSp model's mean r over SSp-tr and SSp-ll exceeds the Global model's, and its mean\n    r over the rest of the standard FOV is lower, across mice. The paper gives no test for (2) and\n    (3); a paired Wilcoxon signed-rank test (as in S) across the 16 mice is reported with them.\n    Which pairs of Fig. 1f carry stars is not in the text; the overall SSp against Global\n    comparison by the same test is reported. Reproduced when all three parts hold; partially\n    reproduced when (1) and one other hold.\n- id: fig1ef-variant-irf-modest\n  statement: Letting the alpha-function weights A and B vary pixel by pixel (Variant IRF) gives a\n    modest improvement, 0.39 +- 0.02 against 0.32 +- 0.02 for the Global IRF (paired Wilcoxon, p <\n    0.05).\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 1;\n    Figure 1e and 1f legend\n  quote: Relaxing the spatial homogeneity constraint of the convolution kernel and allowing the\n    individual alpha-function weights (A and B in Eq. 2 , see Methods ) to vary pixel-by-pixel\n    produced a modest improvement\n  statistics:\n  - about: Global, SSp and Variant IRF model performance\n    test: paired, two-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 16 mice\n  expected:\n  - quantity: Variant IRF model performance, mean r over the standard FOV, mean across mice\n    value: 0.39\n    tolerance: 0.02\n  depends_on:\n  - fig1c-global-irf-poor\n  criterion: Variant IRF model per run (P, M), aggregated as in F. Reproduced when the mean is\n    within tolerance and the paired two-sided Wilcoxon signed-rank test (S) of Variant against\n    Global across the 16 mice gives p < 0.05 with Variant higher.\n- id: fig1g-performance-falls-with-ne\n  statement: The accuracy of the Ca2+-only IRF model, evaluated in 15-s sliding windows, falls as NE\n    rises; in MOs the correlation between windowed model performance and global NE is -0.23 +- 0.07\n    across 8 NE mice, and -0.47 in the example mouse.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 2;\n    Figure 1g legend\n  quote: Indeed, the model performance decreased with an increase in the level of NE\n  expected:\n  - quantity: r between windowed SSp IRF performance in MOs and global NE, mean across NE mice\n    value: -0.23\n    tolerance: 0.07\n  - quantity: the same r in the example mouse (Thy1_332), averaged across its runs\n    value: -0.47\n    tolerance: 0.047\n  depends_on:\n  - fig1d-ssp-irf-tradeoff\n  criterion: As the Figure 1g legend and MAIN.m do. The SSp IRF model (M) of each run; pixel-wise r\n    between predicted and measured HbT in 15-s windows stepped by 3 s (W, f_HemCorrGram.m),\n    averaged over MOs pixels; global NE per window (W, the Methods mean as main reading, the code's\n    3-s moving mean as variant); per run the Pearson r between the two series, averaged over runs,\n    then over the 8 NE mice. The example mouse is Thy1_332 (Supplementary Table 2), whose run count\n    is 36 in the legend and 31 in Supplementary Table 2; both are reported. Reproduced when both\n    values are within tolerance under one NE reading; partially reproduced when the cohort value is\n    within tolerance and negative but the example is not.\n- id: fig1h-anterior-and-barrel\n  statement: The inverse relation between model performance and NE is strongest in the anterior\n    dorsal cortex and weaker in the barrel cortex.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 2;\n    Figure 1h and 1i\n  quote: In particular, this inverse correlation was observed in the anterior dorsal cortex and, to\n    a lesser extent, in the barrel cortex\n  depends_on:\n  - fig1g-performance-falls-with-ne\n  criterion: The r of fig1g-performance-falls-with-ne computed for each of the 12 Allen regions\n    (MAIN.m, SSp_perf_vs_GRAB_global), averaged over the 8 NE mice. Anterior dorsal cortex read as\n    MOs and MOp. Reproduced when MOs or MOp has the most negative mean r of the 12 regions, and\n    SSp-bfd has a negative mean r less negative than that of MOs; the ranks of all 12 regions are\n    reported.\n- id: ext2c-ne-pupil-and-behavior\n  statement: NE correlates highly with pupil diameter (r = 0.56 +- 0.04), and the optical signals\n    correlate with the behavioral readouts with the values of Extended Data Fig. 2c.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 2;\n    Extended Data Fig. 2c\n  quote: Consistent with previous reports and known role of NE in arousal ( 21 ), the level of NE\n    had high correlation with the eye pupil diameter\n  expected:\n  - quantity: r, ACh and pupil\n    value: 0.37\n    tolerance: 0.05\n  - quantity: r, ACh and whisking\n    value: 0.29\n    tolerance: 0.04\n  - quantity: r, ACh and movement\n    value: 0.26\n    tolerance: 0.07\n  - quantity: r, NE and pupil\n    value: 0.56\n    tolerance: 0.04\n  - quantity: r, NE and whisking\n    value: 0.15\n    tolerance: 0.02\n  - quantity: r, NE and movement\n    value: 0.23\n    tolerance: 0.02\n  - quantity: r, Ca2+ and pupil\n    value: 0.44\n    tolerance: 0.03\n  - quantity: r, Ca2+ and whisking\n    value: 0.30\n    tolerance: 0.02\n  - quantity: r, Ca2+ and movement\n    value: 0.35\n    tolerance: 0.04\n  - quantity: r, HbT and pupil\n    value: 0.08\n    tolerance: 0.05\n  - quantity: r, HbT and whisking\n    value: 0.12\n    tolerance: 0.02\n  - quantity: r, HbT and movement\n    value: 0.09\n    tolerance: 0.03\n  criterion: Per run, the Pearson r between space-averaged signals and pupil, whisking and\n    accelerometer (Methods, Lag Cross-Correlation and Correlation Analysis; MAIN.m Behavior.signals,\n    Ca2+ and GRAB unfiltered over the brain mask without vessels, HbT low-passed as in P over the\n    brain mask), averaged over runs, then over mice (ACh and NE n = 8 each, Ca2+ and HbT n = 16).\n    The order of the 12 printed values is read from plotFigE2.m (ACh, NE, Ca2+, HbT; pupil,\n    whisking, movement in each). Reproduced when NE and pupil is within tolerance and at least 10 of\n    the 12 values are; partially reproduced when NE and pupil is and 6 to 9 are.\n- id: ext2dh-ach-collinear-with-ca\n  statement: ACh covaries with low-pass filtered Ca2+ more than NE does (r = 0.70 +- 0.03 against\n    0.47 +- 0.06), so ACh is largely collinear with Ca2+ and NE only weakly dependent on it.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 3;\n    Extended Data Fig. 2d, 2g and 2h\n  quote: Compared to NE, ACh and (low pass filtered) Ca 2 + had higher correlation (ACh:\n    r=0.70±0.03; NE: r=0.47±0.06\n  expected:\n  - quantity: r, low-passed ACh and low-passed Ca2+, standard FOV mean, mean across ACh mice\n    value: 0.70\n    tolerance: 0.03\n  - quantity: r, low-passed NE and low-passed Ca2+, standard FOV mean, mean across NE mice\n    value: 0.47\n    tolerance: 0.06\n  criterion: Per run and pixel, the Pearson r between the GRAB and Ca2+ signals each low-passed below\n    0.5 Hz (P; MAIN.m Behavior.R.rfp_HD_low_gfp_HD_low), aggregated as in F (8 mice per cohort).\n    Reproduced when both values are within tolerance and the ACh value exceeds the NE value; the\n    paper reports no test between them.\n- id: ext2ei-ach-coherence-higher\n  statement: Below 0.5 Hz the coherence between ACh and Ca2+ is higher than that between NE and\n    Ca2+.\n  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 3;\n    Extended Data Fig. 2e and 2i\n  quote: and coherence (below 0.5 Hz; Extended Data Fig. 2e , i )\n  depends_on:\n  - ext2dh-ach-collinear-with-ca\n  criterion: Coherence between GRAB and Ca2+ by Chronux coherencyc, 9 tapers, time-bandwidth product\n    5, per pixel and averaged over the brain mask without vessels, per run, then over runs and mice\n    (Methods, Spectral Analysis; MAIN.m). Reproduced when the mean coherence over 0 to 0.5 Hz is\n    higher for ACh than for NE in the mean across mice; the paper gives no test, and a two-sample\n    KS test of the per-mouse band means (S) is reported with it.\n- id: ext2j-ne-predicted-from-ca\n  statement: NE can be predicted from Ca2+ by a directly estimated IRF only moderately, with a mean\n    correlation of 0.61 +- 0.04.\n  source: Extended Data Fig. 2j\n  inferred: The value is in the Extended Data Fig. 2j legend only; no sentence of the Results\n    states it.\n  expected:\n  - quantity: r, predicted and measured NE, standard FOV mean, mean across NE mice\n    value: 0.61\n    tolerance: 0.04\n  criterion: As MAIN.m does (f_directDeco.m, low-passed NE predicted from Ca2+ with a kernel from -5\n    to 10 s, 4x4 binning, brain mask without vessels), aggregated as in F over 8 NE mice.\n    Reproduced when the mean is within tolerance.\n- id: ext2k-ne-uniform\n  statement: NE dynamics are very similar across the cortical field of view.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 1;\n    Extended Data Fig. 2k\n  quote: Although NE dynamics were very similar across our field of view (FOV, Extended Data Fig.\n    2k ), which is consistent with literature\n  criterion: The correlation matrix of NE between the 12 Allen regions per run, on linearly\n    detrended region means (MAIN.m GRAB_FC.FC_detrend, which plotFigE2.m plots), averaged over runs\n    and the 8 NE mice. The paper fixes no threshold for \"very similar\". Readings chosen here, not\n    from the paper; (a) the mean off-diagonal r is at least 0.8; (b) every off-diagonal r is at\n    least 0.7. Reproduced when (a) holds; the minimum, mean and the undetrended matrix are reported.\n- id: fig2b-weights-dilation-constriction\n  statement: In the Linear regression model the Ca2+ weights A are consistently positive\n    (vasodilation) and the NE weights B consistently negative (vasoconstriction).\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 1;\n    Figure 2b; Extended Data Fig. 1f and 1g\n  quote: With this model, A-weights were consistently positive, indicating an increase in HbT, i.e.,\n    vasodilation. Conversely, B-weights were consistently negative, indicating a decrease in HbT,\n    i.e., vasoconstriction\n  criterion: Linear regression model per run (P, M), weight maps aggregated as in F over the 8 NE\n    mice. \"Consistently\" read two ways; (a) every one of the 8 mice has a positive mean A and a\n    negative mean B over the standard FOV; (b) the across-mouse mean map has A > 0 and B < 0 at\n    every standard-FOV pixel. Reproduced when (a) holds; the fraction of pixels with the stated sign\n    is reported under (b).\n- id: fig2c-lr-lags\n  statement: The fitted lags of the Linear regression model are tA = 0.70 +- 0.09 s for Ca2+ and\n    tB = -0.03 +- 0.05 s for NE.\n  source: Figure 2c legend\n  inferred: Values from the Figure 2c legend, which prints the second as \"t A = − 0.03 ± 0.05\" (a\n    typo for tB, as plotFig2.m confirms); no sentence of the Results states them.\n  expected:\n  - quantity: tA, mean across NE mice\n    value: 0.70\n    tolerance: 0.09\n    unit: s\n  - quantity: tB, mean across NE mice\n    value: -0.03\n    tolerance: 0.05\n    unit: s\n  depends_on:\n  - fig2b-weights-dilation-constriction\n  criterion: Lags of the Linear regression model (M) per run, in seconds (frames / 10 as in\n    plotFig2.m), averaged over runs then mice. Reproduced when both are within tolerance.\n- id: fig2de-lr-improves-accuracy\n  statement: Adding NE in the Linear regression model raises the mean correlation between predicted\n    and measured HbT from 0.32 +- 0.02 (Ca2+-IRF models, 16 mice) to 0.60 +- 0.03 (8 mice).\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 2;\n    Figure 2d, 2e and 2k\n  quote: incorporation of NE dramatically improved the accuracy increasing the mean correlation (for\n    all pixels) between the predicted and experimentally obtained HbT from 0.32±0.02 (n=16 subjects)\n    to 0.60±0.03 (n=8 subjects\n  statistics:\n  - about: model performance across models\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 0.005\n    p_relation: \"<\"\n    n: 16 mice for Global, SSp and Variant; 8 mice for Linear regression and Double IRF\n  expected:\n  - quantity: Linear regression model performance, mean across NE mice\n    value: 0.60\n    tolerance: 0.03\n  depends_on:\n  - fig1c-global-irf-poor\n  - fig1ef-variant-irf-modest\n  criterion: Linear regression model (P, M), aggregated as in F. Reproduced when the mean is within\n    tolerance and, against each of the Global, SSp and Variant IRF models (16 mice), the two-sample\n    KS test (S) gives p < 0.005 with the Linear regression model higher.\n- id: fig2fi-double-irf-improves-accuracy\n  statement: The Double IRF model, with stationary IRFs for Ca2+ and NE and pixel-wise weights,\n    likewise raises the mean prediction accuracy from 0.32 +- 0.02 to 0.59 +- 0.03.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 4;\n    Figure 2f to 2i and 2k; Extended Data Fig. 1e\n  quote: Similar to Linear regression model, the Double IRF model dramatically improved the\n    prediction accuracy over Ca 2 + -IRF models from 0.32±0.02 (n=16 subjects) to 0.59±0.03 (n=8\n    subjects\n  statistics:\n  - about: model performance across models\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 0.005\n    p_relation: \"<\"\n    n: 16 mice for Global, SSp and Variant; 8 mice for Linear regression and Double IRF\n  expected:\n  - quantity: Double IRF model performance, mean across NE mice\n    value: 0.59\n    tolerance: 0.03\n  depends_on:\n  - fig1c-global-irf-poor\n  - fig1ef-variant-irf-modest\n  criterion: Double IRF model (P, M), aggregated as in F. Reproduced when the mean is within\n    tolerance and, against each of the Global, SSp and Variant IRF models, the two-sample KS test\n    (S) gives p < 0.005 with the Double IRF model higher.\n- id: fig2g-irf-ca-positive-ne-negative\n  statement: The estimated IRF for Ca2+ is consistently positive (vasodilation) and the IRF for NE\n    consistently negative (vasoconstriction).\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 3;\n    Figure 2g\n  quote: The obtained IRF Ca2+ was consistently positive (i.e., vasodilation), while IRF NE –\n    consistently negative (i.e., vasoconstriction)\n  depends_on:\n  - fig2fi-double-irf-improves-accuracy\n  criterion: In the code the alpha kernels are positive and the returned IRF is [hrf1, -hrf2]\n    (f_2alphaDeconvolve.m), so the plotted sign of IRF NE is set by construction; the sign the data\n    decide is that of the regression weight on each convolved regressor. Per run, the pixel-wise\n    weights A (Ca2+) and B (NE) of the Double IRF model before rescaling, averaged over the standard\n    FOV, then over runs. Reproduced when every one of the 8 NE mice has a positive mean A and a\n    negative mean B; the fraction of standard-FOV pixels with each sign is reported.\n- id: fig2bf-weights-match-ca-irf-failures\n  statement: Ca2+ weights are high where the Ca2+-IRF models perform fairly and low where they\n    perform poorly, and NE weights are more negative where the Ca2+-IRF models perform poorly, in\n    both the Linear regression and the Double IRF model.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraphs 2 and\n    4; Figure 2b and 2f against Figure 1c and 1d\n  quote: Notably, the regression weights for the Ca 2 + signal were high in cortical areas where\n    performance of the global IRF was fair and low in those regions where Ca 2 + -IRF models\n    performed poorly ... The regression weights for the NE signal were typically more negative in\n    regions where performance of Ca 2 + -IRF models was poor\n  depends_on:\n  - fig2b-weights-dilation-constriction\n  - fig1c-global-irf-poor\n  criterion: The paper compares the maps by eye. Across-mouse mean maps (F) of A and B (Linear\n    regression and Double IRF) and of the Global and SSp IRF performance. Readings; (a) the Pearson\n    r across standard-FOV pixels; (b) the Pearson r across the 12 Allen region means. Reproduced\n    when, under one reading, for both models, A correlates positively and B correlates positively\n    (more negative B where performance is lower) with the Global IRF performance map; partially\n    reproduced when this holds for one model or one weight only. The SSp IRF map is shown as a\n    variant.\n- id: ext3-hbo-hbr-similar\n  statement: Substituting HbO or HbR for HbT gives similar results; the Linear regression model\n    reaches r = 0.69 +- 0.02 for HbO and 0.67 +- 0.01 for HbR, and the Double IRF model 0.67 +- 0.03\n    and 0.65 +- 0.02.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraphs 2 and\n    4; Extended Data Fig. 3\n  quote: Similar results were obtained when HbT was substituted by HbO or HbR (HbO: r = 0.69±0.02;\n    HbR: r = 0.67±0.01\n  statistics:\n  - about: model performance across models\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 0.01\n    p_relation: \"<\"\n    n: 16 mice for Global, SSp and Variant; 8 mice for the NE models\n  expected:\n  - quantity: Linear regression performance, HbO\n    value: 0.69\n    tolerance: 0.02\n  - quantity: Linear regression performance, HbR\n    value: 0.67\n    tolerance: 0.01\n  - quantity: Double IRF performance, HbO\n    value: 0.67\n    tolerance: 0.03\n  - quantity: Double IRF performance, HbR\n    value: 0.65\n    tolerance: 0.02\n  - quantity: Linear regression tA, HbO\n    value: 0.39\n    tolerance: 0.08\n    unit: s\n  - quantity: Linear regression tB, HbO\n    value: 0.30\n    tolerance: 0.07\n    unit: s\n  - quantity: Linear regression tA, HbR\n    value: 0.28\n    tolerance: 0.08\n    unit: s\n  - quantity: Linear regression tB, HbR\n    value: 0.52\n    tolerance: 0.17\n    unit: s\n  criterion: Both models as in M with HbO or HbR low-passed in place of HbT (Methods, Shuffled,\n    HbO/HbR, and Unfiltered Models; MAIN.m Hb_model), aggregated as in F. Extended Data Fig. 3q\n    prints a value 0.67 +- 0.03 among its nine, and the Results give 0.67 +- 0.03 for the HbO\n    Double IRF model, which this claim uses. Reproduced when the four performance values are within\n    tolerance; the lags are reported, and the claim is partially reproduced when the performances\n    hold but fewer than three of the four lags do.\n- id: ext5-unfiltered-similar\n  statement: Using unfiltered HbT gives similar results, with performance 0.52 +- 0.02 (Linear\n    regression) and 0.53 +- 0.02 (Double IRF), above the Ca2+-only models.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 5;\n    Extended Data Fig. 5a to 5h and 5o\n  quote: The use of unfiltered HbT, however, produced similar results\n  statistics:\n  - about: model performance across models\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 0.01\n    p_relation: \"<\"\n    n: 16 mice for Global, SSp and Variant; 8 mice for the NE models\n  expected:\n  - quantity: Linear regression performance, unfiltered HbT\n    value: 0.52\n    tolerance: 0.02\n  - quantity: Double IRF performance, unfiltered HbT\n    value: 0.53\n    tolerance: 0.02\n  - quantity: Linear regression tA, unfiltered HbT\n    value: 0.73\n    tolerance: 0.08\n    unit: s\n  - quantity: Linear regression tB, unfiltered HbT\n    value: -0.04\n    tolerance: 0.05\n    unit: s\n  criterion: Both models (M) with unfiltered HbT (MAIN.m, unfiltered), aggregated as in F.\n    Reproduced when both performances are within tolerance and each exceeds the Global, SSp and\n    Variant IRF performances by the two-sample KS test (S) at p < 0.01; the lags are reported.\n- id: fig2jk-shuffled-ne-reverts\n  statement: Circularly shifting NE (25, 50 and 75%) reverts the performance of both NE models to\n    that of the Ca2+-only IRF models (0.37 +- 0.03 each).\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 5;\n    Figure 2j and 2k; Extended Data Fig. 5i to 5o\n  quote: As expected, NE shuffling reverted the model performance to that of the IRF models based on\n    Ca 2 + alone\n  statistics:\n  - about: model performance across models\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 0.005\n    p_relation: \"<\"\n    n: 16 mice for Global, SSp and Variant; 8 mice for the NE models\n  expected:\n  - quantity: Linear regression performance, shuffled NE\n    value: 0.37\n    tolerance: 0.03\n  - quantity: Double IRF performance, shuffled NE\n    value: 0.37\n    tolerance: 0.03\n  - quantity: Linear regression tA, shuffled NE\n    value: 0.63\n    tolerance: 0.05\n    unit: s\n  - quantity: Linear regression tB, shuffled NE\n    value: 0.09\n    tolerance: 0.02\n    unit: s\n  depends_on:\n  - fig2de-lr-improves-accuracy\n  - fig2fi-double-irf-improves-accuracy\n  criterion: Both models (M) with global NE circularly shifted by round(T/4), 2 round(T/4) and 3\n    round(T/4) frames, performance maps averaged over the three shifts per run (Methods; MAIN.m\n    shuffled), aggregated as in F. Reproduced when both performances are within tolerance, each is\n    below its unshuffled model by the two-sample KS test (S) at p < 0.005, and each lies within the\n    range of the Global, SSp and Variant means widened by their SEMs (0.26 to 0.41); the lags are\n    reported.\n- id: ext6-blocker-irf\n  statement: After blocking alpha- and beta-adrenergic receptors (prazosin, propranolol,\n    atipamezole), the Variant IRF with respect to Ca2+ has no undershoot and slow kinetics, and its\n    performance in SSp-bfd rises from 0.30 +- 0.01 to 0.53 +- 0.04 (KS p = 0.033, 3 mice).\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 5;\n    Extended Data Fig. 6g and 6i\n  quote: In the presence of blockers, the IRF estimated pixel-by-pixel with respect to Ca 2 + (the\n    Variant IRF model) had no undershoot, consistent with vasoconstrictive properties of NE, and\n    slow kinetics\n  statistics:\n  - about: Variant IRF performance in SSp-bfd, pre- against post-PPA\n    test: two-sample, two-sided Kolmogorov-Smirnov test\n    p: 3.3e-2\n    n: 3 mice\n  expected:\n  - quantity: Variant IRF performance in SSp-bfd, pre-PPA\n    value: 0.30\n    tolerance: 0.01\n  - quantity: Variant IRF performance in SSp-bfd, post-PPA\n    value: 0.53\n    tolerance: 0.04\n  criterion: Variant IRF model (M) per run for Thy1_301, 302 and 307, baseline sessions against\n    post-injection sessions 30 to 90 min after injection (Methods, Noradrenergic Receptor Blocker;\n    Supplementary Table 2, 5 and 18 sessions); performance averaged over the SSp-bfd mask of the\n    right hemisphere (plotFigE6.m), over runs, then mice. KS p as in S. The IRF is the mean of the\n    pixel-wise IRFs over SSp-tr and SSp-ll and over MOs, averaged over mice. \"No undershoot\" and\n    \"slow kinetics\" have no threshold in the paper; readings chosen here; no undershoot, (a) the\n    post-PPA mean IRF has no value below zero in 0 to 10 s, or (b) its minimum after the peak is\n    above -5% of the peak; slow kinetics, the post-PPA time to peak is later than the pre-PPA one.\n    Reproduced when both values are within tolerance, the KS p is below 0.05, and the IRF shape\n    holds under one reading for both regions; partially reproduced when the performance values hold\n    but the shape does not.\n- id: ext4-ne-negative-with-hbt-and-diameter\n  statement: NE correlates negatively with hemodynamic fluctuations in mesoscopic imaging and with\n    arteriolar diameter fluctuations in 2-photon imaging.\n  source: Results, Accounting for NE dramatically improves hemodynamic estimation, paragraph 3;\n    Extended Data Fig. 4c to 4e; Extended Data Fig. 2m\n  quote: the NE signal has a negative correlation with hemodynamic fluctuations as well as vessel\n    diameter fluctuations observed in 2-photon experiments\n  criterion: Mesoscopic part; lag cross-correlation between NE and low-passed HbT per pixel, averaged\n    over the brain mask without vessels (Methods, Lag Cross-Correlation; MAIN.m f_hemLag.m, lags up\n    to 10 s), over runs and the 8 NE mice. 2-photon part; for Thy1_215 (8 sessions), the\n    cross-correlation between FOV-averaged NE (arteriole ROI excluded) and arteriolar diameter\n    change (pixels above threshold in the Alexa 680 ROI, relative to the run mean) per arteriole\n    ROI, averaged by region (MOs, SSp, VISp; Methods, Two-photon imaging). The intensity threshold\n    is not given; the readings are Otsu's threshold and the mean intensity of the ROI (chosen\n    here). Reproduced when the extreme of each mean cross-correlation within plus or minus 10 s is\n    negative, mesoscopic and 2-photon; partially reproduced when only the mesoscopic part can be\n    tested or holds.\n- id: fig3def-fc-diverges-with-ne\n  statement: As NE rises, Ca2+ connectivity between MOs and SSp-ll increases (r with NE 0.43 +-\n    0.03) while HbT connectivity decreases on average (-0.13 +- 0.07), so the similarity of the Ca2+\n    and HbT connectivity matrices falls (-0.21 +- 0.06), consistently across 8 mice.\n  source: Results, Hemodynamic FC is a poor predictor of neuronal FC during arousal, paragraph 1;\n    Figure 3d to 3f\n  quote: This analysis revealed that FC Ca2+ consistently increased with an increase in NE, while FC\n    HbT was more variable but decreased on average ( Fig. 3d ). Thus, the correlation between FC\n    Ca2+ and FC HbT matrices decreased upon an increase in NE ( Fig. 3e ); this behavior was\n    consistent across subjects\n  expected:\n  - quantity: r between FC Ca2+ (MOs and SSp-ll) and global NE, mean across NE mice\n    value: 0.43\n    tolerance: 0.03\n  - quantity: r between FC HbT (MOs and SSp-ll) and global NE, mean across NE mice\n    value: -0.13\n    tolerance: 0.07\n  - quantity: r between r(FC Ca2+, FC HbT) and global NE, mean across NE mice\n    value: -0.21\n    tolerance: 0.06\n  - quantity: r between FC Ca2+ and NE, example mouse Thy1_288\n    value: 0.55\n    tolerance: 0.055\n  - quantity: r between FC HbT and NE, example mouse Thy1_288\n    value: -0.32\n    tolerance: 0.032\n  - quantity: r between r(FC Ca2+, FC HbT) and NE, example mouse Thy1_288\n    value: -0.43\n    tolerance: 0.043\n  criterion: As the Methods (FC Analysis) and MAIN.m do. Region time-courses from pixel-normalized\n    Ca2+ (unfiltered, vessels excluded) and low-passed HbT (P, H); FC in 30-s windows stepped by 6 s\n    (W); r(FC Ca2+, FC HbT) per window over the 66 region pairs above the diagonal; global NE per\n    window (W, Methods mean as main, the code's 6-s moving mean as variant); per run the Pearson r\n    of each series with NE, averaged over runs then over the 8 NE mice. The example mouse is\n    Thy1_288 (Supplementary Table 2; 10 runs in the legend, 9 sessions in the table). Reproduced\n    when the three cohort values are within tolerance under one NE reading; partially reproduced\n    when their signs match but not all values do. The example values are reported.\n- id: fig3g-ca-fc-increases-everywhere\n  statement: High NE is associated with an increase in Ca2+ connectivity across all region pairs.\n  source: Results, Hemodynamic FC is a poor predictor of neuronal FC during arousal, paragraph 2;\n    Figure 3g\n  quote: An increase in NE was associated with an increase in FC Ca2+ across all regions\n  statistics:\n  - about: FC Ca2+ per region pair, high against low NE\n    test: two-sided linear mixed-effects model\n    p: 0.05\n    p_relation: \"<\"\n    n: 123 sessions, 8 mice\n  criterion: FC matrices (12 regions) averaged over windows of low and of high NE (N) per run;\n    per region pair the linear mixed-effects model of S on the per-run matrices; matrices averaged\n    over runs then mice for the difference (Methods, FC Analysis; plotFig3.m). Reproduced when all\n    66 pairs have a positive high-minus-low difference; partially reproduced when at least 60 do.\n    The number of pairs significant at p < 0.05 is reported (the \"+\" marks of Fig. 3g are not in\n    the text).\n- id: fig3h-hbt-fc-region-specific\n  statement: High NE increases HbT connectivity between some regions (for example MOs and VISp) and\n    decreases it between others (for example MOs and SSp-ll).\n  source: Results, Hemodynamic FC is a poor predictor of neuronal FC during arousal, paragraph 2;\n    Figure 3h to 3j\n  quote: FC HbT , on the other hand, increased between some cortical regions (e.g., MOs and VISp)\n    but decreased between others (e.g., MOs and SSp-II\n  statistics:\n  - about: FC HbT per region pair, high against low NE\n    test: two-sided linear mixed-effects model\n    p: 0.05\n    p_relation: \"<\"\n    n: 123 sessions, 8 mice\n  depends_on:\n  - fig3g-ca-fc-increases-everywhere\n  criterion: As fig3g-ca-fc-increases-everywhere, for low-passed HbT. Reproduced when the\n    high-minus-low difference is positive for MOs and VISp and negative for MOs and SSp-ll and the\n    mixed-effects model gives p < 0.05 for both; partially reproduced when both signs hold but one\n    or both tests do not. The count of pairs with positive and with negative significant change is\n    reported.\n- id: ext7-8-low-frequency-drives-hbt-fc\n  statement: The region-specific effect of NE on HbT connectivity is driven by low-frequency HbT,\n    below 0.1 Hz and peaking around 0.02 Hz.\n  source: Results, Hemodynamic FC is a poor predictor of neuronal FC during arousal, paragraph 2;\n    Extended Data Figs. 7 and 8\n  quote: Spectral analysis revealed that the brain-region-specific effect of NE on FC HbT was driven\n    by low-frequency HbT (<0.1 Hz, peaking around 0.02 Hz\n  statistics:\n  - about: FC per region pair and band, high against low NE\n    test: two-sided linear mixed-effects model\n    p: 0.05\n    p_relation: \"<\"\n    n: 123 sessions, 8 mice\n  expected:\n  - quantity: frequency of the peak NE-related HbT spectral change\n    value: 0.02\n    tolerance: 0.002\n    unit: Hz\n  depends_on:\n  - fig3h-hbt-fc-region-specific\n  criterion: Band FC as in fig3g-ca-fc-increases-everywhere with HbT band-passed below 0.1 Hz and\n    0.1 to 0.5 Hz (Methods, FC Analysis; MAIN.m FC_fr). Band part; the MOs and SSp-ll decrease and\n    the MOs and VISp increase of HbT FC are present (sign, and p < 0.05) in the <0.1 Hz band, and\n    more pairs show a significant HbT FC decrease below 0.1 Hz than in 0.1 to 0.5 Hz. Peak part;\n    Morlet spectrogram of global HbT (FWHM 5 s, 300 log-spaced frequencies from 0.01 Hz to 5 Hz,\n    power times frequency; Methods, Spectral Analysis; MAIN.m). The peak can be read as (a) the\n    frequency of the largest absolute high-minus-low NE difference in the subject-averaged spectrum\n    (Extended Data Fig. 8d), or (b) the frequency of the largest change in the NE-event-triggered\n    spectrogram (Extended Data Fig. 8c; events from global NE low-passed below 0.02 Hz, slope\n    crossing 0.05%/s up and back, the midpoint as reference; 301 events in the paper). Reproduced\n    when the band part holds and the peak is within tolerance under one reading; partially\n    reproduced when the band part holds and the peak lies below 0.1 Hz. The event count is reported.\n- id: ext9-ne-regression-removes-divergence\n  statement: Regressing NE from HbT pixel by pixel with the Linear regression weights removes the\n    localized negative correlations between Ca2+ and HbT connectivity.\n  source: Results, Hemodynamic FC is a poor predictor of neuronal FC during arousal, paragraph 3;\n    Extended Data Fig. 9c\n  quote: Indeed, regression of NE from HbT, pixel-by-pixel using the weighting coefficients from the\n    Linear Regression model, removed localized negative correlations between the Ca 2 + and HbT\n    connectivity matrices\n  depends_on:\n  - fig2b-weights-dilation-constriction\n  - fig3def-fc-diverges-with-ne\n  criterion: Per region pair, the Pearson r over windows between FC Ca2+ and FC HbT time-courses\n    (Methods, FC Analysis, last paragraph), before and after subtracting B times global NE from the\n    normalized low-passed HbT (MAIN.m NE_reg; the code subtracts without the lag tB), averaged over\n    runs and the 8 NE mice. Reproduced when at least one pair has a negative mean r before\n    regression and none after; partially reproduced when the number of negative pairs falls but\n    some remain. The direct regression of global NE is shown as a variant.\n- id: discussion-ach-adds-nothing\n  statement: Because ACh is highly similar to Ca2+ below about 0.5 Hz, it adds no value to Ca2+ for\n    predicting HbT.\n  source: Discussion, paragraph 5\n  quote: In contrast to NE, mesoscale ACh signals had high similarity with mesoscale Ca 2 + signals\n    filtered below ~0.5 Hz, and therefore did not offer an additive value to that of Ca 2 + alone for\n    prediction of HbT\n  depends_on:\n  - ext2dh-ach-collinear-with-ca\n  criterion: The paper shows no model fitted with ACh; its support is the collinearity of\n    ext2dh-ach-collinear-with-ca, and this claim is judged on that claim's outcome. As a variant,\n    not counted, the Linear regression model (M) with global ACh in place of NE in the 8 ACh mice,\n    its performance compared with the Variant IRF model of the same mice.\n"
}
```

```
File created successfully at: claims/rauscher-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/rauscher-2026.yaml paper/10.1038-s41593-026-02239-7.txt; grep -n ": .*: " claims/rauscher-2026.yaml | grep -v '^\S*\s*#' | grep -v "quote: \"" | head; grep -n "—\|rather" claims/rauscher-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/rauscher-2026.yaml'
s=open(p).read()
s=s.replace("""  quote: Compared to NE, ACh and (low pass filtered) Ca 2 + had higher correlation (ACh:
    r=0.70±0.03; NE: r=0.47±0.06
""","""  quote: "Compared to NE, ACh and (low pass filtered) Ca 2 + had higher correlation (ACh:
    r=0.70±0.03; NE: r=0.47±0.06"
""")
s=s.replace("""  quote: Similar results were obtained when HbT was substituted by HbO or HbR (HbO: r = 0.69±0.02;
    HbR: r = 0.67±0.01
""","""  quote: "Similar results were obtained when HbT was substituted by HbO or HbR (HbO: r = 0.69±0.02;
    HbR: r = 0.67±0.01"
""")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/rauscher-2026.yaml paper/10.1038-s41593-026-02239-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -v "^#" claims/rauscher-2026.yaml | grep -E ":\s.*: " ; grep -n -E "^\s{4,}[^#].*: " claims/rauscher-2026.yaml | grep -v -E "^\S+\s+- ?[a-z_]+: |^\S+\s+[a-z_]+: " ; grep -c "—" claims/rauscher-2026.yaml; grep -ci "rather" claims/rauscher-2026.yaml
```

```
86:  statement: The study imaged 16 Thy1-jRGECO1a mice in the mesoscope, 8 expressing GRAB-ACh and 8
88:  source: Supplementary Table 1; Supplementary Table 2; Methods, Statistics & Reproducibility
89:  inferred: Counts from Supplementary Tables 1 and 2 (figure-specific subject information); no
92:  - quantity: mice, ACh and NE cohorts
93:    value: 16
94:    tolerance: 0
95:  - quantity: sessions, ACh and NE cohorts
96:    value: 164
97:    tolerance: 16.4
98:  - quantity: sessions, NE cohort
99:    value: 114
100:    tolerance: 11.4
101:  - quantity: sessions, ACh cohort
102:    value: 50
103:    tolerance: 5
104:  criterion: Count mice by sensor and 10-min runs per mouse in the mesoscopic data (opening comment,
109:  statement: A global, stationary IRF convolved with Ca2+ predicts HbT poorly, with a mean
111:  source: Results, Neurovascular coupling depends on neuromodulation and behavior, paragraph 1;
113:  quote: Applying a classical hemodynamic response model, where a global (stationary in space and
117:  - quantity: Global IRF model performance, mean r over the standard FOV, mean across mice
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/rauscher-2026.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(path, x[:80])
walk(d)
EOF
```

```
/claims[7]/quote Compared to NE, ACh and (low pass filtered) Ca 2 + had higher correlation (ACh: 
/claims[17]/quote Similar results were obtained when HbT was substituted by HbO or HbR (HbO: r = 0
```

**Agent**

I've written `claims/rauscher-2026.yaml`. The quote checker reports 28 claims, 25 quotes, 11 statistical values, 0 problems. I made no commit.

**Text read.** The author manuscript from PubMed Central (PMC13196791): main text, Methods, the main figure legends and the Extended Data 1–10 legends. I also read the Supplementary Information PDF (Supplementary Fig. 1, the two movie legends, Supplementary Tables 1 and 2). There was no PDF of the main article, so I saw no figures and took no number from one.

**Code read.** NIL-NeuroScience/Neuromodulation at commit d7e38e8. The code settles several details the Methods leave out:
- the filter is a 6th-order Butterworth run forward and backward;
- the sliding windows step every 3 s (Fig. 1g) and every 6 s (Fig. 3);
- performance is averaged over the right-hemisphere standard field of view;
- the order of the 12 behaviour correlations printed in Extended Data Fig. 2c;
- the mixed-effects model is `Data ~ Group + (1|Mouse)`;
- KS p-values are MATLAB `kstest2`'s approximation. The blocker test's p = 0.033 with 3 mice per group only comes out this way; an exact test gives 0.1.

**Claims.**
- **Counts:** 28 claims. 25 have quotes; 3 are `inferred` (the session counts, the Fig. 2c lags and the Extended Data Fig. 2j value).
- **Statistics:** 15 claims carry statistics: Wilcoxon signed-rank, two-sample Kolmogorov-Smirnov and linear mixed-effects tests, all as bounds except p = 0.033.
- **Criteria:** every claim has a criterion. All expected values use the paper's SEM as tolerance, or 10% where no SEM is given.

**Details the paper leaves open, and the readings named:**
- **Which runs are used:** every run in the dandiset, or the per-figure counts in Supplementary Table 2. The Methods drop runs with "little fluctuations in pupil diameter" but give no threshold, and the code drops none.
- **NE value per sliding window:** the mean over the window (Methods, the main reading) or the code's 3-s or 6-s moving mean at the window centre (a variant).
- **Fig. 1h "anterior dorsal cortex":** read as MOs or MOp.
- **"NE very similar across FOV":** no threshold in the paper. I chose mean inter-region r ≥ 0.8, or every r ≥ 0.7; these are mine, not the paper's.
- **"Consistently" positive or negative weights:** every mouse's mean has the right sign, or every pixel of the average map does.
- **Weights against Fig. 1 performance maps:** correlation across pixels or across the 12 region means.
- **IRF_NE sign:** the code makes it negative by construction (`[hrf1, -hrf2]`), so the test is the sign of the fitted regression weights.
- **"No undershoot" and "slow kinetics" after the blocker:** no value below zero, or a dip under 5% of the peak; and a later time to peak. These thresholds are mine.
- **2-photon vessel threshold:** not given; Otsu's threshold or the ROI's mean intensity.
- **"Peaking around 0.02 Hz":** from Extended Data Fig. 8d or Fig. 8c.
- **NE-cohort session count:** 114 (Supplementary Table 2) or 123 (figure legends).
- **Example-mouse run counts:** 36 against 31 for Fig. 1g, and 10 against 9 for Fig. 3d; both are reported.

**What a claim needed and the paper lacks:**
- **Main figures:** without them I can't tell which bars in Fig. 1f, Fig. 2k and Extended Data Figs. 3q and 5o carry significance stars, or which region pairs in Fig. 3g,h are marked significant. The criteria report the test results instead of matching the marks.
- **Blocker code:** the script that produces the blocker experiment's data is not in the repository.
- **The ACh claim from the Discussion:** the paper never fits a model with ACh. That claim is judged on the ACh–Ca2+ collinearity claim, with an ACh model shown as an uncounted variant.

## End of run

34 turns, 6 minutes, $2.96 at API prices, result: success.
