# cavanagh-2019 · claims · run 52579571193

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; cat docs/protocol.md; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; wc docs/protocol.md; ls claims | grep -i -E 'fouke|cavanagh'; cat tools/claims_check.py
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-cpsy_a_00024.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent**

The full text has its Methods and cites no supplement. Next I'll look for the paper's linked code and the archive's description.

**Agent calls Bash**

```bash
cat papers/datasets/cavanagh-2019.yaml; grep -rn -i "ds003474" --include=* -l . 2>/dev/null | head; grep -n -A6 'cavanagh-2019' papers/keys.yaml; grep -n -i -A12 openneuro docs/archives.md | head -60
for u in http://www.predictsite.com http://predict.cs.unm.edu/downloads.php; do echo "== $u"; curl -sSL -m 40 "$u" | head -c 3000; done
```

**Agent calls Bash**

```bash
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003474\"){latestSnapshot{tag readme description{Name DatasetDOI}}}}"}' | head -c 6000
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1162/cpsy_a_00024
title: 'Multiple Dissociations Between Comorbid Depression and Anxiety on Reward and Punishment Processing:
  Evidence From Computationally Informed EEG'
datasets:
- archive: openneuro
  id: ds003474
  relation: primary
./.git/index
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds003474.yaml
./papers/datasets/cavanagh-2019.yaml
./transcripts/match/openneuro-ds003474/paper-match-report.md
./transcripts/match/openneuro-ds003474/paper-match.md
480:  10.1162/cpsy_a_00024: cavanagh-2019
481-  10.1162/imag.a.1066: bellvila-2026
482-  10.1162/imag.a.962: moffat-2025
483-  10.1162/neco_a_01672: buccino-2024
[... 151 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sSL -m 60 http://predict.cs.unm.edu/downloads.php -o $TMPDIR/p.html; grep -n -i -B12 -A25 'd006' $TMPDIR/p.html | cut -c1-600; grep -n 'href' $TMPDIR/p.html | cut -c1-250 | head -40; for u in https://www.predictsite.com http://predict.cs.unm.edu/; do curl -sSL -m 30 -o /dev/null -w "$u %{http_code} %{url_effective}\n" $u; done
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003474.yaml; cat transcripts/match/openneuro-ds003474/paper-match-report.md | head -60
```

Result: the fetched text is not kept.

```
# Whether each paper OpenNeuro:ds003474 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003474
date: '2026-12-29'
papers:
- doi: 10.1162/cpsy_a_00024
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The dataset's README says its code re-creates this paper, and the task, the lab, the depression inventory
    groups and the count agree (75 controls and 46 high-symptom participants make 121, the 122 subjects less the one
    the README says is not used). The paper names PRED+CT accession d006 as its data, not OpenNeuro, and the OpenNeuro
    dataset appears to be the same data deposited later by the paper's first author.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sSIL -m 40 https://bit.ly/2F11Zwv | grep -i -E '^(HTTP|location|content-(type|length|disp)|accept-ranges)'; curl -sSL -m 40 https://bit.ly/2F11Zwv | head -c 1500 | strings | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; UA="Mozilla/5.0"; curl -sSL -m 60 -A "$UA" -c jar -b jar https://bit.ly/2F11Zwv -o folder.html -w '%{http_code} %{url_effective}\n'; wc -c folder.html
grep -o '"FileLeafRef": *"[^"]*"' folder.html | grep -i -E '\.(m|r|py|txt|docx?|pdf)"|script|code' ; grep -o '"FileLeafRef"' folder.html | wc -l; grep -o '<title>[^<]*' folder.html
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -o -E '[^"/\\]{1,80}\.m"' folder.html | sort -u | head -40; grep -o -E '"(FSObjType|File_x0020_Type|\.fileType)"[^,]*' folder.html | sort | uniq -c; grep -o -E '.{60}FileLeafRef.{0,80}' folder.html | head -5 | cut -c1-250; grep -o -i 'sign in[^<]\{0,60\}' folder.html | head -3
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"; F="/personal/jcavanagh_unm_edu/Documents/Depression%20PS%20Task"
for k in Files Folders; do curl -sS -m 60 -A "Mozilla/5.0" -b jar -H 'Accept: application/json;odata=nometadata' "$B/_api/web/GetFolderByServerRelativeUrl('$F')/$k?\$select=Name,Length,ItemCount" -o $k.json -w '%{http_code}\n'; done
python3 -I - Files.json Folders.json <<'E'
import json,sys,collections,os
for f in sys.argv[1:]:
    s=open(f).read()
    try: v=json.loads(s)["value"]
    except Exception: print(f,s[:300]); continue
    print(f,len(v),collections.Counter(os.path.splitext(x["Name"])[1] for x in v))
    for x in v:
        e=os.path.splitext(x["Name"])[1].lower()
        if f.startswith("Fold") or e in(".m",".txt",".r",".doc",".docx",".rtf"): print(x)
E
```

```
200
200
Files.json 1 Counter({'.m': 1})
{'Length': '8785', 'Name': 'Example_Motifs.m'}
Folders.json 2 Counter({'': 2})
{'ItemCount': 120, 'Name': 'Data'}
{'ItemCount': 20, 'Name': 'Scripts from Manuscript'}
Shell cwd was reset to
```

**Agent**

The scripts have a folder of their own, apart from the data. I'll list that folder and leave `Data` closed.

**Agent calls Bash**

```bash
cd $TMPDIR; B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"; F="/personal/jcavanagh_unm_edu/Documents/Depression%20PS%20Task/Scripts%20from%20Manuscript"
for k in Files Folders; do curl -sS -m 60 -A "Mozilla/5.0" -b jar -H 'Accept: application/json;odata=nometadata' "$B/_api/web/GetFolderByServerRelativeUrl('$F')/$k?\$select=Name,Length,ItemCount,TimeLastModified" | python3 -I -c 'import json,sys
for x in json.load(sys.stdin)["value"]: print(x)'; done
```

```
{'Length': '5536', 'Name': 'STEP3b_MEGA_PWR_CORR.m', 'TimeLastModified': '2018-03-20T21:21:12Z'}
{'Length': '628', 'Name': 'Run_Thresh.m', 'TimeLastModified': '2018-03-20T21:21:10Z'}
{'Length': '3333', 'Name': 'mengz_JFC.m', 'TimeLastModified': '2018-03-20T21:21:10Z'}
{'Length': '5287', 'Name': 'STEP1_PREPROC.m', 'TimeLastModified': '2018-03-20T21:21:11Z'}
{'Length': '660', 'Name': 'min_z_JFC.m', 'TimeLastModified': '2018-03-20T21:21:11Z'}
{'Length': '27597', 'Name': 'STEP3_FIGURES.m', 'TimeLastModified': '2018-09-06T17:40:45Z'}
{'Length': '11013', 'Name': 'Bad_ICAs.xlsx', 'TimeLastModified': '2018-03-20T21:14:09Z'}
{'Length': '4429', 'Name': 'NScan_Chanlocs_60.mat', 'TimeLastModified': '2018-03-20T21:21:12Z'}
{'Length': '3217', 'Name': 'mengz.m', 'TimeLastModified': '2018-03-20T21:21:09Z'}
{'Length': '654', 'Name': 'CONVERT_CNT_TO_MAT.m', 'TimeLastModified': '2018-03-20T21:21:08Z'}
{'Length': '3294', 'Name': 'laplacian_perrinX.m', 'TimeLastModified': '2018-03-20T21:21:09Z'}
{'Length': '1981', 'Name': 'Run_Thresh_2D.m', 'TimeLastModified': '2018-03-20T21:21:10Z'}
{'Length': '6885', 'Name': 'STEP2_PROCESS.m', 'TimeLastModified': '2018-03-20T21:21:11Z'}
{'Length': '41844', 'Name': 'Data_4_Import.xlsx', 'TimeLastModified': '2018-03-20T21:14:10Z'}
{'Length': '11315', 'Name': 'APPLE_Dep.m', 'TimeLastModified': '2018-03-20T21:21:08Z'}
{'ItemCount': 285, 'Name': 'pngs', 'TimeLastModified': '2018-03-20T21:15:55Z'}
{'ItemCount': 2, 'Name': 'Quex', 'TimeLastModified': '2018-03-20T21:15:55Z'}
{'ItemCount': 33, 'Name': 'DMDX Task Scripts', 'TimeLastModified': '2018-03-20T21:15:03Z'}
{'ItemCount': 16, 'Name': 'sLORETA', 'TimeLastModified': '2018-03-20T21:16:12Z'}
{'ItemCount': 8, 'Name': 'RL Models', 'TimeLastModified': '2018-03-20T21:15:57Z'}
[... 1 more lines not kept]
```

**Agent**

I'll read the `.m` files only. `Data_4_Import.xlsx` and `Bad_ICAs.xlsx` hold subject data, so I'm skipping them.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; cat > get.py <<'E'
import json,subprocess,sys,urllib.parse as u
B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"; R="/personal/jcavanagh_unm_edu/Documents/Depression PS Task"
def c(url,*a): return subprocess.run(["curl","-sS","-m","60","-A","Mozilla/5.0","-b","jar","-H","Accept: application/json;odata=nometadata",url,*a],capture_output=True).stdout
for d in ["","/Scripts from Manuscript","/Scripts from Manuscript/RL Models","/Scripts from Manuscript/sLORETA","/Scripts from Manuscript/Quex","/Scripts from Manuscript/DMDX Task Scripts"]:
    v=json.loads(c(B+"/_api/web/GetFolderByServerRelativeUrl('"+u.quote(R+d)+"')/Files?$select=Name,Length"))["value"]
    print(d,[x["Name"] for x in v])
    for x in v:
        if x["Name"].endswith(".m"):
            c(B+"/_api/web/GetFileByServerRelativeUrl('"+u.quote(R+d+"/"+x["Name"])+"')/$value","-o","code/"+x["Name"])
E
python3 -I get.py; wc -c code/*; cat code/STEP1_PREPROC.m code/STEP2_PROCESS.m code/APPLE_Dep.m
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/STEP3_FIGURES.m
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/STEP3b_MEGA_PWR_CORR.m code/mengz_JFC.m code/min_z_JFC.m code/Run_Thresh_2D.m code/Run_Thresh.m code/Example_Motifs.m
```

```
['Example_Motifs.m']
/Scripts from Manuscript ['STEP3b_MEGA_PWR_CORR.m', 'Run_Thresh.m', 'mengz_JFC.m', 'STEP1_PREPROC.m', 'min_z_JFC.m', 'STEP3_FIGURES.m', 'Bad_ICAs.xlsx', 'NScan_Chanlocs_60.mat', 'mengz.m', 'CONVERT_CNT_TO_MAT.m', 'laplacian_perrinX.m', 'Run_Thresh_2D.m', 'STEP2_PROCESS.m', 'Data_4_Import.xlsx', 'APPLE_Dep.m']
/Scripts from Manuscript/RL Models ['SETUP_RLMEM_Recover.m', 'Vanilla_Recover.m', 'Vanilla2_Recover.m', 'MODEL_RL.m', 'SETUP_RLMEM.m', 'Vanilla2.m', 'rmsearch.m', 'Vanilla.m']
/Scripts from Manuscript/sLORETA ['Elocs.txt', 'NOGOBIAS.txt', 'DEPRESSION.txt', 'ANXIETY.txt', 'Elocs.spinv', 'Elocs.sxyz']
/Scripts from Manuscript/Quex ['STAI-A.DOC', 'BDI-II w Past Hist.doc']
/Scripts from Manuscript/DMDX Task Scripts ['Try2.wav', 'openagain.wav', 'Triggers.docx', 'IfYouSee.wav', 'Rev1.wav', 'nowletsclosed.wav', 'Rev2.wav', 'openreturn.wav', 'NoAbs_x.wav', 'nowletsopen.wav', 'Remember.wav', 'finished.wav', 'ItsTime.wav', 'PleaseUse.wav', 'letsstartopen.wav', 'closed.wav', 'YouAreAlmost.wav', 'InThisExp.wav', '1minutebreakclosed.wav', 'Cherry_Learning.rtf', 'closedreturn.wav', 'ThereIsNo.wav', 'closedagain.wav', 'TwoFig_x.wav', 'Done_x.wav', 'Try4.wav', 'open.wav', 'letsstartclosed.wav', 'Cherry_Testing.rtf', 'LetTheExp.wav', 'FirstButtons.wav', 'TwoFigures.wav', 'AndUse.wav']
 11315 code/APPLE_Dep.m
   654 code/CONVERT_CNT_TO_MAT.m
  8785 code/Example_Motifs.m
  3010 code/MODEL_RL.m
   628 code/Run_Thresh.m
  1981 code/Run_Thresh_2D.m
   960 code/SETUP_RLMEM.m
   583 code/SETUP_RLMEM_Recover.m
  5287 code/STEP1_PREPROC.m
  6885 code/STEP2_PROCESS.m
 27597 code/STEP3_FIGURES.m
  5536 code/STEP3b_MEGA_PWR_CORR.m
   812 code/Vanilla.m
  1021 code/Vanilla2.m
[... 580 more lines not kept]
```

```
%%
clear all; clc
rootpath='Y:\EEG_Data\PL Cort Depression\FOR UPLOAD\';  addpath(rootpath);  cd(rootpath);
datapath='Y:\EEG_Data\PL Cort Depression\Processed Data\'; 

load([rootpath,'NScan_Chanlocs_60.mat'],'NScan_Chanlocs_60');

[NUM,TXT,RAW]=xlsread('Data_4_Import.xlsx');

Filz=dir([datapath,'*_TF.mat']);  

% Preallocate
for chani=1:2
    MEGA_POWER{chani}=NaN(length(Filz),50,751,2);
    MEGA_ITPC{chani}=NaN(length(Filz),50,751,2);
    MEGA_PWR_CORR{chani}=NaN(length(Filz),50,751,2);
end
MEGA_ERP=NaN(length(Filz),60,751,2);
MEGA_ERP_CORR=NaN(length(Filz),60,751,2);
MEGA_ERP_PEs=NaN(length(Filz),60,751,2,2);
[... 703 more lines not kept]
```

```
%% TF
rx_dep_anx=repmat(corr( TheseData(DEP,DEPVAR) , TheseData(DEP,ANXVAR)  ,'type','Spearman'),50*751,1);
frex=logspace(.01,1.7,50);

TFchani=1;

TFt1=[200,200];
TFt2=[400,400];
TFf1=[19,8];  % 4, 2
TFf2=[27,14];  % 8, 3

figure; hold on

% TF
for paneli=1:2
    
    subplot(2,2,paneli); hold on
    imagesc(tx2disp,[],squeeze( mean(MEGA_PWR_CORR{TFchani}(DEP,:,:,paneli),1) ) ); axis xy
    plot([0 0],[1 50],'k:');
    plot([TFt1(paneli), TFt1(paneli)],[TFf1(paneli), TFf2(paneli)],'k:'); 
[... 569 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat MODEL_RL.m SETUP_RLMEM.m Vanilla.m Vanilla2.m CONVERT_CNT_TO_MAT.m; grep -n -i 'random\|Initial\|options' rmsearch.m | head -30
```

```
%% Model RL Mem

% Fitting models after APPLE artifact rejection, so it's easier to edit models without running pre-proc again.

% Here's what we did in Step 1:
% % 1=Trial
% % 2=Stim
% % 3=Hand
% % 4=Acc
% % 5=RT
% % 6=FB
    
% Now get just the goods
for ai=1:size(ID_MATRIX,1)
    BEH4MODEL(ai,1)=ID_MATRIX(ai,1); % Trial
    BEH4MODEL(ai,2)=ID_MATRIX(ai,2); % Stim
    BEH4MODEL(ai,3)=ID_MATRIX(ai,4); % Response Accuracy
    BEH4MODEL(ai,4)=ID_MATRIX(ai,6); % FB Recieved
end
% Limit to only TRN data
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
grep -L 'zzz' claims/*2019*.yaml | head -5; grep -l 'openneuro' claims/*.yaml | head -5; grep -c . claims/abramson-2023.yaml; head -70 claims/abramson-2023.yaml; ls tools
```

```
claims/aimon-2019.yaml
claims/arsenault-2019.yaml
claims/bayles-2019.yaml
claims/beest-2019.yaml
claims/boran-2019.yaml
claims/capurro-2026.yaml
claims/dimakopoulos-2022.yaml
claims/hassall-2022.yaml
claims/holtze-2022.yaml
claims/jackson-2019.yaml
507
# Claims for Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023), eLife 12:e83930,
# "Flexible coding of time or distance in hippocampal cells". Data in DRYAD:ngf1vhhxp.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC10712950, JATS flattened),
# with its Methods and the legends of the figures and figure supplements. The equations and the
# published author response were read in eLife's own XML of version 2. The only supplementary file
# eLife lists is an MDAR checklist; the "supplementary Methods" the Results mention are the
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"; F="/personal/jcavanagh_unm_edu/Documents/Depression%20PS%20Task/Scripts%20from%20Manuscript/DMDX%20Task%20Scripts"
mkdir -p dmdx; for f in Triggers.docx Cherry_Testing.rtf Cherry_Learning.rtf; do curl -sS -m 60 -A Mozilla/5.0 -b jar "$B/_api/web/GetFileByServerRelativeUrl('$F/$f')/\$value" -o dmdx/$f & done; wait
python3 -I - <<'E'
import zipfile,re,math
x=zipfile.ZipFile("dmdx/Triggers.docx").read("word/document.xml").decode()
print(re.sub(r"<[^>]+>","",x.replace("</w:p>","\n").replace("</w:tc>"," | "))[:5000])
for f in ("Cherry_Testing","Cherry_Learning"):
    s=open(f"dmdx/{f}.rtf",errors="replace").read()
    s=re.sub(r"\\par\b","\n",s); s=re.sub(r"\\[a-z]+-?\d* ?","",s); s=re.sub(r"[{}]","",s)
    print("=====",f,len(s)); print(s[-5500:][:4500] if f=="Cherry_Testing" else s[-3000:])
fr=[10**(.01+i*1.69/49) for i in range(50)]
for i in (8,9,10,14,15,18,19,26,27): print(i,round(fr[i-1],3))
from math import erfc,sqrt
print("p LR",erfc(sqrt(8.17/2)))
def meng(r1,r2,rx,n=46):
    rs=(r1*r1+r2*r2)/2; f=min(1,(1-rx)/(2*(1-rs))); h=(1-f*rs)/(1-rs)
    z=abs(math.atanh(r1)-math.atanh(r2))*sqrt((n-3)/(2*(1-rx)*h)); return z,erfc(z/sqrt(2))/2
print(meng(-.37,-.05,.56),meng(-.37,.05,.56),meng(.23,-.36,.56),meng(.23,-.36,-.56))
E
```

```
LEFT should be 'keypad2' and RIGHT should be 'keypad1'.   

There are different codes for AB and BA presentations, so this should be easy to figure out.   (AB --&gt; keypad 2 should be optimal, etc)


TRN

10 = A B
11 = A B
12 = B A 
13 = B A

14 = C D
15 = C D
16 = D C
17 = D C

18 = E F
19 = E F
20 = F E
[... 264 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/cavanagh-2019.yaml <<'EOF'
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
# subjects' values. The script that made Data_4_Import.xlsx (scores, accuracies, reaction times)
# is not in the folder.
#
# Data the paper used: students of the University of Arizona, aged 18 to 25. Controls (CTL) N = 75
# (40 female) with stable low Beck Depression Inventory (BDI < 7); high symptom group (DEP) N = 46
# (34 female) with stable BDI of 13 or more, of whom 14 declined the clinical interview, 9 did not
# meet criteria for MDD, 12 had past and 11 current MDD. The code splits the groups at BDI 8 and
# blanks subject 544, whose BDI was unstable. One visit each: BDI, Spielberger Trait Anxiety
# Inventory (TAI), and a probabilistic selection task with 64-channel EEG at 500 Hz. Training: pairs
# A/B (80/20% correct), C/D (70/30), E/F (60/40) with feedback. Test: all 15 pairs, eight times
# each, no feedback. EEG measures come from training feedback, learning measures from the test phase.
#
# Stimulus codes, from Triggers.docx and STEP1_PREPROC.m: training 10 to 13 A/B, 14 to 17 C/D, 18 to
# 21 E/F; feedback 94 correct, 104 incorrect; test 200 to 229, even codes with the better stimulus
# on the left. Go pairs (A over C, D, E, F) are 202 to 209, NoGo pairs (C, D, E, F over B) are 210
# to 217, A/B is 200 and 201. "keypad2" is left, "keypad1" is right.
#
# Shared methods are stated once, in the criterion of the claim named here, and other criteria
# refer to them:
#   depression and anxiety scores: anxiety-depression-correlated
#   learning measures: fig2a-anxiety-learning-bias; reaction times: fig2b-anxiety-rt-bias
#   Meng's test: learning-bias-specific-to-anxiety; model and prediction errors: model-comparison
#   EEG preprocessing and ERP measures: fig3b-rewp-depression; PE coupling: fig3c-frn-pe-anxiety
#   time-frequency power and regions: fig4e-theta-learning-bias
#
# Where the Methods and the code disagree (the Methods are followed, the code is a variant):
#   - ERP baseline: -200 to 0 ms in the Methods, -300 to -200 ms in STEP2_PROCESS.m.
#   - Punishment region 4 to 8 Hz and reward region 2 to 3 Hz in the Methods; the code's bins are
#     4.27 to 8.07 Hz (19 to 27) and 1.78 to 2.87 Hz (8 to 14).
#   - Bad channels: the Methods name FASTER and pop_rejchan together; the code computes both but
#     interpolates the FASTER ones only.
# Tolerances are 10% of the reported value unless a criterion gives another reason.
schema_version: 2
paper: doi:10.1162/cpsy_a_00024
claims:
- id: table1-symptom-scores
  statement: The high symptom group scores far higher than the control group on both depression (BDI
    22.22 against 1.73) and trait anxiety (TAI 55.76 against 31.05).
  source: Table 1, rows BDI and TAI
  inferred: Numbers from Table 1; no sentence of the Results states them. The table's note says only
    that symptomatology differentiated the groups.
  statistics:
  - about: BDI, CTL against DEP
    test: t test
    statistic: t(119) = 33.32
    p: 0.01
    p_relation: "<"
    n: 75 CTL and 46 DEP participants
  - about: TAI, CTL against DEP
    test: t test
    statistic: t(119) = 21.49
    p: 0.01
    p_relation: "<"
    n: 75 CTL and 46 DEP participants
  expected:
  - quantity: mean BDI, CTL
    value: 1.73
    tolerance: 0.173
  - quantity: mean BDI, DEP
    value: 22.22
    tolerance: 2.222
  - quantity: mean TAI, CTL
    value: 31.05
    tolerance: 3.105
  - quantity: mean TAI, DEP
    value: 55.76
    tolerance: 5.576
  criterion: >-
    Total BDI and TAI per participant, 75 CTL and 46 DEP (subject 544 left out, STEP3_FIGURES.m).
    Two-sample t test with pooled variance, two-tailed (ttest2 in STEP3_FIGURES.m; df = 119 in the
    note of Table 1). Reproduced when all four means are within tolerance and both tests have
    p < 0.01.
- id: table1-sex-differs-age-does-not
  statement: The groups differ in sex (35 men and 40 women in CTL, 12 men and 34 women in DEP) and do
    not differ in age (18.97 against 18.74 years).
  source: Table 1, rows Sex and Age, and its note
  quote: Aside from symptomatology, only sex differences and gain learning rate differentiated the
    groups.
  statistics:
  - about: sex by group
    test: chi-square test
    statistic: chi2 = 5.08
    p: 0.02
    n: 75 CTL and 46 DEP participants
  - about: age, CTL against DEP
    test: t test
    statistic: t(119) = 1.05
    p: 0.30
    n: 75 CTL and 46 DEP participants
  expected:
  - quantity: women in CTL
    value: 40
    tolerance: 0
  - quantity: women in DEP
    value: 34
    tolerance: 0
  criterion: >-
    Counts must match exactly, as they describe the same participants. Chi-square test of sex by
    group without continuity correction (the printed 5.08 follows from the table's counts only
    without it), and the t test of table1-symptom-scores on age. Reproduced when the counts match,
    the sex test has p < 0.05 and the age test does not. Partially reproduced when the two tests
    hold and a count differs.
- id: table1-performance-no-group-difference
  statement: The DEP and CTL groups do not differ in any direct performance measure, that is number
    of training trials, training accuracy, test accuracy, choice of A over B, Go accuracy and NoGo
    accuracy.
  source: Results, Behavior, paragraph 1; Table 1
  quote: There were no differences between DEP and CTL groups in any direct performance measures
  statistics:
  - about: number of trials, 221 (SD 115) CTL against 256 (110) DEP
    test: t test
    statistic: t(119) = 1.61
    p: 0.11
  - about: training accuracy, 66 (9)% against 65 (9)%
    test: t test
    statistic: t(119) = 0.52
    p: 0.60
  - about: test accuracy, 65 (11)% against 66 (12)%
    test: t test
    statistic: t(119) = 0.34
    p: 0.74
  - about: A over B accuracy, 78 (28)% against 78 (26)%
    test: t test
    statistic: t(119) = 0.01
    p: 0.99
  - about: Go accuracy, 64 (23)% against 63 (23)%
    test: t test
    statistic: t(119) = 0.06
    p: 0.95
  - about: NoGo accuracy, 63 (23)% against 64 (24)%
    test: t test
    statistic: t(119) = 0.37
    p: 0.71
  criterion: >-
    A claim of absence, judged on the paper's two-tailed t tests (df = 119, note of Table 1; ttest2
    in STEP3_FIGURES.m) at p < 0.05, one per measure. Reproduced when none of the six is
    significant; not reproduced when any is. Accuracy is the share of trials on which the stimulus
    with the higher probability of reward was chosen (STEP1_PREPROC.m, over codes 10 to 21 for
    training and 200 to 229 for test); Go and NoGo as in fig2a-anxiety-learning-bias; A over B from
    test codes 200 and 201 (the paper places its choice measures in the test phase, Methods, Task).
    The number of trials is the number of training trials with a feedback, as STEP1_PREPROC.m
    numbers them. The group means are reported beside those of Table 1.
- id: anxiety-depression-correlated
  statement: Within the DEP group, anxiety and depression scores are positively correlated (rho =
    0.56).
  source: Results, Behavior, paragraph 1
  quote: Within the DEP group, measures of anxiety and depression symptomatology were significantly
    correlated with each other (ρ = 0.56, p < 0.01)
  statistics:
  - test: Spearman's correlation
    statistic: rho = 0.56
    p: 0.01
    p_relation: "<"
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, depression score against TAI, DEP group
    value: 0.56
    tolerance: 0.056
  criterion: >-
    Anxiety is the TAI total. Depression is the weighted average of the BDI cognitive (items 2, 3, 6,
    8, 9, 14) and affective (items 4, 10, 12) subscales (Methods, Participants), computed as
    (6 x cognitive + 3 x affective) / 9 (STEP3_FIGURES.m). The paper does not say whether the
    subscale scores that enter are means per item or sums. The readings are (a) means per item, so
    that the score is the mean of the nine items, which the code's plotting range of 0 to 2 for this
    score supports; (b) sums over items. Spearman correlation, two-tailed, over the 46 DEP
    participants (STEP3_FIGURES.m). Reproduced when rho is within tolerance and p < 0.01; partially
    reproduced when p < 0.05 with a positive rho outside tolerance. Every other claim on depression
    uses this score; when the readings differ in outcome, (a) is the one the code best supports.
- id: fig2a-anxiety-learning-bias
  statement: In the DEP group, higher anxiety predicts a learning bias (Go minus NoGo accuracy)
    toward NoGo learning (rho = -0.37).
  source: Results, Behavior, paragraph 2; Figure 2A
  quote: Anxiety predicted the total learning bias (Go minus NoGo) in favor of more NoGo learning (ρ =
    −0.37, p = 0.01)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.37
    p: 0.01
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, TAI against Go minus NoGo accuracy, DEP group
    value: -0.37
    tolerance: 0.037
  criterion: >-
    From the test phase, Go is the accuracy of choosing A over C, D, E and F and NoGo the accuracy of
    choosing C, D, E and F over B (Methods, Task), which are codes 202 to 209 and 210 to 217
    (Triggers.docx). The bias is Go minus NoGo. Trials without a response within 4,000 ms are not
    addressed by the paper for the test phase. The readings are (a) left out, as the code does for
    training trials (MODEL_RL.m drops trials with no accuracy); (b) counted as not choosing the
    better stimulus. No participant is excluded for poor performance, as the paper names no such
    exclusion. Spearman correlation, two-tailed, n = 46 (Methods, Statistical Analyses;
    STEP3_FIGURES.m). Reproduced when rho is within tolerance and p < 0.05; partially reproduced
    when rho is negative with p < 0.05 and outside tolerance.
- id: fig2a-anxiety-nogo-learning
  statement: In the DEP group, higher anxiety predicts better NoGo learning, that is avoidance of the
    most punished stimulus (rho = 0.35).
  source: Results, Behavior, paragraph 2; Figure 2A
  quote: it predicted more NoGo learning specifically (ρ = 0.35, p = 0.02)
  statistics:
  - test: Spearman's correlation
    statistic: rho = 0.35
    p: 0.02
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, TAI against NoGo accuracy, DEP group
    value: 0.35
    tolerance: 0.035
  criterion: >-
    NoGo accuracy, its readings and the test as in fig2a-anxiety-learning-bias. Reproduced when rho
    is within tolerance and p < 0.05; partially reproduced when rho is positive with p < 0.05 and
    outside tolerance.
- id: fig2a-anxiety-go-learning-null
  statement: In the DEP group, anxiety does not predict Go learning (rho = -0.16).
  source: Results, Behavior, paragraph 2; Figure 2A
  quote: it predicted more NoGo learning specifically (ρ = 0.35, p = 0.02) but not Go learning (ρ =
    −0.16, p = 0.27)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.16
    p: 0.27
    n: 46 DEP participants
  criterion: >-
    A claim of absence, judged on the paper's two-tailed Spearman correlation of TAI with Go accuracy
    at p < 0.05, n = 46, with Go accuracy as in fig2a-anxiety-learning-bias. Reproduced when p is
    0.05 or more. The rho is reported beside the paper's -0.16.
- id: depression-learning-null
  statement: In the DEP group, depression scores do not predict learning accuracies (all absolute rho
    below 0.08).
  source: Results, Behavior, paragraph 2
  quote: Depressive symptoms did not predict learning accuracies (|ρ| < 0.08)
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05 of the depression
    score (anxiety-depression-correlated) with Go accuracy, NoGo accuracy and Go minus NoGo
    (fig2a-anxiety-learning-bias), n = 46, the three that STEP3_FIGURES.m computes. Reproduced when
    none is significant. The three rho are reported against the paper's bound of 0.08.
- id: learning-bias-specific-to-anxiety
  statement: The correlations of anxiety with the learning bias and with NoGo learning differ from the
    corresponding correlations of depression (Meng's z = 2.30 and 1.94).
  source: Results, Behavior, paragraph 2
  quote: >-
    both the total bias and NoGo-specific correlations were specific to anxiety and not depression
    (Go–NoGo: Meng’s z = 2.30, p = 0.01; NoGo: Meng’s z = 1.94, p = 0.03)
  statistics:
  - about: Go minus NoGo, anxiety against depression
    test: Meng's z test for correlated correlation coefficients
    statistic: z = 2.30
    p: 0.01
    n: 46 DEP participants
  - about: NoGo, anxiety against depression
    test: Meng's z test for correlated correlation coefficients
    statistic: z = 1.94
    p: 0.03
    n: 46 DEP participants
  expected:
  - quantity: Meng's z, Go minus NoGo
    value: 2.30
    tolerance: 0.23
  - quantity: Meng's z, NoGo
    value: 1.94
    tolerance: 0.194
  criterion: >-
    Meng, Rosenthal and Rubin's test (Methods, Statistical Analyses) as mengz_JFC.m computes it, from
    the two Spearman rho, the Spearman rho between the anxiety and depression scores and n = 46, with
    the absolute z and a one-tailed p. Reproduced when both z are within tolerance and both
    p < 0.05; partially reproduced when both p < 0.05 with a z outside tolerance, or when only one
    of the two is significant. The two-tailed p is reported as a variant.
  depends_on:
  - anxiety-depression-correlated
  - fig2a-anxiety-learning-bias
  - fig2a-anxiety-nogo-learning
- id: fig2b-anxiety-rt-bias
  statement: In the DEP group, anxiety predicts reaction times for Go minus NoGo choices only as a
    trend that is not significant (rho = -0.26, p = 0.09).
  source: Results, Behavior, paragraph 2; Figure 2B
  quote: Response time showed similar trends, with anxiety predicting nonsignificantly faster reaction
    times (RTs) for Go minus NoGo (ρ = −0.26, p = 0.09)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.26
    p: 0.09
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, TAI against the RT difference between Go and NoGo, absolute value
    value: 0.26
    tolerance: 0.026
  criterion: >-
    Reaction time is the time from the test stimulus to the button press, for Go and NoGo trials as
    in fig2a-anxiety-learning-bias. The paper does not say how a participant's RT is summarised, and
    the code reads finished values from a spreadsheet. The readings are the mean or the median over
    trials, each over (a) all answered trials of the condition or (b) those with the better stimulus
    chosen. The sign is also unclear. The text names Go minus NoGo, for which faster NoGo responding
    with unchanged Go responding would give a positive rho, while STEP3_FIGURES.m subtracts its
    column 29 (labelled Go) from column 30 (labelled NoGo), which gives a negative one. The sign is
    therefore judged as higher anxiety going with relatively faster NoGo responses. Two-tailed
    Spearman, n = 46. Reproduced when, under one reading of the RT, the relation has that direction,
    p is 0.05 or more and the absolute rho is within tolerance; partially reproduced when the
    direction holds, p is 0.05 or more and the size is outside tolerance.
- id: fig2b-anxiety-nogo-rt
  statement: In the DEP group, higher anxiety predicts faster NoGo responses (rho = -0.36).
  source: Results, Behavior, paragraph 2; Figure 2B
  quote: significantly faster NoGo responding (ρ = −0.36, p = 0.01)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.36
    p: 0.01
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, TAI against NoGo reaction time, DEP group
    value: -0.36
    tolerance: 0.036
  criterion: >-
    NoGo reaction time with the four readings of fig2b-anxiety-rt-bias (mean or median, all answered
    or only better choices). Two-tailed Spearman, n = 46. Reproduced when, under one reading, rho is
    within tolerance and p < 0.05; partially reproduced when rho is negative with p < 0.05 and
    outside tolerance.
- id: fig2b-anxiety-go-rt-null
  statement: In the DEP group, anxiety does not predict Go reaction times (rho = -0.12).
  source: Results, Behavior, paragraph 2; Figure 2B
  quote: yet no influence on Go RTs (ρ = −0.12, p = 0.42)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.12
    p: 0.42
    n: 46 DEP participants
  criterion: >-
    A claim of absence, judged on the two-tailed Spearman correlation of TAI with Go reaction time at
    p < 0.05, n = 46. The four RT readings of fig2b-anxiety-rt-bias are all run; the outcome is the
    one they all give, and if they differ, that of the reading adopted for fig2b-anxiety-nogo-rt.
    Reproduced when p is 0.05 or more.
- id: depression-rt-null
  statement: In the DEP group, depression scores do not predict reaction times (all absolute rho below
    0.06).
  source: Results, Behavior, paragraph 2
  quote: Depressive symptoms did not predict any RTs (|ρ| < 0.06)
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05 of the depression score
    (anxiety-depression-correlated) with Go RT, NoGo RT and their difference, n = 46, with the RT
    readings handled as in fig2b-anxiety-go-rt-null. Reproduced when none is significant. The rho are
    reported against the paper's bound of 0.06.
- id: rt-specific-to-anxiety
  statement: The correlation of anxiety with NoGo reaction time differs from that of depression (Meng's
    z = 2.17, p = 0.02), and the corresponding difference for the Go and NoGo RT contrast is at p =
    0.06 (z = 1.6), although the paper calls both specific to anxiety.
  source: Results, Behavior, paragraph 2
  quote: >-
    both the total bias and NoGo-specific correlations were specific to anxiety and not depression
    (Go–NoGo: Meng’s z = 1.6, p = 0.06; NoGo: Meng’s z = 2.17, p = 0.02)
  statistics:
  - about: RT difference between Go and NoGo, anxiety against depression
    test: Meng's z test for correlated correlation coefficients
    statistic: z = 1.6
    p: 0.06
    n: 46 DEP participants
  - about: NoGo RT, anxiety against depression
    test: Meng's z test for correlated correlation coefficients
    statistic: z = 2.17
    p: 0.02
    n: 46 DEP participants
  expected:
  - quantity: Meng's z, RT difference between Go and NoGo
    value: 1.6
    tolerance: 0.16
  - quantity: Meng's z, NoGo RT
    value: 2.17
    tolerance: 0.217
  criterion: >-
    Meng's test as in learning-bias-specific-to-anxiety, on the RT correlations under the readings of
    fig2b-anxiety-rt-bias. Reproduced when, under one reading, both z are within tolerance and the
    NoGo test has p < 0.05; partially reproduced when the NoGo test has p < 0.05 and a z is outside
    tolerance.
  depends_on:
  - anxiety-depression-correlated
  - fig2b-anxiety-rt-bias
  - fig2b-anxiety-nogo-rt
- id: ctl-behaviour-null
  statement: In the CTL group, neither depression nor anxiety correlates with performance.
  source: Results, Behavior, paragraph 2
  quote: There were no significant correlations for depression or anxiety on performance within the CTL
    group.
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05 in the 75 CTL
    participants. "Performance" is not defined. STEP3_FIGURES.m has one block headed PERFORMANCE, run
    on a group chosen by a variable, which correlates the anxiety and depression scores with Go, NoGo
    and Go minus NoGo accuracy and with the three RT measures; those twelve correlations are the
    test, with scores and measures as in the DEP claims. Reproduced when none is significant; not
    reproduced when any is. The six accuracy correlations alone are shown as a variant.
- id: model-comparison
  statement: A reinforcement learning model with separate learning rates for gain and loss fits
    choices better than one with a single learning rate (pseudo-R2 18.45% against 15.63%, AIC 280
    against 287, likelihood ratio test p = 0.0043).
  source: Results, Behavior, paragraph 3
  quote: >-
    The model with separate learning rates for gain and loss fit the data better than a single
    learning rate (pseudo- R 2 : 18.45% vs. 15.63%; AIC: 280 vs. 287; LLE difference = 8.17;
    likelihood ratio test, p = 0.0043)
  statistics:
  - test: likelihood ratio test (chi-square)
    statistic: LLE difference = 8.17
    p: 0.0043
  expected:
  - quantity: mean pseudo-R2, two learning rates
    value: 18.45
    tolerance: 1.845
    unit: "%"
  - quantity: mean pseudo-R2, one learning rate
    value: 15.63
    tolerance: 1.563
    unit: "%"
  - quantity: mean AIC, two learning rates
    value: 280
    tolerance: 28
  - quantity: mean AIC, one learning rate
    value: 287
    tolerance: 28.7
  - quantity: twice the mean difference in log likelihood
    value: 8.17
    tolerance: 0.817
  criterion: >-
    Equations 1 to 4 of the Methods, on each participant's training trials with a recorded choice and
    feedback, before any EEG epoch is rejected (MODEL_RL.m). Q starts at 0.5 for all six stimuli,
    only the chosen stimulus is updated, reward is 1 for correct and 0 for incorrect feedback, and
    the softmax is over the two stimuli shown (Vanilla.m, Vanilla2.m). Learning rates are kept in 0
    to 1 by a logistic transform and the softmax gain above 0 by an exponential (same files). Fit by
    maximum likelihood with Nelder-Mead from 10 starting points, the best kept (Methods;
    SETUP_RLMEM.m). Pseudo-R2 is relative to choice at 0.5, averaged over participants. AIC is
    averaged over participants; the code's parameter count is 3 and 5, one more or less than twice
    the number of parameters (4 and 6), which leaves the difference unchanged, and both are shown.
    The likelihood ratio test takes twice the mean difference in log likelihood between models on a
    chi-square with 1 degree of freedom (STEP3_FIGURES.m), which gives the printed p from 8.17.
    Averages are over the 121 participants of the paper; the code averages over every processed
    file, which may include subject 544, and that is shown as a variant. The seed of the starting
    points is not given and a fixed one is a standard choice. Reproduced when the two-rate model has
    the lower mean AIC, the test has p < 0.05 and all values are within tolerance; partially
    reproduced when the first two hold and a value is outside tolerance.
- id: table1-gain-learning-rate
  statement: The DEP group has a lower learning rate for gains than the CTL group (median 0.11 against
    0.26).
  source: Results, Behavior, paragraph 3; Table 1, row Gain learning rate
  quote: The DEP group had a significantly lower learning rate for gain than the CTL group
  statistics:
  - test: Mann-Whitney U test
    statistic: z = 2.67
    p: 0.008
    n: 75 CTL and 46 DEP participants
  expected:
  - quantity: median gain learning rate, CTL
    value: 0.26
    tolerance: 0.026
  - quantity: median gain learning rate, DEP
    value: 0.11
    tolerance: 0.011
  criterion: >-
    Gain learning rate of the two-rate model of model-comparison. Two-tailed Mann-Whitney U test
    (Methods, Statistical Analyses; ranksum in STEP3_FIGURES.m). Reproduced when DEP is lower with
    p < 0.05 and both medians are within tolerance; partially reproduced when the test holds and a
    median is outside tolerance.
  depends_on:
  - model-comparison
- id: table1-other-parameters-null
  statement: The loss learning rate and the softmax gain do not differ significantly between the CTL and
    DEP groups (medians 0.06 against 0.01, and 3.72 against 5.12).
  source: Table 1, rows Loss learning rate and Softmax gain, and its note
  quote: Aside from symptomatology, only sex differences and gain learning rate differentiated the
    groups.
  statistics:
  - about: loss learning rate, CTL against DEP
    test: Mann-Whitney U test
    statistic: z = 1.74
    p: 0.08
    n: 75 CTL and 46 DEP participants
  - about: softmax gain, CTL against DEP
    test: Mann-Whitney U test
    statistic: z = -1.58
    p: 0.11
    n: 75 CTL and 46 DEP participants
  criterion: >-
    A claim of absence, judged on two-tailed Mann-Whitney U tests at p < 0.05 (as in
    table1-gain-learning-rate) on the loss learning rate and softmax gain of the two-rate model.
    Reproduced when neither is significant. The medians are reported beside those of Table 1.
  depends_on:
  - model-comparison
- id: model-parameters-symptoms-null
  statement: In the DEP group, neither anxiety nor depression correlates with the model parameters (all
    absolute rho below 0.15, p > 0.31).
  source: Results, Behavior, paragraph 3
  quote: Within the DEP group, neither self-reported anxiety nor depression correlated with model
    parameters (|ρ| < 0.15, p > 0.31)
  statistics:
  - about: the least p of the correlations of two scores with the parameters
    test: Spearman's correlation
    statistic: absolute rho < 0.15
    p: 0.31
    p_relation: ">"
    n: 46 DEP participants
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05 of TAI and of the
    depression score with the gain learning rate, loss learning rate and softmax gain of the two-rate
    model, six in all (STEP3_FIGURES.m), n = 46. Reproduced when none is significant. The rho are
    reported against the paper's bound of 0.15.
  depends_on:
  - model-comparison
- id: erp-amplitudes-no-group-difference
  statement: FRN and Rew-P amplitudes do not differ between the DEP and CTL groups (t < 1).
  source: Results, Event-Related Potentials, paragraph 1; Figure 3A and 3B
  quote: There was no difference between DEP and CTL groups in FRN or Rew-P amplitudes ( t < 1).
  criterion: >-
    A claim of absence, judged on two-sample t tests with pooled variance, two-tailed, at p < 0.05
    (ttest2 in STEP3_FIGURES.m), one for the FRN and one for the Rew-P, measured as in
    fig3b-rewp-depression, 75 CTL against 46 DEP. Reproduced when neither is significant. Both t are
    reported against the paper's bound of 1.
- id: fig3a-frn-anxiety-null
  statement: In the DEP group, FRN amplitude is positively related to anxiety but not significantly (rho =
    0.23, p = 0.13).
  source: Results, Event-Related Potentials, paragraph 1; Figure 3A
  quote: While FRN amplitude was positively related to anxiety, it was nonsignificant (ρ = 0.23, p =
    0.13; Figure 3A ).
  statistics:
  - test: Spearman's correlation
    statistic: rho = 0.23
    p: 0.13
    n: 46 DEP participants
  criterion: >-
    A claim of absence, judged on the two-tailed Spearman correlation of TAI with FRN amplitude (the
    P3 minus N2 measure of fig3b-rewp-depression) at p < 0.05, n = 46. Reproduced when p is 0.05 or
    more. The sign and size of rho are reported beside the paper's 0.23.
- id: fig3b-rewp-depression
  statement: In the DEP group, higher depression scores go with a smaller reward positivity (Rew-P)
    after correct feedback at FCz (rho = -0.36).
  source: Results, Event-Related Potentials, paragraph 1; Figure 3B
  quote: Rew-P amplitude was significantly negatively correlated with depression (ρ = −0.36, p = 0.01;
    Figure 3B )
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.36
    p: 0.01
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, depression score against Rew-P amplitude, DEP group
    value: -0.36
    tolerance: 0.036
  criterion: >-
    Preprocessing (Methods, Electrophysiological Recording and Processing; STEP1_PREPROC.m and
    APPLE_Dep.m). Epochs of -2,000 to 2,000 ms around training feedback; CB1, CB2 and the eye and EKG
    channels removed; bad channels interpolated and bad epochs rejected with FASTER at 3 SD (channel
    variance and Hurst exponent, epoch deviation, variance and amplitude range as the code selects
    them), mastoid reference, ICA, removal of blink components. ERP (Methods). 0.1 to 20 Hz filter,
    baseline -200 to 0 ms, mean over trials with a recorded choice (MODEL_RL.m drops the others). The
    Rew-P is the mean from 250 to 350 ms at FCz after correct feedback. The FRN is the amplitude at
    376 ms (P3) minus that at 276 ms (N2) at FCz after incorrect feedback, at those fixed times for
    every participant (STEP3_FIGURES.m). Two-tailed Spearman with the depression score of
    anxiety-depression-correlated, n = 46. Variant, the code's baseline of -300 to -200 ms. Open in
    the paper is which components were removed. The code reads a hand-made list (Bad_ICAs.xlsx), made
    "after help from APPLE". The readings are (a) that list, if it comes with a decomposition it
    applies to; (b) the candidates APPLE_Dep.m proposes, the components whose correlation with the
    eye channel, or with a frontopolar blink template, exceeds 3 SD, or the highest one when none
    does. For the eye channel the code uses the one labelled HEOG, as it says that VEOG was
    mislabelled in most files. How the list of FASTER and that of pop_rejchan are joined is settled
    by the code, which interpolates the FASTER channels only, with a few channels added by hand for
    five subjects. Reproduced when rho is within tolerance and p < 0.05; partially reproduced when
    rho is negative with p < 0.05 and outside tolerance.
  depends_on:
  - anxiety-depression-correlated
- id: fig3-other-erp-symptom-null
  statement: No other pairing of ERP amplitude and symptom score is significant in the DEP group, that is
    FRN with depression and Rew-P with anxiety as well as FRN with anxiety.
  source: Results, Event-Related Potentials, paragraph 1; Figure 3A and 3B
  quote: None of the other conditions were significantly related to depression or anxiety
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05, n = 46, of FRN with
    the depression score, Rew-P with TAI and FRN with TAI, the pairs of STEP3_FIGURES.m other than
    Rew-P with depression. Measures as in fig3b-rewp-depression. Reproduced when none is significant.
- id: fig3b-rewp-depression-specific
  statement: The correlation between depression and the Rew-P differs from all other correlations between
    symptoms and ERP amplitudes (Meng's z > 1.75, p < 0.04).
  source: Results, Event-Related Potentials, paragraph 1; Figure 3B
  quote: the strong relationship between depression and Rew-P was significantly different than all other
    correlations (Meng’s z > 1.75, p < 0.04)
  statistics:
  - about: the least of the comparisons of Rew-P with depression against the other correlations
    test: Meng's z test for correlated correlation coefficients
    statistic: z > 1.75
    p: 0.04
    p_relation: "<"
    n: 46 DEP participants
  criterion: >-
    Three comparisons of the rho of Rew-P with depression, against FRN with depression, Rew-P with
    anxiety and FRN with anxiety, by mengz_JFC.m as in learning-bias-specific-to-anxiety (absolute z,
    one-tailed p, n = 46). STEP3_FIGURES.m gives all three the correlation between anxiety and
    depression as the correlation between the two variables compared, also where the pair that differs
    is the ERP measure, or both. That is followed; a variant uses the correlation of the pair that
    differs where one variable is shared. Reproduced when all three have p < 0.05; partially
    reproduced when one or two have. The least z is reported against the paper's 1.75.
  depends_on:
  - fig3b-rewp-depression
- id: eeg-pe-coupling-no-group-difference
  statement: The coupling between EEG activity and prediction error in the a priori time windows does not
    differ between the DEP and CTL groups (t < 1.24).
  source: Results, EEG-PE Correlations, paragraph 1; Figure 3C and 3D
  quote: There was no difference between DEP and CTL groups in the relationship between EEG activity and
    PE within the a priori time windows ( t < 1.24)
  criterion: >-
    A claim of absence, judged on two-sample t tests with pooled variance, two-tailed, at p < 0.05
    (STEP3_FIGURES.m), one for punishment and one for reward coupling as defined in
    fig3c-frn-pe-anxiety, 75 CTL against 46 DEP. Reproduced when neither is significant. Both t are
    reported against the paper's bound of 1.24.
  depends_on:
  - model-comparison
- id: fig3cd-pe-coupling-robust
  statement: Single-trial EEG at FCz correlates with prediction error in the time windows of the ERP
    components, with the absolute negative prediction error after punishment (N2 to P3) and with the
    positive prediction error after reward (Rew-P).
  source: Figure 3C and 3D legend
  quote: Horizontal cyan bars in C and D show significant t test outcomes from zero (uncorrected),
    demonstrating that PE–EEG coupling is robust in these previously identified component-specific
    time windows.
  criterion: >-
    Coupling at each time sample as in fig3c-frn-pe-anxiety. A one-sample t test against zero,
    two-tailed, uncorrected, p < 0.05, over all participants of both groups (STEP3_FIGURES.m). The
    legend does not say how much of the window the bars must cover. The readings are (a) every sample
    of the window; (b) the coupling averaged over the window. The windows are 276 to 376 ms for
    punishment and 250 to 350 ms for reward. Reproduced when, under one reading, both conditions are
    significant; partially reproduced when one is. The sign of the coupling is reported.
  depends_on:
  - model-comparison
- id: fig3c-frn-pe-anxiety
  statement: In the DEP group, higher anxiety goes with a tighter coupling between the absolute negative
    prediction error and the EEG after punishment (FRN-PE coupling, rho = 0.43).
  source: Results, EEG-PE Correlations, paragraph 1; Figure 3C
  quote: >-
    Anxiety strongly correlated with the degree to which an individual’s |−PE| was reflected in the
    punishment-locked EEG (specifically termed FRN–PE coupling: ρ = 0.43, p = 0.003; Figure 3C )
  statistics:
  - test: Spearman's correlation
    statistic: rho = 0.43
    p: 0.003
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, TAI against FRN-PE coupling, DEP group
    value: 0.43
    tolerance: 0.043
  criterion: >-
    Prediction errors of the two-rate model of model-comparison, matched to the EEG epochs that
    survive rejection (MODEL_RL.m). For each participant and time sample at FCz, the Spearman
    correlation over incorrect-feedback trials between the single-trial filtered, baseline-corrected
    EEG (fig3b-rewp-depression) and the prediction error, multiplied by -1 so that it refers to the
    absolute value (STEP2_PROCESS.m, STEP3_FIGURES.m). FRN-PE coupling is its mean over all samples
    from 276 to 376 ms; the legend's "average correlation between the P3 and N2 time points" could
    also mean the two samples only, and the code settles it. Reward coupling is the same over
    correct-feedback trials with the positive prediction error, averaged from 250 to 350 ms.
    Two-tailed Spearman with TAI, n = 46. Baseline variant and component readings as in
    fig3b-rewp-depression. Reproduced when rho is within tolerance and p < 0.05; partially reproduced
    when rho is positive with p < 0.05 and outside tolerance.
  depends_on:
  - model-comparison
- id: fig3cd-other-coupling-symptom-null
  statement: No other pairing of EEG-PE coupling and symptom score is significant in the DEP group; in
    particular depression is not related to coupling after punishment or reward.
  source: Results, EEG-PE Correlations, paragraph 1; Figure 3C and 3D
  quote: None of the other EEG–PE coupling conditions were significantly related to depression or anxiety
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05, n = 46, of punishment
    coupling with the depression score, reward coupling with TAI and reward coupling with the
    depression score (STEP3_FIGURES.m). Coupling as in fig3c-frn-pe-anxiety. Reproduced when none is
    significant.
  depends_on:
  - model-comparison
- id: fig3c-frn-pe-anxiety-specific
  statement: The correlation between anxiety and FRN-PE coupling differs from all other correlations
    between symptoms and EEG-PE coupling (Meng's z > 1.64, p < 0.05).
  source: Results, EEG-PE Correlations, paragraph 1; Figure 3C
  quote: the strong relationship between anxiety and FRN–PE coupling was significantly different than all
    other correlations (Meng’s z > 1.64, p < 0.05)
  statistics:
  - about: the least of the comparisons of FRN-PE coupling with anxiety against the other correlations
    test: Meng's z test for correlated correlation coefficients
    statistic: z > 1.64
    p: 0.05
    p_relation: "<"
    n: 46 DEP participants
  criterion: >-
    Three comparisons of the rho of FRN-PE coupling with anxiety, against FRN-PE coupling with
    depression, reward coupling with anxiety and reward coupling with depression (STEP3_FIGURES.m),
    computed and varied as in fig3b-rewp-depression-specific. Reproduced when all three have
    p < 0.05; partially reproduced when one or two have. The least z is reported against the paper's
    1.64.
  depends_on:
  - fig3c-frn-pe-anxiety
- id: frn-pe-learning-bias
  statement: In the DEP group, tighter FRN-PE coupling predicts a learning bias toward NoGo learning (Go
    minus NoGo, rho = -0.35).
  source: Results, EEG-PE Correlations, paragraph 1
  quote: The degree of FRN–PE coupling predicted the total learning bias toward NoGo learning (ρ = −0.35,
    p = 0.02)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.35
    p: 0.02
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, FRN-PE coupling against Go minus NoGo accuracy, DEP group
    value: -0.35
    tolerance: 0.035
  criterion: >-
    Coupling as in fig3c-frn-pe-anxiety, bias as in fig2a-anxiety-learning-bias. Two-tailed Spearman,
    n = 46 (STEP3_FIGURES.m). Reproduced when rho is within tolerance and p < 0.05; partially
    reproduced when rho is negative with p < 0.05 and outside tolerance.
  depends_on:
  - model-comparison
- id: frn-pe-go-not-nogo
  statement: The relation of FRN-PE coupling to the learning bias comes from worse Go learning (rho =
    -0.37, p = 0.01) more than from better NoGo learning (rho = 0.14, p = 0.37).
  source: Results, EEG-PE Correlations, paragraph 1; Discussion, Limitations, paragraph 1
  quote: this effect was mixed between better NoGo learning (ρ = 0.14, p = 0.37) and worse Go learning (ρ
    = −0.37, p = 0.01)
  statistics:
  - about: FRN-PE coupling with NoGo accuracy
    test: Spearman's correlation
    statistic: rho = 0.14
    p: 0.37
    n: 46 DEP participants
  - about: FRN-PE coupling with Go accuracy
    test: Spearman's correlation
    statistic: rho = -0.37
    p: 0.01
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, FRN-PE coupling against Go accuracy, DEP group
    value: -0.37
    tolerance: 0.037
  criterion: >-
    Measures and test as in frn-pe-learning-bias, for Go and NoGo accuracy apart. Reproduced when Go
    has a rho within tolerance with p < 0.05 and NoGo has p of 0.05 or more; partially reproduced
    when both tests hold with a negative Go rho outside tolerance. The NoGo rho is reported beside
    the paper's 0.14.
  depends_on:
  - model-comparison
- id: fig4ab-theta-and-delta
  statement: At FCz, punishment feedback is characterised by theta-band power and reward feedback by
    delta-band power, in the CTL group and likewise in the DEP group.
  source: Results, Time-Frequency Plots, paragraph 1; Figure 4A and 4B
  quote: As expected, the punishment condition was characterized by theta-band activity, and the reward
    condition was characterized by delta-band activity. Figures 4A and 4B show these tf-ROIs defined in
    the CTL group (the DEP group was identical).
  criterion: >-
    Power as in fig4e-theta-learning-bias, averaged over participants of a group. The paper gives no
    test and no rule for "characterized by". The readings are (a) the frequency with the largest
    power increase over baseline, averaged from 200 to 400 ms, lies in 4 to 8 Hz for punishment and
    below 4 Hz for reward; (b) power in the punishment region (4 to 8 Hz, 200 to 400 ms) is higher
    after punishment than after reward and power in the reward region (2 to 3 Hz, 200 to 400 ms) is
    higher after reward than after punishment. Reproduced when both conditions hold in both groups
    under one reading; partially reproduced when they hold in the CTL group only, or for one
    condition only.
- id: fig4c-theta-anxiety
  statement: In the DEP group, higher anxiety goes with more theta power after punishment, in the
    region of 4 to 8 Hz and 200 to 400 ms at FCz.
  source: Results, Time-Frequency Plots, paragraph 1; Figure 4C
  quote: The relationship between anxiety and punishment was precisely within the tf-ROI
  criterion: >-
    The text gives no rho. The sign is read from the Discussion, which associates anxiety with larger
    theta signals. Power maps as in fig4e-theta-learning-bias (50 frequencies by 751 samples from
    -500 to 1,000 ms). At each pixel a two-tailed Spearman correlation of punishment power with TAI,
    n = 46; pixels with p of 0.05 or less are grouped into connected clusters (8 neighbours, the
    default of bwlabel) and clusters of more than 500 pixels are kept (Methods; Run_Thresh.m).
    Reproduced when a kept cluster of positive correlations overlaps the punishment region; partially
    reproduced when there is none but power averaged over the region correlates positively with TAI at
    p < 0.05.
- id: fig4d-delta-depression
  statement: In the DEP group, higher depression scores go with less delta power after reward, slightly
    earlier than the predefined region of 2 to 3 Hz and 200 to 400 ms and partly overlapping it.
  source: Results, Time-Frequency Plots, paragraph 1; Figure 4D and its legend
  quote: Contours show significant correlations in a slightly earlier region, yet partially overlapping
    with the tf-ROI.
  criterion: >-
    The text gives no rho. The sign is read from the Discussion ("depression led to smaller
    reward-specific ERP features (c) and underlying delta-band dynamics"). Method as in
    fig4c-theta-anxiety, for reward power and the depression score. Reproduced when a kept cluster of
    negative correlations in the delta band (below 4 Hz) overlaps the reward region and starts before
    200 ms; partially reproduced when a kept negative cluster in the delta band meets only one of the
    two, or when there is none but power averaged over the region correlates negatively with the
    depression score at p < 0.05.
  depends_on:
  - anxiety-depression-correlated
- id: fig4-cross-correlations-null
  statement: In the DEP group, punishment power is not correlated with depression and reward power is not
    correlated with anxiety.
  source: Results, Time-Frequency Plots, paragraph 1
  quote: There were no significant correlations between punishment power and depression and reward power and
    anxiety.
  criterion: >-
    A claim of absence, judged on the paper's cluster test (fig4c-theta-anxiety), for punishment power
    with the depression score and reward power with TAI, over the whole map of 50 frequencies by 751
    samples, as STEP3_FIGURES.m tests it. Reproduced when neither map has a cluster of more than 500
    pixels. The correlations of the averages over the two regions are shown as a variant.
- id: fig4e-theta-learning-bias
  statement: In the DEP group, more theta power after punishment predicts a learning bias toward NoGo
    learning (Go minus NoGo, rho = -0.38).
  source: Results, Time-Frequency Plots, paragraph 2; Figure 4E
  quote: Figure 4E shows the correlation between theta power and Go–NoGo bias in the DEP group (ρ = −0.38, p
    = 0.009)
  statistics:
  - test: Spearman's correlation
    statistic: rho = -0.38
    p: 0.009
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, punishment theta power against Go minus NoGo accuracy, DEP group
    value: -0.38
    tolerance: 0.038
  criterion: >-
    Preprocessing as in fig3b-rewp-depression, without the ERP filter. Complex Morlet wavelets at FCz,
    50 frequencies spaced logarithmically from 1 to 50 Hz (10^0.01 to 10^1.7 in STEP2_PROCESS.m),
    width 3/(2 pi f) to 10/(2 pi f) spaced logarithmically (Methods; STEP2_PROCESS.m). Power is
    averaged over the trials of a condition and converted to dB against the mean of all trials of
    both conditions from -300 to -200 ms. The punishment region is 4 to 8 Hz, 200 to 400 ms, and the
    reward region 2 to 3 Hz, 200 to 400 ms (Methods), each averaged over the frequencies inside it; a
    variant uses the code's bins, 19 to 27 (4.27 to 8.07 Hz) and 8 to 14 (1.78 to 2.87 Hz). Bias as
    in fig2a-anxiety-learning-bias. Two-tailed Spearman, n = 46. Reproduced when rho is within
    tolerance and p < 0.05; partially reproduced when rho is negative with p < 0.05 and outside
    tolerance.
- id: fig4e-theta-nogo-not-go
  statement: The relation of punishment theta power to the learning bias comes from NoGo learning (rho =
    0.30, p = 0.04) and not from Go learning.
  source: Results, Time-Frequency Plots, paragraph 2; Figure 4E
  quote: which was due to a significant relationship between punishment theta and NoGo learning (ρ = 0.30, p
    = 0.04) but not Go learning
  statistics:
  - about: punishment theta power with NoGo accuracy
    test: Spearman's correlation
    statistic: rho = 0.30
    p: 0.04
    n: 46 DEP participants
  expected:
    quantity: Spearman rho, punishment theta power against NoGo accuracy, DEP group
    value: 0.30
    tolerance: 0.03
  criterion: >-
    Measures and test as in fig4e-theta-learning-bias, for NoGo and Go accuracy apart. Reproduced when
    NoGo has a rho within tolerance with p < 0.05 and Go has p of 0.05 or more; partially reproduced
    when both tests hold with a positive NoGo rho outside tolerance.
- id: delta-learning-null
  statement: Reward delta power is not related to any learning bias in the DEP group.
  source: Results, Time-Frequency Plots, paragraph 2
  quote: There were no significant relationships between reward delta power and any learning bias
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05, n = 46, of power in the
    reward region after reward (fig4e-theta-learning-bias) with Go minus NoGo, NoGo and Go accuracy,
    the three that STEP3_FIGURES.m computes. Reproduced when none is significant.
- id: ctl-power-learning-null
  statement: In the CTL group, feedback power is not significantly correlated with learning.
  source: Results, Time-Frequency Plots, paragraph 2
  quote: nor were there any significant correlations within the CTL group
  criterion: >-
    A claim of absence, judged on two-tailed Spearman correlations at p < 0.05 in the 75 CTL
    participants. The sentence stands in a passage on power and learning, and the matching block of
    STEP3_FIGURES.m takes the group as a variable, so the test is the six correlations of punishment
    theta and reward delta power with Go minus NoGo, NoGo and Go accuracy. Reproduced when none is
    significant. "Any" could also take in the correlations of power with symptoms in CTL; those are
    shown as a variant and do not decide.
- id: sobel-mediation-null
  statement: Punishment theta power does not significantly mediate the relation between anxiety and
    punishment learning (Sobel z = 1.65).
  source: Results, Time-Frequency Plots, paragraph 2; Discussion, Limitations, paragraph 1
  quote: the Sobel test for mediation was nonsignificant ( z = 1.65)
  criterion: >-
    A claim of absence, judged on the Sobel test with the threshold of 1.96 for the absolute z that
    STEP3_FIGURES.m states, n = 46 DEP. The Methods do not describe the test; the code settles it. Two
    linear regressions, of the Go minus NoGo bias on punishment theta power and of the same bias on
    TAI, give slopes A and B with standard errors sA and sB, and z = A B / sqrt(B^2 sA^2 + A^2 sB^2).
    Reproduced when the absolute z is below 1.96. The z is reported beside the paper's 1.65. This is
    not the usual form, which takes the slope of theta power on TAI and the slope of learning on theta
    power with TAI held constant; that form is shown as a variant, for the bias and for NoGo accuracy,
    which the text names.
- id: fig5a-ctl-punishment-pe-source
  statement: In the CTL group, the punishment N2 to P3 response to high against low negative prediction
    errors is localised to dorsal mid-cingulate and supplementary motor areas (Brodmann areas 24, 32
    and 6, extending to 23 and 31).
  source: Results, Source Estimation, paragraph 1; Figure 5A
  quote: In the CTL group, −PE was characterized by increased activity within BAs 24, 32, and 6, extending
    posteriorly into areas 23 and 31.
  data: with_inputs
  criterion: >-
    sLORETA (Pascual-Marqui 2002) with the package's own head model and electrode positions, an outside
    input. For each CTL participant, incorrect-feedback trials are split at the 0.33 and 0.66
    quantiles of the absolute prediction error (STEP2_PROCESS.m; the Methods say tertiles), and the
    test is P3 minus N2 of the high third against P3 minus N2 of the low third, at 376 and 276 ms,
    paired, with subject-wise normalization and 5,000 permutations (Methods, Source Estimation). The
    paper gives no threshold for the maps. The readings are (a) voxels beyond the permutation
    threshold at p < 0.05 corrected; (b) the voxels with the largest statistic without a threshold.
    Reproduced when, under one reading, the increase for high prediction errors includes BAs 24, 32
    and 6; partially reproduced when it includes one or two of them.
  depends_on:
  - model-comparison
- id: fig5a-dep-anxiety-source
  statement: In the DEP group, anxiety correlates positively with estimated source activity after
    punishment in the same mid-cingulate and supplementary motor areas.
  source: Results, Source Estimation, paragraph 1; Figure 5A
  quote: In the DEP group, anxiety was positively correlated with activity in these same areas.
  data: with_inputs
  criterion: >-
    sLORETA as in fig5a-ctl-punishment-pe-source, with the correlation over the 46 DEP participants
    between TAI and the source of the P3 minus N2 punishment ERP (Methods, Source Estimation), 5,000
    permutations. The two readings of the threshold are the same. Reproduced when, under one reading,
    the positive correlations include BAs 24, 32 and 6; partially reproduced when they include one or
    two of them.
- id: fig5b-ctl-reward-pe-source
  statement: In the CTL group, the Rew-P response to high against low positive prediction errors is
    localised to orbitofrontal areas (Brodmann areas 10 and 11).
  source: Results, Source Estimation, paragraph 2; Figure 5B
  quote: In the CTL group, +PE was characterized by increased activation within BAs 10 and 11 ( Figure 5B ),
    suggesting an orbitofrontal generator.
  data: with_inputs
  criterion: >-
    sLORETA and thresholds as in fig5a-ctl-punishment-pe-source, for correct-feedback trials, testing
    the Rew-P (250 to 350 ms) of the high against the low third of positive prediction error (Methods,
    Source Estimation). Reproduced when, under one reading, the increase for high prediction errors
    includes BAs 10 and 11; partially reproduced when it includes one of them.
  depends_on:
  - model-comparison
- id: fig5be-dep-depression-source
  statement: In the DEP group, higher depression scores go with less estimated activity in orbitofrontal
    areas (Brodmann areas 10 and 11) over the time course of the Rew-P.
  source: Results, Source Estimation, paragraph 2; Figure 5B and 5E
  quote: these negative topographic correlations are primarily accounted for by specifically diminished
    activity in BAs 10 and 11, although other broad cortical areas are also differentially involved over
    time
  data: with_inputs
  criterion: >-
    sLORETA and thresholds as in fig5a-ctl-punishment-pe-source, with the correlation over the 46 DEP
    participants between the depression score and the source of the reward ERP, in the Rew-P window
    (250 to 350 ms) and in consecutive 50 ms windows. The Methods count five windows without giving
    their limits and the code makes six, from 200 to 500 ms. The readings are the five from 250 to 500
    ms, as the Results call 250 to 300 ms the earliest used, and the five from 200 to 450 ms.
    Reproduced when, under one reading, negative correlations include BAs 10 and 11 in the Rew-P
    window and in most of the 50 ms windows; partially reproduced when they do in the Rew-P window
    only.
  depends_on:
  - anxiety-depression-correlated
- id: fig5cd-quartile-erps
  statement: Within the DEP group, the most depressed quartile has a blunted reward response across the
    midline compared with the least depressed quartile, with the largest difference at the
    fronto-polar lead FPz.
  source: Results, Source Estimation, paragraph 2; Figure 5C and 5D
  quote: >-
    suggest two features of the response to reward that are affected by depression: (a) an overall
    blunting of the Rew-P across the cortex and (b) a specifically notable diminishment in fronto-polar
    areas
  criterion: >-
    DEP participants at or below the 25% quantile of the depression score against those at or above the
    75% quantile, and their mean correct-feedback ERPs (fig3b-rewp-depression) at the midline channels
    2, 19, 37 and 54 of the 60 (STEP3_FIGURES.m), which are FPz, FCz, CPz and POz in the cap order
    that the code's 19 = FCz and 28 = Cz imply. The paper gives no test and no measure of the
    difference. The readings are (a) the difference of the mean amplitude from 250 to 350 ms; (b) the
    root mean square difference between the two ERPs from 200 to 500 ms, the span the code marks.
    Reproduced when the Rew-P is smaller in the most depressed quartile at all four channels and the
    difference is largest at FPz under one reading; partially reproduced when only one of the two
    holds.
  depends_on:
  - anxiety-depression-correlated
- id: fig5e-topography-over-time
  statement: In the DEP group, the negative correlation between depression and the reward ERP emerges at
    anterior electrodes from 250 to 300 ms and extends to posterior electrodes over time.
  source: Results, Source Estimation, paragraph 2; Figure 5E
  quote: Figure 5E shows how the topography of the Rew-P correlates with depression, with major effects
    emerging anteriorly within the earliest time window of the Rew-P used here (250–300 ms) and
    extending to posterior areas over time.
  criterion: >-
    For each of the 60 channels and each 50 ms window from 200 to 500 ms, the reward ERP
    (fig3b-rewp-depression) averaged over the window, and its two-tailed Spearman correlation with the
    depression score, n = 46, uncorrected p < 0.05 (STEP3_FIGURES.m). The paper gives no measure of
    the shift. As an assumption, it is the mean front-to-back position of the channels with
    significant negative correlations, and "over time" is read as (a) the next window, 300 to 350 ms,
    or (b) any window from 350 to 500 ms. Reproduced when the 250 to 300 ms window has such channels,
    most of them in front of Cz, and the later window under one reading has such channels at or behind
    Cz with a mean position further back; partially reproduced when only the first part holds.
  depends_on:
  - anxiety-depression-correlated
- id: unique-variance-unchanged
  statement: The conclusions on anxiety and depression hold when each score is replaced by its residual
    after accounting for the other, apart from two small exceptions.
  source: Results, Unique Variance, paragraph 1
  quote: All conclusions described in the Results were unchanged (indeed, most were stronger), with the
    exception of two small differences.
  criterion: >-
    Within the DEP group, the residual of a linear regression, with intercept, of the depression score
    on TAI, and of TAI on the depression score (Methods, Statistical Analyses; the regress block of
    STEP3_FIGURES.m). The correlations the paper reports as significant are repeated with the residual
    in place of the score, two-tailed Spearman, n = 46. They are anxiety with the learning bias, with
    NoGo accuracy, with NoGo RT and with FRN-PE coupling, and depression with the Rew-P. Reproduced
    when all five keep their sign with p < 0.05; partially reproduced when three or four do. The
    correlations reported as absent are shown too, and whether each absolute rho is larger than with
    the raw score.
  depends_on:
  - fig2a-anxiety-learning-bias
  - fig2a-anxiety-nogo-learning
  - fig2b-anxiety-nogo-rt
  - fig3c-frn-pe-anxiety
  - fig3b-rewp-depression
- id: unique-variance-exceptions
  statement: With the residual scores, the correlation of anxiety with FRN-PE coupling no longer differs
    from that of depression with Rew-P-PE coupling, and anxiety no longer correlates with theta power
    in the predefined region.
  source: Results, Unique Variance, paragraph 1
  quote: First, the difference in correlations between anxiety and FRN–PE coding and depression and Rew-P–PE
    coding was nonsignificant. Second, Figure 4C did not reveal any significant correlations between
    anxiety and theta power in the tf-ROI.
  criterion: >-
    A claim of absence on two tests, with the residuals of unique-variance-unchanged. First, Meng's test
    of fig3c-frn-pe-anxiety-specific for that pair, at one-tailed p < 0.05, with the correlation
    between the two residuals as the correlation between predictors. Second, the cluster test of
    fig4c-theta-anxiety, at p of 0.05 or less and more than 500 pixels. Reproduced when the first is
    not significant and no kept cluster overlaps the punishment region; partially reproduced when one
    of the two holds. The paper adds that clusters appear at a minimum of 200 pixels or at a p
    threshold of 0.15, and both are shown.
  depends_on:
  - fig3c-frn-pe-anxiety-specific
  - fig4c-theta-anxiety
- id: power-pe-coupling-weaker
  statement: The coupling between single-trial power in the predefined time-frequency regions and
    prediction error gives findings similar to, but weaker than, those of FRN-PE coupling.
  source: Discussion, Limitations, paragraph 1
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
    p-values are reported. STEP3_FIGURES.m keeps only the punishment page of the power coupling when it
    changes its sign, so its reward values repeat the punishment ones; reward coupling is therefore
    computed anew, from STEP2_PROCESS.m, and only reported.
  depends_on:
  - fig3c-frn-pe-anxiety
  - frn-pe-learning-bias
EOF
python tools/claims_check.py claims/cavanagh-2019.yaml paper/10.1162-cpsy_a_00024.txt; grep -n -i 'rather\|—' claims/cavanagh-2019.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open("claims/cavanagh-2019.yaml"))["claims"];ids={x["id"] for x in c}
print(len(c),[sum(k in x for x in c) for k in("quote","inferred","statistics","expected","criterion")],sum(len(x.get("statistics",[])) for x in c))
print([(x["id"],d) for x in c for d in x.get("depends_on",[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/cavanagh-2019.yaml`. It has 49 claims, and the quote checker reports 0 problems. Nothing was committed.

## Text and code read
- **Paper:** the PubMed Central full text (PMC6515849) with Methods, Table 1 and legends. It cites no supplement.
- **Code:** the scripts in PRED+CT accession d006, which the paper names, including the model files and stimulus codes. The folder has no version or commit, so the file dates are recorded.
- **Not opened:** the d006 data folder, the spreadsheets and sLORETA text files that hold subjects' values, and all OpenNeuro files. I read only the dataset's title and README.

## Counts
| Item | Claims |
|---|---|
| Quote | 48 (the other is marked `inferred`, from Table 1) |
| Statistics | 25 (36 tests) |
| Expected values | 17 |
| Criterion | 49 |
| sLORETA claims needing an outside head model (`with_inputs`) | 4 |

## Details left open, with the readings named
- **Depression score:** subscales as item means (the code's plot range supports this) or as sums.
- **Reaction time:** mean or median, over all answered trials or only better choices. The text and code also give the Go/NoGo difference opposite signs, so the direction is judged instead.
- **Unanswered test trials:** left out or counted as wrong.
- **Blink components:** the authors' hand-made list, or the candidates their script proposes.
- **sLORETA maps:** a corrected threshold or the peak voxels; also which five 50 ms windows were used.
- **Descriptive findings with no stated measure:**
  - Two readings each: theta/delta character (4A and 4B), extent of the PE-coupling bars (3C and 3D), size of the quartile difference (5C and 5D), and the later window for the topography shift (5E).
  - The position measure for the 5E shift is my assumption, as is reading "similar" power coupling as the same sign.

## Where the Methods and code disagree
The Methods are followed and the code is a variant for the ERP baseline and the time-frequency region edges. For bad channels, the criterion follows the code, which interpolates only those FASTER flags.

The code settles the Sobel test, which has an unusual form, and Meng's test, which is one-tailed. The usual Sobel form and the two-tailed p are variants.

## Missing from the paper
- **Values:** no rho is given for Figures 4C and 4D, so their signs come from the Discussion. With no PDF available, values printed only inside figures are absent.
- **Behavioural scores:** the script that computed the accuracies and reaction times is not in the code folder.

## End of run

24 turns, 6 minutes, $2.17 at API prices, result: success.
