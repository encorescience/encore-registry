# chehade-2026 · claims · run 49021291527

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper/ | grep -i chehade; ls claims | head; wc -l claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
cd  ls -la paper/;
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.05.29.728524.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.64898-2026.05.29.728524.txt').read()
i=t.find('Correlation analysis. Neural synchrony')
print(t[i:i+30000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/bv5sezw8g.txt"
}
```

```
1	Correlation analysis. Neural synchrony between cells was quantified using the Pearson correlation and evaluated separately within two behavioral conditions defined for each recording: the longest continuous period during which the mouse performed reaching tasks and the longest resting period without reaching behavior. The Pearson correlation coefficient was computed from pairs of extracted Ca 2+ traces of the identified CSp or IT neurons. For each pair of cells, the correlation was calculated based on the raw fluorescence traces obtained from the calcium imaging recordings. We examined differences in neural synchrony between MitoPark and control mice while accounting for repeated measurements within animals. To evaluate group differences across the distribution of synchrony measures, we used smooth additive quantile mixed models applied to pooled cell coactivation data across observation time points (weeks) and animals. This modeling framework accounts for the non-independence of repeated measurements of coactivation within the same cells and mice. The model is specified as Q τ ( y ∣ L e n g t h , G r o u p , W e e k ) = β 0 + f ( L e n g t h ) + β 1 G r o u p + β 2 W e e k + β 3 G r o u p × W e e k + b M o u s e + b M o u s e : W e e k + b C e l l 1 : M o u s e : W e e k + b C e l l 2 : M o u s e : W e e k + ϵ . The Q τ ( y ∣ L e n g t h , G r o u p , W e e k ) is the conditional τ -th quantile of the outcome variable. which was the cell coactivation measure, defined as the Pearson correlation between cells. The f ( L e n g t h ) is the smooth function of the length of the time window used to compute the coactivation measure, which adjusts for the effect of time window length. Week and mouse group (Mitopark vs. control) were included as categorical fixed effects, and their interaction was included to allow group differences to vary across weeks. To account for the hierarchical structure of the data, the model incorporated random effects for cells nested within we
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
t=open('paper/10.64898-2026.05.29.728524.txt').read()
i=t.find('Figure 1. Skilled movement deteriorates')
print(t[i:])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat claims/fouke-2025.yaml | head -150; cat papers/datasets/chehade-2026.yaml; ls tools | head -30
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
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -60 claims/tang-2025.yaml; grep -n "add_argument\|def \|required\|kind" tools/claims_check.py | head -40
```

```
# Claims for Tang, Kelley, Kureli et al. (2025), "Capillaries susceptible to frequent stall
# dynamics revealed by comparing OCT and bessel-2PM measurements", J Cereb Blood Flow Metab,
# doi:10.1177/0271678x251353141, tested on DANDI:001537.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12202391, JATS
# flattened): main text, Materials and methods, figure legends. Supplement 2 (equations and
# Tables S1 to S4) is in the same text file. Supplement 1 (Supplementary Figures S1 to S8) has no
# extracted text; its eight pages were read from the PDF (paper/...supp-sj-pdf-1...pdf), and claims
# on those figures quote the main-text sentence that cites them. The main figures have no PDF here;
# what they show is taken from the text and legends only.
#
# Code read: github.com/BUNPC/OCTBesselStalls, commit 17dfa0461761fbbb435702885c007367780399c4,
# the only content being OCT-Bessel-github.zip. It holds MATLAB scripts Figure2.m to Figure7.m and
# FigureSupp.m, README files, and derived data (stall-o-grams and per-dataset statistics); only the
# scripts and READMEs were read, no data file was opened. What the scripts settle, used below:
#   - frame period 7.5 s for OCT (8 frames per min) and 1.75 s for Bessel-2PM (35 frames per min);
#     the Methods give ~0.125 Hz and ~0.57 Hz, the Results 1.8 s for Bessel.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for r in 18295485 20213678; do curl -sL "https://zenodo.org/api/records/$r" -o rec$r.json; python3 -c "
import json;d=json.load(open('rec$r.json'));print(d.get('id'),d.get('doi'),d['metadata'].get('title'),d['metadata'].get('version'),d['metadata'].get('publication_date'));print(d.get('links',{}).get('latest'))
for f in d.get('files',[]): print(f['key'],f['size'])
"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/z && cd $TMPDIR/z; for f in "MATLAB codes.zip" "R codes.zip" "Readme.docx" "Source data of main figures.xlsx" "Source data of supplementary figures.xlsx" "Mouse information.xlsx"; do curl -sL -o "$f" "https://zenodo.org/records/20213678/files/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$f")?download=1"; done; ls -la; unzip -o -q "MATLAB codes.zip" -d matlab; unzip -o -q "R codes.zip" -d R; find matlab R -type f
```

Result: the fetched text is not kept.

**Agent**

The paper text, Methods and supplement legends are all present; the code is on Zenodo record 20213678 (the version the Key Resource Table cites). Reading the code now.

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E'
import zipfile,re
d=zipfile.ZipFile('Readme.docx').read('word/document.xml').decode()
print(re.sub(r'<w:p[ >].*?</w:p>',lambda m:re.sub('<[^>]+>','',m.group(0))+'\n',d,flags=re.S)[:8000])
E
cat "matlab/MATLAB codes/rusboost.m"
```

```
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:cx="http://schemas.microsoft.com/office/drawing/2014/chartex" xmlns:cx1="http://schemas.microsoft.com/office/drawing/2015/9/8/chartex" xmlns:cx2="http://schemas.microsoft.com/office/drawing/2015/10/21/chartex" xmlns:cx3="http://schemas.microsoft.com/office/drawing/2016/5/9/chartex" xmlns:cx4="http://schemas.microsoft.com/office/drawing/2016/5/10/chartex" xmlns:cx5="http://schemas.microsoft.com/office/drawing/2016/5/11/chartex" xmlns:cx6="http://schemas.microsoft.com/office/drawing/2016/5/12/chartex" xmlns:cx7="http://schemas.microsoft.com/office/drawing/2016/5/13/chartex" xmlns:cx8="http://schemas.microsoft.com/office/drawing/2016/5/14/chartex" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:aink="http://schemas.microsoft.com/office/drawing/2016/ink" xmlns:am3d="http://schemas.microsoft.com/office/drawing/2017/model3d" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:oel="http://schemas.microsoft.com/office/2019/extlst" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml" xmlns:w16cex="http://schemas.microsoft.com/office/word/2018/wordml/cex" xmlns:w16cid="http://schemas.microsoft.com/office/word/2016/wordml/cid" xmlns:w16="http://schemas.microsoft.com/office/word/2018/wordml" xmlns:w16du="http://schemas.microsoft.com/office/word/2023/wordml/w
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; for f in matlab/MATLAB\ codes/*.mlx; do echo "=== $f"; python3 - "$f" <<'E'
import zipfile,re,sys,html
z=zipfile.ZipFile(sys.argv[1])
d=z.read('matlab/document.xml').decode()
out=[]
for p in re.findall(r'<w:p[ >].*?</w:p>',d,flags=re.S):
    out.append(html.unescape(re.sub('<[^>]+>','',p)))
print('\n'.join(out))
E
done > mlx.txt; wc -l mlx.txt
```

```
426 mlx.txt
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/mlx.txt"
}
```

```
1	=== matlab/MATLAB codes/binomial_logistic_regression.mlx
2	We wanted to see which groups of neurons were most involved in predicting different types of reaches and when. To do this, we first looked at the activity of all recorded neurons around each reach (from 1 second before to 1 second after). Only isolated reaches (used for peri-event analysis and spectral clustering analyis) were included. We also extracted random segments of the same size with no reaches. We normalized the activity (zscoring) to make it comparable across cells and then simplified the data using principal component analysis (PCA) to reduce noise. A binomial logistic regression (fitglm) was trained to predict the reach based on this dimensionally reduced neural activity. Overall accuracy (reach prediction) and class accuracy (reach vs no reach) was computed for each animal and then per age. 
3	To understand which neurons contributed the most, we projected the regression’s weights back onto the original neurons and grouped them by functional clusters (obtained from spectral clustering pipeline). Averaging across cells and animals, we created time-resolved profiles showing when each cluster was most predictive. These results were visualized as color-coded time courses and heatmaps, with shaded regions showing variability across animals.
4	 matrix time × cells
5	    % reachTimes  -> timestamps in seconds
6	    % reachLabels -> categorical labels (reach, no reach)
7	    % cells -> vector of cellIDs
8	    % clusters -> vector of cluster attribution corresponding to cells
9	
10	    
11	    %% STEP 1 — SEGMENT REACH-LOCKED NEURAL ACTIVITY
12	    % NaN-safe z-score
13	    mu_pca = mean(neuralData,1,'omitnan');
14	    sigma = std(neuralData,0,1,'omitnan');
15	    sigma(sigma==0) = 1;
16	    neuralData = (neuralData - mu_pca) ./ sigma;
17	    neuralData(isnan(neuralData)) = 0;
18	
19	    [nt,nCells] = size(neuralData);
20	
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; for f in matlab/MATLAB\ codes/*.mlx; do echo "=== $f"; python3 - "$f" <<'E'
import zipfile,re,sys,html
d=zipfile.ZipFile(sys.argv[1]).read('matlab/document.xml').decode()
# walk paragraphs, keep CDATA raw and plain text
for p in re.findall(r'<w:p[ >].*?</w:p>',d,flags=re.S):
    parts=re.findall(r'<!\[CDATA\[(.*?)\]\]>|<w:t[^>]*>([^<]*)</w:t>',p,flags=re.S)
    print(''.join(a or html.unescape(b) for a,b in parts))
E
done > mlx2.txt; wc -l mlx2.txt
```

```
1193 mlx2.txt
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; grep -n "^===" mlx2.txt; sed -n 1,80p mlx2.txt
```

```
1:=== matlab/MATLAB codes/binomial_logistic_regression.mlx
403:=== matlab/MATLAB codes/cohen_kappa_within_group.mlx
538:=== matlab/MATLAB codes/spectral_clustering_allages.mlx
=== matlab/MATLAB codes/binomial_logistic_regression.mlx
We wanted to see which groups of neurons were most involved in predicting different types of reaches and when. To do this, we first looked at the activity of all recorded neurons around each reach (from 1 second before to 1 second after). Only isolated reaches (used for peri-event analysis and spectral clustering analyis) were included. We also extracted random segments of the same size with no reaches. We normalized the activity (zscoring) to make it comparable across cells and then simplified the data using principal component analysis (PCA) to reduce noise. A binomial logistic regression (fitglm) was trained to predict the reach based on this dimensionally reduced neural activity. Overall accuracy (reach prediction) and class accuracy (reach vs no reach) was computed for each animal and then per age. 
To understand which neurons contributed the most, we projected the regression’s weights back onto the original neurons and grouped them by functional clusters (obtained from spectral clustering pipeline). Averaging across cells and animals, we created time-resolved profiles showing when each cluster was most predictive. These results were visualized as color-coded time courses and heatmaps, with shaded regions showing variability across animals.

%  REACH DECODING PER ANIMAL (WITH CLUSTER TEMPORAL WEIGHTS)
%  Handles missing clusters or reach categories

age = "14w" %14w or 16w or 18w or 20w
group = "control" %control or mitopark

rng(17)



% USER PARAMETERS
fs = 20;                      % Sampling rate (Hz)
win = [-1 1];                 % Time window around reach [s]
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; sed -n 280,1193p mlx2.txt
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/bmc865878.txt

Preview (first 2KB):
    % X_noReach  = X(y==0,:);
    % nReach     = size(X_reach,1);
    % nNoReach   = size(X_noReach,1);
    % 
    % X_reach    = reshape(X_reach', segLength, nCells, nReach);
    % X_noReach  = reshape(X_noReach', segLength, nCells, nNoReach);
    % 
    % clusterMeanReach   = zeros(segLength,nClustersPresent);
    % clusterMeanNoReach = zeros(segLength,nClustersPresent);
    % 
    % for ci = 1:nClustersPresent
    %     idx = clusters==clustersPresent(ci);
    %     clusterMeanReach(:,ci)   = mean(mean(X_reach(:,idx,:),2),3);
    %     clusterMeanNoReach(:,ci) = mean(mean(X_noReach(:,idx,:),2),3);
    % end
    % 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; sed -n 320,700p mlx2.txt | grep -v "^\s*%\s" | grep -v "^\s*$"
```

```
accuraciestable = addvars(accuraciestable, Kstore', 'NewVariableNames', "n PCs to reach 85% variance");
writetable(accuraciestable, fsave+age+"_"+group+"-accuracies nPCs averaged.csv");
confGroup = mean(allConf, 3);   % size: nClasses x nClasses
%writematrix(confGroup, fsave+age+"_"+group+"-confusion matrix.csv");
confSEM = std(allConf, 0, 3) / sqrt(nAnimals);
%writematrix(confGroup, fsave+age+"_"+group+"-confusion matrix SEM.csv");
allWeightsNorm = zeros(size(allWeights));
stabilityPerCluster = zeros(nAnimals,7);
for a = 1:nAnimals
    for c = 1:nClusters
        maxVal = max(allWeights(:,c,a));
        if maxVal == 0
            allWeightsNorm(:,c,a) = allWeights(:,c,a);
        else
            allWeightsNorm(:,c,a) = allWeights(:,c,a) / maxVal;
        end
    end    
    stabilityPerCluster(a,:) = mean(allWeightsSD(:,:,a), 1);
    %writematrix(allWeightsNorm(:,:,a), fsave+age+"_"+mouse(a)+"-normalized averaged weights per cluster.csv");
    %writematrix(allWeightsSD(:,:,a), fsave+age+"_"+mouse(a)+"-variability of weights per cluster x time.csv");
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; sed -n 700,1193p mlx2.txt | grep -v "^\s*%" | grep -v "^\s*$" | grep -iv "xlabel\|ylabel\|title(\|set(gcf\|print(gcf\|figure\|plot(\|legend\|colorbar\|box off\|hold on\|subplot\|xlim\|ylim\|colormap\|xline\|fill(\|set(gca"
```

```
8. Visualize PCA and cluster results
(A) PCA scatter plot colored by cluster
scatter3(reducedData(:,1), reducedData(:,2), reducedData(:,3),...
    60, finalLabels, 'filled');
zlabel('PC3');
grid on;
pairs = nchoosek(unique(finalLabels), 2);
clusterIDs = unique(finalLabels);              % list of all clusters
colors = lines(numel(clusterIDs));            % assign a unique color to each cluster
for p = 1:size(pairs,1)
    idx = finalLabels == pairs(p,1) | finalLabels == pairs(p,2);
    dataPair = reducedData(idx,:);
    labelsPair = finalLabels(idx);
    for c = 1:2
        clusterID = pairs(p,c);
        clusterIdx = labelsPair == clusterID;
        scatter(dataPair(clusterIdx,1), dataPair(clusterIdx,2), 36, ...
                'Marker', '.');
    end
    hold off
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; wc -l *; cat linear_mixed_models.qmd
```

```
<persisted-output>
Output too large (61.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/b16em29ch.txt

Preview (first 2KB):
  644 01_Compute_Correlations.R
  293 Figure7_CoefficientCurvesAnalysis.R
 2345 linear_mixed_models.qmd
 3282 total
---
title: "Mitopark and Parkinsonism Progression"
author: "Ben Risk"
date: today

format:
  html:
    toc: true
    toc-depth: 2
    code-fold: false
    number-sections: true
    embed-resources: true
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; grep -n "^#\|lmer(\|glmer\|mad\|outlier\|log(\|emmeans(\|contrast(\|p.adjust\|adjust\|chisq\|kenward\|lmer.df\|filter(" linear_mixed_models.qmd | head -250
```

```
25:# Figure 1
27:## Setup
45:## Helper Functions
55:    dplyr::filter(!if_all(everything(), is.na)) %>%
69:## Figure 1B
71:### Data Import and Reshaping
98:### Linear Mixed Model
103:model.1b <- lmer(
117:  emmeans(
120:    lmer.df = "kenward-roger"
124:p.adjust(e.1b$contrasts$p.value, method = 'fdr')
127:### Sensitivity Analysis
139:## Figure 1C
141:### Data Import and Reshaping
168:### Linear Mixed Model
171:model.1c <- lmer(
181:  emmeans(
184:    lmer.df = "kenward-roger"
188:p.adjust(e.1c$contrasts$p.value, method = 'fdr')
191:### Sensitivity Analysis
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; sed -n 98,135p linear_mixed_models.qmd; sed -n 236,260p linear_mixed_models.qmd; sed -n 383,410p linear_mixed_models.qmd; sed -n 479,626p linear_mixed_models.qmd
```

````
### Linear Mixed Model

For comparisons of mitopark versus control across weeks, we used linear mixed models with main effects of group, age (a factor with four levels), and the group-by-age interaction, with a random intercept for mouse ID. We used Kenward–Roger degrees of freedom. Pairwise comparisons were Bonferroni corrected.

```{r}
model.1b <- lmer(
  n_reaches ~ group * age + (1 | `mouse ID`),
  data = oneb_long
)

summary(model.1b)
plot(model.1b)
anova(model.1b, ddf = "Kenward-Roger")
```

The last line of anova() gives the significance of the interaction betwee group and age.

```{r}
(e.1b <- summary(
  emmeans(
[... 219 more lines not kept]
````

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; sed -n 730,830p linear_mixed_models.qmd; sed -n 1120,1180p linear_mixed_models.qmd
```

````
## Figure 4D

To compare the proportion of up-modulated, down-modulated, and non-modulated cells between mitopark and control mice for different ages, we fit beta binomial mixed models with a logit link function using the R package glmmTMB. We counted the number of cells in each category for each mouse in each week. Then we fit separate models for each modulation type, with success defined by the number of the focal modulation type and failure by the number of other cells. We fit the beta binomial model with age, group, and the interaction between age and group, and a random intercept for mouse. The mouse random intercept accounts for correlation among repeated observations from the same mouse across ages, while the beta-binomial dispersion parameter accounts for additional within-session correlation among cells from the same mouse-age session.

### Data Import

```{r}
cells = read.csv('all ages-all cells clustering result.csv',stringsAsFactors = TRUE)

mouse_age <- cells %>%
  group_by(Mouse, Genotype, Age) %>%
  summarize(
    n_down  = sum(Modulation == "downmodulated"),
    n_up    = sum(Modulation == "upmodulated"),
    n_non   = sum(Modulation == "nonmodulated"),
    n_total = n(),
    .groups = "drop"
  )
```

[... 144 more lines not kept]
````

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; sed -n 1608,1640p linear_mixed_models.qmd; sed -n 1696,1870p linear_mixed_models.qmd | grep -v "^\s*$"; sed -n 1968,2075p linear_mixed_models.qmd
```

````
## Figures 6F-6I

### Data Processing

```{r}
mouse_age_cluster <- cells %>%
  group_by(Mouse, Genotype, Age) %>%
  summarize(
    n_cluster1 = sum(Cluster == 1),
    n_cluster2 = sum(Cluster == 2),
    n_cluster3 = sum(Cluster == 3),
    n_cluster4 = sum(Cluster == 4),
    n_cluster5 = sum(Cluster == 5),
    n_cluster6 = sum(Cluster == 6),
    n_cluster7 = sum(Cluster == 7),
    n_total = n(),
    .groups = "drop"
  )

all(
[... 262 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 -c "import openpyxl" && python3 - <<'E' > srcstats.txt
import openpyxl
for fn in ['Source data of main figures.xlsx','Source data of supplementary figures.xlsx','Mouse information.xlsx']:
    wb=openpyxl.load_workbook(fn,read_only=True,data_only=True)
    for ws in wb.worksheets:
        print('#####',fn,ws.title)
        for row in ws.iter_rows(values_only=True):
            vals=[v for v in row if v is not None]
            if not vals: continue
            # print rows having any string
            if any(isinstance(v,str) for v in vals):
                print(' | '.join(str(v) for v in vals)[:400])
E
wc -l srcstats.txt; grep -c "#####" srcstats.txt
```

```
Exit code 2
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import openpyxl
ModuleNotFoundError: No module named 'openpyxl'
wc: srcstats.txt: No such file or directory
grep: srcstats.txt: No such file or directory
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E' > srcstats.txt
import zipfile,re,html
def cells(fn):
    z=zipfile.ZipFile(fn)
    ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        d=z.read('xl/sharedStrings.xml').decode()
        for si in re.findall(r'<si>(.*?)</si>',d,flags=re.S):
            ss.append(html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',si,flags=re.S))))
    wb=z.read('xl/workbook.xml').decode()
    names=re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"',wb)
    rels=z.read('xl/_rels/workbook.xml.rels').decode()
    rmap=dict((b,a) for a,b in re.findall(r'Target="([^"]+)"[^>]*Id="([^"]+)"',rels))
    rmap.update(dict(re.findall(r'Id="([^"]+)"[^>]*Target="([^"]+)"',rels)))
    for name,rid in names:
        t=rmap[rid]; t=t.lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
        d=z.read(t).decode()
        print('#####',fn,html.unescape(name))
        for row in re.findall(r'<row [^>]*>(.*?)</row>',d,flags=re.S):
            out=[];hasstr=False
            for c in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)',row,flags=re.S):
                ref,attr,inner=c.groups()
                if not inner: continue
                v=re.search(r'<v>(.*?)</v>',inner,flags=re.S)
                if 't="s"' in attr and v: out.append(ref+':'+ss[int(v.group(1))]);hasstr=True
                elif 't="inlineStr"' in attr: out.append(ref+':'+html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',inner))));hasstr=True
                elif 't="str"' in attr and v: out.append(ref+':'+html.unescape(v.group(1)));hasstr=True
                elif v: out.append(ref+':'+v.group(1))
            if hasstr: print(' | '.join(out)[:600])
for fn in ['Source data of main figures.xlsx','Source data of supplementary figures.xlsx','Mouse information.xlsx']:
    cells(fn)
E
wc -l srcstats.txt; grep "#####" srcstats.txt | head -80
```

```
14790 srcstats.txt
##### Source data of main figures.xlsx Fig1.B
##### Source data of main figures.xlsx Fig1.C
##### Source data of main figures.xlsx Fig2.D
##### Source data of main figures.xlsx Fig2.E
##### Source data of main figures.xlsx Fig2.F
##### Source data of main figures.xlsx Fig2.G
##### Source data of main figures.xlsx Fig2.H
##### Source data of main figures.xlsx Fig2.I
##### Source data of main figures.xlsx Fig2.J
##### Source data of main figures.xlsx Fig2.K
##### Source data of main figures.xlsx Fig2.L
##### Source data of main figures.xlsx Fig2.M
##### Source data of main figures.xlsx Fig2.N
##### Source data of main figures.xlsx Fig2.O
##### Source data of main figures.xlsx Fig3.C
##### Source data of main figures.xlsx Fig3.D
##### Source data of main figures.xlsx Fig3.G
##### Source data of main figures.xlsx Fig3.H
##### Source data of main figures.xlsx Fig4.A
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E'
import re
cur=None;cnt={}
for line in open('srcstats.txt'):
    if line.startswith('#####'): cur=line.strip(); print(cur); cnt[cur]=0; continue
    if re.search(r'(?i)p[ -]?val|p =|p<|p =|stat|mean|SEM|test|model|contrast|estimate|interaction|group|ratio|n =|N mice|cells|week|kappa|chi|df|adjust|BH|FDR|significan|t\.ratio|z\.ratio|Kenward',line):
        cnt[cur]+=1
        if cnt[cur]<=40: print('  ',line.rstrip()[:400])
E
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/bgqp9ro8f.txt

Preview (first 2KB):
##### Source data of main figures.xlsx Fig1.B
   C1:total number of reaches | J1:total number of reaches | O1:Linear mixed model
   C2:14 weeks | D2:16 weeks | E2:18 weeks | F2:20 weeks | J2:14 weeks | K2:16 weeks | L2:18 weeks | M2:20 weeks | O2:group x age p value | Q2:2E-3
   B3:mean | C3:109.818181818182 | D3:137.5 | E3:181.78571428571399 | F3:239.28571428571399 | I3:mean | J3:132 | K3:89.25 | L3:32.615384615384599 | M3:77.8333333333333 | O3:Benjamini-Hochberg corrected
   B4:sem | C4:19.913822600859699 | D4:19.796977791327901 | E4:21.507519403567201 | F4:38.2911673990873 | I4:sem | J4:37.333047160075402 | K4:31.311999103838598 | L4:11.7153955586931 | M4:41.845283817627298 | O4:  Control vs MitoPark | Q4:p-value
   B5:N | C5:11 | D5:14 | E5:14 | F5:14 | I5:N | J5:13 | K5:12 | L5:13 | M5:12 | O5:14 weeks | P5:ns | Q5:0.56999999999999995
   A6:mouse ID | B6:group | C6:14 weeks | D6:16 weeks | E6:18 weeks | F6:20 weeks | H6:mouse ID | I6:group | J6:14 weeks | K6:16 weeks | L6:18 weeks | M6:20 weeks | O6:16 weeks | P6:ns | Q6:0.33
   A7:ncb1828 | B7:control | C7:missing | D7:194 | E7:120 | F7:102 | H7:ncb1940 | I7:MitoPark | J7:91 | K7:18 | L7:63 | M7:100 | O7:18 weeks | P7:** | Q7:1E-3
   A8:ncb1830 | B8:control | C8:missing | D8:200 | E8:164 | F8:36 | H8:ncb2064 | I8:MitoPark | J8:47 | K8:55 | L8:12 | M8:41 | O8:20 weeks | P8:*** | Q8:8.0000000000000004E-4
##### Source data of main figures.xlsx Fig1.C
   C1:success rate (%) | J1:success rate (%) | O1:Linear mixed model
   C2:14 weeks | D2:16 weeks | E2:18 weeks | F2:20 weeks | J2:14 weeks | K2:16 weeks | L2:18 weeks | M2:20 weeks | O2:group x age p value | Q2:0.01
   B3:mean | C3:16.392727272727299 | D3:18.178571428571399 | E3:21.115314285714302 | F3:21.382142857142899 | I3:mean | J3:
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/bgqp9ro8f.txt"
}
```

```
1	##### Source data of main figures.xlsx Fig1.B
2	   C1:total number of reaches | J1:total number of reaches | O1:Linear mixed model
3	   C2:14 weeks | D2:16 weeks | E2:18 weeks | F2:20 weeks | J2:14 weeks | K2:16 weeks | L2:18 weeks | M2:20 weeks | O2:group x age p value | Q2:2E-3
4	   B3:mean | C3:109.818181818182 | D3:137.5 | E3:181.78571428571399 | F3:239.28571428571399 | I3:mean | J3:132 | K3:89.25 | L3:32.615384615384599 | M3:77.8333333333333 | O3:Benjamini-Hochberg corrected
5	   B4:sem | C4:19.913822600859699 | D4:19.796977791327901 | E4:21.507519403567201 | F4:38.2911673990873 | I4:sem | J4:37.333047160075402 | K4:31.311999103838598 | L4:11.7153955586931 | M4:41.845283817627298 | O4:  Control vs MitoPark | Q4:p-value
6	   B5:N | C5:11 | D5:14 | E5:14 | F5:14 | I5:N | J5:13 | K5:12 | L5:13 | M5:12 | O5:14 weeks | P5:ns | Q5:0.56999999999999995
7	   A6:mouse ID | B6:group | C6:14 weeks | D6:16 weeks | E6:18 weeks | F6:20 weeks | H6:mouse ID | I6:group | J6:14 weeks | K6:16 weeks | L6:18 weeks | M6:20 weeks | O6:16 weeks | P6:ns | Q6:0.33
8	   A7:ncb1828 | B7:control | C7:missing | D7:194 | E7:120 | F7:102 | H7:ncb1940 | I7:MitoPark | J7:91 | K7:18 | L7:63 | M7:100 | O7:18 weeks | P7:** | Q7:1E-3
9	   A8:ncb1830 | B8:control | C8:missing | D8:200 | E8:164 | F8:36 | H8:ncb2064 | I8:MitoPark | J8:47 | K8:55 | L8:12 | M8:41 | O8:20 weeks | P8:*** | Q8:8.0000000000000004E-4
10	##### Source data of main figures.xlsx Fig1.C
11	   C1:success rate (%) | J1:success rate (%) | O1:Linear mixed model
12	   C2:14 weeks | D2:16 weeks | E2:18 weeks | F2:20 weeks | J2:14 weeks | K2:16 weeks | L2:18 weeks | M2:20 weeks | O2:group x age p value | Q2:0.01
13	   B3:mean | C3:16.392727272727299 | D3:18.178571428571399 | E3:21.115314285714302 | F3:21.382142857142899 | I3:mean | J3:13.5846153846154 | K3:4.4016666666666699 | L3:2.1725460833333301 | M3:9.0655555555555605 | O3:Benjamini-Hochberg corrected
14	   B4:sem | C4:3.1912690809625301 | D4:2.72061560929941 | E4:2.163240447214440
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; awk '/##### Source data of main figures.xlsx Fig7.B/{f=1;next} /#####/{f=0} f' srcstats.txt | head -40
```

```
C1:percentage of PCs needed to explain 85% of variance | J1:percentage of PCs needed to explain 85% of variance
C2:14 weeks | D2:16 weeks | E2:18 weeks | F2:20 weeks | J2:14 weeks | K2:16 weeks | L2:18 weeks | M2:20 weeks | O2:Linear mixed model
B3:mean | C3:55.89 | D3:55.43 | E3:69.12 | F3:72.05 | I3:mean | J3:29.46 | K3:32.26 | L3:22.13 | M3:35.770000000000003 | O3:group x age p value | Q3:0.47
B4:sem | C4:7.06 | D4:5.17 | E4:3.92 | F4:9.0399999999999991 | I4:sem | J4:6.31 | K4:5.2 | L4:5.8 | M4:9.57 | O4:Benjamini-Hochberg corrected
B5:N | C5:10 | D5:12 | E5:13 | F5:12 | I5:N | J5:10 | K5:11 | L5:8 | M5:7 | O5:control vs MitoPark | Q5:p-value
A6:mouseID | B6:group | C6:14 weeks | D6:16 weeks | E6:18 weeks | F6:20 weeks | H6:mouseID | I6:group | J6:14 weeks | K6:16 weeks | L6:18 weeks | M6:20 weeks | O6:14 weeks | P6:* | Q6:0.04
A7:ncb1828 | B7:control | D7:32.621359223300999 | E7:35.4368932038835 | F7:43.3734939759036 | H7:ncb1940 | I7:MitoPark | J7:47.647058823529399 | K7:53.636363636363598 | L7:47.297297297297298 | M7:47.843137254901997 | O7:16 weeks | P7:** | Q7:2E-3
A8:ncb1830 | B8:control | D8:30.1010101010101 | E8:36.144578313253 | F8:49.6 | H8:ncb2064 | I8:MitoPark | J8:43.8888888888889 | K8:48.235294117647101 | M8:46.6666666666667 | O8:18 weeks | P8:*** | Q8:4.0000000000000002E-4
A9:ncb2061 | B9:control | C9:34.671532846715301 | D9:35.196078431372499 | E9:38.6666666666667 | F9:36.6666666666667 | H9:ncb2066 | I9:MitoPark | K9:50.909090909090899 | O9:20 weeks | P9:* | Q9:0.01
A10:ncb2065 | B10:control | C10:22.7777777777778 | D10:26.6666666666667 | E10:25.754716981132098 | F10:33.433734939758999 | H10:ncb2067 | I10:MitoPark | J10:30.487804878048799 | K10:35.760869565217398 | L10:45.454545454545503
A11:ncb2647 | B11:control | C11:30.157480314960601 | H11:ncb2696 | I11:MitoPark | J11:42.448979591836697 | K11:40 | L11:42.6086956521739
A12:ncb2691 | B12:control | C12:37.634408602150501 | D12:51.315789473684198 | E12:45.647058823529399 | F12:41.830985915493002 |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f02a8f6-ecc8-4ec8-9a74-114a15eb0ed4/tool-results/bgqp9ro8f.txt",
 "offset": 221
}
```

```
221	   A7:ncb1828 | B7:control | D7:32.621359223300999 | E7:35.4368932038835 | F7:43.3734939759036 | H7:ncb1940 | I7:MitoPark | J7:47.647058823529399 | K7:53.636363636363598 | L7:47.297297297297298 | M7:47.843137254901997 | O7:16 weeks | P7:** | Q7:2E-3
222	   A8:ncb1830 | B8:control | D8:30.1010101010101 | E8:36.144578313253 | F8:49.6 | H8:ncb2064 | I8:MitoPark | J8:43.8888888888889 | K8:48.235294117647101 | M8:46.6666666666667 | O8:18 weeks | P8:*** | Q8:4.0000000000000002E-4
223	   A9:ncb2061 | B9:control | C9:34.671532846715301 | D9:35.196078431372499 | E9:38.6666666666667 | F9:36.6666666666667 | H9:ncb2066 | I9:MitoPark | K9:50.909090909090899 | O9:20 weeks | P9:* | Q9:0.01
224	##### Source data of main figures.xlsx Fig7.C
225	   A1:Time | B1:group | C1:Age | D1:Cluster | E1:fit | F1:se | G1:lower | H1:upper | I1:p value (group)
226	##### Source data of supplementary figures.xlsx Supp Fig 1.B
227	   A1:mouseID | B1:group | C1:AP start | D1:AP middle | E1:AP end
228	##### Source data of supplementary figures.xlsx Supp Fig 1.C
229	   A1:mouseID | B1:group | C1:ML
230	##### Source data of supplementary figures.xlsx Supp Fig 1.D
231	   A1:mouseID | B1:group | C1:DV
232	##### Source data of supplementary figures.xlsx Supp Fig 1.F
233	   C1:TH Ratio Str/Cx | G1:TH Ratio Str/Cx
234	   B2:mean | C2:6.14 | F2:mean | G2:1.17
235	   B3:sem | C3:3.12 | F3:sem | G3:0.13 | I3:Mann-Whutney U
236	   A5:mouseID | B5:Group | C5:TH Ratio Str/Cx | E5:mouseID | F5:Group | G5:TH Ratio Str/Cx
237	##### Source data of supplementary figures.xlsx Supp Fig2.B
238	   A1:Linear mixed model | E1:14 weeks | K1:16 weeks | Q1:18 weeks | W1:20 weeks
239	   A2:group x age p value | C2:ns | E2:control | H2:MitoPark | K2:control | N2:MitoPark | Q2:control | T2:MitoPark | W2:control | Z2:MitoPark
240	   E3:mean | G3:253.1 | H3:mean | J3:272.10000000000002 | K3:mean | M3:255.5 | N3:mean | P3:276.10000000000002 | Q3:mean | S3:280.60000000000002 | T3:mean | V3:267.10000000000002 | W3:mean | Y3:247.9 |
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E'
import zipfile,re,html
z=zipfile.ZipFile('Source data of main figures.xlsx')
d=z.read('xl/sharedStrings.xml').decode()
ss=[html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',si,flags=re.S))) for si in re.findall(r'<si>(.*?)</si>',d,flags=re.S)]
wb=z.read('xl/workbook.xml').decode()
names=re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"',wb)
rels=z.read('xl/_rels/workbook.xml.rels').decode()
rmap={}
for m in re.finditer(r'<Relationship [^>]*>',rels):
    t=m.group(0); rmap[re.search(r'Id="([^"]+)"',t).group(1)]=re.search(r'Target="([^"]+)"',t).group(1)
for name,rid in names:
    if name not in ('Fig4.D','Fig4.L','Fig5.C','Fig5.D','Fig6.F','Fig6.G','Fig6.H','Fig6.I'): continue
    t=rmap[rid].lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
    d=z.read(t).decode()
    print('#####',name)
    for i,row in enumerate(re.findall(r'<row [^>]*>(.*?)</row>',d,flags=re.S)):
        if i>40: break
        out=[]
        for c in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)',row,flags=re.S):
            ref,attr,inner=c.groups()
            if not inner: continue
            v=re.search(r'<v>(.*?)</v>',inner,flags=re.S)
            if not v: continue
            val=ss[int(v.group(1))] if 't="s"' in attr else v.group(1)
            out.append(ref+':'+val[:12])
        if out: print(' | '.join(out)[:300])
E
```

```
##### Fig4.D
B1:cell reparti
B2:14 weeks | D2:16 weeks | F2:18 weeks | H2:20 weeks
B3:control | C3:MitoPark | D3:control | E3:MitoPark | F3:control | G3:MitoPark | H3:control | I3:MitoPark
A4:upmodulated | B4:194 | C4:122 | D4:206 | E4:152 | F4:297 | G4:118 | H4:303 | I4:123
A5:downmodulate | B5:289 | C5:122 | D5:291 | E5:162 | F5:469 | G5:119 | H5:369 | I5:125
A6:nonmodulated | B6:742 | C6:835 | D6:897 | E6:1151 | F6:959 | G6:1734 | H6:966 | I6:1099
B8:cell reparti
B9:14 weeks | D9:16 weeks | F9:18 weeks | H9:20 weeks
B10:control | C10:MitoPark | D10:control | E10:MitoPark | F10:control | G10:MitoPark | H10:control | I10:MitoPark
A11:upmodulated | B11:15.836734693 | C11:11.306765523 | D11:14.777618364 | E11:10.375426621 | F11:17.217391304 | G11:5.9868087265 | H11:18.498168498 | I11:9.1314031180
A12:downmodulate | B12:23.591836734 | C12:11.306765523 | D12:20.875179340 | E12:11.058020477 | F12:27.188405797 | G12:6.0375443937 | H12:22.527472527 | I12:9.2798812175
A13:nonmodulated | B13:60.571428571 | C13:77.386468952 | D13:64.347202295 | E13:78.566552901 | F13:55.594202898 | G13:87.975646879 | H13:58.974358974 | I13:81.588715664
B15:statistics
B16:14 weeks | D16:16 weeks | F16:18 weeks | H16:20 weeks
A17:  Chi-square | B17:80.82, 2 | D17:74.67, 2 | F17:494.4, 2 | H17:178.5, 2
A18:  P value | B18:<0.0001 | D18:<0.0001 | F18:<0.0001 | H18:<0.0001
A19:  P value su | B19:**** | D19:**** | F19:**** | H19:****
##### Fig4.L
B1:cell reparti
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; grep -n "qgam\|formula\|cor(\|longest\|filter\|window\|Length\|tau\|qu =\|qu=\|s(\|reach\|rest\|bam\|gamm\|corAR1\|AR1\|by =\|by=" 01_Compute_Correlations.R | head -60; echo ----; grep -n "gamm\|bam\|s(\|corAR1\|AR\|rho\|by =\|by=\|method\|REML\|confint\|1.96\|qnorm\|diff\|Week\|Cluster ==" Figure7_CoefficientCurvesAnalysis.R | head -60
```

```
4:rm(list = ls())
17:# corr - reaching - CSp - red
27:    if (file.exists(file_path)) {
35:      if(file.exists(file_duration)){
45:        my_corr <- cor(my_trace,use = "complete.obs")
47:        save_path <- paste0("Processed_Data/corr/reaching/CSp/corr_reaching_CSp_red_",week,"_",mouse,".RData")
52:        cat("The mouse ",mouse," stoped reaching at ",week," week!\n")
60:# corr - reaching - CSp - all
61:rm(list = ls())
71:    if (file.exists(file_path)) {
79:      if(file.exists(file_duration)){
89:        my_corr <- cor(my_trace,use = "complete.obs")
91:        save_path <- paste0("Processed_Data/corr/reaching/CSp/corr_reaching_CSp_all_",week,"_",mouse,".RData")
96:        cat("The mouse ",mouse," stoped reaching at ",week," week!\n")
104:# corr - nonreaching - CSp - red
105:rm(list = ls())
115:    if (file.exists(file_path)) {
121:      file_duration <- here(paste0("MouseData_v5/",week,"o/Chosen longest inactive period/",week,"_",mouse,"-chosen longest inactive period.csv"))
123:      if(file.exists(file_duration)){
133:        my_corr <- cor(my_trace,use = "complete.obs")
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; sed -n 375,644p 01_Compute_Correlations.R | grep -v "^\s*$" | head -150; sed -n 80,125p Figure7_CoefficientCurvesAnalysis.R
```

```
rm(list = ls())
to_long_pairs_upper <- function(a) {
  rn <- rownames(a)
  idx <- which(upper.tri(a), arr.ind = TRUE)  # i < j
  data.frame(
    cell_1 = rn[idx[, 1]],
    cell_2 = rn[idx[, 2]],
    corr     = a[idx],
    stringsAsFactors = FALSE
  )
}
# corr - reaching - CSp - red
mice_info <- readxl::read_xlsx(here("MouseData_v5/MouseInfo_CSp.xlsx"))
weeks <- c("14w","16w","18w","20w")
df_all <- data.frame()
for (week in weeks) {
  mouseID <- mice_info$MouseID[mice_info[,week]==1]
  cat("At",week,", the available mice are",mouseID,".\n")
  for (mouse in mouseID){
    file_path <- here(paste0("Processed_Data/corr/reaching/CSp/corr_reaching_CSp_red_",week,"_",mouse,".RData"))
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/z/R/R codes"; sed -n 1,79p Figure7_CoefficientCurvesAnalysis.R; sed -n 125,200p Figure7_CoefficientCurvesAnalysis.R
```

```
library(dplyr)
library(tidyr)
library(purrr)
library(ggplot2)
library(nlme)
library(readr)
library(stringr)
library(readxl)
library(mgcv)

#--------------------------------------------------
# Read temporal weights
#--------------------------------------------------

files <- dir(
  "./absolute temporal weights per mouse/",
  pattern = "\\.csv$",
  full.names = TRUE
)

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E'
import zipfile,re,html
z=zipfile.ZipFile('Source data of main figures.xlsx')
d=z.read('xl/sharedStrings.xml').decode()
ss=[html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',si,flags=re.S))) for si in re.findall(r'<si>(.*?)</si>',d,flags=re.S)]
wb=z.read('xl/workbook.xml').decode()
names=re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"',wb)
rels=z.read('xl/_rels/workbook.xml.rels').decode()
rmap={}
for m in re.finditer(r'<Relationship [^>]*>',rels):
    t=m.group(0); rmap[re.search(r'Id="([^"]+)"',t).group(1)]=re.search(r'Target="([^"]+)"',t).group(1)
for name,rid in names:
    if name!='Fig7.C': continue
    t=rmap[rid].lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
    d=z.read(t).decode()
    seen={}
    for row in re.findall(r'<row [^>]*>(.*?)</row>',d,flags=re.S):
        vals={}
        for c in re.finditer(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)',row,flags=re.S):
            col,attr,inner=c.groups()
            if not inner: continue
            v=re.search(r'<v>(.*?)</v>',inner,flags=re.S)
            if not v: continue
            vals[col]=ss[int(v.group(1))] if 't="s"' in attr else v.group(1)
        k=(vals.get('C'),vals.get('D'))
        if k not in seen: seen[k]=vals.get('I')
    for k,v in seen.items(): print(k,v)
E
```

```
('Age', 'Cluster') p value (group)
('14w', 'Cluster 1')  ns
('14w', 'Cluster 2')  ns
('14w', 'Cluster 3')  ns
('14w', 'Cluster 4')  ns
('14w', 'Cluster 5')  ns
('14w', 'Cluster 6')  ns
('14w', 'Cluster 7')  ns
('16w', 'Cluster 1')  ns
('16w', 'Cluster 2')  p=0.0011
('16w', 'Cluster 3')  ns
('16w', 'Cluster 4')  ns
('16w', 'Cluster 5')  ns
('16w', 'Cluster 6')  ns
('16w', 'Cluster 7')  ns
('18w', 'Cluster 1')  ns
('18w', 'Cluster 2')  p=0.0169
('18w', 'Cluster 3')  p=0.0001
('18w', 'Cluster 4')  ns
('18w', 'Cluster 5')  p=0.0177
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/z; python3 - <<'E'
import zipfile,re,html
z=zipfile.ZipFile('Source data of supplementary figures.xlsx')
d=z.read('xl/sharedStrings.xml').decode()
ss=[html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',si,flags=re.S))) for si in re.findall(r'<si>(.*?)</si>',d,flags=re.S)]
wb=z.read('xl/workbook.xml').decode()
names=re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"',wb)
rels=z.read('xl/_rels/workbook.xml.rels').decode()
rmap={}
for m in re.finditer(r'<Relationship [^>]*>',rels):
    t=m.group(0); rmap[re.search(r'Id="([^"]+)"',t).group(1)]=re.search(r'Target="([^"]+)"',t).group(1)
for name,rid in names:
    if not name.startswith('Supp Fig3') and name not in ('Supp Fig 1.F',): continue
    t=rmap[rid].lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
    d=z.read(t).decode()
    print('##',name)
    for i,row in enumerate(re.findall(r'<row [^>]*>(.*?)</row>',d,flags=re.S)):
        if i>12: break
        out=[]
        for c in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)',row,flags=re.S):
            ref,attr,inner=c.groups()
            if not inner: continue
            v=re.search(r'<v>(.*?)</v>',inner,flags=re.S)
            if not v: continue
            out.append(ref+':'+(ss[int(v.group(1))] if 't="s"' in attr else v.group(1))[:8])
        print(' | '.join(out))
E
```

```
## Supp Fig 1.F
C1:TH Ratio | G1:TH Ratio
B2:mean | C2:6.14 | F2:mean | G2:1.17
B3:sem | C3:3.12 | F3:sem | G3:0.13 | I3:Mann-Whu
B4:N | C4:15 | F4:N | G4:13 | I4:p < 0.00
A5:mouseID | B5:Group | C5:TH Ratio | E5:mouseID | F5:Group | G5:TH Ratio
A6:NCB-1788 | B6:Control | C6:4.692642 | E6:NCB-1789 | F6:MitoPark | G6:1.583659
A7:NCB-1790 | B7:Control | C7:9.590212 | E7:NCB-1841 | F7:MitoPark | G7:1.330614
A8:NCB-1796 | B8:Control | C8:4.444157 | E8:NCB-1855 | F8:MitoPark | G8:1.329559
A9:NCB-1818 | B9:Control | C9:8.636245 | E9:NCB-1895 | F9:MitoPark | G9:1.252004
A10:NCB-1828 | B10:Control | C10:11.00176 | E10:NCB-1899 | F10:MitoPark | G10:2.448680
A11:NCB-1830 | B11:Control | C11:7.096307 | E11:NCB-1903 | F11:MitoPark | G11:0.731399
A12:NCB-1847 | B12:Control | C12:5.811196 | E12:NCB-1940 | F12:MitoPark | G12:0.933006
A13:NCB-1892 | B13:Control | C13:7.120985 | E13:NCB-2064 | F13:MitoPark | G13:0.832292
## Supp Fig3.A
A1:CSp non-
B2:14 weeks | E2:16 weeks | H2:18 weeks | K2:20 weeks
A3:quantile | B3:control | C3:MitoPark | D3:p-value | E3:control | F3:MitoPark | G3:p-value | H3:control | I3:MitoPark | J3:p-value | K3:control | L3:MitoPark | M3:p-value
A4:0.1 | B4:-0.21978 | C4:-0.20843 | D4:0.586406 | E4:-0.19287 | F4:-0.18869 | G4:0.795107 | H4:-0.17175 | I4:-0.19742 | J4:0.149981 | K4:-0.17055 | L4:-0.19758 | M4:0.110190
A5:0.25 | B5:-0.13700 | C5:-0.12676 | D5:0.461288 | E5:-0.11728 | F5:-0.12012 | G5:0.774434 | H5:-0.10138 | I5:-0.12428 | J5:3.599100 | K5:-0.10367 | L5:-0.12231 | M5:7.516330
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/002042/ | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d.get('most_recent_published_version') or d.get('draft_version'))"; curl -s https://api.dandiarchive.org/api/dandisets/002042/versions/draft/ | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d.get('name'));print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md | head -20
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
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 235,
 "limit": 70
}
```

```
235	   problem that a later version fixed matters for the paper, and no longer
236	   for someone who takes the dataset today.
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "data: elsewhere" claims/*.yaml | head -3; f=$(grep -l "data: elsewhere" claims/*.yaml | head -1); grep -n -B3 -A8 "data: elsewhere" $f | head -40; grep -rn "p_relation\|corrected:" claims/*.yaml | head -5
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/allen-2026.yaml
288-  quote: A subset of this Group B data, comprising 50 participants (those with just Mild severity,
289-    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of
290-    the ML predictions
291:  data: elsewhere
292-  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
293-  expected:
294-  - quantity: Group B participants
295-    value: 50
296-    tolerance: 5
297-  - quantity: Group B PD participants
298-    value: 12
299-    tolerance: 1.2
claims/adams-2017.yaml:202:    p_relation: "<"
claims/adams-2017.yaml:348:    p_relation: "<"
claims/aksenov-2026.yaml:228:    corrected: Bonferroni ("significance at the Bonferroni level", Table 1 footnote)
claims/aksenov-2026.yaml:539:    p_relation: <
claims/allen-2026.yaml:85:    p_relation: "<"
```

**Agent calls Bash**

```bash
cd  sed -n 1,140p tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:9000])"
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
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/z2 && cd $TMPDIR/z2; curl -sL -o m.zip "https://zenodo.org/records/24798336/files/MATLAB%20codes.zip?download=1"; unzip -l m.zip; curl -sL "https://zenodo.org/api/records/18295485" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('id'),d['metadata'].get('publication_date'))"; curl -sL "https://zenodo.org/api/records/24798336/versions?size=20" | python3 -c "
import json,sys;d=json.load(sys.stdin)
for h in d['hits']['hits']: print(h['id'],h['metadata'].get('publication_date'),h['metadata'].get('version'))"
```

Result: the fetched text is not kept.

**Agent**

Code and source data read. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/chehade-2026.yaml",
 "content": "# Claims for Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann & Chu (2026),\n# \"Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism\",\n# bioRxiv preprint, doi:10.64898/2026.05.29.728524, tested on DANDI:002042.\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-12, protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the bioRxiv preprint, version 1, as served by PubMed Central (PMC13252005, flattened\n# JATS, paper/10.64898-2026.05.29.728524.txt): main text, Material and Methods, figure legends.\n# Supplement 1 (Key Resource Table, xlsx) and Supplement 2 (Supplementary Figure legends 1 to 7,\n# docx) are in the same text file. No PDF was supplied; the figures themselves were not seen, so\n# what a panel shows is taken from the text, the legends and the Source Data Table.\n#\n# The legends point to a \"Source Data Table\" for \"Detailed numbers and statistics\". It and the\n# code are in the paper's Zenodo deposit. The Key Resource Table cites doi:10.5281/zenodo.20213678\n# (published 2026); the Data and code availability statement cites doi:10.5281/zenodo.18295485,\n# which now resolves to a later version (doi:10.5281/zenodo.24798336, 2026-12-03) made for a\n# revised manuscript with another title. Version 20213678, the one contemporary with this text,\n# was read. From it were read Readme.docx, \"MATLAB codes.zip\" (rusboost.m,\n# cohen_kappa_within_group.mlx, spectral_clustering_allages.mlx,\n# binomial_logistic_regression.mlx), \"R codes.zip\" (linear_mixed_models.qmd,\n# 01_Compute_Correlations.R, Figure7_CoefficientCurvesAnalysis.R) and the statistics and summary\n# rows of \"Source data of main figures.xlsx\" and \"Source data of supplementary figures.xlsx\".\n# The raw cell traces, reach timestamps and TH images in the deposit were not opened. What the\n# code settles, used below:\n#   - RUSBoost (rusboost.m): accepted cells only; each cell's whole raw trace z-scored; predictors\n#     are all cells together, one row per frame; label 1 at the frame nearest each reach timestamp\n#     and at 3 frames before and after; cvpartition HoldOut 0.25 stratified on the label, rng(34);\n#     fitcensemble RUSBoost, 100 learning cycles, LearnRate 0.1, trees with MaxNumSplits 20; F1 of\n#     the reach class on the held-out frames. The shuffle control in the code permutes the frame\n#     rows of all cells together (randperm on rows, rng(34)); the Methods say each cell's signal\n#     was shuffled. The Methods reading is the main one, the code's a variant.\n#   - Logistic regression (binomial_logistic_regression.mlx): per mouse and age; each cell's\n#     denoised trace z-scored (NaN set to 0); 40-sample (2 s at 20 Hz) segments from 20 samples\n#     before to 19 after the reach frame, cells by time flattened; isolated reaches only (text\n#     block of the script); 5-fold cvpartition stratified on the label, rng(17); PCA on the\n#     training fold, first k components with cumulative explained variance >= 85%; fitglm\n#     binomial, logit link, LikelihoodPenalty jeffreys-prior, MaxIter 1000; predicted class at\n#     probability > 0.5; balanced accuracy is the mean of the two class recalls, averaged over\n#     folds; weights back-projected to neuron-by-time space, absolute values averaged over the\n#     cells of each cluster, averaged over folds; k averaged over folds is written out as\n#     \"n PCs to reach 85% variance\".\n#   - Fleiss kappa (cohen_kappa_within_group.mlx): categories -1, 0, 1; cells by timepoints\n#     matrix; Fleiss kappa on cells with no missing timepoint (complete cases); interpretation\n#     bands below 0.21 \"slight, no reliable temporal stability\", 0.21 to 0.41 \"fair, weak but\n#     detectable temporal stability\".\n#   - Spectral clustering (spectral_clustering_allages.mlx): rng(17); input is each cell's\n#     trial-averaged trace from -1 to +1 s around the grasp onset of isolated reaches, from the\n#     peri-event analysis, all cells of all groups, cell types and ages in one matrix; each row\n#     z-scored; PCA, first 6 PCs; k nearest neighbours with k = round(0.2 x number of cells),\n#     Gaussian kernel with sigma the distance to the k-th neighbour, A = max(A, A');\n#     unnormalised Laplacian L = D - A; the 6 eigenvectors with smallest eigenvalues; silhouette\n#     over K = 2 to 10 (k-means, 50 replicates, k-means++); the final K is then set to 7 by hand\n#     (chosenK = 7) and k-means run with 20 replicates; stability by subsampling 50%, 70%, 90% of\n#     cells 50 times and the adjusted Rand index.\n#   - Mixed models (linear_mixed_models.qmd, R lmerTest, emmeans, pbkrtest, glmmTMB): Fig. 1B, 1C,\n#     7A, 7B use y ~ group * age + (1 | mouse); Fig. 2J, 2K use F1 ~ task * age + (1 | mouse/age);\n#     Fig. 2M uses log(duration) ~ group * age + (1 | mouse); Fig. 2N, 2O use frequency ~ group *\n#     age + (1 | mouse/age) with one row per cell, and since the interaction is not significant the\n#     group effect is read from frequency ~ group + age + (1 | mouse/age); Fig. 3 uses frequency ~\n#     group * age * celltype + (1 | mouse/age) fitted separately for non-reaching and reaching, with\n#     the 8 group contrasts (age by cell type) BH-corrected together; Fig. 4E and the CSp version\n#     use log(difference); Fig. 4F uses -log(-difference); Fig. 4G, 4H use log(SD); Supp. Fig. 2\n#     uses log(AUC); all with (1 | mouse/age). Age-specific group contrasts by emmeans with\n#     Kenward-Roger df, then p.adjust \"fdr\" (Benjamini-Hochberg) across the four ages.\n#   - Fig. 7C (Figure7_CoefficientCurvesAnalysis.R): per age and cluster, mgcv gamm of the\n#     absolute weight on y ~ group + s(Time, k = 10) + s(Time, by = ordered group, k = 10), random\n#     intercept for mouse, corAR1 within mouse, REML; 40 time points from -1 to 1 s; group term\n#     p-value; difference curve MitoPark minus control with pointwise 1.96 x SE bands.\n#   - The quantile mixed models of Supp. Fig. 3 are not in the deposit; 01_Compute_Correlations.R\n#     only computes the pairwise Pearson correlations (cor, complete observations) of the traces of\n#     the tdTomato-labelled cells (\"red\") in the longest reaching period and the longest inactive\n#     period, and records the period's length.\n#   - The peri-event classification, Ca2+ event detection and denoising were run on the Inscopix\n#     IDEAS platform; no code for them is in the deposit.\n#\n# Data the paper used, as it reports them:\n#   - MitoPark mice (DAT-Cre/+; Tfam fl/fl) and littermate controls. The Source Data Table lists\n#     up to 15 control and 13 MitoPark mice (Fig. 1B), with fewer at some ages (for example 7 to 13\n#     MitoPark mice per age in Fig. 2K). Two cohorts, by retrograde label: CSp mice (AAVrg-CAG-\n#     tdTomato in spinal C7-C8 at 5 weeks, training at 7 to 10 weeks) and IT mice (AAVrg-CAG-\n#     tdTomato in the contralateral dorsolateral striatum, training at 5 to 8 weeks). All got\n#     AAV9-CaMKII-GCaMP6f and a prism GRIN lens in the caudal forelimb M1, contralateral to the\n#     dominant paw, at 8 or 10 weeks.\n#   - Imaging: one 20-min session per week at 14, 16, 18 and 20 weeks of age, freely moving in the\n#     reaching box, Inscopix nVue 1.0 or 2.0, green channel at 20 Hz (50 ms exposure); static red\n#     channel videos of 5 s at several focal planes to identify tdTomato-labelled CSp or IT cells.\n#     Processing in IDPS: spatial downsampling by 2, motion correction, CNMF-E, manual curation\n#     (accepted and rejected cells).\n#   - Behaviour: single-pellet reach-to-grasp task, high-speed FLIR camera triggered by the task\n#     controller, TTL pulses to the nVue system; BORIS annotations of all reaches, successful\n#     reaches and grasp onset (the reach peak) timestamps, by an experimenter blind to genotype.\n#   - Histology after the last session (21 to 24 weeks): striatal TH immunofluorescence (ratio of\n#     striatum to cortex, 3 sections per mouse) and lens positions registered with QuickNII and\n#     VisuAlign.\n# DANDI:002042 is titled \"One photon calcium imaging videos to record motor cortical acitvity in a\n# progressive mouse model of nigrostriatal degeneration\" and its description cites this study\n# under the revised title, so it is taken to hold the calcium imaging videos. Whether it holds the\n# red channel videos, the behaviour videos, the reach annotations, the cell traces or the cell\n# labels is the author's to find. The paper also deposited raw cell traces, cell properties (green\n# and red channel status), timestamped reaches and TH images on Zenodo\n# (doi:10.5281/zenodo.20213678); these are the paper's own data. Claims that need only the TH images\n# are data elsewhere.\n#\n# Method details used by many claims, from the Methods unless said:\n#   - Reach and non-reach epochs. Non-reach epochs are periods of at least 30 s with no reach; the\n#     rest of the session is reach epochs.\n#   - Ca2+ events (IDEAS). Denoise each CNMF-E trace with the IDEAS deconvolution workflow (pixel\n#     noise by the median method, noise frequency range 0.25 to 0.5); remove the baseline by\n#     subtracting a 200-bin sliding median with a 5-frame sliding average; an event is a local\n#     maximum more than 2 SD above baseline, at least 10 frames wide above 2 SD, at least 10 frames\n#     after the previous event. Frequency (events per min) and AUC per cell per epoch type. Outliers\n#     are removed by the median absolute deviation before the statistics; the cut-off is not given\n#     (open; readings 3 scaled MADs, as in MATLAB isoutlier, and 2.5 and 3.5 as variants).\n#   - Peri-event classification (IDEAS peri-event workflow). Isolated reaches are reaches not\n#     preceded by another reach within 2 s; the first reach of a bout is the event, at the\n#     annotated grasp onset. Denoised traces; statistical window -1 to +1 s; null distribution from\n#     1000 random shuffles of the event times; significance 0.05; categories up, down and\n#     non-modulated. The quantity the workflow tests against the shuffles is not stated (open;\n#     readings (a) the mean of the trial-averaged trace over the 2-s window, up when above and down\n#     when below the shuffled distribution, two-sided; (b) the post-minus-pre difference, 0 to +1 s\n#     minus -1 to 0 s). The IDEAS workflow's own source, if the author can obtain it, settles it.\n#   - Magnitude of modulation, for up- and down-modulated cells, is the difference in dF/F between\n#     the +1 and -1 s windows (\"dF/F difference (post-pre)\" in the Source Data Table); open between\n#     (a) the mean of the trial-averaged trace over 0 to +1 s minus its mean over -1 to 0 s and (b)\n#     the trial-averaged value at +1 s minus that at -1 s. Variability is the SD across trials\n#     between -1 and 0 s, averaged before grasp onset (legend, Fig. 4G-H); open between (a) the SD\n#     across trials at each time point, averaged over -1 to 0 s and (b) the SD across trials of each\n#     trial's mean over -1 to 0 s. Reading (a) is the main one in both cases.\n#   - Percent reductions are read as 100 x (1 - MitoPark mean / control mean) of the per-cell values\n#     at an age; the Source Data Table's group means reproduce the printed percentages this way\n#     (for example 2.22 and 1.96 events/min at 14 weeks, non-reach, give 12%). The model-estimated\n#     means are a second reading.\nschema_version: 2\npaper: doi:10.64898/2026.05.29.728524\nclaims:\n- id: fig1-14wk-similar\n  statement: At 14 weeks of age MitoPark mice performed the single-pellet reaching task as well as\n    littermate controls, in both total number of reaches and success rate.\n  source: Results, Skilled movement deteriorates during progressive loss of midbrain DA neurons,\n    paragraph 1; Figure 1B-C\n  quote: Once recovered from surgery, MitoPark mice showed performance similar to that of littermate\n    controls on the task at 14 weeks of age\n  criterion: A claim of absence, judged on the paper's test (Methods, Behavior training and data\n    analysis; linear_mixed_models.qmd, Figure 1B and 1C). Per mouse and age, the total number of\n    reaches and the success rate (successful reaches over all reaches, in percent) from the\n    session's annotations. For each measure a linear mixed model y ~ group * age + (1 | mouse),\n    age a factor of four levels; group contrasts within each age by emmeans with Kenward-Roger df;\n    Benjamini-Hochberg across the four ages. Reproduced when the 14-week contrast is not\n    significant (adjusted p >= 0.05) for both measures, not reproduced when it is for either. The\n    Source Data Table gives adjusted p = 0.57 (reaches) and 0.45 (success rate). Group means and\n    the effect sizes are reported either way.\n- id: fig1-reaching-declines\n  statement: From 16 weeks on, MitoPark mice performed the reaching task worse than littermate\n    controls and the impairment worsened with age; both the total number of reaches and the\n    success rate decreased.\n  source: Figure 1B-C; Results, Skilled movement deteriorates during progressive loss of midbrain\n    DA neurons, paragraph 1\n  quote: Starting at as early as 16 weeks of age, MitoPark mice showed significantly impaired\n    performance relative to littermate controls, and this impairment worsened over time ...\n    Specifically, both the total number of reaches and the proportion of successful reaches\n    decreased in MitoPark mice relative to littermate controls\n  statistics:\n  - about: MitoPark against control, age-specific contrasts at 18 and 20 weeks for reaches and at\n      16, 18 and 20 weeks for success rate (Source Data Table)\n    test: linear mixed model (group, age, group by age; random intercept for mouse), Kenward-Roger\n      df\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg across the age-specific group comparisons\n  criterion: Same measures and model as fig1-14wk-similar. Reproduced when the success rate is\n    significantly lower in MitoPark mice (BH-adjusted p < 0.05) at 16, 18 and 20 weeks, the\n    number of reaches is significantly lower at 18 and 20 weeks, and the MitoPark to control ratio\n    of each measure is lower at 18 and 20 weeks than at 14 weeks. The 16-week significance is\n    required for the success rate only. The Source Data Table gives, for reaches, interaction\n    p = 0.002 and adjusted p = 0.33, 0.001 and 0.0008 at 16, 18 and 20 weeks; for success rate,\n    interaction p = 0.01 and adjusted p = 0.001, < 0.0001 and 0.003. The text's \"both\" at 16\n    weeks is read from the success rate, as those numbers show. Partially reproduced when only one\n    of the two measures meets its part.\n- id: fig2jk-rusboost-decodes-reaches\n  statement: M1 population activity predicted reaching better than shuffled data, with a higher\n    F1 score, in both control and MitoPark mice at every age.\n  source: Figure 2J-K; Results, Decreased cortical neuronal activity during progressive\n    Parkinsonism, paragraph 3\n  quote: we found that M1 population activity better predicted reaches than shuffled behavioral\n    data in both littermates and MitoPark mice of different ages\n  statistics:\n  - about: reaching against shuffled F1, each group and age (Source Data Table, p < 0.0001 at all\n      eight)\n    test: linear mixed-effects model with fixed effects of task (reaching or shuffle), age and\n      their interaction, random intercepts for mouse and age nested within mouse\n    p: 0.0001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: Per mouse and session, a RUSBoost classifier as in rusboost.m (see the opening\n    comment), on all accepted cells of the session, all reaches labelled at the reach peak frame\n    and 3 frames each side; F1 of the reach class on the 25% held-out frames. The shuffled control\n    is trained the same way on traces shuffled in time, each cell independently (Methods, the main\n    reading) and, as a variant, all cells by the same permutation (rusboost.m). Per group,\n    F1 ~ task * age + (1 | mouse/age), contrasts of task within age with Kenward-Roger df, BH\n    across ages (linear_mixed_models.qmd, Figure 2J). Reproduced when F1 on real data exceeds the\n    shuffled F1 with adjusted p < 0.05 at all four ages in both groups; partially reproduced when\n    at six or seven of the eight. The Source Data Table gives mean F1 0.35 to 0.43 (control) and\n    0.38 to 0.45 (MitoPark) against 0.02 to 0.12 shuffled.\n- id: fig2m-reach-epoch-duration\n  statement: The duration of reaching epochs declined gradually in MitoPark mice relative to\n    littermate controls as dopamine neurons degenerated.\n  source: Figure 2M; Results, Decreased cortical neuronal activity during progressive\n    Parkinsonism, paragraph 4\n  quote: The duration of reach epochs declined gradually as SNc DA neurons progressively degenerated\n    in MitoPark mice, compared with littermate controls\n  statistics:\n  - about: MitoPark against control at 16, 18 and 20 weeks (Source Data Table)\n    test: linear mixed-effects model with log-transformed duration, fixed effects for group, age\n      and their interaction, random intercept for mouse\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg across the age-specific group comparisons\n  criterion: Reach and non-reach epochs as in the opening comment. The measure is open between\n    (a) the mean duration of the reach epochs in a session (the Source Data Table's column is\n    \"average duration of reaching episode\") and (b) their total duration in the session. Per\n    measure, log(duration) ~ group * age + (1 | mouse), contrasts by age with Kenward-Roger df, BH\n    across ages (legend; linear_mixed_models.qmd, Figure 2M). Reproduced, under a reading, when the\n    MitoPark duration is significantly shorter at 18 and 20 weeks and the MitoPark to control ratio\n    falls from 14 to 20 weeks. The Source Data Table gives adjusted p = 0.16, 0.0003, < 0.0001 and\n    < 0.0001 at 14 to 20 weeks.\n- id: fig2n-nonreach-event-frequency\n  statement: During non-reach epochs the frequency of Ca2+ events of M1 pyramidal neurons was\n    lower in MitoPark mice than in controls (significant group effect), by 12%, 11%, 10% and 20%\n    at 14, 16, 18 and 20 weeks.\n  source: Figure 2N; Results, Decreased cortical neuronal activity during progressive\n    Parkinsonism, paragraph 5\n  quote: We found a significant group effect in the frequency of Ca 2+ events (p = 0.0003).\n    Specifically, the frequency of spontaneous Ca 2+ events decreased by 12% at 14 weeks, 11% at\n    16 weeks, 10% at 18 weeks, and 20% at 20 weeks in MitoPark mice compared with age-matched\n    littermate controls\n  statistics:\n  - about: group effect, model without interaction (the group by age interaction was not\n      significant)\n    test: linear mixed-effects model, fixed effects for group and age, random intercepts for mouse\n      and for age nested within mouse\n    p: 0.0003\n  expected:\n  - quantity: reduction at 14 weeks\n    value: 12\n    tolerance: 1.2\n    unit: percent\n  - quantity: reduction at 16 weeks\n    value: 11\n    tolerance: 1.1\n    unit: percent\n  - quantity: reduction at 18 weeks\n    value: 10\n    tolerance: 1.0\n    unit: percent\n  - quantity: reduction at 20 weeks\n    value: 20\n    tolerance: 2.0\n    unit: percent\n  criterion: All accepted GCaMP6f cells of both cohorts; events and outlier removal as in the\n    opening comment; frequency in the non-reach epochs. frequency ~ group * age + (1 | mouse/age)\n    with one row per cell; the interaction tested with Kenward-Roger (KRmodcomp); when it is not\n    significant, the group effect from frequency ~ group + age + (1 | mouse/age) (legend;\n    linear_mixed_models.qmd, Figure 2N). Reproduced when the group effect has p < 0.05 with\n    MitoPark lower and the four reductions are within tolerance under one reading of the\n    percentage (opening comment); partially reproduced when the group effect holds and at least\n    two reductions are within tolerance. The Source Data Table also gives BH-adjusted age\n    contrasts p = 0.02, 0.02, 0.02 and 0.0002.\n- id: fig2o-reach-event-frequency\n  statement: During reach epochs the frequency of Ca2+ events of M1 pyramidal neurons was lower in\n    MitoPark mice than in controls (significant group effect), by 15%, 16%, 20% and 25% at 14, 16,\n    18 and 20 weeks, a larger reduction than in non-reach epochs.\n  source: Figure 2O; Results, Decreased cortical neuronal activity during progressive\n    Parkinsonism, paragraph 5\n  quote: Similarly, there was a significant group effect during the reach epochs (p = 0.0003),\n    which was associated with a 15% reduction in Ca 2+ events at 14 weeks, 16% at 16 weeks, 20% at\n    18 weeks, and 25% at 20 weeks\n  statistics:\n  - about: group effect, model without interaction\n    test: linear mixed-effects model, fixed effects for group and age, random intercepts for mouse\n      and for age nested within mouse\n    p: 0.0003\n  expected:\n  - quantity: reduction at 14 weeks\n    value: 15\n    tolerance: 1.5\n    unit: percent\n  - quantity: reduction at 16 weeks\n    value: 16\n    tolerance: 1.6\n    unit: percent\n  - quantity: reduction at 18 weeks\n    value: 20\n    tolerance: 2.0\n    unit: percent\n  - quantity: reduction at 20 weeks\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  criterion: As fig2n-nonreach-event-frequency, on the reach epochs. Reproduced when the group\n    effect has p < 0.05 with MitoPark lower and the four reductions are within tolerance under one\n    reading; partially reproduced when the group effect holds and at least two are. The comparison\n    with non-reach epochs (\"more pronounced\") is reported as the difference of the reductions at\n    each age and is not scored separately.\n- id: supp2bc-event-auc-unchanged\n  statement: The area under the curve of Ca2+ events of M1 pyramidal neurons did not differ\n    between MitoPark and control mice in either non-reach or reach epochs.\n  source: Supplementary Figure 2B-C; Results, Decreased cortical neuronal activity during\n    progressive Parkinsonism, paragraph 6\n  quote: We found no difference in the AUC of Ca 2+ events during either non-reach or reach epochs\n    in MitoPark mice relative to littermate controls\n  criterion: A claim of absence, judged on the paper's test. Events as in the opening comment; the\n    AUC of each event, averaged per cell over the epochs of a type (legend, \"averaged over\n    non-reaching ... and reaching epochs\"). log(AUC) ~ group * age + (1 | mouse/age), age contrasts\n    with Kenward-Roger df, BH across ages (linear_mixed_models.qmd, Supplemental Figure 2B, 2C).\n    Reproduced when, in both epoch types, no age contrast has adjusted p < 0.05; not reproduced\n    when any does. The Source Data Table reports the group by age interaction as not significant\n    and gives no age contrasts. Effect sizes are reported either way.\n- id: fig3cg-nonreach-subtypes-unchanged\n  statement: In non-reach epochs, the Ca2+ event frequency of both CSp and IT neurons was\n    comparable between control and MitoPark mice at all ages.\n  source: Figure 3C, 3G; Results, Cell-subtype-specific decreases in neuronal activity in\n    Parkinsonism, paragraph 2\n  quote: In non-reach epochs, the frequency of Ca 2+ events in CSp or IT neurons was comparable\n    between control and MitoPark mice across ages\n  criterion: A claim of absence, judged on the paper's test. CSp cells are the GCaMP6f cells\n    co-labelled with tdTomato in the CSp cohort, IT cells those co-labelled in the IT cohort (red\n    channel). Event frequency in non-reach epochs, outliers removed as in the opening comment.\n    frequency ~ group * age * celltype + (1 | mouse/age) on both cell types together, group\n    contrasts within age and cell type with Kenward-Roger df, BH across the 8 contrasts (Methods;\n    legend; linear_mixed_models.qmd, Figures 3C and 3G). Reproduced when no contrast has adjusted\n    p < 0.05; not reproduced when any does. Effect sizes are reported either way.\n- id: fig3d-csp-reach-frequency-declines\n  statement: During reach epochs, CSp neurons of MitoPark mice had a Ca2+ event frequency\n    comparable to controls at 14 weeks and then a progressive decline, by 22%, 45% and 88% at 16,\n    18 and 20 weeks.\n  source: Figure 3D; Results, Cell-subtype-specific decreases in neuronal activity in\n    Parkinsonism, paragraph 2\n  quote: CSp neurons showed comparable frequencies of Ca 2+ events between 14-week-old MitoPark\n    mice and littermate controls. CSp neurons from MitoPark mice showed a progressive decline in\n    the frequency of Ca 2+ events, with reductions of 22%, 45%, and 88% at 16-, 18, and 20-weeks\n    of age, respectively, relative to littermate controls\n  statistics:\n  - about: MitoPark against control CSp neurons at 18 and 20 weeks (Source Data Table, adjusted\n      p = 0.0004 and < 0.0001)\n    test: linear mixed-effects model with fixed effects for cell subtype, age, group and their\n      interactions, random intercepts for mouse and for age nested within mouse\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg across the age-specific group comparisons\n  expected:\n  - quantity: reduction at 16 weeks\n    value: 22\n    tolerance: 2.2\n    unit: percent\n  - quantity: reduction at 18 weeks\n    value: 45\n    tolerance: 4.5\n    unit: percent\n  - quantity: reduction at 20 weeks\n    value: 88\n    tolerance: 8.8\n    unit: percent\n  criterion: Model as in fig3cg-nonreach-subtypes-unchanged, on reach epochs (linear_mixed_models.qmd,\n    Figures 3D and 3H). Reproduced when the three reductions are within tolerance under one\n    reading of the percentage, the 14-week CSp contrast is not significant, and the 18- and\n    20-week contrasts are significant (adjusted p < 0.05) with MitoPark lower. The 16-week\n    contrast is reported and not required; the Source Data Table gives adjusted p = 0.17, 0.12,\n    0.0004 and < 0.0001 at 14 to 20 weeks, and means that give a 26% lower MitoPark frequency at\n    14 weeks. Partially reproduced when the significance pattern holds and one or two reductions\n    are within tolerance.\n- id: fig3h-it-reach-frequency-unchanged\n  statement: During reach epochs, IT neurons showed no change in Ca2+ event frequency in MitoPark\n    mice relative to controls.\n  source: Figure 3H; Results, Cell-subtype-specific decreases in neuronal activity in\n    Parkinsonism, paragraph 2\n  quote: but no such alteration was observed in the IT neurons between groups\n  criterion: A claim of absence, judged on the paper's test, the same model and correction as\n    fig3d-csp-reach-frequency-declines. Reproduced when none of the four IT contrasts has adjusted\n    p < 0.05; not reproduced when any does. Effect sizes are reported either way.\n- id: supp2dg-subtype-auc-unchanged\n  statement: In both reach and non-reach epochs, there were no consistent or robust changes in the\n    AUC of Ca2+ events of CSp or IT neurons in MitoPark mice.\n  source: Supplementary Figure 2D-G; Results, Cell-subtype-specific decreases in neuronal activity\n    in Parkinsonism, paragraph 2\n  quote: In both reach and non-reach epochs, there were no consistent or robust changes in the AUC\n    of Ca 2+ events in either CSp or IT neurons from MitoPark mice relative to littermate controls\n  criterion: A claim of absence, judged on the paper's test. log(AUC) ~ group * age + (1 |\n    mouse/age) for each cell type and epoch type, age contrasts with Kenward-Roger df, BH across\n    ages (linear_mixed_models.qmd, Supplemental Figure 2D to 2G). \"No consistent or robust\" is\n    read as no cell type and epoch type with significant contrasts (adjusted p < 0.05) of the same\n    sign at two or more ages. Reproduced under that reading, not reproduced otherwise. The Source\n    Data Table reports the four interactions as not significant. All contrasts are reported.\n- id: supp3-pairwise-correlation-unchanged\n  statement: The distribution of pairwise Pearson correlations between CSp neurons, and between IT\n    neurons, did not differ between MitoPark and control mice in reach or non-reach epochs at any\n    age.\n  source: Supplementary Figure 3A-D; Results, Unaltered functional connectivity between CSp neurons\n    in Parkinsonism\n  quote: we found no group differences in the distribution of Pearson correlation coefficients,\n    neither for CSp ... nor IT neurons ... during either reach or non-reach epochs across ages\n  criterion: A claim of absence, judged on the paper's test (Methods, Correlation analysis). Per\n    session, the Pearson correlation of the raw fluorescence traces of every pair of tdTomato-labelled\n    cells (CSp in the CSp cohort, IT in the IT cohort), in the longest continuous reaching period\n    and in the longest period without reaching (01_Compute_Correlations.R). Smooth additive quantile\n    mixed models (R qgam) Q_tau(y) = b0 + f(Length) + Group + Week + Group x Week + random effects\n    for mouse, mouse by week, and each of the two cells within mouse and week, at tau = 0.1, 0.25,\n    0.5, 0.75 and 0.9; group difference per week from the fitted quantiles. The fitting code is\n    not in the deposit, and the paper names no correction for the 20 quantile-by-week tests of a\n    panel; the readings are (a) uncorrected p < 0.05 and (b) BH across the 20 tests of a panel.\n    Reproduced when, under (b), no test in any of the four panels is significant, and the\n    uncorrected results are reported; the Source Data Table lists uncorrected p below 0.05 for IT\n    cells at a few upper quantiles (for example 0.02 at tau 0.9, 16 weeks, non-reaching), so reading\n    (a) would not support the paper's statement from its own numbers. Not reproduced when a test\n    is significant under (b).\n- id: fig4d-fewer-modulated-pyramidal\n  statement: Among all M1 pyramidal neurons, 56% to 64% were non-modulated by grasp onset in\n    control mice across ages, against more than 75% in MitoPark mice at 14 and 16 weeks and more\n    than 80% at 18 and 20 weeks; the proportion of movement-modulated neurons decreased\n    gradually.\n  source: Figure 4D; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 1\n  quote: 56%–64% of M1 pyramidal neurons in control mice across ages were characterized as\n    non-modulated. This proportion exceeded 75% in 14- and 16-week-old MitoPark mice and > 80% in\n    the 18- and 20-week-old groups\n  statistics:\n  - about: control against MitoPark distribution of up, down and non-modulated cells at each age\n      (Source Data Table, chi-square(2) = 80.82, 74.67, 494.4 and 178.5)\n    test: Chi-square test\n    p: 0.0001\n    p_relation: \"<\"\n  expected:\n  - quantity: control non-modulated proportion, lowest age\n    value: 56\n    tolerance: 5.6\n    unit: percent\n  - quantity: control non-modulated proportion, highest age\n    value: 64\n    tolerance: 6.4\n    unit: percent\n  criterion: All accepted GCaMP6f cells of both cohorts, classified by the peri-event analysis of\n    the opening comment, pooled over the mice of a group and age. Reproduced when every control\n    proportion lies in 50.4% to 70.4% (the range widened by 10% of each bound), the MitoPark\n    proportions exceed 67.5% at 14 and 16 weeks and 72% at 18 and 20 weeks (75% and 80% less 10%),\n    and the chi-square test of the 2 x 3 table at each age (legend, \"Chi-square test\") has\n    p < 0.05. Partially reproduced when the chi-square tests hold at all ages but a proportion\n    falls outside its bound. The code's beta-binomial mixed models (glmmTMB, Genotype * Age +\n    (1 | Mouse), linear_mixed_models.qmd, Figure 4D) are a variant. The Source Data Table gives\n    control 60.6%, 64.3%, 55.6% and 59.0% and MitoPark 77.4%, 78.6%, 88.0% and 81.6%.\n- id: fig4e-up-modulation-magnitude\n  statement: In up-modulated pyramidal neurons, the magnitude of grasp-related modulation was\n    greater in MitoPark mice than in controls at 18 and 20 weeks.\n  source: Figure 4E; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 2\n  quote: In the up-modulated group, we found greater changes in the magnitude of GCaMP6f signals in\n    MitoPark mice compared to littermate controls at 18 and 20 weeks of age\n  statistics:\n  - about: MitoPark against control at 18 and 20 weeks (Source Data Table, adjusted p < 0.0001 and\n      0.003)\n    test: linear mixed-effects model for log-transformed data, fixed effects for group, age and\n      their interaction, random intercepts for mouse and age nested within mouse\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: Up-modulated cells from fig4d; magnitude as in the opening comment (reading (a) main,\n    (b) variant). log(magnitude) ~ group * age + (1 | mouse/age), age contrasts with Kenward-Roger\n    df, BH across ages (Methods, Peri-event Analysis; linear_mixed_models.qmd, Figure 4E).\n    Reproduced when MitoPark magnitude is significantly greater (adjusted p < 0.05) at 18 and 20\n    weeks; the 14- and 16-week contrasts are reported (Source Data Table, adjusted p = 0.26 and\n    0.33).\n  depends_on:\n  - fig4d-fewer-modulated-pyramidal\n- id: fig4f-down-modulation-magnitude\n  statement: In down-modulated pyramidal neurons, the magnitude of grasp-related modulation was\n    greater in MitoPark mice than in controls at all ages.\n  source: Figure 4F; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 2\n  quote: Similarly, in the down-modulated group, we found greater changes in the magnitude of\n    GCaMP6f signals in MitoPark mice relative to littermate controls across ages\n  statistics:\n  - about: MitoPark against control at each age (Source Data Table, adjusted p = 0.02, 0.008,\n      < 0.0001 and 0.004)\n    test: linear mixed-effects model for transformed data, fixed effects for group, age and their\n      interaction, random intercepts for mouse and age nested within mouse\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: As fig4e-up-modulation-magnitude on the down-modulated cells, with the\n    transformation -log(-difference) (Methods; linear_mixed_models.qmd, Figure 4F). Reproduced when\n    the MitoPark magnitude (more negative difference) is significantly greater at all four ages;\n    partially reproduced at two or three.\n  depends_on:\n  - fig4d-fewer-modulated-pyramidal\n- id: fig4g-up-variability\n  statement: Before grasp onset, the trial-to-trial variability of up-modulated pyramidal neurons\n    was greater in MitoPark mice than in controls, significantly at 18 and 20 weeks.\n  source: Figure 4G; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 3\n  quote: we observed a greater variability in MitoPark mice than in controls, which was\n    statistically significant at 18 and 20 weeks of age\n  statistics:\n  - about: MitoPark against control at 18 and 20 weeks (Source Data Table, adjusted p = 0.001 and\n      0.02)\n    test: linear mixed-effects model for log-transformed data, fixed effects for group, age and\n      their interaction, random intercepts for mouse and age nested within mouse\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: Up-modulated cells from fig4d; variability as in the opening comment (reading (a)\n    main). log(SD) ~ group * age + (1 | mouse/age), age contrasts with Kenward-Roger df, BH across\n    ages (linear_mixed_models.qmd, Figure 4G). Reproduced when MitoPark variability is\n    significantly greater at 18 and 20 weeks; the other ages are reported.\n  depends_on:\n  - fig4d-fewer-modulated-pyramidal\n- id: fig4h-down-variability\n  statement: Before grasp onset, the trial-to-trial variability of down-modulated pyramidal\n    neurons was greater in MitoPark mice than in controls, significantly at 16 and 18 weeks.\n  source: Figure 4H; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 3\n  quote: a greater variability of neuronal activity in MitoPark mice than in controls was detected\n    at 16 and 18 weeks of age\n  statistics:\n  - about: MitoPark against control at 16 and 18 weeks (Source Data Table, adjusted p = 0.02 and\n      < 0.0001)\n    test: linear mixed-effects model for log-transformed data, fixed effects for group, age and\n      their interaction, random intercepts for mouse and age nested within mouse\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: As fig4g-up-variability on the down-modulated cells (linear_mixed_models.qmd,\n    Figure 4H). Reproduced when MitoPark variability is significantly greater at 16 and 18 weeks;\n    the other ages are reported (Source Data Table, adjusted p = 0.4 and 0.32 at 14 and 20 weeks).\n  depends_on:\n  - fig4d-fewer-modulated-pyramidal\n- id: fig4l-csp-fewer-modulated\n  statement: About 50% of CSp neurons were non-modulated by grasp onset in control mice; in\n    MitoPark mice the non-modulated proportion increased gradually from early to late stages and\n    was significantly higher than in controls.\n  source: Figure 4L; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 4\n  quote: In control animals, ~50% of CSp neurons were classified as non-modulated ... As\n    Parkinsonism developed, the proportion of non-modulated CSp neurons gradually increased in\n    MitoPark mice from the early to late stages, and this increase was significantly higher than in\n    littermate controls\n  statistics:\n  - about: control against MitoPark distribution of CSp modulation categories at each age (Source\n      Data Table, chi-square(2) = 24.21, 11.14, 59.95 and 32.02; p < 0.0001 except 0.0038 at 16\n      weeks)\n    test: Chi-square test\n    p: 0.01\n    p_relation: \"<\"\n  expected:\n  - quantity: control non-modulated CSp proportion, over ages\n    value: 50\n    tolerance: 5\n    unit: percent\n  criterion: CSp cells (tdTomato co-labelled, CSp cohort) classified as in fig4d, pooled per group\n    and age. \"~50%\" is read as the control proportion pooled over the four ages (the Source Data\n    Table's per-age values are 40%, 59.5%, 46.9% and 54.2%). Reproduced when that proportion is\n    within tolerance, the MitoPark proportion is higher than the control one at every age with a\n    chi-square test of the 2 x 3 table p < 0.05, and the MitoPark proportion at 18 and 20 weeks\n    exceeds that at 14 and 16 weeks. Beta-binomial mixed models (linear_mixed_models.qmd, Figure\n    4L) are a variant.\n- id: supp4-csp-modulation-magnitude-ns\n  statement: In up- and down-modulated CSp neurons, the magnitude of modulation tended to be larger\n    in MitoPark mice, without reaching statistical significance.\n  source: Supplementary Figure 4A-B; Results, Impaired movement encoding by CSp neurons in\n    Parkinsonism, paragraph 5\n  quote: While their GCaMP6f signal changes showed a trend of increased magnitude of modulation in\n    MitoPark mice relative to controls, such differences did not reach statistical significance\n  criterion: A claim of absence, judged on the paper's test. Up- and down-modulated CSp cells from\n    fig4l, magnitude as in fig4e and fig4f; log(magnitude) and -log(-magnitude) ~ group * age +\n    (1 | mouse/age), age contrasts with Kenward-Roger df, BH across ages (Supp. Fig. 4 legend;\n    linear_mixed_models.qmd, Figures 4M and 4N, which use the Supp. Fig. 4 data). Reproduced when\n    no contrast in either panel has adjusted p < 0.05; not reproduced when any does. The direction\n    of the MitoPark minus control difference at each age is reported (the trend).\n  depends_on:\n  - fig4l-csp-fewer-modulated\n- id: supp4-csp-variability-not-robust\n  statement: The trial-to-trial variability of up- and down-modulated CSp neurons showed no robust\n    alteration in MitoPark mice across ages.\n  source: Supplementary Figure 4C-D; Results, Impaired movement encoding by CSp neurons in\n    Parkinsonism, paragraph 5\n  quote: Similarly, we did not find robust alterations in the variability of CSp neuronal activity\n    in either up- or down-modulated CSp neurons from MitoPark mice relative to those from\n    littermate controls across ages\n  criterion: Variability as in fig4g; log(SD) ~ group * age + (1 | mouse/age), age contrasts with\n    Kenward-Roger df, BH across ages (Supp. Fig. 4 legend; linear_mixed_models.qmd, Figures 4O and\n    4P). \"No robust alterations\" can be read as (a) no significant contrast in either panel or (b)\n    at most one significant age in total, with no age significant in both panels. The Source Data\n    Table gives one significant contrast, 18 weeks down-modulated (adjusted p = 0.005), so the\n    paper's own numbers fit (b) only. Reproduced under (b), and the result under (a) is reported.\n  depends_on:\n  - fig4l-csp-fewer-modulated\n- id: fig5-stable-csp-fraction\n  statement: Among CSp neurons tracked across sessions, 4% of up-modulated and 10% of\n    down-modulated neurons in control mice kept their modulation category across at least three\n    ages between 14 and 20 weeks, while none did in MitoPark mice.\n  source: Figure 5B-D; Results, Longitudinal stability of movement encoding by individual neurons in\n    M1, paragraph 1\n  quote: In control mice, 4% and 10% of up- and down-modulated CSp neurons, respectively,\n    maintained their movement-modulation categories across ≥3 age groups between 14 and 20 weeks\n    ... In contrast, none of the up- or down-modulated CSp neurons could be repeatedly categorized\n    into the same movement modulation category across≥ 3 ages between 14 and 20 weeks in MitoPark\n    mice\n  expected:\n  - quantity: control up-modulated CSp neurons stable across three or more ages\n    value: 4\n    tolerance: 0.4\n    unit: percent\n  - quantity: control down-modulated CSp neurons stable across three or more ages\n    value: 10\n    tolerance: 1.0\n    unit: percent\n  - quantity: MitoPark CSp neurons stable across three or more ages\n    value: 0\n    tolerance: 0\n    unit: percent\n  criterion: Cells tracked across a mouse's sessions with the CaImAn register_multisession tool on\n    IDEAS (x/y shifts 10 to 50 pixels, at most 10 pixels between matched centroids, maximum\n    footprint disjunction 0.7); CSp cells matched in at least 3 sessions, each with its category\n    from the peri-event analysis of that session (Methods, Longitudinal registration; Fig. 5C-D).\n    The denominator is open; the readings are (a) all CSp cells matched in at least 3 sessions, the\n    numerator those up (or down) in at least 3 of them; (b) the same cells, numerator those up (or\n    down) in every session where they were matched; (c) as (a), with the denominator the matched\n    cells that were up (or down) in at least one session. Reproduced when, under one reading, both\n    control percentages are within tolerance and no MitoPark cell meets the rule; partially\n    reproduced when the MitoPark count is zero and the control percentages are above zero but out\n    of tolerance.\n  depends_on:\n  - fig4l-csp-fewer-modulated\n- id: fig5-fleiss-kappa\n  statement: The temporal stability of CSp neurons' modulation categories from 14 to 20 weeks had a\n    Fleiss kappa of 0.27 in control mice (weak but detectable) and 0.1 in MitoPark mice (no\n    reliable stability).\n  source: Results, Longitudinal stability of movement encoding by individual neurons in M1,\n    paragraph 2\n  quote: We found a Fleiss Kappa of 0.27 for CSp neurons in the control group between 14 and 20\n    weeks, i.e., weak but detectable temporal stability. In MitoPark mice, the Fleiss kappa for CSp\n    neurons was 0.1 between 14 and 20 weeks, indicating no reliable temporal stability\n  expected:\n  - quantity: Fleiss kappa, control CSp neurons\n    value: 0.27\n    tolerance: 0.027\n  - quantity: Fleiss kappa, MitoPark CSp neurons\n    value: 0.1\n    tolerance: 0.01\n  criterion: Tracked CSp cells as in fig5-stable-csp-fraction, pooled over the mice of a group, as\n    a cells by sessions (14, 16, 18, 20 weeks) matrix of categories -1, 0, 1, with the timepoints\n    as raters. Which cells enter is open; the readings are (a) cells with a category at all four\n    sessions, as cohen_kappa_within_group.mlx computes (complete cases); (b) Fleiss kappa\n    generalised to an unequal number of ratings, over cells matched in at least 3 sessions\n    (Methods, \"matching cells across at least 3 sessions\"; \"Only cells with non-missing\n    categorical assignments were included\"). Reproduced when, under one reading, both values are\n    within tolerance; partially reproduced when the control value exceeds the MitoPark value and\n    falls in the \"fair\" band (0.21 to 0.41) and the MitoPark value in the \"slight\" band (below\n    0.21), the bands of the paper's code.\n  depends_on:\n  - fig5-stable-csp-fraction\n- id: fig6-seven-functional-clusters\n  statement: Spectral clustering of grasp-aligned activity profiles divided M1 pyramidal neurons\n    into 7 functional clusters with distinct temporal dynamics, present in both control and\n    MitoPark mice.\n  source: Figure 6A; Supplementary Figure 5A-D; Results, Population encoding of movement by M1\n    neurons is impaired in Parkinsonism, paragraph 1\n  quote: Based on their distinct temporal dynamics, cortical pyramidal neurons can be categorized\n    into 7 functional subpopulations (referred to as clusters hereinafter) in both control and\n    MitoPark mice\n  expected:\n    quantity: number of clusters\n    value: 7\n    tolerance: 0\n  criterion: The pipeline of spectral_clustering_allages.mlx as in the opening comment, on all\n    accepted cells of all mice, groups, cell types and ages, each cell's denoised trace averaged\n    over isolated reaches from -1 to +1 s around grasp onset (Methods, Spectral clustering\n    analysis). The Methods choose the number of clusters by the silhouette score; the code computes\n    the silhouette over K = 2 to 10 and then fixes K = 7. Reproduced when the silhouette maximum\n    is at K = 7, or when K = 7 lies within 0.01 of the maximum mean silhouette; partially\n    reproduced when it does not, in which case the K = 7 solution of the code is used by the\n    claims that depend on this one. The silhouette curve, the ARI stability and the number of\n    cells of each group in each cluster are reported. Clusters are numbered as the paper's by\n    matching each cluster's mean profile and cell counts to the Source Data Table (Fig. 6B to 6I\n    give per cluster and age the mean AUC and the cell counts of each group).\n- id: supp5e-cluster-modulation-overlap\n  statement: Clusters 2 and 3 overlapped largely with up-modulated neurons, clusters 1, 6 and 7\n    with down-modulated neurons, and all clusters partly with non-modulated neurons.\n  source: Supplementary Figure 5E; Results, Population encoding of movement by M1 neurons is\n    impaired in Parkinsonism, paragraph 2\n  quote: Interestingly, while clusters 2 and 3 overlapped largely with the activity-based\n    up-modulated category, clusters 1, 6, and 7 overlapped with the down-modulated category. All\n    clusters partially overlapped with the non-modulated category\n  criterion: Cluster labels from fig6-seven-functional-clusters, categories from fig4d, pooled over\n    ages, per group (Supp. Fig. 5E). \"Overlapped largely\" is read as (a) more than half of the\n    up-modulated cells fall in clusters 2 and 3 together and more than half of the down-modulated\n    cells in clusters 1, 6 and 7 together, or (b) up-modulated cells are the most frequent modulated\n    category in clusters 2 and 3, and down-modulated cells in clusters 1, 6 and 7. Reproduced when\n    a reading holds in both groups and every cluster contains non-modulated cells.\n  depends_on:\n  - fig6-seven-functional-clusters\n  - fig4d-fewer-modulated-pyramidal\n- id: fig6fi-cluster-proportions\n  statement: The proportions of pyramidal neurons in the 7 clusters stayed relatively consistent\n    across ages in controls but fluctuated in MitoPark mice, giving significant group differences\n    in 4 of the 7 clusters at 20 weeks.\n  source: Figure 6F-I; Results, Population encoding of movement by M1 neurons is impaired in\n    Parkinsonism, paragraph 3\n  quote: In particular, the proportion of pyramidal neurons across different clusters remained\n    relatively consistent in control mice of different ages. In contrast, MitoPark mice exhibited\n    longitudinal fluctuations in these proportions between 14 and 20 weeks, resulting in\n    significant group differences in 4 of 7 clusters at 20 weeks\n  statistics:\n  - about: control against MitoPark proportion of cells in a cluster, at 20 weeks, clusters 1, 2, 3\n      and 6 (Source Data Table, chi-square(1) = 6.544, 7.029, 5.072 and 21.89)\n    test: Chi-square test\n    p: 0.05\n    p_relation: \"<\"\n  expected:\n    quantity: clusters with a significant group difference at 20 weeks\n    value: 4\n    tolerance: 0\n  criterion: Cells and clusters from fig6-seven-functional-clusters. For each cluster and age, a\n    2 x 2 chi-square test without continuity correction of cells in the cluster against cells in\n    other clusters, control against MitoPark, pooled over mice (legend; the Source Data Table's\n    chi-square values have 1 df and match chisq.test with correct = FALSE, as\n    linear_mixed_models.qmd notes), uncorrected; BH across the four ages within a cluster is a\n    variant. Reproduced when exactly 4 clusters differ at 20 weeks (p < 0.05), with the matched\n    numbering making them clusters 1, 2, 3 and 6 as in the Source Data Table. The consistency\n    across ages is judged as in the code (spectral_clustering_allages.mlx, section D), Fisher exact\n    tests of each pair of ages within a group and cluster, BH over all of them; that part holds\n    when controls have fewer significant age pairs than MitoPark mice. Partially reproduced when\n    only one of the two parts holds, or when 3 or 5 clusters differ at 20 weeks. The binomial mixed\n    models of linear_mixed_models.qmd (Figures 6F to 6I) are reported as a variant.\n  depends_on:\n  - fig6-seven-functional-clusters\n- id: fig7a-reach-decoding-accurate\n  statement: A binomial logistic regression on population activity reliably distinguished reach\n    from non-reach segments in all mice and ages, with consistently high balanced accuracy.\n  source: Figure 7A; Supplementary Figure 6B; Results, Population encoding of movement by M1\n    neurons is impaired in Parkinsonism, paragraph 4\n  quote: This model reliably distinguished reach from non-reach segments across mice and ages ...\n    as indicated by consistently high balanced accuracy\n  criterion: Per mouse and age, the pipeline of binomial_logistic_regression.mlx as in the opening\n    comment (Methods, Binomial logistic regression), on all accepted cells. Reach segments are 2-s\n    windows around the grasp onset of isolated reaches; non-reach segments are the same number of\n    randomly placed, non-overlapping 2-s windows drawn from periods without reaching, open between\n    (a) the non-reach epochs (at least 30 s without reaches) and (b) any 2-s window that does not\n    overlap a reach segment. Mice with fewer than 5 reaches at any age are excluded, open between\n    excluding the mouse entirely and excluding only that session. Reproduced when the group mean\n    balanced accuracy exceeds 0.5 (chance) at every age and group, and every mouse's balanced\n    accuracy exceeds 0.5; partially reproduced when the group means do but some mice do not. The\n    Source Data Table gives group means 0.75 to 0.83.\n  depends_on:\n  - fig6-seven-functional-clusters\n- id: fig7a-accuracy-no-group-difference\n  statement: Balanced accuracy of reach decoding did not differ between MitoPark mice and controls\n    at any age.\n  source: Figure 7A; Results, Population encoding of movement by M1 neurons is impaired in\n    Parkinsonism, paragraph 5\n  quote: although balanced accuracy in MitoPark mice was comparable to that of controls even as\n    they aged\n  criterion: A claim of absence, judged on the paper's test. Balanced accuracy per mouse and age\n    from fig7a-reach-decoding-accurate; BalancedAccuracy ~ group * age + (1 | mouse), age contrasts\n    with Kenward-Roger df, BH across ages (legend, \"Linear mixed-effects model, followed by\n    Benjamini-Hochberg correction\"; linear_mixed_models.qmd, Figure 7A). Reproduced when no\n    contrast has adjusted p < 0.05; not reproduced when any does. The Source Data Table gives\n    interaction p = 0.9 and adjusted p = 0.45, 0.45, 0.66 and 0.45.\n  depends_on:\n  - fig7a-reach-decoding-accurate\n- id: fig7b-more-pcs-for-85-percent\n  statement: MitoPark population activity needed a significantly larger proportion of principal\n    components than control activity to capture 85% of the variance.\n  source: Figure 7B; Results, Population encoding of movement by M1 neurons is impaired in\n    Parkinsonism, paragraph 5\n  quote: M1 pyramidal neuron activity in MitoPark mice required a significantly larger proportion of\n    principal components to capture 85% of the variance compared with controls\n  statistics:\n  - about: MitoPark against control at each age (Source Data Table, adjusted p = 0.04, 0.002,\n      0.0004 and 0.01; group by age interaction p = 0.47)\n    test: Linear mixed-effects model\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n  criterion: Per mouse and age, from the folds of fig7a-reach-decoding-accurate, the number k of\n    PCs whose cumulative explained variance first reaches 85% on the training fold, as a\n    percentage, averaged over folds. The denominator is not stated; the readings are (a) the number\n    of components pca returns for the training fold (at most the number of training segments minus\n    1) and (b) the number of training segments. PercPC ~ group * age + (1 | mouse), age contrasts\n    with Kenward-Roger df, BH across ages (linear_mixed_models.qmd, Figure 7B). Reproduced, under a\n    reading, when MitoPark is higher at every age with adjusted p < 0.05 at three or more ages, or\n    when the group effect of the model without interaction is significant with MitoPark higher;\n    the per-age contrasts are reported. The Source Data Table's per-mouse values (control about 10\n    to 50%, MitoPark about 30 to 55%) agree with the text, while its summary rows (control 55.9 to\n    72.1, MitoPark 22.1 to 35.8) are reversed; the per-mouse values are the ones to compare with.\n  depends_on:\n  - fig7a-reach-decoding-accurate\n- id: fig7c-cluster-weights-diverge\n  statement: The contributions of the functional clusters to reach decoding (absolute model weights\n    around grasp onset) diverged between MitoPark and control mice, particularly at 18 and 20 weeks.\n  source: Figure 7C; Supplementary Figure 7; Results, Population encoding of movement by M1 neurons\n    is impaired in Parkinsonism, paragraph 6\n  quote: We found divergence in clusters’ contribution to movement decoding between MitoPark mice\n    and littermate controls, particularly at 18 and 20 weeks of age\n  criterion: Per mouse and age, the fold-averaged absolute weight of each cluster at each of the 40\n    time points (fig7a-reach-decoding-accurate). Whether the weights are first divided by their\n    maximum per mouse and cluster is open; the readings are (a) normalised, as the MATLAB script\n    writes them and as the R script's bands clipped to 0 to 1 suggest, and (b) raw. Per age and\n    cluster, a GAMM as in Figure7_CoefficientCurvesAnalysis.R (opening comment). A cluster and age\n    \"diverge\" when (i) the group term has p < 0.05 (the Source Data Table's \"p value (group)\") or,\n    as a second reading, (ii) the pointwise 95% band of the difference curve excludes zero at some\n    time (Supp. Fig. 7). Reproduced, under a reading, when the number of diverging clusters summed\n    over 18 and 20 weeks exceeds that summed over 14 and 16 weeks and at least one cluster diverges\n    at each of 18 and 20 weeks. The Source Data Table gives, under (i), none at 14 weeks, cluster 2\n    at 16 weeks, clusters 2, 3 and 5 at 18 weeks and clusters 1 and 3 at 20 weeks.\n  depends_on:\n  - fig7a-reach-decoding-accurate\n  - fig6-seven-functional-clusters\n- id: supp6a-weight-variability-no-difference\n  statement: The variability of the absolute temporal weights across cross-validation folds was\n    minimal in both groups and did not differ between MitoPark and control mice.\n  source: Supplementary Figure 6A\n  quote: SD of absolute temporal weights across PCA folds, for each mouse, showing minimal\n    variability in both groups, and no statistically significant differences between them\n  criterion: A claim of absence, judged on the paper's test. Per mouse and age, the SD across the 5\n    folds of each cluster's weight at each time point, averaged over time and clusters\n    (binomial_logistic_regression.mlx, stabilityPerCluster, then averaged over clusters; the\n    averaging over clusters is a standard choice the code does not show). Linear mixed model\n    SD ~ group * age + (1 | mouse), age contrasts with Kenward-Roger df, BH across ages (legend).\n    Reproduced when no contrast has adjusted p < 0.05; not reproduced when any does. The Source\n    Data Table gives adjusted p = 0.002 at 18 weeks, against the legend; the result is reported\n    with that note.\n  depends_on:\n  - fig7a-reach-decoding-accurate\n- id: supp1i-striatal-th-loss\n  statement: At the end of recording, MitoPark mice had a large loss of striatal TH\n    immunoreactivity (striatum to cortex ratio 1.17 against 6.14 in controls).\n  source: Supplementary Figure 1I; Results, Decreased cortical neuronal activity during progressive\n    Parkinsonism, paragraph 2\n  quote: Striatal TH quantification. Control = 6.14 ± 0.8, N = 15 mice, MitoPark = 1.17 ± 0.13, N =\n    13 mice, p < 0.0001\n  statistics:\n  - test: Mann-Whitney U test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15 control and 13 MitoPark mice\n  expected:\n  - quantity: striatum to cortex TH ratio, control\n    value: 6.14\n    tolerance: 0.8\n  - quantity: striatum to cortex TH ratio, MitoPark\n    value: 1.17\n    tolerance: 0.13\n  criterion: TH immunofluorescence in the striatum and the cortex of 3 sections per mouse, ratio\n    striatum over cortex averaged per mouse (Methods, Immunofluorescent staining and confocal\n    imaging). The regions measured in ImageJ are not given beyond striatum and cortex; standard\n    choice, the whole dorsal striatum and the overlying cortex in the same section. Tolerances are\n    the legend's SEM. Reproduced when both means are within tolerance and the Mann-Whitney test\n    has p < 0.0001.\n  data: elsewhere\n  where: Zenodo doi:10.5281/zenodo.20213678 (TH images.zip)\n- id: supp1df-lens-position-matched\n  statement: The rostrocaudal, mediolateral and dorsoventral coordinates of the GRIN lens bottoms\n    did not differ between control and MitoPark mice.\n  source: Supplementary Figure 1D-F; Results, Decreased cortical neuronal activity during\n    progressive Parkinsonism, paragraph 2\n  quote: there were no differences in the rostrocaudal, mediolateral, or dorsolateral coordinates of\n    the bottom edges of the GRIN lenses in control and MitoPark mice\n  criterion: A claim of absence. Lens coordinates from histology registered with QuickNII and\n    VisuAlign (Methods). The paper names no test; the readings are (a) a Mann-Whitney U test per\n    coordinate, the test of Supp. Fig. 1I, and (b) an unpaired t-test. Reproduced when no\n    coordinate differs at p < 0.05 under either reading. The registration images are not in\n    version 20213678 of the deposit; the later version 24798336 holds \"confocal images.zip\".\n  data: elsewhere\n  where: Zenodo doi:10.5281/zenodo.24798336 (confocal images.zip)\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/chehade-2026.yaml paper/10.64898-2026.05.29.728524.txt; grep -n "—\|rather" claims/chehade-2026.yaml; python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/chehade-2026.yaml'))
# find ': ' in plain scalars: crude, scan raw lines that are continuation or values
for i,l in enumerate(open('claims/chehade-2026.yaml'),1):
    if l.lstrip().startswith('#'): continue
    s=l.strip()
    m=re.match(r'^(- )?[a-z_]+: (.*)$',s)
    body=m.group(2) if m else s
    if ': ' in body: print(i,l.rstrip())
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('claims/chehade-2026.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),[c['id'] for c in d if c.get('data')=='elsewhere'])"; git status --short
```

```
32 15 32 10 ['supp1i-striatal-th-loss', 'supp1df-lens-position-matched']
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
?? claims/chehade-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/chehade-2026.yaml` and did not commit it. The quote checker reports 32 claims, 32 quotes, 15 statistical values and 0 problems.

**Text read.** The bioRxiv preprint, version 1, from PubMed Central (PMC13252005): main text, Methods, figure legends, Supplement 1 (Key Resource Table) and Supplement 2 (legends for Supplementary Figures 1 to 7). There was no PDF, so I never saw the figures; what each panel shows comes from the text, the legends and the Source Data Table.

**Code and source data read.** Zenodo record doi:10.5281/zenodo.20213678, the version the Key Resource Table cites. I read its 4 MATLAB scripts, 3 R scripts and the summary and statistics rows of the two Source Data workbooks. I did not open its traces, reach timestamps or images. The paper's data-availability DOI (10.5281/zenodo.18295485) now resolves to a later version, 24798336, made for a revised manuscript with a different title. The DANDI description cites that revised title, so the dataset may have been prepared for the revised version, not the text I read.

**Claims.**
- 32 claims, all with quotes and criteria.
- 15 have statistics. Exact p-values are in the text only for the two group effects in Fig. 2N and 2O (p = 0.0003) and for Supp. Fig. 1I (p < 0.0001). Elsewhere I recorded the legend's significance bounds and put the Source Data Table's exact values in the criteria.
- 10 have expected values.
- 2 claims, TH loss and lens position, use data on Zenodo (`data: elsewhere`).

**Details the paper leaves open, with the readings named:**
- **Outlier cut-off for event statistics:** the Methods say outliers were removed by median absolute deviation but give no threshold. Readings: 3 MADs, with 2.5 and 3.5 as variants.
- **What the peri-event shuffle test compares:** (a) the mean over the ±1 s window, or (b) post minus pre.
- **Modulation magnitude:** (a) difference of window means, or (b) the value at +1 s minus the value at −1 s.
- **Variability:** (a) the across-trial SD at each time point, then averaged, or (b) the SD of each trial's pre-grasp mean.
- **Percent reductions:** (a) the ratio of per-cell means, which matches the Source Data numbers, or (b) the model-estimated means.
- **Reach-epoch duration:** mean or total per session.
- **RUSBoost shuffle:** each cell shuffled separately (Methods), or all cells with one permutation (code).
- **Fig. 5 stable fraction:** three possible denominators.
- **Fleiss kappa:** cells present at all four ages (code), or cells present at 3 or more ages.
- **Number of clusters:** the Methods pick it by silhouette score; the code computes the silhouette and then fixes K = 7.
- **Fig. 7 non-reach segments:** drawn from non-reach epochs or from any window clear of reaches. Also whether a mouse with fewer than 5 reaches is dropped entirely or only for that age.
- **Denominator for "proportion of PCs" (Fig. 7B):** not stated.
- **Fig. 7C:** whether the weights are normalised, and whether "divergence" means a significant group term or a difference band that excludes zero.
- **Supp. Fig. 3:** no multiple-comparison correction is named, and the quantile-model code is not in the deposit.
- **Lens coordinates:** no test is named.
- **Legend tests against code:** the legends name chi-square tests for Fig. 4D and 4L; the code fits beta-binomial mixed models. I followed the legends and named the code's models as variants.

**Places where the paper's own numbers do not fit its text:**
- The Source Data Table's summary rows for Fig. 7B put controls above MitoPark, the reverse of the text; its per-mouse values agree with the text, and the criterion compares against those.
- It gives a significant 18-week difference in Supp. Fig. 6A, where the legend says there is none, and one in Supp. Fig. 4D, where the text says there are no robust alterations.
- It lists uncorrected p < 0.05 for IT cells at a few quantiles in Supp. Fig. 3, where the text says no group differences.
- The text says impairment starts at 16 weeks, but the Source Data show that holds only for success rate; the number of reaches does not differ significantly until 18 weeks.

The criteria handle each of these.

**Missing.** Nothing a claim needed is missing from the paper. The paper itself supplies no code for the IDEAS steps (event detection, peri-event classification, denoising) or for the quantile mixed models; the claims take those methods from the Methods text.

## End of run

47 turns, 8 minutes, $4.13 at API prices, result: success.
