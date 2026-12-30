# cavanagh-2019 · author · run 52588660506

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls; ls paper docs docs/archives entries claims attempts tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (88.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bodgmj9iu.txt

Preview (first 2KB):
Tue Dec 29 19:03:36 UTC 2026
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
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/cavanagh-2019.yaml
```

```
<persisted-output>
Output too large (65.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bz7q6xmk7.txt

Preview (first 2KB):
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; nproc; free -g
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bshc8urom.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2019.yaml",
 "allow_large": true
}
```

```
1	# Claims for Cavanagh, Bismark, Frank & Allen (2019), Computational Psychiatry,
2	# doi:10.1162/cpsy_a_00024, "Multiple Dissociations Between Comorbid Depression and Anxiety on
3	# Reward and Punishment Processing: Evidence From Computationally Informed EEG".
4	# Data in OPENNEURO:ds003474.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-29, protocol as stated in docs/protocol.md. The dataset's files were not opened; its
7	# title and README on the archive were read.
8	#
9	# Text read: the version of record as served by PubMed Central (PMC6515849, JATS flattened), with
10	# its Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was
11	# available, so values printed only inside the scatterplots (such as the rho of non-significant
12	# panels) are not given here.
13	#
14	# Code read: the scripts of PRED+CT accession d006, which the paper names (predictsite.com, link
15	# https://bit.ly/2F11Zwv to a shared folder, no version or commit; files dated 2018-03-20, and
16	# STEP3_FIGURES.m 2018-09-06). Read in "Scripts from Manuscript": STEP1_PREPROC.m (events, epochs),
17	# APPLE_Dep.m and min_z_JFC.m (artifacts), STEP2_PROCESS.m (time-frequency, ERP, PE coupling),
18	# STEP3_FIGURES.m (all tests), STEP3b_MEGA_PWR_CORR.m, Run_Thresh.m, mengz_JFC.m, the "RL Models"
19	# folder, and the task scripts with Triggers.docx (stimulus codes). Not opened: the Data folder and
20	# the spreadsheets Data_4_Import.xlsx and Bad_ICAs.xlsx and the sLORETA text files, which hold
[... 1116 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bshc8urom.txt"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
7	here: the notebooks when it works, and the reason when it does not.
8	
9	- **For the archive:** evidence of whether each dandiset is complete and
10	  accurate enough to support the findings of its paper.
11	- **For analysts:** working notebooks to build new analyses on.
12	
13	Status: pilot. All eight pilot targets have been attempted and checked by an
14	independent agent.
15	
16	**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
17	
18	## Reading the outcomes
19	
20	An outcome says what one attempt could recover from the data in a dandiset,
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper papers | head -30; ls papers/datasets/cavanagh* papers/author-notes 2>/dev/null | head; cat papers/datasets/cavanagh-2019.yaml; ls entries/fouke-2025 questions | head -20; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; wc -c attempts/fouke-2025-01.yaml; which uv
```

```
Tue Dec 29 19:03:45 UTC 2026
paper:
total 56
drwxr-xr-x  2 runner runner  4096 Dec 29 19:03 .
drwxr-xr-x 20 runner runner  4096 Dec 29 19:03 ..
-rw-r--r--  1 runner runner 47071 Dec 29 19:03 10.1162-cpsy_a_00024.txt

papers:
total 840
drwxr-xr-x  4 runner runner   4096 Dec 29 18:51 .
drwxr-xr-x 20 runner runner   4096 Dec 29 19:03 ..
-rw-r--r--  1 runner runner 291123 Dec 29 18:51 authors.yaml
drwxr-xr-x  2 runner runner  32768 Dec 29 18:51 datasets
-rw-r--r--  1 runner runner 148428 Dec 29 18:51 institutions.yaml
-rw-r--r--  1 runner runner  28308 Dec 29 18:51 journals.yaml
-rw-r--r--  1 runner runner  31292 Dec 29 18:51 keys.yaml
-rw-r--r--  1 runner runner 232021 Dec 29 18:51 manifest.yaml
drwxr-xr-x  2 runner runner  24576 Dec 29 18:51 match
-rw-r--r--  1 runner runner  27651 Dec 29 18:51 renamed.yaml
-rw-r--r--  1 runner runner  22479 Dec 29 18:51 triage.yaml
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,collections
q='{ snapshot(datasetId: "ds003474", tag: "1.1.0") { description{Name ReferencesAndLinks HowToAcknowledge} files(recursive: true) { filename size annexed directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
F=[f for f in d["files"] if not f["directory"]]
print(d["description"],len(F),sum(f["size"] for f in F)/1e9)
c=collections.Counter(); s=collections.Counter()
import re
for f in F:
    k=re.sub(r"sub-\d+","sub-X",f["filename"]);k=re.sub(r"\d{3,}","N",k); c[k]+=1; s[k]+=f["size"]
for k in c: print(k,c[k],s[k]/1e6)
for f in F:
    if "sub-001" in f["filename"] or "/" not in f["filename"] : print(f)
q2='{ dataset(id:"ds003474"){ snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q2}).encode(),headers={"Content-Type":"application/json"})
print(json.load(urllib.request.urlopen(r)))
for f in F:
    if f["filename"] in("README","CHANGES","participants.json","dataset_description.json","participants.tsv"):
        print("=====",f["filename"]);print(urllib.request.urlopen(f["urls"][0]).read().decode())
E
python3 -I $TMPDIR/w/ls.py
```

```
{'Name': 'EEG: Probabilistic Selection and Depression', 'ReferencesAndLinks': ['PMID: 31149639'], 'HowToAcknowledge': 'PMID: 31149639\n'} 1033 17.867805931
CHANGES 1 4.3e-05
README 1 0.000658
dataset_description.json 1 0.00036
.gitattributes 1 0.000284
participants.json 1 0.000521
participants.tsv 1 0.002781
sub-X/eeg/sub-X_task-ProbabilisticSelection_channels.tsv 122 0.095516
sub-X/eeg/sub-X_task-ProbabilisticSelection_coordsystem.json 122 0.017202
sub-X/eeg/sub-X_task-ProbabilisticSelection_eeg.fdt 122 17500.530656
sub-X/eeg/sub-X_task-ProbabilisticSelection_eeg.json 122 0.076083
sub-X/eeg/sub-X_task-ProbabilisticSelection_eeg.set 122 303.601968
sub-X/eeg/sub-X_task-ProbabilisticSelection_electrodes.tsv 122 0.180384
sub-X/eeg/sub-X_task-ProbabilisticSelection_events.json 122 0.016714
sub-X/eeg/sub-X_task-ProbabilisticSelection_events.tsv 122 6.313649
stimuli/DMDX Task Scripts/1minutebreakclosed.wav 1 2.034132
stimuli/DMDX Task Scripts/AndUse.wav 1 0.917324
stimuli/DMDX Task Scripts/Cherry_Learning.rtf 1 0.112099
stimuli/DMDX Task Scripts/Cherry_Testing.rtf 1 0.032816
stimuli/DMDX Task Scripts/Done_x.wav 1 0.909044
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > code.py <<'E'
import json,urllib.request,io,sys
sys.path.insert(0,'.')
q='{ snapshot(datasetId: "ds003474", tag: "1.1.0") { files(recursive: true) { filename size annexed directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
F={f["filename"]:f for f in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"] if not f["directory"]}
def get(n): return urllib.request.urlopen(F[n]["urls"][0]).read()
for n in sys.argv[1:]:
    print("=======",n); print(get(n).decode("latin1"))
E
python3 code.py code/STEP1_PREPROC.m code/APPLE_Dep.m code/STEP2_PROCESS.m code/Convert2BIDS_PLCortDepression.m code/CONVERT_CNT_TO_MAT.m code/min_z_JFC.m code/mengz_JFC.m code/Run_Thresh.m code/STEP3b_MEGA_PWR_CORR.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 code.py code/STEP3_FIGURES.m
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bsxevl189.txt

Preview (first 2KB):
======= code/STEP1_PREPROC.m
%%
clear all; clc
rootpath='Y:\EEG_Data\PL Cort Depression\';
savepath=[rootpath,'PreProc\']; cd(savepath);
addpath([rootpath,'FOR UPLOAD\']);  % this is the homedir
datapath=[rootpath,'FOR UPLOAD\Raw Data\'];
modelpath=[rootpath,'FOR UPLOAD\RL Models\'];
addpath(genpath('Y:\Programs\eeglab12_0_2_1b'));
locpath=('Y:\Programs\eeglab12_0_2_1b\plugins\dipfit2.2\standard_BESA\standard-10-5-cap385.elp');

Filz=dir([datapath,'*.mat']);

for si=1:length(Filz)
    
    % ---------------- TRIGGERS
[... 41 more lines not kept]
```

```
======= code/STEP3_FIGURES.m
%%
clear all; clc
rootpath='Y:\EEG_Data\CAVANAGH\PL Cort Depression\FOR UPLOAD\';  addpath(rootpath);  cd(rootpath);
datapath='Y:\EEG_Data\CAVANAGH\PL Cort Depression\Processed Data\'; 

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
[... 739 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bsxevl189.txt | sed -n '40,700p' | head -c 29000
```

```
% Load
        load([datapath,filename]);
        
        % Get the good info out of the events
        Trial=0;  ID_MATRIX=[];
        for ai=1:size(EEG.event,2)
            FB=NaN; Hand=NaN; RT_time=NaN; Stim=NaN; Stim_time=NaN; Acc=NaN;
            if any(strcmp(EEG.event(ai).type,FB_Types))
                FB=str2num(EEG.event(ai).type);
                Trial=Trial+1;
                % Get prior response
                if length(EEG.event(ai-1).type)==7
                    if strcmp(EEG.event(ai-1).type(1:6),'keypad')
                        Hand=str2num(EEG.event(ai-1).type(7));
                        RT_time=EEG.event(ai-1).latency;
                        % Now for stim pair.  Since they may have pressed a few buttons, try this loop:
                        stimbreak=0;
                        for stimi=1:4
                            if stimbreak==0;
                                if any(strcmp(EEG.event(ai-1-stimi).type,All_STIM)) ;
[... 640 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20f72ef9-a549-4d91-8301-ad280dabece3/tool-results/bsxevl189.txt | sed -n '40,2000p' | tail -c +29000
```

```
filename=Filz(si).name;
    subno=str2num(filename(1:3));
    
    % Load
    EEG = pop_loadcnt([datapath,'T1',' Ready\',filename], 'dataformat', 'int32', 'keystroke', 'on');
    EEG.comments = [];
    EEG = eeg_checkset( EEG );
    
    % Save
    save([savepath,num2str(subno),'.mat'],'EEG');
    
    % Housekeeping
    clear EEG filename subno;
    
end
======= code/min_z_JFC.m
function [lengths] = min_z_JFC(list_properties,rejection_options)
if (~exist('rejection_options','var'))
    rejection_options.measure=ones(1,size(list_properties,2));
    rejection_options.z=3*ones(1,size(list_properties,2));
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^## METHODS/,/^## DISCUSSION/p' paper/*.txt | head -c 29500; grep -n '^##' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import io,sys; sys.argv=['x']
exec(open('code.py').read())
import pandas as pd
for n in ["code/Data_4_BIDS.xlsx","code/Bad_ICAs.xlsx"]:
    for k,v in pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None).items():
        print(n,k,v.shape); print(v.head(12).to_string()); print(v.tail(5).to_string())
b="sub-001/eeg/sub-001_task-ProbabilisticSelection_"
for s in ["channels.tsv","coordsystem.json","eeg.json","events.json","events.tsv","electrodes.tsv"]: print("==",s,get(b+s).decode()[:2500])
import scipy.io as sio
m=sio.loadmat(io.BytesIO(get(b+"eeg.set")),struct_as_record=False,squeeze_me=True)
E=m.get('EEG',m)
g=(lambda k:getattr(E,k)) if not isinstance(E,dict) else (lambda k:E[k])
for k in (E._fieldnames if not isinstance(E,dict) else E):
    v=g(k); print(k,type(v).__name__,getattr(v,'shape',''), v if getattr(v,'size',1)<5 and not hasattr(v,'_fieldnames') else '')
ev=g('event'); print(ev[0]._fieldnames,[ (e.type,e.latency) for e in ev[:30]])
c=sio.loadmat(io.BytesIO(get("code/NScan_Chanlocs_60.mat")),struct_as_record=False,squeeze_me=True)['NScan_Chanlocs_60']
print([x.labels for x in c]); print(c[0]._fieldnames, c[0].X,c[0].Y,c[0].Z,c[0].theta,c[0].radius)
E
uv run --no-project --with pandas,openpyxl,scipy,numpy python look.py
```

```
Downloading numpy (15.6MiB)
Downloading pandas (11.4MiB)
Downloading scipy (33.7MiB)
 Downloaded pandas
 Downloaded numpy
 Downloaded scipy
Installed 7 packages in 35ms
code/Data_4_BIDS.xlsx The Goods (123, 5)
                 0       1    2    3    4
0   participant_id  gender  age  BDI  TAI
1              507       1   19    0   23
2              508       1   18    4   47
3              509       1   18    7   44
4              510       1   19    1   27
5              511       2   22    1   23
6              512       1   18    1   26
7              513       1   19    0   22
8              514       2   19    5   37
9              515       1   18    5   36
10             516       1   18    0   28
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '25,72p;211,263p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '73,210p' paper/*.txt | cut -c1-900; cat docs/archives.md | head -80; ls docs/archives; grep -il "predict\|d006" -r docs papers/datasets | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; curl -sIL -m 40 https://bit.ly/2F11Zwv | grep -i -E "^HTTP|location|content-type"; curl -s -m 30 -L http://predictsite.com -o /dev/null -w "%{http_code} %{url_effective}\n"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ica.py <<'E'
import io,sys; sys.argv=['x']
exec(open('code.py').read())
import pandas as pd
b=pd.read_excel(io.BytesIO(get("code/Bad_ICAs.xlsx")),header=None); print(b[1].value_counts(dropna=False)); print(b[b[1]!=1])
E
uv run --no-project --with pandas,openpyxl python ica.py
```

Result: the fetched text is not kept.

```
Installed 6 packages in 26ms
1
1.0    110
2.0     10
NaN      1
3.0      1
Name: count, dtype: int64
       0    1
12   519  2.0
25   532  2.0
37   544  NaN
48   555  2.0
73   580  2.0
89   596  2.0
90   597  2.0
99   606  2.0
102  609  2.0
103  610  3.0
107  614  2.0
108  615  2.0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '35,72p' paper/*.txt; sed -n '211,263p' paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in https://raw.githubusercontent.com/cpitclaudel/none/x https://raw.githubusercontent.com/wmvanvliet/mne-faster/main/mne_faster/faster.py https://raw.githubusercontent.com/sccn/FASTER/master/channel_properties.m https://raw.githubusercontent.com/sccn/FASTER/master/epoch_properties.m https://raw.githubusercontent.com/sccn/FASTER/master/hurst_exponent.m; do echo "=== $u"; curl -s -m 30 -w "\n%{http_code}\n" "$u" | tail -n 170; done; curl -s "https://api.github.com/search/repositories?q=FASTER+eeglab" | grep full_name | head
```

**Agent calls Bash**

```bash
curl -s -m 30 -L "https://www.uzh.ch/keyinst/loreta.htm" | sed 's/<[^>]*>//g' | grep -v '^\s*$' | head -40; curl -s -m 30 -L "https://www.uzh.ch/keyinst/NewLORETA/Software/Software.htm" | sed 's/<[^>]*>//g' | grep -v '^\s*$' | head -40
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The FASTER source is available, so I can port its channel and epoch rules exactly. Next I'll read the EEG methods in full.

**Agent calls Bash**

```bash
sed -n '41,72p' paper/*.txt | cut -c1-4000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '215,263p' paper/*.txt | cut -c1-2600 | grep -v '^$'; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import io,sys,json,time; sys.argv=['x']
exec(open('code.py').read())
import pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
subs=[f"sub-{i:03d}" for i in range(1,123)]
P=lambda s,x:f"{s}/eeg/{s}_task-ProbabilisticSelection_{x}"
def one(s):
    for k in range(4):
        try: return s,get(P(s,"events.tsv")),get(P(s,"channels.tsv")).decode(),json.loads(get(P(s,"eeg.json")))
        except Exception as e: time.sleep(2)
R=list(ThreadPoolExecutor(12).map(one,subs))
import pickle; pickle.dump(R,open('ev.pkl','wb'))
c0=R[0][2]
for s,e,c,j in R:
    ev=pd.read_csv(io.BytesIO(e),sep="\t",dtype=str)
    v=ev.value
    n=lambda a:v.isin([str(x) for x in a]).sum()
    names=[l.split("\t")[0] for l in c.strip().split("\n")[1:]]
    print(s,"trn",n(range(10,22)),"fb94",n([94]),"104",n([104]),"tst",n(range(200,230)),"nch",len(names),"" if c==c0 else names[60:], "dur",j["RecordingDuration"],"" if j["SamplingFrequency"]==500 else j["SamplingFrequency"])
E
uv run --no-project --with pandas python beh.py
```

```
Installed 4 packages in 19ms
sub-001 trn 120 fb94 72 104 48 tst 120 nch 66  dur 712.81 
sub-002 trn 360 fb94 180 104 180 tst 120 nch 66  dur 1297.982 
sub-003 trn 60 fb94 36 104 24 tst 120 nch 66  dur 516.124 
sub-004 trn 180 fb94 105 104 75 tst 120 nch 66  dur 998.82 
sub-005 trn 360 fb94 185 104 174 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 1646.8 
sub-006 trn 120 fb94 71 104 49 tst 120 nch 66  dur 784.67 
sub-007 trn 299 fb94 168 104 131 tst 119 nch 66  dur 1079.232 
sub-008 trn 180 fb94 98 104 82 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 853.52 
sub-009 trn 120 fb94 63 104 57 tst 120 nch 66  dur 702.714 
sub-010 trn 360 fb94 187 104 171 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 1514.4 
sub-011 trn 240 fb94 124 104 115 tst 120 nch 66  dur 1142.246 
sub-012 trn 120 fb94 78 104 42 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 716.84 
sub-013 trn 240 fb94 136 104 101 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 1506.88 
sub-014 trn 240 fb94 124 104 115 tst 120 nch 66  dur 1256.326 
sub-015 trn 60 fb94 35 104 25 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 525.28 
sub-016 trn 359 fb94 198 104 161 tst 119 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 1257.36 
sub-017 trn 360 fb94 203 104 157 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 1235.96 
sub-018 trn 60 fb94 36 104 24 tst 120 nch 67 ['O1', 'OZ', 'O2', 'CB2', 'HEOG', 'VEOG', 'EKG'] dur 612 
sub-019 trn 360 fb94 193 104 165 tst 120 nch 66  dur 1492.862 
[... 104 more lines not kept]
```

**Agent**

Next I'll test the event semantics against the data (which key is left, how each code maps to a pair) and compute the behaviour.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh2.py <<'E'
import io,sys,pickle; sys.argv=['x']
exec(open('code.py').read())
import pandas as pd,numpy as np, zipfile,re
from scipy import stats
x=zipfile.ZipFile(io.BytesIO(get("stimuli/DMDX Task Scripts/Triggers.docx"))).read("word/document.xml").decode()
print(re.sub(r"<[^>]+>"," ",x.replace("</w:p>","\n"))[:4000].replace("  ",""))
R=pickle.load(open('ev.pkl','rb'))
P=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t")
T=[];S=[]
for (s,e,c,j) in R:
    ev=pd.read_csv(io.BytesIO(e),sep="\t",dtype={"value":str}); v=ev.value.tolist(); t=ev.onset.values
    isst=[x.isdigit() and (10<=int(x)<=21 or 200<=int(x)<=229) for x in v]
    for i in range(len(v)):
        if isst[i] and int(v[i])>=200:
            h=np.nan;rt=np.nan
            for k in range(i+1,len(v)):
                if isst[k]: break
                if v[k] in("keypad1","keypad2"): h=int(v[k][-1]); rt=(t[k]-t[i])*1000; break
            T.append((s,int(v[i]),h,rt))
        if v[i] in("94","104"):
            hand=st=rt=np.nan
            if v[i-1] in("keypad1","keypad2"):
                hand=int(v[i-1][-1])
                for k in range(1,5):
                    if isst[i-1-k]: st=int(v[i-1-k]); rt=(t[i-1]-t[i-1-k])*1000; break
            S.append((s,st,hand,rt,int(v[i])))
T=pd.DataFrame(T,columns="s code hand rt".split());S=pd.DataFrame(S,columns="s code hand rt fb".split())
pickle.dump((T,S,P),open('beh.pkl','wb'))
print("noresp test",T.hand.isna().sum(),"rt>4000",(T.rt>4000).sum(),T.rt.describe())
print("train no hand",S.hand.isna().sum(),"no stim",S.code.isna().sum())
k=S.dropna().copy()
k["pair"]=(k.code-10)//4; k["lb"]=((k.code-10)%4)<2
for nm,left in(("keypad1=left (sidecar label)",1),("keypad2=left (code)",2)):
    better=((k.hand==left)==k.lb)
    print(nm,"P(correct|chose better) by pair",k[better].groupby("pair").fb.apply(lambda x:(x==94).mean()).round(3).tolist(),"worse",k[~better].groupby("pair").fb.apply(lambda x:(x==94).mean()).round(3).tolist())
T["left"]=np.where(T.hand.isna(),np.nan,T.hand==2)
print(T.groupby("code").left.mean().round(3).to_dict())
E
uv run --no-project --with pandas,scipy python beh2.py
```

```
Installed 5 packages in 33ms
 
 LEFT should be 'keypad2' and RIGHT should be 'keypad1'.   
 
 There are different codes for AB and BA presentations, so this should be easy to figure out.   (AB --&gt; keypad 2 should be optimal,etc )
 
 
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
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh3.py <<'E'
import pickle,numpy as np,pandas as pd
from scipy import stats
T,S,P=pickle.load(open('beh.pkl','rb'))
P["grp"]=np.where(P.BDI>8,"DEP",np.where(P.BDI<8,"CTL","x"))
P=P.set_index("participant_id"); print(P.grp.value_counts(), P.groupby("grp")[["BDI","STAI","age"]].agg(["mean","std"]), pd.crosstab(P.grp,P.sex))
for v in("BDI","STAI","age"):
    print(v,stats.ttest_ind(P[v][P.grp=="CTL"].dropna(),P[v][P.grp=="DEP"].dropna()))
T["valid"]=T.hand.notna()&(T.rt<=4000)
T["left"]=T.hand==2; T["acc"]=((T.left==(T.code%2==0))&T.valid).astype(float)
rs={}
for rd in "ab":
    t=T.copy()
    if rd=="a": t=t[t.valid]
    f=lambda lo,hi:t[t.code.between(lo,hi)].groupby("s").acc.mean()
    P["go"+rd]=f(202,209);P["nogo"+rd]=f(210,217);P["ab"+rd]=f(200,201);P["test"+rd]=f(200,229)
    P["bias"+rd]=P["go"+rd]-P["nogo"+rd]
S["acc"]=np.where(S.code.isna(),np.nan,((S.hand==2)==(((S.code-10)%4)<2)))
P["ntr"]=S.groupby("s").size();P["train"]=S.dropna().groupby("s").acc.apply(lambda x:x.astype(float).mean())
D=P[P.grp=="DEP"];C=P[P.grp=="CTL"]
for v in["ntr","train"]+[a+r for r in"ab" for a in("test","ab","go","nogo")]: print(v,C[v].mean().round(4),C[v].std().round(3),D[v].mean().round(4),D[v].std().round(3),stats.ttest_ind(C[v],D[v]))
sp=lambda a,b:tuple(np.round(stats.spearmanr(a,b),4))
for r in "ab":
    for v in("bias","nogo","go"): print(r,v,"TAI DEP",sp(D.STAI,D[v+r]),"CTL",sp(C.STAI,C[v+r]),"BDI DEP",sp(D.BDI,D[v+r]),"CTL",sp(C.BDI,C[v+r]))
print("BDI-TAI",sp(D.BDI,D.STAI))
for st in("mean","median"):
    for which in("all","better"):
        t=T[T.valid]; t=t if which=="all" else t[t.acc==1]
        g=t[t.code.between(202,209)].groupby("s").rt.agg(st);n=t[t.code.between(210,217)].groupby("s").rt.agg(st)
        for G,nm in((D,"DEP"),(C,"CTL")):
            go,no=g.reindex(G.index),n.reindex(G.index); ok=go.notna()&no.notna()
            print(st,which,nm,ok.sum(),"nogo-go",sp(G.STAI[ok],(no-go)[ok]),"nogo",sp(G.STAI[ok],no[ok]),"go",sp(G.STAI[ok],go[ok]),"BDI",sp(G.BDI[ok],no[ok]))
P.to_pickle("P.pkl")
E
uv run --no-project --with pandas,scipy python beh3.py
```

```
grp
CTL    75
DEP    46
x       1
Name: count, dtype: int64            BDI                 STAI                  age          
          mean       std       mean       std       mean       std
grp                                                               
CTL   1.733333  1.654914  31.053333  5.489285  18.972973  1.216023
DEP  22.217391  4.898585  55.760870  7.081070  18.739130  1.143771
x          NaN       NaN        NaN       NaN        NaN       NaN sex  1.0  2.0
grp          
CTL   40   35
DEP   34   12
BDI TtestResult(statistic=np.float64(-33.317996585763346), pvalue=np.float64(3.5466732753578204e-62), df=np.float64(119.0))
STAI TtestResult(statistic=np.float64(-21.487336593580693), pvalue=np.float64(8.949302599727523e-43), df=np.float64(119.0))
age TtestResult(statistic=np.float64(1.0474913790391072), pvalue=np.float64(0.2970138498693606), df=np.float64(118.0))
ntr 219.9867 114.887 246.9783 108.572 TtestResult(statistic=np.float64(-1.2806622086397306), pvalue=np.float64(0.20280277601996038), df=np.float64(119.0))
train 0.6647 0.093 0.6554 0.091 TtestResult(statistic=np.float64(0.5389821440880244), pvalue=np.float64(0.590906094738388), df=np.float64(119.0))
testa 0.6546 0.114 0.664 0.118 TtestResult(statistic=np.float64(-0.4349446361514386), pvalue=np.float64(0.6643903776150357), df=np.float64(119.0))
aba 0.7844 0.28 0.7915 0.252 TtestResult(statistic=np.float64(-0.14039643236548713), pvalue=np.float64(0.8885841425983737), df=np.float64(119.0))
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sIL -m 20 https://www.uzh.ch/keyinst/loreta.htm | head -5; for u in https://www.uzh.ch/keyinst/loreta.htm http://www.uzh.ch/keyinst/NewLORETA/Software/Software.htm; do curl -sL -m 20 -w "%{http_code} %{size_download}\n" "$u" | sed 's/<[^>]*>/ /g' | grep -iE "download|window|exe|sloreta|zip|[0-9]{3} [0-9]+$" | head -12; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/cavanagh-2019; cat > entries/cavanagh-2019/pst.py <<'E'
"""Probabilistic selection task with EEG, OpenNeuro ds003474: loading and measures.

Everything is read into memory from the pinned snapshot; nothing is written to disk. Where a
parameter comes from is said beside it: "criterion" is the claim's criterion in
claims/cavanagh-2019.yaml (which cites the paper or its code), "code" is a script in the
dataset's own code/ folder (STEP1_PREPROC.m, APPLE_Dep.m, STEP2_PROCESS.m, STEP3_FIGURES.m),
"FASTER" is the toolbox those scripts call (github.com/sccn/FASTER), and "standard choice" is a
detail that neither gives and that is not expected to change a result.
"""
import io
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import signal, stats
from scipy.special import eval_legendre

DATASET, TAG = "ds003474", "1.1.0"
FS = 500
TIMES = np.arange(-2000, 2000, 2)                  # ms, epoch of -2 to 2 s (criterion)
KEEP = (TIMES >= -500) & (TIMES <= 1000)           # the 751 samples the code keeps
T = TIMES[KEEP]
FREX = np.logspace(0.01, 1.7, 50)                  # Hz (criterion, STEP2_PROCESS.m)
WIDTH = np.logspace(np.log10(3), np.log10(10), 50) / (2 * np.pi * FREX)
THETA = (FREX >= 4) & (FREX <= 8)                  # punishment region (Methods)
DELTA = (FREX >= 2) & (FREX <= 3)                  # reward region (Methods)
THETA_CODE, DELTA_CODE = slice(18, 27), slice(7, 14)     # code's bins 19:27 and 8:14
ROI_T = (T >= 200) & (T <= 400)
BASELINES = {"methods": (-200, 0), "code": (-300, -200)}  # ERP baselines (criterion)
RULES = ("apple", "eye", "template", "list")
# Channels the code interpolates by hand (APPLE_Dep.m), by the original participant number
HAND_BAD = {543: ["FC1"], 548: ["FC1"], 558: ["FC1"], 561: ["F2"], 562: ["FC1", "F2"]}
NON_EEG = ("CB1", "CB2", "HEOG", "VEOG", "EKG")

_files = None


def files():
    """File name to its record (size, id, version-pinned URL) in snapshot 1.1.0."""
    global _files
    if _files is None:
        query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
        request = urllib.request.Request(
            "https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as r:
            listing = json.load(r)["data"]["snapshot"]["files"]
        _files = {f["filename"]: f for f in listing if not f["directory"]}
    return _files


def read(name, tries=5):
    """The bytes of one file of the snapshot, in memory."""
    f = files()[name]
    for k in range(tries):
        try:
            with urllib.request.urlopen(f["urls"][0], timeout=120) as r:
                data = r.read()
            if len(data) == f["size"]:
                return data
        except OSError:
            if k == tries - 1:
                raise
        time.sleep(2 * (k + 1))
    raise OSError(f"{name}: incomplete after {tries} tries")


def path(sub, suffix):
    return f"{sub}/eeg/{sub}_task-ProbabilisticSelection_{suffix}"


def participants():
    """participants.tsv with the paper's groups: CTL BDI < 8, DEP BDI > 8 (STEP3_FIGURES.m)."""
    p = pd.read_csv(io.BytesIO(read("participants.tsv")), sep="\t").set_index("participant_id")
    p["group"] = np.where(p.BDI > 8, "DEP", np.where(p.BDI < 8, "CTL", "none"))
    return p


def all_events(subs):
    def one(s):
        return pd.read_csv(io.BytesIO(read(path(s, "events.tsv"))), sep="\t",
                           dtype={"value": str})
    files()
    with ThreadPoolExecutor(12) as ex:
        return dict(zip(subs, ex.map(one, subs)))


# ---------------------------------------------------------------- behaviour
def _is_stim(v):
    return v.isdigit() and (10 <= int(v) <= 21 or 200 <= int(v) <= 229)


def training_trials(ev):
    """One row per feedback, paired as STEP1_PREPROC.m does: the event before the feedback is the
    response, and the stimulus is the first stimulus code in the four events before that.
    The left stimulus is the better one for codes 10, 11, 14, 15, 18, 19; keypad2 is left."""
    v, t, rows = ev.value.tolist(), ev.onset.values, []
    for i, x in enumerate(v):
        if x not in ("94", "104"):
            continue
        hand = code = rt = np.nan
        if i and v[i - 1] in ("keypad1", "keypad2"):
            hand = int(v[i - 1][-1])
            for k in range(i - 2, max(i - 6, -1), -1):
                if _is_stim(v[k]):
                    code, rt = int(v[k]), (t[i - 1] - t[k]) * 1000
                    break
        acc = np.nan
        if not np.isnan(code):
            left_better = (code - 10) % 4 < 2 if code < 200 else code % 2 == 0
            acc = float((hand == 2) == left_better)
        rows.append((int(round(t[i] * FS)), code, hand, rt, acc, float(x == "94")))
    return pd.DataFrame(rows, columns=["sample", "code", "hand", "rt", "acc", "correct"])


def test_trials(ev):
    """One row per test stimulus (200 to 229). The response is the first key press before the next
    stimulus; one later than 4,000 ms, the task's limit, counts as none."""
    v, t, rows = ev.value.tolist(), ev.onset.values, []
    for i, x in enumerate(v):
        if not (_is_stim(x) and int(x) >= 200):
            continue
        hand = rt = np.nan
        for k in range(i + 1, len(v)):
            if _is_stim(v[k]):
                break
            if v[k] in ("keypad1", "keypad2"):
                hand, rt = int(v[k][-1]), (t[k] - t[i]) * 1000
                break
        answered = rt <= 4000
        better = answered and ((hand == 2) == (int(x) % 2 == 0))
        rows.append((int(x), hand, rt, answered, float(better)))
    return pd.DataFrame(rows, columns=["code", "hand", "rt", "answered", "better"])


PAIRS = {"test": (200, 229), "ab": (200, 201), "go": (202, 209), "nogo": (210, 217)}


def behaviour(events):
    """Accuracies under both readings of unanswered trials ("a" left out, "b" counted as not
    choosing the better stimulus) and the RT readings, one row per participant."""
    out = {}
    for s, ev in events.items():
        r, tr, te = {}, training_trials(ev), test_trials(ev)
        r["n_trials"], r["train"] = len(tr), tr.acc.mean()
        r["unanswered"] = int((~te.answered).sum())
        for name, (lo, hi) in PAIRS.items():
            q = te[te.code.between(lo, hi)]
            r[name + "_a"], r[name + "_b"] = q.better[q.answered].mean(), q.better.mean()
        for name in ("go", "nogo"):
            q = te[te.code.between(*PAIRS[name]) & te.answered]
            for which, z in (("all", q), ("better", q[q.better == 1])):
                r[f"rt_{name}_mean_{which}"] = z.rt.mean()
                r[f"rt_{name}_median_{which}"] = z.rt.median()
        for k in "ab":
            r["bias_" + k] = r["go_" + k] - r["nogo_" + k]
        out[s] = r
    return pd.DataFrame(out).T


# ---------------------------------------------------------------- statistics
def spearman(x, y):
    """Two-tailed Spearman correlation over complete pairs: rho, p, n."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r = stats.spearmanr(x[ok], y[ok])
    return float(r.statistic), float(r.pvalue), int(ok.sum())


def spearman_map(X, y):
    """Spearman correlation of y with every column of X (n x ...), with the t approximation of the
    p-value that Matlab's corr and scipy use."""
    n = len(y)
    a = stats.rankdata(X.reshape(n, -1), axis=0)
    b = stats.rankdata(y)
    a -= a.mean(0)
    b = b - b.mean()
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (a * b[:, None]).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum())
        p = 2 * stats.t.sf(np.abs(r) * np.sqrt((n - 2) / (1 - r ** 2)), n - 2)
    return r.reshape(X.shape[1:]), p.reshape(X.shape[1:])


def meng(r1, r2, rx, n):
    """mengz_JFC.m: absolute z and one-tailed p for two correlations sharing a variable."""
    m = (r1 ** 2 + r2 ** 2) / 2
    f = min(1, (1 - rx) / (2 * (1 - m)))
    h = (1 - f * m) / (1 - m)
    z = abs((np.arctanh(r1) - np.arctanh(r2)) * np.sqrt((n - 3) / (2 * (1 - rx) * h)))
    return float(z), float(stats.norm.sf(z))


# ---------------------------------------------------------------- reinforcement learning model
def _make_nll():
    from numba import njit

    @njit(cache=False)
    def nll(par, pair, better, correct, two):
        """Negative log likelihood. Equations 1 to 4; Q starts at 0.5; learning rates through a
        logistic and the gain through an exponential transform (criterion model-comparison)."""
        a_gain = 1 / (1 + np.exp(-par[0]))
        a_loss = 1 / (1 + np.exp(-par[1])) if two else a_gain
        beta = np.exp(par[2] if two else par[1])
        q = np.full((3, 2), 0.5)
        total = 0.0
        for i in range(len(pair)):
            c = 0 if better[i] == 1 else 1
            d = beta * (q[pair[i], 1 - c] - q[pair[i], c])
            total += np.log1p(np.exp(d)) if d < 30 else d
            pe = correct[i] - q[pair[i], c]
            q[pair[i], c] += (a_gain if correct[i] == 1 else a_loss) * pe
        return total
    return nll


_nll = None


def fit_model(tr, rng, starts=10):
    """Both models on one participant's training trials with a recorded choice. Nelder-Mead from 10
    starting points, the best kept (criterion). The spread of the starting points (learning rates
    logit uniform in -4 to 4, log gain uniform in -1 to 3) is a standard choice."""
    global _nll
    from scipy.optimize import minimize
    if _nll is None:
        _nll = _make_nll()
    k = tr[tr.acc.notna()]
    pair = ((k.code.values.astype(int) - 10) // 4).astype(np.int64)
    better, correct = k.acc.values.astype(np.int64), k.correct.values.astype(np.int64)
    out = {"n": len(k), "chance": len(k) * np.log(2)}
    for name, two in (("one", False), ("two", True)):
        best = None
        for _ in range(starts):
            x0 = np.r_[rng.uniform(-4, 4, 2 if two else 1), rng.uniform(-1, 3)]
            r = minimize(_nll, x0, args=(pair, better, correct, two), method="Nelder-Mead",
                         options=dict(maxiter=2000, maxfev=2000))
            if best is None or r.fun < best.fun:
                best = r
        out[name] = float(best.fun)
        out[name + "_converged"] = bool(best.success)
        x = best.x
        if two:
            out["gain"], out["loss"] = 1 / (1 + np.exp(-x[0])), 1 / (1 + np.exp(-x[1]))
            out["beta"] = np.exp(x[2])
    return out


def prediction_errors(tr, gain, loss):
    """Prediction error of every training trial under the two-rate model; NaN without a choice."""
    q, pe = np.full((3, 2), 0.5), np.full(len(tr), np.nan)
    for i, (code, acc, r) in enumerate(zip(tr.code, tr.acc, tr.correct)):
        if np.isnan(acc):
            continue
        p, c = int(code - 10) // 4, int(1 - acc)
        pe[i] = r - q[p, c]
        q[p, c] += (gain if r == 1 else loss) * pe[i]
    return pe


# ---------------------------------------------------------------- EEG
def load_eeg(sub):
    """Channel names and the continuous recording (channels x samples, float32, microvolts)."""
    ch = pd.read_csv(io.BytesIO(read(path(sub, "channels.tsv"))), sep="\t").name.tolist()
    raw = np.frombuffer(read(path(sub, "eeg.fdt")), dtype="<f4").reshape(-1, len(ch)).T
    return ch, raw


def electrode_positions(sub="sub-001"):
    e = pd.read_csv(io.BytesIO(read(path(sub, "electrodes.tsv"))), sep="\t", na_values="n/a")
    return {n: np.array(xyz, float) for n, *xyz in e[["name", "x", "y", "z"]].values}


def hurst(x):
    """FASTER's hurst_exponent.m."""
    size, xs, ys = 1, [], []
    while len(x) > 4:
        xs.append(size)
        ys.append(size * x.std(ddof=1))
        n = len(x) // 2
        x = (x[1:2 * n:2] + x[0:2 * n:2]) * 0.5
        size *= 2
    if min(ys) <= 0:
        return np.nan
    return np.polyfit(np.log(xs), np.log(ys), 1)[0]


def outliers(v, z=3):
    """min_z_JFC.m: beyond 3 SD of the mean, after FASTER's median subtraction (no effect)."""
    v = np.where(np.isfinite(v), v, np.nanmean(v))
    s = v.std(ddof=1)
    return np.abs(v - v.mean()) > z * s if s > 0 else np.zeros(len(v), bool)


def bad_channels(flat, xyz, ref):
    """FASTER's variance (with its quadratic correction for the distance from the reference) and
    Hurst exponent, the two channel measures APPLE_Dep.m uses."""
    var = flat.var(1, ddof=1)
    dist = np.linalg.norm(xyz - xyz[ref], axis=1)
    fit = np.polyval(np.polyfit(dist, var, 2), dist)
    h = np.array([hurst(c) for c in flat])
    return outliers(var - fit) | outliers(h)


def bad_epochs(X):
    """FASTER's epoch deviation, variance and amplitude range (channels x samples x epochs)."""
    channel_mean = X.mean((1, 2))
    deviation = np.abs(X.mean(1) - channel_mean[:, None]).mean(0)
    variance = X.var(1, ddof=1).mean(0)
    spread = (X.max(1) - X.min(1)).mean(0)
    return outliers(deviation) | outliers(variance) | outliers(spread)


def spline_weights(xyz, bad):
    """Spherical spline interpolation (Perrin et al. 1989, order 4, 7 terms, as in EEGLAB)."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    cos = np.clip(u @ u.T, -1, 1)
    g = sum((2 * n + 1) / (n * (n + 1)) ** 4 * eval_legendre(n, cos) for n in range(1, 8))
    g /= 4 * np.pi
    good = ~bad
    k = good.sum()
    lhs = np.vstack([np.c_[g[np.ix_(good, good)], np.ones(k)], np.r_[np.ones(k), 0]])
    inv = np.linalg.pinv(lhs)[:, :k]
    return np.c_[g[np.ix_(bad, good)], np.ones(bad.sum())] @ inv


def ica(X, n_comp, seed):
    """Infomax ICA after PCA to n_comp dimensions. runica (APPLE_Dep.m) maximises the infomax
    likelihood by stochastic steps; Picard (Ablin et al. 2018) maximises the same likelihood with a
    quasi-Newton method, which is faster. Fitted on every second sample (250 Hz; the recordings
    are low-pass filtered at 100 Hz). Returns unmixing and mixing matrices, components ordered by
    the variance they explain, as runica orders them."""
    from picard import picard
    Y = X[:, ::2].astype(float)
    Y = Y - Y.mean(1, keepdims=True)
    val, vec = np.linalg.eigh(Y @ Y.T / Y.shape[1])
    val, vec = val[::-1][:n_comp], vec[:, ::-1][:, :n_comp]
    white = (vec / np.sqrt(val)).T
    _, W, _, n_iter = picard(white @ Y, ortho=False, extended=False, whiten=False, centering=False,
                             max_iter=200, tol=1e-4, return_n_iter=True, random_state=seed)
    unmix, mix = W @ white, (vec * np.sqrt(val)) @ np.linalg.inv(W)
    power = (mix ** 2).sum(0) * ((unmix @ Y) ** 2).mean(1)
    order = np.argsort(power)[::-1]
    return unmix[order], mix[:, order], n_iter


def pick(r):
    """APPLE_Dep.m: values beyond 3 SD of all components' values, or the largest one if none."""
    z = np.abs((r - r.mean()) / r.std(ddof=1)) > 3
    return np.flatnonzero(z) if z.any() else np.array([np.argmax(np.abs(r))])


def blink_components(unmix, mix, X, eye, xyz):
    """The two lists of candidates of APPLE_Dep.m: components correlated with the eye channel, and
    components whose map resembles a Gaussian (30 mm) around the most frontal electrode(s)."""
    act = unmix @ X.reshape(len(X), -1)
    act = act - act.mean(1, keepdims=True)
    e = eye.ravel() - eye.mean()
    r_eye = np.abs(act @ e) / np.sqrt((act ** 2).sum(1) * (e ** 2).sum())
    front = np.flatnonzero(xyz[:, 0] == xyz[:, 0].max())
    template = np.mean([np.exp(-((xyz - xyz[f]) ** 2).sum(1) / (2 * 30 ** 2)) for f in front], 0)
    r_map = np.array([np.corrcoef(m, template)[0, 1] for m in mix.T])
    return pick(r_eye), pick(r_map), r_eye


_taps = signal.firls(77, [0, 20, 23, FS / 2], [1, 1, 0, 0], fs=FS)


def erp_filter(X):
    """0.1 to 20 Hz (Methods), built as in STEP2_PROCESS.m over the joined epochs: eegfilt's
    least-squares FIR (3 cycles, 15% transition) forwards and backwards, then eegfiltfft's removal
    of the Fourier components up to 0.1 Hz."""
    shape = X.shape
    flat = X.reshape(shape[0], -1)
    flat = signal.filtfilt(_taps, [1.0], flat, axis=1)
    F = np.fft.rfft(flat, axis=1)
    F[:, np.fft.rfftfreq(flat.shape[1], 1 / FS) <= 0.1] = 0
    return np.fft.irfft(F, flat.shape[1], axis=1).reshape(shape)


def single_trial_power(x):
    """Morlet power of one channel (samples x epochs) by convolution over the joined epochs, as
    STEP2_PROCESS.m does; yields one frequency at a time."""
    from scipy import fft
    n_t, n_ep = x.shape
    tw = np.arange(-2 * FS, 2 * FS + 1) / FS
    n = n_t * n_ep + len(tw) - 1
    nf = fft.next_fast_len(n)
    F, half = fft.fft(x.T.ravel(), nf), (len(tw) - 1) // 2
    for f, s in zip(FREX, WIDTH):
        w = np.exp(2j * np.pi * f * tw) * np.exp(-tw ** 2 / (2 * s ** 2))
        y = fft.ifft(F * fft.fft(w, nf))[half:half + n_t * n_ep]
        yield (np.abs(y) ** 2).reshape(n_ep, n_t).T


def _coupling(X, pe):
    """Spearman correlation over trials of each row of X (samples x trials) with pe."""
    return spearman_map(X.T, pe)[0]


def _measures(X, correct, pe, tf):
    """All measures of one cleaned data set (60 channels x samples x trials, mastoid reference)."""
    out, fcz = {}, FCZ
    E = erp_filter(X)
    for name, (b0, b1) in BASELINES.items():
        B = E - E[:, (TIMES >= b0) & (TIMES <= b1)].mean(1, keepdims=True)
        B = B[:, KEEP]
        out["erp", name] = np.stack([B[:, :, correct == c].mean(2) for c in (0, 1)]).astype("f4")
        out["pe", name] = np.stack([_coupling(B[fcz][:, correct == c], pe[correct == c])
                                    for c in (0, 1)])
        split = []
        for c in (0, 1):
            a, D = np.abs(pe[correct == c]), B[fcz][:, correct == c]
            lo, hi = np.quantile(a, [0.33, 0.66], method="hazen")     # Matlab's quantile
            split.append([D[:, a <= lo].mean(1), D[:, a >= hi].mean(1)])
        out["split", name] = np.array(split)
    if tf:
        power, pc = np.zeros((2, 50, KEEP.sum())), np.full((2, 50, ROI_T.sum()), np.nan)
        base = (TIMES >= -300) & (TIMES <= -200)
        roi = np.flatnonzero(KEEP)[ROI_T]
        wanted = [THETA | np.isin(np.arange(50), np.r_[THETA_CODE]),
                  DELTA | np.isin(np.arange(50), np.r_[DELTA_CODE])]
        for i, P in enumerate(single_trial_power(X[fcz])):
            b = P[base].mean()
            for c in (0, 1):
                power[c, i] = 10 * np.log10(P[KEEP][:, correct == c].mean(1) / b)
                if wanted[c][i]:
                    pc[c, i] = _coupling(P[roi][:, correct == c], pe[correct == c])
        out["power"], out["power_pe"] = power.astype("f4"), pc
    return out


FCZ = None          # index of FCz among the 60 channels, set by process()


def process(sub, original_id, tr, pe, list_component, seed, orders=("methods", "code"),
            tf=(("methods", "apple"), ("methods", "list"), ("code", "apple"), ("code", "list"))):
    """Preprocess one recording and return its measures under every variant.

    orders: "methods" takes the mastoid reference after the ICA (Methods), "code" before epoch
    rejection and the ICA (APPLE_Dep.m). RULES: "apple" removes both of the code's candidate lists
    (reading b of the criterion), "eye" and "template" one of them, and "list" the component(s) at
    the place the authors' hand-made list gives, applied to this decomposition.
    """
    global FCZ
    ch, raw = load_eeg(sub)
    info = {"n_channels": len(ch), "n_samples": raw.shape[1], "n_feedback": len(tr),
            "raw_sd": float(np.median(raw.std(1)))}
    ok = (tr["sample"] >= 1000) & (tr["sample"] + 1000 <= raw.shape[1])
    tr, pe = tr[ok.values], pe[ok.values]
    names = [c for c in ch if c not in NON_EEG]
    idx = [ch.index(c) for c in names]
    window = tr["sample"].values[:, None] + np.arange(-1000, 1000)
    X = raw[idx][:, window].astype(float).transpose(0, 2, 1)
    eye = raw[ch.index("HEOG")][window].astype(float).T
    del raw
    X -= X.mean(1, keepdims=True)                                     # pop_rmbase, whole epoch
    pos = electrode_positions()
    xyz = np.array([pos[c] for c in names])
    ref, mast = names.index("FCZ"), [names.index("M1"), names.index("M2")]
    scalp = [i for i in range(len(names)) if i not in mast]
    names60 = [names[i] for i in scalp]
    FCZ = names60.index("FCZ")

    X = X - X[ref]                                                    # reference to FCz
    bad = bad_channels(X.transpose(0, 2, 1).reshape(len(X), -1), xyz, ref)
    info["fcz_flagged"] = bool(bad[ref])
    for c in HAND_BAD.get(original_id, []):
        bad[names.index(c)] = True
    info["bad_channels"] = [names[i] for i in np.flatnonzero(bad)]
    if bad.any():
        X[bad] = np.tensordot(spline_weights(xyz, bad), X[~bad], 1)

    out = {}
    for order in orders:
        if order == "code":
            Y, pos_y = (X - X[mast].mean(0))[scalp], xyz[scalp]
            n_comp = len(Y) - int(bad.sum())
        else:
            Y, pos_y = X, xyz
            n_comp = len(Y) - 1 - int(bad[np.arange(len(bad)) != ref].sum())
        rejected = bad_epochs(Y)
        Y, eye_y = Y[:, :, ~rejected], eye[:, ~rejected]
        t_y, pe_y = tr[~rejected], pe[~rejected]
        flat = Y.transpose(0, 2, 1).reshape(len(Y), -1)
        unmix, mix, n_iter = ica(flat, n_comp, seed)
        by_eye, by_map, r_eye = blink_components(unmix, mix, Y, eye_y, pos_y)
        chosen = {"eye": by_eye, "template": by_map, "apple": np.union1d(by_eye, by_map),
                  "list": np.array([int(list_component) - 1])}
        info[order] = {"rejected": int(rejected.sum()), "iterations": int(n_iter),
                       "components": n_comp, "r_eye": float(r_eye.max()),
                       **{k: v.tolist() for k, v in chosen.items()}}
        used = t_y.acc.notna().values                   # trials with a recorded choice (criterion)
        info[order]["trials"] = [int((t_y.correct[used] == c).sum()) for c in (0, 1)]
        for rule in RULES:
            k = chosen[rule]
            Z = Y - np.tensordot(mix[:, k] @ unmix[k], Y, 1)
            if order == "methods":
                Z = (Z - Z[mast].mean(0))[scalp]
            out[order, rule] = _measures(Z[:, :, used], t_y.correct.values[used].astype(int),
                                         pe_y[used], (order, rule) in tf)
    return {"info": info, "channels": names60, "measures": out}
E
cat > entries/cavanagh-2019/requirements.in <<'E'
matplotlib
numba
numpy
openpyxl
pandas
python-picard
scipy
E
cat > $TMPDIR/w/t1.py <<'E'
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time,zlib,resource; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
s=sys.argv[1]; P=pst.participants()
ev=pst.all_events([s])[s]; tr=pst.training_trials(ev)
t=time.time(); f=pst.fit_model(tr,np.random.default_rng(1)); print(f,time.time()-t)
t=time.time(); f=pst.fit_model(tr,np.random.default_rng(2)); print(f,time.time()-t)
pe=pst.prediction_errors(tr,f["gain"],f["loss"]); print("events vs samples", tr["sample"].head(3).tolist())
_i=pst.ica
def tim(*a):
    t=time.time(); r=_i(*a); print("ica",a[0].shape,time.time()-t,"it",r[2]); return r
pst.ica=tim
_m=pst._measures
def timm(*a):
    t=time.time(); r=_m(*a); print("meas",a[3],time.time()-t); return r
pst._measures=timm
t=time.time(); r=pst.process(s,int(P.Original_ID[s]),tr,pe,1,0); print(r["info"],"total",time.time()-t)
for k,m in r["measures"].items(): 
    e=m["erp","methods"][:,18]; tt=pst.T
    print(k,"FRN",e[0][tt==376]-e[0][tt==276],"RewP",e[1][(tt>=250)&(tt<=350)].mean(), "theta",m["power"][0][pst.THETA][:,pst.ROI_T].mean() if "power" in m else "")
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
E
(uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/t1.py sub-001 & uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/t1.py sub-002 > $TMPDIR/w/o2.txt 2>&1; wait); cat $TMPDIR/w/o2.txt
```

```
{'n': 119, 'chance': np.float64(82.48451448663349), 'one': 51.461619422785056, 'one_converged': True, 'two': 50.48272934965812, 'two_converged': True, 'gain': np.float64(0.14810588047018544), 'loss': np.float64(0.06777022098408919), 'beta': np.float64(6.994884203293075)} 1.0363256931304932
{'n': 119, 'chance': np.float64(82.48451448663349), 'one': 51.461619422814685, 'one_converged': True, 'two': 50.482729349342925, 'two_converged': True, 'gain': np.float64(0.14810403402274616), 'loss': np.float64(0.06776884091410447), 'beta': np.float64(6.99494102399504)} 0.04783463478088379
events vs samples [58348, 59782, 61276]
ica (62, 230000) 24.098632335662842 it 99
meas True 1.508178472518921
meas False 1.1038899421691895
meas False 1.0058598518371582
meas True 1.5294692516326904
ica (60, 228000) 11.745603799819946 it 54
meas True 1.841294527053833
meas False 1.3266031742095947
meas False 1.3080592155456543
meas True 1.8439068794250488
{'n_channels': 66, 'n_samples': 356405, 'n_feedback': 120, 'raw_sd': 8878.6376953125, 'fcz_flagged': False, 'bad_channels': ['FP1', 'FPZ', 'FP2'], 'methods': {'rejected': 5, 'iterations': 99, 'components': 58, 'r_eye': 0.8980522898061953, 'eye': [10], 'template': [10], 'apple': [10], 'list': [0], 'trials': [43, 71]}, 'code': {'rejected': 6, 'iterations': 54, 'components': 57, 'r_eye': 0.8971963092999459, 'eye': [5], 'template': [5], 'apple': [5], 'list': [0], 'trials': [42, 71]}} total 52.95805740356445
('methods', 'apple') FRN [-0.08896399] RewP -0.35063908 theta 5.246947
('methods', 'eye') FRN [-0.08896399] RewP -0.35063908 theta 
('methods', 'template') FRN [-0.08896399] RewP -0.35063908 theta 
('methods', 'list') FRN [-0.0725377] RewP -0.10115141 theta 4.942387
('code', 'apple') FRN [-0.4754405] RewP -0.36838704 theta 5.137912
('code', 'eye') FRN [-0.4754405] RewP -0.36838704 theta 
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/scale.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]="1"
import sys; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
from scipy import signal
from concurrent.futures import ThreadPoolExecutor
subs=["sub-001","sub-002","sub-005","sub-008","sub-029","sub-052","sub-061","sub-116"]
ev=pst.all_events(subs)
def one(s):
    ch,raw=pst.load_eeg(s); tr=pst.training_trials(ev[s]); i=[ch.index(c) for c in("FCZ","PZ","OZ","M1","M2","HEOG","VEOG","FP1")]
    x=raw[i].astype(float); b,a=signal.butter(2,[1,20],"band",fs=500); y=signal.filtfilt(b,a,x,axis=1); y=y[:, 2000:-2000]
    f,p=signal.welch(x,500,nperseg=2000,axis=1); al=np.sqrt(p[:,(f>=8)&(f<=12)].sum(1)*.25)
    ref=x-x[3:5].mean(0); z=signal.filtfilt(b,a,ref,axis=1)
    w=tr["sample"].values; w=w[(w>1000)&(w<x.shape[1]-1000)]; e=z[0][w[:,None]+np.arange(-100,300)].mean(0)
    return s,np.round(x.mean(1),1),np.round(x.std(1),1),np.round(y.std(1),2),np.round(al,3),"ERP range",round(np.ptp(e),2), "smallest step",np.unique(np.abs(np.diff(raw[i[0]])))[:3]
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(one,subs): print(*r)
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/scale.py
```

```
sub-001 [ -19.8  -13.3  -61.   -28.4  -11.2  -26.3 -145.6  -30.8] [8838.9 8862.6 8821.6 8967.5 8909.6 8913.  8898.7 8956.1] [1699.38 1629.89 1470.13 1542.96 1609.97 1408.96 1580.11 1581.38] [827.563 781.33  818.558 765.866 698.02  779.386 701.202 737.057] ERP range 30.77 smallest step [0.         0.00014687 0.00014782]
sub-002 [36.4 34.8 23.1 31.4 33.8 41.1 51.1 54.6] [3103.4 3099.9 3122.7 3141.  3129.4 3017.7 3100.7 3088.7] [ 7.59  8.66 10.39 14.36 15.   32.88 20.25 24.83] [28.746 17.785 26.13  16.054 21.281 13.385 24.989 15.768] ERP range 19.98 smallest step [0.         0.00014687 0.00014782]
sub-005 [-14.9 -14.8 -21.6 -15.6 -15.2  -2.    7.2 -11.8] [  8.3   5.5  15.4  14.7  14.5 133.5  51.7  47.5] [ 4.66  3.06  7.35  9.25  8.91 76.38 26.63 27.52] [1.391 1.354 3.587 3.725 3.553 5.185 5.211 3.288] ERP range 23.05 smallest step [0.         0.00014687 0.00014782]
sub-008 [-10.3 -10.  -11.7  -9.1 -18.5   4.8   7.6  -2.7] [  7.7   5.6  11.5  16.2  16.8 140.4 125.6  88. ] [ 4.62  3.84  6.6   9.64  9.39 76.49 30.15 34.28] [ 2.338  2.275  3.174  4.6    4.31  10.052  5.842  5.643] ERP range 26.88 smallest step [0.         0.00014496 0.00014687]
sub-029 [-18.4 -20.9 -23.1 -22.  -19.4   3.5 278.6 -22.1] [   7.9    5.5   12.8   17.1   17.4   87.3 1008.1   38.7] [  4.94   3.02   6.61   9.67   9.39  51.31 917.52  23.96] [  1.306   0.971   2.31    3.074   2.92    4.977 127.582   3.151] ERP range 35.92 smallest step [0.         0.00014687 0.00014782]
sub-052 [25.3 18.7 18.  17.9  7.9  6.2 14.  30.4] [3187.6 3038.3 3071.8 3162.9 3059.3 3140.9 3114.5 3112.9] [17.73 18.21 19.08 21.1  18.97 67.66 16.93 31.92] [253.939 245.261 372.175 272.677 198.654 308.93  292.327 363.521] ERP range 33.07 smallest step [0.         0.00012207 0.00014496]
sub-061 [ -10.6  -25.   -17.4  -19.2  -19.  -323.    11.1  -17.2] [ 12.9   8.9  17.4  22.3  23.  117.7  82.  129.7] [ 6.66  4.67  8.72 11.13 11.14  0.14 35.32 55.75] [1.302 1.53  2.922 3.129 3.243 0.048 5.916 6.184] ERP range 52.64 smallest step [0. 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p="entries/cavanagh-2019/pst.py"; s=open(p).read()
a=s.index("def bad_epochs(X):"); b=s.index("def spline_weights")
s=s[:a]+'''def bad_epochs(X):
    """FASTER's epoch deviation, variance and amplitude range (channels x epochs x samples)."""
    channel_mean = X.mean((1, 2))
    deviation = np.abs(X.mean(2) - channel_mean[:, None]).mean(0)
    variance = X.var(2, ddof=1).mean(0)
    spread = (X.max(2) - X.min(2)).mean(0)
    return outliers(deviation) | outliers(variance) | outliers(spread)


'''+s[b:]
a=s.index("def ica(X, n_comp, seed):"); b=s.index("def pick(r):")
s=s[:a]+'''ICA_SAMPLES = 150_000


def ica(flat, n_comp, tol=1e-3):
    """Infomax ICA after PCA to n_comp dimensions. runica (APPLE_Dep.m) maximises the infomax
    likelihood by stochastic steps; Picard (Ablin et al. 2018) maximises the same likelihood with a
    quasi-Newton method, which is faster. It starts from the identity, as runica does, so nothing
    is random. Fitted on every k-th sample, k the largest that keeps 150,000 samples and at least 2
    (instantaneous mixing does not depend on the sampling rate). Returns unmixing and mixing
    matrices, components ordered by the variance they explain, as runica orders them."""
    from picard import picard
    Y = flat[:, ::max(2, flat.shape[1] // ICA_SAMPLES)].astype(float)
    Y -= Y.mean(1, keepdims=True)
    val, vec = np.linalg.eigh(Y @ Y.T / Y.shape[1])
    val, vec = val[::-1][:n_comp], vec[:, ::-1][:, :n_comp]
    white = (vec / np.sqrt(val)).T
    _, W, _, n_iter = picard(white @ Y, ortho=False, extended=False, whiten=False, centering=False,
                             max_iter=300, tol=tol, w_init=np.eye(n_comp), return_n_iter=True)
    unmix, mix = W @ white, (vec * np.sqrt(val)) @ np.linalg.inv(W)
    power = (mix ** 2).sum(0) * ((unmix @ Y) ** 2).mean(1)
    order = np.argsort(power)[::-1]
    return unmix[order], mix[:, order], n_iter


'''+s[b:]
s=s.replace('''def blink_components(unmix, mix, X, eye, xyz):''','''def blink_components(mix, act, eye, xyz):''')
s=s.replace('''    act = unmix @ X.reshape(len(X), -1)
    act = act - act.mean(1, keepdims=True)
    e = eye.ravel() - eye.mean()
    r_eye = np.abs(act @ e) / np.sqrt((act ** 2).sum(1) * (e ** 2).sum())
''','''    e = eye.ravel().astype(float)
    e = (e - e.mean()) / e.std()
    r_eye = np.array([abs(float(np.mean((a - a.mean()) * e))) / a.std()
                      for a in (row.astype(float) for row in act)])
''')
a=s.index("def erp_filter(X):")
s=s[:a]+'''def erp_filter(X):
    """0.1 to 20 Hz (Methods), built as in STEP2_PROCESS.m over the joined epochs (channels x
    epochs x samples): eegfilt's least-squares FIR (3 cycles, 15% transition) forwards and
    backwards, then eegfiltfft's removal of the Fourier components up to 0.1 Hz."""
    from scipy import fft
    out = np.empty(X.shape, "f4")
    for i, x in enumerate(X):
        y = signal.oaconvolve(x.ravel().astype(float), _kernel, mode="same")
        F = fft.rfft(y)
        F[fft.rfftfreq(len(y), 1 / FS) <= 0.1] = 0
        out[i] = fft.irfft(F, len(y)).reshape(x.shape)
    return out


def single_trial_power(x):
    """Morlet power of one channel (epochs x samples) by convolution over the joined epochs, as
    STEP2_PROCESS.m does; yields one frequency at a time."""
    from scipy import fft
    tw = np.arange(-2 * FS, 2 * FS + 1) / FS
    n = x.size + len(tw) - 1
    nf = fft.next_fast_len(n)
    F, half = fft.fft(x.ravel().astype(float), nf), (len(tw) - 1) // 2
    for f, s in zip(FREX, WIDTH):
        w = np.exp(2j * np.pi * f * tw) * np.exp(-tw ** 2 / (2 * s ** 2))
        y = fft.ifft(F * fft.fft(w, nf))[half:half + x.size]
        yield (y.real ** 2 + y.imag ** 2).reshape(x.shape)


def _coupling(X, pe):
    """Spearman correlation over trials (rows of X) with the prediction error, per sample."""
    return spearman_map(X, pe)[0]


def fcz_measures(x, correct, pe, tf):
    """All FCz measures of one cleaned data set (epochs x samples, mastoid reference)."""
    out = {}
    E = erp_filter(x[None])[0].astype(float)
    sets = [correct == c for c in (0, 1)]                 # incorrect, correct feedback
    for name, (b0, b1) in BASELINES.items():
        B = (E - E[:, (TIMES >= b0) & (TIMES <= b1)].mean(1, keepdims=True))[:, KEEP]
        out["erp", name] = np.stack([B[k].mean(0) for k in sets])
        out["pe", name] = np.stack([_coupling(B[k], pe[k]) for k in sets])
        split = []
        for k in sets:
            a = np.abs(pe[k])
            lo, hi = np.quantile(a, [0.33, 0.66], method="hazen")     # Matlab's quantile
            split.append([B[k][a <= lo].mean(0), B[k][a >= hi].mean(0)])
        out["split", name] = np.array(split)
    if tf:
        power, pc = np.zeros((2, 50, KEEP.sum())), np.full((2, 50, ROI_T.sum()), np.nan)
        base = (TIMES >= -300) & (TIMES <= -200)
        roi = np.flatnonzero(KEEP)[ROI_T]
        bins = np.arange(1, 51)
        wanted = [THETA | ((bins >= 19) & (bins <= 27)), DELTA | ((bins >= 8) & (bins <= 14))]
        for i, P in enumerate(single_trial_power(x)):
            b = P[:, base].mean()
            for c, k in enumerate(sets):
                power[c, i] = 10 * np.log10(P[k][:, KEEP].mean(0) / b)
                if wanted[c][i]:
                    pc[c, i] = _coupling(P[k][:, roi], pe[k])
        out["power"], out["power_pe"] = power, pc
    return out


VARIANTS_TF = (("methods", "apple"), ("methods", "list"), ("code", "apple"))


def process(sub, original_id, tr, pe, list_component):
    """Preprocess one recording and return its FCz measures under every variant.

    Order: "methods" takes the mastoid reference after the ICA (Methods), "code" before epoch
    rejection and the ICA (APPLE_Dep.m). RULES: "apple" removes both of the code's candidate lists
    (reading b of the criterion), "eye" and "template" one of them, and "list" the component at the
    place the authors' hand-made list gives, applied to this decomposition. The ERPs of all 60
    channels are kept for the main variant.
    """
    ch, raw = load_eeg(sub)
    info = {"n_channels": len(ch), "n_samples": raw.shape[1], "n_feedback": len(tr)}
    ok = ((tr["sample"] >= 1000) & (tr["sample"] + 1000 <= raw.shape[1])).values
    tr, pe = tr[ok], pe[ok]
    names = [c for c in ch if c not in NON_EEG]
    window = tr["sample"].values[:, None] + np.arange(-1000, 1000)
    X = np.empty((len(names), *window.shape), "f4")
    for i, c in enumerate(names):
        x = raw[ch.index(c)][window]
        X[i] = x - x.mean(1, keepdims=True, dtype=float)              # pop_rmbase, whole epoch
    eye = raw[ch.index("HEOG")][window]
    del raw
    pos = electrode_positions()
    xyz = np.array([pos[c] for c in names])
    ref, mast = names.index("FCZ"), [names.index("M1"), names.index("M2")]
    scalp = [i for i in range(len(names)) if i not in mast]

    X -= X[ref].copy()                                                # reference to FCz
    bad = bad_channels(X.reshape(len(X), -1).astype(float), xyz, ref)
    info["fcz_flagged"] = bool(bad[ref])
    for c in HAND_BAD.get(original_id, []):
        bad[names.index(c)] = True
    info["bad_channels"] = [names[i] for i in np.flatnonzero(bad)]
    if bad.any():
        X[bad] = np.tensordot(spline_weights(xyz, bad).astype("f4"), X[~bad], 1)

    out = {}
    for order in ("methods", "code"):
        if order == "code":
            X = (X - X[mast].mean(0))[scalp]
            pos_x, kept = xyz[scalp], [names[i] for i in scalp]
            n_comp = len(X) - int(bad.sum())
        else:
            pos_x, kept = xyz, names
            n_comp = len(X) - 1 - int(bad[np.arange(len(bad)) != ref].sum())
        rejected = bad_epochs(X)
        Y, eye_y, t_y, pe_y = X[:, ~rejected], eye[~rejected], tr[~rejected], pe[~rejected]
        flat = Y.reshape(len(Y), -1)
        unmix, mix, n_iter = ica(flat, n_comp)
        act = unmix.astype("f4") @ flat
        by_eye, by_map, r_eye = blink_components(mix, act, eye_y, pos_x)
        chosen = {"eye": by_eye, "template": by_map, "apple": np.union1d(by_eye, by_map),
                  "list": np.array([int(list_component) - 1])}
        used = t_y.acc.notna().values                   # trials with a recorded choice (criterion)
        correct = t_y.correct.values[used].astype(int)
        info[order] = {"rejected": int(rejected.sum()), "iterations": int(n_iter),
                       "components": n_comp, "r_eye": float(r_eye.max()),
                       "trials": [int((correct == c).sum()) for c in (0, 1)],
                       **{k: v.tolist() for k, v in chosen.items()}}
        f = kept.index("FCZ")
        for rule in RULES:
            k = chosen[rule]

            def clean(i):
                return Y[i] - np.tensordot(mix[i, k].astype("f4"), act[k], 1).reshape(Y[i].shape)
            m = (clean(kept.index("M1")) + clean(kept.index("M2"))) / 2 if order == "methods" else 0
            out[order, rule] = fcz_measures((clean(f) - m)[used], correct, pe_y[used],
                                            (order, rule) in VARIANTS_TF)
            if (order, rule) == ("methods", "apple"):
                topo = {b: [] for b in BASELINES}
                for i in scalp:
                    E = erp_filter((clean(i) - m)[used][None])[0].astype(float)
                    avg = np.stack([E[correct == c].mean(0) for c in (0, 1)])
                    for b, (b0, b1) in BASELINES.items():
                        z = avg - avg[:, (TIMES >= b0) & (TIMES <= b1)].mean(1, keepdims=True)
                        topo[b].append(z[:, KEEP])
                out["topography"] = {b: np.array(v).astype("f4") for b, v in topo.items()}
        del act, flat, Y
    return {"info": info, "channels": [names[i] for i in scalp], "measures": out}
'''
s=s.replace("_taps = signal.firls(77, [0, 20, 23, FS / 2], [1, 1, 0, 0], fs=FS)","_taps = signal.firls(77, [0, 20, 23, FS / 2], [1, 1, 0, 0], fs=FS)\n_kernel = np.convolve(_taps, _taps[::-1])           # forwards and backwards in one pass")
s=s.replace('THETA_CODE, DELTA_CODE = slice(18, 27), slice(7, 14)     # code\'s bins 19:27 and 8:14','THETA_CODE, DELTA_CODE = slice(18, 27), slice(7, 14)     # the code\'s bins 19:27 and 8:14')
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py
cat > $TMPDIR/w/t2.py <<'E'
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time,resource; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
s,tol=sys.argv[1],float(sys.argv[2]); P=pst.participants()
tr=pst.training_trials(pst.all_events([s])[s]); f=pst.fit_model(tr,np.random.default_rng(1))
pe=pst.prediction_errors(tr,f["gain"],f["loss"])
_i=pst.ica
def tim(a,n):
    t=time.time(); r=_i(a,n,tol); print("ica",a.shape,round(time.time()-t,1),"it",r[2]); return r
pst.ica=tim
t=time.time(); r=pst.process(s,int(P.Original_ID[s]),tr,pe,1); print(s,tol,r["info"],"total",time.time()-t)
tt=pst.T; w=(tt>=250)&(tt<=350)
for k,m in r["measures"].items():
    if k=="topography": continue
    e=m["erp","methods"]
    print(k,"FRN",round((e[0][tt==376]-e[0][tt==276])[0],3),"RewP",round(e[1][w].mean(),3),"frnpe",round(-m["pe","methods"][0][(tt>=276)&(tt<=376)].mean(),4),"theta",round(m["power"][0][pst.THETA][:,pst.ROI_T].mean(),3) if "power" in m else "")
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
E
U="uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/t2.py"
($U sub-001 1e-3 >$TMPDIR/w/a1 2>&1 & $U sub-002 1e-3 >$TMPDIR/w/a2 2>&1 & $U sub-002 1e-4 >$TMPDIR/w/a3 2>&1 & $U sub-061 1e-3 >$TMPDIR/w/a4 2>&1 & wait); cat $TMPDIR/w/a?; date -u
```

```
ica (62, 228000) 16.6 it 41
ica (60, 230000) 16.5 it 43
sub-001 0.001 {'n_channels': 66, 'n_samples': 356405, 'n_feedback': 120, 'fcz_flagged': False, 'bad_channels': ['FP1', 'FPZ', 'FP2'], 'methods': {'rejected': 6, 'iterations': 41, 'components': 58, 'r_eye': 0.8979165881659377, 'trials': [43, 70], 'eye': [11], 'template': [35], 'apple': [11, 35], 'list': [0]}, 'code': {'rejected': 5, 'iterations': 43, 'components': 57, 'r_eye': 0.8968254141535831, 'trials': [43, 71], 'eye': [7], 'template': [51], 'apple': [7, 51], 'list': [0]}} total 40.295103788375854
('methods', 'apple') FRN 16.086 RewP 9.225 frnpe 0.244 theta 5.262
('methods', 'eye') FRN 16.236 RewP 9.121 frnpe 0.2429 theta 
('methods', 'template') FRN 17.365 RewP 25.379 frnpe 0.2997 theta 
('methods', 'list') FRN 17.514 RewP 25.223 frnpe 0.297 theta 4.911
('code', 'apple') FRN 15.978 RewP 9.405 frnpe 0.2515 theta 5.269
('code', 'eye') FRN 15.952 RewP 9.415 frnpe 0.2511 theta 
('code', 'template') FRN 17.547 RewP 25.241 frnpe 0.2995 theta 
('code', 'list') FRN 17.528 RewP 25.228 frnpe 0.299 theta 
0.897292 GB
ica (62, 694000) 31.5 it 48
ica (60, 698000) 19.6 it 51
sub-002 0.001 {'n_channels': 66, 'n_samples': 648991, 'n_feedback': 360, 'fcz_flagged': False, 'bad_channels': ['FP1', 'FPZ', 'FP2', 'FC6'], 'methods': {'rejected': 13, 'iterations': 48, 'components': 57, 'r_eye': 0.37110370267707893, 'trials': [173, 174], 'eye': [21], 'template': [31], 'apple': [21, 31], 'list': [0]}, 'code': {'rejected': 11, 'iterations': 51, 'components': 56, 'r_eye': 0.37253562100109433, 'trials': [175, 174], 'eye': [15], 'template': [34], 'apple': [15, 34], 'list': [0]}} total 68.85857772827148
('methods', 'apple') FRN 3.805 RewP 16.685 frnpe 0.0321 theta 1.534
('methods', 'eye') FRN 7.009 RewP 17.626 frnpe 0.0544 theta 
('methods', 'template') FRN 12.531 RewP 23.31 frnpe 0.0109 theta 
('methods', 'list') FRN 15.814 RewP 24.239 frnpe 0.034 theta 2.392
('code', 'apple') FRN 7.214 RewP 17.737 frnpe 0.0497 theta 2.02
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/def ica(flat, n_comp, tol=1e-3):/def ica(flat, n_comp, tol=1e-4):/' entries/cavanagh-2019/pst.py
cat >> entries/cavanagh-2019/pst.py <<'E'


def hand_list():
    """The authors' hand-made list of components (code/Bad_ICAs.xlsx), by participant number."""
    b = pd.read_excel(io.BytesIO(read("code/Bad_ICAs.xlsx")), header=None)
    return dict(zip(b[0].astype(int), b[1]))


def _job(args):
    return args[0], process(*args)


def process_all(jobs, workers=4, done=None):
    """process() for every job, the longest recordings first, in `workers` processes."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    jobs = sorted(jobs, key=lambda j: -files()[path(j[0], "eeg.fdt")]["size"])
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for f in as_completed([ex.submit(_job, j) for j in jobs]):
            sub, result = f.result()
            out[sub] = result
            if done:
                done(sub, result)
    return dict(sorted(out.items()))
E
cat > $TMPDIR/w/full.py <<'E'
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time,zlib,pickle; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
O=os.environ["TMPDIR"]+"/w/res/"; os.makedirs(O,exist_ok=True)
P=pst.participants(); ev=pst.all_events(P.index); H=pst.hand_list()
seed=zlib.crc32(b"cavanagh-2019/model-comparison"); trs={s:pst.training_trials(ev[s]) for s in P.index}
t=time.time(); fits={}
for sd in (seed,seed+1000,seed+2000,seed+3000,seed+4000):
    g=np.random.default_rng(sd); fits[sd]={s:pst.fit_model(trs[s],g) for s in P.index}
print("fits",time.time()-t,flush=True)
pickle.dump((ev,fits,P),open(O+"../fits.pkl","wb"))
f=fits[seed]; jobs=[]
for s in P.index:
    if os.path.exists(O+s+".pkl"): continue
    h=H.get(P.Original_ID[s],1); h=1 if not np.isfinite(h) else h
    jobs.append((s,int(P.Original_ID[s]),trs[s],pst.prediction_errors(trs[s],f[s]["gain"],f[s]["loss"]),h))
t=time.time()
def done(s,r):
    pickle.dump(r,open(O+s+".pkl","wb")); n=len(os.listdir(O))
    if n%20==0: print(n,round(time.time()-t),flush=True)
pst.process_all(jobs,4,done); print("all",time.time()-t)
E
date -u; uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/full.py; date -u; free -g | head -2
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"],len(nb["cells"]))
for c in nb["cells"][:7]+nb["cells"][-3:]: print("-----",c["cell_type"],c.get("id"),c["metadata"]); print("".join(c["source"])[:2500])
E
ls schemas; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])"; tail -c 5500 attempts/fouke-2025-01.yaml; cat questions/README.md | head -40
```

```
Tue Dec 29 19:14:48 UTC 2026
entries/cavanagh-2019/pst.py:247: RuntimeWarning: overflow encountered in exp
  out["gain"], out["loss"] = 1 / (1 + np.exp(-x[0])), 1 / (1 + np.exp(-x[1]))
fits 38.79711318016052
20 576
40 1124
60 1627
80 2184
100 2569
120 2773
all 2793.3465662002563
Tue Dec 29 20:02:05 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5 59
----- markdown 55a2264c {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 333 more lines not kept]
```

**Agent**

All 122 recordings are processed in 47 minutes: inside the 60-minute limit, but I'd like it faster. First, the results.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an.py <<'E'
import sys,os,glob,pickle; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np,pandas as pd
from scipy import stats
W=os.environ["TMPDIR"]+"/w/"
ev,fits,P=pickle.load(open(W+"fits.pkl","rb")); R={os.path.basename(f)[:-4]:pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"res/*.pkl"))}
B=pst.behaviour(ev); P=P.join(B); D=(P.group=="DEP").values; C=(P.group=="CTL").values; T=pst.T
subs=list(P.index); tai=P.STAI.values; bdi=P.BDI.values
w=lambda a,b:(T>=a)&(T<=b)
F=pd.DataFrame(next(iter(fits.values()))).T.astype(float)
A=D|C
print("R2",[(1-F[k]/F.chance)[A].mean() for k in("one","two")],"AIC",[(2*n+2*F[k])[A].mean() for n,k in((2,"one"),(3,"two"))],[(n+2*F[k])[A].mean() for n,k in((3,"one"),(5,"two"))])
for sd,f in fits.items():
    f=pd.DataFrame(f).T.astype(float); d=2*(f.one-f.two)[A].mean(); print("LLR",d,stats.chi2.sf(d,1),[ (f[k][C].median(),f[k][D].median(),stats.mannwhitneyu(f[k][C],f[k][D]).pvalue) for k in("gain","loss","beta")])
for k in("gain","loss","beta"): print(k,"TAI",pst.spearman(tai[D],F[k][D]),"BDI",pst.spearman(bdi[D],F[k][D]))
inf=pd.DataFrame({s:{"fcz":r["info"]["fcz_flagged"],"nbad":len(r["info"]["bad_channels"]),"rej":r["info"]["methods"]["rejected"],"inc":r["info"]["methods"]["trials"][0],"cor":r["info"]["methods"]["trials"][1],"reye":r["info"]["methods"]["r_eye"],"it":r["info"]["methods"]["iterations"],"eye":r["info"]["methods"]["eye"],"tem":r["info"]["methods"]["template"]} for s,r in R.items()}).T
print(inf.drop(columns=["eye","tem"]).astype(float).describe().round(2)); print("eye0",(inf.eye.map(lambda x:x==[0])).sum(),"tem0",(inf.tem.map(lambda x:x==[0])).sum(),"same",(inf.eye.map(tuple)==inf.tem.map(tuple)).sum())
sp=lambda a,b:"%.3f/%.3f"%pst.spearman(a[D],b[D])[:2]
bias,go,no=[P[k+"_a"].values.astype(float) for k in("bias","go","nogo")]
for o in("methods","code"):
  for r in pst.RULES:
    for b in pst.BASELINES:
      e=np.array([R[s]["measures"][o,r]["erp",b] for s in subs]); c=np.array([R[s]["measures"][o,r]["pe",b] for s in subs]); sl=np.array([R[s]["measures"][o,r]["split",b] for s in subs])
      frn=(e[:,0,T==376]-e[:,0,T==276])[:,0]; rew=e[:,1][:,w(250,350)].mean(1); fp=-c[:,0][:,w(276,376)].mean(1); rp=c[:,1][:,w(250,350)].mean(1)
      t=lambda v:"%.2f"%stats.ttest_ind(v[C],v[D])[0]
      dN=(sl[:,0,:,T==376]-sl[:,0,:,T==276]) ; dN=dN.reshape(-1,2) if dN.shape[0]!=1 else dN[0]; dR=sl[:,1][:,:,w(250,350)].mean(2)
      print(o,r,b,"m",frn.mean().round(1),rew.mean().round(1),"t",t(frn),t(rew),t(fp),t(rp),"| FRN-TAI",sp(tai,frn),"Rew-BDI",sp(bdi,rew),"Rew-TAI",sp(tai,rew),"FRN-BDI",sp(bdi,frn),"| FRNPE-TAI",sp(tai,fp),"BDI",sp(bdi,fp),"RewPE",sp(tai,rp),sp(bdi,rp),"| bias",sp(fp,bias),"go",sp(fp,go),"nogo",sp(fp,no),"| pe0 t","%.1f %.1f"%(stats.ttest_1samp(fp[A],0)[0],stats.ttest_1samp(rp[A],0)[0]),"split","%.2f %.2f"%(stats.ttest_rel(dN[C,1],dN[C,0])[0],stats.ttest_rel(dR[C,1],dR[C,0])[0]))
from scipy import ndimage
for v in pst.VARIANTS_TF:
    p=np.array([R[s]["measures"][v]["power"] for s in subs]); pp=np.array([R[s]["measures"][v]["power_pe"] for s in subs])
    for nm,th,de in(("methods",pst.THETA,pst.DELTA),("bins",np.isin(range(50),range(18,27)),np.isin(range(50),range(7,14)))):
        pt=p[:,0][:,th][:,:,pst.ROI_T].mean((1,2)); rd=p[:,1][:,de][:,:,pst.ROI_T].mean((1,2)); ppt=-pp[:,0][:,th].mean((1,2))
        print(v,nm,"theta-TAI",sp(tai,pt),"bias",sp(pt,bias),"nogo",sp(pt,no),"go",sp(pt,go),"delta",sp(rd,bias),sp(rd,no),sp(rd,go),"delta-BDI",sp(bdi,rd),"TAI",sp(tai,rd),"CTL",["%.2f/%.3f"%pst.spearman(a[C],b[C])[:2] for a in(pt,rd) for b in(bias,no,go)],"PWRPE",sp(tai,ppt),sp(ppt,bias))
        for g in(C,D): 
            m=p[g].mean(0)[:,:,pst.ROI_T].mean(2); print("   peak",pst.FREX[m[0].argmax()],pst.FREX[m[1].argmax()],"theta p/r",m[0][th].mean(),m[1][th].mean(),"delta p/r",m[0][de].mean(),m[1][de].mean())
    for c,y,n in((0,tai,"pun-TAI"),(1,bdi,"rew-BDI"),(0,bdi,"pun-BDI"),(1,tai,"rew-TAI")):
        r,q=pst.spearman_map(p[D,c],y[D]); lab,k=ndimage.label(q<=.05,np.ones((3,3)))
        for i in range(1,k+1):
            z=lab==i
            if z.sum()>200: f,t=np.where(z); print("  ",n,z.sum(),"r",r[z].mean().round(2),"Hz",pst.FREX[f.min()].round(1),pst.FREX[f.max()].round(1),"ms",T[t.min()],T[t.max()],"in theta",(z[pst.THETA][:,pst.ROI_T]).sum())
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/an.py 2>&1 | grep -v Warn
```

```
R2 [np.float64(0.15688940732497839), np.float64(0.18688202358805114)] AIC [np.float64(287.9861397536822), np.float64(281.2991348383942)] [np.float64(286.9861397536822), np.float64(280.2991348383942)]
LLR 8.687004915288009 0.003204868388200618 [(np.float64(0.2268960372356034), np.float64(0.0967004477643315), np.float64(0.05226750343550043)), (np.float64(0.014714393971868847), np.float64(0.01240382971407197), np.float64(0.4340748480269969)), (np.float64(5.052368063325489), np.float64(5.2419882984151), np.float64(0.5551802422362591))]
LLR 8.74666435886229 0.003101688821180372 [(np.float64(0.22689590616020547), np.float64(0.0966988347201775), np.float64(0.03586437192950457)), (np.float64(0.014714965135224857), np.float64(0.012403622583125794), np.float64(0.3459761237824879)), (np.float64(4.73245251966083), np.float64(5.241980350998909), np.float64(0.3826579572121406))]
LLR 8.829878146826085 0.0029633817301498696 [(np.float64(0.2268953630160866), np.float64(0.09670108185635126), np.float64(0.04218581745290138)), (np.float64(0.014714921513143898), np.float64(0.012403728660624572), np.float64(0.3855750752060748)), (np.float64(4.732455147124578), np.float64(5.241987297120162), np.float64(0.42163044755429346))]
LLR 8.53610362831396 0.003481701534022463 [(np.float64(0.23967446301379403), np.float64(0.096699178331146), np.float64(0.0682365284563266)), (np.float64(0.0257797681946221), np.float64(0.014430713485400091), np.float64(0.6790098938827543)), (np.float64(4.732454799069535), np.float64(5.120247024638473), np.float64(0.6595682581973318))]
LLR 8.73064364941004 0.003129060182881993 [(np.float64(0.23967588416192442), np.float64(0.09669897311670947), np.float64(0.01712123249217632)), (np.float64(0.025780351068164585), np.float64(0.012403380299552756), np.float64(0.1342029688159416)), (np.float64(4.498302303252511), np.float64(5.241993802574195), np.float64(0.2204181990429087))]
gain TAI (-0.028064613498236708, 0.8531180643963077, 46) BDI (-0.2691114944789683, 0.07052905841055
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an2.py <<'E'
exec(open(__import__("os").environ["TMPDIR"]+"/w/an.py").read().split("inf=pd.DataFrame")[0].split('print("R2"')[0])
from scipy import stats
m={}
for v in(("methods","apple"),("methods","eye"),("code","apple"),("methods","list")):
    e=np.array([R[s]["measures"][v]["erp","methods"] for s in subs]); m[v]=((e[:,0,T==376]-e[:,0,T==276])[:,0],e[:,1][:,w(250,350)].mean(1))
    f,r=m[v]; print(v,"median",np.median(f),np.median(r),"extreme FRN",[(subs[i],P.group.iloc[i],round(float(f[i]),1)) for i in np.argsort(-np.abs(f))[:6]],"Rew",[(subs[i],round(float(r[i]),1)) for i in np.argsort(-np.abs(r))[:6]])
for s in ("sub-001","sub-029","sub-045"): pass
big=[subs[i] for i in np.argsort(-np.abs(m["methods","apple"][0]))[:3]]
for s in big: print(s,{k:v for k,v in R[s]["info"].items()})
sc=np.array([np.abs(R[s]["measures"]["topography"]["methods"]).max() for s in subs]); print(sorted(zip(sc.round(),subs))[-8:])
for s in big[:2]:
    ch,raw=pst.load_eeg(s); tr=pst.training_trials(ev[s]); i=[ch.index(c) for c in ch[:]]
    k=tr["sample"].values; k=k[(k>1000)&(k<raw.shape[1]-1000)]
    X=raw[[ch.index(c) for c in("FCZ","CZ","M1","M2","PZ","HEOG")]][:,k[:,None]+np.arange(-1000,1000)]
    print(s,raw.shape,"epoch range FCz,CZ,M1,M2,PZ,HEOG: median",np.median(np.ptp(X,axis=2),1).round(),"max",np.ptp(X,axis=2).max(1).round(), "n>500uV",(np.ptp(X,axis=2)>500).sum(1))
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/an2.py 2>&1 | grep -v Warn
```

```
('methods', 'apple') median 9.397864465842723 14.325125633194755 extreme FRN [('sub-003', 'CTL', -4040.9), ('sub-033', 'CTL', 37.4), ('sub-092', 'DEP', 32.6), ('sub-110', 'DEP', 29.8), ('sub-056', 'CTL', 23.5), ('sub-103', 'DEP', 23.0)] Rew [('sub-003', 3797.4), ('sub-033', 34.7), ('sub-084', 29.9), ('sub-059', 27.5), ('sub-058', 26.8), ('sub-081', 26.1)]
('methods', 'eye') median 10.214810325325043 15.130285121688674 extreme FRN [('sub-003', 'CTL', -4036.2), ('sub-061', 'DEP', 78.9), ('sub-073', 'CTL', 55.0), ('sub-072', 'CTL', 54.6), ('sub-079', 'CTL', 38.0), ('sub-033', 'CTL', 37.7)] Rew [('sub-003', 3799.0), ('sub-072', 45.1), ('sub-061', 40.4), ('sub-091', 38.7), ('sub-084', 34.9), ('sub-033', 34.7)]
('code', 'apple') median 9.57926035824258 14.489057959610466 extreme FRN [('sub-003', 'CTL', -3620.1), ('sub-033', 'CTL', 38.0), ('sub-092', 'DEP', 33.0), ('sub-110', 'DEP', 29.6), ('sub-056', 'CTL', 23.6), ('sub-078', 'CTL', 23.1)] Rew [('sub-003', 3967.3), ('sub-033', 34.9), ('sub-084', 30.1), ('sub-059', 27.5), ('sub-058', 26.8), ('sub-107', 26.2)]
('methods', 'list') median 16.91147649137018 21.80971687139548 extreme FRN [('sub-003', 'CTL', -1502.4), ('sub-048', 'CTL', 65.0), ('sub-038', 'none', 58.9), ('sub-110', 'DEP', 54.0), ('sub-073', 'CTL', 51.5), ('sub-089', 'DEP', 47.7)] Rew [('sub-003', 6574.5), ('sub-038', 96.8), ('sub-076', 86.2), ('sub-017', 69.9), ('sub-119', 56.7), ('sub-006', 52.3)]
sub-003 {'n_channels': 66, 'n_samples': 258062, 'n_feedback': 60, 'fcz_flagged': False, 'bad_channels': ['FP1', 'M2'], 'methods': {'rejected': 1, 'iterations': 121, 'components': 59, 'r_eye': 0.8063414547345876, 'trials': [24, 35], 'eye': [7], 'template': [58], 'apple': [7, 58], 'list': [0]}, 'code': {'rejected': 2, 'iterations': 101, 'components': 58, 'r_eye': 0.7991702705675462, 'trials': [23, 35], 'eye': [4], 'template': [4], 'apple': [4], 'list': [0]}}
sub-033 {'n_channels': 66, 'n_samples': 725172, 'n_feedback': 357, 'fcz_flagged': False, 'bad_channels': ['FP1', 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 30 https://raw.githubusercontent.com/sccn/eeglab/master/functions/popfunc/eeg_interp.m | grep -n -A75 "spheric_spline" | sed -n '60,240p' | grep -v "^--$" | tail -110
cat > $TMPDIR/w/interp.py <<'E'
import sys,os,pickle,glob,collections; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
from scipy.special import eval_legendre
pos=pst.electrode_positions(); names=[n for n in pos if n not in pst.NON_EEG]; xyz=np.array([pos[n] for n in names])
def egl(xyz,bad,terms=7,alpha=0,dist=True):
    u=xyz/np.linalg.norm(xyz,axis=1,keepdims=True); d=np.linalg.norm(u[:,None]-u[None],axis=2)
    x=1-d if dist else np.clip(u@u.T,-1,1)
    g=sum((2*n+1)/(n*(n+1))**4*eval_legendre(n,x) for n in range(1,terms+1))/(4*np.pi); G=~bad;k=G.sum()
    A=g[np.ix_(G,G)]+alpha*np.eye(k)
    if dist: C=np.linalg.pinv(np.vstack([A,np.ones(k)]),rcond=1e-15)[:,:k]; M=np.eye(k)-1/k; return g[np.ix_(bad,G)]@C@M+1/k
    inv=np.linalg.pinv(np.vstack([np.c_[A,np.ones(k)],np.r_[np.ones(k),0]]))[:,:k]; return np.c_[g[np.ix_(bad,G)],np.ones(bad.sum())]@inv
for b in(["M2"],["M1"],["FP1","FPZ","FP2"],["FC1"],["FP1"]):
    bad=np.isin(names,b)
    print(b,"mine",np.abs(pst.spline_weights(xyz,bad)).sum(1).round(1),"eeglab",np.abs(egl(xyz,bad)).sum(1).round(2),"50 terms a1e-5",np.abs(egl(xyz,bad,50,1e-5,False)).sum(1).round(2))
c=collections.Counter()
for f in glob.glob(os.environ["TMPDIR"]+"/w/res/*.pkl"): c.update(pickle.load(open(f,"rb"))["info"]["bad_channels"])
print(c)
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/interp.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch2.py <<'E'
p="entries/cavanagh-2019/pst.py"; s=open(p).read()
a=s.index("def spline_weights"); b=s.index("ICA_SAMPLES = ")
s=s[:a]+'''def spline_weights(xyz, bad):
    """Weights of the good channels for each bad one: EEGLAB's spherical spline (spheric_spline in
    eeg_interp.m, which pop_interp calls), with its g function of one minus the chord length, order
    4 and 7 terms. The textbook form (g of the cosine) with 7 terms is close to singular for this
    montage and must not be used without regularisation."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    x = 1 - np.linalg.norm(u[:, None] - u[None], axis=2)
    g = sum((2 * n + 1) / (n * (n + 1)) ** 4 * eval_legendre(n, x) for n in range(1, 8))
    g /= 4 * np.pi
    good = ~bad
    k = good.sum()
    inv = np.linalg.pinv(np.vstack([g[np.ix_(good, good)], np.ones(k)]))[:, :k]
    return g[np.ix_(bad, good)] @ inv @ (np.eye(k) - 1 / k) + 1 / k


'''+s[b:]
s=s.replace('''    _, W, _, n_iter = picard(white @ Y, ortho''','''    _, W, _, n_iter = picard((white @ Y).astype(dtype), ortho''').replace("def ica(flat, n_comp, tol=1e-4):","def ica(flat, n_comp, tol=1e-4, dtype=\"f4\"):").replace("w_init=np.eye(n_comp)","w_init=np.eye(n_comp, dtype=dtype)")
s=s.replace('''    """All FCz measures of one cleaned data set (epochs x samples, mastoid reference)."""
    out = {}''','''    """All FCz measures of one cleaned data set (epochs x samples, mastoid reference). pe holds one
    row of prediction errors per set of model fits; the first is the one the claims use, and the
    others only enter the coupling and the split by prediction error."""
    out = {}
    pes, pe = pe, pe[0]''')
s=s.replace('''        out["pe", name] = np.stack([_coupling(B[k], pe[k]) for k in sets])
        split = []
        for k in sets:
            a = np.abs(pe[k])
            lo, hi = np.quantile(a, [0.33, 0.66], method="hazen")     # Matlab's quantile
            split.append([B[k][a <= lo].mean(0), B[k][a >= hi].mean(0)])
        out["split", name] = np.array(split)
''','''        coupling, splits = [], []
        for q in pes:
            coupling.append([_coupling(B[k], q[k]) for k in sets])
            split = []
            for k in sets:
                a = np.abs(q[k])
                lo, hi = np.quantile(a, [0.33, 0.66], method="hazen")     # Matlab's quantile
                split.append([B[k][a <= lo].mean(0), B[k][a >= hi].mean(0)])
            splits.append(split)
        out["pe", name], out["split", name] = np.array(coupling), np.array(splits)
''')
s=s.replace('''tr, pe = tr[ok], pe[ok]''','''tr, pe = tr[ok], pe[:, ok]''').replace("tr[~rejected], pe[~rejected]","tr[~rejected], pe[:, ~rejected]")
s=s.replace('''            out[order, rule] = fcz_measures((clean(f) - m)[used], correct, pe_y[used],
''','''            q = pe_y[:, used] if (order, rule) == ("methods", "apple") else pe_y[:1, used]
            out[order, rule] = fcz_measures((clean(f) - m)[used], correct, q,
''')
s=s.replace('''    eye = raw[ch.index("HEOG")][window]
''','''    eye = raw[ch.index("HEOG")][window]
    info["eye_range"] = {c: float(np.median(np.ptp(raw[ch.index(c)][window], axis=1)))
                         for c in ("HEOG", "VEOG")}
''')
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch2.py
cat > $TMPDIR/w/t3.py <<'E'
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import sys,time,resource; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np
s,tol,dt,n=sys.argv[1],float(sys.argv[2]),sys.argv[3],int(sys.argv[4]); P=pst.participants(); pst.ICA_SAMPLES=n
tr=pst.training_trials(pst.all_events([s])[s]); f=pst.fit_model(tr,np.random.default_rng(1))
pe=pst.prediction_errors(tr,f["gain"],f["loss"])[None]
_i=pst.ica; log=[]
def tim(a,k):
    t=time.time(); r=_i(a,k,tol,dt); log.append((round(time.time()-t,1),r[2])); return r
pst.ica=tim
t=time.time(); r=pst.process(s,int(P.Original_ID[s]),tr,pe,1); print(s,tol,dt,n,log,"total",round(time.time()-t,1),{k:(v if not isinstance(v,dict) else {a:v[a] for a in v if a in("eye","template","r_eye","HEOG","VEOG")}) for k,v in r["info"].items() if k in("bad_channels","methods","code","eye_range")})
tt=pst.T; w=(tt>=250)&(tt<=350)
for k in(("methods","apple"),("methods","eye"),("methods","list"),("code","apple")):
    m=r["measures"][k]; e=m["erp","methods"]
    print("  ",k,"FRN",round((e[0][tt==376]-e[0][tt==276])[0],3),"RewP",round(e[1][w].mean(),3),"frnpe",round(-m["pe","methods"][0,0][(tt>=276)&(tt<=376)].mean(),4))
E
U="uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/t3.py"
($U sub-002 1e-4 f8 150000 >$TMPDIR/w/b1 2>&1 & $U sub-002 1e-4 f4 150000 >$TMPDIR/w/b2 2>&1 & $U sub-002 1e-3 f4 100000 >$TMPDIR/w/b3 2>&1 & $U sub-003 1e-4 f4 150000 >$TMPDIR/w/b4 2>&1 & wait); cat $TMPDIR/w/b?; date -u
```

```
sub-002 0.0001 f8 150000 [(34.4, 62), (28.8, 78)] total 83.9 {'eye_range': {'HEOG': 386.67840576171875, 'VEOG': 139.835693359375}, 'bad_channels': ['FP1', 'FPZ', 'FP2', 'FC6'], 'methods': {'r_eye': 0.3691772780715665, 'eye': [0], 'template': [0]}, 'code': {'r_eye': 0.36481178990492313, 'eye': [0], 'template': [0]}}
   ('methods', 'apple') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('methods', 'eye') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('methods', 'list') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('code', 'apple') FRN 7.65 RewP 17.526 frnpe 0.0553
sub-002 0.0001 f4 150000 [(34.2, 61), (34.1, 76)] total 88.9 {'eye_range': {'HEOG': 386.67840576171875, 'VEOG': 139.835693359375}, 'bad_channels': ['FP1', 'FPZ', 'FP2', 'FC6'], 'methods': {'r_eye': 0.3691766721352963, 'eye': [0], 'template': [0]}, 'code': {'r_eye': 0.36482877159274085, 'eye': [0], 'template': [0]}}
   ('methods', 'apple') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('methods', 'eye') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('methods', 'list') FRN 7.244 RewP 17.543 frnpe 0.0546
   ('code', 'apple') FRN 7.651 RewP 17.525 frnpe 0.0553
sub-002 0.001 f4 100000 [(22.4, 52), (23.5, 55)] total 68.4 {'eye_range': {'HEOG': 386.67840576171875, 'VEOG': 139.835693359375}, 'bad_channels': ['FP1', 'FPZ', 'FP2', 'FC6'], 'methods': {'r_eye': 0.36981464465138547, 'eye': [0], 'template': [0]}, 'code': {'r_eye': 0.3646134889178269, 'eye': [0], 'template': [0]}}
   ('methods', 'apple') FRN 7.147 RewP 17.423 frnpe 0.055
   ('methods', 'eye') FRN 7.147 RewP 17.423 frnpe 0.055
   ('methods', 'list') FRN 7.147 RewP 17.423 frnpe 0.055
   ('code', 'apple') FRN 7.6 RewP 17.511 frnpe 0.0552
sub-003 0.0001 f4 150000 [(23.4, 124), (23.7, 153)] total 51.2 {'eye_range': {'HEOG': 412.69842529296875, 'VEOG': 136.76730346679688}, 'bad_channels': ['FP1', 'M2'], 'methods': {'r_eye': 0.8032970875748772, 'eye': [0], 'template': [0]}, 'code': {'r_eye': 0.7972537472763918, 'eye': [0], 'template': [0]}}
   ('methods', 'apple') FRN 12.909 RewP 5.17 frnpe 0.0186
   
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/cavanagh-2019/pst.py"; s=open(p).read()
s=s.replace("ICA_SAMPLES = 150_000","ICA_SAMPLES = 100_000").replace('tol=1e-4, dtype="f4"):','tol=1e-3):').replace("(white @ Y).astype(dtype)","white @ Y").replace("np.eye(n_comp, dtype=dtype)","np.eye(n_comp)")
s=s.replace("flat[:, ::max(2, flat.shape[1] // ICA_SAMPLES)]","flat[:, ::max(1, flat.shape[1] // ICA_SAMPLES)]")
s=s.replace('''    is random. Fitted on every k-th sample, k the largest that keeps 150,000 samples and at least 2
    (instantaneous mixing does not depend on the sampling rate).''','''    is random. Fitted on every k-th sample, k the largest that keeps 100,000 samples (instantaneous
    mixing does not depend on the sampling rate); that is about 30 samples per weight, above the 25
    APPLE_Dep.m asks for.''')
open(p,"w").write(s)
f=__import__("os").environ["TMPDIR"]+"/w/full.py"; t=open(f).read()
t=t.replace('/w/res/','/w/res2/').replace('print("fits"','g=np.random.default_rng(seed+1); fits["global"]={s:pst.fit_model(trs[s],g,100) for s in P.index}\nprint("fits"').replace('fits.pkl','fits2.pkl')
t=t.replace('pst.prediction_errors(trs[s],f[s]["gain"],f[s]["loss"])','np.array([pst.prediction_errors(trs[s],q[s]["gain"],q[s]["loss"]) for q in fits.values()])')
open(f,"w").write(t)
E
grep -n "150,000\|dtype" entries/cavanagh-2019/pst.py; date -u; uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/full.py 2>&1 | grep -v -i "warn\|out\["; date -u
```

```
86:                           dtype={"value": str})
268:    raw = np.frombuffer(read(path(sub, "eeg.fdt")), dtype="<f4").reshape(-1, len(ch)).T
471:        X[i] = x - x.mean(1, keepdims=True, dtype=float)              # pop_rmbase, whole epoch
Tue Dec 29 20:05:29 UTC 2026
fits 112.76185870170593
20 354
40 677
60 979
80 1282
100 1555
120 1779
all 1809.4346923828125
Tue Dec 29 20:37:36 UTC 2026
```

**Agent**

The rerun took 30 minutes for the EEG and 2 for the fits, comfortably inside the limit. Now the corrected statistics.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -e 's/fits.pkl/fits2.pkl/; s#w/res/#w/res2/#; s#"res/\*#"res2/*#' -e 's/c=np.array(\[R\[s\]\["measures"\]\[o,r\]\["pe",b\] for s in subs\])/c=np.array([R[s]["measures"][o,r]["pe",b][0] for s in subs])/; s/sl=np.array(\[R\[s\]\["measures"\]\[o,r\]\["split",b\] for s in subs\])/sl=np.array([R[s]["measures"][o,r]["split",b][0] for s in subs])/' an.py > an3.py
sed -i 's/dN=(sl\[:,0,:,T==376\]-sl\[:,0,:,T==276\]) ; dN=.*; dR=/dN=(sl[:,0][:,:,T==376]-sl[:,0][:,:,T==276])[:,:,0]; dR=/' an3.py
cat >> an3.py <<'E'
print("---- extremes / robust")
e=np.array([R[s]["measures"]["methods","apple"]["erp","methods"] for s in subs]); frn=(e[:,0,T==376]-e[:,0,T==276])[:,0]; rew=e[:,1][:,w(250,350)].mean(1)
print(sorted(frn.round(1))[:4],sorted(frn.round(1))[-4:],sorted(rew.round(1))[:4],sorted(rew.round(1))[-4:],"group means FRN",frn[C].mean(),frn[D].mean(),"Rew",rew[C].mean(),rew[D].mean())
er=pd.DataFrame({s:R[s]["info"]["eye_range"] for s in subs}).T; print("flat HEOG",[(s,round(v,2)) for s,v in er.HEOG.items() if v<20],"flat VEOG",[(s,round(v,2)) for s,v in er.VEOG.items() if v<20],"HEOG>VEOG",(er.HEOG>er.VEOG).sum())
for b in pst.BASELINES:
  for k in range(6):
    c=np.array([R[s]["measures"]["methods","apple"]["pe",b][k] for s in subs]); fp=-c[:,0][:,w(276,376)].mean(1); rp=c[:,1][:,w(250,350)].mean(1); sl=np.array([R[s]["measures"]["methods","apple"]["split",b][k] for s in subs]); dN=(sl[:,0][:,:,T==376]-sl[:,0][:,:,T==276])[:,:,0]; dR=sl[:,1][:,:,w(250,350)].mean(2)
    t1=stats.ttest_1samp(-c[A][:,0],0); t2=stats.ttest_1samp(c[A][:,1],0)
    print(b,k,"TAI",sp(tai,fp),"bias",sp(fp,bias),"go",sp(fp,go),"no",sp(fp,no),"t",stats.ttest_1samp(fp[A],0),stats.ttest_1samp(rp[A],0)[0],"every",(t1.pvalue[w(276,376)]<.05).mean(),(t2.pvalue[w(250,350)]<.05).mean(),"grp",stats.ttest_ind(fp[C],fp[D])[:2],stats.ttest_ind(rp[C],rp[D])[:2],"split",stats.ttest_rel(dN[C,1],dN[C,0])[:2],(dN[C,1]-dN[C,0]).mean(),stats.ttest_rel(dR[C,1],dR[C,0])[:2])
E
cd - >/dev/null; uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/an3.py 2>&1 | grep -v Warn | sed 's/np.float64(\([^)]*\))/\1/g'
```

```
R2 [0.15688940732497839, 0.18688202358805114] AIC [287.9861397536822, 281.2991348383942] [286.9861397536822, 280.2991348383942]
LLR 8.687004915288009 0.003204868388200618 [(0.2268960372356034, 0.0967004477643315, 0.05226750343550043), (0.014714393971868847, 0.01240382971407197, 0.4340748480269969), (5.052368063325489, 5.2419882984151, 0.5551802422362591)]
LLR 8.74666435886229 0.003101688821180372 [(0.22689590616020547, 0.0966988347201775, 0.03586437192950457), (0.014714965135224857, 0.012403622583125794, 0.3459761237824879), (4.73245251966083, 5.241980350998909, 0.3826579572121406)]
LLR 8.829878146826085 0.0029633817301498696 [(0.2268953630160866, 0.09670108185635126, 0.04218581745290138), (0.014714921513143898, 0.012403728660624572, 0.3855750752060748), (4.732455147124578, 5.241987297120162, 0.42163044755429346)]
LLR 8.53610362831396 0.003481701534022463 [(0.23967446301379403, 0.096699178331146, 0.0682365284563266), (0.0257797681946221, 0.014430713485400091, 0.6790098938827543), (4.732454799069535, 5.120247024638473, 0.6595682581973318)]
LLR 8.73064364941004 0.003129060182881993 [(0.23967588416192442, 0.09669897311670947, 0.01712123249217632), (0.025780351068164585, 0.012403380299552756, 0.1342029688159416), (4.498302303252511, 5.241993802574195, 0.2204181990429087)]
LLR 8.700085538052253 0.0031819511831385648 [(0.21201987206934855, 0.09669912185041425, 0.0723665878121054), (0.011362361678270616, 0.012403494219230763, 0.48258863500882476), (5.05236794838631, 5.241988193522708, 0.5409523081301288)]
gain TAI (-0.028064613498236708, 0.8531180643963077, 46) BDI (-0.2691114944789683, 0.07052905841055172, 46)
loss TAI (0.02812642982752798, 0.85279810099603, 46) BDI (-0.03091103773018244, 0.8384098832945492, 46)
beta TAI (0.10688043334460634, 0.4795802600842573, 46) BDI (-0.011993482639310786, 0.936946789532395, 46)
         fcz    nbad     rej     inc     cor    reye      it
count  122.0  122.00  122.00  122.00  122.00  122.00  122.00
mean     0.0    2.99    7.73   99.09
[... 86 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/a4c7780ce48c62d84820bce7724beb31/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ver.py <<'E'
import sys,io,json,urllib.request; sys.path.insert(0,"entries/cavanagh-2019")
import pst,numpy as np, scipy.io as sio, collections,pandas as pd
new=pst.files(); pst._files=None; pst.TAG="1.0.0"; old=pst.files(); pst._files=new
print("only old",[f for f in old if f not in new],"only new",[f for f in new if f not in old],"changed",[f for f in new if f in old and old[f]["id"]!=new[f]["id"]])
ids=collections.Counter(f["id"] for n,f in new.items() if n.endswith(".fdt")); print("dup fdt",max(ids.values()))
print("missing scripts",[x for x in("MODEL_RL.m","Vanilla.m","Vanilla2.m","SETUP_RLMEM.m","Data_4_Import.xlsx") if not any(x in f for f in new)])
print(json.loads(pst.read("participants.json"))["sex"])
for s in("sub-001","sub-061","sub-115"):
    m=sio.loadmat(io.BytesIO(pst.read(pst.path(s,"eeg.set"))),struct_as_record=False,squeeze_me=True); e=m["event"] if "event" in m else m["EEG"].event
    ev=pst.all_events([s])[s]; lat=np.array([x.latency for x in e],float); ty=[str(x.type) for x in e]
    print(s,len(lat),len(ev),"max onset diff (samples)",np.abs((lat-1)/500-ev.onset.values).max()*500,"types equal",ty==ev.value.astype(str).tolist())
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/ver.py; python tools/entry.py --help | head -30; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings'])[:3500])"; python3 -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s)[:2500])"
```

```
only old [] only new ['CHANGES'] changed ['README', 'dataset_description.json']
dup fdt 1
missing scripts ['MODEL_RL.m', 'Vanilla.m', 'Vanilla2.m', 'SETUP_RLMEM.m', 'Data_4_Import.xlsx']
{'Description': 'sex of the participant', 'Levels': {'one': 'female', 'two': 'male'}}
sub-001 768 768 max onset diff (samples) 0.0 types equal True
sub-061 454 454 max onset diff (samples) 0.0 types equal True
sub-115 783 783 max onset diff (samples) 0.0 types equal True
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/a4c7780ce48c62d84820bce7724beb31/dataviz/references; grep -n "#[0-9a-fA-F]\{6\}" $D/palette.md | head -50; date -u
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch3.py <<'E'
p="entries/cavanagh-2019/pst.py"; s=open(p).read()
a=s.index("            if (order, rule) == (\"methods\", \"apple\"):\n                topo"); b=s.index("        del act, flat, Y")
s=s[:a]+s[b:]
s=s.replace(''' The ERPs of all 60
    channels are kept for the main variant.
''','''
    pe has one row per set of model fits (fcz_measures).
''')
s=s.replace('''    return {"info": info, "channels": [names[i] for i in scalp], "measures": out}''','''    return {"info": info, "measures": out}''')
s+='''

# ---------------------------------------------------------------- tables over participants
def _w(lo, hi):
    return (T >= lo) & (T <= hi)


def erp_table(results, order="methods", rule="apple", base="methods", fit=0):
    """Per participant: FRN (376 minus 276 ms, incorrect), Rew-P (250 to 350 ms, correct), their
    coupling with the prediction error (punishment coupling times -1, for the absolute value), and
    the high minus low third of the absolute prediction error for both ERP measures."""
    rows = {}
    for s, r in results.items():
        m = r["measures"][order, rule]
        e, c, d = m["erp", base], m["pe", base][fit], m["split", base][fit]
        d = d[:, 1] - d[:, 0]
        rows[s] = {"frn": (e[0][T == 376] - e[0][T == 276])[0], "rew": e[1][_w(250, 350)].mean(),
                   "frn_pe": -c[0][_w(276, 376)].mean(), "rew_pe": c[1][_w(250, 350)].mean(),
                   "split_frn": (d[0][T == 376] - d[0][T == 276])[0],
                   "split_rew": d[1][_w(250, 350)].mean()}
    return pd.DataFrame(rows).T


def power_table(results, order="methods", rule="apple", bins="methods"):
    """Per participant: mean dB power and power coupling with the prediction error in the
    punishment (theta) and reward (delta) regions, bins from the Methods or from the code."""
    n = np.arange(50)
    th, de = (THETA, DELTA) if bins == "methods" else (np.isin(n, n[THETA_CODE]), np.isin(n, n[DELTA_CODE]))
    rows = {}
    for s, r in results.items():
        m = r["measures"][order, rule]
        p, c = m["power"][:, :, ROI_T], m["power_pe"]
        rows[s] = {"theta": p[0][th].mean(), "delta": p[1][de].mean(),
                   "theta_after_reward": p[1][th].mean(), "delta_after_punishment": p[0][de].mean(),
                   "theta_pe": -c[0][th].mean(), "delta_pe": c[1][de].mean()}
    return pd.DataFrame(rows).T


def clusters(X, y, region, alpha=0.05, smallest=500):
    """Clusters (8 neighbours) of pixels with p <= alpha in the map of Spearman correlations of y
    with power (participants x frequencies x samples), larger than `smallest` pixels."""
    from scipy import ndimage
    r, p = spearman_map(X, y)
    lab, n = ndimage.label(p <= alpha, np.ones((3, 3)))
    box = np.zeros_like(p, bool)
    box[np.ix_(region, ROI_T)] = True
    rows = []
    for i in range(1, n + 1):
        z = lab == i
        if z.sum() > smallest:
            f, t = np.where(z)
            rows.append({"pixels": int(z.sum()), "mean_rho": r[z].mean(), "hz_low": FREX[f.min()],
                         "hz_high": FREX[f.max()], "ms_from": T[t.min()], "ms_to": T[t.max()],
                         "in_region": int((z & box).sum()), "region_pixels": int(box.sum())})
    cols = ["pixels", "mean_rho", "hz_low", "hz_high", "ms_from", "ms_to", "in_region", "region_pixels"]
    return pd.DataFrame(rows, columns=cols), r, p
'''
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch3.py
cat > $TMPDIR/w/build.py <<'PYEOF'
import json,os,sys
W=os.environ["TMPDIR"]+"/w/"
sys.path.insert(0,W)
try: from concl import C,HEAD,SUMMARY,DATA
except ImportError: C,HEAD,SUMMARY,DATA={},"# x","## Summary",{}
cells=[]
def md(t): cells.append(dict(cell_type="markdown",metadata={},source=t.strip("\n")))
def code(t,*tags): cells.append(dict(cell_type="code",metadata={"tags":list(tags)} if tags else {},source=t.strip("\n"),outputs=[],execution_count=None))
import yaml
CL={c["id"]:c for c in yaml.safe_load(open("claims/cavanagh-2019.yaml"))["claims"]}
def claim(cid,src,title=None):
    c=CL[cid]; q=c.get("quote"); 
    md(f"### {cid}\n\n**Claim.** {c['statement'].strip()} ({c['source']}.)"+(f"\n\n> {q.strip()}" if q else f"\n\n{c['inferred'].strip()}"))
    code(src,"claim:"+cid); md(C.get(cid,"**Result: TODO.**"))
md(HEAD)
code('''
import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"            # the recordings run in parallel processes instead

import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import pst

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9,
                     "axes.edgecolor": "#c2c2c2", "axes.labelcolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, ORANGE = "#257de0", "#f47230"

people = pst.participants()
events = pst.all_events(people.index)
data = people.join(pst.behaviour(events))
CTL, DEP = (data.group == "CTL").values, (data.group == "DEP").values
BOTH = CTL | DEP
print("OpenNeuro", pst.DATASET, "snapshot", pst.TAG, "-", len(pst.files()), "files,", len(events), "recordings")


def ttest(x):
    """CTL against DEP, pooled variance, two-tailed (ttest2 in STEP3_FIGURES.m)."""
    a, b = [np.asarray(x[g], float) for g in (CTL, DEP)]
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    r = stats.ttest_ind(a, b)
    return r.statistic, r.pvalue, len(a) + len(b) - 2


def rho(x, y, group):
    r, p, n = pst.spearman(np.asarray(x, float)[group], np.asarray(y, float)[group])
    return r, p


def judge(r, p, expected, tolerance):
    """The criteria on one correlation: within tolerance and p < 0.05, or only sign and p < 0.05."""
    if p < 0.05 and abs(r - expected) <= tolerance:
        return "reproduced"
    return "partially" if p < 0.05 and np.sign(r) == np.sign(expected) else "not reproduced"
''')
md("## Data check")
code('''
print("Participants by group (BDI below 8 CTL, above 8 DEP; the paper has 75 and 46):")
print(data.group.value_counts().to_string())
print("\\nWithout scores:", people.index[people.BDI.isna()].tolist(), "original number", people.Original_ID[people.BDI.isna()].tolist())
print("Without age:", people.index[people.age.isna() & people.BDI.notna()].tolist())
print("Ranges: BDI %g to %g (CTL at most %g, DEP at least %g), TAI %g to %g, age %g to %g" % (
    data.BDI.min(), data.BDI.max(), data.BDI[CTL].max(), data.BDI[DEP].min(), data.STAI.min(), data.STAI.max(), data.age.min(), data.age.max()))
names = pst.files()
fdt = [f["id"] for n, f in names.items() if n.endswith("_eeg.fdt")]
print("\\nRecordings:", len(fdt), "; distinct checksums:", len(set(fdt)))
train = {s: pst.training_trials(e) for s, e in events.items()}
test = {s: pst.test_trials(e) for s, e in events.items()}
tr, te = pd.concat(train), pd.concat(test)
print("Training feedbacks:", len(tr), "; per participant %d to %d" % (data.n_trials.min(), data.n_trials.max()),
      "; without a recorded choice:", int(tr.acc.isna().sum()))
print("Test stimuli:", len(te), "; per participant %d to %d (the task has 120)" % (min(map(len, test.values())), max(map(len, test.values()))),
      "; no response within 4,000 ms:", int((~te.answered).sum()))
print("Test RT (ms), answered trials: median %.0f, range %.0f to %.0f" % (te.rt[te.answered].median(), te.rt[te.answered].min(), te.rt[te.answered].max()))
print("Feedback delay after the response is part of the task (50 to 100 ms); training RT median %.0f ms" % tr.rt.median())
''',"sanity")
md(DATA.get("sanity",""))
code('''
import io
label = {k: set() for k in ("keypad1", "keypad2")}
for e in events.values():
    for k in label:
        label[k] |= set(e.trial_type[e.value == k])
print("trial_type in events.tsv:", label)
k = tr[tr.acc.notna()].copy()
k["pair"] = ((k.code - 10) // 4).map({0: "A/B", 1: "C/D", 2: "E/F"})
k["left_is_better"] = (k.code - 10) % 4 < 2
for text, left in (("keypad1 is left (the files' label)", 1), ("keypad2 is left (the authors' code)", 2)):
    chose_better = (k.hand == left) == k.left_is_better
    share = k[chose_better].groupby("pair").correct.mean()
    print(f"If {text}: share 'correct' after choosing the better stimulus", share.round(3).to_dict())
print("The task's design: 0.8, 0.7, 0.6")
''',"finding-response-labels")
md(DATA.get("labels",""))
code('''
print("participants.tsv columns:", list(people.columns.drop("group")))
import openpyxl  # reads the spreadsheet in code/
sheet = pd.read_excel(io.BytesIO(pst.read("code/Data_4_BIDS.xlsx")))
print("code/Data_4_BIDS.xlsx columns:", list(sheet.columns))
present = "\\n".join(pst.files())
for f in ("Data_4_Import.xlsx", "MODEL_RL.m", "SETUP_RLMEM.m", "Vanilla.m", "Vanilla2.m"):
    print(f, "in the snapshot:", f in present)
code = pst.read("code/STEP3_FIGURES.m").decode("latin1")
print([line.strip() for line in code.splitlines() if "BDI_cog is" in line or "BDI_aff is" in line or "TheseData(:,37)=" in line])
''',"finding-bdi-subscales")
md(DATA.get("subscales",""))
code('''
thresh = pst.read("code/Run_Thresh.m").decode("latin1")
step2 = pst.read("code/STEP2_PROCESS.m").decode("latin1")
print([l.strip() for l in thresh.splitlines() if "ThisThreshold=" in l], "; Methods: 500 pixels")
print([l.strip() for l in step2.splitlines() if "B1=find" in l or "BASE=squeeze" in l], "; Methods: ERP baseline -200 to 0 ms")
''',"finding-code-differs")
md(DATA.get("codediff",""))
md("## Demographics and behaviour")
claim("table1-symptom-scores",'''
for name, col, want in (("BDI", "BDI", (1.73, 22.22)), ("TAI", "STAI", (31.05, 55.76))):
    t, p, df = ttest(data[col])
    print(f"{name}: CTL {data[col][CTL].mean():.2f} (SD {data[col][CTL].std():.2f}), DEP {data[col][DEP].mean():.2f} (SD {data[col][DEP].std():.2f}); paper {want}; t({df}) = {abs(t):.2f}, p = {p:.2g}")
''')
claim("table1-sex-differs-age-does-not",'''
table = pd.crosstab(data.group[BOTH], data.sex[BOTH].map({1: "women", 2: "men"}))
print(table.to_string())
for corrected in (False, True):
    chi2, p, _, _ = stats.chi2_contingency(table, correction=corrected)
    print(f"chi-square {'with' if corrected else 'without'} continuity correction: {chi2:.2f}, p = {p:.3f}")
t, p, df = ttest(data.age)
print(f"age: CTL {data.age[CTL].mean():.2f}, DEP {data.age[DEP].mean():.2f}; t({df}) = {t:.2f}, p = {p:.2f}")
''')
claim("table1-performance-no-group-difference",'''
paper = {"n_trials": "221, 256, t 1.61", "train": "0.66, 0.65, t 0.52", "test": "0.65, 0.66, t 0.34",
         "ab": "0.78, 0.78, t 0.01", "go": "0.64, 0.63, t 0.06", "nogo": "0.63, 0.64, t 0.37"}
for name, text in paper.items():
    for reading in (("",) if name in ("n_trials", "train") else ("_a", "_b")):
        x = data[name + reading]
        t, p, df = ttest(x)
        print(f"{name + reading:9s} CTL {x[CTL].mean():8.3f} (SD {x[CTL].std():.3f})  DEP {x[DEP].mean():8.3f} (SD {x[DEP].std():.3f})  t({df}) = {abs(t):.2f}, p = {p:.2f}   paper: {text}")
''')
claim("fig2a-anxiety-learning-bias",'''
for reading, text in (("a", "unanswered left out"), ("b", "unanswered counted as not better")):
    r, p = rho(data.STAI, data["bias_" + reading], DEP)
    c, pc = rho(data.STAI, data["bias_" + reading], CTL)
    print(f"({reading}) {text}: DEP rho {r:.3f}, p = {p:.4f} -> {judge(r, p, -0.37, 0.037)}; CTL rho {c:.3f}, p = {pc:.2f}")
print("Unanswered test trials in DEP:", int(data.unanswered[DEP].sum()), "of", 120 * 46)
fig, ax = plt.subplots(1, 3, figsize=(9, 2.8), sharex=True, constrained_layout=True)
for a, (col, name) in zip(ax, (("bias_a", "Go minus NoGo"), ("nogo_a", "NoGo accuracy"), ("go_a", "Go accuracy"))):
    a.scatter(data.STAI[DEP], data[col][DEP].astype(float), s=28, color=BLUE, edgecolor="white", linewidth=0.8)
    a.set_title("%s, rho %.2f" % (name, rho(data.STAI, data[col], DEP)[0]), color="#191919")
    a.set_xlabel("TAI, DEP group (n = 46)")
plt.show()
print("All 46 points are inside the axes of each panel.")
''')
claim("fig2a-anxiety-nogo-learning",'''
for reading in "ab":
    r, p = rho(data.STAI, data["nogo_" + reading], DEP)
    print(f"({reading}) DEP rho {r:.3f}, p = {p:.4f} -> {judge(r, p, 0.35, 0.035)}")
''')
claim("fig2a-anxiety-go-learning-null",'''
for reading in "ab":
    r, p = rho(data.STAI, data["go_" + reading], DEP)
    print(f"({reading}) DEP rho {r:.3f}, p = {p:.3f} (paper -0.16, p = 0.27)")
''')
rtsrc='''
RT = [(m, w) for m in ("mean", "median") for w in ("all", "better")]


def rt_table(group):
    rows = []
    for m, w in RT:
        go, nogo = data[f"rt_go_{m}_{w}"], data[f"rt_nogo_{m}_{w}"]
        row = {"RT": m, "trials": w, "n": int((go.notna() & nogo.notna())[group].sum())}
        for name, x in (("nogo-go", nogo - go), ("nogo", nogo), ("go", go)):
            row[name + " rho"], row[name + " p"] = rho(data.STAI, x, group)
        rows.append(row)
    return pd.DataFrame(rows)


rt = rt_table(DEP)
print(rt.round(4).to_string(index=False))
print("negative nogo-go: higher anxiety goes with relatively faster NoGo responses, the direction of Figure 2B")
for _, x in rt.iterrows():
    ok = x["nogo-go rho"] < 0 and x["nogo-go p"] >= 0.05
    print(x.RT, x.trials, "->", "reproduced" if ok and abs(abs(x["nogo-go rho"]) - 0.26) <= 0.026 else "partially" if ok else "not reproduced")
'''
claim("fig2b-anxiety-rt-bias",rtsrc)
claim("fig2b-anxiety-nogo-rt",'''
for _, x in rt.iterrows():
    print(f"{x.RT} over {x.trials} choices: rho {x['nogo rho']:.3f}, p = {x['nogo p']:.4f} -> {judge(x['nogo rho'], x['nogo p'], -0.36, 0.036)}")
''')
claim("fig2b-anxiety-go-rt-null",'''
for _, x in rt.iterrows():
    print(f"{x.RT} over {x.trials} choices: rho {x['go rho']:.3f}, p = {x['go p']:.3f} (paper -0.12, p = 0.42)")
''')
md("## Reinforcement learning model\n\nThe fits under the claim's seed are used everywhere below; the four further seeds and a fit from 100 starting points show how much the starting points matter. The 100-start fit is a check of whether 10 starts reach the maximum.")
code('''
started = time.time()
seed = zlib.crc32(b"cavanagh-2019/model-comparison")
fits = {}
for name, s, starts in [(f"seed+{k}", seed + k, 10) for k in (0, 1000, 2000, 3000, 4000)] + [("100 starts", seed + 1, 100)]:
    rng = np.random.default_rng(s)
    fits[name] = pd.DataFrame({x: pst.fit_model(train[x], rng, starts) for x in data.index}).T
MAIN = "seed+0"
print("fitted in %.0f s; training trials per fit %d to %d" % (time.time() - started, fits[MAIN].n.min(), fits[MAIN].n.max()))
for name, f in fits.items():
    print(name, "not converged:", int((~f.one_converged.astype(bool)).sum()), "one-rate,", int((~f.two_converged.astype(bool)).sum()), "two-rate; worse than the 100-start fit by more than 0.01:",
          int((f.two.astype(float) - fits["100 starts"].two.astype(float) > 0.01).sum()), "participants")
fits = {k: f.astype(float) for k, f in fits.items()}
''')
claim("model-comparison",'''
def compare(f, who):
    f = f[who]
    r2 = [100 * (1 - f[m] / f.chance).mean() for m in ("two", "one")]
    aic = [(2 * k + 2 * f[m]).mean() for m, k in (("two", 3), ("one", 2))]
    code_aic = [(2 * k - 1 + 2 * f[m]).mean() for m, k in (("two", 3), ("one", 2))]
    lr = 2 * (f.one - f.two).mean()
    return dict(r2_two=r2[0], r2_one=r2[1], aic_two=aic[0], aic_one=aic[1], aic_two_code=code_aic[0], aic_one_code=code_aic[1], lr=lr, p=stats.chi2.sf(lr, 1))


print("paper: pseudo-R2 18.45 and 15.63%, AIC 280 and 287, difference 8.17, p = 0.0043")
rows = {name: compare(f, BOTH) for name, f in fits.items()}
rows["seed+0, with participant 544"] = compare(fits[MAIN], np.ones(len(data), bool))
rows["seed+0, CTL"], rows["seed+0, DEP"] = compare(fits[MAIN], CTL), compare(fits[MAIN], DEP)
print(pd.DataFrame(rows).T.round(4).to_string())
''')
claim("table1-gain-learning-rate",'''
def groups(f, k):
    u = stats.mannwhitneyu(f[k][CTL], f[k][DEP], alternative="two-sided", method="asymptotic")
    return f[k][CTL].median(), f[k][DEP].median(), u.pvalue


print("paper: medians CTL 0.26, DEP 0.11, p = 0.008")
for name, f in fits.items():
    c, d, p = groups(f, "gain")
    print(f"{name:11s} gain learning rate: CTL {c:.3f}, DEP {d:.3f}, p = {p:.4f}")
''')
claim("table1-other-parameters-null",'''
for name, f in fits.items():
    print(name, *("; %s: CTL %.3f, DEP %.3f, p = %.3f" % ((k,) + groups(f, k)) for k in ("loss", "beta")))
print("paper: loss learning rate 0.06 and 0.01, p = 0.08; softmax gain 3.72 and 5.12, p = 0.11")
''')
md("## EEG\n\nEach recording is epoched around the training feedback, cleaned and reduced to its measures at FCz, as `pst.process` describes. The main variant follows the Methods: mastoid reference after the ICA, ERP baseline -200 to 0 ms, and both lists of blink candidates of APPLE_Dep.m removed (reading b of fig3b-rewp-depression). The variants are the code's order, the code's baseline (-300 to -200 ms), and removing only the component matched by the eye channel, only the one matched by the blink map, or the one at the place the authors' hand-made list gives.")
code('''
started = time.time()
hand = pst.hand_list()
jobs = []
for s in data.index:
    k = hand.get(int(data.Original_ID[s]), np.nan)
    pe = np.array([pst.prediction_errors(train[s], f.gain[s], f.loss[s]) for f in fits.values()])
    jobs.append((s, int(data.Original_ID[s]), train[s], pe, 1 if np.isnan(k) else int(k)))
results = pst.process_all(jobs)
print("processed %d recordings in %.0f min" % (len(results), (time.time() - started) / 60))
''')
code('''
rows = []
for s, r in results.items():
    i, m = r["info"], r["info"]["methods"]
    rows.append({"sub": s, "group": data.group[s], "bad_channels": len(i["bad_channels"]), "rejected": m["rejected"], "share_rejected": m["rejected"] / i["n_feedback"],
                 "incorrect": m["trials"][0], "correct": m["trials"][1], "ica_iterations": m["iterations"], "r_eye": m["r_eye"],
                 "HEOG_range": i["eye_range"]["HEOG"], "VEOG_range": i["eye_range"]["VEOG"], "eye": m["eye"], "template": m["template"], "apple": len(m["apple"]), "list": m["list"]})
q = pd.DataFrame(rows).set_index("sub")
print(q[["bad_channels", "rejected", "share_rejected", "incorrect", "correct", "ica_iterations", "r_eye", "apple"]].astype(float).describe().loc[["min", "50%", "max"]].round(2).to_string())
from collections import Counter
print("\\nInterpolated channels:", Counter(c for r in results.values() for c in r["info"]["bad_channels"]).most_common(8))
print("FCz itself interpolated in:", [s for s, r in results.items() if "FCZ" in r["info"]["bad_channels"]])
same = [set(a) == set(b) for a, b in zip(q.eye, q.template)]
print("Eye-channel and blink-map rules name the same component(s) in", sum(same), "of", len(q), "recordings")
for rule in ("eye", "template"):
    print(f"The {rule} rule names the component on the authors' list in", sum(set(a) == set(b) for a, b in zip(q[rule], q.list)), "recordings")
main = pst.erp_table(results)
print("\\nMain variant, all participants:")
print(main.join(data.group).groupby("group").agg(["mean", "std", "min", "max"]).T.unstack().round(3).to_string())
print("Rew-P above 0 (a response locked to the feedback events) in", int((main.rew > 0).sum()), "of", len(main))
''',"sanity")
md(DATA.get("eeg",""))
code('''
flat = q[["HEOG_range", "VEOG_range"]]
print("Median range within an epoch (microvolts), recordings where a channel stays below 20:")
print("HEOG:", flat.HEOG_range[flat.HEOG_range < 20].round(1).to_dict())
print("VEOG:", flat.VEOG_range[flat.VEOG_range < 20].round(1).to_dict())
print("HEOG larger than VEOG in", int((flat.HEOG_range > flat.VEOG_range).sum()), "of", len(flat), "; median HEOG %.0f, VEOG %.0f" % (flat.HEOG_range.median(), flat.VEOG_range.median()))
''',"finding-eye-channels")
md(DATA.get("eye",""))
code('''
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True, constrained_layout=True)
for c, (a, title) in enumerate(zip(ax, ("Incorrect feedback (FRN)", "Correct feedback (Rew-P)"))):
    for g, color, name in ((CTL, BLUE, "CTL"), (DEP, ORANGE, "DEP")):
        e = np.array([results[s]["measures"]["methods", "apple"]["erp", "methods"][c] for s in data.index[g]])
        a.plot(pst.T, e.mean(0), color=color, lw=2, label=f"{name} (n = {g.sum()})")
        print(title, name, "mean ERP from %.1f to %.1f microvolts" % (e.mean(0).min(), e.mean(0).max()))
    for t in ((276, 376), (250, 350))[c]:
        a.axvline(t, color="#c2c2c2", lw=1, ls="--")
    a.set_title(title, color="#191919")
    a.set_xlabel("ms from feedback, FCz")
ax[0].set_ylabel("microvolts")
ax[0].legend(frameon=False)
plt.show()

VARIANTS = [(o, r, b) for o in ("methods", "code") for r in pst.RULES for b in pst.BASELINES]
tables = {v: pst.erp_table(results, *v) for v in VARIANTS}
FITS = list(fits)
by_fit = {(name, b): pst.erp_table(results, base=b, fit=i) for i, name in enumerate(FITS) for b in pst.BASELINES}


def over_variants(measure, y, verdict):
    """One correlation in the DEP group under every variant, the main one first."""
    print("order    components  baseline    rho      p")
    for v in VARIANTS:
        r, p = rho(tables[v][measure], y, DEP)
        print(f"{v[0]:8s} {v[1]:10s} {v[2]:8s} {r:7.3f} {p:7.4f}  {verdict(r, p)}{'   <- main' if v == ('methods', 'apple', 'methods') else ''}")


def over_fits(measure, y, verdict):
    print("model fits, main variant:")
    for name in FITS:
        r, p = rho(by_fit[name, "methods"][measure], y, DEP)
        print(f"  {name:11s} {r:7.3f} {p:7.4f}  {verdict(r, p)}")


def null(r, p):
    return "no effect" if p >= 0.05 else "effect"
''')
gd='''
print("order    components  baseline   {A} t      p    {B} t      p")
for v in VARIANTS:
    a, b = ttest(tables[v].{a}), ttest(tables[v].{b})
    print(f"{{v[0]:8s}} {{v[1]:10s}} {{v[2]:8s}} {{a[0]:7.2f}} {{a[1]:6.3f}}  {{b[0]:7.2f}} {{b[1]:6.3f}}{{'   <- main' if v == ('methods', 'apple', 'methods') else ''}}")
'''
claim("erp-amplitudes-no-group-difference",gd.format(A="FRN",B="Rew-P",a="frn",b="rew"))
claim("fig3a-frn-anxiety-null",'''over_variants("frn", data.STAI, null)
print("paper: rho 0.23, p = 0.13")''')
claim("eeg-pe-coupling-no-group-difference",gd.format(A="FRN-PE",B="RewP-PE",a="frn_pe",b="rew_pe")+'''
print("model fits, main variant:")
for name in FITS:
    a, b = ttest(by_fit[name, "methods"].frn_pe), ttest(by_fit[name, "methods"].rew_pe)
    print(f"  {name:11s} FRN-PE t = {a[0]:.2f}, p = {a[1]:.4f}; RewP-PE t = {b[0]:.2f}, p = {b[1]:.3f}")
''')
claim("fig3cd-pe-coupling-robust",'''
def robust(order, rule, base, fit, who):
    c = np.array([results[s]["measures"][order, rule]["pe", base][fit] for s in data.index[who]])
    pun, rew = -c[:, 0][:, (pst.T >= 276) & (pst.T <= 376)], c[:, 1][:, (pst.T >= 250) & (pst.T <= 350)]
    out = []
    for x in (pun, rew):
        m = stats.ttest_1samp(x.mean(1), 0)
        out += [x.mean(), m.statistic, m.pvalue, (stats.ttest_1samp(x, 0).pvalue < 0.05).mean()]
    return out


cols = ["pun mean", "pun t", "pun p", "pun share of samples", "rew mean", "rew t", "rew p", "rew share of samples"]
rows = {" ".join(v): robust(*v, 0, BOTH) for v in VARIANTS}
rows["main, with participant 544"] = robust("methods", "apple", "methods", 0, np.ones(len(data), bool))
rows["main, CTL only"], rows["main, DEP only"] = robust("methods", "apple", "methods", 0, CTL), robust("methods", "apple", "methods", 0, DEP)
for i, name in enumerate(FITS):
    rows["main, fits " + name] = robust("methods", "apple", "methods", i, BOTH)
print("p: coupling averaged over the window (reading b); share of samples: with p < 0.05, 1 needed for reading (a)")
print(pd.DataFrame(rows, index=cols).T.round(4).to_string())
''')
claim("fig3c-frn-pe-anxiety",'''verdict = lambda r, p: judge(r, p, 0.43, 0.043)
over_variants("frn_pe", data.STAI, verdict)
over_fits("frn_pe", data.STAI, verdict)''')
claim("frn-pe-learning-bias",'''verdict = lambda r, p: judge(r, p, -0.35, 0.035)
over_variants("frn_pe", data.bias_a, verdict)
over_fits("frn_pe", data.bias_a, verdict)
print("unanswered test trials counted as not better (b): rho %.3f, p = %.4f" % rho(main.frn_pe, data.bias_b, DEP))''')
claim("frn-pe-go-not-nogo",'''
def both(t, go, nogo):
    (r, p), (rn, pn) = rho(t.frn_pe, data[go], DEP), rho(t.frn_pe, data[nogo], DEP)
    v = judge(r, p, -0.37, 0.037) if pn >= 0.05 else "not reproduced"
    return f"Go {r:7.3f} (p = {p:.4f})  NoGo {rn:7.3f} (p = {pn:.3f})  {v}"


for v in VARIANTS:
    print(f"{' '.join(v):26s}", both(tables[v], "go_a", "nogo_a"), "  <- main" if v == ("methods", "apple", "methods") else "")
for name in FITS:
    print(f"main, fits {name:15s}", both(by_fit[name, "methods"], "go_a", "nogo_a"))
print(f"{'main, unanswered (b)':26s}", both(main, "go_b", "nogo_b"))
print("paper: Go -0.37 (p = 0.01), NoGo 0.14 (p = 0.37)")
''')
claim("fig5ab-ctl-pe-split-erps",'''
def split(t):
    out = []
    for m in ("split_frn", "split_rew"):
        x = t[m][CTL]
        r = stats.ttest_1samp(x, 0)          # the paired t test, on high minus low
        out += [x.mean(), r.statistic, r.pvalue]
    return out


rows = {" ".join(v): split(tables[v]) for v in VARIANTS if v[2] == "methods"}
rows.update({"main, fits " + n: split(by_fit[n, "methods"]) for n in FITS})
print("High minus low third of absolute prediction error, 75 CTL (microvolts, paired t):")
print(pd.DataFrame(rows, index=["P3-N2 diff", "t", "p", "Rew-P diff", "t ", "p "]).T.round(5).to_string())
d = np.array([[results[s]["measures"]["methods", "apple"]["split", "methods"][0][c] for c in (0, 1)] for s in data.index[CTL]])
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True, constrained_layout=True)
for c, (a, title) in enumerate(zip(ax, ("After incorrect feedback", "After correct feedback"))):
    a.axhline(0, color="#c2c2c2", lw=1)
    a.plot(pst.T, (d[:, c, 1] - d[:, c, 0]).mean(0), color=BLUE, lw=2)
    for t in ((276, 376), (250, 350))[c]:
        a.axvline(t, color="#c2c2c2", lw=1, ls="--")
    a.set_title(title, color="#191919")
    a.set_xlabel("ms from feedback, FCz, CTL")
    w = (d[:, c, 1] - d[:, c, 0]).mean(0)
    print(title, "difference wave from %.2f to %.2f microvolts, largest at %d ms" % (w.min(), w.max(), pst.T[w.argmax()]))
ax[0].set_ylabel("high minus low PE (microvolts)")
plt.show()
''')
md("## Time-frequency power")
claim("fig4ab-theta-and-delta",'''
def power_maps(v, group):
    return np.array([results[s]["measures"][v]["power"] for s in data.index[group]])


for v in pst.VARIANTS_TF:
    for g, name in ((CTL, "CTL"), (DEP, "DEP")):
        m = power_maps(v, g).mean(0)[:, :, pst.ROI_T].mean(2)
        t = pst.power_table(results, *v)[g].mean()
        print(f"{' '.join(v):14s} {name}: peak after punishment {pst.FREX[m[0].argmax()]:.2f} Hz ({m[0].max():.2f} dB), after reward {pst.FREX[m[1].argmax()]:.2f} Hz ({m[1].max():.2f} dB); "
              f"theta region {t.theta:.2f} against {t.theta_after_reward:.2f} dB (punishment, reward), delta region {t.delta:.2f} against {t.delta_after_punishment:.2f} dB (reward, punishment)")
''')
tfmap='''
Y_ANX = data.STAI.values[DEP]


def show_clusters(v, condition, y, region, sizes=(500, 200), alphas=(0.05,)):
    for a in alphas:
        for size in sizes:
            c, r, p = pst.clusters(power_maps(v, DEP)[:, condition], y, region, a, size)
            print(f"{' '.join(v)}, p <= {a}, more than {size} pixels: {len(c)} cluster(s)")
            if len(c):
                print(c.round(2).to_string(index=False))
    return r


for v in pst.VARIANTS_TF:
    r_map = show_clusters(v, 0, Y_ANX, pst.THETA)
    for bins in ("methods", "code"):
        print("   region average, bins of the", bins, ": rho %.3f, p = %.4f" % rho(pst.power_table(results, *v, bins).theta, data.STAI, DEP))
r_map, p_map = pst.spearman_map(power_maps(("methods", "apple"), DEP)[:, 0], Y_ANX)
from matplotlib.colors import LinearSegmentedColormap
div = LinearSegmentedColormap.from_list("div", [BLUE, "#efefef", "#ec4647"])
fig, a = plt.subplots(figsize=(6, 3.2), constrained_layout=True)
im = a.pcolormesh(pst.T, np.arange(50), r_map, cmap=div, vmin=-0.6, vmax=0.6, shading="nearest", rasterized=True)
a.contour(pst.T, np.arange(50), (p_map <= 0.05).astype(float), [0.5], colors="#191919", linewidths=0.8)
f = np.flatnonzero(pst.THETA)
a.add_patch(plt.Rectangle((200, f[0] - 0.5), 200, len(f), fill=False, ec="#191919", lw=2, ls="--"))
a.set_yticks(range(0, 50, 8), [f"{x:.1f}" for x in pst.FREX[::8]])
a.set_xlabel("ms from incorrect feedback, FCz")
a.set_ylabel("Hz")
a.set_title("Punishment power against TAI, DEP; dashed: 4 to 8 Hz region", color="#191919")
fig.colorbar(im, label="Spearman rho")
plt.show()
print("map values from %.2f to %.2f" % (r_map.min(), r_map.max()))
'''
claim("fig4c-theta-anxiety",tfmap)
pv='''
def over_power(measure, targets, verdict, group=DEP):
    for v in pst.VARIANTS_TF:
        for bins in ("methods", "code"):
            t = pst.power_table(results, *v, bins)
            res = [rho(t[measure], data[y], group) for y in targets]
            print(f"{' '.join(v):14s} bins {bins:8s}", *(f"{y}: {r:.3f} (p = {p:.4f})" for y, (r, p) in zip(targets, res)), " ", verdict(res), "  <- main" if v == ("methods", "apple") and bins == "methods" else "")


'''
claim("fig4e-theta-learning-bias",pv.lstrip()+'''over_power("theta", ["bias_a"], lambda x: judge(*x[0], -0.38, 0.038))
over_power("theta", ["bias_b"], lambda x: judge(*x[0], -0.38, 0.038))''')
claim("fig4e-theta-nogo-not-go",'''over_power("theta", ["nogo_a", "go_a"], lambda x: judge(*x[0], 0.30, 0.03) if x[1][1] >= 0.05 else "not reproduced")
over_power("theta", ["nogo_b", "go_b"], lambda x: judge(*x[0], 0.30, 0.03) if x[1][1] >= 0.05 else "not reproduced")''')
claim("delta-learning-null",'''over_power("delta", ["bias_a", "nogo_a", "go_a"], lambda x: "none" if min(p for _, p in x) >= 0.05 else "effect")
over_power("delta", ["bias_b", "nogo_b", "go_b"], lambda x: "none" if min(p for _, p in x) >= 0.05 else "effect")''')
claim("ctl-power-learning-null",'''for m in ("theta", "delta"):
    print(m)
    over_power(m, ["bias_a", "nogo_a", "go_a"], lambda x: "none" if min(p for _, p in x) >= 0.05 else "effect", CTL)
print("variant, power with anxiety in CTL:")
for m in ("theta", "delta"):
    print("  ", m, "rho %.3f, p = %.3f" % rho(pst.power_table(results)[m], data.STAI, CTL))''')
claim("sobel-mediation-null",'''
def slope(x, y):
    r = stats.linregress(np.asarray(x, float), np.asarray(y, float))
    return r.slope, r.stderr


def partial(m, x, y):
    """Slope of y on m with x held constant, and its standard error."""
    A = np.c_[np.ones(len(m)), m, x].astype(float)
    b, *_ = np.linalg.lstsq(A, np.asarray(y, float), rcond=None)
    res = y - A @ b
    cov = np.linalg.inv(A.T @ A) * (res @ res) / (len(m) - 3)
    return b[1], np.sqrt(cov[1, 1])


def z(a, sa, b, sb):
    return a * b / np.sqrt(b ** 2 * sa ** 2 + a ** 2 * sb ** 2)


for v in pst.VARIANTS_TF:
    for bins in ("methods", "code"):
        th, x = pst.power_table(results, *v, bins).theta.values[DEP], data.STAI.values[DEP]
        y, no = data.bias_a.values[DEP].astype(float), data.nogo_a.values[DEP].astype(float)
        print(f"{' '.join(v):14s} bins {bins:8s} as the code computes it: z = {z(*slope(th, y), *slope(x, y)):.2f}; "
              f"usual form, bias: z = {z(*slope(x, th), *partial(th, x, y)):.2f}, NoGo: z = {z(*slope(x, th), *partial(th, x, no)):.2f}")
print("paper: z = 1.65; significant beyond 1.96")
''')
claim("power-pe-coupling-weaker",'''
for v in pst.VARIANTS_TF:
    e = pst.erp_table(results, *v)
    for bins in ("methods", "code"):
        t = pst.power_table(results, *v, bins)
        line = []
        for y, sign in (("STAI", 1), ("bias_a", -1)):
            (r, p), (r0, _) = rho(t.theta_pe, data[y], DEP), rho(e.frn_pe, data[y], DEP)
            line.append(f"{y}: power {r:.3f} (p = {p:.3f}), FRN-PE {r0:.3f}, {'holds' if np.sign(r) == sign and abs(r) < abs(r0) else 'does not hold'}")
        print(f"{' '.join(v):14s} bins {bins:8s}", "; ".join(line))
t = pst.power_table(results)
print("reward region coupling, reported only: TAI %.3f (p = %.3f), bias %.3f (p = %.3f)" % (rho(t.delta_pe, data.STAI, DEP) + rho(t.delta_pe, data.bias_a, DEP)))
''')
md(DATA.get("blockedintro",""))
code('''
def line(name, x, y, group=DEP, note=""):
    r, p = rho(x, y, group)
    print(f"{name:48s} rho {r:7.3f}  p = {p:.4f}  {note}")
    return r


power = pst.power_table(results)
print("Parts that need only the anxiety score:")
for m in ("go_a", "nogo_a", "bias_a"):
    line("CTL, TAI with " + m, data.STAI, data[m], CTL)
for m, w in RT:
    go, nogo = data[f"rt_go_{m}_{w}"], data[f"rt_nogo_{m}_{w}"]
    for n, x in (("Go", go), ("NoGo", nogo), ("NoGo minus Go", nogo - go)):
        line(f"CTL, TAI with {n} RT ({m}, {w})", data.STAI, x, CTL)
for k in ("gain", "loss", "beta"):
    line("DEP, TAI with model parameter " + k, data.STAI, fits[MAIN][k])
line("DEP, TAI with Rew-P", data.STAI, main.rew)
line("DEP, TAI with reward coupling", data.STAI, main.rew_pe)
c, _, _ = pst.clusters(power_maps(("methods", "apple"), DEP)[:, 1], Y_ANX, pst.DELTA)
print("DEP, TAI with reward power: clusters of more than 500 pixels:", len(c))

print("\\nWith the BDI total in place of the subscale score (not the paper's measure; decides nothing):")
B = data.BDI
r12 = line("DEP, BDI total with TAI", B, data.STAI, note="paper, subscale score: 0.56")
for m in ("go_a", "nogo_a", "bias_a"):
    line("DEP, BDI total with " + m, B, data[m], note="paper: below 0.08")
for n, x in (("Go RT", data.rt_go_median_better), ("NoGo RT", data.rt_nogo_median_better), ("NoGo minus Go RT", data.rt_nogo_median_better - data.rt_go_median_better)):
    line("DEP, BDI total with " + n + " (median, better)", B, x, note="paper: below 0.06")
for k in ("gain", "loss", "beta"):
    line("DEP, BDI total with model parameter " + k, B, fits[MAIN][k], note="paper: below 0.15")
for n, x, t in (("Rew-P", main.rew, "paper: -0.36"), ("FRN", main.frn, ""), ("punishment coupling", main.frn_pe, ""), ("reward coupling", main.rew_pe, ""), ("reward delta power", power.delta, "")):
    line("DEP, BDI total with " + n, B, x, note=t)
for n, m in (("Go minus NoGo", "bias_a"), ("NoGo", "nogo_a")):
    print("Meng, anxiety against BDI total, %s: z = %.2f, one-tailed p = %.3f" % ((n,) + pst.meng(rho(data.STAI, data[m], DEP)[0], rho(B, data[m], DEP)[0], r12, 46)))
for n, cond, region in (("reward power", 1, pst.DELTA), ("punishment power", 0, pst.THETA)):
    c, _, _ = pst.clusters(power_maps(("methods", "apple"), DEP)[:, cond], B.values[DEP], region)
    print("BDI total with", n, ": clusters of more than 500 pixels")
    print(c.round(2).to_string(index=False))
''',"partial-and-bdi-total")
md(DATA.get("blocked",""))
md(SUMMARY)
nb=dict(cells=[dict(c,id=f"c{i:03d}") for i,c in enumerate(cells)],metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),nbformat=4,nbformat_minor=5)
json.dump(nb,open("entries/cavanagh-2019/reproduce_cavanagh_2019.ipynb","w"),indent=1,ensure_ascii=False)
open(W+"cells.py","w").write("\n".join("print('\\n#### %s')\n%s"%(",".join(c["metadata"].get("tags",[])) or i,c["source"]) for i,c in enumerate(cells) if c["cell_type"]=="code"))
PYEOF
pip list 2>/dev/null | grep -i -E "pyyaml|nbformat"; python3 $TMPDIR/w/build.py
cat > $TMPDIR/w/dry.py <<'E'
import os,sys,glob,pickle; W=os.environ["TMPDIR"]+"/w/"; sys.path.insert(0,"entries/cavanagh-2019")
os.environ["MPLBACKEND"]="Agg"
import pst,matplotlib.pyplot as plt
R={os.path.basename(f)[:-4]:pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"res2/*.pkl"))}
pst.process_all=lambda jobs:R
n=[0]
def show():
    n[0]+=1; plt.savefig(W+f"fig{n[0]}.png",dpi=80); plt.close("all")
plt.show=show
exec(compile(open(W+"cells.py").read(),"cells","exec"),{"__name__":"__main__"})
E
uv run --no-project --with-requirements entries/cavanagh-2019/requirements.in python $TMPDIR/w/dry.py > $TMPDIR/w/dry.txt 2>&1; wc $TMPDIR/w/dry.txt; head -c 26000 $TMPDIR/w/dry.txt
```

```
nbformat                  5.11.1
PyYAML                    6.0.5
  541  5371 38046 /tmp/claude-1001/w/dry.txt

#### 1
OpenNeuro ds003474 snapshot 1.1.0 - 1033 files, 122 recordings

#### sanity
Participants by group (BDI below 8 CTL, above 8 DEP; the paper has 75 and 46):
group
CTL     75
DEP     46
none     1

Without scores: ['sub-038'] original number [544]
Without age: ['sub-064']
Ranges: BDI 0 to 30 (CTL at most 7, DEP at least 13), TAI 22 to 69, age 18 to 24

Recordings: 122 ; distinct checksums: 122
Training feedbacks: 28034 ; per participant 49 to 360 ; without a recorded choice: 39
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25700 $TMPDIR/w/dry.txt; ls $TMPDIR/w/*.png; date -u
```

```
ixels
   2744      0.38    2.87    11.08       98    606        808            808
methods apple, p <= 0.05, more than 200 pixels: 2 cluster(s)
 pixels  mean_rho  hz_low  hz_high  ms_from  ms_to  in_region  region_pixels
   2744      0.38    2.87    11.08       98    606        808            808
    214     -0.33   20.92    24.52     -188     46          0            808
   region average, bins of the methods : rho 0.439, p = 0.0022
   region average, bins of the code : rho 0.441, p = 0.0022
methods list, p <= 0.05, more than 500 pixels: 1 cluster(s)
 pixels  mean_rho  hz_low  hz_high  ms_from  ms_to  in_region  region_pixels
   1739      0.33    3.11    11.08       88    512        673            808
methods list, p <= 0.05, more than 200 pixels: 2 cluster(s)
 pixels  mean_rho  hz_low  hz_high  ms_from  ms_to  in_region  region_pixels
   1739      0.33    3.11    11.08       88    512        673            808
    239     -0.33   20.92    24.52     -190     66          0            808
   region average, bins of the methods : rho 0.339, p = 0.0211
   region average, bins of the code : rho 0.339, p = 0.0213
code apple, p <= 0.05, more than 500 pixels: 1 cluster(s)
 pixels  mean_rho  hz_low  hz_high  ms_from  ms_to  in_region  region_pixels
   2713      0.38    2.87    10.24      106    612        808            808
[... 141 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,pickle,json,collections
R=pickle.load(open(os.environ["TMPDIR"]+"/w/ev.pkl","rb"))
c=collections.Counter()
for s,e,ch,j in R:
    rows=[l.split("\t") for l in ch.strip().split("\n")[1:]]
    c["alltype n/a",all(r[1]=="n/a" and r[2]=="n/a" for r in rows)]+=1; c["EOG",j["EOGChannelCount"],"misc=n",j["MiscChannelCount"]==len(rows)]+=1
print(c)
p="entries/cavanagh-2019/pst.py"; s=open(p).read()
s=s.replace('''_files = None


def files():
    """File name to its record (size, id, version-pinned URL) in snapshot 1.1.0."""
    global _files
    if _files is None:''','''_files = {}


def files(tag=TAG):
    """File name to its record (size, id, version-pinned URL) in a snapshot, 1.1.0 by default."""
    if tag not in _files:''').replace("% (DATASET, TAG))","% (DATASET, tag))").replace('_files = {f["filename"]: f for f in listing if not f["directory"]}\n    return _files','_files[tag] = {f["filename"]: f for f in listing if not f["directory"]}\n    return _files[tag]')
open(p,"w").write(s)
f=os.environ["TMPDIR"]+"/w/build.py"; t=open(f).read()
t=t.replace('''train = {s: pst.training_trials(e)''','''old = pst.files("1.0.0")
print("Files that differ between snapshots 1.0.0 and 1.1.0:", sorted(n for n in set(names) | set(old) if names.get(n, {}).get("id") != old.get(n, {}).get("id")))
train = {s: pst.training_trials(e)''',1)
t=t.replace('print("Feedback delay after the response is part of the task (50 to 100 ms); training RT median %.0f ms" % tr.rt.median())','''delay = [(e.onset.values[1:] - e.onset.values[:-1])[e.value.isin(["94", "104"]).values[1:]] * 1000 for e in events.values()]
print("Event before a feedback to the feedback: median %.0f ms (the task has 50 to 100 ms after the response)" % np.median(np.concatenate(delay)))''')
open(f,"w").write(t)
E
cat > $TMPDIR/w/concl.py <<'PYEOF'
HEAD='''
# Reproducing Cavanagh et al. (2019) from OpenNeuro ds003474

**Paper.** Cavanagh JF, Bismark AW, Frank MJ, Allen JJB (2019). Multiple Dissociations Between Comorbid
Depression and Anxiety on Reward and Punishment Processing: Evidence From Computationally Informed EEG.
*Computational Psychiatry*. [doi:10.1162/cpsy_a_00024](https://doi.org/10.1162/cpsy_a_00024). The claims
file was written from the version of record as PubMed Central serves it (PMC6515849).

**Dataset.** [OPENNEURO:ds003474](https://openneuro.org/datasets/ds003474/versions/1.1.0), snapshot 1.1.0
(doi:10.18112/openneuro.ds003474.v1.1.0). The paper predates the dataset and cites no version, so the
newest published snapshot is pinned. The only other one, 1.0.0, has the same data files (checked below).
The files read are `participants.tsv`, every `*_events.tsv`, `*_channels.tsv` and `*_eeg.fdt`, the
electrode positions of sub-001, and four files in `code/`. Each is opened at its version-pinned URL, and
`pst.files()` gives the `id` (checksum) of each.

**What it holds.** 122 recordings of the probabilistic selection task with EEG (75 CTL, 46 DEP, and
participant 544, whom the paper leaves out), with the BDI total and the trait anxiety total (TAI). It does
not hold the BDI cognitive and affective subscales that make up the paper's depression score.

**Random numbers.** Only the starting points of the model fits, seeded from the claim model-comparison.

| Claims | Status |
|---|---|
| Table 1 (demographics, performance), 3 claims | tested |
| Figure 2, anxiety with learning and reaction time, 6 claims | tested |
| Model comparison, gain learning rate, other parameters, 3 claims | tested |
| Group differences in ERPs and in coupling, FRN with anxiety, coupling in its windows, 4 claims | tested |
| FRN-PE coupling with anxiety and with learning, 3 claims | tested |
| ERPs split by prediction error (Figure 5A, B) | tested |
| Time-frequency power, mediation, power coupling, 8 claims | tested |
| Every claim that uses the depression score, 18 claims | blocked: data missing |
| sLORETA sources that do not use the depression score, 3 claims | blocked: not runnable |
'''
DATA={
"sanity":'''
The groups match the paper's counts (75 and 46), and participant 544 has no scores, as the README says. No
recording is deposited twice (122 distinct checksums), and the two snapshots differ only in the README, the change log and the
dataset description. One CTL participant (sub-064) has no age. Every participant has test trials;
125 of 14,527 have no response within the task's limit of 4,000 ms.
''',
"labels":'''
**Finding.** The event files label `keypad1` "Left response" and `keypad2` "Right response". The feedback shows the
opposite. With `keypad2` as left, choosing the better stimulus of A/B, C/D and E/F is called correct in
79.8, 69.5 and 58.8% of trials, the task's 80, 70 and 60%. With the files' labels it is 19.5, 29.2 and 38.5%.
The authors' code and `stimuli/DMDX Task Scripts/Triggers.docx` also have `keypad2` as left, and so does this
notebook. An analysis that trusts the labels turns every accuracy upside down.
''',
"subscales":'''
**Finding.** The paper's depression score is (6 x cognitive + 3 x affective) / 9 of two BDI subscales. The dataset has
only the BDI total. The spreadsheet the code reads (`Data_4_Import.xlsx`) and the model scripts it calls are
not in the snapshot either. The paper names another deposit, PRED+CT accession d006, through a link to a
shared folder. That folder has no version or DOI, so the protocol does not allow it as an input, and it was
not used.
''',
"codediff":'''
**Finding.** The deposited code differs from the Methods in two places that matter here: the ERP baseline (-300 to
-200 ms in the code, -200 to 0 ms in the Methods) and the cluster size (200 pixels against 500). The Methods
are followed, and the code's choices are shown as variants.
''',
"eeg":'''
Between 0 and 22 epochs were rejected per recording (at most 7%). The frontopolar channels were interpolated
in most recordings. FCz, which all measures use, never was. The mean Rew-P is positive in all 122
recordings, so the EEG and the feedback events share a clock. One DEP participant has an FRN of
77 microvolts, far from the rest; the paper's rank correlations limit its weight, the t tests do not.
''',
"eye":'''
**Finding.** The HEOG channel is flat or nearly so in 15 recordings and VEOG in 5 (sub-060 has neither). HEOG is
larger than VEOG in 95 of 122, which fits the README's remark that the two labels are swapped in many files.
The code uses the channel labelled HEOG to find blinks, and so does this notebook. Where it is flat, the
eye rule picks an arbitrary component.
''',
"blockedintro":'''
## Blocked claims: what the data can still show

The claims on depression need the subscale score, which the dataset lacks. The cell below first gives the
parts of those claims that need only the anxiety score, and then the paper's tests with the BDI total in
place of the subscale score. The second part is not the paper's test and decides no outcome.
''',
"blocked":'''
None of the anxiety-only parts contradicts its claim: all 15 CTL correlations of TAI with performance have
p of 0.39 or more, TAI is unrelated to the model parameters, the Rew-P and the reward coupling in DEP,
and its map with reward power has no cluster above 500 pixels.

The BDI total is a poor stand-in. It correlates with TAI at 0.38, where the paper's score gives 0.56. With it, the
Rew-P correlation has the paper's sign and is not significant (-0.22, p = 0.14, against -0.36). This
says nothing about the paper's own score.

Four claims need sLORETA with its own head model. It is a stand-alone Windows program that cannot be
installed in a locked Python environment, and its download page did not answer from the runner.
Another source method would be a different test, so none was substituted.
'''}
C={
"table1-symptom-scores":"**Result: reproduced.** All four means equal the paper's to two decimals (BDI 1.73 and 22.22, TAI 31.05 and 55.76), and so do both t values (33.32 and 21.49, df = 119).",
"table1-sex-differs-age-does-not":"**Result: reproduced.** The counts match exactly (40 and 34 women), the sex test gives 5.08 as printed (p = 0.024), and age does not differ (18.97 against 18.74, p = 0.30). The age test has 118 degrees of freedom because one age is missing; the paper's note says 119.",
"table1-performance-no-group-difference":"**Result: reproduced.** None of the six measures differs under either reading of unanswered trials (smallest p = 0.20, number of trials). Accuracies are within about one percentage point of Table 1. The mean number of trials is 220 in CTL and 247 in DEP, against 221 and 256 in the paper; the paper does not define this count.",
"fig2a-anxiety-learning-bias":"**Result: reproduced.** Rho is -0.377 (p = 0.0098) with unanswered trials left out and -0.381 (p = 0.0090) with them counted as not better, against -0.37. The CTL group shows no such relation (rho 0.07).",
"fig2a-anxiety-nogo-learning":"**Result: reproduced.** Rho is 0.347 (p = 0.018) and 0.339 (p = 0.021) under the two readings, against 0.35.",
"fig2a-anxiety-go-learning-null":"**Result: reproduced.** Rho is -0.17 under both readings (p = 0.25 and 0.26), against -0.16.",
"fig2b-anxiety-rt-bias":"**Result: reproduced.** With the median RT over trials with the better choice, rho is -0.249 (p = 0.095) for NoGo minus Go, in the direction of Figure 2B, against 0.26 in size. This is the only one of the four readings that matches. Over all answered trials the relation is weaker (-0.15 and -0.11), and with the mean over better choices it is significant (-0.34, p = 0.020), where the paper reports a trend.",
"fig2b-anxiety-nogo-rt":"**Result: reproduced.** Over trials with the better choice rho is -0.350 (median, p = 0.017) and -0.385 (mean, p = 0.0082), both within tolerance of -0.36. Over all answered trials it is -0.30 (p = 0.040 and 0.039), significant but outside tolerance.",
"fig2b-anxiety-go-rt-null":"**Result: reproduced.** No reading gives a significant relation (rho -0.09 to -0.19, smallest p = 0.22). The median over better choices, the reading that matches both other RT claims, gives -0.135 against -0.12.",
"model-comparison":"**Result: reproduced.** The two-rate model fits better: pseudo-R2 18.69 against 15.69%, AIC 281.3 against 288.0 (280.3 and 287.0 with the code's penalty), and twice the mean log likelihood difference 8.69 (p = 0.0032). All are within tolerance under all five seeds (difference 8.54 to 8.83), and with participant 544 included.",
"table1-gain-learning-rate":"**Result: not reproduced.** The DEP median is lower (0.097 against 0.227), but the test gives p = 0.052 under the claim's seed, just above the threshold. The result depends on the seed: p is 0.036, 0.042, 0.068 and 0.017 under the four others, so three of five would pass the test, all with medians outside tolerance. With 100 starting points, which find a better maximum than the 10-start fits in 6 to 11 participants, p = 0.072. The paper has p = 0.008 and medians 0.26 and 0.11. The paper does not say how its starting points were drawn.",
"table1-other-parameters-null":"**Result: reproduced.** Neither parameter differs (loss learning rate p = 0.43, softmax gain p = 0.56), nor under any other seed (smallest p = 0.13). The medians are 0.015 and 0.012 for the loss rate (paper 0.06 and 0.01) and 5.05 and 5.24 for the gain (paper 3.72 and 5.12).",
"erp-amplitudes-no-group-difference":"**Result: reproduced.** Neither the FRN (t = -1.15, p = 0.25) nor the Rew-P (t = -1.28, p = 0.20) differs, and no variant finds a difference (smallest p = 0.056, the Rew-P with only the blink-map component removed). Both t are above the paper's bound of 1 in size.",
"fig3a-frn-anxiety-null":"**Result: reproduced.** Rho is 0.283 (p = 0.057), positive and not significant, as in the paper (0.23, p = 0.13). It is close to the threshold: with the code's order of re-referencing and the same component rule it is 0.297 with p = 0.045. The other 14 variants give no effect or the main result.",
"eeg-pe-coupling-no-group-difference":"**Result: reproduced.** Neither coupling differs (punishment t = -1.71, p = 0.089; reward t = 1.07, p = 0.29), and no preprocessing variant finds a difference (smallest p = 0.058). The result depends on the seed of the model fits: one of the five gives p = 0.0495 for punishment. The paper's bound on t is 1.24, which the punishment value exceeds.",
"fig3cd-pe-coupling-robust":"**Result: reproduced.** Averaged over the windows (reading b), coupling is positive after both outcomes (punishment 0.029, t = 2.12, p = 0.036; reward 0.072, t = 6.25). Not every sample of the punishment window is significant (59%), so reading (a) holds for reward only. The punishment part is weak: under three of the other four seeds its p is 0.059 to 0.086, and it would fail (0.056) with the component at the authors' listed place removed. With the code's baseline it is clearer (t = 3.05, p = 0.003). In CTL alone there is no punishment coupling (p = 0.50).",
"fig3c-frn-pe-anxiety":"**Result: partially reproduced.** With the Methods' baseline of -200 to 0 ms, rho is 0.308 (p = 0.038), positive and significant but outside the tolerance around 0.43. With the baseline the authors' code uses, -300 to -200 ms, it is 0.415 (p = 0.004), within tolerance, which suggests that the published value was computed with the code's baseline. The Methods' version is fragile: one of five seeds gives p = 0.051, removing only the blink-map component gives p = 0.10, and the code's order of re-referencing gives p = 0.053 to 0.070.",
"frn-pe-learning-bias":"**Result: reproduced.** Rho is -0.348 (p = 0.018) against -0.35, and -0.334 to -0.367 over the five seeds. Every variant is negative with p < 0.05 (-0.307 to -0.423); some of them fall outside the tolerance.",
"frn-pe-go-not-nogo":"**Result: partially reproduced.** The relation comes from worse Go learning (rho -0.483, p = 0.0007) and not from NoGo learning (0.057, p = 0.71), as the paper says, but the Go correlation is stronger than the paper's -0.37 and outside the tolerance. This holds under all five seeds.",
"fig5ab-ctl-pe-split-erps":"**Result: reproduced.** High prediction errors give a larger P3 minus N2 (by 2.67 microvolts, t = 3.75, p = 0.0004) and a larger Rew-P (by 2.52 microvolts, t = 5.37, p < 0.0001), under every variant and seed. The difference waves are largest at 362 ms after incorrect and 316 ms after correct feedback. The paper gives no test on the ERPs; the paired t test at FCz is an assumption the criterion states.",
"fig4ab-theta-and-delta":"**Result: reproduced.** Both readings hold in both groups. Between 200 and 400 ms power peaks at 5.4 Hz after punishment and at 2.3 Hz after reward. Theta power is higher after punishment (CTL 3.18 against 1.02 dB, DEP 3.25 against 1.11), and delta power after reward (3.44 against 1.94, and 3.50 against 2.30).",
"fig4c-theta-anxiety":"**Result: reproduced.** One cluster above 500 pixels appears, positive (mean rho 0.38), 2,744 pixels from 2.9 to 11.1 Hz and 98 to 606 ms. It covers all 808 pixels of the punishment region. Averaged over the region, rho is 0.439 (p = 0.002). The variants agree.",
"fig4e-theta-learning-bias":"**Result: reproduced.** Rho is -0.356 (p = 0.015) against -0.38. It holds with the code's frequency bins and with the code's order of re-referencing. With the component at the authors' listed place removed it is -0.312 (p = 0.035), just outside the tolerance.",
"fig4e-theta-nogo-not-go":"**Result: not reproduced.** Theta power is not significantly related to NoGo learning (rho 0.226, p = 0.13, against 0.30, p = 0.04) and is related to Go learning (rho -0.327, p = 0.026), which the paper says it is not. No variant gives a significant NoGo correlation (0.21 to 0.27, smallest p = 0.067). The signs are the paper's, and the bias correlation itself is reproduced; what differs is which of its two parts passes the threshold.",
"delta-learning-null":"**Result: reproduced.** Reward delta power is unrelated to the bias (rho -0.18), NoGo (0.08) and Go accuracy (-0.22); the smallest p is 0.13, and 0.064 over all variants.",
"ctl-power-learning-null":"**Result: reproduced.** None of the six correlations in CTL is significant (smallest p = 0.078, delta with Go accuracy), nor in any variant. Power is also unrelated to anxiety in CTL (p = 0.47 and 0.77).",
"sobel-mediation-null":"**Result: reproduced.** Computed as the authors' code does, z = 1.61 against 1.65, below 1.96. The usual form of the test, which the code does not use, is not significant either (z = -1.55 for the bias, 0.30 for NoGo accuracy).",
"power-pe-coupling-weaker":"**Result: reproduced.** The coupling of theta power with prediction error has the signs found for FRN-PE coupling and is weaker (TAI 0.128 against 0.308; bias -0.101 against -0.348), under every variant. Neither power correlation is significant (p = 0.40 and 0.50). The paper gives no values; reading \"similar\" as the same sign is an assumption.",
}
SUMMARY='''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
@ROWS@

**How the analysis differs from the paper's.** The ICA is fitted by a quasi-Newton method (Picard) that maximises the
same likelihood as the authors' runica, on about 100,000 samples per recording. The blink components
are the ones the authors' code proposes, not their hand-made choice, which belongs to their own decomposition.
The model scripts are not in the dataset, so the models were written from the equations and the claims file.
The rest follows the Methods, with the code's scripts for the details the Methods leave out, and every place where
the two differ is shown as a variant.

**What was found about the dataset.**

- The left and right labels of the response keys in the event files are swapped.
- The BDI subscales behind the paper's depression score are missing, which blocks 18 claims.
- An eye channel is flat in 19 recordings, and HEOG and VEOG seem to be swapped in many.
- The scripts of the reinforcement learning model are missing from `code/`.
- One age is missing, and the sidecars do not describe the channel types or the values of `sex`.

**What was found about the paper.** Its code uses another ERP baseline than its Methods, and the correlation of FRN-PE
coupling with anxiety matches the published value only with the code's. The cluster size in the deposited code is
200 pixels, not 500. How the starting points of the fits were drawn and which components were removed are not given.
'''
SHORT={"table1-gain-learning-rate":"not_reproduced","fig4e-theta-nogo-not-go":"not_reproduced","fig3c-frn-pe-anxiety":"partially_reproduced","frn-pe-go-not-nogo":"partially_reproduced"}
SLOR=["fig5a-ctl-punishment-pe-source","fig5a-dep-anxiety-source","fig5b-ctl-reward-pe-source"]
import yaml
IDS=[c["id"] for c in yaml.safe_load(open("claims/cavanagh-2019.yaml"))["claims"]]
def outcome(i): return SHORT.get(i,"reproduced") if i in C else "blocked"
BL=[i for i in IDS if outcome(i)=="blocked"]
SUMMARY=SUMMARY.replace("@ROWS@","\n".join(f"| {i} | {'blocked: '+('not runnable' if i in SLOR else 'data missing') if i in BL else outcome(i).replace('_',' ')} |" for i in IDS)).strip()
if __name__=="__main__":
    import collections; print(len(IDS),collections.Counter(map(outcome,IDS)),len([i for i in BL if i not in SLOR]),[i for i in BL if i not in SLOR])
PYEOF
python3 $TMPDIR/w/concl.py; python3 $TMPDIR/w/build.py && grep -c TODO entries/cavanagh-2019/reproduce_cavanagh_2019.ipynb
```

```
Exit code 1
Counter({('alltype n/a', True): 122, ('EOG', 0, 'misc=n', True): 122})
50 Counter({'reproduced': 24, 'blocked': 22, 'not_reproduced': 2, 'partially_reproduced': 2}) 19 ['anxiety-depression-correlated', 'depression-learning-null', 'learning-bias-specific-to-anxiety', 'depression-rt-null', 'rt-specific-to-anxiety', 'ctl-behaviour-null', 'model-parameters-symptoms-null', 'fig3b-rewp-depression', 'fig3-other-erp-symptom-null', 'fig3b-rewp-depression-specific', 'fig3cd-other-coupling-symptom-null', 'fig3c-frn-pe-anxiety-specific', 'fig4d-delta-depression', 'fig4-cross-correlations-null', 'fig5be-dep-depression-source', 'fig5cd-quartile-erps', 'fig5e-topography-over-time', 'unique-variance-unchanged', 'unique-variance-exceptions']
0
```

**Agent**

Counting from the claims file, 19 claims are blocked for missing data, not 18, so I'll fix that. Then I'll write the metadata and record and start the real run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import os
f=os.environ["TMPDIR"]+"/w/concl.py"; t=open(f).read()
t=t.replace("depression score, 18 claims","depression score, 19 claims").replace("which blocks 18 claims","which blocks 19 claims").replace("The other 14 variants give no effect or the main result.","No other variant finds an effect.").replace("under every variant and seed. The difference waves","under every variant shown and every seed. The difference waves")
open(f,"w").write(t)
E
python3 $TMPDIR/w/fix.py; python3 $TMPDIR/w/build.py
cat > entries/cavanagh-2019/entry.yaml <<'E'
schema_version: 1
name: cavanagh-2019
type: reproduction
title: Depression, anxiety and feedback EEG in a probabilistic selection task (Cavanagh et al. 2019)
description: Tests the findings of Cavanagh, Bismark, Frank and Allen (2019) on OpenNeuro ds003474, 122
  EEG recordings of a probabilistic selection task in students with low or high depression scores. It
  relates trait anxiety to learning from punishment, reaction times, feedback ERPs, theta power and the
  coupling of EEG with prediction errors of a reinforcement learning model. The BDI subscales behind the
  paper's depression score are not in the dataset, so the claims on depression are blocked.
license: Apache-2.0
notebooks:
- path: reproduce_cavanagh_2019.ipynb
  title: Reproducing Cavanagh et al. (2019) from OpenNeuro ds003474
  runtime_minutes: 35
helpers:
- pst.py
related:
- id: openneuro:ds003474/1.1.0
  relation: uses_data
- id: doi:10.1162/cpsy_a_00024
  relation: reproduces
E
cat > $TMPDIR/w/rec.py <<'PYEOF'
import os,sys,yaml,re
sys.path.insert(0,os.environ["TMPDIR"]+"/w"); from concl import *
NB="reproduce_cavanagh_2019.ipynb"
plain=lambda s:re.sub(r"^\*\*Result: [^*]*\*\*\s*","",s).replace("`","")
M={"table1-symptom-scores":[1.73,22.22,31.05,55.76],"table1-sex-differs-age-does-not":[40,34],"fig2a-anxiety-learning-bias":-.377,"fig2a-anxiety-nogo-learning":.347,"fig2b-anxiety-rt-bias":.249,"fig2b-anxiety-nogo-rt":-.385,"model-comparison":[18.69,15.69,281.3,288.0,8.69],"table1-gain-learning-rate":[.227,.097],"fig3c-frn-pe-anxiety":.308,"frn-pe-learning-bias":-.348,"frn-pe-go-not-nogo":-.483,"fig4e-theta-learning-bias":-.356,"fig4e-theta-nogo-not-go":.226}
RESP="Unanswered test trials are not addressed by the paper. Both readings of the criterion (left out, or counted as not choosing the better stimulus) were run and agree. A response later than the task's 4,000 ms counts as none."
RTD="The paper does not say how a participant's reaction time is summarised. All four readings of the criterion were run."
FIT="The starting points of the fits are not given (Methods, Computational Modeling, names 10 starting points by rmsearch.m). As a choice of this attempt, they are uniform between -4 and 4 for the logit of the learning rates and between -1 and 3 for the log of the gain."
ICA="ICA by Picard, which maximises the same infomax likelihood as the runica of APPLE_Dep.m, on about 100,000 samples per recording."
COMP="The paper says only that eye blinks were removed following ICA. The authors' hand-made list belongs to a decomposition that is not deposited, so both candidate lists of APPLE_Dep.m were removed (reading b of fig3b-rewp-depression), and each list alone and the component at the listed place are shown as variants."
ASSUME="Assumed: the blink components are those both candidate lists of APPLE_Dep.m name, because the authors chose theirs after help from that script (STEP2_PROCESS.m). The outcome differs when only one list, or the component at the authors' listed place, is removed."
TF="The time-frequency variants cover the code's order of re-referencing, the component at the authors' listed place and the code's frequency bins, not the two single candidate lists."
BASE="ERP baseline -200 to 0 ms, as in the Methods. STEP2_PROCESS.m uses -300 to -200 ms, shown as a variant."
beh={"table1-performance-no-group-difference","fig2a-anxiety-learning-bias","fig2a-anxiety-nogo-learning","fig2a-anxiety-go-learning-null"}
rt={"fig2b-anxiety-rt-bias","fig2b-anxiety-nogo-rt","fig2b-anxiety-go-rt-null"}
fit={"model-comparison","table1-gain-learning-rate","table1-other-parameters-null"}
erp={"erp-amplitudes-no-group-difference","fig3a-frn-anxiety-null"}
pe={"eeg-pe-coupling-no-group-difference","fig3cd-pe-coupling-robust","fig3c-frn-pe-anxiety","frn-pe-learning-bias","frn-pe-go-not-nogo","fig5ab-ctl-pe-split-erps"}
tf={"fig4ab-theta-and-delta","fig4c-theta-anxiety","fig4e-theta-learning-bias","fig4e-theta-nogo-not-go","delta-learning-null","ctl-power-learning-null","sobel-mediation-null","power-pe-coupling-weaker"}
comp={"fig3cd-pe-coupling-robust","fig3c-frn-pe-anxiety","frn-pe-learning-bias","fig4e-theta-learning-bias"}
extra={"table1-sex-differs-age-does-not":["One CTL participant has no age in the dataset, so the age test has df = 118, not 119."],
"table1-performance-no-group-difference":["The number of trials is not defined in the paper. It is taken as the training trials with a feedback, as the criterion says."],
"fig5ab-ctl-pe-split-erps":["Assumed, as the criterion states: the contrast is tested at FCz with a paired t test, since the paper tests it only on sources."],
"power-pe-coupling-weaker":["Assumed, as the criterion states: \"similar\" means the same sign for the two reported relations of FRN-PE coupling."],
"fig4ab-theta-and-delta":["The paper gives no test for \"characterized by\". Both readings of the criterion were run and agree."],
"fig4c-theta-anxiety":["Clusters above 500 pixels, as in the Methods. The deposited Run_Thresh.m uses 200, which gives the same cluster in the region."],
"sobel-mediation-null":["The paper does not describe the test. The computation is that of STEP3_FIGURES.m, and the usual form is shown as a variant."],
"fig3cd-pe-coupling-robust":["The legend does not say how much of the window must be significant. The outcome is that of reading (b), the average over the window."]}
QC=" Question for the paper's authors, which components were removed in each recording, and is the decomposition available?"
QF=" Question for the paper's authors, from what range were the 10 starting points drawn?"
QB=" Question for the paper's authors, was the published value computed with the baseline of the Methods or of the code?"
DEPN="The depression score needs the BDI cognitive and affective subscales, and the dataset has only the BDI total. The paper's other deposit (PRED+CT d006, https://bit.ly/2F11Zwv) is a shared folder with no version or DOI. A plain request for it from the runner ended in HTTP 401 and it was not pursued, as the protocol allows only pinned inputs. "
B={"anxiety-depression-correlated":"With the BDI total in its place, which decides nothing, rho with TAI is 0.383 (p = 0.0086) against the paper's 0.56. Whether the subscale scores enter as means or sums could not be tested.",
"depression-learning-null":"With the BDI total, rho is 0.120 (Go), 0.034 (NoGo) and 0.088 (bias), none significant.",
"learning-bias-specific-to-anxiety":"With the BDI total, Meng's z is 2.79 (bias) and 1.90 (NoGo).",
"depression-rt-null":"With the BDI total and the median RT over better choices, rho is between -0.104 and 0.109, none significant.",
"rt-specific-to-anxiety":"The anxiety correlations it compares are reproduced (fig2b claims).",
"ctl-behaviour-null":"The part on anxiety holds, with no correlation of TAI with accuracy or RT significant in CTL (smallest p = 0.39 over all readings).",
"model-parameters-symptoms-null":"The part on anxiety holds (rho -0.028, 0.028 and 0.107 for gain rate, loss rate and softmax gain, smallest p = 0.48).",
"fig3b-rewp-depression":"With the BDI total, rho with the Rew-P is -0.220 (p = 0.14) against the paper's -0.36.",
"fig3-other-erp-symptom-null":"The parts on anxiety hold (FRN rho 0.283, p = 0.057; Rew-P rho -0.097, p = 0.52).",
"fig3cd-other-coupling-symptom-null":"The part on anxiety holds (reward coupling with TAI rho -0.065, p = 0.67).",
"fig4d-delta-depression":"With the BDI total no negative cluster above 500 pixels appears, and the region average gives rho -0.177 (p = 0.24).",
"fig4-cross-correlations-null":"The part on anxiety holds, with no cluster above 500 pixels for TAI with reward power.",
"fig5be-dep-depression-source":"The claim also needs the sLORETA package, which is not runnable here."}
SL="The criterion needs the sLORETA package with its own head model and electrode positions. It is a stand-alone Windows program that cannot be installed in a locked Python environment, and its page (https://www.uzh.ch/keyinst/loreta.htm) did not answer from the runner. No other source method was substituted, as it would be a different test."
outs=[]
for i in IDS:
    o=dict(claim=i,outcome=outcome(i))
    if i in SLOR: o.update(blocked_by="not_runnable",notes=SL)
    elif o["outcome"]=="blocked":
        o.update(blocked_by="data_missing",notebook=NB,output="partial-and-bdi-total",notes=DEPN+B.get(i,"It depends on claims blocked for the same reason."))
        if i not in B: del o["notebook"],o["output"]
    else:
        o.update(notebook=NB,output="claim:"+i)
        if i in M: o["measured"]=M[i]
        o["notes"]=plain(C[i])+(QF if i=="table1-gain-learning-rate" else "")+(QC if i in comp else "")+(QB if i=="fig3c-frn-pe-anxiety" else "")
        d=[]
        if i in beh or i in {"frn-pe-learning-bias","frn-pe-go-not-nogo","fig4e-theta-learning-bias","fig4e-theta-nogo-not-go","delta-learning-null"}: d.append(RESP)
        if i in rt: d.append(RTD)
        if i in fit|pe or i=="power-pe-coupling-weaker": d.append(FIT)
        if i in erp|pe|tf: d+= [ICA, ASSUME if i in comp else COMP]
        if i in erp|pe: d.append(BASE)
        if i in tf: d.append(TF)
        d+=extra.get(i,[])
        if d: o["deviations"]=d
        if i in comp|{"fig5ab-ctl-pe-split-erps","power-pe-coupling-weaker"}: o["assumed"]=True
        if i in {"table1-gain-learning-rate","eeg-pe-coupling-no-group-difference","fig3cd-pe-coupling-robust","fig3c-frn-pe-anxiety"}: o["seed_sensitive"]=True
    outs.append(o)
V=["1.0.0","1.1.0"]
F=[dict(kind="metadata_error",severity="critical",versions=V,notebook=NB,output="finding-response-labels",statement="In every events.tsv the trial_type of keypad1 is \"Left response\" and of keypad2 \"Right response\". The feedback shows the opposite. With keypad2 as left, choosing the better stimulus of A/B, C/D and E/F is called correct in 79.8, 69.5 and 58.8% of trials, the task's 80, 70 and 60%; with the files' labels it is 19.5, 29.2 and 38.5%. The authors' code and Triggers.docx also have keypad2 as left. An analysis that trusts the labels inverts every accuracy."),
dict(kind="data_missing",severity="major",versions=V,notebook=NB,output="finding-bdi-subscales",statement="The BDI cognitive and affective subscales, from which the paper computes its depression score, are not in the dataset. participants.tsv and code/Data_4_BIDS.xlsx hold only the BDI total, and Data_4_Import.xlsx, which STEP3_FIGURES.m reads, is not deposited. 19 of the paper's claims cannot be tested."),
dict(kind="data_missing",severity="minor",versions=V,notebook=NB,output="finding-bdi-subscales",statement="The reinforcement learning scripts that STEP2_PROCESS.m calls (MODEL_RL.m, SETUP_RLMEM.m, Vanilla.m, Vanilla2.m) are not in code/, so the deposited code does not run as it is."),
dict(kind="other",about="data",severity="minor",versions=V,notebook=NB,output="finding-eye-channels",statement="The HEOG channel is flat or nearly so (median range below 7 microvolts within a 4 s epoch) in 15 recordings (sub-033, 048, 060, 061, 063, 066, 068, 070, 071, 076, 078, 080, 084, 087, 094) and VEOG in 5 (sub-050, 060, 067, 096, 117). HEOG is larger than VEOG in 95 of 122, which fits the README's remark that the labels may be swapped, but the files do not say in which recordings."),
dict(kind="metadata_insufficient",severity="minor",versions=V,statement="Every channels.tsv gives n/a as type and units for all channels, and every eeg.json counts all channels, the eye channels included, as MiscChannelCount with an EOGChannelCount of 0. In participants.json the levels of sex are named \"one\" and \"two\", while participants.tsv holds 1 and 2."),
dict(kind="data_missing",severity="minor",versions=V,notebook=NB,output="sanity",statement="The age of sub-064 (original number 570, CTL) is missing in participants.tsv. The paper's age test has df = 119, which needs all 121 ages."),
dict(kind="code_mismatch",notebook=NB,output="finding-code-differs",statement="The Methods give an ERP baseline of -200 to 0 ms, and STEP2_PROCESS.m uses -300 to -200 ms. The correlation of anxiety with FRN-PE coupling is 0.308 with the first and 0.415 with the second, against the published 0.43. Question for the authors, which baseline do the published ERP and coupling values use?"),
dict(kind="code_mismatch",notebook=NB,output="finding-code-differs",statement="The Methods set a cluster threshold of 500 pixels for the time-frequency maps, and the deposited Run_Thresh.m uses 200, the size the paper mentions for a check in the section Unique Variance."),
dict(kind="methods_unavailable",statement="The paper does not say how the 10 starting points of each model fit were drawn, and the scripts are not in the dataset. The group difference in the gain learning rate depends on them here (p = 0.017 to 0.068 over five seeds). Question for the authors, what were the ranges of the starting points?"),
dict(kind="methods_unavailable",statement="The paper says that eye blinks were removed following ICA without saying how components were chosen. The code reads a hand-made list of component numbers (Bad_ICAs.xlsx) without the decomposition they refer to. Four outcomes here change with the rule used. Question for the authors, is the decomposition of each recording available, or the rule by which components were chosen?"),
dict(kind="paper_inconsistency",statement="The text gives a rho of -0.26 for anxiety with Go minus NoGo reaction time, but with faster NoGo responses and unchanged Go responses that difference rises with anxiety. STEP3_FIGURES.m subtracts Go from NoGo, which gives the printed sign and the direction of the legend of Figure 2B.")]
for f in F:
    if f["kind"] in("code_mismatch","methods_unavailable","paper_inconsistency"): f.pop("notebook",None) if False else None
rec=dict(schema_version=3,id="cavanagh-2019-01",datasets=[dict(archive="openneuro",id="ds003474",version="1.1.0",doi="10.18112/openneuro.ds003474.v1.1.0",relation="primary")],paper="doi:10.1162/cpsy_a_00024",date=__import__("datetime").date(2026,12,29),entry="cavanagh-2019",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52588660506")),outcomes=outs,findings=F)
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
yaml.dump(rec,open("attempts/cavanagh-2019-01.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
title={i:i for i in IDS}
rows="\n".join(f"| {i} | {outcome(i).replace('_',' ').capitalize()}{' (not runnable)' if i in SLOR else ' (data missing)' if i in BL else ''} |" for i in IDS)
open("entries/cavanagh-2019/README.md","w").write(f'''# Cavanagh, Bismark, Frank & Allen (2019) from OpenNeuro ds003474

Tests the findings of [Cavanagh et al. (2019)](https://doi.org/10.1162/cpsy_a_00024) on
[OPENNEURO:ds003474](https://openneuro.org/datasets/ds003474/versions/1.1.0), snapshot 1.1.0: EEG of a
probabilistic selection task in 75 controls and 46 students with high depression scores.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has the BDI total but not the two subscales that make up the paper's depression score, so the
19 claims that use the score are blocked. In the event files the labels of the left and right response
keys are swapped; use `keypad2` as left.

Checks made: group sizes and score ranges, distinct checksums of all recordings, trial counts and response
times, the reward probabilities implied by the response keys, the delay of the feedback after the
response, the files of the two snapshots, and a feedback-locked response in every recording.

The attempt record is [`attempts/cavanagh-2019-01.yaml`](../../attempts/cavanagh-2019-01.yaml).

- `reproduce_cavanagh_2019.ipynb`: the analysis, about 35 minutes on 4 CPUs, most of it the ICA of 122
  recordings, streamed from the archive.
- `pst.py`: loading, trial tables, the learning model, the EEG preprocessing with its variants, and the
  statistics. Other notebooks on this dataset can import it.
''')
PYEOF
python3 $TMPDIR/w/rec.py && grep -rnE "—|\brather\b" entries/cavanagh-2019 attempts/cavanagh-2019-01.yaml | cut -c1-200; python tools/entry.py lock entries/cavanagh-2019 2>&1 | tail -5; python tools/entry.py check entries/cavanagh-2019; date -u
```

```
wrote cavanagh-2019/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Tue Dec 29 20:45:23 UTC 2026
```

**Agent**

The check passes with 0 errors. Now the single full run from a clean environment, about 35 minutes.

**Agent calls Bash**

```bash
python tools/entry.py all entries/cavanagh-2019 2>&1 | tail -15; date -u; ls -la executed/cavanagh-2019
```

```
Installed kernelspec registry-cavanagh-2019 in executed/cavanagh-2019/.venv/share/jupyter/kernels/registry-cavanagh-2019
0 error(s)
pass  reproduce_cavanagh_2019.ipynb  (1875 s)
Tue Dec 29 21:17:00 UTC 2026
total 428
drwxr-xr-x 3 runner runner   4096 Dec 29 21:17 .
drwxr-xr-x 3 runner runner   4096 Dec 29 20:45 ..
-rw-r--r-- 1 runner runner    321 Dec 29 21:17 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 20:45 .venv
-rw-r--r-- 1 runner runner 416231 Dec 29 21:17 reproduce_cavanagh_2019.ipynb
-rw-r--r-- 1 runner runner    175 Dec 29 21:17 result.json
```

**Agent**

It ran cleanly in 31 minutes. I'll compare the executed outputs with the dry run my conclusions were written from, then build the handover.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,difflib
nb=json.load(open("executed/cavanagh-2019/reproduce_cavanagh_2019.ipynb"))
out=[]
for c in nb["cells"]:
    for o in c.get("outputs",[]):
        if "text" in o: out+="".join(o["text"]).splitlines()
        if o["output_type"]=="error": print("ERROR",o["ename"])
norm=lambda L:[l.rstrip() for l in L if l.strip() and not l.startswith("####")]
a=norm(open(os.environ["TMPDIR"]+"/w/dry.txt").read().splitlines()); b=norm(out)
print(len(a),len(b)); print("\n".join(l for l in difflib.unified_diff(a,b,lineterm="",n=0)))
E
python tools/entry.py handover entries/cavanagh-2019; python tools/entry.py check entries/cavanagh-2019; ls executed/cavanagh-2019/handover; git status --short | grep -v "^?? \.\(bash\|zsh\|zpro\|prof\|git\|idea\|mcp\|rip\|vsc\)"; ls tests | head -20; date -u
```

```
458 459
--- 
+++ 
@@ -10,0 +11 @@
+Files that differ between snapshots 1.0.0 and 1.1.0: ['CHANGES', 'README', 'dataset_description.json']
@@ -14 +15 @@
-Feedback delay after the response is part of the task (50 to 100 ms); training RT median 962 ms
+Event before a feedback to the feedback: median 106 ms (the task has 50 to 100 ms after the response)
@@ -74 +75 @@
-fitted in 116 s; training trials per fit 48 to 360
+fitted in 122 s; training trials per fit 48 to 360
@@ -106 +107 @@
-processed 122 recordings in 0 min
+processed 122 recordings in 29 min
wrote executed/cavanagh-2019/handover
0 error(s)
cavanagh-2019.yaml
pst.py
reproduce_cavanagh_2019.ipynb
?? attempts/cavanagh-2019-01.yaml
[... 16 more lines not kept]
```

**Agent**

The attempt is complete. Of the 50 claims, 24 were reproduced, 2 partially reproduced, 2 not reproduced and 22 blocked. The entry passes its checks, ran cleanly from a fresh environment, and the verifier's package is built.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| table1-symptom-scores | reproduced | all four means equal to two decimals |
| table1-sex-differs-age-does-not | reproduced | χ² 5.08 (5.08) |
| table1-performance-no-group-difference | reproduced | smallest p 0.20 |
| fig2a-anxiety-learning-bias | reproduced | rho -0.377 (-0.37) |
| fig2a-anxiety-nogo-learning | reproduced | 0.347 (0.35) |
| fig2a-anxiety-go-learning-null | reproduced | -0.173 (-0.16) |
| fig2b-anxiety-rt-bias | reproduced | size 0.249 (0.26), under one of four readings |
| fig2b-anxiety-nogo-rt | reproduced | -0.385 and -0.350 (-0.36) |
| fig2b-anxiety-go-rt-null | reproduced | smallest p 0.22 |
| model-comparison | reproduced | likelihood difference 8.69 (8.17) |
| table1-gain-learning-rate | **not reproduced**, seed-sensitive | p 0.052 (0.008); 0.017 to 0.068 over five seeds |
| table1-other-parameters-null | reproduced | p 0.43 and 0.56 |
| erp-amplitudes-no-group-difference | reproduced | p 0.25 and 0.20 |
| fig3a-frn-anxiety-null | reproduced | 0.283, p 0.057 (0.23, p 0.13) |
| eeg-pe-coupling-no-group-difference | reproduced, seed-sensitive | p 0.089 and 0.29 |
| fig3cd-pe-coupling-robust | reproduced, assumed, seed-sensitive | punishment p 0.036 |
| fig3c-frn-pe-anxiety | **partially**, assumed, seed-sensitive | 0.308 (0.43); 0.415 with the code's baseline |
| frn-pe-learning-bias | reproduced, assumed | -0.348 (-0.35) |
| frn-pe-go-not-nogo | **partially** | Go -0.483 (-0.37) |
| fig5ab-ctl-pe-split-erps | reproduced, assumed | t 3.75 and 5.37 |
| fig4ab-theta-and-delta | reproduced | peaks at 5.4 and 2.3 Hz |
| fig4c-theta-anxiety | reproduced | cluster covers the whole theta region |
| fig4e-theta-learning-bias | reproduced, assumed | -0.356 (-0.38) |
| fig4e-theta-nogo-not-go | **not reproduced** | NoGo 0.226, p 0.13 (0.30); Go -0.327, p 0.026 |
| delta-learning-null, ctl-power-learning-null | reproduced (2) | no significant correlation |
| sobel-mediation-null | reproduced | z 1.61 (1.65) |
| power-pe-coupling-weaker | reproduced, assumed | same signs, weaker |
| 19 claims that use the depression score | blocked, `data_missing` | |
| 3 sLORETA claims (fig5a-ctl, fig5a-dep, fig5b-ctl) | blocked, `not_runnable` | |

## 2. Findings, assumptions and questions

**Dataset**
- **Critical:** the event files label the left and right response keys the wrong way round. Trusting the labels turns every accuracy upside down.
- **Major:** the BDI cognitive and affective subscales behind the paper's depression score are missing.
- **Minor:**
  - The reinforcement learning scripts are missing.
  - An eye channel is flat in 19 recordings.
  - Channel types and the sex codes are poorly described.
  - One age is missing.

**Paper**
- The code uses an ERP baseline of -300 to -200 ms, while the Methods say -200 to 0 ms. Only the code's baseline brings the correlation of anxiety with FRN-PE coupling within tolerance of the published value.
- The deposited cluster threshold is 200 pixels, while the Methods say 500.
- The sign given for Go minus NoGo reaction time does not match its description.

**Assumptions**
- I removed the blink components named by either of the two lists in the authors' script. Four outcomes change under another component rule.
- The paired t test at FCz (fig5ab) and reading "similar" as "same sign" (power-pe) are assumptions the claims file already states.

**Questions for the paper's authors**
1. Which baseline do the published values use?
2. From what ranges were the 10 starting points of the model fits drawn?
3. Which ICA components were removed, and is the decomposition available?

I asked a reader no questions.

**Another deposit:** the paper also names PRED+CT accession d006, which the claims file says holds the subjects' values. It is a shared folder with no version or DOI. My plain request for it returned HTTP 401, and I did not pursue it. If the subscales could be published in a pinned form, the 19 depression claims might become testable.

## 3. Protocol points

1. **Public but unpinned data:** no blocking reason fits data that sit in an unversioned folder. I used `data_missing` and explained it in the notes.
2. **Methods and code disagree, and only the code matches the paper:** the rule is to follow the Methods, so I recorded "partially reproduced" with the code's result as a variant.
3. **Claims blocked in part:** there is no outcome for a claim where only some of its tests can run. I blocked these and reported the testable parts.
4. **Substitute measures:** the protocol does not say whether they may be shown for blocked claims. I showed the BDI total, marked as deciding nothing.
5. **Seeds for shared computations:** seeds are defined per claim, but the model fits serve many claims. I used the seed of `model-comparison` throughout.
6. **`assumed` when the criterion already names a reading:** this is unclear. I set it wherever the result changes with the component rule, or where the criterion itself says "assumption".
7. **Reading order:** "Do not download files" and "read only what a claim needs" conflict with ICA, which needs whole recordings. I read them into memory only.

## 4. Runtime and failures

- **Runtime:** the notebook took 31 minutes, 29 of them on the EEG.
- **Two bugs of mine, both fixed before the final run:** the ERP filter mixed samples across trials, and my channel interpolation was numerically unstable. The second invalidated a complete 47-minute pass, which I discarded and reran using EEGLAB's own formula.
- **Not covered:** the time-frequency variants do not include the eye-only or blink-map-only component rules. The sLORETA page did not answer from the runner, so I did not try to install that package.

## End of run

53 turns, 135 minutes, $5.87 at API prices, result: success.
