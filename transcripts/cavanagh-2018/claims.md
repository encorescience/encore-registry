# cavanagh-2018 · claims · run 52940078234

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools | head -50; ls claims | grep -i -E "cavan|singh|brown"; ls papers/datasets | grep cavan; cat papers/datasets/cavanagh-2018.yaml; python tools/claims_check.py --help | head -30
```

**Agent calls Glob**

```json
{
 "pattern": "paper/**"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.clinph.2017.11.023.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -60 claims/cavanagh-2021.yaml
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
[... 393 more lines not kept]
```

**Agent**

The full text and Methods are here, and the text cites no supplement. The paper's code is linked at predictsite.com, so I'll look there next.

**Agent calls Bash**

```bash
cd $TMPDIR && for u in http://www.predictsite.com http://predict.cs.unm.edu http://predict.cs.unm.edu/downloads.php; do echo "== $u"; curl -sSL -m 40 -w '\n%{http_code} %{url_effective}\n' "$u" | sed 's/<[^>]*>/ /g' | grep -v '^\s*$' | head -60; done; cd - >/dev/null; grep -n -i "predict\|code" claims/cavanagh-2019.yaml | head -30
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/cavanagh-2019.yaml; grep -rn "ds003490" papers docs --include=*.yaml --include=*.md | head
```

```
== http://www.predictsite.com
   403 Forbidden 
Request forbidden by administrative rules.
403 http://www.predictsite.com/
== http://predict.cs.unm.edu
     Predict - Home 
    var curimg = 0
    function rotateimages() {
        document.getElementById("slideshow").setAttribute("src", "Banner/" + galleryarray[curimg]);
        curimg = (curimg < galleryarray.length - 1) ? curimg + 1 : 0
    }
    window.onload = function () {
        setInterval("rotateimages()", 2500)
    }
     -->
table {
  max-width: none;
}
#caption {
  size: 12em;
[... 136 more lines not kept]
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
[... 124 more lines not kept]
```

**Agent**

Same site layout as the other Cavanagh paper, so I'll look for this paper's code link.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p site && curl -sSL -m 60 http://predict.cs.unm.edu/downloads.php -o site/dl.html; python3 -I - <<'E'
import re,html,os
s=open('site/dl.html',errors='replace').read()
s=re.sub(r'(?s)<(script|style).*?</\1>','',s)
s=re.sub(r'<a [^>]*href="([^"]*)"[^>]*>',r' [LINK \1] ',s)
rows=re.split(r'(?i)<tr',s)
print(len(rows))
for r in rows:
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',r)))
    if re.search(r'park|oddball|d001|d003|PD ',t,re.I): print('-',t[:900],'\n')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/site && grep -o -i -n '<a [^>]*>\|d001\|window.open([^)]*)\|https\?://[^"'"'"' <>]*' dl.html | sort -u -t: -k2 | head -90; grep -n -A25 'd001' dl.html | head -60
```

```
177:<a href="/">
189:<a href="about.php">
192:<a href="contact.php">
186:<a href="help.php">
453:<a href="http://research.unm.edu/">
457:<a href="https://opendatacommons.org/licenses/pddl/1.0/">
417:d001
366:http://bit.ly/2FauZTt
422:http://bit.ly/2r4JORe
408:http://bit.ly/2rfCkNP
394:http://bit.ly/2rzY6ZY
170:https://ajax.googleapis.com/ajax/libs/jquery/3.1.1/jquery.min.js
338:https://bit.ly/2AIPl9b
352:https://bit.ly/2F11Zwv
296:https://bit.ly/2GNej6D
380:https://bit.ly/2J7BeJc
324:https://bit.ly/2MG4ZHz
310:https://bit.ly/2QkPB4d
282:https://bit.ly/32dsmMS
268:https://bit.ly/3bgqh7h
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site && curl -sSL -m 60 http://bit.ly/2r4JORe -o d001.html -w '%{http_code} %{url_effective} %{size_download}\n'; python3 -I - <<'E'
import re,html
s=open('d001.html',errors='replace').read()
print(html.unescape(re.sub(r'<[^>]*>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',s)))[:1500])
print(set(re.findall(r'data-id="([^"]+)"',s)))
print(re.findall(r'aria-label="([^"]+)"',s)[:80])
E
```

Result: the fetched text is not kept.

**Agent**

A public share link normally sets a guest cookie on its first redirect. My curl call kept no cookies, so I'll open the link again with them on, as a browser would.

**Agent calls Bash**

```bash
cd $TMPDIR/site && curl -sSL -m 60 -c jar -b jar -A 'Mozilla/5.0' http://bit.ly/2r4JORe -o d001.html -w '%{http_code} %{url_effective} %{size_download}\n'; curl -sS -m 30 -I http://bit.ly/2r4JORe | grep -i location; python3 -I - <<'E'
import re
s=open('d001.html',errors='replace').read()
print(re.findall(r'"FileLeafRef": ?"([^"]+)"',s)[:80]); print(s[:300])
E
```

Result: the fetched text is not kept.

**Agent**

The link works as intended for guests. I'll list the folder and open scripts only, no data files.

**Agent calls Bash**

```bash
cd $TMPDIR/site && cat > ../ls.py <<'E'
import subprocess,json,sys,urllib.parse as u
B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu/_api/web/"
def get(p,k):
    q=u.quote(p.replace("'","''"))
    r=subprocess.run(["curl","-sS","-m","60","-b","jar","-A","Mozilla/5.0","-H","Accept: application/json;odata=nometadata",B+f"GetFolderByServerRelativeUrl('{q}')/{k}"],capture_output=True,text=True).stdout
    try: return json.loads(r)["value"]
    except Exception: print("ERR",r[:300]); return []
def walk(p,d=0):
    fs=get(p,"Files"); 
    print("DIR",p,len(fs),"files")
    ext={}
    for f in fs:
        n=f["Name"]
        if n.rsplit(".",1)[-1].lower() in("m","txt","docx","doc","md","pdf","py","r","rtf"): print("   ",n,f["Length"],f["TimeLastModified"])
        else: ext[n.rsplit(".",1)[-1]]=ext.get(n.rsplit(".",1)[-1],0)+1
    print("    other:",ext)
    if d<3:
        for g in get(p,"Folders"): walk(g["ServerRelativeUrl"],d+1)
walk("/personal/jcavanagh_unm_edu/Documents/PD Oddball Data")
E
python3 -I ../ls.py
```

```
DIR /personal/jcavanagh_unm_edu/Documents/PD Oddball Data 78 files
    READ ME.docx 11200 2018-07-19T22:00:33Z
    other: {'mat': 77}
Shell cwd was reset to
```

**Agent**

The share has 77 `.mat` files, which I'm leaving unopened, plus one READ ME and no scripts. The READ ME is documentation for the code link and may say where the code is, so I'll read that.

**Agent calls Bash**

```bash
cd $TMPDIR/site && mkdir -p readme && curl -sS -m 60 -b jar -A 'Mozilla/5.0' "https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu/_api/web/GetFileByServerRelativeUrl('/personal/jcavanagh_unm_edu/Documents/PD%20Oddball%20Data/READ%20ME.docx')/\$value" -o readme/r.docx && python3 -I - <<'E'
import zipfile,re,html
s=zipfile.ZipFile('readme/r.docx').read('word/document.xml').decode()
print(html.unescape(re.sub(r'<[^>]*>','',s.replace('</w:p>','\n'))))
E
cd - >/dev/null
curl -sS -m 40 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{dataset(id:\"ds003490\"){name latestSnapshot{tag readme description{Name DatasetDOI}}}}"}' | python3 -c 'import json,sys;d=json.load(sys.stdin);print(json.dumps(d,indent=1).replace("\\n","\n"))'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/site && file readme/r.docx; python3 -I - <<'E'
import zipfile,re,html
z=zipfile.ZipFile('readme/r.docx')
for n in z.namelist():
    if n.endswith('.xml') and 'document' in n:
        print(n, html.unescape(re.sub(r'<[^>]*>','',z.read(n).decode().replace('</w:p>','\n'))))
E
```

```
readme/r.docx: Microsoft Word 2007+
word/document2.xml ﻿README

All the scripts and metadata for these EEG data are in the Computational Tools folder:  t001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 60,140p claims/cavanagh-2021.yaml; sed -n 1,60p tools/claims_check.py | head -80; python3 - <<'E'
from math import sqrt
from scipy import stats
for t in (1.9,1.56,-.25,-.75): print(t,2*stats.t.sf(abs(t),48))
print(2*stats.t.sf(1.02,24))
for r,n in((.5,25),(.43,24),(.1,25),(.6,25)):
  t=r*sqrt((n-2)/(1-r*r)); print(r,2*stats.t.sf(t,n-2))
print("t crit",stats.t.ppf(.975,24))
E
```

```
Exit code 1
#      grid frequencies inside the band, (b) from the grid frequency nearest the lower edge to the one
#      nearest the upper.
#   E5 growth of the wavelet width from 3 to 10 cycles, (a) in logarithmic steps, (b) in linear steps.
#   E6 sums of squares. The sex groups are unequal and the type is not given. (a) type III, (b) type II.
#
# INCONSISTENCIES IN THE PAPER that bear on the claims.
#   - PRBT direction. The Results report late > early alpha; the Predictions, the Figure 2 legend
#     ("negative" in early trials) and Figure S2 (last minus first, mostly positive) agree. The
#     Abstract and Discussion speak of a decrease or decline in alpha, and the Table 3 note says early
#     > late. The claims follow the Results.
#   - Table 1 gives df 1,51 for the human 5C-CPT, where 55 subjects in two groups give 1,53.
#   - The mouse PLT accuracy test has 13 df (14 mice), while 13 mice are in the EEG analysis.
#   - The mouse PRBT correlation is printed as rho(22), while 20 mice are in the EEG analysis.
#   - Table 2 is titled 2 (sex) * 2 (condition), but the PLT had three probability blocks.
#   - Figure S3G labels the taller human bar high probability, against the text, Table S2 and the low
#     minus high map of S3E. In mice, S3H likewise puts high above low, against the map of S3F. The
#     claims follow the text.
#   - The mouse punishment analysis has 14 mice (text; F(1,12) in Table S1), while its paired t test in
#     Table S2 has 12 df, which is 13 mice.
[... 125 more lines not kept]
```

**Agent**

The scripts are under "Computational Tools: t001" on the site's tools page. I'll find that link next.

**Agent calls Bash**

```bash
cd $TMPDIR/site && curl -sSL -m 40 http://predict.cs.unm.edu -o home.html; grep -o -i 'href=["'"'"'][^"'"'"']*' home.html dl.html | sort -u | grep -v -i 'http.*\(ncbi\|sciencedirect\)' ; for p in tools.php computational.php compute.php computationaltools.php; do curl -sSL -m 20 -o $p.html -w "$p %{http_code} %{size_download}\n" http://predict.cs.unm.edu/$p & done; wait; grep -l t001 *.html; grep -n -i -A14 't001' *.html | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/site && rm -f jar && curl -sSL -m 60 -c jar -b jar -A 'Mozilla/5.0' http://bit.ly/2qs4KTF -o t001.html -w '%{http_code} %{url_effective} %{size_download}\n'; P=$(python3 -I -c "
import re,urllib.parse as u,subprocess
r=subprocess.run(['curl','-sSL','-m','40','-c','jar','-b','jar','-A','Mozilla/5.0','-o','/dev/null','-w','%{url_effective}','http://bit.ly/2qs4KTF'],capture_output=True,text=True).stdout
print(u.parse_qs(u.urlparse(r).query).get('id',[''])[0])"); echo "P=$P"; sed -i "s#^walk(.*#walk(sys.argv[1])#" ../ls.py; python3 -I ../ls.py "$P"
```

Result: the fetched text is not kept.

**Agent**

This is the paper's code. I'll fetch the `.m` files only and leave the xlsx metadata and the mat files alone.

**Agent calls Bash**

```bash
cd $TMPDIR/site && mkdir -p m && B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu/_api/web/GetFileByServerRelativeUrl('/personal/jcavanagh_unm_edu/Documents/PD%20Oddball%20Scripts"
for f in Step1_PreProcess_ODDBALL Step2_Get_Random_Effects_ERPs Step3_Plot_TF_n_ERPs Step4_Prep_For_Classification Step5_Classify Step6_Plot_Classify_Outputs Step7_PCA_and_Laplace_During_Revisions Step8_Classify_WithDecrements CLASSIFY CLASSIFY_DECREMENT Run_Thresh_1D Run_Thresh_2D APPLE_PDDys "Task%20and%20Trigger%20Timing/Rest_With_3AOB"; do curl -sS -m 60 -b jar -A 'Mozilla/5.0' "$B/$f.m')/\$value" -o "m/$(basename "$f").m" & done; wait; wc -c m/*; cat m/Step1* m/Step2* m/Run_Thresh* m/APPLE*
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6fe810c-a51e-4fb9-bc5b-45e574f9877d/tool-results/b8r8zdit1.txt

Preview (first 2KB):
  9864 m/APPLE_PDDys.m
  6846 m/CLASSIFY.m
  2531 m/CLASSIFY_DECREMENT.m
  9555 m/Rest_With_3AOB.m
  1700 m/Run_Thresh_1D.m
  1981 m/Run_Thresh_2D.m
  5370 m/Step1_PreProcess_ODDBALL.m
 12748 m/Step2_Get_Random_Effects_ERPs.m
 32130 m/Step3_Plot_TF_n_ERPs.m
  7565 m/Step4_Prep_For_Classification.m
  1671 m/Step5_Classify.m
  2346 m/Step6_Plot_Classify_Outputs.m
 21715 m/Step7_PCA_and_Laplace_During_Revisions.m
  5193 m/Step8_Classify_WithDecrements.m
121215 total
%% PD Oddball
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && cat Step4* Step5* CLASSIFY.m CLASSIFY_DECREMENT.m Step6* Step8*
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && cat Step3*
```

```
%%
clear all; clc
basepath='Y:\EEG_Data\PDDys\EEG\ODDBALL\';
datalocation=([basepath,'Processed Data\']);   % Data are here
cd(datalocation);

% Matrix for medication randomization (ON=on meds);
load([basepath,'ONOFF_4Oddball.mat']);

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([basepath,'IMPORT_ME']);

PDsx=data(:,1);
CTLsx=data(:,4);

for subj=1:length(PDsx)
    for sessioni=1:3
        if sessioni==1 % PD ON
            temp=ONOFF_4Oddball(find(ONOFF_4Oddball(:,1)==PDsx(subj)),:);
            ONsession=temp(temp(:,3)==1,2); 
[... 670 more lines not kept]
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6fe810c-a51e-4fb9-bc5b-45e574f9877d/tool-results/bmyf2klne.txt

Preview (first 2KB):
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && cat Step7*; grep -n -i "trigger\|rand\|novel\|WaitSecs\|ITI" Rest_With_3AOB.m | head -70
```

```
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
ENDER='_FCz.mat';
% ###################

row=1;
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && sed -n 25,200p Step1*; cat Run_Thresh_1D.m Run_Thresh_2D.m; sed -n 120,175p Rest_With_3AOB.m
```

```
end
                % Get Locs
                locpath=('Y:\Programs\eeglab12_0_2_1b\plugins\dipfit2.2\standard_BESA\standard-10-5-cap385.elp');
                EEG = pop_chanedit(EEG,    'lookup', locpath);
                EEG = eeg_checkset( EEG );
                % Get event types
                for ai=2:length(EEG.event); clear temp; temp=EEG.event(ai).type;
                    if isempty(strmatch('boundary',temp)); TYPES(ai)=str2num(temp(2:end)) ; clear temp; end
                end
                UNIQUE_TYPES=unique(TYPES);
                for ai=1:length(UNIQUE_TYPES); UNIQUE_TYPES_COUNT(ai)=sum(TYPES==UNIQUE_TYPES(ai)); end
                clc; TRIGGERS=[UNIQUE_TYPES;UNIQUE_TYPES_COUNT] % Trigger type, Frequency
                
                % Epoch
                All_STIM={'S200','S201','S202'};
                EEG = pop_epoch( EEG, All_STIM, [-2         2], 'newname', 'Epochs', 'epochinfo', 'yes');
                EEG = eeg_checkset( EEG );
                % Remove X,Y,Z & VEOG
                EEG.VEOG=squeeze(EEG.data(64,:,:));
                EEG.X=squeeze(EEG.data(65,:,:));
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && cat Step2*
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && sed -n 1,330p Step3*
```

```
%%
clear all; clc
addpath('Y:\EEG_Data\PDDys\EEG\ODDBALL\');
addpath(genpath('Y:\Programs\eeglab12_0_2_1b'));
savedir='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';   % Data are here
cd(datalocation);

PDsx=[804 805 806 807 808 809 810 811 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829];
CTLsx=[890 891 892 893 895 896 897 898 899 900 901 902 903 904 905 906 907 909 910 911 912 913 914 8060 8070];

ENDER='_FCz.mat';                  
chani=36; % FCz

for subj=[PDsx,CTLsx]
    for session=1:2
        if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if  1 % ~(exist([num2str(subj),'_',num2str(session),'_PDDys_ODDBALL_ALLTFs.mat'])==2);
                disp(['Oddball ERPs --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
                
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && sed -n '331,$p' Step3*
```

```
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
ENDER='_FCz___1Hz.mat';
% ###################

row=1;
[... 311 more lines not kept]
```

```
DATA=squeeze(mean(SET1-SET2,1));
[H,P,CI,STATS]=ttest2(SET1,SET2);
P(P>=.05)=NaN; P(P<.05)=1; P(isnan(P))=0;
figure; topoplot(DATA,BV_Chanlocs_60,'maplimits',[-3 3],'emarker2', {find(P),'d','k',10,1}); 
title('Trinary  OFF > CTL');
clear SET1 SET2 DATA H P CI STATS;



%% Corrs

site=2; % Fz

ID_off=OFF.ID'; ID_on=ON.ID'; ID_sxs=data(:,1);
if (corr(ID_off,ID_sxs) + corr(ID_on,ID_sxs))~=2, BOOM; end  % Make sure everything is lined up nice and neat.

YrsDx=data(:,10);

ON_Habit=squeeze(mean(ON.TRI.Novelty(:,1,site,topo1:topo2),4)-mean(ON.TRI.Novelty(:,3,site,topo1:topo2),4));
OFF_Habit=squeeze(mean(OFF.TRI.Novelty(:,1,site,topo1:topo2),4)-mean(OFF.TRI.Novelty(:,3,site,topo1:topo2),4));
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/site/m && cat APPLE*
```

```
function [EEG,bad_chans,bad_epochs,bad_ICAs]=APPLE_PDDys(EEG,eeg_chans,ref_chan,Do_ICA,subno,VEOG,session,TASK)
% Algorithmic Pre-Processing Line for EEG
% Intellectual Property of James F Cavanagh   [removed: an e-mail address]    2013
% Developed using eeglab12_0_2_1b [here we're using 14_0_0b] and in the plugins folder include the following:
% FASTER 1.2.3:        http://sourceforge.net/projects/faster/ 
% ADJUST:     http://www.unicog.org/pm/pmwiki.php/MEG/RemovingArtifactsWithADJUST

% ===================
%   MANDATORY INPUT  
% ===================
% EEG        - The eponymous EEGLab array
% eeg_chans  - vector of EEG channels (exclude VEOG, HEOG, anything else here)
% ref_chan   - Call_APPLE should have re-ref'd the data to Fz or FCz     
% Do_ICA     - Do ICAs or not?   
%             
% ====================
% OPTIONAL PARAMETERS
% ====================
% subno     - Subject ID for saving the output jpeg.  Optional - will be set to 0 if empty
% VEOG      - The vector of VEOG stripped from the EEG.data structure for use in ID'ing ICA blinks.
[... 224 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/cavanagh-2018.yaml",
 "content": "# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,\n# \"Diminished EEG habituation to novel events effectively classifies Parkinson's patients\".\n# Data in OPENNEURO:ds003490.\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2026-12-31,\n# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and\n# README text on the archive were read.\n#\n# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text\n# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at\n# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of\n# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results\n# are printed without p values, so the claims that rest on them have no `statistics`.\n#\n# Code read: the paper says \"All data and code for this experiment are available on the PRED+CT\n# website: www.predictsite.com\". Tool t001 there (\"PD Oddball Classification\", http://bit.ly/2qs4KTF, a\n# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:\n# Step1_PreProcess_ODDBALL.m (epochs), APPLE_PDDys.m (artifacts), Step2_Get_Random_Effects_ERPs.m (ERPs,\n# tertiles, wavelets), Step3_Plot_TF_n_ERPs.m (tests, topographies, correlations), Run_Thresh_1D.m and\n# Run_Thresh_2D.m (permutation tests), Step4_Prep_For_Classification.m, Step5_Classify.m, CLASSIFY.m,\n# Step6_Plot_Classify_Outputs.m, Step7_PCA_and_Laplace_During_Revisions.m,\n# Step8_Classify_WithDecrements.m, CLASSIFY_DECREMENT.m, Rest_With_3AOB.m (task). Not opened: the\n# folder's .xlsx and .mat files and the .mat recordings of PRED+CT d001. The archive's README says that\n# the dataset's own code folder also holds \"code to re-create the paper\"; it was not opened.\n# Not in the scripts: the correlations of classifier confidence with years diagnosed (Figures 5C, 6C)\n# and the classification of the first and middle tertiles and of the tertile difference (Figure 6).\n#\n# DATA THE PAPER USED. 25 people with Parkinson's disease (PD; 16 M, 9 F) and 25 controls (CTL) matched\n# one to one by sex and age. PD came twice, seven days apart, once ON medication and once OFF (15 hour\n# withdrawal), 13 of them ON first; CTL came once. Subject numbers in the code: PD 804 to 811 and 813 to\n# 829; CTL 890 to 893, 895 to 907, 909 to 914, 8060 and 8070. Per person: years since diagnosis, UPDRS\n# motor score ON and OFF, levodopa-equivalent dose, MMSE, NAART, BDI, education, and the matched control.\n# Task: three-stimulus auditory oddball, two blocks of 100 trials, 70% standards (440 Hz), 15% targets\n# (660 Hz), 15% novel sounds, 200 ms each; targets counted silently. EEG: 64-channel Brain Vision,\n# 500 Hz, 0.1 to 100 Hz, CPz reference, VEOG, and an accelerometer.\n#\n# SHARED METHODS. The criteria refer to these by letter. Source in brackets.\n#   A Events. Codes S200 target, S201 standard, S202 novel (Step1, Step2). Standard and target tones\n#     sounded 450 ms after their trigger, novel sounds at it, so time zero is trigger + 450 ms for\n#     standards and targets and the trigger for novels (Methods, Auditory Oddball Task; Step2).\n#   B Preprocessing [Methods, EEG Recording; Step1, APPLE_PDDys]. Epochs -2 to 2 s around the trigger;\n#     60 scalp sites kept with CPz re-created (FT9, FT10, TP9 and TP10 are the sites the text calls very\n#     ventral temporal; the code drops them by index); bad channels interpolated, bad epochs rejected,\n#     blink components removed after ICA, average reference. The Methods say \"a conjunction\" of FASTER\n#     and pop_rejchan. The code settles it: channels flagged by either are interpolated (FASTER on\n#     variance and Hurst exponent, z > 3; pop_rejchan with its defaults), epochs are rejected on FASTER\n#     alone (mean deviation, variance, amplitude, z > 3).\n#   C ERPs [Methods; Step2]. 0.1 to 20 Hz filter, baseline -200 to 0 ms from time zero, mean over trials.\n#   D Tertiles [Step2]. A condition's kept trials in order of time, n of them, k = round(n/3); first\n#     third is trials 1 to k, last third trials 2k+1 to n.\n#   E Permutation test over time [Methods, Statistical Analyses; Run_Thresh_1D]. A two-tailed t test at\n#     each sample from 0 to 1500 ms, p <= 0.05; clusters of adjacent samples; cluster mass is the sum of\n#     absolute t; 5000 permutations of the labels, largest mass each time; a cluster is significant when\n#     its mass exceeds the 95th percentile. Two-sample t test for PD against CTL, paired for ON against\n#     OFF. For a single group against zero the code permutes the data with an equal set of zeros;\n#     flipping signs is the standard choice and is shown as a variant.\n#   F Topographies [Methods; Step3]. Mean from 400 to 700 ms per electrode, two-sample t test per\n#     electrode, p < 0.05, no correction.\n#   G Classification [Methods, Pattern Classification; Step4, CLASSIFY]. Preprocessed epochs at 100 Hz,\n#     high-pass 0.1 Hz, baseline as in C; 30 random standards per person; within each matched set (ON,\n#     OFF, CTL) every condition cut to the smallest trial count by random choice; 250 to 1000 ms (76\n#     samples); FFT per trial and electrode, first 50 coefficients, averaged over trials, 60 x 50 = 3000\n#     features. Leave one matched pair out, z-score by the other 24 pairs, linear support vector\n#     machine (fitcsvm defaults, box constraint 1). ON and OFF each against CTL. Accuracy is the average\n#     of sensitivity and specificity (Figure 5 legend).\n#\n# OPEN DETAILS, each with the readings the text allows. Where a criterion lists them each is run.\n#   O1 Blink components. The code removes components chosen by eye, listed by number for the authors' own\n#      ICA, which a new ICA cannot follow. Readings: (a) components whose correlation with the VEOG has\n#      z > 3, or the largest when none has, (b) the same rule on the correlation with a frontopolar\n#      template. Both are in APPLE_PDDys.m. Applies to every EEG claim.\n#   O2 Sign of the change over time. The Methods, the first sentence of \"Habituation to Novel Events\" and\n#      the code (tertile 1 minus tertile 3) give first minus last. The Figure 2 legend gives last minus\n#      first, and only that sign fits the words of the Results (CTL decline, PD \"enhanced ... over time\",\n#      PD \"significantly larger than CTL\"). Claims on direction are judged on the words, so the change is\n#      last minus first; claims on the correlation name both signs.\n#   O3 FFT feature. The Methods say \"power\", the code takes twice the absolute value of the coefficient.\n#      Readings: (a) absolute value, as the code, (b) its square.\n#   O4 Coefficients to Hz. With 76 samples at 100 Hz the coefficients are 1.32 Hz apart, so the first 50\n#      run from 0 Hz past the 50 Hz Nyquist limit, while the text calls them 1 to 50 Hz. The first 50 are\n#      used, as both the Methods and the code say; the author reports the true frequencies.\n#   O5 Confidence. The Methods give the absolute distance from the decision boundary. CLASSIFY.m returns\n#      a signed score. The absolute value is used and the signed one is a variant.\n#   O6 Correlation for Figures 5C and 6C. Not named. Readings: (a) Spearman, as Step3 uses with years\n#      diagnosed, (b) Pearson.\n#   O7 Tertile difference for classification. Readings: (a) mean spectrum of the last third minus that of\n#      the first, (b) spectrum of the trial-by-trial difference of the EEG, (c) spectrum of the\n#      difference of the averaged EEG.\n#   O8 Tertile order for classification. The Methods split the trials by time. In Step4 the trials of a\n#      set that was cut to size are left in shuffled order, so the code's tertiles are not in time order\n#      for those people. Time order is the main result and the code's order a variant. k = floor(n/3),\n#      last third from 2k+1 to the end (Step8).\n#   O9 \"Frontal midline\". No list of electrodes is given. The code reads this site at Fz (Figures 2, 4)\n#      and FCz (Figures 1, 3), and those two are used.\n#\n# WHERE METHODS AND CODE DISAGREE (Methods for the main result, code as a variant):\n#   - P3a: peak from 325 to 375 ms in the Methods, mean from 324 to 376 ms in Step3.\n#   - Wavelet width: 4/(2 pi f) in the Methods, 3 to 10 cycles in 50 logarithmic steps in Step2.\n#   - Permutations of the time-frequency tests: 5000 in the Methods, 1000 in Step3 (Run_Thresh_2D).\n#   - ITPC change, CTL against PD: Step3 runs a paired t test on two separate groups; the text says only\n#     \"t-tests\" between groups, so the two-sample test is the main one.\n#   - Target ERPs: POz in the Figure 1 legend, FCz in the SITES line of Step3.\n#\n# Tolerances are 10% of the reported value unless a criterion gives another reason.\nschema_version: 2\npaper: doi:10.1016/j.clinph.2017.11.023\nclaims:\n- id: table1-groups-matched\n  statement: The PD and control groups are matched in sex (16 men and 9 women each) and do not differ in\n    age, education, parental education, MMSE, premorbid intelligence (NAART) or depression score (BDI).\n  source: Table 1; Methods, Experimental Design, paragraph 2\n  quote: Parkinson’s and control participants did not differ on any measurements of education or\n    premorbid intelligence\n  statistics:\n  - about: age, 69.68 (SD 8.73) against 69.32 (9.58) years\n    test: t test\n    statistic: t(48) = .14\n    p: 0.89\n    n: 25 PD and 25 CTL\n  - about: years of education, 17.24 (2.95) against 16.42 (3.20)\n    test: t test\n    statistic: t(48) = .98\n    p: 0.33\n    n: 25 PD and 25 CTL\n  - about: parents' years of education, 12.98 (3.21) against 12.11 (3.33)\n    test: t test\n    statistic: t(48) = 1.07\n    p: 0.29\n    n: 25 PD and 25 CTL\n  - about: MMSE, 28.68 (1.03) against 28.76 (1.05)\n    test: t test\n    statistic: t(48) = -.27\n    p: 0.79\n    n: 25 PD and 25 CTL\n  - about: NAART, 45.92 (9.29) against 46.80 (7.64)\n    test: t test\n    statistic: t(48) = -.37\n    p: 0.72\n    n: 25 PD and 25 CTL\n  - about: BDI, 7.00 (4.77) against 5.24 (4.74)\n    test: t test\n    statistic: t(48) = 1.31\n    p: 0.20\n    n: 25 PD and 25 CTL\n  expected:\n  - quantity: men in PD\n    value: 16\n    tolerance: 0\n  - quantity: men in CTL\n    value: 16\n    tolerance: 0\n  - quantity: mean age, PD\n    value: 69.68\n    tolerance: 6.968\n    unit: years\n  - quantity: mean age, CTL\n    value: 69.32\n    tolerance: 6.932\n    unit: years\n  criterion: >-\n    A claim of absence, judged on the paper's test, a two-sample t test with 48 degrees of freedom\n    (Table 1) at p < 0.05, for each measure. Reproduced when no measure differs, the counts by sex match\n    exactly (they describe the same participants) and the mean ages are within tolerance. Not\n    reproduced when any test is significant. A measure that is not in the dataset is named in the\n    notes and the rest are judged.\n- id: target-counts-accurate\n  statement: Participants counted the targets accurately. All ON and CTL counts were within one of the\n    true number, and 92% of OFF counts were.\n  source: Results, paragraph 1\n  quote: All participants reported reasonably accurate target counts (ON and CTL were 100% accurate\n    within a range of +/− 1; OFF was 92% accurate in this range)\n  expected:\n  - quantity: ON counts within one of the true number\n    value: 100\n    tolerance: 0\n    unit: percent\n  - quantity: CTL counts within one of the true number\n    value: 100\n    tolerance: 0\n    unit: percent\n  - quantity: OFF counts within one of the true number\n    value: 92\n    tolerance: 4\n    unit: percent\n  criterion: >-\n    Reported counts were taken after each of the two blocks (Methods, Auditory Oddball Task). The\n    paper does not say what the percentage is of. Readings are (a) participants whose counts are\n    within one in both blocks, (b) all blocks, two per participant, (c) participants whose average or\n    total count is within one. Reproduced when all three values match under one reading. The tolerance\n    is zero for the two values of 100% and one participant of 25 for OFF, since these are counts of the\n    same people.\n- id: updrs-no-medication-change\n  statement: UPDRS motor scores did not differ significantly between the ON and OFF sessions (23.36\n    against 24.80).\n  source: Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF\n  quote: UPDRS motor scores did not significantly change between ON and OFF sessions (t(24)=−1.02,\n    p=.32)\n  statistics:\n  - test: paired t test (24 degrees of freedom; the paper prints only t)\n    statistic: t(24) = -1.02\n    p: 0.32\n    n: 25 PD\n  expected:\n  - quantity: mean UPDRS motor score, ON\n    value: 23.36\n    tolerance: 2.336\n  - quantity: mean UPDRS motor score, OFF\n    value: 24.80\n    tolerance: 2.48\n  criterion: >-\n    A claim of absence. Paired t test of the ON against the OFF score over the 25 PD participants, which\n    the 24 degrees of freedom imply, two-tailed at p < 0.05. Reproduced when it is not significant and\n    both means are within tolerance; not reproduced when it is significant.\n- id: years-dx-levodopa-dose\n  statement: Years since diagnosis correlate positively with the daily levodopa-equivalent dose\n    (r = .60).\n  source: Results, paragraph 1\n  quote: Years since diagnosis correlated with daily Levodopa-equivalent dose (r(25)=.60, p=.002)\n  statistics:\n  - test: correlation, printed as r\n    statistic: r(25) = .60\n    p: 0.002\n    n: 25 PD\n  expected:\n    quantity: correlation of years since diagnosis with levodopa-equivalent dose\n    value: 0.60\n    tolerance: 0.06\n  criterion: >-\n    The coefficient is not named. Readings are (a) Pearson, since the paper prints r here and rho for\n    its Spearman correlations, (b) Spearman, as Step3 uses with years diagnosed. Reproduced when under\n    one reading the value is within tolerance and p < 0.05.\n- id: fig1-standard-enhanced-in-pd\n  statement: The late part of the ERP to standard tones at FCz is larger in the PD group than in\n    controls, both ON and OFF medication.\n  source: Results, ERPs, paragraph 1; Figure 1, standard panel\n  quote: the brain response to standard tones was enhanced in the PD group (ON or OFF) vs. the CTL group\n    over much of the late duration of the event\n  criterion: >-\n    Shared methods A, B, C and E, on the standard ERP at FCz (Figure 1 legend), ON against CTL and OFF\n    against CTL. Reproduced when each contrast has at least one significant cluster with PD larger that\n    lies at least partly in the 400 to 700 ms range the paper marks for the late effect (Figure 1\n    legend). Partially reproduced when only one contrast has. The extent of every cluster is given, as\n    \"much of\" the late duration has no number. Open detail O1.\n- id: fig1-novel-enhanced-on\n  statement: The ERP to novel sounds at FCz is significantly larger ON medication than in controls. OFF\n    medication there is a similar trend that is not significant.\n  source: Results, ERPs, paragraph 1; Figure 1, novel panel\n  quote: novel trials were specifically enhanced in the ON vs. CTL contrast (OFF vs. CTL had a similar\n    trend, but with lower statistical power)\n  criterion: >-\n    Shared methods A, B, C and E, on the novel ERP at FCz (Figure 1 legend). Reproduced when ON against\n    CTL has a significant cluster with ON larger, and OFF against CTL has none but its mean difference\n    over the time of the ON cluster has the same sign. Partially reproduced when the ON contrast holds\n    and OFF is also significant or has the opposite sign. Open detail O1.\n- id: fig1-topography-frontal-midline\n  statement: In the 400 to 700 ms range the PD group has larger activity than controls at frontal midline\n    electrodes, whatever the stimulus condition or the medication state.\n  source: Results, ERPs, paragraph 1; Figure 1, topographic plots\n  quote: Topographical plots revealed a common pattern of comparatively enhanced frontal midline activity\n    in the PD group regardless of condition or medication status\n  criterion: >-\n    Shared methods A, B, C and F, for the six contrasts of ON and OFF against CTL in the standard, target\n    and novel conditions, read at Fz and FCz (O9). Reproduced when the difference at both sites is\n    positive in all six and is significant at one of the sites in at least one condition for each\n    medication state. Partially reproduced when it is positive in at least four and significant in at\n    least one. The paper gives no rule for a \"common pattern\"; this one follows its words, and the t\n    value at both sites in every contrast is reported. Open detail O1.\n- id: p3a-trend-larger-in-pd\n  statement: With the standard 0.1 Hz high-pass filter, the P3a at FCz tends to be larger in PD than in\n    controls, without reaching significance (ON t(48) = 1.90, OFF t(48) = 1.56).\n  source: Results, ERPs, paragraph 2\n  quote: the P3a component trended towards being larger in the PD group than the CTL group at the FCz\n    electrode (ON vs. CTL... t(48)=1.90, p=.06; OFF vs. CTL... t(48)=1.56, p=.13)\n  statistics:\n  - about: ON against CTL\n    test: t test\n    statistic: t(48) = 1.90\n    p: 0.06\n    n: 25 PD and 25 CTL\n  - about: OFF against CTL\n    test: t test\n    statistic: t(48) = 1.56\n    p: 0.13\n    n: 25 PD and 25 CTL\n  criterion: >-\n    Shared methods A, B and C. The P3a is the peak from 325 to 375 ms at FCz in the novelty condition\n    (Methods, EEG Recording and Preprocessing, paragraph 2), taken as the maximum of each person's ERP in\n    the window; two-sample t tests, two-tailed. The code's measure, the mean from 324 to 376 ms, is\n    shown as a variant. Reproduced when PD is larger in both contrasts and neither has p < 0.05.\n    Partially reproduced when PD is larger in both and one or both are significant, or when PD is larger\n    in one contrast only. The t values are compared with the paper's in the notes. Open detail O1.\n- id: p3a-highpass-1hz-reverses-trend\n  statement: When the data are high-pass filtered at 1 Hz the P3a trend reverses, with PD no longer larger\n    than controls (ON t(48) = -.25, OFF t(48) = -.75).\n  source: Results, ERPs, paragraph 2\n  quote: high-pass filtering the data at 1 Hz (as in Solís-Vivanco et al., 2015 ) removes this shift and\n    reverses these trends (ON vs. CTL... t(48)=−.25, p=.81, OFF vs. CTL t(48)=−.75, p=.46)\n  statistics:\n  - about: ON against CTL, 1 Hz high-pass\n    test: t test\n    statistic: t(48) = -.25\n    p: 0.81\n    n: 25 PD and 25 CTL\n  - about: OFF against CTL, 1 Hz high-pass\n    test: t test\n    statistic: t(48) = -.75\n    p: 0.46\n    n: 25 PD and 25 CTL\n  depends_on:\n  - p3a-trend-larger-in-pd\n  criterion: >-\n    The measure and test of p3a-trend-larger-in-pd, with the 0.1 Hz high-pass filter replaced by one at\n    1 Hz (Results; Step3 loads files so filtered). The scripts make those files by the same filter step\n    of Step2 (eegfiltfft) with the cutoff changed. Reproduced when PD is smaller than CTL in both\n    contrasts and neither has p < 0.05. Partially reproduced when the difference becomes negative in one\n    contrast only, or when both t values fall but stay positive. Open detail O1.\n- id: no-on-off-eeg-differences\n  statement: No statistical contrast of EEG activity differed between the ON and OFF medication sessions.\n  source: Methods, Statistical Analyses\n  quote: there were no ON vs. OFF differences in any statistical contrasts of EEG activities\n  criterion: >-\n    A claim of absence, judged on the paper's test, shared method E with a paired t test (Step3). The\n    contrasts are those the scripts run for ON against OFF, the standard and novel ERPs at FCz, the\n    target ERP at POz (Figure 1 legend), and the change over novel trials at Fz, as voltage and with\n    the surface Laplacian (Step3, Step7). Reproduced when none has a significant cluster, not reproduced\n    when any has. The largest cluster mass and its threshold are given for each. Open detail O1.\n- id: fig2a-controls-habituate\n  statement: In controls the ERP to novel sounds at Fz becomes smaller from the first to the last third\n    of novel trials, from about 400 to 700 ms.\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2A\n  quote: Figure 2a shows how control participants had a diminishment in ERP amplitudes from ~400 to 700\n    ms, demonstrating a change to novel sounds over time\n  criterion: >-\n    Shared methods A to D, at Fz (Figure 2 legend). The change is tested against zero in the control\n    group with shared method E for a single group. Reproduced when a significant cluster overlaps 400 to\n    700 ms with the last third lower than the first. Partially reproduced when a significant cluster\n    overlaps that range with the opposite sign (O2: the code plots first minus last, so the paper's sign\n    is in doubt), or when no cluster survives but the mean over 400 to 700 ms is lower in the last third\n    at p < 0.05 by a one-sample t test. Open details O1 and O2.\n- id: fig2a-on-sensitization\n  statement: ON medication, the ERP to novel sounds at Fz becomes larger over the task, from about 700 to\n    900 ms.\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2A\n  quote: >-\n    The PD group actually had enhanced activity over time (ON: ~700 to 900 ms)\n  criterion: >-\n    The measure and single-group test of fig2a-controls-habituate, in the ON sessions. Reproduced when a\n    significant cluster overlaps 700 to 900 ms with the last third higher than the first. Partially\n    reproduced when such a cluster has the opposite sign (O2), or when no cluster survives but the mean\n    over 700 to 900 ms is higher in the last third at p < 0.05 by a one-sample t test. Whether the OFF\n    sessions have a significant cluster is reported; the legend marks bars for ON and CTL only. Open\n    details O1 and O2.\n- id: fig2a-pd-ctl-change-differs\n  statement: The change of the novel ERP over trials differs between PD and controls. It is significantly\n    larger (less habituation) both ON and OFF medication, particularly over mid-frontal electrodes.\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2A\n  quote: both ON and OFF conditions were significantly larger than CTL, particularly over mid-frontal\n    electrodes\n  criterion: >-\n    Shared methods A to E. The change, last third minus first third, at Fz (Figure 2 legend), ON against\n    CTL and OFF against CTL. Reproduced when both contrasts have a significant cluster after time zero\n    with PD larger, and the 400 to 700 ms topography (method F) is significant at Fz or FCz (O9) in both.\n    Partially reproduced when that holds for one contrast, or when both have significant clusters with\n    the opposite sign (O2: the group difference would be there, but against the paper's description).\n    Open details O1 and O2.\n- id: fig2b-laplacian-frontal-midline\n  statement: After a surface Laplacian spatial filter, the group difference in the change over novel\n    trials is still found over the frontal midline, so it is local to that area.\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2B\n  quote: A Laplacian spatial filter verified that these responses were specific to frontal midline areas\n  depends_on:\n  - fig2a-pd-ctl-change-differs\n  criterion: >-\n    The surface Laplacian of Perrin's spherical splines (laplacian_perrinX.m, default order, smoothing\n    1e-6, Step7) applied to the tertile ERPs, then the change as in fig2a-pd-ctl-change-differs. The paper\n    names no test for \"specific\". Readings are (a) the time courses at Fz have a significant cluster for\n    PD against CTL (method E, as Step7 runs), (b) the 400 to 700 ms map (method F) is significant at Fz or\n    FCz. Reproduced when, for both ON and OFF, the PD minus CTL difference has the sign found in\n    fig2a-pd-ctl-change-differs and is significant under (a) or (b). Partially reproduced when that holds\n    for one medication state. The number and names of all significant electrodes are reported. Open\n    details O1, O2 and O9.\n- id: fig2c-off-habituation-years-dx\n  statement: OFF medication, the change of the novel ERP over trials (400 to 700 ms) correlates with years\n    since diagnosis (rho = .50), also without the outlier (rho = .43).\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2C\n  quote: This specific measure of habituation (400 to 700 ms) correlated with years since diagnosis, but\n    only in the OFF group (rho=.50, p=.01; without outlier rho=.43, p=.04)\n  statistics:\n  - about: OFF, all patients\n    test: Spearman correlation\n    statistic: rho = .50\n    p: 0.01\n    n: 25 PD\n  - about: OFF, without the outlier\n    test: Spearman correlation\n    statistic: rho = .43\n    p: 0.04\n    n: 24 PD\n  expected:\n  - quantity: Spearman rho, OFF change with years since diagnosis\n    value: 0.50\n    tolerance: 0.05\n  - quantity: Spearman rho without the outlier\n    value: 0.43\n    tolerance: 0.043\n  criterion: >-\n    Shared methods A to D. The change at Fz averaged from 400 to 700 ms, against years since diagnosis,\n    Spearman (Step3). The outlier is the patient with the most years since diagnosis (Step3). The sign of\n    the change is open (O2). Readings are (a) first minus last third (Methods and code), (b) last minus\n    first (Figure 2 legend). Reproduced when under one reading both values are within tolerance and have\n    p < 0.05. Partially reproduced when under one reading the correlation over all patients is positive\n    with p < 0.05 but a value is out of tolerance or the test without the outlier fails. The notes say\n    which sign gives the positive correlation, and whether under it more years mean less habituation.\n    Open details O1 and O2.\n- id: fig2c-on-no-correlation\n  statement: ON medication, the change of the novel ERP over trials does not correlate with years since\n    diagnosis (rho = .10).\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2C\n  quote: correlated with years since diagnosis, but only in the OFF group (rho=.50, p=.01; without\n    outlier rho=.43, p=.04) and not in the ON group (rho=.10, p=.63)\n  statistics:\n  - test: Spearman correlation\n    statistic: rho = .10\n    p: 0.63\n    n: 25 PD\n  criterion: >-\n    A claim of absence, judged on the paper's test, the Spearman correlation of\n    fig2c-off-habituation-years-dx in the ON sessions with all 25 patients. Reproduced when p >= 0.05, not\n    reproduced when p < 0.05. The sign of the change (O2) does not alter the p value. The value is\n    reported against the paper's .10. Open detail O1.\n- id: fig2c-off-correlation-frontal-midline\n  statement: The positive correlation of the change over novel trials with years since diagnosis in the\n    OFF sessions is specific to frontal midline sites.\n  source: Results, Habituation to Novel Events, paragraph 1; Figure 2C, topographic plots\n  quote: This positive correlation in the OFF group was specific to frontal midline sites\n  depends_on:\n  - fig2c-off-habituation-years-dx\n  criterion: >-\n    The Spearman correlation of fig2c-off-habituation-years-dx at each of the 60 electrodes, p < 0.05\n    without correction (Step3), with the sign of the change that makes the correlation at Fz positive.\n    The paper gives no rule for \"specific\". Readings are (a) the electrode with the highest rho is Fz or\n    FCz (O9), (b) Fz or FCz is significant and every electrode with a significant positive correlation is\n    on the midline or next to it over frontal and central sites. Reproduced when one reading holds,\n    partially reproduced when Fz or FCz is significant but neither reading holds. All significant\n    electrodes are listed. Open details O1 and O2.\n- id: habituation-novel-only\n  statement: The change over trials for standards and for targets is not significant in any group and does\n    not differ between groups.\n  source: Results, Habituation to Novel Events, paragraph 1\n  quote: No statistical contrasts for habituation to standard or target conditions were significantly\n    different than chance or different between groups, as expected\n  criterion: >-\n    A claim of absence, judged on the paper's test, shared method E, on the last third minus the first\n    third of standards and of targets (methods A to D). For each condition, ON, OFF and CTL against zero,\n    and ON and OFF against CTL. The electrode is not given and the scripts do not run these tests.\n    Readings are (a) Fz for both, as for novels in Figure 2A, (b) the electrodes of Figure 1, FCz for\n    standards and POz for targets. The outcome is the one both give. Reproduced when no contrast has a\n    significant cluster, not reproduced when any has; if the readings differ, (a) is the better\n    supported, as the sentence belongs to the analysis of Figure 2. Open detail O1.\n- id: fig3a-novel-low-frequency-itpc\n  statement: The response to novel sounds at FCz is characterized by inter-trial phase consistency at\n    about 2 to 4 Hz.\n  source: Results, Habituation to Novel Events, paragraph 2; Figure 3A\n  quote: At the FCz electrode, novelty conditions were represented by ~2-4 Hz phase consistency\n  criterion: >-\n    Shared methods A and B. Inter-trial phase consistency (ITPC) at FCz over all novel trials, from complex\n    Morlet wavelets at 50 logarithmically spaced frequencies from 1 to 50 Hz with width 4/(2 pi f)\n    (Methods, EEG Recording and Preprocessing, paragraph 3), on data without the 0.1 to 20 Hz filter\n    (Step2). The code's width of 3 to 10 cycles is a variant. The group is not stated in the legend;\n    readings are (a) controls, as Step3 plots, (b) all sessions together. Reproduced when the maximum of\n    the mean ITPC from 0 to 1500 ms lies between 1.8 and 4.4 Hz (the range widened by 10%). Partially\n    reproduced when the maximum lies outside but the mean ITPC over 2 to 4 Hz is more than half of it.\n    Open detail O1.\n- id: fig3b-controls-itpc-declines\n  statement: In controls, phase consistency to novel sounds is significantly greater in the first third of\n    trials than in the last third.\n  source: Results, Habituation to Novel Events, paragraph 2; Figure 3B\n  quote: This response was larger in the first 1/3 than the last 1/3 of trials in the CTL group\n  criterion: >-\n    ITPC as in fig3a-novel-low-frequency-itpc, for the first and last thirds (method D). Paired t test at\n    each frequency and time from 0 to 1500 ms, p <= 0.05, clusters in two dimensions, mass the sum of\n    absolute t, against the 95th percentile of the largest mass over 5000 permutations (Methods,\n    Statistical Analyses; Run_Thresh_2D, which uses 1000). Reproduced when a significant cluster with the\n    first third higher includes part of the 2 to 4 Hz band. Partially reproduced when a point in that\n    band has p <= 0.05 with the first third higher but no cluster survives. The number of trials in each\n    third is reported, as ITPC depends on it. Open detail O1.\n- id: fig3b-pd-itpc-no-change\n  statement: In the PD group phase consistency to novel sounds does not change significantly over trials,\n    either ON or OFF medication.\n  source: Results, Habituation to Novel Events, paragraph 2; Figure 3 legend, B\n  quote: There was no significant change over time in the ON or OFF groups\n  criterion: >-\n    A claim of absence, judged on the paper's test, that of fig3b-controls-itpc-declines, in the ON and in\n    the OFF sessions. Reproduced when neither has a significant cluster, not reproduced when either has.\n    The largest cluster and its threshold are given for each. Open detail O1.\n- id: fig3c-ctl-off-itpc-change\n  statement: The decline of phase consistency over novel trials is significantly greater in controls than\n    in PD OFF medication.\n  source: Results, Habituation to Novel Events, paragraph 2; Figure 3C\n  quote: the change over time was significantly different between CTL and OFF groups\n  criterion: >-\n    First third minus last third of the ITPC of fig3b-controls-itpc-declines, CTL against OFF, with the\n    two-dimensional permutation test and a two-sample t test. The code's paired t test between these\n    separate groups is a variant. Reproduced when a significant cluster with CTL higher includes part of\n    the 2 to 4 Hz band. Partially reproduced when a point in that band has p <= 0.05 with CTL higher but\n    no cluster survives. Open detail O1.\n- id: fig3d-ctl-on-itpc-uncorrected\n  statement: The decline of phase consistency over novel trials is also greater in controls than in PD ON\n    medication, but this contrast does not survive correction for multiple comparisons.\n  source: Results, Habituation to Novel Events, paragraph 2; Figure 3D\n  quote: While this contrast was also different between CTL and ON groups, this latter contrast did not\n    survive multiple comparisons correction\n  criterion: >-\n    The test of fig3c-ctl-off-itpc-change, CTL against ON. Reproduced when points in the 2 to 4 Hz band\n    have p <= 0.05 with CTL higher before correction and no cluster survives it. Partially reproduced when\n    the contrast also survives correction with CTL higher. Not reproduced when no point in the band has\n    p <= 0.05 with CTL higher. Open detail O1.\n- id: fig4ab-pca-factors\n  statement: A temporal PCA of the novel ERPs with seven promax-rotated factors gives three factors in the\n    time ranges of interest, one like the P3a (P3a time range, frontal midline maximum), one like the\n    P3b (parietal midline maximum) and one late factor with a frontal midline maximum that may be the\n    novelty P3.\n  source: Results, Principal Components Analysis; Figure 4A and 4B\n  quote: >-\n    Three temporal factors (TFs) stood out in the time ranges of interest: TF1 appears to reflect the P3a\n    component; TF2 appears to reflect the P3b component, and TF6 may reflect the novelty P3 (nP3) component\n  criterion: >-\n    Shared methods A to C. Novel ERPs from -500 to 1500 ms (1001 samples) of 25 CTL, 25 ON and 25 OFF at 60\n    electrodes, 4500 rows, each detrended and mean centred; PCA on the covariance over time; seven\n    factors kept, promax rotation; loadings multiplied by the standard deviation of the data at each\n    sample; each factor's ERP is the ERP times its scaled loading (Methods, EEG Recording and\n    Preprocessing, paragraph 2; Step7). Maps are the mean over the three sets at the time the factor's ERP\n    peaks, at Fz for the frontal factors and Pz for the parietal one (Step7). Factors are matched by\n    latency and map, not by number. The paper gives no rule for the match. Readings of the P3a time range\n    are (a) the loading peaks within 325 to 375 ms, (b) the loading there is at least half its maximum.\n    Reproduced when three different factors are found, one in the P3a range whose map is largest at Fz,\n    FCz or Cz, one that peaks later with its map largest at a parietal midline site (CPz, Pz or POz),\n    and one that peaks after the first, and before the parietal one as the Results say, with its map\n    largest at Fz, FCz or Cz. Partially reproduced when two of the three are found, or all three in\n    another order. Open detail O1.\n- id: fig4c-habituation-not-one-component\n  statement: The group difference in the change over novel trials is seen in both the P3b-like and the\n    novelty-P3-like factors, so it is not specific to one ERP component.\n  source: Results, Principal Components Analysis; Figure 4C\n  quote: the previously observed pattern of results is observed for both TF2 and TF6, suggesting that this\n    altered brain dynamic is not specific to a specific ERP component\n  depends_on:\n  - fig4ab-pca-factors\n  - fig2a-pd-ctl-change-differs\n  criterion: >-\n    The scaled loadings of the two later factors of fig4ab-pca-factors applied to the mean-centred ERPs of\n    the first and last thirds of novel trials (Step7), the change averaged from 400 to 700 ms, two-sample\n    t tests of ON and OFF against CTL at Fz and FCz, p < 0.05 without correction (Figure 4C; Step7; O9).\n    Reproduced when for both factors the PD minus CTL difference has the sign found in\n    fig2a-pd-ctl-change-differs in both medication states and is significant at one of the sites in at\n    least one state. Partially reproduced when that holds for one of the two factors. The same test on the\n    P3a-like factor is reported. Open details O1 and O2.\n- id: fig5b-max-accuracy\n  statement: The classifier separates PD from controls with a maximum total accuracy of 82%, for OFF\n    medication against controls in the novelty condition.\n  source: Results, Pattern Classification, paragraph 1; Figure 5B\n  quote: Maximal total accuracy was 82% (OFF vs. CTL in the novelty condition)\n  expected:\n    quantity: total accuracy, OFF against CTL, novelty condition\n    value: 82\n    tolerance: 8.2\n    unit: percent\n  criterion: >-\n    Shared methods A, B and G. The FFT feature has two readings (O3). Reproduced when the accuracy is\n    within tolerance under one reading. The notes say whether OFF novelty is the highest of the six\n    contrasts of medication state and condition, and give sensitivity and specificity. A binomial test of\n    the accuracy against 50% is shown for reference; the paper reports none. Trials are chosen at random,\n    so the range over seeds matters. Open details O1, O3 and O4.\n- id: fig5a-novelty-best-condition\n  statement: The novelty condition separates PD from controls better than the standard and target\n    conditions, and does so to a similar degree ON and OFF medication.\n  source: Results, Pattern Classification, paragraph 1; Figure 5A and 5B\n  quote: The novelty condition maximally dissociated the PD group from the CTL group; ON and OFF groups\n    were similarly dissociated\n  criterion: >-\n    Accuracies as in fig5b-max-accuracy for the standard, target and novelty conditions, ON and OFF each\n    against CTL. The paper runs no test between accuracies. Reproduced when novelty has the highest\n    accuracy in both medication states and its ON and OFF accuracies differ by no more than 8.2 points\n    (10% of the reported 82%, as \"similarly\" has no number). Partially reproduced when novelty is highest\n    in one state, or in both with a larger difference. When the FFT readings (O3) differ, (a) is the\n    better supported, being the code's. Open details O1, O3 and O4.\n- id: fig5c-confidence-years-dx-on-only\n  statement: The confidence of the classifier correlates with years since diagnosis for patients ON\n    medication and not for patients OFF medication.\n  source: Results, Pattern Classification, paragraph 1; Figure 5C\n  quote: SVM confidence significantly correlated with years since diagnosis for patients ON but not OFF\n    medication\n  depends_on:\n  - fig5b-max-accuracy\n  criterion: >-\n    Confidence is the absolute distance of the held-out patient from the decision boundary (Methods, Pattern\n    Classification, paragraph 3; O5), from the classifiers of fig5a-novelty-best-condition, correlated over\n    the 25 patients with years since diagnosis at p < 0.05. The correlation is not named (O6, Spearman or\n    Pearson), and the text does not say in which condition it holds. Readings of the condition are (a)\n    novelty, (b) at least one of the three, as Figure 5C shows each. Reproduced when under one reading of\n    each ON has a significant positive correlation and OFF has none in the same condition or conditions.\n    Partially reproduced when ON is significant and OFF is too. The result without the patient with the\n    most years since diagnosis is reported. Open details O1, O3, O5 and O6.\n- id: fig6b-tertiles-lower-difference-lowest\n  statement: Classification from thirds of the novel trials is slightly less accurate than from all novel\n    trials, and classification from the difference between the last and first thirds is the least\n    accurate.\n  source: Results, Pattern Classification, paragraph 2; Figure 6A and 6B\n  quote: the tertiles had slightly lower success in dissociating groups and the difference measure had the\n    most modest effects\n  depends_on:\n  - fig5b-max-accuracy\n  criterion: >-\n    Accuracies as in fig5b-max-accuracy with the features taken from the first, middle and last thirds of\n    the matched novel trials (O8) and from the difference between the last and first (O7, three readings),\n    ON and OFF each against CTL. The paper runs no test. Reproduced when, in the mean over ON and OFF, the\n    three thirds together are below the full novelty accuracy and the difference measure is below each\n    third. Partially reproduced when one of the two parts holds. The eight values are given. The outcome\n    is the one the readings of O7 give; if they differ, (a) is the better supported, as the Methods take\n    the difference between sets and the features are spectra. Open details O1, O3, O7 and O8.\n- id: fig6b-accuracy-increases-over-tertiles\n  statement: Total accuracy of classification increases from the first to the last third of the novel\n    trials.\n  source: Figure 6 legend, B\n  quote: Total accuracy in classification increased over tertiles, commensurate with the hypothesis that\n    lack of habituation maximally discriminates groups\n  criterion: >-\n    The accuracies of the three thirds in fig6b-tertiles-lower-difference-lowest. The paper runs no test.\n    Readings are (a) for ON and OFF each, (b) for the mean of the two. Reproduced when under one reading\n    the last third is higher than the first and the middle third is not outside the range of the two.\n    Partially reproduced when the last is higher than the first in one medication state only. Open details\n    O1, O3 and O8.\n- id: fig6c-off-correlation-grows\n  statement: OFF medication, the correlation between classifier confidence and years since diagnosis\n    increases over the thirds of the novel trials and is also present for the difference between the\n    last and first thirds.\n  source: Results, Pattern Classification, paragraph 2; Figure 6C and its legend\n  quote: The OFF group showed an expected pattern of increasing correlation as time elapses\n  depends_on:\n  - fig6b-tertiles-lower-difference-lowest\n  criterion: >-\n    Confidence as in fig5c-confidence-years-dx-on-only, for the classifiers of the first, middle and last\n    thirds and of the difference measure, OFF against CTL. The text gives no test of the increase.\n    Reproduced when the correlation rises from first to middle to last and is positive for the last third\n    and for the difference. Partially reproduced when the last third is higher than the first without a\n    steady rise, or when the difference measure does not follow. The p value of each correlation is given,\n    and the readings of O6 and O7 are each run. Open details O1, O3, O5, O6, O7 and O8.\n- id: fig6c-on-correlation-falls\n  statement: ON medication, the correlation between classifier confidence and years since diagnosis shows\n    the opposite pattern, decreasing over the thirds of the novel trials.\n  source: Results, Pattern Classification, paragraph 2; Figure 6C\n  quote: Unexpectedly, the ON group showed the opposite pattern over trials\n  depends_on:\n  - fig6b-tertiles-lower-difference-lowest\n  criterion: >-\n    The correlations of fig6c-off-correlation-grows for ON against CTL. Reproduced when the correlation\n    falls from first to middle to last. Partially reproduced when the last third is lower than the first\n    without a steady fall. The p value of each correlation and the value for the difference measure are\n    given. Open details O1, O3, O5, O6 and O8.\n- id: fig7-about-thirty-features\n  statement: Iterative removal reduces the 3000 classification features to about 1%, with a median of just\n    above 30 features kept.\n  source: Results, Pattern Classification, paragraph 3; Figure 7 legend\n  quote: Each iterative procedure reduced the feature set to around 1% of the size (the median number of\n    retained features was just above 30)\n  depends_on:\n  - fig5b-max-accuracy\n  expected:\n    quantity: median number of retained features\n    value: 30\n    tolerance: 5\n    unit: features\n  criterion: >-\n    For each of four contrasts, OFF and ON against CTL with all novel trials and with the last third only\n    (Step8), features are removed one at a time in random order, and a feature is put back when the\n    leave-one-pair-out accuracy without it falls below 95% of the accuracy with all 3000 (Methods, Pattern\n    Classification, paragraph 4; Step8, which takes the 5% as a ratio). The Methods can also be read as 5\n    percentage points. Repeated 50 times per contrast. Readings of the median are (a) over the 50\n    repeats of each contrast, (b) over all 200. Reproduced when the value is within tolerance, under (a)\n    in all four contrasts or under (b). Partially reproduced when it is within tolerance in some\n    contrasts. The tolerance is wider than 10% because the paper gives \"just above 30\" and \"~30\" and not\n    a number. The full procedure is 600,000 cross-validations; fewer repeats are a deviation to be\n    stated. Open details O1, O3 and O8.\n- id: fig7-delta-most-discriminating\n  statement: The delta band holds the most discriminating features.\n  source: Results, Pattern Classification, paragraph 3; Figure 7\n  quote: As predicted, the delta band was the most discriminating frequency band\n  depends_on:\n  - fig7-about-thirty-features\n  criterion: >-\n    The proportion of repeats in which a feature is kept, averaged over electrodes and the coefficients of\n    each band, for each contrast of fig7-about-thirty-features. The bands are coefficients 1 to 4 delta, 5\n    to 8 theta, 9 to 12 alpha, 13 to 30 beta and 31 to 50 gamma (Step8), which the Methods call 0 to 3, 4\n    to 7, 8 to 11, 12 to 29 and 30 to 49 Hz. Bands by true frequency (O4) are a variant. Reproduced when\n    delta has the highest mean in all four contrasts, partially reproduced when in two or three. Open\n    details O1, O3, O4 and O8.\n- id: fig7-midline-features\n  statement: The retained features are somewhat widespread over the scalp, with frontal, central and\n    parietal midline areas heavily represented.\n  source: Results, Pattern Classification, paragraph 3; Figure 7, topographic plots\n  quote: Topographical features were somewhat widespread, but the frontal, central, and parietal midline\n    areas were heavily represented\n  depends_on:\n  - fig7-about-thirty-features\n  criterion: >-\n    The delta-band map of fig7-delta-most-discriminating for each contrast (the Figure 7 legend places the\n    features \"primarily in the delta band over midline areas\"). The paper names neither the electrodes nor\n    a test. The midline sites are read as Fz, FCz, Cz, CPz, Pz and POz. Reproduced when their mean\n    retention is higher than that of the other electrodes in all four contrasts, partially reproduced\n    when in two or three. Fz, Cz and Pz are given one by one, so that frontal, central and parietal areas\n    can each be seen. Open details O1, O3 and O8.\n"
}
```

```
File created successfully at: claims/cavanagh-2018.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/cavanagh-2018.yaml paper/10.1016-j.clinph.2017.11.023.txt; grep -n -i "rather\|—\|–" claims/cavanagh-2018.yaml; python3 -c "
import yaml;c=yaml.safe_load(open('claims/cavanagh-2018.yaml'))['claims'];print(len(c),[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Two small corrections: quote the P3a sentences in full, since my ellipsis only hid a colon, and mark the dropped electrode names as my inference from the code's channel indices.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/cavanagh-2018.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""  quote: the P3a component trended towards being larger in the PD group than the CTL group at the FCz
    electrode (ON vs. CTL... t(48)=1.90, p=.06; OFF vs. CTL... t(48)=1.56, p=.13)""","""  quote: >-
    the P3a component trended towards being larger in the PD group than the CTL group at the FCz
    electrode (ON vs. CTL: t(48)=1.90, p=.06; OFF vs. CTL: t(48)=1.56, p=.13)""")
r("""  quote: high-pass filtering the data at 1 Hz (as in Solís-Vivanco et al., 2015 ) removes this shift and
    reverses these trends (ON vs. CTL... t(48)""","""  quote: >-
    high-pass filtering the data at 1 Hz (as in Solís-Vivanco et al., 2015 ) removes this shift and
    reverses these trends (ON vs. CTL: t(48)""")
r("""re-created (FT9, FT10, TP9 and TP10 are the sites the text calls very
#     ventral temporal; the code drops them by index);""","""re-created (the "very ventral temporal" sites are dropped by index in
#     Step1, channels 5, 10, 21 and 27 of 64; it calls 10 and 21 mastoids. In the usual Brain Vision
#     order these are FT9, TP9, TP10 and FT10, which is this reader's inference);""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/cavanagh-2018.yaml paper/10.1016-j.clinph.2017.11.023.txt; awk 'length>115' claims/cavanagh-2018.yaml; rm -rf "$TMPDIR/site" "$TMPDIR/ls.py"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/cavanagh-2018.yaml`. The quote checker reports 0 problems, and I did not commit or push.

**Text read**
- I read the accepted author manuscript (PMC5999543): main text, Methods, Table 1 and figure legends. It cites no supplement.
- I read the paper's analysis scripts from the PRED+CT website (tool t001, files dated 2017, no version or commit).
- I opened no recordings, `.mat` files or spreadsheets. On the archive I read only the title and README text.
- That README says the dataset's own code folder also holds "code to re-create the paper". I left it unopened because it is part of the dataset.

**Claims:** 35 in total.

| Field | Claims |
|---|---|
| Quote | 35 |
| Criterion | 35 |
| Statistics | 7 |
| Expected values | 7 |

**Details the paper leaves open** (O1 to O9 in the file)

| Detail | Readings named |
|---|---|
| Blink components (the authors chose them by eye) | match to the eye channel (VEOG), or to a frontopolar template |
| Sign of the change over trials | first minus last (Methods, code), or last minus first (Figure 2 legend, wording of the Results) |
| FFT feature | absolute value (code), or its square ("power") |
| Correlation with classifier confidence | Spearman, or Pearson |
| Difference between thirds for classification | difference of spectra, spectrum of trial differences, or spectrum of the averaged difference |
| Rules fixed in the file, not run as alternatives | first 50 FFT coefficients; absolute confidence; trials in time order; "frontal midline" read at Fz and FCz |

Single criteria name further readings, such as what the target-count percentages are of, and which electrodes the standard and target habituation tests used. Words like "specific to" and "similarly" have no rule in the paper, so those thresholds are mine and are described as such.

**The sign matters most.** The direction of the main habituation finding depends on it. Direction claims are judged on the paper's words. For three of the main direction claims, a significant effect of the opposite sign counts as partially reproduced.

**Where Methods and code disagree**
- The main result follows the Methods, with the code as a variant. This covers the P3a measure, wavelet width, number of permutations, and paired tests between separate groups.
- For Figure 1 targets, the legend's electrode is used over the code's.
- The code also leaves trials shuffled before splitting them into thirds for some people.

**Missing from what I had**
- **Figures:** there was no PDF or image, so values shown only in figures are absent. These include accuracies other than 82%, the correlations in Figures 5C and 6C, and the significance bars.
- **Code:** the scripts lack the confidence correlations, and the classification of the first and middle thirds and of the difference.
- **Cluster p values:** the paper prints none for its permutation tests.

## End of run

32 turns, 5 minutes, $2.38 at API prices, result: success.
