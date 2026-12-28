# meng-2026 · claims · run 52110818371

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -120; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2026.117712.txt",
 "limit": 700,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls claims | grep -i meng; grep -ln '^  datasets:' claims/*.yaml | head; ls
```

```
total 8448
drwxr-xr-x  2 runner runner    4096 Dec 27 13:00 .
drwxr-xr-x 20 runner runner    4096 Dec 27 13:00 ..
-rw-r--r--  1 runner runner 3053361 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc1.pdf
-rw-r--r--  1 runner runner   46599 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc2.xlsx
-rw-r--r--  1 runner runner   17120 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc3.xlsx
-rw-r--r--  1 runner runner 5071028 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc4.xlsx
-rw-r--r--  1 runner runner  107607 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc5.xlsx
-rw-r--r--  1 runner runner   27811 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc6.xlsx
-rw-r--r--  1 runner runner   24763 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc7.xlsx
-rw-r--r--  1 runner runner  101554 Dec 27 13:00 10.1016-j.isci.2026.117712.supp-mmc8.xlsx
-rw-r--r--  1 runner runner  169523 Dec 27 13:00 10.1016-j.isci.2026.117712.txt
claims/anderson-2025.yaml
claims/arbabi-2023.yaml
claims/balakrishnan-2025.yaml
claims/carrier-2026.yaml
claims/costabile-2023.yaml
claims/domhof-2021.yaml
claims/du-2026.yaml
claims/fujisawa-2008.yaml
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/meng-2026.yaml; grep -rn "meng-2026\|iisci.2026.117712" papers queue targets --include=* -r | head; python3 - <<'E'
import re
t=open('paper/10.1016-j.isci.2026.117712.txt').read().split('\n')[636:]
# print only lines with > 25 chars or page/supp marks
for i,l in enumerate(t,637):
    if len(l)>25 or l.startswith('===') or l.startswith('####'): print(i,l[:1200])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/johnhongyumeng/Patchseq code && cd code && git log -3 --format='%H %ad %s' && git ls-files | head -200 && du -sh . && cat README*
```

```
ca91850bfbd0ca4b4c764a761e537883a707823a Wed Apr 8 10:16:42 2026 -0400 Add files via upload
43e365cd21257138d54bc0c9aa4f0badb7b3ba75 Fri Sep 26 10:17:20 2025 -0400 Add files via upload
29cc85bf1c6d75eedbc12d21eb2dc1222cc87415 Fri Sep 26 10:15:48 2025 -0400 Update README.md
0106_select_cells.py
0110_patchseq_seurat_qc.Rmd
0111_select_nwb.py
0115_demo_L23_pv_isi_func.ipynb
0304_download_sst_demo_a.sh
0309_pv_AI_loop.sh
AllenAI.py
AllenAI_Loop_PV.py
AllenAI_Loop_SST.py
AllenAI_cell_PV.py
AllenAI_cell_SST.py
AllenAI_ind_PV.py
AllenAI_ind_SST.py
Contamination_score.Rmd
EphysCode/Allen_M1_getrheo_06062025.py
EphysCode/Allen_M1_getrheo_no1stAP_06062025.py
EphysCode/Allen_V1_general_nowaring.py
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
F=paper/10.1016-j.isci.2026.117712.txt; grep -n '^=== \|^#####' $F; python3 - <<'E'
t=open('paper/10.1016-j.isci.2026.117712.txt').read().split('\n')
import re
s=[i for i,l in enumerate(t) if l.startswith('Figure S') and ':' in l[:12]]
for i in s:
    out=[]
    for l in t[i:i+60]:
        if l.startswith('=== '): break
        out.append(l)
    print(i+1,'\n'.join(o for o in out if len(o)>12)); print()
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat EphysCode/Allen_V1_getrheo_09262025.py; wc -l EphysCode/* *.Rmd *.R *.py
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80897f62-9384-4686-98e5-61ea997a8992/tool-results/b98hug9j6.txt

Preview (first 2KB):
# -*- coding: utf-8 -*-
"""
Created on Wed May 28 09:29:02 2025
The script is designed to test the individual cell. Meant to merge into the 
major loop later
@author: yawnt
"""

# use py36, not py3
import pandas as pd
import numpy as np
import seaborn as sns
#import matplotlib
#matplotlib.use('agg')  # shut down the inline figure genreatation, but not in the "plot" pane. Adding a "matplotlibrc" at %USERPROFILE%/.matplotlib to shutdown all the figures.
import matplotlib.pyplot as plt
import scipy.stats as stats
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat Figure_2.Rmd | cut -c1-400
```

````
---
title: "Figure 2"
author: "Yijie"
date: "2025-08-11"
output: html_document
---

Based on Patchseq_data_preparing.Rmd (including data processing, quality control, weighted linear regression, and differential expression analysis) \

```{r}
# violin plot for basic quality control (Seurat)
# V1 pv and sst raw count were merged as V1_pv_sst_count
V1_seurat_object <-  CreateSeuratObject(counts = V1_pv_sst_count, project = "basic_QC", min.cells = 100, min.features = 200)
```

```{r}
V1_vln_nFeature <- VlnPlot(V1_seurat_object, features = "nFeature_RNA", ncol = 1)

V1_vln_nFeature <- V1_vln_nFeature + ggtitle("nFeature_RNA") + 
  xlab(NULL) + scale_x_discrete(labels = NULL) + 
[... 294 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 60,700p EphysCode/Allen_V1_getrheo_09262025.py | cut -c1-220 | head -c 28000
```

```
return A, B

def eval_fit(model_func, params, t):
    vals = [params[name].value for name in model_func.__code__.co_varnames[1:model_func.__code__.co_argcount]]
    return model_func(t, *vals)


def double_exp_func(t,A1,A2,k1,k2,C):
    # A1>0 ,A2 can be both, K1, K2<0 C>0 # k1 is faster. 
    # suggest value for k1 [-20, -100] equals timescale [10 50]ms
    #  k2 [-1, -20] equals timescale [50 to 1000]ms
    return A1*np.exp(-k1*t)+A2*np.exp(-k2*t)+C

def residual_de(params, t, data):  # de for double_exp_func
    A1 = params['A1']
    A2 = params['A2']
    k1 = params['k1']
    k2 = params['k2']
    C  = params['C']
    model = double_exp_func(t, A1, A2, k1, k2, C)
[... 621 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; diff EphysCode/Allen_V1_getrheo_09262025.py EphysCode/Allen_M1_getrheo_06062025.py | cut -c1-200 | head -c 14000; echo =======; diff EphysCode/Allen_M1_getrheo_06062025.py EphysCode/Allen_M1_getrheo_no1stAP_06062025.py | cut -c1-200 | head -c 8000
```

```
34c34
< logging.basicConfig(filename='warningSST.log', level=logging.WARNING)
---
> logging.basicConfig(filename='warningM1all.log', level=logging.WARNING)
145c145,146
< 
---
>     if np.isnan(pvalue_ob):
>         pvalue_ob = 1.0
258d258
< '''
272,273c272
< 
< '''
---
> duration=0.6
276a276
> filename = f'./testoutput/{date_str}_M1_addon.csv'
279,282c279,282
< #All
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cut -c1-220 EphysCode/Allen_V1_general_nowaring.py | head -c 29000
```

```
# -*- coding: utf-8 -*-
"""
Created on Sun Jan 23 16:51:32 2022
Analyze the Allen's data to generate correct AI, and rABC. Just measure for every 
qualified cells. Generate a CSV file as output
Please Notice this code needs to run under py3.6. Some functions are not capatible with 3.8, like spike_df
@author: John
"""

#%% import  

# use py36, not py3
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib
matplotlib.use('agg')  # shut down the inline figure genreatation, but not in the "plot" pane. Adding a "matplotlibrc" at %USERPROFILE%/.matplotlib to shutdown all the figures.
#matplotlib.use('Qt5Agg') # generate the inline figures
import matplotlib.pyplot as plt
import scipy.stats as stats
[... 626 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cut -c1-300 V1_Patchseq_analysis_pipeline.Rmd | head -c 29000
```

````
---
title: "Patch-seq data processing & weighted linear regression & differential expression analysis"
author: "Yijie"
date: "2025-08-11"
output: html_document
---


```{r}
library(Seurat)
library(ggplot2)
library(ggridges)
library(ggExtra)
library(cowplot)
library(stringr)
library(readxl)
library(plotly)
library(htmlwidgets)
library(VennDiagram)
library(cowplot)
[... 224 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code; cut -c1-300 funcs_transcriptomic.R | head -c 29000
```

```
# functions for transcriptomic analysis
library(pheatmap)
library(DESeq2)
library(ggplot2)
library(ggpubr)
library(ggrepel)
library(Rgb)
library(dplyr)
library(stringr)


# sample size before(always known) and after each QC step
## for each T-type (?) & for PV/SST cells -- later when we have different set of parameters
func_sample_size <- function(raw_count, basic_seurat, basic_CS_seurat, meta_pv, meta_sst, group_name = "planA") {
  # raw count: the raw count matrix (data frame), which should also be the input of func_basic_QC
  # basic_count: the output of func_basic_QC, which should be a seurat object with filtered raw count
  # basic_CS: the output of func_SC_QC, which should be a list of colnames (cell id) indicates the cells that passed the basic + CS QC
  
  ss_raw <- ncol(raw_count)
  ss_basic <- ncol(basic_seurat)
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n 'label = \|== \|filter\|quantile\|p.adjust\|weights' Figure_3.Rmd Figure_4.Rmd Figure_5.Rmd Figure_6.Rmd | cut -c1-230 | head -c 29000
```

```
Figure_3.Rmd:37:  if (ephy_name == "AI") { # include HW in the 2th column
Figure_3.Rmd:51:  ind_pv <- which(sub_Ttype_num_trim_ephy_logcpm_df$cell_type == "Pvalb")
Figure_3.Rmd:52:  ind_sst <- which(sub_Ttype_num_trim_ephy_logcpm_df$cell_type == "Sst")
Figure_3.Rmd:63:      i_wlm <- lm(i_ephy ~ i_trim_cpm, weights = sub_Ttype_num_trim_ephy_logcpm_df$sample_size)
Figure_3.Rmd:107:  if(ephy == "AI") {
Figure_3.Rmd:115:  if(ephy == "AI") {
Figure_3.Rmd:116:    gg_df <- gg_df_pre[-which(rownames(gg_df_pre) == "HW"), ]
Figure_3.Rmd:186:              aes(x = gene_index, y = log_p_position, label = sprintf("%.2f", n_log_p)),
Figure_3.Rmd:188:    annotate("text", x = 0.5, y = log_p_position, label = expression(-log[10]~p^"WLR"), 
Figure_3.Rmd:227:  if (ephy == "AI") {
Figure_3.Rmd:235:  if (ephy == "AI") {
Figure_3.Rmd:251:    hw_gene_index <- which(rownames(df_all_ordered) == "HW")
Figure_3.Rmd:300:              aes(x = gene_index, y = log_p_position, label = sprintf("%.2f", n_log_p)),
Figure_3.Rmd:302:    annotate("text", x = 0.5, y = log_p_position, label = expression(-log[10]~p^"WLR"),
Figure_3.Rmd:322:  if (!is.null(hw_gene_index) && length(hw_gene_index) == 1) {
Figure_3.Rmd:323:    vline_df <- data.frame(gene_index = hw_gene_index, label = "HW")
Figure_3.Rmd:330:      annotate("text", x = hw_gene_index, y = y_max-0.5, label = "HW", 
Figure_3.Rmd:377:  if (ephy == "AI") {
Figure_3.Rmd:385:  if (ephy == "AI") {
Figure_3.Rmd:469:  filtered_gene_list <- gene_list[gene_list %in% colnames(Ttype_num_med_df)]
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2146,2371p paper/10.1016-j.isci.2026.117712.txt | cut -c1-1500 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import openpyxl,sys,math
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
ion="HW Kcnc1 Kcnc2 Kcnc3 Kcnc4 Scn1a Scn2a1 Scn3a Scn5a Scn8a Scn9a Scn11a Scn1b Kcnn1 Kcnn2 Kcnn3 Cacna1a Cacna1b Cacna1c Cacna1d Cacna1e Cacna1f Cacna1g Cacna1h Cacna1i Ryr3 Kcnh7 Kcnq5 Kcnip2 Grm1 Syt17 Hcn1 Kcnma1".split()
def sh(n,s): return [r for r in openpyxl.load_workbook(P%n,read_only=True,data_only=True)[s].iter_rows(values_only=True)]
f=lambda v: '%.3g'%v if isinstance(v,float) else str(v)
print('S1'); 
for r in sh(2,'Metadata'): print(r)
for s in ('V1_PVSST_info','V1_excludeOB_info'):
    print(s)
    for r in sh(2,s): print('|'.join(f(v) for v in r[:10]))
print('S3')
for r in sh(4,'Metadata'): print(r)
rows=sh(4,'V1_merged_df'); print(rows[0])
from collections import Counter
print(Counter(r[-1] for r in rows[1:]))
rl=sh(4,'V1_merged_df_limited_info'); print(rl[0]); print(Counter(r[-1] for r in rl[1:]))
for r in rows[1:]:
    if r[0] in ion or r[4] in ion or r[10] in ion: print('|'.join(f(v) for v in r))
print('GO')
for r in sh(5,'Molecular_Function')[:17]: print([f(v) for v in r[1:7]],r[-1])
E
python3 -I $TMPDIR/x.py | cut -c1-330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import openpyxl
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
f=lambda v: '%.3g'%v if isinstance(v,float) else str(v)
for n in (7,8):
    wb=openpyxl.load_workbook(P%n,read_only=True,data_only=True)
    for ws in wb:
        rows=list(ws.iter_rows(values_only=True)); print('##',n,ws.title,len(rows))
        for r in rows[:45 if n==7 else 8]: print('|'.join(f(v) for v in r))
        if n==8:
            for r in rows:
                if any(str(v).upper() in ('KCNC1','SCN1A','SCN1B','KCNQ5','KCNN1','KCNN2','KCNN3','CACNA1C','CACNA1D','CACNA1G','CACNA1E','SCN3A') for v in r[:3]): print('  ','|'.join(f(v) for v in r))
E
python3 -I $TMPDIR/y.py | cut -c1-300 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 20,235p Figure_5.Rmd | cut -c1-260; sed -n 555,740p Figure_5.Rmd | cut -c1-200
```

````
library(VennDiagram)
library(cowplot)
library(xlsx)
library(dplyr)
```

```{r}
source("D:/2022fall/Patch-seq/1207_workflow/workflow_RNA_QC.R")
source("D:/2022fall/Patch-seq/1207_workflow/funcs_transcriptomic.R")
load("Input_Data/1018_contamination_scores.RData")
```

```{r}
# read in rerun e-fitting data for V1 SST and PV, M1 room temp
fitting_M1_roomtemp_raw_df <- read_excel("2025_revision_data/AAAroom_all_06302025.xlsx")[, -c(1,7,8,16)]

# meta data for V1 and M1 cells
metadata_M1_roomtemp <- read.csv("Input_Data/m1_patchseq_meta_data.csv", sep = "\t", check.names = F)
submeta_M1_roomtemp <- metadata_M1_roomtemp[,c("Cell", "RNA family", "RNA type")]

[... 384 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat EphysCode/PieChartforAbundancy.py | cut -c1-200 | head -c 9000; echo; echo ==== ; sed -n 440,720p Figure_3.Rmd | cut -c1-240; echo =====; sed -n 1,130p Figure_4.Rmd | cut -c1-220
```

```
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 26 11:01:32 2025
Calculate the abundancy

@author: yawnt
import os
print(os.getcwd())
"""

import pandas as pd
from statsmodels.stats.multitest import multipletests
import matplotlib.pyplot as plt

dataset_str='AllenV1PV_ephys_mega0701'
# dataset_str='AllenV1SST_ephys_mega0701'
# 
# df = pd.read_excel('AllenV1SST_ehys_mega0623.xlsx', sheet_name='Relevant')

df = pd.read_excel(dataset_str+'.xlsx', sheet_name='Relevant')
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cut -c1-220 workflow_RNA_QC.R | head -c 9000; echo ======; cut -c1-220 Contamination_score.Rmd | head -c 14000; echo; grep -n "svm\|fitcsvm\|SVM" -r . | head; sed -n 640,800p EphysCode/Allen_M1_getrheo_no1stAP_06062025.py | cut -c1-160 | head -c 3000
```

```
<persisted-output>
Output too large (1.4MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80897f62-9384-4686-98e5-61ea997a8992/tool-results/b8q5g0ies.txt

Preview (first 2KB):
# functions for transcriptomic quality control

# library packages
library(Seurat)
library(ggplot2)
library(ggpubr)
library(Rgb)
library(dplyr)
library(DESeq2)
library(stringr)
library(limma)
library(edgeR)




[... 52 more lines not kept]
```

**Agent**

`openpyxl` isn't installed, so I'll read the spreadsheets with a small standard-library reader.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/rx.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as ET
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
def book(p):
    z=zipfile.ZipFile(p); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')): ss.append(''.join(t.text or '' for t in si.iter(N+'t')))
    rel={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out={}
    for s in ET.fromstring(z.read('xl/workbook.xml')).iter(N+'sheet'):
        t=rel[s.get(R+'id')].lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
        rows=[]
        for r in ET.fromstring(z.read(t)).iter(N+'row'):
            d={}
            for c in r:
                col=0
                for ch in re.match('[A-Z]+',c.get('r')).group(): col=col*26+ord(ch)-64
                v=c.find(N+'v')
                if c.get('t')=='s' and v is not None: x=ss[int(v.text)]
                elif c.get('t')=='inlineStr': x=''.join(t.text or '' for t in c.iter(N+'t'))
                elif v is None: x=''
                else:
                    try: x=float(v.text)
                    except: x=v.text
                d[col-1]=x
            rows.append([d.get(i,'') for i in range(max(d)+1)] if d else [])
        out[s.get('name')]=rows
    return out
f=lambda v: ('%.3g'%v if isinstance(v,float) else str(v))
E
cat > $TMPDIR/s/x.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from rx import *
from collections import Counter
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
ion="HW Kcnc1 Kcnc2 Kcnc3 Kcnc4 Scn1a Scn2a1 Scn3a Scn5a Scn8a Scn9a Scn11a Scn1b Kcnn1 Kcnn2 Kcnn3 Cacna1a Cacna1b Cacna1c Cacna1d Cacna1e Cacna1f Cacna1g Cacna1h Cacna1i Ryr3 Kcnh7 Kcnq5 Kcnip2 Grm1 Syt17 Hcn1 Kcnma1 Kcnmb2 Kcnmb4".split()
b=book(P%2)
for s in b:
    print('##',s)
    for r in b[s]: print('|'.join(f(v) for v in r[:10]))
b=book(P%4)
print('S3'); 
for r in b['Metadata']: print(r)
for s in ('V1_merged_df','V1_merged_df_limited_info'):
    print(s,b[s][0]); print(Counter(r[-1] for r in b[s][1:]))
for r in b['V1_merged_df'][1:]:
    if r[0] in ion: print('|'.join(f(v) for i,v in enumerate(r) if i not in (2,)))
for s in ('V1_DEGs','V1_Adap_highly_correlated_genes','V1_HW_highly_correlated_genes'): print(s,len(b[s])-1)
print('GO')
for r in book(P%5)['Molecular_Function'][:17]: print([f(v) for v in r[1:7]],r[-1])
E
python3 -I $TMPDIR/s/x.py $TMPDIR/s | cut -c1-330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/y.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from rx import *
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
for n in (7,8):
    for s,rows in book(P%n).items():
        print('##',n,s,len(rows))
        for r in rows[:50 if n==7 else 6]: print('|'.join(f(v) for v in r))
        if n==8:
            for r in rows:
                if any(str(v).upper() in ('KCNC1','SCN1A','SCN1B','KCNQ5','KCNN1','KCNN2','KCNN3','CACNA1C','CACNA1D','CACNA1G','CACNA1E','SCN3A') for v in r[:3]): print('  ','|'.join(f(v) for v in r))
E
python3 -I $TMPDIR/s/y.py $TMPDIR/s | cut -c1-260 | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n -i "func_CS\b\|func_CS_QC\|threshold\|apply(\|median\|class_markers" Contamination_score.Rmd workflow_RNA_QC.R | cut -c1-200 | head -60; sed -n 640,775p EphysCode/Allen_M1_getrheo_no1stAP_06062025.py | cut -c1-150 | head -60; grep -n "annotate(\"text\"" *.Rmd | grep -v "Figure_[2345]" | cut -c1-200 | head -40; grep -n "expression(R\|lm(\|trim\|mean(" Figure_6.Rmd | cut -c1-200 | head -40
```

```
Contamination_score.Rmd:16:class_markers <- read.csv("class_markers.csv", header = T, check.names = F)
Contamination_score.Rmd:52:micro_pv_cpm <- visp_pv_cpm[rownames(visp_pv_cpm) %in% class_markers$Macrophage, ]
Contamination_score.Rmd:53:micro_sst_cpm <- visp_sst_cpm[rownames(visp_sst_cpm) %in% class_markers$Macrophage, ]
Contamination_score.Rmd:54:micro_micro_cpm <- visp_micro_cpm[rownames(visp_micro_cpm) %in% class_markers$Macrophage, ]
Contamination_score.Rmd:61:# a function to calculate the median of summed log2(CPM+1) of 50 microglia markers
Contamination_score.Rmd:64:func_log_sum_median <- function(cpm_matrix) {
Contamination_score.Rmd:71:  sum_log_cpm <- apply(log_cpm,2,sum)
Contamination_score.Rmd:74:  # median
Contamination_score.Rmd:75:  med_sum_log_cpm <- median(sum_log_cpm)
Contamination_score.Rmd:85:Yao_pv_micro <- func_log_sum_median(micro_pv_cpm)
Contamination_score.Rmd:86:Yao_sst_micro <- func_log_sum_median(micro_sst_cpm)
Contamination_score.Rmd:87:Yao_micro_micro <- func_log_sum_median(micro_micro_cpm)
Contamination_score.Rmd:114:# call func_CS to calculate each cell's "p" parameter -- summed log2(cpm+1) for 50 Microglia markers
Contamination_score.Rmd:138:  cpm_micro <- cpm_matrix[rownames(cpm_matrix) %in% class_markers$Macrophage, ]
Contamination_score.Rmd:144:  p_df["p_micro", ] <- apply(log_cpm_micro,2,sum)
Contamination_score.Rmd:155:func_CS <- function(df_p, cell_type = "PV/SST") {
Contamination_score.Rmd:180:CS_patchseq_pv <- func_CS(p_pv, "PV")
Contamination_score.Rmd:181:CS_patchseq_sst <- func_CS(p_sst, "SST")
workflow_RNA_QC.R:88:  tpm_df <- bind_cols(apply(raw_count_df[rownames(raw_count_df) %in% rownames(raw_count_len_df), ], 2, func_col_TPM))
workflow_RNA_QC.R:142:# function to filter high contaminated cells based on a given threshold
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,glob
n=0
for p in sorted(glob.glob('claims/*.yaml')):
    t=open(p).read()
    if '  datasets:' not in t: continue
    d=yaml.safe_load(t)
    c=[x for x in d['claims'] if 'datasets' not in x]
    if c and n<7:
        n+=1; print(p,len(d['claims']),len(c))
        for x in c[:3]: print('   ',x['id'],x.get('data'),x.get('where'),'|',(x.get('criterion') or '')[-260:])
E
grep -il "hodgkin-huxley\|simulation" claims/*.yaml | head -5; head -60 claims/arbabi-2023.yaml; ls docs
```

**Agent calls Bash**

```bash
for d in 000020 000008; do curl -s -m 60 https://api.dandiarchive.org/api/dandisets/$d/versions/draft/ | python3 -c "import json,sys; j=json.load(sys.stdin); print(j.get('name'),'|',(j.get('description') or '')[:900])"; done; curl -s -m 90 -o $TMPDIR/fig.zip -w '%{http_code} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13676982/supplementaryFiles?includeInlineImage=true"; python3 -c "import zipfile,os;print([ (i.filename,i.file_size) for i in zipfile.ZipFile(os.environ['TMPDIR']+'/fig.zip').infolist()])"
```

```
claims/arbabi-2023.yaml 30 17
    fig1-microglial-markers-in-neurons elsewhere Allen Institute Cell Types Database, Patch-seq transcriptomes of Berg et al. (human, accessed 05/10/2021) and Gouwens et al. (mouse, release v2 of 07/01/2020), with the paper's per-cell scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2 | ove 0) at least five microglial markers exceeds the fraction expressing at least five astrocyte markers. The paper gives no count; the threshold of five markers is a standard choice and the outcome rests on it, so the fractions at one to ten markers are shown.
    fig1-umap-clustering-by-contamination elsewhere Allen Institute Cell Types Database, Berg et al. and Gouwens et al. Patch-seq transcriptomes | at default resolution for human and 0.5 for mouse. The paper judges this by eye. Reproduced when the contamination scores differ between clusters, by a Kruskal-Wallis test at p < 0.05, in each dataset; the test is a standard choice and the outcome rests on it.
    fig1eh-mean-contamination-scores elsewhere the paper's per-cell scores, github.com/keon-arbabi/patch-seq-microglia at bb5c0e2 (output/human_qcMetrics.csv, output/mouse_qcMetrics.csv, output/scala_qcMetrics.csv) | Mean and SD of the scores over the cells of Table 1 (278 Berg, 4,270 Gouwens, 1,329 Scala). Reproduced when all values are within tolerance and the human mean is the highest.
claims/costabile-2023.yaml 35 14
    fig1f-mine-fits-ground-truth elsewhere Not deposited; generated by the paper's simulation code, github.com/haesemeyer/mine_pub at commit 368d756, cnn_fit_test.py | predict, is left out of (b)), and (c) the expanded model's mean r2 for dS1/dt and for at least one nonlinear type (|S1| or T(S2)) is below MINE's by more than 0.2. The 0.2 margin is set here and is not the paper's; results at margins 0.1 and 0.3 are shown too.
    fig2bcd-complexity-scores elsewhere Not deposited; generated by the paper's simulation code, github.com/haesemeyer/mine_pub at commit 368d756,
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 639,726p paper/10.1016-j.isci.2026.117712.txt | tr '\n' ' '; echo; sed -n 727,1520p paper/10.1016-j.isci.2026.117712.txt | grep -n "p *=\|R2\|n *=\|10−\|e−\|%" | head -80; sed -n 1500,2100p paper/10.1016-j.isci.2026.117712.txt | grep -n "p *=\|R2\|n *=\|pclass\|pE\|pI\|%" | head -90
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2026.117712.supp-mmc1.pdf",
 "pages": "4-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2026.117712.supp-mmc1.pdf",
 "pages": "7-8"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2026.117712.supp-mmc1.pdf",
 "pages": "10-12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 300 $TMPDIR/fig.zip; echo; grep -o 'https[^"]*\(gr[0-9]\|\.jpg\)[^"]*' $TMPDIR/fig.zip | sort -u | head -20; (curl -sL -m 25 https://pmc.ncbi.nlm.nih.gov/articles/PMC13676982/ | grep -o 'https://cdn[^"]*jpg' | sort -u | head -12) ; sed -n 142,190p $TMPDIR/code/workflow_RNA_QC.R; sed -n 150,182p $TMPDIR/code/Contamination_score.Rmd
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/z.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from rx import *
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
b=book(P%2)['V1_PVSST_info']
for t in ('Pvalb','Sst'):
    r=[x for x in b[1:] if x[6]==t]; print('V1',t,len(r),'cells',sum(x[2] for x in r),'OB',sum(x[3] for x in r),'ss',sum(x[5] for x in r))
b=book(P%2)['V1_excludeOB_info']
for t in ('Pvalb','Sst','Vip','Sncg','Lamp5'):
    r=[x for x in b[1:] if x[5]==t]; print('exclOB',t,len(r),'n',sum(x[2] for x in r),'OB',sum(x[3] for x in r))
b=book(P%6)['M1_RNA type info']
for t in ('Pvalb','Sst','Pyramidal'):
    r=[x for x in b[1:] if x[6]==t]; print('M1',t,len(r),'cells',sum(x[2] for x in r),'OB',sum(x[3] for x in r),'ss',sum(x[5] for x in r))
E
python3 -I $TMPDIR/s/z.py $TMPDIR/s
```

Result: not kept, because it reads the paper's text.

**Agent**

The main figure images aren't available and the PDF can't be rendered here. I'll map the panel values from the extracted supplement text instead.

**Agent calls Bash**

```bash
F=paper/10.1016-j.isci.2026.117712.txt; for r in 727,903 918,940 951,1173 1184,1343 1357,1410 1421,1472 1490,1615 1624,1791 1803,1954 1963,2064; do echo "## $r"; sed -n ${r}p $F | tr '\n' ' ' | cut -c1-3300; echo; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 60,140p claims/arbabi-2023.yaml; grep -n "Simulat\|simulat" -B3 -A12 claims/alonso-2020.yaml | head -60; python3 - <<'E'
import json,os
p=os.environ['TMPDIR']+'/code/HHmodel/HH_Model_2.ipynb'
n=json.load(open(p)); 
s='\n'.join(''.join(c['source']) for c in n['cells'] if c['cell_type']=='code')
print(len(s)); print(s[:9000])
E
```

```
# Method details used throughout.
# - Contamination score. Methods, Microglial contamination score: (summed log2 CPM of 50 microglia
#   markers in the cell minus the median in dissociated cells of its type) over (the median in
#   reference microglia minus that in its type), floored at 0. The code (1-calculate-qc-metrics.Rmd)
#   uses patchseqtools calculatePatchSeqQCMetrics2 with the Lee et al. markers ("Macrophage" for
#   mouse) and then rescales the scores of each dataset to 0 to 1 (range01), a step the Methods do
#   not state. Claims use the paper's per-cell scores from the code repository at bb5c0e2 (the
#   paper's own values); recomputing them from the Allen counts with the repository's code is a
#   variant.
# - Electrophysiology features. IPFX, failed sweeps dropped (Methods). The settings for the full
#   feature tables are not given; the Methods say "similar to as described previously" (ref. 39).
#   Open, with two readings: (F-a) the settings of 4b-ephys-analysis.ipynb (passed current-clamp
#   long squares; SpikeFeatureExtractor filter = 1; SpikeTrainFeatureExtractor baseline_interval =
#   0.05; LongSquareAnalysis subthresh_min_amp = -100); (F-b) IPFX defaults. The IPFX version is not
#   pinned; the newest is a standard choice. Features come from the rheobase spike (threshold,
#   trough as rheo_trough_v, width) and the hero sweep (adaptation), as in the Methods and
#   4a-ephys-analysis.Rmd.
# - Mixed models of electrophysiology (Methods; 4a-ephys-analysis.Rmd). scale(feature) ~ 1 +
#   score + (1 | t-type) + (1 | donor), plus scale(depth_from_pia_um) for Berg and Scala; input
#   resistance, rheobase and AP width log10-transformed first; score not standardised; lme4 with
[... 367 more lines not kept]
```

**Agent**

The supplement text scrambles which value belongs to which panel, so I'll install a PDF renderer in the temp folder to view those pages.

**Agent calls Bash**

```bash
python3 -m pip install -q --target $TMPDIR/pm pymupdf 2>&1 | tail -2; cat > $TMPDIR/s/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf
d=pymupdf.open('paper/10.1016-j.isci.2026.117712.supp-mmc1.pdf')
for p in (5,7,8,10,11): d[p-1].get_pixmap(dpi=130).save(sys.argv[2]+'/p%d.png'%p)
E
python3 -I $TMPDIR/s/r.py $TMPDIR/pm $TMPDIR && ls $TMPDIR/*.png && echo $TMPDIR
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re
p=os.environ['TMPDIR']+'/code/HHmodel/HH_Model_2.ipynb'
n=json.load(open(p)); 
s='\n'.join('#CELL\n'+''.join(c['source']) for c in n['cells'] if c['cell_type']=='code')
i=s.find('NeuronGroup'); print(s[i-6500:i+3500])
for m in re.finditer('gahp|g_ahp|gAHP|gca|gK *=|gNa *=|gT|gcat',s): 
    if m.start()>i+3500: 
        l=s[s.rfind('\n',0,m.start())+1:s.find('\n',m.start())]; print(l[:160])
E
```

Result: not kept, because it reads the paper's text.

```
}
        if Best_Fitted_de_Result is not None:
            # Extract adaptation parameters from double exponential fit
            Aad_de = Best_Fitted_de_Result.params['A2'].value           
            Kad_de = Best_Fitted_de_Result.params['k2'].value
            C_de = Best_Fitted_de_Result.params['C'].value


            # Evaluate single exponential at first spike time
            eval_init_rate = single_exp_func(t_spike[0], Aad_de, Kad_de, C_de)
            y_fit =  single_exp_func(t_axis*1000, Aad_de, Kad_de, C_de)


            # OBrate_rec = initial_rate - predicted_rate_from_adaptation_component
            init_rate = FI_vec[0]   # Convert to Hz
            OBrate_rec = init_rate - eval_init_rate
            OBrate_rec_arr[i_sweep] = OBrate_rec


            AI_sweep = 1 - y_fit[-1]/y_fit[0]
[... 244 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json,os,re
n=json.load(open('code/HHmodel/HH_Model_2.ipynb'))
s='\n'.join('#CELL\n'+''.join(c['source']) for c in n['cells'] if c['cell_type']=='code')
for m in re.finditer(r"model_params\[.*\] *=|sim_params\[.*\] *=|'g[A-Za-z]+' *:|g_k *=|g_na *=|g_ahp *=|gCaL_|shift_current *=|Kd|labels",s): 
    l=s[s.rfind('\n',0,m.start())+1:s.find('\n',m.start())]
    if not l.strip().startswith('#'): print(s[:m.start()].count('\n'),l[:150])
E
grep -n "room\|hero\|0.05\|10)" code/EphysCode/Allen_M1_getrheo_no1stAP_06062025.py | tail -5; grep -n "read\|LIP\|trim\|cell_type\|N =" code/Figure_6.Rmd | cut -c1-170 | head -40
```

```
20 rcParams['axes.labelsize'] = 32 
21 rcParams['xtick.labelsize'] = 24
22 rcParams['ytick.labelsize'] = rcParams['xtick.labelsize']
22 rcParams['ytick.labelsize'] = rcParams['xtick.labelsize']
308     ax.set_xticklabels([str(x_param[i]) for i in range(len(x_param))])
309     ax.set_yticklabels([str(y_param[i]) for i in range(len(y_param))])
799 shift_current = 0.0 #0.5 for the holding voltage being > -60mV
806               'gL': 0.1,
811               'gNa': 35,      # Default 35
812               'gK': 9, 
813               'gCaL': 0.1,    # Original 0.5 
814               'gCaT': 0.05,    #0.001 for checking Alan used 0.0075
818               'gAhp': 3,
819               'Kd': 30, 
873     Kd = model_params['Kd']*umolar
873     Kd = model_params['Kd']*umolar
888     Iahp = gAhp*(Ca/(Ca+Kd))*(v-EK): amp
1060 sim_params['init_current'] = init_current
1061 sim_params['num_neurons'] = num_injections
1062 sim_params['max_injcurrent'] = max_injcurrent
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json
n=json.load(open('code/HHmodel/HH_Model_2.ipynb'))
s='\n'.join('#CELL\n'+''.join(c['source']) for c in n['cells'] if c['cell_type']=='code').split('\n')
for a,b in ((1050,1235),(1275,1300),(1376,1412)): print('\n'.join(l[:140] for l in s[a:b] if l.strip() and 'plt.' not in l)); print('-----')
print([l for l in s if 'legit' in l or 'num_spike' in l or 'I_inj' in l][:10])
E
grep -n "enrichGO" -A10 code/Figure_4.Rmd | head -30; sed -n 20,60p code/Figure_6.Rmd | cut -c1-160
```

```
#         plot_current_adapt(current_values, e_info['HW'], e_info['dAdap'], e_info['rheobase_ind']) 
#         f_I(current_values, e_info['FR'])
#     return M, e_info
#CELL
current_values = np.linspace(init_current, max_injcurrent, num_injections)
# #Plot the Traces of an Adapting Neuron
model_params, sim_params = get_default_params()
sim_params['init_current'] = init_current
sim_params['num_neurons'] = num_injections
sim_params['max_injcurrent'] = max_injcurrent
neuron_indices = [num_injections - 1]#, 0]
state_monitor = HH_sim(model_params, sim_params)
M = state_monitor
e_info = get_ephys_properties(M.v/mV, M.t/ms, current_values, [sim_params['T_curr_on'], sim_params['T_curr_off']], \
                              plt_fit = True, curr_trace_idx = neuron_indices[0])
#state_monitor, e_info = HH_sim(model_params, sim_params)#, plt_fit = True, curr_trace_idx = curr_trace_idx)
## This part for debugging.
dAdap_info = e_info['dAdap_plot']
t_scatter = dAdap_info["t_scatter"]
OB_info= e_info['OB_plot']
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "pilot-20" claims/*.yaml | wc -l; cat papers/datasets/arbabi-2023.yaml; grep -n "S1A\|89.6\|189\|1025" paper/10.1016-j.isci.2026.117712.txt | cut -c1-120; python3 -c "
print((1025-189,1604-189))"; python3 -c "import yaml;print(yaml.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent**

I now have what I need from the paper, supplement and code. Next step is writing the claims file.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/gen.py <<'E'
import yaml
class Q(str): pass
yaml.SafeDumper.add_representer(Q,lambda d,x:d.represent_scalar('tag:yaml.org,2002:str',str(x),style='"'))
V,M='000020','000008'
C=[]
def c(id,statement,source,quote,criterion=None,data=None,ds=None,exp=None,stats=None,dep=None,where=None,inferred=None):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    if inferred: d['inferred']=inferred
    if stats: d['statistics']=stats
    if data: d['data']=data
    if where: d['where']=where
    if ds: d['datasets']=[Q(x) for x in ds]
    if dep: d['depends_on']=dep
    if exp: d['expected']=[dict(zip(('quantity','value','tolerance','unit'),e)) for e in exp]
    if criterion: d['criterion']=criterion
    C.append(d)
def s(p,about=None,test='weighted linear regression',rel=None,n=None,stat=None,corr=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
def r2(q,v): return (q,v,round(v*0.1,4))
N31='31 T-types (10 PV, 21 SST; 144 PV and 625 SST cells, Table S1)'
N49='49 T-types (10 PV, 21 SST, 14 VIP, 4 SNCG)'
N52='52 RNA types (9 PV, 18 SST, 25 pyramidal; Table S5)'
WC=('Weighted linear regression over T-types (opening comment, W). Reproduced when {} and R2 is within '
    'tolerance. Partially reproduced when the sign and the p-value hold but R2 is outside tolerance.')
ALLEN='NeMO archive, AIBS_patchseq transcriptome release 20200611 (20200513_Mouse_PatchSeq_Release_count.v2, named in the README of the paper\'s code), with the T-type labels of the Allen metadata of Gouwens et al. 2020'
CODE='Not deposited as data; generated by the paper\'s simulation code, github.com/johnhongyumeng/Patchseq at commit ca91850, HHmodel/HH_Model_2.ipynb'
MAC='CNGB CNP0002035 (Chen et al. macaque cortex transcriptome; also macaque.digital-brain.cn/spatial-omics)'
NOPUB=('The recordings are listed in the key resources table with the identifier N/A and no archive, so the claim is for the '
       'record unless they are found public. ')

# ---- Figure 1
S4T='two-sided t-test'
c('fig1a-sst-adapt-more-than-pv','PV cells show little spike rate adaptation over a 1 s current step, while SST cells show strong adaptation.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 1; Figure 1A; Figure S4G (dAdap)',
  'PV cells show little adaptation over a 1s-long square-pulse injection current, while SST cells show strong adaptation.',
  'dAdap per cell (opening comment, E), PV and SST cells by the T-type labels of Gouwens et al. Figure 1A shows examples; the test is that of Figure S4G, a two-sided t-test between PV and SST cells. Reproduced when mean dAdap is higher in SST with p < 0.0001, the level of the figure\'s four asterisks. Figure S4 leaves out cells with onset bursting (Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 8); the text of Figure 1 does not. Readings (a) all cells passing the electrophysiological criteria, (b) without onset-bursting cells (opening comment, O).',
  'with_labels',[V],stats=[s(0.0001,'dAdap, PV against SST',S4T,'<')])
c('fig1a-sst-wider-spikes-than-pv','PV cells have narrow action potentials and SST cells wider ones.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 1; Figure 1A; Figure S4G (HW)',
  'Furthermore, PV cells show the signature narrow AP waveform, while SST cells show a wider AP waveform',
  'Half-width per cell (opening comment, E), compared between PV and SST cells with the two-sided t-test of Figure S4G. Reproduced when mean HW is larger in SST with p < 0.0001. Readings on onset-bursting cells as in fig1a-sst-adapt-more-than-pv.',
  'with_labels',[V],stats=[s(0.0001,'HW, PV against SST',S4T,'<')])
c('fig1a-dadap-stable-above-1p5-rheobase','The degree of adaptation varies little between sweeps at injected currents above 1.5 times the rheobase.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 2; Figure 1A, third column; Discussion, paragraph 8',
  'After fitting, we compare the firing rate at the end of the 1 s simulation to the initial firing rate dAdap = 1 − f (1)/ f (0), which varies little at high injection current (above 1.5× rheobase',
  'The paper shows this for two example cells and gives no measure. The Methods motivate the rule by the "large variance of dAdap around the rheobase". The measure here is a standard choice and the outcome rests on it. For PV and SST cells with at least two fitted sweeps on each side of 1.5 times rheobase, the standard deviation of dAdap across sweeps above is compared with that across sweeps below, paired over cells. Reproduced when it is lower above 1.5 times rheobase by a two-sided Wilcoxon signed-rank test at p < 0.05. The median standard deviation above the limit is reported.',
  'with_labels',[V])
c('discussion-pv-higher-rheobase','PV interneurons have a much higher rheobase than SST interneurons.',
  'Discussion, paragraph 8','Since PV INs have much higher rheobase values than SST INs, a fixed maximum current injection (e.g., 500 pA) may be sufficient for SSTs but inadequate for PVs',
  'Rheobase is the minimum current that triggers an action potential in the experiment (Methods, Electrophysiological measurements). The paper gives no numbers or test for this statement. Reproduced when the median rheobase of PV cells exceeds that of SST cells with p < 0.05 in a two-sided t-test, the test the paper uses for cell features in Figure S4G. The ratio of the medians is reported, as "much higher" has no stated size.',
  'with_labels',[V])
c('fig1b-hw-dadap-classifier','A linear classifier on half-width and dAdap alone separates PV from SST cells, as defined by multi-gene classification, with 95.3% accuracy.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 3; Figure 1B',
  'Based on HW and dAdap along, a trained classifier achieves an accuracy of 95.3%',
  'Linear support vector machine on HW and dAdap in MATLAB (Methods, Classifier). The code holds no classifier script, so feature scaling and the box constraint are open; readings (i) MATLAB fitcsvm defaults (no standardization, box constraint 1), (ii) the same with standardized features. The accuracy meant is open; readings (a) accuracy on the cells used for training, the figure\'s Accy, (b) the mean test accuracy over 100 random 80/20 splits, the figure\'s <Accy test>. The cells are open; readings (1) all PV and SST cells passing the electrophysiological criteria, (2) those that also pass the transcriptomic quality control (144 PV and 625 SST in Table S1). Reproduced when the accuracy is within tolerance under one reading. The tolerance is 2.8 points, half the gap between this value and the 89.6% of the marker genes that the paper compares it with, since 10% would admit a classifier that calls every cell SST.',
  'with_labels',[V],exp=[('accuracy of the classifier on HW and dAdap',95.3,2.8,'%')])
c('figs1a-marker-gene-agreement','Classification by the single marker genes Pvalb and Sst agrees with the multi-gene classification for 89.6% of cells, with 189 cells positive for both markers.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 3; Figure S1A',
  'we identified a significant population of Pvalb +/ Sst + cells, resulting in an 89.6% agreement with the multi-gene classification',
  'log2(CPM + 1) of Pvalb and Sst in the V1 PV and SST cells, each marker thresholded at the 20th percentile of its distribution (Results; Figure S1A legend gives 4.49 and 8.97). The cells pooled for the percentile and the scoring are open. For double-positive cells the readings are (a) counted as errors, (b) counted as correct when the matching marker is among the two; double-negative cells are errors in both. For the cells, (i) all PV and SST cells of the count matrix, (ii) those passing quality control. Reproduced when agreement and the three counts are within tolerance under one combination.',
  'elsewhere',where=ALLEN,exp=[('agreement of marker-gene with multi-gene classification',89.62,2.8,'%'),('Pvalb+ cells',1025,102.5,'cells'),('Sst+ cells',1604,160.4,'cells'),('Pvalb+/Sst+ cells',189,18.9,'cells')])
c('fig1b-classifier-better-than-markers','The classifier on half-width and dAdap agrees better with the multi-gene classification than classification by the marker genes does.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 3',
  'This suggests that a classifier based on HW and dAdap is better aligned with the multi-gene classification than one based on the conventional marker genes.',
  'The paper compares the two percentages and reports no test. Reproduced when the accuracy found for fig1b-hw-dadap-classifier exceeds the agreement found for figs1a-marker-gene-agreement. The comparison on the same cells is shown as a variant, as the paper does not say that its two numbers share their cells.',
  'with_inputs',[V],dep=['fig1b-hw-dadap-classifier','figs1a-marker-gene-agreement'])
c('figs1b-no-laminar-difference','The accuracy of the classification by half-width and dAdap does not differ between layers.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 3; Figure S1B',
  'In addition, we did not find a significant difference in classification accuracy when considering laminar differences',
  'A claim of absence with no test named in the paper or its code. Figure S1B shows V1 layer 2/3 and layer 5. The test here is a standard choice and the outcome rests on it, a chi-squared test at p < 0.05 of correct against incorrect cells by layer. Readings (a) the classifier trained on all layers and scored by layer, (b) a classifier trained in each layer. Reproduced when the test finds no difference between layers 2/3 and 5. Accuracy by layer is reported either way.',
  'with_labels',[V],dep=['fig1b-hw-dadap-classifier'])
c('figs1c-classifier-transfers-to-s1','The classifier trained on V1 reaches 86.4% accuracy on PV and SST cells of layer 2/3 of mouse somatosensory cortex, and 91.4% once low-confidence cells are left out.',
  'Results, Spike rate adaptation and spike width are correlated in PV and SST interneurons, paragraph 3; Figure S1C',
  'our trained classifier from V1 achieves a 86.4% accuracy on a PV/SST dataset collected from L2/3 of the somatosensory area in mice',
  NOPUB+'The V1 classifier is applied unchanged to 16 PV and 21 SST cells. Low-confidence cells lie between the 95% posterior-probability curves of the two-component Gaussian mixture model (Methods, Classifier). Reproduced when both accuracies are within tolerance.',
  'dataset',dep=['fig1b-hw-dadap-classifier'],exp=[('accuracy on S1 cells',86.36,8.6,'%'),('accuracy on S1 cells without low-confidence cells',91.43,9.1,'%')])
# ---- Figure 2
c('fig2ab-quality-control-yield','About 35% of the V1 cells remain after the transcriptomic and electrophysiological quality control.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 1; Figure 2A and 2B',
  'After all quality control steps, approximately 35% of cells remained.',
  'Cells passing every step of the opening comment (Q and E), over the cells at the start. The denominator is open. The code names 888 PV and 1823 SST recordings, and Table S1 sums to 144 PV and 625 SST cells, which is 28% of them. Readings (a) all PV and SST recordings, (b) PV and SST cells with both a recording and a transcriptome, (c) PV and SST cells passing the electrophysiological criteria. Reproduced when one reading is within tolerance.',
  'with_inputs',[V],exp=[('fraction of cells remaining after all quality control',35,3.5,'%')])
c('fig2b-dissociated-cells-uncontaminated','In a reference dataset of dissociated cells every cell has a microglial contamination score below 0.08.',
  'Figure 2B legend','CS distribution from a dissociation-based dataset, 28 where all cells had CS < 0.08.',
  'Contamination score (opening comment, Q) of the PV and SST VISp cells of the reference dataset, as in Contamination_score.Rmd. Reproduced when all scores are below 0.08.',
  'elsewhere',where='GEO GSE185862, NeMO nemo:dat-jb2f34y (Yao et al. mouse dissociated single-cell RNA-seq)')
c('fig2c-kcnc1-hw-single-cell','Across single V1 PV and SST cells, higher expression of Kcnc1 (Kv3.1) goes with a smaller half-width.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 2; Figure 2C; Figure S6A',
  'At the single-cell level, greater expression of Kcnc1 (encoding Kv3.1) is correlated with smaller HW',
  'Unweighted linear regression of HW on log2(CPM + 1) of Kcnc1 over the cells passing quality control (func_sc_ggplot in Figure_2.Rmd). Reproduced when the slope is negative with p < 0.001, the level of Figure S6B for single-cell fits. Figure S6A prints -log10(p) = 50.28 for this gene, reported for comparison.',
  'with_inputs',[V])
c('fig2d-kcnc1-hw-ttype','Across T-types, Kcnc1 expression is strongly and negatively correlated with half-width.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 2; Figure 2D; Table S3',
  'Weighted linear regression (WLR) at the T-type level reveals a strong correlation between Kcnc1 expression and HW',
  WC.format('the slope is negative, p < 0.01'),'with_inputs',[V],exp=[r2('R2 of HW on Kcnc1 across V1 PV and SST T-types',0.76)],
  stats=[s(1.5e-10,n=N31)])
c('figs2e-qc-threshold-robust','The T-type correlation of Kcnc1 with half-width is much the same under no, default and strict quality control of the transcriptomes.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 1; Figure S2E',
  'Threshold variation within a reasonable range yielded qualitatively similar results',
  'The regression of fig2d-kcnc1-hw-ttype with (i) raw data, (ii) more than 6600 genes, more than 6e5 counts and CS below 0.2, (iii) more than 8000 genes, more than 8e5 counts and CS below 0.1 (Figure S2E). The panel prints R2 of 0.79, 0.76 and 0.77. Reproduced when all three have a negative slope with p < 0.01 and the R2 values lie within 0.68 and 0.87, the printed range widened by 10%.',
  'with_inputs',[V],stats=[s(2.2e-11,'first panel of Figure S2E'),s(1.9e-10,'second panel of Figure S2E'),s(8e-11,'third panel of Figure S2E')])
c('fig2e-kcnn2-dadap-none','Expression of Kcnn2 (SK2) is not correlated with dAdap across V1 PV and SST T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 3; Figure 2E; Table S3',
  'Bubble plot of dAdap versus expression of Kcnn2 . The correlation is not significant, which does not agree with H0.',
  'A claim of absence, judged on the paper\'s test, the weighted linear regression over T-types (opening comment, W), at the p < 0.01 line of Figure 3. Reproduced when p is 0.01 or more. The slope, R2 (0.06 in the paper) and the result at p < 0.05 are reported.',
  'with_inputs',[V],stats=[s(0.199,n=N31)])
c('fig2g-kv3-manipulation','Knocking out Kv3.2 or blocking Kv3 channels with TEA increases both half-width and dAdap in fast-spiking interneurons.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 4; Figure 2G',
  'Both HW and dAdap increase following Kv3.2 gene knockout or Kv3 channel inhibition using TEA.',
  'A reanalysis of published data from other laboratories. Which values were taken, and how dAdap was derived from them, the paper does not say. Reproduced when mean HW and mean dAdap are both higher after knockout than in wild type and after TEA than before it. The figure shows means with SEM and no test.',
  'elsewhere',where='Published values of Lau et al. (reference 29) and Erisir et al. (reference 33); the paper names no archive or identifier')
c('fig2h-hw-dadap-ttype','Half-width and dAdap are positively correlated across V1 PV and SST T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 4; Figure 2H; Figure_2.Rmd',
  'HW and dAdap are significantly correlated across SST and PV T-types',
  WC.format('the slope is positive, p < 0.01')+' The value of R2 is the annotation of the panel in Figure_2.Rmd, which also gives p = 1.0e-3 and slope 0.89; no text of the paper prints them. The T-type means are of the cells that pass the transcriptomic quality control; the same fit over all cells passing the electrophysiological criteria, which needs no transcriptome, is a variant.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on HW across V1 PV and SST T-types',0.32)])
c('fig2i-kcnc1-dadap','Kcnc1 expression is negatively correlated with dAdap across V1 PV and SST T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 4; Figure S5E; Table S3',
  'Kcnc1 (encodes Kv3.1) is also significantly correlated with dAdap',
  WC.format('the slope is negative, p < 0.01')+' The text cites Figure 2I, whose legend names Cacna1b (fig2i-cacna1b-dadap). Table S3 gives R2 = 0.370 and Figure S5E prints 0.4; the table is used and both lie within the tolerance.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on Kcnc1 across V1 PV and SST T-types',0.37)],stats=[s(2.8e-4,n=N31)])
c('fig2i-cacna1b-dadap','Cacna1b (Cav2.2, a high-voltage-activated calcium channel) expression is positively correlated with dAdap across V1 PV and SST T-types.',
  'Figure 2I legend; Table S3','Bubble plot of dAdap versus expression of Cacna1b .',
  WC.format('the slope is positive, p < 0.01'),'with_inputs',[V],exp=[r2('R2 of dAdap on Cacna1b across V1 PV and SST T-types',0.33)],stats=[s(7.18e-4,n=N31)])
c('fig2l-onset-bursting-abundance','About 10% of V1 SST cells show onset bursting, against 1.1% of PV cells.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 5; Figure 2L',
  'Approximately 10% of SST cells exhibit OB, whereas only a few PV cells (1.1%) do',
  'Fraction of cells with the onset-bursting feature (opening comment, O) among the cells passing the electrophysiological criteria, by cell type; no transcriptomic quality control (Table S1 lists 277 PV and 1145 SST cells examined). Correction across cells within each cell type, as PieChartforAbundancy.py does for the pie charts; within each T-type is a variant. Reproduced when both fractions are within tolerance. Partially reproduced when the SST fraction is higher than the PV fraction by a chi-squared test at p < 0.05 (a standard choice, the paper gives no test) but a value is outside tolerance. The PV tolerance is one cell of 277, 0.4 points, as 10% is less than one cell.',
  'with_labels',[V],exp=[('SST cells with onset bursting',10,1,'%'),('PV cells with onset bursting',1.1,0.4,'%')])
c('figs3e-onset-bursting-ttypes','Onset-bursting SST cells are concentrated in particular T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 5; Figure S3E; Table S1',
  'These OB-positive SST cells are enriched in specific T-types',
  'Fraction of onset-bursting cells per SST T-type, corrected within each T-type (Methods; PieChartforAbundancy.py). Table S1 gives 21 of 46 cells for Sst Myh8 Etv1, 13 of 30 for Sst Nr2f2 Necab1 and 10 of 24 for Sst Nts, the only SST T-types above one third, the limit the Figure S6 legend uses. Reproduced when these three have the three highest fractions among SST T-types with at least 10 cells and each is above one third. Partially reproduced when two of them do. The limit of 10 cells is a standard choice that leaves out types where one cell moves the fraction by more than 10 points.',
  'with_labels',[V],dep=['fig2l-onset-bursting-abundance'])
c('fig2m-cacna1g-dadap','Cacna1g (Cav3.1, a low-voltage-activated calcium channel) is expressed more in SST than in PV cells and is positively correlated with dAdap across T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 5; Figure 2M; Table S3',
  'SST T-types express more Cacna1g (encoding LVA T-type Ca channel) than PV T-types',
  WC.format('the slope is positive, p < 0.01, Cacna1g is higher in SST by the DESeq2 test (opening comment, D)'),
  'with_inputs',[V],exp=[r2('R2 of dAdap on Cacna1g across V1 PV and SST T-types',0.53),('log2 fold change of Cacna1g, SST over PV',1.99,0.2)],stats=[s(3.29e-6,'dAdap on Cacna1g',n=N31),s(2.37e-60,'Cacna1g, SST against PV','DESeq2 Wald test',corr='Benjamini-Hochberg')])
c('fig2-chandelier-v1','Among V1 PV T-types, Pvalb Vipr2 (chandelier cells) has elevated dAdap and strong Cacna1g expression, and includes a cell with onset bursting.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 7; Figure 2H and 2M; Table S1',
  'Among the T-types, Pvalb Vipr2 , which corresponds to chandelier cells, shows elevated dAdap ... This T-type also displays strong Cacna1g expression ( Figure 2 M) and includes a cell exhibiting the OB feature',
  'Reproduced when Pvalb Vipr2 has the highest trimmed-mean dAdap and the highest Cacna1g of the ten PV T-types and at least one onset-bursting cell. Partially reproduced when two of the three hold. Only one Pvalb Vipr2 cell passes all quality control in Table S1 (dAdap 0.468), so the dAdap and onset-bursting parts are also shown for every cell of the type that passes the electrophysiological criteria. Table S1 is not consistent on onset bursting, with 0 of 37 cells in one sheet and 2 of 13 in the other.',
  'with_inputs',[V])
c('figs4a-f-four-subtypes','With VIP and SNCG interneurons added to PV and SST, half-width, calcium-influx genes and the low-voltage-activated channel gene remain correlated with dAdap.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 9; Figure S4A, S4B, S4D to S4F',
  'we found that genes related to upstream calcium influx and LVA Ca channels remained significantly correlated with dAdap, consistent with the conclusions drawn from PV and SST cells alone',
  'Weighted linear regression over PV, SST, VIP and SNCG T-types without onset-bursting cells (Results, paragraph 8; opening comment, W and O). Reproduced when dAdap rises with HW, Cacna1b, Cacna1c and Cacna1g and HW falls with Kcnc1, all at p < 0.05, and the five R2 values are within tolerance. Partially reproduced when all five signs and p-values hold but an R2 does not. The level is 0.05 (Methods, Quantification), as the printed p-values of Cacna1b and Cacna1c are above 0.01. Those two do not fit their R2 values, which over 49 T-types give p near 4e-3 and 2e-3, so an exponent may be misprinted; R2 is used.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on HW, four subtypes',0.35),r2('R2 of HW on Kcnc1, four subtypes',0.64),r2('R2 of dAdap on Cacna1b, four subtypes',0.16),r2('R2 of dAdap on Cacna1c, four subtypes',0.19),r2('R2 of dAdap on Cacna1g, four subtypes',0.42)],
  stats=[s(7.6e-6,'dAdap on HW',n=N49),s(3.9e-12,'HW on Kcnc1',n=N49),s(4.3e-2,'dAdap on Cacna1b',n=N49),s(1.6e-2,'dAdap on Cacna1c',n=N49),s(5.7e-7,'dAdap on Cacna1g',n=N49)])
c('figs4c-kcnn2-four-subtypes-none','Kcnn2 expression is not correlated with dAdap across PV, SST, VIP and SNCG T-types.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 9; Figure S4C',
  'Kcnn2 expression was not broadly correlated with dAdap across all interneurons',
  'A claim of absence, judged on the regression of figs4a-f-four-subtypes at p < 0.05. Reproduced when the slope of dAdap on Kcnn2 is not significant. Slope and R2 (below 0.001 in the paper) are reported.',
  'with_inputs',[V],stats=[s(0.86,n=N49)])
c('figs4i-cge-higher-kcnn2','VIP and SNCG cells express more Kcnn2 than PV and SST cells.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 9; Figure S4I',
  'CGE-derived VIP and SNCG cells showed significantly higher expression of Kcnn2 compared to MGE-derived PV and SST cells',
  'DESeq2 (opening comment, D) of the pooled VIP and SNCG cells against PV cells and against SST cells, as grouped in Figure S4. Reproduced when Kcnn2 is higher in the pooled group in both comparisons with adjusted p < 0.0001, the level of the figure\'s four asterisks.',
  'elsewhere',where=ALLEN,stats=[s(1e-4,'Kcnn2, VIP and SNCG against PV and against SST','DESeq2','<')])
c('figs4g-cge-stronger-dadap','VIP and SNCG interneurons adapt more strongly than PV and SST interneurons.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 9; Figure S4G',
  'CGE-derived INs exhibit stronger dAdap than MGE-derived INs',
  'Two-sided t-test of dAdap per cell, pooled VIP and SNCG against PV and against SST, without onset-bursting cells (Figure S4 legend; Results, paragraph 8). Reproduced when the pooled group is higher in both at p < 0.0001. Partially reproduced when it is higher in both at p < 0.05. The cells are open; readings (a) those that also pass the transcriptomic quality control (38 VIP and 11 SNCG), (b) all passing the electrophysiological criteria.',
  'with_labels',[V],stats=[s(1e-4,'dAdap, VIP and SNCG against PV and against SST',S4T,'<')])
c('figs4-lamp5-exception','LAMP5 interneurons have broader action potentials yet less adaptation than SST, VIP and SNCG interneurons, although they express Kcnn2, Kcnc1 and calcium channel genes at levels like those of VIP and SNCG cells.',
  'Results, dAdap differences are better reflected in the calcium influx related genes, paragraph 10; Figure S4G to S4L',
  'These cells exhibit broader action potentials but reduced dAdap, comparable to that of SST, VIP, and SNCG interneurons ... Despite this, expression levels of Kcnn2 , Kcnc1 , HVA, and LVA Cav channel encoding genes of LAMP5 cells are similar to those of VIP and SNCG cells',
  'The sentence can be read as dAdap reduced against, or comparable to, the other types; the paper\'s conclusion that the profile fits none of its hypotheses, and the four asterisks of Figure S4G, support the first. Two-sided t-tests per cell without onset-bursting cells, LAMP5 against SST and against pooled VIP and SNCG, and DESeq2 for Kcnc1, Kcnn2, Cacna1b, Cacna1c and Cacna1g against pooled VIP and SNCG (marked not significant in Figure S4H to S4L). Reproduced when LAMP5 HW is larger and dAdap lower in both comparisons at p < 0.05 and none of the five genes differs at adjusted p < 0.05. Partially reproduced when only the electrophysiological part holds.',
  'with_inputs',[V])
# ---- Figure 3
c('fig3a-nav-kv3-hw','Of the ion channel genes tested, those of the Nav and Kv3 families are the most strongly correlated with half-width.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 1; Figure 3A; Table S3',
  'For HW ( Figure 3 A), the Nav and Kv3 families showed the strongest correlation, consistent with previous findings.',
  'Weighted regressions of HW on each ion channel gene (list in V1_Patchseq_analysis_pipeline.Rmd; opening comment, W), ranked by p. In Table S3 the five lowest are Kcnc3, Kcnc1, Scn1a, Scn2a1 and Scn1b. Reproduced when the five genes with the lowest p are all of the Nav or Kv3 families and each has p < 0.01. Partially reproduced when at least four are.',
  'with_inputs',[V],stats=[s(4.35e-11,'HW on Kcnc3',n=N31),s(1.54e-10,'HW on Kcnc1',n=N31),s(1.57e-10,'HW on Scn1a',n=N31),s(1.26e-8,'HW on Scn2a1',n=N31),s(4.29e-8,'HW on Scn1b',n=N31)])
c('fig3b-dadap-genes','Half-width-related genes (Nav and Kv3) and several calcium channel genes are significantly correlated with dAdap.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 2; Figure 3B; Table S3',
  'HW-related genes (Nav and Kv3 families; orange), and several Cav channel-encoding genes ( Figure 3 B, purple and pink) are significantly correlated with dAdap',
  'Weighted regressions of dAdap on each ion channel gene (opening comment, W), significant at p < 0.01, the line of Figure 3. In Table S3 the significant genes are Kcnc1, Kcnc2, Kcnc3, Scn1a, Scn2a1, Scn3a, Scn9a, Scn1b, Cacna1b, Cacna1c, Cacna1e and Cacna1g. Reproduced when at least 10 of these 12 are significant with the sign of Table S3 (negative for the Kcnc genes, Scn1a, Scn9a and Scn1b, positive for the others), including at least two calcium channel genes. Partially reproduced for 6 to 9. The counts are set here; the paper names families. The Methods say Figure 3 is adjusted by Benjamini-Hochberg, but the values shown equal the unadjusted p of Table S3; adjusted values are a variant.',
  'with_inputs',[V],stats=[s(1.49e-5,'dAdap on Cacna1e',n=N31),s(3.29e-6,'dAdap on Cacna1g',n=N31),s(5.91e-5,'dAdap on Cacna1c',n=N31),s(3.28e-5,'dAdap on Kcnc3',n=N31),s(1.07e-5,'dAdap on Scn1b',n=N31)])
c('fig3b-no-sk-gene','None of the SK channel genes (Kcnn1, Kcnn2, Kcnn3) is correlated with dAdap across V1 T-types.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 2; Figure 3B; Table S3',
  'However, none of the SK channel-encoding genes show significant correlation with dAdap differences',
  'A claim of absence, judged on the weighted regression over T-types (opening comment, W) at p < 0.01, the line of Figure 3. Reproduced when none of the three genes reaches it. Slopes, R2 and the result at p < 0.05 are reported.',
  'with_inputs',[V],stats=[s(0.113,'dAdap on Kcnn1',n=N31),s(0.199,'dAdap on Kcnn2',n=N31),s(0.56,'dAdap on Kcnn3',n=N31)])
c('fig3b-cacna1a-expressed-not-correlated','Cacna1a is strongly expressed in both PV and SST cells but is not correlated with dAdap.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 2; Figure 3B; Table S3',
  'Cacna1a is strongly expressed in both PV and SST cells ( Figure 3 C). Still, it does not correlate with dAdap',
  'Absence is judged on the weighted regression (opening comment, W) at p < 0.01. "Strongly expressed" has no definition in the paper; the choice here is that mean log2(CPM + 1) of Cacna1a over T-types is above the median of the ion channel genes tested, in PV and in SST. Reproduced when both parts hold. Partially reproduced when only the absence holds.',
  'with_inputs',[V],stats=[s(0.783,'dAdap on Cacna1a',n=N31)])
c('figs5b-two-gene-groups','Ion channel gene expression across T-types falls into two groups, correlated within and anti-correlated between groups, and Kcnn2 and Kcnn3 are anti-correlated.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 1; Figure S5B',
  'we find that the expression levels of several genes are highly correlated across IN T-types and can be approximately separated into two anti-correlated groups',
  'Pearson correlations across V1 PV and SST T-types of the trimmed-mean expression (Figure S5B, "T-type level Pearson Correlation"). Group 1 is Cacna1c, Cacna1e, Cacna1g, Scn2a1 and Scn3a; group 2 is Kcnc1 to Kcnc3, Scn1a, Scn1b and Scn9a (Figure S5 legend). Reproduced when the mean pairwise r is positive within each group and negative between them, at least 90% of single pairs have the expected sign, and r of Kcnn2 with Kcnn3 is negative. The 90% is set here; the paper says "approximately".',
  'with_inputs',[V])
c('figs6-robust-to-onset-bursting','The gene correlations with dAdap persist at the single-cell level and when onset-bursting cells or T-types are left out, and Cacna1g stays significant.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 2; Figure S6',
  'These trends remain consistent when analyzing gene-dAdap correlations at the single-cell level instead of the T-type level ... Interestingly, the LVA Cav gene Cacna1g still shows significant correlation with dAdap even after excluding OB cells and OB-enriched T-types',
  'Three repeats of fig3b-dadap-genes, (i) unweighted regression over single cells at p < 0.001, (ii) T-type regression without onset-bursting cells at p < 0.01, (iii) T-type regression without T-types that have at least one third onset-bursting cells at p < 0.01 (Figure S6 and its legend; the Methods say 20%, a variant). Reproduced when, in each, Cacna1g, Cacna1e, Cacna1c, Kcnc1, Kcnc3, Scn1a and Scn1b are significant with unchanged sign. Partially reproduced when Cacna1g is significant in (ii) and (iii) but another part fails. The SK genes are reported in each; Figure S6B itself marks Kcnn3 as significant over single cells (-log10 p = 4.07).',
  'with_inputs',[V],dep=['fig3b-dadap-genes'])
MR=('Weighted multiple regression over T-types with weights equal to cell counts, full model and the model kept by stepwise AIC selection (Methods, Multi-gene linear regression model; R lm and step with defaults in Figure_3.Rmd). HW is regressed on the Kv3 and Nav genes, dAdap on the Kv3, Nav, HVA Cav and LVA Cav genes and one SK term. The SK term is the summed expression of the family; whether the sum is of CPM before the log or of log values is open (the equation is missing from the text and the code read has no SK term), and both are run. ')
c('fig3c-multigene-models-four-subtypes','Across PV, SST, VIP and SNCG T-types, multi-gene models explain most of the variance of half-width and dAdap, and the automatically selected models have the higher adjusted R2.',
  'Figure 3C legend; Table S2, sheet Fig3C-D',
  'models including all related genes and a class-dependent variable (HW: 80.9%, dAdap: 72.8%; see STAR Methods ). Pink bars: models based on auto-selected genes (HW: 82.1%, dAdap: 77.4%).',
  MR+'Cells with onset bursting are left out (Figure S7 legend). The legend names a class variable, but Table S2 lists none for four subtypes and the table is followed. Reproduced when the four adjusted R2 are within tolerance and the selected model exceeds the full model for both features. Partially reproduced when only the ordering holds.',
  'with_inputs',[V],exp=[('adjusted R2, HW, all genes',80.9,8.1,'%'),('adjusted R2, dAdap, all genes',72.8,7.3,'%'),('adjusted R2, HW, selected genes',82.1,8.2,'%'),('adjusted R2, dAdap, selected genes',77.4,7.7,'%')],
  stats=[s(1.073e-11,'HW, all genes','F test of the weighted multiple regression'),s(5.002e-16,'HW, selected genes','F test of the weighted multiple regression'),s(4.066e-6,'dAdap, all genes','F test of the weighted multiple regression'),s(7.132e-11,'dAdap, selected genes','F test of the weighted multiple regression')])
c('figs7a-multigene-models-pv-sst','Across PV and SST T-types alone, multi-gene models also explain most of the variance, and the cell-type variable is dropped by the automatic selection.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 5; Figure S7A; Table S2, sheet suppFig7A-D',
  'Notably, the continuous cell-type variable is excluded during auto-selection, suggesting minimal cell-type-specific effects in the PV and SST dataset.',
  MR+'The class variable is log2 expression of Sst minus that of Pvalb per T-type (Figure_3.Rmd; Table S2). Onset-bursting cells are kept, as in the sheet V1_PVSST_info of Table S1. Reproduced when the four adjusted R2 are within tolerance and the class variable is dropped from both selected models. Partially reproduced when the class variable is dropped but a value is outside tolerance.',
  'with_inputs',[V],exp=[('adjusted R2, HW, all genes and class',94.1,9.4,'%'),('adjusted R2, dAdap, all genes and class',79.5,8.0,'%'),('adjusted R2, HW, selected genes',95.1,9.5,'%'),('adjusted R2, dAdap, selected genes',87.6,8.8,'%')],
  stats=[s(1.405e-10,'HW, all genes and class','F test of the weighted multiple regression'),s(7.444e-15,'HW, selected genes','F test of the weighted multiple regression'),s(0.003178,'dAdap, all genes and class','F test of the weighted multiple regression'),s(2.878e-7,'dAdap, selected genes','F test of the weighted multiple regression')])
c('tables2-over-90-percent','The candidate gene families together explain over 90% of the variance of half-width and of dAdap.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 4; Table S2',
  'Together, these genes explain over 90% of the variance',
  'Unadjusted R2 of the full models. The sentence does not say which T-types. Table S2 gives 0.9648 (HW) and 0.9386 (dAdap) for PV and SST, and 0.8566 and 0.8527 for the four subtypes, so only the PV and SST models of figs7a-multigene-models-pv-sst can be meant. Reproduced when both R2 of those models are above 0.90.',
  'with_inputs',[V],dep=['figs7a-multigene-models-pv-sst'])
c('fig3d-all-families-contribute','Every gene family kept in the selected models contributes to explaining half-width and dAdap, and the low-voltage-activated calcium channel family contributes least.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 6; Figure 3D; Table S2',
  'This analysis confirms that all included gene families contribute meaningfully to explaining the observed differences in HW and dAdap. Notably, the LVA Ca 2+ family shows the lowest explanatory power',
  'Adjusted partial R2 of each family in the selected four-subtype models, from the residual sums of squares with and without the family (Methods; partial_R2_block in Figure_3.Rmd, whose degrees of freedom count the intercept once more than the Methods; the Methods are followed and the code is a variant). Reproduced when every family is kept with a value above 0, LVA is the lowest for dAdap, and the seven values are within tolerance. Partially reproduced when the first two hold.',
  'with_inputs',[V],dep=['fig3c-multigene-models-four-subtypes'],exp=[r2('adjusted partial R2, HW, Kv3',0.807),r2('adjusted partial R2, HW, Nav',0.2556),r2('adjusted partial R2, dAdap, Kv3',0.5203),r2('adjusted partial R2, dAdap, Nav',0.454),r2('adjusted partial R2, dAdap, HVA Cav',0.5101),r2('adjusted partial R2, dAdap, LVA Cav',0.074),r2('adjusted partial R2, dAdap, SK',0.1679)])
c('figs7-cacna1h-only-lva-gene','Among the low-voltage-activated calcium channel genes only Cacna1h stays in the selected dAdap models, with a small contribution.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 7; Figure S7C and S7E; Table S2',
  'the only gene retained in the auto-selected model is Cacna1h , rather than Cacna1g , and its adjusted partial R 2 is limited, at approximately 0.1',
  'Reproduced when Cacna1h is kept and Cacna1g and Cacna1i are dropped in the selected dAdap models of the four subtypes and of PV and SST, and the adjusted partial R2 of Cacna1h is within tolerance in at least one. Table S2 gives 0.074 and 0.125 for the two models. The tolerance of 0.03 spans both, as the paper says "approximately".',
  'with_inputs',[V],dep=['fig3c-multigene-models-four-subtypes','figs7a-multigene-models-pv-sst'],exp=[('adjusted partial R2 of Cacna1h for dAdap',0.1,0.03)])
c('figs7-sk-coefficient-negative','The SK family stays in the selected dAdap models with a negative coefficient, against what SK channels would do.',
  'Results, dAdap differences are explained by a combination of gene families, paragraph 8; Figure S7D and S7F; Table S2',
  'although the SK gene family remains in the auto-selected model, its regression coefficient is negative in both the four-IN subtype analysis and the PV/SST-only model',
  'Reproduced when the SK term is kept with a negative coefficient in both selected dAdap models. Partially reproduced when that holds in one. Table S2 gives -0.042 and -0.054, with p of the coefficient below.',
  'with_inputs',[V],dep=['fig3c-multigene-models-four-subtypes','figs7a-multigene-models-pv-sst'],stats=[s(1.685798e-2,'SK coefficient, four subtypes','t-test of the regression coefficient'),s(0.0061670325,'SK coefficient, PV and SST','t-test of the regression coefficient')])
# ---- Figure 4
c('fig4a-gene-counts','322 genes differ between PV and SST cells and are correlated with dAdap; 269 of them also correlate with half-width and 53 do not.',
  'Results, Other potential genes, paragraph 1; Figure 4A; Table S3',
  'In total, 322 DEGs are significantly correlated with dAdap; among them, 269 also correlate with HW, while 53 do not.',
  'Differential expression with adjusted p < 0.05 and absolute log2 fold change above 1 (opening comment, D), and weighted regression of dAdap and of HW on every gene. The code calls a gene correlated when its Benjamini-Hochberg FDR is at most 0.05 and R2 is at least 0.2 (V1_Patchseq_analysis_pipeline.Rmd); the Figure 4B legend gives q below 0.05 only. The code is followed for the R2 limit, which the paper does not state, and the version without it is a variant. Reproduced when the three counts are within tolerance.',
  'with_inputs',[V],exp=[('DEGs correlated with dAdap',322,32.2,'genes'),('of these, also correlated with HW',269,26.9,'genes'),('of these, not correlated with HW',53,5.3,'genes')])
c('fig4b-hypothesized-genes-recovered','The unsupervised gene filter recovers the hypothesized genes Kcnc1, Kcnc3, Scn1a and Cacna1g.',
  'Results, Other potential genes, paragraph 3; Figure 4B; Table S3',
  'we identify our hypothesized genes Kcnc1 , Kcnc3 , Scn1a , and Cacna1g , supporting the validity of our unsupervised filtering approach',
  'Reproduced when all four are among the genes selected in fig4a-gene-counts. Partially reproduced when three are.','with_inputs',[V],dep=['fig4a-gene-counts'])
c('fig4c-ryr3','Ryr3 is expressed more in SST cells and is positively correlated with dAdap but not with half-width.',
  'Results, Other potential genes, paragraph 3; Figure 4C; Table S3',
  'Ryr3 , which encodes the type 3 ryanodine receptor, is significantly more expressed in SST cells ( Figure 4 C) and is positively correlated with dAdap, but not with HW',
  'Weighted regressions as in fig4a-gene-counts. Reproduced when the slope on dAdap is positive with FDR below 0.05 and R2 within tolerance, the regression of HW does not meet the paper\'s rule (FDR at most 0.05 and R2 at least 0.2), and Ryr3 is a DEG higher in SST. Partially reproduced when the dAdap part holds and another does not. The HW fit has p = 0.0197, R2 = 0.17 and FDR 0.125 in Table S3.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on Ryr3 across V1 PV and SST T-types',0.58),('log2 fold change of Ryr3, SST over PV',3.68,0.37)],stats=[s(6.32e-7,'dAdap on Ryr3',n=N31),s(3.03e-84,'Ryr3, SST against PV','DESeq2 Wald test',corr='Benjamini-Hochberg')])
c('figs8a-grm1-syt17','Grm1 and Syt17 are correlated with dAdap.',
  'Figure S8A and its legend; Results, Other potential genes, paragraph 3','Grm1 and Syt17 are highly correlated with dAdap.',
  'Weighted regressions (opening comment, W). Reproduced when Grm1 has a positive and Syt17 a negative slope (Table S3), each with p < 0.01 and R2 within tolerance. Partially reproduced when signs and p-values hold but an R2 does not.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on Grm1',0.46),r2('R2 of dAdap on Syt17',0.52)],stats=[s(2.4e-5,'dAdap on Grm1',n=N31),s(4.2e-6,'dAdap on Syt17',n=N31)])
c('fig4d-potassium-genes','Kcnh7, Kcnq5 and Kcnip2 are expressed more in PV cells and are negatively correlated with both half-width and dAdap.',
  'Results, Other potential genes, paragraph 4; Figure 4D; Figure S8B and S8C; Table S3',
  'Kcnh7 , Kcnq5 , and Kcnip2 , which are significantly more expressed in PV cells and negatively correlated with both HW and dAdap',
  'Reproduced when each gene is a DEG higher in PV and has negative slopes on HW and on dAdap at FDR of at most 0.05 with R2 of at least 0.2 (the rule of fig4a-gene-counts), and the three R2 values are within tolerance. Partially reproduced when that holds for two genes, or when only an R2 is outside tolerance.',
  'with_inputs',[V],exp=[r2('R2 of dAdap on Kcnh7',0.64),r2('R2 of dAdap on Kcnq5',0.55),r2('R2 of HW on Kcnip2',0.36)],
  stats=[s(6.51e-8,'dAdap on Kcnh7',n=N31),s(2.1e-6,'dAdap on Kcnq5',n=N31),s(3.8e-4,'HW on Kcnip2',n=N31)])
c('figs8de-bk-genes','The BK alpha-subunit gene Kcnma1 is weakly correlated with half-width and dAdap, and the beta-subunit genes are not consistently correlated with half-width.',
  'Figure S8D and S8E and their legend','encoding the alpha-unit of big-conductance K+ (BK) channel, are weakly correlated with HW and dAdap. (E) Kcnmb2 to Kcnmb4, encoding beta-units of the BK channel, do not consistently correlate with HW.',
  'Weighted regressions (opening comment, W). The panels print p of 0.012 and 0.024 for Kcnma1 (Table S3 assigns the first to dAdap and the second to HW), and Table S3 gives p = 0.858 for Kcnmb2 and 7.17e-6 for Kcnmb4 on HW. Reproduced when Kcnma1 has p < 0.05 with R2 below 0.3 for both features, and at least one of Kcnmb2 to Kcnmb4 has p < 0.05 for HW while at least one does not. The R2 limit for "weakly" is set here.',
  'with_inputs',[V],stats=[s(0.012,'dAdap on Kcnma1',n=N31),s(0.024,'HW on Kcnma1',n=N31)])
c('results-hcn1-differs','Hcn1 is differentially expressed between PV and SST cells, more in PV, with a log2 fold change near one.',
  'Results, Other potential genes, paragraph 5; Table S3','the H-current-encoding gene Hcn1 is significantly differentially expressed between PV and SST cells, although the fold change is close to one',
  'DESeq2 (opening comment, D). "Fold change" is read as its log2, which is -1.18 (SST over PV) in Table S3. Reproduced when the adjusted p is below 0.05 and the value is within tolerance.',
  'elsewhere',where=ALLEN,exp=[('log2 fold change of Hcn1, SST over PV',-1.18,0.12)],stats=[s(3.7e-71,None,'DESeq2 Wald test',corr='Benjamini-Hochberg')])
c('results-sk-accessory-genes-not-degs','Genes for the accessory proteins of the SK channel (calmodulin, CK2, PP2A) are not differentially expressed between PV and SST cells.',
  'Results, Other potential genes, paragraph 6; Table S3','However, the corresponding genes ( Calm1–3 , Csnk2a1 , Csnk2a2 , Csnk2b , Ppp2r1a , Ppr2r1b , Ppp2ca , and Ppp2cb ) are not DEGs',
  'A claim of absence, judged on DESeq2 with the paper\'s rule for a DEG, adjusted p < 0.05 and absolute log2 fold change above 1 (Methods, Differential expression analysis). Reproduced when none of the ten genes meets it. Ppr2r1b is read as Ppp2r1b. Fold changes and adjusted p are reported.',
  'elsewhere',where=ALLEN)
c('fig4e-go-ion-channels','The 322 genes are enriched for ion transmembrane transporter activity, in particular potassium, calcium and sodium channels.',
  'Results, Other potential genes, paragraph 7; Figure 4E; Table S4','reveals enrichment in ion transmembrane transporter activity. Particularly K + , Ca 2+ , and Na + channels, which are consistent with our hypothesis',
  'Over-representation analysis of the genes of fig4a-gene-counts with clusterProfiler enrichGO, molecular function ontology, Benjamini-Hochberg, p cutoff 0.01, q cutoff 0.05 (Methods; Figure_4.Rmd, which passes no background, so the default of all annotated genes). Reproduced when ion channel activity, voltage-gated potassium channel activity and calcium channel activity are enriched at adjusted p < 0.01 and at least 8 of the 15 top terms are channel or ion transporter terms. The count of 8 is set here. The annotation release is not given; the newest is a standard choice.',
  'with_inputs',[V],dep=['fig4a-gene-counts'],stats=[s(1.62e-17,'ion channel activity','over-representation analysis',corr='Benjamini-Hochberg'),s(4.46e-8,'voltage-gated potassium channel activity','over-representation analysis',corr='Benjamini-Hochberg'),s(5.76e-7,'calcium channel activity','over-representation analysis',corr='Benjamini-Hochberg')])
# ---- Figure 5
c('fig5a-m1-hw-dadap','Half-width and dAdap are positively correlated across RNA types in mouse M1, with pyramidal cells included.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 1; Figure 5A; Figure_5.Rmd','A significant correlation between HW and dAdap is observed',
  'Weighted regression over M1 RNA types (opening comment, W and M). Reproduced when the slope is positive with p < 0.01 and R2 is within tolerance. Partially reproduced when only R2 fails. R2 is the panel\'s annotation in Figure_5.Rmd, which also gives p = 1.11e-6 and slope 0.17. The fit over PV and SST types alone (dashed line of the figure) and the fit over all cells passing the electrophysiological criteria, without transcriptomic quality control, are reported.',
  'with_inputs',[M],exp=[r2('R2 of dAdap on HW across M1 RNA types',0.38)])
c('fig5c-m1-no-sk-gene','In M1, dAdap is not correlated with the SK channel genes.',
  'Results, Validation in an M1 patch-seq dataset, paragraphs 2 and 3; Figure 5C and 5G; Table S6',
  'dAdap is not correlated with the SK channel gene Kcnn2 ( Figure 5 C) ... but not with SK channel genes Kcnn1 – Kcnn3',
  'A claim of absence, judged on the weighted regression over RNA types (opening comment, W and M) at p < 0.01, the line of Figure 5G. Reproduced when none of Kcnn1, Kcnn2 and Kcnn3 reaches it. Slopes and R2 are reported, and the result at p < 0.05, where the paper\'s own Kcnn2 value would be significant (negative slope, R2 = 0.10).',
  'with_inputs',[M],stats=[s(0.504,'dAdap on Kcnn1',n=N52),s(0.0195,'dAdap on Kcnn2',n=N52),s(0.436,'dAdap on Kcnn3',n=N52)])
c('fig5d-m1-cacna1g-dadap','In M1, Cacna1g expression is positively correlated with dAdap.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 2; Figure 5D; Table S6; Figure_5.Rmd','but is correlated with HW-related genes and Cav genes, including Cacna1g',
  'Weighted regression over RNA types (opening comment, W and M). Reproduced when the slope is positive with p < 0.01 and R2 is within tolerance. Partially reproduced when only R2 fails. R2 is the panel\'s annotation in Figure_5.Rmd.',
  'with_inputs',[M],exp=[r2('R2 of dAdap on Cacna1g across M1 RNA types',0.31)],stats=[s(2.1e-5,n=N52)])
c('fig5g-m1-dadap-genes','In M1, dAdap is correlated with the half-width-related genes Kcnc1, Kcnc2 and Scn1a and with Cacna1e.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 3; Figure 5G; Table S6','while dAdap correlates with the same HW-related genes and the Cav gene Cacna1g',
  'Weighted regressions over RNA types (opening comment, W and M) at p < 0.01, the line of Figure 5G. Reproduced when Kcnc1, Kcnc2 and Scn1a (the genes the sentence names for HW) have negative slopes and Cacna1e a positive one, all significant. Partially reproduced when three of the four do.',
  'with_inputs',[M],stats=[s(1.02e-6,'dAdap on Kcnc1',n=N52),s(8.62e-4,'dAdap on Kcnc2',n=N52),s(5.07e-3,'dAdap on Scn1a',n=N52),s(9.78e-10,'dAdap on Cacna1e',n=N52)])
c('figs9b-m1-hw-genes','In M1, half-width is correlated with Kcnc1, Kcnc2, Scn1a and Cacna1e.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 3; Figure S9B to S9D; Table S6','HW correlates with known genes such as Kcnc1 , Kcnc2 , and Scn1a',
  'Weighted regressions over RNA types (opening comment, W and M). Reproduced when Kcnc1, Kcnc2 and Scn1a have negative slopes and Cacna1e a positive one, all with p < 0.01, and the two R2 values are within tolerance. Partially reproduced when the signs and p-values hold for at least three genes.',
  'with_inputs',[M],exp=[r2('R2 of HW on Kcnc1 across M1 RNA types',0.48),r2('R2 of HW on Scn1a across M1 RNA types',0.39)],
  stats=[s(1.5e-8,'HW on Kcnc1',n=N52),s(7.4e-7,'HW on Scn1a',n=N52),s(2.51e-8,'HW on Kcnc2',n=N52),s(2.87e-11,'HW on Cacna1e',n=N52)])
c('fig5e-m1-onset-bursting','In M1 some pyramidal, SST and PV cells show onset bursting, and the fraction of PV cells that do is larger than in V1.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 2; Figure 5E and 5F; Table S5','Interestingly, a larger fraction of PV cells displayed OB features compared to the V1 dataset',
  'Onset bursting (opening comment, O and M) by cell type among cells passing the electrophysiological criteria. The text gives no percentages. The expected values are sums over Table S5, 53 of 284 PV, 31 of 249 SST and 46 of 355 pyramidal cells, corrected within each RNA type; correction over each cell type, as for the pie charts, is a variant. Reproduced when the PV fraction is higher in M1 than in V1 (from fig2l-onset-bursting-abundance) and the three fractions are within tolerance. Partially reproduced when only the comparison holds.',
  'with_labels',[V,M],dep=['fig2l-onset-bursting-abundance'],exp=[('PV cells with onset bursting, M1',18.7,1.9,'%'),('SST cells with onset bursting, M1',12.4,1.2,'%'),('pyramidal cells with onset bursting, M1',13.0,1.3,'%')])
c('fig5f-m1-pv-ob-rate-small','The amplitude of the fast component of onset-bursting PV cells in M1 is small.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 2; Figure 5F','although the amplitude of the fast component (measured by OB rate) is relatively small',
  'What it is small against is open. Readings (a) the other M1 cell types, as plotted in Figure 5F, (b) onset-bursting cells of V1, as the sentence compares the datasets. Onset-bursting rate as in the opening comment (O). Reproduced when the median rate of M1 PV cells is below that of M1 SST and of M1 pyramidal cells (a), or below that of V1 SST cells, V1 having about three PV cells with the feature (b). The figure legend warns that the measure has a large variance; the paper gives no test.',
  'with_labels',[V,M],dep=['fig5e-m1-onset-bursting'])
c('results-m1-higher-currents','M1 cells were more often recorded at high multiples of their rheobase than V1 cells.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 2','neurons in the M1 dataset were more commonly recorded at higher depolarizing currents (e.g., four times the rheobase)',
  'The paper offers this as a possible reason and shows no numbers. For each cell, the largest injected step current over the rheobase. Reproduced when the fraction of cells reaching four times rheobase is higher in M1 than in V1 by a chi-squared test at p < 0.05 (a standard choice). Readings for the cells (a) PV, SST and pyramidal in M1 against PV and SST in V1, the cells of the paper\'s analysis, (b) PV cells in both, as the sentence explains a PV difference.',
  'with_labels',[V,M])
c('fig5-m1-chandelier','In M1 the Pvalb Vipr2 type (putative chandelier cells) is enriched for onset bursting and has high Cacna1g expression.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 2; Figure 5D; Table S5','Among them, the Pvalb Vipr2 T-type, putative chandelier cells, is notably enriched in OB features, consistent with its high Cacna1g expression',
  'Table S5 lists the type as Pvalb Vipr2_2 with 5 of 16 onset-bursting cells, against 53 of 284 for all PV cells, and the highest Cacna1g of the nine PV types. Reproduced when its onset-bursting fraction exceeds that of all PV cells and its Cacna1g is the highest of the PV types. Partially reproduced when one holds. The paper gives no test.',
  'with_inputs',[M],dep=['fig5e-m1-onset-bursting'])
CL=('Weighted linear models over M1 RNA types with class E (pyramidal) or I (PV and SST) (Methods, Regression with respect to cell class). The class-driven effect is the ANOVA of the models with and without the gene by class interaction (p_int in the notes of Table S6). The Methods call the p-value adjusted, while the panels print unadjusted values; the unadjusted value is used and the Benjamini-Hochberg value over the ion channel genes is reported. ')
c('figs9e-kcnc1-class-effect','The relation of Kcnc1 to half-width in M1 depends on cell class, being negative in interneurons only.',
  'Results, Validation in an M1 patch-seq dataset, paragraphs 4 and 5; Figure S9E; Table S6','This effect is significant for Kcnc1 in explaining HW differences',
  CL+'Reproduced when the interaction has p < 0.05, the slope is negative with p < 0.05 within I, and it is not significantly negative within E. The printed class p-value, 1.5e-8, equals p_gene of Table S6 (1.46e-8), whose p_int is 4.0e-8; either is far below the threshold.',
  'with_inputs',[M],stats=[s(1.5e-8,'class-driven effect','ANOVA'),s(6.5e-3,'slope within E'),s(8.3e-8,'slope within I')])
c('figs9f-scn1a-class-effect','The relation of Scn1a to half-width in M1 depends on cell class, being negative in interneurons only.',
  'Results, Validation in an M1 patch-seq dataset, paragraphs 4 and 5; Figure S9F; Table S6','when restricting the analysis to either E or I cells alone, this negative correlation persists only within the I population',
  CL+'Reproduced when the interaction has p < 0.05, the slope is negative with p < 0.05 within I, and it is not significantly negative within E.',
  'with_inputs',[M],stats=[s(7.6e-6,'class-driven effect','ANOVA'),s(0.20,'slope within E'),s(2.3e-7,'slope within I')])
c('figs9gh-dadap-class-effects','The relations of Kcnn2 and Cacna1g to dAdap in M1 also depend on cell class.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 5; Figure S9G and S9H; Table S6','Similar effects are observed for Cav and SK channel-encoding genes',
  CL+'Reproduced when the interaction has p < 0.05 for both genes. Partially reproduced when it does for one. Within-class slopes are reported. The values printed on the Kcnn2 panel (class 6.9e-4, E 0.25, I 3.2e-3) are those of Kcnc2 in Table S6; the table gives 0.0364, 0.554 and 5.17e-5 for Kcnn2, and its values are recorded here. The adjusted interaction for Kcnn2 is 0.073 in the table, above 0.05.',
  'with_inputs',[M],stats=[s(0.0364,'Kcnn2, class-driven effect','ANOVA'),s(4.0e-3,'Cacna1g, class-driven effect','ANOVA')])
c('figs10a-kv3-not-within-pyramidal','None of the Kv3 genes explains the half-width differences among M1 pyramidal cells.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 6; Figure S10A','None of the Kv3 genes significantly explains the observed HW variability within this population',
  'A claim of absence, judged on the linear regression of HW on log2(CPM + 1) of Kcnc1 to Kcnc4 over single pyramidal cells (Figure S10A legend) at p < 0.05 (Methods, Quantification). Reproduced when no slope is significant. No values are printed, and whether they were corrected for four tests is open, so both are shown and the uncorrected one decides. The regression over pyramidal RNA types, where Table S6 has Kcnc1 and Kcnc2 significant with p of 6.45e-3 and 1.67e-3, is a variant.',
  'with_inputs',[M])
c('figs10bc-bk-genes-not-negative','BK channel genes show no significant negative correlation with half-width that would explain pyramidal cell differences in M1.',
  'Results, Validation in an M1 patch-seq dataset, paragraph 6; Figure S10B and S10C','our data do not reveal a significant negative correlation between BK channel-encoding genes and HW',
  'A claim of absence. The panels test Kcnma1 and Kcnmb2 to Kcnmb4 by weighted regression over all RNA types and mark cell types by color. Read as printed, over all types, Kcnmb2 has a negative slope with p = 3.3e-9, which the paper does not discuss; the legend limits the conclusion to differences within pyramidal cells. The claim is therefore judged on the same regression over pyramidal types alone at p < 0.05. Reproduced when no gene has a significant negative slope there. The regressions over all types are reported.',
  'with_inputs',[M],stats=[s(0.089,'HW on Kcnma1, all types'),s(3.3e-9,'HW on Kcnmb2, all types'),s(0.91,'HW on Kcnmb3, all types'),s(3.3e-6,'HW on Kcnmb4, all types')])
# ---- Figure 6
c('fig6a-macaque-hw-dadap','Half-width and dAdap are correlated across single macaque neurons from V1, LIP and PFC.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 2; Figure 6A','We first observe a significant correlation between HW and dAdap across individual cells from all three brain areas',
  NOPUB+'Linear regression of dAdap on HW over 50 cells. Reproduced when the slope is positive with p < 0.05. The p-value is on the figure only and was not read.','dataset')
c('fig6b-macaque-interneurons-lower','Within each macaque region, interneurons have a smaller half-width and dAdap than excitatory cells.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 2; Figure 6B','Within each region, both HW and dAdap are consistently lower in interneurons compared to excitatory cells.',
  NOPUB+'Mean HW and dAdap of aspiny and spiny cells per region. Reproduced when both are lower in aspiny cells in V1, LIP and PFC. The paper reports no test for this comparison.','dataset')
c('fig6b-macaque-pfc-against-v1','Half-width is larger in PFC than in V1 for macaque interneurons and rises from V1 to PFC in pyramidal cells, while dAdap is higher in PFC without reaching significance.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 2; Figure 6B','Across regions, HW increases in pyramidal cells from V1 to PFC, and is significantly higher in PFC than in V1 for interneurons ( Figure 6 B). Similarly, dAdap is higher in PFC than in V1 for both pyramidal cells and interneurons, though the difference is not statistically significant',
  NOPUB+'The test is not named; the two-sided t-test of Figure S4 is the nearest in the paper. Reproduced when interneuron HW is larger in PFC at p < 0.05, mean pyramidal HW rises from V1 through LIP to PFC, and mean dAdap is higher in PFC for both types with p of 0.05 or more. The legend of Figure 6B says that PFC interneurons have significantly larger dAdap, against the text; the text is followed.','dataset',
  stats=[s(0.02,'HW, interneurons, PFC against V1','not named',n='13 PFC and 11 V1 interneurons')])
c('fig6cd-macaque-expression-pattern','Across macaque cell types and regions, half-width follows the expression of KCNC1 and SCN1B, and dAdap is not explained by KCNN2 but is associated with KCNC1.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 3; Figure 6C and 6D','HW differences are broadly reflected in the expression of KCNC1 and SCN1B ( Figure 6 C). As in mice, dAdap differences are not explained by KCNN2 but are instead associated with the HW-related gene KCNC1',
  NOPUB+'The transcriptome is public (CNGB CNP0002035). Six points, two cell types by three regions, of mean HW or dAdap against trimmed-mean expression. Reproduced when HW falls with KCNC1 and SCN1B and dAdap falls with KCNC1, and dAdap does not rise with KCNN2. The paper gives no test. The legend of Figure 6D names KCNN2 and CACNA1E, the text KCNN2 and KCNC1.','dataset')
D7='DESeq2 with the "poscounts" size factors on cells of monkey No. 2, PFC against V1 (Methods, Differential expression analysis and study participant details; data from slices across several areas left out). '
c('fig6e-macaque-pyramidal-pfc','In macaque pyramidal cells KCNC1, SCN1A and SCN1B are lower in PFC than in V1, the sodium channel genes by more, while KCNQ5 and the SK genes KCNN2 and KCNN3 are higher.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 4; Figure 6E; Table S7','we find that in pyramidal cells, KCNC1 , SCN1A , and SCN1B all show significant down-regulation in PFC compared to other areas',
  D7+'Values from Table S7, sheet DEseq2_Elist_V1listvsPFCareasli, positive when V1 is higher. Reproduced when the three genes are lower in PFC with q < 0.01 and absolute log2 fold change above 0.4 (Methods), SCN1A and SCN1B change by more than KCNC1, KCNQ5, KCNN2 and KCNN3 are higher in PFC with q < 0.01, and the three values are within tolerance. Partially reproduced when only the directions and q hold. The gene list and the PFC areas pooled are open and are taken from Table S7 (19 genes) and from the area annotation.',
  'elsewhere',where=MAC,exp=[('log2 fold change of KCNC1, V1 over PFC, pyramidal',0.5,0.05),('log2 fold change of SCN1A, V1 over PFC, pyramidal',0.749,0.075),('log2 fold change of SCN1B, V1 over PFC, pyramidal',1.53,0.15)],
  stats=[s(2.79e-20,'KCNC1','DESeq2',corr='Benjamini-Hochberg')])
c('fig6e-macaque-pv-pfc','In macaque PV interneurons KCNC1, SCN1A and SCN1B are lower in PFC than in V1, while the SK genes do not differ.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 5; Figure 6E; Table S7','KCNC1 , SCN1A , and SCN1B (but see SCN3A ) all show significant down-regulation in PV INs in PFC',
  D7+'Values from Table S7, sheet DEseq2_Plist_V1listvsPFCareasli. Reproduced when the three genes are lower in PFC with q < 0.01, none of KCNN1 to KCNN3 has q < 0.01, and the three values are within tolerance. Partially reproduced when only the directions and q hold. SCN1A (0.305) is below the paper\'s fold change limit of 0.4, so only q is required here.',
  'elsewhere',where=MAC,exp=[('log2 fold change of KCNC1, V1 over PFC, PV',0.852,0.085),('log2 fold change of SCN1A, V1 over PFC, PV',0.305,0.031),('log2 fold change of SCN1B, V1 over PFC, PV',1.08,0.11)],
  stats=[s(1.29e-30,'KCNC1','DESeq2',corr='Benjamini-Hochberg'),s(2.72e-20,'SCN1A','DESeq2',corr='Benjamini-Hochberg'),s(1.58e-23,'SCN1B','DESeq2',corr='Benjamini-Hochberg')])
# ---- Figure 7
HH=('Brian2 simulation with the equations and parameters of the Methods (Computational modeling) as coded in HH_Model_2.ipynb, a 1 s step to 2 uA/cm2. ')
HF='dAdap is from the one-exponential fit of the Methods; the notebook takes the slow component of a two-exponential fit, a variant. '
c('fig7bcf-fast-adaptation-holding','In the model, fast adaptation at step onset appears when the holding voltage is below -60 mV and is absent when it is above.',
  'Results, A Hodgkin-Huxley model produces testable predictions, paragraphs 2 and 3; Figure 7B, 7C, 7E and 7F','Our model first predicts that the presence of fast timescale SRA depends on the holding voltage.',
  HH+'Holding current -1 uA/cm2 (below -60 mV) and -0.4 uA/cm2 (above). Instantaneous rate fitted with one and with two exponentials. Reproduced when the fast amplitude is significant (p < 0.05, opening comment, O) at the low holding voltage, and at the high one it is not significant and the two fits coincide (root mean square difference below 1% of the mean rate, a limit set here for "identical").',
  'elsewhere',where=CODE)
c('fig7d-gt-raises-dadap','In the model, raising the conductance of the low-voltage-activated calcium channel raises dAdap at a low holding voltage and has no effect at a high one.',
  'Results, A Hodgkin-Huxley model produces testable predictions, paragraphs 2 and 3; Figure 7D','In this condition, dAdap becomes independent of LVA Ca channel conductance ( g T )',
  HH+HF+'g_CaT from 0 to 0.1 mS/cm2 in 11 steps (the notebook). Reproduced when dAdap rises from the lowest to the highest conductance and in rank order (Spearman r above 0.9) at the low holding voltage, and its range at the high one is below 0.01. Both limits are set here. The text cites Figure 7E for the black line; the legend places it in 7D.',
  'elsewhere',where=CODE)
c('fig7g-nav-block','In the model, lowering the sodium conductance widens the action potential and raises dAdap; lowering the SK conductance as well lowers dAdap and leaves the width unchanged.',
  'Results, A Hodgkin-Huxley model produces testable predictions, paragraph 4; Figure 7G','Insets show HW = [0.42, 0.48, 0.48] and dAdap = [0.43, 0.61, 0.40] for the three conditions, respectively.',
  HH+HF+'g_CaT is 0 and g_K is 15 mS/cm2 in all three conditions, [g_Na, g_AHP] = [35, 3], [25, 3], [25, 2] (Figure 7G legend; the Methods default for g_K is 9). Reproduced when the six values are within tolerance and the directions hold. Partially reproduced when only the directions hold.',
  'elsewhere',where=CODE,exp=[('HW, control',0.42,0.042,'ms'),('HW, reduced g_Na',0.48,0.048,'ms'),('HW, reduced g_Na and g_AHP',0.48,0.048,'ms'),('dAdap, control',0.43,0.043),('dAdap, reduced g_Na',0.61,0.061),('dAdap, reduced g_Na and g_AHP',0.40,0.04)])
c('fig7h-kv3-block','In the model, lowering the Kv3 conductance likewise widens the action potential and raises dAdap, and lowering the SK conductance as well lowers dAdap with little change of width.',
  'Results, A Hodgkin-Huxley model produces testable predictions, paragraph 4; Figure 7H','HW values are (0.42, 0.61, 0.60), respectively; dAdap values are (0.43, 0.71, 0.53), respectively.',
  HH+HF+'g_CaT is 0 and g_Na is 35 mS/cm2, [g_K, g_AHP] = [15, 3], [5, 3], [5, 2] (Figure 7H legend). Reproduced when the six values are within tolerance and the directions hold. Partially reproduced when only the directions hold.',
  'elsewhere',where=CODE,exp=[('HW, control',0.42,0.042,'ms'),('HW, reduced g_K',0.61,0.061,'ms'),('HW, reduced g_K and g_AHP',0.60,0.06,'ms'),('dAdap, control',0.43,0.043),('dAdap, reduced g_K',0.71,0.071),('dAdap, reduced g_K and g_AHP',0.53,0.053)])
c('figs12-gca-moves-dadap-only','In the model, half-width depends on the Kv3 conductance and not on that of the high-voltage-activated calcium channel, while dAdap rises when the first falls or the second rises.',
  'Results, A Hodgkin-Huxley model produces testable predictions, paragraph 5; Figure S12','HW is primarily determined by g K and remains unaffected by changes in g Ca − L ( Figure S12 A), whereas dAdap increases either when g K is reduced or g Ca − L is increased',
  HH+HF+'g_CaT is 0, g_CaL from 0.05 to 0.15 in steps of 0.01 and g_K from 5 to 15 in steps of 1 mS/cm2 (the notebook). Reproduced when the mean range of HW across g_CaL is below 10% of its mean range across g_K, and dAdap rises with g_CaL at every g_K and falls with g_K at every g_CaL from end to end of the grid. The 10% is set here.',
  'elsewhere',where=CODE)

H='''# Claims for Meng, Kang, Lai, Feyerabend, Inoue, Martinez-Trujillo, Rudy & Wang (2026), "Patch-seq
# analysis reveals transcriptomic correlates of neuronal firing rate adaptation across subtypes and
# species", iScience 29, doi:10.1016/j.isci.2026.117712, tested on DANDI:000020 (mouse visual cortex
# Patch-seq) and DANDI:000008 (mouse motor cortex Patch-seq).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, open access JATS from Europe PMC (PMC13676982), with STAR Methods,
# and the supplement, Document S1 (Figures S1 to S12) and Tables S1 to S7. Pages of Figures S4, S6,
# S7, S9 and S10 were also read as images. The main figures were not available as images, so numbers
# printed only on them are taken from Tables S1 to S7 or from the annotations in the figure scripts,
# and each claim says which. The display equations are missing from the text (contamination score,
# regression models, partial R2, the model's current balance); the code supplies them except the SK term.
#
# Code read. github.com/johnhongyumeng/Patchseq at commit ca91850 (2026-04-08). It holds the Python
# scripts for half-width (EphysCode/Allen_V1_general_nowaring.py) and for rheobase, dAdap and onset
# bursting (EphysCode/Allen_V1_getrheo_09262025.py, Allen_M1_getrheo_no1stAP_06062025.py), the pie
# chart script (PieChartforAbundancy.py), R for quality control, contamination, T-type averages,
# regressions and figures (workflow_RNA_QC.R, Contamination_score.Rmd, funcs_transcriptomic.R,
# V1_Patchseq_analysis_pipeline.Rmd, Figure_2.Rmd to Figure_6.Rmd) and the model
# (HHmodel/HH_Model_2.ipynb). It holds no classifier, no half-width script for M1, no SK term in the
# multi-gene models, and none of the input tables its scripts read.
#
# The datasets, from their archive descriptions. DANDI:000020, "Patch-seq recordings from mouse visual
# cortex" (Allen Institute, June 2020). DANDI:000008, "Phenotypic variation within and across
# transcriptomic cell types in mouse motor cortex" (Scala et al.), the intracellular recordings. Both
# are named in the key resources table. They are described as electrophysiology only, so claims that
# also need transcriptomes are with_inputs, claims that need only the published type labels are
# with_labels, and claims on transcriptomes alone are elsewhere. No data file was opened. The paper
# names no version of either dataset.
#
# Data the paper used, as it reports them.
# - V1. Allen Patch-seq of mouse VISp (Gouwens et al. 2020), 4,284 cells, layers 1 to 6b, P45 to P70,
#   34 C; 1 s square current steps. PV, SST, VIP, SNCG and LAMP5 cells by T-type label. The code names
#   888 PV and 1823 SST recordings. Counts are at NeMO (AIBS_patchseq, transcriptome, SMARTseq,
#   processed, analysis, 20200611), with the metadata and file manifest on the Allen Brain Map.
# - M1. Scala et al., 1,329 cells of mouse MOp, layers 1 to 6, P35 to P245, 25 C; the code takes the
#   step as 0.6 s. PV, SST and pyramidal (RNA families ET, IT, CT, NP) cells by RNA type. Counts and
#   metadata are at github.com/berenslab/mini-atlas (m1_patchseq_exon_counts, m1_patchseq_meta_data).
# - Contamination reference. Yao et al. dissociated cells, GEO GSE185862, NeMO nemo:dat-jb2f34y.
# - Not public (identifier N/A). Mouse S1 layer 2/3 recordings (16 PV, 21 SST) and macaque
#   intracellular recordings (247 neurons, 11 animals). Claims on these carry no datasets field.
# - Macaque transcriptome. Chen et al., CNGB CNP0002035, monkey No. 2.
#
# Methods used throughout; the criteria refer to them by letter. Where the Methods and the code
# disagree, the Methods give the main result and the code is a variant (protocol, Reader, step 2).
# (E) Electrophysiology (Methods, Electrophysiological measurements). Long square current steps, failed
#   sweeps dropped (code, ipfx). Detection threshold max(0.8 Vup + 0.2 Vlow, -20) with Vup =
#   min(max V, 0) and Vlow = median V; spikes within 0.5 ms of another left out. Variant (code), Vup =
#   min(max V, 20), Vlow = max(median V, -40), threshold at least 0. Rheobase is the lowest current that
#   triggers a spike. HW is the time above the midpoint between peak and threshold (voltage where dV/dt
#   is 20 mV/ms), with linear interpolation, averaged over all spikes but the first of each sweep, in
#   sweeps with fewer than 40 spikes (code, at most 50 in V1). dAdap = 1 - f(1 s)/f(0), f(t) = a + b
#   exp(-ct) fitted to 1/ISI without the first spike of the sweep, c at most 50 Hz (the V1 script keeps
#   the first spike and fits with lmfit, c from 1 to 50). The sweep is the first above 1.5 times and
#   below 4 times rheobase with the last spike after 0.8 s and at least 10 spikes (the V1 script has no
#   upper limit); a cell without one is left out. Starting values are as in the code (standard choice).
# (O) Onset bursting (Methods). f(t) = a + b1 exp(-c1 t) + b2 exp(-c2 t), c1 above and c2 at most 50 Hz,
#   lmfit; p of b1 from its estimate over its standard error, t distribution. The cell's p is the lowest
#   over its sweeps after Benjamini-Hochberg correction for the number of sweeps, corrected again over
#   cells. A cell has the feature when q < 0.05 and b1 is above 10 Hz. Variant (code), the rate is the
#   first instantaneous rate minus the slow component at the first spike, and V1 has no correction over
#   sweeps. Open, whether all sweeps enter (Methods, "all the recorded sweeps") or those above 1.5
#   times rheobase (code); the Methods are followed and the code is a variant.
# (Q) Transcriptomic quality control (Methods, Quality control). V1 cells with at least 6600 genes and
#   6e5 counts, genes in at least 100 cells, log2(CPM + 1), contamination score below 0.2. The score is
#   (summed log2(CPM + 1) of 50 microglia markers in the cell minus the median of that sum in
#   dissociated cells of its type) over (the median in dissociated microglia minus that in its type),
#   floored at 0 (the equation is missing from the text; Contamination_score.Rmd). The marker list is
#   class_markers.csv, which is not in the repository; the Methods take it from Yao et al. (reference 28).
# (A) T-type averages. Genes in the lowest tenth of expression prevalence are dropped (within each cell
#   type in the code). HW and dAdap are 25% trimmed means over the cells of a T-type; expression is the
#   25% trimmed mean of CPM, then log2(x + 1) (Methods; scale from funcs_transcriptomic.R).
# (W) Weighted linear regression of HW or dAdap on expression over T-types after Q and A, weights the
#   number of cells per T-type (R lm in Figure_2.Rmd). p is that of the slope, unadjusted unless said.
#   Single genes are judged at p < 0.01, the line drawn in Figures 3 and 5.
# (D) Differential expression. DESeq2 on raw counts of the cells passing Q, adjusted p < 0.05 and
#   absolute log2 fold change above 1 (Methods; the code's positive values mean higher in SST).
# (M) M1. The text says "similar quality control". Figure_5.Rmd uses more than 2000 and fewer than 15000
#   genes, 6e5 to 7e6 counts, genes in at least 3 cells, score at most 0.2, "low quality" cells dropped.
#   A 0.6 s step cannot meet the 0.8 s rule of the Methods, and the paper does not say what was done.
#   Readings (M-a) the code, last spike after 0.5 s, at least 6 spikes, dAdap from f(0.6 s); (M-b) the
#   Methods where they can be met, last spike after 0.5 s, at least 10 spikes, dAdap from f(1 s) by
#   extrapolation. M-a is the better supported and both are run.
#
# Tolerances are 10% of the reported value unless the criterion gives a reason. p-values are recorded
# under statistics; those from Tables S1, S3, S4, S6 and S7 and from garbled figure text were confirmed
# by reading, as the checker cannot find them in the text file.
#
# Inconsistencies in the paper, named in the claims they touch: the text and legend of Figure 2I name
# different genes; the p-values of Figure S4D and S4E do not fit their R2; the class p-value of Figure
# S9E is the overall one, and Figure S9G prints the values of Kcnc2; text and legend disagree on
# dAdap in macaque PFC interneurons (Figure 6B); the two sheets of Table S1 disagree on PV cell counts.
# Left out as no finding of its own: Figure S5C (R2 against -log10 p, a mathematical relation).
'''
doc={'schema_version':2,'paper':'doi:10.1016/j.isci.2026.117712','claims':C}
open('claims/meng-2026.yaml','w').write(H+yaml.safe_dump(doc,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/s/gen.py && python tools/claims_check.py claims/meng-2026.yaml paper/10.1016-j.isci.2026.117712.txt; grep -n "—\|[Rr]ather" claims/meng-2026.yaml; awk 'length>104' claims/meng-2026.yaml | head -5
python3 - <<'E'
import math
# p from R2 via t distribution, numeric integration
def p(r,df):
    t=math.sqrt(r*df/(1-r)); c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
    h=.001; return 2*sum(c*(1+(t+(i+.5)*h)**2/df)**(-(df+1)/2)*h for i in range(60000))
for r,n in ((.16,49),(.19,49),(.35,49),(.42,49),(.37,31),(.40,31),(.32,31),(.31,52),(.10,52)): print(r,n,'%.2g'%p(r,n-2))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/s/gen.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("is Cacna1h , rather than Cacna1g , and its adjusted","is Cacna1h ... and its adjusted")
r("where Table S6 has Kcnc1 and Kcnc2 significant with p of 6.45e-3 and 1.67e-3, is a variant","where Table S6 has Kcnc1, Kcnc2 and Kcnc3 significant at 0.05 (p of 6.45e-3, 1.67e-3 and 0.0234), is a variant")
r("c('fig6cd-macaque-expression-pattern'","""c('figs11c-macaque-onset-bursting','A few macaque cells show onset bursting.',
  'Results, Regional transcriptomic and electrophysiological differences across macaque monkey brain regions, paragraph 1; Figure S11C','with a few cells exhibiting OB features',
  NOPUB+'Onset bursting as in the opening comment (O). Figure S11C prints 6.7% of 60 and 11.1% of 45 cells, read as aspiny (left) and spiny (right) from the legend. Reproduced when both fractions are within tolerance.','dataset',
  exp=[('aspiny cells with onset bursting',6.7,0.7,'%'),('spiny cells with onset bursting',11.1,1.1,'%')])
c('fig6cd-macaque-expression-pattern'""")
open(p,'w').write(t)
E
python3 $TMPDIR/s/gen.py; python tools/claims_check.py claims/meng-2026.yaml paper/10.1016-j.isci.2026.117712.txt > $TMPDIR/out.txt; grep -v "VALUE NOT" $TMPDIR/out.txt; grep -c "VALUE NOT" $TMPDIR/out.txt
cat > $TMPDIR/s/v.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); sys.path.insert(0,sys.argv[2])
from rx import *
import yaml,re
P='paper/10.1016-j.isci.2026.117712.supp-mmc%d.xlsx'
nums=[]
for n in (3,4,5,7,8):
    for s,rows in book(P%n).items():
        if n==4 and s!='V1_merged_df': continue
        for r in rows:
            for v in r:
                if isinstance(v,float): nums.append((v,n,s,str(r[0])+'/'+str(r[1 if n!=7 else 2])))
                elif isinstance(v,str) and n==3:
                    for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',v): nums.append((float(x),n,s,'list'))
sup=open('paper/10.1016-j.isci.2026.117712.txt').read().replace('ee−','e-').replace('−','-').replace('e−','e-')
bad=[l.split() for l in open(sys.argv[3]) if l.startswith('VALUE')]
for b in bad:
    v=float(b[-1]); sig=len(re.sub(r'e.*|\.|^0+(\.0*)?','',b[-1]).strip('0')) or 1
    hit=[x for x in nums if x[0]>0 and float('%.*g'%(max(sig,2),x[0]))==v]
    fig=('%g'%v).replace('e-0','e-') in sup
    print(b[-2],v,'FIG' if fig else '', [(h[1],h[3]) for h in hit[:3]] if hit else ('' if fig else 'NONE'))
d=yaml.safe_load(open('claims/meng-2026.yaml'))['claims']
from collections import Counter
print(len(d),'quotes',sum('quote' in c for c in d),'stats',sum('statistics' in c for c in d),'crit',sum('criterion' in c for c in d),'exp',sum('expected' in c for c in d))
print(Counter((c.get('data'),tuple(c.get('datasets',[]))) for c in d))
ids={c['id'] for c in d}; print([x for c in d for x in c.get('depends_on',[]) if x not in ids], len(ids))
E
python3 $TMPDIR/s/v.py $TMPDIR/s . $TMPDIR/out.txt; grep -n "—\|[Rr]ather" claims/meng-2026.yaml; git status --short; sed -n 118,175p claims/meng-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head; git log --oneline -1 -- scripts; ls -la .idea .vscode .mcp.json | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 12:44 scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 12:44 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 12:44 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 12:44 .vscode
```

**Agent**

I wrote `claims/meng-2026.yaml` with 75 claims and did not commit it. All 75 quotes match the paper word for word and the file passes the schema.

The checker still exits non-zero because it cannot find 37 of the 85 statistical values. They are printed only in spreadsheets that are not copied into the text file, or in garbled figure text. I confirmed them against the supplementary tables and figures.

## Text read
- **Paper:** the version of record (Europe PMC, PMC13676982) with STAR Methods, Document S1 (Figures S1 to S12) and Tables S1 to S7.
- **Code:** github.com/johnhongyumeng/Patchseq at commit ca91850.

## Claims

| | Count |
|---|---|
| Claims, all with a quote and a criterion | 75 |
| With statistics | 36 |
| With expected values | 29 |
| Resting on 000020 only | 42 |
| Resting on 000008 only | 11 |
| Resting on both | 3 |
| No `datasets:` field | 19 |

- **Why 19 have no `datasets:` field:** 13 are `elsewhere` (public transcriptomes, published values or the model simulation). The other six rest on recordings that are not public.
- **Transcriptomes:** 44 claims are `with_inputs`, because the archive descriptions present both datasets as electrophysiology only. The 12 `with_labels` claims need only the published cell-type labels.

## Details the paper leaves open
- **M1 sweep rule:** the code uses a 0.6 s current step, so the Methods' rule of a last spike after 0.8 s cannot be met. The readings are the code's rules (0.5 s, 6 spikes, adaptation at 0.6 s) or the Methods' where possible (0.5 s, 10 spikes, extrapolated to 1 s).
- **Classifier:** the readings cover training or test accuracy, which cells are used, and whether features are standardized. The repository has no classifier script.
- **35% of cells remaining:** three denominators are named. Table S1 against the recordings the code lists gives 28%.
- **Marker-gene agreement:** the readings cover how double-positive cells are scored and which cells are pooled.
- **Layer comparison:** no test is named, so a chi-squared test is used as a standard choice. The classifier is trained on all layers or within each layer.
- **SK gene term:** expression is summed either before or after the log.
- **Smaller choices:**
  - whether onset-bursting cells are included (Figure 1A)
  - which VIP and SNCG cells are used (Figure S4G)
  - what the M1 bursting amplitude is "small" against
  - which cells enter the M1 against V1 current comparison
- **Limits set by me:** where the paper gives only words such as "varies little", the criterion says that the limit or test is mine.

## Inconsistencies in the paper, noted in the claims
- The text and legend of Figure 2I name different genes.
- The p-values in Figures S4D and S4E do not fit their R² values.
- The class p-value in Figure S9E equals the overall one in Table S6, and Figure S9G prints the values for Kcnc2.
- The text and legend of Figure 6B disagree on adaptation in macaque PFC interneurons.
- The Kcnn2 result in M1 has p = 0.019, so "not correlated" holds only at the paper's 0.01 line.

## Missing
- **Main figure images:** these were not available, so values printed only on them come from the tables or the figure scripts. The p-value of Figure 6A was not read.
- **Equations:** they are absent from the text. The code supplies them, except for the SK term.
- **Code:** there is no half-width script for M1, and the microglia marker list is not in the repository.
- **Recordings:** the mouse S1 and macaque recordings have no archive identifier.

## End of run

51 turns, 10 minutes, $4.58 at API prices, result: success.
