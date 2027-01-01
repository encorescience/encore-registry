# singh-2018 · claims · run 52940841717

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; head -c 26500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +26501 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -lEi "predict.cs.unm|predictsite|PRED\+CT" claims/*.yaml; echo ---; grep -niE "supplement[a-z]* .*(not (supplied|provided|under|available|read|in)|missing|absent)" claims/*.yaml | head -20; echo ---; cat papers/datasets/singh-2018.yaml 2>/dev/null; ls papers | head; git log --oneline | head -3
for u in http://www.predictsite.com http://predict.cs.unm.edu/downloads.php https://pmc.ncbi.nlm.nih.gov/articles/PMC6524769/ "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6524769/supplementaryFiles"; do echo "== $u"; curl -sL -m 40 -o $TMPDIR/o -w "%{http_code} %{size_download} %{url_effective}\n" "$u"; head -c 300 $TMPDIR/o | strings | head -5; done
```

```
claims/cavanagh-2019.yaml
---
claims/aimon-2019.yaml:10:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aksenov-2026.yaml:633:  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
claims/allen-2026.yaml:965:  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
claims/alonso-2020.yaml:8:# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
claims/arbabi-2023.yaml:14:# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/arsenault-2019.yaml:611:  - Open, figure panels (Figs. 2 to 5, Supplementary Figs. 2 and 4) were not read as images, so the cluster locations shown there were not checked.
claims/asari-2009.yaml:687:  source: Methods, Stimulus design, paragraph 2 (Supplemental Figure S1A and S1B, not read)
claims/asari-2009.yaml:690:  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
claims/asari-2009.yaml:717:  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need it.
claims/azimi-2020.yaml:8:# only supplementary file is the transparent reporting form, which was not read. The paper links no
claims/baden-2016.yaml:1009:  - Open. The Supplementary Information was not supplied, so SI Data 1 and 2, SI Tables 1 and 2 and the SI Discussion were not checked for details the criteria name as open.
claims/bai-2025.yaml:13:# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
claims/bai-2025.yaml:16:# The two quotes from the supplement are not in the main text file. They were checked with
claims/bardsley-2018.yaml:9:#
[... 47 more lines not kept]
```

**Agent**

Precedent supports going ahead when the supplement is not essential. The PRED+CT site is reachable, so I'll look for the code there and for the supplement and figures on PMC.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://predict.cs.unm.edu/downloads.php | sed 's/<[^>]*>/ /g' | grep -niE "simon|conflict|parkinson|script|code|d0[0-9]+" | head -40; echo; curl -sL https://predict.cs.unm.edu/downloads.php | grep -oE 'href="[^"]*"' | sort -u | head -80; echo ---; curl -sL https://pmc.ncbi.nlm.nih.gov/articles/PMC6524769/ > pmc.html; grep -oE '(href|src)="[^"]*(bin/|\.jpg|\.docx?|\.pdf|supp)[^"]*"' pmc.html | sort -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1,60p claims/cavanagh-2019.yaml; grep -n "PRED" claims/cavanagh-2019.yaml
```

```
# Claims for Cavanagh, Bismark, Frank & Allen (2019), Computational Psychiatry,
# doi:10.1162/cpsy_a_00024, "Multiple Dissociations Between Comorbid Depression and Anxiety on
# Reward and Punishment Processing: Evidence From Computationally Informed EEG".
# Data in OPENNEURO:ds003474.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md. The dataset's files were not opened; its
# title and README on the archive were read.
#
# Text read: the version of record as served by PubMed Central (PMC6515849, JATS flattened), with
# its Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was
# available, so values printed only inside the scatterplots (such as the rho of non-significant
# panels) are not given here.
#
# Code read: the scripts of PRED+CT accession d006, which the paper names (predictsite.com, link
# https://bit.ly/2F11Zwv to a shared folder, no version or commit; files dated 2018-03-20, and
# STEP3_FIGURES.m 2018-09-06). Read in "Scripts from Manuscript": STEP1_PREPROC.m (events, epochs),
# APPLE_Dep.m and min_z_JFC.m (artifacts), STEP2_PROCESS.m (time-frequency, ERP, PE coupling),
# STEP3_FIGURES.m (all tests), STEP3b_MEGA_PWR_CORR.m, Run_Thresh.m, mengz_JFC.m, the "RL Models"
# folder, and the task scripts with Triggers.docx (stimulus codes). Not opened: the Data folder and
# the spreadsheets Data_4_Import.xlsx and Bad_ICAs.xlsx and the sLORETA text files, which hold
[... 41 more lines not kept]
```

**Agent**

The same group's earlier paper was read using the scripts in its PRED+CT folder. I'll find the equivalent entry for this one.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://predict.cs.unm.edu/downloads.php > dl.html; grep -n -A14 -B16 "Parkinson's Conflict" dl.html | sed 's/  */ /g'; grep -niE "supplement|MMC|docx|cdn.ncbi" pmc.html | cut -c1-400 | head -20; grep -oE 'https://cdn[^"]*' pmc.html | sort -u | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 -A "Mozilla/5.0" -o d005.html -w "%{http_code} %{size_download} %{url_effective}\n" http://bit.ly/2FauZTt; curl -sI -m 20 http://bit.ly/2FauZTt | grep -i location; grep -oE 'data-id="[^"]*"|data-tooltip="[^"]*"|aria-label="[^"]*"' d005.html | head -60; sed 's/<[^>]*>/ /g' pmc.html | tr -s ' \n' | grep -niE "suppl|figure 1" | head; grep -oE '<title>[^<]*' pmc.html
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 -c jar -b jar -A "Mozilla/5.0" -o d005.html -w "%{http_code} %{size_download} %{num_redirects}\n" http://bit.ly/2FauZTt; grep -oE '<title>[^<]*' d005.html; grep -c FedAuth jar; grep -oE '"FileLeafRef": *"[^"]*"' d005.html | head -50; grep -oE "listUrl\"?: *\"[^\"]*\"|rootFolder[^,]{0,200}" d005.html | head
```

Result: the fetched text is not kept.

**Agent**

The public share opens without a login; the earlier failure was the missing cookies. I'll list the folder and open scripts only, no data.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -oE '"FileRef" ?: ?"[^"]*"' d005.html | head -50; grep -oE 'FileRef[^,]{0,200}' d005.html | head -20; grep -oE 'id=%2F[^"&]*' d005.html | head -5; curl -sL -c jar -b jar -A "Mozilla/5.0" -o /dev/null -w "%{url_effective}\n" http://bit.ly/2FauZTt | cut -c1-600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ls.py <<'E'
import subprocess,json,sys,urllib.parse as u
B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu/_api/web/GetFolderByServerRelativePath(decodedurl='%s')/%s"
def g(p,k):
    r=subprocess.run(["curl","-sL","-b","jar","-A","Mozilla/5.0","-H","Accept: application/json;odata=nometadata",B%(u.quote(p),k)],capture_output=True,text=True).stdout
    try: return json.loads(r).get("value",[])
    except Exception: print("ERR",r[:200]); return []
def walk(p,d=0):
    fs=g(p,"Files")
    for f in fs[:60]: print("  "*d+f["Name"],f["Length"],f["TimeLastModified"])
    if len(fs)>60: print("  "*d+"...",len(fs))
    for f in g(p,"Folders"):
        print("  "*d+"["+f["Name"]+"]",f.get("ItemCount"))
        if d<3: walk(p+"/"+f["Name"],d+1)
walk("/personal/jcavanagh_unm_edu/Documents/PD Conflict Task")
E
python3 -I ls.py
```

```
822_Session_1_PDDys_CC.mat 1213368570 2018-03-02T22:35:27Z
913_Session_1_PDDys_CC.mat 1166552943 2018-03-03T00:37:04Z
907_Session_1_PDDys_CC.mat 1140651043 2018-03-03T00:41:54Z
903_Session_1_PDDys_CC.mat 1261955403 2018-03-03T00:52:22Z
825_Session_2_PDDys_CC.mat 1282258543 2018-03-02T22:17:06Z
814_Session_1_PDDys_CC.mat 1247857713 2018-03-02T23:22:30Z
8010_Session_1_PDDys_CC.mat 1204080053 2018-03-02T23:35:31Z
815_Session_2_PDDys_CC.mat 1228910005 2018-03-02T23:10:08Z
897_Session_1_PDDys_CC.mat 1192934140 2018-03-02T21:47:32Z
906_Session_1_PDDys_CC.mat 1131022793 2018-03-03T00:48:27Z
914_Session_1_PDDys_CC.mat 1167353931 2018-03-03T00:35:16Z
898_Session_1_PDDys_CC.mat 1141878947 2018-03-02T21:40:18Z
902_Session_1_PDDys_CC.mat 1125615941 2018-03-03T00:56:51Z
803_Session_2_PDDys_CC.mat 1101475961 2018-03-03T00:26:36Z
817_Session_2_PDDys_CC.mat 1155836712 2018-03-02T23:00:43Z
900_Session_1_PDDys_CC.mat 1188741908 2018-03-03T01:02:24Z
829_Session_1_PDDys_CC.mat 1152103210 2018-03-02T21:38:04Z
811_Session_1_PDDys_CC.mat 1213155352 2018-03-02T23:49:25Z
818_Session_1_PDDys_CC.mat 1245936889 2018-03-02T22:57:00Z
8060_Session_1_PDDys_CC.mat 1204318814 2018-03-02T23:30:59Z
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; cat > get.py <<'E'
import subprocess,json,urllib.parse as u
R="/personal/jcavanagh_unm_edu/Documents/PD Conflict Task/Scripts used in manuscript"
A="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu/_api/web/"
def c(url,*a): return subprocess.run(["curl","-sL","-b","jar","-A","Mozilla/5.0",*a,url],capture_output=True)
for p in (R,R+"/classificaiton scripts"):
    v=json.loads(c(A+"GetFolderByServerRelativePath(decodedurl='%s')/Files"%u.quote(p),"-H","Accept: application/json;odata=nometadata").stdout)["value"]
    for f in v:
        if f["Name"].endswith(".m"):
            c(A+"GetFileByServerRelativePath(decodedurl='%s')/$value"%u.quote(p+"/"+f["Name"]),"-o","code/"+f["Name"])
E
python3 -I get.py; wc -c code/*; md5sum code/* | cut -c1-8,33-; cat code/Step1_CC_PreProcess_TASK.m code/APPLE_PDDys_CC.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Step2_CC_PostProcess_Cue_Resp.m; echo; echo "=====CORRECT"; diff Step2_CC_PostProcess_Cue_Resp.m Step2_CC_PostProcess_CORRECT_Trials.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Step2_CC_PostCorrectError_Process.m; echo "=====SFFT"; cat Step2_CC_PostProcess_SFFT.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat POWER_ROI_Statistics_Fig3to6.m Figures3_6_ALL_ERPs_Amplitude_Statistics.m anova_rm.m Run_Thresh_2D.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Figure2_SFFT_TOPO.m Figure6_PostError_ERP_TF_TOPO_Corr.m Step1_PreProcess_REST.m Classify_Scalars.m Classify_Scalars_SVM.m
```

```
9898 code/APPLE_PDDys_CC.m
  7198 code/Classify_Scalars.m
  5958 code/Classify_Scalars_LASSO.m
  5060 code/Classify_Scalars_LASSO_MatchSubjs.m
  3686 code/Classify_Scalars_SVM.m
  2559 code/Classify_Scalars_SVM_MatchSubjs.m
 11797 code/Figure2_SFFT_TOPO.m
 10354 code/Figure3_Cue_ERP_TF_TOPO.m
  9253 code/Figure4_Resp_CORRECT_ERPs_TF_TOPO.m
  7267 code/Figure5_Resp_ERPs_TF_TOPO.m
  8337 code/Figure6_PostError_ERP_TF_TOPO_Corr.m
 10263 code/FigureS1_CTL_OFF.m
  8703 code/FigureS2_ON_OFF.m
 10527 code/FigureS3_ITPC.m
 12492 code/Figures3_6_ALL_ERPs_Amplitude_Statistics.m
 12783 code/POWER_ROI_Statistics_Fig3to6.m
  9583 code/POWER_ROI_Statistics_FigS1.m
  8780 code/POWER_ROI_Statistics_FigS2.m
  1981 code/Run_Thresh_2D.m
  5978 code/Step1_CC_PreProcess_TASK.m
[... 377 more lines not kept]
```

```
%% Step2: PostProcessing data: ERP analysis; Time-Frequncy analaysis, ITPC analysis
% Import preprocessed data 

clear; clc; close all;
datalocation='D:\Project_EEG_CC\CC_Results_step1\';              % Data are here
savedir = 'D:\Project_EEG_CC\CC_PD_Figures_Manuscript\CC_Manuscript\Manuscript_Scripts_PREDICT\Data\'; % save data here
cd(savedir);

load('D:\Project_EEG_CC\mFiles\ONOFF.mat','ONOFF')
load('D:\Project_EEG_CC\mFiles\BV_Chanlocs_60.mat');

[num_cc,txt_cc,raw_cc]=xlsread('D:\Project_EEG_CC\CC_ICAs.xlsx');

% subjects
PDsx=[801:811,813:823,824:829];  % 824 S2 CC is bad (mange in Step 3)
CTLsx=[8010,8070,8060,890:914];  % 911 S1 CC is bad (mange in Step 3)
%%%%%%%%% or run 824 afterwards since session 2 is bad OR use sessiosn 1
%%%%%%%%% for both OFF and ON

%% ##########################
[... 386 more lines not kept]
```

```
%% Step2: PostProcessing data for Post-Correct and Post-Error trials: ERP analysis; Time-Frequncy analaysis, ITPC analysis

clear; clc
datalocation='D:\Project_EEG_CC\CC_Results_step1\';   % Data are here
savedir = 'D:\Project_EEG_CC\CC_PD_Figures_Manuscript\CC_Manuscript\Manuscript_Scripts_PREDICT\Data\PostError\'; % save data here
cd(savedir);

load('D:\Project_EEG_CC\mFiles\ONOFF.mat','ONOFF')
load('D:\Project_EEG_CC\mFiles\BV_Chanlocs_60.mat');

[num_cc,txt_cc,raw_cc]=xlsread('D:\Project_EEG_CC\CC_ICAs.xlsx');

PDsx=[801:811,813:823,825:829];      % 824 S2 CC is bad (mange in Step 3)
CTLsx=[8010,8070,8060,890:914];  % 911 S1 CC is bad (mange in Step 3)
%%%%%%%%% or run 824 afterwards since session 2 is bad OR use sessiosn 1
%%%%%%%%% for both OFF and ON 

%%

for subj= 801%[CTLsx(end:-1:1),PDsx(end:-1:1)] 
[... 458 more lines not kept]
```

```
<persisted-output>
Output too large (31.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/288083ac-ae32-4cde-b359-818c459c4139/tool-results/bgsuawpay.txt

Preview (first 2KB):
%% Cue-locked and Response-locked Data POWER ROI 
close all;clear;clc;
%%%% get the data
savedir='D:\Project_EEG_CC\CC_Results_step2_AllChannels_NEW\'; 
cd(savedir);
load('D:\Project_EEG_CC\CC_Project_PostError\ONOFF.mat','ONOFF')
PDsx=[801:811,813:829];        %  824 S2 CC is bad (mange here)
CTLsx=[8010,8070,8060,890:914];  %  911 S1 CC is bad (mange here) 

BigN=size(ONOFF,1)./2;
% load PD OFF and ON data
row=1;
for mi=1:size(ONOFF,1)

    disp([num2str(ONOFF(mi,1)),'_Session_',num2str(ONOFF(mi,2)),'_PDDys_CC_ALL_GOODS.mat']);
    
[... 53 more lines not kept]
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/288083ac-ae32-4cde-b359-818c459c4139/tool-results/bgnssj290.txt

Preview (first 2KB):
%% SFFT Topoplots of REST and PRE-CUE data
clear; clc; close all;
datalocation = ('D:\Project_EEG_CC\SFFT_TopoFigure\Data_Topo_new\');
cd(datalocation)

savedirOFF='D:\Project_EEG_CC\SFFT_TopoFigure\Data_Topo_new\OFF\';        % OFF Data are here
savedirON='D:\Project_EEG_CC\SFFT_TopoFigure\Data_Topo_new\ON\';          % ON Data are here
savedirCTL='D:\Project_EEG_CC\SFFT_TopoFigure\Data_Topo_new\Control\';    % Control Data are here

load('D:\Project_EEG_CC\mFiles\ONOFF.mat','ONOFF')

BigN=size(ONOFF,1)./2;

off = [2 1 1 2 2 1 1 1 2 2 2 1 2 2 1 1 2 1 1 2 2 1 1 2 2 1 1 1];
on = [ 1 2 2 1 1 2 2 2 1 1 1 2 1 1 2 2 1 2 2 1 1 2 1 1 1 2 2 2];

[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -n +72 POWER_ROI_Statistics_Fig3to6.m; cat anova_rm.m | grep -v '^%' | head -90
```

```
ROI_Pow_ON_1(i,:) =  mean( squeeze(nanmean(ON.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,1,EVENT) )));
    
    ROI_Pow_CTL_2(i,:) = mean( squeeze(nanmean(CTL.POWER{Bidx}(i,CHANI,fq1:fq2,t1:t2,2,EVENT) )));
    ROI_Pow_ON_2(i,:) =  mean( squeeze(nanmean(ON.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,2,EVENT) ))); 
    
    ROI_Pow_CTL_21(i,:) = ( mean( squeeze(nanmean(CTL.POWER{Bidx}(i,CHANI,fq1:fq2,t1:t2,2,EVENT) ))) - mean( squeeze(nanmean(CTL.POWER{Bidx}(i,CHANI,fq1:fq2,t1:t2,1,EVENT) ))) ); 
    ROI_Pow_ON_21(i,:) =  ( mean( squeeze(nanmean(ON.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,2,EVENT) ))) - mean( squeeze(nanmean(ON.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,1,EVENT) ))) );
end

%%% replace NaN with mean value
ROI_Pow_ON_2(isnan(ROI_Pow_ON_2))=nanmean(ROI_Pow_ON_2);
ROI_Pow_ON_1(isnan(ROI_Pow_ON_1))=nanmean(ROI_Pow_ON_1);
ROI_Pow_ON_21(isnan(ROI_Pow_ON_21))=nanmean(ROI_Pow_ON_21);

% ANOVA
ROI_CTL_CI = [ROI_Pow_CTL_1 ROI_Pow_CTL_2 ];
ROI_ON_CI = [ROI_Pow_ON_1 ROI_Pow_ON_2 ];

p = anova_rm({ROI_CTL_CI ROI_ON_CI});
clear p;
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -n +60 Figures3_6_ALL_ERPs_Amplitude_Statistics.m; cat Run_Thresh_2D.m
```

```
% Export Negative deflection: N315 ms
tsN = 315-25;  teN = 315+25;  % Cz
t1N = find (tx2disp ==tsN );
t2N = find (tx2disp ==teN );

% conflict: 1=Correct; 2=Error

for i = 1:28
    for conflict = 1:2
        ERPCTL_PN(i,conflict) = abs (squeeze(nanmean(CTL.ERPs(i,CHAN,t1P:t2P,conflict,paneli)))- squeeze(nanmean(CTL.ERPs(i,CHAN,t1N:t2N,conflict,paneli))) );
        ERPON_PN(i,conflict)  = abs (squeeze(nanmean(ON.ERPs(i,CHAN,t1P:t2P,conflict,paneli))) - squeeze(nanmean(ON.ERPs(i,CHAN,t1N:t2N,conflict,paneli ))) );
        
    end
end

ERPON1 = ERPON_PN(:,1); ERPON2 = ERPON_PN(:,2);
ERPON1(isnan(ERPON1)) = nanmean(ERPON1);
ERPON2(isnan(ERPON2)) = nanmean(ERPON2);
ERPON_PN = [ERPON1 ERPON2];

[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -n +58 Figure2_SFFT_TOPO.m; grep -nE "epoch|rereg|VECTOR" Step1_PreProcess_REST.m
```

```
fs = 500;
% define analysis parameters
xlen = length(RESTDataOFF{1,:}(:,1));  % length of the signal
wlen = 128;                      % window length (recomended to be power of 2)
nop = [];                       % hop size (recomended to be power of 2)
nfft = 256;                      % number of fft points (recomended to be power of 2)

for n=1:28
    for ch = 1:60
       [sNr,fyr,txr] = spectrogram(RESTDataON {n,:}(:,ch),wlen,nop,nfft,fs, 'yaxis');  sON_All_Rt {n,:}.sub{ch,:} =  abs(sNr).^2; %
       [sCr,fyr,txr] = spectrogram(RESTDataCTL{n,:}(:,ch),wlen,nop,nfft,fs, 'yaxis');  sCTL_All_Rt{n,:}.sub{ch,:} =  abs(sCr).^2; %
    end
end
clear sFr sNr sCr 


% % %%%%%%%%%%%%%%%%%%%%%   For REST Data 0-50 Hz frequncy band  %%%%%%%%%%%%%%%%%%%%%
band1= (find(fyr==0));  band2 = find(fyr<51, 1, 'last' );  %
ch = 21; % channel Cz

[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Figure6_PostError_ERP_TF_TOPO_Corr.m; cat Classify_Scalars_SVM.m
```

```
%% Post-Correct and Post-Error Figure

% X_CUE{1}=5;       % post- Correct CUE
% X_CUE{2}=6;       % post-error   CUE
% X_RESP{1}=1;      % POST-CORRECT RESP
% X_RESP{2}=2;      % POST-ERROR   RESP (correct)

close all;
clear;
clc;
 
%%%% get the data
savedir='D:\Project_EEG_CC\CC_Project_PostError\PostError_step2_Data_NEW\';   % Main Data are here
cd(savedir);
load('D:\Project_EEG_CC\CC_Project_PostError\ONOFF.mat','ONOFF')
load('D:\Project_EEG_CC\CC_Project_PostError\BV_Chanlocs_60.mat');

PDsx=[801:811,813:829];          %  824 S2 CC is bad (mange here)
CTLsx=[8010,8070,8060,890:914];  %  911 S1 CC is bad (mange here) 

[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -n +55 Figure3_Cue_ERP_TF_TOPO.m; grep -vE '^\s*$' FigureS3_ITPC.m | tail -n +45
```

```
CTL.ID(floor(row))=CTLi;
    CTL.Session(floor(row))=1;
    CTL.ERPs(floor(row),:,:,:,:)=ERPs;
    CTL.POWER{1}(floor(row),:,:,:,:,:)=POWER;
    row=row+1;
    clear ERPs VECTOR POWER ;
end
CtlN=row-1;

%% ################################## ERPs......Cue-locked  #############
tx2disp=-500:2:1000;
frex=logspace(.01,1.7,50);
CHAN=21; % Cz
paneli = 1; % Cue
figure;
%%%% for Control
subplot(341)
shadedErrorBar2(tx2disp,squeeze(nanmean(CTL.ERPs(:,CHAN,:,1,paneli),1)),squeeze(nanstd(CTL.ERPs(:,CHAN,:,1,paneli),1))./sqrt(28),'lineprops','b');hold on
plot(tx2disp,squeeze(nanmean(CTL.ERPs(:,CHAN,:,1,paneli),1)),'b','linewidth',2); hold on

[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -n +60 POWER_ROI_Statistics_FigS1.m; echo =====S2; tail -n +50 POWER_ROI_Statistics_FigS2.m
```

```
frex=logspace(.01,1.7,50);
CHANI = 21; %%% channel Cz
Bidx=1;   % 1 is pre-cue baseline
EVENT=1;  % cue

% Cue-locked
t1 = find (tx2disp==400); t2 = find (tx2disp==500);
fq1 = min(find(frex>3.8));   fq2 = min(find(frex>7.8));
 
for i = 1:28
    ROI_Pow_CTL_1(i,:) = mean( squeeze(nanmean(CTL.POWER{Bidx}(i,CHANI,fq1:fq2,t1:t2,1,EVENT) )));
    ROI_Pow_OFF_1(i,:) = mean( squeeze(nanmean(OFF.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,1,EVENT) )));
    
    ROI_Pow_CTL_2(i,:) = mean( squeeze(nanmean(CTL.POWER{Bidx}(i,CHANI,fq1:fq2,t1:t2,2,EVENT) )));
    ROI_Pow_OFF_2(i,:) = mean( squeeze(nanmean(OFF.POWER{Bidx} (i,CHANI,fq1:fq2,t1:t2,2,EVENT) ))); 
    
end

%%% replace NaN with mean value
ROI_Pow_OFF_2(isnan(ROI_Pow_OFF_2))=nanmean(ROI_Pow_OFF_2);
[... 426 more lines not kept]
```

**Agent**

The scripts settle most of the open method details. I still need the classifier driver, the Figure 4 and 5 details, and the archive's title and README.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Classify_Scalars.m; echo ======MATCH; head -60 Classify_Scalars_SVM_MatchSubjs.m
```

```
%% Classify Scalars
clear all; clc

% Set the random seed
RandStream.setGlobalStream(RandStream('mt19937ar','seed',sum(100*clock)));

% Data are here
cd('Y:\EEG_Data\CLASSIFY\Classify for Arun\');

% Load up IDs, match with CTL IDs, get correlates
[EEG_IDs,~,~]=xlsread('All_POWER_ROI_INFO.xlsx','Subjects_IDs'); % Col 1 = Pd, Col 2 = CTL
[VAR_DATA,VAR_HDR,VAR_BOTH]=xlsread('PD_CONFLICT_VARS.xlsx');
% Match up
PD_ID=VAR_DATA(:,1);
MATCH_ID=VAR_DATA(:,5);
YrsDx=VAR_DATA(:,9);
if sum( EEG_IDs(:,1)==PD_ID )==28  % If PD are numerically aligned in both data sets
    for matchi=1:28
        MATCHTOEEG(matchi)=find( EEG_IDs(:,2)==MATCH_ID(matchi) ); % Find the ctl subj that matches with this patient
    end
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -nE "Run_Thresh|ttest|title|Position|find ?\(|Conf12|Conf21" Figure4_Resp_CORRECT_ERPs_TF_TOPO.m; echo =====F5; grep -nE "Run_Thresh|ttest|title|Position|find ?\(|_[CE]or|Conf" Figure5_Resp_ERPs_TF_TOPO.m; echo ====S1; grep -nE "Run_Thresh|ttest|Position|corr\(" FigureS1_CTL_OFF.m FigureS2_ON_OFF.m; echo; sed -n 1,60p Figures3_6_ALL_ERPs_Amplitude_Statistics.m | grep -n "ts\|paneli\|CHAN"; grep -n "ANOVA\|Between\|Within" anova_rm.m | head; grep -rniE "UPDRS|visit" . | head
```

```
79:plot([0 0],[-3 6],'k:'); title(' Control: Cz');hold off; box off; ylim([-2 6]);
88:plot([0 0],[-3 4],'k:'); title('PD ON: Cz');hold off; box off; ylim([-2 6]);
100:CTL_Conf12 =    (squeeze( nanmean(CTL_Conf2,1)) + squeeze( nanmean(CTL_Conf1,1)))/2;
101:PD_ON_Conf12 =  (squeeze( nanmean(ON_Conf2,1)) +  squeeze( nanmean(ON_Conf1,1)))/2;
103:CTL_Conf21 =    squeeze( nanmean(CTL_Conf2,1)) - squeeze( nanmean(CTL_Conf1,1)); 
104:PD_ON_Conf21 =  squeeze( nanmean(ON_Conf2,1)) -  squeeze( nanmean(ON_Conf1,1));
110:    imagesc(tx2disp,[], CTL_Conf12); axis xy; hold on;colormap jet
112:    set(gca,'clim',[-4 4],'xlim',[-500,1000],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));hold off ; title ('CTL:Avg of Cong and Incong');
115:    imagesc(tx2disp,[],  CTL_Conf21); axis xy; hold on; colormap jet
116:    [Corrected_P] = Run_Thresh_2D(squeeze(CTL_Conf2 ) , squeeze(CTL_Conf1), 'within');
119:    set(gca,'clim',[-1 1],'xlim',[-500,1000],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));hold off; title ('CTL:Incong-Cong');
124:    imagesc(tx2disp,[],PD_ON_Conf12); axis xy; hold on;colormap jet
126:    set(gca,'clim',[-4 4],'xlim',[-500,1000],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));hold off; title ('PD ON: Avg of Cong and Incong');
129:    imagesc(tx2disp,[],PD_ON_Conf21); axis xy; hold on; colormap jet
130:    [Corrected_P] = Run_Thresh_2D(squeeze(ON_Conf2 ) , squeeze(ON_Conf1),'within');
133:    set(gca,'clim',[-1 1],'xlim',[-500,1000],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));hold off; title ('PD ON: Incong-Cong');
137:    imagesc( tx2disp,[], (CTL_Conf12) - (PD_ON_Conf12) ); axis xy; hold on; colormap jet
138:    [Corrected_P] = Run_Thresh_2D( (squeeze(ON_Conf1)+squeeze(ON_Conf2))/2, (squeeze(CTL_Conf1)+ squeeze(CTL_Conf2))/2,'between') ;
141:    set(gca,'clim',[-2 2],'xlim',[-500,1000],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));t
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds003509\"){name latestSnapshot{tag description{Name DatasetDOI} readme}}}"}'
```

Result: the fetched text is not kept.

**Agent**

Reading is done apart from the resting-epoch definition. That comes next, along with the frequency-bin arithmetic the criteria will cite.

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 14,36p Step1_PreProcess_REST.m; python3 -I -c "
f=[10**(.01+i*1.69/49) for i in range(50)]
a=next(i for i in range(50) if f[i]>3.8);b=next(i for i in range(50) if f[i]>7.8)
print(a+1,f[a],b+1,f[b],f[0],f[-1],[round(k*500/256,2) for k in range(8)],[(k*64+64)/500 for k in range(6,13)])
from math import *
"; grep -n "nanmean\|UPDRS" Figure1* 2>/dev/null | head -3; diff <(sed -n 60,230p FigureS2_ON_OFF.m | grep -n "PE\b" | head -5) /dev/null | head; grep -c . /dev/null; grep -n "Conf2\b.*=\|OFF_PE.*=" FigureS1_CTL_OFF.m | head
```

```
if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if ~(exist([savedir,num2str(subj),'_',num2str(session),'_PDDys_REST.mat'])==2)
                disp(['Do Rest --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
                
                % Data are 68 chans: 1=63 is EEG, 64 is VEOG, 66-68 is XYZ.  Ref'd to CPz - - will want to retrieve that during re-referencing
                % Load BrainVision data
                EEG = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALL.vhdr']);
                % Get Locs
                locpath=('Y:\Programs\eeglab12_0_2_1b\plugins\dipfit2.2\standard_BESA\standard-10-5-cap385.elp');
                EEG = pop_chanedit(EEG,    'lookup', locpath);
                EEG = eeg_checkset( EEG );
                % Get event types
                for ai=2:length(EEG.event); temp=EEG.event(ai).type; TYPES(ai)=str2num(temp(2:end)) ; clear temp; end
                UNIQUE_TYPES=unique(TYPES);
                for ai=1:length(UNIQUE_TYPES); UNIQUE_TYPES_COUNT(ai)=sum(TYPES==UNIQUE_TYPES(ai)); end
                clc; TRIGGERS=[UNIQUE_TYPES;UNIQUE_TYPES_COUNT] % Trigger type, Frequency
                
                % Epoch
                All_STIM={'S  1','S  3'};  % Open, Closed
                EEG = pop_epoch( EEG, All_STIM, [-2         2], 'newname', 'Epochs', 'epochinfo', 'yes');
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -60 claims/cavanagh-2019.yaml; grep -nE "criterion:.*(absence|Absence)|absence" claims/cavanagh-2019.yaml | head -5
```

```
quote: findings were similar to but weaker than FRN–PE coupling reported following Figure 3
  criterion: >-
    For each participant, the Spearman correlation over incorrect-feedback trials between single-trial
    power at FCz and the prediction error, multiplied by -1, at each frequency and sample
    (STEP2_PROCESS.m), averaged over the punishment region of fig4e-theta-learning-bias
    (STEP3b_MEGA_PWR_CORR.m). The text does not list the findings compared. They are read as the two
    reported for FRN-PE coupling, its correlations with TAI and with Go minus NoGo accuracy,
    two-tailed Spearman, n = 46 DEP. "Similar" is read as the same sign, as the paper gives no values
    and does not say that they were significant. Reproduced when both have the sign found by the paper
    for FRN-PE coupling (positive with TAI, negative with the bias) and a smaller absolute rho than
    FRN-PE coupling has here; partially reproduced when this holds for one of the two. The
    p-values are reported. STEP3_FIGURES.m multiplies the power coupling of both conditions by -1, the
    reward one too, though only the negative prediction error is meant to be turned into an absolute
    value; reward coupling is therefore taken without the change of sign, from STEP2_PROCESS.m, and
    only reported.
  depends_on:
  - fig3c-frn-pe-anxiety
  - frn-pe-learning-bias
checks:
- date: 2026-12-29
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/singh-2018.yaml <<'EOF'
# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
# on the archive were read.
#
# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
#
# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
# "Scripts used in manuscript", the .m files, all dated 2018-03-05: Step1_CC_PreProcess_TASK,
# Step1_PreProcess_REST, APPLE_PDDys_CC, the Step2_CC_* scripts, Figure2 to Figure6, FigureS1_CTL_OFF
# (Figure 7 of the paper), FigureS2_ON_OFF (Figure 8), FigureS3_ITPC (Figure S1),
# POWER_ROI_Statistics_Fig3to6, _FigS1 and _FigS2, Figures3_6_ALL_ERPs_Amplitude_Statistics, anova_rm,
# Run_Thresh_2D, and Classify_Scalars with its SVM functions. Not opened: the .mat recordings and the
# .xlsx files, which hold subjects' values or the hand-made lists of ICA components. The folder also
# holds later files by other people, which are not the paper's and were not opened.
# The script of Figure 6 has the patients' disease durations and post-error theta differences typed
# into it, so the reader saw them. Nothing was computed from them and no value here comes from them.
# No script makes the reaction times and error rates of Figure 1; only a spreadsheet holds them.
#
# Data the paper used: 28 people with Parkinson's disease (PD; 17 male, 11 female, 69.8 years) and
# 28 controls (CTL) matched for sex and age. PD came twice, seven days apart, ON medication and OFF
# (15 hour overnight washout), 14 of them ON first; CTL came once. Modified Simon task, training
# phase: four shapes, left button for yellow and right for blue, shown left or right, so congruent
# (screen side = response hand) or incongruent; 20 occurrences of each stimulus per block, four
# blocks; response deadline 750 ms (1500 ms for four PD and one CTL); a trial with an error or no
# response is added again at the end of the block. EEG: 64 channel Brain Vision, 500 Hz, reference
# CPz, ground AFz, VEOG. Rest: 1 min eyes open and 1 min eyes closed; Step1_PreProcess_REST.m reads
# it from the recordings of another task (files named ODDBALL), not from those of the Simon task.
#
# Event codes, from the Step2 scripts: congruent cues 111 to 114 and 211 to 214; incongruent cues 121
# to 124 and 221 to 224; correct responses 101 and 102; errors 103 and 104; feedback 8 and 9.
#
# Shared methods are stated once, in the criterion of the claim named here:
#   groups, sessions, EEG preprocessing, theta power, the region and the ANOVA: fig3j-cue-conflict-theta
#   ERP measures: fig3c-cue-erp-no-effects; cluster permutation test: fig3f-cue-theta-alpha-attenuated
#   resting and baseline spectra: fig2a-rest-theta-no-difference
#   post-error and post-correct trials in the EEG: fig6e-post-error-theta
#   reaction times: fig1b-rt-conflict; classifier: fig9-combined-classification
#
# Rule for p-values near 0.05. The alpha is 0.05 (Methods, Statistics), but the paper reports as
# effects results it prints as "p=0.05" whose own statistics give slightly more (F(1,54) = 3.8,
# t(54) = -1.97). An effect therefore counts as found when p, rounded to two decimals, is 0.05 or
# less. An outcome that rests on a p between 0.05 and 0.055 is to be marked so.
#
# Where the Methods and the code disagree (the Methods are followed, the code is a variant):
#   - Wavelet cycles rise from 3 to 8 in the Methods, from 3 to 10 in the Step2 scripts.
#   - Epochs are -2000 to 2000 ms in the Methods, -1500 to 5000 ms in Step1_CC_PreProcess_TASK.m.
#   - The baseline is -300 to -200 ms before the cue; Step2_CC_PostCorrectError_Process.m uses -500 to
#     -200 ms for the post-error analysis.
#   - Average reference comes after the ICA in the Methods, before it in APPLE_PDDys_CC.m.
#   - The Methods list visit number as a factor of the ANOVAs; anova_rm.m has none, and the printed
#     degrees of freedom (1, 54) are those of the ANOVA without it. That ANOVA is used throughout and
#     visit is tested in visit-number-no-effect.
# Where they are open and the code settles it (the code is followed): power is averaged over trials
#   before conversion to dB; the ERP windows and baseline; correct trials only for response conflict;
#   Spearman's correlation; the bins of the region.
# Partial eta squared as printed for the group effects (such as 0.5 with F(1,54) = 3.8) does not follow
# from the F values, so effect sizes are recorded with the statistics and are not targets.
# Tolerances are 10% of the reported value unless a criterion gives another reason.
schema_version: 2
paper: doi:10.1016/j.neuropsychologia.2018.05.020
claims:
- id: table1-groups-matched
  statement: PD patients and controls did not differ in age, years of education, parents' education,
    MMSE or premorbid intelligence (NAART).
  source: Methods, Experimental Design, paragraph 2; Table 1
  quote: PD and control participants did not differ on any measurements of education or premorbid
    intelligence
  statistics:
  - about: age
    test: t-test
    statistic: t(54) = -0.2
    p: 0.82
    n: 28 PD and 28 controls
  - about: years of education
    test: t-test
    statistic: t(54) = -0.7
    p: 0.47
  - about: parents' years of education
    test: t-test
    statistic: t(54) = -0.2
    p: 0.82
  - about: MMSE
    test: t-test
    statistic: t(54) = 0.6
    p: 0.52
  - about: NAART
    test: t-test
    statistic: t(54) = .08
    p: 0.41
  expected:
  - quantity: mean age, PD
    value: 69.8
    tolerance: 6.98
    unit: years
  - quantity: mean age, controls
    value: 69.2
    tolerance: 6.92
    unit: years
  criterion: >-
    A claim of absence, judged on the paper's two-tailed t-tests between 28 PD and 28 controls (df 54,
    Table 1) at 0.05. Reproduced when none of the five measures differs; not reproduced when any does.
    The group means are compared with Table 1. The tolerance of the ages is 10%, as the SDs in
    the table are spreads of people, not of the means. The printed NAART statistic (.08) does not give
    p=.41, so it is probably 0.8; the p-value is the one to compare.
- id: table1-bdi-higher-in-pd
  statement: Depression scores (BDI) were higher in PD patients than in controls (7.7 against 4.9),
    the only measure of Table 1 on which the groups differed.
  source: Table 1 and its note
  quote: Only BDI differed between groups.
  statistics:
  - test: t-test
    statistic: t(54) = -2.05
    p: 0.05
    n: 28 PD and 28 controls
  expected:
  - quantity: mean BDI, PD
    value: 7.7
    tolerance: 0.77
  - quantity: mean BDI, controls
    value: 4.9
    tolerance: 0.49
  criterion: Two-tailed t-test of BDI between 28 PD (assessed in the ON state, Methods, Experimental
    Design) and 28 controls, df 54 (Table 1). Reproduced when PD is higher with p at most 0.05 by the
    rule of the header and both means are within tolerance; partially reproduced when only the test
    or only the means agree.
- id: fig1b-rt-conflict
  statement: Responses were slower on incongruent than on congruent trials in both groups, a main
    effect of conflict on reaction time.
  source: Results, Behavioral Performance; Figure 1B
  quote: Both control and PD patients had slower responses on incongruent trials ... A 2×2 ANOVA
    revealed that there was a main effect of conflict
  statistics:
  - test: 2×2 ANOVA, main effect of conflict
    statistic: F(1, 54) = 110.8, partial eta squared 0.7
    p: 0.0001
    n: 28 PD and 28 controls
  criterion: >-
    A 2×2 mixed ANOVA (group between, congruency within participants, df 1 and 54; Results and
    anova_rm.m) on each participant's training-phase reaction time, from cue to button press. PD are
    taken ON medication, as the results are reported ON (Results, Boundary Conditions). Reproduced
    when the main effect of conflict has p < 0.05 and the mean of each group is higher for incongruent
    trials. Open, as neither the paper nor its scripts say it: how a participant's trials are
    summarised, as (a) the mean or (b) the median; and which trials enter, as (i) correct responses
    only or (ii) all trials with a response. All four combinations are run. No reaction time is
    said to be excluded, so none is.
- id: fig1b-rt-no-group-effect
  statement: Reaction times did not differ between PD and controls, and the slowing on incongruent
    trials did not interact with group.
  source: Results, Behavioral Performance; Figure 1B legend
  quote: but no main effect or interaction with group
  criterion: >-
    A claim of absence, judged on the group effect and the group by conflict interaction of the ANOVA of
    fig1b-rt-conflict, at 0.05. Reproduced when neither is found; not reproduced when either is. The
    open choices of that claim are run; when they disagree, the mean over correct trials is
    adopted as an assumption, since the paper's other conflict contrast after responses (Figure 4) is
    on correct trials. The size of the group difference is reported.
  depends_on:
  - fig1b-rt-conflict
- id: fig1c-error-rates-similar
  statement: Error rates were similar in controls and PD (5.6 ± 0.5% against 6.3 ± 0.8%).
  source: Results, Behavioral Performance; Figure 1C
  quote: Error rates were similar between control and PD (5.6±0.5% for control vs 6.3±0.8% for PD
  statistics:
  - test: t-test
    statistic: t(54) = -0.8
    p: 0.4
    n: 28 PD and 28 controls
  expected:
  - quantity: error rate, controls
    value: 5.6
    tolerance: 0.56
    unit: "%"
  - quantity: error rate, PD
    value: 6.3
    tolerance: 0.8
    unit: "%"
  criterion: >-
    Two-tailed t-test between groups (df 54) of each participant's error rate in the training phase,
    PD ON medication. Reproduced when the test finds no difference at 0.05 and both means are
    within tolerance (the paper's stated spread, or 10% where that is larger); partially reproduced when
    there is no difference but a mean is out of tolerance; not reproduced when the groups differ. Open:
    the denominator, as (a) trials with a response, or (b) all trials presented, with trials past the
    deadline counted in the denominator only; and whether trials repeated at the end of a block
    count (Methods, Conflict Task), as (i) yes or (ii) no. The means match if they do under any of these.
- id: fig1d-post-error-slowing
  statement: Both groups responded more slowly on correct trials after an error than on correct trials
    after a correct response.
  source: Results, Behavioral Performance; Figure 1D
  quote: after errors both control and PD patients had slower reaction times
  statistics:
  - test: ANOVA, main effect of post-error
    statistic: F(1, 54) = 70.7, partial eta squared 0.6
    p: 0.0001
    n: 28 PD and 28 controls
  criterion: >-
    Mixed ANOVA (group; post-correct and post-error) on reaction times of correct trials after an error
    (post-error) and correct trials after a correct trial (post-correct), as the Introduction and the
    legend of Figure 1A define them; PD ON medication. Reproduced when the main effect of post-error has
    p < 0.05 and both groups are slower after errors. Open: the summary, as (a) mean or (b) median; and
    the preceding trial, as (i) the trial shown just before, or (ii) the last one with a response, as
    Step2_CC_PostCorrectError_Process.m does for the EEG. Whether the first trial of a block is
    left out is not said; it is left out, having no preceding trial in its block, and the variant that
    keeps it is shown.
- id: fig1d-post-error-no-group-effect
  statement: Post-error slowing did not differ between PD and controls, and there was no group effect on
    these reaction times.
  source: Results, Behavioral Performance; Figure 1D legend
  quote: An ANOVA revealed that there was a main-effect of post-error slowing without effects of PD or
    interactions
  criterion: A claim of absence, judged on the group effect and the interaction of the ANOVA of
    fig1d-post-error-slowing, at 0.05. Reproduced when neither is found; not reproduced when either is.
    When the open choices of that claim disagree, the mean and the last trial with a response (the
    code's rule for the EEG) are adopted as an assumption.
  depends_on:
  - fig1d-post-error-slowing
- id: rt-no-prior-congruency-effect
  statement: The congruency of the previous trial had no effect on the reaction time of the current
    trial (the Gratton effect), and did not interact with PD.
  source: Results, Behavioral Performance
  quote: There was no effect of prior trial congruency on the current trial RT
  criterion: >-
    A claim of absence. The paper names the measure and reports only "interactions with PD F<1", so the
    test is read as its ANOVA with prior and current congruency within and group between participants,
    PD ON medication. Reproduced when the main effect of prior congruency, its interaction with
    current congruency (the Gratton effect as named) and both of their interactions with group all have
    p > 0.05; partially reproduced when only the interactions with group are absent; not reproduced
    when an interaction with group is found. Whether the F values with group are below 1 is
    reported. The open choices of fig1b-rt-conflict apply, and also whether the previous trial must be
    correct, as (a) any previous trial or (b) correct ones only.
  depends_on:
  - fig1b-rt-conflict
- id: fig2a-rest-theta-no-difference
  statement: At rest, theta power (4 to 8 Hz) at Cz did not differ between PD and controls.
  source: Results, EEG at Rest; Figure 2A
  quote: there was no difference in theta activity (4–8 Hz) at electrode Cz at rest
  statistics:
  - test: t-test
    statistic: t(54) = -1.2
    p: 0.24
    n: 28 PD and 28 controls
  criterion: >-
    A claim of absence, judged on the paper's two-tailed t-test between groups at Cz (df 54), at 0.05. The
    resting recording (1 min eyes open, 1 min eyes closed) of PD ON medication and of controls. Method
    from Step1_PreProcess_REST.m, Step2_CC_PostProcess_SFFT.m and Figure2_SFFT_TOPO.m, as the Methods say
    only "a short-window FFT": epochs of -2 to 2 s around the eyes open and eyes closed markers
    (S 1 and S 3), cleaned as in fig3j-cue-conflict-theta and averaged over epochs; squared magnitude of a
    spectrogram of the average with 128-sample windows (Hamming), 50% overlap and 256 FFT points at
    500 Hz; the mean over windows and over the bins between 4 and 8 Hz (5.86 and 7.81 Hz), not
    log-transformed. Spectra of single epochs averaged afterwards, the usual estimate of
    power spectral density, are a variant. One participant lacked resting data ON and the OFF session is
    used, as the Methods do for the classifier. The sign of the printed t is controls minus PD
    (Figure2_SFFT_TOPO.m).
- id: fig2a-rest-alpha-higher-in-pd
  statement: At rest, alpha power (9 to 12 Hz) at Cz was higher in PD than in controls.
  source: Results, EEG at Rest; Figure 2A and its legend
  quote: there were no differences in theta activity but significant increases in alpha activity in the
    PD group
  statistics:
  - test: t-test
    statistic: t(54) = -1.97
    p: 0.05
    n: 28 PD and 28 controls
  criterion: Spectra of fig2a-rest-theta-no-difference, averaged over 9 to 12 Hz (Results; the code's
    limits of 8 and 13 Hz select the same bins, 9.77 and 11.72 Hz). Two-tailed t-test between groups at
    Cz. Reproduced when PD is higher with p at most 0.05 by the rule of the header; not reproduced
    otherwise.
  depends_on:
  - fig2a-rest-theta-no-difference
- id: fig2b-baseline-theta-no-difference
  statement: In the 500 ms before the cue, theta power at Cz did not differ between PD and controls.
  source: Results, EEG at Rest; Figure 2B
  quote: found no differences in task-related baseline theta activity at electrode Cz
  statistics:
  - test: t-test
    statistic: t(54) = -0.73
    p: 0.46
    n: 28 PD and 28 controls
  criterion: >-
    A claim of absence, judged on the paper's two-tailed t-test between groups at Cz (df 54), at 0.05, PD
    ON medication. The spectrogram settings and bands of fig2a-rest-theta-no-difference, applied to
    the task epochs averaged over trials, over the 500 ms before the cue. Two details of
    Step2_CC_PostProcess_SFFT.m and Figure2_SFFT_TOPO.m depart from the Results and are variants: the
    average is over all cleaned epochs, including those around feedback and the test phase, where the
    Results speak of cue onset; and the windows taken are centred from -604 to 36 ms, so they
    reach past the cue. For the main result the epochs are those around training cues and the
    windows are those centred between -500 and 0 ms.
  depends_on:
  - fig2a-rest-theta-no-difference
- id: fig2b-baseline-alpha-differs
  statement: In the 500 ms before the cue, alpha power at Cz differed between PD and controls, in the same
    direction as at rest (higher in PD).
  source: Results, EEG at Rest; Figure 2B
  quote: in both resting data and in task-related baseline data we found differences in alpha activity
  statistics:
  - test: t-test
    statistic: t(54) = -1.99
    p: 0.05
    n: 28 PD and 28 controls
  criterion: The spectra of fig2b-baseline-theta-no-difference over 9 to 12 Hz (9.77 and 11.72 Hz).
    Two-tailed t-test between groups at Cz. Reproduced when PD is higher (the sign of the printed t is
    that of the resting test) with p at most 0.05 by the rule of the header; not reproduced otherwise.
    The variants of that claim are shown.
  depends_on:
  - fig2b-baseline-theta-no-difference
- id: fig3c-cue-erp-no-effects
  statement: The cue-locked ERP at Cz (P2 at 195 ms minus N2 at 315 ms) showed no effect of conflict, no
    effect of group and no interaction.
  source: Results, Cue-related EEG activity; Figure 3A to 3C
  quote: Cue-locked event-related potential (ERP) features were similar in control vs. PD
  statistics:
  - about: main effect of conflict
    test: ANOVA
    statistic: F(1, 54) = 1.35, partial eta squared 0.03
    p: 0.25
    n: 28 PD and 28 controls
  - about: main effect of group
    test: ANOVA
    statistic: F(1, 54) = 0.8, partial eta squared 0.2
    p: 0.4
  - about: interaction
    test: ANOVA
    statistic: F(1, 54) = 0.23, partial eta squared 0.004
    p: 0.63
  criterion: >-
    A claim of absence, judged on the paper's 2×2 ANOVA (as in fig3j-cue-conflict-theta) at 0.05.
    Reproduced when none of the three effects is found; not reproduced when any is. ERP measure, used by
    all ERP claims: the preprocessed data at Cz, low-pass filtered at 20 Hz (Methods; 0.1 Hz is the
    high-pass of the recording), averaged over the trials of a condition; the baseline, which the
    Methods do not give, is -300 to -200 ms before the event the ERP is locked to (Step2 scripts); the
    amplitude is the absolute difference between the means in windows of ±25 ms around the two
    named latencies (Figures3_6_ALL_ERPs_Amplitude_Statistics.m), here 195 and 315 ms. The legend of
    Figure 3C says that the analyses "revealed elevated response to cues in PD", against the text
    and its statistics; the text is followed, and the direction of the group difference is reported.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig3f-cue-theta-alpha-attenuated
  statement: PD patients had less cue-triggered theta (4 to 8 Hz) and alpha (9 to 12 Hz) power at Cz
    than controls, over congruent and incongruent cues together.
  source: Results, Cue-related EEG activity; Figure 3D to 3F
  quote: PD patients had significantly attenuated cue-triggered theta and alpha activity
  statistics:
  - test: cluster-based permutation test, two-tailed t-tests
    p: 0.05
    p_relation: "<"
    corrected: cluster mass, 1000 permutations
    n: 28 PD and 28 controls
  criterion: >-
    Cue-locked power at Cz of fig3j-cue-conflict-theta, the average of the congruent and incongruent
    dB maps (Figure3_Cue_ERP_TF_TOPO.m), -500 to 1000 ms, all 50 frequencies. Cluster test, used by all
    claims on maps (Methods, EEG Recording and Preprocessing, last paragraph; Run_Thresh_2D.m): a
    two-tailed t-test between groups at each point, points with p at most 0.05 joined into clusters
    (8-connected), cluster mass the sum of absolute t, compared with the 95th percentile of the largest
    cluster over 1000 permutations of the group labels. Run_Thresh_2D.m permutes only the first 50 of
    the 56 rows, which the Methods do not say; all 56 are permuted, and the code's way is a variant.
    Reproduced when significant clusters in which controls exceed PD include, after the cue, points
    within 4 to 8 Hz and points within 9 to 12 Hz; partially reproduced when this holds for one band.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig3gh-cue-conflict-theta-both-groups
  statement: Within each group, theta power after the cue was higher on incongruent than on congruent
    trials.
  source: Results, Cue-related EEG activity; Figure 3G and 3H
  quote: both groups had reliable conflict-related theta activity
  statistics:
  - about: incongruent against congruent, within each group
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster mass, 1000 permutations
    n: 28 PD and 28 controls
  criterion: >-
    The cluster test of fig3f-cue-theta-alpha-attenuated with paired t-tests of incongruent against
    congruent maps in each group. Reproduced when both groups have a significant cluster with
    incongruent above congruent that includes points within 4 to 8 Hz after the cue; partially
    reproduced when one group does. Open: how labels are permuted within participants, as the Methods
    speak only of group labels. The readings are (a) swapping the two conditions within a
    participant, the exchange a paired test allows; (b) Run_Thresh_2D.m, which shuffles the
    condition labels over all maps before a paired test.
  depends_on:
  - fig3f-cue-theta-alpha-attenuated
- id: fig3j-cue-conflict-theta
  statement: Theta power at Cz 400 to 500 ms after the cue was higher on incongruent than on congruent
    trials, a main effect of conflict.
  source: Results, Cue-related EEG activity; Figure 3J
  quote: The tf-ROI cue-related activity was attenuated on both congruent and incongruent trials for PD
    patients (blue box in Fig. 3I ; main effect of conflict
  statistics:
  - test: ANOVA, main effect of conflict
    statistic: F(1, 54) = 49.6, partial eta squared 0.5
    p: 0.001
    n: 28 PD and 28 controls
  criterion: >-
    Reproduced when the main effect of conflict has p < 0.05 and incongruent exceeds congruent.

    Groups: 28 PD ON medication against 28 controls (Results, Boundary Conditions). The scripts call the
    second session of PD participant 824 bad EEG; Figure2_SFFT_TOPO.m lists it as the ON session. The
    paper does not mention it and its degrees of freedom need 28 PD. Readings: (a) the participant's
    cell means are replaced by the mean of the PD group (POWER_ROI_Statistics_Fig3to6.m); (b) the
    first session stands for both states (a comment of Step2_CC_PostProcess_Cue_Resp.m, and
    Figure2_SFFT_TOPO.m). Leaving the participant out is a variant.

    Preprocessing (Methods, EEG Recording and Preprocessing): remove FT9, FT10, TP9 and TP10; epoch
    around stimulus onset, -2000 to 2000 ms; re-create CPz; find bad channels and epochs with FASTER and
    pop_rejchan, interpolate the channels and reject the epochs; remove eye blinks after ICA; average
    reference. From APPLE_PDDys_CC.m, where the Methods are open: channels flagged by FASTER (variance or
    Hurst exponent, |z| > 3, with FCz as reference) or by pop_rejchan are interpolated by
    spherical splines; epochs flagged by FASTER (|z| > 3 on any of its three measures) are rejected.
    Open: the blink components, which the authors took from a hand-made list tied to their own ICA. The
    readings are the two rules APPLE_PDDys_CC.m offers, (i) components whose correlation with
    the VEOG has |z| > 3, or the largest if none does, and (ii) the same rule on the correlation of
    their maps with a frontopolar template.

    Power (Methods): Morlet wavelets at 50 log-spaced frequencies from 1 to 50 Hz (logspace(.01, 1.7, 50)
    in the code), 3 to 8 cycles, applied to single trials; squared magnitude averaged over the
    trials of a condition, then 10*log10 of its ratio to the baseline, the mean power from -300 to -200 ms
    before the cue over all training cues, the same for every condition (Step2 scripts). The
    cue-locked conditions hold all training cues, whatever the response
    (Step2_CC_PostProcess_Cue_Resp.m).

    Region: Cz, 4 to 8 Hz, 400 to 500 ms after the cue; -200 to 50 ms around the response for
    response-locked claims (Methods). In the code this is the wavelets from 3.95 to 8.07 Hz (18 to
    27). The value is the mean dB over the region.

    ANOVA: group between and condition within participants, df 1 and 54 (anova_rm.m).
- id: fig3j-cue-theta-lower-in-pd
  statement: Theta power at Cz 400 to 500 ms after the cue was lower in PD than in controls on both trial
    types, a main effect of group.
  source: Results, Cue-related EEG activity; Figure 3J
  quote: The tf-ROI cue-related activity was attenuated on both congruent and incongruent trials for PD
    patients
  statistics:
  - test: ANOVA, main effect of group
    statistic: F(1, 54) = 3.8, partial eta squared 0.5
    p: 0.05
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig3j-cue-conflict-theta. Reproduced when the main effect of group has p at
    most 0.05 by the rule of the header and the mean of PD is below that of controls for congruent and for
    incongruent trials; not reproduced when the effect is not found. The printed F gives a p of about
    0.056, so an F close to 3.8 with p just above 0.055 is to be described as such in the notes.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig3ij-cue-conflict-no-interaction
  statement: Conflict-related theta after the cue did not differ between PD and controls.
  source: Results, Cue-related EEG activity; Figure 3I and 3J
  quote: we did not find differences in mid-frontal theta activity specific to cue-related conflict in PD
  criterion: >-
    A claim of absence, judged on the two tests the paper used: the group by conflict interaction of
    the ANOVA of fig3j-cue-conflict-theta at 0.05 (Figure 3J, "no interaction"), and the cluster test of
    fig3f-cue-theta-alpha-attenuated between groups on the maps of incongruent minus congruent
    (Figure 3I). Reproduced when the interaction is not found and no significant cluster includes points
    within 4 to 8 Hz after the cue; not reproduced when either is found.
  depends_on:
  - fig3j-cue-conflict-theta
  - fig3f-cue-theta-alpha-attenuated
- id: fig3m-cue-conflict-topography
  statement: The scalp topography of cue-related conflict theta was similar in the two groups, with few
    differences, over para-median leads.
  source: Results, Cue-related EEG activity; Figure 3K to 3M
  quote: Cue-related activity had similar scalp topography with a few differences over para-median leads
  criterion: >-
    Region power of fig3j-cue-conflict-theta at each of the 60 electrodes, incongruent minus congruent;
    uncorrected two-tailed t-tests between groups at p < 0.05, as marked in Figure 3M
    (Figure3_Cue_ERP_TF_TOPO.m). The paper gives no count and no measure of similarity. "Few" is read as
    (a) fewer than half of the electrodes or (b) at most 6 of 60 (10%); "similar" as a positive
    correlation over electrodes of the two groups' mean maps (Figure 3K and 3L). These are the reader's
    readings, so the outcome rests on an assumption. Reproduced when the maps correlate positively and
    the count is few and above zero; the electrodes are listed and compared with the para-median leads.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig4c-response-erp-conflict
  statement: The response-locked ERP at Cz (peak at -55 ms minus trough at 15 ms) on correct trials showed
    a main effect of conflict at the edge of significance (p = 0.051).
  source: Results, Response-related EEG; Figure 4C and its legend
  quote: revealed a main effect of conflict without a main effect of group or higher interaction
  statistics:
  - test: ANOVA, main effect of conflict
    statistic: F(1, 54) = 4, partial eta squared 0.07
    p: 0.051
    n: 28 PD and 28 controls
  criterion: ERP measure of fig3c-cue-erp-no-effects, locked to the response, latencies -55 and 15 ms
    (Results), correct trials only (Figure 4 legend; Step2_CC_PostProcess_CORRECT_Trials.m). Reproduced
    when the main effect of conflict has p at most 0.05 by the rule of the header. The paper does not
    state the direction, which is reported.
  depends_on:
  - fig3c-cue-erp-no-effects
- id: fig4c-response-erp-no-group-effect
  statement: The response-locked ERP on correct trials did not differ between PD and controls, and its
    conflict effect did not interact with group.
  source: Results, Response-related EEG; Figure 4A to 4C
  quote: As with cues, ERPs for response were similar between control and PD
  statistics:
  - about: main effect of group
    test: ANOVA
    statistic: F(1, 54) = 0.4, partial eta squared 0.06
    p: 0.6
    n: 28 PD and 28 controls
  - about: interaction
    test: ANOVA
    statistic: F(1, 54) = 0.01, partial eta squared 0.0002
    p: 0.9
  criterion: A claim of absence, judged on the group effect and the interaction of the ANOVA of
    fig4c-response-erp-conflict, at 0.05. Reproduced when neither is found; not reproduced when either
    is.
  depends_on:
  - fig4c-response-erp-conflict
- id: fig4f-response-theta-alpha-attenuated
  statement: PD patients had less theta and alpha power around correct responses at Cz than controls.
  source: Results, Response-related EEG; Figure 4D to 4F
  quote: PD patients had attenuated response-related theta and alpha band power
  statistics:
  - test: cluster-based permutation test, two-tailed t-tests
    p: 0.05
    p_relation: "<"
    corrected: cluster mass, 1000 permutations
    n: 28 PD and 28 controls
  criterion: The cluster test of fig3f-cue-theta-alpha-attenuated on response-locked maps of correct
    trials, the average of the congruent and incongruent dB maps (Figure 4 legend;
    Figure4_Resp_CORRECT_ERPs_TF_TOPO.m), with the pre-cue baseline. Reproduced when significant clusters
    in which controls exceed PD include points within 4 to 8 Hz and points within 9 to 12 Hz;
    partially reproduced when this holds for one band.
  depends_on:
  - fig3f-cue-theta-alpha-attenuated
- id: fig4gh-response-conflict-controls-only
  statement: Conflict-related activity around the response, higher for incongruent than congruent trials
    in theta, was significant in controls but not in PD.
  source: Results, Response-related EEG; Figure 4G and 4H
  quote: Only the control group had significant conflict-specific activity
  statistics:
  - about: incongruent against congruent, controls
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster mass, 1000 permutations
    n: 28 controls
  criterion: The within-group cluster test of fig3gh-cue-conflict-theta-both-groups, with both of its
    readings, on response-locked maps of correct trials. Reproduced when controls have a significant
    cluster with incongruent above congruent that includes points within 4 to 8 Hz and PD have none
    there; partially reproduced when both groups have one and that of controls has the larger mass; not
    reproduced otherwise.
  depends_on:
  - fig3gh-cue-conflict-theta-both-groups
- id: fig4i-response-conflict-no-cluster
  statement: In the full time-frequency map, the difference between groups in response conflict did not
    reach cluster-corrected significance.
  source: Results, Response-related EEG; Figure 4I
  quote: the difference between groups did not reach cluster-corrected significance
  criterion: A claim of absence, judged on the cluster test of fig3f-cue-theta-alpha-attenuated between
    groups on the response-locked maps of incongruent minus congruent, correct trials. Reproduced when
    no cluster is significant; not reproduced when one is. The largest cluster and its p are given.
  depends_on:
  - fig3f-cue-theta-alpha-attenuated
- id: fig4j-response-conflict-theta
  statement: Theta power at Cz from -200 to 50 ms around correct responses was higher on incongruent than
    on congruent trials, a main effect of conflict.
  source: Results, Response-related EEG; Figure 4J
  quote: an ANOVA of response-related spectral power in our a priori tf-ROI (blue box in 4I) revealed a
    main effect of conflict
  statistics:
  - test: ANOVA, main effect of conflict
    statistic: F(1, 54) = 44.8, partial eta squared 0.45
    p: 0.001
    n: 28 PD and 28 controls
  criterion: Region power and ANOVA of fig3j-cue-conflict-theta, locked to the response, -200 to 50 ms,
    correct trials only (Figure 4 legend; Step2_CC_PostProcess_CORRECT_Trials.m), with the pre-cue
    baseline. Reproduced when the main effect of conflict has p < 0.05 with incongruent above congruent.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig4j-response-theta-lower-in-pd
  statement: Theta power at Cz around correct responses was lower in PD than in controls, a main effect of
    group.
  source: Results, Response-related EEG; Figure 4J
  quote: revealed a main effect of conflict ... a main effect of group
  statistics:
  - test: ANOVA, main effect of group
    statistic: F(1, 54) = 5.7, partial eta squared 0.6
    p: 0.02
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig4j-response-conflict-theta. Reproduced when the main effect of group has p <
    0.05 with PD below controls; not reproduced otherwise.
  depends_on:
  - fig4j-response-conflict-theta
- id: fig4j-response-conflict-interaction
  statement: The increase of theta with response conflict was smaller in PD than in controls, a
    significant interaction of conflict and group.
  source: Results, Response-related EEG; Figure 4J
  quote: and a significant interaction of response conflict with PD ... These data indicate that PD
    patients had attenuated mid-frontal theta specific to response-conflict
  statistics:
  - test: ANOVA, interaction of conflict and group
    statistic: F(1, 54) = 5.03, partial eta squared 0.08
    p: 0.03
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig4j-response-conflict-theta. Reproduced when the interaction has p < 0.05 and
    incongruent minus congruent is smaller in PD than in controls; not reproduced otherwise.
  depends_on:
  - fig4j-response-conflict-theta
- id: fig4m-response-conflict-topography
  statement: Response-conflict theta had a similar mid-frontal topography in both groups, more constrained
    in PD, and differed between groups over midline and right centro-frontal electrodes.
  source: Results, Response-related EEG; Figure 4K to 4M
  quote: This activity had similar mid-frontal topography in control and PD patients, albeit more
    constrained in PD ... PD patients had slightly right-lateralized centro-frontal differences in theta
    activity as a result of conflict
  criterion: >-
    Region power of fig4j-response-conflict-theta at each electrode, incongruent minus congruent;
    uncorrected two-tailed paired t-tests in each group and t-tests between groups, p < 0.05, as marked
    in the figure (Figure4_Resp_CORRECT_ERPs_TF_TOPO.m). The paper gives no counts. Read as three parts:
    (1) in both groups the electrode with the largest difference is a frontal or central
    midline or adjacent one (F, FC or C, z, 1 or 2); (2) fewer electrodes are significant in PD
    than in controls; (3) the electrodes where controls exceed PD include a midline one and more on the
    right than on the left. Reproduced when all three hold, partially when two do. The parts are the
    reader's reading of words without a test, so the outcome rests on an assumption.
  depends_on:
  - fig4j-response-conflict-theta
- id: fig5c-error-erp
  statement: The response-locked ERP at Cz (peak at -55 ms minus trough at 25 ms) differed between error
    and correct responses, with no other effect.
  source: Results, Error-related EEG; Figure 5C and its legend
  quote: ANOVA of response-related ERPs (difference between −55 ms and 25 ms) revealed a main effect of
    errors only
  statistics:
  - test: ANOVA, main effect of errors
    statistic: F(1, 54) = 17.5, partial eta squared 0.24
    p: 0.001
    n: 28 PD and 28 controls
  criterion: ERP measure of fig3c-cue-erp-no-effects, locked to the response, latencies -55 and 25 ms, for
    all correct and all error responses of the training phase (Step2_CC_PostProcess_Cue_Resp.m).
    Reproduced when the main effect of errors has p < 0.05 and neither the group effect nor the
    interaction is found at 0.05; partially reproduced when the effect of errors is found together
    with one of the others. The direction is not stated by the paper and is reported.
  depends_on:
  - fig3c-cue-erp-no-effects
- id: fig5d-error-correct-theta-alpha-attenuated
  statement: PD patients had less theta and alpha power than controls around responses, over correct and
    error responses together.
  source: Results, Error-related EEG; Figure 5D
  quote: patients had less theta and alpha power after both error and correct responses
  statistics:
  - test: cluster-based permutation test, two-tailed t-tests
    p: 0.05
    p_relation: "<"
    corrected: cluster mass, 1000 permutations
    n: 28 PD and 28 controls
  criterion: The cluster test of fig3f-cue-theta-alpha-attenuated between groups on the average of the
    correct and error response-locked dB maps (Figure5_Resp_ERPs_TF_TOPO.m). Reproduced when significant
    clusters in which controls exceed PD include points within 4 to 8 Hz and points within 9 to 12 Hz;
    partially reproduced when this holds for one band. Maps of correct and of error responses alone are
    variants, as the sentence names both.
  depends_on:
  - fig3f-cue-theta-alpha-attenuated
- id: fig5f-error-theta
  statement: Theta power at Cz from -200 to 50 ms around the response differed between error and correct
    responses, a main effect of errors.
  source: Results, Error-related EEG; Figure 5F
  quote: revealed main effects of errors and group
  statistics:
  - test: ANOVA, main effect of errors
    statistic: F(1, 54) = 11.5, partial eta squared 0.2
    p: 0.001
    n: 28 PD and 28 controls
  criterion: >-
    Region power and ANOVA of fig3j-cue-conflict-theta, locked to the response, -200 to 50 ms, for all
    correct and all error responses of the training phase, with the pre-cue baseline. Reproduced when the
    main effect of errors has p < 0.05. The paper does not state the direction in words; it is
    reported, with the Introduction's expectation that theta rises after mistakes. No minimum
    number of error trials is given and none is applied. A participant without an error trial has no value;
    the code replaces missing PD values by the group mean and has no rule for controls, so
    the same replacement is used for them and the variant without that participant is shown.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig5f-error-theta-lower-in-pd
  statement: Theta power around error and correct responses was lower in PD than in controls, a main effect
    of group.
  source: Results, Error-related EEG; Figure 5F
  quote: These data indicate that the PD group had diminished overall activity
  statistics:
  - test: ANOVA, main effect of group
    statistic: F(1, 54) = 5.02, partial eta squared 0.4
    p: 0.03
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig5f-error-theta. Reproduced when the main effect of group has p < 0.05 with PD
    below controls; not reproduced otherwise.
  depends_on:
  - fig5f-error-theta
- id: fig5ef-error-no-interaction
  statement: Error-specific activity (error minus correct) did not differ between PD and controls, in the
    theta region or in the full map.
  source: Results, Error-related EEG; Figure 5E and 5F
  quote: there were no significant differences between control and PD groups for error-specific processing
  criterion: A claim of absence, judged on the paper's two tests, the interaction of the ANOVA of
    fig5f-error-theta at 0.05, and the cluster test of fig3f-cue-theta-alpha-attenuated between groups
    on the maps of error minus correct. Reproduced when neither the interaction nor any significant
    cluster is found; not reproduced when either is.
  depends_on:
  - fig5f-error-theta
  - fig3f-cue-theta-alpha-attenuated
- id: fig5g-error-topography
  statement: The scalp topography of error-related theta showed few consistent differences between
    controls and PD.
  source: Figure 5G legend
  quote: there were few consistent differences between control and PD patients
  criterion: Region power of fig5f-error-theta at each of the 60 electrodes, error minus correct;
    uncorrected two-tailed t-tests between groups at p < 0.05 (Figure5_Resp_ERPs_TF_TOPO.m). The
    paper gives no count, so "few" has the two readings of fig3m-cue-conflict-topography, and the outcome
    rests on an assumption. Reproduced when the number of electrodes that differ is few, zero included.
  depends_on:
  - fig5f-error-theta
- id: fig6c-post-error-erp
  statement: The response-locked ERP at Cz differed between post-error and post-correct trials, with no
    effect of group and no interaction.
  source: Results, Post-error EEG; Figure 6C
  quote: Analyses of ERPs on post-error trials revealed a significant main effect on post-error trials
    compared with post-correct trials but no effect of group or interaction
  statistics:
  - test: ANOVA, main effect of post-error trials
    statistic: F(1, 54) = 7.6, partial eta squared 0.12
    p: 0.008
    n: 28 PD and 28 controls
  criterion: >-
    ERP measure of fig3c-cue-erp-no-effects, locked to the response, for the post-error and post-correct
    trials of fig6e-post-error-theta. The latencies are given in two ways, (a) -55 and 15 ms (Results),
    or (b) -25 and 25 ms (Figure 6C legend, "P-25 – N25", and
    Figures3_6_ALL_ERPs_Amplitude_Statistics.m). Reproduced when, under one of them, the main effect
    of post-error has p < 0.05 and neither the group effect nor the interaction is found at 0.05;
    partially reproduced when the main effect comes with one of the others. The direction is not
    stated and is reported. The code's baseline here is -500 to -200 ms, a variant.
  depends_on:
  - fig3c-cue-erp-no-effects
  - fig6e-post-error-theta
- id: fig6e-post-error-theta
  statement: Theta power at Cz from -200 to 50 ms around the response differed between post-error and
    post-correct trials, a main effect of post-error trials.
  source: Results, Post-error EEG; Figure 6E
  quote: An ANOVA revealed a main-effect of post-error trials
  statistics:
  - test: ANOVA, main effect of post-error trials
    statistic: F(1, 54) = 6.37, partial eta squared 0.1
    p: 0.01
    n: 28 PD and 28 controls
  criterion: >-
    Region power and ANOVA of fig3j-cue-conflict-theta, locked to the response, -200 to 50 ms. Post-error
    trials are correct trials after an error and post-correct trials are correct trials after a correct
    one (Introduction; Figure 1A legend). Open: what counts as the trial before. The readings are
    (a) the previous response among the epochs kept after cleaning, passing over rejected epochs and
    trials without a response, as Step2_CC_PostCorrectError_Process.m does; (b) the trial shown just
    before in the task. The baseline is that of the Methods, -300 to -200 ms before the cue; the code's
    -500 to -200 ms is a variant. Reproduced when the main effect of post-error has p < 0.05. The paper
    does not state its direction, which is reported. Participants without a post-error trial are treated
    as in fig5f-error-theta.
  depends_on:
  - fig3j-cue-conflict-theta
- id: fig6e-post-error-theta-lower-in-pd
  statement: Theta power around the response on post-error and post-correct trials was lower in PD than in
    controls, a main effect of group.
  source: Results, Post-error EEG; Figure 6E
  quote: a main-effect of post-error trials ... a main effect of group
  statistics:
  - test: ANOVA, main effect of group
    statistic: F(1, 54) = 7.3, partial eta squared 0.5
    p: 0.01
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig6e-post-error-theta. Reproduced when the main effect of group has p < 0.05
    with PD below controls (the text speaks of attenuated theta in PD); not reproduced otherwise.
  depends_on:
  - fig6e-post-error-theta
- id: fig6e-post-error-interaction
  statement: The change of theta on post-error against post-correct trials was attenuated in PD relative to
    controls, a significant interaction.
  source: Results, Post-error EEG; Figure 6E and 6F
  quote: PD patients had attenuated mid-frontal theta for post-error related processes
  statistics:
  - test: ANOVA, interaction of post-error and group
    statistic: F(1, 54) = 6.1, partial eta squared 0.1
    p: 0.02
    n: 28 PD and 28 controls
  criterion: The ANOVA of fig6e-post-error-theta. Reproduced when the interaction has p < 0.05 and
    post-error minus post-correct theta is lower in PD than in controls, as "attenuated" says; not
    reproduced otherwise.
  depends_on:
  - fig6e-post-error-theta
- id: fig6f-post-error-topography
  statement: The difference between groups in post-error theta had a central scalp topography.
  source: Figure 6F legend
  quote: Scalp topography revealed that this activity had central topography
  criterion: Region power of fig6e-post-error-theta at each electrode, post-error minus post-correct,
    controls minus PD, with uncorrected two-tailed t-tests between groups at p < 0.05
    (Figure6_PostError_ERP_TF_TOPO_Corr.m). The paper gives no measure of "central". Read as the largest
    difference lying at a frontocentral, central or centroparietal electrode on or next to the midline
    (FC, C or CP, z, 1 or 2) and at least one of these being significant. Reproduced when both hold;
    partially when one does. The outcome rests on this assumption.
  depends_on:
  - fig6e-post-error-theta
- id: fig6g-post-error-theta-disease-duration
  statement: In PD patients ON medication, the difference in theta power between post-error and
    post-correct trials correlated positively with disease duration (rho = 0.4).
  source: Results, Post-error EEG; Figure 6G
  quote: These differences in post-error theta power were significantly correlated with disease duration
  statistics:
  - test: correlation (rho)
    statistic: rho = 0.4
    p: 0.03
    p_relation: "<"
    n: 28 PD
  expected:
  - quantity: rho, post-error minus post-correct theta against years since diagnosis
    value: 0.4
    tolerance: 0.05
  criterion: >-
    Spearman correlation (Figure6_PostError_ERP_TF_TOPO_Corr.m; the paper prints rho) over the 28 PD ON
    medication between years since diagnosis (Table 1) and region theta of fig6e-post-error-theta,
    post-error minus post-correct. Reproduced when rho is positive with p < 0.05 and rounds to 0.4
    (tolerance 0.05, the rounding of one printed decimal); partially reproduced when it is positive with
    p < 0.05 but outside the tolerance; not reproduced otherwise.
  depends_on:
  - fig6e-post-error-theta
- id: fig7-off-group-effects
  statement: PD patients OFF medication also had different, attenuated theta power from controls in all
    four contrasts (cue conflict, response conflict, error, post-error).
  source: Results, Boundary Conditions; Figure 7 and its legend
  quote: all contrasts had a main effect for group
  statistics:
  - test: ANOVA, main effect of group, each contrast
    p: 0.05
    p_relation: "<"
    n: 28 PD OFF and 28 controls
  criterion: The region measures and ANOVAs of fig3j-cue-conflict-theta, fig4j-response-conflict-theta,
    fig5f-error-theta and fig6e-post-error-theta with PD OFF medication in place of ON
    (POWER_ROI_Statistics_FigS1.m). Reproduced when all four group effects have p at most 0.05 by the rule
    of the header with PD below controls (the text calls OFF "highly similar" to ON); partially
    reproduced when two or three do.
  depends_on:
  - fig3j-cue-conflict-theta
  - fig4j-response-conflict-theta
  - fig5f-error-theta
  - fig6e-post-error-theta
- id: fig7-off-condition-effects
  statement: With PD patients OFF medication and controls, theta power showed a main effect of condition for
    cue conflict, response conflict and errors, but not for post-error trials.
  source: Figure 7 legend
  quote: In all conditions except post-error trials, there was significant main effect for condition
  statistics:
  - about: cue conflict, response conflict and error contrasts
    test: ANOVA, main effect of condition
    p: 0.05
    p_relation: "<"
    n: 28 PD OFF and 28 controls
  criterion: The four ANOVAs of fig7-off-group-effects. Reproduced when the main effect of condition has p <
    0.05 for cue conflict, response conflict and errors and is not found at 0.05 for post-error
    trials; partially reproduced when three of the four outcomes agree.
  depends_on:
  - fig7-off-group-effects
- id: fig7-off-interactions
  statement: OFF medication, the group by condition interaction was significant for cue conflict and for
    response conflict, and not for errors or post-error trials.
  source: Figure 7 legend
  quote: Significant interactions were only observed in cue- and response-related conflict tasks
  statistics:
  - about: cue conflict and response conflict contrasts
    test: ANOVA, interaction
    p: 0.05
    p_relation: "<"
    n: 28 PD OFF and 28 controls
  criterion: The four ANOVAs of fig7-off-group-effects. Reproduced when the interaction has p < 0.05 for both
    conflict contrasts, with the smaller conflict effect in PD, and is not found at 0.05 for errors and
    post-error trials; partially reproduced when three of the four outcomes agree. The legend gives no
    direction for the interactions; it is taken from the text, which calls the OFF findings highly
    similar to those ON.
  depends_on:
  - fig7-off-group-effects
- id: fig8abc-no-medication-effect
  statement: Theta power in the cue conflict, response conflict and error contrasts did not differ between PD
    patients ON and OFF medication.
  source: Results, Boundary Conditions; Figure 8A to 8C
  quote: there were no ON vs. OFF differences ( Fig. 8 ) with the exception that post-error effects appeared
    to be specific to ON medication
  criterion: >-
    A claim of absence, judged on the medication effect and the medication by condition interaction at
    0.05 in 2×2 ANOVAs of the region measures of fig3j-cue-conflict-theta, fig4j-response-conflict-theta
    and fig5f-error-theta, ON against OFF. The paper does not say how the repeated sessions enter; its
    code treats ON and OFF as two independent groups (POWER_ROI_Statistics_FigS2.m), which is taken as the
    paper's test. An ANOVA with medication within participants is a variant, to be shown as the
    sounder test. Reproduced when none of the six effects is found; not reproduced when any is. The
    legend of Figure 8C also reports no main effect of condition for the error contrast, against the
    effect of errors in Figures 5F and 7C; this effect is reported and not judged.
  depends_on:
  - fig3j-cue-conflict-theta
  - fig4j-response-conflict-theta
  - fig5f-error-theta
- id: fig8d-post-error-on-against-off
  statement: Post-error theta power was specifically lower in PD patients ON medication than OFF.
  source: Figure 8D legend; Results, Boundary Conditions
  quote: Post-error theta power was specifically diminished in patients ON medication.
  statistics:
  - test: ANOVA
    p: 0.05
    p_relation: "<"
    n: 28 PD, ON and OFF
  criterion: >-
    The ANOVA of fig8abc-no-medication-effect on the region measure of fig6e-post-error-theta. The text
    says that "the difference between ON and OFF theta power was still significant" and does not name the
    effect. The readings are (a) the medication by condition interaction, with post-error minus
    post-correct lower ON; (b) the main effect of medication, with ON lower; (c) a two-tailed test of ON
    against OFF on post-error minus post-correct theta, paired. Reproduced when one of them has p < 0.05 in
    that direction; not reproduced when none does.
  depends_on:
  - fig6e-post-error-theta
  - fig8abc-no-medication-effect
- id: off-no-correlation-disease-duration
  statement: The correlation between post-error theta and disease duration was not present OFF medication.
  source: Results, Boundary Conditions
  quote: The correlation between post-error theta and disease duration did not hold OFF medication
  criterion: A claim of absence, judged on the correlation of fig6g-post-error-theta-disease-duration with
    the PD patients' OFF sessions, two-tailed at 0.05. Reproduced when p > 0.05; not reproduced when
    p < 0.05 with a positive rho. Rho is given either way.
  depends_on:
  - fig6g-post-error-theta-disease-duration
- id: no-correlation-updrs
  statement: The theta measures did not correlate with UPDRS motor scores or other symptom variables.
  source: Results, Boundary Conditions
  quote: We did not find correlations with UPDRS or other relevant symptom variables.
  criterion: >-
    A claim of absence. The paper gives neither the theta measures nor the other variables nor the
    test. The test is read as the Spearman correlation of fig6g-post-error-theta-disease-duration, at
    0.05 uncorrected. Measures: (a) the post-error difference alone, which that sentence follows; (b) the
    four differences of condition used by the classifier (Methods, Classification). Variables: UPDRS motor
    of the same session; of the rest of Table 1, LED, MMSE and BDI are reported as the candidates
    for "other relevant symptom variables" but not judged. Reproduced when no correlation with UPDRS is
    found; not reproduced when one is. When (a) and (b) disagree, (a) is adopted as an assumption.
  depends_on:
  - fig6g-post-error-theta-disease-duration
- id: visit-number-no-effect
  statement: Whether patients were seen ON first or OFF first had no main effect and no interaction in any
    ANOVA.
  source: Results, Boundary Conditions
  quote: We included the visit number as a factor in all ANOVAs; there were no significant main or
    interaction effects in any case
  criterion: >-
    A claim of absence. The Methods code visit as 1 for controls and PD ON first and 2 for PD OFF first; the
    scripts have no such test. As controls have only visit 1, visit and its interaction with condition
    can be estimated only from PD. The test is read as adding this factor to the ANOVAs of
    fig3j-cue-conflict-theta, fig4j-response-conflict-theta, fig5f-error-theta and
    fig6e-post-error-theta. Reproduced when neither visit nor visit by condition is found at 0.05 in
    any of the four; not reproduced when one is. The same test on reaction times (fig1b-rt-conflict,
    fig1d-post-error-slowing) and ERPs is reported, as the sentence says "all ANOVAs".
  depends_on:
  - fig3j-cue-conflict-theta
  - fig4j-response-conflict-theta
  - fig5f-error-theta
  - fig6e-post-error-theta
- id: figs1-itpc-reduced-to-responses
  statement: Inter-trial phase consistency showed no group by condition interactions, but was reduced
    around responses in PD in some comparisons.
  source: Results, Boundary Conditions (Figure S1, not read)
  quote: there were no significant interactions but some findings of reduced phase consistency to responses
    in PD patients
  criterion: >-
    The supplement was not supplied, so Figure S1 and its comparisons are not known; the method is that of
    FigureS3_ITPC.m. Phase consistency at Cz is the length of the mean unit vector of wavelet phase over
    the trials of a condition, for PD ON and controls: cue-locked congruent and incongruent,
    response-locked correct and error, response-locked post-correct and post-error, with the wavelets and
    trials of the power claims. The cluster test of fig3f-cue-theta-alpha-attenuated is run between
    groups on each condition and on the difference in each of the three pairs. Reproduced when no
    difference map has a significant cluster and at least one of the four response-locked conditions has a
    significant cluster with PD below controls; partially reproduced when only one of these two holds.
    The number of trials per condition is not equated in the code; it is reported, as it biases the
    measure.
  depends_on:
  - fig3f-cue-theta-alpha-attenuated
- id: fig9-combined-classification
  statement: A linear classifier using the four theta contrasts and relative resting alpha separated PD ON
    medication from controls with 69% sensitivity and 72% specificity.
  source: Results, Pattern Classification; Figure 9
  quote: The combination of all variables yielded a balanced 69% sensitivity and 72% specificity
  expected:
  - quantity: sensitivity, all variables
    value: 69
    tolerance: 6.9
    unit: "%"
  - quantity: specificity, all variables
    value: 72
    tolerance: 7.2
    unit: "%"
  criterion: >-
    Features (Methods, Classification): at Cz, region theta of fig3j-cue-conflict-theta,
    fig4j-response-conflict-theta, fig5f-error-theta and fig6e-post-error-theta, each as conflict or error
    minus its comparison; and relative alpha at rest, 8 to 12 Hz over 1 to 50 Hz, from the spectra of
    fig2a-rest-theta-no-difference, at Cz as in Figure 2 (assumed, as the electrode is not repeated),
    with the OFF session for the participant without rest ON. Linear SVM (fitcsvm defaults), 500
    repeats, each holding out one random PD and one random control and training on the other 27 of
    each; features z-scored with the training mean and SD of both groups together. Accuracy is the mean
    over repeats. The seed is not given and cannot matter at 500 repeats beyond about two points. Two
    readings of the numbers: (a) sensitivity is the share of PD classified as PD (69) and
    specificity that of controls (72), as in the Results; (b) the two are the other way round, as the
    Abstract prints a specificity of 69% and a sensitivity of 72%, and Classify_Scalars.m as deposited
    puts the controls in the set its functions label patients. Reproduced when both values are within
    tolerance under one reading; partially reproduced when one value is, or when both exceed 50% and
    their mean is within 7 points of 70.5.
  depends_on:
  - fig3j-cue-conflict-theta
  - fig4j-response-conflict-theta
  - fig5f-error-theta
  - fig6e-post-error-theta
  - fig2a-rest-theta-no-difference
- id: fig9-single-theta-classification
  statement: Used alone, error-specific theta classified at chance, while the cue conflict, response conflict
    and post-error theta contrasts had near-chance sensitivity and specificities of 72 to 77%.
  source: Results, Pattern Classification; Figure 9
  quote: While error-specific theta power was at chance, the other three task conditions had near-chance
    sensitivity but reasonable specificity (72–77%)
  expected:
  - quantity: specificity of each of the three other theta contrasts (reported range 72 to 77)
    value: 74.75
    tolerance: 9.95
    unit: "%"
  criterion: >-
    The classifier of fig9-combined-classification on one feature at a time, with both of its readings of
    sensitivity and specificity. The expected value and tolerance span the reported range widened by
    10% of each bound (64.8 to 84.7%). The paper gives no limit for chance. Readings: an accuracy is at or
    near chance when (a) it is between 45 and 55%, or (b) a two-sided binomial test with n = 28 does not
    tell it from 50% at 0.05. Reproduced when the mean accuracy for errors is at chance, and the other
    three have near-chance sensitivity and a specificity in range; partially reproduced when this holds
    for the errors and one or two of the others, or for the three others only.
  depends_on:
  - fig9-combined-classification
- id: fig9-alpha-classification
  statement: Relative resting alpha power alone gave high sensitivity (85%) but poor specificity (22%).
  source: Results, Pattern Classification; Figure 9
  quote: Resting alpha power had impressive sensitivity (85%) but poor specificity (22%)
  expected:
  - quantity: sensitivity, relative resting alpha
    value: 85
    tolerance: 8.5
    unit: "%"
  - quantity: specificity, relative resting alpha
    value: 22
    tolerance: 3.6
    unit: "%"
  criterion: The classifier of fig9-combined-classification on relative alpha alone, with both of its readings
    of sensitivity and specificity. The tolerance of the specificity is 3.6 points, one participant in 28,
    as 10% of 22 is less than one participant. Reproduced when both values are within tolerance under one
    reading; partially reproduced when one is.
  depends_on:
  - fig9-combined-classification
- id: figs2-classification-robust
  statement: The classification result was stable across algorithms, cross-validation methods, medication
    status and feature variations.
  source: Results, Pattern Classification; Methods, Classification, paragraph 3 (Figure S2, not read)
  quote: While these outcomes are modest, they are highly stable across algorithm, cross-validation
    procedure, medication status and feature details
  criterion: >-
    The supplement was not supplied, so the accuracies of Figure S2 are not known. The variants are those the
    Methods list, one change at a time from fig9-combined-classification: LASSO in place of SVM; 5-fold,
    10-fold, and leave-one-out with the matched control held out together with each patient, where 5-fold
    and 10-fold hold out 20% and 10% of each group at random in each of 500 repeats
    (Classify_Scalars_SVM.m); OFF in place of ON; the conflict or error condition alone in place of
    the difference; raw in place of relative alpha. "Highly stable" has no measure in the paper. It is
    read as every variant having a mean of sensitivity and specificity within 10% of that of
    fig9-combined-classification as computed here (and above 50%), so the outcome rests on an
    assumption. Reproduced when all variants meet it; partially reproduced when more than half do. The
    matched variant needs the pairs of patients and controls, which the paper's code reads from
    PD_CONFLICT_VARS.xlsx; without them it is left out and this is said.
  depends_on:
  - fig9-combined-classification
EOF
python tools/claims_check.py claims/singh-2018.yaml paper/10.1016-j.neuropsychologia.2018.05.020.txt
grep -niE "rather|—" claims/singh-2018.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/singh-2018.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),len(ids),[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short; grep -niE "Singh|Richardson|Author" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
off=[2,1,1,2,2,1,1,1,2,2,2,1,2,2,1,1,2,1,1,2,2,1,1,2,2,1,1,1]
on=[1,2,2,1,1,2,2,2,1,1,1,2,1,1,2,2,1,2,2,1,1,2,1,1,1,2,2,2]
s=[*range(801,812),*range(813,830)]
print([(a,b,c) for a,b,c in zip(s,on,off) if b==c or a==803], "ON first", on.count(1), "OFF first excl. same", sum(o==1 and n==2 for o,n in zip(off,on)))
E
curl -s -m 30 https://api.crossref.org/works/10.1016/j.neuropsychologia.2018.05.020 | python3 -I -c "import json,sys; m=json.load(sys.stdin)['message']; print([(a.get('given'),a['family']) for a in m['author']])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/singh-2018.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
r("""    Groups: 28 PD ON medication against 28 controls (Results, Boundary Conditions). The scripts call the
    second session of PD participant 824 bad EEG; Figure2_SFFT_TOPO.m lists it as the ON session. The
    paper does not mention it and its degrees of freedom need 28 PD. Readings: (a) the participant's
    cell means are replaced by the mean of the PD group (POWER_ROI_Statistics_Fig3to6.m); (b) the
    first session stands for both states (a comment of Step2_CC_PostProcess_Cue_Resp.m, and
    Figure2_SFFT_TOPO.m). Leaving the participant out is a variant.
""","""    Groups: 28 PD ON medication against 28 controls (Results, Boundary Conditions). The scripts call the
    second session of PD participant 824 bad EEG, which the paper does not mention. It is read as the
    OFF session: Figure2_SFFT_TOPO.m gives session 1 for this participant in both states, and only with
    session 1 as ON does its list have the 14 patients ON first of the Methods. The state is to be checked
    against the dataset's own labels. The degrees of freedom need 28 PD in each state, so for the
    state without a usable session the readings are (a) the participant's cell means are replaced by
    the mean of the PD group in that state (the POWER_ROI_Statistics scripts); (b) the first session
    stands for both states (a comment of Step2_CC_PostProcess_Cue_Resp.m, and Figure2_SFFT_TOPO.m).
    Leaving the participant out is a variant.
""")
r("""    power spectral density, are a variant. One participant lacked resting data ON and the OFF session is
    used, as the Methods do for the classifier. The""","""    power spectral density, are a variant. One participant lacked resting data ON (Methods) and the OFF
    session is used, as the Methods do for the classifier. The scripts replace session 1 of participant
    803 by session 2, and the lists in Figure2_SFFT_TOPO.m make session 1 the OFF one, against the
    Methods; whichever session is missing, the other is used. The""")
r("""    (POWER_ROI_Statistics_FigS1.m). Reproduced when all four""","""    (POWER_ROI_Statistics_FigS1.m), and both readings for participant 824 given in
    fig3j-cue-conflict-theta. Reproduced when all four""")
r("""    sounder test. Reproduced when none of the six""","""    sounder test. Both readings for participant 824 in fig3j-cue-conflict-theta are run; when they
    disagree, (a), that of the script, is adopted. Reproduced when none of the six""")
r("""    the PD patients' OFF sessions, two-tailed at 0.05. Reproduced when p > 0.05; not reproduced when
    p < 0.05 with a positive rho. Rho is given either way.""","""    the PD patients' OFF sessions, two-tailed at 0.05. Reproduced when p > 0.05; not reproduced when
    p < 0.05. Rho is given either way. Both readings for participant 824 in fig3j-cue-conflict-theta are
    run; when they disagree, (a), that of the scripts, is adopted.""")
r("""    legend of Figure 3C says""","""    legend of Figure 3 says""") if t.count("    legend of Figure 3C says")==1 else None
open(p,'w').write(t)
E
python tools/claims_check.py claims/singh-2018.yaml paper/10.1016-j.neuropsychologia.2018.05.020.txt; grep -n "824\|803" claims/singh-2018.yaml; grep -nE "^    [A-Za-z].*[a-z]: " claims/singh-2018.yaml | grep -v ">-" | head -12; git status --short --untracked-files=no
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/singh-2018.yaml` from the full text and the authors' own scripts. The quote checker finds 0 problems, and nothing is committed.

## Text and code read
- **Paper:** the full text from PubMed Central (PMC6524769), with Methods, Table 1 and all figure legends. There was no PDF or figure image.
- **Supplement:** not supplied (Table S1, Figures S1 and S2). I went ahead because the main findings rest on the main text. Only two claims point to it: `figs1-itpc-reduced-to-responses` and `figs2-classification-robust`.
- **Code:** the authors' MATLAB scripts dated 2018-03-05, from the PRED+CT share the paper points to. It has no version or commit. I did not open recordings or spreadsheets.
- **Values seen by accident:** the Figure 6 script has per-patient disease durations and theta differences typed into it, so I saw them. I computed nothing from them, and the file's header says so.
- **Other files in the share:** it also holds later, unrelated files from other people, which I listed but did not open.

## Claims

| | Count |
|---|---|
| Claims | 53 |
| With quotes | 53 |
| With statistics | 34 (41 tests) |
| With criteria | 53 |
| With expected values | 7 |

## Details left open, with the readings named
- **Reaction times:** mean or median; correct trials only or all trials with a response. No script covers Figure 1.
- **Error rate:** which trials form the denominator, and whether repeated trials count.
- **"Previous trial":** the last trial shown or the last one with a response. For the Gratton effect, also any previous trial or correct ones only.
- **Blink components:** the authors used a hand-made list, so the two automatic rules in their code are the readings.
- **Participant 824:** the scripts call session 2 bad, and I infer it is the OFF session. Readings are the group mean or session 1 for both states.
- **Within-group cluster test:** swap conditions within a participant, or shuffle as the code does.
- **Post-error ERP:** -55 and 15 ms (Results), or -25 and 25 ms (legend and code).
- **ON against OFF post-error effect:** interaction, main effect of medication, or a paired test.
- **Classifier:** the Abstract and Results swap sensitivity and specificity (69% and 72%), so both are allowed. "Chance" also has two readings.
- **UPDRS correlations:** the post-error difference alone, or all four theta differences.
- **Words without a measure:** "few", "similar", "central" and "highly stable" rest on my readings and are marked as assumptions.

## Problems in the paper to know about
- Several effects printed as p=0.05 work out slightly above it; F(1,54)=3.8 gives about 0.056. The file counts p as found if it rounds to 0.05.
- The Methods and code disagree on wavelet cycles, epoch length, post-error baseline, average-reference order and visit as an ANOVA factor. The Methods are followed, except that the main ANOVAs leave visit out, as the printed degrees of freedom require.
- The code reads the resting EEG from another task's recordings, so this dataset may not hold it. That affects the resting claims and the classifier claims.

## Missing from the paper
- The ANOVA numbers of Figures 7 and 8.
- The direction of the error and post-error main effects.
- The UPDRS and visit-number statistics.
- The contents of Figures S1 and S2.

## End of run

35 turns, 7 minutes, $2.93 at API prices, result: success.
