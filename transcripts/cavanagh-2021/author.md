# cavanagh-2021 · author · run 52717570550

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries paper attempts claims
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (88.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b0vt0lb9r.txt

Preview (first 2KB):
Wed Dec 30 09:20:58 UTC 2026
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
[... 19 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat claims/cavanagh-2021.yaml; ls -la paper entries/fouke-2025
```

```
<persisted-output>
Output too large (55KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b1sn8bypc.txt

Preview (first 2KB):
# Claims for Cavanagh et al. (2021), Translational Psychiatry, on OpenNeuro ds003638.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC8448772, open access JATS), main
# text with Methods and Tables 1 to 3, and the Supplemental Material (MOESM1, a .docx), with its
# Figures S1 to S4. The main text's figures were not at hand (no PDF); their legends were read. The
# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
# finds them only when it is also given the text extracted from that file.
#
# Code: the paper says "All data and Matlab codes are available on Openneuro.org, accession
# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
# reader does not open, so IT WAS NOT READ. Details called open below are open in the paper's text and
# supplement; the deposited Matlab code may settle them. The author should look there first (author,
# step 1.6; the order of sources is in reader, step 2).
#
[... 12 more lines not kept]
```

**Agent**

One command hit a transient sandbox error, so I'm rerunning it. I'm also reading the full files.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/cavanagh-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Cavanagh et al. (2021), Translational Psychiatry, on OpenNeuro ds003638.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record as served by PubMed Central (PMC8448772, open access JATS), main
6	# text with Methods and Tables 1 to 3, and the Supplemental Material (MOESM1, a .docx), with its
7	# Figures S1 to S4. The main text's figures were not at hand (no PDF); their legends were read. The
8	# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
9	# finds them only when it is also given the text extracted from that file.
10	#
11	# Code: the paper says "All data and Matlab codes are available on Openneuro.org, accession
12	# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
13	# reader does not open, so IT WAS NOT READ. Details called open below are open in the paper's text and
14	# supplement; the deposited Matlab code may settle them. The author should look there first (author,
15	# step 1.6; the order of sources is in reader, step 2).
16	#
17	# Data the paper used.
18	# Humans: 57 healthy adults recruited (18 to 35 years), 55 with behaviour and EEG on three tasks.
19	#   BioSemi Active Two, 64 scalp leads, 4 EOG, nose and two mastoids, 512 Hz, CMS/DRL reference.
20	#   PRBT (progressive ratio breakpoint task): joystick rotations for points, 5, 15, 35, 70, 120 and
[... 1027 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 entries attempts claims; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (151.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bauqa609v.txt

Preview (first 2KB):
attempts:
total 58504
drwxr-xr-x  2 runner runner  36864 Dec 30 09:05 .
drwxr-xr-x 20 runner runner   4096 Dec 30 09:21 ..
-rw-r--r--  1 runner runner  42660 Dec 30 09:05 abramson-2023-01.yaml
-rw-r--r--  1 runner runner  46589 Dec 30 09:05 adams-2017-01.yaml
-rw-r--r--  1 runner runner  53064 Dec 30 09:05 agarwal-2018-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 30 09:05 aimon-2019-01.yaml
-rw-r--r--  1 runner runner  56956 Dec 30 09:05 aksenov-2026-01.yaml
-rw-r--r--  1 runner runner  64842 Dec 30 09:05 alagapan-2016-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 30 09:05 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner  72278 Dec 30 09:05 alatorre-cruz-2022-01.yaml
-rw-r--r--  1 runner runner 120044 Dec 30 09:05 ali-2023-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 30 09:05 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 30 09:05 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 30 09:05 alvarez-estevez-2022-01.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; wc docs/design.md; nproc; free -g
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat docs/design.md docs/archives/openneuro.md; ls -la paper entries/fouke-2025; ls papers/datasets/cavanagh-2021.yaml papers/author-notes/cavanagh-2021.yaml questions | head; cat papers/datasets/cavanagh-2021.yaml
```

```
Wed Dec 30 09:21:05 UTC 2026
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; wc *; cat ../../attempts/fouke-2025-01.yaml | head -c 22000
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/ls.py <<'E'
import requests,json,os,collections
q='{snapshot(datasetId:"ds003638",tag:"1.0.0"){created files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r["data"]["snapshot"];f=[x for x in s["files"]]
json.dump(f,open(os.environ["TMPDIR"]+"/files.json","w"))
print(s["created"],len(f),sum(x["size"] or 0 for x in f)/1e9)
c=collections.Counter()
for x in f:
    if "sub-" not in x["filename"] or "sub-001" in x["filename"]: print(x["filename"],x["size"],x["urls"][:1])
    c[x["filename"].split("_",1)[-1] if "sub-" in x["filename"] else ""]+=1
print(c)
E
python3 $TMPDIR/ls.py || uv run --with requests python $TMPDIR/ls.py
```

```
<persisted-output>
Output too large (85.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b8cbf4wel.txt

Preview (first 2KB):
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os,collections
ModuleNotFoundError: No module named 'requests'
Installed 5 packages in 2ms
2021-08-25T23:38:04.000Z 796 17.516109722
CHANGES 38 ['https://s3.amazonaws.com/openneuro.org/ds003638/CHANGES?versionId=vgrrwbAjvp242BhIoyOOjwXD1SCmGhGG']
README 425 ['https://s3.amazonaws.com/openneuro.org/ds003638/README?versionId=ZglmPP60JWbREXBthQxVJPWY6iGqRdtM']
dataset_description.json 461 ['https://s3.amazonaws.com/openneuro.org/ds003638/dataset_description.json?versionId=kGMff6OgSfJc.lnVOEyZVTtj4KV8ULKz']
.gitattributes 284 ['https://s3.amazonaws.com/openneuro.org/ds003638/.gitattributes?versionId=FUfiIkt7tfza4X4QeSvo4jvF1gRGInH5']
participants.json 283 ['https://s3.amazonaws.com/openneuro.org/ds003638/participants.json?versionId=9TkDiBDsBhd3GbN5eHIcxfqeXWBrtvWi']
participants.tsv 933 ['https://s3.amazonaws.com/openneuro.org/ds003638/participants.tsv?versionId=eoKdRn6QsvdgeTzW9Ba9ZnwSYj9qIW5Q']
sub-001/eeg/sub-001_task-5CCPTPSTPRBP_channels.tsv 1056 ['https://s3.amazonaws.com/openneuro.org/ds003638/sub-057/eeg/sub-057_task-5CCPTPSTPRBP_channels.tsv?versionId=cBNNthGVja3tBpQrlRcn7lA2IRLeYRFJ']
sub-001/eeg/sub-001_task-5CCPTPSTPRBP_coordsystem.json 141 ['https://s3.amazonaws.com/openneuro.org/ds003638/sub-057/eeg/sub-057_task-5CCPTPSTPRBP_coordsystem.json?versionId=gCtWdh1wga0Vcq5HSebDh5_nJ4BWsCTF']
sub-001/eeg/sub-001_task-5CCPTPSTPRBP_eeg.bdf 249728000 ['https://s3.amazonaws.com/openneuro.org/ds003638/sub-001/eeg/sub-001_task-5CCPTPSTPRBP_eeg.bdf?versionId=el.z3TB6k1yHXNxzS4jQq6LT4tPJIJhn']
sub-001/eeg/sub-001_task-5CCPTPSTPRBP_eeg.json 517 ['https://s3.amazonaws.com/openneuro.org/ds003638/sub-001/eeg/sub-001_task-5CCPTPSTPRBP_
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/l2.py <<'E'
import json,os,collections,re,urllib.request
f=json.load(open(os.environ["TMPDIR"]+"/files.json"))
top=collections.Counter(x["filename"].split("/")[0] for x in f)
print([k for k in top if not k.startswith("sub-")])
c=collections.Counter(re.sub(r"sub-\d+","sub-N",x["filename"]) for x in f if x["filename"].startswith("sub-"))
print(c)
for x in f:
    n=x["filename"]
    if not n.startswith("sub-"): print(n,x["size"])
g=lambda n:urllib.request.urlopen([x for x in f if x["filename"]==n][0]["urls"][0]).read().decode()
for n in ["CHANGES","README","dataset_description.json","participants.json","participants.tsv"]: print("==",n);print(g(n))
s="sub-001/eeg/sub-001_task-5CCPTPSTPRBP_"
for n in ["channels.tsv","coordsystem.json","eeg.json","events.tsv","electrodes.tsv","events.json"]:
    try: print("==",n);print(g(s+n)[:3000])
    except Exception as e: print(e)
E
python3 $TMPDIR/l2.py
```

**Agent calls Bash**

```bash
cd  cat paper/*.txt | head -c 45000
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import zipfile,re,glob
z=zipfile.ZipFile(glob.glob("paper/*.docx")[0])
x=z.read("word/document.xml").decode()
x=re.sub(r"</w:p>","\n",x);x=re.sub(r"</w:tc>"," | ",x);print(re.sub(r"<[^>]+>","",x));print([n for n in z.namelist() if "media" in n])
E
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bj92a199n.txt

Preview (first 2KB):
['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'code', '.datalad']
Counter({'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_channels.tsv': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_coordsystem.json': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_eeg.bdf': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_eeg.json': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_electrodes.tsv': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_events.json': 57, 'sub-N/eeg/sub-N_task-5CCPTPSTPRBP_events.tsv': 57})
CHANGES 38
README 425
dataset_description.json 461
.gitattributes 284
participants.json 283
participants.tsv 933
code/APPLE_UH2.m 10668
code/Convert2BIDS_UH2.m 6065
code/Copy of UH2 PLT Updated 09-11-17.xlsx 1641010
code/Do_PLT_BEH.m 3317
code/Event Markers.txt 1074
code/Step1_Import_UH2.m 4333
code/Step1_Import_UH2_PRBP.m 2864
code/Step2_Process_UH2.m 14684
[... 24 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +2200 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bj92a199n.txt | head -c 14000
```

```
C1234.m 6660
code/Mouse/UH2_PRBP_LEC1234.m 18979
code/Mouse/UH2_PST_LEC1234.m 22972
code/Mouse/UH3_PST_C2.m 13190
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D10_06122018.mat 3904499
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D1_05282018.mat 3341625
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D2_05302018.mat 3346382
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D3_06012018.mat 3847135
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D4_06042018.mat 3803138
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D5_06052018.mat 3952048
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D6_06062018.mat 3241740
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D7_06072018.mat 3839018
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D8_06082018.mat 3756694
code/Mouse/LEC4/PSD/LEC4_2.1_PSD_D9_06112018.mat 3744695
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D10_06042018.mat 3627851
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D1_05152018.mat 3602616
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D2_05172018.mat 2981633
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D3_05182018.mat 3635684
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D4_05232018.mat 3270409
code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D5_05252018.mat 4895607
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^## Method/,/^## Disc/p' paper/*.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/code.py <<'E'
import json,os,sys,urllib.request
f=json.load(open(os.environ["TMPDIR"]+"/files.json"))
for n in sys.argv[1:]:
    print("=====",n);print(urllib.request.urlopen([x for x in f if x["filename"]=="code/"+n][0]["urls"][0]).read().decode("latin1"))
E
python3 $TMPDIR/code.py "Event Markers.txt" Step1_Import_UH2.m Step1_Import_UH2_PRBP.m APPLE_UH2.m
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Step2_Process_UH2.m Step2_Process_UH2_PRBP.m
```

```
===== Event Markers.txt

CPT: 
1-5 Go stimulus displayed 
6 No Go stimulus displayed 
21, 23, 25 Instant Response was made 
11-15 Correct Response made to Go stimulus 
30 Correct rejection of No Go stimulus 
80 Omitted response to Go stimulus 
61-65 False alarm to No Go stimulus 
41-45 Incorrect response to Go stimulus 
22 Mask onset 

CPT notes: 
Unmasked stimulus has ~ 100 msec duration 
Masked stimulus has ~ 50 msec duration followed by ~ 50 msec mask 
Response window is from stimulus offset to 1600 msec later 
Response feedback has 283 msec duration 
ITI durations are 0.5, 1.0, and 1.5 seconds 
ITI begins less than 20 msec after feedback offset 
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Step3_Aggregate_UH2_5CCPT.m Step3_Aggregate_UH2_PRBP.m Step3_Aggregate_UH2_PST.m
```

```
===== Step2_Process_UH2.m
%%
clear all; clc

scriptdir='Z:\EXPERIMENTS\UH2\Human\';  addpath(scriptdir);

rootdir='Y:\EEG_Data\UH2 UH3\UH2\Human\';
preprocddir=[rootdir,'Preproc\'];
processedddir=[rootdir,'Processed\'];

[DAT,HDR,ALL]=xlsread([preprocddir,'ICAs.xlsx']);
filz=dir([preprocddir,'*.mat']);

for si=1:length(filz)
    
    subno=filz(si).name(1:end-14);
    skip=0;
    
    INFO=ALL{str2num(subno),2};
    
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Step3b_UH2_5CCPT_BEH.m Step3b_UH2_PRBP_BEH.m Step3b_UH2_PST_BEH.m Do_PLT_BEH.m Convert2BIDS_UH2.m
```

```
===== Step3_Aggregate_UH2_5CCPT.m
%% 5CCPT
clear all; clc

scriptdir='Z:\EXPERIMENTS\UH2\Human\';  addpath(scriptdir);

rootdir='Y:\EEG_Data\UH2 UH3\UH2\Human\';
processedddir=[rootdir,'Processed\'];

[AGE_D,AGE_H,AGE_A]=xlsread(['Z:\EXPERIMENTS\UH2\Human\UH2 Age and sex.xlsx']);
for ai=2:length(AGE_A) % b/c of header row
    temp=AGE_A(ai,1);
    SexAge(ai-1,:)=[str2num(temp{1}(end-1:end)),AGE_A{ai,3},AGE_A{ai,4}];  % Female=1, Male=2
end
load('Z:\EXPERIMENTS\UH2\Human\chanlocs_BS64.mat','chanlocs_BS64');

filz=dir([processedddir,'*5CCPT_PLT_TF_ERPs.mat']);
for si=1:length(filz)
    
    load([processedddir,filz(si).name]);
[... 642 more lines not kept]
```

```
===== Step3b_UH2_5CCPT_BEH.m
%%

% 1=trial
% 2=stim            1:5=Go | 6=NoGo
% 3=diff            1=masked | 0=notmasked
% 4=mask latency
% 5=response        21,23,25=response | 30=noresp (CR)
% 6=resp latency
% 7,8=junk
% 9=TotalCondi      10=Easy CR, 11=Easy Hit, 110=Hard CR, 111=Hard Hit
% 10=SigDet         10=CR | 11=Hit

[BEH_Dat,BEH_Head,BEH_All]=xlsread('Z:\EXPERIMENTS\UH2\Human\UH2DATA.xlsx');

% {'ID','HR_E','HR_H','FA_E','FA_H','Bias_E','Bias_H','Dprime_E','Dprime_H'}
BEH45C=BEH_Dat(:,[1,48:55]);

% BEH
for subj_i=1:length(filz)
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,os,collections,re
f=json.load(open(os.environ["TMPDIR"]+"/files.json"))
m=[x for x in f if x["filename"].startswith("code/Mouse")]
c=collections.OrderedDict()
for x in m:
    d=os.path.dirname(x["filename"]);c.setdefault(d,[0,0,[]]);c[d][0]+=1;c[d][1]+=x["size"]
    if len(c[d][2])<2 or not x["filename"].endswith(".mat"): c[d][2].append((os.path.basename(x["filename"]),x["size"]))
for d,v in c.items(): print(d,v[0],v[1]/1e6,v[2][:15])
print([ (x["filename"],x["size"]) for x in f if x["filename"].startswith(".datalad")])
E
```

```
Wed Dec 30 09:21:44 UTC 2026
code/Mouse 6 0.086839 [('UH2_5CCPT_LEC1234.m', 18649), ('UH2_BEH_5CCPT_LEC1234.m', 6389), ('UH2_BEH_PST_LEC1234.m', 6660), ('UH2_PRBP_LEC1234.m', 18979), ('UH2_PST_LEC1234.m', 22972), ('UH3_PST_C2.m', 13190)]
code/Mouse/LEC4/PSD 46 156.710611 [('LEC4_2.1_PSD_D10_06122018.mat', 3904499), ('LEC4_2.1_PSD_D1_05282018.mat', 3341625)]
code/Mouse/LEC4/PRBP 7 7.600092 [('LEC4_2.0_PR_05092018.mat', 934623), ('LEC4_2.1_PR_05102018.mat', 1067209)]
code/Mouse/LEC4/PRBP/too few trials 1 0.127822 [('LEC4_4.1_PR_04252018.mat', 127822)]
code/Mouse/LEC4/5CCPT/1.5s-3s Rand 64 57.194998 [('LEC4_2.0_FvF_D2_04232018_1.mat', 2684093), ('LEC4_2.0_FvS_D1_04202018.mat', 2095547)]
code/Mouse/LEC3/PSD/3 Pair 50 184.812363 [('LEC33.0_PSD3p20e_05-24-18.mat', 3969003), ('LEC33.0_PSD3p20e_05-28-18.mat', 4033822)]
code/Mouse/LEC3/PRBP 5 6.402347 [('LEC33.0_ProgRatio_1e3_05-14-18.mat', 1274805), ('LEC34.0_ProgRatio_1e3_05-15-18.mat', 1175575)]
code/Mouse/LEC3/5CCPT/1.5s-3s Rand 27 68.349181 [('LEC33.0_5to1Var_FvS_04-27-18.mat', 2080830), ('LEC33.0_5to1Var_FvS_05-01-18.mat', 2614996)]
code/Mouse/LEC2/PSD/3Pair 40 168.329162 [('LEC22.0_3p20e_11-14-17.mat', 3966716), ('LEC22.0_3p20e_11-15-17.mat', 3935387)]
code/Mouse/LEC2/PSD/3Pair/Fractionated 5 8.708139 [('LEC23.0_3p20e_12-11-17.mat', 1037381), ('LEC23.0_3p20e_12-11-17p2.mat', 181130)]
code/Mouse/LEC2/PRBP 4 5.475786 [('LEC22.0_ProgRatiop1e3_11-01-17.mat', 1119125), ('LEC22.1_ProgRatiop1e3_10-03-17.mat', 1308660)]
code/Mouse/LEC2/5CCPT/2,4s Rand Stim Pres 18 17.403654 [('LEC21.1_51Var_2-4Rand_11-30-17.mat', 803639), ('LEC21.1_51Var_2-4Rand_12-01-17.mat', 1282326)]
code/Mouse/LEC 1 2.2e-05 [("Davey called PST 'PSD'.txt", 22)]
code/Mouse/LEC/PSD/3Pair 7 39.261353 [('LEC1.0_PSD3Pair20e_07-19-17.mat', 6519945), ('LEC2.0_PSD3Pair20e_07-21-17.mat', 6630996)]
code/Mouse/LEC/PRBP 7 10.370223 [('LEC1.0_ProgR_05-12-17.mat', 1428870), ('LEC2.0_ProgR_05-13-17.mat', 728097)]
code/Mouse/LEC/5CCPT/1.5,3s Rand Stim Pres 7 17.299549 [('
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import json,os,io,sys,urllib.request,openpyxl
f=json.load(open(os.environ["TMPDIR"]+"/files.json"))
def o(n): return io.BytesIO(urllib.request.urlopen([x for x in f if x["filename"]=="code/"+n][0]["urls"][0]).read())
for n in ["UH2 Age and sex.xlsx","Trigger Translator.xlsx","UH2DATA.xlsx","Copy of UH2 PLT Updated 09-11-17.xlsx"]:
    wb=openpyxl.load_workbook(o(n),data_only=True)
    print("=====",n,[(s.title,s.dimensions) for s in wb])
    for s in list(wb)[:4]:
        print("--",s.title)
        for i,r in enumerate(s.iter_rows(values_only=True)):
            if i<(8 if "PLT" in n else 62): print(*[("%.4g"%v if isinstance(v,float) else v) for v in r if 1],sep="|")
import collections
print(o("updated subjs xls sheets/UH2_PL_U00029_JUPA_5-5-2017.csv").read()[:1500])
E
uv run --with openpyxl python $TMPDIR/x.py > $TMPDIR/x.txt; wc $TMPDIR/x.txt; cut -c1-900 $TMPDIR/x.txt | head -c 28000
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Mouse/UH2_PRBP_LEC1234.m Mouse/UH2_PST_LEC1234.m
```

```
Installed 2 packages in 3ms
/home/runner/.cache/uv/archive-v0/VBHWVBWEEhkTCgKu/lib/python3.13/site-packages/openpyxl/worksheet/_reader.py:329: UserWarning: Unknown extension is not supported and will be removed
  warn(msg)
  314   673 53598 /tmp/claude-1001/x.txt
===== UH2 Age and sex.xlsx [('Sheet1', 'A1:C61')]
-- Sheet1
Subid|Sex|Age
1|F|32
2|M|31
3|M|21
4|F|24
5|F|22
6|F|19
7|M|25
8|F|22
9|F|29
10|F|23
11|F|19
12|M|25
13|F|21
[... 129 more lines not kept]
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b9w37fvu5.txt

Preview (first 2KB):
===== Mouse/UH2_PRBP_LEC1234.m
%%
clear all; clc
directory='Y:\EEG_Data\UH2 UH3\UH2\FOR UPLOAD\Mouse\';
addpath(directory);
savedir=directory;

eeglabpath='Y:\Programs\eeglab14_0_0b';  
addpath(eeglabpath);  eeglab;
set(0,'DefaultFigureColormap',feval('jet'));

srate=1000;
tx=-1000:1:2000;

% ########################
loadnrun=1;
[... 44 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b9w37fvu5.txt",
 "offset": 50,
 "allow_large": true
}
```

```
50	    
51	    % % Events:
52	    % % Present  Stimulus presentation
53	    % % Reward   Reward delivery
54	    
55	    % % The reward event here is when the mouse successfully completes one ratio.
56	    % % if the ratio is 1 then a tone sounds immediately on the 1st touch along with the dispense of milk.
57	    % % If the ratio is 4 then the reward occurs on the 4th touch.
58	    
59	    %% Create early and late trial sets, merge rats, and males and females
60	    
61	    % Create 2 new condis: 1st Nepochs trials and last Nepochs trials
62	    
63	    for groupi=1:4
64	        for subji=1:size(DATA{groupi}{chani},1)
65	            for chani=1:2
66	                
67	                tempcues=DATA{groupi}{chani}{subji,1};  % Reward-Locked
68	                
69	                if size(tempcues,2)<Nepochs*2
[... 960 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Mouse/UH2_5CCPT_LEC1234.m Mouse/UH2_BEH_5CCPT_LEC1234.m | grep -v -E "^\s*(plot|bar|errorbar|set|figure|hold|ylabel|title|subplot|squeeze|sqrt)\(?"
```

```
===== Mouse/UH2_5CCPT_LEC1234.m
%%
clear all; clc
directory='Y:\EEG_Data\UH2 UH3\UH2\FOR UPLOAD\Mouse\';
addpath(directory);
savedir=directory;

eeglabpath='Y:\Programs\eeglab14_0_0b';  
addpath(eeglabpath);  eeglab;

srate=1000;
tx=-1000:1:2000;

% ########################
loadnrun=1;         
% ########################

if loadnrun==1
    
    for groupi=1:4
[... 529 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/code.py Mouse/UH2_BEH_PST_LEC1234.m Mouse/UH3_PST_C2.m | grep -v -E "^\s*(plot|bar|errorbar|set|figure|hold|ylabel|title|subplot|squeeze|sqrt)\(?"
```

```
===== Mouse/UH2_BEH_PST_LEC1234.m
%%

clear all; clc
directory='Y:\EEG_Data\UH2 UH3\UH2\FOR UPLOAD\Mouse\';
addpath(directory);
savedir=directory;

srate=1000;
tx=-1000:1:2000;
% ^^^^^^^^^^
chani=1;
% ^^^^^^^^^^

for groupi=1:4
    
    if     groupi==1, cd([directory,'LEC\PSD\3Pair\']);    leader=3;   % MALES   | 3 channels: FP01, FP08, FP12
    elseif groupi==2, cd([directory,'LEC2\PSD\3Pair\']);   leader=4;   % FEMALES | 2 channels: FP01, FP08
    elseif groupi==3, cd([directory,'LEC3\PSD\3 Pair\']);  leader=4;   % MALES   | 2 channels: FP01, FP08
    elseif groupi==4, cd([directory,'LEC4\PSD\']);         leader=5;   % FEMALES | 2 channels: FP01, FP08
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '125,$p' $TMPDIR/x.txt | cut -c1-260 | grep -v "^[A-Za-z0-9]*|[A-Z]*[0-9]*|Right" | head -200
```

```
37|WALI|Both|2|29|8|718.8|11.9|0.95|94.44|22.86|49.3|37.5|22.22|11.11|22.22|76|58|76|60|0.72|0.67|0.77|0.73|0.22|0.69|0.19|0.75|0|0|0.5|0.5|0.9|0.63|0.86|1|0.73|0.37|0.29|0.75|0|8|9|9|9|579|715.9|0.91|0.81|0|0|-0.52|-0.55|3.26|2.8|0.92|1|0.94|1.23|858.9|778.9|
45|PRSU|Both|1|23|8|678.8|9.62|0.97|77.78|93.55|87.32|100|93.75|88.89|93.33|52|56|62|52|0.57|0.81|0.86|0.58|0.2|0.64|0.7|0.42|0.8|0.75|0.8|0.5|0.5|0.56|0.88|None|0.74|0.58|0.79|0.59|1|13|16|18|15|657.5|776.8|0.93|0.86|0|0.08|-0.52|-0.17|3.39|2.49|0.95|0.95|0.4
-- 5CCPT Compare
ID|Gender|HRSt|HRMa|FARSt|FARMa|DprSt|DprMa|None|None|ID|Sex|HR_E|HR_H|FA_E|FA_H|Dp_E|Dp_H|None|None|None|None|None|None|None
U00002|1|0.99|0.81|0|0|4.2|2.8|None|None|2|2|0.9556|0.7889|0.1111|0|2.922|3.129|None|0.03444|0.02111|-0.1111|0|1.278|-0.3289
U00003|1|0.87|0.99|0|0|3.03|4.2|None| |3|2|0.8444|0.9889|0|0.05556|3.339|3.88|None|0.02556|0.001111|0|-0.05556|-0.3092|0.3202
U00004|2|0.91|0.79|0|0.06|3.26|2.34|None|None|4|1|0.9|0.7778|0.05556|0.2222|2.875|1.529|None|0.01|0.01222|-0.05556|-0.1622|0.3852|0.8106
U00005|2|0.94|0.94|0|0|3.51|3.48|None|None|5|1|0.9444|0.9111|0.05556|0.05556|3.186|2.941|None|-0.004444|0.02889|-0.05556|-0.05556|0.3236|0.5392
U00006|2|0.93|0.68|0|0|3.42|2.35|None|None|6|1|0.9222|0.6778|0.1111|0.05556|2.641|2.055|None|0.007778|0.002222|-0.1111|-0.05556|0.7792|0.2953
U00007|1|0.93|0.33|0|0|3.42|1.48|None|None|7|2|0.9222|0.3222|0.05556|0|3.013|1.865|None|0.007778|0.007778|-0.05556|0|0.4066|-0.3849
U00008|2|0.94|0.77|0|0|3.51|2.46|None|None|8|1|0.9444|0.7556|0.1111|0.4444|2.814|0.8318|None|-0.004444|0.01444|-0.1111|-0.4444|0.6961|1.628
U00009|2|0.91|0.9|0|0|3.24|3.17|None|None|9|1|0.9|0.8889|0.1111|0.05556|2.502|2.814|None|0.01|0.01111|-0.1111|-0.05556|0.7378|0.3561
U00010|2|0.93|0.83|0|0|3.42|2.88|None|None|10|1|0.9111|0.8111|0.1111|0|2.568|3.208|None|0.01889|0.01889|-0.1111|0|0.8517|-0.3283
U00011|2|0.96|0.84|0|0|3.62|2.9|None|None|11|1|0.9444|0.8444|0.05556|0.05556|3.186|2.606|None|0.01556|-0.004444|-0.05556|-0.055
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && uv venv -q --python 3.12 v && uv pip install -q -p v/bin/python numpy scipy pandas openpyxl statsmodels python-picard numba matplotlib requests mne h5py nbformat && ls v/bin | head -3
cat > $TMPDIR/meta.py <<'E'
import json,os,urllib.request,collections
f={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
g=lambda n:urllib.request.urlopen(f[n]["urls"][0]).read()
for n in ["README","dataset_description.json","participants.json","participants.tsv"]: print("==",n);print(g(n).decode())
s="sub-001/eeg/sub-001_task-5CCPTPSTPRBP_"
for n in ["channels.tsv","coordsystem.json","eeg.json","events.tsv","electrodes.tsv","events.json"]:
    if s+n in f: print("==",n,f[s+n]["size"]);print(g(s+n).decode()[:1500])
    else: print("no",n)
h=urllib.request.urlopen(urllib.request.Request(f[s+"eeg.bdf"]["urls"][0],headers={"Range":"bytes=0-25000"})).read()
print(h[:256]); ns=int(h[252:256]);print(ns,[h[256+16*i:272+16*i].decode().strip() for i in range(ns)])
i=256+ns*216;print(h[i:i+8*ns])
i=256+ns*104;print(h[i:i+32], h[256+ns*96:256+ns*96+16])
E
v/bin/python meta.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mouse.py <<'E'
import json,os,urllib.request,io,scipy.io as sio,numpy as np
f={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
def show(n):
    m=sio.loadmat(io.BytesIO(urllib.request.urlopen(f[n]["urls"][0]).read()),squeeze_me=False)
    print("==",n,[k for k in m if k[0]!="_"])
    for k in m:
        if k[0]=="_":continue
        R=m[k];print(k,R.shape,R.dtype)
        if R.dtype==object:
            for i in range(R.shape[0]):
                print(i,[ (str(c.squeeze())[:30] if c.dtype.kind in "US" else (c.shape,c.dtype.str)) for c in R[i][:26]])
import sys
M="code/Mouse/"
for n in ["LEC/PRBP/LEC1.0_ProgR_05-12-17.mat","LEC/PSD/3Pair/LEC1.0_PSD3Pair20e_07-19-17.mat","LEC4/PSD/LEC4_2.1_PSD_D1_05282018.mat","LEC/5CCPT/1.5,3s Rand Stim Pres/LEC2.1_51V1.5-3rng_05-04-17.mat","LEC4/5CCPT/1.5s-3s Rand/LEC4_2.0_FvS_D1_04202018.mat","C2/Males/PLT/EWD2_1.1_PLT_D1_111820.mat"]:
    show(M+n)
print("\n".join(n for n in f if "/Mouse/LEC2" in n or "/Mouse/LEC/" in n or "/C2/" in n or "PRBP" in n and "Mouse" in n))
E
$TMPDIR/v/bin/python $TMPDIR/mouse.py | cut -c1-1500
```

```
Wed Dec 30 09:22:32 UTC 2026
activate
activate.bat
activate.csh
== README
Three different tasks.   From: "Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms"   N=57 humans.   Also has mouse data in code folder.   Triggers were odd binary recombinations that were re-translated into 0-255 in Matlab.   See .m scripts and Trigger Translator.xlsData collected circa 2014-2016 in San Diego.  Data analyzed circa 2015-2021 in New Mexico.   - James F Cavanagh 04/19/2021
== dataset_description.json
{
    "Name": "EEG: Electrophysiological biomarkers of behavioral dimensions \nfrom cross-species paradigms",
    "ReferencesAndLinks": [
        "https://www.nature.com/articles/s41398-021-01562-w"
    ],
    "Authors": [
        "James F Cavanagh",
        "Greg Light",
        "Neal Swerdlow",
        "Jonathan Brigman",
        "Jared Young"
    ],
    "License": "CC0",
[... 286 more lines not kept]
```

```
== code/Mouse/LEC/PRBP/LEC1.0_ProgR_05-12-17.mat ['Raw']
Raw (6, 3) object
0 [((1, 0), '<f8'), 'Reward', 'Present ']
1 ['FP01', ((3001, 14), '<f8'), ((3001, 15), '<f8')]
2 ['FP08', ((3001, 14), '<f8'), ((3001, 15), '<f8')]
3 ['FP12', ((3001, 14), '<f8'), ((3001, 15), '<f8')]
4 ['Timestamps', ((14, 1), '<f8'), ((15, 1), '<f8')]
5 ['Reaction Time', ((1, 0), '<f8'), ((1, 0), '<f8')]
== code/Mouse/LEC/PSD/3Pair/LEC1.0_PSD3Pair20e_07-19-17.mat ['Raw']
Raw (6, 25) object
0 [((1, 0), '<f8'), 'Pres 90 Rewarded Correct', 'Pres 80 Rewarded Correct', 'Pres 70 Rewarded Correct', 'Pres 90 Punished Correct', 'Pres 80 Punished Correct', 'Pres 70 Punished Correct', 'Pres 90 Rewarded Incorrect', 'Pres 80 Rewarded Incorrect', 'Pres 70 Rewarded Incorrect', 'Pres 90 Punished Incorrect', 'Pres 80 Punished Incorrect', 'Pres 70 Punished Incorrect', '90 Rewarded Correct ', '80 Rewarded Correct', '70 Rewarded Correct', '90 Punished Correct', '80 Punished Correct', '70 Punished Correct', '90 Rewarded Incorrect', '80 Rewarded Incorrect', '70 Rewarded Incorrect', '90 Punished Incorrect', '80 Punished Incorrect', '70 Punished Incorrect']
1 ['FP01', ((3001, 9), '<f8'), ((3001, 6), '<f8'), ((3001, 7), '<f8'), ((1, 0), '<f8'), ((3001, 1), '<f8'), ((3001, 5), '<f8'), ((3001, 1), '<f8'), ((3001, 2), '<f8'), ((3001, 2), '<f8'), ((3001, 10), '<f8'), ((3001, 11), '<f8'), ((3001, 6), '<f8'), ((3001, 9), '<f8'), ((3001, 6), '<f8'), ((3001, 7), '<f8'), ((1, 0), '<f8'), ((3001, 1), '<f8'), ((3001, 5), '<f8'), ((3001, 1), '<f8'), ((3001, 2), '<f8'), ((3001, 2), '<f8'), ((3001, 10), '<f8'), ((3001, 11), '<f8'), ((3001, 5), '<f8')]
2 ['FP08', ((3001, 9), '<f8'), ((3001, 6), '<f8'), ((3001, 7), '<f8'), ((1, 0), '<f8'), ((3001, 1), '<f8'), ((3001, 5), '<f8'), ((3001, 1), '<f8'), ((3001, 2), '<f8'), ((3001, 2), '<f8'), ((3001, 10), '<f8'), ((3001, 11), '<f8'), ((3001, 6), '<f8'), ((3001, 9), '<f8'), ((3001, 6), '<f8'), ((3001, 7), '<f8'), ((1, 0), '<f8'), ((3001, 1), '<f8'), ((3001, 5), '<f8'), ((3001, 1), '<f8'
[... 198 more lines not kept]
```

**Agent**

This is a much richer deposit than expected, so I'm building the helper module now. I'll do the mouse data first because it's small and the deposited code defines the method precisely.

**Agent calls Bash**

```bash
mkdir -p entries/cavanagh-2021; cat > entries/cavanagh-2021/uh2.py <<'E'
"""Loading and measures for OpenNeuro ds003638 (Cavanagh et al. 2021), humans and mice.

Everything is read into memory from the pinned snapshot 1.0.0; nothing is written to disk.

Where the parameters come from. "Code" is the authors' Matlab code deposited in the dataset's own
`code/` folder (the paper: "All data and Matlab codes are available on Openneuro.org"). The claims
file names it as the source that may settle the details it calls open (E1 to E6).

- Wavelets: Methods, "Human and mouse EEG processing" (50 log-spaced frequencies from 1 to 50 Hz,
  width 3/(2 pi f) to 10/(2 pi f)). The exact grid, logspace(.01, 1.7, 50), and the logarithmic growth
  of the width (E5) are the code's (Step2_Process_UH2.m, UH2_PST_LEC1234.m and the others).
- tf-ROIs: Table 3 and Table S2 for the times and bands. The grid rows (E4) are the code's
  (for example frex1=18, frex2=27 for 4 to 8 Hz), which are the frequencies nearest the band edges.
- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`.
"""
import io
import json
import re
import time
import urllib.request
import warnings
import zlib

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.special import ndtri

DATASET, TAG = "ds003638", "1.0.0"
TASK = "5CCPTPSTPRBP"
_files = None


# ---------------------------------------------------------------- reading the snapshot
def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def files():
    """{path: {size, id, urls}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _files
    if _files is None:
        q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, TAG)
        req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                                     headers={"Content-Type": "application/json"})
        out = json.loads(_open(req))["data"]["snapshot"]["files"]
        _files = {f["filename"]: f for f in out}
    return _files


def fetch(path, start=None, stop=None):
    """Bytes of one file (or of the range start:stop) at its snapshot-pinned URL."""
    h = {} if start is None else {"Range": "bytes=%d-%d" % (start, stop - 1)}
    return _open(urllib.request.Request(files()[path]["urls"][0], headers=h))


def tsv(path):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t")


def excel(path, sheet):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pd.read_excel(io.BytesIO(fetch(path)), sheet_name=sheet)


def seed(claim, k=0):
    """The protocol's seed for a claim."""
    return zlib.crc32(("cavanagh-2021/" + claim).encode()) + k


# ---------------------------------------------------------------- statistics
def _contrast(d, sex, typ=3):
    """F test that the mean of a per-subject contrast d is 0, in a model with sex as a factor."""
    m, f = d[sex == "M"], d[sex == "F"]
    n1, n2 = len(m), len(f)
    dfe = n1 + n2 - 2
    sse = ((m - m.mean()) ** 2).sum() + ((f - f.mean()) ** 2).sum()
    if typ == 3:      # unweighted mean of the two sexes
        est, v = (m.mean() + f.mean()) / 2, (1 / n1 + 1 / n2) / 4
    else:             # type II: mean over subjects
        est, v = d.mean(), 1 / (n1 + n2)
    F = est ** 2 / v / (sse / dfe)
    return F, stats.f.sf(F, 1, dfe), dfe, F / (F + dfe)


def _between(d, sex):
    m, f = d[sex == "M"], d[sex == "F"]
    dfe = len(d) - 2
    t = stats.ttest_ind(m, f).statistic
    return t ** 2, stats.f.sf(t ** 2, 1, dfe), dfe, t ** 2 / (t ** 2 + dfe)


def anova(Y, sex, typ=3, names=("A", "B")):
    """Mixed ANOVA with sex between subjects and one (n x 2) or two (n x 2 x 2) two-level factors
    within. With two-level factors every within effect is a one-degree-of-freedom contrast per
    subject, so the F tests are exact and need no sphericity. Subjects with a missing cell are dropped.
    typ 3 or 2 gives the sums of squares (E6)."""
    Y, sex = np.asarray(Y, float), np.asarray(sex)
    ok = np.isfinite(Y.reshape(len(Y), -1)).all(1)
    Y, sex = Y[ok], sex[ok]
    rows = {}
    if Y.ndim == 2:
        d = {names[0]: Y[:, 1] - Y[:, 0]}
    else:
        d = {names[0]: (Y[:, 1] - Y[:, 0]).mean(1), names[1]: (Y[:, :, 1] - Y[:, :, 0]).mean(1),
             names[0] + " x " + names[1]: (Y[:, 1, 1] - Y[:, 1, 0]) - (Y[:, 0, 1] - Y[:, 0, 0])}
    for k, v in d.items():
        rows[k] = _contrast(v, sex, typ)
    rows["sex"] = _between(Y.reshape(len(Y), -1).mean(1), sex)
    for k, v in d.items():
        rows[k + " x sex"] = _between(v, sex)
    out = pd.DataFrame(rows, index=["F", "p", "df", "pes"]).T
    out["df"] = out["df"].astype(int)
    out.attrs.update(n=len(Y), M=int((sex == "M").sum()), F=int((sex == "F").sum()))
    return out


def paired(a, b):
    """Two-tailed paired t test of a > b, with d as the paper's code computes it (mean difference over
    the SD of all values pooled) and the 95% CI of the mean difference."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    r = stats.ttest_rel(a, b)
    ci = r.confidence_interval()
    return dict(n=int(ok.sum()), diff=(a - b).mean(), t=r.statistic, p=r.pvalue,
                d=(a - b).mean() / np.std(np.r_[a, b], ddof=1), lo=ci.low, hi=ci.high)


def zrates(hit, nhit, fa, nfa, how):
    """z(hit rate) and z(false alarm rate). how: 'loglinear' (0.5 added to counts, 1 to trial numbers),
    'edge' (0 and 1 replaced by 1/(2N) and 1 - 1/(2N)), 'code' (hit rate 1 set to .99, false alarm
    rate 0 set to .01, as Step3b_UH2_5CCPT_BEH.m does)."""
    hit, nhit, fa, nfa = (np.asarray(x, float) for x in (hit, nhit, fa, nfa))
    if how == "loglinear":
        h, f = (hit + .5) / (nhit + 1), (fa + .5) / (nfa + 1)
    elif how == "edge":
        h = np.clip(hit / nhit, 1 / (2 * nhit), 1 - 1 / (2 * nhit))
        f = np.clip(fa / nfa, 1 / (2 * nfa), 1 - 1 / (2 * nfa))
    else:
        h, f = hit / nhit, fa / nfa
        h, f = np.where(h == 1, .99, h), np.where(f == 0, .01, f)
    return ndtri(h), ndtri(f)


# ---------------------------------------------------------------- wavelet power
FREX = np.logspace(.01, 1.7, 50)
# rows of FREX for each band: 'code' = the rows the deposited code uses (nearest the edges, E4 b),
# 'inside' = the grid frequencies inside the band of Table 3 or S2 (E4 a)
BANDS = {"alpha": (8, 12, 27, 32), "delta": (1.3, 2, 4, 9), "theta": (4, 8, 18, 27), "ptheta": (4, 6.5, 18, 24),
         "mdelta": (1, 1.4, 1, 4), "mptheta": (4.5, 7.5, 20, 26)}


def rows(band, how="code"):
    lo, hi, a, b = BANDS[band]
    return np.arange(a - 1, b) if how == "code" else np.where((FREX >= lo) & (FREX <= hi))[0]


def allrows(band):
    return np.union1d(rows(band), rows(band, "inside"))


def power(X, srate, fidx, width="log"):
    """Single-trial wavelet power of X (time x trials) at rows fidx of FREX; (freq, time, trial).
    As the code does, the epochs are joined end to end, convolved by FFT and cut again."""
    cyc = np.logspace(np.log10(3), 1, 50) if width == "log" else np.linspace(3, 10, 50)
    s = cyc / (2 * np.pi * FREX)
    t = np.arange(-2 * srate, 2 * srate + 1) / srate
    nt, ntr = X.shape
    x = X.T.ravel()
    n = 2 ** int(np.ceil(np.log2(len(x) + len(t) - 1)))
    fx = np.fft.fft(x, n)
    h = (len(t) - 1) // 2
    out = np.empty((len(fidx), nt, ntr), np.float32)
    for i, k in enumerate(fidx):
        w = np.exp(2j * np.pi * FREX[k] * t) * np.exp(-t ** 2 / (2 * s[k] ** 2))
        c = np.fft.ifft(np.fft.fft(w, n) * fx)[h:h + len(x)]
        out[i] = (np.abs(c) ** 2).reshape(ntr, nt).T
    return out


def db(P, base):
    """Mean over time and frequency of 10 log10(trial-averaged power / baseline). P is freq x time."""
    return float((10 * np.log10(P / np.asarray(base)[:, None])).mean())


# ---------------------------------------------------------------- mice
# Folder, position of the mouse id in the file name, and sex, as in the deposited code (the sexes are
# given only in the code's comments).
COHORTS = [("LEC", 3, "M"), ("LEC2", 4, "F"), ("LEC3", 4, "M"), ("LEC4", 5, "F")]
MDIR = {"PRBP": ["PRBP"] * 4, "PSD": ["PSD/3Pair", "PSD/3Pair", "PSD/3 Pair", "PSD"],
        "5CCPT": ["5CCPT/1.5,3s Rand Stim Pres", "5CCPT/2,4s Rand Stim Pres", "5CCPT/1.5s-3s Rand", "5CCPT/1.5s-3s Rand"]}


def mouse_files(task):
    """(path, mouse, sex) of the files the deposited code reads for a task (no subfolders), in its order."""
    out = []
    for (c, lead, sex), d in zip(COHORTS, MDIR[task]):
        pre = "code/Mouse/%s/%s/" % (c, d)
        for f in sorted(files()):
            if f.startswith(pre) and f.endswith(".mat") and "/" not in f[len(pre):]:
                i = f[len(pre):][lead:lead + 3]
                out.append((f, c + "_" + i, sex))
    for (a, x, s) in out:
        assert re.fullmatch(r"\d\.\d", x[-3:]), a
    return out


def mouse_c2_files():
    out = []
    for f in sorted(files()):
        m = re.match(r"code/Mouse/C2/(Males|Females)/PLT/(EWDF?2_\d\.\d)_.*\.mat$", f)
        if m:
            out.append((f, m.group(2), m.group(1)[0]))
    return out


def raw(path):
    """The cell array of a mouse file as {event name: {channel or row name: array}}."""
    m = sio.loadmat(io.BytesIO(fetch(path)))
    R = m["Raw"] if "Raw" in m and m["Raw"].size else m["Out"]
    s = lambda c: str(np.squeeze(c)).strip() if c.dtype.kind in "US" else ""
    names = [s(R[i, 0]) for i in range(R.shape[0])]
    out = []
    for j in range(1, R.shape[1]):
        out.append((s(R[0, j]), {names[i]: R[i, j] for i in range(1, R.shape[0])}))
    return out


def load_mice(task, listing=None):
    """{mouse: dict(sex, files, ev=[per event: dict(name, FP01, FP08, rt, ts)])}, the sessions of a mouse
    joined in file order (Methods: 'individual sessions were concatenated')."""
    from concurrent.futures import ThreadPoolExecutor
    lst = mouse_files(task) if listing is None else listing
    with ThreadPoolExecutor(8) as ex:
        raws = list(ex.map(raw, [f for f, _, _ in lst]))
    mice = {}
    for (f, m, sex), R in zip(lst, raws):
        d = mice.setdefault(m, dict(sex=sex, files=[], ev=[]))
        d["files"].append(f)
        for j, (name, r) in enumerate(R):
            if len(d["ev"]) <= j:
                d["ev"].append(dict(name=name, FP01=[], FP08=[], rt=[], ts=[], n=[]))
            e = d["ev"][j]
            k = 0
            for ch in ("FP01", "FP08"):
                x = r[ch]
                if x.size:
                    e[ch].append(x.astype(np.float64))
                    k = x.shape[1]
            e["n"].append(k)
            e["rt"].append(np.ravel(r["Reaction Time"]).astype(float))
            e["ts"].append(np.ravel(r["Timestamps"]).astype(float))
    for d in mice.values():
        for e in d["ev"]:
            for ch in ("FP01", "FP08"):
                e[ch] = np.concatenate(e[ch], 1) if e[ch] else np.empty((0, 0))
            e["rt"], e["ts_files"], e["ts"] = np.concatenate(e["rt"]), e["ts"], np.concatenate(e["ts"])
    return mice


def join(evs, ch):
    x = [e[ch] for e in evs if e[ch].size]
    x = np.concatenate(x, 1) if x else np.empty((3001, 0))
    return x - x.mean(0) if x.shape[1] else x


def ratios(n=60):
    """The mouse schedule, 1,1,1,2,2,2,4,4,4,7,7,7 and so on (Methods, Mouse PRBT)."""
    r, up, boost = [], 1, 0
    while len(r) < n:
        r += [up] * 3
        boost += 1
        up += boost
    return np.array(r[:n])
E
cat > $TMPDIR/t1.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import time
t0=time.time();P=load_mice("PRBP");print(time.time()-t0)
for m,d in P.items():
    e=d["ev"];print(m,d["sex"],len(d["files"]),[(x["name"],x["FP01"].shape[1],len(x["ts"]),len(x["rt"])) for x in e],"tmax",[round(x["ts"].max(),0) if len(x["ts"]) else None for x in e],np.abs(e[0]["FP08"]).max().round(3), np.std(e[0]["FP08"]).round(4))
print(ratios(24), np.cumsum(ratios(24)))
d=P["LEC_1.0"]["ev"];print(d[0]["ts"],d[1]["ts"])
print(files()["code/Mouse/LEC4/PRBP/too few trials/LEC4_4.1_PR_04252018.mat"]["size"],[ (n,r["FP01"].shape) for n,r in raw("code/Mouse/LEC4/PRBP/too few trials/LEC4_4.1_PR_04252018.mat")])
E
$TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
1.8213255405426025
LEC_1.0 M 1 [('Reward', 14, 14, 0), ('Present', 15, 15, 0)] tmax [np.float64(3253.0), np.float64(3330.0)] 5.791 0.8408
LEC_2.0 M 1 [('Reward', 6, 6, 0), ('Present', 7, 7, 0)] tmax [np.float64(3137.0), np.float64(3207.0)] 5.796 1.7171
LEC_2.1 M 1 [('Reward', 22, 22, 0), ('Present', 23, 23, 0)] tmax [np.float64(3230.0), np.float64(3232.0)] 6.386 2.2289
LEC_3.0 M 1 [('Reward', 12, 12, 0), ('Present', 13, 13, 0)] tmax [np.float64(3317.0), np.float64(3333.0)] 4.891 0.2021
LEC_3.1 M 1 [('Reward', 12, 12, 0), ('Present', 13, 13, 0)] tmax [np.float64(2797.0), np.float64(2811.0)] 6.386 2.3053
LEC_4.0 M 1 [('Reward', 17, 17, 0), ('Present', 18, 18, 0)] tmax [np.float64(3304.0), np.float64(3321.0)] 0.589 0.1375
LEC_4.1 M 1 [('Reward', 19, 19, 0), ('Present', 20, 20, 0)] tmax [np.float64(3366.0), np.float64(3382.0)] 5.866 0.9724
LEC2_2.0 F 1 [('Reward', 17, 17, 0), ('Present', 18, 18, 0)] tmax [np.float64(3330.0), np.float64(3346.0)] 0.66 0.1077
LEC2_2.1 F 1 [('Reward', 18, 18, 0), ('Present', 19, 19, 0)] tmax [np.float64(3518.0), np.float64(3521.0)] 6.267 0.9272
LEC2_3.0 F 1 [('Reward', 25, 25, 0), ('Present', 26, 26, 0)] tmax [np.float64(3234.0), np.float64(3241.0)] 6.386 3.8416
LEC2_3.1 F 1 [('Reward', 16, 16, 0), ('Present', 17, 17, 0)] tmax [np.float64(3476.0), np.float64(3489.0)] 5.5 0.3349
LEC3_3.0 M 1 [('Reward', 19, 19, 0), ('Present', 20, 20, 0)] tmax [np.float64(2507.0), np.float64(2518.0)] 6.386 4.0076
LEC3_4.0 M 1 [('Reward', 23, 23, 0), ('Present', 24, 24, 0)] tmax [np.float64(3064.0), np.float64(3072.0)] 1.294 0.1104
LEC3_4.1 M 1 [('Reward', 26, 26, 0), ('Present', 27, 27, 0)] tmax [np.float64(2764.0), np.float64(2765.0)] 4.464 0.497
LEC3_5.0 M 1 [('Reward', 20, 20, 0), ('Present', 21, 21, 0)] tmax [np.float64(3518.0), np.float64(3526.0)] 6.386 2.2677
LEC3_5.1 M 1 [('Reward', 20, 20, 0), ('Present', 20, 20, 0)] tmax [np.float64(3525.0), np.float64(1650.0)] 4.41 0.4611
LEC4_2.0 F 1 [('Reward', 16, 16, 0), ('Present', 17, 17, 0)] tmax [np.float64
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
tx=np.arange(-1000,2001); W=lambda a,b:slice(a+1000,b+1001)
P=load_mice("PRBP"); R=[]
for m,d in P.items():
    r=join(d["ev"][:1],"FP08"); n=r.shape[1]; pres=d["ev"][1]["FP01"].shape[1]
    cum=np.cumsum(ratios(20)); bp=ratios(20)[np.argmin(abs(pres-cum))]
    row=dict(m=m,sex=d["sex"],rew=n,pres=pres,bp_code=bp,bp=ratios()[n-1])
    if n>=10:
      for how in("code","inside"):
        f=rows("alpha",how)
        pw_all=power(r,1000,f)
        for wh,ba in(("all",pw_all.mean((1,2))),("m500_1000",pw_all[:,W(-500,1000)].mean((1,2))),("m300",pw_all[:,W(-300,-200)].mean((1,2)))):
            for c,x in(("first",r[:,:5]),("last",r[:,-5:])):
                pw=power(x,1000,f)[:,W(0,200)].mean(2)
                row[f"{how}_{wh}_{c}"]=db(pw,ba)
    R.append(row)
R=pd.DataFrame(R);print(R.iloc[:,:9].to_string())
for s in("bp_code","bp","rew","pres"): print(s,R[s].mean(),R[s].mode().tolist(),stats.ttest_ind(R[s][R.sex=="M"],R[s][R.sex=="F"]))
for k in [c[:-6] for c in R if c.endswith("_first")]:
    a=paired(R[k+"_last"],R[k+"_first"]);print(k,{q:round(v,3) for q,v in a.items()});print(anova(R[[k+"_first",k+"_last"]].values,R.sex.values,names=["time"]).round(3).to_string())
    D=R[k+"_last"]-R[k+"_first"];ok=D.notna();print("rho pres",stats.spearmanr(D[ok],R.pres[ok])); print(stats.ttest_ind(D[ok&(R.bp_code==4)],D[ok&(R.bp_code==7)]), R.bp_code[ok].value_counts().to_dict())
E
$TMPDIR/v/bin/python $TMPDIR/t2.py
cat > $TMPDIR/t3.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
W=lambda a,b:slice(a+1000,b+1001)
t0=time.time();P=load_mice("PSD");print("load",time.time()-t0)
G=dict(RL=range(12,15),RH=range(18,21),PL=range(21,24),PH=range(15,18))
R=[]
for m,d in P.items():
    E=d["ev"]; row=dict(m=m,sex=d["sex"],nf=len(d["files"]))
    n=np.array([len(e["rt"]) for e in E]); n2=np.array([e["FP01"].shape[1] for e in E]);
    row["acc"]=np.mean([ (n[i]+n[i+3])/(n[i]+n[i+3]+n[i+6]+n[i+9]) for i in range(3)])
    row["rtmismatch"]=(n!=n2).sum()
    X={k:join([E[i] for i in v],"FP01") for k,v in G.items()}
    for k in X: row["n"+k]=X[k].shape[1]
    row["accE"]=(row["nRL"]+row["nPH"])/sum(row["n"+k] for k in X)
    for band,w,ks in(("mdelta",(250,550),("RL","RH")),("mptheta",(500,800),("PL","PH"))):
        f=rows(band); pw={k:power(X[k],1000,f) for k in ks if X[k].shape[1]>=30}
        for k in pw: row[k]=db(pw[k][:,W(*w)].mean(2),pw[k][:,W(-300,-200)].mean((1,2)))
        if len(pw)==2:
            ba=np.concatenate([pw[k][:,W(-300,-200)] for k in ks],2).mean((1,2))
            for k in ks: row[k+"_pool"]=db(pw[k][:,W(*w)].mean(2),ba)
    R.append(row)
R=pd.DataFrame(R);print(R.round(3).to_string());print(time.time()-t0)
for sub in(R,R[R.nf>1]):
    print(len(sub),stats.ttest_1samp(sub.acc,.5),stats.ttest_1samp(sub.accE,.5),(sub.acc.mean()-.5)/sub.acc.std(),stats.ttest_ind(sub.acc[sub.sex=="M"],sub.acc[sub.sex=="F"]))
for lo,hi in(("RL","RH"),("PL","PH"),("RL_pool","RH_pool"),("PL_pool","PH_pool")):
    print(lo,{q:round(v,3) for q,v in paired(R[hi],R[lo]).items()});a=anova(R[[lo,hi]].values,R.sex.values,names=["prob"]);print(a.attrs,"\n",a.round(3))
    D=R[hi]-R[lo];ok=D.notna();print(stats.spearmanr(D[ok],R.acc[ok]),stats.spearmanr(D[ok],R.accE[ok]))
E
$TMPDIR/v/bin/python $TMPDIR/t3.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
W=lambda a,b:slice(a+1000,b+1001)
P=load_mice("5CCPT"); R=[]
for m,d in P.items():
    E=d["ev"]; row=dict(m=m,sex=d["sex"],nf=len(d["files"]))
    n=[len(e["rt"]) for e in E]; row["cnt"]=n[4:12]; row["eeg"]=[e["FP01"].shape[1] for e in E[:4]]
    row["rtH"],row["rtE"]=np.mean(E[4]["rt"]),np.mean(E[8]["rt"])
    X=[join([e],"FP01") for e in E[:4]]; f=rows("theta")
    pw=[power(x,1000,f) if x.shape[1] else None for x in X]
    for i,p in enumerate(pw):
        if p is None: continue
        row["c%d"%i]=db(p[:,W(-500,0)].mean(2),pw[0][:,W(-800,-700)].mean((1,2)))
        row["o%d"%i]=db(p[:,W(-500,0)].mean(2),p[:,W(-800,-700)].mean((1,2)))
        row["p%d"%i]=db(p[:,W(-500,0)].mean(2),np.concatenate([q[:,W(-800,-700)] for q in pw if q is not None],2).mean((1,2)))
    R.append(row)
    print(m,[e["name"] for e in E][:12] if m in("LEC_2.1","LEC2_1.1") else "", [round(float(np.median(e["rt"])),3) if len(e["rt"]) else None for e in E])
R=pd.DataFrame(R);print(R.round(3).to_string())
ok=R.eeg.apply(min)>=30;print("n30",ok.sum(),R.sex[ok].value_counts().to_dict())
for q in "cop":
  for o in(ok,ok|True):
    S=R[o];Y=S[[q+"3",q+"2",q+"1",q+"0"]].rename(columns=str).values # nogoE goE nogoH goH
    Y=np.stack([Y[:,[0,2]],Y[:,[1,3]]],1) # resp(nogo,go) x diff(E,H)
    a=anova(Y,S.sex.values,names=["resp","diff"]);print(q,a.attrs,Y.mean(0).round(2).tolist());print(a.round(3).to_string());print({k:round(v,3) for k,v in paired(S[q+"0"],S[q+"2"]).items()})
C=np.array(R.cnt.tolist())
for nm,o in(("all",ok|True),("noLEC",~R.m.str.startswith("LEC_")),("ok",ok)):
    c=C[o];s=R.sex[o].values
    h=c[:,[4,0]]/(c[:,[4,0]]+c[:,[5,1]]);fa=c[:,[7,3]]/(c[:,[7,3]]+c[:,[6,2]])
    zh,zf=zrates(c[:,[4,0]],c[:,[4,0]]+c[:,[5,1]],c[:,[7,3]],c[:,[7,3]]+c[:,[6,2]],"code")
    rt=R[["rtE","rtH"]][o].values.copy(); rt[rt.max(1)>20]/=1000
    print(nm,len(s),{k:(v.mean(0).round(3).tolist(),[ (k2,round(F,2),round(p,3)) for k2,(F,p) in anova(v,s,names=["diff"])[["F","p"]].T.items()]) for k,v in dict(hit=h,fa=fa,d=zh-zf,c=-(zh+zf)/2,rt=rt).items()})
E
$TMPDIR/v/bin/python $TMPDIR/t4.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t5.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
W=lambda a,b:slice(a+2000,b+2001)
P=load_mice("C2",mouse_c2_files()); R=[]
for m,d in P.items():
    E=d["ev"]; row=dict(m=m,sex=d["sex"],nf=len(d["files"]),n=[e["FP01"].shape[1] for e in E],names=[e["name"] for e in E][:3] )
    row["acc"]=row["n"][0]/sum(row["n"][:3]);row["accR"]=row["n"][0]/sum(row["n"][:2])
    for th in(1,None):
        q="" if th else "all"
        for k,e in(("lo",E[0]),("hi",E[1])):
            x=e["FP01"]; x=x[:,(abs(x)<=th).all(0)] if th else x
            x=x-x.mean(0); row["n"+k+q]=x.shape[1]
            if x.shape[1]:
                p=power(x,1000,rows("mdelta"));row[k+q]=db(p[:,W(250,550)].mean(2),p[:,W(-300,-200)].mean((1,2)))
    row["accT"]=row["nlo"]/(row["nlo"]+row["nhi"]); R.append(row)
R=pd.DataFrame(R);print(R.round(3).to_string())
for a in("acc","accR","accT"): print(a,R[a].mean(),stats.ttest_1samp(R[a],.5),(R[a].mean()-.5)/R[a].std())
for q in("","all"): print({k:round(v,3) for k,v in paired(R["hi"+q],R["lo"+q]).items()})
E
$TMPDIR/v/bin/python $TMPDIR/t5.py
```

```
m sex  rew  pres  bp_code   bp  code_all_first  code_all_last  code_m500_1000_first
0    LEC_1.0   M   14    15        4   11      -18.461464      -2.534246            -18.798426
1    LEC_2.0   M    6     7        2    2             NaN            NaN                   NaN
2    LEC_2.1   M   22    23        4   29       -8.711819      -2.564939             -3.552851
3    LEC_3.0   M   12    13        4    7       -3.455369      -3.846353              0.241475
4    LEC_3.1   M   12    13        4    7       -4.089921       0.519112             -4.747975
5    LEC_4.0   M   17    18        4   16       -2.533957       4.870956             -2.743762
6    LEC_4.1   M   19    20        4   22       -6.926604       3.111613             -7.255211
7   LEC2_2.0   F   17    18        4   16       -5.905061      -4.123309             -3.913629
8   LEC2_2.1   F   18    19        4   16       -7.016809      -7.829515             -7.671923
9   LEC2_3.0   F   25    26        7   37        1.074386       0.332244              0.291693
10  LEC2_3.1   F   16    17        4   16       -1.882608      -2.582347              0.217204
11  LEC3_3.0   M   19    20        4   22        1.902813       3.429443              1.453124
12  LEC3_4.0   M   23    24        4   29       -5.556459      -3.620687             -3.962889
13  LEC3_4.1   M   26    27        7   37       -2.803831      -8.004780             -1.216783
14  LEC3_5.0   M   20    21        4   22      -32.141460       5.164240            -32.438103
15  LEC3_5.1   M   20    20        4   22       -7.859818       0.788902             -8.454154
16  LEC4_2.0   F   16    17        4   16       -3.129524       0.877089             -3.203835
17  LEC4_2.1   F   18    19        4   16       -4.326270      -7.838261             -1.686213
18  LEC4_3.0   F   25    26        7   37       -4.307105       3.245988             -5.038860
[... 105 more lines not kept]
```

```
Exit code 1
/tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
LEC_2.1 ['Std Cor Choice 1.5s', 'Hold Cor Choice 1.5s', 'Std Cor Choice 3s', 'Hold Cor Choice 3s', 'Std Cor Pres 1.5s', 'Std Incor Pres 1.5s', 'Hold Cor Pres 1.5s', 'Hold Incor Pres 1.5s', 'Std Cor Pres 3s', 'Std Incor Pres 3s', 'Hold Cor Pres 3s', 'Hold Incor Pres 3s'] [-1.69, -1.5, -1.56, -3.0, 1.69, 2.33, 1.5, 1.24, 1.56, 2.09, 3.0, 1.99]
LEC_3.1  [-1.6, -1.5, -1.8, -3.0, 1.6, None, 1.5, 1.159, 1.8, None, 3.0, 2.03]
LEC_4.1  [-1.29, -1.5, -1.685, -3.0, 1.29, 1.064, 1.5, 1.03, 1.685, 2.55, 3.0, 1.27]
LEC2_1.1 ['Std Cor Choice 2s', 'Hold Cor Choice 2s', 'Std Cor Choice 4s', 'Hold Cor Choice 4s', 'Std Cor Pres 2s', 'Std Incor Pres 2s', 'Hold Cor Pres 2s', 'Hold Incor Pres 2s', 'Std Cor Pres 4s', 'Std Incor Pres 4s', 'Hold Cor Pres 4s', 'Hold Incor Pres 4s'] [-1.675, -2.0, -2.5, -4.0, 1.675, 2.1, 2.0, None, 2.5, 2.91, 4.0, None]
LEC2_2.0  [-1.019, -2.0, -4.51, -4.0, 1.019, 2.71, 2.0, None, 4.51, None, 4.0, None]
Traceback (most recent call last):
  File "/tmp/claude-1001/t4.py", line 13, in <module>
    row["c%d"%i]=db(p[:,W(-500,0)].mean(2),pw[0][:,W(-800,-700)].mean((1,2)))
                                           ~~~~~^^^^^^^^^^^^^^^^
TypeError: 'NoneType' object is not subscriptable
```

```
m sex  nf                           n                                     names    acc   accR  nlo     lo  nhi     hi  nloall  loall  nhiall  hiall   accT
0   EWDF2_1.0   F   5  [214, 43, 43, 214, 42, 41]  [Correct(R), Incorrect(R), Incorrect(P)]  0.713  0.833  159  6.737   34  4.514     214  2.719      43 -2.591  0.824
1   EWDF2_1.1   F   5  [204, 51, 45, 201, 48, 42]  [Correct(R), Incorrect(R), Incorrect(P)]  0.680  0.800  165  6.772   41  5.703     204  5.628      51  8.885  0.801
2   EWDF2_2.0   F   5  [194, 52, 54, 190, 52, 53]  [Correct(R), Incorrect(R), Incorrect(P)]  0.647  0.789  194 -0.236   51  2.149     194 -0.236      52  2.333  0.792
3   EWDF2_2.1   F   5  [202, 94, 96, 179, 68, 68]  [Correct(R), Incorrect(R), Incorrect(P)]  0.515  0.682  122 -3.432   51 -0.718     202 -3.336      94  0.309  0.705
4   EWDF2_4.0   F   5  [248, 44, 43, 236, 35, 32]  [Correct(R), Incorrect(R), Incorrect(P)]  0.740  0.849  235 -5.362   33 -4.509     248 -2.126      44  4.816  0.877
5   EWDF2_4.1   F   5  [163, 55, 56, 156, 51, 51]  [Correct(R), Incorrect(R), Incorrect(P)]  0.595  0.748  159  0.514   49 -0.459     163  3.298      55 -6.572  0.764
6    EWD2_1.1   M   5  [225, 33, 38, 225, 33, 37]  [Correct(R), Incorrect(R), Incorrect(P)]  0.760  0.872  223  0.041   33  1.241     225 -0.033      33  1.241  0.871
7    EWD2_2.0   M   6  [214, 36, 34, 210, 35, 33]  [Correct(R), Incorrect(R), Incorrect(P)]  0.754  0.856  209 -1.671   36 -0.961     214 -3.462      36 -0.961  0.853
8    EWD2_3.0   M   6  [239, 67, 68, 235, 63, 64]  [Correct(R), Incorrect(R), Incorrect(P)]  0.639  0.781  229 -5.236   62 -3.747     239 -3.636      67  0.558  0.787
9    EWD2_3.1   M   5  [188, 46, 53, 187, 45, 51]  [Correct(R), Incorrect(R), Incorrect(P)]  0.655  0.803  170 -0.661   36  5.327     188  4.667      46  3.717  0.825
10   EWD2_4.0   M   5  [162, 54, 54, 162, 54, 53]  [Correct(R), Incorrect(R), Incorrect(P)]  0.600  0.750  159 -5.165   51 -4.507     162 -3.248      54 -3.883  0.757
11   EWD
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/pw\[0\]\[:,W(-800,-700)\].mean((1,2))/(pw[0] if pw[0] is not None else p)[:,W(-800,-700)].mean((1,2))/' t4.py
sed -i '/^    print(m,\[e\["name"\]/d' t4.py; cd - >/dev/null; $TMPDIR/v/bin/python -W ignore $TMPDIR/t4.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2b.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
P=load_mice("PRBP"); m=[];F=[];L=[];S=[]
for k,d in P.items():
    r=join(d["ev"][:1],"FP08")
    if r.shape[1]<10: continue
    f=rows("alpha");ba=power(r,1000,f)[:,700:801].mean((1,2))
    a,b=[db(power(x,1000,f)[:,1000:1201].mean(2),ba) for x in(r[:,:5],r[:,-5:])]
    m.append(k);F.append(a);L.append(b);S.append(d["sex"])
F,L,S=map(np.array,(F,L,S))
for i in range(len(m)):
    o=np.arange(len(m))!=i;a=anova(np.c_[F,L][o],S[o],names=["time"]);p=paired(L[o],F[o]);print(m[i],S[i],round(p["t"],2),round(p["p"],3),round(p["d"],2),a.F.round(2).to_dict(),a.p.round(3).to_dict())
# duplicate epochs?
import collections,hashlib
for t in("PRBP","PSD","5CCPT"):
    h=collections.defaultdict(list)
    for k,d in load_mice(t).items():
        evs=d["ev"] if t=="PRBP" else d["ev"][12:] if t=="PSD" else d["ev"][:4]
        for j,e in enumerate(evs):
            for c in range(e["FP01"].shape[1]): h[hashlib.md5(e["FP01"][:,c].tobytes()).hexdigest()].append((k,j,c))
    dup=[v for v in h.values() if len(v)>1];print(t,"epochs",sum(map(len,h.values())),"dup groups",len(dup),collections.Counter(tuple(sorted({(x[0],x[1]) for x in v})) for v in dup).most_common(12))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/t2b.py
```

```
Exit code 1
           m sex  nf                               cnt                 eeg    rtH    rtE     c0     o0      p0     c1     o1      p1     c2     o2     p2     c3     o3      p3
0    LEC_2.1   M   3        [37, 1, 8, 3, 39, 5, 4, 7]      [37, 8, 39, 4]  1.621  1.646  2.594  2.594   1.227  2.862  5.608   1.496  3.343  0.919  1.976 -0.066 -3.640  -1.433
1    LEC_3.1   M   1          [3, 0, 3, 2, 3, 0, 6, 1]        [3, 3, 3, 6]  1.567  1.647  3.774  3.774   3.354 -6.989  0.997  -7.409  5.364  5.301  4.944  3.598  1.869   3.179
2    LEC_4.1   M   3       [15, 2, 10, 5, 24, 5, 7, 3]     [15, 10, 24, 7]  1.545  1.751  1.418  1.418   2.753 -6.494 -7.738  -5.159 -0.474  3.087  0.861  1.490  8.057   2.825
3   LEC2_1.1   F  11     [14, 2, 21, 0, 51, 13, 20, 0]    [14, 21, 51, 20]  1.668  2.659  0.556  0.556  -1.063  1.213 -1.219  -0.405  0.882 -0.758 -0.737  1.527  0.109  -0.092
4   LEC2_2.0   F   3        [2, 3, 23, 0, 5, 0, 27, 0]      [2, 23, 5, 27]  1.019  4.404 -0.205 -0.205   1.495 -1.639  0.348   0.061 -1.851  0.930 -0.151 -1.899 -0.381  -0.199
5   LEC2_3.0   F   1         [0, 0, 10, 0, 2, 0, 9, 0]       [0, 10, 2, 9]    NaN  4.685    NaN    NaN     NaN -1.317 -1.317   0.269  0.363  0.363 -0.890  0.624  0.624  -1.977
6   LEC2_3.1   F   3       [7, 1, 20, 1, 21, 0, 18, 4]     [7, 20, 21, 18]  2.054  2.561  1.155  1.155   2.449 -1.219  0.354   0.076  0.089  1.673  1.383 -2.583 -1.121  -1.288
7   LEC3_3.0   M   5     [57, 1, 36, 4, 73, 2, 33, 10]    [57, 36, 73, 33]  1.581  1.795  0.029  0.029   0.287 -3.842 -1.565  -3.585  0.097 -1.301  0.354 -6.096  0.628  -5.839
8   LEC3_4.0   M   5  [81, 14, 29, 12, 99, 10, 23, 20]    [82, 29, 99, 23]  1.421  1.555  0.241  0.241  -0.825  3.286  4.738   2.220  3.444  0.738  2.378 -3.640  2.062  -4.706
9   LEC3_4.1   M   6             [87, 8, 24, 98, 7, 9]     [87, 24, 98, 9]  1.505  2.211 -0.617 -0.617  -3.797  3.955  0.165   0.776  5.589  0.847  2.410 -3.527 -3.552  -6.707
10  LEC3_5.0   M   5      [21, 4, 43, 3, 38, 7, 41, 
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
from concurrent.futures import ThreadPoolExecutor
files();pt=tsv("participants.tsv")
def g(s):
    e=tsv(f"{s}/eeg/{s}_task-{TASK}_events.tsv");e["c"]=e.value.astype(int)&255
    j=json.loads(fetch(f"{s}/eeg/{s}_task-{TASK}_eeg.json"))
    return s,e,j
with ThreadPoolExecutor(12) as x: D=list(x.map(g,pt.participant_id))
import pickle,os;pickle.dump([(s,e) for s,e,j in D],open(os.environ["TMPDIR"]+"/ev.pkl","wb"))
al=collections=None
for s,e,j in D:
    c=e.c.value_counts().to_dict();v=e.value
    k=lambda *a:sum(c.get(i,0) for i in a)
    on=lambda q:e.onset[e.c==q]
    print(s,int(pt.UH2_ID[pt.participant_id==s].iloc[0]),j["RecordingDuration"],j["SamplingFrequency"],j["EEGChannelCount"],"go",k(1,2,3,4,5),"nogo",k(6),"mask",k(22),"hit",k(*range(11,16)),"cr",k(30),"miss",k(80),"FA",k(*range(61,66)),"inc",k(*range(41,46)),"|plt",k(31),k(32),k(39),"|pr tick",k(116),"fb",k(117),"slop",k(118),k(119),"lvl",k(121),k(122),"span",round(on(116).max()-on(116).min(),0) if k(116) else None,"hi!=ff",int(((v//256)!=255).sum()),"other",{q:n for q,n in c.items() if q not in(1,2,3,4,5,6,22,30,80,31,32,39,116,117,118,119,121,122,21,23,25) and not 11<=q<=15 and not 41<=q<=45 and not 61<=q<=65})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/ev.py
```

```
LEC_1.0 M 2.03 0.057 0.64 {'time': 4.5, 'sex': 0.67, 'time x sex': 2.76} {'time': 0.048, 'sex': 0.423, 'time x sex': 0.114}
LEC_2.1 M 2.18 0.042 0.67 {'time': 5.38, 'sex': 1.77, 'time x sex': 3.51} {'time': 0.032, 'sex': 0.2, 'time x sex': 0.078}
LEC_3.0 M 2.36 0.029 0.71 {'time': 6.54, 'sex': 1.65, 'time x sex': 4.4} {'time': 0.02, 'sex': 0.216, 'time x sex': 0.05}
LEC_3.1 M 2.22 0.039 0.68 {'time': 5.61, 'sex': 1.4, 'time x sex': 3.68} {'time': 0.029, 'sex': 0.252, 'time x sex': 0.071}
LEC_4.0 M 2.15 0.044 0.66 {'time': 5.22, 'sex': 1.7, 'time x sex': 3.38} {'time': 0.035, 'sex': 0.209, 'time x sex': 0.083}
LEC_4.1 M 2.11 0.049 0.64 {'time': 4.93, 'sex': 1.46, 'time x sex': 3.14} {'time': 0.039, 'sex': 0.243, 'time x sex': 0.093}
LEC2_2.0 F 2.29 0.034 0.69 {'time': 4.99, 'sex': 1.27, 'time x sex': 3.38} {'time': 0.038, 'sex': 0.275, 'time x sex': 0.082}
LEC2_2.1 F 2.37 0.029 0.73 {'time': 5.33, 'sex': 2.44, 'time x sex': 3.12} {'time': 0.033, 'sex': 0.136, 'time x sex': 0.094}
LEC2_3.0 F 2.37 0.029 0.71 {'time': 5.32, 'sex': 1.15, 'time x sex': 3.13} {'time': 0.033, 'sex': 0.298, 'time x sex': 0.094}
LEC2_3.1 F 2.37 0.029 0.71 {'time': 5.32, 'sex': 1.11, 'time x sex': 3.13} {'time': 0.033, 'sex': 0.307, 'time x sex': 0.094}
LEC3_3.0 M 2.3 0.033 0.7 {'time': 6.14, 'sex': 2.06, 'time x sex': 4.09} {'time': 0.023, 'sex': 0.168, 'time x sex': 0.058}
LEC3_4.0 M 2.29 0.034 0.69 {'time': 6.06, 'sex': 1.33, 'time x sex': 4.03} {'time': 0.024, 'sex': 0.264, 'time x sex': 0.06}
LEC3_4.1 M 2.53 0.02 0.75 {'time': 7.9, 'sex': 1.38, 'time x sex': 5.42} {'time': 0.012, 'sex': 0.255, 'time x sex': 0.032}
LEC3_5.0 M 2.55 0.02 0.68 {'time': 7.4, 'sex': 0.42, 'time x sex': 3.68} {'time': 0.014, 'sex': 0.523, 'time x sex': 0.071}
LEC3_5.1 M 2.13 0.046 0.66 {'time': 5.08, 'sex': 0.89, 'time x sex': 3.26} {'time': 0.037, 'sex': 0.359, 'time x sex': 0.088}
LEC4_2.0 F 2.23 0.038 0.68 {'time': 4.75, 'sex': 1.06, 'time x sex': 3.65} {'time': 0.043, 'sex': 0.317, 'time x sex': 0.072}
LEC4_
[... 7 more lines not kept]
```

```
sub-001 1 2227 512 64 go 396 nogo 37 mask 141 hit 154 cr 34 miss 20 FA 2 inc 5 |plt 2 0 0 |pr tick 4 fb 229 slop 0 0 lvl 0 0 span 540.0 hi!=ff 0 other {17: 85, 7: 70, 81: 66, 83: 53, 86: 18, 19: 11, 8: 10, 0: 6, 82: 4, 36: 2, 9: 1}
sub-002 2 2586 512 64 go 180 nogo 36 mask 108 hit 159 cr 36 miss 14 FA 0 inc 4 |plt 200 94 106 |pr tick 5 fb 345 slop 7 7 lvl 0 0 span 720.0 hi!=ff 0 other {40: 96, 7: 71, 50: 71, 56: 64, 57: 64, 81: 56, 83: 53, 59: 23, 82: 15, 86: 13, 84: 5, 60: 4, 254: 3, 69: 3, 66: 3, 67: 3, 46: 2, 47: 2, 255: 1, 0: 1, 33: 1}
sub-003 3 2703 512 64 go 180 nogo 36 mask 108 hit 166 cr 36 miss 10 FA 0 inc 3 |plt 200 113 87 |pr tick 5 fb 572 slop 9 9 lvl 0 0 span 720.0 hi!=ff 0 other {40: 96, 7: 71, 82: 68, 84: 64, 50: 59, 56: 43, 57: 43, 59: 19, 46: 18, 47: 18, 60: 12, 66: 12, 67: 12, 0: 4, 86: 4, 69: 4, 81: 3, 83: 3, 254: 1}
sub-004 4 2507 512 64 go 180 nogo 36 mask 108 hit 153 cr 32 miss 15 FA 3 inc 12 |plt 200 102 98 |pr tick 399 fb 229 slop 2 2 lvl 8 8 span 409.0 hi!=ff 0 other {40: 96, 7: 71, 50: 68, 82: 57, 84: 50, 60: 43, 67: 43, 66: 42, 59: 23, 81: 14, 83: 13, 56: 13, 57: 13, 69: 12, 86: 8, 0: 5, 46: 5, 47: 5, 126: 1}
sub-005 5 2589 512 64 go 180 nogo 36 mask 108 hit 170 cr 35 miss 6 FA 1 inc 4 |plt 200 171 29 |pr tick 707 fb 498 slop 4 4 lvl 10 10 span 722.0 hi!=ff 0 other {40: 96, 7: 71, 81: 55, 83: 49, 46: 45, 47: 45, 50: 33, 86: 20, 59: 18, 82: 16, 56: 16, 57: 16, 60: 14, 66: 14, 67: 14, 254: 5, 69: 3, 84: 2}
sub-006 6 2398 512 64 go 180 nogo 36 mask 108 hit 144 cr 35 miss 28 FA 1 inc 7 |plt 200 111 89 |pr tick 493 fb 176 slop 17 17 lvl 7 7 span 504.0 hi!=ff 0 other {40: 96, 7: 71, 81: 61, 83: 47, 50: 43, 46: 35, 47: 35, 56: 32, 57: 32, 86: 23, 59: 18, 82: 10, 60: 6, 67: 6, 254: 5, 69: 5, 66: 5, 84: 1, 126: 1}
sub-007 7 2889 512 64 go 180 nogo 36 mask 108 hit 113 cr 36 miss 63 FA 0 inc 3 |plt 200 139 60 |pr tick 710 fb 314 slop 3 3 lvl 8 8 span 722.0 hi!=ff 0 other {40: 96, 7: 71, 50: 67, 82: 60, 56: 58, 57: 58, 84: 53, 59: 23, 81: 11, 83: 10, 
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/al.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));pt=tsv("participants.tsv")
S=excel("code/UH2DATA.xlsx","Sheet1");C=excel("code/UH2DATA.xlsx","ForCorrelation");print(C.columns.tolist())
C=C.iloc[:,:9];C.columns=["ID","sex","age","first","last","ID2","age2","bp","sec"];C=C[C.ID.notna()]
S=S[pd.to_numeric(S.ID,errors="coerce").notna()].set_index("ID")
t=[]
for s,u in zip(pt.participant_id,pt.UH2_ID):
    e=ev[s];k=e.onset[e.c==116].values;l=e.onset[e.c==121].values;st=k.min() if len(k) else np.nan
    t.append(dict(ID=u,ticks=len(k),span=np.ptp(k) if len(k) else np.nan,lv=len(l),lv_after=int((l>=st-1.5).sum()),l0=round(l[0]-st,1) if len(l) else None,sheetbp=S.Brekpoint.get(u),sheetT=S.SessTime.get(u)))
t=pd.DataFrame(t).set_index("ID");print(t.to_string())
C=C.set_index("ID");C["ticks"]=t.ticks;ids=[int(i) for i in C.index]
o=sorted(ids,key=lambda i:"%d_PRBP"%i);C["sec_order"]=t.ticks.reindex(o).values
o2=sorted(ids,key=str)
print("corr sec~ticks by ID",stats.pearsonr(C.sec,C.ticks),"by filename order",stats.pearsonr(C.sec,C.sec_order), stats.pearsonr(C.sec,t.ticks.reindex(o2).values), (C.sec_order-C.sec).describe())
d=C["last"]-C["first"];ok=C.bp.notna();print("n",ok.sum())
print("paper rho",stats.spearmanr(d[ok],C.bp[ok]),"sec",stats.spearmanr(C.sec[ok],C.bp[ok]),"true ticks",stats.spearmanr(C.ticks[ok],C.bp[ok]))
print(paired(C["last"],C["first"]))
sx=np.where(C.sex==2,"M","F")
for nm,m in(("all",ok|True),("no46",C.index!=46),("no40",C.index!=40)): print(nm,anova(C.loc[m,["first","last"]].values,sx[m],names=["time"]).round(3))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/al.py
```

```
['ID', 'sex', 'age', 'First', 'Last', 'ID.1', 'Age', 'Brekpoint', 'Seconds']
    ticks        span  lv  lv_after    l0  sheetbp  sheetT
ID                                                        
1       4  539.982422   0         0   NaN      NaN     NaN
2       5  719.976562   0         0   NaN      7.0  713.75
3       5  719.972656   0         0   NaN      9.0  719.63
4     399  408.984375   8         8   4.3      7.0  698.85
5     707  721.972656  10        10   4.5      9.0  718.41
6     493  503.982422   7         7   5.2      6.0  501.20
7     710  721.970703   8         8   6.9      7.0  716.56
8     708  721.974609   8         8   3.8      7.0  718.96
9     476  481.980469   7         7   4.3      6.0  479.56
10    568  574.978516   7         7  15.9      6.0  570.48
11    603  611.978516   8         8   3.4      7.0  609.72
12    706  721.970703   9         9   3.3      8.0  719.34
13    711  721.972656  10        10   4.3      9.0  718.62
14    289  295.990234   6         6  10.9      5.0  289.22
15    715  721.970703   8         8  10.8      7.0  717.22
16    703  721.974609  10        10   2.5      9.0  720.04
17    711  721.974609   8         8   6.1      7.0  717.66
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/lay.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import collections,hashlib
from concurrent.futures import ThreadPoolExecutor
for t in("PRBP","PSD","5CCPT","C2"):
    l=mouse_files(t) if t!="C2" else mouse_c2_files()
    with ThreadPoolExecutor(8) as x: R=list(x.map(raw,[f for f,_,_ in l]))
    ly=collections.defaultdict(list);H=collections.defaultdict(set)
    for (f,m,s),r in zip(l,R):
        ly[tuple(n for n,_ in r)].append((m,f.split("/")[-1]))
        for n,q in r:
            x=q["FP01"]
            for c in range(x.shape[1] if x.size else 0): H[hashlib.md5(x[:,c].tobytes()).hexdigest()].add(f.split("/")[-1])
    print("==",t,len(l),"layouts",len(ly))
    for k,v in ly.items(): print(len(v),k if len(k)<26 else len(k),v if len(v)<8 else v[:2])
    p=collections.Counter(tuple(sorted(v)) for v in H.values() if len(v)>1);print("shared epochs between files",p)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/lay.py
```

```
== PRBP 23 layouts 1
23 ('Reward', 'Present') [('LEC_1.0', 'LEC1.0_ProgR_05-12-17.mat'), ('LEC_2.0', 'LEC2.0_ProgR_05-13-17.mat')]
shared epochs between files Counter()
== PSD 143 layouts 1
143 ('Pres 90 Rewarded Correct', 'Pres 80 Rewarded Correct', 'Pres 70 Rewarded Correct', 'Pres 90 Punished Correct', 'Pres 80 Punished Correct', 'Pres 70 Punished Correct', 'Pres 90 Rewarded Incorrect', 'Pres 80 Rewarded Incorrect', 'Pres 70 Rewarded Incorrect', 'Pres 90 Punished Incorrect', 'Pres 80 Punished Incorrect', 'Pres 70 Punished Incorrect', '90 Rewarded Correct', '80 Rewarded Correct', '70 Rewarded Correct', '90 Punished Correct', '80 Punished Correct', '70 Punished Correct', '90 Rewarded Incorrect', '80 Rewarded Incorrect', '70 Rewarded Incorrect', '90 Punished Incorrect', '80 Punished Incorrect', '70 Punished Incorrect') [('LEC_1.0', 'LEC1.0_PSD3Pair20e_07-19-17.mat'), ('LEC_2.0', 'LEC2.0_PSD3Pair20e_07-21-17.mat')]
shared epochs between files Counter()
== 5CCPT 116 layouts 3
86 ('Std Cor Choice 1.5s', 'Hold Cor Choice 1.5s', 'Std Cor Choice 3s', 'Hold Cor Choice 3s', 'Std Cor Pres 1.5s', 'Std Incor Pres 1.5s', 'Hold Cor Pres 1.5s', 'Hold Incor Pres 1.5s', 'Std Cor Pres 3s', 'Std Incor Pres 3s', 'Hold Cor Pres 3s', 'Hold Incor Pres 3s') [('LEC_2.1', 'LEC2.1_51V1.5-3rng_05-04-17.mat'), ('LEC_2.1', 'LEC2.1_51V1.5-3rng_05-05-17.mat')]
18 ('Std Cor Choice 2s', 'Hold Cor Choice 2s', 'Std Cor Choice 4s', 'Hold Cor Choice 4s', 'Std Cor Pres 2s', 'Std Incor Pres 2s', 'Hold Cor Pres 2s', 'Hold Incor Pres 2s', 'Std Cor Pres 4s', 'Std Incor Pres 4s', 'Hold Cor Pres 4s', 'Hold Incor Pres 4s') [('LEC2_1.1', 'LEC21.1_51Var_2-4Rand_11-30-17.mat'), ('LEC2_1.1', 'LEC21.1_51Var_2-4Rand_12-01-17.mat')]
12 ('Std Cor Choice 1.5s', 'Hold Cor Choice 1.5s', 'Std Cor Choice 3s', 'Hold Cor Choice 3s', 'Std Cor Pres 1.5s', 'Std Incor Pres 1.5s', 'Hold Cor Pres 1.5s', 'Std Cor Pres 3s', 'Std Incor Pres 3s', 'Hold Cor Pres 3s') [('LEC3_4.1', 'LEC34.1_5to1Var_FvS_04-05-18.mat'), ('LEC3_4.1', 'LEC3
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/al2.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
C=excel("code/UH2DATA.xlsx","ForCorrelation").iloc[:,:9];C.columns=["ID","sex","age","first","last","ID2","age2","bp","sec"];C=C[C.ID.notna()]
pt=tsv("participants.tsv").set_index("UH2_ID");ids=C.ID.astype(int).tolist()
S=excel("code/UH2DATA.xlsx","Sheet1").set_index("ID").Brekpoint
def go(nm,order):
    D=pd.DataFrame(dict(id=order,first=C["first"].values,last=C["last"].values,sec=C.sec.values));D["sex"]=pt.sex.reindex(order).values;D["bp"]=[S.get(i,np.nan) for i in order]
    k=D.sec>100; a=anova(D.loc[k,["first","last"]].values,D.sex[k].values,names=["time"]);d=D["last"]-D["first"];o=D.bp.notna()
    print(nm,paired(D["last"][k],D["first"][k])["t"],a.attrs,a.F.round(2).to_dict(),a.p.round(3).to_dict(),"rho",stats.spearmanr(d[o],D.bp[o]),"k",stats.spearmanr(d[o&k],D.bp[o&k]),"sec",stats.spearmanr(D.sec[o],D.bp[o]))
fn=sorted(ids,key=lambda i:"%d_PRBP"%i)
go("by ID",ids);go("by filename",fn)
sx=pt.sex; go("M first,filename",[i for i in fn if sx[i]=="M"]+[i for i in fn if sx[i]=="F"]);go("F first",[i for i in fn if sx[i]=="F"]+[i for i in fn if sx[i]=="M"])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/al2.py
```

```
by ID 6.14792015719933 {'n': 52, 'M': 23, 'F': 29} {'time': 36.52, 'sex': 3.56, 'time x sex': 0.0} {'time': 0.0, 'sex': 0.065, 'time x sex': 0.973} rho SignificanceResult(statistic=np.float64(-0.2788172994391302), pvalue=np.float64(0.045328671304555805)) k SignificanceResult(statistic=np.float64(-0.26508288139882796), pvalue=np.float64(0.060118425729338336)) sec SignificanceResult(statistic=np.float64(-0.14638921245897635), pvalue=np.float64(0.3004083534576902))
by filename 6.14792015719933 {'n': 52, 'M': 23, 'F': 29} {'time': 36.4, 'sex': 0.45, 'time x sex': 0.02} {'time': 0.0, 'sex': 0.503, 'time x sex': 0.902} rho SignificanceResult(statistic=np.float64(0.0023751592001440337), pvalue=np.float64(0.9866670312701448)) k SignificanceResult(statistic=np.float64(-0.02802533015313018), pvalue=np.float64(0.8452227335961824)) sec SignificanceResult(statistic=np.float64(0.539217501956963), pvalue=np.float64(3.714922970260784e-05))
M first,filename 6.14792015719933 {'n': 52, 'M': 24, 'F': 28} {'time': 38.49, 'sex': 3.06, 'time x sex': 0.97} {'time': 0.0, 'sex': 0.086, 'time x sex': 0.329} rho SignificanceResult(statistic=np.float64(0.2185586308428834), pvalue=np.float64(0.11956022986105917)) k SignificanceResult(statistic=np.float64(0.21053348481090525), pvalue=np.float64(0.13809739995810427)) sec SignificanceResult(statistic=np.float64(0.031464317050688924), pvalue=np.float64(0.8247563502958479))
F first 6.14792015719933 {'n': 52, 'M': 23, 'F': 29} {'time': 35.98, 'sex': 3.73, 'time x sex': 0.39} {'time': 0.0, 'sex': 0.059, 'time x sex': 0.533} rho SignificanceResult(statistic=np.float64(0.23716404457734497), pvalue=np.float64(0.09047683130181622)) k SignificanceResult(statistic=np.float64(0.23194998260237285), pvalue=np.float64(0.10146115444786481)) sec SignificanceResult(statistic=np.float64(0.09749745985355844), pvalue=np.float64(0.49169569434402155))
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dup.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
for a,b in (("code/Mouse/LEC3/5CCPT/1.5s-3s Rand/LEC34.1_5to1Var_FvS_04-09-18.mat","code/Mouse/LEC3/5CCPT/1.5s-3s Rand/LEC34.1_5to1Var_FvS_04-10-18.mat"),("code/Mouse/C2/Males/PLT/EWD2_3.0_PLT_D2_110320.mat","code/Mouse/C2/Males/PLT/EWD2_3.0_PLT_D3_110320.mat")):
    A,B=raw(a),raw(b);print(files()[a]["size"],files()[b]["size"],files()[a]["id"][:40],files()[b]["id"][:40])
    for (n,x),(n2,y) in zip(A,B): print(n,n2,x["FP01"].shape,y["FP01"].shape,"same ts",np.array_equal(x["Timestamps"],y["Timestamps"]),"same rt",np.array_equal(x["Reaction Time"],y["Reaction Time"],equal_nan=False), [len(np.intersect1d(x["Timestamps"],y["Timestamps"]))])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/dup.py
```

```
2385061 1758433 MD5E-s2385061--e36a0e8119561ba35d74d60be MD5E-s1758433--3bbf462bfe1acdbb8fc22193f
Std Cor Choice 1.5s Std Cor Choice 1.5s (3001, 20) (3001, 15) same ts False same rt False [15]
Hold Cor Choice 1.5s Hold Cor Choice 1.5s (3001, 5) (3001, 4) same ts False same rt False [4]
Std Cor Choice 3s Std Cor Choice 3s (3001, 21) (3001, 14) same ts False same rt False [14]
Hold Cor Choice 3s Hold Cor Choice 3s (3001, 2) (3001, 1) same ts False same rt False [1]
Std Cor Pres 1.5s Std Cor Pres 1.5s (3001, 20) (3001, 15) same ts False same rt False [15]
Std Incor Pres 1.5s Std Incor Pres 1.5s (0, 0) (1, 0) same ts True same rt False [0]
Hold Cor Pres 1.5s Hold Cor Pres 1.5s (3001, 5) (3001, 4) same ts False same rt False [4]
Std Cor Pres 3s Std Cor Pres 3s (3001, 21) (3001, 14) same ts False same rt False [14]
Std Incor Pres 3s Std Incor Pres 3s (3001, 3) (3001, 3) same ts True same rt True [3]
Hold Cor Pres 3s Hold Cor Pres 3s (3001, 2) (3001, 1) same ts False same rt False [1]
6182268 6230640 MD5E-s6182268--dfe5f4c2fa7651dcd7d0bd699 MD5E-s6230640--50b648bebd868a3171bb96356
Correct(R) Correct(R) (4001, 37) (4001, 37) same ts True same rt True [37]
Incorrect(R) Incorrect(R) (4001, 12) (4001, 12) same ts True same rt True [12]
Incorrect(P) Incorrect(P) (4001, 11) (4001, 11) same ts True same rt True [11]
Correct(R) Pres Correct(R) Pres (4001, 36) (4001, 37) same ts False same rt False [36]
Incorrect(R) Pres Incorrect(R) Pres (4001, 12) (4001, 12) same ts True same rt True [12]
Incorrect(P) Pres Incorrect(P) Pres (4001, 11) (4001, 11) same ts True same rt True [11]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t6.py <<'E'
import sys,itertools;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
W=lambda a,b:slice(a+1000,b+1001)
P=load_mice("5CCPT");f=rows("theta");R=[];B=[]
# by name using raw files
for m,d in P.items():
    X=[join([e],"FP01") for e in d["ev"][:4]];pw=[power(x,1000,f) if x.shape[1] else None for x in X]
    r=dict(m=m,sex=d["sex"],n=[x.shape[1] for x in X])
    if pw[0] is not None:
        b=pw[0][:,W(-800,-700)].mean((1,2))
        for i,p in enumerate(pw):
            if p is not None: r["c%d"%i]=db(p[:,W(-500,0)].mean(2),b); r["o%d"%i]=db(p[:,W(-500,0)].mean(2),p[:,W(-800,-700)].mean((1,2)))
    R.append(r)
    c={}
    for e in d["ev"][4:]:
        k=e["name"].replace("2s","H").replace("1.5s","H").replace("4s","E").replace("3s","E");c[k]=len(e["rt"]);c["rt"+k]=e["rt"].mean() if len(e["rt"]) else np.nan
    if len(d["ev"])<12: c={"n":m}
    B.append(dict(m=m,sex=d["sex"],**c))
R=pd.DataFrame(R)
def an(S,q):
    Y=S[[q+"3",q+"2",q+"1",q+"0"]].values;Y=np.stack([Y[:,[0,2]],Y[:,[1,3]]],1);return anova(Y,S.sex.values,names=["resp","diff"])
tgt=np.array([19.03,.21,.47,.73,.50,.23,.01]);M=R[R.sex=="M"];F=R[(R.sex=="F")&R.c0.notna()]
for q in "co":
    res=[]
    for s in itertools.combinations(F.index,3):
        a=an(pd.concat([M,F.loc[list(s)]]),q);res.append((abs(np.sqrt(a.F.values)-np.sqrt(tgt)).sum(),F.m[list(s)].tolist(),a.F.round(2).tolist()))
    res.sort(key=lambda x:x[0]);print(q,res[:4])
# threshold sweep on min trials
for th in(1,3,5,7,10,15,20,30):
    S=R[R.n.apply(min)>=th]; print(th,len(S),S.sex.value_counts().to_dict(), an(S,"c").F.round(2).tolist() if len(S)>4 else None,an(S,"c").p.round(3).tolist() if len(S)>4 else None, {k:round(v,3) for k,v in paired(S.c0,S.c2).items()})
for th in(5,10,20,30):
    k=(R.n.apply(lambda x:min(x[0],x[2]))>=th); print("hits only",th,k.sum(),R.sex[k].value_counts().to_dict(),{a:round(v,3) for a,v in paired(R.c0[k],R.c2[k]).items()})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/t6.py
```

```
c [(np.float64(0.027077083955827863), ['LEC2_3.1', 'LEC4_2.0', 'LEC4_2.1'], [19.03, 0.21, 0.47, 0.73, 0.5, 0.23, 0.01]), (np.float64(1.0900545083212887), ['LEC2_2.0', 'LEC2_3.1', 'LEC4_3.1'], [18.02, 0.34, 0.51, 0.73, 0.0, 0.32, 0.03]), (np.float64(1.538256075020705), ['LEC2_2.0', 'LEC2_3.1', 'LEC4_2.1'], [16.62, 0.17, 0.2, 2.49, 0.76, 0.19, 0.02]), (np.float64(1.5603365674902003), ['LEC2_3.1', 'LEC4_2.0', 'LEC4_4.1'], [17.64, 0.03, 0.58, 0.12, 0.79, 0.04, 0.04])]
o [(np.float64(4.263897572322027), ['LEC4_2.0', 'LEC4_2.1', 'LEC4_4.0'], [0.96, 0.08, 0.11, 0.84, 0.58, 0.13, 0.05]), (np.float64(4.356989118765308), ['LEC2_1.1', 'LEC2_2.0', 'LEC4_2.1'], [1.19, 0.08, 0.01, 0.66, 0.43, 0.13, 0.04]), (np.float64(4.489146089580675), ['LEC2_1.1', 'LEC4_2.0', 'LEC4_2.1'], [1.3, 0.05, 0.04, 0.4, 0.36, 0.09, 0.01]), (np.float64(4.4926812870030295), ['LEC2_3.1', 'LEC4_2.1', 'LEC4_4.0'], [1.57, 0.07, 0.0, 0.92, 0.19, 0.12, 0.0])]
1 17 {'F': 9, 'M': 8} [17.25, 0.15, 1.05, 0.15, 2.9, 0.12, 0.0] [0.001, 0.707, 0.321, 0.707, 0.109, 0.734, 0.945] {'n': 17, 'diff': np.float64(-1.028), 't': np.float64(-1.265), 'p': np.float64(0.224), 'd': np.float64(-0.42), 'lo': np.float64(-2.75), 'hi': np.float64(0.694)}
3 16 {'M': 8, 'F': 8} [15.73, 0.24, 1.19, 0.02, 2.38, 0.21, 0.03] [0.001, 0.629, 0.293, 0.89, 0.145, 0.653, 0.855] {'n': 16, 'diff': np.float64(-1.195), 't': np.float64(-1.412), 'p': np.float64(0.178), 'd': np.float64(-0.487), 'lo': np.float64(-2.999), 'hi': np.float64(0.609)}
5 14 {'F': 8, 'M': 6} [12.48, 0.02, 2.21, 0.34, 1.46, 1.4, 0.06] [0.004, 0.903, 0.163, 0.572, 0.251, 0.26, 0.814] {'n': 14, 'diff': np.float64(-1.199), 't': np.float64(-1.235), 'p': np.float64(0.239), 'd': np.float64(-0.503), 'lo': np.float64(-3.296), 'hi': np.float64(0.899)}
7 14 {'F': 8, 'M': 6} [12.48, 0.02, 2.21, 0.34, 1.46, 1.4, 0.06] [0.004, 0.903, 0.163, 0.572, 0.251, 0.26, 0.814] {'n': 14, 'diff': np.float64(-1.199), 't': np.float64(-1.235), 'p': np.float64(0.239), 'd': np.float64(-0.503), 'lo': np.float6
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; mkdir -p ref; for u in sccn/eeglab/2020.0/functions/popfunc/pop_rejchan.m sccn/eeglab/develop/functions/popfunc/pop_rejchan.m sccn/eeglab/develop/functions/popfunc/eeg_interp.m sccn/eeglab/develop/functions/sigprocfunc/rejkurt.m sccn/eeglab/develop/functions/sigprocfunc/kurt.m; do curl -sS -m 20 -o ref/$(basename $u) -w "%{http_code} $u\n" https://raw.githubusercontent.com/$u; done
curl -sS -m 20 "https://api.github.com/search/repositories?q=FASTER+EEG+artifact" | head -c 1500; for r in "sccn/FASTER/master" "Hugh-Nolan/FASTER/master" "mvansteen/FASTER/master"; do curl -sS -m 20 -o /dev/null -w "%{http_code} $r\n" https://raw.githubusercontent.com/$r/channel_properties.m; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/sp.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
from concurrent.futures import ThreadPoolExecutor
f="sub-006/eeg/sub-006_task-%s_eeg.bdf"%TASK;files()
for w in(1,8,16):
    t=time.time();R=112128
    with ThreadPoolExecutor(w) as x: b=list(x.map(lambda i:len(fetch(f,18944+i*60*R,18944+(i+1)*60*R)),range(16)))
    print(w,sum(b)/1e6,"MB",round(time.time()-t,1),"s",round(sum(b)/1e6/(time.time()-t)),"MB/s")
E
$TMPDIR/v/bin/python $TMPDIR/sp.py
```

```
1 107.64288 MB 7.0 s 15 MB/s
8 107.64288 MB 0.9 s 126 MB/s
16 107.64288 MB 0.6 s 193 MB/s
```

**Agent**

Downloads run at about 150 MB/s in parallel, so all 17 GB is feasible. Now I'm reading how the tools were actually implemented.

**Agent calls Bash**

```bash
cd $TMPDIR/ref; for f in channel_properties.m epoch_properties.m hurst_exponent.m; do curl -sS -m 20 -o $f https://raw.githubusercontent.com/sccn/FASTER/master/$f; echo "=== $f"; grep -v "^%" $f | head -190; done; diff pop_rejchan.m pop_rejchan.m; echo; grep -n -i "threshold\|norm\|kurt" pop_rejchan.m | head -60; echo ==rejkurt; grep -v "^%" rejkurt.m; echo ==kurt; grep -v "^%" kurt.m; echo ==interp;  grep -v "^%" eeg_interp.m | sed -n '/spheric/,$p' | head -230
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/pl.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os,openpyxl
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));pt=tsv("participants.tsv")
wb=pd.read_excel(io.BytesIO(fetch("code/Copy of UH2 PLT Updated 09-11-17.xlsx")),sheet_name=None);print(list(wb))
sup={int(re.search(r"U000(\d\d)",f).group(1)):f for f in files() if f.startswith("code/updated subjs")};print(sorted(sup))
def beh(u):
    if u in sup: d=pd.read_csv(io.BytesIO(fetch(sup[u])))
    elif "U%05d"%u in wb: d=wb["U%05d"%u]
    else: return None
    d=d.rename(columns=lambda c:str(c).strip());d=d[pd.to_numeric(d["Trial"],errors="coerce").fillna(0)!=0]
    return d[["Trial","Target Choice","Reaction Time","Target Probability","Reinforcement"]].apply(pd.to_numeric,errors="coerce").reset_index(drop=True)
for s,u in zip(pt.participant_id,pt.UH2_ID):
    b=beh(u);e=ev[s]
    if b is None: print(s,u,"NO BEH");continue
    on=e.onset[e.c==31].values;fb=[];rt=[]
    q=e[e.c.isin([31,32,39])].reset_index(drop=True)
    for i in q.index[q.c==31]:
        ok=i+1<len(q) and q.c[i+1]!=31;fb.append(q.c[i+1]==32 if ok else None);rt.append(q.onset[i+1]-q.onset[i] if ok else np.nan)
    n=min(len(fb),len(b));m=sum(1 for i in range(n) if fb[i] is not None and fb[i]==(b.Reinforcement[i]==1));g=~np.isnan(rt[:n])
    bl=[ (float(p),len(x),round(float(x["Target Choice"].mean()),2)) for p,x in b.groupby((b["Target Probability"].diff()!=0).cumsum()).apply(lambda x:(x["Target Probability"].iloc[0],x)).tolist()] if 1 else 0
    a=b[b["Target Probability"]!=.5];c=pd.crosstab(a["Target Choice"],a.Reinforcement)
    print(s,u,"beh",len(b),"eeg",len(on),"match",m,"rt corr",round(np.corrcoef(np.array(rt[:n])[g],b["Reaction Time"][:n][g])[0,1],3) if g.sum()>3 else None,"med lag",round(np.nanmedian(np.array(rt[:n])*1000-b["Reaction Time"][:n]),0),bl,"cells(ch,rew)",{(int(i),int(j)):int(c.loc[i,j]) for i in c.index for j in c.columns},"nanchoice",int(b["Target Choice"].isna().sum()))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/pl.py
```

```
['PL Summary', 'U00002', 'U00003', 'U00004', 'U00005', 'U00006', 'U00007', 'U00008', 'U00009', 'U00010', 'U00011', 'U00012', 'U00013', 'U00014', 'U00015', 'U00016', 'U00017', 'U00018', 'U00019', 'U00020', 'U00021', 'U00022', 'U00023', 'U00024', 'U00025', 'U00026', 'U00027', 'U00028', 'U00029', 'U00030', 'U00031', 'U00034', 'U00035', 'U00036', 'U00037', 'U00040', 'U00041', 'U00042', 'U00043', 'U00044', 'U00045', 'U00046', 'U00047', 'U00048', 'U00049', 'U00050', 'Sheet1']
[29, 46, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60]
sub-001 1 NO BEH
sub-002 2 beh 200 eeg 200 match 200 rt corr 1.0 med lag 34.0 [(0.8, 50, 0.58), (0.6, 50, 0.52), (0.7, 50, 0.62), (0.5, 50, 0.56)] cells(ch,rew) {(0, 0): 48, (0, 1): 16, (1, 0): 29, (1, 1): 57} nanchoice 0
sub-003 3 beh 200 eeg 200 match 200 rt corr 1.0 med lag 29.0 [(0.8, 50, 0.94), (0.6, 50, 0.86), (0.7, 50, 0.74), (0.5, 50, 0.48)] cells(ch,rew) {(0, 0): 19, (0, 1): 4, (1, 0): 41, (1, 1): 86} nanchoice 0
sub-004 4 beh 200 eeg 200 match 200 rt corr 1.0 med lag 34.0 [(0.8, 50, 0.78), (0.6, 50, 0.56), (0.7, 50, 0.56), (0.5, 50, 0.54)] cells(ch,rew) {(0, 0): 41, (0, 1): 14, (1, 0): 31, (1, 1): 64} nanchoice 0
sub-005 5 beh 200 eeg 200 match 200 rt corr 1.0 med lag 29.0 [(0.8, 50, 0.8), (0.6, 50, 0.58), (0.7, 50, 0.68), (0.5, 50, 0.56)] cells(ch,rew) {(0, 0): 13, (0, 1): 34, (1, 0): 11, (1, 1): 92} nanchoice 0
sub-006 6 beh 200 eeg 200 match 200 rt corr 1.0 med lag 34.0 [(0.8, 50, 0.84), (0.6, 50, 0.6), (0.7, 50, 0.58), (0.5, 50, 0.52)] cells(ch,rew) {(0, 0): 36, (0, 1): 13, (1, 0): 32, (1, 1): 69} nanchoice 0
sub-007 7 beh 200 eeg 200 match 199 rt corr 1.0 med lag 31.0 [(0.8, 50, 0.86), (0.6, 50, 0.6), (0.7, 50, 0.44), (0.5, 50, 0.48)] cells(ch,rew) {(-1, -1): 1, (-1, 0): 0, (-1, 1): 0, (0, -1): 0, (0, 0): 30, (0, 1): 23, (1, -1): 0, (1, 0): 21, (1, 1): 75} nanchoice 0
sub-008 8 beh 200 eeg 200 match 200 rt corr 1.0 med lag 29.0 [(0.8, 50, 0.48), (0.6, 50, 0.48), (0.7, 50, 0.52), (0.5, 50, 0.5)] cells(ch,rew) {(0, 0): 54, (0, 1): 22, (1, 
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cb.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));pt=tsv("participants.tsv").set_index("participant_id")
R=[];cr=[]
for s,e in ev.items():
    e=e[e.c.isin(list(range(1,7))+[21,22,23,24,25,30,80]+list(range(11,16))+list(range(41,46))+list(range(61,66)))].reset_index(drop=True)
    st=e.index[e.c<=6].tolist()+[len(e)];T=[]
    for a,b in zip(st[:-1],st[1:]):
        x=e.iloc[a+1:b];c=x.c.tolist();lat=(x.onset-e.onset[a]).tolist()
        g=lambda S:next((l for q,l in zip(c,lat) if q in S),np.nan)
        o=next(("hit" if 11<=q<=15 else "inc" if 41<=q<=45 else "fa" if 61<=q<=65 else "cr" if q==30 else "miss" for q in c if 11<=q<=15 or 41<=q<=45 or 61<=q<=65 or q in(30,80)),"none")
        T.append(dict(go=e.c[a]<6,hard=22 in c,out=o,rt=g((21,22+1,24,25)),end=g((30,)),mask=g((22,)),t=e.onset[a]))
    T=pd.DataFrame(T);cr+=T.end.dropna().tolist()
    if len(T)>300: T=T[-216:] if False else T
    r=dict(s=s,u=pt.UH2_ID[s],sex=pt.sex[s],n=len(T),none=(T.out=="none").sum(),firstinc=[T.out.tolist()[:3]])
    for h in(0,1):
        G=T[T.go&(T.hard==h)];N=T[~T.go&(T.hard==h)]
        r.update({f"ng{h}":len(G),f"nn{h}":len(N),f"hit{h}":(G.out=="hit").sum(),f"any{h}":G.out.isin(["hit","inc"]).sum(),f"fa{h}":(N.out=="fa").sum(),f"crn{h}":(N.out=="cr").sum(),f"rt{h}":G.rt[G.out=="hit"].mean()*1000,f"med{h}":G.rt[G.out=="hit"].median()*1000})
    R.append(r)
R=pd.DataFrame(R);print(R.drop(columns="firstinc").round(1).to_string());cr=np.array(cr)*1000;print("cr lat",np.percentile(cr,[0,1,5,25,50,75,95,99,100]).round(0))
X=R[R.u!=1];sx=X.sex.values;print(len(X),X.sex.value_counts().to_dict())
def go(X,l):
    sx=X.sex.values
    for how in("code","loglinear","edge"):
      for hk in("hit","any"):
        zh,zf=zrates(X[[hk+"0",hk+"1"]].values,np.c_[X.ng0,X.ng1],X[["fa0","fa1"]].values,np.c_[X.nn0,X.nn1],how)
        V=dict(d=zh-zf,c=-(zh+zf)/2,lnb=(zf**2-zh**2)/2)
        if how=="code":V.update(hit=X[[hk+"0",hk+"1"]].values/np.c_[X.ng0,X.ng1],fa=X[["fa0","fa1"]].values/np.c_[X.nn0,X.nn1],rt=X[["rt0","rt1"]].values,med=X[["med0","med1"]].values)
        for k,v in V.items():
            for ty in((3,2) if how=="code" and hk=="hit" else (3,)): a=anova(v,sx,ty,names=["diff"]);print(l,how,hk,k,ty,a.attrs["n"],v.mean(0).round(3),[(i,round(F,2),round(p,3)) for i,F,p in zip(a.index,a.F,a.p)])
go(X,"56")
for ex in(29,38,39): 
    Y=X[X.u!=ex]; zh,zf=zrates(Y[["hit0","hit1"]].values,np.c_[Y.ng0,Y.ng1],Y[["fa0","fa1"]].values,np.c_[Y.nn0,Y.nn1],"code");print("ex",ex,[ [(round(F,2)) for F in anova(v,Y.sex.values,names=["d"]).F] for v in(Y[["hit0","hit1"]].values/90,Y[["fa0","fa1"]].values/18,zh-zf,-(zh+zf)/2,Y[["rt0","rt1"]].values)])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/cb.py
```

```
s   u sex    n  none  ng0  nn0  hit0  any0  fa0  crn0    rt0   med0  ng1  nn1  hit1  any1  fa1  crn1     rt1   med1
0   sub-001   1   F  433   218  273   19    84    87    1    17  578.9  570.3  123   18    70    72    1    17   687.2  661.1
1   sub-002   2   M  216     3   90   18    87    87    0    18  540.7  527.3   90   18    72    76    0    18   661.4  640.6
2   sub-003   3   M  216     1   90   18    77    79    0    18  501.7  484.4   90   18    89    90    0    18   690.0  619.1
3   sub-004   4   F  216     1   90   18    82    87    0    18  520.3  466.8   90   18    71    78    3    14   619.0  593.8
4   sub-005   5   F  216     0   90   18    85    89    0    18  429.2  414.1   90   18    85    85    1    17   546.3  523.4
5   sub-006   6   F  216     1   90   18    83    85    0    18  480.4  472.7   90   18    61    66    1    17   539.1  519.5
6   sub-007   7   M  216     1   90   18    83    85    0    18  601.5  584.0   90   18    30    31    0    18   690.6  666.0
7   sub-008   8   F  216     1   90   18    85    89    0    18  605.4  589.8   90   18    68    73    6    12   701.4  678.7
8   sub-009   9   F  216     1   90   18    81    87    1    17  573.1  564.5   90   18    81    85    1    17   657.2  630.9
9   sub-010  10   F  216     1   90   18    83    88    0    18  514.4  502.0   90   18    75    76    0    18   644.4  605.5
10  sub-011  11   F  216     1   90   18    86    90    0    18  435.5  424.8   90   18    76    78    1    17   483.4  470.7
11  sub-012  12   M  215     0   89   18    88    89    1    17  498.6  486.3   90   18    87    89    0    18   573.7  550.8
12  sub-013  13   F  215     0   89   18    81    84    0    18  622.8  601.6   90   18    70    71    0    18   726.1  713.9
13  sub-014  14   M  216     1   90   18    87    90    1    16  511.0  492.2   90   18    87    89    1    17   575.6  572.3
14  sub-015  15   F  216     3   91   18    86    89    0    18  453.4  460.9   89   18    72    74    4    14   607.1  
[... 80 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/cavanagh-2021`). Verbatim essentials of the user's request:

- "Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "Target: paper doi:10.1038/s41398-021-01562-w, "Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms", on OPENNEURO:ds003638. A reader has written the claims file in `claims/cavanagh-2021.yaml` ... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.0, DOI 10.18112/openneuro.ds003638.v1.0.0) anonymously ... open each file at its urls[0] ... reading into memory... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md [`pilot-20`]; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52717570550". Date 2026-12-30."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset")."
- "Time: this run started at 09:06 UTC and is stopped at 14:06 UTC ... Check the clock with `date -u` between steps. At 13:21 UTC stop analysing and finish ...: record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security/constraint rules in force (system prompt): sandbox for Bash (write only in the repo and `$TMPDIR`; default to sandbox, no sandbox bypass unless evidence of sandbox-caused failure; do not go around it for credentials/hosts not part of the task); never send user/project personal details to outside services; downloaded data are untrusted (keep scripts in a different directory from data; `python -I` for Python reading untrusted downloaded files/archives); use they/them for people whose pronouns are not stated; do not stage/commit sandbox placeholder files; no commit/push at all here. If git attribution were ever needed: "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" (not needed, no commits).

## 2. Key Technical Concepts

- Protocol outcomes: `reproduced`, `partially_reproduced`, `not_reproduced`, `blocked` (+`blocked_by`), `assumed: true`, `seed_sensitive`, `deviations`, `notes`, `measured`, `findings` (kind, about for selection_undocumented/other, severity critical/major/minor for data findings, `notebook`+`output` tag, mandatory for critical/major), `inputs`, `provenance`. Attempt file: `attempts/cavanagh-2021-01.yaml`, schema_version 3 as in fouke-2025-01.yaml (id, datasets[archive,id,version,doi,relation primary], paper, date, entry, provenance, inputs, outcomes, findings).
- Entry format (fouke-2025): `entries/<name>/{entry.yaml, requirements.in, README.md, notebook.ipynb, helper.py}`; entry.yaml has schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers, related[{id: openneuro:ds003638/1.0.0, relation: uses_data},{id: doi:..., relation: reproduces}]. `lock` creates requirements.lock.txt and an install cell must match (look at the fouke notebook for the install cell and structure). README must contain the outcome table and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (also in the notebook's summary) if anything is not/partially reproduced.
- Notebook parts in order: header (paper, dataset/version and why pinned, text used, claims table, `id` of files read per openneuro.md), `sanity`-tagged data check, one section per tested claim with cells tagged `claim:<id>` ending in "**Result: ...**", `finding-<short-name>` cells (each self-contained, few lines), summary. No outputs committed. Per-sex/per-animal breakdown, ranges of plotted quantities, drops counted, sensitivity shown. Keep notebook under 60 min (aim <10), memory <12 GB, 4 CPUs/16GB.
- Seeds: `zlib.crc32(b"cavanagh-2021/<claim id>")`, plus 5-seed rule; avoid randomness (deterministic decimation and identity init for ICA).
- Only one version 1.0.0 needs confirming as the only/newest published (snapshot created 2021-08-25); check whether other snapshots exist and state why pinned.
- "Code" = the authors' Matlab code in the dataset's `code/` folder. It is the paper's linked code; it settles E1 to E6. My position: details settled by the code are deviations citing the code, not assumptions, with sensitivity to other readings shown; things the code does not settle (which ICA components were removed; ICAs.xlsx is not deposited) are assumptions (`assumed: true`), using APPLE's VEOG rule as main.

## 3. Files and Code Sections

**Created by me in repo:** only `entries/cavanagh-2021/uh2.py` (helper module; nothing else in the repo was changed; nothing not created by me was changed). Contents: `files()`, `fetch(path,start,stop)`, `tsv`, `excel(path,sheet)`, `seed(claim,k)`, `anova(Y,sex,typ=3,names)` (closed-form mixed ANOVA n×2 or n×2×2, sex between; returns DataFrame F,p,df,pes, attrs n,M,F), `paired(a,b)`, `zrates(hit,nhit,fa,nfa,how)` (loglinear/edge/code), `FREX=np.logspace(.01,1.7,50)`, `BANDS`, `rows(band,how)` ("code"=nearest rows E4b / "inside"=E4a), `allrows`, `power(X,srate,fidx,width="log"|"lin")` (freq,time,trial), `db(P,base)`, `COHORTS`, `MDIR`, `mouse_files(task)` for PRBP/PSD/5CCPT, `mouse_c2_files()`, `raw(path)`, `load_mice(task,listing=None)` , `join(evs,ch)` (mean-removed epochs), `ratios(n)`. Docstring cites sources and refers to a `clean_epochs` function that is NOT YET WRITTEN. `load_mice` merges sessions by column POSITION; it must be changed to merge by event NAME (some 5C-CPT files have 10, not 12, columns) and to drop duplicated epochs.

**Scratch (in $TMPDIR=/tmp/claude-1001):** venv `v` (python 3.12, numpy scipy pandas openpyxl statsmodels python-picard numba matplotlib requests mne h5py nbformat); `files.json` (listing), `ev.pkl` (list of (sub, events df with onset,value,c=value&255)); test scripts t1..t6, al.py, al2.py, dup.py, lay.py, ev.py; `ref/` with EEGLAB sources fetched OK (pop_rejchan.m from 2020.0 then overwritten by develop, eeg_interp.m, rejkurt.m, kurt.m). FASTER repo reachable at `https://raw.githubusercontent.com/sccn/FASTER/master/` (channel_properties.m returned 200; still to fetch channel_properties.m, epoch_properties.m, hurst_exponent.m).

**Dataset contents (snapshot 1.0.0, 796 files, 17.5 GB):** 57 human BDFs `sub-XXX/eeg/sub-XXX_task-5CCPTPSTPRBP_{eeg.bdf,events.tsv,events.json,eeg.json,channels.tsv,electrodes.tsv,coordsystem.json}`; participants.tsv (participant_id, UH2_ID, sex M/F, age); README says mouse data in code folder; `code/*.m`, `code/UH2DATA.xlsx` (sheets Sheet1 [ID, Gender 1=M 2=F, Brekpoint, SessTime,...], "5CCPT Compare" [HR,FAR,dprime both from their two sources], "ForCorrelation"), `code/UH2 Age and sex.xlsx`, `code/Trigger Translator.xlsx`, `code/Copy of UH2 PLT Updated 09-11-17.xlsx` (sheet per subject U000NN with Trial, Target Choice, Reaction Time, Target Probability, Reinforcement), `code/updated subjs xls sheets/UH2_PL_U000NN_*.csv` (used for IDs >50, 29 and 46), `code/chanlocs_BS64.mat`, `code/Mouse/...` mat files. No mouse 5C-SRT pretraining data seen (srt-mouse-hit-rate-duration → blocked data_missing; confirm in listing).
BDF: 512 Hz, 73 channels (64 EEG, EXG1-8, Status), 1-s records, record size 112128 B, header 18944 B, int24. FCz = index 46 (0-based), POz = 29. VEOG = channels 69−70 (index 68−69, 1-based EXG5−EXG6), HEOG 67−68. Triggers: lower byte of value (65280+code).

**Event codes:** 1-5 go, 6 nogo, 22 mask onset, 21/23/25 response, 11-15 hit, 30 CR, 80 miss, 61-65 FA, 41-45 incorrect direction, 31 PLT pair, 32 correct FB, 39 incorrect FB, 116 1-s tick (PRBT), 117 visual FB, 118/119 sloppy, 121/122 level complete display on/off.

**Key code-defined methods (Matlab):**
- Human CPT/PLT (Step1_Import_UH2): epochs [-2,5] s around stimuli 1-6 and 31, ref ch 65, remove epoch mean, VEOG, keep 64, avg ref, reref FCz (keepref), APPLE. PRBT: epochs [-2,2] around ticks 116.
- APPLE_UH2: bad channels = union of pop_rejchan (default args; I recall kurtosis threshold 400, norm off; verify in ref/pop_rejchan.m) and FASTER channel_properties columns 2 (variance) and 3 (Hurst) with |z|>3 (reading (a)); subject 38 also channel 57; spherical interpolation; average ref; epochs rejected only by FASTER epoch_properties |z|>3 on any of 3 props (mean deviation, variance, max amplitude), pop_autorej result not used; runica infomax (non-extended); candidate blink ICs = |zscore(|corr with VEOG|)|>3 else the max; also template rule; the final removal list (ICAs.xlsx, ICAs_PRBP.xlsx) is not deposited. k*C^2 with k=25 is their data-needed rule.
- Step2 CPT/PLT: FCz; log-width wavelets; power per condition; shifted to response/feedback; baseline −300:−200 ms in the already SHIFTED epochs (thus before the locked event, E2 b), pooled over all CPT trials (STIM<31, unshifted misses/FAs included) or all PLT trials (E3 b). CR epochs locked to marker 30. The code's "Go" condition = any trial whose first event after stimulus/mask is a response (includes incorrect-direction responses and FAs), whereas the paper/criterion says hits only (main: true hits; code version = variant). Min epochs CPT 10, PLT 20. PLT skips IDs 39 and 29. PLT blocks: trial 1-50=80/20, 51-100=60/40, 101-150=70/30, 151-200=50/50 (excluded). Expectation: target chosen+reward=expected R; nontarget+reward=unexpected R; target+punish=unexpected P; nontarget+punish=expected P.
- PRBT: POz; first 50 and last 50 good epochs; baseline −300:−200 over all epochs in code (paper: entire duration of all epochs → main; code = variant); valid subjects >100 good epochs. tf-ROI rows: alpha nearest 8 and 12 (rows 27-32), theta 18-27, delta 4-9, punish theta 18-24, mouse delta 1-4, mouse punish theta 20-26.
- Human behaviour code: HIT = hits/90, FA = 1−CR/18, RT mean of response latency on hits, HIT==1→.99, FA==0→.01, bias = −0.5*(zH+zF) (settles the bias formula as criterion c). PLT accuracy = mean of three block accuracies (excluding 50/50); PRBT breakpoint from UH2DATA; sex test on breakpoint and on number of epochs (PRBP_EPOCHS).
- Mouse code: anterior lead FP01, posterior FP08; sexes only in code comments (LEC M, LEC2 F, LEC3 M, LEC4 F); PRBT baseline from all reward epochs −300:−200; PLT baseline own condition −300:−200 (E3 a); 5C-CPT baseline −800:−700 of the hard-hit condition applied to all four; C2 rejects epochs with |x|>1; mouse accuracy = mean over 3 blocks of (cor)/(all), on mice 8:end (excludes LEC, one session each).

## 4. Errors and fixes

- First README/design cat failed with a transient bwrap error; rerun worked. `requests` missing in system python; used uv / venv.
- t4.py failed: a mouse (LEC2_3.0) has no hard hits (pw None), patched; then failed on inhomogeneous counts because 12 files (LEC3_4.1 and LEC3_5.1) lack the two "Hold Incor Pres" columns: events must be aligned by name. The authors' code aligns by position (code bug), so false alarms are missing for those 2 mice.
- User/system message (twice): commands were slow; "From now on, make slow commands finish sooner... Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would."
- Task tools reminder is optional; ignored.

## 5. Problem Solving (checks run and results)

**Mouse PRBT** (22 mice, 12 M 10 F; LEC_2.0 has 6 rewards <10, so 21 analysed): last−first alpha 4.605 dB, t(20)=2.33, p=0.030, d=0.72; ANOVA time F(1,19)=5.70 p=0.028; sex F=1.15 p=0.30 (entire-epoch baseline), time×sex F=3.67 p=0.070; baseline and E4 choices do not change outcome. Dropping LEC4_3.0 (female, two files) gives exactly the paper: t=2.15, p=0.045, F=4.44 p=0.049, sex 1.13, interaction 4.16 p=0.056 (undocumented exclusion). rho with epochs −0.03 p=0.89 (21 mice). Breakpoint-4 vs 7 groups under code breakpoint: t(19)=0.93, p=0.36, higher at 4 (17 vs 4 mice). Breakpoint: number of Present/Reward events counts trials (ratios completed), so by the Methods' definition breakpoint = ratios[rewards−1] with mean 23.8, mode 16; the code matches the trial count to cumulative touches, giving mean 4.45, mode 4 (this is what the paper reports). Main (Methods) → prbt-mouse-breakpoint not_reproduced with code variant giving ~4 (mean 4.45 is outside 4±0.4, mode 4 inside); the grouping claim by true breakpoint has no meaningful 4/7 groups (breakpoint 7: 2 mice, 4: 0 under Methods), so decide handling (likely block `other`, or use code breakpoint as variant). Sex tests: bp code t=−1.51 p=0.15; bp Methods t=−1.07 p=0.30; rewards t=−1.10 p=0.28; presents t=−1.13.

**Mouse PLT cohort 1** (21 mice; 14 with multiple sessions; 143 files): accuracy of 14 (mean of blocks) t(13)=2.261, p=0.0415, d=0.604, sex t=−0.74; (epoch-count accuracy t=2.97, p=0.011); all 21 mice pooled accuracy t=−0.07, p=0.95 (block-mean accuracy is NaN for LEC_3.0 which lacks a block; paper F(1,18) implies 20 mice). Delta (own-condition baseline as code): 13 mice (5 M 8 F), diff 0.644 dB CI 0.139-1.148, t(12)=2.781 p=0.017, F prob=7.010 p=0.023, sex F=0.745 p=0.407, int 0.050 p=0.83 = exact match to paper. Pooled baseline (E3 b): diff 0.05, p=0.84 (outcome differs; code settles it). Punishment theta: 14 mice, t(13)=0.956 p=0.357 (paper prints 12 df), F=0.308, sex F=6.772 p=0.023 (females higher), int 1.88; pooled: t=0.47 p=0.65, sex F=6.26 p=0.028. Accuracy correlations: theta rho 0.692 p=0.006 (epoch-count accuracy; paper 0.69) or 0.631 p=0.016 (block mean), pooled 0.54-0.56 p≈0.04; delta rho 0.379 p=0.20 (or 0.396 p=0.18), pooled −0.09/−0.13. Remaining E2(a) (pre-stimulus baseline using RT and Pres epochs), E4, E5, E6 readings still to run. LEC4_3.0 PSD has 11 groups of duplicate epochs between adjacent conditions within a session file (minor; investigate).

**Mouse PLT cohort 2** (12 mice, 62 files): code accuracy (rewarded-only: Correct(R)/(Correct(R)+Incorrect(R)), after |x|>1 rejection) mean 80.2%, t(11)=20.6, d=5.95 (paper 20.90, 6.03); true share of trials with the 100% option chosen (including Incorrect(P)) = 66.0%, t=7.57, p=1.1e-5 → plt-mouse-cohort2-accuracy not_reproduced (outside 80±8) with paper's value explained by leaving out unrewarded choices. Delta diff with 1 mV rejection 0.652 dB CI −0.967..2.271, t=0.887 p=0.394 (paper exact) → reproduced; without rejection −0.387, p=0.82. (rejection threshold from code.)

**Duplicate sessions (critical-type finding):** `EWD2_3.0_PLT_D2_110320.mat` and `EWD2_3.0_PLT_D3_110320.mat` hold the same 60 trials (37/12/11, same timestamps, same RTs); `LEC34.1_5to1Var_FvS_04-09-18.mat` and `_04-10-18.mat` share data: the 04-10 file's epochs (15,4,14,1...) are all contained in the 04-09 file (20,5,21,2). No duplicates between files in PRBP or PSD. Count each recording once; show with duplicates as paper's version. Main results must be recomputed after de-duplication.

**Mouse 5C-CPT** (18 mice: LEC 3 M, LEC2 4 F, LEC3 5 M, LEC4 6 F): LEC2 files use 2 s/4 s windows, not 1.5/3 s as the paper states. With ≥30 epochs in each of the 4 conditions only 2 mice (LEC3_3.0 M, LEC4_4.0 F) qualify → cpt-mouse-theta-target-nontarget blocked `other` (too few units under claim's own rule); cpt-mouse-theta-no-difficulty blocked likewise as dependent (hits-only ≥30: 9 mice t=−1.26 p=0.24). The code's erase step only blanks frequency row 50 (`fi` left over), so the rule was never applied to theta. The sample of 8 males plus females LEC2_3.1, LEC4_2.0, LEC4_2.1 reproduces all seven published F exactly (19.03, 0.21, 0.47, 0.73, 0.50, 0.23, 0.01), with duplicated session; the choice of 3 females is undocumented. All 17 mice with all four conditions: response F=17.25 p=0.001, diff 0.15, interaction 1.05, sex 0.15, RxS 2.90 p=0.11; hard vs easy hits t=−1.27 p=0.22. Behaviour: expected n=15 for FA/d'/bias (without LEC3_4.1, LEC3_5.1 lacking FA columns and LEC2_3.0 with no hard hits), 17 for RT; results by name still TO BE COMPUTED (RTs in seconds in the files; code divides first 3 mice by 1000, though they are already in seconds).
Mouse EEG saturates (values up to ±6.386 mV) in many mice (note as finding, minor/major).

**Human behaviour/metadata:** events complete for most; sub-001 abnormal (396 go, 2 PLT, 4 ticks), sub-002/003 have only 4-5 ticks (no PRBT EEG epochs possible with 116; still 117 events), sub-029 199 PLT; PLT is 4 blocks of 50 trials (80/60/70/50), 200 trials, not 3×80 as the paper says; most subjects have 180 go/36 nogo/108 masks. UH2_ID differs from participant number after 031. Breakpoint in Sheet1 = (number of 121 events − 1) for all checked subjects with ticks; IDs 38 (6 levels →5) and 39 (8→7) lack breakpoint in the sheet; UH2DATA has no ID 1 row; contains ID 37 which is not in participants. First 121 event occurs 2-16 s after the first tick. PRBT ticks for 54 subjects; paper's 53-row table excludes 38; subject 46 has only 66 ticks (<100 epochs) → 52 (24 M/23? table by filename gives M 23, F 29; paper says 24 M 28 F).
**ForCorrelation sheet misalignment (critical finding):** the First, Last and Seconds columns are in file-name order (10,11,...,19,20,...,39,40,...,4,50,...) while ID, sex, age and breakpoint are in numeric ID order. Evidence: Seconds vs 116-tick count r=0.086 by ID, r=0.9991 by filename order; realigned alpha with row Seconds>100 gives exactly the paper's Table 1 (time F=36.40, sex F=0.45, time×sex F=0.02; by ID sex F=3.56). As deposited: alpha-diff vs breakpoint rho=−0.279 p=0.0453 and seconds vs breakpoint rho=−0.146 p=0.30 (= the published values). Realigned: rho=0.002 p=0.987 and seconds rho=+0.539 p=3.7e-5 (ticks vs breakpoint +0.48 p=0.0003). Expected outcomes: prbt-human-alpha-breakpoint-correlation not_reproduced; prbt-human-time-breakpoint-no-correlation not_reproduced; regression to be computed with own values. ForSPSS sex-sorted order does not match. The alpha table also gives a per-subject validation target for my own EEG pipeline (First/Last by filename order).

**Download speed:** 15 MB/s single, 126 MB/s with 8 threads, 193 MB/s with 16 threads.

## 6. All user messages

1. The full task prompt (quoted in section 1), including the environment/git reminders (no commit or push by me; attribution text).
2. System/user-turn notices mid-run: task-tool reminders (ignore if not applicable); "The user hasn't heard from you in a while. As you continue, keep them updated when there's something to tell"; and the slow-command instruction (quoted in section 4), received twice.
3. The current request to write this summary with text only.

## 7. Pending Tasks

1. Human EEG pipeline (`clean_epochs` etc. in uh2.py), developed on 1-2 subjects, timed, then all 57 in 4 processes within notebook limit.
2. Fix `load_mice` (merge by name, normalise 2s/4s names to hard/easy, dedupe repeated epochs with an option), compute mouse 5C-CPT behaviour (hit, FA, d', bias, RT; difficulty and sex ANOVAs; E6, edge corrections), remaining mouse readings (E2 a, E4, E5, E6), after de-duplication.
3. Human behaviour claims: hit rate, RT (mean/median), d', FA/bias, sex (hits (a) correct direction, (b) any response), PLT accuracy (block mean; with/without missing trials; excluding 50/50; sessions), breakpoint means (readings (a) all with behaviour, (b) EEG sample), sex t tests, time vs breakpoint, regression.
4. Data checks: clocks (events vs EEG), units, RT match between PLT sheets and triggers, response-window length (CR marker 30 latency vs 1 s stated in the paper; appears ~1.5-1.6 s after stimulus), hard stimulus duration/mask timing (~105 ms after stimulus against 10 ms stated), BIDS metadata problems (coordsystem note "bug so just ignore", EOGChannelCount 0, events without descriptions of PLT/other codes, participant ages: ID 33 not deposited).
5. Write entry.yaml, requirements.in, README.md, notebook, attempts/cavanagh-2021-01.yaml; optionally questions/cavanagh-2021.yaml only if the claims file misreads the paper (none identified so far; note that the paper's "three blocks of 80" is the paper's own error).
6. `python tools/entry.py lock entries/cavanagh-2021`, `all`, check executed copy against conclusions, then `handover`. Final report.

## 8. Current Work

I had just finished the mouse exploration and the table-misalignment analysis, and was starting the human EEG pipeline: confirmed EEGLAB source access, FASTER at sccn/FASTER/master, and download speed (last clock reading 09:28:19 UTC). Planned design:
- Per subject: stream byte ranges in 60-record chunks with threads; decode int24 to float32; cut CPT/PLT epochs [-2,5] s and PRBT tick epochs [-2,2] s; epoch mean removal; average ref then FCz ref for FASTER channel properties (variance, Hurst) + kurtosis rejchan; interpolate; average ref; FASTER epoch rejection; ICA by picard (ortho=False, extended=False, tanh = logistic infomax, identity init, deterministic decimation to about 25*C^2 ≈ 100k samples, PCA to rank); remove VEOG-rule components (main), variants template rule, no ICA; E1(b) channels flagged by both methods (refit only where channel sets differ). Keep only FCz and POz after cleaning.
- In each worker compute condition dB values for all combinations of E2 × E3 (own, pooled conditions, code-exact all trials) × E4 × E5 × CR lock ((a) 1000 ms after onset, (b) 1000 ms after offset, (c) marker 30 as in the code) and E6; return per-subject dicts. PRBT reading (b): markers every second from first to last event using the same weights.
- Limit BLAS threads to 1 per process; memory about 0.5 GB per epoch array; total 17 GB to stream.
- Validate against deposited First/Last alpha (file-name order) and paper statistics (CPT n=55, PLT reward n=18, punishment n=32).

Outcome plans for combined-species claims: prbt-behavior-no-sex-difference and prbt-alpha-no-sex-effect use both species; cpt-theta-no-sex-effect: test humans, state that the mouse half is blocked by the 30-epoch rule and record this protocol ambiguity (dependent-claim rule).

## 9. Optional Next Step

Continue directly with the work in progress, which I last described as: "Next is the human EEG pipeline. I'm checking the source of the tools the authors used, and how fast the data downloads." Concretely: check `date -u`, read `$TMPDIR/ref/pop_rejchan.m` defaults and fetch FASTER's `channel_properties.m`, `epoch_properties.m`, `hurst_exponent.m`; write the cleaning and measure functions in `entries/cavanagh-2021/uh2.py`; time on one or two subjects; in parallel compute the mouse 5C-CPT behaviour by event name and the human behaviour claims from events.tsv.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

Human behaviour works and matches the design. Next I'm re-reading the claims and protocol for the exact criteria before I write the EEG pipeline.

**Agent calls Bash**

```bash
date -u; wc claims/cavanagh-2021.yaml docs/protocol.md entries/cavanagh-2021/uh2.py; cat entries/cavanagh-2021/uh2.py
```

```
Wed Dec 30 09:30:29 UTC 2026
  1046   8813  55512 claims/cavanagh-2021.yaml
   819   8295  50016 docs/protocol.md
   284   1667  11700 entries/cavanagh-2021/uh2.py
  2149  18775 117228 total
"""Loading and measures for OpenNeuro ds003638 (Cavanagh et al. 2021), humans and mice.

Everything is read into memory from the pinned snapshot 1.0.0; nothing is written to disk.

Where the parameters come from. "Code" is the authors' Matlab code deposited in the dataset's own
`code/` folder (the paper: "All data and Matlab codes are available on Openneuro.org"). The claims
file names it as the source that may settle the details it calls open (E1 to E6).

- Wavelets: Methods, "Human and mouse EEG processing" (50 log-spaced frequencies from 1 to 50 Hz,
  width 3/(2 pi f) to 10/(2 pi f)). The exact grid, logspace(.01, 1.7, 50), and the logarithmic growth
  of the width (E5) are the code's (Step2_Process_UH2.m, UH2_PST_LEC1234.m and the others).
- tf-ROIs: Table 3 and Table S2 for the times and bands. The grid rows (E4) are the code's
  (for example frex1=18, frex2=27 for 4 to 8 Hz), which are the frequencies nearest the band edges.
- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`.
"""
[... 269 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Cavanagh et al. (2021), Translational Psychiatry, on OpenNeuro ds003638.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record as served by PubMed Central (PMC8448772, open access JATS), main
6	# text with Methods and Tables 1 to 3, and the Supplemental Material (MOESM1, a .docx), with its
7	# Figures S1 to S4. The main text's figures were not at hand (no PDF); their legends were read. The
8	# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
9	# finds them only when it is also given the text extracted from that file.
10	#
11	# Code: the paper says "All data and Matlab codes are available on Openneuro.org, accession
12	# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
13	# reader does not open, so IT WAS NOT READ. Details called open below are open in the paper's text and
14	# supplement; the deposited Matlab code may settle them. The author should look there first (author,
15	# step 1.6; the order of sources is in reader, step 2).
16	#
17	# Data the paper used.
18	# Humans: 57 healthy adults recruited (18 to 35 years), 55 with behaviour and EEG on three tasks.
19	#   BioSemi Active Two, 64 scalp leads, 4 EOG, nose and two mastoids, 512 Hz, CMS/DRL reference.
20	#   PRBT (progressive ratio breakpoint task): joystick rotations for points, 5, 15, 35, 70, 120 and
[... 1027 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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

**Agent**

The clock is fine (09:30). I'm re-reading the authors' cleaning code and processing steps so I can implement them exactly.

**Agent calls Bash**

```bash
cat > $TMPDIR/sc.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
for f in sorted(files()):
    if f.endswith(".m") and re.search(sys.argv[1],f): print("=====",f,files()[f]["size"]);print(fetch(f).decode("latin1"))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/sc.py "APPLE|Step1|Step2"
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bu7xiijzz.txt

Preview (first 2KB):
===== code/APPLE_UH2.m 10668
function [EEG,bad_chans,bad_epochs,bad_ICAs,PV]=APPLE_UH2(EEG,eeg_chans,ref_chan,Do_ICA,subno,VEOG,session,BV_Chanlocs_60)
% Algorithmic Pre-Processing Line for EEG
% Intellectual Property of James F Cavanagh   [removed: an e-mail address]    2013
% Use eeglab12_0_2_1b and in the plugins folder include the following:
% FASTER 1.2.3:        http://sourceforge.net/projects/faster/ 
% ADJUST:     http://www.unicog.org/pm/pmwiki.php/MEG/RemovingArtifactsWithADJUST
% Gratton Eyeblink Correction:      can't find the website, but it doesn't work well and I'm going to remove it anyways.  Just have 1 for Do_ICA always.

% ===================
%   MANDATORY INPUT  
% ===================
% EEG        - The eponymous EEGLab array
% eeg_chans  - vector of EEG channels (exclude VEOG, HEOG, anything else here)
% ref_chan   - Call_APPLE should have re-ref'd the data to Fz or FCz     
% Do_ICA     - Do ICAs or not?  If no, it will run Gratton regression if there is VEOG
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bu7xiijzz.txt; grep -n "^=====" $F; sed -n '45,265p' $F | cut -c1-230
```

```
1:===== code/APPLE_UH2.m 10668
271:===== code/Step1_Import_UH2.m 4333
388:===== code/Step1_Import_UH2_PRBP.m 2864
471:===== code/Step2_Process_UH2.m 14684
785:===== code/Step2_Process_UH2_PRBP.m 7134
963:===== code/Step2_Process_UH2_TOPOs.m 12875

% Get Vertex Site
for ai=1:dims(1), Z(ai)=EEG.chanlocs(ai).Z;  end
Vertex=find(Z==max(Z));  clear Z;
% Get ERP % Topo of these data prior to fixen's
TEMPPRE = pop_reref( EEG, []);
PreFixERP=eegfilt(squeeze(mean(TEMPPRE.data(Vertex,:,:),3)),TEMPPRE.srate,[],20);
PreFixERP=PreFixERP-repmat(mean(PreFixERP),1,length(PreFixERP));
% Get times irrespective of sample rate
T1=find( abs(TEMPPRE.times-300) == min(abs(TEMPPRE.times-300)) )  ;
T2=find( abs(TEMPPRE.times-400) == min(abs(TEMPPRE.times-400)) )  ;
PreFixTopo=squeeze(mean(mean(TEMPPRE.data(:,T1:T2,:),2),3));  % Topo w/ blinks
clear TEMPPRE; 

[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bu7xiijzz.txt; awk '/^===== .*Step1/{p=1} p' $F | head -480 | cut -c1-210
```

```
===== code/Step1_Import_UH2.m 4333
%%
clear all; clc

rootdir='Y:\EEG_Data\UH2 UH3\UH2\Human\';
datadir=[rootdir,'Raw bdf\'];
procddir=[rootdir,'Preproc\'];
scriptdir='Z:\EXPERIMENTS\UH2\Human\';  addpath(scriptdir);
locpath=('Y:\Programs\eeglab12_0_2_1b\plugins\dipfit2.2\standard_BESA\standard-10-5-cap385.elp');

eeglabpath='Y:\Programs\eeglab14_0_0b';
addpath(eeglabpath);  eeglab;
set(0,'DefaultFigureColormap',feval('jet'));

cd(datadir)
filz=dir(['*.bdf']);

for fi=1:length(filz)
    
    % Make subno
[... 460 more lines not kept]
```

**Agent**

Everything needed is specified there. I'm fetching the last FASTER helper and the channel locations, then writing the human pipeline.

**Agent calls Bash**

```bash
cd $TMPDIR/ref; for f in distancematrix.m; do curl -sS -m 20 https://raw.githubusercontent.com/sccn/FASTER/master/$f; done; curl -sS -m 20 https://raw.githubusercontent.com/sccn/eeglab/master/functions/sigprocfunc/spheric_spline.m | head -5; sed -n '/spheric_spline(/,$p' eeg_interp.m | grep -n "function" ; awk '/^function.*spheric_spline/{p=1} p' eeg_interp.m | head -90
cd - >/dev/null; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bu7xiijzz.txt; sed -n '785,900p' $F | cut -c1-180
cat > $TMPDIR/cl.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
m=sio.loadmat(io.BytesIO(fetch("code/chanlocs_BS64.mat")),squeeze_me=True);k=[x for x in m if x[0]!="_"];print(k);c=m[k[0]];print(c.dtype.names,len(c))
for i in(0,1,29,32,33,46,63):print(i,[c[i][n] for n in("labels","X","Y","Z")])
X=np.array([[float(c[i][n]) for n in "XYZ"] for i in range(64)]);print(np.linalg.norm(X,axis=1).round(1)[:10],[c[i]["labels"] for i in np.where(X[:,0]==X[:,0].max())[0]])
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")))
print({s[4:]:int((e.c==116).sum()) for s,e in ev.items()})
print({s[4:]:round(files()["%s/eeg/%s_task-5CCPTPSTPRBP_eeg.bdf"%(s,s)]["size"]/1e6) for s in ev})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/cl.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/cavanagh-2021/uh2.py <<'E'


# ---------------------------------------------------------------- humans: events and behaviour
GO, NOGO = (1, 2, 3, 4, 5), (6,)          # Trigger Translator.xlsx in the dataset's code folder
HIT, WRONG, FA, CR, MISS = range(11, 16), range(41, 46), range(61, 66), (30,), (80,)


def subjects():
    p = tsv("participants.tsv").rename(columns={"UH2_ID": "uid"})
    p["sub"] = p.participant_id
    return p[["sub", "uid", "sex", "age"]]


def events(sub):
    """events.tsv with `c`, the task code: the low byte of the BioSemi trigger word (Step1_Import_UH2.m)."""
    e = tsv("%s/eeg/%s_task-%s_events.tsv" % (sub, sub, TASK))
    e["value"] = pd.to_numeric(e["value"], errors="coerce")
    e = e[np.isfinite(e.value)].copy()
    e["c"] = e.value.astype(int) & 255
    return e.reset_index(drop=True)


def cpt_trials(e):
    """One row per 5C-CPT stimulus: onset (s), go, hard (a mask, code 22, follows), out (hit, wrong
    direction, fa, cr, miss), rt (s, stimulus to response), end (s, stimulus to code 30)."""
    keep = set(range(1, 7)) | {21, 22, 23, 25, 30, 80} | set(HIT) | set(WRONG) | set(FA)
    q = e[e.c.isin(keep)]
    on, c = q.onset.values, q.c.values
    st = np.r_[np.where(c <= 6)[0], len(c)]
    kinds = [("hit", HIT), ("wrong", WRONG), ("fa", FA), ("cr", CR), ("miss", MISS)]
    T = []
    for a, b in zip(st[:-1], st[1:]):
        cc, lat = c[a + 1:b], on[a + 1:b] - on[a]
        first = lambda S: next((l for x, l in zip(cc, lat) if x in S), np.nan)
        out = next((k for x in cc for k, S in kinds if x in S), "none")
        T.append(dict(onset=on[a], go=c[a] < 6, hard=22 in cc, out=out, rt=first((21, 23, 25)), end=first((30,)), mask=first((22,))))
    return pd.DataFrame(T)


def plt_trials(e):
    """One row per PLT stimulus pair (code 31): onset, fb ('R' for 32, 'P' for 39), lat (s to feedback)."""
    q = e[e.c.isin([31, 32, 39])]
    on, c = q.onset.values, q.c.values
    T = []
    for i in np.where(c == 31)[0]:
        ok = i + 1 < len(c) and c[i + 1] != 31
        T.append(dict(onset=on[i], fb={32: "R", 39: "P"}[c[i + 1]] if ok else "", lat=on[i + 1] - on[i] if ok else np.nan))
    return pd.DataFrame(T)


_plt = None


def plt_choices(uid):
    """The PLT behaviour of one subject from the sheets in the dataset's code folder, or None: Target
    Choice (1 target, 0 nontarget, -1 no response), Reaction Time (ms), Target Probability, Reinforcement."""
    global _plt
    if _plt is None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            _plt = pd.read_excel(io.BytesIO(fetch("code/Copy of UH2 PLT Updated 09-11-17.xlsx")), sheet_name=None)
    up = [f for f in files() if f.startswith("code/updated subjs xls sheets/UH2_PL_U%05d_" % uid)]
    if up:
        d = pd.read_csv(io.BytesIO(fetch(up[0])))
    elif "U%05d" % uid in _plt:
        d = _plt["U%05d" % uid]
    else:
        return None
    d = d.rename(columns=lambda c: str(c).strip())
    d = d[["Trial", "Target Choice", "Reaction Time", "Target Probability", "Reinforcement"]].apply(pd.to_numeric, errors="coerce")
    d = d[d.Trial.fillna(0) != 0].reset_index(drop=True)
    d.columns = ["trial", "choice", "rt", "prob", "reinf"]
    return d


# ---------------------------------------------------------------- humans: reading and cleaning the EEG
def bdf_header(path):
    h = fetch(path, 0, 256)
    nc = int(h[252:256])
    v = fetch(path, 256, 256 * (nc + 1))
    f = lambda o, w: [v[o * nc + i * w:o * nc + (i + 1) * w].decode("latin1").strip() for i in range(nc)]
    pmin, pmax, dmin, dmax = (np.array(f(o, 8), float) for o in (104, 112, 120, 128))
    return dict(names=f(0, 16), unit=f(96, 8), n=int(h[236:244]), dur=float(h[244:252]), size=256 * (nc + 1), nc=nc,
                srate=int(f(216, 8)[0]), gain=(pmax - pmin) / (dmax - dmin))


def bdf(sub, t0, t1, threads=4):
    """(header, first second read, X (72 channels x samples, float32, microvolts), trigger byte)
    for the whole seconds covering t0 to t1, streamed in ranges."""
    from concurrent.futures import ThreadPoolExecutor
    path = "%s/eeg/%s_task-%s_eeg.bdf" % (sub, sub, TASK)
    h = bdf_header(path)
    a, b = max(0, int(t0)), min(h["n"], int(np.ceil(t1)))
    fs, nc = h["srate"], h["nc"]
    X, trig = np.empty((72, (b - a) * fs), np.float32), np.empty((b - a) * fs, np.uint8)
    rec = nc * fs * 3

    def part(r):
        n = min(40, b - r)
        d = np.frombuffer(fetch(path, h["size"] + r * rec, h["size"] + (r + n) * rec), np.uint8).reshape(n, nc, fs, 3)
        o = slice((r - a) * fs, (r - a + n) * fs)
        trig[o] = d[:, nc - 1, :, 0].ravel()
        v = np.zeros((n, 72, fs, 4), np.uint8)
        v[..., 1:] = d[:, :72]
        v = v.reshape(-1).view("<i4").reshape(n, 72, fs) >> 8
        X[:, o] = v.transpose(1, 0, 2).reshape(72, -1) * h["gain"][:72, None]

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(part, range(a, b, 40)))
    return h, a, X, trig


def cut(X, fs, first, onsets, lo, hi):
    """Epochs (channels x time x trials) from lo to hi s about the onsets, re-referenced to channel 65
    as in Step1_Import_UH2.m, with each epoch's mean removed; ok marks the onsets inside the data."""
    s = np.round((np.asarray(onsets) - first) * fs).astype(int)
    a, n = int(round(lo * fs)), int(round((hi - lo) * fs))
    ok = (s + a >= 0) & (s + a + n <= X.shape[1])
    E = np.empty((72, n, ok.sum()), np.float32)
    for j, i in enumerate(s[ok]):
        x = X[:, i + a:i + a + n]
        E[:, :, j] = x - x.mean(1, keepdims=True)
    E -= E[64:65].copy()
    return E, ok


_loc = None


def locs():
    global _loc
    if _loc is None:
        c = sio.loadmat(io.BytesIO(fetch("code/chanlocs_BS64.mat")), squeeze_me=True)["chanlocs_BS64"]
        _loc = dict(names=[str(x["labels"]) for x in c], xyz=np.array([[float(x[k]) for k in "XYZ"] for x in c]),
                    theta=np.array([float(x["theta"]) for x in c]), radius=np.array([float(x["radius"]) for x in c]))
    return _loc


def _z(x):
    """min_z_JFC in APPLE_UH2.m: z over items, NaN to 0."""
    s = x.std(0, ddof=1)
    return np.nan_to_num((x - x.mean(0)) / np.where(s == 0, np.nan, s))


def hurst(x):
    """FASTER's hurst_exponent.m: slope of log(bin size x SD) on log(bin size), halving the series."""
    lx, ly, b = [], [], 1
    x = x.astype(np.float64)
    while len(x) > 4:
        lx.append(np.log(b))
        ly.append(np.log(b * x.std(ddof=1)) if x.std() > 0 else np.nan)
        n = len(x) // 2
        x, b = (x[0:2 * n:2] + x[1:2 * n:2]) / 2, b * 2
    return np.polyfit(lx, ly, 1)[0] if np.isfinite(ly).all() else np.nan


def bad_channels(D, ref=46):
    """(FASTER, pop_rejchan) flags for D (64 x samples, referenced to FCz). FASTER as APPLE_UH2.m uses it:
    |z| > 3 on the variance (corrected for the distance to the reference by a quadratic) or the Hurst
    exponent. pop_rejchan with its defaults: kurtosis over 400."""
    L = locs()
    r, th = L["radius"], np.deg2rad(L["theta"])
    dist = np.sqrt(np.maximum(0, r[ref] ** 2 + r ** 2 - 2 * r[ref] * r * np.cos(th[ref] - th)))
    var = D.var(1, ddof=1, dtype=np.float64)
    v = var - np.polyval(np.polyfit(dist, var, 2), dist)
    h = np.array([hurst(x) for x in D])
    h = np.where(np.isnan(h), np.nanmean(h), h)
    z = _z(np.c_[v, h])
    k = np.zeros(64)
    for i in range(64):
        if var[i] > 0:
            y = D[i].astype(np.float64)
            y -= y.mean()
            k[i] = (y ** 4).mean() / (y ** 2).mean() ** 2
    return (np.abs(z) > 3).any(1), k > 400


def interpolator(bad):
    """64 x 64 matrix of EEGLAB's spherical interpolation (eeg_interp.m, spheric_spline: m = 4, 7 terms)."""
    from scipy.special import eval_legendre
    W = np.eye(64)
    if not bad.any():
        return W
    xyz = locs()["xyz"]
    xyz = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    g, b = np.where(~bad)[0], np.where(bad)[0]

    def G(A, B):
        ei = 1 - np.sqrt(((A[:, None] - B[None]) ** 2).sum(2))
        return sum((2 * n + 1) / (n ** 4 * (n + 1) ** 4) * eval_legendre(n, ei) for n in range(1, 8)) / (4 * np.pi)
    C = np.linalg.pinv(np.vstack([G(xyz[g], xyz[g]), np.ones(len(g))]))[:, :len(g)]
    cen = np.eye(len(g)) - 1 / len(g)
    W[b] = 0
    W[np.ix_(b, g)] = G(xyz[b], xyz[g]) @ C @ cen + 1 / len(g)
    return W


def bad_epochs(E):
    """FASTER's epoch_properties.m: |z| > 3 on the mean deviation, the variance or the amplitude range."""
    m = E.mean(1)
    dev = np.abs(m - m.mean(1, keepdims=True)).mean(0)
    return (np.abs(_z(np.c_[dev, E.var(1, ddof=1).mean(0), np.ptp(E, axis=1).mean(0)])) > 3).any(1)


def ica(D, n_max=120000):
    """Infomax ICA (logistic source model, as runica) solved with picard from the identity, on the
    principal components up to the rank, as pop_runica does. (W, A, converged). Every k-th sample is
    used, k chosen so that about 120000 remain (above the 25 C^2 samples APPLE_UH2.m asks for). There is
    no random draw: runica's data shuffle is replaced by a full-batch solver of the same likelihood."""
    from picard import picard
    X = D[:, ::max(1, D.shape[1] // n_max)].astype(np.float64)
    X = X - X.mean(1, keepdims=True)
    d, U = np.linalg.eigh(X @ X.T / X.shape[1])
    keep = d > d.max() * 1e-7
    K = (U[:, keep] / np.sqrt(d[keep])).T
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        _, W, _ = picard(K @ X, ortho=False, extended=False, fun="tanh", whiten=False, centering=False,
                         w_init=np.eye(len(K)), max_iter=300, tol=1e-4)
    return W @ K, (U[:, keep] * np.sqrt(d[keep])) @ np.linalg.inv(W), not any("converge" in str(x.message) for x in w)


def blinks(D, W, A, veog):
    """Components APPLE_UH2.m proposes for removal: by the correlation with VEOG, and by the frontopolar
    template; in each, |z| > 3 over components, else the largest."""
    s = W @ D
    s -= s.mean(1, keepdims=True)
    v = veog - veog.mean()
    r = np.abs(s @ v) / np.sqrt((s ** 2).sum(1) * (v ** 2).sum())
    pick = lambda r: np.where(np.abs(_z(r[:, None])[:, 0]) > 3)[0] if (np.abs(_z(r[:, None])) > 3).any() else np.array([np.abs(r).argmax()])
    xyz = locs()["xyz"]
    fp = xyz[xyz[:, 0].argmax()]
    tmpl = np.exp(-((xyz - fp) ** 2).sum(1) / (2 * 30 ** 2))
    t = np.array([np.corrcoef(a, tmpl)[0, 1] for a in A.T])
    return pick(r), pick(t), r


def clean_epochs(E, uid, chan, both=False):
    """One scalp channel after APPLE_UH2.m. E is 72 x time x trials from `cut`. Returns a dict with the
    channel (time x good trials) under three blink rules: 'veog' (components matching the vertical EOG,
    the main one), 'both' (those and the frontopolar template's) and 'none'. both=True interpolates only
    the channels flagged by the two methods (E1 b)."""
    n, k = E.shape[1:]
    D = E[:64].reshape(64, -1) - E[46].reshape(1, -1)            # reference FCz, for FASTER
    fa, ke = bad_channels(D)
    bad = fa & ke if both else fa | ke
    if uid == 38 and not both:                                   # by hand in APPLE_UH2.m
        bad[56] = True
    D = (interpolator(bad) @ D).astype(np.float32)
    D -= D.mean(0)
    be = bad_epochs(D.reshape(64, n, k))
    D = D.reshape(64, n, k)[:, :, ~be].reshape(64, -1)
    veog = (E[68] - E[69])[:, ~be].reshape(-1)
    W, A, conv = ica(D)
    iv, it, r = blinks(D, W.astype(np.float32), A, veog)
    x = D[chan]
    rm = lambda c: x - (A[chan, c] @ W[c]) @ D
    out = {"veog": rm(iv), "both": rm(np.union1d(iv, it)), "none": x}
    return dict({q: v.reshape(n, -1) for q, v in out.items()}, good=~be, faster=np.where(fa)[0], kurt=np.where(ke)[0],
                bad=np.where(bad)[0], ncomp=len(W), removed=iv, template=it, rmax=float(r.max()), converged=conv)
E
cat > $TMPDIR/h1.py <<'E'
import sys,time,resource;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
sub=sys.argv[1];t=time.time();e=events(sub);S=subjects().set_index("sub");uid=int(S.uid[sub])
C=cpt_trials(e);P=plt_trials(e);print(sub,len(C),len(P),e.onset.min(),e.onset.max())
h,a,X,tr=bdf(sub,e.onset.min()-3,e.onset.max()+6);print("read",time.time()-t,X.shape,h["unit"][:2],h["gain"][0],h["srate"])
i=np.round((e.onset.values-a)*512).astype(int);print("trigger match",np.mean(tr[i]==e.c.values),np.mean(tr[i-2]==e.c.values))
on=np.sort(np.r_[C.onset,P.onset]);E,ok=cut(X,512,a,on,-2,5);print("cut",time.time()-t)
r=clean_epochs(E,uid,46);print("clean",time.time()-t,{k:v for k,v in r.items() if k not in("veog","both","none","good")},r["good"].sum(),len(ok))
for k in("veog","both","none"):print(k,r[k].std())
del E
tk=e.onset[e.c==116].values;E,ok=cut(X,512,a,tk,-2,2);r=clean_epochs(E,uid,29);print("prbt",time.time()-t,{k:v for k,v in r.items() if k not in("veog","both","none","good")},r["good"].sum(),len(ok))
p=power(r["veog"].astype(float),512,allrows("alpha"));b=p.mean((1,2));w=slice(2*512,2*512+103)
print("alpha first,last",db(p[:,w,:50].mean(2),b),db(p[:,w,-50:].mean(2),b),time.time()-t,"GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; for s in sub-004 sub-010; do $TMPDIR/v/bin/python -W ignore $TMPDIR/h1.py $s & done; wait
```

```
sub-004 216 200 0.265625 2424.966796875
read 7.638730764389038 (72, 1244672) ['uV', 'uV'] 0.031249942257996932 512
trigger match 1.0 0.002139495079161318
cut 7.928079128265381
clean 28.875884532928467 {'faster': array([18, 42]), 'kurt': array([], dtype=int64), 'bad': array([18, 42]), 'ncomp': 61, 'removed': array([60]), 'template': array([60]), 'rmax': 0.9606661796569824, 'converged': True} 412 416
veog 8.920231615218396
both 8.920231615218396
none 8.946314
prbt 44.9287326335907 {'faster': array([42]), 'kurt': array([], dtype=int64), 'bad': array([42]), 'ncomp': 62, 'removed': array([61]), 'template': array([61]), 'rmax': 0.9749358892440796, 'converged': True} 385 399
alpha first,last -2.5419013500213623 -0.25984975695610046 45.335721015930176 GB 2.78198
sub-010 216 200 0.578125 2429.384765625
read 7.2931647300720215 (72, 1247232) ['uV', 'uV'] 0.031249942257996932 512
trigger match 1.0 0.0020815986677768525
cut 7.527470827102661
clean 30.200358629226685 {'faster': array([11, 33]), 'kurt': array([], dtype=int64), 'bad': array([11, 33]), 'ncomp': 61, 'removed': array([60]), 'template': array([60]), 'rmax': 0.8966308236122131, 'converged': True} 406 416
veog 10.805832078854223
both 10.805832078854223
none 10.805788
prbt 56.70741891860962 {'faster': array([34]), 'kurt': array([], dtype=int64), 'bad': array([34]), 'ncomp': 62, 'removed': array([61]), 'template': array([61]), 'rmax': 0.7699152827262878, 'converged': True} 556 568
alpha first,last -1.6200875043869019 -2.026975631713867 57.45015788078308 GB 2.783668
```

**Agent**

Triggers match the data exactly, and cleaning finds one clear blink component per subject. Now I'm adding the measures, cutting memory use, and timing it.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
s=s.replace('''    D = (interpolator(bad) @ D).astype(np.float32)
    D -= D.mean(0)
    be = bad_epochs(D.reshape(64, n, k))
    D = D.reshape(64, n, k)[:, :, ~be].reshape(64, -1)
''','''    D = interpolator(bad).astype(np.float32) @ D
    D -= D.mean(0)
    D = D.reshape(64, n, k)
    be = bad_epochs(D)
    D = D[:, :, ~be].reshape(64, -1)
''')
s=s.replace('''    x = D[chan]
    rm = lambda c: x - (A[chan, c] @ W[c]) @ D
    out = {"veog": rm(iv), "both": rm(np.union1d(iv, it)), "none": x}
    return dict({q: v.reshape(n, -1) for q, v in out.items()}, good=~be,''','''    unit = np.eye(64)[chan]
    op = {q: (unit - A[chan, c] @ W[c]).astype(np.float32) for q, c in
          (("veog", iv), ("both", np.union1d(iv, it)), ("none", np.array([], int)))}
    return dict({q: (v @ D).reshape(n, -1) for q, v in op.items()}, good=~be, op=op,''')
s=s.replace('''def ica(D, n_max=120000):''','''def ica(D, n_max=100000):''').replace("k chosen so that about 120000 remain (above the 25 C^2 samples APPLE_UH2.m asks for)","k chosen so that 100000 to 200000 remain (the 25 C^2 samples APPLE_UH2.m asks for)")
s=s.replace('''    n = 2 ** int(np.ceil(np.log2(len(x) + len(t) - 1)))
    fx = np.fft.fft(x, n)''','''    n = sfft.next_fast_len(len(x) + len(t) - 1)
    fx = sfft.fft(x, n)''').replace("c = np.fft.ifft(np.fft.fft(w, n) * fx)","c = sfft.ifft(sfft.fft(w, n) * fx)").replace("from scipy import stats\n","from scipy import fft as sfft\nfrom scipy import stats\n")
s+='''

# ---------------------------------------------------------------- humans: the measures
FS = 512


def _win(P, centre, lo, hi):
    """P (freq, time, trial) in a window lo to hi s about each trial's own sample `centre`."""
    a, n = int(round(lo * FS)), int(round((hi - lo) * FS)) + 1
    i = centre[None] + a + np.arange(n)[:, None]
    return P[:, i, np.arange(P.shape[2])[None]]


def _measure(band, P, all_idx, conds, lock, stim, roi, everyone):
    """{(rows, e2, e3, cond): dB} for conditions given as trial masks. lock and stim are the samples of
    the locked event and of the stimulus. e2: 'a' baseline before the stimulus, 'b' before the locked
    event; e3: 'own', 'pooled' (the conditions together), 'all' (every trial of the task, as the code)."""
    R = _win(P, lock, *roi)
    B = {"a": _win(P, stim, -.3, -.2).mean(1), "b": _win(P, lock, -.3, -.2).mean(1)}
    M = {c: R[:, :, m].mean(2) if m.any() else None for c, m in conds.items()}
    pooled = np.any(list(conds.values()), 0)
    out = {}
    for r in ("code", "inside"):
        k = np.isin(all_idx, rows(band, r))
        for e2 in "ab":
            for c, m in conds.items():
                for e3, who in (("own", m), ("pooled", pooled), ("all", everyone)):
                    if m.any():
                        out[r, e2, e3, c] = db(M[c][k], B[e2][k][:, who].mean(1))
    return out


def human_eeg(sub, uid, e1b=True):
    """All EEG measures of one subject: (list of records, dict of quality numbers)."""
    e = events(sub)
    C, Pl = cpt_trials(e), plt_trials(e)
    h, first, X, trig = bdf(sub, e.onset.min() - 3, e.onset.max() + 6)
    fs = h["srate"]
    s = np.round((e.onset.values - first) * fs).astype(int)
    q = dict(sub=sub, uid=uid, seconds=X.shape[1] / fs, trigger_match=float(np.mean(trig[s] == e.c.values)), unit=h["unit"][0])
    rec = []
    # ---- 5C-CPT and PLT
    b = plt_choices(uid)
    Pl["choice"], Pl["prob"] = np.nan, np.nan
    if b is not None and len(b) == len(Pl):
        Pl["choice"], Pl["prob"] = b.choice.values, b.prob.values
    C["task"], Pl["task"] = "cpt", "plt"
    T = pd.concat([C, Pl]).sort_values("onset").reset_index(drop=True)
    E, ok = cut(X, fs, first, T.onset, -2, 5)
    T = T[ok].reset_index(drop=True)
    for e1 in ("a", "b") if e1b else ("a",):
        r = clean_epochs(E, uid, 46, both=e1 == "b")
        q.update({"cpt_%s_%s" % (k, e1): r[k] for k in ("bad", "ncomp", "removed", "template", "rmax", "converged")})
        q["cpt_kurt"], q["cpt_good"], q["cpt_n"] = r["kurt"], int(r["good"].sum()), len(ok)
        G = T[r["good"]].reset_index(drop=True)
        cpt, hard = (G.task == "cpt").values, (G.hard == True).values
        o = G.out.values
        sm = lambda t: np.nan_to_num(np.round(np.asarray(t, float) * fs)).astype(int) + 2 * fs
        stim = np.full(len(G), 2 * fs)
        for blink in ("veog", "both", "none") if e1 == "a" else ("veog",):
            for width in ("log", "lin") if (e1, blink) == ("a", "veog") else ("log",):
                add = lambda task, lk, D: rec.extend(dict(sub=sub, task=task, e1=e1, blink=blink, width=width, lock=lk, rows=k[0],
                                                          e2=k[1], e3=k[2], cond=k[3], db=v) for k, v in D.items())
                idx = np.union1d(allrows("delta"), allrows("theta"))
                P = power(r[blink], fs, idx, width)
                off = np.where(hard, 1.010, 1.100)          # CR locks: 1 s after onset, 1 s after offset, code 30
                for lk, t in (("onset", np.full(len(G), 1.)), ("offset", off), ("marker", G.end.values)):
                    for go, name in ((("hit",), lk), (("hit", "wrong", "fa"), "codego")):
                        if name == "codego" and lk != "marker":
                            continue
                        cond = {a + "_" + d: cpt & np.isin(o, w) & (hard == (d == "hard")) & np.isfinite(np.where(o == "cr", G.end, G.rt).astype(float))
                                for a, w in (("go", go), ("nogo", ("cr",))) for d in ("easy", "hard")}
                        used = np.any(list(cond.values()), 0)
                        lock = np.where(used, np.where(o == "cr", sm(t), sm(G.rt)), stim)
                        add("cpt", name, _measure("theta", P, idx, cond, lock, stim, (-.5, 0), cpt))
                        if (e1, blink, width) == ("a", "veog", "log"):
                            q.update({"n_%s_%s" % (name, c): int(m.sum()) for c, m in cond.items()})
                fb = (G.task == "plt").values & (G.fb.fillna("") != "").values
                lock = np.where(fb, sm(G.lat), stim)
                main = fb & (G.prob != .5).values
                cc = {(f, x): main & (G.fb == f).values & (G.choice == x).values for f in "RP" for x in (0, 1)}
                rew = dict(high=cc["R", 1], low=cc["R", 0])
                pun = dict(high=cc["P", 0], low=cc["P", 1])
                add("reward", "fb", _measure("delta", P, idx, rew, lock, stim, (.25, .55), fb))
                add("punish", "fb", _measure("ptheta", P, idx, pun, lock, stim, (.45, .75), fb))
                if (e1, blink, width) == ("a", "veog", "log"):
                    q.update({"n_reward_" + c: int(m.sum()) for c, m in rew.items()})
                    q.update({"n_punish_" + c: int(m.sum()) for c, m in pun.items()})
                del P
        del r
    del E
    # ---- PRBT: markers every second in the recording (code 116), and every second from the first to the last task event
    tick = e.onset[e.c == 116].values
    q["ticks"] = len(tick)
    if len(tick) > 20:
        E, ok = cut(X, fs, first, tick, -2, 2)
        idx, w = allrows("alpha"), slice(2 * fs, 2 * fs + int(round(.2 * fs)) + 1)

        def alpha(x, e1, blink, width, lk, good_t):
            P = power(x, fs, idx, width)
            n = P.shape[2]
            base = dict(cut=P[:, int(1.5 * fs):3 * fs + 1].mean((1, 2)), full=P.mean((1, 2)), code=P[:, 2 * fs - 154:2 * fs - 102].mean((1, 2)))
            sel = dict(first=np.arange(n) < 50, last=np.arange(n) >= n - 50)
            tim = dict(first=good_t < good_t.min() + 50, last=good_t > good_t.max() - 50)
            for r in ("code", "inside"):
                k = np.isin(idx, rows("alpha", r))
                for e3, b in base.items():
                    for c in ("first", "last"):
                        for name, ss in ((lk, sel), (lk + "_seconds", tim)):
                            rec.append(dict(sub=sub, task="prbt", e1=e1, blink=blink, width=width, lock=name, rows=r, e2="", e3=e3, cond=c,
                                            db=db(P[:, w][:, :, ss[c]].mean(2)[k], b[k])))

        for e1 in ("a", "b") if e1b else ("a",):
            r = clean_epochs(E, uid, 29, both=e1 == "b")
            q.update({"prbt_%s_%s" % (k, e1): r[k] for k in ("bad", "ncomp", "removed", "template", "rmax", "converged")})
            q["prbt_kurt"], q["prbt_good"], q["prbt_n"] = r["kurt"], int(r["good"].sum()), len(ok)
            for blink in ("veog", "both", "none") if e1 == "a" else ("veog",):
                for width in ("log", "lin") if (e1, blink) == ("a", "veog") else ("log",):
                    alpha(r[blink], e1, blink, width, "tick", tick[ok][r["good"]])
            if e1 == "a":
                keep = (r["op"]["veog"], r["bad"])
            del r
        del E
        t = e.onset[(e.c >= 116) & (e.c <= 122)].values
        reg = np.arange(t.min(), t.max(), 1.)
        E, ok = cut(X, fs, first, reg, -2, 2)
        n, k = E.shape[1:]
        D = interpolator(np.isin(np.arange(64), keep[1])).astype(np.float32) @ E[:64].reshape(64, -1)
        del E
        D -= D.mean(0)
        be = bad_epochs(D.reshape(64, n, k))
        q["regular_n"], q["regular_good"] = k, int((~be).sum())
        alpha((keep[0] @ D).reshape(n, k)[:, ~be], "a", "veog", "log", "regular", reg[ok][~be])
    return rec, q
'''
open(p,"w").write(s)
E
cat > $TMPDIR/h2.py <<'E'
import sys,time,resource,pickle,os;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
sub=sys.argv[1];S=subjects().set_index("sub");t=time.time();r,q=human_eeg(sub,int(S.uid[sub]))
pickle.dump((r,q),open(os.environ["TMPDIR"]+"/h_%s.pkl"%sub,"wb"));print(sub,len(r),round(time.time()-t),"s GB",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; for s in sub-004 sub-010 sub-015; do $TMPDIR/v/bin/python -W ignore $TMPDIR/h2.py $s & done; wait; free -g | head -2
$TMPDIR/v/bin/python - <<'E'
import pickle,os,pandas as pd
r,q=pickle.load(open(os.environ["TMPDIR"]+"/h_sub-010.pkl","rb"));print(q);d=pd.DataFrame(r)
print(d[(d.rows=="code")&(d.width=="log")&(d.blink=="veog")&(d.e1=="a")].pivot_table(index=["task","lock","e2","e3"],columns="cond",values="db").round(2).to_string())
E
```

```
sub-004 1344 107 s GB 2.13
sub-010 1344 110 s GB 2.11
sub-015 1344 126 s GB 2.13
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
{'sub': 'sub-010', 'uid': 10, 'seconds': 2436.0, 'trigger_match': 1.0, 'unit': 'uV', 'cpt_bad_a': array([11, 33]), 'cpt_ncomp_a': 61, 'cpt_removed_a': array([52]), 'cpt_template_a': array([52]), 'cpt_rmax_a': 0.8781492114067078, 'cpt_converged_a': True, 'cpt_kurt': array([], dtype=int64), 'cpt_good': 405, 'cpt_n': 416, 'n_onset_go_easy': 83, 'n_onset_go_hard': 73, 'n_onset_nogo_easy': 18, 'n_onset_nogo_hard': 18, 'n_offset_go_easy': 83, 'n_offset_go_hard': 73, 'n_offset_nogo_easy': 18, 'n_offset_nogo_hard': 18, 'n_marker_go_easy': 83, 'n_marker_go_hard': 73, 'n_marker_nogo_easy': 18, 'n_marker_nogo_hard': 18, 'n_codego_go_easy': 88, 'n_codego_go_hard': 74, 'n_codego_nogo_easy': 18, 'n_codego_nogo_hard': 18, 'n_reward_high': 51, 'n_reward_low': 25, 'n_punish_high': 50, 'n_punish_low': 18, 'cpt_bad_b': array([], dtype=int64), 'cpt_ncomp_b': 63, 'cpt_removed_b': array([62]), 'cpt_template_b': array([62]), 'cpt_rmax_b': 0.8995793461799622, 'cpt_converged_b': True, 'ticks': 568, 'prbt_bad_a': array([34]), 'prbt_ncomp_a': 62, 'prbt_removed_a': array([61]), 'prbt_template_a': array([61]), 'prbt_rmax_a': 0.769711971282959, 'prbt_converged_a': True, 'prbt_kurt': array([], dtype=int64), 'prbt_good': 557, 'prbt_n': 568, 'prbt_bad_b': array([], dtype=int64), 'prbt_ncomp_b': 63, 'prbt_removed_b': array([61]), 'prbt_template_b': array([61]), 'prbt_rmax_b': 0.7482637763023376, 'prbt_converged_b': True, 'regular_n': 578, 'regular_good': 566}
cond                              first  go_easy  go_hard  high  last   low  nogo_easy  nogo_hard
task   lock            e2 e3                                                                     
cpt    codego          a  all       NaN     1.31     1.67   NaN   NaN   NaN      -0.98      -0.32
             
[... 46 more lines not kept]
```

**Agent**

It works: 110 s per subject, or about 27 minutes in four processes. Profiling now, because the notebook runs this more than once.

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; $TMPDIR/v/bin/python -W ignore -m cProfile -s tottime $TMPDIR/h2.py sub-010 2>&1 | head -32
```

```
sub-010 1344 94 s GB 2.12
         10785232 function calls (10638223 primitive calls) in 95.326 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        4   20.723    5.181   57.699   14.425 _core_picard.py:13(core_picard)
        4   14.714    3.678   16.910    4.228 uh2.py:442(bad_channels)
      568   12.991    0.023   12.991    0.023 densities.py:50(score_and_der)
      564   12.079    0.021   23.778    0.042 _core_picard.py:195(_line_search)
    52687   10.503    0.000   10.503    0.000 densities.py:43(log_lik)
23681/1579    5.229    0.000    1.410    0.001 {method 'read' of '_ssl._SSLSocket' objects}
      243    4.196    0.017    4.197    0.017 {built-in method scipy.fft._duccfft.pyduccfft.c2c}
    90172    2.310    0.000    2.310    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        4    1.238    0.310   78.577   19.644 uh2.py:523(clean_epochs)
2209/2207    1.078    0.000    1.247    0.001 {method 'reshape' of 'numpy.ndarray' objects}
     9431    0.986    0.000    1.740    0.000 _methods.py:148(_var)
       11    0.968    0.088    5.246    0.477 uh2.py:173(power)
    68/45    0.755    0.011    0.560    0.012 {method 'do_handshake' of '_ssl._SSLSocket' objects}
    68/46    0.704    0.010    0.557    0.012 {method 'connect' of '_socket.socket' objects}
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1; sed -n 1,75p $($TMPDIR/v/bin/python -c "import picard,os;print(os.path.dirname(picard.__file__))")/densities.py
uv pip install -q --python $TMPDIR/v/bin/python numexpr 2>&1 | tail -1
python3 - <<'E'
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
s=s.replace("k[i] = (y ** 4).mean() / (y ** 2).mean() ** 2","y *= y\n            k[i] = (y @ y) / len(y) / y.mean() ** 2")
s=s.replace("def clean_epochs(E, uid, chan, both=False):","def clean_epochs(E, uid, chan, both=False, flags=None):").replace("    fa, ke = bad_channels(D)\n","    fa, ke = bad_channels(D) if flags is None else flags        # the flags do not depend on E1, so they are reused\n")
s=s.replace("good=~be, op=op,","good=~be, op=op, flags=(fa, ke),")
s=s.replace('''    for e1 in ("a", "b") if e1b else ("a",):
        r = clean_epochs(E, uid, 46, both=e1 == "b")
''','''    flags = None
    for e1 in ("a", "b") if e1b else ("a",):
        r = clean_epochs(E, uid, 46, e1 == "b", flags)
        flags = r["flags"]
''').replace('''        for e1 in ("a", "b") if e1b else ("a",):
            r = clean_epochs(E, uid, 29, both=e1 == "b")
''','''        flags = None
        for e1 in ("a", "b") if e1b else ("a",):
            r = clean_epochs(E, uid, 29, e1 == "b", flags)
            flags = r["flags"]
''')
open(p,"w").write(s)
E
cp $TMPDIR/h_sub-010.pkl $TMPDIR/old10.pkl
$TMPDIR/v/bin/python -W ignore -m cProfile -s tottime $TMPDIR/h2.py sub-010 2>&1 | head -14
$TMPDIR/v/bin/python -c "
import pickle,os,numpy as np;T=os.environ['TMPDIR'];a=pickle.load(open(T+'/old10.pkl','rb'))[0];b=pickle.load(open(T+'/h_sub-010.pkl','rb'))[0]
print(max(abs(x['db']-y['db']) for x,y in zip(a,b)))"
```

```
# Authors: Pierre Ablin <[removed: an e-mail address]>
#          Alexandre Gramfort <[removed: an e-mail address]>
#          Jean-Francois Cardoso <[removed: an e-mail address]>
#
# License: BSD (3-clause)

import numpy as np
try:
    import numexpr as ne
except ImportError:
    ne = None
from scipy.optimize import check_grad
from numpy.testing import assert_allclose


def check_density(density, tol=1e-6, n_test=10, rng=None):
    if rng is None:
        rng = np.random.RandomState(0)
    Y = rng.randn(n_test)

[... 71 more lines not kept]
```

**Agent**

numexpr is slower, so I'm removing it. The solution hardly moves (0.007 dB), so I'll check whether a looser ICA tolerance gives the same measures.

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; uv pip uninstall -q --python $TMPDIR/v/bin/python numexpr
cat > $TMPDIR/h3.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,"entries/cavanagh-2021")
import uh2,picard
from uh2 import *
o=picard.picard
def f(*a,**k): k["tol"]=float(sys.argv[2]); return o(*a,**k)
picard.picard=f
sub=sys.argv[1];S=subjects().set_index("sub");t=time.time();r,q=human_eeg(sub,int(S.uid[sub]))
pickle.dump((r,q),open(os.environ["TMPDIR"]+"/tol_%s_%s.pkl"%(sub,sys.argv[2]),"wb"));print(sub,sys.argv[2],round(time.time()-t),{k:v for k,v in q.items() if "conv" in k or "removed" in k})
E
for a in "sub-020 1e-3" "sub-020 1e-4" "sub-026 1e-3" "sub-026 1e-4"; do $TMPDIR/v/bin/python -W ignore $TMPDIR/h3.py $a & done; wait
$TMPDIR/v/bin/python -c "
import pickle,os,numpy as np;T=os.environ['TMPDIR']
for s in ('sub-020','sub-026'):
  a,b=[pickle.load(open(T+'/tol_%s_%s.pkl'%(s,k),'rb'))[0] for k in('1e-3','1e-4')]
  d=np.array([abs(x['db']-y['db']) for x,y in zip(a,b)]);print(s,d.max(),d.mean())"
```

```
sub-026 1e-3 78 {'cpt_removed_a': array([23]), 'cpt_converged_a': True, 'cpt_removed_b': array([45, 62]), 'cpt_converged_b': True, 'prbt_removed_a': array([58]), 'prbt_converged_a': True, 'prbt_removed_b': array([62]), 'prbt_converged_b': True}
sub-026 1e-4 87 {'cpt_removed_a': array([23]), 'cpt_converged_a': True, 'cpt_removed_b': array([45, 62]), 'cpt_converged_b': True, 'prbt_removed_a': array([58]), 'prbt_converged_a': True, 'prbt_removed_b': array([62]), 'prbt_converged_b': True}
sub-020 1e-3 89 {'cpt_removed_a': array([59]), 'cpt_converged_a': True, 'cpt_removed_b': array([62]), 'cpt_converged_b': True, 'prbt_removed_a': array([59]), 'prbt_converged_a': True, 'prbt_removed_b': array([62]), 'prbt_converged_b': True}
sub-020 1e-4 107 {'cpt_removed_a': array([59]), 'cpt_converged_a': True, 'cpt_removed_b': array([62]), 'cpt_converged_b': True, 'prbt_removed_a': array([59]), 'prbt_converged_a': True, 'prbt_removed_b': array([62]), 'prbt_converged_b': True}
sub-020 0.19701778888702393 0.007527763943904748
sub-026 0.06912684440612793 0.0020998171963756682
```

**Agent calls Bash**

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; date -u; cd  seq -f "sub-%03g" 1 57 | xargs -P 4 -I{} $TMPDIR/v/bin/python -W ignore $TMPDIR/h2.py {} > $TMPDIR/h_all.log 2>&1; date -u; grep -c "GB" $TMPDIR/h_all.log; grep -v " GB " $TMPDIR/h_all.log | tail -20; sort -t' ' -k5 -n $TMPDIR/h_all.log | tail -3
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nm.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
from collections import Counter
for t in("PRBP","PSD","5CCPT"):
    L=mouse_files(t);seen=set();c=Counter()
    for f,m,s in L:
        R=raw(f);n=tuple(x for x,_ in R);c[(m[:4],n)]+=1
        if (m[:4],n) not in seen: seen.add((m[:4],n));print(t,m,f.split("/")[-1],{k:v.shape for k,v in R[0][1].items()})
    for k,v in c.items():print(t,k,v)
L=mouse_c2_files();print(L[0][0],[x for x,_ in raw(L[0][0])])
print([f for f in files() if re.search("SRT|train",f,re.I)][:20])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/nm.py; $TMPDIR/v/bin/python -W ignore $TMPDIR/sc.py "5CCPT|PST_LEC|CPT_LEC|PRBP_LEC|C2" | grep -n "^=====\|BEH\|HIT\|FA\b\|bias\|RT\b" | cut -c1-200 | head -150
```

```
Wed Dec 30 09:43:11 UTC 2026
Wed Dec 30 10:03:55 UTC 2026
34
    R = _win(P, lock, *roi)
        ^^^^^^^^^^^^^^^^^^^
  File "entries/cavanagh-2021/uh2.py", line 558, in _win
    return P[:, i, np.arange(P.shape[2])[None]]
           ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: index 3789 is out of bounds for axis 1 with size 3584
Traceback (most recent call last):
  File "/tmp/claude-1001/h2.py", line 3, in <module>
    sub=sys.argv[1];S=subjects().set_index("sub");t=time.time();r,q=human_eeg(sub,int(S.uid[sub]))
                                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/cavanagh-2021/uh2.py", line 633, in human_eeg
    add("reward", "fb", _measure("delta", P, idx, rew, lock, stim, (.25, .55), fb))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/cavanagh-2021/uh2.py", line 565, in _measure
    R = _win(P, lock, *roi)
        ^^^^^^^^^^^^^^^^^^^
  File "entries/cavanagh-2021/uh2.py", line 558, in _win
[... 6 more lines not kept]
```

```
PRBP LEC_1.0 LEC1.0_ProgR_05-12-17.mat {'FP01': (3001, 14), 'FP08': (3001, 14), 'FP12': (3001, 14), 'Timestamps': (14, 1), 'Reaction Time': (1, 0)}
PRBP LEC2_2.0 LEC22.0_ProgRatiop1e3_11-01-17.mat {'FP01': (3001, 17), 'FP08': (3001, 17), 'Timestamps': (17, 1), 'Reaction Time': (1, 0)}
PRBP LEC3_3.0 LEC33.0_ProgRatio_1e3_05-14-18.mat {'FP01': (3001, 19), 'FP08': (3001, 19), 'Timestamps': (19, 1), 'Reaction Time': (1, 0)}
PRBP LEC4_2.0 LEC4_2.0_PR_05092018.mat {'FP01': (3001, 16), 'FP08': (3001, 16), 'Timestamps': (16, 1), 'Reaction Time': (1, 0)}
PRBP ('LEC_', ('Reward', 'Present')) 7
PRBP ('LEC2', ('Reward', 'Present')) 4
PRBP ('LEC3', ('Reward', 'Present')) 5
PRBP ('LEC4', ('Reward', 'Present')) 7
PSD LEC_1.0 LEC1.0_PSD3Pair20e_07-19-17.mat {'FP01': (3001, 9), 'FP08': (3001, 9), 'FP12': (3001, 9), 'Timestamps': (9, 1), 'Reaction Time': (9, 1)}
PSD LEC2_2.0 LEC22.0_3p20e_11-14-17.mat {'FP01': (3001, 10), 'FP08': (3001, 10), 'Timestamps': (10, 1), 'Reaction Time': (10, 1)}
PSD LEC3_3.0 LEC33.0_PSD3p20e_05-24-18.mat {'FP01': (3001, 8), 'FP08': (3001, 8), 'Timestamps': (8, 1), 'Reaction Time': (8, 1)}
PSD LEC4_2.1 LEC4_2.1_PSD_D10_06122018.mat {'FP01': (3001, 9), 'FP08': (3001, 9), 'Timestamps': (9, 1), 'Reaction Time': (9, 1)}
PSD ('LEC_', ('Pres 90 Rewarded Correct', 'Pres 80 Rewarded Correct', 'Pres 70 Rewarded Correct', 'Pres 90 Punished Correct', 'Pres 80 Punished Correct', 'Pres 70 Punished Correct', 'Pres 90 Rewarded Incorrect', 'Pres 80 Rewarded Incorrect', 'Pres 70 Rewarded Incorrect', 'Pres 90 Punished Incorrect', 'Pres 80 Punished Incorrect', 'Pres 70 Punished Incorrect', '90 Rewarded Correct', '80 Rewarded Correct', '70 Rewarded Correct', '90 Punished Correct', '80 Punished Correct', '70 Punished Correct', '90 Rewarded Incorrect', '80 Rewarded Incorrect', '70 Rewarded Incorrect', '90 Punished Incorrect', '80 Punished Incorrect', '70 Punished Incorrect')) 7
PSD ('LEC2', ('Pres 90 Rewarded Correct', 'Pres 80 Rewarded Correct', 'Pres 70 Rewarded Correct', 'Pre
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
s=s.replace('''                fb = (G.task == "plt").values & (G.fb.fillna("") != "").values
                lock =''','''                fb = (G.task == "plt").values & (G.fb.fillna("") != "").values
                q["late_feedback"] = int((fb & (G.lat > 4.2).values).sum())
                fb = fb & (G.lat <= 4.2).values      # the tf-ROI after the feedback must end inside the 5 s epoch
                lock =''')
a=s.index("def load_mice(");b=s.index("def join(evs, ch)")
s=s[:a]+'''def _event(name):
    """Event names of the 5C-CPT files with the response window (1.5 and 3 s, or 2 and 4 s) as hard or easy."""
    return re.sub(r" (3|4)s$", " easy", re.sub(r" (1\\.5|2)s$", " hard", name))


def load_mice(task, listing=None, dedupe=True):
    """{mouse: dict(sex, files, ev={event name: dict(FP01, FP08, rt, ts)})}, the sessions of a mouse joined
    in file order (Methods: 'individual sessions were concatenated'). Events are matched by name: some
    5C-CPT files lack two of the twelve. dedupe drops an epoch whose two traces repeat an earlier epoch
    of the same mouse and event exactly (two sessions are deposited twice); d['repeats'] counts them."""
    from concurrent.futures import ThreadPoolExecutor
    lst = mouse_files(task) if listing is None else listing
    with ThreadPoolExecutor(8) as ex:
        raws = list(ex.map(raw, [f for f, _, _ in lst]))
    mice = {}
    for (f, m, sex), R in zip(lst, raws):
        d = mice.setdefault(m, dict(sex=sex, files=[], ev={}, seen=set(), repeats={}, has=[]))
        d["files"].append(f)
        d["has"].append({_event(n) for n, _ in R})
        for name, r in R:
            name = _event(name)
            e = d["ev"].setdefault(name, dict(FP01=[], FP08=[], rt=[], ts=[]))
            rt, ts = np.ravel(r["Reaction Time"]).astype(float), np.ravel(r["Timestamps"]).astype(float)
            x = {c: r[c].astype(np.float64) for c in ("FP01", "FP08")}
            n = max(v.shape[1] if v.size else 0 for v in x.values())
            keep = np.ones(n, bool)
            if dedupe:
                for i in range(n):
                    a = np.concatenate([v[:, i] for v in x.values() if v.size])
                    k = (name, a.tobytes())
                    if a.std() > 0 and k in d["seen"]:
                        keep[i] = False
                    d["seen"].add(k)
                if not keep.all():
                    d["repeats"][f] = d["repeats"].get(f, 0) + int((~keep).sum())
            for c, v in x.items():
                if v.size:
                    e[c].append(v[:, keep])
            e["rt"].append(rt[keep] if len(rt) == n else rt)
            e["ts"].append(ts[keep] if len(ts) == n else ts)
    for d in mice.values():
        for e in d["ev"].values():
            for c in ("FP01", "FP08"):
                e[c] = np.concatenate(e[c], 1) if e[c] else np.empty((3001, 0))
            e["rt"], e["ts"] = np.concatenate(e["rt"]), np.concatenate(e["ts"])
    return mice


'''+s[b:]
s=s.replace('''def join(evs, ch):
    x = [e[ch] for e in evs if e[ch].size]
    x = np.concatenate(x, 1) if x else np.empty((3001, 0))
    return x - x.mean(0) if x.shape[1] else x''','''def join(d, names, ch):
    """The epochs (time x trials) of one mouse's events, end to end, each with its mean removed."""
    x = np.concatenate([d["ev"][n][ch] for n in names], 1)
    return x - x.mean(0) if x.shape[1] else x''')
open(p,"w").write(s)
E
cat > $TMPDIR/dp.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import hashlib
for t,L in(("PRBP",None),("5CCPT",None),("C2",mouse_c2_files()),("PSD",None)):
    M=load_mice(t,L);print(t,len(M),{m:{k.split("/")[-1]:v for k,v in d["repeats"].items()} for m,d in M.items() if d["repeats"]})
    # repeats across events
    for m,d in M.items():
        s={}
        for n,e in d["ev"].items():
            for i in range(e["FP01"].shape[1]):
                x=e["FP01"][:,i]
                if x.std()>0: s.setdefault(x.tobytes(),[]).append((n,i,e["ts"][i] if i<len(e["ts"]) else None))
        r=[v for v in s.values() if len(v)>1]
        if r: print("   across events",t,m,len(r),r[:4])
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(for i in $(seq -f "sub-%03g" 1 57); do grep -q "^$i " $TMPDIR/h_all.log || echo $i; done) > $TMPDIR/todo; wc -l < $TMPDIR/todo
$TMPDIR/v/bin/python -W ignore $TMPDIR/dp.py > $TMPDIR/dp.log 2>&1 &
xargs -P 4 -I{} $TMPDIR/v/bin/python -W ignore $TMPDIR/h2.py {} < $TMPDIR/todo > $TMPDIR/h_2.log 2>&1; wait; date -u; grep -v " GB " $TMPDIR/h_2.log|tail; cat $TMPDIR/dp.log
```

```
23
Wed Dec 30 10:19:05 UTC 2026
PRBP 22 {}
5CCPT 18 {'LEC3_4.1': {'LEC34.1_5to1Var_FvS_04-10-18.mat': 71}}
   across events 5CCPT LEC3_4.0 1 [[('Std Cor Choice hard', 75, np.float64(2141.9818)), ('Std Cor Choice easy', 94, np.float64(2141.9818))]]
   across events 5CCPT LEC4_2.0 1 [[('Hold Cor Choice hard', 28, np.float64(2609.663175)), ('Hold Cor Choice easy', 21, np.float64(2609.663175))]]
   across events 5CCPT LEC4_4.1 1 [[('Hold Cor Choice hard', 5, np.float64(413.1386)), ('Hold Cor Choice easy', 2, np.float64(413.1386))]]
C2 12 {'EWDF2_2.1': {'EWDF2_2.1_PLT_HC100-50_10-20-20.mat': 15, 'EWDF2_2.1_PLT_HC100-50_10-21-20.mat': 10, 'EWDF2_2.1_PLT_HC100-50_10-22-20.mat': 19, 'EWDF2_2.1_PLT_HC100-50_10-23-20.mat': 22, 'EWDF2_2.1_PLT_HC100-50_10-28-20.mat': 11}, 'EWDF2_4.0': {'EWDF2_4.0_PLT_HC100-50_10-20-20.mat': 14, 'EWDF2_4.0_PLT_HC100-50_10-23-20.mat': 15}, 'EWD2_3.0': {'EWD2_3.0_PLT_D3_110320.mat': 119, 'EWD2_3.0_PLT_D5_110620.mat': 11}}
   across events C2 EWDF2_2.1 5 [[('Correct(R)', 6, np.float64(1435.664025)), ('Incorrect(R)', 4, np.float64(1435.664025)), ('Incorrect(P)', 4, np.float64(1435.664025)), ('Correct(R) Pres', 6, np.float64(1435.664025)), ('Incorrect(R) Pres', 4, np.float64(1435.664025)), ('Incorrect(P) Pres', 4, np.float64(1435.664025))], [('Correct(R)', 44, np.float64(1292.635925)), ('Incorrect(R)', 20, np.float64(1292.635925)), ('Incorrect(P)', 20, np.float64(1292.635925)), ('Correct(R) Pres', 44, np.float64(1292.635925)), ('Incorrect(R) Pres', 20, np.float64(1292.635925)), ('Incorrect(P) Pres', 20, np.float64(1292.635925))], [('Correct(R)', 88, np.float64(1443.420975)), ('Incorrect(R)', 35, np.float64(1443.420975)), ('Incorrect(P)', 35, np.float64(1443.420975)), ('Correct(R) Pres', 88, np.float64(1443.420975)), ('Incorrect(R) Pres', 35, np.float64(1443.420975)), ('Incorrect(P) Pres', 35, np.float64(1443.420975))], [('Correct(R)', 136, np.float64(1980.84885)), ('Incorrect(R)', 49, np.float64(1980.84885)), ('Incorrect(P)', 51, np.float64(1980.8488
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/                    if a.std() > 0 and k in d\["seen"\]:/                    if max(np.ptp(v[:, i]) for v in x.values() if v.size) > 0 and k in d["seen"]:/; s/of the same mouse and event exactly (two/of the same mouse and event exactly, constant (railed) traces apart (two/' entries/cavanagh-2021/uh2.py
sed -i 's/if x.std()>0:/if np.ptp(x)>0:/' $TMPDIR/dp.py
cat > $TMPDIR/hs.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os,glob
R=[];Q=[]
for f in sorted(glob.glob(os.environ["TMPDIR"]+"/h_sub-*.pkl")):
    r,q=pickle.load(open(f,"rb"));R+=r;Q.append(q)
D=pd.DataFrame(R);Q=pd.DataFrame(Q).merge(subjects()[["sub","sex"]],on="sub");D.to_pickle(os.environ["TMPDIR"]+"/D.pkl");Q.to_pickle(os.environ["TMPDIR"]+"/Q.pkl")
pd.set_option("display.width",250)
print(len(Q),Q[["trigger_match","cpt_rmax_a","prbt_rmax_a","ticks","prbt_good","prbt_n","cpt_good","cpt_n","late_feedback"]].describe().round(3).to_string())
print("conv",Q[[c for c in Q if "conv" in c]].mean().to_dict(),"kurt",Q[["sub","cpt_kurt","prbt_kurt"]][[len(a)>0 or (isinstance(b,np.ndarray) and len(b)>0) for a,b in zip(Q.cpt_kurt,Q.prbt_kurt)]].to_string())
S=Q.set_index("sub")
# PRBT
def tab(d,conds): 
    w=d.pivot(index="sub",columns="cond",values="db")[conds];return w
print("PRBT n good>100",(S.prbt_good>100).sum(),S[S.prbt_good>100].sex.value_counts().to_dict(),S[~(S.prbt_good>100)].uid.tolist())
def pr(name,**k):
    d=D
    for a,b in k.items(): d=d[d[a]==b]
    w=tab(d,["first","last"]);w=w[(S.prbt_good[w.index]>100)&(~S.uid[w.index].isin(DROP))]
    t=paired(w["last"],w["first"]);a=anova(w.values,S.sex[w.index].values,names=["time"]);a2=anova(w.values,S.sex[w.index].values,2,names=["time"])
    print(name,{x:round(float(y),3) for x,y in t.items()},"F",a.F.round(2).tolist(),a.p.round(4).tolist(),"II",a2.F.round(2).tolist());return w
base=dict(task="prbt",e1="a",blink="veog",width="log",rows="code",lock="tick",e3="cut")
for DROP in ([],[38]):
    print("drop",DROP)
    w=pr("main",**base)
    for ch in (dict(e3="full"),dict(e3="code"),dict(rows="inside"),dict(width="lin"),dict(blink="both"),dict(blink="none"),dict(e1="b"),dict(lock="tick_seconds"),dict(lock="regular"),dict(lock="regular_seconds")): pr(str(ch),**{**base,**ch})
# deposited
x=pd.read_excel(io.BytesIO(fetch("code/UH2DATA.xlsx")),sheet_name="ForCorrelation");print(x.head(3).to_string(),x.shape)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/dp.py & $TMPDIR/v/bin/python -W ignore $TMPDIR/hs.py; wait
```

```
57        trigger_match  cpt_rmax_a  prbt_rmax_a    ticks  prbt_good   prbt_n  cpt_good    cpt_n  late_feedback
count           57.0      57.000       54.000   57.000     54.000   54.000    57.000   57.000         23.000
mean             1.0       0.787        0.783  555.754    567.259  586.370   408.228  416.246          3.478
std              0.0       0.192        0.181  226.153    183.637  189.459     4.334    2.544          3.043
min              1.0       0.103        0.308    4.000     65.000   66.000   395.000  415.000          1.000
25%              1.0       0.698        0.707  399.000    472.000  482.500   405.000  416.000          1.000
50%              1.0       0.861        0.818  704.000    678.500  704.500   410.000  416.000          3.000
75%              1.0       0.926        0.932  711.000    687.750  711.000   411.000  416.000          4.000
max              1.0       0.987        0.979  715.000    702.000  715.000   421.000  435.000         12.000
conv {'cpt_converged_a': 1.0, 'cpt_converged_b': 0.9824561403508771, 'prbt_converged_a': 1.0, 'prbt_converged_b': 0.9814814814814815} kurt         sub                                                                                                                                           cpt_kurt                                     prbt_kurt
2   sub-003                                                                                                                               [10, 12, 22, 39, 61]                                           NaN
4   sub-005                                                                                                                                                 []                                          [56]
5   sub-006                                                                                                                    [9, 10, 18, 20, 21, 47, 48, 59]                                            []
12  sub-013                                              
[... 50 more lines not kept]
```

**Agent**

The human PRBT effect reproduces well: F = 30 to 35, against 36.40 in the paper. Next come CPT, PLT, the comparison with the deposited per-subject values, and the odd C2 repeats.

**Agent calls Bash**

```bash
cat > $TMPDIR/hs2.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import os
D=pd.read_pickle(os.environ["TMPDIR"]+"/D.pkl");Q=pd.read_pickle(os.environ["TMPDIR"]+"/Q.pkl");S=Q.set_index("sub")
pd.set_option("display.width",250)
x=excel("code/UH2DATA.xlsx","ForCorrelation");n=len(x)
ids=x["ID"].astype(int).tolist();order=sorted(ids,key=lambda i:str(i))
w=D[(D.task=="prbt")&(D.e1=="a")&(D.blink=="veog")&(D.width=="log")&(D.rows=="code")&(D.lock=="tick")&(D.e3=="code")].pivot(index="sub",columns="cond",values="db");w.index=S.uid[w.index]
for nm,o in(("by ID",ids),("by file name",order)):
    a=w.reindex(o);ok=np.isfinite(a["first"].values)
    print(nm,ok.sum(),[round(stats.spearmanr(a[c].values[ok],x[k].values[ok])[0],3) for c,k in(("first","First"),("last","Last"))],"diff",round(stats.spearmanr((a["last"]-a["first"]).values[ok],(x.Last-x.First).values[ok])[0],3),"pearson",round(np.corrcoef((a["last"]-a["first"]).values[ok],(x.Last-x.First).values[ok])[0,1],3))
print(Q[["n_onset_go_easy","n_onset_go_hard","n_onset_nogo_easy","n_onset_nogo_hard","n_reward_high","n_reward_low","n_punish_high","n_punish_low"]].describe().round(1).to_string())
print("late",Q[["uid","late_feedback"]][Q.late_feedback>0].T.to_string())
C4=["go_easy","go_hard","nogo_easy","nogo_hard"]
nc=S[["n_onset_"+c for c in C4]].min(1);keep=nc.index[nc>=10];print("CPT",len(keep),S.sex[keep].value_counts().to_dict(),"out",S.uid[nc.index[nc<10]].tolist())
def cpt(label,sub,**k):
    d=D[D.task=="cpt"]
    for a,b in k.items(): d=d[d[a]==b]
    w=d.pivot(index="sub",columns="cond",values="db").loc[sub,C4];Y=w.values.reshape(-1,2,2)[:,::-1]  # nogo,go x easy,hard
    a=anova(Y,S.sex[w.index].values,names=["resp","diff"]);t=paired(w.go_hard,w.go_easy)
    print(label,a.attrs["n"],w.mean().round(2).tolist(),"F",dict(zip(a.index,a.F.round(2))),"p",a.p.round(3).tolist(),"t %.2f p %.4f d %.2f"%(t["t"],t["p"],t["d"]))
b=dict(e1="a",blink="veog",width="log",rows="code",lock="onset",e2="b",e3="all")
no=[s for s in keep if S.uid[s] not in(1,)]
print("excluding 1");cpt("onset",no,**b);cpt("onset all",keep,**b)
for ch in(dict(lock="offset"),dict(lock="marker"),dict(lock="codego"),dict(e2="a"),dict(e2="a",lock="offset"),dict(e2="a",e3="pooled"),dict(e3="pooled"),dict(e3="own"),dict(e2="a",e3="own"),dict(rows="inside"),dict(width="lin"),dict(blink="none"),dict(blink="both"),dict(e1="b")): cpt(str(ch),no,**{**b,**ch})
def plt(task,label,**k):
    d=D[D.task==task]
    for a,z in k.items(): d=d[d[a]==z]
    m=S[["n_%s_high"%task,"n_%s_low"%task]].min(1);u=m.index[m>=MIN]
    w=d.pivot(index="sub",columns="cond",values="db").loc[u,["high","low"]];t=paired(w.low,w.high);a=anova(w.values,S.sex[u].values,names=["prob"]);a2=anova(w.values,S.sex[u].values,2,names=["prob"])
    g=w.mean(1).groupby(S.sex[u]).mean()
    print(task,label,len(u),S.sex[u].value_counts().to_dict(),"diff %.2f t %.2f p %.3f d %.2f"%(t["diff"],t["t"],t["p"],t["d"]),"F",a.F.round(2).tolist(),a.p.round(3).tolist(),"II",a2.F.round(2).tolist(),"M %.2f F %.2f"%(g["M"],g["F"]))
b=dict(e1="a",blink="veog",width="log",rows="code",e2="b",e3="all")
for task in("reward","punish"):
    MIN=20;plt(task,"main",**b)
    for ch in(dict(e3="pooled"),dict(e3="own"),dict(e2="a"),dict(e2="a",e3="pooled"),dict(e2="a",e3="own"),dict(rows="inside"),dict(width="lin"),dict(blink="none"),dict(blink="both"),dict(e1="b")): plt(task,str(ch),**{**b,**ch})
    for MIN in(15,18,19,21,22,25): plt(task,"min%d"%MIN,**b)
m=S[["uid","sex","n_reward_high","n_reward_low","n_punish_high","n_punish_low"]];print(m[(m.n_reward_low>=14)|(m.n_punish_low>=14)].to_string())
E
cat > $TMPDIR/c2.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
f="code/Mouse/C2/Females/PLT/EWDF2_2.1_PLT_HC100-50_10-20-20.mat"
for n,r in raw(f):
    x=r["FP01"];ts=np.ravel(r["Timestamps"]);k={}
    for i in range(x.shape[1]): k.setdefault(x[:,i].tobytes(),[]).append(i)
    print(n,x.shape,{tuple(v[:20]):(ts[v][:4].round(1).tolist(),x[:,v[0]].min(),x[:,v[0]].max(),len(np.unique(x[:,v[0]]))) for v in k.values() if len(v)>1})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/c2.py & $TMPDIR/v/bin/python -W ignore $TMPDIR/hs2.py; wait
```

```
Correct(R) (4001, 38) {(6, 7, 8, 9, 10, 11): ([1435.7, 1435.7, 1435.7, 1435.7], np.float64(-0.6177568496567689), np.float64(2.0066379435065453), 2336)}
Incorrect(R) (4001, 20) {(4, 5, 6, 7, 8, 9): ([1435.7, 1435.7, 1435.7, 1435.7], np.float64(-0.6177568496567689), np.float64(2.0066379435065453), 2336)}
Incorrect(P) (4001, 20) {(4, 5, 6, 7, 8, 9): ([1435.7, 1435.7, 1435.7, 1435.7], np.float64(-0.6177568496567689), np.float64(2.0066379435065453), 2336)}
Correct(R) Pres (4001, 33) {}
Incorrect(R) Pres (4001, 15) {}
Incorrect(P) Pres (4001, 15) {}
by ID 53 [np.float64(0.093), np.float64(0.009)] diff -0.167 pearson -0.184
by file name 53 [np.float64(0.505), np.float64(0.681)] diff 0.559 pearson 0.597
       n_onset_go_easy  n_onset_go_hard  n_onset_nogo_easy  n_onset_nogo_hard  n_reward_high  n_reward_low  n_punish_high  n_punish_low
count             57.0             57.0               57.0               57.0           57.0          57.0           57.0          57.0
mean              83.0             74.2               17.5               16.4           64.7          16.1           30.8          25.1
std                4.0             14.7                0.7                2.0           21.9           9.1           14.7          10.6
min               68.0             22.0               15.0                9.0            0.0           0.0            0.0           0.0
25%               82.0             71.0               17.0               16.0           59.0          11.0           19.0          21.0
50%               84.0             79.0               18.0               17.0           66.0          17.0           35.0          25.0
75%               85.0             85.0               18.0               18.0           76.0          21.0           41.0          31.0
max               88.0             89.0               18.0               18.0           99.0          34.0           54.0          44.0
late                 6     11    12    16    17    20    21    26    27
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; wc -l t*.py; for f in t2 t3 t4 t5 t6; do echo "#### $f"; cat $f.py; done | cut -c1-260 | head -330
```

```
9 t1.py
   22 t2.py
   21 t2b.py
   27 t3.py
   30 t4.py
   18 t5.py
   32 t6.py
  159 total
#### t2
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
tx=np.arange(-1000,2001); W=lambda a,b:slice(a+1000,b+1001)
P=load_mice("PRBP"); R=[]
for m,d in P.items():
    r=join(d["ev"][:1],"FP08"); n=r.shape[1]; pres=d["ev"][1]["FP01"].shape[1]
    cum=np.cumsum(ratios(20)); bp=ratios(20)[np.argmin(abs(pres-cum))]
    row=dict(m=m,sex=d["sex"],rew=n,pres=pres,bp_code=bp,bp=ratios()[n-1])
    if n>=10:
      for how in("code","inside"):
        f=rows("alpha",how)
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
a=s.index("def load_mice(");b=s.index("def join(d, names, ch)")
s=s[:a]+'''def load_mice(task, listing=None, dedupe=True):
    """{mouse: dict(sex, files, has, ev={event name: dict(FP01, FP08, rt, ts, file)})}, the sessions of a
    mouse joined in file order (Methods: 'individual sessions were concatenated'). Events are matched by
    name: some 5C-CPT files lack two of the twelve. dedupe removes repeats of an epoch, found by identical
    traces (constant, railed ones apart): copies under one event are kept once, and an epoch filed under
    several events that exclude each other is dropped, since its event is not known.
    d['repeats'] = {file: (copies removed, epochs under several events removed)}."""
    from concurrent.futures import ThreadPoolExecutor
    lst = mouse_files(task) if listing is None else listing
    with ThreadPoolExecutor(8) as ex:
        raws = list(ex.map(raw, [f for f, _, _ in lst]))
    mice = {}
    for (f, m, sex), R in zip(lst, raws):
        d = mice.setdefault(m, dict(sex=sex, files=[], ev={}, repeats={}, has=[]))
        d["files"].append(f)
        d["has"].append({_event(n) for n, _ in R})
        for name, r in R:
            e = d["ev"].setdefault(_event(name), dict(FP01=[], FP08=[], rt=[], ts=[], file=[], key=[]))
            x = {c: r[c].astype(np.float64) for c in ("FP01", "FP08")}
            n = max(v.shape[1] if v.size else 0 for v in x.values())
            for c, v in x.items():
                e[c].append(v if v.size else np.empty((len(v), n))[:0])
            for c, v in (("rt", "Reaction Time"), ("ts", "Timestamps")):
                v = np.ravel(r[v]).astype(float)
                e[c].append(v if len(v) == n else np.full(n, np.nan))
            e["file"] += [f] * n
            for i in range(n):
                t = [v[:, i] for v in x.values() if v.size]
                e["key"].append(b"".join(v.tobytes() for v in t) if max(np.ptp(v) for v in t) > 0 else None)
    for d in mice.values():
        where = {}
        for name, e in d["ev"].items():
            for c in ("FP01", "FP08"):
                v = [q for q in e[c] if q.size]
                e[c] = np.concatenate(v, 1) if v else np.empty((3001, 0))
            e["rt"], e["ts"], e["file"] = np.concatenate(e["rt"]), np.concatenate(e["ts"]), np.array(e["file"])
            for k in set(e["key"]) - {None}:
                where.setdefault(k, set()).add(name)
        for name, e in d["ev"].items():
            seen, keep = set(), np.ones(len(e["key"]), bool)
            for i, k in enumerate(e.pop("key")):
                if k is not None and dedupe:
                    copy, many = k in seen, len(where[k]) > 1
                    seen.add(k)
                    if copy or many:
                        keep[i] = False
                        c = d["repeats"].setdefault(e["file"][i], [0, 0])
                        c[int(not copy)] += 1
            if not keep.all():
                for c in ("FP01", "FP08", "rt", "ts", "file"):
                    e[c] = e[c][..., keep]
    return mice


'''+s[b:]
i=s.index("def ratios(")
s=s[:i]+'''def mouse_measure(d, conds, band, roi, pre, ch="FP01", zero=1000, before=None, reject=None, need=1):
    """{(width, rows, e2, e3, cond): dB} of one mouse. conds = {cond: event names}, roi and pre = the tf-ROI
    and the baseline (ms about the event), zero = the sample of the event. before = {cond: names of the same
    trials locked to the stimulus} adds E2 a, a baseline -300 to -200 ms before the stimulus. e3 'own' or
    'pooled'. reject: drop epochs with a value beyond +-reject (mV). None when a condition has fewer than
    `need` epochs. Also returns the epoch counts."""
    def get(names):
        x = np.concatenate([d["ev"][n][ch] for n in names if n in d["ev"]], 1)
        if reject is not None:
            x = x[:, (np.abs(x) <= reject).all(0)]
        return x - x.mean(0) if x.shape[1] else x
    X = {c: get(v) for c, v in conds.items()}
    n = {c: x.shape[1] for c, x in X.items()}
    if min(n.values()) < need:
        return None, n
    W = lambda a, b: slice(zero + a, zero + b + 1)
    idx, out = allrows(band), {}
    for width in ("log", "lin"):
        P = {c: power(x, 1000, idx, width) for c, x in X.items()}
        B = {"b": {c: p[:, W(*pre)].mean(1) for c, p in P.items()}}
        if before:
            Y = {c: get(v) for c, v in before.items()}
            B["a"] = {c: power(y, 1000, idx, width)[:, W(-300, -200)].mean(1) for c, y in Y.items() if y.shape[1]}
        for r in ("code", "inside"):
            k = np.isin(idx, rows(band, r))
            for e2, b in B.items():
                for c, p in P.items():
                    m = p[:, W(*roi)].mean(2)[k]
                    if c in b:
                        out[width, r, e2, "own", c] = db(m, b[c].mean(1)[k])
                    out[width, r, e2, "pooled", c] = db(m, np.concatenate(list(b.values()), 1).mean(1)[k])
    return out, n


'''+s[i:]
open(p,"w").write(s)
E
cat > $TMPDIR/m1.py <<'E'
import sys,itertools;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
what=sys.argv[1]
A3=lambda k:["%d %s"%(p,k) for p in(90,80,70)]
def show(T,S,lab,names=("high","low")):
    for key,w in T.groupby(level=[0,1,2,3]):
        w=w.droplevel([0,1,2,3]).unstack()[list(names)];sx=S[w.index].values
        t=paired(w[names[1]],w[names[0]]);a=anova(w.values,sx,names=["prob"]);a2=anova(w.values,sx,2,names=["prob"])
        g=w.mean(1).groupby(sx).mean()
        print(lab,key,len(w),pd.Series(sx).value_counts().to_dict(),"diff %.3f [%.2f %.2f] t %.2f p %.3f"%(t["diff"],t["lo"],t["hi"],t["t"],t["p"]),"F",a.F.round(2).tolist(),a.p.round(3).tolist(),"II",a2.F.round(2).tolist(),g.round(2).to_dict())
        D=w[names[1]]-w[names[0]];yield key,D
for dd in(True,False):
    print("======== dedupe",dd)
    if what=="psd":
        P=load_mice("PSD",dedupe=dd);print({m:d["repeats"] for m,d in P.items() if d["repeats"]})
        S=pd.Series({m:d["sex"] for m,d in P.items()})
        acc={};accE={}
        for m,d in P.items():
            n={k:d["ev"][k]["FP01"].shape[1] for k in d["ev"]}
            b=[(n["%d Rewarded Correct"%p]+n["%d Punished Correct"%p],sum(n["%d %s"%(p,q)] for q in("Rewarded Correct","Punished Correct","Rewarded Incorrect","Punished Incorrect"))) for p in(90,80,70)]
            acc[m]=np.mean([x/y if y else np.nan for x,y in b]);accE[m]=sum(x for x,_ in b)/sum(y for _,y in b)
        acc,accE=pd.Series(acc),pd.Series(accE)
        one=pd.Series({m:len(d["files"]) for m,d in P.items()})
        for l,k in(("all",acc.index),("multi",one.index[one>1])):
            for q,v in(("block",acc),("pooled",accE)):
                x=v[k].dropna();t=stats.ttest_1samp(x,.5);u=stats.ttest_ind(x[S[x.index]=="M"],x[S[x.index]=="F"]);print(l,q,len(x),"mean %.3f t %.2f p %.4f sex t %.2f p %.2f"%(x.mean(),t[0],t[1],u[0],u[1]))
        for lab,c,band,roi in(("reward",dict(high=A3("Rewarded Correct"),low=A3("Rewarded Incorrect")),"mdelta",(250,550)),("punish",dict(high=A3("Punished Incorrect"),low=A3("Punished Correct")),"mptheta",(500,800))):
            T={};N={}
            for m,d in P.items():
                o,N[m]=mouse_measure(d,c,band,roi,(-300,-200),before={k:["Pres "+q for q in v] for k,v in c.items()},need=30)
                if o: T.update({k[:4]+(m,k[4]):v for k,v in o.items()})
            for key,D in show(pd.Series(T),S,lab):
                print("      rho",[ "%.2f p %.3f"%stats.spearmanr(D,v[D.index]) for v in(acc,accE)])
            k=D.index
            x=accE[k];y=acc[k];print("   cohort",len(k),[ (round(v.mean(),3),)+tuple(np.round(stats.ttest_1samp(v,.5),4)) for v in(y,x)],"sex",[np.round(stats.ttest_ind(v[S[k]=="M"],v[S[k]=="F"]),3).tolist() for v in(y,x)])
    if what=="c2":
        P=load_mice("C2",mouse_c2_files(),dedupe=dd);print({m:{f.split("/")[-1]:v for f,v in d["repeats"].items()} for m,d in P.items() if d["repeats"]})
        S=pd.Series({m:d["sex"] for m,d in P.items()})
        a=pd.DataFrame({m:{k:d["ev"][k]["FP01"].shape[1] for k in("Correct(R)","Incorrect(R)","Incorrect(P)")} for m,d in P.items()}).T;print(a.T.to_string())
        for l,v in(("true",a.iloc[:,0]/a.sum(1)),("rewarded only",a.iloc[:,0]/a.iloc[:,:2].sum(1))): print(l,round(v.mean(),4),v.round(2).tolist(),stats.ttest_1samp(v,.5))
        for rej in(1,None):
            T={}
            for m,d in P.items():
                o,n=mouse_measure(d,dict(high=["Correct(R)"],low=["Incorrect(R)"]),"mdelta",(250,550),(-300,-200),zero=2000,before=dict(high=["Correct(R) Pres"],low=["Incorrect(R) Pres"]),reject=rej)
                T.update({k[:4]+(m,k[4]):v for k,v in o.items()})
            list(show(pd.Series(T),S,"c2 rej %s"%rej))
    if what=="prbt":
        P=load_mice("PRBP",dedupe=dd);W=lambda a,b:slice(a+1000,b+1001);T={};S=pd.Series({m:d["sex"] for m,d in P.items()})
        N=pd.Series({m:d["ev"]["Reward"]["FP08"].shape[1] for m,d in P.items()})
        for m,d in P.items():
            r=join(d,["Reward"],"FP08");n=r.shape[1]
            if n<10: print("few",m,n);continue
            for wd in("log","lin"):
                idx=allrows("alpha");p=power(r,1000,idx,wd)
                for e3,b in(("cut",p[:,W(-500,1000)].mean((1,2))),("full",p.mean((1,2))),("code",p[:,W(-300,-200)].mean((1,2)))):
                    for ro in("code","inside"):
                        k=np.isin(idx,rows("alpha",ro))
                        for c,q in(("first",slice(0,5)),("last",slice(n-5,n))): T[wd,ro,"",e3,m,c]=db(p[:,W(0,200)][:,:,q].mean(2)[k],b[k])
        for key,D in show(pd.Series(T),S,"prbt",("first","last")): print("     rho",stats.spearmanr(D,N[D.index]))
        break
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; for w in psd c2 prbt; do $TMPDIR/v/bin/python -W ignore $TMPDIR/m1.py $w > $TMPDIR/m1_$w.log 2>&1 & done; wait; cut -c1-420 $TMPDIR/m1_*.log
```

```
<persisted-output>
Output too large (33.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b4y3phouc.txt

Preview (first 2KB):
======== dedupe True
{'EWDF2_2.1': {'EWDF2_2.1_PLT_HC100-50_10-20-20.mat': [15, 6], 'EWDF2_2.1_PLT_HC100-50_10-21-20.mat': [10, 6], 'EWDF2_2.1_PLT_HC100-50_10-22-20.mat': [19, 6], 'EWDF2_2.1_PLT_HC100-50_10-23-20.mat': [22, 6], 'EWDF2_2.1_PLT_HC100-50_10-28-20.mat': [11, 6]}, 'EWDF2_4.0': {'EWDF2_4.0_PLT_HC100-50_10-20-20.mat': [14, 5], 'EWDF2_4.0_PLT_HC100-50_10-23-20.mat': [15, 6]}, 'EWDF2_4.1': {'EWDF2_4.1_PLT_FM100-50_11-17-20.mat': 
              EWDF2_1.0  EWDF2_1.1  EWDF2_2.0  EWDF2_2.1  EWDF2_4.0  EWDF2_4.1  EWD2_1.1  EWD2_2.0  EWD2_3.0  EWD2_3.1  EWD2_4.0  EWD2_4.1
Correct(R)          214        204        194        174        235        163       225       214       198       188       162       156
Incorrect(R)         43         51         52         63         33         54        33        36        50        46        54        45
Incorrect(P)         43         45         54         63         32         55        38        34        52        53        54        49
true 0.6713 [0.71, 0.68, 0.65, 0.58, 0.78, 0.6, 0.76, 0.75, 0.66, 0.66, 0.6, 0.62] TtestResult(statistic=np.float64(8.722989198000072), pvalue=np.float64(2.8431860252915866e-06), df=np.int64(11))
rewarded only 0.8033 [0.83, 0.8, 0.79, 0.73, 0.88, 0.75, 0.87, 0.86, 0.8, 0.8, 0.75, 0.78] TtestResult(statistic=np.float64(21.98881677196986), pvalue=np.float64(1.9285043478881276e-10), df=np.int64(11))
c2 rej 1 ('lin', 'code', 'a', 'own') 12 {'M': 6, 'F': 6} diff 1.056 [-0.49 2.60] t 1.51 p 0.160 F [2.21, 4.68, 0.7] [0.168, 0.056, 0.423] II [2.21, 4.68, 0.7] {'F': -1.8, 'M': -8.86}
c2 rej 1 ('lin', 'code', 'a', 'pooled') 12 {'M': 6, 'F': 6} diff 0.347 [-0.80 1.49] t 0.67 p 0.518 F [0.42, 5.03, 0.35] [0.532, 0.049, 0.565] II [0.42, 5.03, 0.35] {'F': -1.97, 'M': -9.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; grep -v "'lin'" m1_c2.log | grep "c2 rej\|=====\|true\|rewarded"| cut -c1-330; echo; grep -v "'inside'" m1_prbt.log | grep -A1 "prbt ("|cut -c1-330; grep few m1_prbt.log; grep -c "p 0.0[0-4]" m1_prbt.log; grep "prbt (" m1_prbt.log | cut -c1-140
```

```
Wed Dec 30 10:22:00 UTC 2026
======== dedupe True
true 0.6713 [0.71, 0.68, 0.65, 0.58, 0.78, 0.6, 0.76, 0.75, 0.66, 0.66, 0.6, 0.62] TtestResult(statistic=np.float64(8.722989198000072), pvalue=np.float64(2.8431860252915866e-06), df=np.int64(11))
rewarded only 0.8033 [0.83, 0.8, 0.79, 0.73, 0.88, 0.75, 0.87, 0.86, 0.8, 0.8, 0.75, 0.78] TtestResult(statistic=np.float64(21.98881677196986), pvalue=np.float64(1.9285043478881276e-10), df=np.int64(11))
c2 rej 1 ('log', 'code', 'a', 'own') 12 {'M': 6, 'F': 6} diff 1.068 [-0.49 2.63] t 1.51 p 0.160 F [2.21, 4.7, 0.71] [0.168, 0.055, 0.418] II [2.21, 4.7, 0.71] {'F': -1.86, 'M': -8.96}
c2 rej 1 ('log', 'code', 'a', 'pooled') 12 {'M': 6, 'F': 6} diff 0.371 [-0.79 1.53] t 0.70 p 0.496 F [0.47, 5.05, 0.4] [0.509, 0.048, 0.541] II [0.47, 5.05, 0.4] {'F': -2.03, 'M': -9.26}
c2 rej 1 ('log', 'code', 'b', 'own') 12 {'M': 6, 'F': 6} diff 0.634 [-0.98 2.25] t 0.86 p 0.406 F [0.69, 1.14, 0.21] [0.425, 0.311, 0.653] II [0.69, 1.14, 0.21] {'F': 0.97, 'M': -1.29}
c2 rej 1 ('log', 'code', 'b', 'pooled') 12 {'M': 6, 'F': 6} diff 0.371 [-0.79 1.53] t 0.70 p 0.496 F [0.47, 1.04, 0.4] [0.509, 0.333, 0.541] II [0.47, 1.04, 0.4] {'F': 0.86, 'M': -1.45}
c2 rej 1 ('log', 'inside', 'a', 'own') 12 {'M': 6, 'F': 6} diff 1.068 [-0.49 2.63] t 1.51 p 0.160 F [2.21, 4.7, 0.71] [0.168, 0.055, 0.418] II [2.21, 4.7, 0.71] {'F': -1.86, 'M': -8.96}
c2 rej 1 ('log', 'inside', 'a', 'pooled') 12 {'M': 6, 'F': 6} diff 0.371 [-0.79 1.53] t 0.70 p 0.496 F [0.47, 5.05, 0.4] [0.509, 0.048, 0.541] II [0.47, 5.05, 0.4] {'F': -2.03, 'M': -9.26}
c2 rej 1 ('log', 'inside', 'b', 'own') 12 {'M': 6, 'F': 6} diff 0.634 [-0.98 2.25] t 0.86 p 0.406 F [0.69, 1.14, 0.21] [0.425, 0.311, 0.653] II [0.69, 1.14, 0.21] {'F': 0.97, 'M': -1.29}
c2 rej 1 ('log', 'inside', 'b', 'pooled') 12 {'M': 6, 'F': 6} diff 0.371 [-0.79 1.53] t 0.70 p 0.496 F [0.47, 1.04, 0.4] [0.509, 0.333, 0.541] II [0.47, 1.04, 0.4] {'F': 0.86, 'M': -1.45}
c2 rej None ('log', 'code', 'a', 'own') 12 {'M': 6, 'F': 6
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cut -c1-330 m1_psd.log
```

```
======== dedupe True
{'LEC4_3.0': {np.str_('code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D5_05252018.mat'): [6, 51]}}
all block 20 mean 0.505 t 0.80 p 0.4312 sex t -1.59 p 0.13
all pooled 21 mean 0.499 t -0.08 p 0.9363 sex t -1.75 p 0.10
multi block 14 mean 0.513 t 3.00 p 0.0102 sex t -0.79 p 0.44
multi pooled 14 mean 0.513 t 2.97 p 0.0109 sex t -0.79 p 0.44
reward ('lin', 'code', 'a', 'own') 13 {'F': 8, 'M': 5} diff 0.206 [-0.64 1.05] t 0.53 p 0.606 F [0.18, 0.3, 0.09] [0.676, 0.592, 0.776] II [0.26, 0.3, 0.09] {'F': -1.32, 'M': -2.78}
      rho ['-0.14 p 0.642', '-0.09 p 0.762']
reward ('lin', 'code', 'a', 'pooled') 13 {'F': 8, 'M': 5} diff -0.040 [-0.59 0.51] t -0.16 p 0.877 F [0.02, 0.3, 0.0] [0.878, 0.595, 0.967] II [0.02, 0.3, 0.0] {'F': -1.43, 'M': -2.84}
      rho ['-0.19 p 0.541', '-0.14 p 0.642']
reward ('lin', 'code', 'b', 'own') 13 {'F': 8, 'M': 5} diff 0.517 [0.06 0.97] t 2.47 p 0.030 F [6.17, 0.43, 0.4] [0.03, 0.526, 0.542] II [5.78, 0.43, 0.4] {'F': 0.66, 'M': 0.06}
      rho ['0.15 p 0.616', '0.18 p 0.566']
reward ('lin', 'code', 'b', 'pooled') 13 {'F': 8, 'M': 5} diff -0.040 [-0.59 0.51] t -0.16 p 0.877 F [0.02, 0.71, 0.0] [0.878, 0.418, 0.967] II [0.02, 0.71, 0.0] {'F': 0.49, 'M': -0.19}
      rho ['-0.19 p 0.541', '-0.14 p 0.642']
reward ('lin', 'inside', 'a', 'own') 13 {'F': 8, 'M': 5} diff 0.206 [-0.64 1.05] t 0.53 p 0.606 F [0.18, 0.3, 0.09] [0.676, 0.592, 0.776] II [0.26, 0.3, 0.09] {'F': -1.32, 'M': -2.78}
      rho ['-0.14 p 0.642', '-0.09 p 0.762']
reward ('lin', 'inside', 'a', 'pooled') 13 {'F': 8, 'M': 5} diff -0.040 [-0.59 0.51] t -0.16 p 0.877 F [0.02, 0.3, 0.0] [0.878, 0.595, 0.967] II [0.02, 0.3, 0.0] {'F': -1.43, 'M': -2.84}
      rho ['-0.19 p 0.541', '-0.14 p 0.642']
reward ('lin', 'inside', 'b', 'own') 13 {'F': 8, 'M': 5} diff 0.517 [0.06 0.97] t 2.47 p 0.030 F [6.17, 0.43, 0.4] [0.03, 0.526, 0.542] II [5.78, 0.43, 0.4] {'F': 0.66, 'M': 0.06}
      rho ['0.15 p 0.616', '0.18 p 0.566']
[... 125 more lines not kept]
```

**Agent**

The mouse results are stable. Remaining checks: the human PRBT and PLT behaviour with the correlations, mouse 5C-CPT behaviour by event name, and whether mouse "Present" events are whole trials.

**Agent calls Bash**

```bash
cat > $TMPDIR/b1.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));P=subjects().set_index("sub")
D=pd.read_pickle(os.environ["TMPDIR"]+"/D.pkl");Q=pd.read_pickle(os.environ["TMPDIR"]+"/Q.pkl").set_index("sub")
sh=excel("code/UH2DATA.xlsx","Sheet1");sh=sh[pd.to_numeric(sh["ID"],errors="coerce").notna()].set_index("ID");print(list(sh.columns)[:14])
R=[]
for s,e in ev.items():
    c=e.c.values;o=e.onset.values;t=o[c==116];q=e[(e.c>=116)&(e.c<=122)]
    r=dict(sub=s,uid=P.uid[s],sex=P.sex[s],n116=(c==116).sum(),n117=(c==117).sum(),n118=(c==118).sum(),n119=(c==119).sum(),n121=(c==121).sum(),n122=(c==122).sum(),span=q.onset.max()-q.onset.min(),bp_sheet=pd.to_numeric(sh["Brekpoint"],errors="coerce").get(P.uid[s],np.nan))
    on=q.onset[q.c==121].values;off=q.onset[q.c==122].values
    r["screens"]=sum((off[off>x].min()-x) for x in on if (off>x).any());R.append(r)
R=pd.DataFrame(R).set_index("sub");R["lev"]=R.n121-1;print(R.to_string())
b=R.lev;print("bp all",b.mean(),b.median(),"sheet",R.bp_sheet.mean(),R.bp_sheet.count());ok=Q.prbt_good>100;ok52=ok&(Q.uid!=38);ok52=ok52.reindex(R.index).fillna(False).astype(bool);ok=ok.reindex(R.index).fillna(False).astype(bool)
T=lambda x,y,**k:tuple(np.round(stats.ttest_ind(x,y,**k),3))
for l,m in(("n>20 ticks",R.n116>20),("all",R.n116>=0),("53",ok),("52",ok52)):
    print(l,m.sum(),"bp",round(b[m].mean(),3),"sheet",round(R.bp_sheet[m].mean(),3),{k:(T(R[k][m&(R.sex=="M")],R[k][m&(R.sex=="F")]),T(R[k][m&(R.sex=="M")],R[k][m&(R.sex=="F")],equal_var=False)) for k in("lev","n116","n117","span")})
w=D[(D.task=="prbt")&(D.e1=="a")&(D.blink=="veog")&(D.width=="log")&(D.rows=="code")&(D.lock=="tick")&(D.e3=="cut")].pivot(index="sub",columns="cond",values="db");d=(w["last"]-w["first"]).reindex(R.index)
for l,m in(("53",ok),("52",ok52)):
    print(l,"diff~bp",stats.spearmanr(d[m],b[m]),"sec~bp",stats.spearmanr(R.n116[m],b[m]),stats.spearmanr(R.span[m],b[m]),stats.spearmanr((R.span-R.screens)[m],b[m]))
    for sec in(R.n116,R.span):
        y=d[m].values;n=len(y);X1=np.c_[np.ones(n),sec[m]];X2=np.c_[X1,b[m]];rss=lambda X:((y-X@np.linalg.lstsq(X,y,rcond=None)[0])**2).sum();r0,r1,r2=((y-y.mean())**2).sum(),rss(X1),rss(X2)
        F1=(r0-r1)/(r1/(n-2));Fc=(r1-r2)/(r2/(n-3));Fm=(r0-r2)/2/(r2/(n-3));print("  step1 F %.2f p %.3f  change F %.2f p %.3f  model F %.2f p %.3f R2ch %.3f"%(F1,stats.f.sf(F1,1,n-2),Fc,stats.f.sf(Fc,1,n-3),Fm,stats.f.sf(Fm,2,n-3),(r1-r2)/r0))
# PLT accuracy
A=[]
for s in ev:
    p=plt_choices(int(P.uid[s]))
    if p is None: continue
    q=p[p.prob!=.5];v=q[q.choice>=0]
    A.append(dict(sub=s,sex=P.sex[s],allt=(q.choice==1).mean(),resp=(v.choice==1).mean(),**{"b%d"%(100*k):(g.choice==1).sum()/len(g) for k,g in q.groupby("prob")},b50=(p[p.prob==.5].choice==1).mean()))
A=pd.DataFrame(A).set_index("sub");print(len(A),A.sex.value_counts().to_dict(),A.drop(columns="sex").mean().round(3).to_dict())
for l,k in(("54",A.index),("no29",[s for s in A.index if P.uid[s]!=29])):
  for c in("allt","resp"):
    x=A.loc[k,c];sx=A.sex[k];t=stats.ttest_1samp(x,.5);a=_=stats.ttest_ind(x[sx=="M"],x[sx=="F"]);z=x-.5;F=((z[sx=="M"].mean()+z[sx=="F"].mean())/2)
    n1,n2=(sx=="M").sum(),(sx=="F").sum();from uh2 import _contrast
    print(l,c,len(x),"mean %.3f t %.2f p %.2g"%(x.mean(),t[0],t[1]),"sex F %.2f p %.2f"%(a[0]**2,a[1]),"F chance III %.2f II %.2f"%(_contrast(z.values,sx.values)[0],_contrast(z.values,sx.values,2)[0]))
  print(anova(A.loc[k,["b60","b80"]].values,A.sex[k].values,names=["prob"]).round(3).to_string())
E
cat > $TMPDIR/b2.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
M=load_mice("5CCPT");print({m:{f.split("/")[-1]:v for f,v in d["repeats"].items()} for m,d in M.items() if d["repeats"]})
B=[];
for m,d in M.items():
    r=dict(m=m,sex=d["sex"],files=len(d["files"]),complete=all(len(h)==12 for h in d["has"]))
    for h in("easy","hard"):
        for k,q in(("hit","Std Cor Pres"),("miss","Std Incor Pres"),("cr","Hold Cor Pres"),("fa","Hold Incor Pres")):
            e=d["ev"].get(q+" "+h);r[k+"_"+h]=e["FP01"].shape[1] if e else np.nan
        e=d["ev"]["Std Cor Pres "+h];r["rt_"+h]=e["rt"].mean() if len(e["rt"]) else np.nan;r["med_"+h]=np.median(e["rt"]) if len(e["rt"]) else np.nan
        r["chn_"+h]=d["ev"]["Std Cor Choice "+h]["FP01"].shape[1];r["crn_"+h]=d["ev"]["Hold Cor Choice "+h]["FP01"].shape[1]
    B.append(r)
B=pd.DataFrame(B);print(B.round(2).to_string())
g=lambda k:B[[k+"_easy",k+"_hard"]].values.astype(float)
def go(l,ok):
    s=B.sex.values[ok];h,mi,cr,fa=(g(k)[ok] for k in("hit","miss","cr","fa"))
    for how in("loglinear","edge","code"):
        zh,zf=zrates(h,h+mi,fa,fa+cr,how);V=dict(d=zh-zf,c=-(zh+zf)/2,lnb=(zf**2-zh**2)/2)
        if how=="loglinear":V.update(hit=h/(h+mi),fa=fa/(fa+cr),rt=g("rt")[ok],med=g("med")[ok])
        for k,v in V.items():
            for t in(3,2): a=anova(v,s,t,names=["diff"]);print(l,how,k,"t%d"%t,a.attrs["n"],np.nanmean(v,0).round(3),a.F.round(2).tolist(),a.p.round(3).tolist())
go("all",np.ones(len(B),bool));
go("nonsparse",(B[["hit_easy","hit_hard"]].min(1)>=10).values&(B.miss_easy+B.hit_easy>0).values)
P=load_mice("PRBP");x=[]
for m,d in P.items():
    a=np.sort(d["ev"]["Present"]["ts"]);b=np.sort(d["ev"]["Reward"]["ts"]);k=ratios()
    n=min(len(a),len(b));x+=[(m,k[i],b[i]-a[i]) for i in range(n)]
    if m in("LEC_1.0","LEC3_3.0"):print(m,len(a),len(b),(b[:n]-a[:n]).round(0).tolist())
x=pd.DataFrame(x,columns=["m","ratio","s"]);print(x.groupby("ratio").s.describe().round(1).to_string())
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/b1.py & $TMPDIR/v/bin/python -W ignore $TMPDIR/b2.py > $TMPDIR/b2.log 2>&1; wait; cat $TMPDIR/b2.log
```

```
['SUbj', 'Handedness', 'Gender', 'Age', 'Brekpoint', 'SessTime', 'PcofNextTrial', 'PattAve', 'AccEasy', 'AccHard', 'PcHardChoice', 'PC10Hard', 'PC20Hard', 'PC30Hard']
         uid sex  n116  n117  n118  n119  n121  n122        span  bp_sheet    screens  lev
sub                                                                                       
sub-001    1   F     4   229     0     0     0     0  704.546875       NaN   0.000000   -1
sub-002    2   M     5   345     7     7     0     0  720.431641       7.0   0.000000   -1
sub-003    3   M     5   572     9     9     0     0  721.492188       9.0   0.000000   -1
sub-004    4   F   399   229     2     2     8     8  411.244141       7.0  15.996094    7
sub-005    5   F   707   498     4     4    10    10  724.000000       9.0  19.994141    9
sub-006    6   F   493   176    17    17     7     7  506.003906       6.0  13.998047    6
sub-007    7   M   710   314     3     3     8     8  723.984375       7.0  15.992188    7
sub-008    8   F   708   342    25    25     8     8  723.998047       7.0  15.996094    7
sub-009    9   F   476   185     0     0     7     7  484.839844       6.0  13.996094    6
sub-010   10   F   568   141    17    17     7     7  577.658203       6.0  13.998047    6
sub-011   11   F   603   293    15    15     8     8  614.435547       7.0  15.996094    7
sub-012   12   M   706   403     8     8     9     9  723.998047       8.0  17.998047    8
sub-013   13   F   711   481     6     6    10    10  723.996094       9.0  19.992188    9
sub-014   14   M   289   133     4     4     6     6  298.207031       5.0  11.996094    5
sub-015   15   F   715   265     2     2     8     8  723.998047       7.0  15.994141    7
sub-016   16   M   703   597    14    14    10    10  724.000000       9.0  20.000000    9
sub-017   17   F   711   262     1     1     8     8  723.998047       7.0  15.996094    7
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/lv.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));L={}
for s,e in ev.items():
    q=e[e.c.isin([117,118,119,121,122,116])];on=q.onset[q.c==121].values
    if len(on)<2: continue
    n=[int(((q.c==117)&(q.onset>a)&(q.onset<=b)).sum()) for a,b in zip(np.r_[-1,on],np.r_[on,1e9])]
    for i,x in enumerate(n[:-1]): L.setdefault(i,[]).append(x)
    L.setdefault("rest",[]).append(n[-1])
for k,v in L.items(): print(k,len(v),np.percentile(v,[0,25,50,75,100]) if v else None)
e=ev["sub-010"];q=e[(e.c>=116)];i=q.index[q.c==121][0];print(q.loc[q.index[q.c==116][0]:i+40,["onset","c"]].head(45).T.to_string())
E
$TMPDIR/v/bin/python $TMPDIR/lv.py
$TMPDIR/v/bin/python - <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
for sh,d in pd.read_excel(io.BytesIO(fetch("code/Trigger Translator.xlsx")),sheet_name=None,header=None).items(): print(sh);print(d.dropna(how="all").dropna(axis=1,how="all").to_string()[:6000])
E
ls paper; grep -n -i "level\|breakpoint" paper/*.txt | cut -c1-500 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '39p;41p;45p;49,59p;65,97p' paper/10.1038-s41398-021-01562-w.txt | cut -c1-3500; grep -n -i "rho\|spearman\|outlier\|exclu\|technical" paper/10.1038-s41398-021-01562-w.txt | cut -c1-260 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 5000 entries/fouke-2025/README.md; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/notebook.ipynb"));print(n["metadata"],n["nbformat"],n["nbformat_minor"],len(n["cells"]))
for c in n["cells"][:9]+n["cells"][-3:]: print("-----",c["cell_type"],c.get("metadata"),c.get("id"));print("".join(c["source"])[:2500])
E
head -c 7500 attempts/fouke-2025-01.yaml; grep -n "kind:\|about:\|severity\|output:" attempts/fouke-2025-01.yaml | tail -40
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat docs/openneuro.md 2>/dev/null | head -120; ls docs; cat papers/datasets/cavanagh-2021.yaml; grep -n "deviations" -A12 attempts/fouke-2025-01.yaml | sed -n 1,40p; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; python3 tools/entry.py --help | head -40
```

```
Wed Dec 30 10:23:43 UTC 2026
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; curl -sS -m 30 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds003638\"){snapshots{tag created} latestSnapshot{tag description{Name DatasetDOI License}}}}"}'; echo; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"));print(n["metadata"],n["nbformat"],n["nbformat_minor"],len(n["cells"]))
for c in n["cells"][:7]+n["cells"][-3:]: print("-----",c["cell_type"],c.get("metadata"),c.get("id"));print("".join(c["source"])[:2200])
E
ls schemas* tools; python3 - <<'E'
import glob,json
for f in glob.glob("schema*/*attempt*")+glob.glob("schema*/*entry*"): print(f,open(f).read()[:9000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bcbp49tcl.txt; sed -n '36,120p' $F; grep -n '"snapshots"' $F | cut -c1-600; awk '/^\{.kernelspec|^\{.*nbformat|^-----/{p=1} p' $F | cut -c1-1500 | head -330
```

````
description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
  `nibabel` NIfTI headers). The git object addresses answer no range
  requests. Do not download whole files or datasets to disk; imaging files
  (NIfTI) and recordings run to hundreds of megabytes each. `s3fs` with
  `anon=True` and `version_aware=True` reads the same object versions, and
  `datalad` or git-annex clones the GitHub mirror at the snapshot's tag, but
  neither is needed.
[... 396 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/sx.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import pickle,os
P=subjects();s1=excel("code/UH2DATA.xlsx","Sheet1");s1["ID"]=pd.to_numeric(s1["ID"],errors="coerce");s1=s1[s1.ID.notna()].set_index("ID")
a=pd.read_excel(io.BytesIO(fetch("code/UH2 Age and sex.xlsx")),header=None);print(a.head(4).to_string(),a.shape)
fc=excel("code/UH2DATA.xlsx","ForCorrelation").set_index("ID")
g={1:"M",2:"F"}
T=P.set_index("uid");T["s1"]=[g.get(s1.Gender.get(i)) for i in T.index];T["age1"]=[s1.Age.get(i) for i in T.index];T["fc"]=[g.get(fc["sex"].get(i)) for i in T.index]
a.columns=range(a.shape[1]);T["as"]=[ (a[a[0].astype(str).str.extract(r"(\d+)$")[0].astype(float)==i].iloc[:,1:].values.tolist()[:1]) for i in T.index]
print(T[(T.sex!=T.s1)|((T.age!=T.age1)&T.age1.notna())|((T.fc!=T.sex)&T.fc.notna())].to_string());print(T["as"].head(3).tolist())
print(pd.ExcelFile(io.BytesIO(fetch("code/UH2DATA.xlsx"))).sheet_names)
c=excel("code/UH2DATA.xlsx","5CCPT Compare");print(c.head(5).to_string(),c.shape)
# code's RT indexing
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));R=[]
for sub,u,sx in zip(P["sub"],P.uid,P.sex):
    if u in(1,): continue
    C=cpt_trials(ev[sub]);r=dict(u=u,sex=sx)
    for h in(0,1):
        t=C[C.hard==h];go=t.go.values;hit=(t.out[t.go]=="hit").values
        lat=np.where(t.out=="cr",t.end,t.rt).astype(float)*1000
        r["ok%d"%h]=t.rt[t.go][hit].mean()*1000;r["bug%d"%h]=np.nanmean(lat[:len(hit)][hit]);r["fa%d"%h]=(t.out[~t.go]=="fa").mean();r["cr%d"%h]=1-(t.out[~t.go]=="cr").sum()/18
        r["hr%d"%h]=(t.out[t.go]=="hit").sum()/90
    R.append(r)
R=pd.DataFrame(R)
for ex in([],[29]):
    X=R[~R.u.isin(ex)]
    for k in("ok","bug","fa","cr","hr"): a_=anova(X[[k+"0",k+"1"]].values,X.sex.values,names=["d"]);print(ex,k,len(X),X[[k+"0",k+"1"]].mean().round(3).tolist(),a_.F.round(2).tolist(),a_.p.round(3).tolist())
R.to_pickle(os.environ["TMPDIR"]+"/R.pkl")
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/sx.py; $TMPDIR/v/bin/python -W ignore $TMPDIR/sc.py "Step3b" | sed -n '12,60p'
```

```
0    1    2
0  Subid  Sex  Age
1      1    F   32
2      2    M   31
3      3    M   21 (61, 3)
         sub sex  age   s1  age1   fc         as
uid                                             
1    sub-001   F   32  NaN   NaN  NaN  [[F, 32]]
4    sub-004   F   24    F  24.0    M  [[F, 24]]
5    sub-005   F   22    F  22.0    M  [[F, 22]]
6    sub-006   F   19    F  19.0    M  [[F, 19]]
7    sub-007   M   25    M  25.0    F  [[M, 25]]
8    sub-008   F   22    F  22.0    M  [[F, 22]]
9    sub-009   F   29    F  29.0    M  [[F, 29]]
10   sub-010   F   23    F  23.0    M  [[F, 23]]
11   sub-011   F   19    F  19.0    M  [[F, 19]]
12   sub-012   M   25    M  25.0    F  [[M, 25]]
13   sub-013   F   21    F  21.0    M  [[F, 21]]
14   sub-014   M   29    M  29.0    F  [[M, 29]]
15   sub-015   F   25    F  25.0    M  [[F, 25]]
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cc.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import os
c=excel("code/UH2DATA.xlsx","5CCPT Compare");P=subjects().set_index("uid");R=pd.read_pickle(os.environ["TMPDIR"]+"/R.pkl").set_index("u")
c["u"]=c.ID.astype(str).str.extract(r"(\d+)")[0].astype(float);c["u2"]=pd.to_numeric(c["ID.1"],errors="coerce")
print(len(c),"missing first",sorted(set(P.index)-set(c.u)),"missing second",sorted(set(P.index)-set(c.u2[c.HR_E.notna()])),"extra",sorted(set(c.u)-set(P.index)),"mismatch rows",c[(c.u!=c.u2)][["ID","ID.1"]].head(8).values.tolist())
A=c[["u","HRSt","HRMa","FARSt","FARMa","DprSt","DprMa"]].dropna(subset=["u"]).set_index("u");B=c[["u2","HR_E","HR_H","FA_E","FA_H","Dp_E","Dp_H"]].dropna().set_index("u2")
for l,T in(("own xls",A),("eeg",B)):
    T=T[T.index.isin(P.index)].dropna();sx=P.sex[T.index].values
    for i in(0,2,4): a=anova(T.iloc[:,i:i+2].values,sx,names=["d"]);print(l,T.columns[i],len(T),pd.Series(sx).value_counts().to_dict(),T.iloc[:,i:i+2].mean().round(3).tolist(),a.F.round(2).tolist(),a.p.round(3).tolist())
j=R.join(A,how="inner").join(B,how="inner");print(len(j),"mine vs own",(j.fa0-j.FARSt).abs().max(),(j.fa1-j.FARMa).abs().max(),"mine vs eeg",(j.fa0-j.FA_E).abs().max(),(j.fa1-j.FA_H).abs().max(),"n higher in eeg",((j.FA_E>j.fa0+.01)|(j.FA_H>j.fa1+.01)).sum())
b=B.join(P.sex,how="inner")
Q=pd.read_pickle(os.environ["TMPDIR"]+"/Q.pkl").set_index("uid");j=j.join(Q[["n_marker_nogo_easy","n_marker_nogo_hard"]]);print("FA_E vs 1-kept CR/18",np.corrcoef(j.FA_E,1-j.n_marker_nogo_easy/18)[0,1],np.corrcoef(j.FA_H,1-j.n_marker_nogo_hard/18)[0,1],(np.abs(j.FA_E-(1-j.n_marker_nogo_easy/18))<.01).mean(),(np.abs(j.FA_H-(1-j.n_marker_nogo_hard/18))<.01).mean())
# bias/dprime from table
h=B.loc[B.index.isin(P.index),["HR_E","HR_H"]].values;f=B.loc[B.index.isin(P.index),["FA_E","FA_H"]].values;sx=P.sex[B.index[B.index.isin(P.index)]].values
z=ndtri(np.where(h>=1,.99,h));q=ndtri(np.where(f<=0,.01,f));print("bias",anova(-(z+q)/2,sx,names=["d"]).F.round(2).tolist(),"d",anova(z-q,sx,names=["d"]).F.round(2).tolist())
# kept trials version from my own pipeline
f=np.c_[1-Q.n_marker_nogo_easy/18,1-Q.n_marker_nogo_hard/18];m=~Q.index.isin([1]);print("mine kept",anova(f[m],Q.sex[m].values,names=["d"]).F.round(2).tolist(),f[m].mean(0))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/cc.py; sed -n 35p paper/10.1038-s41398-021-01562-w.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fa.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
import os,pickle
ev=dict(pickle.load(open(os.environ["TMPDIR"]+"/ev.pkl","rb")));P=subjects().set_index("uid")
c=excel("code/UH2DATA.xlsx","5CCPT Compare");c["u"]=c.ID.astype(str).str.extract(r"(\d+)")[0].astype(float);c=c.dropna(subset=["u"]).set_index("u")
s1=excel("code/UH2DATA.xlsx","Sheet1");s1["ID"]=pd.to_numeric(s1.iloc[:,0].astype(str).str.extract(r"(\d+)$")[0],errors="coerce");print([ (i,x) for i,x in enumerate(s1.columns) if i>14][:75])
rows_=[]
for u in P.index:
    if u not in c.index: continue
    C=cpt_trials(ev[P["sub"][u]]);n=C[~C.go]
    for h,k in((0,"FARSt"),(1,"FARMa")):
        x=n[n.hard==h];f=x[x.out=="fa"]
        rows_.append((u,h,len(f),round(c[k][u]*18,1),(f.rt*1000).round(0).tolist()))
T=pd.DataFrame(rows_,columns=["u","hard","mine","table18","rts"]);print(T[(T.mine>0)|(T.table18>0)].to_string())
print(pd.crosstab(T.mine,T.table18.round()))
H=[]
for u in P.index:
    if u in c.index:
        C=cpt_trials(ev[P["sub"][u]])
        for h,k in((0,"HRSt"),(1,"HRMa")):
            g=C[C.go&(C.hard==h)];H.append((u,h,(g.out=="hit").mean(),g.out.isin(["hit","wrong"]).mean(),c[k][u],((g.out=="hit")&(g.rt<=1)).mean(),(g.out.isin(["hit","wrong"])&(g.rt<=1)).mean()))
H=pd.DataFrame(H,columns=["u","h","hit","any","tab","hit1","any1"]);print({k:(round((H[k]-H.tab).abs().mean(),4),round((H[k]-H.tab).abs().max(),3)) for k in("hit","any","hit1","any1")})
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/fa.py
```

```
[(15, 'PC40Hard'), (16, 'HiAcc'), (17, 'MidAc'), (18, 'LoAc'), (19, 'ChaAc'), (20, 'HiTWsc'), (21, 'MidTWs'), (22, 'LoTWs'), (23, 'ChaTWs'), (24, 'HiTLsc'), (25, 'MidTLs'), (26, 'LoTLs'), (27, 'ChaTLs'), (28, 'HiNTWsc'), (29, 'MidNTWs'), (30, 'LoNTWs'), (31, 'ChaNTWs'), (32, 'HiNTLsc'), (33, 'MidNTLs'), (34, 'LoNTLs'), (35, 'ChaNTLs'), (36, 'TotTWstay'), (37, 'TotTLshift'), (38, 'TotNTWstay'), (39, 'TotNTLshift'), (40, 'filter_$'), (41, 'THard10'), (42, 'THard20'), (43, 'THard30'), (44, 'THard40'), (45, 'MRTSt'), (46, 'MRTMa'), (47, 'HRSt'), (48, 'HRMa'), (49, 'FARSt'), (50, 'FARMa'), (51, 'RISt'), (52, 'RiMa'), (53, 'DprSt'), (54, 'DprMa'), (55, 'AccSt'), (56, 'AccMa'), (57, 'TargetD'), (58, 'NonTargetD'), (59, 'TargRT'), (60, 'NonTRT'), (61, 'HiTWsRT'), (62, 'MedTWsRT'), (63, 'LoTWsRT'), (64, 'ChaTWsRT'), (65, 'HiTWshRT'), (66, 'MedTWshRT'), (67, 'LoTWshRT'), (68, 'ChaTWshRT'), (69, 'HiTLsRT'), (70, 'MedTLsRT'), (71, 'LoTLsRT'), (72, 'ChaTLsRT'), (73, 'HiTLshRT'), (74, 'MedTLshRT'), (75, 'LoTLshRT'), (76, 'ChaTLshRT'), (77, 'HiNTWsRT'), (78, 'MedNTWsRT'), (79, 'LoNTWsRT'), (80, 'ChaNTWsRT'), (81, 'HiNTWshRT'), (82, 'MedNTWshRT'), (83, 'LoNTWshRT'), (84, 'ChaNTWshRT'), (85, 'HiNTLsRT'), (86, 'MedNTLsRT'), (87, 'LoNTLsRT'), (88, 'ChaNTLsRT'), (89, 'HiNTLshRT')]
      u  hard  mine  table18                                                                rts
5     4     1     3      1.1                                              [617.0, 611.0, 615.0]
7     5     1     1      0.0                                                            [551.0]
9     6     1     1      0.0                                                            [430.0]
13    8     1     6      0.0                      [1125.0, 1012.0, 963.0, 1023.0, 932.0, 801.0]
14    9     0     1      0.0                                                            [783.0]
15    9     1     1      0.0                                                            [543.0]
19   11     1     1      0.0                  
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
s=s.replace('import io\nimport json\n','import io\nimport json\nimport os\n',1).replace("import zlib\n\nimport numpy as np","import zlib\n\nfor _v in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ.setdefault(_v, \"1\")          # one thread each: the subjects run in parallel\n\nimport numpy as np",1)
s=s.replace("name grows","")
s+='''

def _one(a):
    return human_eeg(*a)


def all_humans(procs=4):
    """human_eeg for the 57 subjects, `procs` at a time: (records, quality table) as data frames."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    P = subjects()
    jobs = list(zip(P["sub"], P.uid.astype(int)))
    with ProcessPoolExecutor(procs, mp_context=get_context("spawn"), max_tasks_per_child=4) as ex:
        out = list(ex.map(_one, jobs))
    q = pd.DataFrame([x[1] for x in out]).merge(P[["sub", "sex"]], on="sub").set_index("sub")
    return pd.DataFrame([r for x in out for r in x[0]]), q


# ---------------------------------------------------------------- tables of a contrast under the readings
MAIN = dict(e1="a", blink="veog", width="log", rows="code", e2="b", e3="all")     # the deposited code's choices


def pick(D, subs, conds, **k):
    """The dB values (subjects x conditions) of one reading."""
    for a, b in k.items():
        D = D[D[a] == b]
    return D.pivot(index="sub", columns="cond", values="db").reindex(subs)[list(conds)]


def effect(w, sex, name="cond"):
    """One line for a two-condition contrast (second minus first column of w): paired t, sex ANOVA (type
    III, and the main effect of the condition under type II), means of the two sexes."""
    sx = sex[w.index].values
    t, a, b = paired(w.iloc[:, 1], w.iloc[:, 0]), anova(w.values, sx, 3, [name]), anova(w.values, sx, 2, [name])
    g = w.mean(axis=1).groupby(sx).mean()
    return {"n": t["n"], "M/F": "%d/%d" % (a.attrs["M"], a.attrs["F"]), "diff": t["diff"], "ci_lo": t["lo"], "ci_hi": t["hi"], "t": t["t"],
            "p_t": t["p"], "d": t["d"], "F_" + name: a.F[name], "p_" + name: a.p[name], "p_II": b.p[name], "F_sex": a.F["sex"], "p_sex": a.p["sex"],
            "F_int": a.F.iloc[2], "p_int": a.p.iloc[2], "pes_" + name: a.pes[name], "pes_sex": a.pes["sex"], "pes_int": a.pes.iloc[2],
            "mean_M": g["M"], "mean_F": g["F"]}


def both_tests(r, name):
    """The rule of the 'late > early' and 'low > high' claims: t test and main effect."""
    k = (r["p_t"] < .05) + (r["p_" + name] < .05) if r["diff"] > 0 else 0
    return ["not_reproduced", "partially_reproduced", "reproduced"][k]
'''
open(p,"w").write(s)
E
grep -n "refers\|clean_epochs\`" entries/cavanagh-2021/uh2.py | head
cat > $TMPDIR/chk.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
print(json.dumps(json.loads(fetch("sub-010/eeg/sub-010_task-5CCPTPSTPRBP_events.json")),indent=0)[:1500]);print(json.loads(fetch("sub-010/eeg/sub-010_task-5CCPTPSTPRBP_eeg.json")))
print(fetch("README").decode()[:1800]);e=events("sub-010");print(e.head(5).to_string(),e.columns.tolist())
M=load_mice("PSD");L={**{("PSD",m):d for m,d in M.items()},**{("C2",m):d for m,d in load_mice("C2",mouse_c2_files()).items()},**{("PRBP",m):d for m,d in load_mice("PRBP").items()},**{("5CCPT",m):d for m,d in load_mice("5CCPT").items()}}
r=[]
for (t,m),d in L.items():
    for ch in("FP01","FP08"):
        x=np.concatenate([e[ch] for e in d["ev"].values() if e[ch].shape[1]],1);mx=np.abs(x).max(0);r.append((t,m,ch,x.shape[1],np.median(np.std(x,0)),(mx>=6.38).mean(),(mx>1).mean(),mx.max()))
r=pd.DataFrame(r,columns="t m ch n sd rail over1 max".split());print(r.groupby(["t","ch"])[["sd","rail","over1","max"]].describe().T.to_string()[:3000]);print(r[r.rail>.05].to_string())
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/chk.py
```

```
14:- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`.
{
"onset": {
"Description": "Event onset",
"Units": "seconds"
},
"value": {
"Description": "Trigger Code"
}
}
{'InstitutionName': 'UCSD', 'InstitutionalDepartmentName': 'Psychiatry', 'PowerLineFrequency': 60, 'ManufacturersModelName': 'BioSemi', 'EEGGround': 'BioSemi', 'EEGReference': 'CMS/DRL', 'EEGChannelCount': 64, 'TaskName': '5CCPTPSTPRBP', 'Manufacturer': 'BIOSEMI', 'MiscChannelCount': 8, 'RecordingType': 'continuous', 'RecordingDuration': 2453, 'SamplingFrequency': 512, 'EOGChannelCount': 0, 'ECGChannelCount': 0, 'EMGChannelCount': 0, 'SoftwareFilters': 'n/a'}
Three different tasks.   From: "Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms"   N=57 humans.   Also has mouse data in code folder.   Triggers were odd binary recombinations that were re-translated into 0-255 in Matlab.   See .m scripts and Trigger Translator.xlsData collected circa 2014-2016 in San Diego.  Data analyzed circa 2015-2021 in New Mexico.   - James F Cavanagh 04/19/2021
      onset  duration  sample                             trial_type  response_time  stim_file  value    c
0  0.578125       NaN     NaN                                 STATUS            NaN        NaN  65534  254
1  4.718750       NaN     NaN                       5 5CCPT: Go Stim            NaN        NaN  65285    5
2  4.822266       NaN     NaN  22 5CCPT: Mask onset (hard condition)            NaN        NaN  65302   22
3  5.410156       NaN     NaN                  25 5CCPT: Go Response            NaN        NaN  65305   25
4  5.582031       NaN     NaN             15 5CCPT: Go Response: Hit            NaN        NaN  65295   15 ['onset', 'duration', 'sample', 'trial_type', 'response_time', 'stim_file', 'value', 'c']
t                5CCPT                    C2                  PRBP                   PSD           
ch                FP01       FP08       FP01       FP08       FP01       FP08       FP01       FP08
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/cells.py <<'PYEOF'
#%% setup
import time
t0 = time.time()
import uh2                       # sets one linear-algebra thread per process before numpy is loaded
from uh2 import *

pd.set_option("display.width", 230); pd.set_option("display.max_columns", 60); pd.set_option("display.max_rows", 500)
P = subjects().set_index("sub")
EV = {s: events(s) for s in P.index}
CPT, PLT = {s: cpt_trials(e) for s, e in EV.items()}, {s: plt_trials(e) for s, e in EV.items()}
BEH = {s: plt_choices(int(u)) for s, u in P.uid.items()}
SHEET = excel("code/UH2DATA.xlsx", "Sheet1").rename(columns={"SUbj": "ID"})
SHEET = SHEET.assign(uid=pd.to_numeric(SHEET.iloc[:, 0].astype(str).str.extract(r"(\d+)$")[0])).dropna(subset=["uid"]).set_index("uid")
print("events and behaviour of", len(P), "subjects read in %.0f s" % (time.time() - t0))
#%% mice
t1 = time.time()
MICE = {t: load_mice(t) for t in ("PRBP", "PSD", "5CCPT")}
MICE["C2"] = load_mice("C2", mouse_c2_files())
RAW = {"PSD": load_mice("PSD", dedupe=False), "C2": load_mice("C2", mouse_c2_files(), dedupe=False)}      # with the repeats, for comparison with the paper
SEX = {t: pd.Series({m: d["sex"] for m, d in M.items()}) for t, M in MICE.items()}
RAIL = 6.38                      # mV, just under the largest value in the files
def railed(d, ch):
    x = np.concatenate([e[ch] for e in d["ev"].values() if e[ch].shape[1]], 1)
    return float((np.abs(x).max(0) >= RAIL).mean())
RAILED = pd.DataFrame({(t, ch): {m: railed(d, ch) for m, d in M.items()} for t, M in MICE.items() for ch in ("FP01", "FP08")})
print("mouse files read in %.0f s" % (time.time() - t1))
#%% humans
t1 = time.time()
D, Q = uh2.all_humans(4)
print("EEG of %d subjects streamed, cleaned and measured in %.0f s" % (len(Q), time.time() - t1))
#%% files
use = [f for f in files() if re.search(r"_(eeg\.bdf|events\.tsv)$", f)] + ["participants.tsv", "code/UH2DATA.xlsx", "code/Copy of UH2 PLT Updated 09-11-17.xlsx", "code/chanlocs_BS64.mat"]
use += [f for f in files() if f.startswith("code/updated subjs xls sheets/UH2_PL_")]
use += [f for t in ("PRBP", "PSD", "5CCPT") for f, _, _ in mouse_files(t)] + [f for f, _, _ in mouse_c2_files()]
print(len(use), "files read, %.1f GB in all; path and id (checksum) of each:" % (sum(files()[f]["size"] for f in use) / 1e9))
for f in use:
    print(f.replace("_task-" + TASK, "~"), files()[f]["id"])
#%% sanity-human [sanity]
n = pd.DataFrame({s: dict(uid=P.uid[s], sex=P.sex[s], age=P.age[s], cpt=len(CPT[s]), go=CPT[s].go.sum(), masked=CPT[s].hard.sum(), plt=len(PLT[s]),
                          plt_sheet=0 if BEH[s] is None else len(BEH[s]), ticks=Q.ticks[s], levels_shown=(EV[s].c == 121).sum(),
                          eeg_s=Q.seconds[s], trig=Q.trigger_match[s]) for s in P.index}).T
print("Subjects:", len(P), P.sex.value_counts().to_dict(), "; ages", P.age.min(), "to", P.age.max())
print("EEG: unit", Q.unit.unique(), "; events whose code is in the EEG's Status channel at the sample of their onset: lowest fraction over subjects", Q.trigger_match.min())
print("Subjects with 216 5C-CPT trials (180 target, 36 nontarget, 108 masked), within 1:", int(((n.cpt - 216).abs().le(1) & (n.go - 180).abs().le(1) & (n.masked - 108).abs().le(1)).sum()))
print("Subjects with 200 PLT trials:", int((n.plt == 200).sum()), "; with a behaviour sheet:", int((n.plt_sheet > 0).sum()))
print("Not as expected:"); print(n[(n.cpt < 215) | (n.cpt > 216) | (n.plt != 200) | (n.plt_sheet == 0) | (n.ticks < 100)].to_string())
r = []
for s in P.index:
    if BEH[s] is not None and len(BEH[s]) == len(PLT[s]):
        ok = (PLT[s].fb != "").values & (BEH[s].choice >= 0).values
        lag = PLT[s].lat.values[ok] * 1000 - BEH[s].rt.values[ok]
        r.append((s, np.corrcoef(PLT[s].lat.values[ok], BEH[s].rt.values[ok])[0, 1], np.median(lag), ((PLT[s].fb == "R").values == (BEH[s].reinf == 1).values)[ok].mean()))
r = pd.DataFrame(r, columns=["sub", "r", "lag", "same"])
print("PLT sheet against triggers, %d subjects: correlation of reaction time with stimulus to feedback time, lowest %.4f; feedback lags the response by %.0f to %.0f ms (medians); same outcome, lowest %.3f" % (len(r), r.r.min(), r.lag.min(), r.lag.max(), r.same.min()))
rt = pd.concat(CPT.values()).query("out == 'hit'").rt
print("5C-CPT hit reaction times: median %.3f s, range %.3f to %.3f s; PLT reaction times (ms, sheets): median %.0f" % (rt.median(), rt.min(), rt.max(), pd.concat([b for b in BEH.values() if b is not None]).rt.median()))
#%% sanity-clean [sanity]
q = Q.drop("sub-001")
print("Cleaning (APPLE_UH2.m, see uh2.clean_epochs). Channels interpolated, components kept and removed, epochs kept:")
for t, k in (("5C-CPT and PLT", "cpt"), ("PRBT", "prbt")):
    v = Q[Q[k + "_n"].notna()]
    nb = v[k + "_bad_a"].map(len)
    print("%-15s subjects %d; bad channels median %d (%d to %d), of them by kurtosis in %d subjects; blink components removed %s; |r| with VEOG median %.2f, below 0.5 in %d; epochs kept %.3f (lowest %.3f); ICA converged in %d" % (
        t, len(v), nb.median(), nb.min(), nb.max(), (v[k + "_kurt"].map(len) > 0).sum(), v[k + "_removed_a"].map(len).value_counts().to_dict(), v[k + "_rmax_a"].median(), (v[k + "_rmax_a"] < .5).sum(),
        (v[k + "_good"] / v[k + "_n"]).mean(), (v[k + "_good"] / v[k + "_n"]).min(), v[k + "_converged_a"].sum()))
    print("   more than 8 channels interpolated:", {s: int(x) for s, x in nb.items() if x > 8})
print("PLT trials left out because the feedback came more than 4.2 s after the stimulus, so that the tf-ROI ends outside the 5 s epoch:", int(Q.late_feedback.sum()), "in", int((Q.late_feedback > 0).sum()), "subjects")
main = D[(D.e1 == "a") & (D.blink == "veog") & (D.width == "log") & (D.rows == "code")]
print("Range of every measure (dB), main cleaning:"); print(main.groupby("task").db.describe()[["count", "min", "50%", "max"]].round(2).to_string())
#%% sanity-mice [sanity]
for t, M in MICE.items():
    s = SEX[t]
    print("%-6s %2d mice (%d M, %d F), %3d files, sessions per mouse %d to %d" % (t, len(M), (s == "M").sum(), (s == "F").sum(), sum(len(d["files"]) for d in M.values()), min(len(d["files"]) for d in M.values()), max(len(d["files"]) for d in M.values())))
print("\nEpochs per mouse, PRBT rewards:", {m: d["ev"]["Reward"]["FP08"].shape[1] for m, d in MICE["PRBP"].items()})
x = np.concatenate([e["FP01"].ravel() for d in MICE["PSD"].values() for e in d["ev"].values()])
print("Trace values, frontal lead, PLT: %.3f to %.3f (no unit in the files; the code's axes say mV)" % (x.min(), x.max()))
rt = np.concatenate([d["ev"]["Std Cor Pres " + h]["rt"] for d in MICE["5CCPT"].values() for h in ("easy", "hard")])
print("5C-CPT hit reaction times: median %.2f, range %.2f to %.2f (seconds, as the response windows are 1.5 to 4 s)" % (np.median(rt), rt.min(), rt.max()))
c = {k: sum(d["ev"][k]["FP01"].shape[1] for d in MICE["PSD"].values()) for k in MICE["PSD"]["LEC_1.0"]["ev"] if not k.startswith("Pres")}
for p in (90, 80, 70):
    a, b, e, f = (c["%d %s" % (p, k)] for k in ("Rewarded Correct", "Punished Correct", "Rewarded Incorrect", "Punished Incorrect"))
    print("PLT block %d: share of target choices rewarded %.3f, of nontarget choices %.3f" % (p, a / (a + b), e / (e + f)))
a = pd.DataFrame({m: {k: d["ev"][k]["FP01"].shape[1] for k in ("Correct(R)", "Incorrect(R)", "Incorrect(P)")} for m, d in MICE["C2"].items()}).T
print("Second cohort: share of 'Incorrect' choices rewarded %.3f, so 'Incorrect' is the 50%% option and 'Correct' the 100%% option" % (a.iloc[:, 1].sum() / a.iloc[:, 1:].sum().sum()))
#%% finding-table-misaligned [finding-table-misaligned]
fc = excel("code/UH2DATA.xlsx", "ForCorrelation")
ids = fc["ID"].astype(int).tolist()
by_name = sorted(ids, key=str)                                  # the order in which Matlab's dir() lists 10_x.mat, 11_x.mat, ..., 4_x.mat, 50_x.mat
ticks = Q.set_index("uid").ticks
print("rows:", len(ids), "; Seconds column against the number of 1 s ticks in each subject's EEG:")
print("  rows as labelled      r = %.4f" % np.corrcoef(fc.Seconds, ticks[ids])[0, 1])
print("  rows in file-name order r = %.4f, largest difference %d" % (np.corrcoef(fc.Seconds, ticks[by_name])[0, 1], np.abs(fc.Seconds.values - ticks[by_name].values).max()))
w = pick(D[(D.task == "prbt") & (D.lock == "tick")], P.index, ("first", "last"), **{**MAIN, "e2": "", "e3": "code"})
w.index = P.uid[w.index]
for nm, o in (("as labelled", ids), ("file-name order", by_name)):
    v = w.reindex(o)
    print("  alpha last minus first, table against this notebook, %-16s r = %.3f" % (nm, np.corrcoef(v["last"] - v["first"], fc.Last - fc.First)[0, 1]))
k = (fc.Seconds > 100).values
u = P.set_index("uid")
for nm, o in (("as labelled", ids), ("file-name order", by_name)):
    a = anova(fc[["First", "Last"]].values[k], u.sex[o].values[k], names=["time"])
    print("  Table 1 from the deposited alpha values, sexes %-16s n %d F time %.2f, sex %.2f, time x sex %.2f (paper 36.40, 0.45, 0.02)" % (nm, a.attrs["n"], a.F["time"], a.F["sex"], a.F["time x sex"]))
bp = fc["Brekpoint"].values
bn = pd.Series(bp, ids)[by_name].values
for nm, b in (("as deposited", bp), ("realigned", bn)):
    print("  %-13s alpha difference ~ breakpoint rho %.3f p %.3f; seconds ~ breakpoint rho %.3f p %.2g (paper -0.28, 0.046 and -0.15, 0.30)" % ((nm,) + tuple(stats.spearmanr((fc.Last - fc.First)[k], b[k])) + tuple(stats.spearmanr(fc.Seconds[k], b[k]))))
#%% finding-duplicate-sessions [finding-duplicate-sessions]
for a, b in (("code/Mouse/C2/Males/PLT/EWD2_3.0_PLT_D2_110320.mat", "code/Mouse/C2/Males/PLT/EWD2_3.0_PLT_D3_110320.mat"),
             ("code/Mouse/LEC3/5CCPT/1.5s-3s Rand/LEC34.1_5to1Var_FvS_04-09-18.mat", "code/Mouse/LEC3/5CCPT/1.5s-3s Rand/LEC34.1_5to1Var_FvS_04-10-18.mat")):
    A, B = dict(raw(a)), dict(raw(b))
    print(a.split("/")[-1], "and", b.split("/")[-1])
    for ev in list(B)[:4]:
        x, y = A[ev]["FP01"], B[ev]["FP01"]
        have = {c.tobytes() for c in x.T}
        print("   %-22s epochs %3d and %3d; identical traces %3d" % (ev, x.shape[1], y.shape[1], sum(c.tobytes() in have for c in y.T)))
#%% finding-repeated-epochs [finding-repeated-epochs]
for f in ("code/Mouse/C2/Females/PLT/EWDF2_2.1_PLT_HC100-50_10-20-20.mat", "code/Mouse/LEC4/PSD/LEC4_3.0_PSD_D5_05252018.mat"):
    seen = {}
    for ev, r in raw(f):
        for i, c in enumerate(r["FP01"].T):
            seen.setdefault(c.tobytes(), []).append((ev, float(np.ravel(r["Timestamps"])[i])))
    top = max(seen.values(), key=len)
    print(f.split("/")[-1], ": one trace is deposited %d times, under %d events, at time %.1f s:" % (len(top), len({e for e, _ in top}), top[0][1]), pd.Series([e for e, _ in top]).value_counts().to_dict())
print("\nEpochs left out per file (copies under one event, epochs under several events):")
for t, M in MICE.items():
    for m, d in M.items():
        for f, v in d["repeats"].items():
            print("  %-6s %-44s %s" % (t, f.split("/")[-1], v))
#%% finding-railed-leads [finding-railed-leads]
f = "code/Mouse/LEC2/PRBP/" + [x for x, _, _ in mouse_files("PRBP") if "LEC2/" in x][0].split("/")[-1]
x = dict(raw(f))["Reward"]["FP01"].astype(float)
S = (np.abs(np.fft.rfft(x - x.mean(0), axis=0)) ** 2).mean(1)
print(f.split("/")[-1], "frontal lead: values %.3f to %.3f, share of samples at the rail %.2f, spectral peak at %.1f Hz holding %.2f of the power within 1 Hz" % (x.min(), x.max(), (np.abs(x) >= RAIL).mean(), S.argmax() / 3.001, S[max(0, S.argmax() - 3):S.argmax() + 4].sum() / S.sum()))
print("\nShare of epochs that reach the rail (+-6.386), mice with more than half on a lead:")
print(RAILED[(RAILED > .5).any(axis=1)].round(2).to_string())
#%% finding-false-alarm-events-missing [finding-false-alarm-events-missing]
L = [f for f, _, _ in mouse_files("5CCPT")]
short = [f for f in L if "/LEC3/" in f and len(raw(f)) == 10]
print(len(short), "of", len(L), "5C-CPT files hold 10 events in place of 12:", sorted({f.split("/")[-1][:7] for f in short}))
print("missing:", sorted({e for e, _ in raw(L[0])} - {e for e, _ in raw(short[0])}))
print("windows in the event names of each group:", {g: sorted({e.split()[-1] for e, _ in raw([f for f in L if "/%s/" % g in f][0])}) for g in ("LEC", "LEC2", "LEC3", "LEC4")})
#%% finding-false-alarm-rates [finding-false-alarm-rates]
own = SHEET[["MRTSt", "MRTMa", "HRSt", "HRMa", "FARSt", "FARMa"]].apply(pd.to_numeric, errors="coerce")
r = []
for s, i in P.uid.items():
    if i in own.index:
        for h, hr, fr in ((False, "HRSt", "FARSt"), (True, "HRMa", "FARMa")):
            t = CPT[s][CPT[s].hard == h]
            r.append((s, i, h, (t.out[t.go] == "hit").mean(), own.loc[i, hr], (t.out[~t.go] == "fa").sum(), own.loc[i, fr] * (~t.go).sum()))
r = pd.DataFrame(r, columns=["sub", "uid", "hard", "hit", "hit_sheet", "fa", "fa_sheet"]).dropna()
print("subjects %d; hit rate, triggers against sheet: r %.4f, largest difference %.3f" % (r["sub"].nunique(), np.corrcoef(r.hit, r.hit_sheet)[0, 1], (r.hit - r.hit_sheet).abs().max()))
print("false alarms by the triggers (codes 61 to 65): %d; by the sheet's rates: %.0f" % (r.fa.sum(), r.fa_sheet.sum()))
print("cells with a false alarm in the triggers: %d, of them lower in the sheet by at least half a trial: %d; cells higher in the sheet: %d" % ((r.fa > 0).sum(), (r.fa - r.fa_sheet > .5).sum(), (r.fa_sheet - r.fa > .5).sum()))
print(r[r.fa >= 4].round(3).to_string())
ok = own.index.isin(u.index)
for a, b, nm in (("HRSt", "HRMa", "hit rate (paper 23.07, 1.41, 0.28)"), ("FARSt", "FARMa", "false alarm rate (paper 2.01, 0.97, 0.46)")):
    v = own.loc[ok, [a, b]].dropna()
    print("ANOVA of the sheet's", nm, anova(v.values, u.sex[v.index].values, names=["difficulty"]).F.round(2).to_dict())
#%% finding-plt-design [finding-plt-design]
b = BEH["sub-010"]
print(b.groupby((b.prob.diff() != 0).cumsum()).agg(first=("trial", "min"), last=("trial", "max"), prob=("prob", "first"), n=("trial", "size")).to_string())
print("subjects with blocks of 50 trials at .8, .6, .7, .5 in this order:", sum(x is not None and [(p, len(g)) for p, g in x.groupby("prob", sort=False)] == [(.8, 50), (.6, 50), (.7, 50), (.5, 50)] for x in BEH.values()), "of", sum(x is not None for x in BEH.values()))
#%% finding-cpt-timing [finding-cpt-timing]
c = pd.concat(CPT.values())
print("mask onset after the stimulus (ms), 1st, 50th, 99th percentile:", np.percentile(c["mask"].dropna() * 1000, [1, 50, 99]).round(1))
print("correct rejection trigger after the stimulus (ms):", np.percentile(c.end.dropna() * 1000, [1, 50, 99]).round(1), "; hits later than 1000 ms:", int(((c.out == "hit") & (c.rt > 1)).sum()), "of", int((c.out == "hit").sum()), "; latest", round(c.rt[c.out == "hit"].max() * 1000))
#%% finding-prbt-markers-missing [finding-prbt-markers-missing]
print(pd.DataFrame({s: {"tick (116)": (EV[s].c == 116).sum(), "feedback (117)": (EV[s].c == 117).sum(), "level display (121)": (EV[s].c == 121).sum()} for s in ("sub-001", "sub-002", "sub-003", "sub-004", "sub-043")}).T.to_string())
print("sub-001: 5C-CPT stimuli", len(CPT["sub-001"]), ", PLT pairs", len(PLT["sub-001"]))
#%% finding-files-absent [finding-files-absent]
print("spreadsheets in code/:", [f for f in files() if f.startswith("code/") and f.endswith(".xlsx")])
for w in ("ICAs", "SRT", "train"):
    print("files with %r in the path:" % w, [f for f in files() if w.lower() in f.lower().replace("strain", "")])
print("mouse folders:", sorted({"/".join(f.split("/")[2:4]) for f in files() if f.startswith("code/Mouse/") and f.count("/") > 3}))
print("codes named by the events files:", sorted({int(c) for c, t in zip(EV["sub-010"].c, EV["sub-010"].trial_type) if str(t)[:1].isdigit()}))
print("codes without a name (count in sub-010):", EV["sub-010"][~EV["sub-010"].trial_type.astype(str).str[:1].str.isdigit()].c.value_counts().to_dict())
#%% levels
LEV = {}
for s, e in EV.items():
    x = e[e.c.isin([117, 121])]
    on = x.onset[x.c == 121].values
    LEV[s] = [int(((x.c == 117) & (x.onset > a) & (x.onset <= b)).sum()) for a, b in zip(np.r_[-1, on[:-1]], on)]
full = pd.DataFrame([dict(level=i + 1, n=c, last=i == len(v) - 1) for v in LEV.values() for i, c in enumerate(v)])
print("Feedback events (one per 3 to 4 rotations) before each level display:")
print(pd.DataFrame({"all but the last display": full[~full["last"]].groupby("level").n.agg(lambda x: sorted(x.unique())), "last display": full[full["last"]].groupby("level").n.agg(lambda x: "%d to %d (n %d)" % (x.min(), x.max(), len(x)))}).to_string())
R = pd.DataFrame({"sex": P.sex, "uid": P.uid, "ticks": Q.ticks, "displays": {s: len(v) for s, v in LEV.items()}})
R["sheet"] = pd.to_numeric(SHEET["Brekpoint"], errors="coerce").reindex(P.uid).values
R["breakpoint"] = np.where(R.displays > 0, R.displays - 1., R.sheet)
x = {s: e[(e.c >= 116) & (e.c <= 122)] for s, e in EV.items()}
R["span"] = [x[s].onset.max() - x[s].onset.min() for s in R.index]
R["screens"] = [sum(b - a for a, b in zip(x[s].onset[x[s].c == 121], x[s].onset[x[s].c == 122])) for s in R.index]
R["feedback"] = [int((e.c == 117).sum()) for e in EV.values()]
k = R.sheet.notna() & (R.displays > 0)
print("displays minus 1 equals the sheet's breakpoint in %d of %d subjects" % ((R.displays - 1 == R.sheet)[k].sum(), k.sum()))
EEG53 = Q.index[Q.prbt_good > 100]
EEG = [s for s in EEG53 if P.uid[s] != 38]
print("PRBT EEG sample: %d with 1 s ticks, %d with more than 100 good epochs, %d without ID 38 (absent from the authors' table):" % (Q.prbt_n.notna().sum(), len(EEG53), len(EEG)), P.sex[EEG].value_counts().to_dict())
#%% prbt-human-breakpoint [claim:prbt-human-breakpoint]
for nm, k in (("(a) all with PRBT behaviour", R["breakpoint"].notna()), ("(a) without the 2 known only from the sheet", R.displays > 0), ("(b) EEG sample", R.index.isin(EEG))):
    v = R["breakpoint"][k]
    print("%-45s n %d mean %.2f, SD %.2f, median %.0f, range %.0f to %.0f; M %.2f, F %.2f; counting the last display too %.2f" % (nm, len(v), v.mean(), v.std(), v.median(), v.min(), v.max(), v[R.sex == "M"].mean(), v[R.sex == "F"].mean(), v.mean() + 1))
print("subjects at each breakpoint:", R["breakpoint"].value_counts().sort_index().to_dict())
#%% prbt-mouse-breakpoint [claim:prbt-mouse-breakpoint]
sched = ratios()
B = pd.DataFrame([dict(mouse=m, sex=d["sex"], shown=d["ev"]["Present"]["FP01"].shape[1], rewards=d["ev"]["Reward"]["FP01"].shape[1]) for m, d in MICE["PRBP"].items()]).set_index("mouse")
B["methods"] = [sched[n - 1] for n in B.rewards]
B["code"] = [sched[:20][np.abs(n - np.cumsum(sched[:20])).argmin()] for n in B.shown]
print(B.T.to_string())
for c, nm in (("methods", "last ratio completed, rewards counted as trials (Methods)"), ("code", "the deposited code: stimulus count matched to cumulative touches")):
    print("%-65s mean %.2f, most common %s (%d of %d mice)" % (nm, B[c].mean(), B[c].mode().tolist(), (B[c] == B[c].mode()[0]).sum(), len(B)))
g = []
for m, d in MICE["PRBP"].items():
    a, b = np.sort(d["ev"]["Present"]["ts"]), np.sort(d["ev"]["Reward"]["ts"])
    g += [(sched[i], b[i] - a[i]) for i in range(min(len(a), len(b)))]
g = pd.DataFrame(g, columns=["ratio", "s"])
print("median time from stimulus to reward (s) by the ratio the trial number implies:", g.groupby("ratio").s.median().round(0).head(7).to_dict(), "; Spearman rho %.2f p %.2g" % stats.spearmanr(g.ratio, g.s))
#%% prbt-behavior-no-sex-difference [claim:prbt-behavior-no-sex-difference]
def sexes(v, sex):
    a, b = v[sex == "M"], v[sex == "F"]
    return "M %.2f F %.2f (n %d, %d); t %.2f p %.3f; Welch t %.2f p %.3f" % ((a.mean(), b.mean(), len(a), len(b)) + tuple(stats.ttest_ind(a, b)) + tuple(stats.ttest_ind(a, b, equal_var=False)))
k = R["breakpoint"].notna(); j = R.displays > 0
print("Human breakpoint           ", sexes(R["breakpoint"][k], R.sex[k])); print("Human breakpoint, EEG sample", sexes(R["breakpoint"][EEG], R.sex[EEG]))
print("Human seconds (1 s epochs, the code's count)", sexes(R.ticks[j], R.sex[j])); print("Human seconds, EEG sample  ", sexes(R.ticks[EEG], R.sex[EEG]))
print("Human feedback events      ", sexes(R.feedback[k], R.sex[k])); print("Human feedback events, EEG sample", sexes(R.feedback[EEG], R.sex[EEG]))
for c in ("methods", "code", "rewards", "shown"):
    print("Mouse %-10s" % c, sexes(B[c], B.sex))
#%% alpha-tools
pr = D[D.task == "prbt"]
PM = {**MAIN, "e2": "", "lock": "tick", "e3": "cut"}
VAR = {"main": {}, "E1 (b) both methods": dict(e1="b"), "blinks: VEOG or template": dict(blink="both"), "blinks kept": dict(blink="none"), "E4 (a) inside the band": dict(rows="inside"),
       "E5 (b) linear width": dict(width="lin")}
AV = {**VAR, "baseline: whole 4 s epochs": dict(e3="full"), "baseline: -300 to -200 ms (code)": dict(e3="code"), "first and last 50 s by the clock": dict(lock="tick_seconds"),
      "markers (b), every second": dict(lock="regular"), "markers (b), by the clock": dict(lock="regular_seconds")}
ALPHA = pick(pr, EEG53, ("first", "last"), **PM)
AD = ALPHA["last"] - ALPHA["first"]
AT = pd.DataFrame({k: effect(pick(pr, EEG, ("first", "last"), **{**PM, **v}), P.sex, "time") for k, v in AV.items()} | {"main, with ID 38": effect(ALPHA, P.sex, "time")}).T
#%% prbt-human-alpha-late-early [claim:prbt-human-alpha-late-early]
AT["outcome"] = [both_tests(r, "time") for _, r in AT.iterrows()]
print(AT[["n", "M/F", "diff", "ci_lo", "ci_hi", "t", "p_t", "d", "F_time", "p_time", "p_II", "pes_time", "outcome"]].infer_objects().round(4).to_string())
print("\nMain reading: first %.2f dB, last %.2f dB; %d of %d subjects higher at the end; M %.2f dB, F %.2f dB" % (ALPHA.loc[EEG, "first"].mean(), ALPHA.loc[EEG, "last"].mean(), (AD[EEG] > 0).sum(), len(EEG), AD[EEG][P.sex == "M"].mean(), AD[EEG][P.sex == "F"].mean()))
out = []
for key, g in pr.groupby(["e1", "blink", "width", "rows", "lock", "e3"]):
    w = g.pivot(index="sub", columns="cond", values="db").loc[EEG, ["first", "last"]]
    out.append(both_tests(effect(w, P.sex, "time"), "time"))
print("outcome over all %d combinations run:" % len(out), pd.Series(out).value_counts().to_dict())
#%% mouse-alpha
def mouse_alpha(d, n=5):
    r = join(d, ["Reward"], "FP08")
    W, m, out = (lambda a, b: slice(a + 1000, b + 1001)), r.shape[1], {}
    for width in ("log", "lin"):
        idx = allrows("alpha")
        p = power(r, 1000, idx, width)
        for e3, b in (("cut", p[:, W(-500, 1000)]), ("full", p), ("code", p[:, W(-300, -200)])):
            for rr in ("code", "inside"):
                k = np.isin(idx, rows("alpha", rr))
                for c, q in (("first", slice(0, n)), ("last", slice(m - n, m))):
                    out[width, rr, e3, c] = db(p[:, W(0, 200)][:, :, q].mean(2)[k], b.mean((1, 2))[k])
    return out
MA = pd.DataFrame({m: mouse_alpha(d) for m, d in MICE["PRBP"].items()}).T
ten = B.index[B.rewards >= 10]
MW = MA["log"]["code"]["cut"]
MD = (MW["last"] - MW["first"])
okrail = [m for m in ten if RAILED["PRBP", "FP08"][m] <= .5]
rowsM = {"main": (("log", "code", "cut"), ten), "E4 (a) inside the band": (("log", "inside", "cut"), ten), "E5 (b) linear width": (("lin", "code", "cut"), ten), "baseline: whole 3 s epochs": (("log", "code", "full"), ten),
         "baseline: -300 to -200 ms (code)": (("log", "code", "code"), ten), "with the mouse of 6 rewards": (("log", "code", "cut"), B.index), "without LEC4_3.0 (code baseline)": (("log", "code", "code"), ten.drop("LEC4_3.0")),
         "without leads at the rail": (("log", "code", "cut"), okrail)}
MT = pd.DataFrame({k: effect(MA.loc[list(m), list(q)][["first", "last"]] if False else MA[q[0]][q[1]][q[2]].loc[list(m), ["first", "last"]], B.sex, "time") for k, (q, m) in rowsM.items()}).T
#%% prbt-mouse-alpha-late-early [claim:prbt-mouse-alpha-late-early]
MT["outcome"] = [both_tests(r, "time") for _, r in MT.iterrows()]
print(MT[["n", "M/F", "diff", "ci_lo", "ci_hi", "t", "p_t", "d", "F_time", "p_time", "p_II", "pes_time", "outcome"]].infer_objects().round(4).to_string())
print(pd.DataFrame({"sex": B.sex, "rewards": B.rewards, "first": MW["first"], "last": MW["last"], "diff": MD, "epochs at rail": RAILED["PRBP", "FP08"]}).round(2).T.to_string())
#%% prbt-alpha-no-sex-effect [claim:prbt-alpha-no-sex-effect]
c = ["n", "M/F", "F_sex", "p_sex", "pes_sex", "F_int", "p_int", "pes_int", "mean_M", "mean_F"]
print("Humans"); print(AT[c].infer_objects().round(3).to_string()); print("\nMice"); print(MT[c].infer_objects().round(3).to_string())
#%% prbt-human-alpha-breakpoint-correlation [claim:prbt-human-alpha-breakpoint-correlation]
rho = lambda a, b: "rho %.3f p %.3g (n %d)" % (tuple(stats.spearmanr(a, b)) + (len(a),))
print("main            ", rho(AD[EEG], R["breakpoint"][EEG])); print("with ID 38      ", rho(AD, R["breakpoint"][EEG53]))
for s in "MF":
    k = [x for x in EEG if P.sex[x] == s]; print("sex", s, "          ", rho(AD[k], R["breakpoint"][k]))
for k, v in AV.items():
    w = pick(pr, EEG, ("first", "last"), **{**PM, **v}); print("%-34s" % k, rho(w["last"] - w["first"], R["breakpoint"][EEG]))
#%% prbt-human-time-breakpoint-no-correlation [claim:prbt-human-time-breakpoint-no-correlation]
b = R["breakpoint"]
for nm, v in (("seconds, first to last PRBT event", R.span), ("1 s ticks", R.ticks), ("without the reward screens", R.span - R.screens)):
    print("%-36s EEG sample %s; with ID 38 %s" % (nm, rho(v[EEG], b[EEG]), rho(v[EEG53], b[EEG53])))
print("subjects whose task lasted 720 s or more: %d of %d; among the others: %s" % ((R.span[EEG] >= 720).sum(), len(EEG), rho(*[v[[s for s in EEG if R.span[s] < 720]] for v in (R.span, b)])))
#%% prbt-human-regression-breakpoint-not-time [claim:prbt-human-regression-breakpoint-not-time]
def steps(y, s, b):
    n = len(y); X1 = np.c_[np.ones(n), s]; X2 = np.c_[X1, b]
    rss = lambda X: ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()
    r0, r1, r2 = ((y - y.mean()) ** 2).sum(), rss(X1), rss(X2)
    F1, Fc, Fm = (r0 - r1) / (r1 / (n - 2)), (r1 - r2) / (r2 / (n - 3)), (r0 - r2) / 2 / (r2 / (n - 3))
    return "step 1 F(1,%d) %.2f p %.3f | (a) F change (1,%d) %.2f p %.3f | (b) model F(2,%d) %.2f p %.3f | R2 change %.3f" % (n - 2, F1, stats.f.sf(F1, 1, n - 2), n - 3, Fc, stats.f.sf(Fc, 1, n - 3), n - 3, Fm, stats.f.sf(Fm, 2, n - 3), (r1 - r2) / r0)
for nm, k in (("EEG sample", EEG), ("with ID 38", list(EEG53))):
    for s in ("span", "ticks"):
        print("%-11s %-6s" % (nm, s), steps(AD[k].values, R[s][k].values.astype(float), b[k].values))
print("deposited table as it is", steps((fc.Last - fc.First)[(fc.Seconds > 100)].values, fc.Seconds[fc.Seconds > 100].values.astype(float), bp[(fc.Seconds > 100).values]))
print("deposited, realigned    ", steps((fc.Last - fc.First)[(fc.Seconds > 100)].values, fc.Seconds[fc.Seconds > 100].values.astype(float), bn[(fc.Seconds > 100).values]))
#%% prbt-mouse-alpha-epochs-no-correlation [claim:prbt-mouse-alpha-epochs-no-correlation]
print("main", rho(MD[ten], B.rewards[ten])); print("with the mouse of 6 rewards", rho(MD, B.rewards)); print("without leads at the rail", rho(MD[okrail], B.rewards[okrail]))
print("last alone", rho(MW["last"][ten], B.rewards[ten]), "; first alone", rho(MW["first"][ten], B.rewards[ten]))
#%% prbt-mouse-alpha-breakpoint-groups [claim:prbt-mouse-alpha-breakpoint-groups]
for c in ("methods", "code"):
    a, z = MD[ten][B[c][ten] == 4], MD[ten][B[c][ten] == 7]
    print("breakpoint by the %-8s mice at 4: %d, at 7: %d" % (c, len(a), len(z)), "" if min(len(a), len(z)) < 2 else "; alpha difference %.2f and %.2f dB, t %.2f p %.2f" % ((a.mean(), z.mean()) + tuple(stats.ttest_ind(a, z))))
#%% plt-human-accuracy-above-chance [claim:plt-human-accuracy-above-chance]
A = []
for s, x in BEH.items():
    if x is not None:
        q = x[x.prob != .5]; v = q[q.choice >= 0]
        A.append(dict(sub=s, sex=P.sex[s], all=(q.choice == 1).mean(), resp=(v.choice == 1).mean(), four=(x.choice == 1).mean(), noresp=(q.choice < 0).sum(), **{"b%d" % round(100 * p): (g.choice == 1).mean() for p, g in x.groupby("prob")}))
A = pd.DataFrame(A).set_index("sub")
for c, nm in (("all", "all 150 trials of the 3 blocks"), ("resp", "trials with a response"), ("four", "with the 50/50 block")):
    t = stats.ttest_1samp(A[c], .5); a = uh2._contrast(A[c].values - .5, A.sex.values)
    print("%-32s n %d mean %.3f, SD %.3f; t(%d) %.2f p %.2g; reading (a), chance with sex as a factor F %.2f; M %.3f F %.3f" % (nm, len(A), A[c].mean(), A[c].std(), len(A) - 1, t[0], t[1], a[0], A[c][A.sex == "M"].mean(), A[c][A.sex == "F"].mean()))
print("by block:", A[["b80", "b70", "b60", "b50"]].mean().round(3).to_dict(), "; trials without a response:", int(A.noresp.sum()))
AB = anova(A[["b60", "b80"]].values, A.sex.values, names=["prob"]); print("80/20 against 60/40 (paper 54.40, 0.87, 0.60)"); print(AB.round(3).to_string())
#%% plt-human-accuracy-no-sex-difference [claim:plt-human-accuracy-no-sex-difference]
for c in ("all", "resp"):
    t = stats.ttest_ind(A[c][A.sex == "M"], A[c][A.sex == "F"]); print(c, "main effect of sex F(1,%d) %.2f p %.3f, pes %.3f; M %.3f F %.3f" % (len(A) - 2, t[0] ** 2, t[1], t[0] ** 2 / (t[0] ** 2 + len(A) - 2), A[c][A.sex == "M"].mean(), A[c][A.sex == "F"].mean()))
print("80/20 and 60/40 blocks: sex F %.2f p %.2f, probability x sex F %.2f p %.2f" % (AB.F["sex"], AB.p["sex"], AB.F["prob x sex"], AB.p["prob x sex"]))
#%% mouse-plt
LEVEL = lambda k: ["%d %s" % (p, k) for p in (90, 80, 70)]
def accuracy(d, pre="Pres "):
    n = lambda p, k: d["ev"]["%s%d %s" % (pre, p, k)]["FP01"].shape[1]
    b = [(n(p, "Rewarded Correct") + n(p, "Punished Correct"), n(p, "Rewarded Incorrect") + n(p, "Punished Incorrect")) for p in (90, 80, 70)]
    c = [x / (x + y) if x + y else np.nan for x, y in b]
    return dict(blocks=np.mean(c), pooled=sum(x for x, _ in b) / sum(x + y for x, y in b), trials=sum(x + y for x, y in b), b90=c[0], b80=c[1], b70=c[2])
def run_plt(M, need=30):
    out, N = {}, {}
    for task, conds, band, roi in (("reward", dict(high=LEVEL("Rewarded Correct"), low=LEVEL("Rewarded Incorrect")), "mdelta", (250, 550)), ("punish", dict(high=LEVEL("Punished Incorrect"), low=LEVEL("Punished Correct")), "mptheta", (500, 800))):
        for m, d in M.items():
            o, n = mouse_measure(d, conds, band, roi, (-300, -200), before={c: ["Pres " + x for x in v] for c, v in conds.items()}, need=need)
            N[task, m] = n
            out.update({(task,) + k[:4] + (m, k[4]): v for k, v in (o or {}).items()})
    return pd.Series(out).unstack(), pd.DataFrame(N).T
PT, PN = run_plt(MICE["PSD"]); PT0, PN0 = run_plt(RAW["PSD"])
MS = SEX["PSD"]
AC = pd.DataFrame({m: accuracy(d) for m, d in MICE["PSD"].items()}).T
AC["fb_pooled"] = [accuracy(d, "")["pooled"] for d in MICE["PSD"].values()]
AC["sessions"] = [len(d["files"]) for d in MICE["PSD"].values()]
CODE = ("log", "code", "b", "own")
RD = {"main (code): own condition, before the feedback": CODE, "E3 (b) conditions pooled": ("log", "code", "b", "pooled"), "E2 (a) before the stimulus": ("log", "code", "a", "own"), "E2 (a) and E3 (b)": ("log", "code", "a", "pooled"),
      "E4 (a) inside the band": ("log", "inside", "b", "own"), "E5 (b) linear width": ("lin", "code", "b", "own")}
def table(task, T, T0, sex, ch="FP01", t="PSD"):
    r = {k: effect(T.loc[(task,) + v][["high", "low"]], sex, "prob") for k, v in RD.items()}
    r["main, repeats kept"] = effect(T0.loc[(task,) + CODE][["high", "low"]], sex, "prob")
    w = T.loc[(task,) + CODE][["high", "low"]]
    r["main, without leads at the rail"] = effect(w[RAILED[t, ch][w.index] <= .5], sex, "prob")
    return pd.DataFrame(r).T
RW, PU = table("reward", PT, PT0, MS), table("punish", PT, PT0, MS)
SHOW = ["n", "M/F", "diff", "ci_lo", "ci_hi", "t", "p_t", "d", "F_prob", "p_prob", "p_II"]
SHOWSEX = ["n", "M/F", "F_sex", "p_sex", "pes_sex", "F_int", "p_int", "pes_int", "mean_M", "mean_F"]
#%% plt-mouse-accuracy-chance [claim:plt-mouse-accuracy-chance]
def chance(v, nm):
    v = v.dropna(); s = MS[v.index]; t = stats.ttest_1samp(v, .5); z = stats.ttest_ind(v[s == "M"], v[s == "F"])
    print("%-46s n %d mean %.4f, t(%d) %.2f p %.3f, d %.2f; M %.3f F %.3f, t %.2f p %.2f" % (nm, len(v), v.mean(), len(v) - 1, t[0], t[1], (v.mean() - .5) / v.std(), v[s == "M"].mean(), v[s == "F"].mean(), z[0], z[1]))
chance(AC.pooled, "all trials of a mouse (main)"); chance(AC.blocks, "mean of the three blocks (code)"); chance(AC.fb_pooled, "trials counted at the feedback")
print(AC.assign(sex=MS).round(3).T.to_string())
a = AC.dropna(); print("90/10 against 70/30:", anova(a[["b70", "b90"]].values, MS[a.index].values, names=["prob"]).round(3)[["F", "p"]].T.to_dict())
#%% plt-mouse-eeg-cohort-above-chance [claim:plt-mouse-eeg-cohort-above-chance]
co = {t: PN.loc[t].index[PN.loc[t].min(axis=1) >= 30] for t in ("reward", "punish")}
for t, l in (("reward", "(a)"), ("punish", "(b)")):
    for c, nm in (("pooled", "all trials"), ("blocks", "mean of blocks"), ("fb_pooled", "counted at feedback")):
        chance(AC.loc[co[t], c], "%s >=30 of both %s, %s" % (l, t, nm))
print("mice in (b) but not in (a):", sorted(set(co["punish"]) - set(co["reward"])), "; mice with more than one session:", int((AC.sessions > 1).sum()))
#%% plt-tools
def human_plt(task):
    N = Q[["n_%s_high" % task, "n_%s_low" % task]].min(axis=1)
    k = {**VAR, "E2 (a) before the stimulus": dict(e2="a"), "E3 (a) own condition": dict(e3="own"), "E3 (b) four conditions pooled": dict(e3="pooled"), "E2 (a) and E3 (a)": dict(e2="a", e3="own")}
    d = D[D.task == task]
    r = {a: effect(pick(d, N.index[N >= 20], ("high", "low"), **{**MAIN, **v}), P.sex, "prob") for a, v in k.items()}
    for m in (15, 18, 19, 21, 22, 25):
        r["main, at least %d epochs" % m] = effect(pick(d, N.index[N >= m], ("high", "low"), **MAIN), P.sex, "prob")
    r = pd.DataFrame(r).T; r["outcome"] = [both_tests(x, "prob") for _, x in r.iterrows()]
    out = []
    for key, g in d[d["sub"].isin(N.index[N >= 20])].groupby(["e1", "blink", "width", "rows", "e2", "e3"]):
        out.append((key[-1], both_tests(effect(g.pivot(index="sub", columns="cond", values="db")[["high", "low"]], P.sex, "prob"), "prob")))
    return r, pd.crosstab(*zip(*[(a, b) for a, b in out])) if False else pd.crosstab(pd.Series([a for a, _ in out], name="E3"), pd.Series([b for _, b in out], name="outcome")), pick(d, N.index[N >= 20], ("high", "low"), **MAIN), N
HR, HRX, HRW, HRN = human_plt("reward"); HP, HPX, HPW, HPN = human_plt("punish")
#%% plt-human-delta-low-high [claim:plt-human-delta-low-high]
print("subjects with PLT EEG and behaviour:", int((HRN > 0).sum()), "; with at least 20 epochs of both rewards:", len(HRW), "(paper 18)")
print(HR[SHOW + ["pes_prob", "outcome"]].infer_objects().round(3).to_string()); print("\nall combinations of the readings, 20 epochs:"); print(HRX.to_string())
print(HRW.assign(sex=P.sex, n_high=Q.n_reward_high, n_low=Q.n_reward_low).round(2).T.to_string())
#%% plt-human-delta-sex-effect [claim:plt-human-delta-sex-effect]
print(HR[SHOWSEX].infer_objects().round(3).to_string())
#%% plt-mouse-delta-low-high [claim:plt-mouse-delta-low-high]
RW["outcome"] = ["reproduced" if r.p_t < .05 and abs(r["diff"] - .65) <= .51 and r["diff"] > 0 else "partially_reproduced" if r.p_t < .05 and r["diff"] > 0 else "not_reproduced" for _, r in RW.iterrows()]
print(RW[SHOW + ["pes_prob", "outcome"]].infer_objects().round(3).to_string())
w = PT.loc[("reward",) + CODE]; print(w.assign(diff=w.low - w.high, sex=MS, n_high=PN.loc["reward"].high, n_low=PN.loc["reward"].low, rail=RAILED["PSD", "FP01"]).round(2).T.to_string())
#%% plt-mouse-delta-no-sex-effect [claim:plt-mouse-delta-no-sex-effect]
print(RW[SHOWSEX].infer_objects().round(3).to_string())
#%% cohort2
C2S = SEX["C2"]
c2n = lambda M: pd.DataFrame({m: {k: d["ev"][k]["FP01"].shape[1] for k in ("Correct(R)", "Incorrect(R)", "Incorrect(P)")} for m, d in M.items()}).T
def run_c2(M, reject):
    o, N = {}, {}
    for m, d in M.items():
        r, N[m] = mouse_measure(d, dict(high=["Correct(R)"], low=["Incorrect(R)"]), "mdelta", (250, 550), (-300, -200), zero=2000, before=dict(high=["Correct(R) Pres"], low=["Incorrect(R) Pres"]), reject=reject)
        o.update({k[:4] + (m, k[4]): v for k, v in r.items()})
    return pd.Series(o).unstack(), pd.DataFrame(N).T
C1, C1N = run_c2(MICE["C2"], 1); C0, _ = run_c2(RAW["C2"], 1); CX, _ = run_c2(MICE["C2"], None)
#%% plt-mouse-cohort2-accuracy [claim:plt-mouse-cohort2-accuracy]
for nm, M in (("repeats left out", MICE["C2"]), ("repeats kept", RAW["C2"])):
    a = c2n(M)
    for l, v in (("share of trials on the 100% option", a.iloc[:, 0] / a.sum(axis=1)), ("the code: unrewarded choices left out", a.iloc[:, 0] / a.iloc[:, :2].sum(axis=1))):
        t = stats.ttest_1samp(v, .5); print("%-16s %-40s mean %.1f%% (%.0f to %.0f), t(%d) %.2f p %.2g, d %.2f; M %.1f F %.1f" % (nm, l, 100 * v.mean(), 100 * v.min(), 100 * v.max(), len(v) - 1, t[0], t[1], (v.mean() - .5) / v.std(), 100 * v[C2S == "M"].mean(), 100 * v[C2S == "F"].mean()))
print(c2n(MICE["C2"]).assign(share=lambda a: (a.iloc[:, 0] / a.sum(axis=1)).round(3)).T.to_string())
#%% plt-mouse-cohort2-delta-same-size [claim:plt-mouse-cohort2-delta-same-size]
r = {k: effect(C1.loc[v][["high", "low"]], C2S, "prob") for k, v in RD.items()}
r["main, repeats kept"] = effect(C0.loc[CODE][["high", "low"]], C2S, "prob"); r["no epoch rejected"] = effect(CX.loc[CODE][["high", "low"]], C2S, "prob"); r["no epoch rejected, E3 (b)"] = effect(CX.loc[("log", "code", "b", "pooled")][["high", "low"]], C2S, "prob")
r = pd.DataFrame(r).T; r["outcome"] = [("reproduced" if x.p_t >= .05 else "partially_reproduced") if x["diff"] > 0 and abs(x["diff"] - .65) <= 1.62 else "not_reproduced" for _, x in r.iterrows()]
print(r[SHOW + ["outcome"]].infer_objects().round(3).to_string())
n0 = c2n(MICE["C2"]); print("epochs rejected for a value beyond 1: high %d of %d, low %d of %d" % (n0.iloc[:, 0].sum() - C1N.high.sum(), n0.iloc[:, 0].sum(), n0.iloc[:, 1].sum() - C1N.low.sum(), n0.iloc[:, 1].sum()))
w = C1.loc[CODE]; print(w.assign(diff=w.low - w.high, sex=C2S, n_high=C1N.high, n_low=C1N.low).round(2).T.to_string())
#%% cpt-behaviour
K = [s for s in P.index if s != "sub-001"]
def cells(s):
    t, r = CPT[s], {}
    for h in ("easy", "hard"):
        x = t[t.hard == (h == "hard")]; g, n = x[x.go], x[~x.go]
        r.update({"ng_" + h: len(g), "nn_" + h: len(n), "hit_" + h: (g.out == "hit").sum(), "any_" + h: g.out.isin(["hit", "wrong"]).sum(), "fa_" + h: (n.out == "fa").sum(),
                  "mean_" + h: 1000 * g.rt[g.out == "hit"].mean(), "median_" + h: 1000 * g.rt[g.out == "hit"].median()})
    return r
CB = pd.DataFrame({s: cells(s) for s in K}).T
two = lambda k, T=CB: T[[k + "_easy", k + "_hard"]].values.astype(float)
CS = P.sex[K].values
def measures(T, hit="hit", how="loglinear", n=("ng", "nn")):
    zh, zf = zrates(two(hit, T), two(n[0], T), two("fa", T), two(n[1], T), how)
    return {"d prime": zh - zf, "bias c": -(zh + zf) / 2, "ln beta": (zf ** 2 - zh ** 2) / 2}
def line(nm, Y, sex, typ=3):
    a = anova(Y, sex, typ, ["difficulty"]); m = np.nanmean(Y[np.isfinite(Y).all(1)], 0)
    return dict(measure=nm, n=a.attrs["n"], easy=m[0], hard=m[1], **{k + "_" + s: a[k].iloc[i] for i, s in enumerate(("diff", "sex", "int")) for k in ("F", "p", "pes")}, p_diff_II=anova(Y, sex, 2, ["difficulty"]).p.iloc[0])
def behaviour(T, sex):
    r = [line("hit rate (a)", two("hit", T) / two("ng", T), sex), line("hit rate (b) any response", two("any", T) / two("ng", T), sex), line("false alarm rate", two("fa", T) / two("nn", T), sex), line("RT mean (ms)", two("mean", T), sex), line("RT median (ms)", two("median", T), sex)]
    for how, l in (("loglinear", "(a)"), ("edge", "(b)"), ("code", "code")):
        r += [line("%s %s" % (k, l), v, sex) for k, v in measures(T, "hit", how).items()]
    r += [line("%s (a), any response a hit" % k, v, sex) for k, v in measures(T, "any").items()]
    return pd.DataFrame(r).set_index("measure")
HB = behaviour(CB, CS); no29 = CB.index != "sub-029"; HB29 = behaviour(CB[no29], CS[no29])
W1 = ["n", "easy", "hard", "F_diff", "p_diff", "pes_diff", "p_diff_II"]; W2 = ["n", "F_sex", "p_sex", "pes_sex", "F_int", "p_int", "pes_int"]
#%% cpt-human-hit-rate-lower-hard [claim:cpt-human-hit-rate-lower-hard]
k = HB.index.str.startswith("hit"); print(HB[k][W1].round(4).to_string()); print("without ID 29:"); print(HB29[k][W1].round(4).to_string())
x = two("hit") / two("ng"); print("lower in hard in %d of %d subjects; M %.3f to %.3f, F %.3f to %.3f (easy to hard)" % (((x[:, 1] < x[:, 0]).sum(), len(x)) + tuple(x[CS == "M"].mean(0)) + tuple(x[CS == "F"].mean(0))))
#%% cpt-human-rt-longer-hard [claim:cpt-human-rt-longer-hard]
k = HB.index.str.startswith("RT"); print(HB[k][W1].round(4).to_string()); print("without ID 29:"); print(HB29[k][W1].round(4).to_string())
x = two("mean"); print("longer in hard in %d of %d subjects; M %.0f to %.0f, F %.0f to %.0f ms" % (((x[:, 1] > x[:, 0]).sum(), len(x)) + tuple(x[CS == "M"].mean(0)) + tuple(x[CS == "F"].mean(0))))
#%% cpt-human-dprime-lower-hard [claim:cpt-human-dprime-lower-hard]
k = HB.index.str.startswith("d prime"); print(HB[k][W1].round(4).to_string()); print("without ID 29:"); print(HB29[k][W1].round(4).to_string())
x = measures(CB)["d prime"]; print("lower in hard in %d of %d subjects; M %.2f to %.2f, F %.2f to %.2f" % (((x[:, 1] < x[:, 0]).sum(), len(x)) + tuple(x[CS == "M"].mean(0)) + tuple(x[CS == "F"].mean(0))))
print("cells with a hit rate of 1: %d, with a false alarm rate of 0: %d, of %d" % ((two("hit") == two("ng")).sum(), (two("fa") == 0).sum(), 2 * len(CB)))
#%% cpt-human-fa-bias-unchanged [claim:cpt-human-fa-bias-unchanged]
k = HB.index.str.contains("false|bias|beta"); print(HB[k][W1].round(4).to_string()); print("without ID 29:"); print(HB29[k][W1].round(4).to_string())
x = two("fa"); print("false alarms: easy %d, hard %d, of %d nontarget trials each; more in hard in %d subjects, fewer in %d; Wilcoxon p %.2g" % (x[:, 0].sum(), x[:, 1].sum(), CB.nn_easy.sum(), (x[:, 1] > x[:, 0]).sum(), (x[:, 1] < x[:, 0]).sum(), stats.wilcoxon(x[:, 0], x[:, 1]).pvalue))
#%% cpt-human-behavior-no-sex-effect [claim:cpt-human-behavior-no-sex-effect]
print(HB[W2].round(3).to_string()); print("\nwithout ID 29:"); print(HB29[W2].round(3).to_string())
#%% cpt-mouse-tools
def mcells(d):
    r = {}
    for h in ("easy", "hard"):
        n = {k: d["ev"][q + " " + h]["FP01"].shape[1] if all(q + " " + h in x for x in d["has"]) else np.nan for k, q in (("hit", "Std Cor Pres"), ("miss", "Std Incor Pres"), ("cr", "Hold Cor Pres"), ("fa", "Hold Incor Pres"))}
        rt = d["ev"]["Std Cor Pres " + h]["rt"]
        nan = lambda v: v if v else np.nan
        r.update({"ng_" + h: nan(n["hit"] + n["miss"]), "nn_" + h: n["cr"] + n["fa"], "hit_" + h: n["hit"], "any_" + h: n["hit"], "fa_" + h: n["fa"], "mean_" + h: 1000 * rt.mean() if len(rt) else np.nan, "median_" + h: 1000 * np.median(rt) if len(rt) else np.nan})
    return r
MB = pd.DataFrame({m: mcells(d) for m, d in MICE["5CCPT"].items()}).T; M5 = SEX["5CCPT"]
MB.loc[MB.ng_hard.isna(), ["hit_easy", "hit_hard"]] = np.nan
MH = behaviour(MB, M5.values); MH = MH[~MH.index.str.contains("any")]
k10 = (MB[["ng_easy", "ng_hard"]].min(axis=1) >= 10).values; MH10 = behaviour(MB[k10], M5.values[k10]); MH10 = MH10[~MH10.index.str.contains("any")]
#%% cpt-mouse-behavior-difficulty [claim:cpt-mouse-behavior-difficulty]
print(MH[W1].round(3).to_string()); print("\nmice with at least 10 target trials of each kind:"); print(MH10[W1].round(3).to_string())
print(MB.assign(sex=M5)[["sex", "ng_easy", "hit_easy", "nn_easy", "fa_easy", "mean_easy", "ng_hard", "hit_hard", "nn_hard", "fa_hard", "mean_hard"]].round(0).to_string())
#%% cpt-mouse-behavior-no-sex-effect [claim:cpt-mouse-behavior-no-sex-effect]
print(MH[W2].round(3).to_string()); print("\nmice with at least 10 target trials of each kind:"); print(MH10[W2].round(3).to_string())
#%% cpt-theta
C4 = ["go_easy", "go_hard", "nogo_easy", "nogo_hard"]
CN = Q[["n_onset_" + c for c in C4]]
TH = [s for s in CN.index[CN.min(axis=1) >= 10] if s != "sub-001"]
dc = D[D.task == "cpt"]
def theta(w):
    a, b = (anova(w.values.reshape(-1, 2, 2)[:, ::-1], P.sex[w.index].values, t, ["response", "difficulty"]) for t in (3, 2))
    t = paired(w.go_hard, w.go_easy); m = w.mean()
    r = dict(n=a.attrs["n"], **m.to_dict()); short = ["resp", "diff", "resp x diff", "sex", "resp x sex", "diff x sex", "3-way"]
    r.update({"F " + k: a.F.iloc[i] for i, k in enumerate(short)}); r.update({"p " + k: a.p.iloc[i] for i, k in enumerate(short)}); r.update({"pes " + k: a.pes.iloc[i] for i, k in enumerate(short)}); r.update({"p2 " + k: b.p.iloc[i] for i, k in enumerate(short)})
    r.update({"hit diff": t["diff"], "ci_lo": t["lo"], "ci_hi": t["hi"], "hit t": t["t"], "hit p": t["p"], "hit d": t["d"], "ordered": m.go_hard > m.go_easy > max(m.nogo_easy, m.nogo_hard)})
    return r
TV = {**{k: dict(lock="onset", **v) for k, v in VAR.items()}, "nontarget lock (b) offset + 1 s": dict(lock="offset"), "nontarget lock: code 30 (code)": dict(lock="marker"), "the code's trials and lock": dict(lock="codego"),
      "E2 (a) before the stimulus": dict(lock="onset", e2="a"), "E3 (a) own condition": dict(lock="onset", e3="own"), "E3 (b) four conditions pooled": dict(lock="onset", e3="pooled"), "E2 (a) and E3 (a)": dict(lock="onset", e2="a", e3="own")}
HT = pd.DataFrame({k: theta(pick(dc, TH, C4, **{**MAIN, **v})) for k, v in TV.items()}).T.infer_objects()
allc = []
for key, g in dc[dc["sub"].isin(TH) & (dc.lock != "codego")].groupby(["e3", "e1", "blink", "width", "rows", "e2", "lock"]):
    x = theta(g.pivot(index="sub", columns="cond", values="db")[C4])
    allc.append(dict(e3=key[0], target=(x["p resp"] < .05) and x["go_easy"] + x["go_hard"] > x["nogo_easy"] + x["nogo_hard"], difficulty=(x["p diff"] < .05) and x["go_hard"] + x["nogo_hard"] > x["go_easy"] + x["nogo_easy"],
                     interaction=(x["p resp x diff"] < .05) and x["ordered"], hits=(x["hit p"] < .05) and x["hit diff"] > 0, nosex=all(x["p " + k] >= .05 for k in ("sex", "resp x sex", "diff x sex", "3-way"))))
ALLC = pd.DataFrame(allc).groupby("e3").agg(["sum", "size"])
#%% cpt-human-theta-target-nontarget [claim:cpt-human-theta-target-nontarget]
print("subjects with at least 10 epochs in each condition: %d" % len(TH), P.sex[TH].value_counts().to_dict(), "; left out:", {P.uid[s]: CN.loc[s].astype(int).tolist() for s in Q.index if s not in TH})
print(HT[["n"] + C4 + ["F resp", "p resp", "pes resp", "p2 resp"]].round(4).to_string()); print("\ncombinations of the readings in which it holds, by E3:"); print(ALLC["target"].to_string())
w = pick(dc, TH, C4, lock="onset", **MAIN); x = w[C4[:2]].mean(axis=1) - w[C4[2:]].mean(axis=1); print("target above nontarget in %d of %d subjects; M %.2f, F %.2f dB" % ((x > 0).sum(), len(x), x[P.sex[x.index] == "M"].mean(), x[P.sex[x.index] == "F"].mean()))
#%% cpt-human-theta-difficulty-main [claim:cpt-human-theta-difficulty-main]
print(HT[["n"] + C4 + ["F diff", "p diff", "pes diff", "p2 diff"]].round(4).to_string()); print("\ncombinations in which it holds, by E3:"); print(ALLC["difficulty"].to_string())
#%% cpt-human-theta-interaction [claim:cpt-human-theta-interaction]
print(HT[["n"] + C4 + ["F resp x diff", "p resp x diff", "pes resp x diff", "p2 resp x diff", "ordered"]].round(4).to_string()); print("\ncombinations in which it holds, by E3:"); print(ALLC["interaction"].to_string())
#%% cpt-human-theta-hard-easy-hits [claim:cpt-human-theta-hard-easy-hits]
print(HT[["n", "go_easy", "go_hard", "hit diff", "ci_lo", "ci_hi", "hit t", "hit p", "hit d"]].round(4).to_string()); print("\ncombinations in which it holds, by E3:"); print(ALLC["hits"].to_string())
x = w.go_hard - w.go_easy; print("hard above easy in %d of %d subjects; M %.2f, F %.2f dB" % ((x > 0).sum(), len(x), x[P.sex[x.index] == "M"].mean(), x[P.sex[x.index] == "F"].mean()))
#%% mouse-theta
EVS = dict(go_easy=["Std Cor Choice easy"], go_hard=["Std Cor Choice hard"], nogo_easy=["Hold Cor Choice easy"], nogo_hard=["Hold Cor Choice hard"])
mt, mn = {}, {}
for m, d in MICE["5CCPT"].items():
    o, mn[m] = mouse_measure(d, EVS, "theta", (-500, 0), (-800, -700))
    mt.update({k[:4] + (m, k[4]): v for k, v in (o or {}).items()})
mt, mn = pd.Series(mt).unstack()[C4], pd.DataFrame(mn).T[C4]
def mtheta(w):
    a = anova(w.values.reshape(-1, 2, 2)[:, ::-1], M5[w.index].values, names=["response", "difficulty"]); t = paired(w.go_hard, w.go_easy)
    return "n %d (%d M, %d F); response F %.2f p %.3f, difficulty F %.2f p %.2f, response x difficulty F %.2f, sex F %.2f, response x sex F %.2f, difficulty x sex F %.2f, 3-way F %.2f; hits hard - easy %.2f dB, t %.2f p %.2f" % (
        (len(w), a.attrs["M"], a.attrs["F"], a.F.iloc[0], a.p.iloc[0], a.F.iloc[1], a.p.iloc[1]) + tuple(a.F.iloc[2:]) + (t["diff"], t["t"], t["p"]))
#%% cpt-mouse-theta-target-nontarget [claim:cpt-mouse-theta-target-nontarget]
print(mn.assign(sex=M5, smallest=mn.min(axis=1), rail=RAILED["5CCPT", "FP01"].round(2)).to_string())
print("\nmice with at least 30 epochs in each condition:", mn.index[mn.min(axis=1) >= 30].tolist())
for k in (("log", "code", "b", "own"), ("log", "code", "b", "pooled")):
    print("all mice with the four conditions,", k[3], "baseline:", mtheta(mt.loc[k]))
for m in (3, 5, 10):
    v = mt.loc[CODE]; v = v[mn.min(axis=1)[v.index] >= m]; print("at least %d epochs:" % m, mtheta(v))
#%% cpt-mouse-theta-no-difficulty [claim:cpt-mouse-theta-no-difficulty]
v = mt.loc[CODE]; h = mn[["go_easy", "go_hard"]].min(axis=1)[v.index]
for m in (1, 10, 30):
    t = paired(v.go_hard[h >= m], v.go_easy[h >= m]); print("hits only, at least %2d epochs of each: n %d, hard - easy %.2f dB (%.2f to %.2f), t %.2f p %.2f" % (m, t["n"], t["diff"], t["lo"], t["hi"], t["t"], t["p"]))
#%% cpt-theta-no-sex-effect [claim:cpt-theta-no-sex-effect]
c = [a + b for b in ("sex", "resp x sex", "diff x sex", "3-way") for a in ("F ", "p ", "pes ")]
print("Humans"); print(HT[["n"] + c].round(3).to_string()); print("\ncombinations without a significant effect of sex, by E3:"); print(ALLC["nosex"].to_string())
g = w.mean(axis=1).groupby(P.sex[w.index]).mean(); print("mean theta over the four conditions: M %.2f, F %.2f dB" % (g["M"], g["F"]))
print("Mice, all with the four conditions (not the claim's sample):", mtheta(mt.loc[CODE]))
#%% plt-human-punishment-theta [claim:plt-human-punishment-theta]
print("subjects with at least 20 epochs of both punishments:", len(HPW), "(paper 32)")
print(HP[SHOW + ["pes_prob", "F_sex", "p_sex", "F_int", "p_int", "outcome"]].infer_objects().round(3).to_string()); print("\nall combinations of the readings, 20 epochs:"); print(HPX.to_string())
x = HPW.low - HPW.high; print("low above high in %d of %d; M %.2f, F %.2f dB" % ((x > 0).sum(), len(x), x[P.sex[x.index] == "M"].mean(), x[P.sex[x.index] == "F"].mean()))
#%% plt-mouse-punishment-theta-absent [claim:plt-mouse-punishment-theta-absent]
print(PU[SHOW + ["pes_prob"]].infer_objects().round(3).to_string())
w2 = PT.loc[("punish",) + CODE]; print(w2.assign(diff=w2.low - w2.high, sex=MS, n_high=PN.loc["punish"].high, n_low=PN.loc["punish"].low, rail=RAILED["PSD", "FP01"]).round(2).T.to_string())
#%% plt-mouse-punishment-theta-sex [claim:plt-mouse-punishment-theta-sex]
print(PU[SHOWSEX].infer_objects().round(3).to_string())
#%% acc-corr
def corr(task):
    rail = RAILED["PSD", "FP01"]
    for nm, k, T in [(a, b, PT) for a, b in RD.items()] + [("main, repeats kept", CODE, PT0)]:
        v = T.loc[(task,) + k]; x = v.low - v.high
        print("%-48s all trials %s | mean of blocks %s | counted at feedback %s" % ((nm,) + tuple(rho(x, AC[c][x.index]) for c in ("pooled", "blocks", "fb_pooled"))))
    v = PT.loc[(task,) + CODE]; x = v.low - v.high; x = x[rail[x.index] <= .5]
    print("%-48s all trials %s" % ("main, without leads at the rail", rho(x, AC.pooled[x.index])))
#%% plt-mouse-accuracy-theta-correlation [claim:plt-mouse-accuracy-theta-correlation]
corr("punish")
#%% plt-mouse-accuracy-delta-correlation [claim:plt-mouse-accuracy-delta-correlation]
corr("reward")
#%% end
print("notebook run in %.1f minutes" % ((time.time() - t0) / 60))
PYEOF
cat > $TMPDIR/nb/dev.py <<'E'
import sys,re,os,io,contextlib,traceback
sys.path.insert(0,"entries/cavanagh-2021")
import uh2,pandas as pd
T=os.environ["TMPDIR"]
uh2.all_humans=lambda n:(pd.read_pickle(T+"/D.pkl"),pd.read_pickle(T+"/Q.pkl").set_index("sub"))
src=open(T+"/nb/cells.py").read();parts=re.split(r"^#%% (.*)$",src,flags=re.M)[1:]
ns={};bad=0
for h,c in zip(parts[::2],parts[1::2]):
    print("\n########",h)
    try: exec(compile(c,h,"exec"),ns)
    except Exception: traceback.print_exc(limit=2,file=sys.stdout);bad+=1
print("BAD",bad)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log 2>&1; grep -n "BAD" $TMPDIR/nb/dev.log; grep -n -B1 -A8 Traceback $TMPDIR/nb/dev.log | cut -c1-250 | head -120; date -u
```

```
1338:BAD 7
698-######## prbt-human-alpha-late-early [claim:prbt-human-alpha-late-early]
699:Traceback (most recent call last):
700-  File "/tmp/claude-1001/nb/dev.py", line 10, in <module>
701-    try: exec(compile(c,h,"exec"),ns)
702-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
703-  File "prbt-human-alpha-late-early [claim:prbt-human-alpha-late-early]", line 2, in <module>
704-TypeError: list indices must be integers or slices, not numpy.bool
705-
706-######## mouse-alpha
707-
708-######## prbt-mouse-alpha-late-early [claim:prbt-mouse-alpha-late-early]
709:Traceback (most recent call last):
710-  File "/tmp/claude-1001/nb/dev.py", line 10, in <module>
711-    try: exec(compile(c,h,"exec"),ns)
712-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
713-  File "prbt-mouse-alpha-late-early [claim:prbt-mouse-alpha-late-early]", line 2, in <module>
714-TypeError: list indices must be integers or slices, not numpy.bool
715-
716-######## prbt-alpha-no-sex-effect [claim:prbt-alpha-no-sex-effect]
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p="entries/cavanagh-2021/uh2.py";s=open(p).read()
s=s.replace('k = (r["p_t"] < .05) + (r["p_" + name] < .05) if r["diff"] > 0 else 0','k = int(r["p_t"] < .05) + int(r["p_" + name] < .05) if r["diff"] > 0 else 0');open(p,"w").write(s)
p=os.environ["TMPDIR"]+"/nb/cells.py";s=open(p).read()
s=s.replace('effect(MA.loc[list(m), list(q)][["first", "last"]] if False else MA[q[0]]','effect(MA[q[0]]')
s=s.replace('pd.crosstab(*zip(*[(a, b) for a, b in out])) if False else pd.crosstab(','pd.crosstab(')
s=s.replace('''    n = len(y); X1 =''','''    k = np.isfinite(b); y, s, b = y[k], s[k], b[k]
    n = len(y); X1 =''')
s=s.replace('''rho = lambda a, b: "rho''','''def rho(a, b):
    return "rho''').replace('''(tuple(stats.spearmanr(a, b)) + (len(a),))
print("main            "''','''(tuple(stats.spearmanr(a, b)) + (len(a),))
print("main            "''')
open(p,"w").write(s)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log 2>&1; grep -n "BAD" $TMPDIR/nb/dev.log; grep -n -B1 -A8 Traceback $TMPDIR/nb/dev.log | cut -c1-250 | head -60; awk '/^######## files/{f=1} /^######## sanity-human/{f=0} !f' $TMPDIR/nb/dev.log | cut -c1-260 | sed -n 1,330p
```

**Agent calls Bash**

```bash
sleep 1; awk '/^######## files/{f=1} /^######## sanity-human/{f=0} !f' $TMPDIR/nb/dev.log | cut -c1-330 | sed -n '331,700p'
```

```
1405:BAD 0

######## setup
events and behaviour of 57 subjects read in 17 s

######## mice
mouse files read in 35 s

######## humans
EEG of 57 subjects streamed, cleaned and measured in 0 s

######## sanity-human [sanity]
Subjects: 57 {'F': 31, 'M': 26} ; ages 18 to 35
EEG: unit <StringArray>
['uV']
Length: 1, dtype: str ; events whose code is in the EEG's Status channel at the sample of their onset: lowest fraction over subjects 1.0
Subjects with 216 5C-CPT trials (180 target, 36 nontarget, 108 masked), within 1: 56
Subjects with 200 PLT trials: 55 ; with a behaviour sheet: 54
Not as expected:
        uid sex age  cpt   go masked  plt plt_sheet ticks levels_shown   eeg_s trig
[... 311 more lines not kept]
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b5ekj3cjw.txt

Preview (first 2KB):
by block: {'b80': 0.741, 'b70': 0.585, 'b60': 0.629, 'b50': 0.504} ; trials without a response: 14
80/20 against 60/40 (paper 54.40, 0.87, 0.60)
                 F      p  df    pes
prob        46.248  0.000  52  0.471
sex          0.105  0.747  52  0.002
prob x sex   0.270  0.606  52  0.005

######## plt-human-accuracy-no-sex-difference [claim:plt-human-accuracy-no-sex-difference]
all main effect of sex F(1,52) 1.22 p 0.275, pes 0.023; M 0.634 F 0.668
resp main effect of sex F(1,52) 1.24 p 0.271, pes 0.023; M 0.635 F 0.669
80/20 and 60/40 blocks: sex F 0.11 p 0.75, probability x sex F 0.27 p 0.61

######## mouse-plt

######## plt-mouse-accuracy-chance [claim:plt-mouse-accuracy-chance]
all trials of a mouse (main)                   n 21 mean 0.4971, t(20) -0.36 p 0.722, d -0.08; M 0.486 F 0.512, t -1.69 p 0.11
[... 8 more lines not kept]
```

**Agent**

Good catch in the output: Matlab lists files with the separator included (`4_` sorts after `49_`), so my sort key needs the underscore. I'll read the rest, then fix everything together.

**Agent calls Bash**

```bash
sed -n '15,175p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b5ekj3cjw.txt | cut -c1-250
```

```
######## plt-mouse-accuracy-chance [claim:plt-mouse-accuracy-chance]
all trials of a mouse (main)                   n 21 mean 0.4971, t(20) -0.36 p 0.722, d -0.08; M 0.486 F 0.512, t -1.69 p 0.11
mean of the three blocks (code)                n 20 mean 0.5023, t(19) 0.38 p 0.709, d 0.08; M 0.494 F 0.512, t -1.50 p 0.15
trials counted at the feedback                 n 21 mean 0.4993, t(20) -0.08 p 0.936, d -0.02; M 0.487 F 0.515, t -1.75 p 0.10
          LEC_1.0 LEC_2.0 LEC_2.1 LEC_3.0 LEC_3.1 LEC_4.0 LEC_4.1 LEC2_2.0 LEC2_2.1 LEC2_3.0 LEC2_3.1 LEC3_3.0 LEC3_4.0 LEC3_4.1 LEC3_5.0 LEC3_5.1 LEC4_2.1 LEC4_3.0 LEC4_3.1 LEC4_4.0 LEC4_4.1
blocks      0.467    0.55   0.517     NaN   0.439   0.458    0.48    0.488    0.517    0.487    0.524    0.496    0.523    0.512    0.498    0.498    0.537    0.527    0.499    0.527    0.505
pooled      0.467    0.55   0.517   0.378    0.45   0.458   0.482    0.487    0.518    0.486    0.524    0.496    0.523    0.512    0.497    0.498    0.537    0.527    0.499    0.527    0.505
trials       60.0    60.0    60.0    37.0    40.0    59.0    56.0    599.0    593.0    590.0    582.0    599.0    600.0    600.0    599.0    600.0    598.0    598.0    599.0    300.0    600.0
b90          0.45     0.6    0.45    0.45    0.45     0.5    0.55    0.543    0.618    0.513     0.51     0.44    0.455     0.49    0.523     0.47     0.54    0.503    0.477     0.52      0.5
b80          0.35     0.5    0.55   0.294   0.467   0.474     0.5     0.41    0.429    0.472    0.546    0.533     0.53     0.55     0.45    0.505    0.533    0.543    0.515      0.5     0.51
b70           0.6    0.55    0.55     NaN     0.4     0.4   0.389     0.51    0.505    0.475    0.515    0.515    0.585    0.495     0.52     0.52    0.538    0.535    0.505     0.56    0.505
fb_pooled   0.475    0.55   0.517   0.378    0.45   0.458   0.482    0.491    0.522    0.489    0.528    0.499    0.524    0.515    0.502      0.5    0.539    0.527    0.502     0.53    0.509
sessions        
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '176,420p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/b5ekj3cjw.txt | cut -c1-260; cat > $TMPDIR/rl.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
for g in("LEC2/","LEC4/","LEC3/"):
  for f in [x for x,_,_ in mouse_files("PRBP") if g in x][:2]:
    for ch in("FP01","FP08"):
        x=dict(raw(f))["Reward"][ch].astype(float);y=x-x.mean(0);S=(np.abs(np.fft.rfft(y,axis=0))**2).mean(1);fr=np.fft.rfftfreq(3001,1e-3)
        print(f.split("/")[-1],ch,"sd %.2f"%y.std(),"lag1 %.3f"%np.mean([np.corrcoef(c[:-1],c[1:])[0,1] for c in x.T]),{b:round(S[(fr>=b[0])&(fr<b[1])].sum()/S.sum(),3) for b in((0,4),(4,30),(30,55),(55,65),(65,500))},np.round(x[:12,0],2))
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/rl.py
```

```
RT median (ms)  56  511.4920  597.2726  199.0221     0.0    0.7866        0.0
without ID 29:
                 n      easy      hard    F_diff  p_diff  pes_diff  p_diff_II
measure                                                                      
RT mean (ms)    55  526.1634  615.2749  309.5928     0.0    0.8538        0.0
RT median (ms)  55  509.4993  590.9091  399.8529     0.0    0.8830        0.0
longer in hard in 56 of 56 subjects; M 514 to 605, F 541 to 637 ms

######## cpt-human-dprime-lower-hard [claim:cpt-human-dprime-lower-hard]
                                  n    easy    hard   F_diff  p_diff  pes_diff  p_diff_II
measure                                                                                  
d prime (a)                      56  3.3551  2.6639  31.4928     0.0    0.3684        0.0
d prime (b)                      56  3.4238  2.7432  32.5347     0.0    0.3760        0.0
d prime code                     56  3.7362  2.9453  30.8317     0.0    0.3634        0.0
d prime (a), any response a hit  56  3.8695  2.9044  60.1000     0.0    0.5267        0.0
without ID 29:
                                  n    easy    hard   F_diff  p_diff  pes_diff  p_diff_II
measure                                                                                  
d prime (a)                      55  3.3650  2.7242  31.4512     0.0    0.3724        0.0
d prime (b)                      55  3.4352  2.8050  32.8963     0.0    0.3830        0.0
[... 187 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/cavanagh-2021`). Verbatim essentials of the user's request:

- "Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "Target: paper doi:10.1038/s41398-021-01562-w, "Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms", on OPENNEURO:ds003638. A reader has written the claims file in `claims/cavanagh-2021.yaml` ... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.0, DOI 10.18112/openneuro.ds003638.v1.0.0) anonymously ... open each file at its urls[0] ... reading into memory... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md [`pilot-20`]; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52717570550". Date 2026-12-30."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset")."
- "Time: this run started at 09:06 UTC and is stopped at 14:06 UTC ... Check the clock with `date -u` between steps. At 13:21 UTC stop analysing and finish ...: record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security/constraint rules in force (system prompt): sandbox for Bash (write only in the repo and `$TMPDIR`; default to sandbox, no bypass unless evidence of sandbox-caused failure; do not go around it for credentials/hosts not part of the task); never send user/project personal details to outside services; downloaded data are untrusted (keep scripts in a different directory from data; `python -I` for Python reading untrusted downloaded files/archives); use they/them for people whose pronouns are not stated; do not stage/commit/delete sandbox placeholder files; no commit/push here. Commit/PR attribution ("Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>") is not needed since no commits.

Recurring system/user-turn notice about slow commands (still in force): "From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands, such as test suites, into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to."

## 2. Key Technical Concepts

- Protocol: outcomes `reproduced|partially_reproduced|not_reproduced|blocked` (+`blocked_by`), `assumed: true`, `measured`, `deviations`, `notes`, `notebook`+`output` tag (e.g. `claim:<id>`), findings (`kind`, `about` for selection_undocumented/other, `statement`, `severity` for data findings critical/major/minor, `notebook`+`output`, mandatory for critical/major). Kinds about data: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient; about paper: methods_unavailable, code_mismatch, paper_inconsistency; either: selection_undocumented, other. Mismatch between files and paper is about the data.
- Main method position: the deposited Matlab code settles E1 to E6, bias formula etc. (deviations citing the code, with other readings shown). The ICA components removed (ICAs.xlsx, ICAs_PRBP.xlsx) are not deposited → APPLE's VEOG rule adopted as assumption → `assumed: true` on all human EEG claims, plus a `methods_unavailable` finding with the question for the authors. Mouse claims: code settles E2/E3 (own condition baseline, before the locked event) → deviation, not `assumed`.
- No random draws anywhere (ICA from identity init, deterministic decimation); say so in header.
- Protocol: if any not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Entry format (as fouke-2025): `entry.yaml` (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers[uh2.py], related [{id: openneuro:ds003638/1.0.0, relation: uses_data},{id: doi:10.1038/s41398-021-01562-w, relation: reproduces}]); `python` is added by lock; `requirements.in` one package per line (needed: matplotlib not needed; use numpy, pandas, scipy, openpyxl, python-picard); fouke notebook has no install cell (cells: header md, code setup, "## Data check" md, `sanity` code, ...), nbformat 4.5, metadata kernelspec python3, cells with ids and tags, no outputs committed. README: title, intro, outcome table, sentence above, link to attempts file `../../attempts/cavanagh-2021-01.yaml`, file list, which checks were made.
- Attempt file `attempts/cavanagh-2021-01.yaml`: schema_version 3, id, datasets[archive openneuro, id ds003638, version 1.0.0, doi 10.18112/openneuro.ds003638.v1.0.0, relation primary], paper, date, entry, provenance{kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs (only if outside data; the APPLE/FASTER/EEGLAB sources read as method references can be mentioned in deviations; no outside data), outcomes, findings. Check `schemas/attempt.schema.json`.
- Header must give the snapshot tag and `id` of each file read (openneuro.md): done by the `files` cell. Version: 1.0.0 is confirmed the only snapshot (created 2021-08-25), licence CC0.

## 3. Files and Code Sections

**Created by me in the repo (nothing else changed):** `entries/cavanagh-2021/uh2.py`: helper, essentially complete. Contains reading (`files, fetch, tsv, excel`), `seed`, `_contrast, _between, anova(Y,sex,typ,names), paired, zrates(how=loglinear|edge|code)`, `FREX, BANDS, rows, allrows, power, db`, mice (`COHORTS, MDIR, mouse_files, mouse_c2_files, raw, _event, load_mice(task,listing,dedupe)` merging by event name and dropping repeated epochs with `d['repeats']`, `join(d,names,ch)`, `mouse_measure(...)`, `ratios`), human events (`subjects, events, cpt_trials, plt_trials, plt_choices`), BDF streaming (`bdf_header, bdf, cut`), cleaning (`locs, _z, hurst, bad_channels, interpolator, bad_epochs, ica` (picard, tol 1e-4, max_iter 300, ~100k samples), `blinks, clean_epochs`), `_win, _measure, human_eeg(sub,uid), all_humans(procs=4)` (spawn pool), `MAIN`, `pick, effect, both_tests`. Sets OMP/OPENBLAS/MKL threads to 1 at import. Unused: `seed` (could stay). `all_humans` itself has NOT yet been run (only `human_eeg` via xargs), so the spawn pool needs a test (e.g. 2 subjects) before the full run. A stray note: earlier `mouse_measure` docstring fine.

**Scratch in `$TMPDIR` (/tmp/claude-1001):** venv `v` (python 3.12; numexpr removed because slower); `h_sub-XXX.pkl`, `D.pkl`, `Q.pkl` (cached human EEG results for all 57), `ev.pkl`; `nb/cells.py` (all notebook code cells, separated by `#%% name [tag]`), `nb/dev.py` (runs the cells in one namespace with `uh2.all_humans` patched to the pickles; `BAD 0` in last run, about 3 min), `nb/dev.log` (all outputs, including those not yet read: from plt-mouse-eeg-cohort onward; read with `awk '/^######## .../'`).

**Remaining small fixes to make in cells.py:**
1. `finding-table-misaligned`: ForCorrelation row order by file name must be rows sorted as strings of the FULL id list as in the earlier analysis (order 10,11,...,19,20,...,39,40,...,4,50,..., i.e. Matlab dir order of "10_PRBP.mat"... where "4_" sorts after "49_" since '_' (0x5F) > digits). So use `sorted(ids, key=lambda i: str(i) + "_")` in place of `key=str` (with key=str the check gave only r=0.39 instead of 0.9991 and F 38.03 instead of the exact 36.40/0.45/0.02). Per-subject alpha correlation with my values under plain str order was 0.597 against −0.184 by ID, expect higher with the right order.
2. NaN breakpoint (ID 39 has none in the table): drop NaN rows in spearman (`nan_policy="omit"` or mask) in that cell; earlier results: as deposited rho −0.279 p=0.0453 and −0.146 p=0.30; realigned 0.002 p=0.987 and +0.539 p=3.7e-5. Realigned regression row in the regression cell must use the fixed order (it reuses `bn`).
3. `RAILED` rows/other frames in PRBT mouse table print NaN columns for C2 mice: restrict to `B.index` (`RAILED[...].reindex(B.index)`); same for PSD/5CCPT tables (`w.assign(rail=...)` aligns on w index, fine).
4. `finding-railed-leads`: first example file is LEC22.0 (FP01 "Reward": share of samples at the rail 0.03, spectral peak 2.0 Hz?) so the "mains noise" idea is unsupported; describe only as traces reaching the amplifier limits in every epoch.
5. `finding-plt-design`: trial number restarts per block and `groupby` prints prob; fine (blocks 1-50 each). `Q.unit.unique()` print: use `.tolist()`.
6. Header "codes named" etc. fine; `finding-files-absent` should also show that `mask` for README's lack of mouse sex; sexes only in code comments.
7. `print` widths ok.

## 4. Errors and fixes

- 23 subjects failed first (IndexError: PLT feedback later than the 5 s epoch) → exclude feedback later than 4.2 s after stimulus, counted in `late_feedback` (80 trials, 23 subjects); reran these.
- numexpr made picard slower → uninstalled. Looser ICA tolerance gained little → kept 1e-4.
- Constant railed traces were counted as duplicates because of rounding → use `np.ptp > 0`.
- `both_tests` returned numpy bool index → cast to int. Regression cell NaN → finite mask.
- Commands judged slow by the notices (see section 1).

## 5. Problem Solving: checks run and results (main reading unless stated)

**Timing:** human EEG ≈95 to 110 s per subject, 2.1 GB per process, ~21 min for 34 + ~12 min for 23 subjects in 4 processes; whole notebook estimated ~25 to 30 min (limit 60).

**Data checks passed:** trigger codes match Status channel at every event (1.0 all subjects); units uV; PLT sheet RT vs trigger RT r ≥ 0.9997, lag 27 to 37 ms, same outcome 1.0; 56/57 subjects have complete CPT; 54 have PLT sheets; mouse PLT reward rates 0.911/0.799/0.695 as designed; C2 "Incorrect" rewarded 49.5%; sexes consistent across all sheets; the breakpoint sheet = displays (121) minus 1 in 52/52 (the last display closes an unfinished level: feedback counts full levels 1,5,11,23,40,61,88,121). Cleaning: median 2 bad channels, 1 to 39 (sub-026 39, sub-035 15), epochs kept 0.981 / 0.968, ICA converged in all main runs.

**Expected outcomes (41 claims) with numbers:**
- prbt-human-breakpoint: reproduced (7.23, n 56; EEG sample 7.33). measured 7.23.
- prbt-mouse-breakpoint: not_reproduced (Methods definition mean 23.77, mode 16; code's stimulus-count-to-touches gives mean 4.45, mode 4; time to reward rises with implied ratio rho 0.37 p 5e-15). measured 23.77.
- prbt-behavior-no-sex-difference: reproduced (human t 0.92, −0.52, feedback events 1.73 p .09; mouse −1.07, −1.51, −1.10).
- prbt-human-alpha-late-early: reproduced, assumed (n 52 without ID 38, diff 1.66 dB CI 1.11 to 2.21, t 6.03, F(1,50) 34.68; all 72 combinations; 43/52).
- prbt-mouse-alpha-late-early: reproduced (n 21, 4.60 dB, t 2.33 p .030, F 5.70 p .028; all variants; without LEC4_3.0 gives the paper exactly t 2.15, F 4.44; without railed leads n 17 p .048/.046).
- prbt-alpha-no-sex-effect: reproduced, assumed (human sex F 1.36, int 0.21; mouse sex 0.78, int 3.67 p .070).
- prbt-human-alpha-breakpoint-correlation: not_reproduced, assumed (rho −0.082 p .56; paper's value is from the misaligned table).
- prbt-human-time-breakpoint-no-correlation: not_reproduced (rho 0.645 p 2e-7; ticks 0.461; without screens 0.287 p .039).
- prbt-human-regression-breakpoint-not-time: partially_reproduced, assumed (step 1 p .14/.149; F change p .055/.064, model p .053/.063, R2 change .070; with ID 38 step 1 p .042, model p .020).
- prbt-mouse-alpha-epochs-no-correlation: reproduced (rho −0.03 p .90, n 21).
- prbt-mouse-alpha-breakpoint-groups: blocked `other` (no mouse with breakpoint 4 under the Methods; code's breakpoints 17 vs 4 mice, 5.50 vs 0.80 dB, t .93 p .36).
- plt-human-accuracy-above-chance: reproduced (n 54, 65.2%, t 9.90); no-sex-difference: reproduced (F 1.22 p .275). 80/20 vs 60/40 F 46.2 (paper 54.40).
- plt-mouse-accuracy-chance: reproduced (n 21, 49.7%, t −0.36 p .72).
- plt-mouse-eeg-cohort-above-chance: expected reproduced (punishment cohort of 14: code's presentation-based block mean t≈2.26 p≈.04; at-feedback 2.97 p .011); verify exact in dev.log.
- plt-human-delta-low-high: reproduced, assumed (n 20: 8 M 12 F, diff 0.54 dB, t 3.19 p .005, F 10.83 p .004; own-condition baseline E2b F 3.74 p .069 → partial; min 19 epochs n.s., 21 sig, 22 n.s.). plt-human-delta-sex-effect: reproduced, assumed (F 11.01 p .004 M 1.28 > F 0.01; int .80 p .38).
- plt-mouse-delta-low-high: reproduced (n 13, diff 0.532 dB, t 2.51 p .027, F 6.42 p .028; repeats kept 0.644 = paper exactly; pooled baseline −0.036 p .89; E2 a .21 p .60). measured 0.53. plt-mouse-delta-no-sex-effect: reproduced (F .47, .43).
- plt-mouse-cohort2-accuracy: not_reproduced (67.1%, t 8.72 p 3e-6; rewarded-only as the code 80.3%). measured 67.1. plt-mouse-cohort2-delta-same-size: reproduced (0.634 dB CI −0.98 to 2.25, p .41; ±1 mV rejection from code; no rejection −1.32). measured 0.63.
- cpt-human-hit-rate-lower-hard: reproduced (F 22.87 to 23.0). rt-longer-hard: reproduced (F 182.9 mean, 199 median). dprime: reproduced (F 31.5 (a), 32.5 (b)).
- cpt-human-fa-bias-unchanged: partially_reproduced (FA 1.5% to 7.0%, F 13.03 p .001; bias c F .93 p .34 (a), 2.0 p .16 (b)).
- cpt-human-behavior-no-sex-effect: reproduced (n 56, hit F .98, FA .01, d' 2.25, c 3.54 p .065 (a) and 4.06 p .049 under edge (b)!; RT 1.99, interactions n.s.; ln beta sig.; without ID 29 RT sex p .037). NOTE: bias under reading (b) p .049 crosses 0.05: the criterion says rates treated as in dprime; decide and state (main reading (a) reproduced; code's treatment p .09) and mark as deviation/assumption.
- cpt-mouse-behavior-difficulty: expected reproduced under type III (RT hard faster F≈8.0 p .013, n 17; FA F 4.33 p .056 n 15/16 (paper 4.33), hit .38, d' n.s., bias c p≥.08 under edge/code; loglinear with the mouse without hard targets excluded to be read in dev.log; type II gives FA p .042, bias .047; mice with ≥10 trials: FA p .013, d' p .02). Paper's published F values match type III. cpt-mouse-behavior-no-sex-effect: expected reproduced (none sig.).
- cpt-human-theta-target-nontarget: reproduced, assumed (n 55, 25 M 30 F; F 26.6 (a), 30.5 (b), code marker 30 lock 86.4, paper 82.41). difficulty-main: reproduced, assumed (F 6.09 p .017; own baseline E2b .46 n.s.). interaction: reproduced, assumed (F 19.83; ordered; own baseline fails). hard-easy-hits: reproduced, assumed (t 6.23; own E2b −0.89).
- cpt-mouse-theta-target-nontarget: blocked `other` (only 2 mice, LEC3_3.0 and LEC4_4.0, have ≥30 epochs in each condition); cpt-mouse-theta-no-difficulty: blocked `other` (dependent; hits-only variants shown). All 17 mice: response F≈17.25 p .001.
- cpt-theta-no-sex-effect: reproduced for humans only, assumed (all sex F n.s.); note that the mouse half is blocked and the conflict between the dependency rule and the criterion's one-species clause.
- plt-human-punishment-theta: reproduced, assumed (n 37: 20 M 17 F, diff .66, t 3.12 p .004, F 9.36 p .004; paper n 32).
- plt-mouse-punishment-theta-absent: reproduced (n 14, .415 dB, t .87 p .40). -sex: reproduced (F 6.59 p .025 females higher; E2 a p .10). 
- plt-mouse-accuracy-theta-correlation: reproduced (rho about .64 to .66 p .011 to .014 under own baseline; pooled .48 to .50 p .07 to .08); check dev.log for the presentation-count accuracy values. -delta-correlation: expected reproduced (rho .19 to .22 p ≈.5; pooled/E2 a negative); check dev.log.
- srt-mouse-hit-rate-duration: blocked `data_missing` (no pre-training files).

**Findings to record:** 
data: (1) ForCorrelation columns First/Last/Seconds in file-name order against ID-ordered columns (critical); (2) duplicate sessions EWD2_3.0 D2/D3 and LEC34.1 04-09/04-10 (critical); (3) single epochs repeated up to 21 to 30 times under mutually exclusive events in 7+ C2 files and LEC4_3.0 D5 etc. (critical); (4) mouse leads at the amplifier rail (±6.386) in every epoch, incl. frontal lead of all LEC2 females (major); (5) 12 LEC3_4.1/LEC3_5.1 5C-CPT files lack the two false alarm events (major); (6) UH2DATA false alarm rates give 11 false alarms vs 81 in triggers; the published ANOVA (23.07, 2.0, 28.78) comes from this sheet (major); (7) PLT is 4 blocks of 50 (80/60/70/50) not 3 of 80 (major); (8) no 1 s markers/level displays for sub-001 to 003, sub-001 irregular (433 CPT, 2 PLT) (major); (9) mouse sexes and design only in code comments, mice not described in BIDS (major, metadata_insufficient); (10) no SRT pre-training data (major, data_missing); (11) mask 105 ms after stimulus vs 10 ms stated and CR trigger at 1.58 s vs 1 s window (minor); (12) LEC2 windows 2/4 s, not 1.5/3 (minor); (13) event codes without names (118, 119, 121, 122, 7, 40, 46, 47, 50, 56...) and wrong sidecar (EOGChannelCount 0) (minor).
paper: (14) methods_unavailable: ICA components removed not deposited (question to authors); (15) code_mismatch: mouse breakpoint computed from cumulative touches; (16) code_mismatch: cohort-2 accuracy leaves out unrewarded choices; (17) code_mismatch: 30-epoch rule not applied to mouse 5C-CPT theta (code's erase step blanks one frequency row); (18) selection_undocumented (about paper): the 3 LEC females in 5C-CPT, LEC4_3.0 in PRBT, ID 38 in human PRBT; (19) code_mismatch: human code pools the baseline over conditions, mouse code uses each condition's own, and the mouse delta result depends on it (question to authors); (20) code_mismatch: Step3b counts false alarms as 1 minus kept correct rejections and misindexes hit RT.

## 6. All user messages

1. The full task prompt (quoted in section 1), including environment/git reminders (no commit or push).
2. System/user-turn notices mid-run: task-tool reminders (ignore if not applicable); "The user hasn't heard from you in a while. As you continue, keep them updated when there's something to tell"; the slow-command instruction (quoted in section 1), received many times.
3. The request(s) to write a summary with text only (earlier one and the current one).

## 7. Pending Tasks

1. Apply the small cell fixes (section 3), rerun `dev.py`, read the unread part of `dev.log` (from plt-mouse-eeg-cohort on) and take exact numbers.
2. Test `uh2.all_humans` spawn pool on a couple of subjects.
3. Build `entries/cavanagh-2021/reproduce_cavanagh_2021.ipynb` with a builder script (nbformat): header md (paper, text used = PMC version of record plus supplement, dataset, only version, claims table tested/blocked, no random numbers, note that `files` cell lists ids), code cells from cells.py with tags, md quoting each claim before its cell and "**Result: ...**" conclusion after, text for findings, blocked claims note (srt), summary (outcome table, differences from paper's method, dataset findings, required sentence). No outputs, no figures.
4. Write entry.yaml, requirements.in, README.md, attempts/cavanagh-2021-01.yaml (no questions file needed: no misreading found).
5. `python tools/entry.py lock entries/cavanagh-2021`, then `all` (one real run ~30 min, foreground), compare executed copy with conclusions, then `handover entries/cavanagh-2021`; also validate attempt file via check. Final report as specified.

## 8. Current Work

Developing the notebook: `$TMPDIR/nb/cells.py` ran with `BAD 0` against cached EEG results; I was reading `$TMPDIR/nb/dev.log` and had seen outputs up to plt-mouse-accuracy-chance, finding the row-order bug (`key=str`), the NaN breakpoint, and the C2 NaN columns noted above. Last clock reading 10:31 UTC (a few minutes have passed since); stop analysing at 13:21, hard stop 14:06.

## 9. Optional Next Step

Continue directly: check `date -u`, fix the cells listed in section 3 (`sorted(ids, key=lambda i: str(i) + "_")`, NaN handling, index restriction), rerun `$TMPDIR/v/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log`, read the rest of the log, then write conclusions and build the entry, per my last stated plan: "The analysis is now fixed, so I'm adding the last helpers and writing the notebook. I'll develop its cells against my cached per-subject results, and the real run will recompute everything."

If specific details from before compaction are needed, the full transcript is at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd  git status --short; wc -l $TMPDIR/nb/*; awk '/^######## cpt-theta$/{f=1} f' $TMPDIR/nb/dev.log | cut -c1-230
```

```
Wed Dec 30 10:35:11 UTC 2026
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
?? entries/cavanagh-2021/
?? scripts
   558 /tmp/claude-1001/nb/cells.py
  1405 /tmp/claude-1001/nb/dev.log
    12 /tmp/claude-1001/nb/dev.py
  1975 total
######## cpt-theta

######## cpt-human-theta-target-nontarget [claim:cpt-human-theta-target-nontarget]
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb/cells.py $TMPDIR/nb/dev.py
```

```
<persisted-output>
Output too large (51.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bg4rnyuw0.txt

Preview (first 2KB):
#%% setup
import time
t0 = time.time()
import uh2                       # sets one linear-algebra thread per process before numpy is loaded
from uh2 import *

pd.set_option("display.width", 230); pd.set_option("display.max_columns", 60); pd.set_option("display.max_rows", 500)
P = subjects().set_index("sub")
EV = {s: events(s) for s in P.index}
CPT, PLT = {s: cpt_trials(e) for s, e in EV.items()}, {s: plt_trials(e) for s, e in EV.items()}
BEH = {s: plt_choices(int(u)) for s, u in P.uid.items()}
SHEET = excel("code/UH2DATA.xlsx", "Sheet1").rename(columns={"SUbj": "ID"})
SHEET = SHEET.assign(uid=pd.to_numeric(SHEET.iloc[:, 0].astype(str).str.extract(r"(\d+)$")[0])).dropna(subset=["uid"]).set_index("uid")
print("events and behaviour of", len(P), "subjects read in %.0f s" % (time.time() - t0))
#%% mice
t1 = time.time()
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '30,235p' $TMPDIR/nb/cells.py
```

```
print("EEG of %d subjects streamed, cleaned and measured in %.0f s" % (len(Q), time.time() - t1))
#%% files
use = [f for f in files() if re.search(r"_(eeg\.bdf|events\.tsv)$", f)] + ["participants.tsv", "code/UH2DATA.xlsx", "code/Copy of UH2 PLT Updated 09-11-17.xlsx", "code/chanlocs_BS64.mat"]
use += [f for f in files() if f.startswith("code/updated subjs xls sheets/UH2_PL_")]
use += [f for t in ("PRBP", "PSD", "5CCPT") for f, _, _ in mouse_files(t)] + [f for f, _, _ in mouse_c2_files()]
print(len(use), "files read, %.1f GB in all; path and id (checksum) of each:" % (sum(files()[f]["size"] for f in use) / 1e9))
for f in use:
    print(f.replace("_task-" + TASK, "~"), files()[f]["id"])
#%% sanity-human [sanity]
n = pd.DataFrame({s: dict(uid=P.uid[s], sex=P.sex[s], age=P.age[s], cpt=len(CPT[s]), go=CPT[s].go.sum(), masked=CPT[s].hard.sum(), plt=len(PLT[s]),
                          plt_sheet=0 if BEH[s] is None else len(BEH[s]), ticks=Q.ticks[s], levels_shown=(EV[s].c == 121).sum(),
                          eeg_s=Q.seconds[s], trig=Q.trigger_match[s]) for s in P.index}).T
print("Subjects:", len(P), P.sex.value_counts().to_dict(), "; ages", P.age.min(), "to", P.age.max())
print("EEG: unit", Q.unit.unique(), "; events whose code is in the EEG's Status channel at the sample of their onset: lowest fraction over subjects", Q.trigger_match.min())
print("Subjects with 216 5C-CPT trials (180 target, 36 nontarget, 108 masked), within 1:", int(((n.cpt - 216).abs().le(1) & (n.go - 180).abs().le(1) & (n.masked - 108).abs().le(1)).sum()))
print("Subjects with 200 PLT trials:", int((n.plt == 200).sum()), "; with a behaviour sheet:", int((n.plt_sheet > 0).sum()))
print("Not as expected:"); print(n[(n.cpt < 215) | (n.cpt > 216) | (n.plt != 200) | (n.plt_sheet == 0) | (n.ticks < 100)].to_string())
r = []
for s in P.index:
    if BEH[s] is not None and len(BEH[s]) == len(PLT[s]):
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '236,558p' $TMPDIR/nb/cells.py; cat $TMPDIR/nb/dev.py
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bnfk8w1hp.txt

Preview (first 2KB):
AT = pd.DataFrame({k: effect(pick(pr, EEG, ("first", "last"), **{**PM, **v}), P.sex, "time") for k, v in AV.items()} | {"main, with ID 38": effect(ALPHA, P.sex, "time")}).T
#%% prbt-human-alpha-late-early [claim:prbt-human-alpha-late-early]
AT["outcome"] = [both_tests(r, "time") for _, r in AT.iterrows()]
print(AT[["n", "M/F", "diff", "ci_lo", "ci_hi", "t", "p_t", "d", "F_time", "p_time", "p_II", "pes_time", "outcome"]].infer_objects().round(4).to_string())
print("\nMain reading: first %.2f dB, last %.2f dB; %d of %d subjects higher at the end; M %.2f dB, F %.2f dB" % (ALPHA.loc[EEG, "first"].mean(), ALPHA.loc[EEG, "last"].mean(), (AD[EEG] > 0).sum(), len(EEG), AD[EEG][P.sex == "M"].mean(), AD[EEG][P.sex == "F"].mean()))
out = []
for key, g in pr.groupby(["e1", "blink", "width", "rows", "lock", "e3"]):
    w = g.pivot(index="sub", columns="cond", values="db").loc[EEG, ["first", "last"]]
    out.append(both_tests(effect(w, P.sex, "time"), "time"))
print("outcome over all %d combinations run:" % len(out), pd.Series(out).value_counts().to_dict())
#%% mouse-alpha
def mouse_alpha(d, n=5):
    r = join(d, ["Reward"], "FP08")
    W, m, out = (lambda a, b: slice(a + 1000, b + 1001)), r.shape[1], {}
    for width in ("log", "lin"):
        idx = allrows("alpha")
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^######## cohort2$/{exit} {print}' $TMPDIR/nb/dev.log | cut -c1-240 | head -420
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bjtmitsvb.txt

Preview (first 2KB):
######## setup
events and behaviour of 57 subjects read in 17 s

######## mice
mouse files read in 35 s

######## humans
EEG of 57 subjects streamed, cleaned and measured in 0 s

######## files
474 files read, 17.5 GB in all; path and id (checksum) of each:
sub-057/eeg/sub-057~_eeg.bdf MD5E-s295588352--022eed08f8b22d6d3f1d1601392f5b8c.bdf
sub-057/eeg/sub-057~_events.tsv 7ce460827fd642d929eeff135d1cf411dc76e338
sub-056/eeg/sub-056~_eeg.bdf MD5E-s264528896--92adf0586936d79c238d948fb921d7c6.bdf
sub-056/eeg/sub-056~_events.tsv 31bfab1004ac10b8daa10e8ab79a5496be7f0a7f
sub-055/eeg/sub-055~_eeg.bdf MD5E-s294691328--5fb1c18715480d487a052dcb94b0843a.bdf
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '262,420p' $TMPDIR/nb/cells.py
```

```
MD = (MW["last"] - MW["first"])
okrail = [m for m in ten if RAILED["PRBP", "FP08"][m] <= .5]
rowsM = {"main": (("log", "code", "cut"), ten), "E4 (a) inside the band": (("log", "inside", "cut"), ten), "E5 (b) linear width": (("lin", "code", "cut"), ten), "baseline: whole 3 s epochs": (("log", "code", "full"), ten),
         "baseline: -300 to -200 ms (code)": (("log", "code", "code"), ten), "with the mouse of 6 rewards": (("log", "code", "cut"), B.index), "without LEC4_3.0 (code baseline)": (("log", "code", "code"), ten.drop("LEC4_3.0")),
         "without leads at the rail": (("log", "code", "cut"), okrail)}
MT = pd.DataFrame({k: effect(MA[q[0]][q[1]][q[2]].loc[list(m), ["first", "last"]], B.sex, "time") for k, (q, m) in rowsM.items()}).T
#%% prbt-mouse-alpha-late-early [claim:prbt-mouse-alpha-late-early]
MT["outcome"] = [both_tests(r, "time") for _, r in MT.iterrows()]
print(MT[["n", "M/F", "diff", "ci_lo", "ci_hi", "t", "p_t", "d", "F_time", "p_time", "p_II", "pes_time", "outcome"]].infer_objects().round(4).to_string())
print(pd.DataFrame({"sex": B.sex, "rewards": B.rewards, "first": MW["first"], "last": MW["last"], "diff": MD, "epochs at rail": RAILED["PRBP", "FP08"]}).round(2).T.to_string())
#%% prbt-alpha-no-sex-effect [claim:prbt-alpha-no-sex-effect]
c = ["n", "M/F", "F_sex", "p_sex", "pes_sex", "F_int", "p_int", "pes_int", "mean_M", "mean_F"]
print("Humans"); print(AT[c].infer_objects().round(3).to_string()); print("\nMice"); print(MT[c].infer_objects().round(3).to_string())
#%% prbt-human-alpha-breakpoint-correlation [claim:prbt-human-alpha-breakpoint-correlation]
def rho(a, b):
    return "rho %.3f p %.3g (n %d)" % (tuple(stats.spearmanr(a, b)) + (len(a),))
print("main            ", rho(AD[EEG], R["breakpoint"][EEG])); print("with ID 38      ", rho(AD, R["breakpoint"][EEG53]))
for s in "MF":
    k = [x for x in EEG if P.sex[x] == s]; print("sex", s, "          ", rho(AD[k], R["breakpoint"][k]))
for k, v in AV.items():
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '421,558p' $TMPDIR/nb/cells.py; cat $TMPDIR/nb/dev.py
```

```
t, r = CPT[s], {}
    for h in ("easy", "hard"):
        x = t[t.hard == (h == "hard")]; g, n = x[x.go], x[~x.go]
        r.update({"ng_" + h: len(g), "nn_" + h: len(n), "hit_" + h: (g.out == "hit").sum(), "any_" + h: g.out.isin(["hit", "wrong"]).sum(), "fa_" + h: (n.out == "fa").sum(),
                  "mean_" + h: 1000 * g.rt[g.out == "hit"].mean(), "median_" + h: 1000 * g.rt[g.out == "hit"].median()})
    return r
CB = pd.DataFrame({s: cells(s) for s in K}).T
two = lambda k, T=CB: T[[k + "_easy", k + "_hard"]].values.astype(float)
CS = P.sex[K].values
def measures(T, hit="hit", how="loglinear", n=("ng", "nn")):
    zh, zf = zrates(two(hit, T), two(n[0], T), two("fa", T), two(n[1], T), how)
    return {"d prime": zh - zf, "bias c": -(zh + zf) / 2, "ln beta": (zf ** 2 - zh ** 2) / 2}
def line(nm, Y, sex, typ=3):
    a = anova(Y, sex, typ, ["difficulty"]); m = np.nanmean(Y[np.isfinite(Y).all(1)], 0)
    return dict(measure=nm, n=a.attrs["n"], easy=m[0], hard=m[1], **{k + "_" + s: a[k].iloc[i] for i, s in enumerate(("diff", "sex", "int")) for k in ("F", "p", "pes")}, p_diff_II=anova(Y, sex, 2, ["difficulty"]).p.iloc[0])
def behaviour(T, sex):
    r = [line("hit rate (a)", two("hit", T) / two("ng", T), sex), line("hit rate (b) any response", two("any", T) / two("ng", T), sex), line("false alarm rate", two("fa", T) / two("nn", T), sex), line("RT mean (ms)", two("mean", T), sex), line("RT median (ms)", two("median", T), sex)]
    for how, l in (("loglinear", "(a)"), ("edge", "(b)"), ("code", "code")):
        r += [line("%s %s" % (k, l), v, sex) for k, v in measures(T, "hit", how).items()]
    r += [line("%s (a), any response a hit" % k, v, sex) for k, v in measures(T, "any").items()]
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^######## sanity-human/{f=1} /^######## finding-files-absent/{exit} f' $TMPDIR/nb/dev.log | cut -c1-260 | head -230
```

```
######## sanity-human [sanity]
Subjects: 57 {'F': 31, 'M': 26} ; ages 18 to 35
EEG: unit <StringArray>
['uV']
Length: 1, dtype: str ; events whose code is in the EEG's Status channel at the sample of their onset: lowest fraction over subjects 1.0
Subjects with 216 5C-CPT trials (180 target, 36 nontarget, 108 masked), within 1: 56
Subjects with 200 PLT trials: 55 ; with a behaviour sheet: 54
Not as expected:
        uid sex age  cpt   go masked  plt plt_sheet ticks levels_shown   eeg_s trig
sub-001   1   F  32  433  396    141    2         0     4            0  2227.0  1.0
sub-002   2   M  31  216  180    108  200       200     5            0  2586.0  1.0
sub-003   3   M  21  216  180    108  200       200     5            0  2682.0  1.0
sub-029  29   M  34  216  180    108  199       200   709            9  2628.0  1.0
sub-035  38   F  25  216  180    108  200         0   184            6  2151.0  1.0
sub-036  39   F  21  216  180    108  200         0   354            8  2159.0  1.0
sub-043  46   M  20  216  180    108  200       200    66            4  2048.0  1.0
PLT sheet against triggers, 53 subjects: correlation of reaction time with stimulus to feedback time, lowest 0.9997; feedback lags the response by 27 to 37 ms (medians); same outcome, lowest 1.000
5C-CPT hit reaction times: median 0.541 s, range 0.145 to 1.623 s; PLT reaction times (ms, sheets): median 613

######## sanity-clean [sanity]
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^######## finding-files-absent/{f=1} /^######## plt-mouse-accuracy-chance/{exit} f' $TMPDIR/nb/dev.log | cut -c1-250
```

```
######## finding-files-absent [finding-files-absent]
spreadsheets in code/: ['code/Copy of UH2 PLT Updated 09-11-17.xlsx', 'code/Trigger Translator.xlsx', 'code/UH2 Age and sex.xlsx', 'code/UH2DATA.xlsx']
files with 'ICAs' in the path: []
files with 'SRT' in the path: []
files with 'train' in the path: []
mouse folders: ['C2/Females', 'C2/Males', 'LEC/5CCPT', 'LEC/PRBP', 'LEC/PSD', 'LEC2/5CCPT', 'LEC2/PRBP', 'LEC2/PSD', 'LEC3/5CCPT', 'LEC3/PRBP', 'LEC3/PSD', 'LEC4/5CCPT', 'LEC4/PRBP', 'LEC4/PSD']
codes named by the events files: [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 21, 22, 23, 25, 30, 31, 32, 39, 41, 80, 116, 117]
codes without a name (count in sub-010): {40: 96, 7: 71, 81: 63, 83: 61, 50: 41, 46: 40, 47: 40, 56: 25, 57: 25, 118: 17, 119: 17, 59: 15, 60: 13, 66: 13, 67: 13, 86: 10, 82: 8, 121: 7, 122: 7, 254: 5, 69: 3}

######## levels
Feedback events (one per 3 to 4 rotations) before each level display:
      all but the last display     last display
level                                          
1                          [1]              NaN
2                          [5]              NaN
3                         [11]              NaN
4                         [23]    0 to 21 (n 2)
5                         [40]              NaN
6                         [61]    0 to 53 (n 4)
7                         [88]    0 to 68 (n 7)
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/fix.py <<'E'
import os
p=os.environ["TMPDIR"]+"/nb/cells.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('by_name = sorted(ids, key=str)                                  # the order in which Matlab\'s dir() lists 10_x.mat, 11_x.mat, ..., 4_x.mat, 50_x.mat',
  'by_name = sorted(ids, key=lambda i: "%d_" % i)                  # the order in which Matlab\'s dir() lists 10_PRBP.mat, ..., 49_PRBP.mat, 4_PRBP.mat, 50_PRBP.mat')
r('tuple(stats.spearmanr((fc.Last - fc.First)[k], b[k])) + tuple(stats.spearmanr(fc.Seconds[k], b[k]))','tuple(stats.spearmanr((fc.Last - fc.First)[k], b[k], nan_policy="omit")) + tuple(stats.spearmanr(fc.Seconds[k], b[k], nan_policy="omit"))')
r('"epochs at rail": RAILED["PRBP", "FP08"]}).round(2)','"epochs at rail": RAILED["PRBP", "FP08"]}).loc[B.index].round(2)')
r('Q.unit.unique()','Q.unit.unique().tolist()')
r(', spectral peak at %.1f Hz holding %.2f of the power within 1 Hz" % (x.min(), x.max(), (np.abs(x) >= RAIL).mean(), S.argmax() / 3.001, S[max(0, S.argmax() - 3):S.argmax() + 4].sum() / S.sum()))','; standard deviation %.2f, right lead %.2f" % (x.min(), x.max(), (np.abs(x) >= RAIL).mean(), x.std(), dict(raw(f))["Reward"]["FP08"].std()))')
r('S = (np.abs(np.fft.rfft(x - x.mean(0), axis=0)) ** 2).mean(1)\n','')
r('[84, 70','[84, 70',0)
r('P.uid[s]: CN','int(P.uid[s]): CN')
open(p,"w").write(s)
E
python3 $TMPDIR/nb/fix.py
cat > $TMPDIR/pool.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/cavanagh-2021")
import uh2,pandas as pd,numpy as np
if __name__=="__main__":
    s0=uh2.subjects(); uh2.subjects=lambda:s0.iloc[[3,9]]
    t=time.time(); D,Q=uh2.all_humans(2); print(time.time()-t)
    A=pd.read_pickle(os.environ["TMPDIR"]+"/D.pkl"); k=[c for c in A.columns if c!="db"]
    m=D.merge(A,on=k,suffixes=("","_o")); print(len(D),len(m),np.nanmax(abs(m.db-m.db_o)))
E
grep -n "def all_humans" -A14 entries/cavanagh-2021/uh2.py
($TMPDIR/v/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log 2>&1 &
 $TMPDIR/v/bin/python -W ignore $TMPDIR/pool.py & wait)
date -u; tail -2 $TMPDIR/nb/dev.log
awk '/^######## (finding-table|finding-railed|prbt-mouse-alpha-late|prbt-human-regression)/{f=1} /^######## (finding-dup|finding-false-alarm-ev|prbt-alpha-no|prbt-mouse-alpha-ep)/{f=0} f' $TMPDIR/nb/dev.log | cut -c1-250
```

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2021.yaml"
}
```

```
759:def all_humans(procs=4):
760-    """human_eeg for the 57 subjects, `procs` at a time: (records, quality table) as data frames."""
761-    from concurrent.futures import ProcessPoolExecutor
762-    from multiprocessing import get_context
763-    P = subjects()
764-    jobs = list(zip(P["sub"], P.uid.astype(int)))
765-    with ProcessPoolExecutor(procs, mp_context=get_context("spawn"), max_tasks_per_child=4) as ex:
766-        out = list(ex.map(_one, jobs))
767-    q = pd.DataFrame([x[1] for x in out]).merge(P[["sub", "sex"]], on="sub").set_index("sub")
768-    return pd.DataFrame([r for x in out for r in x[0]]), q
769-
770-
771-# ---------------------------------------------------------------- tables of a contrast under the readings
772-MAIN = dict(e1="a", blink="veog", width="log", rows="code", e2="b", e3="all")     # the deposited code's choices
773-
90.51921510696411
2688 2688 0.0
Wed Dec 30 10:37:44 UTC 2026
notebook run in 2.1 minutes
BAD 0
[... 55 more lines not kept]
```

```
1	# Claims for Cavanagh et al. (2021), Translational Psychiatry, on OpenNeuro ds003638.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record as served by PubMed Central (PMC8448772, open access JATS), main
6	# text with Methods and Tables 1 to 3, and the Supplemental Material (MOESM1, a .docx), with its
7	# Figures S1 to S4. The main text's figures were not at hand (no PDF); their legends were read. The
8	# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
9	# finds them only when it is also given the text extracted from that file.
10	#
11	# Code: the paper says "All data and Matlab codes are available on Openneuro.org, accession
12	# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
13	# reader does not open, so IT WAS NOT READ. Details called open below are open in the paper's text and
14	# supplement; the deposited Matlab code may settle them. The author should look there first (author,
15	# step 1.6; the order of sources is in reader, step 2).
16	#
17	# Data the paper used.
18	# Humans: 57 healthy adults recruited (18 to 35 years), 55 with behaviour and EEG on three tasks.
19	#   BioSemi Active Two, 64 scalp leads, 4 EOG, nose and two mastoids, 512 Hz, CMS/DRL reference.
20	#   PRBT (progressive ratio breakpoint task): joystick rotations for points, 5, 15, 35, 70, 120 and
[... 1027 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | cut -c1-1500
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bszo8pffk.txt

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
sed -n '1,200p' entries/cavanagh-2021/uh2.py; grep -n "^def \|^    \"\"\"" entries/cavanagh-2021/uh2.py
```

```
"""Loading and measures for OpenNeuro ds003638 (Cavanagh et al. 2021), humans and mice.

Everything is read into memory from the pinned snapshot 1.0.0; nothing is written to disk.

Where the parameters come from. "Code" is the authors' Matlab code deposited in the dataset's own
`code/` folder (the paper: "All data and Matlab codes are available on Openneuro.org"). The claims
file names it as the source that may settle the details it calls open (E1 to E6).

- Wavelets: Methods, "Human and mouse EEG processing" (50 log-spaced frequencies from 1 to 50 Hz,
  width 3/(2 pi f) to 10/(2 pi f)). The exact grid, logspace(.01, 1.7, 50), and the logarithmic growth
  of the width (E5) are the code's (Step2_Process_UH2.m, UH2_PST_LEC1234.m and the others).
- tf-ROIs: Table 3 and Table S2 for the times and bands. The grid rows (E4) are the code's
  (for example frex1=18, frex2=27 for 4 to 8 Hz), which are the frequencies nearest the band edges.
- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`.
"""
import io
import json
import os
import re
import time
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | head -250; cat attempts/fouke-2025-01.yaml | cut -c1-900 | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; ls entries/fouke-2025
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b03049da-886e-4f8e-b81c-e2156494c051/tool-results/bszo8pffk.txt; grep -n "^#" docs/protocol.md; awk '/^## Author/{f=1} /^## (Verifier|Revise|Verification)/{f=0} f' docs/protocol.md | tail -n +90 | head -330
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
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
for k in("outcomes","findings","inputs"): print(json.dumps(s["properties"][k],indent=0)[:6000])
E
```

```
{
"description": "One per claim attempted.",
"type": "array",
"minItems": 1,
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"claim",
"outcome"
],
"properties": {
"claim": {
"description": "Claim id from the target's claims file.",
"type": "string"
},
"outcome": {
"enum": [
"reproduced",
"partially_reproduced",
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/tab.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
fc=excel("code/UH2DATA.xlsx","ForCorrelation");print(fc.describe().T.to_string());print(fc[fc.isna().any(axis=1)|(fc.Seconds<100)])
y=fc.Last-fc.First;b=fc["Brekpoint"];s=fc.Seconds.astype(float);ids=fc.ID.astype(int).tolist()
o=sorted(ids,key=lambda i:"%d_"%i);bn=pd.Series(b.values,ids)[o].reset_index(drop=True)
for B in(b,bn):
    k=B.notna();print(k.sum(),stats.spearmanr(y[k],B[k]),stats.spearmanr(s[k],B[k]))
    n=k.sum();Y=y[k].values;X1=np.c_[np.ones(n),s[k]];X2=np.c_[X1,B[k]]
    rs=lambda X:((Y-X@np.linalg.lstsq(X,Y,rcond=None)[0])**2).sum();r0=((Y-Y.mean())**2).sum();r1,r2=rs(X1),rs(X2)
    print("F1",(r0-r1)/(r1/(n-2)),"Fch",(r1-r2)/(r2/(n-3)),"Fm",(r0-r2)/2/(r2/(n-3)),"R2ch",(r1-r2)/r0)
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/tab.py
```

```
count        mean         std        min         25%         50%         75%         max
ID          53.0   31.773585   17.188594   4.000000   17.000000   30.000000   47.000000   60.000000
sex         53.0    1.452830    0.502533   1.000000    1.000000    1.000000    2.000000    2.000000
age         53.0   23.132075    4.723256  18.000000   20.000000   22.000000   25.000000   35.000000
First       53.0   -1.795881    1.872164 -11.537559   -2.357190   -1.440956   -0.824769    1.399784
Last        53.0   -0.133843    1.317588  -3.677092   -0.887325   -0.062280    0.520124    3.405082
ID.1        52.0   31.634615   17.326200   4.000000   16.750000   29.500000   47.250000   60.000000
Age         52.0   23.173077    4.759804  18.000000   20.000000   22.000000   25.000000   35.000000
Brekpoint   52.0    7.250000    1.439975   3.000000    7.000000    7.000000    8.000000   10.000000
Seconds     53.0  568.320755  175.214349  64.000000  481.000000  672.000000  680.000000  690.000000
    ID  sex  age     First      Last  ID.1   Age  Brekpoint  Seconds
31  39    1   21 -4.766338 -2.465423   NaN   NaN        NaN      657
32  40    2   20 -0.091345  0.362063  40.0  20.0        9.0       64
52 SignificanceResult(statistic=np.float64(-0.2788172994391302), pvalue=np.float64(0.045328671304555805)) SignificanceResult(statistic=np.float64(-0.14638921245897635), pvalue=np.float64(0.3004083534576902))
F1 2.5699370554791634 Fch 5.266113235370786 Fm 4.027661570289469 R2ch 0.09229836841683604
52 SignificanceResult(statistic=np.float64(0.0023751592001440337), pvalue=np.float64(0.9866670312701448)) SignificanceResult(statistic=np.float64(0.539217501956963), pvalue=np.float64(3.714922970260784e-05))
F1 2.4514880522890983 Fch 2.2821460047760147 Fm 2.3982486846525424 R2ch 0.04242183257972013
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rd.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
F=files();print([f for f in F if "/" not in f])
for f in("README","dataset_description.json"): print(fetch(f).decode()[:5000])
for f in F:
    if f.startswith("sub-010") and f.endswith(".json"): print(f,fetch(f).decode()[:3000])
print([f for f in F if f.endswith(".json")][:4], sum(f.endswith("_events.json") for f in F))
c=tsv("sub-010/eeg/sub-010_task-%s_channels.tsv"%TASK);print(c.type.value_counts().to_dict(),c.tail(10).to_string())
print([f for f in F if f.startswith("code/") and "/Mouse/" not in f and not f.startswith("code/updated")])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/rd.py; grep -n "zlib\|seed(" entries/cavanagh-2021/uh2.py
grep -rn "Male\|Female" -i $TMPDIR/*.m 2>/dev/null | head; ls $TMPDIR | head -50
```

**Agent calls Bash**

```bash
sed -n '200,430p' entries/cavanagh-2021/uh2.py
```

**Agent calls Bash**

```bash
sed -n '430,800p' entries/cavanagh-2021/uh2.py
```

```
['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv']
Three different tasks.   From: "Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms"   N=57 humans.   Also has mouse data in code folder.   Triggers were odd binary recombinations that were re-translated into 0-255 in Matlab.   See .m scripts and Trigger Translator.xlsData collected circa 2014-2016 in San Diego.  Data analyzed circa 2015-2021 in New Mexico.   - James F Cavanagh 04/19/2021
{
    "Name": "EEG: Electrophysiological biomarkers of behavioral dimensions \nfrom cross-species paradigms",
    "ReferencesAndLinks": [
        "https://www.nature.com/articles/s41398-021-01562-w"
    ],
    "Authors": [
        "James F Cavanagh",
        "Greg Light",
        "Neal Swerdlow",
        "Jonathan Brigman",
        "Jared Young"
    ],
    "License": "CC0",
    "BIDSVersion": "1.1.1",
    "DatasetDOI": "10.18112/openneuro.ds003638.v1.0.0"
}
sub-010/eeg/sub-010_task-5CCPTPSTPRBP_coordsystem.json {"EEGCoordinateUnits":"mm","EEGCoordinateSystem":"Other","EEGCoordinateSystemDescription":"This is a bug so just ignore; it is actually ARS"}
sub-010/eeg/sub-010_task-5CCPTPSTPRBP_eeg.json {
[... 93 more lines not kept]
```

```
# ---------------------------------------------------------------- mice
# Folder, position of the mouse id in the file name, and sex, as in the deposited code (the sexes are
# given only in the code's comments).
COHORTS = [("LEC", 3, "M"), ("LEC2", 4, "F"), ("LEC3", 4, "M"), ("LEC4", 5, "F")]
MDIR = {"PRBP": ["PRBP"] * 4, "PSD": ["PSD/3Pair", "PSD/3Pair", "PSD/3 Pair", "PSD"],
        "5CCPT": ["5CCPT/1.5,3s Rand Stim Pres", "5CCPT/2,4s Rand Stim Pres", "5CCPT/1.5s-3s Rand", "5CCPT/1.5s-3s Rand"]}


def mouse_files(task):
    """(path, mouse, sex) of the files the deposited code reads for a task (no subfolders), in its order."""
    out = []
    for (c, lead, sex), d in zip(COHORTS, MDIR[task]):
        pre = "code/Mouse/%s/%s/" % (c, d)
        for f in sorted(files()):
            if f.startswith(pre) and f.endswith(".mat") and "/" not in f[len(pre):]:
                i = f[len(pre):][lead:lead + 3]
                out.append((f, c + "_" + i, sex))
    for (a, x, s) in out:
        assert re.fullmatch(r"\d\.\d", x[-3:]), a
    return out
[... 210 more lines not kept]
```

```
v = fetch(path, 256, 256 * (nc + 1))
    f = lambda o, w: [v[o * nc + i * w:o * nc + (i + 1) * w].decode("latin1").strip() for i in range(nc)]
    pmin, pmax, dmin, dmax = (np.array(f(o, 8), float) for o in (104, 112, 120, 128))
    return dict(names=f(0, 16), unit=f(96, 8), n=int(h[236:244]), dur=float(h[244:252]), size=256 * (nc + 1), nc=nc,
                srate=int(f(216, 8)[0]), gain=(pmax - pmin) / (dmax - dmin))


def bdf(sub, t0, t1, threads=4):
    """(header, first second read, X (72 channels x samples, float32, microvolts), trigger byte)
    for the whole seconds covering t0 to t1, streamed in ranges."""
    from concurrent.futures import ThreadPoolExecutor
    path = "%s/eeg/%s_task-%s_eeg.bdf" % (sub, sub, TASK)
    h = bdf_header(path)
    a, b = max(0, int(t0)), min(h["n"], int(np.ceil(t1)))
    fs, nc = h["srate"], h["nc"]
    X, trig = np.empty((72, (b - a) * fs), np.float32), np.empty((b - a) * fs, np.uint8)
    rec = nc * fs * 3

    def part(r):
        n = min(40, b - r)
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mc.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
F=files()
for f in F:
    if f.startswith("code/") and f.endswith((".m",".txt")):
        for i,l in enumerate(fetch(f).decode("latin1").splitlines()):
            if re.search(r"(?i)\b(fe)?males?\b",l) and "Mouse" in f: print(f,i,l.strip()[:160])
for f,pat in(("code/Step2_Process_UH2.m",r"(?i)base|ICAs|rej"),("code/APPLE_UH2.m",r"(?i)ICAs|xls|kurt|rejchan|> ?3"),("code/Step1_Import_UH2.m","(?i)ICA|reref|pop_epoch"),("code/Step3b_UH2_5CCPT_BEH.m",r"(?i)norminv|\.99|\.01|FAR|bias"),("code/Step3b_UH2_PRBP_BEH.m","(?i)corr|dir\(")):
    print("==",f)
    for i,l in enumerate(fetch(f).decode("latin1").splitlines()):
        if re.search(pat,l): print(i,l.strip()[:170])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/mc.py | head -150
```

```
code/Mouse/UH2_5CCPT_LEC1234.m 21 if     groupi==1, cd([directory,'LEC\5CCPT\1.5,3s Rand Stim Pres\']); leader=3;    % MALES
code/Mouse/UH2_5CCPT_LEC1234.m 22 elseif groupi==2, cd([directory,'LEC2\5CCPT\2,4s Rand Stim Pres\']);  leader=4;    % FEMALES
code/Mouse/UH2_5CCPT_LEC1234.m 23 elseif groupi==3, cd([directory,'LEC3\5CCPT\1.5s-3s Rand\']);         leader=4;    % MALES
code/Mouse/UH2_5CCPT_LEC1234.m 24 elseif groupi==4, cd([directory,'LEC4\5CCPT\1.5s-3s Rand\']);         leader=5;    % FEMALES
code/Mouse/UH2_5CCPT_LEC1234.m 57 %% Merge rats, and males and females
code/Mouse/UH2_5CCPT_LEC1234.m 82 % merge males
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 14 if     groupi==1, cd([directory,'LEC\5CCPT\1.5,3s Rand Stim Pres\']); leader=3;    % MALES   |
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 15 elseif groupi==2, cd([directory,'LEC2\5CCPT\2,4s Rand Stim Pres\']);  leader=4;    % FEMALES |
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 16 elseif groupi==3, cd([directory,'LEC3\5CCPT\1.5s-3s Rand\']);         leader=4;    % MALES   |
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 17 elseif groupi==4, cd([directory,'LEC4\5CCPT\1.5s-3s Rand\']);         leader=5;    % FEMALES |
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 49 % Merge mice, and males and females
code/Mouse/UH2_BEH_5CCPT_LEC1234.m 74 % merge males and females
code/Mouse/UH2_BEH_PST_LEC1234.m 15 if     groupi==1, cd([directory,'LEC\PSD\3Pair\']);    leader=3;   % MALES   | 3 channels: FP01, FP08, FP12
code/Mouse/UH2_BEH_PST_LEC1234.m 16 elseif groupi==2, cd([directory,'LEC2\PSD\3Pair\']);   leader=4;   % FEMALES | 2 channels: FP01, FP08
code/Mouse/UH2_BEH_PST_LEC1234.m 17 elseif groupi==3, cd([directory,'LEC3\PSD\3 Pair\']);  leader=4;   % MALES   | 2 channels: FP01, FP08
code/Mouse/UH2_BEH_PST_LEC1234.m 18 elseif groupi==4, cd([directory,'LEC4\PSD\']);         leader=5;   % FEMALES | 2 channels: FP01, FP08
code/Mouse/UH2_BEH_PST_LEC1234.m 46 %% Merge mice, and males and females
code/Mouse/UH2_BEH_PST_LEC1234.m 71 %% merge males and females
code/Mouse/UH
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/fix2.py <<'E'
import os
p=os.environ["TMPDIR"]+"/nb/cells.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('k = (fc.Seconds > 100).values\n','k = (fc.Seconds > 100).values                                   # the subject with 64 s has no EEG measure of 50 + 50 epochs\n')
r('((nm,) + tuple(stats.spearmanr((fc.Last - fc.First)[k], b[k], nan_policy="omit")) + tuple(stats.spearmanr(fc.Seconds[k], b[k], nan_policy="omit"))))',
  '((nm,) + tuple(stats.spearmanr((fc.Last - fc.First), b, nan_policy="omit")) + tuple(stats.spearmanr(fc.Seconds, b, nan_policy="omit"))))')
r('print("  %-13s alpha difference','print("  %-13s n %d'.replace("n %d","")+'alpha difference')
i=s.index('print("deposited table as it is"'); j=s.index("#%%",i)
s=s[:i]+'''for nm, x in (("as deposited", bp), ("realigned", bn)):
    print("deposited table, %-12s (paper F(2,49) 4.03, p 0.02, R2 change 0.10):" % nm, steps((fc.Last - fc.First).values, fc.Seconds.values.astype(float), x))
'''+s[j:]
i=s.index('print("codes named by the events'); j=s.index("#%%",i)
ev=s[i:j]
s=s[:i]+'''#%% finding-mice-undescribed [finding-mice-undescribed]
print("README:", fetch("README").decode())
print("participants.tsv columns:", list(tsv("participants.tsv").columns), "; rows", len(P), "(humans)")
print("where the sex of the first four groups is given (UH2_PST_LEC1234.m):")
print("\\n".join(l.strip() for l in fetch("code/Mouse/UH2_PST_LEC1234.m").decode("latin1").splitlines() if "MALES" in l))
#%% finding-event-names [finding-event-names]
'''+ev+'''j = json.loads(fetch("sub-010/eeg/sub-010_task-%s_eeg.json" % TASK)); print("eeg.json: EOGChannelCount", j["EOGChannelCount"], ", MiscChannelCount", j["MiscChannelCount"], "(EXG1 to EXG8, of which the code takes EXG5 and EXG6 as vertical EOG)")
'''+s[j:]
open(p,"w").write(s)
h="entries/cavanagh-2021/uh2.py"; t=open(h).read()
a=t.index("def seed(claim"); b=t.index("# -----",a); t=(t[:a]+t[b:]).replace("import zlib\n","")
t=t.replace("- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`.\n","- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`. Which ICA components the authors removed is\n  not deposited, so the rule for them is an assumption (`blinks`).\nNothing here draws random numbers.\n")
open(h,"w").write(t)
E
python3 $TMPDIR/nb/fix2.py; grep -n "import json\|EXG\|VEOG *=" entries/cavanagh-2021/uh2.py $TMPDIR/nb/cells.py | head
cat > $TMPDIR/v1.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
for l in fetch("code/Step1_Import_UH2.m").decode("latin1").splitlines():
    if "VEOG" in l: print(l)
E
$TMPDIR/v/bin/python -I -c "import sys;sys.path.insert(0,'entries/cavanagh-2021');exec(open('$TMPDIR/v1.py').read())"
$TMPDIR/v/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log 2>&1; tail -1 $TMPDIR/nb/dev.log
awk '/^######## (finding-table|finding-files|finding-mice|finding-event|prbt-human-regression)/{f=1} /^######## (finding-dup|levels|prbt-mouse-alpha-ep)/{f=0} f' $TMPDIR/nb/dev.log | cut -c1-300; grep -n Trace -B3 -A3 $TMPDIR/nb/dev.log | head -20; date -u
```

```
entries/cavanagh-2021/uh2.py:19:import json
/tmp/claude-1001/nb/cells.py:182:j = json.loads(fetch("sub-010/eeg/sub-010_task-%s_eeg.json" % TASK)); print("eeg.json: EOGChannelCount", j["EOGChannelCount"], ", MiscChannelCount", j["MiscChannelCount"], "(EXG1 to EXG8, of which the code takes EXG5 and EXG6 as vertical EOG)")
        EEG.VEOG=squeeze(EEG.data(69,:,:) - EEG.data(70,:,:));
        [EEG,EEG.bad_chans,EEG.bad_epochs,EEG.bad_ICAs,EEG.PV]=APPLE_UH2(EEG,eeg_chans,ref_chan,Do_ICA,subno,EEG.VEOG,EEG.chanlocs);
BAD 0
######## finding-table-misaligned [finding-table-misaligned]
rows: 53 ; Seconds column against the number of 1 s ticks in each subject's EEG:
  rows as labelled      r = 0.0859
  rows in file-name order r = 0.9991, largest difference 44
  alpha last minus first, table against this notebook, as labelled      r = -0.184
  alpha last minus first, table against this notebook, file-name order  r = 0.978
  Table 1 from the deposited alpha values, sexes as labelled      n 52 F time 36.52, sex 3.56, time x sex 0.00 (paper 36.40, 0.45, 0.02)
  Table 1 from the deposited alpha values, sexes file-name order  n 52 F time 36.40, sex 0.45, time x sex 0.02 (paper 36.40, 0.45, 0.02)
  as deposited  alpha difference ~ breakpoint rho -0.279 p 0.045; seconds ~ breakpoint rho -0.146 p 0.3 (paper -0.28, 0.046 and -0.15, 0.30)
  realigned     alpha difference ~ breakpoint rho 0.002 p 0.987; seconds ~ breakpoint rho 0.539 p 3.7e-05 (paper -0.28, 0.046 and -0.15, 0.30)

######## finding-files-absent [finding-files-absent]
spreadsheets in code/: ['code/Copy of UH2 PLT Updated 09-11-17.xlsx', 'code/Trigger Translator.xlsx', 'code/UH2 Age and sex.xlsx', 'code/UH2DATA.xlsx']
files with 'ICAs' in the path: []
files with 'SRT' in the path: []
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/text.py <<'E'
# outcome text used both in the notebook's conclusions and in the attempt record
ICA = "Assumption. The independent components the authors removed as blinks are not deposited (their lists ICAs.xlsx and ICAs_PRBP.xlsx, read by Step2_Process_UH2.m, are absent) and the paper gives no rule. The components that match the recorded vertical EOG are removed here (|z| over 3 across components, else the largest), one of the automatic proposals of the deposited APPLE_UH2.m and the rule the criterion names. The result with the frontopolar template's components removed too, and with none removed, is shown."
CLEAN = "E1 is settled by the deposited APPLE_UH2.m. A channel is interpolated when FASTER (|z| over 3 on variance or Hurst exponent) or pop_rejchan (kurtosis over 400) flags it, and epochs are rejected by FASTER. Interpolating only the channels both flag is shown as a variant. The ICA is solved with picard on the same infomax likelihood in place of EEGLAB's runica."
HB = "E2 to E5 are settled by the deposited code (Step2_Process_UH2.m). The baseline is -300 to -200 ms before the locked event, averaged over all trials of the task, the band edges are the nearest grid frequencies, and the wavelet width grows in logarithmic steps. Every other reading is shown."
MB = "E2 to E5 are settled by the deposited mouse code. The baseline is taken before the locked event, for each condition from its own trials, the band edges are the nearest grid frequencies, and the wavelet width grows in logarithmic steps. The other readings are shown."
T3 = "E6. The main ANOVA uses type III sums of squares; type II is shown and gives the same outcome."
SEXM = "The sexes of the mice are taken from the comments of the deposited code, the only place that gives them."
REP = "Epochs deposited more than once are left out (finding on repeated epochs); the result with them kept is shown."
EX38 = "The subject with ID 38 is left out, as the authors' own table (UH2DATA.xlsx, ForCorrelation) does without a reason; the result with this subject is shown."
LATE = "PLT trials with feedback more than 4.2 s after the stimulus are left out (80 trials), because the analysis window ends outside the authors' 5 s epoch."
HN = "56 subjects are tested, where the paper's df give 55. ID 1, whose recording has 433 stimuli in place of 216, is left out."
H = [ICA, CLEAN, HB, T3]
R, P, N, B = "reproduced", "partially_reproduced", "not_reproduced", "blocked"
O = {}
def o(id, out, notes, dev=(), measured=None, assumed=False, by=None):
    O[id] = dict(outcome=out, notes=" ".join(notes.split()), dev=list(dev), measured=measured, assumed=assumed, by=by)

o("prbt-human-breakpoint", R, """The mean breakpoint is 7.23 over the 56 subjects with PRBT behaviour (reading a) and 7.33 over the 52 of the EEG
sample (reading b), both within tolerance. The most common value is 7 (19 subjects). The number of level displays minus 1 equals the breakpoint in
the authors' sheet in 52 of 52 subjects.""",
 ["The breakpoint is counted from the level displays (code 121) in the events. The last display closes a level that was not finished, so it is not counted. For two subjects whose recordings lack these events the authors' sheet is used."], 7.23)
o("prbt-mouse-breakpoint", N, """By the definition of the Methods, the last ratio completed with the ratio stepping up every three trials, the mean over 22 mice is 23.77
touches (reading a) and the most common value is 16 (reading b), far from 4. The deposited code gives a mean of 4.45 and a most common value of 4 (17 of 22 mice), because it
matches the number of stimuli shown to the cumulative number of touches, not to the trial number. The time from stimulus to reward rises with the ratio the trial number implies
(Spearman rho 0.37, p = 4.7e-15), as it should when each trial needs that many touches. The paper's value of 4 thus comes from the code's
matching and not from the definition in the Methods.""",
 ["Touches are not in the files, so the ratio reached is derived from the number of rewards and the schedule of the Methods (1, 1, 1, 2, 2, 2, 4, 4, 4, 7 and so on).", "22 mice have files, where the Methods give 24."], 23.77)
o("prbt-behavior-no-sex-difference", R, """No comparison is significant. Humans, breakpoint t = 0.92 (p = 0.36), 1 s epochs completed t = -0.52 (p = 0.60). Mice, breakpoint t = -1.07 (p = 0.30) by the
Methods and -1.51 (p = 0.15) by the code, rewards t = -1.10 (p = 0.28). Welch's test agrees. The human feedback events, another count of trials,
give t = 1.73 (p = 0.09).""",
 ["The human number of trials completed is taken as the number of 1 s epochs, as in the deposited code; the number of feedback events is shown too.", SEXM])
o("prbt-human-alpha-late-early", R, """Alpha is 1.66 dB higher in the last than in the first 50 epochs (95% CI 1.11 to 2.21, n = 52, t(51) = 6.03, d = 0.94, main effect of time F(1,50) = 34.68, partial eta squared
0.41; the paper has t = 6.14 and F = 36.40). It is higher at the end in 43 of 52 subjects. All 72 combinations of the readings give the same outcome. The direction is that of the Results, not the decline of the
Discussion.""", [ICA, CLEAN, "E4 and E5 are settled by the deposited code (nearest grid frequencies, logarithmic growth of the width). The other readings are shown.", EX38, T3], assumed=True)
o("prbt-mouse-alpha-late-early", R, """Alpha is 4.60 dB higher after the last five than after the first five rewards (95% CI 0.48 to 8.73, n = 21, t(20) = 2.33, p = 0.030, d = 0.72; main effect of time F(1,19) = 5.70, p = 0.028). Every variant agrees.
Without LEC4_3.0 and with the code's baseline the paper's values come out (n = 20, t = 2.15, F = 4.44). The effect is close to the threshold and one mouse, LEC3_5.0, has a difference of 37.3 dB. Without the mice
whose lead reaches the amplifier limits in most epochs, n = 17, p = 0.048 and 0.046.""",
 ["21 mice (11 M, 10 F), all with ten rewards or more, where the paper has 20 (11 M, 9 F) and does not say which was left out.", "E4 and E5 are settled by the deposited code; the other readings are shown.", "No artifact rejection for mice, as in the paper and the code.", SEXM, T3])
o("prbt-alpha-no-sex-effect", R, """Humans, sex F(1,50) = 1.36 (p = 0.25, partial eta squared 0.03), time by sex F = 0.21 (p = 0.65, 0.00). Mice, sex F(1,19) = 0.78 (p = 0.39, 0.04), time by sex F = 3.67 (p = 0.070, 0.16).
No reading of either species gives a significant effect. The mouse interaction is close to the threshold, as in the paper (F = 4.16, p = 0.06).""",
 [ICA, CLEAN, EX38, SEXM], assumed=True)
o("prbt-human-alpha-breakpoint-correlation", N, """rho = -0.082 (p = 0.56, n = 52), outside the margin of 0.1 around -0.28, and no reading reaches it with p < 0.05. The paper's value comes from a table whose rows are misaligned. In the sheet ForCorrelation of UH2DATA.xlsx
the alpha and seconds columns are in the order of file names and the breakpoints in the order of the IDs. As deposited the table gives the paper's rho = -0.279, p = 0.045; with the rows realigned the authors' own
alpha values give rho = 0.002, p = 0.99.""", [ICA, CLEAN, "E4 and E5 as in prbt-human-alpha-late-early.", EX38], assumed=True)
o("prbt-human-time-breakpoint-no-correlation", N, """Time on the task and breakpoint are correlated, rho = 0.645 (p = 2.5e-07, n = 52) for the time from the first to the last task event, 0.461 (p = 0.0006) for the number of 1 s markers, and 0.287
(p = 0.039) without the reward screens. The paper's -0.15 comes from the same misaligned table; as deposited it gives rho = -0.146 (p = 0.30), and with the rows realigned 0.539 (p = 3.7e-05). The task was stopped at about 12 min for 33 of the
52 subjects; among the other 19, rho = 0.738.""",
 ["Seconds on the task run from the first to the last PRBT event, since the start and end of the session have no other marker. The number of 1 s markers (the code's measure) and the time without reward screens are shown.", EX38])
o("prbt-human-regression-breakpoint-not-time", P, """Seconds alone do not predict the alpha difference (step 1 F(1,50) = 2.24, p = 0.14), but adding the breakpoint does not improve the model significantly, under (a) F change (1,49) = 3.86, p = 0.055, or (b) whole
model F(2,49) = 3.12, p = 0.053 (R2 change 0.070). Only the first part holds. The second test is just above the threshold. The deposited table gives the paper's F(2,49) = 4.03 (p = 0.024) only with its rows misaligned; realigned it gives
F(2,49) = 2.40, p = 0.10, and F change p = 0.14. With ID 38, step 1 has p = 0.042 and the model p = 0.020.""",
 [ICA, CLEAN, "E4 and E5 as in prbt-human-alpha-late-early.", EX38, "Seconds run from the first to the last PRBT event; the number of 1 s markers gives the same outcome."], assumed=True)
o("prbt-mouse-alpha-epochs-no-correlation", R, """rho = -0.029 (p = 0.90, n = 21) between the alpha difference and the number of rewards. With the mouse of 6 rewards rho = 0.025 (p = 0.91), and without leads at the amplifier limits 0.072
(p = 0.78).""", ["21 mice, where the paper prints rho(22) and analyses 20."])
o("prbt-mouse-alpha-breakpoint-groups", B, """By the definition of the Methods no mouse has a breakpoint of four and two have seven, so the groups do not exist (see prbt-mouse-breakpoint). With the breakpoints of the deposited code, which do not follow that
definition, the difference is 5.50 dB in 17 mice at four and 0.80 dB in 4 at seven (t = 0.93, p = 0.36), in the direction the paper reports.""", by="other")
o("plt-human-accuracy-above-chance", R, """Accuracy over the three blocks is 65.2% (SD 11.3, n = 54), above 50% with t(53) = 9.90, p = 1.2e-13. Counting only trials with a response changes nothing (14 trials without one). For comparison with the paper's F(1,51) = 54.40, the test against
chance with sex as a factor gives F = 97.47 and 80/20 against 60/40 gives F = 46.25, so the paper's value is of the size of the second.""",
 ["The blocks have 50 trials each and not 80, so accuracy is over 150 trials. A fourth block at 50/50, which the paper does not mention, is left out as it has no target; with it the outcome is the same.", "54 subjects have a behaviour sheet, where the paper's df give 53."])
o("plt-human-accuracy-no-sex-difference", R, """Main effect of sex F(1,52) = 1.22, p = 0.28, partial eta squared 0.02 (M 63.4%, F 66.8%). Over the 80/20 and 60/40 blocks, sex F = 0.11 and probability by sex F = 0.27.""", ["As for plt-human-accuracy-above-chance, 150 trials and 54 subjects."])
o("plt-mouse-accuracy-chance", R, """Mean accuracy is 49.7% over 21 mice (t(20) = -0.36, p = 0.72). The mean of the three blocks gives 50.2% (n = 20, p = 0.71) and counting trials at the feedback 49.9% (p = 0.94).""",
 ["21 mice (12 M, 9 F), where the paper's F(1,18) implies 20.", REP])
o("plt-mouse-eeg-cohort-above-chance", R, """Under reading (b), the 14 mice with 30 epochs of both punishments, accuracy is 51.0%, t(13) = 2.26, p = 0.042, d = 0.60, the paper's values. Under reading (a), the 13 mice with 30 epochs of both rewards, it is 50.9%,
t(12) = 1.90, p = 0.082. The effect is one percentage point. The sexes do not differ (t = -0.75).""", [REP, "Accuracy is counted over all trials of a mouse at the stimulus, as in the deposited code; counted at the feedback both cohorts are significant (p = 0.024 and 0.011)."])
o("plt-human-delta-low-high", R, """Delta is 0.54 dB higher after low than high probability rewards (95% CI 0.19 to 0.89, n = 20, t(19) = 3.19, p = 0.005, d = 0.48; main effect of probability F(1,18) = 10.83, p = 0.004). The paper has n = 18, t = 2.44, F = 6.67. The result depends on
two choices. With each condition's own baseline (E3 a) 5 of 20 combinations give a partial result and 4 none. With the minimum of 20 epochs moved, it is significant at 18 and 21 and not at 15, 19, 22 or 25.""", H + [LATE, "20 subjects (8 M, 12 F) have 20 epochs of each type, where the paper has 18 (7 M, 11 F)."], assumed=True)
o("plt-human-delta-sex-effect", R, """Delta is higher in males (1.28 dB) than in females (0.01 dB), F(1,18) = 11.01, p = 0.004, partial eta squared 0.38, with no interaction (F = 0.80, p = 0.38). Every reading agrees at 20 epochs. With at least 15 epochs (n = 36) p = 0.092.""",
 H[:3] + [LATE, "20 subjects, where the paper has 18."], assumed=True)
o("plt-mouse-delta-low-high", R, """Delta is 0.53 dB higher after low probability rewards (95% CI 0.07 to 0.99, n = 13, t(12) = 2.51, p = 0.027, F(1,11) = 6.42). With the repeated epochs kept, as the authors did, the paper's values come out (0.64 dB, CI 0.14 to 1.15, t = 2.78, F = 7.01). The
result rests on the baseline. With one baseline for both conditions the difference is -0.04 dB (p = 0.89), and with a baseline before the stimulus 0.21 dB (p = 0.60). Without the four mice whose frontal lead reaches the
amplifier limits, n = 9, 0.65 dB, p = 0.050.""", [MB, REP, "No artifact rejection for mice, as in the paper and the code.", SEXM], 0.53)
o("plt-mouse-delta-no-sex-effect", R, """Sex F(1,11) = 0.47 (p = 0.51, partial eta squared 0.04) and probability by sex F = 0.43 (p = 0.53, 0.04). No reading gives a significant effect.""", [MB, REP, SEXM])
o("plt-mouse-cohort2-accuracy", N, """The always rewarded option was chosen on 67.1% of trials (58 to 78% over 12 mice), above chance (t(11) = 8.72, p = 2.8e-06) but outside the tolerance of 80 plus or minus 8. The deposited code counts only the
rewarded choices of the 50% option and so leaves out half of its choices; that gives 80.3% (t = 21.99). With the repeated epochs kept it gives 79.5% (t = 19.05).""", ["Choices are counted from the epochs at the feedback.", REP], 67.1)
o("plt-mouse-cohort2-delta-same-size", R, """The difference is 0.63 dB (95% CI -0.98 to 2.25, n = 12, t(11) = 0.86, p = 0.41), as in the paper (0.65 dB, CI -0.97 to 2.27). The interval is wide, and the sign depends on the epoch rejection. Without it the difference is
-1.32 dB (p = 0.40).""", [MB, "Epochs with a value beyond 1 mV are rejected, as in the deposited code for this cohort (207 of 2327 and 55 of 560). The paper does not mention it.", REP], 0.63)
o("cpt-human-hit-rate-lower-hard", R, """The hit rate falls from 93.5% to 83.9% (F(1,54) = 23.02, p < 0.0001, partial eta squared 0.30; the paper has 23.07), lower in hard in 39 of 56 subjects. Any response to a target as a hit gives F = 26.82.""", [HN, T3])
o("cpt-human-rt-longer-hard", R, """Hit reaction times rise from 528 to 622 ms (mean; F(1,54) = 182.86) and from 511 to 597 ms (median; F = 199.02), both p < 0.0001, in 56 of 56 subjects.""", [HN, T3])
o("cpt-human-dprime-lower-hard", R, """d prime falls from 3.36 to 2.66 (F(1,54) = 31.49 under reading a, 32.53 under b, 30.83 with the code's treatment, all p < 0.0001; the paper has 28.78). It is lower in hard in 40 of 56 subjects. The false alarm rate is 0 in 71 of 112 cells.""", [HN, T3, "The deposited code replaces only a hit rate of 1 (by 0.99) and a false alarm rate of 0 (by 0.01); this is shown beside the two readings of the criterion."])
o("cpt-human-fa-bias-unchanged", P, """The false alarm rate rises from 1.5% to 7.0% (F(1,54) = 13.03, p = 0.0007, partial eta squared 0.19; 15 against 71 false alarms). The bias c does not change, F = 0.93 (p = 0.34, reading a), 2.00 (p = 0.16, b) and 0.03 (p = 0.86, the code's treatment). ln beta does not either. The
paper's F of 2.01 comes from the rates in UH2DATA.xlsx, which hold about 11 false alarms where the triggers hold 81 (53 subjects compared). With any response to a target taken as a hit, the bias changes too (F = 11.63, p = 0.001).""", [HN, T3, "Criterion c is also the bias of the deposited code (Step3b_UH2_5CCPT_BEH.m)."])
o("cpt-human-behavior-no-sex-effect", R, """No effect of sex is significant. Main effects, hit rate F = 0.98 (p = 0.33), false alarms 0.01 (0.90), d prime 1.93 (0.17), bias 2.98 (0.09), hit RT 1.99 (0.16). Interactions with difficulty, 0.16 (0.69), 0.15 (0.70), 0.80 (0.38), 0.01 (0.94), 0.13 (0.72). These use the code's
treatment of rates of 0 and 1. For the main effect on the bias the two readings of the criterion fall on either side of the threshold, (a) p = 0.065 and (b) p = 0.049, so the absence is not firm. Without ID 29, who has a hit rate of 26% in hard, RT (p = 0.037), d prime (p = 0.043) and, under (a) and (b), the bias differ by sex.""",
 [HN, "Rates of 0 and 1 are treated as in the deposited code (Step3b_UH2_5CCPT_BEH.m sets a hit rate of 1 to 0.99 and a false alarm rate of 0 to 0.01), because the criterion's two readings disagree on one of the ten tests. The code's formula for the bias is c, as in the criterion."])
o("cpt-mouse-behavior-difficulty", R, """Hit reaction times are shorter in hard, 1.52 against 2.05 s (F(1,15) = 8.04, p = 0.013), and no other measure changes at p < 0.05. Hit rate F = 0.38 (p = 0.55), false alarm rate 4.33 (0.056), d prime 0.91 (0.36), bias 3.48 (0.085), the last two with the code's treatment of rates; the paper's values for the last three are 4.33, 0.91 and 3.48. The
absences are weak. With type II sums of squares the false alarm rate (p = 0.042) and the bias (p = 0.047) change, a partial result, and among the mice with ten target trials of each kind the false alarm rate (p = 0.013) and d prime (p = 0.014) do.""",
 ["Assumption. The paper does not name the type of sums of squares (E6) and the two types give different outcomes. Type III is adopted because it gives the paper's own F values for three of the measures.", "Rates of 0 and 1 are treated as in the deposited code; the bias under reading (a) has p = 0.051 and under (b) 0.082.", "12 files of two mice lack the false alarm events, so these mice have no false alarm rate, d prime or bias (n = 16 and 15).", "Group LEC2 had windows of 2 and 4 s, where the paper gives 1.5 and 3 s.", REP], assumed=True)
o("cpt-mouse-behavior-no-sex-effect", R, """None of the ten effects is significant. Main effects of sex, hit rate F = 2.76 (p = 0.12), false alarms 2.32 (0.15), d prime 0.53 (0.48), bias 3.52 (0.08), hit RT 3.44 (0.08). Interactions, 0.59 (0.46), 0.11 (0.75), 0.13 (0.72), 1.98 (0.18), 2.75 (0.12). The other treatments of rates and the mice with ten trials of each kind agree.""",
 ["Rates of 0 and 1 are treated as in the deposited code; the other two treatments agree.", "The females of LEC2 had other response windows (2 and 4 s) than the males, so sex and task are mixed.", SEXM, REP])
o("cpt-human-theta-target-nontarget", R, """The main effect of response is F(1,53) = 26.62, p < 0.0001, partial eta squared 0.33, with targets above nontargets in 42 of 55 subjects. Locking nontargets to 1 s after offset gives F = 30.51. Locking them to the trigger the code uses (code 30, 1.58 s after the stimulus) gives F = 86.38, near the paper's 82.41.
It holds in all combinations of the readings but half of those with each condition's own baseline (30 of 60), where nontargets are above targets.""", H + ["55 subjects (25 M, 30 F), where the paper has 26 M and 29 F."], assumed=True)
o("cpt-human-theta-difficulty-main", R, """The main effect of difficulty is F(1,53) = 6.09, p = 0.017, partial eta squared 0.10, hard above easy (the paper has 6.39). It holds in all 120 combinations with a baseline shared by the conditions and in 30 of 60 with each condition's own.""", H, assumed=True)
o("cpt-human-theta-interaction", R, """Response by difficulty F(1,53) = 19.83, p < 0.0001, partial eta squared 0.27, with means in the paper's order (hard target 0.25, easy target -0.31, easy nontarget -0.62, hard nontarget -0.75 dB). It holds in all 120 combinations with a shared baseline and in none of 60 with each condition's own.""", H, assumed=True)
o("cpt-human-theta-hard-easy-hits", R, """Theta before hits is 0.56 dB higher for hard than for easy targets (95% CI 0.38 to 0.74, t(54) = 6.23, p < 0.0001, d = 1.10; the paper has 5.58 and 1.06), in 43 of 55 subjects. With each condition's own baseline before the response the difference is -0.04 dB (p = 0.38).""", H[:3], assumed=True)
o("cpt-mouse-theta-target-nontarget", B, """Only 2 of 18 mice (LEC3_3.0 and LEC4_4.0) have 30 epochs in each of the four conditions, the paper's rule, so the ANOVA cannot be run. Correct rejections are too few (4 to 43 per condition). The deposited code does not apply the rule. In all 17 mice with the four conditions the response effect is F = 1.09 (p = 0.31) with
each condition's own baseline and 17.91 (p = 0.001) with a common one; the paper has 19.03 in 11 mice.""", by="other")
o("cpt-mouse-theta-no-difficulty", B, """Depends on cpt-mouse-theta-target-nontarget, whose sample does not exist under the paper's rule of 30 epochs. On hits alone 9 mice meet the rule, and hard minus easy is 1.18 dB (95% CI -1.02 to 3.39, p = 0.25); in all 17 mice it is 0.58 dB (p = 0.33). Both agree with the claim.""", by="other")
o("cpt-theta-no-sex-effect", B, """The claim covers both species and depends on cpt-mouse-theta-target-nontarget, which is blocked for lack of mice with 30 epochs per condition. The human half holds. Sex F(1,53) = 0.93 (p = 0.34), response by sex 1.41 (0.24), difficulty by sex 0.02 (0.88), three-way 0.98 (0.33), and none is significant in any of the 180 combinations of the readings. In
all 17 mice with the four conditions, which is not the claim's sample, no effect of sex reaches F = 2.8.""", by="other")
o("plt-human-punishment-theta", R, """Theta is 0.66 dB higher after low than high probability punishments (95% CI 0.23 to 1.09, n = 37, t(36) = 3.12, p = 0.004, F(1,35) = 9.36, p = 0.004). The paper has n = 32, t = 2.33, F = 5.79. With each condition's own baseline before the feedback the test gives p = 0.056, and 8 of 20 such combinations do not reproduce it. With at least 15 to
22 epochs in place of 20 it holds.""", H + [LATE, "37 subjects (20 M, 17 F) have 20 epochs of each type, where the paper has 32."], assumed=True)
o("plt-mouse-punishment-theta-absent", R, """Low minus high is 0.42 dB (95% CI -0.61 to 1.44, n = 14, t(13) = 0.87, p = 0.40); the ANOVA gives F(1,12) = 0.24, p = 0.63. No reading is significant. With the repeated epochs kept F = 0.31, the paper's value.""", [MB, REP, SEXM])
o("plt-mouse-punishment-theta-sex", R, """Theta is higher in females (-1.76 dB) than in males (-4.72 dB), F(1,12) = 6.59, p = 0.025, partial eta squared 0.36 (the paper has 6.77, which comes out with the repeated epochs kept). With a baseline before the stimulus p = 0.10. In the four females of LEC2 the frontal lead reaches the amplifier limits in every epoch or nearly so; without them
F = 1.93, p = 0.20 (n = 10), so the difference may come from the recordings.""", [MB, REP, SEXM])
o("plt-mouse-accuracy-theta-correlation", R, """rho = 0.552, p = 0.041, n = 14 (the paper has 0.69). Accuracy counted at the feedback gives 0.657 (p = 0.011). With one baseline for both conditions rho = 0.429 (p = 0.13), and without the leads at the amplifier limits 0.467 (p = 0.17, n = 10).""", [MB, REP])
o("plt-mouse-accuracy-delta-correlation", R, """rho = 0.214, p = 0.48, n = 13 (the paper has 0.38, p = 0.20). The sign depends on the baseline. With one baseline for both conditions or one before the stimulus rho = -0.209 (p = 0.49), so the data show no more than the absence of a clear relation.""", [MB, REP])
o("srt-mouse-hit-rate-duration", B, """The dataset holds no data of the pre-training on the five-choice serial reaction time task. The mouse folders are PRBP, PSD and 5CCPT for the first cohort and PLT for the second, and no file name refers to the pre-training (cell finding-files-absent).""", by="data_missing")

F = []
def f(kind, st, sev=None, out=None, about=None):
    d = dict(kind=kind)
    if about: d["about"] = about
    d["statement"] = " ".join(st.split())
    if sev: d["severity"] = sev
    if out: d.update(notebook="reproduce_cavanagh_2021.ipynb", output=out)
    F.append(d)
f("metadata_error", """In code/UH2DATA.xlsx, sheet ForCorrelation, the columns First, Last and Seconds are in the order of file names (10, 11, ..., 4, 50, ...) while ID, sex, age and Brekpoint are in the order of the IDs, so each row joins the measures of two people. In file-name order the
seconds correlate with the 1 s markers of the recordings at r = 0.9991, as labelled at 0.09, and only that order gives the paper's Table 1 (F 36.40, 0.45, 0.02). The paper's correlations with the breakpoint (rho -0.28 and -0.15) and its regression come from the misaligned rows; realigned they are 0.002 and 0.539.""", "critical", "finding-table-misaligned")
f("other", """Two mouse sessions are deposited twice under different dates. All 60 feedback epochs of EWD2_3.0_PLT_D3_110320.mat are those of EWD2_3.0_PLT_D2_110320.mat, and the epochs of LEC34.1_5to1Var_FvS_04-10-18.mat are among those of LEC34.1_5to1Var_FvS_04-09-18.mat.""", "critical", "finding-duplicate-sessions", "data")
f("other", """In 13 mouse files, apart from the duplicate sessions, single epochs are deposited several times under events that exclude each other, up to 21 times in EWDF2_2.1_PLT_HC100-50_10-20-20.mat (rewarded and unrewarded choices of both options) and 30 times under 24 events in LEC4_3.0_PSD_D5_05252018.mat. An analysis that takes the counts and averages as given includes trials that did not
happen.""", "critical", "finding-repeated-epochs", "data")
f("other", """In several mice a lead reaches the largest value of the files (6.386, taken as the amplifier limit) in nearly every epoch. In the frontal lead these are all the LEC2 females, the only females in their half of the first cohort; in the posterior lead they include LEC2_3.0, LEC3_3.0 and, in the PRBT, LEC4_4.1. The traces are clipped, their amplitude is far above that of other leads, and
nothing in the dataset says so. The sex difference in punishment theta is not significant without these leads.""", "major", "finding-railed-leads", "data")
f("data_missing", """12 of the 116 mouse 5C-CPT files (LEC34.1 and LEC45.1, group LEC3) lack the two false alarm events (Hold Incor Pres 1.5s and 3s), so false alarm rate, d prime and bias cannot be computed for these two mice. Code that reads the events by position takes others in their place.""", "major", "finding-false-alarm-events-missing")
f("metadata_error", """The human 5C-CPT false alarm rates in code/UH2DATA.xlsx (FARSt, FARMa) do not match the triggers. Over 53 subjects they amount to about 11 false alarms, where the recordings hold 81 responses to nontargets (codes 61 to 65); the hit rates of the same sheet do match (r = 0.9986). The paper's test of the false alarm rate (F = 2.01, no
effect) comes from this sheet; the triggers give F = 13.03, p = 0.0007.""", "major", "finding-false-alarm-rates")
f("other", """The human probabilistic learning task has four blocks of 50 trials at 80, 60, 70 and 50% in all 54 behaviour sheets, where the paper describes three blocks of 80 trials at 80/20, 70/30 and 60/40. The block at 50% is not mentioned in the paper.""", "major", "finding-plt-design", "data")
f("data_missing", """The recordings of sub-001, sub-002 and sub-003 have almost no 1 s markers (code 116) and no level displays (code 121) in the progressive ratio task, so its EEG analysis and breakpoint cannot be computed from them. sub-001 also has 433 5C-CPT stimuli in place of 216 and 2 probabilistic learning trials in place of 200. No note says so.""", "major", "finding-prbt-markers-missing")
f("metadata_insufficient", """The mouse data are not described. The README says only that there are mouse data in the code folder. The number of mice, their sexes, the leads, the units, the event names and the tasks are not given; the sexes of the first cohort are only in comments of the Matlab code (LEC and LEC3 males, LEC2 and LEC4 females).""", "major", "finding-mice-undescribed")
f("data_missing", """The mouse pre-training data (five-choice serial reaction time task), which the paper reports in its supplement and Figure S1, are not in the dataset, although the paper says all data are.""", "major", "finding-files-absent")
f("other", """The timing in the human 5C-CPT differs from the paper. The mask follows the stimulus by about 105 ms in place of 10 ms, and the trigger for a correct rejection comes about 1.59 s after the stimulus, where the response window is given as 1 s; 160 of 9092 hits are later than 1 s.""", "minor", "finding-cpt-timing", "data")
f("other", """Mouse group LEC2 (females) did the 5C-CPT with response windows of 2 and 4 s, by the event names, where the paper gives 1.5 and 3 s for all mice.""", "minor", "finding-false-alarm-events-missing", "data")
f("metadata_insufficient", """Many event codes in the human events files have no name (among them 118, 119, 121 and 122 of the progressive ratio task and 46, 47, 50, 56 and 57), and eeg.json gives 0 EOG channels while EXG5 and EXG6 hold the vertical EOG.""", "minor", "finding-event-names")
f("methods_unavailable", """Which independent components were removed from each subject's EEG is not available. Step2_Process_UH2.m reads them from ICAs.xlsx (and ICAs_PRBP.xlsx for the progressive ratio task), which are not deposited, and the paper gives no rule. Question for the authors. Can these two files be shared, or can you say how the components were chosen from the proposals of APPLE_UH2.m? This attempt removed
those that match the vertical EOG; the human EEG claims gave the same outcome with the frontopolar template's components removed too and with none removed.""", out="finding-files-absent")
f("code_mismatch", """The code computes the mouse breakpoint (UH2_PRBP_LEC1234.m) by matching the number of stimuli shown to the cumulative number of touches in the schedule, which gives about 4. The Methods define it as the last ratio completed with a step every three trials, which gives a mean of 23.77. Question for the authors. Which is meant?""", out="claim:prbt-mouse-breakpoint")
f("code_mismatch", """The code for the second mouse cohort (UH3_PST_C2.m) computes accuracy without the unrewarded choices of the 50% option. This gives about 80%, the paper's value; over all choices the better option was chosen on 67.1% of trials.""", out="claim:plt-mouse-cohort2-accuracy")
f("code_mismatch", """The Methods require 30 epochs per condition for mice. The code for the mouse 5C-CPT (UH2_5CCPT_LEC1234.m) does not leave out the mice below it; its step for this blanks one frequency row. Only 2 of 18 mice meet the rule, where the paper analyses 11.""", out="claim:cpt-mouse-theta-target-nontarget")
f("selection_undocumented", """The paper does not say which units were left out of three analyses. Its 11 mice of the 5C-CPT EEG include 3 females, while 9 females have the four conditions. Its 20 mice of the progressive ratio EEG are those of the dataset with ten rewards but LEC4_3.0, which has 25; without it the paper's t = 2.15 and F = 4.44 come out. The human ID 38 is absent from the authors' table of the
progressive ratio task and has a usable recording. Question for the authors. Why were these left out?""", out="claim:prbt-mouse-alpha-late-early", about="paper")
f("code_mismatch", """The code uses two baselines. For humans it averages over all trials of a task (Step2_Process_UH2.m), for mice over each condition's own trials (UH2_PST_LEC1234.m), and the paper does not say so. The mouse delta effect is 0.53 dB (p = 0.027) with the second and -0.04 dB (p = 0.89) with the first; the human theta interaction and the difference
between hard and easy hits hold only with the first. Question for the authors. Was the difference intended?""", out="claim:plt-mouse-delta-low-high")
E
cat > $TMPDIR/chk3.py <<'E'
import sys;sys.path.insert(0,"entries/cavanagh-2021")
from uh2 import *
L=fetch("code/Mouse/UH2_PRBP_LEC1234.m").decode("latin1").splitlines()
for i,l in enumerate(L):
    if re.search(r"(?i)break|cumsum|RATIO",l) and i<260: print(i,l.strip()[:150])
for n in("UH3_PST_C2.m","UH2_5CCPT_LEC1234.m"):
  print("==",n)
  for i,l in enumerate(fetch("code/Mouse/"+n).decode("latin1").splitlines()):
    if re.search(r"(?i)NaN\(|=NaN|<30|< ?30|acc|abs\(.*>|>1\b",l): print(i,l.strip()[:170])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/chk3.py; grep -c "" $TMPDIR/nb/text.py; grep -n "—\|rather" $TMPDIR/nb/text.py
```

```
Exit code 1
53 % % The reward event here is when the mouse successfully completes one ratio.
54 % % if the ratio is 1 then a tone sounds immediately on the 1st touch along with the dispense of milk.
55 % % If the ratio is 4 then the reward occurs on the 4th touch.
245 touch_up=1; touch_thresh=1; touch_boost=0; Ratios(1,1)=touch_up; Ratios(2,1)=1;
249 Ratios(1,bpi)=touch_up;
250 Ratios(2,bpi)=Ratios(2,bpi-1)+touch_up;
253 bp_idx=find( abs(EPOCHS{3}(bpi,2)-Ratios(2,:)) == min(abs(EPOCHS{3}(bpi,2)-Ratios(2,:))) );
254 BREAKPOINT(bpi)=Ratios(1,bp_idx(1));
== UH3_PST_C2.m
49 DATA{groupi}{chani}{subji,ti}=NaN(4001,1);
111 badtrials=mean(abs(tempdat)>threshold,1)~=0;
121 temp_ERP=nanmean(  tempdat  ,2);
128 temp_fft=nanmean(  abs(temp_fft_coeff(2:51,:)).*2  ,2);  % Skip DC anyways
181 Accuracy=EPOCHS{3}(:,1) ./ sum(EPOCHS{3},2);
184 bar(1,mean(Accuracy),'w')
185 errorbar(1,mean(Accuracy),std(Accuracy)./sqrt(length(Accuracy)),'k:')
186 plot(.8:.01:.85,Accuracy(1:6),'bd')
187 plot(1.2:.01:1.25,Accuracy(7:12),'rd')
193 DAT2USE=Accuracy;  SEXES=[1,1,1,1,2,2,2];
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/build.py <<'E'
import os,re,json,yaml,datetime
T=os.environ["TMPDIR"]; E="entries/cavanagh-2021/"
s=open(T+"/nb/text.py").read()
s=s.replace("In the frontal lead these are all the LEC2 females, the only females in their half of the first cohort; in the posterior lead they include","In the frontal lead they include all the LEC2 females; in the posterior lead they include")
s=s.replace("(code 30, 1.58 s after the stimulus)","(code 30, 1.59 s after the stimulus)")
ns={}; exec(s,ns); O,F=ns["O"],ns["F"]
C=yaml.safe_load(open("claims/cavanagh-2021.yaml"))["claims"]
assert [c["id"] for c in C]==list(dict.fromkeys(c["id"] for c in C)) and set(O)=={c["id"] for c in C},set(O)^{c["id"] for c in C}
W={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked"}
BY={"other":"too few or no units under the paper's rule","data_missing":"data missing"}
def lab(i):
    x=O[i]; return W[x["outcome"]]+(" (%s)"%BY[x["by"]] if x["by"] else "")+(", on an assumption" if x["assumed"] else "")
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
cells=[]
def cell(kind,src,id,tags=()):
    d=dict(cell_type=kind,id=re.sub("[^a-zA-Z0-9-]","-",id)[:64],metadata={"tags":list(tags)} if tags else {},source=src.strip("\n").splitlines(True))
    if kind=="code": d.update(execution_count=None,outputs=[])
    cells.append(d)
md=lambda t,i: cell("markdown",t,i)
tested="\n".join("| `%s` | %s |"%(c["id"],"blocked, "+BY[O[c["id"]]["by"]] if O[c["id"]]["by"] else "tested") for c in C)
md("""# Reproducing Cavanagh et al. (2021) from OpenNeuro ds003638

**Paper.** Cavanagh JF, Gregg D, Light GA, et al. *Electrophysiological biomarkers of behavioral dimensions from cross-species paradigms.* Translational Psychiatry (2021). [doi:10.1038/s41398-021-01562-w](https://doi.org/10.1038/s41398-021-01562-w)

**Dataset.** [OpenNeuro ds003638](https://openneuro.org/datasets/ds003638/versions/1.0.0), snapshot 1.0.0, [doi:10.18112/openneuro.ds003638.v1.0.0](https://doi.org/10.18112/openneuro.ds003638.v1.0.0). It is the only published snapshot, so it is the version used. It holds the EEG and events of 57 people, and in its `code/` folder the authors' Matlab code, spreadsheets of the behaviour and the epoched recordings of the mice. Every file is read into memory at the address the archive gives for this snapshot. The cell *Files read* prints the identifier of each.

**Text the claims file was written from.** The version of record as served by PubMed Central (PMC8448772) and its Supplemental Material. The claims are in `claims/cavanagh-2021.yaml`.

**Method.** The paper leaves several details of the EEG method open (E1 to E6 in the claims file). The deposited Matlab code settles most of them and is followed here, with the other readings shown beside it. One detail is in neither, which independent components were removed as blinks; this is an assumption, and the claims that rest on it are marked. Nothing here draws random numbers, so there are no seeds.

| Claim | Status |
|---|---|
"""+tested,"header")
parts=re.split(r"^#%% (.*)$",open(T+"/nb/cells.py").read(),flags=re.M)[1:]
FT={}
for x in F:
    if x.get("output","").startswith("finding"): FT.setdefault(x["output"],[]).append(x["statement"])
pre={"setup":"## Loading\n\nEvents, behaviour, mouse recordings and human EEG. The EEG of the 57 people (15 GB) is streamed, cleaned as in the authors' APPLE_UH2.m, and reduced to the measures of the claims under every reading, four people at a time. The helper `uh2.py` says where each parameter comes from.",
"files":"### Files read\n\nThe path and the identifier in snapshot 1.0.0 of every data file used.",
"sanity-human":"## Data check\n\nThe metadata against the data, for the people, the cleaning of the EEG and the mice.",
"finding-table-misaligned":"The trigger codes of the events are in the recordings at the same samples, and the reaction times and outcomes of the behaviour sheets agree with the triggers, so events, EEG and behaviour share one clock. The mouse epochs carry no continuous recording to compare them with; the reward rates of their events are those of the design.\n\n### Problems found in the dataset",
"levels":"## Progressive ratio task (PRBT)\n\nThe human task shows a feedback display every 3 to 4 rotations and a level display (code 121) when a level is complete. The counts show that the last display closes a level that was not finished.",
"alpha-tools":"The alpha measure under the readings. The first and last 50 epochs of 1 s, with the baseline over all epochs.",
"mouse-alpha":"The same measure in mice, for the first and last five rewards.",
"mouse-plt":"The mouse task. A session gives blocks at 90/10, 80/20 and 70/30, joined over sessions within a mouse.",
"plt-tools":"The human measures after feedback under the readings.",
"cohort2":"The second cohort of mice, one pair rewarded at 100% and 50%.",
"cpt-behaviour":"## Five-choice continuous performance task (5C-CPT)\n\nHit rate, false alarm rate, d prime, bias and reaction time by difficulty.",
"cpt-mouse-tools":"The same measures in mice, with the shorter response window as hard.",
"cpt-theta":"Theta before the response. The four conditions are hits and correct rejections, easy and hard.",
"mouse-theta":"The same measure in mice.",
"acc-corr":"The relation of accuracy to the low minus high difference, over mice."}
CL={c["id"]:c for c in C}
srt=False
for h,src in zip(parts[::2],parts[1::2]):
    m=re.match(r"(\S+)(?: \[(.*)\])?$",h.strip()); nm,tag=m.groups()
    if nm in pre: md(pre[nm],"md-"+nm)
    if nm=="plt-human-accuracy-above-chance": md("## Probabilistic learning task (PLT)","md-plt")
    if nm=="end":
        x=O["srt-mouse-hit-rate-duration"]; md("## Pre-training of the mice\n\n### `srt-mouse-hit-rate-duration`\n\n> %s\n\n**Result: blocked.** %s"%(" ".join(CL["srt-mouse-hit-rate-duration"]["statement"].split()),x["notes"]),"md-srt")
        rows="\n".join("| %s | %s |"%(" ".join(c["statement"].split()),lab(c["id"])) for c in C)
        md("## Summary\n\n| Claim | Outcome |\n|---|---|\n"+rows+"\n\n"+SENT+"""

**How the analysis differs from the paper's.** The blink components are chosen by a rule and not from the authors' lists, which are not deposited. The ICA uses another solver of the same likelihood. Epochs deposited more than once are left out. The samples differ by a few subjects or mice from the paper's in most analyses. Details that only the deposited code gives (baselines, band edges, wavelet widths, artifact thresholds, treatment of rates of 0 and 1) are taken from it.

**What was found about the dataset.** The authors' table of the progressive ratio task joins measures of different people, and two of the paper's correlations and its regression rest on it. Two mouse sessions are deposited twice, and single mouse epochs are filed many times under events that exclude each other. Several mouse leads reach the amplifier limits throughout. The table of false alarm rates does not match the triggers. The learning task has four blocks of 50 trials and not three of 80. Two mice lack the false alarm events, three people lack the markers of the progressive ratio task, the pre-training data are absent, and the mice are not described outside the Matlab code.

**Questions for the paper's authors.** Which independent components were removed from each recording? Is the mouse breakpoint meant to follow the Methods or the code? Was a different baseline meant for people and mice? Why were one mouse and the person with ID 38 left out of the progressive ratio EEG, and six females out of the mouse 5C-CPT?""","summary")
    cid=tag[6:] if tag and tag.startswith("claim:") else None
    if cid:
        c=CL[cid]; md("### `%s`\n\n> %s\n\nSource. %s"%(cid," ".join(c["statement"].split())," ".join(str(c["source"]).split())),"md-"+nm)
    if tag and tag.startswith("finding"): md("#### `%s`\n\n%s"%(tag,"\n\n".join(FT[tag])),"md-"+nm)
    cell("code",src,nm,[tag] if tag else [])
    if cid: md("**Result: %s.** %s"%(W[O[cid]["outcome"]].lower(),O[cid]["notes"]),"res-"+nm)
nb=dict(cells=cells,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),nbformat=4,nbformat_minor=5)
json.dump(nb,open(E+"reproduce_cavanagh_2021.ipynb","w"),indent=1,ensure_ascii=False); open(E+"reproduce_cavanagh_2021.ipynb","a").write("\n")
D=lambda x:yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=100)
RT=int(os.environ.get("RT","30"))
ey=dict(schema_version=1,name="cavanagh-2021",type="reproduction",title="Biomarkers of behavioral dimensions in humans and mice (Cavanagh et al. 2021)",
 description="Tests the findings of Cavanagh et al. (2021) on OpenNeuro ds003638, which holds the EEG of 57 people doing a progressive ratio, a probabilistic learning and a five-choice continuous performance task, and the epoched recordings of mice doing the same tasks. It compares behaviour, alpha power over time on task, reward delta, punishment theta and theta before the response, in both species and both sexes.",
 license="Apache-2.0",notebooks=[dict(path="reproduce_cavanagh_2021.ipynb",title="Reproducing Cavanagh et al. (2021) from OpenNeuro ds003638",runtime_minutes=RT)],helpers=["uh2.py"],
 related=[dict(id="openneuro:ds003638/1.0.0",relation="uses_data"),dict(id="doi:10.1038/s41398-021-01562-w",relation="reproduces")])
old=yaml.safe_load(open(E+"entry.yaml")) if os.path.exists(E+"entry.yaml") else {}
if "python" in old: ey["python"]=old["python"]
open(E+"entry.yaml","w").write(D(ey))
open(E+"requirements.in","w").write("numpy\nopenpyxl\npandas\npython-picard\nscipy\n")
out=[]
for c in C:
    x=O[c["id"]]; d=dict(claim=c["id"],outcome=x["outcome"])
    if x["by"]: d["blocked_by"]=x["by"]
    d.update(notebook="reproduce_cavanagh_2021.ipynb",output="claim:"+c["id"] if c["id"]!="srt-mouse-hit-rate-duration" else "finding-files-absent")
    if x["measured"] is not None: d["measured"]=x["measured"]
    if x["assumed"]: d["assumed"]=True
    d["notes"]=x["notes"]
    if x["assumed"] and any("Assumption. The independent" in q for q in x["dev"]): d["notes"]+=" Question for the paper's authors, which components were removed (see the methods_unavailable finding); no choice tried here changes the outcome."
    if x["dev"]: d["deviations"]=x["dev"]
    out.append(d)
at=dict(schema_version=3,id="cavanagh-2021-01",datasets=[dict(archive="openneuro",id="ds003638",version="1.0.0",doi="10.18112/openneuro.ds003638.v1.0.0",relation="primary")],paper="doi:10.1038/s41398-021-01562-w",date=datetime.date(2026,12,30),entry="cavanagh-2021",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52717570550")),outcomes=out,findings=F)
open("attempts/cavanagh-2021-01.yaml","w").write(D(at))
rows="\n".join("| %s | %s |"%(" ".join(c["statement"].split()),lab(c["id"])) for c in C)
open(E+"README.md","w").write("""# Cavanagh et al. (2021) from OpenNeuro ds003638

Tests the findings of [Cavanagh et al. (2021)](https://doi.org/10.1038/s41398-021-01562-w) on
[OpenNeuro ds003638](https://openneuro.org/datasets/ds003638/versions/1.0.0), snapshot 1.0.0. It
holds the EEG of 57 people doing three tasks and, in its code folder, the epoched recordings of the
mice that did the same tasks.

| Claim | Outcome |
|---|---|
"""+rows+"""

"""+SENT+"""

"On an assumption" marks the claims that rest on a choice the paper leaves open. For the human EEG
this is which independent components were removed as blinks, as the authors' lists are not deposited.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/cavanagh-2021-01.yaml`](../../attempts/cavanagh-2021-01.yaml).

Checks made on the data: the event codes against the status channel of every recording; the reaction
times and outcomes of the behaviour sheets against the triggers; the trial counts of each task; the
breakpoints of the authors' sheet against the level displays; the reward rates of the mouse events
against the design; repeated traces and traces at the amplifier limits in the mouse files.

- `reproduce_cavanagh_2021.ipynb`: the analysis. It takes about """+str(RT)+""" minutes, most of it streaming
  and cleaning the EEG, and about 9 GB of memory.
- `uh2.py`: reading the snapshot, the events, the mouse files and the EEG, the cleaning of the
  authors' APPLE_UH2.m in Python, wavelet power and the ANOVAs. Other notebooks on this dataset can
  import it.
""")
print(len(cells),{w:sum(x["outcome"]==w for x in O.values()) for w in W})
E
python3 -c "import yaml" && python3 $TMPDIR/nb/build.py || $TMPDIR/v/bin/python -m pip list 2>/dev/null | grep -i yaml; grep -n "—\|–\| rather " entries/cavanagh-2021/*.md entries/cavanagh-2021/uh2.py attempts/cavanagh-2021-01.yaml; grep -c "—" entries/cavanagh-2021/*.ipynb; date -u; python tools/entry.py --help | head -20; ls tools
sed -n 1,20p papers/datasets/cavanagh-2021.yaml
```

```
182 {'reproduced': 30, 'partially_reproduced': 2, 'not_reproduced': 4, 'blocked': 5}
0
Wed Dec 30 10:44:00 UTC 2026
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/Cavanagh JF, Gregg D, Light GA, et al\. \*Electro/Cavanagh et al. *Electro/' $TMPDIR/nb/build.py; python3 $TMPDIR/nb/build.py; time python tools/entry.py lock entries/cavanagh-2021 2>&1 | tail -5; python tools/entry.py check entries/cavanagh-2021; cat entries/cavanagh-2021/entry.yaml entries/cavanagh-2021/requirements.lock.txt | grep -v hash | head -60; free -g | head -2
```

```
182 {'reproduced': 30, 'partially_reproduced': 2, 'not_reproduced': 4, 'blocked': 5}
wrote cavanagh-2021/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.316s
user	0m0.155s
sys	0m0.044s
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to '87441e80'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to 'c1ca21e0'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to '1cea1ae5'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to '68a7cd20'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to '844b0e20'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to '1892cfe5'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'md-finding-table-misaligned' detected. Corrected to 'cdaa5d40'.
  _validate(nbdict, ref, vers
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/if nm in pre: md(pre\[nm\],"md-"+nm)/if nm in pre: md(pre[nm],"intro-"+nm)/' $TMPDIR/nb/build.py; python3 $TMPDIR/nb/build.py; python tools/entry.py check entries/cavanagh-2021 2>&1 | tail -3
uv venv -q -p 3.13 $TMPDIR/v13 && uv pip install -q -p $TMPDIR/v13/bin/python -r entries/cavanagh-2021/requirements.lock.txt ipykernel nbclient nbformat 2>&1 | tail -2
cat > $TMPDIR/k.py <<'E'
import nbformat,os
from nbclient import NotebookClient
nb=nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("""import uh2,time,os,pandas as pd,numpy as np
s0=uh2.subjects(); uh2.subjects=lambda:s0.iloc[[20,33]]
t=time.time(); D,Q=uh2.all_humans(2); print(time.time()-t)
A=pd.read_pickle(os.environ["TMPDIR"]+"/D.pkl"); k=[c for c in A.columns if c!="db"]
m=D.merge(A,on=k,suffixes=("","_o")); print(len(D),len(m),np.nanmax(abs(m.db-m.db_o)))""")])
NotebookClient(nb,timeout=900,resources={"metadata":{"path":"entries/cavanagh-2021"}},kernel_name="python3").execute()
print(nb.cells[0].outputs)
E
export IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jrt
(PATH=$TMPDIR/v13/bin:$PATH $TMPDIR/v13/bin/python -W ignore $TMPDIR/k.py > $TMPDIR/k.log 2>&1 & $TMPDIR/v13/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev13.log 2>&1 & wait)
tail -5 $TMPDIR/k.log; tail -1 $TMPDIR/nb/dev13.log; diff $TMPDIR/nb/dev.log $TMPDIR/nb/dev13.log | head -40; date -u; find entries -name __pycache__ | head
```

```
182 {'reproduced': 30, 'partially_reproduced': 2, 'not_reproduced': 4, 'blocked': 5}
0 error(s)
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[{'output_type': 'stream', 'name': 'stdout', 'text': '84.92130637168884\n2628 2628 0.002946523716673255\n'}]
BAD 0
3c3
< events and behaviour of 57 subjects read in 18 s
---
> events and behaviour of 57 subjects read in 20 s
6c6
< mouse files read in 34 s
---
> mouse files read in 38 s
1414c1414
< notebook run in 1.9 minutes
---
> notebook run in 2.1 minutes
Wed Dec 30 10:46:48 UTC 2026
entries/cavanagh-2021/__pycache__
```

**Agent**

The locked environment gives the same results, so I'm starting the full run. It's one notebook that already works on four people at a time, so it can't be split further.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/cavanagh-2021 > $TMPDIR/all.log 2>&1; echo exit $?; grep -v Warn $TMPDIR/all.log | tail -8 | cut -c1-500; date -u; ls executed/cavanagh-2021
```

```
Wed Dec 30 10:46:54 UTC 2026
exit 0
Installed kernelspec registry-cavanagh-2021 in executed/cavanagh-2021/.venv/share/jupyter/kernels/registry-cavanagh-2021
0 error(s)
pass  reproduce_cavanagh_2021.ipynb  (1942 s)
Wed Dec 30 11:19:29 UTC 2026
reproduce_cavanagh_2021.ipynb
result.json
```

**Agent**

The run passed in 32 minutes. Now I compare its output with the development log my conclusions were written from, and check every number in the conclusions against what is printed.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,re,os
T=os.environ["TMPDIR"]
nb=json.load(open("executed/cavanagh-2021/reproduce_cavanagh_2021.ipynb"))
def txt(c): return "".join("".join(o.get("text",[])) + "".join(o.get("traceback",[])) for o in c.get("outputs",[]))
dev=dict((a.split(" [")[0].strip(),b) for a,b in (re.split("\n",x,maxsplit=1) for x in open(T+"/nb/dev.log").read().split("\n######## ")[1:]))
code=[c for c in nb["cells"] if c["cell_type"]=="code"]
names=re.findall(r"^#%% (\S+)",open(T+"/nb/cells.py").read(),flags=re.M)
for n,c in zip(names,code):
    a,b=dev[n].strip().splitlines(),txt(c).strip().splitlines()
    if n=="end": b,a=b[:1],a[:1]
    d=[(x,y) for x,y in zip(a,b) if x.rstrip()!=y.rstrip()]
    if d or len(a)!=len(b): print("==",n,len(a),len(b),len(d)); [print("  -",x[:230],"\n  +",y[:230]) for x,y in d[:6]]
    if any(o["output_type"]=="error" or o.get("name")=="stderr" for o in c["outputs"]): print("STDERR/ERR",n)
# numbers in conclusions
allt="\n".join(txt(c) for c in code); nums=[abs(float(x)) for x in re.findall(r"\d+\.?\d*(?:e-?\d+)?",allt)]
import bisect; nums=sorted(set(nums))
def near(v,dec):
    for f in (1,.01,100,.001,1000):
        t=v*f; h=.5000001*10**-dec*f; i=bisect.bisect_left(nums,t-h)
        if i<len(nums) and nums[i]<=t+h: return True
    return False
import yaml
A=yaml.safe_load(open("attempts/cavanagh-2021-01.yaml"))
for o in A["outcomes"]+A["findings"]:
    s=o.get("notes") or o["statement"]
    bad=[x for x in re.findall(r"(?<![\w.])\d+\.\d+(?:e-\d+)?",s) if not near(float(x),len(x.split("e")[0].split(".")[1]) if "e" not in x else 9) ]
    if bad: print(o.get("claim",o.get("output")),bad)
E
python3 $TMPDIR/cmp.py
```

```
== setup 1 3 1
  - events and behaviour of 57 subjects read in 18 s 
  + events and behaviour of 57 subjects read in 19 s
STDERR/ERR setup
== mice 1 1 1
  - mouse files read in 34 s 
  + mouse files read in 33 s
== humans 1 1 1
  - EEG of 57 subjects streamed, cleaned and measured in 0 s 
  + EEG of 57 subjects streamed, cleaned and measured in 1815 s
== sanity-clean 13 13 3
  - cpt     5472.0  -8.99  0.11  4.88 
  + cpt     5472.0  -8.98  0.11  4.88
  - prbt    1296.0 -11.07 -1.07  4.06 
  + prbt    1296.0 -11.07 -1.06  4.06
  - reward   630.0  -4.27  0.85  8.53 
  + reward   630.0  -4.27  0.84  8.57
== finding-table-misaligned 9 9 2
  -   alpha last minus first, table against this notebook, as labelled      r = -0.184 
  +   alpha last minus first, table against this notebook, as labelled      r = -0.183
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,re,os,sys
nb=json.load(open("executed/cavanagh-2021/reproduce_cavanagh_2021.ipynb"))
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    t="".join("".join(o.get("text",[])) for o in c["outputs"]); tag=(c["metadata"].get("tags") or [""])[0]
    if any(o.get("name")=="stderr" for o in c["outputs"]): print("ERR",c["id"],t[:900])
    if re.search("claim:(prbt-human-alpha-late|prbt-human-alpha-br|plt-human-delta-low|cpt-human-theta|cpt-theta|plt-human-pun)",tag):
        print("==",tag)
        for l in t.splitlines():
            if re.match(r"\s*(main |E3|E2|nontarget|the code|main, at|all|own|pooled|outcome|target above|hard above|low above|Main read|mean theta|with ID)",l): print(l[:215])
E
python3 $TMPDIR/show.py
```

```
ERR setup events and behaviour of 57 subjects read in 19 s
/tmp/claude-1001/ipykernel_34/3738307187.py:12: PerformanceWarning: DataFrame is highly fragmented.  This is usually the result of calling `frame.insert` many times, which has poor performance.  Consider joining all columns at once using pd.concat(axis=1) instead. To get a de-fragmented frame, use `newframe = frame.copy()`
  SHEET = SHEET.assign(uid=pd.to_numeric(SHEET.iloc[:, 0].astype(str).str.extract(r"(\d+)$")[0])).dropna(subset=["uid"]).set_index("uid")

== claim:prbt-human-alpha-late-early
main                              52  23/29  1.6615  1.1089  2.2140  6.0364  0.0  0.9364  34.7691     0.0   0.0    0.4102  reproduced
Main reading: first -1.74 dB, last -0.08 dB; 43 of 52 subjects higher at the end; M 1.52 dB, F 1.77 dB
outcome over all 72 combinations run: {'reproduced': 72}
== claim:prbt-human-alpha-breakpoint-correlation
main             rho -0.085 p 0.55 (n 52)
with ID 38       rho -0.028 p 0.843 (n 53)
main                               rho -0.085 p 0.55 (n 52)
== claim:plt-human-delta-low-high
main                           20   8/12  0.538  0.185  0.890  3.193  0.005  0.481  10.827   0.004  0.005     0.376            reproduced
E2 (a) before the stimulus     20   8/12  0.538  0.185  0.890  3.193  0.005  0.338  10.827   0.004  0.005     0.376            reproduced
E3 (a) own condition           20   8/12  0.504  0.016  0.993  2.160  0.044  0.453   3.720   0.070  0.046     0.171  partially_reproduced
E3 (b) four conditions pooled  20   8/12  0.538  0.185  0.890  3.193  0.005  0.448  10.827   0.004  0.005     0.376            reproduced
E2 (a) and E3 (a)              20   8/12  0.563  0.038  1.089  2.244  0.037  0.343   4.956   0.039  0.042     0.216            reproduced
main, at least 15 epochs       36  20/16  0.306 -0.091  0.703  1.564  0.127  0.236   2.071   0.159  0.127     0.057        not_reproduced
main, at least 18 epochs       27  14/13  0.433  0.029  0.838  2.200  0.037  0.366   4.724
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/fix3.py <<'E'
import os
T=os.environ["TMPDIR"]
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,"w").write(s)
ed(T+"/nb/text.py",[
("t(51) = 6.03, d = 0.94, main effect of time F(1,50) = 34.68","t(51) = 6.04, d = 0.94, main effect of time F(1,50) = 34.77"),
("sex F(1,50) = 1.36 (p = 0.25","sex F(1,50) = 1.34 (p = 0.25"),
("rho = -0.082 (p = 0.56, n = 52)","rho = -0.085 (p = 0.55, n = 52)"),
("F change (1,49) = 3.86","F change (1,49) = 3.87"),
("F(1,18) = 11.01, p = 0.004","F(1,18) = 11.00, p = 0.004"),
("(n = 36) p = 0.092","(n = 36) p = @@15@@"),
("gives F = 30.51","gives F = 30.39"),("gives F = 86.38","gives F = 85.43"),
("F(1,53) = 6.09, p = 0.017","F(1,53) = 6.01, p = 0.018"),
("F(1,53) = 19.83, p < 0.0001, partial eta squared 0.27","F(1,53) = 20.31, p < 0.0001, partial eta squared 0.28"),
("t(54) = 6.23","t(54) = 6.24"),
("Sex F(1,53) = 0.93 (p = 0.34), response by sex 1.41 (0.24), difficulty by sex 0.02 (0.88), three-way 0.98 (0.33)","Sex F(1,53) = 0.965 (p = 0.33), response by sex 1.44 (0.24), difficulty by sex 0.02 (0.90), three-way 0.94 (0.34)"),
("t(36) = 3.12, p = 0.004, F(1,35) = 9.36, p = 0.004","t(36) = 3.13, p = 0.003, F(1,35) = 9.46, p = 0.004"),
("the test gives p = 0.056, and 8 of 20 such combinations do not reproduce it","the t test gives p = 0.058, and 9 of 20 combinations with such a baseline do not fully reproduce it"),
])
ed(T+"/nb/cells.py",[
('SHEET = excel("code/UH2DATA.xlsx", "Sheet1").rename(columns={"SUbj": "ID"})','SHEET = excel("code/UH2DATA.xlsx", "Sheet1").rename(columns={"SUbj": "ID"}).copy()'),
('out = []\nfor key, g in pr.groupby(["e1"','print("last minus first by subject (dB):", AD[EEG].round(2).rename(lambda s: s[4:]).to_dict())\nout = []\nfor key, g in pr.groupby(["e1"'),
('print("target above nontarget in %d','print("target minus nontarget by subject (dB):", x.round(2).rename(lambda s: s[4:]).to_dict()); print("target above nontarget in %d'),
('print("hard above easy in %d','print("hard minus easy by subject (dB):", x.round(2).rename(lambda s: s[4:]).to_dict()); print("hard above easy in %d'),
('print("low above high in %d','print("low minus high by subject (dB):", x.round(2).rename(lambda s: s[4:]).to_dict()); print("low above high in %d'),
])
ed(T+"/nb/build.py",[("so there are no seeds.","so there are no seeds. The component analysis stops at a tolerance, so the human EEG values can differ slightly, in the third digit, between machines or library versions."),('"RT","30"','"RT","33"')])
E
python3 $TMPDIR/nb/fix3.py
python3 - <<'E'
import json
nb=json.load(open("executed/cavanagh-2021/reproduce_cavanagh_2021.ipynb"))
for c in nb["cells"]:
    t="".join("".join(o.get("text",[])) for o in c.get("outputs",[]))
    if c["id"]=="plt-human-delta-sex-effect": print(t)
    if c["id"]=="humans" or c["id"]=="end": print(t)
E
cat > $TMPDIR/w.py <<'E'
import sys,warnings;sys.path.insert(0,"entries/cavanagh-2021");warnings.simplefilter("error")
import re
from uh2 import *
src=open(sys.argv[1]).read().split("#%% ")[1]
exec(src.split("\n",1)[1])
E
$TMPDIR/v13/bin/python $TMPDIR/w.py $TMPDIR/nb/cells.py
```

```
EEG of 57 subjects streamed, cleaned and measured in 1815 s

                                n    M/F   F_sex  p_sex  pes_sex  F_int  p_int  pes_int  mean_M  mean_F
main                           20   8/12  11.002  0.004    0.379  0.799  0.383    0.043   1.277   0.014
E1 (b) both methods            20   8/12   5.350  0.033    0.229  0.818  0.378    0.043   1.300   0.282
blinks: VEOG or template       20   8/12  10.991  0.004    0.379  0.797  0.384    0.042   1.277   0.012
blinks kept                    20   8/12  17.517  0.001    0.493  1.225  0.283    0.064   1.405  -0.030
E4 (a) inside the band         20   8/12  10.675  0.004    0.372  0.569  0.460    0.031   1.356   0.049
E5 (b) linear width            20   8/12  11.065  0.004    0.381  0.832  0.374    0.044   1.244   0.061
E2 (a) before the stimulus     20   8/12   8.849  0.008    0.330  0.799  0.383    0.043   2.746   0.983
E3 (a) own condition           20   8/12   8.395  0.010    0.318  0.763  0.394    0.041   1.161   0.076
E3 (b) four conditions pooled  20   8/12   9.516  0.006    0.346  0.799  0.383    0.043   1.266  -0.048
E2 (a) and E3 (a)              20   8/12   8.397  0.010    0.318  0.151  0.703    0.008   2.900   1.170
main, at least 15 epochs       36  20/16   2.816  0.102    0.076  1.116  0.298    0.032   0.497  -0.137
main, at least 18 epochs       27  14/13   5.464  0.028    0.179  0.113  0.739    0.005   0.848  -0.030
main, at least 19 epochs       22  10/12   5.261  0.033    0.208  0.296  0.592    0.015   0.945   0.014
main, at least 21 epochs       16   5/11   4.847  0.045    0.257  0.258  0.619    0.018   1.155   0.092
main, at least 22 epochs       14   4/10   4.843  0.048    0.288  0.056  0.817    0.005   1.309   0.079
main, at least 25 epochs        8    2/6   5.741  0.054    0.489  0.317  0.594    0.050   1.717  -0.064

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/@@15@@/0.10/' $TMPDIR/nb/text.py; python3 $TMPDIR/nb/build.py; python tools/entry.py check entries/cavanagh-2021 2>&1 | tail -4
sed -n 639,676p docs/protocol.md
$TMPDIR/v13/bin/python -W ignore $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.log 2>&1; tail -1 $TMPDIR/nb/dev.log; grep -n "by subject (dB)" $TMPDIR/nb/dev.log | cut -c1-160
grep -n "—\|–\|\brather\b" entries/cavanagh-2021/{README.md,uh2.py,entry.yaml} attempts/cavanagh-2021-01.yaml; sed -n 25,110p attempts/cavanagh-2021-01.yaml; sed -n 1,70p entries/cavanagh-2021/README.md
```

```
182 {'reproduced': 30, 'partially_reproduced': 2, 'not_reproduced': 4, 'blocked': 5}
0 error(s)
### 6. Hand over for verification

Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.

[... 180 more lines not kept]
```

**Agent**

Everything checks out, so this is the final real run, needed because I changed the notebook after the last one.

**Agent calls Bash**

```bash
date -u; rm -rf entries/cavanagh-2021/__pycache__; python tools/entry.py all entries/cavanagh-2021 > $TMPDIR/all.log 2>&1; echo exit $?; tail -2 $TMPDIR/all.log | cut -c1-300; date -u; python3 $TMPDIR/cmp.py | awk '/^prbt|^plt|^cpt|^finding|^claim|^srt|ERR/'; python3 $TMPDIR/show.py | grep -E "^==|^main  |ERR|^main .*reproduced$"
```

```
Wed Dec 30 11:23:12 UTC 2026
exit 0
0 error(s)
pass  reproduce_cavanagh_2021.ipynb  (1895 s)
Wed Dec 30 11:55:02 UTC 2026
prbt-human-time-breakpoint-no-correlation ['2.5e-07']
cpt-human-dprime-lower-hard ['28.78']
cpt-human-theta-target-nontarget ['82.41']
plt-human-punishment-theta ['5.79']
== claim:prbt-human-alpha-late-early
main                              52  23/29  1.6615  1.1089  2.2140  6.0364  0.0  0.9364  34.7691     0.0   0.0    0.4102  reproduced
== claim:prbt-human-alpha-breakpoint-correlation
main             rho -0.085 p 0.55 (n 52)
main                               rho -0.085 p 0.55 (n 52)
== claim:plt-human-delta-low-high
main                           20   8/12  0.538  0.185  0.890  3.193  0.005  0.481  10.827   0.004  0.005     0.376            reproduced
== claim:cpt-human-theta-target-nontarget
main                             55  -0.3098   0.2471    -0.6192    -0.7493  26.6182  0.0000    0.3343   0.0000
== claim:cpt-human-theta-difficulty-main
main                             55  -0.3098   0.2471    -0.6192    -0.7493  6.0064  0.0176    0.1018   0.0177
[... 8 more lines not kept]
```

**Agent**

The rerun matches: the only numbers not printed in the output are the paper's own values, plus one p value I rounded. Last step is the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/cavanagh-2021 2>&1 | grep -v -i warn | tail -8; ls executed/cavanagh-2021/handover; grep -c "Result:" executed/cavanagh-2021/handover/*.ipynb; python tools/entry.py check entries/cavanagh-2021 2>&1 | tail -1; rm -rf entries/cavanagh-2021/__pycache__; git status --short entries attempts claims executed questions; ls entries/cavanagh-2021; date -u
```

```
wrote executed/cavanagh-2021/handover
cavanagh-2021.yaml
reproduce_cavanagh_2021.ipynb
uh2.py
1
0 error(s)
?? attempts/cavanagh-2021-01.yaml
?? entries/cavanagh-2021/
README.md
entry.yaml
reproduce_cavanagh_2021.ipynb
requirements.in
requirements.lock.txt
uh2.py
Wed Dec 30 11:55:41 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open("executed/cavanagh-2021/handover/reproduce_cavanagh_2021.ipynb"))
for c in nb["cells"]:
    s="".join(c["source"])
    if "Result:" in s or "Summary" in s or c["id"].startswith("md-finding"): print(c["id"],"|",s[:260].replace("\n"," "))
E
grep -n "Result" tools/entry.py tools/run_entry.py | head
```

```
md-finding-table-misaligned | #### `finding-table-misaligned`  In code/UH2DATA.xlsx, sheet ForCorrelation, the columns First, Last and Seconds are in the order of file names (10, 11, ..., 4, 50, ...) while ID, sex, age and Brekpoint are in the order of the IDs, so each row joins the measur
md-finding-duplicate-sessions | #### `finding-duplicate-sessions`  Two mouse sessions are deposited twice under different dates. All 60 feedback epochs of EWD2_3.0_PLT_D3_110320.mat are those of EWD2_3.0_PLT_D2_110320.mat, and the epochs of LEC34.1_5to1Var_FvS_04-10-18.mat are among those of
md-finding-repeated-epochs | #### `finding-repeated-epochs`  In 13 mouse files, apart from the duplicate sessions, single epochs are deposited several times under events that exclude each other, up to 21 times in EWDF2_2.1_PLT_HC100-50_10-20-20.mat (rewarded and unrewarded choices of both
md-finding-railed-leads | #### `finding-railed-leads`  In several mice a lead reaches the largest value of the files (6.386, taken as the amplifier limit) in nearly every epoch. In the frontal lead they include all the LEC2 females; in the posterior lead they include LEC2_3.0, LEC3_3.0
md-finding-false-alarm-events-missing | #### `finding-false-alarm-events-missing`  12 of the 116 mouse 5C-CPT files (LEC34.1 and LEC45.1, group LEC3) lack the two false alarm events (Hold Incor Pres 1.5s and 3s), so false alarm rate, d prime and bias cannot be computed for these two mice. Code that 
md-finding-false-alarm-rates | #### `finding-false-alarm-rates`  The human 5C-CPT false alarm rates in code/UH2DATA.xlsx (FARSt, FARMa) do not match the triggers. Over 53 subjects they amount to about 11 false alarms, where the recordings hold 81 responses to nontargets (codes 61 to 65); th
md-finding-plt-design | #### `finding-plt-design`  The human probabilistic learning task has four blocks of 50 trials at 80, 60, 70 and 50% in all 54 behaviour sheets, where the paper describes three blocks of 80 trials at 80/20, 70/30 and 60/40.
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/fix4.py <<'E'
import os
p=os.environ["TMPDIR"]+"/nb/build.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''\\n\\n> %s\\n\\n**Result: blocked.** %s"%(" ".join(CL["srt-mouse-hit-rate-duration"]["statement"].split()),x["notes"]),"md-srt")''',
  '''\\n\\n> %s\\n\\nThe files looked for are listed by the cell tagged `finding-files-absent`."%" ".join(CL["srt-mouse-hit-rate-duration"]["statement"].split()),"md-srt"); md("**Result: blocked.** "+x["notes"],"res-srt")''')
# results of claims stay out of the finding texts of the notebook, which the first verifier reads
r('FT.setdefault(x["output"],[]).append(x["statement"])','''FT.setdefault(x["output"],[]).append(re.split(r" The paper's correlations with| The sex difference in punishment| The paper's test of the false alarm| Question for the authors",x["statement"])[0])''')
open(p,"w").write(s)
E
python3 $TMPDIR/nb/fix4.py; python3 $TMPDIR/nb/build.py
python3 - <<'E'
import json
for c in json.load(open("entries/cavanagh-2021/reproduce_cavanagh_2021.ipynb"))["cells"]:
    if c["id"] in("md-srt","res-srt","md-finding-table-misaligned","md-finding-railed-leads","md-finding-false-alarm-rates","md-finding-files-absent"): print(c["id"],"|","".join(c["source"])[-330:],"\n")
E
date -u; python tools/entry.py all entries/cavanagh-2021 > $TMPDIR/all.log 2>&1; echo exit $?; tail -2 $TMPDIR/all.log | cut -c1-300
python3 $TMPDIR/cmp.py | awk '/^prbt|^plt|^cpt|^finding|^claim|^srt|ERR/'
python tools/entry.py handover entries/cavanagh-2021 2>&1 | tail -1; grep -c "Result:" executed/cavanagh-2021/handover/*.ipynb; python tools/entry.py check entries/cavanagh-2021 2>&1 | tail -1; rm -rf entries/cavanagh-2021/__pycache__; git status --short entries attempts claims; date -u
```

```
183 {'reproduced': 30, 'partially_reproduced': 2, 'not_reproduced': 4, 'blocked': 5}
md-finding-table-misaligned |  file names (10, 11, ..., 4, 50, ...) while ID, sex, age and Brekpoint are in the order of the IDs, so each row joins the measures of two people. In file-name order the seconds correlate with the 1 s markers of the recordings at r = 0.9991, as labelled at 0.09, and only that order gives the paper's Table 1 (F 36.40, 0.45, 0.02). 

md-finding-railed-leads | est value of the files (6.386, taken as the amplifier limit) in nearly every epoch. In the frontal lead they include all the LEC2 females; in the posterior lead they include LEC2_3.0, LEC3_3.0 and, in the PRBT, LEC4_4.1. The traces are clipped, their amplitude is far above that of other leads, and nothing in the dataset says so. 

md-finding-false-alarm-rates | #### `finding-false-alarm-rates`

The human 5C-CPT false alarm rates in code/UH2DATA.xlsx (FARSt, FARMa) do not match the triggers. Over 53 subjects they amount to about 11 false alarms, where the recordings hold 81 responses to nontargets (codes 61 to 65); the hit rates of the same sheet do match (r = 0.9986). 

md-finding-files-absent |  its supplement and Figure S1, are not in the dataset, although the paper says all data are.

Which independent components were removed from each subject's EEG is not available. Step2_Process_UH2.m reads them from ICAs.xlsx (and ICAs_PRBP.xlsx for the progressive ratio task), which are not deposited, and the paper gives no rule. 

md-srt | ## Pre-training of the mice

### `srt-mouse-hit-rate-duration`

> In pre-training on the five-choice serial reaction time task, mice had lower hit rates as the stimulus duration decreased, with no main effect of sex but a sex by duration interaction.

The files looked for are listed by the cell tagged `finding-files-absent`. 
[... 17 more lines not kept]
```

**Agent**

The cavanagh-2021 attempt is finished: of 41 claims, **30 are reproduced, 2 partially reproduced, 4 not reproduced and 5 blocked**. The entry passes its checks and ran from a clean environment. The verifier's package is built, and nothing is committed. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

(A) means the outcome rests on an assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| prbt-human-breakpoint | reproduced | 7.23 |
| prbt-mouse-breakpoint | **not reproduced** | 23.77 by the Methods; about 4 only by the authors' code |
| prbt-behavior-no-sex-difference | reproduced | all p ≥ 0.09 |
| prbt-human-alpha-late-early | reproduced (A) | +1.66 dB, t = 6.04 |
| prbt-mouse-alpha-late-early | reproduced | +4.60 dB, p = 0.030 |
| prbt-alpha-no-sex-effect | reproduced (A) | closest p = 0.070 (mice) |
| prbt-human-alpha-breakpoint-correlation | **not reproduced** (A) | rho = -0.085, p = 0.55 |
| prbt-human-time-breakpoint-no-correlation | **not reproduced** | rho = 0.645, p = 2.5e-07 |
| prbt-human-regression-breakpoint-not-time | partial (A) | adding breakpoint p = 0.055 |
| prbt-mouse-alpha-epochs-no-correlation | reproduced | rho = -0.03 |
| prbt-mouse-alpha-breakpoint-groups | blocked (other) | no mouse has breakpoint 4 |
| plt-human-accuracy-above-chance | reproduced | 65.2%, t = 9.90 |
| plt-human-accuracy-no-sex-difference | reproduced | p = 0.28 |
| plt-mouse-accuracy-chance | reproduced | 49.7%, p = 0.72 |
| plt-mouse-eeg-cohort-above-chance | reproduced | t(13) = 2.26, p = 0.042 |
| plt-human-delta-low-high | reproduced (A) | +0.54 dB, p = 0.005 |
| plt-human-delta-sex-effect | reproduced (A) | F = 11.00, p = 0.004 |
| plt-mouse-delta-low-high | reproduced | +0.53 dB, p = 0.027 |
| plt-mouse-delta-no-sex-effect | reproduced | p = 0.51 and 0.53 |
| plt-mouse-cohort2-accuracy | **not reproduced** | 67.1% against 80% |
| plt-mouse-cohort2-delta-same-size | reproduced | 0.63 dB, p = 0.41 |
| cpt-human-hit-rate-lower-hard | reproduced | F = 23.02 |
| cpt-human-rt-longer-hard | reproduced | F = 182.86 |
| cpt-human-dprime-lower-hard | reproduced | F = 31.49 |
| cpt-human-fa-bias-unchanged | partial | false alarms rise, p = 0.0007; bias does not |
| cpt-human-behavior-no-sex-effect | reproduced | bias p = 0.09; one other reading gives 0.049 |
| cpt-mouse-behavior-difficulty | reproduced (A) | reaction time p = 0.013; false alarms p = 0.056 |
| cpt-mouse-behavior-no-sex-effect | reproduced | all p ≥ 0.08 |
| cpt-human-theta-target-nontarget | reproduced (A) | F = 26.62 |
| cpt-human-theta-difficulty-main | reproduced (A) | F = 6.01, p = 0.018 |
| cpt-human-theta-interaction | reproduced (A) | F = 20.31 |
| cpt-human-theta-hard-easy-hits | reproduced (A) | +0.56 dB, t = 6.24 |
| cpt-mouse-theta-target-nontarget | blocked (other) | 2 of 18 mice meet the 30-epoch rule |
| cpt-mouse-theta-no-difficulty | blocked (other) | depends on the claim above |
| cpt-theta-no-sex-effect | blocked (other) | mouse half blocked; the human half holds |
| plt-human-punishment-theta | reproduced (A) | +0.66 dB, p = 0.003 |
| plt-mouse-punishment-theta-absent | reproduced | p = 0.40 |
| plt-mouse-punishment-theta-sex | reproduced | p = 0.025; p = 0.20 without clipped leads |
| plt-mouse-accuracy-theta-correlation | reproduced | rho = 0.55, p = 0.041 |
| plt-mouse-accuracy-delta-correlation | reproduced | rho = 0.21, p = 0.48 |
| srt-mouse-hit-rate-duration | blocked (data missing) | no pre-training files |

## 2. Dataset, assumptions and questions

**Critical findings about the data**
- **Misaligned table:** `UH2DATA.xlsx`, sheet ForCorrelation, joins measures of different people. As deposited it gives the paper's two breakpoint correlations and its regression. Once realigned, the alpha correlation disappears (rho = 0.002) and time correlates with breakpoint (rho = 0.539).
- **Duplicate sessions:** two mouse sessions are deposited twice under different dates.
- **Repeated epochs:** in 13 mouse files, single epochs are filed up to 30 times under events that exclude each other.

**Major findings about the data**
- Several mouse leads are clipped at the largest value in the files in nearly every epoch.
- The sheet's false alarm rates amount to about 11 false alarms, where the triggers show 81.
- The learning task has four blocks of 50 trials, not three of 80.
- Two mice lack the false alarm events, and three people lack the progressive ratio markers.
- The pre-training data are absent, and the mice are described only in code comments.

Three minor findings and six about the paper or its code are in the record.

**Assumptions**
- **Blink components:** the authors' lists of removed components are not deposited. I removed those matching the vertical eye channel. The two alternatives I ran gave the same outcomes.
- **Mouse 5C-CPT behaviour:** I used type III sums of squares, which match the paper's own F values. Type II would make this claim partial.

**The baseline matters:** I followed the authors' code, which uses a different baseline for people and for mice. The mouse delta effect vanishes with the human-style baseline, and the human theta interaction vanishes with the mouse-style one.

**Questions for the paper's authors**
1. Which components were removed from each recording?
2. Should the mouse breakpoint follow the Methods or the code?
3. Was the difference in baselines intended?
4. Why were mouse LEC4_3.0, the person with ID 38 and six female mice left out?

I asked a reader no questions, as I found no misreading in the claims file.

## 3. Protocol points

1. **Code inside the dataset.** The protocol doesn't say whether code deposited with the data counts as the paper's code. I treated it as such and cited it in the deviations.
2. **Details only the code settles.** It is unclear whether these need `assumed: true`. I marked only choices that neither the paper nor the code fixes.
3. **Criterion readings that disagree while the code uses a third.** This happened for the human bias test. I used the code's version and reported all three.
4. **Dependent claims covering two species.** The rule "blocked if it depends on a blocked claim" conflicts with a criterion that allows a one-species outcome. I blocked `cpt-theta-no-sex-effect` and gave the human result in its notes.
5. **Too few units under the paper's own rule.** The only fitting block reason is `other`. I used it.
6. **Duplicated data.** The protocol doesn't say whether to remove it for the main result. I removed it and showed the result with it kept.
7. **No finding kind for wrong or duplicated signals.** I used `other`, about the data.
8. **Finding texts can reveal outcomes to the first verifier.** `handover` strips only the result cells and the summary. I moved the claim results out of the notebook's finding texts, but the printed outputs still show some.
9. **Small numerical differences between environments.** The five-seed rule doesn't cover a solver that stops at a tolerance. I noted it in the header; no outcome changed between my two environments.
10. **Any notebook edit forces a full rerun.** Fixing wording cost 32 minutes each time.

## 4. Runtime and failures

- The notebook takes about 32 minutes. I ran it in full three times and all passed; the second and third runs followed edits to the notebook.
- During development, 23 people's data first failed because some feedback came too late for the 5 s epoch. Those 80 trials are left out and counted.
- Nothing was blocked for size or time. The run ended at 12:28 UTC, before the 13:21 limit.

## End of run

120 turns, 188 minutes, $14.14 at API prices, result: success.
