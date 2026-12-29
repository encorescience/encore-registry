# chang-2023 · claims · run 52360467265

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -90; wc paper/*.txt; head -c 1500 paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; grep -v '^$' paper/10.7554-elife.92620.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^$' paper/10.7554-elife.92620.txt | tail -c +29001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^$' paper/10.7554-elife.92620.txt | tail -c +58001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^$' paper/10.7554-elife.92620.txt | tail -c +87001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^$' paper/10.7554-elife.92620.txt | tail -c +116001 | head -c 29000; cat papers/datasets/chang-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/code" && cd "$TMPDIR/code" && git clone https://github.com/YitingChang/cross_modal_task.git repo 2>&1 | tail -3; cd repo && git log --format='%H %ad %s' | head -5; git ls-files | head -200; cat README* | head -80; find . -name '*.m' | xargs wc -l | tail -1
```

```
Cloning into 'repo'...
227631ee133709df979b9914c9031cfa992c3736 Fri May 31 08:21:53 2024 -0400 Update reference
2d1bab7dbb9e89a9361fb07144fb4acdf5c4ede2 Fri May 31 07:50:01 2024 -0400 Create LICENSE.txt
89c8a177a8191fe984b87155c457c609d1292818 Fri May 31 07:39:44 2024 -0400 Add eLife reference
278d6db031bbbed1da53d58f824fd29fffe09e63 Fri May 10 16:46:20 2024 -0400 Update data availability.md
f1f639b58cb0b353a30af992b555b89893961de9 Thu May 9 18:42:55 2024 -0400 Merge branch 'main' of https://github.com/YitingChang/cross_modal_task
+CM/Analysis.m
+CM/BitCode.m
+CM/BlockOnsetOffset.m
+CM/BlockType.m
+CM/CM_matlab2python_v01_forV1inhibition.m
+CM/DLC_Analysis.m
+CM/EFcross3_Array_v2.m
+CM/EFcross3_switchArray_v2.m
+CM/GetFilePaths.m
+CM/Inhibition.m
+CM/LoadSpikes.m
+CM/PCA.m
+CM/Preprocess.m
+CM/Preprocess2.m
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 60 https://api.dandiarchive.org/api/dandisets/000232/versions/0.240510.2038/info/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin); m=d.get('metadata',{})
print(d.get('name')); print(m.get('description')); print(m.get('version'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; git diff --stat 278d6db HEAD | tail -5; cat Figure*/README.md; wc -l Figure*/*.m *.m; cat Figure_1/CM_ROC_tHit_tCR.m Figure_1/CM_behavioral_performance.m
```

```
LICENSE.txt | 21 +++++++++++++++++++++
 README.md   |  2 +-
 2 files changed, 22 insertions(+), 1 deletion(-)

## Figure 1. Touch-evoked activity of individual neurons is modulated by task rules.
<img src="Figure 1.jpg" width="800">

### a.	Schematic of the cross-modal selection task.
### b.	Example behavioral session.
  -- Input: YT084_200124_se.mat (preprocessed data)\
  -- Code: [CM_behavioral_session.m](CM_behavioral_session.m)
### c.	Task design and trial outcomes.
### d.	Fractions of trial outcomes.
  -- Input: cm_ephy_10msBin.mat (processed data)\
  -- Code: [CM_behavioral_performance.m](CM_behavioral_performance.m)
### e.	Reconstructed locations of silicon probes.
### f.	Example unit.
  -- Input: YT084_200201_se.mat (preprocessed data) unit # 127\
  -- Code: [CM_RasterPlot_response.m](CM_RasterPlot_response.m)
### g.	Normalized population activity
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; cat Figure_2/CM_ROC_block_stimulus.m Figure_3/CM_Classification_correctTrials.m
```

```
<persisted-output>
Output too large (46.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a440209c-2125-4ea4-8ee5-44e75a99df45/tool-results/be42n05js.txt

Preview (first 2KB):
%% Correct trials
% tBlock vs. vBlock
% Baseline activity of correct trials in respond-to-touch block vs. respond-to-light blocks
% Chang et al., Fig 2c

% tStim vs. vStim
% Negative controls: baseline activity of correct tactile trials vs. visual trials 
% Positive controls: sensory-evoked activity of correct tactile trials vs. visual trials 
% Chang et al., Fig. 2d-e

% load data array
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
% Import setting 
% mainDir = 'E:\CM_NeuralActivity_Analysis\ROC\block_selectivity';
mainDir = 'E:\CM_NeuralActivity_Analysis\ROC\stimulus_selectivity';

[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; cat Figure_4/*.m
```

```
%% Neural distance
% For each session, trail-averaged tactile hit and tactile correct rejection were used to obtain the top three principal components
% via PCA.
% Activity for each tactile hit and correct rejection trial was projected onto the top-3 PC space. 
% Distance was calculated for each pair of tactile hit and tactile correct rejection at each time point.
% Chang et al. Figure 4b-c

% load data array
load('E:\Data_array\AllTrials_10bin_Smooth\data_array.mat')
% setting 
mainDir = 'E:\CM_NeuralActivity_Analysis\PCA\Distance\Distance_and_pre-stim_state\Trial_activity';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
B=2;
S=2;
D=3;
bin = 0.01;
timeWindow = [-0.1 0.15];
pre_timeBin = round((timeWindow(1)+1)*(1/bin));
post_timeBin = round((timeWindow(2)+1)*(1/bin)) + 1;
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; cat Figure_5/*.m
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a440209c-2125-4ea4-8ee5-44e75a99df45/tool-results/b8ctnhm5p.txt

Preview (first 2KB):
% load data array
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
mainDir = 'E:\CM_Behavior_Analysis\firstHit_distribution';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
B=2; % number of blocks: respond-to-touch and respond-to-light blocks
S=2; % number of stimuli: tactile and visual stimuli
D=3; % number of decisions: lick (including right and left lick) and no lick

%% histogram of trial numbers for the first hit trial (all recSites)    
% tHit vs. vHit
titles = {'Respond-to-touch' 'Respond-to-light'};
u = data_all(ismember(data_all.recSite, recSites), :);
figure('Position',[0 0 750 300])
for tt = 1:2
    subplot(1,2,tt)
    trialNum_firstHit = [];
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; cat Figure_6/photoinhibition_analysis_CM.m CM_data_array.m
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a440209c-2125-4ea4-8ee5-44e75a99df45/tool-results/b13f5iw4w.txt

Preview (first 2KB):
%% Lick probability for individual mice
% Select lick responses based on brain regions of interest
load('E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\photoInh_behav')
Genotypes = {'PV-Cre-Ai32'}; 
% Genotypes = {'PV-Cre-Ai32' 'VGAT-ChR2' 'all'};
inhSites = {'sham' 'S1' 'MM' 'ALM' 'AMM' 'Prt'}; 
% inhSites = {'ALM'}; 

save_path = 'E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\Figures_lick_prob\';

B=2; % respond-to-touch and respond-to-light blocks
S=4; % tactile, visual, short laser catch, long laser catch
L=3; % right, left, no lick
O=3; % no, pre-, post- inhibition 

nboot = 10000; % number for bootstrapping
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 55,282p Figure_2/CM_ROC_block_stimulus.m
```

```
1:trialNum_session(n,neg_tt{tt}(1),neg_tt{tt}(2),neg_tt{tt}(3))));
                firingRates_pos = [firingRates_pos firingRates_pos_tt];
                firingRates_neg = [firingRates_neg firingRates_neg_tt];
            end  
            
            posTrials = num2cell(firingRates_pos,2);
            negTrials = num2cell(firingRates_neg,2);
            posTrialNum = size(firingRates_pos,2);
            negTrialNum = size(firingRates_neg,2);
            binNum = size(posTrials,1);
            % bootstrapped posTrials and negTrials
            [~, posTrials_bootstrapped_ind] = cellfun(@(x) bootstrp(nBoot,[],x), posTrials, 'UniformOutput', false); % Get bootstrapped indexes 
            posTrials_bootstrapped = cellfun(@(x,y) x(y), posTrials, posTrials_bootstrapped_ind, 'UniformOutput', false); % Get bootstrapped values
            posTrials_bootstrapped_matrix = mat2cell(cell2mat(posTrials_bootstrapped),[repmat(posTrialNum,[binNum 1])], [ones([nBoot,1])]); % reshape posTrials_bootstrapped for AUC calculation
            [~, negTrials_bootstrapped_ind] = cellfun(@(x) bootstrp(nBoot,[],x), negTrials, 'UniformOutput', false);  
            negTrials_bootstrapped = cellfun(@(x,y) x(y), negTrials, negTrials_bootstrapped_ind, 'UniformOutput', false);
            negTrials_bootstrapped_matrix = mat2cell(cell2mat(negTrials_bootstrapped),[repmat(negTrialNum,[binNum 1])], [ones([nBoot,1])]); 

            Labels = [ones(posTrialNum,1); zeros(negTrialNum,1)];
            [~,~,~,AUC] = cellfun(@(x,y) perfcurve(Labels,[x(:); y(:)],1),...
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 1,330p Figure_3/CM_Classification_correctTrials.m
```

```
%% Classification of initial states of correct trials 
% Trial-by-trial analysis
% For each session, all correct trials were used to calculate classification accuracy. 
% 
% load data array
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
% Import setting 
mainDir = 'E:\CM_NeuralActivity_Analysis\Classification\CorrectTrials\Trial_by_trial';
B=2;
S=2;
D=3;
bin = 0.1;
timeWindow = [-1 2.5];
analysisWindow = [-1 0.3];
binStart =round((analysisWindow(1)-timeWindow(1))/bin+1);
binEnd = round((analysisWindow(2)-timeWindow(1))/bin);
% initialBin = (0+1)*(1/bin); % -0.1-0s
% initialBin = (0.1+1)*(1/bin); % 0-0.1s
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 330,688p Figure_3/CM_Classification_correctTrials.m
```

```
newOrder = randperm(length(isClass));
                                    isClass = isClass(newOrder);
                                end
                                switch j
                                    case 1 % train
                                        Mdl = fitcdiscr(Ztrial_2D',isClass,'discrimtype','diaglinear'); 
    %                                     Mdl = fitcsvm(Ztrial_2D',isClass);

                                    case 2 % test
                                        prediction = Mdl.predict(Ztrial_2D');
                                        isCorrect = prediction ==isClass;
                                        correctRate(shuffle,comp,session,cv) = sum(isCorrect)/length(isCorrect);
                                        clear Mdl prediction isCorrect 
                                end
                            end
                        end
                    end
                end
                clear Xtrial numOfTrials CVParti_data
            end
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 1,330p Figure_5/CM_Classification_transition.m
```

```
% Classification of initial states of transition trials
% Trial-by-trial analysis
% Initial state: -100 ~ 0 ms activity (100 ms before stimulus onsets)
% We define transition as the time period from the first trial to the first hit trial. 

% Are the initial states of transition trials closer to the initial states of previous block or current block?


% True prediction
% 1. Create the training (90%) and testing (10%) sets for correct trials after transition
% 2. Train the classifier
% 3. Predict the class of transition trials and the testing set

% load data array
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
% Import setting 
mainDir = 'E:\CM_NeuralActivity_Analysis\Classification\Transition\';
B=2;
S=2;
D=3;
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 330,555p Figure_5/CM_Classification_transition.m; cat Figure_5/CM_lickProb_rule_trainsition.m
```

```
end
            
            clear Xtrial numOfTrials 
        end
        
        bootstrapped_test_label(1:length(train_tts),1:numOfSessions,boot) = test_label;
        bootstrapped_test_prob(1:length(train_tts),1:numOfSessions,boot) = test_probability;
        bootstrapped_prediction_label(1:B*2, 1:numOfSessions,boot) = prediction_label;
        bootstrapped_prediction_prob(1:B*2,1:numOfSessions,boot) = prediction_probability;
        bootstrapped_train_label(1:length(train_tts),1:numOfSessions,boot) = train_label;
        bootstrapped_train_prob(1:length(train_tts),1:numOfSessions,boot) = train_probability;

        clear test_label test_probability prediction_label prediction_probability train_label train_probability 
    end
    
    Prediction_summary{i,1} = recSites{i};
    Prediction_summary{i,2} = bootstrapped_test_label;
    Prediction_summary{i,3} = bootstrapped_test_prob;
    Prediction_summary{i,4} = bootstrapped_prediction_label; 
    Prediction_summary{i,5} = bootstrapped_prediction_prob; 
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; cat CM_data_array.m photoinhibition_processing.m
```

```
% pre-stimulus lick and no lick trials
% 
% Construct data array
% Construct firing rate and trial number arrays from MSessionExplorer
% 1) Apply quality filters to select good units 
% 2) Remove outliers (mean firing rates > 50 Hz) 
% 3) Smooth the data (Gaussian kernel) for 10 ms bin
% 4) Remove pre-stimulus compulsive licking trials (lick within 1 sec before stimulus onsets)
% 5) Remove post-stimulus compulsive licking trials (lick within 0.1 sec after stimulus onsets)
% 6) Remove the sessions if the numbers of some trial types are less than 2
% except for TTV (respond to touch block, tactile stimulus, lick left) and
% VVT (respond to light block, visual stimulus, lick right)trials.
% 7) Remove sessions with poor performance (
    % 1. hit rate (visual and tactile stimuli) >= 35% 
    % 2. block performance (touch and light) >=  55% 
    % 3. overall performance >= 60%
    
% Outputs
% Data array for each session includes mouse id, date, recoding site, firing rate array, and trial number array.
% For each mouse, data array of sessions are concatenated and saved.
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 150,460p Figure_6/photoinhibition_analysis_CM.m
```

```
% Save fig
            fig = gcf;
            inhFigPath = fullfile(save_path,[mouseName,'_' inhSite '.pdf']);
            print(inhFigPath,'-dpdf','-painters','-loose');
            clear data_bootstrapped
        end
    end
end

%% compare to no manipulation
% Multilevel_bootstrap
% resample mice with replacement
% resample session with replacement
% resample trials with replacement 

load('E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\photoInh_behav')
inhSites = {'sham' 'S1' 'MM' 'ALM' 'AMM' 'Prt'}; 

Genotypes = {'PV-Cre-Ai32'}; 
B=2; % respond-to-touch and respond-to-light blocks
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 460,712p Figure_6/photoinhibition_analysis_CM.m; cat Figure_4*supp*/CM_coding_dimension_bootstrapping.m
```

```
plot(line,'Color',[0.7 0.7 0.7])
                set(gca, 'box','off','TickDir','out');
                ylim([0 1]);
                xlim([0.5 2.5])
                xticks(1:2); 
                xticklabels({'Hit' 'FA'})
                title(optoNames{o})
                if o == 1
                    ylabel({blockNames{b};'p(lick)'})
                else                
                    ax = gca; ax.YAxis.Visible = 'off';
                end  
            end
        end
        sgtitle(sgtitles{e}) 
        % Save fig
        fig = gcf;
        inhFigPath = fullfile(save_path,['Hit_FA_' inhSite '.pdf']);
        print(inhFigPath,'-dpdf','-painters','-loose');
        
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; grep -n "function" +CM/Process.m +CM/Statistics.m +CM/Inhibition.m +CM/Analysis.m; cat +CM/Inhibition.m +CM/Statistics.m | head -c 30000
```

```
<persisted-output>
Output too large (32.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a440209c-2125-4ea4-8ee5-44e75a99df45/tool-results/bt1ana8xf.txt

Preview (first 2KB):
+CM/Process.m:4:        function summary_firstHit = GetFirstHitInfo(se)
+CM/Process.m:87:        function [isGoodPerf, behavPerformance] = GetBehavPerf(se)
+CM/Process.m:148:        function [isEarlyTrans, isLateTrans, isNotTrans, isBeforeCue, isAfterCue] = GetTransitionInfo(se)
+CM/Process.m:252:        function trialNumber = GetTrialNumber(se)
+CM/Statistics.m:2:    % getShuffleData and getTestTrainTrials are modified dPCA functions.
+CM/Statistics.m:5:      function [resampled_Xtrial] = bootstrp(Xtrial,numOfTrials,B,S,D)
+CM/Statistics.m:25:        function [resampled_Xtrial, resampled_numOfTrials] = Multi_bootstrp(Xtrial,numOfTrials,B,S,D)
+CM/Statistics.m:51:        function [resampled_Xtrial, resampled_numOfTrials] = Multi_bootstrp_correct(Xtrial,numOfTrials,S,C)
+CM/Statistics.m:73:        function firingRates = getDataArray4dPCA(firingRates, recSite, timeBin, B)
+CM/Statistics.m:92:%         function [XShuffle, XtrialShuffle] = getShuffledData(Xtrial,numOfTrials)
+CM/Statistics.m:135:        function [XShuffle, XtrialShuffle] = getShuffledData(Xtrial,numOfTrials)
+CM/Statistics.m:180:        function [Xtest, Xtrainfull] = getTestTrainTrials(Xtrial, numOfTrials, varargin)
+CM/Statistics.m:205:        function [Ztest, Ztrain] = getTestTrainTrials_CV(Xtrial, X, numOfTrials,S,D,C,nCV,varargin)
+CM/Statistics.m:236:        function [Ztest, Ztrain] = getTestTrainTrials_CV_correct(Xtrial, X, numOfTrials,S,C,nCV,varargin)
+CM/Inhibition.m:3:        function behavSummary = GetBehavInfo(seFilePaths)
+CM/Inhibition.m:244:        function  [isAllPassed, behavPerformance] = PerfControl(data)
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; for f in GetBehavPerf GetTransitionInfo GetFirstHitInfo GetTrialNumber; do awk -v f="$f" '/^ *function /{p=($0 ~ f)} p' +CM/Process.m; done | head -c 28000
```

```
function [isGoodPerf, behavPerformance] = GetBehavPerf(se)
            % Threshold for performance
            hitThreshold = 0.35;
            blockThreshold = 0.55;
            overallThreshold = 0.60;

            % Load trial type index
            trialTypes = {'TTT', 'TTV', 'TTN', 'TVT', 'TVV', 'TVN',...
                  'VTT', 'VTV', 'VTN', 'VVT', 'VVV', 'VVN'};
            ttInd = se.GetColumn('behavValue', trialTypes);

            ttInd_sum = sum(ttInd);
            tBlock_total = sum(ttInd_sum(1:6),2);
            vBlock_total = sum(ttInd_sum(7:end),2);

            tBlock_Hit = ttInd_sum(1)/tBlock_total;
            tBlock_CR = ttInd_sum(6)/tBlock_total;
            tBlock_Miss = ttInd_sum(3)/tBlock_total;
            tBlock_FA = (ttInd_sum(2)+ttInd_sum(4)+ttInd_sum(5))/tBlock_total;
            tHitRate =  ttInd_sum(1)/sum(ttInd_sum(1:3));
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; grep -rniE "false alarm|tFA|VTT|permut" --include=*.m . | grep -viE "colors|title" | cut -c1-200 | head -50; grep -n "nboot\|nBoot\|rng\|s=3\|LaserCatch\|delta_sens.*=\|pFA\|pHit" Figure_6/photoinhibition_analysis_tactileDetection.m | cut -c1-180 | head -90
```

```
./Figure_6–figure_supplement_2/photoinhibition_analysis_CM.m:368:% respond-to-light block: sensitivity = vHit - tFA_left_lick
./Figure_6–figure_supplement_2/photoinhibition_analysis_CM.m:384:tt = {[1 1 1] [1 2 1]; [2 2 2] [2 1 2]}; % tHit vFA; vHit tFA
./Figure_6–figure_supplement_2/photoinhibition_analysis_CM.m:411:                        pFA = mean(FA);% false alarm rate
./Figure_6–figure_supplement_2/photoinhibition_analysis_CM.m:503:tt = {[1 1 1] [1 2 1]; [2 2 2] [2 1 2]}; % tHit vFA; vHit tFA
./Figure_6–figure_supplement_2/photoinhibition_analysis_CM.m:533:                            pFA = mean(FA);% false alarm rate
./+CM/Inhibition.m:442:            % false alarm rate
./+CM/Process.m:95:                  'VTT', 'VTV', 'VTN', 'VVT', 'VVV', 'VVN'};
./+CM/Process.m:123:            vBlock_VTT = ttInd_sum(7)/vBlock_total; % rule error
./+CM/Process.m:128:                tBlock_TVT tBlock_TVV tBlock_TTV vBlock_VTV vBlock_VTT vBlock_VVT...
./+CM/Process.m:134:                         'tBlock_TVT', 'tBlock_TVV', 'tBlock_TTV', 'vBlock_VTV', 'vBlock_VTT', 'vBlock_VVT'...
./+CM/Process.m:151:                  'VTT', 'VTV', 'VTN', 'VVT', 'VVV', 'VVN'};
./+CM/Process.m:220:                first_VTT = find(ttInd(vBlock_start_trial(vbn):vBlock_end_trial(vbn),7),1)+vBlock_start_trial(vbn)-1;
./+CM/Process.m:227:                    if ~isempty(first_VVV) && ~isempty(first_VTT)
./+CM/Process.m:228:                        if first_VTT<first_VVV % rule FA before Hit
./+CM/Process.m:229:                            isEarlyTrans(vBlock_start_trial(vbn):first_VTT) = 1; % The first VTT is included. 
./+CM/Process.m:230:                            isLateTrans(first_VTT+1:first_VVV-1) = 1; % The first VTT and the first VVV are not included.
./+CM/Process.m:234:%                     elseif ~isempty(first_VVV) && isempty(first_VTT) 
./+CM/Process.m:236:%                     elseif isempty(first_VVV) && ~isempty(first_VTT) 
./+CM/Process.m:237:%                         isEarlyTrans(vBlock
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 1,120p Figure_4*supp*/CM_coding_dimension_lick_trials.m; sed -n 1,75p Figure_1*supp*2/CM_grand_average_and_peak_activity.m; sed -n 1,90p Figure_1/CM_zScore.m; diff Figure_6/photoinhibition_analysis_CM.m Figure_6*supp*2/photoinhibition_analysis_CM.m | head -40
```

```
%% Figure_4�figure supplement_1 g-h
% Calculate choice coding dimensions using lick right and lick left trials in respond-to-touch and respond-to-light blocks
% For stimulus coding dimensions, (1) all tactile vs visual trials (including no lick trials) or (2) tactile vs visual trials
% (excluding no lick trials).

load('E:\Cross-Modal_Project\Data_array\AllTrials_10bin_Smooth\data_array.mat')
% setting 
mainDir = 'E:\Cross-Modal_Project\Revision\coding_dimensions';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
B=2;
S=2;
D=3;
bin = 0.01;
rng(15)

timeWindow = [-0.1 0.15]; % normalization window 
analysisOn_Bin = round((timeWindow(1)+1)*(1/bin));
analysisOff_Bin = round((timeWindow(2)+1)*(1/bin)) + 1;
time = timeWindow(1):bin:timeWindow(2)+bin;
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 3,160p +CM/Inhibition.m; sed -n 244,307p +CM/Inhibition.m
```

```
function behavSummary = GetBehavInfo(seFilePaths)
            % Input: 
            %         seFilePaths: file paths for MSessionExplorers
            % Output: table of behavioral performance 
            %         MouseName: mouse name
            %         seshDate: session date
            %         Genotype: genotype 
            %         inhSite: inhibition site
            %
            %         data: a 4D logical array (b,s,l,o) for lick info in different conditions 
            %               b: respond-to-touch (1) and respond-to-light (2) blocks
            %               s: tactile (1), visual (2), no (3-5) stimuli
            %               l: right (1), left (2), no (3) licks
            %               o: no (1), pre- (2), post- (3) optoinhibition 
            %               For example, data(1,1,1,2) includes all tactile stimulus trials in respond-to-touch blocks and 
            %               optoinhibition is before stimulus onsets. 
            %               One means right lick is detected whereas zero does not for that trial. 
            
            %               Note: For trials without stimuli, 
            %               s=3 for all catch trials, s=4 for short catch trials (0.8 sec), s=5 for long catch trials (2 sec);
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 160,243p +CM/Inhibition.m; sed -n 308,500p +CM/Inhibition.m; sed -n 25,50p +CM/Statistics.m; sed -n 135,180p +CM/Statistics.m; sed -n 320,335p Figure_6/photoinhibition_analysis_tactileDetection.m
```

```
% Trials with stimuli (s=1:2) 
                for b=1:B
                    block = block_idx{b};
                    for s=1:2
                        stim = stim_idx{s};
                        for l=1:L
                            lick = lick_idx{l};
                            for o=1:O
                                opto = opto_idx{o};
                                data(b,s,l,o) = {lick(block & stim & opto & ~isLick_censor & ~isLick_grace)}; 
                                trialNum_tBlock(b,s,l,o) = {tBlockInd(block & stim & lick & opto & ~isLick_censor & ~isLick_grace)};
                                trialNum_vBlock(b,s,l,o) = {vBlockInd(block & stim & lick & opto & ~isLick_censor & ~isLick_grace)};
                                transition_array(b,s,l,o) = {transitionInd(block & stim & lick & opto & ~isLick_censor & ~isLick_grace)};
                            end
                        end
                    end
                end

                % Trials without stimuli (s=3 for short, s=5 for long catch trials); 
                % o=1 for ITI of laser catch trials, 
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
ls "$TMPDIR/code/repo"/Figure_4*supp*/ "$TMPDIR/code/repo"/Figure_1*supp*2/; ls claims/ | grep -vE yaml | head; sed -n 1,60p claims/finkel* 2>/dev/null | head -80; sed -n 1,110p claims/athalye-2023.yaml
```

```
/tmp/claude-1001/code/repo/Figure_1–figure_supplement_2/:
CM_grand_average_and_peak_activity.m
Figure 1—figure supplement 2.jpg
README.md

/tmp/claude-1001/code/repo/Figure_4–figure_supplement_1/:
CM_coding_dimension.m
CM_coding_dimension_bootstrapping.m
CM_coding_dimension_lick_trials.m
Figure 4—figure supplement 1.jpg
README.md
churchland-2010
fujimoto-2026
fujisawa-2008
gao-2025
gillon-2023
girardeau-2017
grosmark-2016
kauvar-2025
kim-2023
[... 111 more lines not kept]
```

**Agent**

The code settles most open details, and it differs from the Methods in a few places, which I'll record as variants. A few last look-ups, then I'll write the file.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; sed -n 90,150p Figure_1/CM_zScore.m; sed -n 170,250p Figure_6/photoinhibition_analysis_tactileDetection.m; sed -n 5,40p +CM/Analysis.m; sed -n 125,206p Figure_1*supp*2/CM_grand_average_and_peak_activity.m; sed -n 455,500p Figure_6/photoinhibition_analysis_tactileDetection.m
```

```
Xtrial_tt = Xtrial(:,tts{s,tt}{1},tts{s,tt}{2},tts{s,tt}{3},:,:);
            % zScore
            X_tt = squeeze(nanmean(Xtrial_tt,[2,3,4,6])); % average across trials and different types of FA
            X_tt_normalized = (X_tt - Baseline_mean)./Baseline_std; 
            % bootstrapping for each time bin 
            X_tt_normalized = num2cell(X_tt_normalized,1); 
            bootstat = cellfun(@(x) bootstrp(nboot,@mean,x), X_tt_normalized, 'UniformOutput', false);      
            bootstat_sorted = cellfun(@(x) sort(x), bootstat, 'UniformOutput', false);
            bootstrap_summary = cellfun(@(x) [mean(x), x(nboot*0.025), x(nboot*0.975)]', bootstat_sorted,'UniformOutput', false);
            bootstrap_summary = cell2mat(bootstrap_summary); % rows: time bin, columns: mean, lower CI, upper CI           

            plot(time,bootstrap_summary(1,:),'Color', tt_colors{tt}); hold on;
            fill(time_bw, [bootstrap_summary(2,:), fliplr(bootstrap_summary(3,:))],...
                tt_colors{tt},'FaceAlpha', 0.3, 'Linestyle', 'none');
            plot(stimWindow, [1.2 1.2],'k','Linewidth',2)
            set(gca, 'box','off','TickDir','out')
            xlim(plotWindow);ylim([-0.2 1.2]);
            ylabel('Normalized firing rates')
            xlabel('Time from stimulus onset (s)')
            title(titles{s})
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; mkdir -p ../img; cp "Figure_5/Figure 5.jpg" ../img/f5.jpg; cp "Figure_1/Figure 1.jpg" ../img/f1.jpg; cp Figure_6/"Figure 6.jpg" ../img/f6.jpg; cp Figure_1*supp*1/*.jpg ../img/f1s1.jpg; ls -la ../img; realpath ../img
```

```
total 3280
drwxr-xr-x 2 runner runner    4096 Dec 28 18:56 .
drwxr-xr-x 4 runner runner    4096 Dec 28 18:56 ..
-rw-r--r-- 1 runner runner  846229 Dec 28 18:56 f1.jpg
-rw-r--r-- 1 runner runner 1560252 Dec 28 18:56 f1s1.jpg
-rw-r--r-- 1 runner runner  497552 Dec 28 18:56 f5.jpg
-rw-r--r-- 1 runner runner  438711 Dec 28 18:56 f6.jpg
/tmp/claude-1001/code/img
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img/f5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img/f1.jpg"
}
```

Result: no output.

## Prompt

[Image: original 2018x2452, displayed at 1646x2000. Multiply coordinates by 1.23 to map to original image.]

**Agent**

Everything needed is in hand; writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/chang-2023.yaml <<'EOF'
# Claims for Chang, Finkel, Xu & O'Connor (2024), "Rule-based modulation of a sensorimotor
# transformation across cortical areas", eLife 12:RP92620, on DANDI:000232.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (eLife, 6 June 2024, doi 10.7554/eLife.92620.3), full text as in
# paper/10.7554-elife.92620.txt: Abstract, Introduction, Results, Discussion, Materials and methods,
# Table 1, the legends of Figures 1 to 6, Data availability. No PDF was supplied. The paper's
# supplement is its figure supplements (Figure 1 S1 and S2, Figure 3 S1, Figure 4 S1, Figure 5 S1,
# Figure 6 S1 and S2). Their legends are NOT in the text supplied. Every number used here from a
# figure supplement is printed in the Results, which is quoted; what the panels show was read from
# the README files of the paper's code. Panels of Figures 1 and 5 were looked at as the images in
# the code repository.
#
# Code read: https://github.com/YitingChang/cross_modal_task at commit
# 227631ee133709df979b9914c9031cfa992c3736 (2024-05-31). The paper archives commit
# 278d6db031bbbed1da53d58f824fd29fffe09e63 (Software Heritage); the later commits add only a licence
# and a README reference. MATLAB scripts, one folder per figure; CM_data_array.m builds the firing
# rate arrays, +CM/Process.m the trial outcomes, session filter and transitions, +CM/Inhibition.m the
# lick data of the inhibition sessions, +CM/Statistics.m the bootstrap and shuffle. The code reads
# the authors' own processed files, not the NWB files. The test of tactile hits against tactile false
# alarms (claim disc-thit-tfa-similar) was not found in it.
#
# Data the paper used, as it reports them.
# - Task. Head-fixed mice, tactile (single right whisker, 20 Hz, 0.15 s) and visual (470 nm LED,
#   0.15 s) stimuli interleaved at random, in alternating respond-to-touch and respond-to-light
#   blocks (4 to 6 blocks per session, 54 to 66 trials per block). Lick right to touch in
#   respond-to-touch blocks, lick left to light in respond-to-light blocks. Answer period 0.1 to 2 s
#   from stimulus onset. On the 9th trial of a block a free drop from the correct port cues the switch.
# - Recordings. 12 mice (EF0147, EF0148, EF0150, EF0151, JL005, YT071, YT080, YT081, YT083, YT084,
#   YT085, YT086 in Table 1), 64-channel silicon probes in the left hemisphere, one area per session,
#   Kilosort and Phy. S1 6 mice, 10 sessions, 177 neurons; S2 5 mice, 8 sessions, 162 neurons; MM 7
#   mice, 9 sessions, 140 neurons; ALM 8 mice, 13 sessions, 256 neurons. AMM was recorded too. The
#   code calls MM "left wM2".
# - Inhibition, cross-modal task. 7 Pvalb-cre;Ai32 mice (YT053, YT080, YT081, YT083 to YT086),
#   bilateral 473 nm light. S1/S2 4 mice, 10 sessions; MM 4 mice, 11 sessions; ALM 4 mice, 10
#   sessions; AMM 7 mice, 21 sessions; PPC 7 mice, 21 sessions; sham 7 mice, 28 sessions. The code
#   calls S1/S2 "S1" and PPC "Prt".
# - Inhibition, simple tactile detection task. 5 Pvalb-cre;Ai32 mice (YT091 to YT095). S1/S2 3 mice,
#   3 sessions; MM 3 mice, 5; ALM 3 mice, 4; AMM 3 mice, 4; PPC 3 mice, 4; sham 5 mice, 9 sessions.
# - Variables used: spike times of curated units and their area, stimulus type and onset, block type,
#   right and left lick times or the scored response, laser onset and offset, inhibited area.
# - Deposits. NWB at DANDI:000232 (paper's version 0.240510.2038); processed MATLAB tables at Zenodo
#   doi:10.5281/zenodo.11176244 (named by the code as cm_ephy_10msBin.mat, cm_ephy_100msBin.mat,
#   cm_inh.mat, td_inh.mat). Which of these experiments the dandiset holds is the author's to find.
#
# Shared method, from the Methods and, where they are silent, the code (cited). The claims use it
# unless they say otherwise.
# - Trial types. tHit, right lick to touch in respond-to-touch blocks; tCR, no lick to touch in
#   respond-to-light blocks; vHit, left lick to light in respond-to-light blocks; vCR, no lick to
#   light in respond-to-touch blocks. Misses are no licks to the relevant stimulus. False alarms are
#   licks to the irrelevant stimulus or at the wrong port. Correct trials are the first four.
# - Trials removed. The last 20 trials of each session; trials with a lick in the grace (0 to 0.1 s)
#   or censor (-0.2 to 0 s) period; for the neural analyses, trials with a lick in the 1 s before
#   the stimulus (about 25%). Trials with the free drop have block type "Change" in the code and
#   belong to no trial type (Process.m, CM_data_array.m header).
# - Sessions removed. Overall performance below 60% correct, either block below 55%, or tactile or
#   visual hit rate below 35% (Methods). The code also drops recording sessions with fewer than 2
#   trials of any of ten of the twelve block by stimulus by response types (CM_data_array.m).
# - Units removed. Inter-spike-interval violations (1.5 ms) above 0.5%, L-ratio above 0.1, spikes
#   present in less than 90% of the session, or cumulative drift above 40 um (Methods). The code also
#   drops units with a mean rate above 50 Hz (CM_data_array.m); the Methods do not say so.
# - Rates. Evoked analyses use 10 ms bins smoothed with a Gaussian kernel (50 ms; in the code a
#   5-bin window of MATLAB smoothdata 'gaussian'). Pre-stimulus analyses use one 100 ms bin,
#   unsmoothed. The array runs from -1 to 2.5 s.
# - Soft normalization for population analyses, (response - mean)/(range + 5) per neuron (Methods).
#   The code takes mean and range over the trial-averaged responses of all twelve trial types from
#   -0.1 to 0.15 s (Figure 4 scripts).
# - Discriminability. Area under the ROC curve (AUC) per neuron, bootstrap of trials within each
#   class, 1000 samples. The confidence interval is Bonferroni corrected for the neurons of the area,
#   0.05/N; with 1000 samples the code's bounds are the smallest and largest of the samples. A
#   neuron's AUC is the mean of its bootstrap samples (CM_ROC_tHit_tCR.m, CM_ROC_block_stimulus.m).
# - Bootstrap confidence intervals. Hierarchical non-parametric bootstrap, 1000 iterations, 95%
#   percentile bounds (Methods). For decoding, transitions and coding dimensions the code resamples
#   sessions, then neurons, then trials, and averages over sessions. For inhibition it resamples mice,
#   then sessions, then trials, and averages over sessions within a mouse and then over mice; it uses
#   10000 iterations. An effect is significant when the interval does not include 0.
# - Tolerances. The printed s.e.m. or the smaller half-width of the printed 95% interval when the
#   paper gives one, otherwise 10% of the value. Other tolerances give their reason in the criterion.
#
# Differences between Methods and code, and details left open, that bear on several claims.
# - Mice in the decoding bootstrap. The Methods list mice among the levels resampled but test decoding
#   "across sessions"; the code does not resample mice. The code's scheme is used; resampling mice
#   first is a variant.
# - Soft normalization constant. The Methods add 5 to the range. The code adds nothing (Figure 4b, c),
#   5 to the reference and 0.01 to the projected trials (Figure 4e, f), or 0.01 (coding dimensions).
#   The Methods are used for the main result, the code's constant is a variant. The decoders use a
#   z-score, (x - mean)/(sd + 0.01), which cannot change a linear discriminant except by rounding.
# - Bin offset. In the Figure 4 scripts the first bin taken is number 90, which by our reading of
#   CM_data_array.m covers -0.11 to -0.10 s, so the code's windows start 10 ms before the stated
#   ones. The stated windows are used, the shifted ones are a variant.
# - Discriminant type. The Methods say MATLAB 'fitcdiscr' only; the Figure 3 code sets the diagonal
#   linear type (pooled variances, no covariances), with class priors from the training trials. The
#   code is followed; the full linear discriminant is a variant.
# - Random seeds, folds and splits are random; the standard choice is one fixed seed.
schema_version: 2
paper: doi:10.7554/elife.92620
claims:
- id: fig1d-trial-outcomes
  statement: The fractions of hits, correct rejections, misses and false alarms are similar under the
    two rules, 36, 38, 13 and 13% in respond-to-touch blocks and 35, 40, 14 and 12% in
    respond-to-light blocks.
  source: Figure 1d and its legend
  quote: The fractions of trial outcomes were similar between the respond-to-touch and respond-to-light
    rules
  expected:
  - {quantity: "hits, respond-to-touch", value: 36, tolerance: 1, unit: "%"}
  - {quantity: "hits, respond-to-light", value: 35, tolerance: 2, unit: "%"}
  - {quantity: "correct rejections, respond-to-touch", value: 38, tolerance: 1, unit: "%"}
  - {quantity: "correct rejections, respond-to-light", value: 40, tolerance: 1, unit: "%"}
  - {quantity: "misses, respond-to-touch", value: 13, tolerance: 1, unit: "%"}
  - {quantity: "misses, respond-to-light", value: 14, tolerance: 1, unit: "%"}
  - {quantity: "false alarms, respond-to-touch", value: 13, tolerance: 1, unit: "%"}
  - {quantity: "false alarms, respond-to-light", value: 12, tolerance: 1, unit: "%"}
  criterion: Per session, the count of each outcome over all scored trials of the block type; averaged
    over a mouse's sessions, then over the 12 recorded mice (CM_behavioral_performance.m and
    Process.m, GetBehavPerf). Sessions are the S1, S2, MM and ALM recordings. Tolerances are the
    printed s.e.m. The paper names no test for "similar", so the claim is judged on the values,
    rounded to whole percent as printed. Reproduced when all eight are within tolerance; partially
    reproduced when at least five are. The code computes this after removing trials with a lick from
    -1 to 0.1 s; the Methods state the 1 s rule for neural activity only. Readings are (a) the code's
    trials and (b) only grace and censor licks removed.
- id: fig1d-performance-equal
  statement: Mice perform equally well under the two rules, about 75% correct in each (74% touch, 75%
    light), with no significant difference.
  source: Results, first section, paragraph 2; Figure 1d
  quote: yielded performance of approximately 75% correct for both respond-to-touch and respond-to-light
    blocks
  statistics:
  - test: paired sample t-test
    p: 0.56
    n: 12 mice
  expected:
  - {quantity: "correct, respond-to-touch blocks", value: 74, tolerance: 1, unit: "%"}
  - {quantity: "correct, respond-to-light blocks", value: 75, tolerance: 1, unit: "%"}
  criterion: Percent correct is hits plus correct rejections over all trials of the block type
    (Methods), averaged over sessions within a mouse (CM_behavioral_performance.m). A claim of
    absence, judged on the paper's two-tailed paired t-test over 12 mice. Reproduced when p >= 0.05
    and both means, rounded to whole percent, are within tolerance (the printed s.e.m.); partially
    reproduced when only the test agrees; not reproduced when p < 0.05. The two readings of the trials
    removed are those of fig1d-trial-outcomes.
- id: fig1-lick-onsets-after-stimulus
  statement: Almost all lick onsets (97%) come more than 150 ms after stimulus onset, so the 0 to 150
    ms window is little affected by licking.
  source: Results, first section, paragraph 4; repeated in the Discussion, paragraph 2
  quote: We restricted analysis to the 150 ms period of stimulus delivery, to focus on rule-dependent
    processing that was not influenced by overt movements (97% of lick onsets occurred >150 ms after
    stimulus onset).
  expected:
    quantity: share of lick onsets later than 150 ms
    value: 97
    tolerance: 3
    unit: "%"
  criterion: The tolerance is 3 points because the share is bounded at 100% and 10% of the value would
    accept almost any result. The paper does not say which licks are counted. Readings are the first
    lick after the stimulus in (a) tHit trials, the only lick trials in the tHit and tCR comparison
    the sentence is about; (b) all trials with a lick response, both stimuli and both rules. Trials
    with licks at 0 to 0.1 s are already removed (Methods), so the early licks counted lie between
    0.1 and 0.15 s. Reproduced when one reading is within tolerance.
- id: fig1g-alm-gating
  statement: In ALM the response to tactile stimuli in respond-to-light blocks is reduced but still
    present, while visual stimuli evoke no response.
  source: Discussion, paragraph 3; Figure 1g
  quote: Responses to tactile stimuli within a respond-to-light block were significantly reduced but
    still observable in ALM ... In contrast, we did not observe visually evoked activity in ALM
  criterion: As in Figure 1g and CM_zScore.m, each neuron's trial-averaged rate for correct trials is
    z-scored by the mean and standard deviation of its rate from -1 to 0 s over all trials and bins,
    then averaged over the 256 ALM neurons with a bootstrap 95% interval over neurons, 1000 samples.
    The paper names no test for this sentence, so it is judged on these intervals. The window is the
    0 to 150 ms of stimulus delivery, the paper's window for evoked activity free of licking.
    Reproduced when, for the mean over the window, the tCR interval lies above 0, the tCR and tHit
    intervals do not overlap, and the vCR interval includes 0. vCR is the visual condition without
    a lick; vHit is shown too, as its later rise in the figure comes with licking. Partially
    reproduced when two of the three hold. Readings of the measure are (a) the window mean and (b) the
    10 ms bins of the window, where a response is at least three consecutive bins with an
    interval above 0, the paper's rule for Figure 1h.
- id: fig1s1k-amm-visual
  statement: The anteromedial motor cortex (AMM) shows visually evoked activity in the task.
  source: Results, inhibition section, paragraph 1; Figure 1, figure supplement 1i to 1k
  quote: We recorded from AMM in our cross-modal sensory selection task and observed visually evoked
    activity
  criterion: Population activity in AMM z-scored and averaged as in fig1g-alm-gating (the code
    repository's README gives the same normalization for panel k). The paper names no test and gives no
    number of AMM neurons. Reproduced when the bootstrap 95% interval of the mean z-score lies above 0
    for visual trials. The paper does not say which visual trials or window. Readings are (a) vHit and
    (b) vCR trials, each over the 0 to 150 ms window; three consecutive 10 ms bins above 0 in that
    window also count, as in fig1g-alm-gating.
- id: fig1s2b-rates-span-orders
  statement: Activity varies by orders of magnitude across neurons.
  source: Results, first section, paragraph 3; Figure 1, figure supplement 2b
  quote: Across neurons, activity varied by orders of magnitude
  criterion: Figure supplement 2b shows, per area, the distribution of each neuron's peak
    trial-averaged rate during the stimulus (0 to 150 ms, 10 ms bins, smoothed) in tHit and in tCR
    trials (CM_grand_average_and_peak_activity.m). Reproduced when the largest peak is at least 100
    times the smallest non-zero peak ("orders", so two or more) over the neurons of the four
    areas pooled, for both trial types. Each area alone, and the 5th to 95th percentile ratio, are
    reported.
- id: fig1h-thit-tcr-discriminability
  statement: Between 18 and 33% of neurons in each area discriminate tactile hits from tactile correct
    rejections during the stimulus, 28.8% in S1, 17.9% in S2, 32.9% in MM and 23.4% in ALM.
  source: Results, first section, paragraph 4; Figure 1h
  quote: We found that 18-33% of neurons in these cortical areas had area under the receiver-operating
    curve (ROC) (AUC) values significantly different from 0.5, and therefore discriminated between tHit
    and tCR trials
  expected:
  - {quantity: "significant neurons, S1", value: 28.8, tolerance: 2.9, unit: "%"}
  - {quantity: "significant neurons, S2", value: 17.9, tolerance: 1.8, unit: "%"}
  - {quantity: "significant neurons, MM", value: 32.9, tolerance: 3.3, unit: "%"}
  - {quantity: "significant neurons, ALM", value: 23.4, tolerance: 2.3, unit: "%"}
  criterion: AUC of tHit against tCR per 10 ms bin (smoothed rates) from 0 to 150 ms. A neuron is
    significant when the Bonferroni corrected 95% interval excludes 0.5 in at least three consecutive
    bins (Methods, legend, CM_ROC_tHit_tCR.m; the code does not require the three bins to have the
    same sign). Reproduced when all four percentages are within tolerance; partially reproduced when
    two or three are.
- id: fig1h-enhanced-when-relevant
  statement: Most neurons that discriminate tactile hits from tactile correct rejections respond more
    strongly when the touch is behaviorally relevant (AUC above 0.5).
  source: Results, first section, paragraph 4; Figure 1h
  quote: the distribution of AUC values for discriminative neurons showed that the majority had enhanced
    responses (AUC >0.5) to tactile stimuli that were behaviorally relevant
  depends_on: [fig1h-thit-tcr-discriminability]
  criterion: Among the significant neurons of fig1h-thit-tcr-discriminability, the share with a mean
    AUC above 0.5 over the 0 to 150 ms bins, tHit as the positive class (CM_ROC_tHit_tCR.m).
    Reproduced when it exceeds 50% in each of the four areas; partially reproduced when it does so for
    the areas pooled only.
- id: disc-thit-tfa-similar
  statement: Responses to rewarded tactile hits and unrewarded tactile false alarms are similar; almost
    no neuron differs (S1 0 of 177, S2 2 of 162, MM 0 of 140, ALM 6 of 256).
  source: Discussion, paragraph 2; Methods, comparison of tHit and tactile false alarms
  quote: neural responses on tHit and tactile false alarms were similar, despite the fact that hits but
    not false alarms were rewarded
  expected:
  - {quantity: "differing neurons, S1", value: 0, tolerance: 2, unit: neurons}
  - {quantity: "differing neurons, S2", value: 2, tolerance: 2, unit: neurons}
  - {quantity: "differing neurons, MM", value: 0, tolerance: 2, unit: neurons}
  - {quantity: "differing neurons, ALM", value: 6, tolerance: 2, unit: neurons}
  criterion: Per neuron, the Euclidean distance between the mean PSTHs of tHit and of tactile false
    alarms with a right lick in respond-to-light blocks, 0 to 250 ms from onset, tested against the
    distances after permuting trial labels, at 0.05 Bonferroni corrected for the area's neurons
    (Methods). The tolerance of 2 neurons is a counting allowance, as 10% of 0 is 0. A claim of
    absence, judged on this test. Reproduced when all four counts are within tolerance; not
    reproduced when more than 5% of the neurons of any area differ; partially reproduced between.
    The code of this test is not in the repository. Open are the PSTH bins (10 ms, smoothed, as the
    Methods state for evoked responses) and the number of permutations. Readings are (a) 1000, as in
    the paper's other permutation test, where only p = 0 can pass the corrected level; (b) enough to
    resolve it (at least 20 N/0.05). The test is one-tailed for larger distances, as in Figure 4c.
- id: disc-no-lick-mostly-cr
  statement: Most no-lick trials are correct rejections, 75% in respond-to-touch and 76% in
    respond-to-light blocks.
  source: Discussion, paragraph on no-lick trials
  quote: >-
    While the majority of no-lick trials were correct rejections (respond-to-touch: 75%;
    respond-to-light: 76%)
  expected:
  - {quantity: "correct rejections among no-lick trials, respond-to-touch", value: 75, tolerance: 7.5, unit: "%"}
  - {quantity: "correct rejections among no-lick trials, respond-to-light", value: 76, tolerance: 7.6, unit: "%"}
  criterion: Correct rejections over correct rejections plus misses, per block type, in the recording
    sessions. The paper does not say how trials are pooled. Readings are (a) all trials pooled; (b) the
    mean over sessions; (c) the mean over mice, as in Figure 1d. Reproduced when one reading puts both
    values within tolerance.
- id: disc-wrong-port-rare
  statement: Mice rarely lick to the unrewarded port; such licks are 0.13 of licks in respond-to-touch
    and 0.11 in respond-to-light blocks.
  source: Discussion, paragraph on no-lick trials
  quote: mice rarely licked to the unrewarded water port
  expected:
  - {quantity: "share of licks to the unrewarded port, respond-to-touch", value: 0.13, tolerance: 0.013}
  - {quantity: "share of licks to the unrewarded port, respond-to-light", value: 0.11, tolerance: 0.011}
  criterion: The unrewarded port is the left one in respond-to-touch and the right one in
    respond-to-light blocks. The paper gives "# of licks" and not what a lick is. Readings are (a)
    trials counted by their scored response, the unit of the coding dimension analysis the sentence
    explains; (b) all lick onsets in the answer period (0.1 to 2 s); each pooled over trials or
    averaged over sessions. Reproduced when one reading puts both values within tolerance; partially
    reproduced when none does but both shares are below 0.2 under every reading.
- id: fig2b-both-preferences
  statement: Before the stimulus some neurons are more active in respond-to-touch blocks and others in
    respond-to-light blocks.
  source: Results, first section, paragraph 5; Figure 2a and 2b
  quote: A preference for the respond-to-touch rule (i.e. with activity higher in respond-to-touch blocks
    compared with respond-to-light blocks) and a preference for the respond-to-light rule were both
    observed
  depends_on: [fig2c-rule-discriminability]
  criterion: The paper shows this with example units and a heatmap without a test. It is judged on the
    significant neurons of fig2c-rule-discriminability, the paper's measure of rule preference.
    Reproduced when, over the four areas pooled, there are neurons with a significant AUC above 0.5
    (respond-to-touch) and neurons with a significant AUC below 0.5 (respond-to-light). The counts per
    area are reported.
- id: fig2c-rule-discriminability
  statement: Pre-stimulus activity discriminates the two rules in more neurons of the motor areas (MM
    21.4%, ALM 10.2%) than of the sensory areas (S1 4.5%, S2 2.5%).
  source: Results, first section, paragraph 5; Figure 2c
  quote: Less than 5% of neurons in S1 and S2 showed significant rule discriminability, while MM and ALM
    had around 10-20% significant neurons
  expected:
  - {quantity: "significant neurons, S1", value: 4.5, tolerance: 0.6, unit: "%"}
  - {quantity: "significant neurons, S2", value: 2.5, tolerance: 0.7, unit: "%"}
  - {quantity: "significant neurons, MM", value: 21.4, tolerance: 2.1, unit: "%"}
  - {quantity: "significant neurons, ALM", value: 10.2, tolerance: 1.0, unit: "%"}
  criterion: AUC of respond-to-touch (tHit and vCR) against respond-to-light (vHit and tCR) trials on
    the rate from -100 to 0 ms, one bin. Significant when the Bonferroni corrected 95% interval
    excludes 0.5 (Methods, CM_ROC_block_stimulus.m). The tolerance is 10%, or one neuron where that
    is larger (S1, S2). Reproduced when all four are within tolerance; partially reproduced when
    not, but both sensory areas are below 5% and both motor areas are above both sensory areas.
- id: fig2d-no-stimulus-discriminability-before
  statement: Before stimulus onset almost no neuron discriminates tactile from visual trials (0% in S1,
    S2 and MM, 0.8% in ALM).
  source: Results, first section, paragraph 6; Figure 2d
  quote: As expected, single-unit activity before stimulus onset did not discriminate between tactile and
    visual trials
  expected:
  - {quantity: "significant neurons, S1", value: 0, tolerance: 0.8, unit: "%"}
  - {quantity: "significant neurons, S2", value: 0, tolerance: 0.8, unit: "%"}
  - {quantity: "significant neurons, MM", value: 0, tolerance: 0.8, unit: "%"}
  - {quantity: "significant neurons, ALM", value: 0.8, tolerance: 0.8, unit: "%"}
  criterion: As fig2c-rule-discriminability, with the correct trials split by stimulus, tactile (tHit,
    tCR) against visual (vHit, vCR), -100 to 0 ms (Methods). A claim of absence. The tolerance of
    0.8 points is the largest share the paper itself calls almost none. Reproduced when all four are
    within tolerance; not reproduced when any area exceeds 5%; partially reproduced between.
- id: fig2e-stimulus-discriminability-after
  statement: In the first 100 ms after onset more than 35% of neurons in the sensory areas (S1 37.3%, S2
    35.2%) and about 15% in the motor areas (MM 15%, ALM 14.1%) discriminate tactile from visual trials.
  source: Results, first section, paragraph 6; Figure 2e
  quote: After stimulus onset, more than 35% of neurons in the sensory cortical areas and approximately
    15% of neurons in the motor cortical areas showed significant stimulus discriminability
  expected:
  - {quantity: "significant neurons, S1", value: 37.3, tolerance: 3.7, unit: "%"}
  - {quantity: "significant neurons, S2", value: 35.2, tolerance: 3.5, unit: "%"}
  - {quantity: "significant neurons, MM", value: 15, tolerance: 1.5, unit: "%"}
  - {quantity: "significant neurons, ALM", value: 14.1, tolerance: 1.4, unit: "%"}
  criterion: As fig2d-no-stimulus-discriminability-before, on the rate from 0 to 100 ms, one bin
    (Methods). Reproduced when all four are within tolerance; partially reproduced when not, but both
    sensory areas are above both motor areas.
- id: fig2f-prestim-predicts-touch-response
  statement: Among neurons with a pre-stimulus rule preference, the preference correlates with the
    difference between their early responses to touch under the two rules, significantly in MM (r =
    0.93) and ALM (r = 0.83) and not in the few neurons of S1 (0.69) and S2 (0.91).
  source: Results, first section, paragraph 7; Figure 2f
  quote: We found that neurons with stronger preference for the respond-to-touch rule before stimulus
    onset showed larger touch-evoked activity in the respond-to-touch blocks, whereas neurons with a
    preference for the respond-to-light rule showed larger touch-evoked activity in the respond-to-light
    blocks
  statistics:
  - {about: S1, test: Pearson correlation, statistic: r = 0.69, p: 0.056, n: 8 neurons}
  - {about: S2, test: Pearson correlation, statistic: r = 0.91, p: 0.093, n: 4 neurons}
  - {about: MM, test: Pearson correlation, statistic: r = 0.93, p: 0.001, p_relation: "<", n: 30 neurons}
  - {about: ALM, test: Pearson correlation, statistic: r = 0.83, p: 0.001, p_relation: "<", n: 26 neurons}
  depends_on: [fig2c-rule-discriminability]
  expected:
  - {quantity: "r, S1", value: 0.69, tolerance: 0.07}
  - {quantity: "r, S2", value: 0.91, tolerance: 0.09}
  - {quantity: "r, MM", value: 0.93, tolerance: 0.09}
  - {quantity: "r, ALM", value: 0.83, tolerance: 0.08}
  criterion: Over the neurons significant in fig2c-rule-discriminability, the Pearson correlation of the
    rule AUC (-100 to 0 ms) with the mean tHit against tCR AUC over the 10 ms bins from 0 to 50 ms
    (legend, CM_ROC_block_stimulus.m). Reproduced when MM and ALM have p < 0.001 and r within
    tolerance; S1 and S2 are reported and do not decide, as they rest on 8 and 4 neurons. Partially
    reproduced when MM and ALM are positive with p < 0.05 but an r is outside tolerance. The two
    measures share trials, and smoothing (50 ms) lets spikes before onset into the early bins; the
    correlation on unsmoothed rates is a variant.
- id: fig3b-lda-rule-decoding
  statement: The rule can be decoded from pre-stimulus population activity in every area better than
    from shuffled labels (median accuracy per session, S1 0.61 against 0.5, S2 0.62 against 0.53, MM 0.7
    against 0.52, ALM 0.68 against 0.55).
  source: Results, population section, paragraph 2; Figure 3b
  quote: Pre-stimulus states in S1, S2, MM, and ALM could each be used to decode the block type
  expected:
  - {quantity: "median accuracy, S1, true", value: 0.61, tolerance: 0.061}
  - {quantity: "median accuracy, S1, shuffled", value: 0.5, tolerance: 0.05}
  - {quantity: "median accuracy, S2, true", value: 0.62, tolerance: 0.062}
  - {quantity: "median accuracy, S2, shuffled", value: 0.53, tolerance: 0.053}
  - {quantity: "median accuracy, MM, true", value: 0.7, tolerance: 0.07}
  - {quantity: "median accuracy, MM, shuffled", value: 0.52, tolerance: 0.052}
  - {quantity: "median accuracy, ALM, true", value: 0.68, tolerance: 0.068}
  - {quantity: "median accuracy, ALM, shuffled", value: 0.55, tolerance: 0.055}
  criterion: Per session, a linear discriminant on the rates of all its neurons from -100 to 0 ms, one
    vector per correct trial, with block type as the class, accuracy from 10-fold cross-validation
    (Methods). The code uses the diagonal linear type, drops neurons with zero variance, and takes one
    shuffle of the labels per session (CM_Classification_correctTrials.m). MATLAB forms the folds at
    random, stratified by class. Reproduced when the median over sessions is within tolerance for the
    four true values and the true median exceeds the shuffled one in every area; partially reproduced
    when the order holds in every area but a true value is outside tolerance. The shuffled values
    depend on one random draw, so they are compared but do not decide.
- id: fig3s1a-svm-rule-decoding
  statement: A support vector machine decodes the rule from pre-stimulus activity about as well as the
    linear discriminant (medians S1 0.6, S2 0.61, MM 0.71, ALM 0.65, against 0.51 to 0.53 for shuffled
    labels).
  source: Results, population section, paragraph 2; Figure 3, figure supplement 1a
  quote: Support vector machine (SVM) and Random Forests classifiers showed similar decoding abilities
  expected:
  - {quantity: "median accuracy, S1", value: 0.6, tolerance: 0.06}
  - {quantity: "median accuracy, S2", value: 0.61, tolerance: 0.061}
  - {quantity: "median accuracy, MM", value: 0.71, tolerance: 0.071}
  - {quantity: "median accuracy, ALM", value: 0.65, tolerance: 0.065}
  criterion: As fig3b-lda-rule-decoding with MATLAB 'fitcsvm' at its defaults (linear kernel, box
    constraint 1), 10-fold cross-validation, on rates z-scored per neuron (Methods and the commented
    lines of CM_Classification_correctTrials.m). Reproduced when the four true medians are within
    tolerance and exceed the shuffled medians (printed as 0.53, 0.51, 0.51, 0.52); partially reproduced
    when only the order holds.
- id: fig3s1b-random-forest-rule-decoding
  statement: A Random Forest decodes the rule from pre-stimulus activity about as well as the linear
    discriminant (medians S1 0.59, S2 0.6, MM 0.65, ALM 0.7, against 0.49 to 0.52 for shuffled labels).
  source: Results, population section, paragraph 2; Figure 3, figure supplement 1b
  quote: Support vector machine (SVM) and Random Forests classifiers showed similar decoding abilities
  expected:
  - {quantity: "median accuracy, S1", value: 0.59, tolerance: 0.059}
  - {quantity: "median accuracy, S2", value: 0.6, tolerance: 0.06}
  - {quantity: "median accuracy, MM", value: 0.65, tolerance: 0.065}
  - {quantity: "median accuracy, ALM", value: 0.7, tolerance: 0.07}
  criterion: As fig3b-lda-rule-decoding with MATLAB 'TreeBagger' and 500 trees (Methods). The Methods
    state 10-fold cross-validation for the discriminant and do not say how the forest was scored; the
    code uses one minus the out-of-bag error and is followed, 10-fold cross-validation is a variant.
    Reproduced when the four true medians are within tolerance and exceed the shuffled medians
    (printed as 0.52, 0.52, 0.49, 0.5); partially reproduced when only the order holds.
- id: fig3c-motor-rule-decoding-robust
  statement: Rule decoding from pre-stimulus activity is robust in the motor areas; the 95% intervals for
    true and shuffled data do not overlap in MM or ALM.
  source: Results, population section, paragraph 3; Figure 3c
  quote: Interestingly, activity in the motor cortical areas allowed robust block-type classification (no
    overlap between bootstrap 95% CIs for the true and shuffled data
  statistics:
  - {about: "MM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.60, high: 0.73}, n: 9 sessions}
  - {about: "MM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.48, high: 0.53}, n: 9 sessions}
  - {about: "ALM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.56, high: 0.66}, n: 13 sessions}
  - {about: "ALM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.49, high: 0.54}, n: 13 sessions}
  criterion: Session-averaged accuracy of the discriminant of fig3b-lda-rule-decoding in a
    hierarchical bootstrap (1000 iterations) that resamples sessions, then neurons, then trials
    separately within the training and test sets of ten random partitions, so that no trial is in
    both; the shuffled data permute the class labels within each set
    (CM_Classification_correctTrials.m, as saved with 1000 iterations). Reproduced when the true and
    shuffled 95% intervals do not overlap in MM and in ALM; partially reproduced when that holds in
    one. Resampling mice first is a variant (see the header).
- id: fig3c-sensory-rule-decoding-limited
  statement: Rule decoding from pre-stimulus activity is limited in the sensory areas; the 95% intervals
    for true data in S1 and S2 lie above 0.5 but overlap those for shuffled data.
  source: Results, population section, paragraph 3; Figure 3c
  quote: In contrast, the sensory cortical areas showed limited block-type discriminability ( Figure 3c ;
    bootstrap 95% CIs for the true data were above 0.5 but overlapped with the bootstrap 95% CIs for the
    shuffled data
  statistics:
  - {about: "S1, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.52, high: 0.61}, n: 10 sessions}
  - {about: "S1, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.49, high: 0.55}, n: 10 sessions}
  - {about: "S2, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.53, high: 0.63}, n: 8 sessions}
  - {about: "S2, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.49, high: 0.54}, n: 8 sessions}
  criterion: The bootstrap of fig3c-motor-rule-decoding-robust for S1 and S2. Reproduced when in both
    areas the true interval lies above 0.5 and overlaps the shuffled interval; partially reproduced
    when both hold in one area.
- id: fig3e-stimulus-decoding-after
  statement: Population activity in the first 100 ms after onset discriminates tactile from visual
    stimuli.
  source: Results, population section, paragraph 3; Figure 3e and Figure 3, figure supplement 1d
  quote: we found that neural population activity could be used to discriminate between stimulus types
    (tactile vs visual) after stimulus onset
  criterion: The bootstrap of fig3c-motor-rule-decoding-robust with stimulus type as the class (tHit and
    tCR against vHit and vCR) on the rates from 0 to 100 ms (Methods). The paper prints no values and
    does not single out areas. Reproduced when the true and shuffled 95% intervals do not overlap, the
    paper's criterion for robust classification, in all four areas; partially reproduced when that
    holds in two or three.
- id: fig3d-no-stimulus-decoding-before
  statement: Population activity in the 100 ms before onset does not discriminate tactile from visual
    trials.
  source: Results, population section, paragraph 3; Figure 3d and Figure 3, figure supplement 1c
  quote: after stimulus onset ... but not before stimulus onset
  criterion: As fig3e-stimulus-decoding-after on the rates from -100 to 0 ms. A claim of absence, judged
    on the paper's bootstrap intervals. Reproduced when the true and shuffled 95% intervals overlap in
    all four areas; not reproduced when they are separate in any. Whether each true interval includes
    0.5 is reported.
- id: fig4c-prestim-distance-predicts-poststim
  statement: Sessions in which the tactile hit and correct rejection trajectories lie further apart
    before the stimulus also have them further apart after it (top against bottom half, p < 0.001).
  source: Results, trajectory section, paragraph 1; Figure 4c
  quote: The top 50% group showed a larger mean distance between tHit and tCR trajectories after stimulus
    onset compared with the bottom 50% group
  statistics:
  - test: permutation test, one-tailed
    p: 0.001
    p_relation: "<"
    n: 40 sessions
  criterion: Per session, a PCA on the trial-averaged, soft-normalized tHit and tCR responses from -100
    to 150 ms (10 ms bins); single trials are projected on the top three components and the Euclidean
    distance at each bin is averaged over all tHit and tCR trial pairs (Methods). The code obtains the
    components by a singular value decomposition of the normalized data without removing the mean
    again, and needs more than 3 neurons (CM_PCA_distnace.m). The 40 sessions of the four areas are
    split at the median of their mean distance from -100 to 0 ms. The statistic is the Euclidean
    distance between the two groups' mean distance traces from 0 to 150 ms, against 1000 shuffles of
    the group labels, p the share of shuffles at least as large. Reproduced when p < 0.001 and the top
    half has the larger mean; partially reproduced when p < 0.05. The code normalizes by the range
    without the constant 5; that is a variant. Smoothing lets activity cross onset, so unsmoothed
    rates are shown as a variant too.
- id: fig4e-subspace-overlap-lower
  statement: In every area activity on tactile correct rejections overlaps less with the tactile hit
    subspace than held-out tactile hits do (tCR minus control tHit, S1 -0.23, S2 -0.23, MM -0.36, ALM
    -0.35).
  source: Results, subspace section, paragraph 1; Figure 4e
  quote: For S1, S2, MM, and ALM, subspace overlaps for tCR trials were significantly lower than the
    corresponding subspace overlaps for the control tHit trials
  statistics:
  - {about: S1, test: paired t-test, p: 0.0016, n: 8 sessions}
  - {about: S2, test: paired t-test, p: 0.0086, n: 7 sessions}
  - {about: MM, test: paired t-test, p: 0.001, p_relation: "<", n: 5 sessions}
  - {about: ALM, test: paired t-test, p: 0.001, p_relation: "<", n: 11 sessions}
  expected:
  - {quantity: "tCR minus control tHit, S1", value: -0.23, tolerance: 0.023}
  - {quantity: "tCR minus control tHit, S2", value: -0.23, tolerance: 0.023}
  - {quantity: "tCR minus control tHit, MM", value: -0.36, tolerance: 0.036}
  - {quantity: "tCR minus control tHit, ALM", value: -0.35, tolerance: 0.035}
  criterion: Per session, tHit trials are split at random into equal reference and control halves. PCA on
    the trial-averaged, soft-normalized reference (0 to 150 ms, 10 ms bins) gives the top three
    components. The overlap of tCR or control tHit is the variance their trial average has on these
    components over the variance on its own top three (Methods). As in the code, components come from
    a singular value decomposition and variance is the sum of squares, without removing the mean again
    (CM_Subspace_overlap.m). Sessions with fewer than 10 units are left out (Methods; the code keeps
    those with more than 10, a variant when a session has exactly 10). Two-tailed paired t-test over
    sessions per area. Reproduced when the difference is negative with p < 0.05 in all four areas and
    each is within tolerance; partially reproduced when all four are negative with p < 0.05 but a
    value is outside tolerance, or when two or three areas are significant. Whether one split serves
    all neurons is not stated. Readings are (a) one split per session, the plain sense of the Methods
    (trials are assigned); (b) a split per neuron, as the code does. The code's normalization
    constants (5 for the reference, 0.01 for the projected trials) are a variant, and the spread over
    repeated random splits is reported.
- id: fig4f-overlap-pre-post-correlated
  statement: Across sessions the overlap of tactile correct rejection activity with the tactile hit
    subspace before the stimulus correlates with the overlap after it (r = 0.68).
  source: Results, subspace section, paragraph 2; Figure 4f
  quote: We found that, across the cortical areas, the subspace overlaps for tCR trials calculated from
    periods before and after the tactile stimulus onset were correlated
  statistics:
  - test: Pearson correlation
    statistic: r = 0.68
    p: 0.001
    p_relation: "<"
    n: 31 sessions
  depends_on: [fig4e-subspace-overlap-lower]
  expected: {quantity: Pearson r, value: 0.68, tolerance: 0.068}
  criterion: The post-stimulus overlap of tCR is that of fig4e-subspace-overlap-lower. The pre-stimulus
    overlap projects the tCR average from -100 to 0 ms on the same reference tHit components (from 0 to
    150 ms) and divides by the variance on its own top three components in that window (Methods,
    CM_Subspace_overlap.m). Pearson correlation over the sessions of the four areas with at least 10
    units. Reproduced when p < 0.001 and r is within tolerance; partially reproduced when r is positive
    with p < 0.05. The two readings of the split and the code's constants are those of
    fig4e-subspace-overlap-lower.
- id: fig4s1e-stimulus-cd-aligned
  statement: The stimulus coding dimensions of the two block types are significantly aligned in S1, S2
    and MM (dot product magnitude 0.5, 0.62 and 0.48, against 0.21 to 0.24 for shuffled trial types).
  source: Results, coding dimension section, paragraph 2; Figure 4, figure supplement 1e
  quote: In contrast, we found that S1, S2, and MM had stimulus CDs that were significantly aligned
    between the two block types
  statistics:
  - {about: "S1, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.34, high: 0.66}, n: 10 sessions}
  - {about: "S1, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.12, high: 0.34}, n: 10 sessions}
  - {about: "S2, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.43, high: 0.78}, n: 8 sessions}
  - {about: "S2, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.31}, n: 8 sessions}
  - {about: "MM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.38, high: 0.59}, n: 9 sessions}
  - {about: "MM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.16, high: 0.33}, n: 9 sessions}
  expected:
  - {quantity: "dot product magnitude, S1", value: 0.5, tolerance: 0.16}
  - {quantity: "dot product magnitude, S2", value: 0.62, tolerance: 0.16}
  - {quantity: "dot product magnitude, MM", value: 0.48, tolerance: 0.10}
  criterion: Per session and block type, the stimulus coding dimension is the mean over 0 to 150 ms of the
    difference between tactile and visual trial-averaged, soft-normalized activity, each the mean of
    its rewarded-port lick (right in respond-to-touch, left in respond-to-light) and no-lick averages,
    scaled to unit length (Methods). The measure is the absolute dot product between block types,
    averaged over sessions in a bootstrap (1000) of sessions, neurons and trials; the shuffled data
    permute trials among trial types within each neuron (CM_coding_dimension_bootstrapping.m,
    Statistics.m). The value is the mean of the bootstrap samples. Significant means that the true and
    shuffled 95% intervals do not overlap (Results). The printed S1 intervals meet at 0.34; intervals
    that only meet when rounded to two digits count as not overlapping. Reproduced when all three areas
    are significant and within tolerance; partially reproduced when two are. The paper reports 10, 8
    and 9 sessions, all of them; the code keeps only sessions with more than 10 units. Readings are (a)
    all sessions, as printed; (b) the code's filter. The code's constant of 0.01 is a variant.
- id: fig4s1e-stimulus-cd-alm-not-aligned
  statement: In ALM the stimulus coding dimensions of the two block types are no more aligned than for
    shuffled trial types (0.33 against 0.21).
  source: Results, coding dimension section, paragraph 2; Figure 4, figure supplement 1e
  quote: In ALM, the dot product magnitudes calculated between stimulus CDs for the two block types were
    not significantly different from those calculated after shuffling trial-type labels
  statistics:
  - {about: "ALM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.2, high: 0.47}, n: 13 sessions}
  - {about: "ALM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.31}, n: 13 sessions}
  expected: {quantity: "dot product magnitude, ALM", value: 0.33, tolerance: 0.13}
  criterion: As fig4s1e-stimulus-cd-aligned, for ALM. A claim of absence, judged on the overlap of the two
    95% intervals. Reproduced when they overlap, with all 13 sessions the paper reports; not
    reproduced when they do not. The size is reported, and the code's session filter is a variant.
- id: fig4s1f-choice-cd-not-aligned
  statement: The choice coding dimensions of the two block types, from lick against no-lick trials, are
    not well aligned in any area (0.28, 0.22, 0.22 and 0.27 against 0.21 to 0.22 for shuffled trial
    types).
  source: Results, coding dimension section, paragraph 2; Figure 4, figure supplement 1f
  quote: In contrast, the choice CDs for the two block types were not aligned well in S1, S2, MM, or ALM
  statistics:
  - {about: "S1, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.15, high: 0.43}, n: 10 sessions}
  - {about: "S1, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.12, high: 0.33}, n: 10 sessions}
  - {about: "S2, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.11, high: 0.33}, n: 8 sessions}
  - {about: "S2, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.32}, n: 8 sessions}
  - {about: "MM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.33}, n: 9 sessions}
  - {about: "MM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.14, high: 0.3}, n: 9 sessions}
  - {about: "ALM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.16, high: 0.39}, n: 13 sessions}
  - {about: "ALM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.31}, n: 13 sessions}
  expected:
  - {quantity: "dot product magnitude, S1", value: 0.28, tolerance: 0.13}
  - {quantity: "dot product magnitude, S2", value: 0.22, tolerance: 0.11}
  - {quantity: "dot product magnitude, MM", value: 0.22, tolerance: 0.09}
  - {quantity: "dot product magnitude, ALM", value: 0.27, tolerance: 0.11}
  criterion: As fig4s1e-stimulus-cd-aligned with the choice coding dimension, lick (right in
    respond-to-touch, left in respond-to-light) against no-lick trials, each the mean of its tactile and
    visual averages (Methods). A claim of absence, judged on the overlap of the true and shuffled 95%
    intervals. Reproduced when they overlap in all four areas; not reproduced when they do not in any
    area. All sessions the paper reports are used; the code's session filter is a variant.
- id: fig4s1h-choice-cd-lick-direction
  statement: The choice coding dimensions of the two block types are still not well aligned when both are
    taken from right-lick against left-lick trials (0.39, 0.32, 0.35 and 0.28 against 0.18 to 0.21).
  source: Results, coding dimension section, paragraph 3; Figure 4, figure supplement 1h
  quote: We found that the orientation of the choice CD in a respond-to-touch block was still not aligned
    well with that in a respond-to-light block
  statistics:
  - {about: "S1, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.23, high: 0.55}, n: 10 sessions}
  - {about: "S1, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.1, high: 0.31}, n: 10 sessions}
  - {about: "S2, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.18, high: 0.46}, n: 8 sessions}
  - {about: "S2, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.11, high: 0.3}, n: 8 sessions}
  - {about: "MM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.21, high: 0.48}, n: 9 sessions}
  - {about: "MM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.11, high: 0.26}, n: 9 sessions}
  - {about: "ALM, true", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.17, high: 0.39}, n: 13 sessions}
  - {about: "ALM, shuffled", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.12, high: 0.31}, n: 13 sessions}
  expected:
  - {quantity: "dot product magnitude, S1", value: 0.39, tolerance: 0.16}
  - {quantity: "dot product magnitude, S2", value: 0.32, tolerance: 0.14}
  - {quantity: "dot product magnitude, MM", value: 0.35, tolerance: 0.13}
  - {quantity: "dot product magnitude, ALM", value: 0.28, tolerance: 0.11}
  criterion: As fig4s1f-choice-cd-not-aligned with right-lick against left-lick trials in both block
    types, each the mean of its tactile and visual averages, skipping a trial type that a session lacks
    (Methods, CM_coding_dimension_lick_trials.m). A claim of absence, judged on the overlap of the true
    and shuffled 95% intervals. Reproduced when they overlap in all four areas; not reproduced when
    they do not in any area.
- id: fig5a-lick-switch
  statement: Mice switch their lick side at block transitions, from left to right on entering
    respond-to-touch blocks and from right to left on entering respond-to-light blocks.
  source: Results, transition section, paragraph 1; Figure 5a
  quote: The probabilities of right-licks and left-licks showed that the mice switched their motor
    responses during block transitions depending on task rules
  criterion: Right-lick and left-lick probability by trial number from the block switch, averaged over
    transitions, sessions and then the 12 mice, with a bootstrap (1000) of mice, sessions and
    transitions (CM_lickProb_rule_trainsition.m); the figure spans trials -5 to 15. The paper gives no
    test. The means over the last 5 trials of the old block and over trials 10 to 15 of the new one
    (after the cue on trial 9) are compared, both ends of the plotted range. Reproduced when, for both
    directions of transition, the newly rewarded side is higher after than before and the formerly
    rewarded side lower, all four with 95% intervals that do not overlap; partially reproduced when
    all four changes have the right sign. The key printed in the panel gives the two colours the
    opposite way to the legend; the task rule fixes which side is which.
- id: fig5b-first-hit-near-cue
  statement: Most first hits after a block switch come before or immediately after the cue on the 9th
    trial (88 switches to respond-to-touch and 91 to respond-to-light).
  source: Results, transition section, paragraph 1; Figure 5b
  quote: We used the first hit trial as the mark of a successful behavioral switch and found that mice
    switched before or immediately after the cue
  expected:
  - {quantity: "switches to respond-to-touch blocks", value: 88, tolerance: 8.8, unit: switches}
  - {quantity: "switches to respond-to-light blocks", value: 91, tolerance: 9.1, unit: switches}
  criterion: Per block after the first of a session, the trial number of the first hit counted from the
    block's first trial with the behavior system's trial numbers, so removed trials still count
    (Process.m, GetFirstHitInfo); blocks without a hit are left out. Sessions are the S1, S2, MM and ALM
    recordings. "Most" (legend) is more than half. The paper does not define "immediately after".
    Readings are (a) up to trial 10, the trial after the cue; (b) up to trial 14, as up to 4 trials of
    the irrelevant stimulus may come in a row before the next chance of a hit (Methods). Reproduced
    when, under one reading, more than half of first hits fall in the range for both block types, and
    both counts are within tolerance; partially reproduced when only the shares hold. The share before
    the cue (trials 1 to 8) is reported.
- id: fig5d-motor-touch-to-light
  statement: In MM and ALM the fraction of trials classified as respond-to-touch from pre-stimulus
    activity falls progressively over the transition from respond-to-touch to respond-to-light blocks
    (Kendall's tau -0.39 and -0.29).
  source: Results, transition section, paragraph 3; Figure 5d
  quote: For respond-to-touch to respond-to-light block transitions, the fractions of trials classified as
    respond-to-touch for MM and ALM decreased progressively over the course of the transition
  statistics:
  - {about: MM, test: "Kendall's tau, bootstrap", ci: {level: 0.95, low: -0.67, high: -0.11}, n: 9 sessions}
  - {about: ALM, test: "Kendall's tau, bootstrap", ci: {level: 0.95, low: -0.54, high: -0.04}, n: 13 sessions}
  expected:
  - {quantity: "Kendall's tau, MM", value: -0.39, tolerance: 0.28}
  - {quantity: "Kendall's tau, ALM", value: -0.29, tolerance: 0.25}
  criterion: Per session, a linear discriminant for block type is trained on 90% of the correct trials,
    -100 to 0 ms, and applied to the held-out 10%, split by block (before and after the transition), and to
    the early and late transition trials (Methods). As in the code, the correct trials are those from
    the first hit of each block on, the first block has no transition, and the held-out value of a
    block is the mean of its two correct trial types. Early transition runs from the block's first
    trial to its first rule false alarm (the irrelevant stimulus answered at the formerly rewarded
    port), late transition from there to the trial before the first hit; a false alarm after the first
    hit leaves only an early period up to that hit, and blocks without one are skipped (Process.m,
    GetTransitionInfo). Kendall's tau ranks the four periods (before, early, late, after) per
    session, missing periods dropped, averaged over sessions; interval and value come from 1000
    bootstraps of sessions, neurons and trials with the full linear discriminant
    (CM_Classification_transition.m). Reproduced when the 95% interval of tau lies below 0 and the
    value is within tolerance in both areas; partially reproduced when that holds in one. The text
    and legend measure the fraction of trials classified; the code plots and ranks the mean posterior
    probability of the respond-to-touch class. The fraction is the main result, the posterior a variant.
- id: fig5e-motor-light-to-touch
  statement: In MM and ALM the fraction of trials classified as respond-to-touch from pre-stimulus
    activity rises progressively over the transition from respond-to-light to respond-to-touch blocks
    (Kendall's tau 0.37 and 0.27).
  source: Results, transition section, paragraph 3; Figure 5e
  quote: Similarly, the fractions of trials classified as respond-to-touch increased progressively over
    the course of transitions from respond-to-light to respond-to-touch blocks
  statistics:
  - {about: MM, test: "Kendall's tau, bootstrap", ci: {level: 0.95, low: 0.07, high: 0.63}, n: 9 sessions}
  - {about: ALM, test: "Kendall's tau, bootstrap", ci: {level: 0.95, low: 0.03, high: 0.49}, n: 13 sessions}
  expected:
  - {quantity: "Kendall's tau, MM", value: 0.37, tolerance: 0.26}
  - {quantity: "Kendall's tau, ALM", value: 0.27, tolerance: 0.22}
  criterion: As fig5d-motor-touch-to-light for transitions into respond-to-touch blocks. Reproduced when
    the 95% interval of tau lies above 0 and the value is within tolerance in both areas; partially
    reproduced when that holds in one. The posterior probability is a variant.
- id: fig5s1-sensory-no-trend
  statement: In S1 and S2 the classification of trials by rule shows no clear trend across transitions in
    either direction (intervals of Kendall's tau include 0).
  source: Results, transition section, paragraph 3; Figure 5, figure supplement 1
  quote: Accuracies for classification of trials by block type based on S1 and S2 activity were uniformly
    poor and showed no clear trends across block transitions
  statistics:
  - {about: "S1, touch to light", test: "Kendall's tau, bootstrap", statistic: tau = -0.16, ci: {level: 0.95, low: -0.43, high: 0.1}, n: 10 sessions}
  - {about: "S2, touch to light", test: "Kendall's tau, bootstrap", statistic: tau = -0.15, ci: {level: 0.95, low: -0.54, high: 0.21}, n: 8 sessions}
  - {about: "S1, light to touch", test: "Kendall's tau, bootstrap", statistic: tau = 0.21, ci: {level: 0.95, low: -0.07, high: 0.5}, n: 10 sessions}
  - {about: "S2, light to touch", test: "Kendall's tau, bootstrap", statistic: tau = 0.25, ci: {level: 0.95, low: -0.17, high: 0.63}, n: 8 sessions}
  criterion: As fig5d-motor-touch-to-light for S1 and S2 and both directions. A claim of absence, judged
    on the 95% interval of tau. Reproduced when all four intervals include 0; not reproduced when any
    does not. The values of tau are reported. "Uniformly poor" accuracy has no criterion in the paper;
    the held-out fractions are reported.
- id: fig6c-motor-prestim-tactile
  statement: Inhibiting MM or ALM just before the stimulus lowers the tactile detection sensitivity in
    respond-to-touch blocks.
  source: Results, inhibition section, paragraph 2; Figure 6c
  quote: Tactile detection sensitivity was significantly decreased when MM and ALM but not S1 and S2 were
    inhibited during the pre-stimulus period
  statistics:
  - {about: "MM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.65, high: -0.12}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.68, high: -0.02}, n: "4 mice, 10 sessions"}
  criterion: Tactile sensitivity is the probability of a right lick to tactile stimuli minus that to
    visual stimuli in respond-to-touch blocks; the change is trials with light from -0.8 to 0 s minus
    trials without light in the same session (Methods). Averaged over sessions within a mouse, then
    over mice, with a hierarchical bootstrap of mice, sessions and trials
    (photoinhibition_analysis_CM.m). Sessions pass the behavioral filter on trials without light and
    have laser-only lick rates no higher than 75% and below the hit rate (Methods; the code checks each
    block and laser duration separately). Reproduced when the 95% interval lies below 0 for MM and for
    ALM; partially reproduced when it does for one. The paper prints intervals and no point value;
    the attempt reports both. The code leaves the false alarm trials unresampled and uses 10000
    iterations; the Methods' 1000 with all trials resampled is the main result, the code a variant.
- id: fig6c-sensory-sham-amm-prestim-tactile
  statement: Inhibiting S1 and S2, or AMM, before the stimulus, or sham inhibition, does not change the
    tactile detection sensitivity.
  source: Results, inhibition section, paragraph 2; Figure 6c
  quote: Tactile detection sensitivity was significantly decreased when MM and ALM but not S1 and S2 were
    inhibited during the pre-stimulus period ... Neither the negative control (sham) condition nor
    inhibition of AMM before stimulus onset showed an effect on the detection sensitivity for tactile
    stimuli
  statistics:
  - {about: "S1/S2, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.47, high: 0.08}, n: "4 mice, 10 sessions"}
  - {about: "sham, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.12, high: 0.13}, n: "7 mice, 28 sessions"}
  - {about: "AMM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.19, high: 0.06}, n: "7 mice, 21 sessions"}
  criterion: As fig6c-motor-prestim-tactile. A claim of absence, judged on the 95% interval. Reproduced
    when the interval includes 0 for S1/S2, AMM and sham; not reproduced when any does not. The size of
    each change is reported.
- id: fig6s1b-prestim-hit-rate
  statement: The loss of tactile sensitivity with inhibition before the stimulus comes mainly from a lower
    tactile hit rate, which falls for MM and ALM but not for S1/S2.
  source: Results, inhibition section, paragraph 2; Figure 6, figure supplement 1b
  quote: This was primarily due to a reduction in the tHit rate
  statistics:
  - {about: "S1/S2, change in tHit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.31, high: 0.01}, n: "4 mice, 10 sessions"}
  - {about: "MM, change in tHit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.49, high: -0.15}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in tHit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.46, high: -0.07}, n: "4 mice, 10 sessions"}
  depends_on: [fig6c-motor-prestim-tactile]
  criterion: As fig6c-motor-prestim-tactile for the right-lick probability to tactile stimuli alone.
    Reproduced when the 95% interval lies below 0 for MM and ALM and includes 0 for S1/S2, and in MM and
    ALM the mean fall in hit rate is larger than the mean rise in visual false alarm rate
    ("primarily"). Partially reproduced when the hit rate falls significantly in MM and ALM but another
    part fails.
- id: fig6d-poststim-tactile
  statement: Inhibiting S1/S2, MM or ALM from stimulus onset lowers the tactile detection sensitivity.
  source: Results, inhibition section, paragraph 2; Figure 6d
  quote: inhibition of these cortical areas after stimulus onset reduced detection sensitivity for tactile
    stimuli
  statistics:
  - {about: "S1/S2, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.67, high: -0.08}, n: "4 mice, 10 sessions"}
  - {about: "MM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.6, high: -0.34}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.55, high: -0.27}, n: "4 mice, 10 sessions"}
  criterion: As fig6c-motor-prestim-tactile with light from 0 to 2 s after stimulus onset. Reproduced when
    the 95% interval lies below 0 for all three; partially reproduced when it does for one or two.
- id: fig6s2g-prestim-visual
  statement: Inhibition before the stimulus lowers the visual detection sensitivity for MM and AMM but not
    for ALM.
  source: Results, inhibition section, paragraph 3; Figure 6, figure supplement 2g
  quote: For pre-stimulus-onset inhibition of the motor cortical areas, visual detection sensitivity was
    decreased when MM and AMM but not ALM were suppressed
  statistics:
  - {about: "MM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.6, high: -0.18}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.5, high: 0.04}, n: "4 mice, 10 sessions"}
  - {about: "AMM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.35, high: -0.08}, n: "7 mice, 21 sessions"}
  criterion: Visual sensitivity is the probability of a left lick to visual stimuli minus that to tactile
    stimuli in respond-to-light blocks (Methods); change, average and bootstrap as in
    fig6c-motor-prestim-tactile. Reproduced when the 95% interval lies below 0 for MM and AMM and
    includes 0 for ALM; partially reproduced when two of the three agree.
- id: fig6s2h-poststim-visual
  statement: Inhibiting MM, ALM or AMM from stimulus onset lowers the visual detection sensitivity.
  source: Results, inhibition section, paragraph 3; Figure 6, figure supplement 2h
  quote: Inhibition of any of the three motor cortical areas after stimulus onset caused a reduction in
    visual sensitivity
  statistics:
  - {about: "MM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.83, high: -0.52}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.84, high: -0.39}, n: "4 mice, 10 sessions"}
  - {about: "AMM, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.72, high: -0.36}, n: "7 mice, 21 sessions"}
  criterion: As fig6s2g-prestim-visual with light from 0 to 2 s after stimulus onset. Reproduced when the
    95% interval lies below 0 for all three; partially reproduced when it does for one or two.
- id: fig6s2gh-sensory-visual-unaffected
  statement: Inhibiting S1 and S2 before or after stimulus onset does not change the visual detection
    sensitivity.
  source: Results, inhibition section, paragraph 3; Figure 6, figure supplement 2g and 2h
  quote: Visual detection sensitivity was not affected when S1 and S2 were inhibited before ... or after
  statistics:
  - {about: "S1/S2 before onset, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.27, high: 0.05}, n: "4 mice, 10 sessions"}
  - {about: "S1/S2 after onset, change in visual sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.44, high: 0.04}, n: "4 mice, 10 sessions"}
  criterion: As fig6s2g-prestim-visual for S1/S2, light before and light after onset. A claim of absence,
    judged on the 95% interval. Reproduced when both intervals include 0; not reproduced when either
    does not. The size of each change is reported.
- id: fig6-ppc-sensitivity
  statement: Inhibiting the posterior parietal cortex before or after stimulus onset lowers both the
    tactile and the visual detection sensitivity.
  source: Results, inhibition section, paragraph 4; Figure 6c and 6d; Figure 6, figure supplement 2g and 2h
  quote: Detection sensitivities for both tactile and visual stimuli were decreased when PPC was inhibited
    before ... or after the stimulus onset
  statistics:
  - {about: "tactile, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.4, high: -0.06}, n: "7 mice, 21 sessions"}
  - {about: "visual, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.31, high: -0.05}, n: "7 mice, 21 sessions"}
  - {about: "tactile, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.43, high: -0.04}, n: "7 mice, 21 sessions"}
  - {about: "visual, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.54, high: -0.07}, n: "7 mice, 21 sessions"}
  criterion: As fig6c-motor-prestim-tactile and fig6s2g-prestim-visual for PPC, light before and light
    after onset. Reproduced when all four 95% intervals lie below 0; partially reproduced when two or
    three do.
- id: fig6s12-ppc-hit-and-fa
  statement: Inhibiting the posterior parietal cortex before the stimulus lowers the hit rates, while
    inhibiting it from stimulus onset raises the false alarm rates.
  source: Results, inhibition section, paragraph 4; Figure 6, figure supplements 1b, 1f, 2b and 2f
  quote: In general, inhibition of PPC before stimulus onset decreased the hit rate ... whereas inhibition
    of PPC after stimulus onset increased the false alarm rate
  statistics:
  - {about: "tHit rate, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.36, high: -0.05}, n: "7 mice, 21 sessions"}
  - {about: "visual hit rate, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.26, high: 0}, n: "7 mice, 21 sessions"}
  - {about: "visual false alarm rate, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: 0.13, high: 0.38}, n: "7 mice, 21 sessions"}
  - {about: "tactile false alarm rate, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: 0, high: 0.25}, n: "7 mice, 21 sessions"}
  criterion: Changes and bootstrap as in fig6c-motor-prestim-tactile. Hits are right licks to touch and left
    licks to light in their blocks; false alarms are right licks to light in respond-to-touch and left
    licks to touch in respond-to-light blocks (Methods). Two printed bounds are 0 and the paper still
    counts these as changes ("In general"), so a bound that rounds to 0.00 is accepted for the visual hit
    rate and the tactile false alarm rate. Reproduced when all four intervals lie on the stated side of
    0 with that allowance; partially reproduced when two or three do.
- id: fig6f-simple-task-prestim-unaffected
  statement: In a simple tactile detection task without rule switching, inhibiting S1/S2, MM or ALM before
    the stimulus does not change the tactile sensitivity.
  source: Results, inhibition section, paragraph 5; Figure 6f
  quote: We found that tactile sensitivity was decreased when the sensory and motor cortical areas were
    inhibited after but not before stimulus onset
  statistics:
  - {about: "S1/S2, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.34, high: 0.18}, n: "3 mice, 3 sessions"}
  - {about: "MM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.23, high: 0.06}, n: "3 mice, 5 sessions"}
  - {about: "ALM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.28, high: 0.07}, n: "3 mice, 4 sessions"}
  criterion: Tactile sensitivity is the lick probability on Go trials minus that on NoGo trials, 0 to 2 s
    from stimulus (Go) or trial (NoGo) onset. The change is trials with light before onset (0.8 s, on Go
    and on NoGo trials) minus trials without light, with the averages and the bootstrap of
    fig6c-motor-prestim-tactile (Methods, photoinhibition_analysis_tactileDetection.m). Sessions with
    performance below 60% or hit rate below 35% are left out (Methods). NoGo onset is 1 s after the
    trial start in the code (Inhibition.m, GetBehavInfo_tDetection). A claim of absence, judged on
    the 95% interval. Reproduced when all three intervals include 0; not reproduced when any does not.
    The size of each change is reported, as 3 to 5 sessions give little power.
- id: fig6g-simple-task-poststim
  statement: In the simple tactile detection task, inhibiting S1/S2, MM or ALM from stimulus onset lowers
    the tactile sensitivity, mainly through a lower hit rate.
  source: Results, inhibition section, paragraph 5; Figure 6g; Figure 6, figure supplement 1i
  quote: We found that tactile sensitivity was decreased when the sensory and motor cortical areas were
    inhibited after but not before stimulus onset ... This was mainly caused by the decrease in hit rate
    in the post-stimulus-onset inhibition
  statistics:
  - {about: "S1/S2, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.59, high: -0.31}, n: "3 mice, 3 sessions"}
  - {about: "MM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.59, high: -0.25}, n: "3 mice, 5 sessions"}
  - {about: "ALM, change in tactile sensitivity", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.45, high: -0.1}, n: "3 mice, 4 sessions"}
  - {about: "S1/S2, change in hit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.61, high: -0.28}, n: "3 mice, 3 sessions"}
  - {about: "MM, change in hit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.67, high: -0.2}, n: "3 mice, 5 sessions"}
  - {about: "ALM, change in hit rate", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.73, high: -0.05}, n: "3 mice, 4 sessions"}
  criterion: As fig6f-simple-task-prestim-unaffected with light from 0 to 2 s after onset. Reproduced when
    the 95% intervals of the change in sensitivity and in hit rate lie below 0 for all three areas;
    partially reproduced when the sensitivity falls significantly in at least two.
- id: fig6fg-simple-task-amm-ppc-unaffected
  statement: In the simple tactile detection task, inhibiting AMM or PPC before or after stimulus onset
    does not change the tactile sensitivity.
  source: Results, inhibition section, paragraph 5; Figure 6f and 6g
  quote: Inhibition of AMM and PPC did not influence tactile sensitivity in either inhibition condition
  statistics:
  - {about: "AMM, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.25, high: 0.16}, n: "3 mice, 4 sessions"}
  - {about: "PPC, before onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.12, high: 0.1}, n: "3 mice, 4 sessions"}
  - {about: "AMM, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.17, high: 0.18}, n: "3 mice, 4 sessions"}
  - {about: "PPC, after onset", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.14, high: 0.3}, n: "3 mice, 4 sessions"}
  criterion: As fig6f-simple-task-prestim-unaffected and fig6g-simple-task-poststim for AMM and PPC. A claim
    of absence, judged on the 95% interval. Reproduced when all four intervals include 0; not
    reproduced when any does not. The size of each change is reported.
- id: fig6i-lick-production-cross-modal
  statement: In the cross-modal task, light alone over S1/S2, MM or ALM does not change the probability of
    licking, so the effects are not due to an inability to lick.
  source: Results, inhibition section, paragraph 6; Figure 6h and 6i
  quote: Lick probability was unaffected during S1, S2, MM, and ALM experiments for both tasks, indicating
    that the behavioral effects were not due to an inability to lick
  statistics:
  - {about: "S1/S2, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.18, high: 0.24}, n: "4 mice, 10 sessions"}
  - {about: "MM, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.31, high: 0.03}, n: "4 mice, 11 sessions"}
  - {about: "ALM, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.24, high: 0.16}, n: "4 mice, 10 sessions"}
  criterion: On laser-only trials in respond-to-touch blocks, the probability of a right lick 0 to 2 s
    after laser offset minus that in the 2 s before laser onset, with the averages and bootstrap of
    fig6c-motor-prestim-tactile (legend of Figure 6h and 6i). The legend does not say which laser
    duration is used; the code uses the short (0.8 s) trains and is followed. A claim of absence,
    judged on the 95% interval. Reproduced when all three intervals include 0; not reproduced when any
    does not. The size of each change is reported.
- id: fig6j-lick-production-simple-task
  statement: In the simple tactile detection task, light alone over S1/S2, MM or ALM does not change the
    probability of licking.
  source: Results, inhibition section, paragraph 6; Figure 6h and 6j
  quote: Lick probability was unaffected during S1, S2, MM, and ALM experiments for both tasks, indicating
    that the behavioral effects were not due to an inability to lick
  statistics:
  - {about: "S1/S2, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.13, high: 0.31}, n: "3 mice, 3 sessions"}
  - {about: "MM, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.06, high: 0.45}, n: "3 mice, 5 sessions"}
  - {about: "ALM, change in lick probability", test: hierarchical bootstrap, ci: {level: 0.95, low: -0.18, high: 0.34}, n: "3 mice, 4 sessions"}
  criterion: As fig6i-lick-production-cross-modal in the simple task, short (0.8 s) trains, right licks 0
    to 2 s after laser offset against the 2 s before laser onset
    (photoinhibition_analysis_tactileDetection.m). A claim of absence, judged on the 95% interval.
    Reproduced when all three intervals include 0; not reproduced when any does not. The size of each
    change is reported.
EOF
python tools/claims_check.py claims/chang-2023.yaml paper/10.7554-elife.92620.txt
grep -nE '—|–|[Rr]ather' claims/chang-2023.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/chang-2023.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/repo"; grep -n "s==3\|s=3\|optoOnset\|catch" Figure_6/photoinhibition_analysis_CM.m | head -20; grep -n "bct_trialNum\|'Change'" +CM/Preprocess2.m | head; grep -o "[^.]*uniformly poor[^.]*" paper/*.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/img/f6.jpg"
}
```

Result: no output.

**Message**

[Image: original 2200x1448, displayed at 2000x1316. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Bash**

```bash
python - <<'E'
p='claims/chang-2023.yaml'
s=open(p).read()
old=s[s.index("    fig6c-motor-prestim-tactile (legend of Figure 6h and 6i). The legend"):s.index("- id: fig6j-lick-production-simple-task")]
new="""    fig6c-motor-prestim-tactile (legend of Figure 6h and 6i). The legend does not say which laser
    duration is used. The short (0.8 s) trains are used, as the comment and file name of the code's
    Figure 6i section say, and as its simple-task counterpart computes. The array index in that
    section, by our reading, picks the long (2 s) trains with licks counted from laser onset
    (photoinhibition_analysis_CM.m, Inhibition.m GetBehavInfo), against the legend; that is a variant.
    A claim of absence, judged on the 95% interval. Reproduced when all three intervals include 0; not
    reproduced when any does not. The size of each change is reported.
"""
s=s.replace(old,new); open(p,'w').write(s)
E
python tools/claims_check.py claims/chang-2023.yaml paper/10.7554-elife.92620.txt; ls -la scripts | head -3; rm -rf "$TMPDIR/code"
```

Result: not kept, because it reads the paper's text.

**Agent**

Figure 6h draws the 0.8 s train, so the paper itself settles which trials to use. I'm recording that.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/chang-2023.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("""The legend does not say which laser
    duration is used. The short (0.8 s) trains are used, as the comment and file name of the code's
    Figure 6i section say, and as its simple-task counterpart computes.""","""The laser trials are
    the short (0.8 s) trains, as drawn in Figure 6h and named by the comment and file name of the
    code's Figure 6i section.""")
r("Panels of Figures 1 and 5 were looked at","Figures 1, 5 and 6 were looked at")
open(p,'w').write(s)
E
python tools/claims_check.py claims/chang-2023.yaml paper/10.7554-elife.92620.txt; sed -n 14,20p claims/chang-2023.yaml; grep -c . claims/chang-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/chang-2023.yaml` with 49 claims. The checker reports 0 problems; nothing was committed.

**Text read**
- I read the eLife version of record (6 June 2024, 10.7554/eLife.92620.3) in full: main text, Methods, Table 1 and the main figure legends.
- I also read the linked code, `YitingChang/cross_modal_task` at commit `227631e`. It differs from the commit the paper archives only in a licence and a README reference.
- Of the dataset, I looked only at its title and description on DANDI.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 49 |
| Criteria | 49 |
| Statistics | 28 |
| Expected values | 23 |

**Missing from the paper**
- **Figure supplements:** their legends are not in the supplied text, and there is no PDF. I judged this not to be a reason to stop, because every supplement number used is printed in the Results. What the supplement panels show comes from the code's READMEs.
- **Hit against false alarm test:** I did not find its code in the repository.
- **Stimulus decoding (Figure 3d, e):** the paper prints no accuracy values, so these claims are judged on whether the intervals overlap.
- **Inhibition experiments (Figure 6):** the paper prints intervals but no point values.

**Left open, with the readings named**
- **Trial outcomes and performance:** the code's lick exclusion from -1 to 0.1 s, or only the grace and censor periods.
- **97% of lick onsets:** first licks in tactile hit trials, or in all lick trials.
- **ALM and AMM evoked activity:** for ALM, the window mean or three consecutive bins; for AMM, visual hits or visual correct rejections.
- **Hits against false alarms:** 1000 permutations, or enough to resolve the corrected level.
- **No-lick share:** pooled trials, session means or mouse means.
- **Wrong-port licks:** scored trials or all lick onsets, each pooled or averaged over sessions.
- **Subspace overlap:** one random split per session, or one per neuron.
- **Stimulus coding dimensions:** all sessions, or only those with more than 10 units.
- **"Immediately after the cue":** up to trial 10 or up to trial 14.

**Where the Methods and the code disagree** (the Methods or legend are used, the code is a variant)
- The normalization constant differs.
- The Figure 4 windows start 10 ms early in the code.
- Figure 5 ranks posterior probabilities, not the fraction of trials classified.
- The inhibition bootstrap does not resample false alarm trials and uses 10000 iterations, not 1000.
- The Figure 6i script appears to select the long laser trials; Figure 6h draws the short ones.

**For the second reader:** some thresholds are my own because the paper gives none. These are the partial-reproduction cut-offs, the tolerances for counts at or near zero and for the 97% lick share, the 100-fold rule for "orders of magnitude", and the trial windows compared in Figure 5a.

## End of run

43 turns, 6 minutes, $3.61 at API prices, result: success.
