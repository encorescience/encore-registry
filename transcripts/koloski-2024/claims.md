# koloski-2024 · claims · run 51745994042

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## /{p=0} /^## .*Reader/{p=1} p' docs/protocol.md
```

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
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13415-024-01208-6.txt",
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13415-024-01208-6.txt",
 "offset": 421
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/koloski-2024.yaml; ls papers | head; grep -rl koloski . --include=* 2>/dev/null | head; grep -inE "github|osf|code avail|data avail|supplement" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -80; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/000952/ | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

The supplement (Tables S1 to S3, Fig. S1) isn't in `paper/`. Before deciding whether that means I stop, I'll check how the repository handles missing supplements and what the linked code holds.

**Agent calls Bash**

```bash
grep -rniE "supplement" docs/*.md .github/workflows/papers.yml README.md tools/*.py | cut -c1-400 | head -60
```

```
docs/pilot-notes.md:262:author's reading, such as numbers that appear only in a supplementary
docs/pilot-notes.md:271:PDFs (the six abstract-only papers with their supplements where they have
docs/pilot-notes.md:295:the units the attempt used, as its supplement shows.
docs/pilot-notes.md:305:any supplement the results rest on. An author who cannot read it stops
docs/pilot-notes.md:314:Methods, legends, supplement or the paper's code, and the criterion says
docs/pilot-notes.md:346:with supplements where the results rest on them. Which papers it holds, and which are missing, is in
docs/pipeline.md:100:publication's text and supplement. An attempt whose claims were read from the
docs/pipeline.md:146:What a paper's attempt used that is not a dataset of the paper (code, supplementary files, another group's data,
docs/pipeline.md:155:  <doi as a file name>.txt      the full text: main text, Methods, supplement; cleaned
docs/pipeline.md:157:  <doi as a file name>.supp.pdf a supplement PDF, in Git LFS
docs/pipeline.md:169:missing (the paper, a supplement), without any of the text. The dashboard reads
docs/protocol.md:48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
docs/protocol.md:50:not there, or lacks the Methods or a supplement the results rest on, stop:
docs/protocol.md:73:supplement), and describes the data the paper used: the subjects, sessions,
docs/protocol.md:123:     Methods, the figure legends, the supplement, or the code the paper
docs/protocol.md:321:   paper: the main text, the Methods, the legends, the supplement or the code
README.md:123:When a chain stops for a reason a person can fix (a supplement the reader needs, a
tools/build_figshare_targets.py:5:Figshare holds millions of items, most of them figures and journals' supplementary tables, so the list is chosen,
tools/build_figshare_targets.py:10:ids and MD5 digests. The papers are the DOI given, the item's related materials marked IsSupplementTo,
tools/build_figshare_targe
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
for f in claims/*.yaml; do awk '/^#/{print FILENAME": "$0;next}{exit}' $f; done | grep -iE "supplement" | grep -iE "not (in|under|read|there|avail|provid|suppl|among|includ|part|held)|missing|absent|without|lack" | cut -c1-260 | head -50
```

```
claims/aimon-2019.yaml: # Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/alonso-2020.yaml: # supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
claims/andrews-2024.yaml: # ST6). The version of record was not read. The text cross-references its supplementary tables
claims/arbabi-2023.yaml: # STAR Methods. No PDF was supplied. Missing: the supplement. Document S1 (Figures S1 to S7 and
claims/arbabi-2023.yaml: # Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/azimi-2020.yaml: # only supplementary file is the transparent reporting form, which was not read. The paper links no
claims/bezaire-2016.yaml: #   6. How "theta absent" is judged. The paper's figure supplement 1 of Figure 6 says the
claims/boran-2019.yaml: # the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
claims/bressan-2026.yaml: # Missing. The supplement (Supplementary Tables ST1 to ST8, Supplementary Figures S1 to S11) is
claims/bruno-2017.yaml: # data), and Figure 2, figure supplement 1, which describes the range of dynamics without a finding
claims/burman-2023.yaml: # The supplement (Document S1, Figures S1 to S7 and their legends) is not in the text, and no PDF
claims/chantranupong-2023.yaml: # were not seen; panels are described from their legends and the Results. Missing: Supplementary
claims/chen-2013.yaml: # Supplementary Figures 3 to 5; purified protein, Supplementary Table 2) are not in the data set;
claims/chen-2017.yaml: # everything below is read from the text and legends. Not in the text: the Supplemental Information
claims/chu-2014.yaml: # Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
claims/crandall-2007.yaml: # Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
claims/dana-2016.yaml: # blocked as data m
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 30 "https://api.github.com/users/mfrancoeur648/repos?per_page=100" | grep -E '"(full_name|description|pushed_at|default_branch|size|message)"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 30 "https://github.com/mfrancoeur648?tab=repositories" -o $TMPDIR/r.html -w '%{http_code}\n'; grep -oE 'href="/mfrancoeur648/[^"/?]+"' $TMPDIR/r.html | sort -u; grep -iE "repositories|doesn.t have any" $TMPDIR/r.html | sed 's/<[^>]*>//g' | head; for d in bressan-2026 burman-2023; do awk '/^#/{print;next}{exit}' claims/$d.yaml; echo ----; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 80,200p tools/claims_check.py; cat .github/workflows/papers.yml | grep -niE "missing|stop|report" | head -30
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
[... 366 more lines not kept]
```

**Agent**

The account has one repository, `delay-discounting-with-LFP`. I'll clone it to a temp directory and read it.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/mfrancoeur648/delay-discounting-with-LFP dd; cd dd && git log --format='%H %ad %s' | head; echo; git ls-files -s | awk '{print $4,$5,$6}' | head -100; echo; wc -c $(git ls-files | head -100) 2>/dev/null | tail -60; cat README* | head -80
```

```
23d24b8d4815e89127f8871bc466223c48b9b0f6 Wed Jul 31 09:06:11 2024 -0700 Add files via upload
5dcc01f100b6af05004ae9c6206e72c7d6758def Wed Jul 31 09:02:23 2024 -0700 Initial commit

DD_FTgranger.m  
DD_behavioral_plotting.m  
DDbehaviorplotting.m  
DDrewL_ExcelExtraction_v2.m  
ERSP_DD2.m  
LFP_processingscript_DDFinal.m  
LICENSE  
extractLFPbeh_DD2.m  
getmarkers_DD2.m  
outputExcel_DD_trial_by_trial.m  
rewLExtraction_DD_v3.m  
rewLplottingDD_v9_zscEdit.m  

 84850 DD_FTgranger.m
  5193 DD_behavioral_plotting.m
  4904 DDbehaviorplotting.m
 16291 DDrewL_ExcelExtraction_v2.m
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; for f in LFP_processingscript_DDFinal.m extractLFPbeh_DD2.m getmarkers_DD2.m ERSP_DD2.m; do echo "=== $f"; cat -n $f; done
```

```
=== LFP_processingscript_DDFinal.m
     1	%% initial code to extract and process data from Open Ephys (XDF) files (behavior, LFP). 
     2	% 
     3	% DDFinal modification 
     4	
     5	%
     6	clear all;
     7	
     8	xdfdir = 'C:\Users\Neatlabs Data Engine\Documents\MATLAB\load_xdffunc';
     9	xdfdir2 = 'C:\Users\Neatlabs Data Engine\Documents\MATLAB\xdf-Matlab-master';
    10	addpath(xdfdir)
    11	addpath(xdfdir2)
    12	
    13	rdir='E:\DelayDiscounting_Final_LFP_raw\Pharmacology Study\';  % point to directory where raw data is kept. 
    14	
    15	%Assuming current organization of raw data is based on data acquiring. Will
    16	%resort/save data for each animal based on data acquired.
    17	
    18	%% switched paradigm from 5 Sec LR delay to 500ms LR delay after..(
    19	
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; for f in rewLExtraction_DD_v3.m outputExcel_DD_trial_by_trial.m DDbehaviorplotting.m DD_behavioral_plotting.m; do echo "=== $f"; cat -n $f; done
```

```
=== rewLExtraction_DD_v3.m
     1	%%% RewL script
     2	% Delay Discounting v1 binning script store entire time window across
     3	% electrodes and fbands(bins the cannonical bands)
     4	% Version 2: Properly normalize rewL for each trial type and save data 
     5	% Version 3: Store entire frequency window for OFC spectograms
     6	clearvars;
     7	%% TC/nTC/TE/nTE
     8	clear all; 
     9	close all;
    10	
    11	rdir='E:\dd_processed\trType_labeled\';
    12	sdir ='E:\DD_PhysProcessed\rewL_processedDataV3\';
    13	if~exist(sdir,'dir')
    14	   mkdir(sdir);
    15	end 
    16	cd(rdir)
    17	ddir = dir;
    18	ddir(1:2)=[];
    19	ancnt=1;
[... 619 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; cat -n DDrewL_ExcelExtraction_v2.m; grep -niE "wpli|debiased|fitglm|fitlm|fdr|corr\(" *.m | cut -c1-220 | head -80
```

```
1	% Data storage for Stats script DD phys
     2	% Store high and low reward trial types 
     3	% Store as sheets corresponding to delays containing matrix of beta activity in 12 rew
     4	% related electrodes across all animals and sessions
     5	% Version 2 : Store for all frequencies
     6	clearvars;
     7	%% Preprocess store mean across sessions across animals for each delay length
     8	rdir= 'E:\DD_PhysProcessed\rewL_processedDataV2_New2\';
     9	pltdir = 'E:\DD_PhysProcessed\rewL plots\';
    10	if ~exist(pltdir,'dir')
    11	    mkdir(pltdir)
    12	end
    13	cd(rdir);
    14	ddir=dir(rdir);
    15	ddir(1:2)=[];
    16	
    17	load('E:\DD_PhysProcessed\times_freqs.mat');
    18	% Set Desired Time Window for plotting 
    19	
    20	tw1 = -500;
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; sed -n '1,459p' DD_FTgranger.m | cat -n
```

```
1	% Delay Discounting Connectivity Script
     2	% Calculate granger and WPLI connectivity across Delay conditions
     3	
     4	clearvars;
     5	close all;
     6	%% Load 3Dim epoched Data
     7	rdir='E:\dd_processed\trType_labeled\';
     8	cd(rdir)
     9	ddir = dir;
    10	ddir(1:2)=[];
    11	
    12	sdir = 'E:\DD_PhysProcessed\Connectivity\';
    13	if~exist(sdir,'dir')
    14	   mkdir(sdir);
    15	end 
    16	pdir1 = 'E:\DD_PhysProcessed\Connectivity\GrangerPlots\';
    17	if ~exist(pdir1,'dir')
    18	    mkdir(pdir1)
    19	end
    20	
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; awk 'NR>=690&&NR<=950||NR>=1113&&NR<=1180{print NR": "$0}' DD_FTgranger.m
```

```
690: %         Delay(i).F(b).TW(tw).wpl_hrlr_tt = squeeze(ttest(Delay(i).F(b).TW(tw).TrType(1).wplrtmp,...
691: %            Delay(i).F(b).TW(tw).TrType(2).wplrtmp));
692: %         Delay(i).F(b).TW(tw).wpl_hrlr_tt = squeeze(ttest(Delay(i).F(b).TW(tw).TrType(1).wplrtmp,...
693: %             Delay(i).F(b).TW(tw).TrType(2).wplrtmp));
694: %         
695: %         % Wilcoxon Rank Sum test
696: %         Delay(i).F(b).TW(tw).wpl_hrlr_wrs = squeeze(ranksum(Delay(i).F(b).TW(tw).TrType(1).wplrtmp,...
697: %            Delay(i).F(b).TW(tw).TrType(2).wplrtmp));
698: %         Delay(i).F(b).TW(tw).wpl_hrlr_wrs = squeeze(ranksum(Delay(i).F(b).TW(tw).TrType(1).wplrtmp,...
699: %             Delay(i).F(b).TW(tw).TrType(2).wplrtmp));
700: %                 
701:         end
702:         LL = length(Delay(i).F(b).TW(2).TrType(1).wplrtmp);
703:         % HR-LR trial type differerences (MTW - 0-1s DD important window)
704:         deldif_r = Delay(i).F(b).TW(2).TrType(2).wplrtmp(1:LL,:,:)-Delay(i).F(b).TW(2).TrType(1).wplrtmp;
705:         Delay(i).F(b).wplr_hrlrdf = mean(deldif_r,1,'omitnan');
706:         [~,Delay(i).F(b).wplr_hrlrdf_p] = ttest(deldif_r);
707:         
708: %         % HR-LR trial type differerences (MTW - 0-1s DD important window)
709: %         deldif = Delay(i).F(b).TW(2).TrType(2).wpltmp-Delay(i).F(b).TW(2).TrType(1).wpltmp;
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; awk 'NR<=330{print NR": "$0}' rewLplottingDD_v9_zscEdit.m; grep -nE "^%%|zscore|bslvec|sqrt" rewLplottingDD_v9_zscEdit.m | sed -n '1,90p'
```

```
1: % Delay Discounting Mean Power plotting rewLplottingDD_v1
2: % Version 1 - rewL Imagesc plots yaxis sessions
3: % for electrode 29( to check if data appears across all sessions
4: % Version 2 - rewL imagesc plots y xis electrodes x axis time- mean power
5: % across sessions animals and for hr power, lr power
6: % Version 3 - Exp plotting script to compare hr lr and difference
7: % Version 4 zscEdit- rewL imagesc plots - zscored for rew regions
8: % Version 5 zscEdit - shaded error bar plots for OFC region LR vs HR across
9: % low medium and high delay ( paper plots grouped)
10: % Version 7: Rebin data- Average across all sessions pooled across all
11: % animals 
12: % Version 9: Paper specific plotting with DD zscored data 
13: clearvars;
14: close all;
15: %% Preprocess store mean across sessions across animals for each delay length
16: rdir= 'E:\DD_PhysProcessed\rewL_processedDataV2_New2\';
17: pltdir = 'E:\DD_PhysProcessed\rewL plots\';
18: if ~exist(pltdir,'dir')
19:     mkdir(pltdir)
20: end
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/dd; awk 'NR>=661&&NR<=690{print NR": "$0}' DD_FTgranger.m; grep -n "wplr_tt" DD_FTgranger.m | head; awk 'NR>=562&&NR<=640{print NR": "$0}' rewLplottingDD_v9_zscEdit.m; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/000952/versions/0.240731.1609/ | python3 -I -c "import json,sys; d=json.load(sys.stdin); print(d['name']); print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
L=[l.strip() for l in open('paper/10.3758-s13415-024-01208-6.txt')]
def mat(start):
    i=next(k for k,l in enumerate(L) if l==start); t=[x for x in L[i+1:] if x]
    n=t[:12]; t=t[12:]; M=[]
    for r in range(12): M.append([float(x) for x in t[r*13+1:r*13+13]]); assert t[r*13]==n[r]
    return n,M
n,P=mat('GLM p -values'); n2,B=mat('GLM beta values')
s=[(n[i],n[j],P[i][j],B[i][j]) for i in range(12) for j in range(i) ]
print(len([x for x in s if x[3]>0]),[x for x in s if (x[2]<=.05)!=(x[3]>0)], any(x[3]<0 for x in s), sum(x[2]==1 for x in s))
print({n[i]:sum(b>0 for b in B[i]) for i in range(12)}); print([x for x in s if x[3]>0])
print([ (n[i],n[j]) for i in range(12) for j in range(12) if P[i][j]!=P[j][i] or B[i][j]!=B[j][i]])
try:
    from scipy import stats as S
    print('t34 2.14',2*S.t.sf(2.14,34),'t from diff',5.19/1.78,2*S.t.sf(5.19/1.78,34))
    for f,a,b in [(5.55,4,20),(1.39,2,10),(.42,2,10),(8.99,1,5),(.85,1,109)]: print(f,a,b,S.f.sf(f,a,b))
except ImportError: print('no scipy')
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The code settles several points the Methods leave open: channel map, baseline z-score, debiased wPLI, and dropping the 2 s delay. Now I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/koloski-2024.yaml <<'EOF'
# Claims for Koloski, Hulyalkar, Barnes, Mishra & Ramanathan (2024), "Cortico-striatal beta
# oscillations as a reward-related signal", doi:10.3758/s13415-024-01208-6, on dandiset 000952.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20; Reader, steps 1 to 4).
#
# Text read. The version of record, full text from PubMed Central (PMC11390840), in
# paper/10.3758-s13415-024-01208-6.txt: Introduction, Materials and methods, Results, the legends
# of Figures 1 to 6, Tables 1 and 2, Discussion. No PDF was supplied, so no figure was seen; panels
# are described from their legends and the Results.
#
# Missing. The supplement (one DOCX: Fig. S1, electrode locations and histology; Table S1, full
# statistics of the behavior; Table S2, full statistics of the power models; Table S3, stimulation
# parameters per rat) is not in the text. The main text prints the tests of every finding claimed
# here, so claims are written. The full model tables, the post-hoc tests at electrodes other than
# lOFC and the stimulation site, current and delay of each rat were not seen.
#
# Code read. The paper links the account github.com/mfrancoeur648. Its one public repository is
# https://github.com/mfrancoeur648/delay-discounting-with-LFP, commit
# 23d24b8d4815e89127f8871bc466223c48b9b0f6 (2024-07-31), MATLAB: event extraction
# (getmarkers_DD2.m), time-frequency decomposition (ERSP_DD2.m), normalization
# (rewLExtraction_DD_v3.m, DDrewL_ExcelExtraction_v2.m, rewLplottingDD_v9_zscEdit.m), connectivity
# and its GLM (DD_FTgranger.m), behavior (DD_behavioral_plotting.m) and export for the
# computational model (outputExcel_DD_trial_by_trial.m). It does not hold the epoching, artifact
# and median-reference step (LFP_ERP_DD2, called but absent), the script that wrote the band-binned
# files, the SPSS models, the computational model (Python) or the stimulation analysis.
#
# Data the paper used, as it reports them.
# Recording experiment (Figures 1 to 5). 12 male Long-Evans rats, about 8 months old at the end of
# recording, 148 behavioral sessions of 60 min, 124 of them with electrophysiology. LFP from a
# 32-wire probe at 1 kHz (0.3 to 999 Hz), 12 of the 32 sites analyzed (Table 1). Sessions by
# large-reward delay, n = 23 at 0.5 s, 26 at 1 s, 17 at 2 s, 28 at 5 s, 33 at 10 s, 21 at 20 s, about
# two per delay and subject. Each session opens with 6 forced-choice trials. The rat then chooses
# nose port 2 (small reward, 10 ul over 1 s, 0.5 s after the response) or nose port 4 (large
# reward, 30 ul over 3 s, after the session's delay); water comes from port 3. Variables needed are
# the LFP, trial start, port entries, reward onset and the session's delay.
# Stimulation experiment (Figure 6). Six other rats (3 males), 30-min sessions, 3 baseline, 3
# stimulation and 3 recovery sessions each; 20 Hz stimulation for 3 s at large-reward outcome; no
# LFP recorded with it. The dandiset's description names only the 12 male rats and their LFP
# recordings, so it does not announce these data.
#
# Methods common to the claims. Sources are the Methods (sections "LFP Time Frequency Analysis",
# "LFP Weighted Phase-Lagged Index (wPLI) Analysis", "Computational Modeling", "Statistical Tests")
# and the code; the criteria cite them as N1 to N9.
# N1 Trials and choice. A trial is a large choice when port 4 is entered first after trial start and
#    a small choice when port 2 is; trials with neither are skipped (getmarkers_DD2.m). The percent
#    of large choices is large / (large + small) (DD_behavioral_plotting.m). Whether the 6
#    forced-choice trials are left out is not stated. Readings are (a) the 6 forced trials
#    excluded, as they are not choices; (b) as in getmarkers_DD2.m, which starts at the 5th trial
#    start. DD_FTgranger.m sorts trials another way (small when port 2 was entered at all), shown as
#    a variant. rewLExtraction_DD_v3.m labels a trial small when port 2 was NOT entered, which is
#    inverted against the paper's definition and against the other scripts; the paper's
#    definition is followed.
# N2 Electrodes. The 12 sites by channel number (1 to 32) in the code (evec) are M2 28, A32D 27,
#    A32V 26, vOFC 25, LFC 31, ALM 32, lOFC 29, Ains 30, VMS 6, NAcC 5, NAcS 1, BLA 20.
# N3 Preprocessing. Epochs locked to reward onset (-3000 to 4000 ms in ERSP_DD2.m); one value per
#    trial by averaging over time and electrodes, trials beyond 4 SD discarded; at each time
#    point the median over the 32 electrodes subtracted (Methods). Whether the 4 SD is taken about
#    the mean over the session's trials is not stated; that is the standard reading.
# N4 Time-frequency. Morlet wavelets as in EEGLAB newtimef, cycles [2 0.7], 2 to 150 Hz, 200 time
#    points, no baseline inside the function (ERSP_DD2.m); analytic amplitude by abs (Methods).
# N5 Normalization. Main reading, by the Methods in their order. From the amplitude, the mean over
#    1000 to 750 ms before the start of the trial is subtracted per electrode and frequency; trials
#    of a session are averaged separately for large and small choices; the averages are z-scored
#    per session. The Methods z-score "over time" without naming the period. The code settles it,
#    using the mean and SD over a pre-reward baseline, -2500 to -1500 ms from reward (-2500 to -2000
#    ms for 2 s sessions). The reported difference of 5.19 also excludes the whole epoch, since the
#    mean z-score of 1 s in a 7 s epoch cannot exceed about 2.45. Variants to show are (i) z-scoring
#    over the whole epoch; (ii) the code's full chain, power in place of amplitude, divided by the
#    mean over time bins 25 to 35 of the reward-locked epoch, 10*log10, zero-centered on the same
#    bins, averaged over trials, then the same baseline z-score.
# N6 Measure. Mean over the band and 0 to 1000 ms after reward onset, one value per session,
#    electrode and choice. Beta is 15 to 30 Hz everywhere in the paper (13 to 30 Hz in the code, a
#    variant). Delta 1 to 4, theta 4 to 8, alpha 8 to 12 Hz. The gamma bands are inconsistent,
#    (a) Results, low gamma 30 to 50 and high gamma 50 to 70 Hz; (b) Methods, gamma 40 to 70 and high
#    gamma 70 to 150 Hz. The code uses 30 to 50 and 70 to 120 Hz (variant). Wavelets start at 2 Hz,
#    so delta is 2 to 4 Hz in effect.
# N7 Power models. Linear mixed models, REML, Satterthwaite degrees of freedom, scaled-identity
#    covariance, pairwise comparisons Bonferroni corrected (Methods). Model 1 (lOFC, 0.5 s sessions),
#    fixed frequency band, trial type and their interaction; random (frequency | subject) and time.
#    Model 2 (beta, 12 electrodes, all delays), fixed delay, trial type, electrode and their
#    interactions; random subject and time. "Time" is read as the session, because the Results give
#    the variance of subject and session. The Methods list only the three-way interaction of model 2,
#    but the Results report delay x trial type, so the full factorial is read. Open is the family of
#    the Bonferroni correction. Readings are (a) the SPSS default, within each band (model 1) or each
#    delay and electrode (model 2), a single large against small comparison; (b) across the 6 bands
#    or the 6 delays. The random part of model 1 is open too. Readings are (a) subject-by-band
#    effects of equal variance plus session; (b) the same plus a subject intercept. The smallest
#    number of trials a session needs is not stated; ERSP_DD2.m runs sessions with more than 10
#    epochs, and that is followed.
# N8 wPLI. Epochs 0 to 1000 ms after reward, N3 applied, per session and choice. The Methods do not
#    name the estimator or spectral method; DD_FTgranger.m uses FieldTrip mtmfft with dpss tapers,
#    2 Hz smoothing, and wpli_debiased, averaged over the beta band, with sessions lacking any of the
#    12 electrodes left out. The code is followed; the plain (not debiased) wPLI is a variant.
# N9 Computational model. SV = R * exp(-k*D) (exponential), R/(1 + k*D) (hyperbolic), R*(1 - k*D)
#    (linear); R = 30 and 10; D = 0, 1, 2, 5, 10, 20 s for the large reward (so the 0.5 s sessions
#    have D = 0) and 0 for the small. Softmax with inverse temperature beta. k and beta per subject by
#    minimum negative log-likelihood of the choices, scipy minimize with the truncated Newton method,
#    20 starting points (Methods). Open are the parameter bounds and starting points (k and beta at
#    or above 0 is a standard choice) and the sessions. Readings for the sessions are (a) those with
#    electrophysiology, as outputExcel_DD_trial_by_trial.m exports them for the model; (b) all 148.
#
# Tolerances. The paper's own uncertainty where it gives one, otherwise 10% of the reported value.
schema_version: 2
paper: doi:10.3758/s13415-024-01208-6
claims:
- id: fig1b-delay-effect
  statement: >-
    The proportion of large-reward choices depends on the delay of the large reward, falling as
    the delay increases from 0.5 to 20 s.
  source: Results, Large Reward Preference Decreased at Longer Temporal Delays, paragraph 2; Figure 1B, top
  quote: >-
    there was a main effect of delay on the proportion of large reward choices (F (5,82) = 18.81,
    p = < 0.001 ) ... Animals' preference shifted from large reward to small reward as the delay to
    reward increased.
  statistics:
  - about: main effect of delay
    test: two-way ANOVA (delay, subject, delay x subject)
    statistic: F(5,82) = 18.81
    p: 0.001
    p_relation: "<"
    n: 148 sessions from 12 rats
  criterion: >-
    Percent of large choices per session (N1), over all behavioral sessions, in a two-way ANOVA with
    delay (6 levels), subject and their interaction (Methods, Statistical Tests). The error degrees
    of freedom (82) fit subject as a fixed factor and one value per session. The type of sums of
    squares is not stated; type III, the SPSS default, is used. Reproduced when the main effect of
    delay has p < 0.05 and the mean percent at 20 s is below that at 0.5 s; partially reproduced
    when only one of the two holds. The readings (a) and (b) of N1 are both run.
- id: fig1b-choice-percentages
  statement: >-
    With equal delays (0.5 s) rats choose the large reward on 86.53% of trials; when it follows a
    20 s delay they choose it on 21.99%.
  source: Results, Large Reward Preference Decreased at Longer Temporal Delays, paragraph 2; Figure 1B, top
  quote: >-
    When delays were the same (0.5 s), animals strongly preferred the large reward (86.53 ± 7.60%).
    When the large reward followed a 20 s delay, rats only selected it on 21.99 ± 20.83% of trials
  expected:
  - quantity: mean percent of large choices, 0.5 s delay
    value: 86.53
    tolerance: 7.6
    unit: "%"
  - quantity: mean percent of large choices, 20 s delay
    value: 21.99
    tolerance: 20.83
    unit: "%"
  criterion: >-
    Percent of large choices per session (N1). The paper does not say what the mean runs over, nor
    whether the printed +/- is an SD or an SEM (the tolerance is that printed spread). Readings of
    the mean are (a) over sessions, as in DD_behavioral_plotting.m; (b) over subjects, each
    subject's sessions averaged first. Reproduced when both values are within tolerance under one
    reading, and the 0.5 s mean is above 50% and the 20 s mean below 50%, the preference the sentence
    states.
- id: fig1b-subject-effect
  statement: Rats differ from one another in their proportion of large-reward choices.
  source: Results, Large Reward Preference Decreased at Longer Temporal Delays, paragraph 2; Figure 1B, bottom
  quote: >-
    There also was a main effect of subject (F (11,82) = 4.60, p ≤ 0.001)
  statistics:
  - about: main effect of subject
    test: two-way ANOVA (delay, subject, delay x subject)
    statistic: F(11,82) = 4.60
    p: 0.001
    p_relation: "<"
    n: 148 sessions from 12 rats
  criterion: >-
    The ANOVA of fig1b-delay-effect. Reproduced when the main effect of subject has p < 0.05
    (Methods, Statistical Tests).
- id: fig1b-no-delay-subject-interaction
  statement: >-
    The effect of delay on large-reward choices does not differ between subjects (no delay by
    subject interaction).
  source: Results, Large Reward Preference Decreased at Longer Temporal Delays, paragraph 2; Figure 1B, bottom
  quote: >-
    Individual differences emerge in the average rate of discounting across delays, but there is no
    delay x subject interaction ( p = 0.897).
  statistics:
  - about: delay x subject interaction
    test: two-way ANOVA (delay, subject, delay x subject)
    p: 0.897
    n: 148 sessions from 12 rats
  criterion: >-
    A claim of absence, judged on the paper's test, the ANOVA of fig1b-delay-effect. Reproduced when
    the interaction has p of 0.05 or more, not reproduced when p < 0.05. Its F and effect size are
    given either way.
- id: fig2a-exemplar-beta-reward
  statement: >-
    In one exemplar session with equal delays, lOFC beta (15 to 30 Hz) activity rises after both
    rewards and is greater after the large one.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 1; Figure 2A
  quote: >-
    The time–frequency plots suggested elevated lOFC activity at beta (15–30 Hz) frequencies during
    reward outcome that was greater following large reward (Fig. 2 A; one exemplar session).
  criterion: >-
    The text does not say which rat or session is shown, so the panel itself cannot be matched. For
    every session with a 0.5 s delay, the reward-locked, normalized lOFC time-frequency map (N1 to
    N5) of large and small choices is made and its beta mean over 0 to 1000 ms taken (N6).
    Reproduced when at least one session shows beta above baseline (above 0) for both choices and
    higher for the large; the number of sessions that do is reported.
- id: fig2b-trial-type-effect
  statement: >-
    With equal delays (0.5 s), normalized lOFC power in the first second of reward is higher overall
    for large than for small rewards.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 2; Figure 2B
  quote: >-
    When delays for each choice were equal (500 ms), there was a main effect of trial type (F
    (1,164.43) = 5.54, p = 0.020)
  statistics:
  - about: main effect of trial type
    test: linear mixed model
    statistic: F(1,164.43) = 5.54
    p: 0.02
  criterion: >-
    Model 1 of N7 on the band powers of N6, 0.5 s sessions. Reproduced when the main effect of trial
    type has p < 0.05 with the large-reward mean higher. Run under both gamma band readings of N6 and
    both random-effect readings of N7.
- id: fig2b-frequency-effect
  statement: >-
    With equal delays, normalized lOFC power during reward differs between frequency bands, and the
    difference between large and small rewards does not depend significantly on band.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 2; Figure 2B
  quote: >-
    a main effect of frequency (F (5,52.82) = 2.90, p = 0.022), and no interaction ( p = 0.274)
  statistics:
  - about: main effect of frequency band
    test: linear mixed model
    statistic: F(5,52.82) = 2.90
    p: 0.022
  - about: frequency band x trial type interaction
    test: linear mixed model
    p: 0.274
  criterion: >-
    Model 1 of N7, as in fig2b-trial-type-effect. Reproduced when the main effect of band has p <
    0.05 and the interaction has p of 0.05 or more; partially reproduced when one of the two holds.
    Run under both gamma band readings of N6 and both random-effect readings of N7.
- id: fig2b-beta-large-greater
  statement: >-
    With equal delays, beta is the only frequency band whose lOFC power differs between large and
    small rewards, by 5.19 +/- 1.78 normalized units in favor of the large reward.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 2; Figure 2B
  quote: >-
    Post-hoc tests (Bonferroni corrected) revealed that only beta frequencies had a significant
    difference between large and small reward trials (t (34) = 2.14, p = 0.006) ... The difference in
    baseline normalized beta power between the trial types was 5.19 ± 1.78.
  statistics:
  - about: large against small reward, beta band
    test: post-hoc pairwise comparison in the linear mixed model
    statistic: t(34) = 2.14
    p: 0.006
    corrected: Bonferroni
  expected:
    quantity: difference in normalized lOFC beta power, large minus small reward, 0.5 s delay
    value: 5.19
    tolerance: 1.78
    unit: z-score against baseline
  criterion: >-
    Pairwise large against small comparisons in each of the six bands of model 1 (N7), Bonferroni
    corrected under readings (a) and (b) of N7. Reproduced when beta has p < 0.05 with the large
    reward higher, no other band has, and the beta difference is within tolerance; partially
    reproduced when the pattern of significance holds and the size does not, or when beta is
    significant and another band is too. The printed statistics do not agree with one another. A t
    of 2.14 with 34 degrees of freedom has a two-sided p near 0.04, while 5.19 / 1.78 = 2.92 has p
    near 0.006, so the p-value fits the difference and its error (read as an SE) and an uncorrected
    single comparison, reading (a). The size depends on the normalization of N5, whose variants are
    shown.
- id: fig2b-gamma-generic-increase
  statement: >-
    The gamma bands increase for reward of either size, without the selective increase for large
    rewards that beta shows.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2B
  quote: >-
    Other frequency bands (gamma) showed a generic increase for reward, but only beta-frequencies
    were selectively elevated for large rewards.
  criterion: >-
    From model 1 (N7), 0.5 s sessions, lOFC. The paper names no test of the increase itself, so it is
    judged on the sign of the mean normalized power (0 is baseline), as Figure 2B plots it.
    Reproduced when the mean of both gamma bands is above 0 for large and for small rewards and
    neither differs between them (pairwise p of 0.05 or more, Bonferroni, as in
    fig2b-beta-large-greater); partially reproduced when this holds for one gamma band. Both gamma
    readings of N6 are run.
  depends_on:
  - fig2b-beta-large-greater
- id: fig2c-delay-by-trial-type
  statement: >-
    Across the 12 electrodes, beta power at reward depends on the delay, and the difference between
    large and small rewards changes with the delay.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2C and 2D
  quote: >-
    We found a main effect of delay (F (5,2544.84) = 22.52, p < 0.001) and an interaction between
    delay x trial type (F (5,2550.09) = 27.60, p < 0.001)
  statistics:
  - about: main effect of delay
    test: linear mixed model
    statistic: F(5,2544.84) = 22.52
    p: 0.001
    p_relation: "<"
  - about: delay x trial type interaction
    test: linear mixed model
    statistic: F(5,2550.09) = 27.60
    p: 0.001
    p_relation: "<"
  criterion: >-
    Model 2 of N7 on beta power (N6) of the 12 electrodes, all delays. Reproduced when the main
    effect of delay and the delay x trial type interaction both have p < 0.05; partially reproduced
    when only the interaction does. The legend of Figure 2C gives the same interaction p (< 0.001)
    for lOFC; the interaction in lOFC alone is reported as well.
- id: fig2c-lofc-large-decays
  statement: >-
    In lOFC, beta power at the large reward falls as its delay increases.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2C
  quote: >-
    First looking at the lOFC electrode to explain this interaction, we found that beta power on
    large reward trials decayed as the temporal delay increased (Fig. 2 C).
  criterion: >-
    Mean lOFC beta power on large-reward trials (N6) at each of the six delays. The paper gives no
    test of the decay by itself, so it is judged on the direction shown in Figure 2C. Reproduced when
    the Spearman correlation between delay and the six means is negative and the mean of the three
    long delays (5, 10, 20 s) is below that of the two short ones (0.5, 1 s), the paper's own
    grouping of delays; partially reproduced when one of the two holds. The correlation is a
    summary fixed here, not a test the paper used; no p-value is judged.
- id: fig2c-lofc-small-stable
  statement: >-
    In lOFC, beta power at the small reward does not change substantially with the delay of the
    large reward, or rises slightly.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2C
  quote: >-
    Beta power on small reward trials does not substantially change (or, if anything, slightly
    increases with increased delays) (Fig. 2 C).
  criterion: >-
    Mean lOFC beta power on small-reward trials (N6) at each delay. The paper reports no test, so
    "does not substantially change" is judged against the change on large-reward trials that the
    sentence contrasts it with. Reproduced when the small-reward mean at long delays (5, 10, 20 s)
    minus that at short delays (0.5, 1 s) is either positive, or a fall of less than half the fall
    on large-reward trials. The factor of one half is not in the paper, and an outcome that turns on
    it rests on an assumption.
  depends_on:
  - fig2c-lofc-large-decays
- id: fig2c-lofc-crossover
  statement: >-
    In lOFC, beta power is greater for the large reward at short delays (0.5 and 1 s), does not
    differ at 2 s, and is greater for the small reward at long delays (5, 10 and 20 s).
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2C
  quote: >-
    at short delays (0.5 s, 1 s) there was greater beta activity for large reward trials (0.5-s
    delay, p < 0.001; 1-s delay, p = 0.014). At a moderate delay (2 s), there was no difference in
    power between trial types ( p = 0.192). With long delays (5 s, 10 s, 20 s), there was greater beta
    power on small reward trials (5-s delay, p = 0.046; 10-s delay p < 0.001; 20-s delay, p < 0.001).
  statistics:
  - about: large above small, 0.5 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
  - about: large above small, 1 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.014
    corrected: Bonferroni
  - about: large against small, 2 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.192
    corrected: Bonferroni
  - about: small above large, 5 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.046
    corrected: Bonferroni
  - about: small above large, 10 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
  - about: small above large, 20 s delay
    test: post-hoc pairwise comparison in the linear mixed model
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
  criterion: >-
    Pairwise large against small comparisons for lOFC at each delay from model 2 (N7), Bonferroni
    corrected under readings (a) and (b) of N7. Reproduced when all six delays match the paper in
    significance (p < 0.05) and direction. Partially reproduced when the difference is positive at
    0.5 and 1 s and negative at 5, 10 and 20 s, with at least one short and one long delay
    significant. Not reproduced otherwise.
- id: fig2d-no-electrode-difference
  statement: >-
    Beta power at reward does not differ between the 12 electrodes, and the dependence on delay and
    reward size does not differ between them either.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2D
  quote: >-
    there was no significant difference in beta power between electrodes ( p = 0.063) (Fig. 2 D) or a
    significant electrode x delay x trial interaction ( p = 1.00) (Table S2 ).
  statistics:
  - about: main effect of electrode
    test: linear mixed model
    p: 0.063
  - about: electrode x delay x trial type interaction
    test: linear mixed model
    p: 1.0
  criterion: >-
    A claim of absence, judged on model 2 (N7). Reproduced when the main effect of electrode and the
    three-way interaction both have p of 0.05 or more; partially reproduced when one of them does.
    Both F values are given either way.
- id: fig2d-all-electrodes-crossover
  statement: >-
    At all 12 electrodes, beta power is greater for the large reward at short delays and greater for
    the small reward at long delays.
  source: Results, Activity at Beta-Frequencies Reflects Reward Magnitude and Delay, paragraph 3; Figure 2D
  quote: >-
    On all electrodes, beta power at short delays was greater for large reward, and beta power at
    long delays was greater for small reward.
  criterion: >-
    Per electrode, the mean over sessions of large minus small beta power (N6), the contrast Figure
    2D shows. Short delays are 0.5 and 1 s and long delays 5, 10 and 20 s, as the same paragraph
    groups them. Readings are (a) the sign of the contrast at each of these five delays; (b) the sign
    of its mean over the short and over the long delays. Reproduced when, under one reading, all 12
    electrodes are positive at short and negative at long delays; partially reproduced when at least
    9 are.
- id: fig3a-wpli-positive-short-delay
  statement: >-
    During the first second of large rewards, beta wPLI is significantly positive between multiple
    electrode pairs, including prefrontal, orbitofrontal and ventral striatal sites, and is strongest
    at the shortest delay (0.5 s) and weaker at the longest (20 s).
  source: Figure 3A legend; Results, Network-Connectivity Linked with High-Value Choice
  quote: >-
    is significantly positive between multiple electrode locations at beta frequencies during large
    reward choice including regions of prefrontal cortex, orbitofrontal cortex, and ventral striatum.
    Connectivity between these regions is the most robust (yellow) when the large reward temporal
    delay is short (0.5 s) and diminishes as the temporal delay increases (20 s).
  criterion: >-
    Beta wPLI per session on large-reward trials (N8). Per delay and pair, a one-sample t-test across
    sessions against 0, FDR corrected over the matrix at 0.05 (DD_FTgranger.m, wplr_tt; the paper
    names no test for this panel). A test against 0 needs the debiased estimator, as the plain wPLI
    cannot be negative. Reproduced when at 0.5 s more than one pair is significantly positive, with
    prefrontal (A32D, A32V), orbitofrontal (vOFC, lOFC) and ventral striatal (VMS, NAcS, NAcC) sites
    each in at least one such pair, and the mean wPLI over the 66 pairs is higher at 0.5 s than at 20
    s. Partially reproduced when one of the two holds.
- id: fig3b-wpli-choice-positive
  statement: >-
    Across sessions, stronger beta wPLI during large rewards goes with a higher percentage of
    large-reward choices for several pairs that include lOFC, prefrontal cortex and ventral
    striatum/nucleus accumbens, and for no pair is the relationship significantly negative.
  source: Results, Network-Connectivity Linked with High-Value Choice; Figure 3B; Table 2
  quote: >-
    We found a significant positive relationship ( p ≤ 0.05) between wPLI strength and selection of
    the large reward for several brain regions that includes lOFC, prefrontal cortex, ventral
    striatum/nucleus accumbens ... We did not observe any significant negative relationships
  statistics:
  - about: wPLI against percent of large choices, per electrode pair
    test: generalized linear model
    p: 0.05
    p_relation: "<"
    corrected: FDR
  criterion: >-
    Per electrode pair, a linear model (normal, as glmfit defaults in DD_FTgranger.m) across sessions
    between large-reward beta wPLI (N8) and the session's fraction of large choices (N1), then FDR
    correction across the 12 x 12 matrix at 0.05 (Results). The text makes wPLI the dependent
    variable, the code makes it the predictor; with one predictor both give the same p and sign.
    Open are (1) the sessions, with readings (a) all delays but 2 s, as DD_FTgranger.m does and as
    "5 different delays" in the Results suggests, and (b) all six delays; (2) delay as a covariate,
    which the text does not mention and the code fits only as an alternative, so the model without
    it is the main one and the model with it a variant. The FDR function is not in the repository;
    Benjamini-Hochberg is the standard choice. Reproduced when several (at least three) pairs are
    significantly positive, lOFC, a prefrontal site (A32D or A32V) and a ventral striatal site (VMS,
    NAcS or NAcC) each belong to at least one, and no pair is significantly negative. Partially
    reproduced when significant pairs exist and all are positive but a named region has none.
- id: table2-significant-pairs
  statement: >-
    Of the 66 pairs of the 12 electrodes, 25 have a significant relationship between beta wPLI and
    large-reward choice.
  source: Table 2; Figure 3B, right
  inferred: >-
    No sentence gives the count. It was counted from Table 2 as the pairs with a nonzero beta value,
    all of which have p of 0.05 or less. M2 with NAcS is printed with p = 0.050 and beta 0.000 and is
    not counted.
  expected:
    quantity: electrode pairs with a significant relationship, of 66
    value: 25
    tolerance: 2.5
    unit: pairs
  criterion: >-
    The analysis of fig3b-wpli-choice-positive, counting pairs with FDR-corrected p of 0.05 or less.
    The status of the printed p-values is open. The Results speak of FDR correction, while the
    Figure 3B legend says a "nonthresholded" p is shown there. Readings are (a) corrected p, (b)
    uncorrected p. Reproduced when the count is within tolerance under one reading. The rank
    correlation of the 66 slopes with those of Table 2 cannot be taken as the table zeroes the
    nonsignificant ones; the 25 printed slopes are shown beside those computed with choice as the
    dependent variable, the code's direction.
  depends_on:
  - fig3b-wpli-choice-positive
- id: fig3b-network-hubs
  statement: >-
    Nucleus accumbens, lOFC and amygdala are the hubs of the network, with the most significant
    relationships between beta wPLI and large-reward choice.
  source: Results, Network-Connectivity Linked with High-Value Choice; Figure 3B, right; Table 2
  quote: >-
    Nucleus accumbens, lOFC, and amygdala are at the center of the network, with the most numerous
    significant correlations with other electrodes.
  criterion: >-
    For each of the 12 electrodes, the number of its pairs that are significant in
    fig3b-wpli-choice-positive. In Table 2 these are NAcS 9, BLA 8, NAcC 6, lOFC 5, LFC 5, A32D 4, ALM
    3, Ains 3, VMS 3, A32V 2, M2 1 and vOFC 1 (counted as in table2-significant-pairs). Reproduced
    when no other electrode has more significant pairs than the lowest of NAcS, NAcC, lOFC and BLA, a
    tie being allowed as LFC ties with lOFC in Table 2. Partially reproduced when the electrode with
    the most pairs is one of the four but the rest does not hold. If no pair is significant, not
    reproduced.
  depends_on:
  - fig3b-wpli-choice-positive
- id: exponential-model-best
  statement: >-
    Among linear, hyperbolic and exponential discounting models fit to the choices, the exponential
    has the lowest AIC (2387.06, against 2452.39 hyperbolic and 2868.35 linear).
  source: Results, Computational Model Estimates Subjective Value on the Temporal Delay Task, paragraph 1
  quote: >-
    We found that the model using an exponential discount function was associated with the lowest AIC
    value (Exponential = 2387.06; Hyperbolic = 2452.39; Linear = 2868.35).
  expected:
  - quantity: AIC, exponential model
    value: 2387.06
    tolerance: 238.7
  - quantity: AIC, hyperbolic model
    value: 2452.39
    tolerance: 245.2
  - quantity: AIC, linear model
    value: 2868.35
    tolerance: 286.8
  criterion: >-
    The three models of N9, compared by corrected AIC (Methods). How the AIC is combined over the 12
    subjects is not stated. Readings are (a) the sum over subjects; (b) the mean over subjects. Both
    are run under both session readings of N9. The order of the models is the finding. Reproduced
    when the order is exponential, hyperbolic, linear from lowest to highest and the three values are
    within tolerance under one reading; partially reproduced when the exponential is lowest but the
    order of the others or the values do not match; not reproduced when the exponential is not
    lowest.
- id: fig4a-parameter-recovery
  statement: >-
    Parameters of the exponential model are recoverable from simulated choices (R2 = 0.994 for the
    discount rate and 0.755 for the inverse temperature).
  source: Results, Computational Model Estimates Subjective Value on the Temporal Delay Task, paragraph 2; Figure 4A
  quote: >-
    A positive correlation between the simulated and recovered values was evident for the discount
    rate (R 2 = 0.994, β = 0.969) and the beta parameter (R 2 = 0.755, β = 0.717)
  expected:
  - quantity: R2, simulated against recovered discount rate
    value: 0.994
    tolerance: 0.0994
  - quantity: slope, simulated against recovered discount rate
    value: 0.969
    tolerance: 0.0969
  - quantity: R2, simulated against recovered inverse temperature
    value: 0.755
    tolerance: 0.0755
  - quantity: slope, simulated against recovered inverse temperature
    value: 0.717
    tolerance: 0.0717
  criterion: >-
    Performance simulated 50 times with known parameter values, the exponential model refitted (N9)
    and recovered values regressed on the simulated ones (Results). Not stated are the parameter
    values used and the number of trials per simulated session. Readings for the values are (a) the
    subjects' fitted values; (b) values drawn over the range of the fitted ones. Trials and delays
    per simulated subject follow the subjects' own sessions, a choice of this file. Reproduced when
    all four values are within tolerance under one reading; partially reproduced when both
    correlations are positive with the discount rate recovered better than the inverse temperature.
  depends_on:
  - exponential-model-best
- id: fig4b-posterior-predictive
  statement: >-
    Choices simulated from the fitted exponential model do not differ from the rats' own in the
    proportion of large-reward choices.
  source: Results, Computational Model Estimates Subjective Value on the Temporal Delay Task, paragraph 2; Figure 4B
  quote: >-
    the proportion of large reward choices for the simulated data was comparable to that of the
    actual rodent data (two-way ANOVA main effect of group (F (1,109) = 0.85, p = 0.358; Fig. 4 B)
  statistics:
  - about: simulated against actual data, main effect of group
    test: two-way ANOVA
    statistic: F(1,109) = 0.85
    p: 0.358
  criterion: >-
    A claim of absence, judged on the paper's test, a two-way ANOVA of the proportion of large
    choices with group (simulated, actual) and, read from Figure 4B, delay. Each subject's choices are
    simulated with its fitted k and beta (N9). The observation is not stated; the 109 error degrees of
    freedom fit one value per subject and delay and not one per session. Reproduced when the main
    effect of group has p of 0.05 or more, not reproduced when p < 0.05. The mean difference is given
    either way.
  depends_on:
  - exponential-model-best
- id: fig4c-subjective-value-crossover
  statement: >-
    The modeled subjective value of the large reward falls with its delay, above that of the small
    reward when the delay is under 5 s and below it when the delay exceeds 5 s.
  source: Results, Computational Model Estimates Subjective Value on the Temporal Delay Task, paragraph 3; Figure 4C
  quote: >-
    When the delay was < 5 s, the large reward had a greater subjective value than the small reward;
    however, when the delay exceeded 5 s, the subjective value for the large reward was smaller than
    the small reward.
  criterion: >-
    Subjective value of the large reward per subject and delay from the exponential model (N9),
    averaged over subjects as Figure 4C is read to show; the small reward stays at 10. Reproduced
    when the mean is above 10 at 0.5, 1 and 2 s and below 10 at 10 and 20 s. The value at 5 s, which
    the sentence leaves out, is reported. Partially reproduced when the mean crosses 10 between other
    delays of the task.
  depends_on:
  - exponential-model-best
- id: fig4d-discount-rate-simulation
  statement: >-
    In simulations with the inverse temperature fixed at 0.1, a larger discount rate makes the
    subjective value of the large reward fall faster with delay.
  source: Results, Computational Model Estimates Subjective Value on the Temporal Delay Task, paragraph 4; Figure 4D
  quote: >-
    As expected, when the discount rate is larger, the subjective value of the large reward decays
    more rapidly as the delay increases (Fig. 4 D).
  criterion: >-
    A property of the model equation, which needs no recorded data. Subjective value is computed from
    SV = 30 * exp(-k*D) at the task's delays for a range of k. The rates simulated are not given in the
    text; the range of the subjects' fitted k is used, which cannot change the outcome. Reproduced
    when at every delay above 0 the value is lower for a larger k.
- id: fig5a-beta-tracks-value
  statement: >-
    On small-reward choices neither lOFC beta power nor subjective value changes with the delay of
    the large reward, while on large-reward choices both decay with delay at a similar rate.
  source: >-
    Results, Beta Power is Related to Subjective Value as Defined by the Computational Model,
    paragraph 1; Figure 5A
  quote: >-
    Upon observation alone, neither beta power nor subjective value was modulated by temporal delay on
    small reward choice, but on large reward choice beta power decayed at a similar rate as subjective
    value (Fig. 5 A).
  criterion: >-
    The paper offers this as an observation of the plotted means, with no test. Mean lOFC beta power
    (N6) and mean subjective value (N9) at the six delays. For large rewards, reproduced when the two
    sets of six means correlate positively (Pearson r above 0) and both are lower at 20 s than at 0.5
    s, and the small-reward beta criterion of fig2c-lofc-small-stable holds; partially reproduced when
    only the large-reward part holds. The small reward's subjective value is constant by construction.
    "Similar rate" has no measure in the paper; the two curves scaled to their 0.5 s value are shown.
  depends_on:
  - fig2c-lofc-small-stable
  - exponential-model-best
- id: fig5b-lofc-beta-subjective-value
  statement: >-
    lOFC beta power at the large reward increases with the reward's subjective value (slope 0.11 +/-
    0.024).
  source: >-
    Results, Beta Power is Related to Subjective Value as Defined by the Computational Model,
    paragraph 2; Figure 5B
  quote: >-
    A significant relationship between lOFC beta power and value was evident (β = 0.11 ± 0.024, p <
    0.001) indicating that as lOFC beta power increased, so did the subjective value.
  statistics:
  - about: fixed effect of subjective value on lOFC beta power
    test: linear mixed-effects model
    statistic: β = 0.11 ± 0.024
    p: 0.001
    p_relation: "<"
  expected:
    quantity: slope of lOFC beta power on subjective value of the large reward
    value: 0.11
    tolerance: 0.024
    unit: normalized power per unit of subjective value
  criterion: >-
    Linear mixed-effects model with large-reward lOFC beta power (N6) as the dependent variable, the
    subjective value of the large reward (N9, from the subject's k and the session's delay) as the
    independent variable and subject as a random factor (Results). Subject is a random intercept, as
    the Figure 5B legend says the intercepts differ. The observation is not stated. Readings are (a)
    one value per session, as in the power models; (b) one per subject and delay. Reproduced when the
    slope is positive with p < 0.05 and within tolerance under one reading; partially reproduced when
    it is positive and significant but outside tolerance. The slope is in the units of N5, whose
    variants are shown.
  depends_on:
  - exponential-model-best
- id: fig5b-every-subject-positive
  statement: >-
    Every rat has a positive relationship between model-fitted lOFC beta power and the subjective value
    of the large reward, with an intercept that differs between rats.
  source: Figure 5B legend, left panel
  quote: >-
    Each subject has a positive relationship between fitted LOFC beta power and subjective value of
    the large reward, but the intercept for each subject differed (left panel).
  criterion: >-
    Fitted values of the model of fig5b-lofc-beta-subjective-value. Whether the slope may vary by
    subject is open. Readings are (a) a random intercept only, as the text describes ("subject as a
    random factor"), where all subjects share one slope and the claim reduces to its sign; (b) a random
    slope as well, as "the slope ... separately for each subject" in paragraph 2 allows. Reproduced
    when all subjects' fitted slopes are positive and the fitted intercepts are not all equal. The
    least-squares slope of each rat's own observations is shown, as reading (a) cannot test the rats
    separately.
  depends_on:
  - fig5b-lofc-beta-subjective-value
- id: fig5c-all-electrodes-but-alm
  statement: >-
    The relationship between large-reward beta power and subjective value is significant at every one
    of the 12 electrodes except ALM.
  source: >-
    Results, Beta Power is Related to Subjective Value as Defined by the Computational Model,
    paragraph 2; Figure 5C
  quote: >-
    The estimated marginal mean from the linear mixed model for each electrode is plotted in rank order
    (Fig. 5 C). All electrodes were significant except ALM.
  statistics:
  - about: each electrode except ALM
    test: linear mixed-effects model
    p: 0.05
    p_relation: "<"
  criterion: >-
    The model of fig5b-lofc-beta-subjective-value fitted for each of the 12 electrodes. What was tested
    is open. Readings are (a) the fixed effect of subjective value at each electrode, which the
    paragraph is about; (b) the estimated marginal mean of beta power at each electrode against 0,
    which the figure plots. No correction over electrodes is stated, so none is applied (Bonferroni
    over 12 is a variant). Reproduced when, under one reading, 11 electrodes have p < 0.05 with a
    positive estimate and ALM has p of 0.05 or more; partially reproduced when at least 9 of the 11 are
    significant.
  depends_on:
  - exponential-model-best
- id: subjective-value-model-beats-delay
  statement: >-
    Large-reward subjective value, delay length, and both together all predict lOFC beta power, and the
    model with subjective value alone is the best, with the lowest AIC and BIC (391.3 and 400.19).
  source: >-
    Results, Beta Power is Related to Subjective Value as Defined by the Computational Model,
    paragraph 3
  quote: >-
    All models had significant effects on lOFC beta power, but our first model using large reward
    subjective value as the independent factor accounted for more variance in lOFC beta power (93.69%)
    and had the lowest AIC and BIC scores (391.3, 400.19)
  expected:
  - quantity: AIC, subjective value model
    value: 391.3
    tolerance: 39.13
  - quantity: BIC, subjective value model
    value: 400.19
    tolerance: 40.02
  - quantity: variance accounted for, subjective value model
    value: 93.69
    tolerance: 9.37
    unit: "%"
  criterion: >-
    Three linear mixed-effects models of large-reward lOFC beta power with subject as a random factor
    and as fixed effects (1) subjective value, (2) delay length, (3) both (Results), on the same
    observations, under both readings of fig5b-lofc-beta-subjective-value. Two details are open. The
    likelihood is one; readings are (a) REML, as the Methods state for the paper's mixed models, (b)
    maximum likelihood, needed for AIC to compare models with different fixed effects. The measure of
    variance accounted for is not named; readings are the marginal and the conditional R2. Reproduced
    when model 1 has the lowest AIC and BIC, each model has a fixed effect with p < 0.05, and the
    three values are within tolerance under one reading; partially reproduced when model 1 has the
    lowest AIC and BIC but the rest does not hold.
  depends_on:
  - fig5b-lofc-beta-subjective-value
- id: fig6a-stimulation-increases-large-choice
  statement: >-
    Beta-frequency (20 Hz) stimulation during large-reward outcome raises the percent of large-reward
    choices compared with baseline, from a mean of 29.25% to 42.43%.
  source: Results, Beta frequency stimulation modulates temporal discounting choice, paragraph 2; Figure 6A
  quote: >-
    Beta frequency stimulation increased the proportion of high-value choices within a session compared
    with baseline (F (1,5) = 8.99, p = 0.030). On average stimulation increased high-value responding
    (from a mean of 29.25% to 42.43%).
  statistics:
  - about: stimulation against baseline
    test: within-subject comparison in the two-way repeated measures ANOVA
    statistic: F(1,5) = 8.99
    p: 0.03
    n: 6 rats
  expected:
  - quantity: mean percent of large choices, baseline
    value: 29.25
    tolerance: 2.93
    unit: "%"
  - quantity: mean percent of large choices, stimulation
    value: 42.43
    tolerance: 4.24
    unit: "%"
  criterion: >-
    Six rats, 3 baseline, 3 stimulation and 3 recovery sessions each. Percent of large choices per
    session in a repeated-measures ANOVA with condition and session as within-subject factors
    (Methods, Statistical Tests); the F(1,5) is read as the contrast of stimulation with baseline,
    each rat's three sessions averaged. Reproduced when the contrast has p < 0.05 with stimulation
    higher and both means are within tolerance; partially reproduced when the contrast holds and a
    mean does not match. The paper calls the experiment preliminary.
- id: fig6b-stimulation-day-interaction
  statement: >-
    The effect of stimulation on large-reward choices depends on the day, being largest on the second
    stimulation day, which exceeds day 2 of baseline by 20.59 and day 2 of recovery by 23.55
    percentage points.
  source: Results, Beta frequency stimulation modulates temporal discounting choice, paragraph 2; Figure 6B
  quote: >-
    there was a significant condition x day interaction (F (4,20) = 5.55, p = 0.029) for the percent
    of high-value choices ... the interaction between condition x day was driven by significant
    differences between day 2 baseline versus stimulation ( p = 0.017, mean difference = 20.59) and
    day 2 stimulation versus recovery ( p = 0.021, mean difference = 23.55)
  statistics:
  - about: condition x day interaction
    test: two-way repeated measures ANOVA
    statistic: F(4,20) = 5.55
    p: 0.029
    n: 6 rats
  - about: day 2, stimulation against baseline
    test: paired samples t-test
    p: 0.017
    corrected: Bonferroni
    n: 6 rats
  - about: day 2, stimulation against recovery
    test: paired samples t-test
    p: 0.021
    corrected: Bonferroni
    n: 6 rats
  expected:
  - quantity: day 2, stimulation minus baseline, percent of large choices
    value: 20.59
    tolerance: 2.06
    unit: percentage points
  - quantity: day 2, stimulation minus recovery, percent of large choices
    value: 23.55
    tolerance: 2.36
    unit: percentage points
  criterion: >-
    The ANOVA of fig6a-stimulation-increases-large-choice, followed by paired t-tests with Bonferroni
    correction (Methods, Statistical Tests). F(4,20) = 5.55 has p near 0.004 without a sphericity
    correction, so the printed 0.029 is read as corrected; the correction is not named. Readings are
    (a) Greenhouse-Geisser, (b) Huynh-Feldt. The Bonferroni family is read as the three condition
    pairs within a day. Reproduced when the interaction and both day 2 comparisons have p < 0.05 and
    both differences are within tolerance; partially reproduced when the interaction is significant
    and stimulation is higher in both day 2 comparisons.
- id: fig6a-stimulation-no-trial-number-effect
  statement: Stimulation does not change the number of trials, which also does not differ between days.
  source: Results, Beta frequency stimulation modulates temporal discounting choice, paragraph 2; Figure 6A
  quote: >-
    The number of trials was not significantly different across conditions (F (2,10) = 1.39, p = 0.293)
    or days (F (2,10) = 0.42, p = 0.645) (Fig. 6 ).
  statistics:
  - about: number of trials, main effect of condition
    test: two-way repeated measures ANOVA
    statistic: F(2,10) = 1.39
    p: 0.293
    n: 6 rats
  - about: number of trials, main effect of day
    test: two-way repeated measures ANOVA
    statistic: F(2,10) = 0.42
    p: 0.645
    n: 6 rats
  criterion: >-
    A claim of absence, judged on the paper's test, the two-way repeated-measures ANOVA of the number
    of trials per session on condition and session. Reproduced when both main effects have p of 0.05 or
    more, not reproduced when that of condition has p < 0.05, partially reproduced when only that of
    day has. The means per condition are given either way.
EOF
python tools/claims_check.py claims/koloski-2024.yaml paper/10.3758-s13415-024-01208-6.txt; grep -nE "—|\brather\b" claims/koloski-2024.yaml; git status --short
python - <<'E'
import yaml;c=yaml.safe_load(open('claims/koloski-2024.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -niE "koloski|Hulyalkar|Barnes|Mishra" paper/*.txt papers/authors.yaml | cut -c1-200 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/koloski-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''# Claims for Koloski, Hulyalkar, Barnes, Mishra & Ramanathan (2024), "Cortico-striatal beta
# oscillations as a reward-related signal", doi:10.3758/s13415-024-01208-6, on dandiset 000952.
''','''# Claims for Koloski et al. (2024), "Cortico-striatal beta oscillations as a reward-related
# signal", doi:10.3758/s13415-024-01208-6, on dandiset 000952.
''')
r('''also excludes the whole epoch, since the
#    mean z-score of 1 s in a 7 s epoch cannot exceed about 2.45. Variants''','''also excludes the whole epoch, since the
#    mean z-score of 1 s in a 7 s epoch lies within about +/- 2.45, and two such means differ by at
#    most 4.9. Variants''')
r('''have p < 0.05 with a
    positive estimate and ALM has p of 0.05 or more; partially reproduced when at least 9 of the 11 are
    significant.''','''have p < 0.05 and ALM has p
    of 0.05 or more; partially reproduced when at least 9 of the 11 are significant. The direction at
    each electrode, which the text does not state, is reported.''')
r('''# Tolerances. The paper's own''','''# Judging rules. Tests, windows and measures come from the sources cited. The paper sets no rule for
# a partial reproduction, nor for descriptive words such as "several" or "decayed"; the counts and
# directions used for those are fixed in this file and are not the paper's.
#
# Tolerances. The paper's own''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/koloski-2024.yaml paper/10.3758-s13415-024-01208-6.txt; ls -la scripts .bashrc | head -4; git ls-files scripts | head -2
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/koloski-2024.yaml` with 32 claims. The quote and schema checker reports 0 problems, and I have not committed anything. **The paper's supplement was not supplied.** I went ahead without it; the first section says why, so you can overrule that.

## Text read
- **Paper:** the version of record (PMC11390840), including the Methods, legends and Tables 1 and 2. There was no PDF, so I saw no figures.
- **Missing supplement:** one DOCX with Fig. S1 (electrode sites), Tables S1 and S2 (full statistics) and Table S3 (stimulation settings per rat). The main text gives the numbers behind every finding claimed, and earlier files such as `bressan-2026` proceeded the same way.
- **Code:** `https://github.com/mfrancoeur648/delay-discounting-with-LFP`, commit `23d24b8d`. It lacks the epoching and artifact step, the SPSS models, the computational model and the stimulation analysis.

## Counts

| Quotes | Inferred | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 31 | 1 (pair count from Table 2) | 16 | 9 | 32 |

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Forced-choice trials | all 6 excluded, or the code's rule (starts at the 5th trial) |
| Mean choice percentages | over sessions, or over subjects |
| Gamma bands | Results and Methods give different limits |
| Bonferroni family | within each band or delay, or across them |
| Random effects, power model 1 | with or without a subject intercept |
| Connectivity regression | without the 2 s delay (code), or all six delays |
| Table 2 p-values | corrected, or uncorrected |
| Discounting model | sessions used; AIC summed or averaged over subjects |
| Parameter recovery | fitted values, or values drawn over their range |
| Beta against subjective value | per session, or per subject and delay; random slope or not |
| Fig. 5C significance | the slope, or the marginal mean |
| Subjective value against delay models | REML or maximum likelihood; which R² |
| Stimulation interaction | which sphericity correction |

- **Settled from the code:** the z-score period, the wPLI estimator and the channel numbers.
- **Set by me:** thresholds for partial reproduction and for words like "several". The header says so.

## Points for the checker
- **Beta comparison (Fig. 2B):** the printed t(34) = 2.14 does not fit p = 0.006, but the difference of 5.19 ± 1.78 does.
- **Code label:** `rewLExtraction_DD_v3.m` appears to swap the small and large trial labels. The claims follow the paper's definition.
- **Stimulation data:** the dandiset description doesn't mention the stimulation rats, so the three Figure 6 claims may not be testable there.

## End of run

25 turns, 4 minutes, $2.35 at API prices, result: success.
