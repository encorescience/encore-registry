# mazor-2020 · claims · run 52959173561

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls claims/mazor* targets queue | head -30; grep -rl ds003669 --include=*.yaml --include=*.json --include=*.md . --exclude-dir=node_modules | head; cat schemas/claims.schema.json
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{if(f)exit} f' docs/protocol.md; ls claims | wc -l
```

Result: not kept, because it reads the paper's text.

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
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/mazor-2020.yaml; head -c 45000 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58501 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --filter=blob:none --no-checkout https://github.com/matanmazor/detectionVsDiscrimination_fMRI dvd 2>&1 | tail -3; cd dvd && git log -3 --format='%H %ad %s'; git ls-tree -r --name-only HEAD | sed 's#/[^/]*$##' | sort | uniq -c | head -80; git ls-tree -r --name-only HEAD | grep -Ei '\.(m|py|ipynb|R|Rmd|md)$' | head -200
cd .. ; git clone --filter=blob:none --no-checkout https://github.com/metacoglab/MetaLabCore mlc 2>&1 | tail -3; cd mlc && git log -1 --format='%H %ad'; git ls-tree -r --name-only HEAD | head -80
```

```
Cloning into 'dvd'...
300b45439756c90dfc3656255305675b50e60f46 Mon Aug 1 14:27:55 2022 +0100 Update README.md
f2bb0c8a306b2241fed0e9dd657dce5631ccc517 Mon Nov 29 16:45:56 2021 +0000 zROC anlaysis@
0e114d916c1ea24f61d0fae970db2106997ecac6 Fri Mar 12 11:46:41 2021 +0000 fixed data loading in behaviour elaborated script
      1 .gitignore
      1 LICENSE
      1 README.md
     42 analysis
      2 analysis/Maniscalo2011
      1 analyzed/DM101_unsmoothed
      4 analyzed/DM102_unsmoothed
      3 analyzed/DM103_unsmoothed
     11 analyzed/DM200/sub-MP02312
     10 analyzed/DM200/sub-MP02319
     10 analyzed/DM200/sub-MP02320
     10 analyzed/DM200/sub-MP02324
     10 analyzed/DM200/sub-MP02325
     10 analyzed/DM200/sub-MP02327
     10 analyzed/DM200/sub-MP02328
     10 analyzed/DM200/sub-MP02332
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git ls-tree -r --name-only HEAD | grep -vE '^analyzed/DM[0-9]+/sub|\.m$' | head -150; git show HEAD:README.md
```

```
.gitignore
LICENSE
README.md
analysis/BehaviourElaborated.mlx
analysis/CCW_pattern.mat
analysis/CW_pattern.mat
analysis/M_ratio.mat
analysis/RT.mlx
analysis/cb.mat
analysis/confButtonCorrelation.mlx
analysis/confcb.mat
analysis/makeConfCurves.mlx
analysis/makeFig2.mlx
analysis/pattern.mat
analysis/plotClassification.mlx
analysis/project_params.mat
analysis/regression.mlx
analysis/regression.pdf
analyzed/DM101_unsmoothed/group_accuracy.mat
analyzed/DM102_unsmoothed/group_accuracy_cross1.mat
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; for f in excludeSubjects loadData extractAUROC makeManyDMs makeEventsTSV printConfByResp; do echo "=== $f"; git show HEAD:analysis/$f.m; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; for f in extractROIRespByConf2DMs extractROIRespByConf2DMs_cr plotQuadFit compareCoefs checkT extractROIvec decodeYN decodeYNcross checkConfidenceMapping; do echo "=== $f"; git show HEAD:analysis/$f.m; done
```

```
=== excludeSubjects
clear;
clc;

%% 1. LOAD DATA
data_struct = loadData();
% 
% 
% %% 2. Exclude
% 
% for s = 1:length(subjects)
%     
%     DisMisses = [];
%     DetMisses = [];
%     
%     DisAcc = [];
%     DetAcc = [];
%     
%     DisBias = [];
%     DetBias = [];
[... 597 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/mlc; for f in "Stats/1stlevelModel.m" "Stats/2ndlevelModel.m" "Preprocessing/spatial_preprocessingBatch.m" Utils/get_ROI_timecourse.m; do echo "=== $f"; git show "HEAD:$f"; done
```

```
=== extractROIRespByConf2DMs
function [conf_C, conf_A, conf_Y, conf_N] = extractROIRespByConf2DMs(project_params,which_subjects,coordinates, ROI_name)
% Exctract four matrices with the mean activation for responsexconfidence
% level within this region.

if nargin==3
    ROI_name = 'dontSaveMe';
end

addpath(project_params.spm_dir);
load(fullfile(project_params.raw_dir,'subject_details.mat'));
cwd = pwd;

fs = filesep;
p = project_params;

[conf_C, conf_A, conf_Y, conf_N] = deal(nan(numel(which_subjects),6));

row_number = 1;
for i_s = which_subjects
[... 543 more lines not kept]
```

```
=== Stats/1stlevelModel.m
function BS_1stlevelModel
% Script to set up conrasts for 1st level analysis
%
% Requires that model estimation for all subjects being analysed be
% completed first by getonsetsModel.m
%
% Steve Fleming 2008
% Based on code by Christian Kaul 2007

% =========================== Set up contrasts ============================
% =========================================================================

cwd = pwd;

%% Change according to your scan parameters and directory structure
dir_base    = '/path/to/mri/data';
dir_epi     = 'Functional';
dir_stats = 'yourStatsDir';
sess_prfx   = 'sess';
[... 610 more lines not kept]
```

**Agent**

The full text is complete. I'll read the code cells of the authors' live scripts next, skipping their stored outputs, which hold computed results.

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git ls-tree -r --name-only HEAD | grep -vE '^(analyzed|data|analysis)/|\.m$'; mkdir -p ../mlx; for f in BehaviourElaborated RT makeFig2 makeConfCurves confButtonCorrelation plotClassification regression; do git show HEAD:analysis/$f.mlx > ../mlx/$f.zip; echo "=== $f"; python3 -I - ../mlx/$f.zip <<'E'
import sys,zipfile,re,html
x=zipfile.ZipFile(sys.argv[1]).read('matlab/document.xml').decode()
for p in re.findall(r'<w:p\b.*?</w:p>',x,flags=re.S):
    t=''.join(a or b for a,b in re.findall(r'<w:t[^>]*>(?:<!\[CDATA\[(.*?)\]\]>|(.*?))</w:t>',p,flags=re.S)); print(html.unescape(t))
E
done
```

```
<persisted-output>
Output too large (79.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b0adc3c-720a-40e3-a160-5f375d068b3a/tool-results/bzczltazf.txt

Preview (first 2KB):
.gitignore
LICENSE
README.md
docs/Confidence in Detection and Discrimination.docx
docs/experimentDesign.png
docs/preregisteredAnalysis.docx
experiment/README.md
experiment/data/02ElSo_session1_events.tsv
experiment/data/02ElSo_session2_events.tsv
experiment/data/02ElSo_session3_events.tsv
experiment/data/02ElSo_session4_events.tsv
experiment/data/02ElSo_session5_events.tsv
experiment/data/999MaMa_session1_.mat
experiment/data/subjects.mat
experiment/protocolFolder.zip
experiment/protocolFolder/protocolFolder/protocol.pdf
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b0adc3c-720a-40e3-a160-5f375d068b3a/tool-results/bzczltazf.txt; grep -v '^\s*$' $F | sed -n '40,2000p' > $TMPDIR/ml.txt; wc $TMPDIR/ml.txt; grep -n '^===' $TMPDIR/ml.txt; head -c 28000 $TMPDIR/ml.txt
```

```
1522  5018 78741 /tmp/claude-1001/ml.txt
3:=== BehaviourElaborated
945:=== RT
1122:=== makeFig2
1307:=== makeConfCurves
1339:=== confButtonCorrelation
1393:=== plotClassification
1482:=== regression
protocol folder/instructions/instructions_confident=smaller.pdf
simulation/simulations.mlx
=== BehaviourElaborated
Behaviour: Elaborated analysis
0. Load data
%load Data and exclusion files
load(fullfile('..','data','data_struct.mat'));
subjects = subjects(relevant_ss);
%the excludeSubjects scrips works block-wise. To convert to a trial-wise inclusion list, 
%replicate each entry 40 times. 
included_trials = rectpulse((toExclude'==0&toExcludeFromConfAnalyses'==0)+0,40)';
%add nice things to path
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/ml.txt | head -c 28000
```

```
onf_Y(Y_idx);
        conf_N = subject.DetConf(subject.DetResp==0  & included_trials(s,:)');
        conf_N = conf_N(N_idx);
        C_bin_size = floor(length(conf_C)/6);
        C_boundaries = [1,C_bin_size*[1:5],length(conf_C)];
        A_bin_size = floor(length(conf_A)/6);
        A_boundaries = [1,A_bin_size*[1:5],length(conf_A)];
        Y_bin_size = floor(length(conf_Y)/6);
        Y_boundaries = [1,Y_bin_size*[1:5],length(conf_Y)];
        N_bin_size = floor(length(conf_N)/6);
        N_boundaries = [1,N_bin_size*[1:5],length(conf_N)];
        for i_b = 1:6
            RT_C_hist(s,i_b) = mean(RT_C(C_boundaries(i_b):C_boundaries(i_b+1)));
            RT_A_hist(s,i_b) = mean(RT_A(A_boundaries(i_b):A_boundaries(i_b+1)));
            RT_Y_hist(s,i_b) = mean(RT_Y(Y_boundaries(i_b):Y_boundaries(i_b+1)));
            RT_N_hist(s,i_b) = mean(RT_N(N_boundaries(i_b):N_boundaries(i_b+1)));
            conf_C_hist(s,i_b) = mean(conf_C(C_boundaries(i_b):C_boundaries(i_b+1)));
            conf_A_hist(s,i_b) = mean(conf_A(A_boundaries(i_b):A_boundaries(i_b+1)));
            conf_Y_hist(s,i_b) = mean(conf_Y(Y_boundaries(i_b):Y_boundaries(i_b+1)));
            conf_N_hist(s,i_b) = mean(conf_N(N_boundaries(i_b):N_boundaries(i_b+1)));
[... 523 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 $TMPDIR/ml.txt | head -c 26000
```

```
lot(mean(NoiseYesGroup,2),mean(SignalYesGroup,2), '-ok', 'MarkerFaceColor',cb(2,:),'MarkerSize',8);
errorbar(mean(SignalNoGroup,2),mean(NoiseNoGroup,2),std(SignalNoGroup')/sqrt(35),std(SignalNoGroup')/sqrt(35),...
    std(NoiseNoGroup')/sqrt(35),std(NoiseNoGroup')/sqrt(35),'k')
n=plot(mean(SignalNoGroup,2),mean(NoiseNoGroup,2), '-ok', 'MarkerFaceColor', cb(1,:),'MarkerSize',8);
xlabel('p(conf | error)');
ylabel('p(conf | correct)');
title('detection');
set(gca,'xtick',(0:0.2:1)); xlim([0,1]);
set(gca,'ytick',(0:0.2:1)); ylim([0,1]);
legend([y,n],{sprintf('YES (%.02f)',mean(yesAUC)), sprintf('NO (%.02f)', mean(noAUC))}, 'Location', 'southeast')
ax3=subplot(3,4,[9,10]);
hold on;
c_bar = bar(mean(hist_C),'FaceColor',cb(3,:));
errorbar(1:6, mean(hist_C), std(hist_C)/sqrt(length(subjects)),'.k');
a_bar= bar(-mean(hist_A),'FaceColor',cb(4,:));
set(gca,'xtick',1:6); set(gca, 'ytick',[]);
xlabel('confidence ratings'); ylabel('frequency');
errorbar(1:6, -mean(hist_A), std(hist_A)/sqrt(length(subjects)),'.k');
plot([0,7],mean(hist_C(:)-hist_A(:))*[1,1],'--k');
ax4=subplot(3,4,[11,12]);
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git show 'HEAD:docs/preregisteredAnalysis.docx' > ../mlx/pre.zip; python3 -I - ../mlx/pre.zip <<'E'
import sys,zipfile,re,html
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
for p in re.findall(r'<w:p\b.*?</w:p>',x,flags=re.S):
    t=''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>',p,flags=re.S))
    if t.strip(): print(html.unescape(t))
E
```

```
Distinct neural contributions to confidence in detecting (but not discriminating) visual stimuli
Pre-registered Analysis
Modulation of Confidence
The global confidence (GC) design matrix revealed linear modulation of confidence all across the brain for correct responses. 
Figure S1: confidence modulation in correct responses, from the global-confidence design matrix. Uncorrected, thresholded at p<0.001.
From our pre-specified ROIs, only the vmPFC and BA46 ROIs showed a significant effect of confidence in correct responses, in the opposite direction to what we expected based on previous studies. 
average beta
T value
p value
Standard deviation
<w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/><w:between w:val="nil"/></w:pBdr><w:spacing w:line="240" w:lineRule="auto"/></w:pPr><w:proofErr w:type="spellStart"/><w:r><w:t>vmPFC
-0.34579
-3.05815
0.004321
0.668941
<w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/><w:between w:val="nil"/></w:pBdr><w:spacing w:line="240" w:lineRule="auto"/></w:pPr><w:proofErr w:type="spellStart"/><w:r><w:t>pMFC
-0.31008
-2.48307
0.018119
0.738779
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; ex(){ python3 -I - "$1" "$2" <<'E'
import sys,zipfile,re,html
x=zipfile.ZipFile(sys.argv[1]).read(sys.argv[2]).decode()
for p in re.findall(r'<w:p\b.*?</w:p>',x,flags=re.S):
    t=''.join(a or b for a,b in re.findall(r'<w:t(?: [^>]*)?>(?:<!\[CDATA\[(.*?)\]\]>|(.*?))</w:t>',p,flags=re.S))
    if t.strip(): print(html.unescape(t))
E
}
git show 'HEAD:protocol folder/docs/Confidence in Detection and Discrimination.docx' > ../mlx/prot.zip; ex ../mlx/prot.zip word/document.xml
```

```
Confidence in Detection and Discrimination: an fMRI Study
Matan Mazor, Karl J. Friston and Stephen M. Fleming
Objective
The current study aims to compare the brain processes that govern perceptual discrimination and detection, and the neural mechanisms that allow for metacognitive evaluations of these processes.
A fundamental property that distinguishes detection from discrimination tasks is the asymmetry in the availability of evidence for 'yes' and for 'no' responses.  While discrimination requires a comparison between the relative evidence for different options, in a detection setting evidence can only be available for the presence of a stimulus and not for its absence. Conceptually, this means that confidence in the absence of a stimulus cannot rely on the magnitude of evidence for its absence and may rely instead on counterfactual reasoning regarding the likelihood of the stimulus to be detected had it been presented. Behaviorally, this difference is reflected in general lower confidence and in a weaker association between objective accuracy and subjective confidence for 'no' responses (Kanai, Walsh, & Tseng, 2010; Meuwese, van Loon, Lamme, & Fahrenfort, 2014) in detection but also in detection-like tasks (such as recognition memory; Higham, Perfect, & Bruno, 2009). 
It is still unknown what are the brain mechanisms that give rise to these behavioral differences. In previous studies comparing structural and functional correlates of metacognitive sensitivity ratings across domains (Mccurdy, Maniscalco, Metcalfe, & De Lange, 2013; Morales, Lau, & Fleming, 2018), care was taken to equate task requirements and avoid the asymmetry inherent to true detection tasks. For example, instead of asking participants to perform 'old'/'new' recognition judgments, participants were asked to answer which of two presented stimuli is old.  Similarly, instead of asking participants whether they detected a signal or not, a 2 Interval Forced Choice (2IFC) approach is often preferred,
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git show HEAD:simulation/simulations.mlx > ../mlx/sim.zip; python3 -I - ../mlx/sim.zip <<'E'
import sys,zipfile,re,html
x=zipfile.ZipFile(sys.argv[1]).read('matlab/document.xml').decode()
for p in re.findall(r'<w:p\b.*?</w:p>',x,flags=re.S):
    t=''.join(a or b for a,b in re.findall(r'<w:t(?: [^>]*)?>(?:<!\[CDATA\[(.*?)\]\]>|(.*?))</w:t>',p,flags=re.S))
    if t.strip(): print(html.unescape(t))
E
echo ======; git show 'HEAD:experiment/README.md'; git grep -n -i "direction\|clockwise\|vert\b" HEAD -- 'protocol folder/experiment/*.m' 'experiment/main.m' 'experiment/generate_stim.m' 'experiment/get_trials_params.m' 'experiment/loadPars.m' | cut -c1-220 | head -60; for f in extractROIRespByConf makeFig2; do :; done; git show HEAD:analysis/extractROIevents.m | head -80
```

```
Simulations
First order SDT
The first model that we consider is an unequal variance Signal Detection Theory (uv-SDT) model, with higher variance for the signal distribution.
rng(1); %for reproducibility

% Discrimination:
% initialize response count matrices.
trial_count.C_num_trials = [];
trial_count.A_num_trials = [];

% initialize simulated beta matrices.
simulation_betas.conf_A = [];
simulation_betas.conf_C = [];

% Detection:
% initialize response count matrices.
trial_count.Y_num_trials = [];
trial_count.N_num_trials = [];

% initialize simulated beta matrices.
[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
grep -L '^dataset:' claims/*.yaml | wc -l; grep -ln -i 'simulation' $(grep -L '^dataset:' claims/*.yaml) | head -8; f=$(grep -L '^dataset:' claims/*.yaml | xargs grep -li 'cluster-defining\|small-volume\|SPM12' | head -4); echo "$f"; head -c 14000 $(echo "$f"|head -1); grep -h -i -B8 -A6 'simulat' $(grep -L '^dataset:' claims/*.yaml) | grep -A8 -B8 -i 'no recording\|does not use\|no data' | head -60; grep -n -i 'simulat' docs/protocol.md
```

```
507
claims/aksenov-2026.yaml
claims/alagapan-2016.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/atanas-2023.yaml
claims/azimi-2020.yaml
claims/balakrishnan-2025.yaml
claims/baratham-2022.yaml
claims/bezmaternykh-2021.yaml
claims/decramer-2019.yaml
claims/maffei-2020.yaml
claims/martinez-saito-2019.yaml
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git grep -n -i "zroc\|M_ratio\|variance.ratio\|switch\b.*trial\|repeat trial" HEAD -- '*.m' | cut -c1-200 | head; grep -n -i 'zroc\|good_ss\|slope' $TMPDIR/ml.txt | head -20; git show HEAD --stat --oneline | head -5; git show f2bb0c8 --stat --oneline | head; for r in f2bb0c8; do git show $r:analysis/BehaviourElaborated.mlx > ../mlx/be.zip; python3 -I -c "
import zipfile,re;x=zipfile.ZipFile('../mlx/be.zip').read('matlab/document.xml').decode();print([x[m.start()-300:m.start()+1200] for m in re.finditer('(?i)zroc|norminv\(cumsum',x)][:4])"; done
git show HEAD:experiment/loadPars.m | grep -n -i 'time\|dummy\|trigger\|scan' ; git show HEAD:experiment/main.m | sed -n '60,175p'
```

```
HEAD:analysis/Maniscalo2011/fit_rs_meta_d_MLE.m:65:% fit.M_ratio_rS1   = meta_da_rS1 / da
HEAD:analysis/Maniscalo2011/fit_rs_meta_d_MLE.m:79:% fit.M_ratio_rS2   = meta_da_rS2 / da
HEAD:analysis/Maniscalo2011/fit_rs_meta_d_MLE.m:325:fit.M_ratio_rS1   = fit.meta_da_rS1 / fit.da;
HEAD:analysis/Maniscalo2011/fit_rs_meta_d_MLE.m:341:fit.M_ratio_rS2   = fit.meta_da_rS2 / fit.da;
251:    Dis_Coeffs = [Dis_Coeffs Dis_B(2:8)]; % add the first 7 slope betas
252:    Det_Coeffs = [Det_Coeffs Det_B(2:8)]; % add the first 7 slope betas
1502:% good_ss = find(sum((toExclude+toExcludeFromConfAnalyses)>0,2)<5)';
1503:[ax1_rTPJ,ax2_rTPJ, rTPJ_coefs]=plotQuadFit(project_params,good_ss,'rTPJ','rTPJ');
1505:[ax1_rSTS,ax2_rSTS, rSTS_coefs]=plotQuadFit(project_params,good_ss,'rSTS','rSTS');
1507:[ax1_lSTS,ax2_lSTS, lSTS_coefs]=plotQuadFit(project_params,good_ss,'lSTS','lSTS');
1509:[ax1_vmPFC,ax2_vmPFC, vmPFC_coefs]=plotQuadFit(project_params,good_ss,'vmPFC','vmPFC');
1511:[ax1_pMFC,ax2_pMFC, pMFC_coefs]=plotQuadFit(project_params,good_ss,'pMFC','pMFC');
1513:[ax1_precuneus,ax2_precuneus, precuneus_coefs]=plotQuadFit(project_params,good_ss,'precuneus','precuneus');
1515:[ax1_VS,ax2_VS, VS_coefs]=plotQuadFit(project_params,good_ss,'ventralStriatum','ventral striatum');
1517:[ax1_FPl,ax2_FPl, FPl_coefs]=plotQuadFit(project_params,good_ss,'FPl','FPl');
1519:[ax1_FPm,ax2_FPm, FPm_coefs]=plotQuadFit(project_params,good_ss,'FPm','FPm');
1521:[ax1_BA46,ax2_BA46, BA46_coefs]=plotQuadFit(project_params,good_ss,'BA46','BA46');
300b454 Update README.md
 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git ls-tree -r --name-only HEAD | grep -vE '\.json$|events.tsv$|dcmHeaders|^analyzed' | grep -iE 'DM|roi|mask|nii' | sed 's#sub-MP[0-9]*#sub#g' | sort -u | head -20; git log --format='%h %ad %s' --date=short | sed -n '1,25p'; for f in decodeYNsearchlight; do git show HEAD:analysis/$f.m | head -60; done; curl -s -m 30 https://api.osf.io/v2/nodes/98mv4/ | head -c 1500; echo; curl -s -m 30 'https://neurovault.org/api/collections/6065/images/?format=json' | python3 -I -c "
import sys,json
for i in json.load(sys.stdin)['results']: print(i['name'],'|',i.get('description','')[:200],'|',i['map_type'],i.get('smoothness_fwhm'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/dvd; git show HEAD:experiment/main.m | sed -n '172,330p'; git show HEAD:experiment/loadPars.m | sed -n '45,60p;125,150p'; git show HEAD:experiment/get_trials_params.m | sed -n '40,80p'
```

```
log.detection(num_trial) = detection;
    

    while toc(global_clock)<params.onsets(num_trial)-0.5
        % Present a dot at the centre of the screen.
        Screen('DrawDots', w, [0 0]', ...
            params.fixation_diameter_px, [255 255 255]*0.4, params.center,1);
        vbl=Screen('Flip', w);%initial flip
   
        keysPressed = queryInput();
    end
    
    response = [nan nan];
    
    while toc(global_clock)<params.onsets(num_trial)
        % Present the fixation cross.
        DrawFormattedText(w, '+','center','center');
        vbl=Screen('Flip', w);
        keysPressed = queryInput();
    end
[... 196 more lines not kept]
```

**Agent**

The paper, code and pre-registration cover most of the method, so I'm writing the claims file now. First I'll check a few printed numbers that decide between readings.

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import t
for v,d in [(2.76,29),(2.64,29),(2.76,28),(2.64,28)]:
  p=2*t.sf(v,d); print(v,d,p,p*3,p*4,p*2)
for v in (2.03,2.10,2.11,3.13,5.21,2.39): print(v,2*t.sf(v,34),v/35**.5)
print(2*t.sf(2.09,33), 2.09/34**.5)
q=t.ppf(.975,34)/35**.5
for s in (.11,.08,79,95,90,103): print(s,s*q)
for v in (3.06,2.48,2.30,3.77): print(v,2*t.sf(v,34)*7, 2*t.sf(v,34)*5)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import t
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python3 -c "
from math import *
def sf(v,d):
  c=gamma((d+1)/2)/sqrt(d*pi)/gamma(d/2); n=200000; h=(200-v)/n
  return h*sum(c*(1+(v+(i+.5)*h)**2/d)**(-(d+1)/2) for i in range(n))
for v,d in [(2.76,29),(2.64,29),(2.76,28),(2.64,28)]:
  p=2*sf(v,d); print(v,d,round(p,4),'x3',round(p*3,4),'x4',round(p*4,4),'one-tailed x4',round(p*2,4))
for v in (2.03,2.10,2.11,3.13,2.39,1.73): print(v,round(2*sf(v,34),4),round(v/35**.5,3))
print(2*sf(2.09,33), 2.09/34**.5)
q=2.032/35**.5
for s in (.11,.08,79,95,90,103): print(s,round(s*q,3))
for v in (3.06,2.48,2.30,3.77): print(v,round(2*sf(v,34)*7,4), round(2*sf(v,34)*4,4))
"
```

```
2.76 29 0.0099 x3 0.0297 x4 0.0397 one-tailed x4 0.0198
2.64 29 0.0132 x3 0.0396 x4 0.0528 one-tailed x4 0.0264
2.76 28 0.0101 x3 0.0302 x4 0.0403 one-tailed x4 0.0202
2.64 28 0.0134 x3 0.0402 x4 0.0536 one-tailed x4 0.0268
2.03 0.0502 0.343
2.1 0.0432 0.355
2.11 0.0423 0.357
3.13 0.0036 0.529
2.39 0.0225 0.404
1.73 0.0927 0.292
0.04440246817573691 0.3584320429478434
0.11 0.038
0.08 0.027
79 27.134
95 32.63
90 30.912
103 35.377
3.06 0.0301 0.0172
2.48 0.1278 0.073
2.3 0.194 0.1109
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/mazor-2020.yaml <<'EOF'
# Claims for the paper doi:10.7554/elife.53900, "Distinct neural contributions to metacognition
# for detecting, but not discriminating visual stimuli" (Mazor, Friston and Fleming, eLife 2020),
# on OpenNeuro ds003669.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC7170652, JATS), in
# paper/10.7554-elife.53900.txt, with the Methods, all legends and Appendices 1 to 11. No PDF was
# supplied and no figure was seen. Numbers shown only in a figure (the mean AUROC2 values of
# Figure 2, the zROC slopes, the marks of significance in Figures 3 to 5) are not given here.
#
# Code read.
# - github.com/matanmazor/detectionVsDiscrimination_fMRI at 300b454 ("the code"). It holds the
#   behavioural analysis (analysis/BehaviourElaborated.mlx, makeFig2.mlx), the extraction of
#   confidence curves from fitted models (extractROIRespByConf2DMs.m), the polynomial fit
#   (printConfByResp.m), its tests (compareCoefs.m), the decoding scripts, the experiment and the
#   model simulations (simulation/simulations.mlx). It holds no preprocessing script, no script
#   that builds or fits a design matrix (makeManyDMs.m calls tsv2DM functions that are absent),
#   no ROI mask, no zROC fit and no repeat/switch analysis.
# - The time-locked protocol in the same repository ("protocol folder/docs", "the
#   pre-registration"), for the contrasts of DM-1, and docs/preregisteredAnalysis.docx ("the
#   pre-registered results"), the authors' table of ROI results.
# - github.com/metacoglab/MetaLabCore at 5b540b3, the generic SPM pipeline named in Methods.
# The first repository also holds behavioural and ROI data. None of those files was opened, and
# the outputs stored in the live scripts were not read.
#
# Seen of the dataset. Its accession number only.
#
# Data the paper used. 46 participants scanned, 35 kept (ages 18 to 36, 20 females). Two tasks in
# separate blocks of 40 trials, one block of each in each of 5 runs. Discrimination, was the
# grating clockwise or anticlockwise. Detection, was a grating present (half the trials) or
# absent. Each trial has a 33 ms stimulus, a decision (1500 ms) and a confidence rating from 1 to 6
# (2500 ms). 3 T Siemens Prisma, EPI at 3 mm, TR 3.36 s, 48 slices, one MPRAGE and a double-echo
# field map. Variables are task, stimulus, response, response time, confidence and button presses.
#
# Method fixed by the paper or its code. Criteria refer to these by number.
# M1 Exclusions (Methods, Exclusion criteria). A participant is dropped for missing more than 20%
#    of trials, accuracy below 60% in one task, more than 4 mm motion in more than 2 runs, the same
#    response in more than 75% of trials of a task, or the same confidence level in more than 80%
#    of trials, globally or for one response. A run is dropped for more than 4 mm motion, more than
#    20% missed trials, accuracy below 60%, one response in more than 80% of a task's trials, or one
#    confidence level in more than 95% of trials, globally or for one response. The code also asks
#    for at least 2 usable runs (confButtonCorrelation.mlx). Check on the result, 35 participants, of
#    whom 15 have 5 usable runs, 14 have 4, 5 have 3 and one has 2 (Methods, Participants).
# M2 Behaviour (BehaviourElaborated.mlx). Usable runs only, missed trials left out, one value per
#    participant, then t-tests over the 35. d' is z(hit rate) minus z(false alarm rate).
# M3 AUROC2 (Methods, Response conditional type-II ROC curves; the code). For each response, the
#    cumulative distribution of confidence (from 6 down to 1) in correct trials against that in
#    incorrect trials, starting at (0, 0), area by the trapezoid rule.
# M4 Preprocessing (Methods, fMRI data preprocessing). SPM12. First five volumes discarded;
#    realign and unwarp with the field map; slice timing; segmentation and normalization to MNI;
#    6 mm FWHM smoothing. All printed peaks lie on the 3 mm grid that MetaLabCore's bounding box
#    [-78 -112 -70; 78 76 85] gives, and not on its 2 mm grid, so normalized voxels are 3 mm.
# M5 First level, common part (Methods, Univariate analysis and Main design matrix). Usable runs
#    concatenated in time. Trials are boxcars from stimulus offset, 4300 ms long, convolved with
#    the canonical HRF. Nuisance regressors are missed trials, run constants, instruction screens,
#    6 motion parameters and their first derivatives, physiological measures, and three stick
#    regressors for button presses (right-hand left button, right-hand right button, both
#    left-hand buttons together).
#    In the experiment code the clock starts at the sixth volume and a trial's logged time is
#    stimulus onset, so events are aligned once the first five volumes are gone.
# M6 DM-1. Eight regressors, task x stimulus x response, each with a linear confidence modulator
#    (Table 1). Contrasts as in the pre-registration. Confidence, the sum of the eight modulators.
#    Task, the four detection regressors minus the four discrimination ones. Confidence by task,
#    the same on the modulators. Confidence by response, the two "no" modulators against the two
#    "yes" modulators.
# M7 GC-DM. Correct and incorrect trials, each with a linear confidence modulator.
# M8 QC-DM. Four responses, each with a linear and a quadratic confidence modulator.
# M9 CC-DM. Two models, one per task. One regressor for all trials, modulated by 12 dummies, one
#    for each response of that task and confidence level; the other task's trials are the baseline.
# M10 Confidence curves (Methods, Categorical-Confidence design matrices; printConfByResp.m,
#    compareCoefs.m). ROI means of the CC-DM betas give, for each participant and response, six
#    values. A second-order polynomial of confidence is fitted to them, with confidence centered
#    and missing levels left out; the code needs more than three levels. The linear and quadratic
#    coefficients are averaged over the two responses of a task for detection and
#    discrimination, and over all four for the overall effect, leaving out missing ones.
#    Differences (detection minus discrimination, yes minus no) and means are tested with
#    two-tailed one-sample t-tests over participants, uncorrected (legends of Figures 3 and 4).
# M11 Group maps (Methods, Statistical inference; pre-registration, Group level inference). OLS
#    one-sample t-test on participants' contrast images; cluster-level FWE p < 0.05 over the whole
#    brain with a cluster-defining threshold of p < 0.001, each direction of a contrast tested.
#    MetaLabCore's group script uses the explicit mask tpm/mask_ICV.nii of SPM.
# M12 ROIs (Methods, Regions of interest). 8 mm spheres at MNI [0,46,-7] (vmPFC), [0,17,46] (pMFC)
#    and [0,-57,18] (precuneus). The ventral striatum from the Oxford-Imanova Striatal Structural
#    Atlas of FSL. FPl, FPm and BA46 from the parcellation of Neubert et al. (2014), right
#    hemisphere mirrored to make bilateral masks; their union is the FPC ROI. The two atlases are
#    outside data, so claims that need them are `with_inputs`.
#
# Details the paper and its code leave open, with the readings they allow. The first is the one
# the text supports best. An outcome that differs between readings rests on an assumption.
# O1 Exclusion rules. Rates of missed trials and accuracy are (a) per task, as the code and the
#    pre-registration have it; (b) over the run. Motion is (a) the largest displacement from the
#    run's first volume; (b) the range over the run. The counts in M1 decide.
# O2 Mean response times. (a) Mean of the raw times; (b) exponential of the mean log time, as the
#    code only keeps log times for its tests.
# O3 First-level settings. High-pass filter, serial correlation model and the handling of run
#    borders are not given. SPM defaults (128 s, AR(1)) with spm_fmri_concatenate are used, a
#    standard choice. Slice order is taken from the scan's metadata. The Methods put slice timing
#    after realignment; MetaLabCore puts it first (variant).
# O4 Physiological regressors. Neither their kind nor their number is given. (a) Those the
#    recordings allow, by a named standard model; (b) none, if no recordings are supplied.
# O5 Orthogonalization of modulators. Not given. For CC-DM it changes every dummy but the first.
#    (a) Off, so that each beta is that level's response against the baseline, as the text
#    describes; (b) on, the SPM default. For QC-DM only the linear terms depend on it, and the
#    paper tests the quadratic ones.
# O6 Trial types a participant lacks in DM-1 or QC-DM (no trials, or constant confidence). (a)
#    The regressor is left out and the contrast weights are rebalanced over those present; (b) the
#    participant is left out of that contrast, as extractROIvec.m does when a contrast is missing.
# O7 ROI signal. (a) The model fitted to the mean time course of the ROI (Methods); the code
#    averages voxel-wise contrast or beta images over the ROI, shown as a variant.
# O8 Atlas masks. No threshold on either atlas is given. (a) The published masks or
#    maximum-probability labels as distributed; (b) the probability maps at 25% and at 50%. The
#    ventral striatum is the atlas label for the ventral striatum or accumbens.
# O9 ROIs that are clusters (rTPJ, right BA10, pre-SMA, right STS). (a) The cluster this
#    analysis finds; (b) the cluster in the authors' group map on NeuroVault, collection 6065
#    (outside data), used also when (a) finds none.
# O10 Small-volume correction in the FPC ROI. "applied to individual voxels", so (a) voxel-level
#    FWE p < 0.05 within the bilateral union mask; (b) cluster-level FWE within it at a
#    cluster-defining threshold of p < 0.001.
#
# Tolerances. Where the paper prints a mean and a spread over the 35 participants (response rates
# and response times) the tolerance is the half-width of the 95% confidence interval of the mean,
# computed here from the printed spread read as an SD (2.03 x SD / sqrt 35). The printed t for the
# rate of "yes" fits that reading. Other values carry 10%.
#
# Places where the sources disagree.
# - The behavioural code labels discrimination response 1 "clockwise", but builds it from raw
#   response 3, which the experiment code defines as anticlockwise. The events files write the raw
#   code (1 clockwise, 3 anticlockwise). Claims that name one of the two follow the experiment
#   code; the swapped labels are a variant. No test between tasks or within detection is touched.
# - Yes against no confidence is printed as t(34) = -4.85 for higher confidence in yes, and FPm
#   linear yes against no as t(34) = 2.10 with d = -0.36. The words fix the direction.
# - Appendix 3 says only vmPFC and BA46 were significant; its table gives p = 0.02 for pMFC and
#   0.03 for the precuneus. A correction over the ROIs must be meant.
# - The Results say no ROI showed a linear or quadratic interaction in the pre-specified ROIs, with
#   "all p-values>0.09" for yes against no; the pre-registered results give 0.087 for pMFC.
# - The Results name the ventral striatum among regions with a positive effect of confidence; the
#   pre-registered results give t = 1.73, p = 0.093 for it.
# - Decoding used participants with 4 or 5 usable runs (decodeYN.m), 29 by the counts in Methods,
#   but Appendix 8 prints t(29), which needs 30.
# - The Discussion says the quadratic effect in rTPJ and frontopolar cortex is "in detection";
#   the Results give an overall quadratic effect in rTPJ that is stronger in detection.
#
# The preregistered tests of metacognitive adequacy, of between-participant correlations with
# prefrontal activity and of multivariate confidence are reported on OSF, not in the paper, and
# have no claim.
schema_version: 2
paper: doi:10.7554/elife.53900
claims:
- id: performance-matched
  statement: Accuracy and d' did not differ between detection (75%, d' 1.48) and discrimination
    (76%, d' 1.50).
  source: Results, Behavioral results, paragraph 1; Figure 2, right panel
  quote: Task performance was similar for detection (75% accuracy, d’=1.48) and discrimination
    blocks (76% accuracy, d’=1.50). Repeated measures t-tests failed to detect a difference
    between tasks both in mean accuracy
  statistics:
  - about: accuracy, detection against discrimination
    test: repeated measures t-test
    statistic: t(34) = -0.90, BF01 = 5.15
    p: 0.37
    n: 35 participants
  - about: d', detection against discrimination
    test: repeated measures t-test
    statistic: t(34) = -0.30, BF01 = 7.29
    p: 0.76
    n: 35 participants
  expected:
  - quantity: mean accuracy, detection
    value: 75
    tolerance: 7.5
    unit: '%'
  - quantity: mean accuracy, discrimination
    value: 76
    tolerance: 7.6
    unit: '%'
  - quantity: mean d', detection
    value: 1.48
    tolerance: 0.148
  - quantity: mean d', discrimination
    value: 1.5
    tolerance: 0.15
  criterion: M1 and M2. A claim of absence, judged on the paper's paired t-tests over participants
    at p < 0.05, two-tailed. Reproduced when neither accuracy nor d' differs and the four means are
    within tolerance; partially reproduced when neither differs but a mean is outside; not
    reproduced when either differs. The differences and the Bayes factors (JZS prior, unit scale;
    Methods, Statistical inference) are reported either way. No correction for rates of 0 or 1
    is given; the code uses none.
- id: responses-balanced
  statement: Responses were balanced in both tasks. The rate of "yes" in detection (0.49) and of
    "clockwise" in discrimination (0.50) did not differ from 0.5.
  source: Results, Behavioral results, paragraph 1
  quote: Responses were also balanced for the two tasks. The probability of responding yes (target
    present) in the detection task was 0.49 ± 0.11, and not significantly different from 0.5
    ... The probability of responding clockwise in the discrimination task was 0.50 ± 0.08, and
    not significantly different from 0.5
  statistics:
  - about: rate of yes against 0.5
    test: t-test
    statistic: t(34) = -0.39, BF01 = 7.07
    p: 0.70
    n: 35 participants
  - about: rate of clockwise against 0.5
    test: t-test
    statistic: t(34) = 0.22, BF01 = 7.43
    p: 0.83
    n: 35 participants
  expected:
  - quantity: mean rate of yes responses in detection
    value: 0.49
    tolerance: 0.038
  - quantity: mean rate of clockwise responses in discrimination
    value: 0.5
    tolerance: 0.027
  criterion: M1 and M2. A claim of absence, judged on the paper's one-sample t-tests against 0.5 at
    p < 0.05, two-tailed. Reproduced when neither rate differs from 0.5 and both means are within
    tolerance; partially reproduced when only a mean is outside; not reproduced when either rate
    differs. Swapping the clockwise label (see the opening comment) only mirrors the second rate
    about 0.5.
- id: highest-confidence-most-common
  statement: For all four responses (yes, no, clockwise, anticlockwise) the highest confidence
    rating was the most frequent one.
  source: Results, Behavioral results, paragraph 2; Figure 2, lower panels
  quote: For all four responses, participants were most likely to report the highest confidence
    rating compared to any other option.
  criterion: M1 and M2. For each response, the number of trials at each confidence level per
    participant, averaged over participants (the code's hist_C, hist_A, hist_Y and hist_N, plotted
    in Figure 2). Reproduced when level 6 has the highest mean count for all four responses;
    partially reproduced for two or three. The same with each participant's proportions is shown
    as a variant.
- id: confidence-higher-for-yes
  statement: In detection, mean confidence was higher in "yes" than in "no" responses.
  source: Results, Behavioral results, paragraph 2; Figure 2
  quote: a significant difference in mean confidence was observed between yes (target present) and
    no (target absent) responses, such that participants were more confident in their yes
    responses
  statistics:
  - test: paired t-test over participants
    statistic: t(34) = -4.85
    p: 0.0001
    p_relation: "<"
    n: 35 participants
  criterion: M1 and M2. Each participant's mean confidence for yes and for no responses, compared
    with a paired t-test (34 degrees of freedom), two-tailed. Reproduced when p < 0.05 with
    confidence higher for yes.
- id: maximum-confidence-share
  statement: The difference in confidence came mostly from more maximum ratings in "yes" (46%)
    than in "no" responses (26%), but held when the highest ratings were ignored.
  source: Results, Behavioral results, paragraph 2
  quote: This difference in mean confidence was mostly driven by the higher proportion of maximum
    confidence ratings in yes responses compared to no responses (46% of all yes responses
    compared to 26% of all no responses, t(34)=5.63, p<0.00001), but persisted even when ignoring
    the highest ratings
  statistics:
  - about: proportion of maximum ratings, yes against no
    test: paired t-test over participants
    statistic: t(34) = 5.63
    p: 0.00001
    p_relation: "<"
    n: 35 participants
  - about: mean confidence without the highest ratings, yes against no
    test: paired t-test over participants
    statistic: t(34) = 2.39
    p: 0.05
    p_relation: "<"
    n: 35 participants
  expected:
  - quantity: share of yes responses with confidence 6
    value: 46
    tolerance: 4.6
    unit: '%'
  - quantity: share of no responses with confidence 6
    value: 26
    tolerance: 2.6
    unit: '%'
  criterion: M1 and M2, paired t-tests over participants, two-tailed. The shares can be read as (a)
    the mean over participants of each one's proportion, which the t-test uses; (b) the share of all
    trials pooled ("of all yes responses"). Reproduced when both tests give p < 0.05 with yes
    higher and both shares are within tolerance under one reading; partially reproduced when the
    first test holds and either the second test or a share does not.
- id: auroc2-yes-above-no
  statement: Metacognitive sensitivity (area under the response-conditional type-2 ROC curve) was
    higher for "yes" than for "no" responses.
  source: Results, Behavioral results, paragraph 3; Figure 2, upper panels
  quote: Metacognitive sensitivity, quantified as the area under the type-II ROC curve, was
    significantly higher for yes compared to no responses
  statistics:
  - test: paired t-test over participants
    statistic: t(34) = 7.83
    p: 0.00000001
    p_relation: "<"
    n: 35 participants
  criterion: M1 to M3. Paired t-test over participants of AUROC2 for yes against no, two-tailed.
    Reproduced when p < 0.05 with yes higher. The mean areas are reported; those of the paper are
    printed only in Figure 2, which was not seen.
- id: auroc2-no-below-discrimination
  statement: Against discrimination responses as a baseline, metacognitive sensitivity was lower
    for "no" responses, while the increase for "yes" responses was not significant.
  source: Results, Behavioral results, paragraph 3
  quote: we found that this effect was driven by a decrease in metacognitive sensitivity for no
    responses (t(34) = −4.89, p<0.0001), whereas a quantitative increase in metacognitive
    sensitivity for yes responses compared to discrimination was not significant
  statistics:
  - about: no responses against discrimination
    test: paired t-test over participants
    statistic: t(34) = -4.89
    p: 0.0001
    p_relation: "<"
    n: 35 participants
  - about: yes responses against discrimination
    test: paired t-test over participants
    statistic: t(34) = 1.84
    p: 0.07
    n: 35 participants
  criterion: M1 to M3. The paper does not say how discrimination gives one value. The readings are
    (a) the mean of the clockwise and anticlockwise areas; (b) one area over all discrimination
    trials, whatever the response. Paired t-tests, two-tailed, at p < 0.05. Reproduced when no is
    significantly below the baseline and yes does not differ from it; partially reproduced when
    the first holds and yes is significantly above it.
- id: auroc2-equal-for-orientations
  statement: Metacognitive sensitivity did not differ between "clockwise" and "anticlockwise"
    responses.
  source: Results, Behavioral results, paragraph 3
  quote: No difference was observed in metacognitive sensitivity between the two discrimination
    responses ( clockwise and anticlockwise ; t(34) = 0.06, p=0.95
  statistics:
  - test: paired t-test over participants
    statistic: t(34) = 0.06, BF01 = 7.6
    p: 0.95
    n: 35 participants
  criterion: M1 to M3. A claim of absence, judged on the paper's paired t-test at p < 0.05,
    two-tailed. Reproduced when it finds no difference, not reproduced when it does. The mean
    difference is reported either way.
- id: rt-correct-faster
  statement: Responses were faster on correct (849 ms) than on incorrect trials (938 ms).
  source: Results, Behavioral results, paragraph 4
  quote: Response times were faster on average for correct responses (849 ± 79 milliseconds)
    compared to incorrect responses (938 ± 95 milliseconds
  statistics:
  - test: paired t-test on log-transformed response times
    statistic: t(34) = 10.59
    p: 0.00000000001
    p_relation: "<"
    n: 35 participants
  expected:
  - quantity: mean response time, correct trials
    value: 849
    tolerance: 27
    unit: ms
  - quantity: mean response time, incorrect trials
    value: 938
    tolerance: 33
    unit: ms
  criterion: M1 and M2, both tasks pooled. Response time runs from stimulus onset (experiment/main.m).
    The test is a paired t-test on each participant's mean log response time (the code).
    Reproduced when p < 0.05 with correct faster and both means are within tolerance under one
    reading of O2; partially reproduced when only the test holds.
- id: rt-yes-faster
  statement: In detection, "yes" responses (850 ms) were faster than "no" responses (896 ms).
  source: Results, Behavioral results, paragraph 4
  quote: Within the detection task, yes responses were significantly faster than no responses (850
    ± 90 milliseconds and 896 ± 103 milliseconds, respectively
  statistics:
  - test: paired t-test on log-transformed response times
    statistic: t(34) = 3.16
    p: 0.005
    p_relation: "<"
    n: 35 participants
  expected:
  - quantity: mean response time, yes responses
    value: 850
    tolerance: 31
    unit: ms
  - quantity: mean response time, no responses
    value: 896
    tolerance: 35
    unit: ms
  criterion: As for rt-correct-faster, for yes against no responses in detection. Reproduced when p
    < 0.05 with yes faster and both means are within tolerance under one reading of O2; partially
    reproduced when only the test holds.
- id: button-presses-equal
  statement: Reaching the extreme confidence ratings took more button presses, equally in the two
    tasks at every confidence level.
  source: Appendix 1, Average number of button presses (Appendix 1-figure 1)
  quote: More button presses were needed on average to reach the extreme confidence ratings, hence
    the quadratic shape. No difference between the two tasks was observed in the mean number of
    button presses for any of the confidence levels.
  criterion: M1. For each participant, task and confidence level, the mean number of increase plus
    decrease presses with the left hand (the code, Number of button presses as a function of
    response). The second sentence is a claim of absence for which the paper names no test. The
    readings are a paired t-test at each of the six levels, (a) uncorrected at p < 0.05; (b)
    Bonferroni over six. Reproduced when no level differs between tasks and, in the means over
    participants, levels 1 and 6 both need more presses than levels 3 and 4 in both tasks;
    partially reproduced when one of the two parts holds.
- id: zroc-slopes
  statement: The zROC curve is about linear with a slope of 1 for discrimination, and about linear
    with a shallower slope for detection, as unequal-variance signal detection theory expects.
  source: Appendix 2, zROC curves (Appendix 2-figure 1)
  quote: the discrimination curve is approximately linear with a slope of 1, and the detection
    curve is approximately linear with a shallower slope
  expected:
    quantity: slope of the discrimination zROC curve
    value: 1
    tolerance: 0.1
  criterion: M1. Response and confidence make a 12-step scale with 11 criteria, at each of which
    z(hit rate) is set against z(false alarm rate), with the grating-present or clockwise
    stimulus as signal. The paper and code do not give the fit. The readings are (a) a
    least-squares line through the mean curve over participants, which is what the figure shows;
    (b) a line for each participant, slopes averaged. Points at rates of 0 or 1 are (i) left out;
    (ii) kept after adding 0.1 to every count, as the code does for meta-d'. Reproduced when the
    discrimination slope is within tolerance and the detection slope is lower; partially
    reproduced when only the second holds. The paper reports no test and no detection slope; a
    paired t-test of the slopes and the R2 of the lines are reported.
- id: confidence-linear-rois
  statement: Across tasks and responses, higher confidence went with more activation in the
    ventromedial prefrontal cortex, ventral striatum and precuneus, and with less in the
    posterior medial frontal cortex.
  source: Results, Parametric effect of confidence; Figure 3a
  quote: higher confidence ratings were associated with increased activation in the ventromedial
    prefrontal cortex (vmPFC), the ventral striatum, and the precuneus. Conversely, activations
    in the posterior medial frontal cortex (pMFC) were negatively correlated with confidence
  data: with_inputs
  criterion: M1, M4 to M6 and M12, the confidence contrast of DM-1, under O3, O4 and O6 to O8. The
    paper prints no test. The readings of "associated" are (a) a two-tailed one-sample t-test of
    the ROI values over participants at p < 0.05; (b) voxels of the group map at p < 0.001
    uncorrected, the threshold of Figure 3a, inside the ROI with the stated sign. Reproduced
    when all four ROIs show the stated sign under one reading; partially reproduced when two or
    three do.
- id: confidence-linear-no-interaction-rois
  statement: In the pMFC, vmPFC, ventral striatum and precuneus the linear effect of confidence did
    not differ between tasks, between the two discrimination responses, or between the two
    detection responses.
  source: Results, Interaction of linear confidence effects with task and response
  quote: In the pMFC, vmPFC, ventral striatum and precuneus ROIs, the parametric effect of
    confidence failed to show a significant difference between the two tasks (all p-values>0.3),
    between the two discrimination responses (all p-values>0.24), or between the two detection
    responses (all p-values>0.09).
  statistics:
  - about: detection against discrimination, each of four ROIs
    p: 0.3
    p_relation: ">"
    n: 35 participants
  - about: clockwise against anticlockwise, each of four ROIs
    p: 0.24
    p_relation: ">"
    n: 35 participants
  - about: yes against no, each of four ROIs
    p: 0.09
    p_relation: ">"
    n: 35 participants
  data: with_inputs
  criterion: M1, M4 to M6 and M12, on the confidence modulators of DM-1, under O3, O4 and O6 to O8. A
    claim of absence, judged on two-tailed one-sample t-tests of the ROI contrast values at p <
    0.05, uncorrected, as the printed p-values are. Reproduced when none of the 12 tests is
    significant, partially reproduced when one is, not reproduced when two or more are. All 12
    t-values are reported.
- id: confidence-linear-no-interaction-fpc
  statement: No cluster in the pre-specified frontopolar ROI showed a linear effect of confidence
    that differed by task or response.
  source: Results, Interaction of linear confidence effects with task and response
  quote: Similarly, no cluster within the pre-specified frontopolar ROI showed a differential effect
    of confidence as a function of task or response.
  data: with_inputs
  criterion: M1, M4 to M6, M11 and M12, on the confidence by task and confidence by response
    contrasts of DM-1, both directions, within the bilateral union of FPl, FPm and BA46 (O3, O4,
    O6, O8). A claim of absence. The correction is O10, and the claim is judged under its first
    reading, with the second reported. Reproduced when nothing survives, not reproduced when
    something does. The peak statistic of each contrast in the ROI is reported.
- id: wholebrain-no-task-by-confidence
  statement: No region of the brain showed a linear effect of confidence that differed between
    detection and discrimination.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 1
  quote: An exploratory whole brain analysis (p<0.05, corrected for multiple comparisons at the
    cluster-level) revealed no differential confidence effect as a function of task anywhere in
    the brain.
  criterion: M1, M4 to M6 and M11, the confidence by task contrast of DM-1, both directions, under
    O3, O4 and O6. A claim of absence. Reproduced when no cluster survives, not reproduced when one
    does. The largest cluster and peak are reported either way.
- id: rtpj-confidence-by-response
  statement: In detection, the linear effect of confidence was more negative for "no" than for
    "yes" responses in the right temporoparietal junction, in a cluster of 101 voxels with its
    peak at [54,-46,26].
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 1;
    Figure 3b
  quote: 'whole-brain analysis revealed that the linear effect of confidence was significantly more
    negative for no compared to yes responses in the right temporo-parietal junction (rTPJ: 101
    voxels, peak voxel: [54,-46, 26], z = 5.10)'
  statistics:
  - test: whole-brain one-sample t-test, cluster-level inference
    statistic: peak z = 5.10, 101 voxels
    p: 0.05
    p_relation: "<"
    corrected: FWE at the cluster level, cluster-defining threshold p < 0.001
    n: 35 participants
  expected:
  - quantity: size of the rTPJ cluster
    value: 101
    tolerance: 10.1
    unit: voxels of 3 mm
  - quantity: peak z of the rTPJ cluster
    value: 5.1
    tolerance: 0.51
  criterion: M1, M4 to M6 and M11, the confidence by response contrast of DM-1, under O3, O4 and O6.
    Reproduced when a surviving cluster with yes above no contains the printed peak voxel and both
    numbers are within tolerance; partially reproduced when such a cluster contains it but a
    number is outside. The paper gives no rule for calling two clusters the same; containing the
    printed peak is the choice made here, and the distance between the peaks is reported. Any
    other surviving cluster is reported.
- id: rtpj-quadratic
  statement: Activation in the rTPJ cluster rose at both ends of the confidence scale (a positive
    quadratic effect over all responses), more so in detection than in discrimination.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 2;
    Figure 3c
  quote: This analysis revealed a main quadratic effect of confidence in this region (t(34) = 5.21,
    p<0.00001), an effect which was stronger in detection compared to discrimination
  statistics:
  - about: quadratic coefficient, all responses, against zero
    test: one-sample t-test
    statistic: t(34) = 5.21
    p: 0.00001
    p_relation: "<"
    n: 35 participants
  - about: quadratic coefficient, detection against discrimination
    test: paired t-test
    statistic: t(34) = 2.06, d = 0.35
    p: 0.05
    p_relation: "<"
    n: 35 participants
  depends_on:
  - rtpj-confidence-by-response
  criterion: M1, M4, M5, M9 and M10 in the rTPJ cluster, under O3 to O5, O7 and O9. Reproduced when
    the overall quadratic coefficient is positive at p < 0.05 and larger in detection at p < 0.05;
    partially reproduced when only the first holds.
- id: rtpj-linear-interaction-survives
  statement: In the rTPJ cluster the linear effect of confidence still differed between "yes" and
    "no" responses when a quadratic term was in the model.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 2;
    Figure 3c
  quote: Importantly, the linear interaction of confidence with detection responses remained
    significant for this quadratic model, establishing that this response-specific effect is not
    explained by an overall quadratic pattern
  statistics:
  - about: linear coefficient, yes against no
    test: paired t-test
    statistic: t(33) = 2.09, d = 0.36
    p: 0.05
    p_relation: "<"
    n: 34 participants, by the degrees of freedom
  depends_on:
  - rtpj-confidence-by-response
  criterion: As for rtpj-quadratic, on the linear coefficients of M10, yes minus no. Reproduced when
    the difference is positive (more negative for no) at p < 0.05, two-tailed. The 33 degrees of
    freedom imply that one participant had no fit for one response, which the rule of more than
    three levels in M10 would explain. The cluster was selected for this same linear difference,
    so the test is not independent of the selection; the paper uses it to show that the effect
    outlives the quadratic term.
- id: prespecified-rois-no-quadratic
  statement: The pMFC, precuneus, ventral striatum and vmPFC showed no quadratic effect of
    confidence.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 3;
    Appendix 5-figure 1
  quote: Within our a priori ROIs, no quadratic effect of confidence was observed in the pMFC, the
    precuneus, the ventral striatum, or the vmPFC
  data: with_inputs
  criterion: M1, M4, M5, M9, M10 and M12, under O3 to O5, O7 and O8. A claim of absence, judged on the
    t-test of the overall quadratic coefficient (compareCoefs.m) at p < 0.05, two-tailed,
    uncorrected as in the legends of Figures 3 and 4. Reproduced when none of the four ROIs is
    significant, partially reproduced when one is, not reproduced when two or more are. The same
    for detection and discrimination alone is shown as a variant.
- id: prespecified-rois-no-interaction-categorical
  statement: In the same four ROIs neither the linear nor the quadratic effect of confidence, taken
    from the categorical model, interacted with task or response.
  source: Appendix 5, Effect of confidence in our pre-specified ROIs (Appendix 5-figure 1)
  quote: No significant interaction between the linear or quadratic effects and task or response was
    observed in any of the ROIs.
  data: with_inputs
  criterion: M1, M4, M5, M9, M10 and M12, under O3 to O5, O7 and O8. A claim of absence, judged on the
    t-tests of compareCoefs.m, detection minus discrimination and yes minus no, for the linear and
    the quadratic coefficients in each ROI (16 tests) at p < 0.05, two-tailed, uncorrected as in the
    legends of Figures 3 and 4. Reproduced when none is significant, partially reproduced when one
    is, not reproduced when two or more are.
- id: fpc-positive-quadratic
  statement: All three subregions of the frontopolar ROI (FPl, FPm and BA46) showed a positive
    quadratic effect of confidence, with more activation at both ends of the scale.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 3;
    Figure 4
  quote: in all three anatomical subregions of the frontopolar cortex, we found a positive quadratic
    effect of confidence, with stronger activations for the two extremities of the confidence
    scale
  data: with_inputs
  criterion: M1, M4, M5, M9, M10 and M12, under O3 to O5, O7 and O8. The overall quadratic coefficient,
    tested against zero (compareCoefs.m), two-tailed. The paper prints no test for this sentence.
    Reproduced when the coefficient is positive at p < 0.05 in all three subregions; partially
    reproduced in one or two.
- id: fpc-quadratic-in-detection
  statement: In FPm and FPl the quadratic effect of confidence was positive in detection.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 3;
    Figure 4
  quote: 'in both the FPl and the FPm, this positive quadratic effect of confidence was entirely
    driven by the detection task (FPm: t(34)=3.04, p<0.005, d = 0.51; FPl: t(34)=3.90, p<0.001, d
    = 0.66'
  statistics:
  - about: FPm, quadratic coefficient in detection against zero
    test: one-sample t-test
    statistic: t(34) = 3.04, d = 0.51
    p: 0.005
    p_relation: "<"
    n: 35 participants
  - about: FPl, quadratic coefficient in detection against zero
    test: one-sample t-test
    statistic: t(34) = 3.90, d = 0.66
    p: 0.001
    p_relation: "<"
    n: 35 participants
  data: with_inputs
  criterion: M1, M4, M5, M9, M10 and M12, under O3 to O5, O7 and O8. Reproduced when the detection
    quadratic coefficient is positive at p < 0.05, two-tailed, in both subregions; partially
    reproduced in one. The direct comparison with discrimination, which the text does not report
    for these subregions, is shown beside it.
- id: fpc-no-quadratic-in-discrimination
  statement: In FPm and FPl the quadratic effect of confidence in discrimination did not differ
    from zero.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 3;
    Figure 4
  quote: Confidence ratings for the discrimination task however showed a quadratic effect that was
    not statistically different from zero
  statistics:
  - about: FPm, quadratic coefficient in discrimination against zero
    test: one-sample t-test
    statistic: t(34) = -0.54, d = -0.09, BF01 = 6.61
    p: 0.59
    n: 35 participants
  - about: FPl, quadratic coefficient in discrimination against zero
    test: one-sample t-test
    statistic: t(34) = 1.42, d = 0.24, BF01 = 2.92
    p: 0.16
    n: 35 participants
  data: with_inputs
  criterion: As for fpc-quadratic-in-detection, on the discrimination coefficients. A claim of
    absence, judged on the paper's one-sample t-test at p < 0.05, two-tailed. Reproduced when
    neither subregion is significant, partially reproduced when one is, not reproduced when both
    are.
- id: fpm-linear-interactions
  statement: In FPm the linear effect of confidence was more negative for detection than for
    discrimination and, within detection, more negative for "no" than for "yes" responses.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 3;
    Figure 4
  quote: In the FPm, the linear effect of confidence was more negative for detection than for
    discrimination (t(34) = −2.11, d = −0.36, p<0.05), and within detection, more negative for
    confidence in judgments about absence
  statistics:
  - about: linear coefficient, detection against discrimination
    test: paired t-test
    statistic: t(34) = -2.11, d = -0.36
    p: 0.05
    p_relation: "<"
    n: 35 participants
  - about: linear coefficient, yes against no
    test: paired t-test
    statistic: t(34) = 2.10, d = -0.36 as printed
    p: 0.05
    p_relation: "<"
    n: 35 participants
  data: with_inputs
  criterion: M1, M4, M5, M9, M10 and M12 in FPm, under O3 to O5, O7 and O8, on the linear
    coefficients, two-tailed. Reproduced when both differences have the stated direction at p <
    0.05; partially reproduced when one does.
- id: wholebrain-quadratic-detection-clusters
  statement: Three clusters showed a stronger quadratic effect of confidence in detection than in
    discrimination, in the right superior temporal sulcus, the pre-SMA and the right frontopolar
    cortex.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 4;
    Figure 5
  quote: 'Three clusters showed a significantly stronger quadratic effect of confidence in detection
    compared to discrimination ( Figure 5 ). These were located in the right superior temporal
    sulcus (72 voxels, peak voxel: [60,-43,2], Z = 3.99), pre-SMA (130 voxels, peak voxel:
    [0,35,47], Z = 4.07), and right frontopolar cortex, overlapping with our FPl and FPm
    frontopolar anatomical subregions (51 voxels, peak voxel: [9,65,-10], Z = 4.00).'
  statistics:
  - about: three clusters, each
    test: whole-brain one-sample t-test, cluster-level inference
    statistic: peak Z = 3.99 (right STS), 4.07 (pre-SMA), 4.00 (right frontopolar)
    p: 0.05
    p_relation: "<"
    corrected: FWE at the cluster level, cluster-defining threshold p < 0.001
    n: 35 participants
  expected:
  - quantity: size of the right STS cluster
    value: 72
    tolerance: 7.2
    unit: voxels of 3 mm
  - quantity: peak Z of the right STS cluster
    value: 3.99
    tolerance: 0.399
  - quantity: size of the pre-SMA cluster
    value: 130
    tolerance: 13
    unit: voxels of 3 mm
  - quantity: peak Z of the pre-SMA cluster
    value: 4.07
    tolerance: 0.407
  - quantity: size of the right frontopolar cluster
    value: 51
    tolerance: 5.1
    unit: voxels of 3 mm
  - quantity: peak Z of the right frontopolar cluster
    value: 4.0
    tolerance: 0.4
  criterion: M1, M4, M5, M8 and M11. The contrast is the quadratic modulators of yes and no minus
    those of clockwise and anticlockwise, under O3, O4 and O6. Reproduced when three surviving
    clusters contain the three printed peaks and all six numbers are within tolerance; partially
    reproduced when at least one surviving cluster contains a printed peak. Containing the peak is
    the choice made here, as in rtpj-confidence-by-response, and distances between peaks are
    reported. Any other surviving cluster is reported.
- id: wholebrain-no-quadratic-discrimination
  statement: No region showed a stronger quadratic effect of confidence in discrimination than in
    detection.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 4
  quote: Importantly, no region showed stronger quadratic effects of confidence in discrimination
    compared to detection.
  criterion: The contrast of wholebrain-quadratic-detection-clusters in the opposite direction, with
    the same threshold. A claim of absence. Reproduced when no cluster survives, not reproduced
    when one does. The largest cluster is reported.
- id: rbas10-linear-by-task
  statement: In the right frontopolar cluster the linear effect of confidence was more negative for
    detection than for discrimination.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 5;
    Figure 5
  quote: the linear effect of confidence in the right frontopolar cluster was significantly more
    negative for detection, compared to discrimination
  statistics:
  - test: paired t-test
    statistic: t(34) = -3.13, d = -0.53
    p: 0.005
    p_relation: "<"
    n: 35 participants
  depends_on:
  - wholebrain-quadratic-detection-clusters
  criterion: M1, M4, M5, M9 and M10 in the right frontopolar cluster, under O3 to O5, O7 and O9, on the
    linear coefficients, detection minus discrimination. Reproduced when the difference is
    negative at p < 0.05, two-tailed.
- id: metacognitive-efficiency-uncorrelated
  statement: Across participants, metacognitive efficiency (meta-d'/d') was not reliably correlated
    with the linear or quadratic effect of confidence in any of the three clusters, for either
    task.
  source: Results, Interaction of nonlinear confidence effects with task and response, paragraph 5;
    Appendix 7
  quote: For both tasks, inter-subject variability in metacognitive efficiency (measured as
    meta-d’/d’; Maniscalco and Lau, 2012 ) was not reliably correlated with linear or quadratic
    parametric effect of confidence in any of the three regions
  depends_on:
  - wholebrain-quadratic-detection-clusters
  criterion: M1, M4, M5, M9 and M10 in the three clusters, under O3 to O5, O7 and O9. The efficiency is
    M-ratio by task, from the maximum-likelihood fit of Maniscalco and Lau (2012) to the counts of
    six confidence levels, with 0.1 added to every count (the code). Each task's M-ratio is
    correlated with the same task's linear and quadratic coefficients, 12 correlations. A claim of
    absence for which the paper names neither coefficient nor threshold. The readings of the
    coefficient are (a) Spearman, which the paper uses for the companion analysis in Appendix 6;
    (b) Pearson. Those of the threshold are (i) p < 0.05 for each; (ii) p < 0.05 with Bonferroni
    correction over the 12. Reproduced when no correlation is significant. All 12 are reported.
- id: variance-ratio-uncorrelated
  statement: Across participants, the ratio of signal to noise variance estimated from the zROC
    slopes was not correlated with the quadratic effect of confidence in the three clusters (all
    Spearman coefficients below 0.25), against a signal detection account.
  source: Results, Computational models, paragraph 2; Appendix 6-figure 1
  quote: the variance ratio was not significantly correlated with the quadratic effect of confidence
    in any of these regions, as would be expected if they were representing LLR or a similar
    quantity
  depends_on:
  - wholebrain-quadratic-detection-clusters
  - zroc-slopes
  criterion: M1, M4, M5, M9 and M10 in the three clusters, under O3 to O5, O7 and O9, with each
    participant's zROC slope in each task fitted as in reading (b) of zroc-slopes, with (i) and
    (ii). Spearman correlations of the slope with the quadratic coefficient of the same task, six
    in all. Taking the slope or its inverse as the ratio only changes the sign. A claim of absence,
    judged on significance at p < 0.05, two-tailed, uncorrected, since the paper states no
    correction. Reproduced when none is significant, partially reproduced when one is, not
    reproduced when two or more are. Whether all six are below 0.25, (a) as signed values, as
    printed, or (b) in absolute value, is reported beside it.
- id: switch-against-repeat
  statement: Comparing trials where the response changed with trials where it repeated, for
    successive trials of the same stimulus category, FPl showed a weak increase for switches, and
    FPm, pre-SMA, right BA10 and STS showed none.
  source: Results, Computational models, paragraph 4
  quote: The FPl showed a weak effect in this direction (t = 2.03, p=0.05, d = 0.34), whereas FPm,
    pre-SMA, right BA10 and STS did not (all p-values>0.15).
  statistics:
  - about: FPl, switch against repeat
    test: t-test
    statistic: t = 2.03, d = 0.34
    p: 0.05
    n: 35 participants
  - about: FPm, pre-SMA, right BA10 and STS, switch against repeat, each
    test: t-test
    p: 0.15
    p_relation: ">"
    n: 35 participants
  data: with_inputs
  depends_on:
  - wholebrain-quadratic-detection-clusters
  criterion: M1, M4, M5 and M12, under O3, O4 and O7 to O9. The paper gives the comparison but not the
    model, and the code has none. The second trial of a pair is a switch when its response differs
    from the first. Pairs are (a) immediately consecutive trials of a block with the same stimulus;
    (b) each trial and the last earlier trial of the block with the same stimulus. The model is (i)
    one regressor for switch and one for repeat trials in each task, with all other trials in a
    third and the nuisance set of M5; (ii) single-trial betas averaged for switch and repeat
    trials, a single-trial model being named in the code (DM200). The contrast is switch minus
    repeat over both tasks, by a two-tailed t-test over participants. Reproduced when FPl is
    positive with p of 0.05 or lower to two decimals and none of the other four has p < 0.05;
    partially reproduced when one of the two parts holds.
- id: global-confidence-correct-trials
  statement: In the global confidence model, of the seven ROIs only vmPFC (negative) and BA46
    (positive) showed a significant linear effect of confidence in correct responses, opposite to
    the direction expected.
  source: Appendix 3, Global confidence design matrix, text and table
  quote: From our pre-specified ROIs, only the vmPFC and BA46 ROIs showed a significant linear effect
    of confidence in correct responses, in the opposite direction to what we expected based on
    previous studies.
  statistics:
  - about: vmPFC
    test: one-sample t-test
    statistic: T = -3.06, average beta -0.35, SD 0.67
    p: 0.004
    n: 35 participants
  - about: pMFC
    test: one-sample t-test
    statistic: T = -2.48, average beta -0.31, SD 0.74
    p: 0.02
    n: 35 participants
  - about: precuneus
    test: one-sample t-test
    statistic: T = 2.30, average beta 0.25, SD 0.64
    p: 0.03
    n: 35 participants
  - about: ventral striatum
    test: one-sample t-test
    statistic: T = -1.51, average beta -0.056, SD 0.22
    p: 0.14
    n: 35 participants
  - about: FPl
    test: one-sample t-test
    statistic: T = 1.52, average beta 0.16, SD 0.64
    p: 0.14
    n: 35 participants
  - about: FPm
    test: one-sample t-test
    statistic: T = -1.46, average beta -0.12, SD 0.48
    p: 0.16
    n: 35 participants
  - about: BA46
    test: one-sample t-test
    statistic: T = 3.77, average beta 0.37, SD 0.57
    p: 0.0006
    n: 35 participants
  data: with_inputs
  criterion: M1, M4, M5, M7 and M12, the confidence modulator of correct trials, under O3, O4, O7 and
    O8, by one-sample t-tests over participants. The correction is not named. With the printed
    p-values, only a corrected threshold leaves pMFC and the precuneus out; the readings are
    Bonferroni over (a) the seven ROIs of the table; (b) the five pre-specified ROIs. Reproduced
    when vmPFC is negative and BA46 positive beyond the threshold and no other ROI passes it, under
    one reading; partially reproduced when one of the two passes with its sign. All seven t-values
    are reported beside the table.
- id: no-main-effect-of-task
  statement: None of the ROIs showed a difference in activation between detection and
    discrimination.
  source: Appendix 4, Main effect of task, legend and table (Appendix 4-figure 1); Discussion,
    paragraph 2
  quote: None of our ROIs showed a main effect of task (detection vs. discrimination).
  statistics:
  - about: vmPFC
    test: one-sample t-test
    statistic: T = -0.05, average beta -0.01, SD 1.64
    p: 0.96
    n: 35 participants
  - about: pMFC
    test: one-sample t-test
    statistic: T = 0.60, average beta 0.15, SD 1.45
    p: 0.55
    n: 35 participants
  - about: precuneus
    test: one-sample t-test
    statistic: T = -0.16, average beta -0.04, SD 1.65
    p: 0.87
    n: 35 participants
  - about: ventral striatum
    test: one-sample t-test
    statistic: T = 0.77, average beta 0.09, SD 0.72
    p: 0.45
    n: 35 participants
  - about: FPl
    test: one-sample t-test
    statistic: T = 1.08, average beta 0.28, SD 1.55
    p: 0.29
    n: 35 participants
  - about: FPm
    test: one-sample t-test
    statistic: T = 0.02, average beta 0.005, SD 1.22
    p: 0.98
    n: 35 participants
  - about: BA46
    test: one-sample t-test
    statistic: T = 1.19, average beta 0.38, SD 1.89
    p: 0.24
    n: 35 participants
  data: with_inputs
  criterion: M1, M4 to M6 and M12, the task contrast of DM-1, under O3, O4 and O6 to O8. A claim of
    absence, judged on one-sample t-tests over participants at p < 0.05, two-tailed, uncorrected as
    the table prints them. Reproduced when none of the seven ROIs is significant, partially
    reproduced when one is, not reproduced when two or more are. The whole-brain map at the
    threshold of M11 is reported as well, since the Discussion speaks of no overall difference.
- id: cross-classification-visibility
  statement: Detection responses and discrimination confidence could be cross-classified above
    chance from activity patterns in the pMFC and in BA46.
  source: Appendix 8, Confidence-decision cross classification (Appendix 8-figure 1)
  quote: Detection-response and discrimination-confidence cross-classification was significantly
    above chance in in the pMFC (t(29)=2.76, p<0.05, corrected for family-wise error across the
    four ROIs), and in the BA46 anatomical subregion of the frontopolar ROI (t(29)=2.64, p<0.05,
    corrected).
  statistics:
  - about: pMFC, accuracy minus chance
    test: one-sample t-test
    statistic: t(29) = 2.76
    p: 0.05
    p_relation: "<"
    corrected: family-wise error across the four ROIs
    n: 30 participants, by the degrees of freedom
  - about: BA46, accuracy minus chance
    test: one-sample t-test
    statistic: t(29) = 2.64
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, set of ROIs not named
    n: 30 participants, by the degrees of freedom
  data: with_inputs
  criterion: M1, M4 without smoothing (README of the code), M5 and M12, under O3, O4 and O8, in
    participants with 4 or 5 usable runs (decodeYNcross.m). Per run, one beta each for hits, correct
    rejections, and correct discrimination trials of high and of low confidence. The Decoding
    Toolbox with its default classifier and cross-classification design (make_design_xclass_cv)
    trains on hits against correct rejections and tests on high against low confidence, and the
    reverse; the two accuracies are averaged. High and low are a median split (pre-registered
    results), whose details are open, (a) over the participant's correct discrimination trials;
    (b) within each run; ratings equal to the median go to (i) the low or (ii) the high half. The
    test against chance is a one-sample t-test. Correction is Bonferroni, over four ROIs for pMFC;
    for BA46 (a) over four; (b) over the three frontopolar subregions. Sidedness is not given; at
    the printed t-values BA46 passes two-tailed only under (b), and one-tailed under both.
    Reproduced when both regions are above chance at corrected p < 0.05 under one reading,
    partially reproduced when one is.
- id: model-sdt
  statement: Simulated static signal detection predicts a linear relation of the absolute log
    likelihood ratio to confidence in discrimination and a marked quadratic one for "yes"
    responses in detection, which arises from unequal variances.
  source: Results, Computational models, paragraph 2; Figure 6, top panel; Appendix 9
  quote: Plotting the absolute value of the log likelihood ratio as a function of decision and
    confidence results in a linear curve for discrimination, and a pronounced quadratic effect for
    yes responses in detection, an effect that is specific to unequal-variance SDT.
  criterion: A simulation that needs no recordings. Equations 1 to 11 of Appendix 9, for 35 simulated
    participants of 200 trials per task, confidence as six equal-count bins of the distance from
    the criterion, taken separately for yes and no in detection (simulations.mlx), and
    polynomials fitted as in M10. The paper reports no test of the simulation, so "linear" and
    "pronounced" are read here as a comparison. Reproduced when the quadratic coefficient for yes
    is positive and larger than those for no, clockwise and anticlockwise, by paired t-tests over
    simulated participants at p < 0.05, and this advantage over discrimination is gone when the
    signal SD is set to 1; partially reproduced when only the first part holds.
- id: model-dynamic-criterion
  statement: The simulated Dynamic Criterion model predicts that the size of the shift in decision
    criterion is a positive quadratic function of confidence in detection but not in
    discrimination.
  source: Results, Computational models, paragraph 3; Figure 6, middle panel; Appendix 10
  quote: The Dynamic Criterion model predicts that the magnitude of shift in decision criterion will
    display a positive quadratic relation to confidence (LLR) in detection but not discrimination
  criterion: A simulation that needs no recordings. Appendix 10, with beliefs from the last 5 samples
    given each label and 5 starting samples from the true distributions, for 35 simulated
    participants of 200 trials per task in blocks of 40, the shift being the absolute change of
    criterion after a trial, confidence in six equal-count bins of the absolute log likelihood
    ratio, and polynomials as in M10 (simulations.mlx). The code differs from the Appendix in
    detection, with SDs of 1.15 and 0.85 for signal and noise in place of 2 and 1, and starting
    signal samples of mean 1 and SD 1.3; the Appendix gives the main result and the code's values
    a variant. The paper reports no test. Reproduced when the mean quadratic coefficient in
    detection is positive at p < 0.05 over simulated participants and that in discrimination is
    not; partially reproduced when both are positive but detection is larger at p < 0.05.
- id: model-attention-monitoring
  statement: The simulated Attention Monitoring model predicts a quadratic relation of beliefs about
    attentiveness to confidence for all responses, and an interaction between "yes" and "no"
    responses in detection.
  source: Results, Computational models, paragraph 5; Figure 6, bottom panel; Appendix 11
  quote: Plotting beliefs about overall attentiveness as a function of decision and confidence results
    in an overall quadratic effect of confidence, and an interaction between yes and no responses
    in detection.
  criterion: A simulation that needs no recordings. Appendix 11, for 35 simulated participants of 200
    trials per task, with the onTask variable as the signal, confidence in six equal-count bins of
    the absolute log likelihood ratio, separately for yes and no in detection, and polynomials as
    in M10 (simulations.mlx). In discrimination the code uses means of 0.25 and 1 where the
    Appendix has 0.5 and 2; the Appendix gives the main result and the code's values a variant.
    The paper reports no test. Reproduced when the quadratic coefficient is positive at p < 0.05
    over simulated participants for each of the four responses and the linear coefficients of yes
    and no differ at p < 0.05; partially reproduced when the average quadratic coefficient is
    positive and only one of the two parts holds in full.
EOF
sed -i 's/rbas10-linear/rba10-linear/' claims/mazor-2020.yaml
python tools/claims_check.py claims/mazor-2020.yaml paper/10.7554-elife.53900.txt; grep -n -i 'rather\|—\|–' claims/mazor-2020.yaml; grep -c 'criterion:' claims/mazor-2020.yaml; grep -c '^  statistics:' claims/mazor-2020.yaml; grep -c '^  expected:' claims/mazor-2020.yaml; git status --short; awk 'length>104' claims/mazor-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/mazor-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''    simulated participants at p < 0.05, and this advantage over discrimination is gone when the
    signal SD is set to 1; partially reproduced when only the first part holds.''','''    simulated participants at p < 0.05, and the difference between yes and no is gone when the
    signal SD is set to 1; partially reproduced when only the first part holds.''')
r('''# - The Results say no ROI showed a linear or quadratic interaction in the pre-specified ROIs, with
#   "all p-values>0.09" for yes against no; the pre-registered results give 0.087 for pMFC.
''','''# - The Results give "all p-values>0.09" for the linear effect in yes against no in four ROIs;
#   the pre-registered results give p = 0.087 for pMFC.
''')
r('''# The first repository also holds behavioural and ROI data. None of those files was opened, and
# the outputs stored in the live scripts were not read.
#
# Seen of the dataset. Its accession number only.
''','''# The first repository also holds behavioural and ROI data. Their file names were seen in its
# listing; none of those files was opened, and the outputs stored in the live scripts were not
# read. The titles of the maps in NeuroVault collection 6065 were read, not the maps.
#
# Seen of the dataset. Its accession number only.
''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/mazor-2020.yaml paper/10.7554-elife.53900.txt; grep -c 'data: with_inputs' claims/mazor-2020.yaml; rm -rf $TMPDIR/code $TMPDIR/ml.txt; ls -la scripts | head -4; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mazor-2020.yaml` with 37 claims. The checker finds 0 problems: the schema is valid, every quote is found and every p-value is found. Nothing was committed.

**Text and code read**
- **Paper:** the published eLife article as served by PubMed Central (PMC7170652), with Methods, all legends and Appendices 1 to 11. No PDF was supplied and I saw no figures.
- **Authors' code:** `matanmazor/detectionVsDiscrimination_fMRI` at 300b454, including its pre-registration and pre-registered results documents.
- **Generic pipeline:** `metacoglab/MetaLabCore` at 5b540b3.
- **Data:** the authors' repository also holds behavioural and region-of-interest (ROI) data. I saw those file names in its listing but opened none of the files. I did not read the results stored in the live scripts.

**Counts**

| | Claims |
|---|---|
| With a quote | 37 |
| With a criterion | 37 |
| With statistics (46 p-values) | 22 |
| With expected values | 8 |
| Needing outside data (`with_inputs`: atlas masks) | 13 |
| Pure simulations, no recordings needed | 3 |

**Details left open, with the readings named in the file**
- **Exclusions:** trial-miss and accuracy rates per task or per run; motion from the first volume or as a range.
- **Response times:** mean of raw times, or exponential of the mean log time.
- **First-level model:**
  - filter and autocorrelation are set to SPM defaults
  - physiological regressors: a standard model, or none
  - orthogonalization of modulators: off or on
  - missing trial types: rebalance the contrast, or drop the participant
- **ROIs:**
  - atlas thresholds: as distributed, or 25% and 50%
  - cluster ROIs: from this analysis, or from the authors' NeuroVault map
  - small-volume correction: by voxel or by cluster
- **Switch against repeat trials:** neither the model nor the pairing of trials is described; two readings of each.
- **Other tests:**
  - the zROC fit
  - the discrimination baseline for metacognitive sensitivity
  - the test for button presses
  - the correlation type and threshold for metacognitive efficiency
  - the correction in Appendix 3
  - the median split and correction for decoding

**Choices of mine, not the paper's**
- An imaging cluster counts as the same one if it contains the printed peak voxel.
- The simulation claims are judged by t-tests, because the paper reports none.

**Missing from the paper or its code**
- There are no preprocessing or design-matrix scripts, ROI masks, zROC fit or switch/repeat analysis.
- The mean sensitivity areas and the zROC slopes appear only in figures, so the file gives no expected values for them, apart from the discrimination slope of 1 stated in the text.

**Inconsistencies recorded in the file**
- The behavioural code swaps the clockwise and anticlockwise labels relative to the experiment code.
- Decoding is printed with t(29), but the run counts give 29 participants, which would be t(28).
- The ventral striatum is described as showing a positive confidence effect, but the authors' own results table gives p = 0.093.

## End of run

28 turns, 6 minutes, $3.07 at API prices, result: success.
