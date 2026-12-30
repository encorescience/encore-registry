# jelsma-2025 · claims-check · run 52630204536

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; for t in paper/*.txt; do echo $t; python tools/claims_check.py claims/jelsma-2025.yaml $t; done; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/jelsma-2025.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Jelsma et al. (2025), "Structural and effective brain connectivity in focal epilepsy",
2	# NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC12489785, open access JATS flattened to
7	# text), with its Methods, and the supplement (Multimedia component 1, a Word file: its text,
8	# legends and the images of Figures S1 to S5). The main figures were not supplied and no PDF was
9	# there, so main figures were read from their legends only: the per-patient Jaccard indices and
10	# ratios of Figure 4, the per-patient coefficients of Figure 6 and the t-values of the elimination
11	# steps in Figure 7A are not recorded here. The per-patient values quoted from Figures S1, S2, S4
12	# and S5 were read from the supplement's images.
13	#
14	# Code read: https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
15	# a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 ("the code" below). It holds the MATLAB detection of
16	# CCEPs (STReEF01), the building of the effective networks (STReEF02), the table for the model
17	# (STReEF03), the R script for the Jaccard test and the multilevel models (STReEF04) and the figure
18	# scripts (STReEF05, STReEF06). It does not hold the diffusion processing or the tractography. It
19	# reads its networks from a derivatives folder: per patient, <sub>_ses-1_Structural_Connectivity.mat
20	# (SC_matrix, VEA), <sub>_ses-1_Effective_Connectivity.mat (EC_matrix, ch_select, soz_select,
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; for t in paper/*.txt; do echo $t; python tools/claims_check.py claims/jelsma-2025.yaml $t; done; grep -n -i "reader\|^#" docs/protocol.md; grep -ln "^checks:" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/Reader/,/^## Author/p' docs/protocol.md | head -c 28000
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
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 25000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; cd $TMPDIR/x; unzip -qo $OLDPWD/paper/*.docx; ls -la word/media; python3 -I -c "
import re
s=open('word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:p>','\n',s);print(re.sub(r'<[^>]+>','',s))"; cat word/_rels/document.xml.rels | tr '>' '\n' | grep media; pwd
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/adams-2017.yaml; sed -n '/^checks:/,$p' claims/abramson-2023.yaml|head -40; cat tools/claims_check.py | head -60; cd $TMPDIR && timeout 60 git clone -q https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI code; ls -R code | head -80; git -C code log -1 | cat
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +49001 paper/*.txt | head -c 13500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat R/*.R; cd matlab/functions; cat jaccard.m ratio_SC_EC.m calculate_topology.m intermodal_similarity.m visual_VEA.m construct_connectivity.m load_derivatives_data.m
```

```
#STReEF05_Rmodel
# This R code is developed for the manuscript 'Structural and
# Effective brain connectivity in focal epilepsy' by Jelsma et al. 

# author: Susanne Jelsma
# date: October 2021

# calculate the jaccard index, construct a linear multilevel model
-----------------------------------------------------------------------
 # SECTION 1 : calculate the jaccard index
-----------------------------------------------------------------------
  # install packages (only needed if you run this file for the first time)
  if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
BiocManager::install()
BiocManager::install(c("qvalue"))

install.packages("jaccard",dependencies = TRUE)
install.packages("Rcpp",dependencies = TRUE)
install.packages("dplyr",dependencies = TRUE)
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; cat scripts/STReEF02* scripts/STReEF03* functions/visual_topology.m functions/visual_topology_predictor.m scripts/STReEF05_Figure3.m scripts/STReEF05_Figure5.m; cat scripts/STReEF06_FigureS[45].m
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a4a1fee1-dfbe-4e24-9431-0acf6558ff5a/tool-results/bug947ok6.txt

Preview (first 2KB):
 %STReEF02_postprocessEC
% This matlab code is developed for the manuscript 'Structural and
% Effective brain connectivity in focal epilepsy' by Jelsma et al. 

% author: Susanne Jelsma
% date: October 2021

% This script is used to:
% - set correct paths
% - define subjects to include
% - load detected and visual checked CCEP data
% - merge multiple SPES-runs
% - make a symmetric bi-directional effective connectivity network
% - save matrix in derivatives

%% set paths
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; cat scripts/STReEF01* functions/detect_n1peak_ECoG_ccep.m functions/detect_n1peak_sEEG_ccep.m functions/rerefCCEPdata.m functions/visualRating_ccep.m functions/preprocess_ECoG.m scripts/STReEF05_Figure2.m scripts/STReEF05_Figure4.m scripts/STReEF06_FigureS3.m
```

```
<persisted-output>
Output too large (52KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a4a1fee1-dfbe-4e24-9431-0acf6558ff5a/tool-results/bfqlhjzvk.txt

Preview (first 2KB):
% STReEF01_preprocessCCEP
% This matlab code is developed for the manuscript 'Structural and
% Effective brain connectivity in focal epilepsy' by Jelsma et al. 

% author: Dorien van Blooijs & Susanne Jelsma
% date: October 2021

% This script:
% - set correct paths
% - define subjects to include
% - load ECoG data
% - split into stimulation trials, 
% - re-reference the data,
% - detect CCEPs
% - visually check the detected CCEPs
% - save pre-processed data in derivatives for further analyses
[... 59 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/word/media/image5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
tail -c +62400 paper/*.txt | head -c 7000; cd $TMPDIR/code/matlab; sed -n '50,400p' scripts/STReEF02*; cat scripts/STReEF03*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; cat functions/visual_topology.m scripts/STReEF05_Figure3.m; sed -n '25,200p' scripts/STReEF06_FigureS5.m; sed -n '30,200p' scripts/STReEF05_Figure4.m
```

```
function T = visual_topology(vector_v1, vector_v2, soz, count)
% INPUT:
% vector_v1 = topology vector modality 1
% vector_v2 = topology vector modality 2
% soz = topology vector soz channels
% count = location in the figure/subject

% OUTPUT:
% T: figure with 1 subplots per patient
% black dots: the value of the topology measure outside the soz
% red dots: the value of the topology measure inside the soz
% orange line: the linear fit trough the data points
% 
% Visualize the correlation between a topology measure from structural and effective networks
marker = '.'; 

set(gcf,'renderer','Painters')
T = figure(1);
T.WindowState = 'maximized';
 
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; sed -n '60,250p' scripts/STReEF01*;  grep -v "^ *%" functions/detect_n1peak_ECoG_ccep.m | head -230
```

```
% bad channel and use that as reference signal to increase the
% signal-to-noise ratio

cfg.reref = 'y';

for nSubj = 1:size(dataBase,2)
    for nRun = 1:size(dataBase(nSubj).metadata,2)
        
        dataBase = rerefCCEPdata(dataBase,nSubj,nRun,cfg);
        
        % take mean of these re-referenced signals
        dataBase(nSubj).metadata(nRun).cc_epoch_sorted_reref_avg = squeeze(mean(dataBase(nSubj).metadata(nRun).cc_epoch_sorted_reref,2,'omitnan')); 
    
        fprintf('...%s %s has been re-referenced... \n',...
            dataBase(nSubj).sub_label,dataBase(nSubj).metadata(nRun).run_label)

    end
end

disp('Data is rereferenced and all trials of one stimulus pair are averaged.')
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; diff functions/detect_n1peak_ECoG_ccep.m functions/detect_n1peak_sEEG_ccep.m; cat functions/rerefCCEPdata.m; grep -v "^ *%" functions/preprocess_ECoG.m; sed -n '25,200p' scripts/STReEF05_Figure5.m; sed -n '25,200p' scripts/STReEF06_FigureS3.m; cat ../README.md
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a4a1fee1-dfbe-4e24-9431-0acf6558ff5a/tool-results/b90mxgfpe.txt

Preview (first 2KB):
1c1
< function [dataBase] = detect_n1peak_ECoG_ccep(dataBase, cfg)
---
> function [dataBase] = detect_n1peak_sEEG_ccep(dataBase, cfg)
12,16c12
< %   pre-stimulation standard deviation of 50 uV. 
< %       * A standard deviation of 50uV, amplitude_thresh of 3.4 are 
< %       recommended for a conservative algorithm
< %       * A standard deviation of 50uV, amplitude_thresh of 2.6 are 
< %       recommended for a more sensitive algorithm.
---
> %   pre-stimulation standard deviation. 
19a16
> %
39,57c36,50
< % Some slight differences:
[... 26 more lines not kept]
```

**Agent**

The paper, supplement, supplementary figures and most of the code are read. A few code details are left to confirm, along with a rerun of the checker that includes the supplement's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/matlab; grep -rniE "prctile|quantile|median\(|tresh|yline|xline|r2|density" --include=*.m --include=*.R .. | grep -v "external" | cut -c1-200; grep -v "^ *%" functions/rerefCCEPdata.m; grep -v "^ *%" functions/preprocess_ECoG.m | head -120; sed -n '1,30p' functions/visualRating_ccep.m; grep -n "checked" functions/visualRating_ccep.m; cat scripts/STReEF05_Figure5.m | tail -60; grep -n "sort\|FDR\|PVAL" scripts/STReEF06_FigureS[124].m; cat functions/visual_topology_predictor.m | grep -n "corr("; cat ../README.md | head -60
```

```
../matlab/functions/visual_networks.m:26:    xline(x+0.5)
../matlab/functions/visual_networks.m:27:    yline(x+0.5)
../matlab/functions/visual_networks.m:51:    xline(x+0.5)
../matlab/functions/visual_networks.m:52:    yline(x+0.5)
../matlab/functions/visual_networks.m:66:    xline(x+0.5)
../matlab/functions/visual_networks.m:67:    yline(x+0.5)
../matlab/functions/plot_ccep.m:9:low_ci = quantile(usedSignal,.16,1); % find "mean - SD"
../matlab/functions/plot_ccep.m:10:high_ci = quantile(usedSignal,.84,1); % find "mean + SD"
../matlab/functions/preprocess_ECoG.m:49:                unequalstim = find(nTrial ~= median(nTrial));
../matlab/functions/preprocess_ECoG.m:52:                    if nTrial(unequalstim(i)) < median(nTrial)
../matlab/functions/preprocess_ECoG.m:59:                            median(nTrial))
../matlab/functions/preprocess_ECoG.m:60:                    elseif nTrial(unequalstim(i)) > median(nTrial)
../matlab/functions/preprocess_ECoG.m:66:                            median(nTrial))
../matlab/functions/preprocess_ECoG.m:82:        max_stim = median(nTrial);
../matlab/functions/preprocess_ECoG.m:137:                        cc_epoch_sorted(nElec,nTrial,nStimp,:) = singleTrial - median(singleTrial(baseline_tt));
../matlab/functions/detect_n1peak_ECoG_ccep.m:96:                signal_median = median(signal(nChan,nStimp,baseline_tt),3,'omitnan');
../matlab/functions/intermodal_similarity.m:54:yline(0)
../matlab/functions/calculate_topology.m:52:        node_proximity(nChan) = median(nonzeros(distances(:,nChan)),'omitnan');
../matlab/functions/rerefCCEPdata.m:51:        CARlowvar = squeeze(median(these_epochs_data(usedCAR,nTrial,:),1,'omitnan'));
../matlab/functions/detect_n1peak_sEEG_ccep.m:98:                    signal_median = median(signal(nChan,nStimp,baseline_tt),3,'omitnan');
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,os,html
s=open(os.environ['TMPDIR']+'/x/word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:p>','\n',s);open(os.environ['TMPDIR']+'/supp.txt','w').write(html.unescape(re.sub(r'<[^>]+>','',s)))
import statistics as st
a=[37/104,4/71,4/61,15/67,11/58,14/44,4/47,9/50,21/68,11/47,4/58]
def q(x,p,m):
    x=sorted(x);n=len(x);h=(n-1)*p if m=='R' else n*p-.5
    i=int(h);return 100*(x[i]+(h-i)*(x[min(i+1,n-1)]-x[i]))
for x in(a,a+[0,0]):
    for m in'RM':print(len(x),m,[round(q(x,p,m),2) for p in(.25,.5,.75)])
E
python tools/claims_check.py claims/jelsma-2025.yaml paper/*.txt $TMPDIR/supp.txt; git status --short; grep -n -A25 '"checks"' schemas/claims.schema.json | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement quotes all pass once the supplement's text is included. I'm making the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/jelsma-2025.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''# - Where the Methods are silent, the code settles these: a floor on the baseline SD (50 uV in ECoG,
#   16 uV in sEEG), a baseline of -2 to -0.1 s, and a visual check in which a rater kept or rejected
#   every detected CCEP (visualRating_ccep.m).''','''# - The code departs from the Methods in two details, so the Methods come first and these are
#   variants: its baseline is -2 to -0.1 s (Methods, the 2 s before stimulation), and its reference
#   (rerefCCEPdata.m) takes every signal with less variance than the common average, filled up to
#   10% of the signals when there are fewer (Methods, the 10% with the lowest variance).
# - Where the Methods are silent, the code settles these: a floor on the baseline SD (50 uV in ECoG,
#   16 uV in sEEG), and a visual check in which a rater kept or rejected every detected CCEP
#   (visualRating_ccep.m).''')
r('''# FDR correction. The Methods name the Benjamini-Hochberg procedure at 0.05 over the 13 patients.
''','''# FDR correction. The Methods name the Benjamini-Hochberg procedure at 0.05. That the 13 patients are
# the family, for each measure apart, is from the code (m = 13 in the figure scripts).
''')
r('''(STReEF04_Rmodel.R), with FDR correction over patients. The paper does not say
    which entries of the symmetric matrices enter the test. The readings are (a) the whole matrix,
    with each pair twice and the diagonal, as the code passes it, and (b) each pair of electrodes
    once. Reproduced when, under both readings, the observed index exceeds the expected one and p <
    0.0001 in all 13 patients.''','''(STReEF04_Rmodel.R), with FDR correction over patients. The Methods do not say
    which entries of the symmetric matrices enter the test. The code settles it and is followed,
    passing the whole matrix, with each pair twice and the diagonal. A test on each pair of
    electrodes once is shown as a variant. Reproduced when the observed index exceeds the expected
    one and p < 0.0001 in all 13 patients.''')
r('''  source: Results, Network topology, paragraph 1; Figure S5
''','''  source: Results, Network topology, paragraph 1; Figure S5; the lack of a consistent correlation at
    patient level is stated in Discussion, paragraph 1
''')
r('''    1, rs = 0.39 for patients 2 and 5, and p = 0.047 with rs = 0.26 for patient 3. The code's rule
''','''    1, rs = 0.39 for patients 2 and 5, and p = 0.047 with rs = 0.26 for patient 3. The fit line is
    drawn for patients 1, 2 and 5 only, so these are read as the three that remain. The code's rule
''')
r('''    degree (regression coefficient -0.13, 95% CI -0.21 to -0.06), so nodes far from the others have
    fewer structural connections.
''','''    degree (regression coefficient -0.13, 95% CI -0.21 to -0.06, p < 0.0001).
''')
r('''  statement: The final model's fixed effects explain little of the variance in the structural
    connectivity degree (marginal R2 0.04), and most of what the model explains comes with the
    differences between patients (conditional R2 0.42).
''','''  statement: The final multilevel model of the structural connectivity degree has a marginal R2 of
    0.04 and a conditional R2 of 0.42.
''')
r('''    with these two at zero, as the code's soz_select has them. The quartile''','''    with these two at zero, as they are in the code when no electrode is marked as SOZ
    (STReEF02). The counts of Table 1 give a median of 19.0% under (a) and 18.0% under (b). The
    quartile''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-29
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, effective networks. The baseline of -2 to -0.1 s was listed as a detail on which the Methods are silent, but they name the 2 s before stimulation. It is now a variant of the code. The code's different choice of reference signals (rerefCCEPdata.m) was missing and was added as a variant.
  - Header, FDR correction. The Methods do not say that the 13 patients are the family of tests. This is now cited to the code.
  - fig4a-ji-above-chance, criterion. It required p < 0.0001 under two readings of which matrix entries are tested, although the code settles this by passing the whole matrix. The code is now followed and the test on each pair once is a variant (protocol, Reader, step 2).
  - figs5-betweenness-correlation, source and criterion. Added Discussion, paragraph 1, where the lack of a consistent correlation is stated, and that Figure S5 draws the fit line for patients 1, 2 and 5 only.
  - fig7b-np-predicts-scd, statement. Removed "so nodes far from the others have fewer structural connections", which the cited passage does not say, and added its p-value.
  - fig7b-model-r2, statement. The paper prints the two R2 values without comment. The interpretation of them was removed.
  - soz-share-of-nodes, criterion. Added the medians that the counts of Table 1 give under each reading (19.0% and 18.0%), and made the wording on patients 9 and 13 match what the code does.
  - Quotes. The five quotes from the supplement are not in the main text file, so the checker reports them as not found when run on that file alone. Run with the text of the supplement's Word file added, it finds all 20.
  - Not settled, main figures. The images of Figures 4, 6 and 7 were not available, so per-patient values and the t-values of the elimination steps could not be checked or recorded.
  - Not settled, fig7b-np-predicts-scd. The printed p < 0.0001 does not follow from t(852) = -3.47, which gives about 0.0005. The paper's value is recorded and does not decide the outcome.
  - Not settled, fig7b-model-r2. Neither the paper nor the code says how the two R2 values were computed, so the outcome rests on the usual definition.
  - Not settled, network-density. The paper does not say whether 0.20 and 0.23 are medians or means. Both readings are kept.
  - Not settled, soz-low-node-proximity and fig4b-ecog-ratio-varies. The paper gives no measure for "often low" or "differed per patient". The criteria are the registry's readings and say so.
  - Not covered. The post-hoc power analysis (more than 150 patients needed to assess the SOZ; Strengths and limitations, paragraph 1) has no claim, as neither the paper nor the code gives its method.
'''
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/jelsma-2025.yaml paper/*.txt $TMPDIR/supp.txt; python tools/claims_check.py claims/jelsma-2025.yaml paper/*.txt; grep -nE "—|–|rather" claims/jelsma-2025.yaml; git diff --stat; grep -n "power\|lrstat" $TMPDIR/code/R/*.R
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt (`ready: true`).** I made seven corrections and added the `checks` entry. No claim ids changed.

**Checker**
- With the main text and the supplement's text: `20 claims, 20 quotes, 7 statistical values, 0 problems`.
- With `paper/10.1016-j.ynirp.2025.100274.txt` alone, as the task's command has it: 5 problems, all `QUOTE NOT FOUND`. Those five quotes come from the supplement, which is only in `paper/` as a Word file. I extracted its text to a temporary folder for the first run, so anyone running the command as written will still see the five.

I also read the supplement's figures and the authors' code, at the commit the file cites.

**Changes, by claim**
- **Header, effective networks:** the baseline of -2 to -0.1 s was listed as something the Methods leave open, but they name the 2 s before stimulation. It is now a variant from the code. The code's different choice of reference signals was missing and is added as a variant.
- **Header, FDR correction:** that the 13 patients form the family of tests is now cited to the code, as the Methods do not say it.
- **`fig4a-ji-above-chance`:** the criterion required two readings of which matrix entries are tested. The code settles this with the whole matrix, so that is now followed, and testing each pair once is a variant.
- **`figs5-betweenness-correlation`:** added the Discussion passage that states the lack of a consistent correlation. Also noted that Figure S5 draws fit lines only for patients 1, 2 and 5.
- **`fig7b-np-predicts-scd`:** removed an interpretation the cited passage does not make, and added the p-value to the statement.
- **`fig7b-model-r2`:** the statement interpreted the two R2 values, which the paper only prints. It now gives the values alone.
- **`soz-share-of-nodes`:** added the medians that Table 1's counts give, 19.0% for eleven patients and 18.0% for all 13. The wording on patients 9 and 13 now matches the code.

**Still open (recorded in the file)**
- The images of Figures 4, 6 and 7 were not supplied, so per-patient values and the elimination t-values could not be checked.
- The printed p < 0.0001 for node proximity does not fit t(852) = -3.47, which gives about 0.0005. It does not decide the outcome.
- The paper does not say how the R2 values were computed, or whether the densities are medians or means.
- The paper gives no measure for "often low" node proximity or for "differed per patient", so those criteria are the registry's own readings.
- The post-hoc power analysis (N > 150) has no claim, because neither the paper nor the code gives its method. The other main findings each have one.

## End of run

25 turns, 2 minutes, $1.32 at API prices, result: success.
