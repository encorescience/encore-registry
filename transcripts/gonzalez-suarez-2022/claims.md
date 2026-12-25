# gonzalez-suarez-2022 · claims · run 48192563149

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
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
cat papers/datasets/gonzalez-suarez-2022.yaml 2>/dev/null; wc -l paper/*.txt; head -30 paper/*.txt; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 429,
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 429,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 578,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|Figure S[0-9]\.\|^Supplement\|mmc" paper/*.txt | sed -n '1,200p' | awk -F: '$1>700' | head -80; sed -n '707,1424p' paper/*.txt | grep -c .
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 786,
 "limit": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2022.06.075.txt",
 "offset": 815,
 "limit": 610
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I have the full text (PMC author manuscript, STAR Methods) and the supplement (mmc1). Next, the linked modeling code and the dandiset's description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/ClarkLabCode/TimingModels 2>&1 | tail -3; cd TimingModels && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
100bb2f52cb9628477c3883e4b17774b0b244e67 Mon May 2 22:21:34 2022 -0400
./BLM/make_basic_filter_plots.m
./BLM/BarlowLevickModelLowpassWithSpatialFilterPeriodicBarResponses.m
./BLM/BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m
./BLM/BarlowLevickModelLowpassPeriodicBarResponses.m
./BLM/make_buildup_plots.m
./BLM/niceAxesLarge.m
./CircuitModel/GenerateSyntheticFilterMovingBarMi4GainSweep.m
./CircuitModel/PlotMeasuredFilters.m
./CircuitModel/GenerateMeasuredFilterIsolatedMovingBarTimingFigures.m
./CircuitModel/GenerateSyntheticFilterMovingBarTimeConstantSweepLowpassCenter.m
./CircuitModel/GenerateMeasuredFilterMovingBarTimingFigures.m
./CircuitModel/GenerateMeasuredFilterMovingBarMi4GainSweep.m
./CircuitModel/models/ComputeSynapticModelResponseWithMeasuredFilters.m
./CircuitModel/models/ComputeLNModelResponseWithMeasuredFilters.m
./CircuitModel/models/ComputeSynapticModelResponse.m
./CircuitModel/models/ComputeLNModelResponse.m
./CircuitModel/filterData_200ms_deconv_20220206.mat
./CircuitModel/SetConfiguration.m
./CircuitModel/GenerateMeasuredFilterMovingBarMi4CT1SilencingFigures.m
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000296/ | python -c "import json,sys;d=json.load(sys.stdin);print(json.dumps(d,indent=1)[:1500])"; curl -s "https://api.dandiarchive.org/api/dandisets/000296/versions/draft/info/" | python -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d.get('name'));print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels\|elsewhere" docs/protocol.md | head -20; cat $TMPDIR/TimingModels/README.md; cat $TMPDIR/TimingModels/CircuitModel/utils/LoadAndUpsampleMeasuredTemporalFilters.m | head -80
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
# TimingModels

Code to simulate models of how input timing affects velocity tuning of motion detectors.



## Circuit model notes

The circuit model code in this repository is based on code from [our previous work (Zavatone-Veth, Badwan, and Clark, *Journal of Vision*, 2020)](https://doi.org/10.1167/jov.20.2.2), which is available [here](https://github.com/ClarkLabCode/SynapticModel). However, it is not backward-compatible with that previously-released code. 

[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels/CircuitModel; cat SetModelParameters.m SetConfiguration.m | grep -v "^\s*$" | head -150; sed -n 2,150p protocol 2>/dev/null; sed -n 236,300p docs/protocol.md
```

```
function [ p ] = SetModelParameters(varargin)
%% Set whether to use measured temporal filters
% Global flag
p.useMeasuredFilters = false;
%% Set timing parameters
% Interleave duration (used to pad beginning and end of stimulus)
p.tInt = 0;
% Stimulus duration
% p.tOn = 3;
p.tOn = 5;
% Duration to exclude onset transients
% p.tAv = 1;
p.tAv = 0;
% Temporal resolution (s)
p.dt = 1/240;
%% Set spatial parameters
% Spatial extent (fills entire 360-degree space)
p.xExtent = 360;
p.xPad = 30;
% Spatial resolution (degrees)
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;s=json.load(open('schemas/claims.schema.json'));import pprint;c=s['properties']['claims']['items'];print(json.dumps(c,indent=1)[:5000])"; grep -ln "simulat" claims/*.yaml | head; grep -h "^  kind:\|^    kind:" claims/*.yaml | sort | uniq -c
```

```
{
 "type": "object",
 "additionalProperties": false,
 "required": [
  "id",
  "statement",
  "source"
 ],
 "properties": {
  "id": {
   "description": "Stable within the file, e.g. fig2b.",
   "type": "string",
   "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
  },
  "statement": {
   "description": "The finding in one or two sentences, in words. Not a copy of the figure.",
   "type": "string",
   "minLength": 1
  },
  "source": {
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A8 "simulat" claims/athalye-2023.yaml claims/brudner-2026.yaml | head -60; python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:3000]); print(list(s['properties']))"
```

```
claims/athalye-2023.yaml-9-# legends, and the supplement (NIHMS1910377-supplement-2.pdf, extracted into the same file):
claims/athalye-2023.yaml-10-# legends of Figures S1 to S6, Table S1 (comparisons with shuffled data, Figures 3 to 5) and Table
claims/athalye-2023.yaml:11:# S2 (simulation statistics, Figure 6). The columns of Tables S1 and S2 were read from the
claims/athalye-2023.yaml-12-# supplement PDF (pages 15 and 16), as the text extraction splits them into cells. The version of
claims/athalye-2023.yaml-13-# record is not open access. The bioRxiv preprint (10.1101/2021.08.27.457931, the paper the
claims/athalye-2023.yaml-14-# dandiset names) is also under paper/ and was not used; the version of record replaces it.
claims/athalye-2023.yaml-15-#
claims/athalye-2023.yaml-16-# Code read: https://github.com/pkhanna104/bmi_dynamics_code at commit 416187366f84f2b7367ac54205aa321480e1acd1
claims/athalye-2023.yaml-17-# (2023-06-04; archived as Zenodo 10.5281/zenodo.8006653). It holds the preprocessing of the HDF and
claims/athalye-2023.yaml-18-# decoder files (prelim_analysis.py, resim_ppf/ppf_pa.py), the model fitting
claims/athalye-2023.yaml-19-# (online_analysis/generate_models*.py), the analyses behind each figure (online_analysis/
claims/athalye-2023.yaml-20-# plot_fr_diffs.py, plot_pred_fr_diffs.py, generalization_plots.py, pred_fwd.py, util_fcns.py),
claims/athalye-2023.yaml:21:# the OFC simulations (LQR/behavior_co_obs.py, LQR/analyze_lqr.py and the notebooks
claims/athalye-2023.yaml-22-# exploration_notebooks/main_*lqr_neural_error_dynamics*), a figure guide (notebooks/"Guide to
claims/athalye-2023.yaml-23-# Current Biology Figures.ipynb", Figures 1 to 5 and S1 to S6) and the writer of the NWB files
claims/athalye-2023.yaml-24-# (online_analysis/nwb_utils.py). Its README says some raw files (HDF and decoder files) could not be
claims/athalye-2023.yaml-25-# deposited in full on DANDI. In the code that wrote the NWB files, the decoder matrices (A, W, C,
claims
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels; grep -v "^\s*%\|^\s*$" CircuitModel/GenerateMeasuredFilterMovingBarTimingFigures.m | head -120
```

```
addpath analyses models stimuli utils;
[ config ] = SetConfiguration('regenerateData',true);
baseArgIn = {
    'useMeasuredFilters', true,...   
    'deconvolveMeasuredFilters', false,...
    'smoothMeasuredFilters', true,...
    'filterSmoothingMethod', 'laguerre',...
    'filterLaguerreBasisOrder', 5,...
    'filterLaguerreBasisAlpha', 0.2,...
    'interpMethod', 'pchip'
    };
barParam.barWidth = 5;
barParam.barPeriod = 30;
barParam.mlum = 0;
barParam.c = 1;
logV = (3:0.1:9)';
v = 2.^logV;
corder = [0,0,0; 0.915294117647059   0.281568627450980   0.287843137254902; 0.346666666666667   0.536000000000000   0.690666666666667;0.441568627450980   0.749019607843137   0.432156862745098];
legendStr = {'WT', 'Mi1 > slo','Mi1 > sloRNAi'};
titleStr = {'Model with Mi9, Mi1, Tm3, and Mi4'};
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels; grep -n "filterSource\|deconv" CircuitModel/SetConfiguration.m; grep -n -i "mass\|log2\|max(" CircuitModel/utils/PlotLogVelocityTuningCurvesWithLabels.m | head; grep -v "^\s*%\|^\s*$" BLM/BarlowLevickModelLowpassPeriodicBarResponses.m | head -70
```

```
13:config.filterSourcePath = 'filterData_250ms_deconv_20220206.mat';
21:xticks(min(logV):1:max(logV));
22:xlim([min(logV),max(logV)]);
23:xticklabels(2.^(min(logV):1:max(logV))');
32:normResp = meanResp ./ max(meanResp(:,1,:),[],1);
43:xticks(min(logV):1:max(logV));
44:xlim([min(logV),max(logV)]);
45:xticklabels(2.^(min(logV):1:max(logV))');
52:% Plot centers of mass in log-velocity space
53:centerOfMass = squeeze(mean(meanResp(:,1,:) .* logV,1)) ./ squeeze(mean(meanResp(:,1,:),1));
57:bar(1:size(meanResp,3), centerOfMass, 'FaceColor', 'flat','EdgeColor','none', 'CData', corder);
vRange = [-100:1:-1,1:1:100]'; 
spatialPeriod = 6;
dt = 0.01;
M = 10;
A = 2;
tau1list = [40, 20, 60];
tau2list = [100, 100, 100];
plotFirstOrderLowpassBarlowLevickDiracCombResponse(vRange, spatialPeriod, dt, M, A, tau1list, tau2list);
tau1list = [40, 40, 40];
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels/CircuitModel; python -c "
import scipy.io as s
m=s.loadmat('filterData_250ms_deconv_20220206.mat')
print({k:getattr(v,'shape',v) for k,v in m.items() if not k.startswith('__')})
print([x[0] for x in m['filterList'].ravel()], m['dtFilter'], m['tSec'].ravel()[:3], m['tSec'].ravel()[-1])
"; grep -n "gMi4\|gCT1\|useParallel" analyses/ThreeInputModelMovingBarResponses.m | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import scipy.io as s
ModuleNotFoundError: No module named 'scipy'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels/CircuitModel; grep -n "gMi4\|gCT1\|useParallel\|mean(" analyses/ThreeInputModelMovingBarResponses.m models/ComputeSynapticModelResponseWithMeasuredFilters.m | head -20
```

```
models/ComputeSynapticModelResponseWithMeasuredFilters.m:68:gMi4 = params.gMi4 .* relu(+respMi4-params.threshold3);
models/ComputeSynapticModelResponseWithMeasuredFilters.m:69:gCT1 = params.gCT1 .* relu(+respCT1-params.threshold3);
models/ComputeSynapticModelResponseWithMeasuredFilters.m:72:numResp = params.V1 .* gMi9 + params.V2 .* (gMi1 + gTm3) + params.V3 .* (gMi4+gCT1);
models/ComputeSynapticModelResponseWithMeasuredFilters.m:73:denResp = params.gleak + gMi9 + gMi1 + gTm3 + gMi4 + gCT1;
models/ComputeSynapticModelResponseWithMeasuredFilters.m:86:    meanNumResp = squeeze(nanmean(halfsquare(numResp(params.averagingMask,:,:,:)),[4,2,1]));
models/ComputeSynapticModelResponseWithMeasuredFilters.m:87:    meanDenResp = squeeze(nanmean(1./halfsquare(denResp(params.averagingMask,:,:,:)),[4,2,1]));
models/ComputeSynapticModelResponseWithMeasuredFilters.m:94:        + params.V3 * (params.gMi4 * respMi4 + params.gCT1 * respCT1);
models/ComputeSynapticModelResponseWithMeasuredFilters.m:95:    meanNumRespLN = squeeze(nanmean(nanmean(nanmean(halfsquare(numRespLN(params.averagingMask,:,:,:)),4),2),1));
models/ComputeSynapticModelResponseWithMeasuredFilters.m:100:meanResp = squeeze(nanmean(calciumResp(params.averagingMask,:,:,:),[4,2,1]));
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "32°/s\|~32\|~1/4" paper/*.txt | head; grep -c "rather" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/TimingModels/BLM; grep -n "^A =\|^M =\|^spatialPeriod\|^vRange\|^dt =\|tau.*list = \|^p.*list\|fwhm\|sigma" *.m | head -30; grep -n "^function\|delay" make_basic_filter_plots.m | head
```

```
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:3:vRange = [-100:1:-1,1:1:100]'; 
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:5:spatialPeriod = 6;
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:7:dt = 0.01;
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:9:M = 10;
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:11:A = 2;
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:14:tau1list = [40, 40, 40];
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:15:tau2list = [100, 100, 100];
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:16:tau2ilist = [15, 15, 15];
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:18:plist = [0, 0.1, 0.2];
BarlowLevickModelInhibitoryRisetimePeriodicBarResponses.m:20:plotRisetimeBarlowLevickDiracCombResponse(vRange, spatialPeriod, dt, M, A, tau1list, tau2list, tau2ilist, plist);
BarlowLevickModelLowpassPeriodicBarResponses.m:3:vRange = [-100:1:-1,1:1:100]'; 
BarlowLevickModelLowpassPeriodicBarResponses.m:5:spatialPeriod = 6;
BarlowLevickModelLowpassPeriodicBarResponses.m:7:dt = 0.01;
BarlowLevickModelLowpassPeriodicBarResponses.m:9:M = 10;
BarlowLevickModelLowpassPeriodicBarResponses.m:11:A = 2;
BarlowLevickModelLowpassPeriodicBarResponses.m:14:tau1list = [40, 20, 60];
BarlowLevickModelLowpassPeriodicBarResponses.m:15:tau2list = [100, 100, 100];
BarlowLevickModelLowpassPeriodicBarResponses.m:17:plotFirstOrderLowpassBarlowLevickDiracCombResponse(vRange, spatialPeriod, dt, M, A, tau1list, tau2list);
BarlowLevickModelLowpassPeriodicBarResponses.m:20:tau1list = [40, 40, 40];
BarlowLevickModelLowpassPeriodicBarResponses.m:21:tau2list = [100, 75, 125];
[... 11 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/gonzalez-suarez-2022.yaml",
 "content": "# Claims for Gonzalez-Suarez, Zavatone-Veth, Chen, Matulis, Badwan & Clark (2022), Current Biology\n# 32, \"Excitatory and inhibitory neural dynamics jointly tune motion detection\", on dandiset 000296.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# under protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the accepted author manuscript in PubMed Central (PMC9474608, JATS full text), with its\n# Results, Discussion, STAR Methods and main figure legends, and the publisher's Supplemental\n# Information (mmc1.pdf, legends of Figures S1 to S7), both in paper/10.1016-j.cub.2022.06.075.txt.\n# No PDF of the main text was supplied, so the main figures (Figures 1 to 7) could not be looked\n# at: which panels of Figures 3 to 6 carry significance stars, and at which velocities, is not\n# known from the text. Claims below rest on what the Results and legends say in words.\n#\n# Code read: https://github.com/ClarkLabCode/TimingModels at commit\n# 100bb2f52cb9628477c3883e4b17774b0b244e67 (2022-05-02), the only code the paper links (Data and\n# Code Availability, \"All original modeling code\"). It holds the modelling alone. BLM/ has the\n# lowpass Barlow-Levick (BL) model of Figure 1 and S1 and the rise-time model of Figure S7N-P (no\n# script for the pure delay model of Figure 1B-D). CircuitModel/ has the circuit model of Figure 7\n# and S6-S7 (SetModelParameters.m, models/ComputeSynapticModelResponseWithMeasuredFilters.m,\n# GenerateMeasuredFilter*.m, GenerateSyntheticFilter*.m) and three files of averaged measured\n# kernels (filterData_200ms/250ms/300ms_deconv_20220206.mat, kernels already deconvolved with a 200,\n# 250 or 300 ms indicator time constant). No code for imaging analysis (ROI extraction, kernel\n# extraction, tuning curves, statistics) is linked; the Methods say it was custom MATLAB.\n#\n# Dandiset: \"Drosophila visual neural responses to stochastic stimuli\", whose description is the\n# paper's summary. Whether it holds the kernel recordings only (stochastic flicker), or also the T4\n# tuning, ArcLight and behavioural recordings, is the author's to find.\n#\n# Data the paper used, as it reports them. Non-virgin female Drosophila melanogaster, 24 to 48 h\n# after staging (12 to 24 h after eclosion), two-photon calcium imaging (GCaMP6f) at about 13 Hz\n# (imaging interval taken as 70 ms in the deconvolution) of:\n# - Medulla input neurons Mi1 (R19F01-Gal4; layers M1, M5, M9/10), Tm3 (R13E12-Gal4; M1, M4/5,\n#   M9/10), Mi4 (R48A07-AD; R79H02-DBD; M2/3/4/5, M8/9/10), CT1 (R65E11-AD; R20C09-DBD; medulla\n#   M10 and lobula terminals) and Mi9 (model kernel only), each wild type or with slo\n#   over-expression, slo-RNAi (TRiP; a VDRC construct \"v2\" in Tm3), cac-RNAi, NaChBac, or the\n#   screen manipulations of Figure S2 (GluCla1-RNAi, nAChRa1-RNAi, para-RNAi, Sh-DN, eag-DN), driven\n#   by full-field binary flicker of 0.9 contrast updated at 30 Hz (a 15 s snippet repeated each\n#   minute), with probe stimuli (2 s ON/OFF full-field flashes, a light 10 degree bar moving in four\n#   directions at 30 deg/s). Fly counts for wild type are Mi1 68, Tm3 25, Mi4 15, CT1 17 (Figure 2E).\n# - ArcLight voltage imaging of Mi1 and Tm3 with flicker at 120 Hz (Figures S1, S3).\n# - T4 axon terminals in the lobula plate (R42F06-LexA > LexAop-GCaMP6f) while an input neuron\n#   expressed slo, slo-RNAi, cac-RNAi or TNT (Gal4 or split-Gal4), with periodic light 5 degree bars\n#   30 degrees apart moving right or left at 8, 16, 32, 64, 128, 256 or 512 deg/s, 5 s epochs with\n#   5 s of stationary bars between; probes of square waves (four directions) and light and dark\n#   edges (left, right) at 30 deg/s; in Figure S6 also isolated bars, random 1D checkerboards and\n#   sinusoidal gratings.\n# - Walking behaviour on a ball (optomotor turning to sinusoidal gratings, 0.25 to 32 Hz) for\n#   T4T5 > TNT and controls (Figure S5M).\n# The paper's fly counts differ in places between figures (Mi1/+ T4 control n = 36 in Figure 5D, 43\n# in Figure S5F; slo-RNAi/+ 12 against 10; Mi1 > slo-RNAi 8 against 7; Tm3 > slo-RNAi 10 against\n# 12; CT1/+ 11 against 12; cac-RNAi/+ 7 against 8; Mi1 > NaChBac 5 in Figure S2Q, 7 in S3A and S4A).\n# One Tm3 > GC6f fly with a kernel fall time of 1.5 s was excluded throughout (Methods, ROI\n# Selection).\n#\n# Shared methods. Criteria below refer to these by letter. Each part is cited; a part none of the\n# sources fixes is named as open, with the readings the paper allows.\n# K. Kernels (Methods, Filter extraction; Statistical analysis; ROI Analysis; ROI Selection).\n#   ROIs by hand, one neuron each (open whether the dataset holds them; the author uses its ROIs).\n#   dF/F with F0 an exponential fit to the whole trace (the flicker has no interleave). ROIs kept\n#   by their probe responses: ON-preferring to full-field flashes (OFF for CT1 lobula terminals), or\n#   responding to at least two directions of the moving light bar; the threshold is not given\n#   (cited to ref. 39) and is open (readings: (a) a positive flash response of the right polarity\n#   in the mean probe trace; (b) all ROIs the dataset marks as selected, if it does). Kernel by\n#   ordinary least squares of response on preceding stimulus contrast, including a few acausal\n#   lags. Open: the kernel length L and number of acausal lags (Figure S4 shows kernels in frames\n#   of 1/30 s; readings: 1 s or 2 s of causal lags), and how ~13 Hz responses meet the 30 Hz\n#   stimulus (readings: (a) responses interpolated to 30 Hz; (b) each imaging frame paired with\n#   the stimulus history at its acquisition time). Kernels averaged over a fly's ROIs, then\n#   normalized by the peak; half-rise, peak and half-fall times measured on that per-fly kernel.\n#   Open: whether half-fall is timed from stimulus (lag 0) or from the peak, and frame resolution\n#   or linear interpolation; readings (a) times from lag 0 at frame resolution, (b) from lag 0\n#   linearly interpolated, (c) half-fall from the peak. Deconvolution (Methods): OLS with the\n#   response modelled as r_t = alpha r_(t-1) + sum k_j s_(t-j), alpha = 0.8 (tau 250 ms, dt 70 ms).\n#   The code instead divides the kernel by a 250 ms exponential in Fourier space\n#   (utils/LoadAndUpsampleMeasuredTemporalFilters.m), or uses its pre-deconvolved file; the\n#   Methods' recurrence is the main reading and the code's division a variant.\n# T. T4 tuning (Methods, Tuning curves and center of mass; ROI Selection; Statistical analysis).\n#   ROIs by watershed on the mean image; kept when ESI > 0.3 and DSI > 0.4 (progressive) or\n#   DSI < -0.4 (regressive), from the edge probe. ESI and DSI formulas are cited to refs. 25 and 33\n#   and are open; readings: (a) (R_pref - R_null)/(R_pref + R_null) of the mean dF/F over each edge\n#   epoch, (b) the same on peak responses. Per ROI, the mean dF/F over each 5 s epoch and over its\n#   presentations; ROIs averaged within a fly; progressive and regressive layers combined into one\n#   PD curve and one ND curve per fly (open whether by averaging the two layer curves or pooling\n#   ROIs; both readings are run). Each fly's PD curve normalized to its maximum; group curve is the\n#   mean, renormalized to a maximum of 1. Center of mass per fly, log M = sum R(v) log v / sum R(v),\n#   with negative R(v) set to 0 (a scale-free measure, so normalization does not change it).\n# S. Statistics (figure legends of Figures 3 to 6, S2 to S6). Flies are the unit. The legends name\n#   \"Wilcoxon signed-rank tests across flies\", but the groups are different flies of unequal\n#   number, so a paired test cannot be run as written. Readings: (a) the Wilcoxon rank-sum\n#   (Mann-Whitney) test, two-sided, which the design requires; (b) a signed-rank test of the\n#   manipulated flies' values against the control median. Reading (a) is the main one. With two\n#   controls, the reported significance is the larger p of the two comparisons (Figures 5, 6\n#   legends). Significance at p < 0.05.\n# M. Circuit model (Methods, Circuit models for T4 neurons; Synthetic filters; Visual stimuli;\n#   Numerical methods; Smoothing measured temporal filters). Gaussian spatial filters, FWHM 5.7\n#   degrees; input spacing 5 degrees; rectified inputs; g_exc = 0.1 (Mi1 + Tm3)/2, g_inh =\n#   0.3 (Mi9 + Mi4) or 0.3 (Mi9 + (Mi4 + CT1)/2), in units of g_leak; V_m = (g_inh E_inh + g_exc\n#   E_exc)/(g_leak + g_inh + g_exc); calcium = half-square of V_m. E_exc = +60 and E_inh = -30 are\n#   from the code (SetModelParameters.m; the Methods give no values). Filters l2-normalized;\n#   dt 1/240 s, dx 0.5 degree; 5 degree bars, period 30 degrees, contrast 1 on 0; 5 s of motion\n#   averaged. Kernels: deconvolved (tau 250 ms), projected on the five lowest discrete Laguerre\n#   functions (alpha 0.2), renormalized. The code interpolates kernels to 1/240 s with pchip and\n#   samples velocities 2^3 to 2^9 deg/s in steps of 0.1 in log2 (GenerateMeasuredFilter\n#   MovingBarTimingFigures.m). Main reading: kernels extracted from the dataset under K, averaged\n#   over flies; variant: the code's filterData_250ms_deconv_20220206.mat (outside input, reported\n#   apart).\n# B. Toy BL models (Methods, Toy Barlow-Levick models). Periodic delta stimulus, period 30\n#   degrees; inputs 5 degrees apart; spatial filters delta or Gaussian (FWHM 5 degrees);\n#   first-order lowpass kernels exp(-t/tau)/tau; response max(S_exc - A S_inh, 0), A = 6 for Figure\n#   1 and S1 and 2 for Figure S7 (Methods). The code uses A = 2 for all (BLM/*.m), a variant\n#   reported apart; it samples 5 to 500 deg/s in 5 deg/s steps (vRange 1 to 100 with spatial period\n#   6 units). These claims need no recordings.\nschema_version: 2\ndataset:\n  archive: dandi\n  id: \"000296\"\npaper: doi:10.1016/j.cub.2022.06.075\nclaims:\n- id: fig1d-pure-delay-peak\n  statement: In a BL model with a pure delay, suppression of null-direction responses peaks at the\n    velocity equal to the spacing of the inputs divided by the delay.\n  source: Results, Delays tune direction-selective signals in simple models, paragraph 2; Figure 1C-D\n  quote: The peak ND suppression happens at velocities equal to the spatial distance between the\n    receptors divided by the delay\n  criterion: Model B with pure delays of 75, 100 and 125 ms (Figure 1C legend) and Gaussian spatial\n    filters (Figure 1D legend, \"with spatial filters\"); no code exists for this model. Whether the\n    moving point is periodic or isolated is open; both are run. Reproduced when, for each delay,\n    the velocity of strongest ND suppression lies within one sampled velocity step of 5 degrees\n    divided by the delay (66.7, 50 and 40 deg/s).\n- id: fig1j-excitatory-tau\n  statement: In the lowpass BL model, ND motion is suppressed, PD responses are most suppressed at\n    high speeds, and faster excitatory filters give stronger responses to fast PD motion.\n  source: Results, Delays tune direction-selective signals in simple models, paragraph 4; Figure\n    1H-J\n  quote: As expected, ND motion is suppressed, while PD responses are most suppressed at high\n    speeds ... Interestingly, when we changed the excitatory filter time constant, faster and\n    slower filters resulted in stronger or weaker responses to fast PD motion, respectively\n  criterion: Model B, no spatial filter, tau_exc 20, 40 and 60 ms with tau_inh 100 ms (Figure 1I).\n    Reproduced when, for each tau_exc, the mean ND response is below the mean PD response at every\n    velocity, PD responses fall from their peak toward 500 deg/s, and the PD response at 500 deg/s\n    and the log-velocity center of mass of the PD curve are both ordered 20 > 40 > 60 ms. Run with\n    A = 6 (Methods) and A = 2 (code) as a variant.\n- id: fig1m-inhibitory-tau\n  statement: In the lowpass BL model, faster inhibitory decay gives stronger responses to fast PD\n    motion, so speeding either input shifts PD tuning to faster velocities.\n  source: Results, Delays tune direction-selective signals in simple models, paragraph 4; Figure\n    1K-M\n  quote: Similarly, when we manipulated the decay time constant of the inhibitory filter ...\n    faster and slower filters resulted in stronger or weaker responses to fast PD motion,\n    respectively ... Thus, this BL model with lowpass filters predicts that speeding up the\n    excitatory or inhibitory input timing should shift the tuning of PD responses to faster\n    velocities\n  criterion: Model B, tau_inh 75, 100 and 125 ms with tau_exc 40 ms (Figure 1L). Reproduced when the\n    PD response at 500 deg/s and the PD center of mass are both ordered 75 > 100 > 125 ms. A = 6,\n    with A = 2 (code) as a variant.\n- id: figs1-spatial-and-isolated\n  statement: The lowpass BL model's tuning shifts hold with spatial filtering of the inputs and\n    change only slightly for an isolated moving point.\n  source: Results, Delays tune direction-selective signals in simple models, paragraph 4; Figure\n    S1A-D\n  quote: These qualitative results hold with and without spatial filtering of inputs, and change\n    only slightly when isolated ... periodic inputs, are used\n  criterion: Model B as in fig1j-excitatory-tau and fig1m-inhibitory-tau, with Gaussian spatial\n    filters (FWHM 5 degrees; the code's sigmaSpace equals this), and separately with a single point\n    swept from -500 to 500 deg/s (Figure S1C-D). Reproduced when the orderings of those two claims\n    hold in both cases.\n- id: fig2e-kernel-order\n  statement: Mi1 kernels are slower than Tm3 kernels, and both are faster than Mi4 kernels.\n  source: Results, Measuring the response dynamics of medulla neurons, paragraph 1; Figure 2E\n  quote: Mi1 dynamics were slower than Tm3 ... while both Mi1 and Tm3 responses were faster than Mi4\n  criterion: Method K on wild-type flies (Mi1 68, Tm3 25, Mi4 15 flies). No test is reported. The\n    measure of speed is open; readings are the half-rise, the peak and the half-fall time.\n    Reproduced when, under one reading, the means across flies are ordered Tm3 < Mi1 < Mi4.\n- id: figs1-linear-prediction\n  statement: The extracted kernels predict each cell type's response to the stochastic stimulus,\n    with the lowest fit for CT1, whose signals are smallest.\n  source: Results, Measuring the response dynamics of medulla neurons, paragraph 1; Figure S1F-I\n  quote: The kernels we extracted predicted each cell’s response to stochastic stimuli\n  criterion: As the Figure S1F legend says, the linear prediction is compared with the mean response\n    over the repeats of the 15 s snippet (12 per experiment), both mean-subtracted, and r2 is the\n    fraction of variance of the mean trace explained. The r2 values appear only in the figure.\n    Reproduced when r2 > 0 for every genotype of Figure S1F-I and CT1's r2 is the lowest of the\n    wild types.\n- id: figs1-deconvolved-peak-between\n  statement: For Mi1 and Tm3, the peak of the deconvolved calcium kernel lies between the peaks of\n    the raw calcium kernel and the ArcLight voltage kernel.\n  source: Results, Measuring the response dynamics of medulla neurons, paragraph 1; Figure S1J-K\n  quote: The peak response of the deconvolved calcium kernels lies in between that of the raw\n    calcium kernels and membrane voltage kernels we measured using the indicator ArcLight\n  criterion: Method K for calcium (Mi1 68, Tm3 25 flies) with deconvolution; ArcLight kernels with the\n    temporal super-resolution method of ref. 95 at about 120 Hz (Methods; details open, standard\n    reading a 120 Hz stimulus regressor with responses at their acquisition times), sign inverted\n    since ArcLight dims with depolarization (Figure S3H legend) (Mi1 19, Tm3 8 flies). Reproduced\n    when, for both cells, the peak time of the mean kernel orders voltage < deconvolved calcium <\n    raw calcium.\n- id: fig3b-mi1-slo-rnai-slower\n  statement: slo-RNAi in Mi1 slows its kernel slightly.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    1; Figure 3A-B\n  quote: slowed the kernel of Mi1 slightly, demonstrating that slowpoke is necessary for wildtype\n    dynamics\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > GC6f 68 flies, Mi1 > GC6f, slo-RNAi 19 flies\n  criterion: Methods K and S. Reproduced when at least one of the half-rise, peak and half-fall times\n    is later in slo-RNAi flies with p < 0.05 and none is significantly earlier.\n- id: fig3d-mi1-slo-faster\n  statement: Over-expressing slo in Mi1 speeds its responses, with earlier kernel peak and fall\n    times.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    1; Figure 3C-D\n  quote: Indeed, when slo was over-expressed in Mi1, responses became faster, as quantified by faster\n    kernel peak and fall times\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > GC6f 68 flies, Mi1 > GC6f, slo 16 flies\n  criterion: Methods K and S. Reproduced when both the peak and the half-fall times are earlier in\n    slo flies with p < 0.05; partially reproduced when one of them is.\n- id: fig3f-tm3-slo-rnai-faster\n  statement: slo-RNAi in Tm3 speeds its responses, significantly reducing the kernel fall time.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    2; Figure 3E-F\n  quote: Expressing slo -RNAi in Tm3 resulted in faster responses, significantly reducing the kernel\n    fall time\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Tm3 > GC6f 25 flies, Tm3 > GC6f, slo-RNAi 19 flies\n  criterion: Methods K and S. Reproduced when the half-fall time is earlier in slo-RNAi flies with\n    p < 0.05.\n- id: fig3h-tm3-slo-slower\n  statement: Over-expressing slo in Tm3 slows its responses, the opposite of its effect in Mi1.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    2; Figure 3G-H\n  quote: while over-expressing slo in Tm3 resulted in slower responses\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Tm3 > GC6f 25 flies, Tm3 > GC6f, slo 8 flies\n  criterion: Methods K and S. Reproduced when at least one of the half-rise, peak and half-fall times\n    is later in slo flies with p < 0.05 and none is significantly earlier.\n- id: figs2o-second-slo-rnai\n  statement: A second, independent slo-RNAi construct (VDRC) has a similarly strong effect on Tm3,\n    arguing against off-target effects.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    2; Figure S2O-P\n  quote: showed similarly strong effects on the response in Tm3, arguing against off-target effects\n  criterion: Methods K and S, Tm3 > GC6f, slo-RNAi (v2), 10 flies, against Tm3 > GC6f, 17 flies\n    (Figure S2O legend). Reproduced when the half-fall time is earlier with p < 0.05, as for the\n    first construct (fig3f-tm3-slo-rnai-faster).\n- id: figs2-nachbac-opposite\n  statement: Expressing NaChBac changes Mi1 and Tm3 response timing in opposite directions, speeding\n    Mi1.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraphs\n    2 and 3; Figure S2Q-T\n  quote: was expressed in either Mi1 or Tm3 cells, there were also opposite changes in the response\n    timing of the two cell types\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > GC6f, NaChBac 5 flies against 68; Tm3 > GC6f, NaChBac 15 flies against 25\n  criterion: Methods K and S. That Mi1 is sped up comes from paragraph 3 (\"NaChBac in Mi1 ... sped up\n    each cell’s membrane potential kernel, consistent with the calcium measurements\"). Reproduced\n    when at least one kernel time is significantly earlier in Mi1 > NaChBac and at least one is\n    significantly later in Tm3 > NaChBac, with none significantly in the other direction.\n- id: figs2-screen-slo-cac-largest\n  statement: Of the candidate channel manipulations screened in Mi1, slo-RNAi and cac-RNAi\n    significantly alter Mi1 kernels and have the largest effect sizes.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    1; Figure S2A-N\n  quote: Based on these experiments, we chose to pursue manipulations using the channels slowpoke and\n    cacophony because they (1) had the largest effect sizes\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > GC6f 68 flies; manipulations 7 to 19 flies\n  criterion: Methods K and S for GluCla1-RNAi (9), nAChRa1-RNAi (12), para-RNAi (9), Sh-DN (8),\n    eag-DN (7), cac-RNAi (9) and slo-RNAi (19) against wild-type Mi1. Effect size is not defined;\n    readings are the largest absolute difference of group mean (a) half-rise, (b) peak, (c)\n    half-fall time from wild type. Reproduced when slo-RNAi and cac-RNAi each differ from wild type\n    with p < 0.05 in at least one time and, under one reading, rank first and second among the\n    seven.\n- id: figs3-axons-and-dendrites\n  statement: The kernel changes in Mi1 and Tm3 are present in both dendrites and axon terminals.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    2; Figure S3A-C\n  quote: The changes in Mi1 and Tm3 kernels were present in both dendrites and axon terminals\n  criterion: Methods K and S on axon-terminal ROIs (layers M9/10 for Mi1 and Tm3; Methods, ROI\n    Identification) for Mi1 > NaChBac (10 flies against 10), Mi1 > slo (11 against 10) and Tm3 >\n    slo-RNAi (11 against 17). Reproduced when, for each manipulation, the axon kernel times shift\n    in the same direction as the dendritic ones, with at least one significant at p < 0.05.\n- id: figs3-deconvolved-same-pattern\n  statement: After deconvolving indicator dynamics, the effects of the manipulations are of similar\n    relative size to those on raw calcium kernels.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    2; Figure S3D-G\n  quote: With these genetic perturbations, the relative magnitude of the effects in the deconvolved\n    kernels were similar to those in the raw calcium indicator kernels\n  criterion: Method K with deconvolution for Mi1 and Tm3 (slo, slo-RNAi), Mi4 and CT1 (cac-RNAi).\n    \"Similar\" has no stated measure; reading, the sign of the change in each of the three kernel\n    times, deconvolved against raw. Reproduced when the signs agree for every time that changes\n    significantly in the raw kernels.\n- id: figs3-voltage-kernels\n  statement: Voltage (ArcLight) kernels are sped up by NaChBac in Mi1, by slo-RNAi in Tm3 and\n    significantly by cac-RNAi in Tm3, matching the calcium results.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraphs\n    3 and 5; Figure S3H-J\n  quote: Expressing slo -RNAi in Tm3 and NaChBac in Mi1 each sped up each cell’s membrane potential\n    kernel, consistent with the calcium measurements\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > ArcLD, NaChBac 5 against 19; Tm3 > ArcLD, slo-RNAi 5 against 8; Tm3 > ArcLD, cac-RNAi\n      11 against 8 flies\n  criterion: ArcLight kernels as in figs1-deconvolved-peak-between; method S. Reproduced when each of\n    the three manipulations makes at least one kernel time earlier, with p < 0.05 for Tm3 >\n    cac-RNAi (\"significantly faster\", Results paragraph 5), and none later.\n- id: figs4-mi1-tm3-nonlinearity-amplitude\n  statement: The slo, slo-RNAi and NaChBac manipulations of Mi1 and Tm3 do not strongly change\n    calcium nonlinearities or kernel amplitudes.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    3; Figure S4A-F\n  quote: This suite of manipulations in Mi1 and Tm3 cells did not strongly affect calcium response\n    nonlinearities or kernel amplitudes\n  criterion: A claim of absence. Amplitude is the maximum of each fly's un-normalized kernel (Figure\n    S4A legend), tested by method S; the claim holds for amplitude when no manipulation of\n    Figure S4A-F differs significantly from its wild type. Nonlinearity as in Methods (binned\n    measured response against linear prediction with normalized variance); the paper gives no test\n    for it, so its sizes are reported only. Reproduced when no amplitude difference is significant;\n    the effect sizes are given either way.\n- id: figs4-mi1-cac-leaves-tm3\n  statement: Speeding Mi1 with cac-RNAi does not change Tm3's kernel shape, amplitude or\n    nonlinearity.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    4; Figure S4I-M\n  quote: Under this manipulation of Mi1, we observed no significant change in Tm3’s response kernel\n    shape, amplitude, or nonlinearity\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \">\"\n    n: Tm3 > GC6f, Mi1 > cac-RNAi 9 flies, Tm3 > GC6f, Mi1 > + 9 flies\n  criterion: A claim of absence, judged by method S on the three kernel times and the kernel maximum.\n    Reproduced when none differs with p < 0.05; not reproduced when any does. Effect sizes are\n    reported either way.\n- id: figs4-cac-speeds-mi1-tm3\n  statement: cac-RNAi speeds up both Mi1 and Tm3 kernels.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    6; Figure S4N-Q\n  quote: sped up both Mi1 and Tm3 kernels\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > GC6f, cac-RNAi 9 against 68; Tm3 > GC6f, cac-RNAi 10 against 17 flies\n  criterion: Methods K and S. Reproduced when, in each cell type, at least one kernel time is\n    earlier with p < 0.05 and none is significantly later.\n- id: fig4ab-mi4-cac-faster\n  statement: cac-RNAi in Mi4 makes its calcium responses significantly faster.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    6; Figure 4A-B\n  quote: Similarly, when we used RNAi to knock-down cac in Mi4 and CT1, it made their calcium\n    responses significantly faster\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi4 > GC6f 15 flies, Mi4 > GC6f, cac-RNAi 11 flies\n  criterion: Methods K and S. Reproduced when at least one kernel time is earlier with p < 0.05 and\n    none is significantly later.\n- id: fig4cd-ct1-cac-faster\n  statement: cac-RNAi in CT1 speeds its kernels at both medulla and lobula terminals.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    6; Figure 4C-D and Figure S5A-B\n  quote: Expressing cac -RNAi in CT1 sped up its kernels at terminals in both the medulla\n  statistics:\n  - about: medulla terminals\n    test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: CT1 > GC6f 17 flies, CT1 > GC6f, cac-RNAi 11 flies\n  criterion: Methods K and S, medulla M10 terminals and, separately, lobula terminals (CT1 > cac-RNAi\n    10 against 17 flies; OFF-selected, Methods, ROI Selection). Reproduced when, at both sites, at\n    least one kernel time is earlier with p < 0.05 and none later; partially reproduced at one site.\n- id: figs4-mi4-ct1-amplitude-down\n  statement: cac-RNAi decreases the calcium kernel amplitude of Mi4 and CT1, with little change in\n    their nonlinearities.\n  source: Results, Manipulating endogenous ion channel expression alters neural dynamics, paragraph\n    6; Figure S4G-H\n  quote: the calcium kernel amplitudes of both Mi4 and CT1 responses were decreased ... However,\n    there was little change in the measured nonlinearities\n  criterion: Method K, amplitude the maximum of each fly's un-normalized kernel (Figure S4A legend),\n    method S. Reproduced when the amplitude is lower in both Mi4 > cac-RNAi and CT1 > cac-RNAi, each\n    with p < 0.05; partially reproduced for one. Nonlinearities are shown, without a test, as the\n    paper gives none.\n- id: fig5d-wildtype-peak-32\n  statement: Wild-type T4 PD tuning curves to periodic light bars peak at around 32 deg/s.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 1; Figure 5B and 5D\n  quote: These tuning curves peaked at around 32°/s.\n  expected:\n  - quantity: velocity of the maximum of the mean normalized PD tuning curve of control flies\n    value: 32\n    unit: deg/s\n  criterion: Method T on the control genotypes of Figures 5 and 6 (pooled, as in Figure 5B, and each\n    alone). The velocities are octaves apart, so a 10% tolerance admits only 32 deg/s; that is the\n    tolerance. Reproduced when the pooled control curve peaks at 32 deg/s; the peak of each control\n    genotype is reported.\n- id: fig5e-mi1-slo-t4-faster\n  statement: Speeding Mi1 by slo over-expression increases T4 sensitivity to fast bars and shifts the\n    tuning center of mass to higher velocities.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 3; Figure 5C-E\n  quote: With this manipulation, we observed an increase in T4 sensitivity to bars moving at high\n    speeds and a shift of the curve’s center of mass to higher velocities\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi1 > slo 9 flies; controls Mi1/+ 36 and slo/+ 11 flies\n  criterion: Methods T and S. The stars of Figure 5D-E could not be seen, so which measures were\n    tested is open; readings are (a) the per-fly center of mass, (b) the per-fly normalized PD\n    response at each of 128, 256 and 512 deg/s. Reproduced when the center of mass is higher than\n    both controls with p < 0.05 (reading a) and the normalized response is higher than both controls\n    at one or more of the fast velocities (reading b, p < 0.05); partially reproduced when only one\n    holds.\n- id: fig5i-mi1-slo-rnai-t4-not-significant\n  statement: Slowing Mi1 by slo-RNAi causes only a small, non-significant decrease in T4 sensitivity\n    to high velocities.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 3; Figure 5G-I\n  quote: Slowing Mi1 kernels by expressing slo -RNAi, caused a small, insignificant decrease in\n    sensitivity to high velocities\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \">\"\n    n: Mi1 > slo-RNAi 8 flies; controls Mi1/+ 36 and slo-RNAi/+ 12 flies\n  criterion: A claim of absence, judged by methods T and S as the paper did, on the per-fly center of\n    mass and the normalized PD responses at 128, 256 and 512 deg/s. Reproduced when none of these\n    shows a difference with the larger of the two control p-values below 0.05; the direction and\n    size of the change are reported either way.\n- id: fig5m-tm3-slo-t4-slower\n  statement: Slowing Tm3 by slo over-expression reduces T4 sensitivity to high velocities and shifts\n    the center of mass to slower velocities.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 3; Figure 5K-M\n  quote: When Tm3 was slowed down by slo over-expression, T4 sensitivity to high velocities was\n    reduced and the center of mass shifted to slower velocities\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \"<\"\n    n: Tm3 > slo 7 flies; controls Tm3/+ 11 and slo/+ 11 flies\n  criterion: As fig5e-mi1-slo-t4-faster, with the center of mass lower than both controls and the\n    fast-velocity responses lower.\n- id: fig5q-tm3-slo-rnai-t4-faster\n  statement: Speeding Tm3 by slo-RNAi makes T4 significantly more sensitive to fast bars.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 3; Figure 5O-Q\n  quote: Likewise, when Tm3 kernels were sped up by expressing slo -RNAi, T4 cells were significantly\n    more sensitive to bars moving at high speeds\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \"<\"\n    n: Tm3 > slo-RNAi 10 flies; controls Tm3/+ 11 and slo-RNAi/+ 12 flies\n  criterion: As fig5e-mi1-slo-t4-faster (center of mass higher, fast-velocity responses higher).\n- id: figs5-nd-near-zero\n  statement: T4 responses to null-direction motion stay near zero under every genetic manipulation,\n    and speeding Mi4 or CT1 does not strongly change them.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraphs 3 and 5; Figure S5F-K\n  quote: but in all cases, T4 responses to motion in the ND remained near zero, regardless of the\n    genetic manipulation\n  criterion: Method T, un-normalized mean ND and PD curves per genotype. \"Near zero\" has no stated\n    bound; the paper calls the circuit model's ND response at about 1/4 of its PD response \"larger\n    than the experimental ND responses\" (Results, A data-driven circuit model, paragraph 2), so the\n    bound is taken from that. Reproduced when, for every genotype of Figure S5F-K, the mean ND\n    response at every velocity is below 1/4 of that genotype's maximum mean PD response.\n- id: fig6-mi4-cac-t4-slower\n  statement: Speeding Mi4 by cac-RNAi significantly decreases T4 sensitivity to fast PD motion,\n    contrary to the predictions of both BL models.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 5; Figure 6A-D\n  quote: When we sped up Mi4 and CT1 by expressing cac -RNAi, we observed a significant decrease in\n    T4’s sensitivity to fast velocities moving in the PD\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \"<\"\n    n: Mi4 > cac-RNAi 8 flies; controls Mi4/+ 12 and cac-RNAi/+ 7 flies\n  criterion: As fig5e-mi1-slo-t4-faster, with the center of mass lower than both controls and the\n    fast-velocity responses lower.\n- id: fig6-ct1-cac-t4-slower\n  statement: Speeding CT1 by cac-RNAi significantly decreases T4 sensitivity to fast PD motion, a\n    functional role for CT1 in tuning T4.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 5; Figure 6E-H\n  quote: Our results show that manipulating CT1 channel expression and response timing alters the\n    tuning of T4.\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies, larger p of the two control comparisons\n    p: 0.05\n    p_relation: \"<\"\n    n: CT1 > cac-RNAi 7 flies; controls CT1/+ 11 and cac-RNAi/+ 7 flies\n  criterion: As fig5e-mi1-slo-t4-faster, with the center of mass lower than both controls and the\n    fast-velocity responses lower.\n- id: figs5-tnt-no-change\n  statement: Silencing Mi4 or CT1 with tetanus toxin does not change T4 tuning.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 6; Figure S5N-O\n  quote: Surprisingly, silencing Mi4 or CT1 with tetanus toxin did not result in changes in T4 tuning\n  statistics:\n  - test: Wilcoxon signed-rank tests across flies\n    p: 0.05\n    p_relation: \">\"\n    n: CT1 > TNT 7 and Mi4 > TNT 10 flies; controls CT1/+ 12, Mi4/+ 12, TNT/+ 7 flies\n  criterion: A claim of absence, judged by methods T and S (larger p of the two control comparisons)\n    on the per-fly center of mass. Reproduced when neither CT1 > TNT nor Mi4 > TNT differs with\n    p < 0.05; the shifts are reported either way.\n- id: figs5m-tnt-blocks-t4t5-behavior\n  statement: Expressing tetanus toxin in T4 and T5 reduces optomotor turning compared with both\n    genetic controls, verifying that the toxin acts.\n  source: Figure S5M\n  inferred: The legend gives the purpose of the experiment, not its result; the reduction is the\n    reading the purpose implies.\n  criterion: Behavioral analysis (Methods) with sinewave gratings of 25% contrast, wavelength 30\n    degrees, 0.25 to 32 Hz, 1 s epochs; turning averaged over the epoch and trials per fly, then over\n    flies; direction-signed turning taken as the mean of rightward and sign-flipped leftward\n    responses (standard choice). Reproduced when T4T5 > TNT (11 flies) turns less than T4T5/+ (15)\n    and TNT/+ (13) at the temporal frequency of each control's peak, by method S at p < 0.05.\n- id: figs6-other-stimuli\n  statement: With isolated bars, random checkerboards and sinusoidal gratings, the T4 tuning shifts\n    from CT1 > cac-RNAi and Mi1 > slo are qualitatively the same as with periodic bars; isolated bars\n    give tuning that peaks at slow speeds with smaller phenotypes.\n  source: Results, Excitatory and inhibitory input dynamics regulate T4 tuning to motion velocity,\n    paragraph 7; Figure S6C-O\n  quote: The shifts observed in T4 tuning in response to isolated moving bars, moving stochastic\n    patterns, and sinusoids were all qualitatively similar to the original measurements using\n    periodic bars ... The sensitivity to isolated moving bars was quite different from the others,\n    peaking at slow speeds and exhibiting small responses to fast stimuli\n  criterion: Method T with the stimuli of the Visual Stimuli table (isolated bars with the response\n    divided per passing bar; checkerboards 8 to 512 deg/s; gratings 0.25 to 16 Hz). Reproduced when\n    the center of mass moves lower for CT1 > cac-RNAi and higher for Mi1 > slo, against the mean of\n    both controls, for all three stimuli, the isolated-bar control curves peak at 8 or 16 deg/s, and\n    the isolated-bar center-of-mass shifts are the smallest of the three stimuli for each\n    manipulation. Significance by method S is reported, not required, as the text claims only a\n    qualitative match.\n- id: figs6-unnormalized-peaks\n  statement: The un-normalized mean peak dF/F of T4 PD responses to the other stimuli are as listed\n    in the Figure S6 legends.\n  source: Figure S6C, F, H, J, L, N legends\n  quote: Un-normalized, the mean DF/F peak responses of each genotype where 0.67 (T4T5 > GC6f,\n    CT1/+), 0.55 (T4T5 > GC6f, cac-RNAi/+), and 0.47 (T4T5 > GC6f, CT1 > cac-RNAi)\n  expected:\n  - {quantity: isolated bars, CT1/+, value: 0.67, tolerance: 0.067, unit: dF/F}\n  - {quantity: isolated bars, cac-RNAi/+, value: 0.55, tolerance: 0.055, unit: dF/F}\n  - {quantity: isolated bars, CT1 > cac-RNAi, value: 0.47, tolerance: 0.047, unit: dF/F}\n  - {quantity: isolated bars, Mi1/+, value: 0.33, tolerance: 0.033, unit: dF/F}\n  - {quantity: isolated bars, slo/+, value: 0.61, tolerance: 0.061, unit: dF/F}\n  - {quantity: isolated bars, Mi1 > slo, value: 1.1, tolerance: 0.11, unit: dF/F}\n  - {quantity: checkerboard, CT1/+, value: 0.65, tolerance: 0.065, unit: dF/F}\n  - {quantity: checkerboard, cac-RNAi/+, value: 0.48, tolerance: 0.048, unit: dF/F}\n  - {quantity: checkerboard, CT1 > cac-RNAi, value: 0.28, tolerance: 0.028, unit: dF/F}\n  - {quantity: checkerboard, Mi1/+, value: 0.88, tolerance: 0.088, unit: dF/F}\n  - {quantity: checkerboard, slo/+, value: 0.71, tolerance: 0.071, unit: dF/F}\n  - {quantity: checkerboard, Mi1 > slo, value: 1.0, tolerance: 0.1, unit: dF/F}\n  - {quantity: sinusoids, CT1/+, value: 1.0, tolerance: 0.1, unit: dF/F}\n  - {quantity: sinusoids, cac-RNAi/+, value: 0.90, tolerance: 0.09, unit: dF/F}\n  - {quantity: sinusoids, CT1 > cac-RNAi, value: 0.37, tolerance: 0.037, unit: dF/F}\n  - {quantity: sinusoids, Mi1/+, value: 0.83, tolerance: 0.083, unit: dF/F}\n  - {quantity: sinusoids, slo/+, value: 0.53, tolerance: 0.053, unit: dF/F}\n  - {quantity: sinusoids, Mi1 > slo, value: 1.5, tolerance: 0.15, unit: dF/F}\n  criterion: Method T before normalization. \"Mean peak\" is open; readings are (a) the maximum over\n    velocities of the mean (across flies) un-normalized PD curve, (b) the mean across flies of each\n    fly's maximum. Reproduced when, under one reading, at least 15 of the 18 values are within\n    tolerance; partially reproduced for 9 to 14.\n- id: figs7-mi4-cac-direction-kept\n  statement: With cac-RNAi in Mi4, T4 layer 1 ROIs still prefer progressive and layer 2 ROIs\n    regressive motion, so the direction preference does not reverse.\n  source: Figure S7A-C; Results, A data-driven circuit model, paragraph 3\n  quote: Expressing RNAi against cacophony in Mi4 does not switch the direction preference of the\n    progressive and regressive layers\n  criterion: Method T on T4T5 > GC6f, Mi4 > cac-RNAi flies (8), ROIs assigned to layers by the\n    edge-probe DSI sign. Reproduced when, at 16 deg/s and averaged over velocities, the mean response\n    of layer 1 ROIs to progressive bars exceeds that to regressive bars and the reverse holds for\n    layer 2, in the mean over flies.\n- id: disc-inhibitory-kernel-timing\n  statement: The peak of the deconvolved calcium kernels of CT1 and Mi4 is close to the ~150 ms peak\n    of inhibition measured electrophysiologically in T4, while the deconvolved excitatory kernels\n    are slower than the 80 ms excitation timescale.\n  source: Discussion, Using calcium indicators to measure dynamics in non-spiking cells, paragraph 1\n  quote: This peak response timing is similar to the dynamics of the deconvolved calcium kernels\n    measured in CT1 and Mi4 ... the excitatory inputs excited T4 on a timescale of 80 ms, which is\n    faster than the deconvolved calcium responses we measured\n  expected:\n  - quantity: peak time of the deconvolved wild-type Mi4 kernel\n    value: 150\n    tolerance: 33\n    unit: ms\n  - quantity: peak time of the deconvolved wild-type CT1 kernel\n    value: 150\n    tolerance: 33\n    unit: ms\n  criterion: Method K with deconvolution, mean kernel across wild-type flies. The 150 ms is from ref.\n    29, not these data. The tolerance is one kernel frame (1/30 s), since 10% of 150 ms contains no\n    frame time. Reproduced when both peaks are within tolerance and the deconvolved Mi1 and Tm3\n    peaks are later than 80 ms.\n- id: fig7d-model-wildtype\n  statement: The data-driven circuit model's PD tuning has a center of mass near 32 deg/s, and its\n    ND response is about 1/4 of its PD response, larger than measured ND responses.\n  source: Results, A data-driven circuit model qualitatively reproduces T4 velocity tuning,\n    paragraph 2; Figure 7D\n  quote: The model’s PD response center of mass was ~32°/s, while its ND response was ~1/4 the\n    amplitude of its PD response, larger than the experimental ND responses\n  expected:\n  - quantity: model PD center of mass\n    value: 32\n    tolerance: 3.2\n    unit: deg/s\n  - quantity: model ND to PD response ratio\n    value: 0.25\n    tolerance: 0.025\n  criterion: Method M with Mi9, Mi1, Tm3 and Mi4 (gCT1 0) and wild-type kernels. The ratio is open;\n    readings are (a) ND maximum over PD maximum, (b) mean ND over mean PD across sampled velocities.\n    Reproduced when the center of mass and, under one reading, the ratio are within tolerance, and\n    the model ratio exceeds the measured ratio of figs5-nd-near-zero.\n- id: fig7fh-model-excitatory-shifts\n  statement: In the circuit model, the Mi1 > slo and Tm3 > slo-RNAi kernels shift sensitivity to\n    faster velocities, and the Mi1 > slo-RNAi and Tm3 > slo kernels to slower ones, matching the\n    experiments.\n  source: Results, A data-driven circuit model, paragraph 2; Figure 7E-H\n  quote: In the model, the faster kernel of Mi1 > slo shifted the model’s sensitivity toward faster\n    velocities, while the Mi1 > slo -RNAi kernel shifted the sensitivity to slower velocities ...\n    shifted the model’s sensitivity to slower and faster velocities, respectively\n  criterion: Method M (three-input model), replacing one kernel at a time. Reproduced when the PD\n    center of mass moves in the stated direction for all four manipulations; partially reproduced\n    for two or three.\n- id: fig7jl-model-reversal\n  statement: In the three-input model, replacing the Mi4 kernel with Mi4 > cac-RNAi, or using CT1 as\n    the delayed inhibitory input with the CT1 > cac-RNAi kernel, reverses the model's direction\n    preference, which the T4 data do not show.\n  source: Results, A data-driven circuit model, paragraph 3; Figure 7I-L\n  quote: the model’s direction preference reversed, so that the response to periodic light bars\n    moving in the former ND was greater than the response to those in the former PD ... also caused\n    the model to reverse its direction preference\n  criterion: Method M, three-input model, with the Mi4 > cac-RNAi kernel in the Mi4 slot, and with\n    the CT1 then the CT1 > cac-RNAi kernel in that slot. Reproduced when, for both manipulated\n    kernels, the mean ND response over velocities exceeds the mean PD response while it does not\n    for the wild-type kernel in the same slot.\n- id: fig7op-parallel-model-excitatory\n  statement: The model with parallel Mi4 and CT1 inhibition has tuning like the three-input model\n    and responds to the Mi1 and Tm3 kernel manipulations as before.\n  source: Results, A data-driven circuit model, paragraph 4; Figure 7M-P\n  quote: this model architecture produced a velocity tuning curve that qualitatively resembled that\n    of the previous model ... Similarly, adding the parallel, delayed inhibitory input did not\n    change the model’s response to perturbations of the Mi1 or Tm3 inputs\n  criterion: Method M with g_inh 0.3 (Mi9 + (Mi4 + CT1)/2) (the code's gMi4 = gCT1 = 0.15).\n    Reproduced when the wild-type PD center of mass is within 10% of the three-input model's and\n    the four shifts of fig7fh-model-excitatory-shifts keep their directions.\n- id: fig7qr-parallel-model-inhibitory\n  statement: In the parallel-inhibition model, Mi4 > cac-RNAi or CT1 > cac-RNAi kernels keep the\n    direction preference and shift sensitivity to slower velocities, matching the direction of the\n    T4 changes.\n  source: Results, A data-driven circuit model, paragraph 4; Figure 7Q-R\n  quote: this model’s direction preference remained intact ... In both cases, the model’s\n    sensitivity shifted towards slower velocities\n  criterion: Method M, parallel model, replacing one inhibitory kernel at a time. Reproduced when, for\n    both, the mean PD response exceeds the mean ND response and the PD center of mass is lower than\n    with wild-type kernels.\n- id: fig7-model-shifts-smaller\n  statement: The circuit model's tuning shifts are smaller than those measured in T4.\n  source: Results, A data-driven circuit model, paragraph 2; Discussion, Manipulating single neuron\n    type response dynamics, paragraph 2\n  quote: First, the magnitude of the tuning curve shifts for different genetic manipulations tended\n    to be much smaller in the model than in the T4 measurements\n  depends_on:\n  - fig5e-mi1-slo-t4-faster\n  - fig5m-tm3-slo-t4-slower\n  - fig5q-tm3-slo-rnai-t4-faster\n  - fig6-mi4-cac-t4-slower\n  - fig6-ct1-cac-t4-slower\n  criterion: Shift measured as the change in log2 center of mass; experimental shift is the mean over\n    manipulated flies minus the mean over both controls' flies (method T), model shift as in\n    fig7fh-model-excitatory-shifts and fig7qr-parallel-model-inhibitory (parallel model).\n    Reproduced when the model shift is smaller in magnitude for at least four of the six\n    manipulations of Figures 5 and 6 (\"tended to be\").\n- id: figs7-model-robustness\n  statement: The model's qualitative shifts hold across deconvolution time constants and with\n    synthetic filters; reducing Mi4 or CT1 amplitude alone shifts tuning the opposite way; silencing\n    Mi4 or CT1 shifts model sensitivity to higher velocities, unlike the experiments.\n  source: Results, A data-driven circuit model, paragraph 5; Figure S7D-X\n  quote: altering the deconvolution time constant used to generate the data-driven kernels did not\n    alter the qualitative shifts in the model’s tuning ... Tuning shifts remained consistent when we\n    replaced the data-driven kernels with synthetic high- and lowpass filters ... including only the\n    reduction in amplitude in Mi4 or CT1 kernels, without changing the timing, resulted in T4\n    tuning changes in the opposite direction of our experiments ... Silencing Mi4 or CT1 in the\n    model caused the model sensitivity to shift to higher velocities\n  criterion: Method M. (1) Deconvolution with 200, 250 and 300 ms (the code's three filter files;\n    the Methods name no values): the center-of-mass shift directions of fig7fh and fig7qr hold at\n    each. (2) Synthetic filters (Methods, Synthetic filters; time constants 75, 150, 225 ms from\n    Figure S7I-M): faster excitatory filters move the center of mass higher, and in the parallel\n    model a 75 ms highpass PD-side inhibitory filter moves it lower. (3) Mi4 gain scaled from 0 to 4\n    times its value (Methods): lower gain gives a higher center of mass. (4) Mi4 or CT1 output set to\n    zero: the center of mass rises. Reproduced when all four hold; partially when two or three do.\n- id: figs7-bl-inhibitory-rise\n  statement: In a BL model, a faster-rising inhibitory kernel shifts the PD response to peak at\n    slightly slower velocities, like the circuit model and the data.\n  source: Results, A data-driven circuit model, paragraph 6; Figure S7N-P\n  quote: In this model, when the kernel was made to rise faster, responses shifted to peak at slightly\n    slower PD velocities\n  criterion: Model B with the inhibitory kernel p (t/tau1^2) e^(-t/tau1) + (1 - p)(t/tau2^2)\n    e^(-t/tau2), p = 0, 0.1, 0.2, tau1 15 ms, tau2 100 ms; excitatory kernel p = 0, tau2 40 ms;\n    A = 2 (Methods; the code agrees). Reproduced when the PD center of mass falls as p rises from 0\n    to 0.2.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import re
p='gonzalez-suarez-2022.yaml'
s=open(p).read()
s=re.sub(r"\{quantity: ([^,]+, [^,]+), value",lambda m:'{quantity: "%s", value'%m.group(1),s)
open(p,'w').write(s)
import yaml
d=yaml.safe_load(open(p))
print(len(d['claims']))
# check plain scalars for ': '
for line in open(p):
    if line.lstrip().startswith('#'): continue
    body=line.split(': ',1)[1] if re.match(r"\s*-?\s*[a-z_]+: ",line) else line
    if ': ' in body and '{' not in body and not body.strip().startswith('"'): print('COLON',line.rstrip())
    if '—' in line or 'rather' in line: print('BAD',line.rstrip())
EOF
cd .. && python tools/claims_check.py claims/gonzalez-suarez-2022.yaml paper/10.1016-j.cub.2022.06.075.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
p='gonzalez-suarez-2022.yaml'
s=open(p).read()
s=s.replace("the Methods name no values): the center-of-mass","the Methods name no values), the center-of-mass")
open(p,'w').write(s)
EOF
grep -n "[^ ]: [^ ]" gonzalez-suarez-2022.yaml | grep -v "^[0-9]*:#" | grep -v "^[0-9]*: *-\? *[a-z_]*: " | head; cd .. && python tools/claims_check.py claims/gonzalez-suarez-2022.yaml paper/10.1016-j.cub.2022.06.075.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import re
p='gonzalez-suarez-2022.yaml'
for i,line in enumerate(open(p),1):
    if line.lstrip().startswith('#') or line.lstrip().startswith('- {'): continue
    m=re.match(r"\s*(- )?[a-z_]+: ",line)
    body=line[m.end():] if m else line
    if ': ' in body.rstrip()+' ' and not body.startswith('"'): print(i,line.rstrip())
EOF
```

```
113 dataset:
117 claims:
201   statistics:
215   statistics:
228   statistics:
240   statistics:
263   statistics:
279   statistics:
317   statistics:
346   statistics:
359   statistics:
372   statistics:
384   statistics:
409   expected:
424   statistics:
442   statistics:
458   statistics:
471   statistics:
496   statistics:
510   statistics:
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'EOF'
p='claims/gonzalez-suarez-2022.yaml'
s=open(p).read()
s=s.replace("Figure S7I-M): faster excitatory","Figure S7I-M), faster excitatory").replace("times its value (Methods): lower gain","times its value (Methods), lower gain")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/gonzalez-suarez-2022.yaml paper/10.1016-j.cub.2022.06.075.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && sed -i 's/^    zero: the center of mass rises/    zero, the center of mass rises/' claims/gonzalez-suarez-2022.yaml && grep -nE "^\s{4,}[a-z_A-Z0-9]+: " claims/gonzalez-suarez-2022.yaml | grep -vE "^\s*[0-9]+:\s+(- )?(test|p|p_relation|n|about|quantity|value|tolerance|unit|statistic|corrected):" ; python tools/claims_check.py claims/gonzalez-suarez-2022.yaml paper/10.1016-j.cub.2022.06.075.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "rather\|—" claims/gonzalez-suarez-2022.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/gonzalez-suarez-2022.yaml'));c=d['claims']
print(sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c))"; git status --short
```

```
18 45 4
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
?? claims/gonzalez-suarez-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/gonzalez-suarez-2022.yaml`, and the quote checker passes it: 45 claims, 44 quotes, 18 statistical values, 0 problems. Nothing is committed.

**Text read**
- **Main text:** the PMC author manuscript (PMC9474608), with the Results, Discussion, STAR Methods and main figure legends.
- **Supplement:** the publisher's mmc1.pdf (legends of Figures S1 to S7), as extracted text. I did not open the supplement PDF.
- **Code:** github.com/ClarkLabCode/TimingModels at commit 100bb2f. It holds only the modelling: the lowpass and rise-time Barlow-Levick models, the circuit model, and averaged kernel files deconvolved at 200, 250 and 300 ms. There is no code for imaging analysis, and none for the pure-delay model.
- **Dataset:** titled "Drosophila visual neural responses to stochastic stimuli", with the paper's summary as its description.

**Claims**
- 45 claims. 44 have a quote; one (Figure S5M) is `inferred`, because the legend gives only what the experiment was for, not its result.
- 18 have statistics, 4 have expected values, and all 45 have a criterion.
- The claims cover the model predictions (Figures 1, 7, S1, S7), the kernel ordering and the effect of each ion-channel manipulation on kernels (Figures 2 to 4, S1 to S5), and the T4 tuning shifts (Figures 5, 6, S5, S6). They also cover the Discussion's comparison with the ~150 ms and 80 ms timings from electrophysiology.
- Shared methods are written out once in the opening comment: K (kernels), T (T4 tuning), S (statistics), M (circuit model) and B (Barlow-Levick models).

**Details left open, and the readings named**
- **Test name:** the legends say "Wilcoxon signed-rank tests across flies", but the groups are separate flies of unequal size, so a paired test can't be run. Readings: (a) rank-sum (Mann-Whitney), the main one; (b) signed-rank against the control median.
- **Which T4 measures were tested:** the significance stars in Figures 5 and 6 can't be seen. Readings: (a) per-fly center of mass; (b) normalized response at 128, 256 and 512 °/s.
- **Kernel extraction:**
  - Kernel length: 1 s or 2 s.
  - Aligning ~13 Hz imaging with the 30 Hz stimulus: interpolate responses, or use each frame's stimulus history.
  - Half-fall time: timed from lag 0 or from the peak, at frame resolution or interpolated.
  - ROI-selection threshold: cited to an earlier paper and not given.
- **Deconvolution:** the Methods' recurrence with α = 0.8 is the main reading; the code's Fourier-space division (or its pre-deconvolved kernel file) is a variant.
- **ESI and DSI formulas** (cited to earlier papers): computed on mean or on peak edge responses.
- **Combining T4 layers:** average the two layer curves, or pool ROIs.
- **Measure of kernel speed** for the Mi1/Tm3/Mi4 ordering and the "effect size" of the Figure S2 screen: half-rise, peak or half-fall time.
- **"Mean peak" dF/F in Figure S6:** the peak of the mean curve, or the mean of each fly's peak.
- **Model ND/PD ratio:** ratio of maxima, or ratio of means.
- **"Near zero" ND responses:** the bound is taken from the paper's own statement that a model ND response of about 1/4 of PD is larger than the measured ones.
- **Barlow-Levick weight A:** the Methods give 6 for Figure 1; the code uses 2. A = 6 is the main reading and A = 2 a variant.
- **Pure-delay model:** whether the moving point is periodic or isolated. Both are run.
- **Two parameters taken from the code** because the Methods give no values: reversal potentials +60 and −30, and deconvolution constants 200, 250 and 300 ms.

**Missing**
- No PDF of the main text, so Figures 1 to 7 could not be looked at. Which panels and velocities are significant in Figures 3 to 6 is unknown, and the criteria allow for it. The Methods and supplement are present, so I did not stop.
- No imaging-analysis code is linked.
- The paper's fly counts disagree between figures in several places (for example, the Mi1/+ T4 control is 36 flies in Figure 5D and 43 in Figure S5F). These are listed in the opening comment.

## End of run

32 turns, 6 minutes, $2.74 at API prices, result: success.
