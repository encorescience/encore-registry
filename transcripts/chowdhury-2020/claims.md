# chowdhury-2020 · claims · run 52125133572

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -80; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/chowdhury-2020.yaml"
}
```

```
1	# Claims for Chowdhury, Glaser & Miller (2020) on dandiset 000127.
2	# Source: the paper's Results and figure captions (open access).
3	# Quotes added 2026-10-19 from the full text; statistics added 2026-10-19 from the full text.
4	schema_version: 2
5	dataset:
6	  archive: dandi
7	  id: "000127"
8	paper: doi:10.7554/elife.48198
9	claims:
10	- id: fig4-whole-arm-fits-better
11	  statement: In the two-workspace experiment, the whole-arm model predicted neural activity
12	    better than the hand-only model for 238 of 288 neurons, with no significant difference for
13	    the other 50.
14	  source: Figure 4
15	  quote: Of the 288 neurons recorded across the 8 sessions, 238 were significantly better predicted
16	    by the whole-arm model than the hand-only model, and for the other 50, there was no significant
17	    difference
18	- id: fig5-consistent-across-workspaces
19	  statement: A whole-arm model trained on both workspaces explained as much neural variance as
20	    models trained within a single workspace.
[... 74 more lines not kept]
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
ls -la paper; cat papers/datasets/chowdhury-2020.yaml; ls papers/author-notes questions 2>/dev/null | grep -i chowd; sed -n 1,330p paper/10.7554-elife.48198.txt | cut -c1-6000 | head -c 95000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -120; ls schema* docs; grep -ln "^  datasets:" claims/*.yaml | head -5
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

[... 123 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.48198.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -60 claims/anderson-2025.yaml; cat docs/archives.md | head -80; ls docs/agents; git log --oneline | head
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
[... 484 more lines not kept]
```

**Agent**

The text is complete, with Methods, Appendix 1 and the reporting form. Next is the code the paper links to.

**Agent calls Bash**

```bash
cat docs/agents/claims.md | head -60; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/raeedcho/s1-kinematics.git; cd s1-kinematics && git log --oneline | head -5; git checkout -q e6363cf && git log -1 --format='%H %ad'; git submodule status; git ls-files | grep -v -i '\.png\|\.fig$' | head -150; cat README*
```

```
You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

{existing}

Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.

Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

Run every command in the foreground and wait for it to finish.
ef
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000127/ | head -c 1500; echo; curl -s https://api.dandiarchive.org/api/dandisets/000127/versions/ | head -c 1500; echo; curl -s 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nk98sf7q7' | head -c 6000; cd - >/dev/null; grep -rn "000127" targets/dandisets.json | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat actpas_analysis.m lib/lib-active-passive/actpasSep.m; cat .gitmodules
```

```
<persisted-output>
Output too large (61.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/432e1023-f830-441b-9ace-3f753a185c43/tool-results/bfnkahzwt.txt

Preview (first 2KB):
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% actpas_analysis - 
%%      script to run active-passive task analyses in manuscript
%%      and plot out relevant details
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%% Set up meta info
    if ispc
        dataroot = 'G:\raeed';
    else
        dataroot = '/data/raeed';
    end
    
    datadir = fullfile(dataroot,'project-data','limblab','s1-kinematics','td-library');
    file_info = dir(fullfile(datadir,'*COactpas*.mat'));
    filenames = horzcat({file_info.name})';
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat twoworkspace_analysis.m
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/432e1023-f830-441b-9ace-3f753a185c43/tool-results/biio3093g.txt

Preview (first 2KB):
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% twoworkspace_analysis - 
%%      script to perform the two workspace analyses.
%%      Note: this script is essentially split into two parts:
%%      The first part fits the encoder models using cross-validation
%%      while the second part plots the results. This segregation is
%%      for ease of use, as the cross-validation can take a significant
%%      amount of time.
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%% Set up meta info and load trial data
    if ispc
        dataroot = 'G:\raeed\';
    else
        dataroot = '/data/raeed/';
    end
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat lib/compareEncoderMetrics.m lib/crossval_errorbars.m lib/lib-two-workspace/analyzeTRT.m; git diff --stat e6363cf efedb43
```

```
function [winners,model_pairs] = compareEncoderMetrics(metric_table,params)
    % comareEncoderPR2 - get outcomes of all pairwise model comparisons
    % with a bonferroni correction and cross-validation resampling correction
    % Inputs:
    %   metric_table - table of metric to compare models on
    %   params - parameters struct
    %       .models - names of models in cell array
    %       .model_pairs - paired names of models to compare (default: do all pairwise comparisons)
    %       .alpha - alpha value to test at (before corrections) Default: 0.05
    %       .bonferroni_correction - correction factor to apply to alpha for statistical testing
    %           (default: number of model comparisons)
    %       .postfix - postfix of models in metric_table
    %       .num_repeats - number of repeats in crossvalidation
    %           (default is to infer from metric_table)
    %       .num_folds - number of folds in crossvalidation
    %           (default is to infer from metric_table)

    models = {};
    model_pairs = {};
    alpha = 0.05;
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics/lib/lib-two-workspace; cat calculateEncoderPDShiftVAF.m calculateEncoderTuningCorr.m calculatePDShiftTables.m mwEncoders.m; curl -s https://api.dandiarchive.org/api/dandisets/000127/versions/0.220113.0359/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['description'],d.get('relatedResource'))"; curl -s 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nk98sf7q7' | python3 -c "import json,sys,re;d=json.load(sys.stdin);print(re.sub('<[^>]+>','',d['usageNotes']));print(d.get('versionNumber'),d.get('publicationDate'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 25,420p $TMPDIR/code/s1-kinematics/actpas_analysis.m
```

**Agent calls Bash**

```bash
sed -n 420,900p $TMPDIR/code/s1-kinematics/actpas_analysis.m
```

```
session_colors = [...
        102,194,165;...
        252,141,98;...
        141,160,203]/255;

%% Loop through trial data files to clean them up
    trial_data_cell = cell(1,length(filenames));
    for filenum = 1:length(filenames)
        %% load and preprocess data
        td = load(fullfile(datadir,[filenames{filenum}]));
    
        % rename trial_data for ease
        td = td.trial_data;
    
        % first process marker data
        % find times when markers are NaN and replace with zeros temporarily
        for trialnum = 1:length(td)
            markernans = isnan(td(trialnum).markers);
            td(trialnum).markers(markernans) = 0;
            td(trialnum) = smoothSignals(td(trialnum),struct('signals','markers'));
[... 376 more lines not kept]
```

```
avg_pR2.(strcat(model_pairs{pairnum,2},'_eval'))(no_winner),...
                    [],session_colors(sessionnum,:))
                scatterlims(...
                    [-0.4 0.6],...
                    [-0.4 0.6],...
                    avg_pR2.(strcat(model_pairs{pairnum,1},'_eval'))(~no_winner),...
                    avg_pR2.(strcat(model_pairs{pairnum,2},'_eval'))(~no_winner),...
                    [],session_colors(sessionnum,:),'filled')
            end

            % make axes pretty
            set(gca,'box','off','tickdir','out')
            axis image
            if monkeynum ~= 1 || pairnum ~= 1
                set(gca,'box','off','tickdir','out',...
                    'xtick',[],'ytick',[])
            end
            xlabel(sprintf('%s pR2',getModelTitles(model_pairs{pairnum,1})))
            ylabel(sprintf('%s pR2',getModelTitles(model_pairs{pairnum,2})))
        end
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/s1-kinematics/lib/lib-active-passive/actpasSep.m; sed -n 900,1400p $TMPDIR/code/s1-kinematics/actpas_analysis.m
```

**Agent calls Bash**

```bash
sed -n 38,330p $TMPDIR/code/s1-kinematics/twoworkspace_analysis.m
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/432e1023-f830-441b-9ace-3f753a185c43/tool-results/bhaj9kz45.txt

Preview (first 2KB):
function results = actpasSep(td_bin,params)

    %% set up model variables
        num_folds = 5; % 5 is default number of folds, no need to pass in
        num_repeats = 20; % 20 is default number of repeats, no need to pass in
        crossval_lookup = []; % table with columns for crossvalID and trialID (to replicate a crossval split from a previous run)
        num_musc_pcs = 5;
        num_pcs = 5; % number of PCs to train LDA on
        model_type = 'glm';
        model_aliases = {'ext','handelbow'};
        neural_signals = 'S1_FR';
        which_units = 'all'; % replace with a list of indices for which units to use for separability
        unit_guide = td_bin.S1_unit_guide;
        get_margins = false;
        do_population_stuff = false;
        assignParams(who,params);
[... 23 more lines not kept]
```

```
166,216,84]/255;
    session_colors = [...
        102,194,165;...
        252,141,98;...
        141,160,203]/255;

%% Loop through trial data files to clean up
    trial_data_cell = cell(1,length(filenames));
    for filenum = 1:length(filenames)
        %% Load data
        td = load(fullfile(datadir,[filenames{filenum}]));
    
        % rename trial_data for ease
        td = td.trial_data;

        % first process marker data
        % find times when markers are NaN and replace with zeros temporarily
        for trialnum = 1:length(td)
            markernans = isnan(td(trialnum).markers);
            td(trialnum).markers(markernans) = 0;
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p $TMPDIR/code/s1-kinematics/twoworkspace_analysis.m
```

```
'minFR',minFR,...
                            'unroll',true,...
                            'color',cond_colors(spacenum,:),...
                            'curve_colname',sprintf('%s_velCurve','S1_FR'),...
                            'pd_colname',sprintf('%s_velPD','S1_FR'),...
                            'plot_ci',false))
                    title(strcat('Neuron ',num2str(neurons_to_plot(neuronnum,:))))

                    % plot out modeled tuning curves
                    for modelnum = 1:length(models_to_plot)
                        subplot(length(models_to_plot)+1,num_neurons,modelnum*num_neurons+neuronnum)
                        plotTuning(temp_table,...
                            struct('maxFR',maxFR,...
                                'minFR',minFR,...
                                'unroll',true,...
                                'color',cond_colors(spacenum,:),...
                                'curve_colname',sprintf('%s_velCurve',models_to_plot{modelnum}),...
                                'pd_colname',sprintf('%s_velPD',models_to_plot{modelnum}),...
                                'plot_ci',false))
                        title(getModelTitles(models_to_plot{modelnum}),'interpreter','none')
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,600p $TMPDIR/code/s1-kinematics/lib/lib-active-passive/actpasSep.m | cut -c1-220 | head -c 29000
```

```
% need to drop a muscle: for some reason, PCA says rank of muscle kinematics matrix is 38, not 39.
                % PCAparams_vel = struct('signals',{{'opensim',find(contains(td(1).opensim_names,'_muscVel') & ~contains(td(1).opensim_names,'tricep_lat'))}},...
                %                     'do_plot',true);
                PCAparams_vel = struct('signals','muscle_vel', 'do_plot',false);
                [td_bin,~] = dimReduce(td_bin,PCAparams_vel);
                glm_params{modelnum} = struct('model_type',model_type,...
                                        'model_name',[model_aliases{modelnum} '_model'],...
                                        'in_signals',{{'muscle_len_pca',1:num_musc_pcs;'muscle_vel_pca',1:num_musc_pcs}},...
                                        'out_signals',neural_signals);
            case 'ext'
                markername = 'Marker_3';
                [point_exists,marker_hand_idx] = ismember(strcat(markername,'_',{'x','y','z'}),td_bin(1).marker_names);
                assert(all(point_exists),'Hand marker does not exist?')
                glm_params{modelnum} = struct(...
                    'model_type',model_type,...
                    'model_name',[model_aliases{modelnum} '_model'],...
                    'in_signals',{{'markers',marker_hand_idx;'marker_vel',marker_hand_idx}},...
                    'out_signals',neural_signals);
            case 'handle_ext'
                glm_params{modelnum} = struct(...
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; git config -f .gitmodules -l; cd ..; git clone -q $(git -C s1-kinematics config -f .gitmodules submodule.lib/TrialData.url | sed 's#[removed: an e-mail address]:#https://github.com/#') TrialData; cd TrialData && git checkout -q 57510b9b4686432923559cb19301fd4e296dc0ed && git log -1 --format='%H %ad'; for f in getTDClassicalPDs getTuningCurves getModel evalModel smoothSignals smooth_data getDifferential removeBadNeurons getMoveOnsetAndPeak compute_pseudo_R2 binTD addFiringRates getNorm; do find . -name "$f.m"; done
```

```
submodule.lib/TrialData.path=lib/TrialData
submodule.lib/TrialData.url=https://github.com/limblab/TrialData.git
submodule.lib/circ-toolbox.path=lib/circ-toolbox
submodule.lib/circ-toolbox.url=https://github.com/raeedcho/circ-toolbox.git
submodule.lib/matlab-linspecer.path=lib/matlab-linspecer
submodule.lib/matlab-linspecer.url=https://github.com/raeedcho/matlab-linspecer.git
submodule.lib/neuron-table.path=lib/neuron-table
submodule.lib/neuron-table.url=https://github.com/raeedcho/neuron-table.git
submodule.lib/matlab-colors.path=lib/matlab-colors
submodule.lib/matlab-colors.url=https://github.com/raeedcho/matlab-colors.git
57510b9b4686432923559cb19301fd4e296dc0ed Wed Aug 7 14:06:12 2019 -0400
./Analysis/getModel.m
./Analysis/evalModel.m
./Tools/smoothSignals.m
./util/smooth_data.m
./Tools/getDifferential.m
./Tools/removeBadNeurons.m
./Tools/getMoveOnsetAndPeak.m
./util/compute_pseudo_R2.m
./Tools/binTD.m
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for r in neuron-table circ-toolbox; do git clone -q https://github.com/raeedcho/$r.git; done; cd neuron-table && git checkout -q e7cddb45079784f4ad8d5e4d4f0f03619c3d4880; ls; cd ../TrialData; cat Analysis/getModel.m | grep -v '^ *%' | head -230; grep -v '^ *%' util/compute_pseudo_R2.m util/smooth_data.m -h
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rln "getTDClassicalPDs\|function.*getTuningCurves" --include=*.m . ; F=$(find . -name 'getTDClassicalPDs.m'); cat $F; cat $(find . -name 'getTuningCurves.m'); cat $(find . -name neuronAverage.m)
```

```
README.md
comparePDClouds.m
comparePDs.m
compareTuning.m
getNTidx.m
getPDsFromWeights.m
getTDClassicalPDs.m
getTDModelWeights.m
getTDPDs.m
getTuningCurves.m
getTuningHull.m
irisPlot.m
makeNeuronTableStarter.m
neuronAverage.m
plotTuning.m
plotWeightClouds.m
function [trial_data,model_info] = getModel(trial_data,params)
model_type    =  '';
model_name    =  'default';
in_signals    =  {}; % {'name',idx; 'name',idx};
[... 261 more lines not kept]
```

```
./s1-kinematics/lib/lib-two-workspace/mwEncoders.m
./s1-kinematics/lib/lib-two-workspace/analyzeTRT.m
./neuron-table/getTDClassicalPDs.m
./neuron-table/getTuningCurves.m
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% function pdTable = getTDClassicalPDs(trial_data,params)
%
%   Gets PD table for given out_signal. You need to define the out_signal
% and move_corr parameters at input. This computes the PD with a circular
% mean of the direction of move_corr, weighted by the firing rate.
%
% INPUTS:
%   trial_data : the struct
%   params     : parameter struct
%       .out_signals  : which signals to calculate PDs for
%       .out_signal_names : names of signals to be used as signalID pdTable
%                           default - empty
%       .in_signals   : which signals to calculate PDs on
%                           note: each signal must have only two columns for a PD to be calculated
%                           default - 'vel'
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/TrialData; cat Analysis/evalModel.m | sed -n 1,260p; cat Tools/removeBadNeurons.m Tools/getMoveOnsetAndPeak.m Tools/smoothSignals.m Tools/getDifferential.m
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/432e1023-f830-441b-9ace-3f753a185c43/tool-results/b1a3300n3.txt

Preview (first 2KB):
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% function metric = evalModel(trial_data,params)
%
%   Evaluates quality of model fit. Input trial_data must have
% recognizable field added to use for the predictions. You need to have the
% model_type, model_name, and out_signals parameters defined at input, as
% well as the eval_metric input.
%
% INPUTS:
%   trial_data : the struct
%   params     : parameter struct
%       .model_type   : which type of model from getModel (e.g. 'glm')
%       .out_signals  : which output signal is predicted by model_name
%       .model_name   : string name of model to evaluate
%                         OR {'NAME1','NAME2'} to do relative metric of 2 rel to 1
%       .trial_idx    : trials to evaluate. Ways to use:
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/TrialData; grep -v '^ *%' Analysis/evalModel.m | sed -n 1,150p; grep -v '^ *%' Tools/removeBadNeurons.m; grep -v '^ *%' Tools/getMoveOnsetAndPeak.m
```

```
function metric = evalModel(trial_data,params)
model_type       =  '';
out_signals      =  [];
model_name       =  [];
trial_idx        =  [1 length(trial_data)];
eval_metric      =  '';
block_trials     =  false;
num_boots        =  0;
td_fn_prefix     =  '';    % prefix for fieldname
verbose          =  false;
if nargin > 1, assignParams(who,params); end % overwrite parameters
possible_metrics = {'pr2','vaf','r2','r'};
trial_data  =  check_td_quality(trial_data);
if isempty(td_fn_prefix), td_fn_prefix = model_type; end
if isempty(model_type), error('Unknown model type.'); end
if isempty(out_signals), error('Need to provide output signal'); end
if isempty(model_name), error('No model_name provided'); end
if isempty(eval_metric), error('Must provide evaluation metric.'); end
if iscell(model_name) && length(model_name) == 2 % we are doing relative metric
    if size(trial_data(1).([td_fn_prefix '_' model_name{1}]),2) ~= size(trial_data(1).([td_fn_prefix '_' model_name{2}]),2)
[... 1257 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/TrialData; for f in smoothSignals getDifferential addFiringRates binTD; do echo "== $f"; grep -v '^ *%' Tools/$f.m; done; cd ../s1-kinematics; git show efedb43:README.md | sed -n 10,90p; git diff e6363cf efedb43 -- twoworkspace_analysis.m actpas_analysis.m; cat plotRFMaps.m lib/lib-array-map/getRFDistalnessTable.m
```

```
== smoothSignals
function trial_data = smoothSignals(trial_data,params)
signals         =  []; 
width           =  0.05;
calc_rate       =  false;
field_extra     =  '';   % if empty, defaults to input field name(s)
do_smoothing    =  true; % will just return trial_data if this is false
verbose = false;
if nargin > 1
    if ~isstruct(params) % must be a signals input
        signals = params;
    else % overwrite defaults
        assignParams(who,params);
    end
end 

if isfield(params,'kernel_SD')
    warning('smoothSignals changed!!! the kernel_SD input is now called width. it looks like you passed in kernel_SD. Change it to width.');
    width = params.kernel_SD;
end
[... 389 more lines not kept]
```

**Agent**

The code settles most of the Methods' open details: markers, smoothing, exclusions and onset. Next I'll look at the figures whose values the text doesn't give (4 to 11 and the appendix).

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p figs; curl -s -A "Mozilla/5.0" "https://api.elifesciences.org/articles/48198" -o figs/art.json -w '%{http_code}\n'; python3 - <<'E'
import json,os,re
s=open(os.environ['TMPDIR']+'/figs/art.json').read()
u=sorted(set(re.findall(r'https:[^"]*iiif[^"]*?(?:fig|app)[^"]*?\.(?:tif|jpg)',s.replace('\\/','/'))))
print(*u,sep='\n'); print(len(s))
E
sed -n 1,200p $TMPDIR/code/s1-kinematics/lib/lib-array-map/plotArrayMap.m | grep -n "fitlm\|coefTest\|pval\|linmodel"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; for f in app1-fig1 app1-fig2 app1-fig3 fig1 fig5 fig7 fig8 fig9 fig10 fig11; do curl -s -A "Mozilla/5.0" "https://iiif.elifesciences.org/lax/48198%2Felife-48198-$f-v1.tif/full/1200,/0/default.jpg" -o $f.jpg -w "$f %{http_code} %{size_download}\n"; done; pwd
```

Result: the fetched text is not kept.

**Agent**

The image server refused with 406. I'll check which URL form the article's own JSON uses, and drop the browser-style user agent I had set, since I don't need to look like a browser.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; grep -o '"uri": *"[^"]*fig11[^"]*"' art.json | head; grep -o '"source": *{[^}]*fig11[^}]*}' art.json | head -3; for s in "full/1200,/0/default.jpg" "full/full/0/default.jpg"; do curl -s "https://iiif.elifesciences.org/lax/48198%2Felife-48198-fig11-v1.tif/$s" -o t.jpg -w '%{http_code} %{content_type} %{size_download}\n'; done; curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC6977965" | head -c 3000
```

Result: the fetched text is not kept.

**Agent**

With an honest user agent the images are served normally.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; for f in app1-fig1 app1-fig2 app1-fig3 fig1 fig5 fig6 fig7 fig8 fig9 fig10 fig11; do curl -s "https://iiif.elifesciences.org/lax/48198%2Felife-48198-$f-v1.tif/full/1200,/0/default.jpg" -o $f.jpg -w "$f %{http_code} %{size_download}\n"; done; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig8.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig9.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig10.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig11.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/app1-fig1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/app1-fig2.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/app1-fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig1.jpg"
}
```

Result: no output.

**Agent**

The paper is complete and the code answers most open details, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/chowdhury-2020.yaml <<'EOF'
# Claims for Chowdhury, Glaser & Miller (2020), "Area 2 of primary somatosensory cortex encodes
# kinematics of the whole arm", eLife 9:e48198, doi:10.7554/elife.48198, tested on DANDI:000127 and
# DRYAD:nk98sf7q7.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader). It brings an earlier file, read
# from the Results and legends, up to that protocol; the ids of its ten claims are kept.
#
# Text read. The version of record, paper/10.7554-elife.48198.txt (Europe PMC, PMC6977965), with main
# text, legends, Methods, Appendix 1, decision letter and author response, and its one supplement
# file, the transparent reporting form. Figures 1, 5, 7 to 11 and Appendix 1 figures 1 to 3 were
# opened at the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions and versions. No file list, file or data was opened.
#
# Data the paper used. Three rhesus macaques (C, H, L), a 96-channel Utah array in the arm area of
# area 2, spikes sorted offline into putative single units.
# - Two-workspace experiment, 8 sessions (3 of C, 3 of H, 2 of L), 288 neurons counted per session.
#   Each trial is a short sequence of random targets in one of two 10 x 10 cm workspaces, near
#   contralateral (workspace 1, "PM" in the code) or far ipsilateral (workspace 2, "DL").
# - Active/passive experiment, 4 sessions (2 of C, 2 of H). Center-out reaches to four targets, with a
#   2 N bump in one of the four directions during the center hold on half of the trials.
# - Sensory mapping sessions with each monkey (receptive field modality and location per electrode).
# Variables: spike times by unit, handle position and velocity, handle force and torque, 3D positions
# of 10 arm markers, joint angles and muscle lengths from an OpenSim model, trial events, workspace,
# target and bump direction. The reporting form gives the monkeys of the two experiments the other way
# round (an earlier order of the paper) and names CRCNS as the archive; the article is followed.
#
# Datasets. The article cites the Dryad dataset, with no version. Its description has all 8 two-workspace
# sessions, all 4 active/passive sessions and the mapping sessions. DANDI:000127 (Neural Latents
# Benchmark, "Area2_Bump") was made later. Its description has one macaque in the active/passive task,
# with hand position, force, muscle and joint variables, and names no elbow or marker positions.
# So claims on the whole-arm model rest on Dryad, and claims that need only spikes, hand movement and
# trial events in the active/passive task rest on both. A session held in both is counted once.
#
# Code read. github.com/raeedcho/s1-kinematics at commit e6363cf724d88467d06d472563221a9c85d4dd1b, the
# one the reference list cites (below "code"): twoworkspace_analysis.m, mwEncoders.m, analyzeTRT.m,
# calculateEncoderTuningCorr.m, calculateEncoderPDShiftVAF.m, calculatePDShiftTables.m,
# actpas_analysis.m, actpasSep.m, compareEncoderMetrics.m, crossval_errorbars.m, plotRFMaps.m. Its later
# commits to efedb43 change paths and the readme only. Its submodules at their pinned commits,
# limblab/TrialData 57510b9 and raeedcho/neuron-table e7cddb4 (getTDClassicalPDs.m,
# getTuningCurves.m). KinectTracking and monkeyArmModel were not read.
#
# SHARED METHODS, cited in the criteria by letter. "Methods" is the paper's Materials and methods.
#
# (K) Kinematics. Marker positions are smoothed with a Gaussian of 50 ms SD and differentiated for
#   velocity (code, smoothSignals default width; the Methods do not mention smoothing). The hand marker is
#   Marker_1 in the two-workspace code and Marker_3 in the active/passive code; the elbow marker is
#   Pronation_Pt1. The Methods say only "one of the hand markers" and "elbow". The Methods put the
#   origin at the shoulder, the code uses the markers as stored; a fixed shift of origin cannot change a
#   linear predictor with an offset.
#
# (W) Two-workspace trials. Rewarded trials, from the end of the center hold to the end of the trial
#   (Methods, Behavior; code, idx_targetStartTime to idx_endTime), averaged in 50 ms bins (Methods).
#   From the code, as the Methods are silent: unsorted units dropped; trials with missing markers or
#   muscle lengths dropped; the workspace with more trials cut to the count of the other, keeping
#   the earliest. No firing rate threshold is applied.
#
# (A) Active/passive trials. Successful trials, the first 120 ms after movement onset, one average per
#   trial (Methods). Onset is found by sweeping back from the peak of handle acceleration, after the
#   bump or from 200 ms after the go cue, to under 10% of the peak (Methods). The code takes the
#   derivative of handle speed at 10 ms bins, its first local peak above 1 cm/s per bin, and falls back on
#   the first speed above 10 cm/s. From the code, as the Methods are silent: trials dropped for
#   missing target direction, bump direction above 360 degrees, missing markers or muscle lengths,
#   or, when passive, onset more than 3 bins from the bump; the condition with more trials cut to the
#   count of the other, keeping the earliest; unsorted units dropped, and units under 1 Hz in the window
#   or silent in one condition. For Monkey C, 2017-09-12, each trial is used as both a passive and an
#   active trial (code), as there each trial holds a bump and then a reach.
#
# (G) Models. Poisson GLM with log link and an offset, by maximum likelihood, one per neuron (Methods,
#   equation 2; code, glmfit, no penalty). Hand-only has position and velocity of the hand marker (7
#   parameters), whole-arm those of the hand and elbow markers (13).
#
# (V) Cross-validation. 5 folds, 20 repeats, so 100 samples (Methods). Trials are split at random; the
#   code splits within each workspace or condition, the same split for both, so that folds are balanced.
#   All models use the same folds.
#
# (T) Test. Corrected resampled t-test (Methods, equation 3) on the 100 differences between two models.
#   The standard error is the root of (1/100 + 1/4) times their variance, with 99 degrees of freedom, two-sided, at
#   0.05 with a Bonferroni factor of 6, so 0.05/6 (Methods, Bonferroni corrections; code). Within a neuron
#   or a session, never across. A 95% confidence interval uses the same error with no Bonferroni factor (code).
#
# (R) Pseudo-R2 (pR2). Methods, equation 4, Poisson deviance against a mean-only model. The mean is that of
#   the test data (code). A neuron's value is the mean over the 100 folds.
#
# (D) Direction and PD. Direction of handle velocity per 50 ms bin (code). The PD is the circular mean
#   over bootstrap samples drawn so that directions are uniform (Methods). The Methods fit a cosine to each
#   sample; the code takes the circular mean of direction weighted by firing rate, which has the same
#   expected direction when directions are uniform. The Methods are followed and the code is a variant.
#   The Methods do not give the number of samples; the code uses 50 per fold and 1000 for tuning. In each
#   test fold, PDs are taken per workspace from the actual rates and from each model's predictions,
#   and the shift is workspace 2 minus workspace 1 (Methods, Preferred direction shift; code).
#   cVAF is the cosine of the actual minus the predicted shift (Methods, equation 5).
#
# When the sorted units in the files are not as many as the paper's, counts are compared as fractions
# of the paper's 288, with the tolerance scaled in the same way.
schema_version: 2
paper: doi:10.7554/elife.48198
claims:
- id: fig1-receptive-field-maps
  statement: The arrays held both deep and cutaneous receptive fields, and in Monkeys C and H
    receptive field location ran from proximal to distal arm along the anterior to posterior axis of
    the array.
  source: Results, paragraph 2; Figure 1B and 1C; Methods, Sensory mappings
  quote: We found both deep and cutaneous receptive fields across each array ... For Monkeys C and H, we
    found a rough proximal to distal arm gradient, running from anterior to posterior across the array
  statistics:
  - about: linear model of receptive field location on electrode position, Monkeys C and H, each
    test: linear model
    p: 0.05
    p_relation: "<"
    n: mapped electrodes of one mapping session per monkey, number not stated
  datasets:
  - dryad-nk98sf7q7
  criterion: For each monkey, the mapping session with the most electrodes tested (Results, paragraph 2).
    Location is scored 1 to 7 from torso, shoulder, humerus, elbow, forearm, wrist to hand, and a linear
    model fits the score on the electrode's two array coordinates (Methods, Sensory mappings; order of
    the scores from the code, where "arm" in general has no score). The fit is judged by its overall
    F test at 0.05 (code, plotArrayMap.m). Reproduced when both modalities occur in every monkey's
    map and the fit has p < 0.05 in Monkeys C and H; partially reproduced when the fit holds in one
    of the two. Monkey L had too few mapped neurons for a model (Methods) and is not judged on it.
    The anterior to posterior direction needs the array's orientation, which the paper gives only
    in Figure 1; the direction is reported against the figure where the files give the orientation.
- id: fig4-whole-arm-fits-better
  statement: In the two-workspace experiment, the whole-arm model predicted neural activity
    better than the hand-only model for 238 of 288 neurons, with no significant difference for
    the other 50.
  source: Results, Whole-arm model explains more variance of area 2 neural activity than hand-only
    model, paragraph 1; Figure 4
  quote: Of the 288 neurons recorded across the 8 sessions, 238 were significantly better predicted
    by the whole-arm model than the hand-only model, and for the other 50, there was no significant
    difference
  datasets:
  - dryad-nk98sf7q7
  expected:
  - quantity: neurons significantly better predicted by the whole-arm model, of 288
    value: 238
    tolerance: 24
    unit: neurons
  - quantity: neurons with no significant difference, of 288
    value: 50
    tolerance: 24
    unit: neurons
  criterion: Trials and bins as in (W), kinematics (K), models (G), cross-validation (V), pR2 (R) on the
    test trials of both workspaces together (code), and the test (T) per neuron. The second count is
    288 minus the first, so it has the first one's tolerance (10% of 238). Reproduced when both counts are within
    tolerance and no neuron is significantly better predicted by the hand-only model (Figure 4
    legend); partially reproduced when more than half of the neurons are better predicted by the
    whole-arm model but one of these does not hold.
- id: fig5-consistent-across-workspaces
  statement: A whole-arm model trained on both workspaces explained as much neural variance as
    models trained within a single workspace.
  source: Results, Whole-arm model captures a consistent relationship between area 2 and arm kinematics,
    paragraph 1; Figure 5
  quote: The symbols lying very close to the unity line in each panel of Figure 5 indicate that the
    full model explained just as much neural variance as did the individual models.
  datasets:
  - dryad-nk98sf7q7
  criterion: As fig4-whole-arm-fits-better, for the whole-arm model only. In each fold it is trained on the
    training trials of both workspaces, and separately on those of one workspace; both are evaluated
    on the same test trials of that workspace (Figure 5; code, analyzeTRT.m). The paper gives no
    test and no measure of closeness to the unity line, so that is open. The readings are (a) the
    size of the difference, where the mean over neurons of the pR2 trained on both is no more than 10%
    below the mean of the pR2 trained within, in each workspace; and (b) the paper's own test (T) per
    neuron on the two pR2 values, where the model trained within is significantly better for fewer
    than half of the neurons in each workspace. Reproduced when both readings hold, not reproduced when neither
    does. The number of neurons that differ in either direction is reported.
- id: fig6-tuning-curves
  statement: The whole-arm model predicted the shape of directional tuning curves in the two
    workspaces better than the hand-only model for 138 of 288 neurons, and worse for 2.
  source: Results, Whole-arm model captures changes in area 2 directional tuning between workspaces,
    paragraph 2; Figure 6
  quote: Only two out of 288 neurons were significantly better predicted by the hand-only model (using
    p < 0.05), while 138 of 288 neurons were significantly better predicted by the whole-arm model.
  datasets:
  - dryad-nk98sf7q7
  expected:
  - quantity: neurons significantly better predicted by the whole-arm model, of 288
    value: 138
    tolerance: 14
    unit: neurons
  - quantity: neurons significantly better predicted by the hand-only model, of 288
    value: 2
    tolerance: 3
    unit: neurons
  criterion: Data, models and folds as in fig4-whole-arm-fits-better. In each test fold and workspace, a
    tuning curve is the mean rate in 16 direction bins of 22.5 degrees (Methods, Tuning curves), of the
    actual rates and of each model's predictions, with direction as in (D). The measure is the Pearson
    correlation of the predicted with the actual curve, with the 16 bins of the two workspaces joined into
    one vector of 32 and empty bins left out (code, calculateEncoderTuningCorr.m; the Methods do not say
    how the workspaces are combined). The test (T) runs per neuron on the 100 correlations. The
    tolerance on 2 is 1% of the 288 neurons, as 10% of 2 is less than one neuron. Reproduced when both
    counts are within tolerance; partially reproduced when the whole-arm model is better for more
    neurons than the hand-only model but a count is outside.
- id: tuned-in-both-workspaces
  statement: Of the 288 neurons, 260 were significantly tuned to movement direction in both workspaces.
  source: Results, Whole-arm model captures changes in area 2 directional tuning between workspaces,
    paragraph 3
  quote: Of the 288 recorded neurons, 260 were significantly tuned to movement direction in both
    workspaces.
  datasets:
  - dryad-nk98sf7q7
  expected:
    quantity: neurons tuned in both workspaces, of 288
    value: 260
    tolerance: 26
    unit: neurons
  criterion: Trials and bins as in (W), direction and resampling as in (D). A neuron is tuned in a
    workspace when its modulation depth, the mean over bootstrap samples, is above the 95th percentile
    of the depths found with the firing rates shuffled against direction (Methods, Preferred directions). The
    code uses 1000 samples for each and all trials of the workspace, with the length of the mean
    resultant vector as the depth; the Methods use the amplitude of the cosine fit, which is followed,
    with the code's measure as a variant.
- id: fig7a-pd-shifts
  statement: Preferred directions shifted between the workspaces both clockwise and counter-clockwise,
    while the shifts the hand-only model predicted were generally small.
  source: Results, Whole-arm model captures changes in area 2 directional tuning between workspaces,
    paragraph 3; Figure 7A
  quote: if it had, the PD changes should have been insignificant (in principle, zero), as shown by the
    generally small hand-only model-predicted changes (first row of Figure 7A ). Additionally, and
    perhaps counterintuitively, the actual changes included both clockwise and counter-clockwise rotations.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  criterion: Neurons tuned in both workspaces. Shifts as in (D), each neuron's value being the circular mean over
    the 100 test folds (Methods, Preferred direction shift; code). The paper gives no measure of
    "generally small", so the comparison Figure 7A makes is used, the hand-only shifts against the actual ones.
    Reproduced when actual shifts of both signs occur in every monkey and the median absolute
    hand-only shift is below the median absolute actual shift in every monkey; partially reproduced
    when this holds over all neurons but not in every monkey. The Results also say that the PD of many
    neurons changed significantly, and neither the paper nor the code names a test for it, so the number
    of neurons whose shift has a 95% confidence interval over the folds (T) that leaves out zero is reported and
    decides nothing.
- id: fig7-pd-shift
  statement: The whole-arm model predicted the shifts of preferred direction between workspaces
    better than the hand-only model, with a circular variance accounted for of 0.75 against 0.57.
  source: Results, Whole-arm model captures changes in area 2 directional tuning between workspaces,
    paragraph 3; Figure 7B
  quote: Figure 7B shows that the whole-arm model once again out-performed the hand-only model, with an
    average cVAF over all neurons of 0.75 compared to 0.57.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  expected:
  - quantity: average cVAF, whole-arm model
    value: 0.75
    tolerance: 0.075
  - quantity: average cVAF, hand-only model
    value: 0.57
    tolerance: 0.057
  criterion: Neurons tuned in both workspaces, data, models and folds as in fig4-whole-arm-fits-better, and PD
    shifts and cVAF as in (D), per neuron and test fold. The "average over all neurons" can be read as (a)
    the mean over all neurons and folds of all sessions pooled, which the code computes, or (b) the
    mean of the eight session averages that Figure 7B plots. Reproduced when both values are within tolerance
    under one reading and the whole-arm value is the higher; partially reproduced when the whole-arm
    value is higher but a value is outside tolerance under both.
- id: fig7b-session-comparisons
  statement: Compared session by session, the whole-arm model predicted the shifts of preferred direction
    better than the hand-only model in seven of the eight sessions, and in the remaining one the two did
    not differ significantly.
  source: Results, Whole-arm model captures changes in area 2 directional tuning between workspaces,
    paragraph 3; Figure 7B
  quote: We made pairwise comparisons between models for each session. In every session but one, the
    whole-arm model out-performed the hand-only model. In the remaining session, the difference
    between the two models was not significant (p > 0.05).
  statistics:
  - about: whole-arm against hand-only cVAF, the one session without a difference
    test: corrected resampled t-test on repeated 5-fold cross-validation
    p: 0.05
    p_relation: ">"
    corrected: Bonferroni, factor of 6
    n: 1 session, 100 cross-validation samples of the cVAF per model
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  expected:
    quantity: sessions in which the whole-arm model has the significantly higher cVAF, of 8
    value: 7
    tolerance: 0.7
    unit: sessions
  criterion: The cVAF of fig7-pd-shift, averaged over the neurons of a session in each fold, which gives 100
    samples per model and session (Methods, Preferred direction shift), with the test (T) per
    session. Reproduced when the whole-arm model is significantly better in seven sessions and the
    eighth shows no significant difference; partially reproduced when it is significantly better in
    four or more, and the hand-only model in none. By eye, the session without a difference
    in Figure 7B is the second of Monkey L.
- id: fig8-hand-speed-similar
  statement: In the 120 ms after movement onset, average hand speed was similar in active reaches
    and passive bumps.
  source: Figure 8B legend; Results, Area 2 represents passive movements differently from active reaches,
    paragraph 2
  quote: However, average movement speed was similar between active and passive trials in this 120 ms
    window, which we used for data analysis.
  datasets:
  - "000127"
  - dryad-nk98sf7q7
  criterion: Trials and window as in (A). Speed is the norm of handle velocity (code, vel_norm), averaged over the
    window in each trial, then over the trials of a condition, per session. The paper names no
    test or limit for "similar", so that is open. The readings are (a) the two condition
    means differ by no more than 10% of the active mean; and (b) they differ by less than one standard deviation
    of the trial averages (pooled over the two conditions), as Figure 8B shows the trials of both conditions
    overlapping. Applied to each session. Reproduced when both readings hold in most sessions tested,
    not reproduced when neither does. The mean speed at each 10 ms step is reported too.
- id: fig8-arm-kinematics-separable
  statement: A linear discriminant classifier predicted whether a movement was active or passive
    89% of the time from whole-arm kinematics in the analysis window.
  source: Results, Area 2 represents passive movements differently from active reaches, paragraph 3
  quote: Averaged over the sessions, a linear discriminant analysis (LDA) classifier could predict the
    movement type 89% of the time, using only the whole-arm kinematics in the analysis window
  datasets:
  - dryad-nk98sf7q7
  expected:
    quantity: classification accuracy, mean over the four sessions
    value: 0.89
    tolerance: 0.089
  criterion: Trials as in (A), kinematics as in (K). The classifier's inputs are the 12 whole-arm covariates,
    position and velocity of the hand and elbow markers averaged over the window (Methods, Separability
    index; code, actpasSep.m). Linear discriminant with pooled covariance, trained and tested with (V);
    accuracy is the share of test trials classed correctly, averaged over the 100 folds, then
    over sessions. Chance is 0.5, as the code balances the conditions. Reproduced when the mean is within
    tolerance; partially reproduced when it is outside but the 95% confidence interval (T) is above
    0.5 in every session.
- id: fig8-neurons-separable
  statement: Many neurons had an above-chance separability index, the accuracy of a linear
    discriminant predicting the trial type from that neuron's firing.
  source: Results, Area 2 represents passive movements differently from active reaches, paragraph 3;
    Figure 8E
  quote: we used LDA to classify movement type based on individual neurons, calling this prediction rate
    the neuron's 'separability index' (Figure 8E). We found that many neurons had an above chance
    separability index
  datasets:
  - "000127"
  - dryad-nk98sf7q7
  criterion: Trials and units as in (A). For each neuron, a linear discriminant on its average rate in the
    window, trained and tested with (V); the index is the mean test accuracy (Methods, Separability
    index). A neuron is above chance when the lower end of its 95% confidence interval (T) is above 0.5
    (Figure 8E legend; code, actpas_analysis.m). The paper does not say how many are "many". The readings are
    (a) at least half of the neurons of a session, in one session or more, as in the one session
    of Figure 8E, where by eye about 12 of 20 are above chance; and (b) more neurons over all sessions
    tested than the 2.5% expected from the interval by chance, by a one-sided binomial test at 0.05. Reproduced when both
    hold, partially reproduced when only (b) does. The text places the session of Figure 8D in Monkey C
    and the legend in Monkey H, so no session is singled out.
- id: fig9-whole-arm-fits-better
  statement: In the active/passive experiment the whole-arm model again tended to out-perform
    the hand-only model, but for many more neurons than in the two-workspace experiment the
    difference was not significant.
  source: Results, Area 2 represents passive movements differently from active reaches, paragraph 4;
    Figure 9
  quote: the whole-arm model again tended to out-perform the hand-only model (Filled circles above the
    dashed unity line in Figure 9). However, there were many more neurons (open circles) for which the
    difference between models was insignificant...
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - fig4-whole-arm-fits-better
  criterion: Trials and units as in (A), kinematics (K), models (G) trained on active and passive trials
    together, folds (V), pR2 (R) on the test trials of both conditions together (code), and the test (T)
    per neuron. The paper gives no counts. "Many more neurons" can be read as (a) a larger share of the neurons,
    or (b) a larger number, each against the two-workspace experiment as computed for
    fig4-whole-arm-fits-better. Reproduced when more neurons are significantly better predicted by the
    whole-arm than by the hand-only model and the neurons without a significant difference are more in
    the active/passive experiment under both readings; partially reproduced when one of these
    parts holds, or the second under one reading only. By eye, Figure 9 has no filled circle below the unity
    line.
- id: fig10-inconsistent-across-conditions
  statement: Unlike in the two-workspace experiment, many neurons had no consistent relationship
    with arm kinematics across active and passive movements, shown by negative pseudo-R2 for
    the model trained on both conditions.
  source: Results, Area 2 represents passive movements differently from active reaches, paragraph 5;
    Figure 10
  quote: Surprisingly however, unlike our results from the two-workspace experiment (see Figure 5), many
    neurons in the active/passive task did not have this consistent relationship, indicated by the many
    neurons with negative pR2 values for the model trained over both conditions.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - fig5-consistent-across-workspaces
  criterion: The whole-arm model of fig9-whole-arm-fits-better, trained on both conditions and evaluated on the
    active and on the passive test trials separately, and models trained within one condition evaluated on the same
    trials (Figure 10; code, actpasSep.m). Infinite values are left out of a neuron's mean (code). A
    neuron lacks a consistent relationship when its pR2 trained on both is negative, as the text has it. The
    paper does not say how many are "many". The readings are (a) a larger share than has negative
    pR2 in the two-workspace experiment (fig5-consistent-across-workspaces, the model trained on both, evaluated in each
    workspace), the comparison the text makes; and (b) at least a quarter of the neurons, a share that by eye every
    panel of Figure 10 exceeds. Reproduced when both hold in the active and in the passive evaluation,
    partially reproduced when only (a) does or when they hold in one evaluation. The pR2 trained
    within a condition is reported beside each.
- id: fig11-separability-vs-consistency
  statement: The consistency of the whole-arm model, its pseudo-R2 when trained on both
    conditions, correlated negatively with a neuron's separability index.
  source: Results, Area 2 represents passive movements differently from active reaches, paragraph 6;
    Figure 11A and 11B
  quote: Interestingly, we found the opposite result—model consistency actually correlated negatively with
    the separability index.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - fig8-neurons-separable
  - fig10-inconsistent-across-conditions
  criterion: Per session and fold, the Pearson correlation over neurons of the fold's separability index with the fold's
    pR2 of the whole-arm model trained on both conditions; the session's value is the mean over the 100
    folds with its 95% confidence interval (T) (code, actpas_analysis.m; the legend says only that each
    dot is a session's correlation with a 95% interval). The pR2 can be read as (a) evaluated in the active
    and in the passive condition separately, as Figure 11 shows, or (b) evaluated on both together, as
    the text's "pR2 value when trained on both conditions" can mean and the code also computes. By
    eye, Figure 11B has intervals below zero in all four sessions in the active condition and in both sessions
    of Monkey C in the passive one; in Monkey H the passive values are near zero, one of them positive.
    Under (a) the claim holds when the interval is below zero in all four sessions in the active condition and
    in both of Monkey C in the passive one; under (b) when it is below zero in all four sessions.
    Reproduced when the claim holds under either reading; partially reproduced when, under (a) in the active
    condition or under (b), it is below zero in two or three sessions and above zero in none.
- id: app1-fig1-hand-only-beats-egocentric
  statement: In the two-workspace experiment the hand-only model tended to out-perform the egocentric
    model, hand kinematics in spherical coordinates about the shoulder, whose large predicted shifts of
    preferred direction did not match the actual ones.
  source: Appendix 1, Hand model comparison; Appendix 1-figure 1A to 1C
  quote: These comparisons show that the hand-only model tended to out-perform the egocentric model.
    Further, the egocentric model predicted large shifts in PD between the two workspaces ( Appendix
    1—figure 1C ) that did not match up at all to the actual PD shifts.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  criterion: As fig4-whole-arm-fits-better for pR2, fig6-tuning-curves for tuning curve correlation and fig7-pd-shift
    for PD shifts, with the egocentric model (position and velocity of the hand marker as two angles and a
    radius, origin at the shoulder, 7 parameters; Methods, Models of neural activity) against the hand-only model, and the
    test (T) with the same factor of 6 (code). The paper gives no counts and no measure for the PD part, so
    its own cVAF is used. Reproduced when more neurons are significantly better predicted by the hand-only
    model than by the egocentric model on both pR2 and tuning curve correlation, and the egocentric model
    has the lower average cVAF; partially reproduced when one or two of the three hold.
- id: app1-fig2-whole-arm-beats-biomechanical
  statement: The whole-arm model gave predictions similar to those of models based on joint kinematics or
    musculotendon lengths, generally out-performed both, and predicted shifts of preferred
    direction better than either.
  source: Appendix 1, Arm model comparison, paragraph 2; Appendix 1-figure 2A to 2C
  quote: We found that the three models provided similar predictions, but surprisingly, the whole-arm model
    generally outperformed the biomechanical models. ... We found that neither biomechanical model
    could predict PD shifts as well as the whole-arm model
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  criterion: As app1-fig1-hand-only-beats-egocentric, for the whole-arm model against each of two models. The
    joint model has 7 joint angles and their velocities (15 parameters). The muscle model has the first
    five principal components of the 39 muscle lengths and the first five of their derivatives (11
    parameters; Methods, Models of neural activity), with the components taken from all the session's data before
    cross-validation (code). Reproduced when, against each of the two, more neurons are significantly
    better predicted by the whole-arm model than the reverse on both pR2 and tuning curve correlation, and
    the whole-arm model has the higher average cVAF; partially reproduced when this holds against one of
    them or on some of the measures. "Similar predictions" has no measure in the paper; the
    average pR2 of the three models is reported.
- id: app1-opensim-control
  statement: When hand and elbow kinematics were derived from the joint angles of the musculoskeletal model, the
    whole-arm model's cVAF fell from 0.75 to 0.67, the value of the muscle model.
  source: Appendix 1, Arm model comparison, paragraph 3
  quote: we found average cVAFs similar to those from the main analysis for the marker-derived whole-arm
    model (0.75). However, the cVAF ofthe OpenSim-based whole-arm model (0.67) dropped to that ofthe muscle
    model (0.67).
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  expected:
  - quantity: average cVAF, marker-derived whole-arm model
    value: 0.75
    tolerance: 0.075
  - quantity: average cVAF, OpenSim-based whole-arm model
    value: 0.67
    tolerance: 0.067
  - quantity: average cVAF, muscle model
    value: 0.67
    tolerance: 0.067
  criterion: The cVAF of fig7-pd-shift, with its two readings of the average, for three models. The OpenSim-based model
    has position and velocity of the hand and elbow computed from the joint angles of the scaled monkey
    arm model (Appendix 1; named opensim_handelbow in the code, which defines it but does not run it
    in the main script). It needs those positions among the files, or the musculoskeletal model scaled to each monkey
    (generic model at github.com/limblab/monkeyArmModel, commit d766701 in the reference list; the paper does not
    say where the scaled ones are). Reproduced when the three values are within tolerance and the
    marker-derived value is above the other two; partially reproduced when that order holds but a value is
    outside.
- id: app1-fig3-kinematic-force-similar-fit
  statement: A model of hand kinematics with handle forces and torques, with as many parameters as the
    whole-arm model, had comparable pseudo-R2 and tuning curve correlation, with some neurons better
    described by each.
  source: Appendix 1, Hand kinematic-force model, paragraph 2; Appendix 1-figure 3A and 3B
  quote: We found that the pR2 and the tuning curve correlation values for both models were comparable, with
    some neurons better described by the whole-arm model and others by the kinematic-force model.
  datasets:
  - dryad-nk98sf7q7
  criterion: As fig4-whole-arm-fits-better and fig6-tuning-curves, for the whole-arm model against the
    kinematic-force model (position and velocity of the hand marker, three forces and three torques at the
    handle, 13 parameters; Methods, Models of neural activity; code, extforce). The paper has no test of "comparable", so that
    is open. The readings are (a) each model is significantly better (T) for some neurons, as the
    sentence goes on to say; and (b) the average of the measure over neurons differs by no more than 10%
    between the models. Reproduced when both hold for pR2 and for tuning curve correlation; partially
    reproduced when both hold for one measure, or one reading holds for both.
- id: app1-fig3-kinematic-force-pd-shift
  statement: The whole-arm model predicted shifts of preferred direction significantly better than the hand
    kinematic-force model in four of eight sessions, with no significant difference in the others.
  source: Appendix 1, Hand kinematic-force model, paragraph 2; Appendix 1-figure 3C
  quote: In four out of eight sessions, the whole-arm model had a significantly higher cVAF than the hand
    kinematic-force model. In the other sessions, there was no significant difference.
  datasets:
  - dryad-nk98sf7q7
  depends_on:
  - tuned-in-both-workspaces
  expected:
    quantity: sessions in which the whole-arm model has the significantly higher cVAF, of 8
    value: 4
    tolerance: 0.4
    unit: sessions
  criterion: As fig7b-session-comparisons, for the whole-arm model against the kinematic-force model of
    app1-fig3-kinematic-force-similar-fit, with the test (T) and the same factor of 6 (Methods, Bonferroni
    corrections). Reproduced when the whole-arm model is significantly better in four sessions and
    the other four show no significant difference; partially reproduced when it is significantly better in
    another number of sessions, at least one, and the kinematic-force model in none.
EOF
python tools/claims_check.py claims/chowdhury-2020.yaml paper/10.7554-elife.48198.txt
grep -nwi "rather\|—" claims/chowdhury-2020.yaml; awk 'length>112' claims/chowdhury-2020.yaml | head; git status --short
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/chowdhury-2020.yaml'));c=d['claims'];ids={x['id'] for x in c}
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts .idea | head; git diff --stat; python tools/claims_check.py claims/chowdhury-2020.yaml paper/10.7554-elife.48198.txt; ls tests | head -20; grep -rln "claims" tools/*.py | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I brought `claims/chowdhury-2020.yaml` up to the current protocol from the full text. The quote checker reports 0 problems. Nothing was committed, and it is the only file I changed.

## Text read
- **Paper:** version of record, eLife 9:e48198 (Europe PMC, PMC6977965), with Methods, Appendix 1, decision letter and author response. Its one supplement, the transparent reporting form, was read too.
- **Figures:** `paper/` has no article PDF, so I opened Figures 1, 5, 7 to 11 and the three appendix figures at eLife. Values read by eye are marked as such.
- **Code:** `raeedcho/s1-kinematics` at `e6363cf`, the commit the paper cites, plus two pinned submodules (`TrialData`, `neuron-table`).
- **Datasets:** titles, descriptions and versions only.

## Claims
There are 19 claims. All have a quote and a criterion, 2 have statistics, and 8 have expected values. Seventeen rest on Dryad only. Two (hand speed, single-neuron separability) rest on both datasets, because the DANDI description lists no elbow or marker positions.

## What changed
- All ten old ids are kept. Each claim now has `datasets:` and a criterion, and the old top-level `dataset:` block is gone.
- Nine claims are new:
  - receptive field maps
  - tuning in both workspaces (260 of 288)
  - direction of the preferred direction (PD) shifts
  - session-by-session comparison, split from `fig7-pd-shift`
  - five from Appendix 1
- Expected values were added for Figures 4, 6 and 7.
- The tolerance on the 89% accuracy went from an unexplained 0.05 to the standard 10% (0.089).
- I dropped the "p < 0.05" recorded for the seven Figure 7B sessions, because the paper prints no p-value for them.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| "Just as much" variance (Fig 5) | mean pR2 within 10%; paper's t-test per neuron |
| "Average over all neurons" (Fig 7B, OpenSim control) | pooled neurons; mean of session averages |
| "Generally small" shifts (Fig 7A) | one measure: hand-only against actual median shift |
| "Similar" hand speed (Fig 8B) | means within 10%; difference under one SD |
| "Many" separable neurons (Fig 8E) | half of a session's neurons; more than chance |
| "Many more" neurons (Fig 9) | share; number |
| "Many" inconsistent neurons (Fig 10) | more than in the two-workspace task; at least a quarter |
| Model consistency (Fig 11) | pR2 per condition; pR2 over both |
| "Comparable" force model (App. 1, Fig 3) | each model wins some neurons; averages within 10% |

- **Limits I set:** the 10%, one-SD, half and quarter limits are mine, not the paper's. The second reader should look at these first.
- **Settled from the code:** marker names, smoothing, trial and unit exclusions, and balancing of conditions, where the Methods are silent.
- **PD calculation:** the Methods and code differ, so the Methods are followed and the code is a variant.

## Missing or inconsistent in the paper
- No test is named for "the PD changed significantly" in many neurons, so that count is reported but decides nothing.
- No neuron counts are given for Figures 9 and 10 or for the Appendix 1 model comparisons.
- The paper does not say where the scaled OpenSim models for each monkey are; the OpenSim control may need them.
- The session in Figure 8D is Monkey C in the text but Monkey H in the legend.
- The reporting form swaps the monkey counts of the two experiments and names CRCNS as the archive; I followed the article.

## End of run

43 turns, 5 minutes, $3.21 at API prices, result: success.
