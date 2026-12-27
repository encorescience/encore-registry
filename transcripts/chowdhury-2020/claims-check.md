# chowdhury-2020 · claims-check · run 52128023565

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims docs | head -60; wc paper/*.txt claims/chowdhury-2020.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/chowdhury-2020.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/chowdhury-2020.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Chowdhury, Glaser & Miller (2020), "Area 2 of primary somatosensory cortex encodes
2	# kinematics of the whole arm", eLife 9:e48198, doi:10.7554/elife.48198, tested on DANDI:000127 and
3	# DRYAD:nk98sf7q7.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader). It brings an earlier file, read
6	# from the Results and legends, up to that protocol; the ids of its ten claims are kept.
7	#
8	# Text read. The version of record, paper/10.7554-elife.48198.txt (Europe PMC, PMC6977965), with main
9	# text, legends, Methods, Appendix 1, decision letter and author response, and its one supplement
10	# file, the transparent reporting form. Figures 1, 5, 7 to 11 and Appendix 1 figures 1 to 3 were
11	# opened at the publisher; a value read from a figure by eye is marked as such.
12	#
13	# Seen of the datasets: titles, descriptions and versions. No file list, file or data was opened.
14	#
15	# Data the paper used. Three rhesus macaques (C, H, L), a 96-channel Utah array in the arm area of
16	# area 2, spikes sorted offline into putative single units.
17	# - Two-workspace experiment, 8 sessions (3 of C, 3 of H, 2 of L), 288 neurons counted per session.
18	#   Each trial is a short sequence of random targets in one of two 10 x 10 cm workspaces, near
19	#   contralateral (workspace 1, "PM" in the code) or far ipsilateral (workspace 2, "DL").
20	# - Active/passive experiment, 4 sessions (2 of C, 2 of H). Center-out reaches to four targets, with a
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e8780bc-ad90-467e-8c23-0f93829484c3/tool-results/btbhkcrin.txt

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
awk '/Reader/{f=1} f' docs/protocol.md | head -c 24000
```

**Agent calls Bash**

```bash
head -c 60000 paper/10.7554-elife.48198.txt | fold -s -w 400 | head -c 29500
```

```
it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
- The **verifier** checks the author's work and must not be the author.

So every claim, the values it must match and how it is judged are fixed from
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 360 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 60000 paper/10.7554-elife.48198.txt | fold -s -w 400 | tail -c +29501
```

**Agent calls Bash**

```bash
tail -c +60001 paper/10.7554-elife.48198.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +89501 paper/10.7554-elife.48198.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +119001 paper/10.7554-elife.48198.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +148501 paper/10.7554-elife.48198.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the truncated part: the Figure 10 and 11 text, Discussion and Methods.

**Agent calls Bash**

```bash
head -c 14500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e8780bc-ad90-467e-8c23-0f93829484c3/tool-results/byr05mas3.txt | tail -c +1900
```

```
ve movements by some other means, perhaps an 
efference copy signal from motor areas of the brain ( Bell, 1981 ; London and Miller, 2013 ; Nelson, 1987 ). Figure 11. Neural separability index predicts whole-arm model inconsistency. ( A ) Scatter plots comparing the consistency of the whole-arm model against the separability index. Conventions are the same as in Figure 10 . ( B ) Correlation between model consistency and separability index. 
Each dot represents the correlation between model consistency and separability index for a given session, with error bars representing the 95% confidence intervals. Discussion Summary In this study, we explored, in two separate experiments, how somatosensory area 2 represents arm movements. In the first experiment, a monkey reached to targets in two separate workspaces. We found that a model 
incorporating whole-arm kinematics explained area 2 neural activity well, especially when compared to the hand-only model typically used to explain these neurons’ responses. Our results from the experiment thus suggest that area 2 represents the state of the whole arm during reaching. In the second experiment, we tested the whole-arm model’s ability to explain area 2 neural activity both during 
reaching, and when the hand was unexpectedly displaced passively. As in the first experiment, these two conditions differed both kinematically and in the neural responses to movement. However, we found that while some neurons maintained a consistent relationship with arm kinematics across the two conditions, many others did not. Furthermore, those neurons most sensitive to movement type were also 
those most poorly modeled across conditions. The results from this second experiment suggest that for some neurons, area 2 relates to arm kinematics differently for active and passive movements. Model complexity A significant difference between the hand and whole-arm models is their number of parameters, which make the whole-arm models more complex and expr
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +14501 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4e8780bc-ad90-467e-8c23-0f93829484c3/tool-results/byr05mas3.txt; echo; echo ======; head -c 90500 paper/10.7554-elife.48198.txt | tail -c 1200; ls paper; grep -n -A14 "checks:" claims/adams-2017.yaml claims/agarwal-2018.yaml | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for r in raeedcho/s1-kinematics:e6363cf724d88467d06d472563221a9c85d4dd1b limblab/TrialData:57510b9 raeedcho/neuron-table:e7cddb4; do n=${r%%:*}; c=${r##*:}; git clone -q https://github.com/$n.git $(basename $n) && git -C $(basename $n) checkout -q $c; git -C $(basename $n) log -1 --oneline; done; git -C s1-kinematics submodule status; git -C s1-kinematics ls-files | head -80
```

```
e6363cf doc(actpas): clarify reasoning for splitting bumps out of trials for one session
57510b9 fix(dimReduce): patched output struct to not have field named params, since that overwrites params field when reapplying pca
e7cddb4 feat(neuronAverage): add option to use nanmean instead of mean for linear columns
-57510b9b4686432923559cb19301fd4e296dc0ed lib/TrialData
-9df8247ad641447358f4868e2fdd2d52312a55d9 lib/circ-toolbox
-7d882b8b2d1399c91d2587cc7be79832fa64fea2 lib/matlab-colors
-2192201d7f9e91e334ad85df6d2f68420bc6bad9 lib/matlab-linspecer
-e7cddb45079784f4ad8d5e4d4f0f03619c3d4880 lib/neuron-table
.gitignore
.gitmodules
LICENSE
README.md
actpas_analysis.m
lib/TrialData
lib/circ-toolbox
lib/compareEncoderMetrics.m
lib/crossval_errorbars.m
lib/getModelTitles.m
lib/lib-active-passive/actpasSep.m
lib/lib-array-map/getModalityColorTable.m
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat twoworkspace_analysis.m | head -c 29000
```

```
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
    
    % load data
    datadir = fullfile(dataroot,'project-data','limblab','s1-kinematics','td-library');
    file_info = dir(fullfile(datadir,'*TRT*'));
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat lib/lib-two-workspace/{analyzeTRT,calculateEncoderPDShiftVAF,calculateEncoderTuningCorr,calculatePDShiftTables}.m | head -c 29500
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% function [crossEval, crossTuning, crossvalLookup] = analyzeTRT(trial_data,params)
% 
% For multiworkspace files, with dl and pm workspaces:
%   * Fits three different coordinate frame models to data from both workspaces
%   * Predicts firing rates from models on test data in both workspaces
%   * Compare predicted firing rates to actual firing rates in test data
%
% INPUTS:
%   trial_data : the struct
%   params     : parameter struct
%       .arrayname  : which signals to calculate PDs for
%                           default: 'S1'
%       .model_type     :   type of model to fit
%                           default; 'glm'
%       .glm_distribution : distribution to use for GLM
%                           default: 'poisson'
%       .model_eval_metric : Evaluation metric for models
%                           default: 'pr2'
%       .num_musc_pcs   :   Number of muscle principle components to use
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat lib/lib-two-workspace/mwEncoders.m lib/compareEncoderMetrics.m lib/crossval_errorbars.m | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat actpas_analysis.m | head -c 29500
```

```
function results = mwEncoders(td,params)
%% Split up trial data and preprocess
    % Split td into different workspaces (workspace 1 is PM and workspace 2 is DL)
    % also make sure we have balanced workspaces (slightly biases us towards early trials, but this isn't too bad)
    [~,td_pm] = getTDidx(td,'spaceNum',1);
    [~,td_dl] = getTDidx(td,'spaceNum',2);
    minsize = min(length(td_pm),length(td_dl));
    td_pm = td_pm(1:minsize);
    td_dl = td_dl(1:minsize);

    % recombine for later...
    td = [td_pm td_dl];

    % Get PCA for neural space
    % PCAparams = struct('signals',{{'S1_spikes'}}, 'do_plot',true,'pca_recenter_for_proj',true,'sqrt_transform',true);
    % [td,~] = dimReduce(td,PCAparams);

%% Set up model variables
    num_folds = 5; % 5 is default number of folds, no need to pass in
    num_repeats = 20; % 20 is default number of repeats, no need to pass in
[... 367 more lines not kept]
```

```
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

    % plotting variables
    monkey_names = {'C','H'};
    arrayname = 'S1';
[... 615 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/s1-kinematics; cat lib/lib-active-passive/actpasSep.m lib/lib-array-map/getRFDistalnessTable.m lib/lib-array-map/plotArrayMap.m plotRFMaps.m| head -c 29500
```

```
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

        if ~strcmpi(which_units,'all')
            warning('which_units applies to only LDA calculations; code will calculate individual separabilities for all neurons')
        end
[... 433 more lines not kept]
```

**Agent**

The Methods match the file so far. Next I'm checking the library functions it cites, the rest of the main scripts, and the figures behind the by-eye readings.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '/PD shifts over all/,$p' s1-kinematics/twoworkspace_analysis.m | tail -n +130; echo =====ARRAY; cat s1-kinematics/lib/lib-array-map/getRFDistalnessTable.m s1-kinematics/lib/lib-array-map/plotArrayMap.m s1-kinematics/plotRFMaps.m; tail -30 s1-kinematics/actpas_analysis.m
```

```
for monkeynum = 1:length(monkey_names)
            for sessionnum = 1:session_ctr(monkeynum)
                shift_vaf_session = neuronAverage(shift_vaf{monkeynum,sessionnum},struct(...
                    'keycols',{{'monkey','date','task','crossvalID'}},...
                    'do_ci',false));
                temp_tab = table(ones(height(shift_vaf_session),1),'VariableNames',{'signalID'});
                shift_vaf_session = horzcat(temp_tab,shift_vaf_session);
                [shift_vaf_session_winners{monkeynum,sessionnum},model_pairs] = compareEncoderMetrics(...
                        shift_vaf_session,struct(...
                            'bonferroni_correction',6,...
                            'models',{models_to_plot},...
                            'model_pairs',{{'ext','handelbow'}},...
                            'postfix','_vaf'));
            end
        end

        % find winners
        all_shift_vaf_winners = horzcat(shift_vaf_winners{:});
        ext_winners = sum(strcmpi(all_shift_vaf_winners,'ext'),2);
        handelbow_winners = sum(strcmpi(all_shift_vaf_winners,'handelbow'),2);
[... 542 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat $(find . -name getTDClassicalPDs.m) $(find . -name getTuningCurves.m) | grep -v '^ *%' ; for f in getMoveOnsetAndPeak smoothSignals; do echo "=== $f"; cat $(find . -name $f.m); done
```

```
function pdTable = getTDClassicalPDs(trial_data,params)
out_signals      =  [];
in_signals      = 'vel';
prefix = '';
do_plot = false;
verbose = true;
bootForTuning = true;
alpha_cutoff = 0.05;
num_boots = 1000;
num_test_dirs = 1000; % number of directions to test for resampling weights

if nargin > 1, assignParams(who,params); end % overwrite parameters
assert(~isempty(out_signals),'Need to provide output signal')

out_signals = check_signals(trial_data(1),out_signals);
num_out_signals = sum(cellfun(@(x) length(x),out_signals(:,2)));

in_signals = check_signals(trial_data(1),in_signals);
num_in_signals = size(in_signals,1);
for i = 1:num_in_signals
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in getModel evalModel addCoordPoint2TD; do echo "=== $f"; find . -name $f.m; done; F=$(find . -name evalModel.m); grep -n -i -A25 "pr2" $F | head -150; grep -rn "pseudoR2\|compute_pseudo" --include=*.m -l .; cat $(find . -name compute_pseudo_R2.m); grep -n "glmfit\|lasso" $(find . -name getModel.m); grep -n -i "hand\|marker\|should" $(find . -name addCoordPoint2TD.m) | head -40
```

```
=== getModel
./TrialData/Analysis/getModel.m
=== evalModel
./TrialData/Analysis/evalModel.m
=== addCoordPoint2TD
./TrialData/td_limblab/addCoordPoint2TD.m
22:%                           'pr2' : pseudo-R2 (Default)
23-%                           'vaf' : VAF (good thing I have these descriptions)
24-%                           'r2'  : R2 (as in, square of r)
25-%                           'r'   : correlation coefficient
26-%       .block_trials : if true, takes input of trial indices and pools
27-%                       them together for a single eval. If false, treats the trial indices
28-%                       like a list of blocked testing segments
29-%       .num_boots    : # bootstrap iterations to use (if <2, doesn't bootstrap)
30-%
31-% OUTPUTS:
32-%   metric : calculated evaluation metric
33-%                Note: will return relative metric if model_name is 1x2 cell of names
34-%
35-% Written by Matt Perich. Updated Feb 2017.
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for n in 1 5 7 8 9 10 11; do curl -sL -m 60 -o fig$n.jpg -w "$n %{http_code} %{size_download} %{content_type}\n" "https://iiif.elifesciences.org/lax/48198%2Felife-48198-fig$n-v2.tif/full/1500,/0/default.jpg"; done; for n in 1 2 3; do curl -sL -m 60 -o app$n.jpg -w "app$n %{http_code} %{size_download}\n" "https://iiif.elifesciences.org/lax/48198%2Felife-48198-app1-fig$n-v2.tif/full/1500,/0/default.jpg"; done; pwd
```

Result: the fetched text is not kept.

**Agent**

The code gives an array rotation table, but the file says the orientation is only in Figure 1, so that needs correcting. My figure URL was malformed, so I'll retry it and check two code details.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for f in fig1 fig5 fig7 fig8 fig9 fig10 fig11 app1-fig1 app1-fig2 app1-fig3; do for v in v2 v1 v3; do c=$(curl -sL -m 60 -o $f.jpg -w "%{http_code}" "https://iiif.elifesciences.org/lax:48198%2Felife-48198-$f-$v.tif/full/1500,/0/default.jpg"); echo $f $v $c; [ $c = 200 ] && break; done; done
sed -n 54,175p $TMPDIR/code/TrialData/td_limblab/addCoordPoint2TD.m; cat $TMPDIR/code/TrialData/util/getDifferential.m 2>/dev/null | grep -v '^%' | head -60; ls $TMPDIR/code/TrialData
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig8.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig9.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig10.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig11.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/app1-fig1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/app1-fig2.jpg"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1500x2261, displayed at 1327x2000. Multiply coordinates by 1.13 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/app1-fig3.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat papers/datasets/chowdhury-2020.yaml; cat > $TMPDIR/edit.py <<'EOF'
p='claims/chowdhury-2020.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""origin at the shoulder, the code uses the markers as stored; a fixed shift of origin cannot change a
#   linear predictor with an offset.
""","""origin at the shoulder, the code uses the markers as stored. A fixed shift of origin cannot change a
#   linear predictor with an offset, but subtracting a shoulder marker that moves would. The Methods do
#   not say which is meant, so the stored markers are used, with the subtraction as a variant where
#   a shoulder marker can be identified.
""")
r("""#   the first speed above 10 cm/s. From the code""","""#   the first speed above 10 cm/s; for bumps it searches from 50 ms before the bump. From the code""")
r("""# When the sorted units in the files""","""# Limits the paper does not give. Where the paper says "similar", "comparable", "many" or "generally
# small" with no measure, the limits in the criteria (10%, the protocol's default tolerance; half or a quarter of
# the neurons; one standard deviation; a comparison of medians) are this file's, not the paper's. An outcome that
# rests on one is marked as resting on an assumption. Where a criterion gives no outcome for readings that
# disagree, docs/protocol.md, Author, step 1.6, applies.
#
# When the sorted units in the files""")
r("""    The anterior to posterior direction needs the array's orientation, which the paper gives only
    in Figure 1; the direction is reported against the figure where the files give the orientation.
""","""    The anterior to posterior direction needs the array's orientation. Figure 1 draws posterior to the
    right, with the arrows of both monkeys pointing that way. The code (plotArrayMap.m) turns the
    maps by -55 degrees for Monkey C and -30 for Monkey H, but its comment puts anterior to the right, which is
    the figure turned by 180 degrees. So the orientation is fixed by matching the map to Figure 1C. When it can
    be fixed, reproduced also needs the score to rise towards posterior in both monkeys; when it
    cannot, the direction is reported as not tested.
""")
r("the whole-arm model predicted neural activity\n    better than","the whole-arm model predicted neural activity\n    significantly better than")
r("workspaces better than the hand-only model for 138 of 288 neurons, and worse for 2.","workspaces significantly better than the hand-only model for 138 of 288 neurons, and significantly\n    worse for 2.")
r("""    than half of the neurons in each workspace. Reproduced when both readings hold, not reproduced when neither
    does.""","""    than half of the neurons in each workspace. The limits of 10% and of half are not the paper's (header).
    Reproduced when both readings hold, not reproduced when neither does; when one holds, the outcome is that of the
    reading the author finds best supported, as an assumption.""")
r("""    not reproduced when neither does. The mean speed""","""    not reproduced when neither does; when one holds, the outcome is that of the reading the author finds
    best supported, as an assumption. Neither limit is the paper's (header). The mean speed""")
r("""    per neuron. The paper gives no counts.""","""    per neuron. A neuron with an undefined pR2 in any fold (infinite values are set to missing) counts as
    having no significant difference (code). The paper gives no counts.""")
r("""    folds with its 95% confidence interval (T) (code, actpas""","""    folds with its 95% confidence interval (T), and neurons with an infinite pR2 in a fold are left out of that
    fold (code, actpas""")
r("""    test (T) with the same factor of 6 (code). The paper gives no counts""","""    test (T) with the same factor of 6 (code). The code (addCoordPoint2TD.m) converts the markers as stored,
    with no shift to the shoulder, which matters here as the conversion is not linear. The Methods' origin is
    followed, and the stored origin is a variant; neither says which marker is the shoulder, so that
    is open. The Methods do not define the velocity; the code takes the two angles and the norm of the
    Cartesian velocity vector, which is followed, with the rates of change of the position's angles and
    radius as a variant. The paper gives no counts""")
r("""    has the lower average cVAF; partially reproduced when one or two of the three hold.
""","""    has the lower average cVAF; partially reproduced when one or two of the three hold. The median absolute
    shift the egocentric model predicts is reported beside the actual one, as the paper gives no measure
    of "large".
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header (K). It said the shift of origin to the shoulder cannot matter. That holds only for a fixed shift, so subtracting a moving shoulder marker is added as a variant (Methods, Models of neural activity).
  - Header (A). Added that the code searches for bump onset from 50 ms before the bump (actpas_analysis.m), which the summary left out.
  - Header, new paragraph on limits. The 10%, half, quarter, one standard deviation and median rules are not in the paper; they are now said to be this file's, so that outcomes resting on them are marked as assumed.
  - fig1-receptive-field-maps. The criterion said the orientation is given only in Figure 1; the code gives it too (plotArrayMap.m), with a comment that disagrees with the figure by 180 degrees. Both are now stated, and the direction, which is part of the statement, counts when the orientation can be fixed.
  - fig4-whole-arm-fits-better, fig6-tuning-curves. Added "significantly" to the statements, as the counts are of significant differences (Results).
  - fig5-consistent-across-workspaces, fig8-hand-speed-similar. No outcome was given when only one reading holds; added, and the limits are named as not the paper's.
  - fig9-whole-arm-fits-better, fig11-separability-vs-consistency. Added how the code treats infinite pR2 values (actpas_analysis.m, compareEncoderMetrics.m).
  - app1-fig1-hand-only-beats-egocentric. The criterion did not say that the code leaves out the shift to the shoulder that the Methods state, nor how the velocity is put in spherical coordinates (addCoordPoint2TD.m). Both are added with variants, and the size of the predicted shifts is reported.
  - Not settled. The Methods do not say which marker is the shoulder, or whether the stored markers are already centred on it.
  - Not settled. The 180 degree disagreement between Figure 1 and the comment in plotArrayMap.m needs the mapping files, which a reader does not open.
  - Not settled. The paper gives no measure for "just as much", "similar", "many", "comparable" and "generally small"; the claims that use them rest on assumed limits.
  - Not settled. The text places the session of Figure 8D in Monkey C and the legend in Monkey H; no claim depends on it.
"""
open(p,'w').write(s)
EOF
python $TMPDIR/edit.py && python tools/claims_check.py claims/chowdhury-2020.yaml paper/10.7554-elife.48198.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/chowdhury-2020.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']])"; grep -nE "—|[Rr]ather" claims/chowdhury-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is **ready for an attempt**. I made corrections to eight claims and the header, and left four points open.

**Checker:** `claims/chowdhury-2020.yaml: 19 claims, 19 quotes, 2 statistical values, 0 problems` (same result before and after my edits)

I checked every claim against the paper text, the authors' code at the cited commits, and the published figures behind the by-eye readings. All expected values, tolerances and statistics stand. The paper's main findings each have a claim, and none comes from outside the paper.

**Changes, by claim**
- **Header:**
  - Moving the origin to the shoulder is harmless only if the shift is fixed, so subtracting a moving shoulder marker is now a variant.
  - The code's search for bump onset starts 50 ms before the bump; this was missing.
  - Limits the paper does not give (10%, half, a quarter, one standard deviation, medians) are now labelled as this file's own.
- **`fig1-receptive-field-maps`:** the file said only Figure 1 gives the array orientation, but the code does too, and its comment disagrees with the figure by 180 degrees. Direction now counts when the orientation can be fixed.
- **`fig4-whole-arm-fits-better`, `fig6-tuning-curves`:** the statements now say "significantly", since the paper counts significant differences.
- **`fig5-consistent-across-workspaces`, `fig8-hand-speed-similar`:** added the outcome for when only one of the two readings holds.
- **`fig9-whole-arm-fits-better`, `fig11-separability-vs-consistency`:** added how the code treats infinite pseudo-R2 values.
- **`app1-fig1-hand-only-beats-egocentric`:** the code skips the shift to the shoulder that the Methods state, and the Methods do not define the spherical velocity. Both are now stated with variants, and the size of the predicted shifts is reported.

**Still open**
- The paper does not say which marker is the shoulder, or whether the stored markers are already centred on it.
- The 180-degree disagreement in `fig1-receptive-field-maps` needs the mapping files, which I did not open.
- "Just as much", "similar", "many", "comparable" and "generally small" have no measure in the paper, so outcomes that depend on them rest on assumptions.
- The text assigns the Figure 8D session to Monkey C and the legend to Monkey H. No claim depends on it.

I added the `checks` entry. Only the claims file was edited, and nothing was committed or pushed.

## End of run

36 turns, 2 minutes, $2.20 at API prices, result: success.
