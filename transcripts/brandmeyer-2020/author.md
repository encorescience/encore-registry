# brandmeyer-2020 · author · run 53147279014

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives tools; wc docs/*.md paper/*
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brandmeyer-2020.yaml"
}
```

```
1	# Claims for Brandmeyer & Delorme (2020), Frontiers in Human Neuroscience 14:246, "Closed-Loop
2	# Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation",
3	# doi:10.3389/fnhum.2020.00246. Dataset OPENNEURO:ds004350.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC7344173, JATS flattened), in
8	# paper/10.3389-fnhum.2020.00246.txt: main text, Materials and Methods, Table 1 and the figure
9	# legends. The footnote of Table 1, lost in the flattening, was read in the JATS at Europe PMC. No PDF
10	# was supplied; Figures 5 to 8 were read as images at the publisher's site, because they print numbers
11	# and labels found nowhere in the text (p-values in Figure 7, the 30-45 Hz band in Figure 8). Values
12	# read off an image are marked so. The supplement is one video of a feedback block (Video_1.mov);
13	# no result rests on it and it was not viewed.
14	#
15	# Code read. https://github.com/arnodelorme/neurofeedbacklab, HEAD d15ae199 (2026-04-23), and the
16	# original experiment scripts at commit 92e9f350 (2017-03-25, src/neurofeedback_process.m and
17	# neurofeedback_setup.m). It holds the real-time acquisition and feedback program only. There is no
18	# code for the n-back, SART or local-global tasks, for the offline EEG processing or for any
19	# statistical test (the paper used Statistica, R and EEGLAB).
20	#
[... 516 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls entries/fouke-2025 paper papers questions | head -40; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls papers/datasets | grep -i brandm; cat papers/datasets/brandmeyer-2020.yaml; ls papers/author-notes questions | grep -i brand; nproc; free -g|head -2; wc -c docs/design.md README.md paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-900 | head -330
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 400 paper/10.3389-fnhum.2020.00246.txt | head -c 75000 | sed -n '/Materials and Methods/,$p' | head -230
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/blfu0qbce.txt; head -c 17500 $F | tail -c 15600
```

```
nd from Monday to Thursday in the second week ( Figure 1 ). On the first and last days of neurofeedback training participants completed the Executive 
Functioning Battery (EF battery; ∼40 min). The EF battery was collected pre-neurofeedback on the first session and post-neurofeedback on the last session. Each Neurofeedback training session consisted of six 5-min training blocks, separated by short 2–3 min breaks. This was done to assess the comparability of both subject groups with respect to motivation, commitment and perceived training 
difficulty. The length of the five-min training were implemented to prevent concentration declines ( Enriquez-Geppert et al., 2014 ). Each subject came into the lab for the Neurofeedback sessions at the same time of day as their initial recording throughout the experiment. This was to ensure that a full 24 h had passed between the previous session and that this time duration was standardized 
across participants (i.e., a participant recorded at 10am the first day returned throughout the experiment at 10 a.m.).

Participants received either the neurofeedback or sham-neurofeedback training over the course of eight training from Tuesday to Friday in the first week, and from Monday to Thursday in the second week. Each Neurofeedback training session consisted of six five-min training blocks, separated by short 2–6 min breaks. The battery of tasks measuring executive functions were collected pre-neurofeedback 
on the first session and post-neurofeedback on the last session.

Participants received either the neurofeedback or sham-neurofeedback training over the course of eight training from Tuesday to Friday in the first week, and from Monday to Thursday in the second week. Each Neurofeedback training session consisted of six five-min training blocks, separated by short 2–6 min breaks. The battery of tasks measuring executive functions were collected pre-neurofeedback 
on the first session and post-neurofeedback on the last session.

## E
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/blfu0qbce.txt; tail -c +17500 $F | head -c 15700
```

```
aged across all sessions (start baseline, blocks 1 through 6, end baseline) for FMθ, alpha, and beta frequencies relative to the amplitude observed during 
the first start baseline as change in percent. Effects were analyzed by a repeated-measures ANOVA with factors block (start baseline, blocks 1 through 6, end baseline) and group (neurofeedback vs. sham). Custom scripts under R were used as well the Statistica software to perform statistical analysis.

## Executive Functioning Tasks

One the first and last day, participants performed and executive functioning battery consisting of a n-back task, SART, and a Local Global task. We additionally collected participants’ anatomical and functional MRI before and after the neurofeedback protocol, however the results will be reported separately. For all stimulus presentations, we used a desktop computer running the Matlab 
Psychophysics toolbox (v3.0.8) under Windows 7 operating systems. Stimuli were presented on a 17” DELL M781 mm CRT computer screen set to 75 Hz with a resolution of 800 × 600.

## N-back Task

Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back. The visual stimuli consisted of a sequence of 4 letters (A,B,C,D) presented black on a gray background. The participants observed stimuli on a visual display and responded using the spacebar on a keyboard. In the 1-back condition, the target was any letter identical to the 
trial immediately preceding one (i.e., one- back). In the 2-back condition, the target was any letter that had been presented two trials back, and in the 3-back condition, the target was any letter presented three trials back. In this way, working memory load varied from 1 to 3 items. Stimuli were presented on the screen for a duration of 1 s, after which a fixation cross was presented for 500 
ms. Participants responded to each stimulus by pressing the spacebar with their right hand upon target presentation. If no spaceb
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,collections,pickle,os
q='{ snapshot(datasetId: "ds004350", tag: "2.0.0") { tag created hexsha description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds004350"){snapshots{tag created}} }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))
s=d['data']['snapshot'];print({k:v for k,v in s.items() if k!='files'},d['data']['dataset'],d.get('errors'))
pickle.dump(s['files'],open(os.environ['TMPDIR']+'/w/files.pkl','wb'))
f=[x for x in s['files'] if not x['directory']]
print(len(f),sum(x['size'] for x in f)/1e9)
import re
c=collections.Counter(re.sub(r'\d\d\d?','NN',x['filename']) for x in f)
for k,v in sorted(c.items()):print(v,k)
for x in f:
  if 'sub-001' in x['filename'] or '/' not in x['filename']:print(x['filename'],x['size'],x['id'][:30],x['urls'][0][:130])
E
python3 $TMPDIR/w/ls.py; which uv; ls tools; python3 -c "import numpy,mne"
```

```
Exit code 1
{'tag': '2.0.0', 'created': '2025-02-07T16:56:30.000Z', 'hexsha': 'bf20b3fa94ef923ce279cf036400208847ed0413', 'description': {'Name': 'Executive Functionning Study for Assessing the Effect of Neurofeedback', 'ReferencesAndLinks': ['https://www.frontiersin.org/articles/10.3389/fnhum.2020.00246/full'], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds004350.v2.0.0'}} {'snapshots': [{'tag': '1.0.0', 'created': '2022-12-05T20:12:40.000Z'}, {'tag': '1.1.0', 'created': '2022-12-06T03:28:01.000Z'}, {'tag': '1.1.1', 'created': '2022-12-09T20:02:17.000Z'}, {'tag': '1.1.2', 'created': '2025-02-06T17:58:24.000Z'}, {'tag': '2.0.0', 'created': '2025-02-07T16:56:30.000Z'}]} None
1325 28.810754598
1 .datalad/config
1 .gitattributes
1 CHANGES
1 README
1 code/README.md
1 code/bids_script.m
1 code/channelocs.set
1 code/sinfo_LG_NNNN.m
1 code/sinfo_NB_NNNN.m
1 code/sinfo_SART_NNNN.m
1 code/tasks/README.md
1 code/tasks/localGlobalAttention.m
1 code/tasks/nback.m
1 code/tasks/sart.m
1 dataset_description.json
1 events.json
1 participants.json
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; uv venv -q -p 3.13 v && uv pip install -q -p v numpy scipy pandas matplotlib mne statsmodels h5py fsspec aiohttp requests python-picard pymatreader nbformat jupyter numba 2>&1 | tail -3
cat > show.py <<'E'
import pickle,urllib.request,sys,os
F={x['filename']:x for x in pickle.load(open(os.environ['TMPDIR']+'/w/files.pkl','rb'))}
for n in sys.argv[1:]:
  b=urllib.request.urlopen(F[n]['urls'][0].replace(' ','%20')).read()
  print('=====',n,len(b));print(b.decode('utf8','replace')[:9000])
E
python3 show.py README CHANGES dataset_description.json participants.tsv participants.json events.json code/README.md code/tasks/README.md code/bids_script.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sleep 20; python3 show.py code/tasks/nback.m code/tasks/sart.m code/tasks/localGlobalAttention.m; python3 - <<'E'
import pickle,re,collections
f=[x for x in pickle.load(open('files.pkl','rb')) if not x['directory']]
c=collections.Counter(re.sub(r'sub-\d+','sub-X',x['filename']) for x in f if x['filename'].startswith('sub-'))
for k,v in sorted(c.items()):print(v,k)
print([ (x['filename'],x['size']) for x in f if 'code/' in x['filename'] or ('sourcedata' in x['filename'] and not re.search(r'[12]_(LG|NB[123]|SART)_BDFdata_Testdata-Deci.bdf$',x['filename']))])
E
```

```
Fri Jan  1 14:08:54 UTC 2027
===== README 4017
## Executive Functioning Tasks

The data of this dataset was collected as part of an executive functioning battery consisting of three separate tasks: 

1) N-Back (NB)

2) Sustained Attention to Response Task (SART)

3) Local Global (LG)

The original experiment details in which these tasks were conducted in addition to can be read about here (https://doi.org/10.3389/fnhum.2020.00246).

**Experiment Design:** Two sessions of each task were conducted on the first and last day of the neurofeedback experiment with 24 participants (mentioned above).

**[N-Back (NB)]** Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back. The visual stimuli consisted of a sequence of 4 letters (A, B, C, D) presented black on a gray background. Participants observed stimuli on a visual display and responded using the spacebar on a provided keyboard. In the 1-back condition, the target was any letter identical to the trial immediately preceding one. In the 2-back and 3-back conditions, the target was any letter that was presented two or three trials back, respectively. The stimuli were presented on a screen for a duration of 1 s, after which a fixation cross was presented for 500 ms. Participants responded to each stimulus by pressing the spacebar with their right hand upon target presentation. If no spacebar was pressed within 1500 ms of the stimulus presentation, a new stimulus was presented. Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool.

**[Sustained Attention to Response Task (SART)]** Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 - the same digit could not be presented twice in a row) and instructed to press the spacebar for each digit, except for when presented with the digit 3. Each number was presented for 400 ms in white on a gray b
[... 329 more lines not kept]
```

```
===== code/tasks/nback.m 6565
% NBACK()
% Execute a N_BACK task

subj = input('Enter subuject name:', 's');
backval = input('Enter 1 for 1-back and 2 for 2-back:');
if backval ~= 1 && backval ~= 2
    error('Wrong value for n back')
end;
adrBoard         = true;
number_of_trials = 360;

% Window size
PARAM.WindowWidth = 800;
PARAM.WindowHeight = 600;
PARAM.refreshrate  = 75; % CHANGE THIS HERE FOR A DIFFERENT SCREEN
PARAM.crossSize = 16;
PARAM.crossThickness = 2;
PARAM.crossGrayLevel = 255;
PARAM.backgroundGrayLevel = 168;
[... 695 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 show.py code/bids_script.m >/dev/null; python3 - <<'E'
import pickle,urllib.request
F={x['filename']:x for x in pickle.load(open('files.pkl','rb'))}
b=urllib.request.urlopen(F['code/bids_script.m']['urls'][0]).read().decode('utf8','replace')
print(b[8800:])
b=urllib.request.urlopen(F['code/sinfo_NB_020717.m']['urls'][0]).read().decode('utf8','replace')
print(b[:2500])
E
```

```
)/EEG.srate;

                                if EEG.event(iEvent-1).response_time*1000  < 150
                                    EEG.event(iEvent  ).response_out_of_range = 'yes';
                                    EEG.event(iEvent-1).response_out_of_range = 'yes';
                                elseif EEG.event(iEvent-1).response_time*1000 > 1500
                                    EEG.event(iEvent  ).response_out_of_range = 'yes';
                                    EEG.event(iEvent-1).response_out_of_range = 'yes';
                                else 
                                    EEG.event(iEvent  ).response_out_of_range = 'no';
                                    EEG.event(iEvent-1).response_out_of_range = 'no';
                                end
                            end
                        end
                    end

                elseif strcmpi(experiment, 'SART')
                    % ******************
                    % SART experiment
                    % ******************
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import pickle,io,os,re,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
F=[x for x in pickle.load(open('files.pkl','rb')) if x['filename'].endswith('_events.tsv')]
def g(x):
  for k in range(4):
    try: b=urllib.request.urlopen(x['urls'][0],timeout=60).read();break
    except Exception as e: time.sleep(2)
  d=pd.read_csv(io.BytesIO(b),sep='\t');m=re.search(r'sub-(\d+)_ses-(\w+)_task-(\w+)_events',x['filename'])
  d.insert(0,'task',m[3]);d.insert(0,'ses',m[2]);d.insert(0,'sub',int(m[1]));return d
with ThreadPoolExecutor(16) as p: L=list(p.map(g,F))
pickle.dump(L,open('ev.pkl','wb'))
print(len(L))
pd.set_option('display.width',220,'display.max_columns',30,'display.max_rows',400)
for t in ['NB1','NB2','SART','LG']:
  d=[x for x in L if x.task[0]==t][0];print(t,list(d.columns));print(d.head(14))
E
v/bin/python -I ev.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hd.py <<'E'
import pickle,urllib.request,io,numpy as np,scipy.io,time
F={x['filename']:x for x in pickle.load(open('files.pkl','rb'))}
t=time.time()
x=F['sub-001/ses-pre/eeg/sub-001_ses-pre_task-NB2_eeg.set'];b=urllib.request.urlopen(x['urls'][0]).read();print(len(b),time.time()-t,b[:130])
m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
print(m.keys());E=m['EEG'] if 'EEG' in m else None
d=E.__dict__ if E is not None else m
for k,v in d.items():
  print(k, getattr(v,'shape',None) if isinstance(v,np.ndarray) and v.size>20 else repr(v)[:300])
E
v/bin/python -I hd.py; python3 show.py sub-001/ses-pre/eeg/sub-001_ses-pre_task-NB2_eeg.json sub-001/ses-pre/eeg/sub-001_ses-pre_task-NB2_channels.tsv | head -60
```

```
240
NB1 ['sub', 'ses', 'task', 'onset', 'duration', 'sample', 'value', 'stimulus', 'response_type', 'response_time']
    sub  ses task      onset  duration  sample value   stimulus response_type  response_time
0    24  pre  NB1   2.785156       NaN     713     C  nontarget           NaN            NaN
1    24  pre  NB1   4.425781       NaN    1133     B  nontarget           NaN            NaN
2    24  pre  NB1   6.015625       NaN    1540     B     target           hit       898.4375
3    24  pre  NB1   6.914062       NaN    1770    rt        NaN           hit       898.4375
4    24  pre  NB1   7.593750       NaN    1944     B     target           hit       691.4062
5    24  pre  NB1   8.285156       NaN    2121    rt        NaN           hit       691.4062
6    24  pre  NB1   9.164062       NaN    2346     B     target           hit       589.8438
7    24  pre  NB1   9.753906       NaN    2497    rt        NaN           hit       589.8438
8    24  pre  NB1  10.738281       NaN    2749     A  nontarget           NaN            NaN
9    24  pre  NB1  12.296875       NaN    3148     C  nontarget           NaN            NaN
10   24  pre  NB1  13.859375       NaN    3548     B  nontarget           NaN            NaN
11   24  pre  NB1  15.417969       NaN    3947     D  nontarget           NaN            NaN
12   24  pre  NB1  16.992188       NaN    4350     C  nontarget           NaN            NaN
13   24  pre  NB1  18.550781       NaN    4749     D  nontarget           NaN            NaN
NB2 ['sub', 'ses', 'task', 'onset', 'duration', 'sample', 'value', 'stimulus', 'response_type', 'response_time']
    sub  ses task      onset  duration  sample value   stimulus response_type  response_time
0    24  pre  NB2  11.492188       NaN    2942     C  nontarget           NaN            NaN
[... 46 more lines not kept]
```

```
34084536 1.3353214263916016 b'MATLAB 5.0 MAT-file, Platform: MACA64, Created on: Thu May  2 11:54:29 2024                                         \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00'
dict_keys(['__header__', '__version__', '__globals__', 'setname', 'filename', 'filepath', 'subject', 'group', 'condition', 'session', 'comments', 'nbchan', 'trials', 'pnts', 'srate', 'xmin', 'xmax', 'times', 'data', 'icaact', 'icawinv', 'icasphere', 'icaweights', 'icachansind', 'chanlocs', 'urchanlocs', 'chaninfo', 'ref', 'event', 'urevent', 'eventdescription', 'epoch', 'epochdescription', 'reject', 'stats', 'specdata', 'specicaact', 'splinefile', 'icasplinefile', 'dipfit', 'history', 'saved', 'etc', 'run', 'roi', 'datfile'])
__header__ b'MATLAB 5.0 MAT-file, Platform: MACA64, Created on: Thu May  2 11:54:29 2024'
__version__ '1.0'
__globals__ []
setname 'AB FB NB pre'
filename 'sub-001_ses-pre_task-NB2_eeg.set'
filepath '../bids/sub-001/ses-pre/eeg'
subject 'AB'
group array([], dtype='<U1')
condition array([], dtype='<U1')
session array([], dtype=uint8)
comments 'Original file: ../data/AB/AB1_NB2_BDFdata_Testdata-Deci.bdf'
nbchan 64
trials 1
pnts 128256
srate 256
xmin 0
xmax 500.99609375
times (128256,)
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > si.py <<'E'
import pickle,urllib.request,re,numpy as np,collections
F={x['filename']:x for x in pickle.load(open('files.pkl','rb'))}
S={}
for t in ['NB','SART','LG']:
  s=urllib.request.urlopen(F[f'code/sinfo_{t}_020717.m']['urls'][0]).read().decode('utf8','replace')
  ent=re.split(r'sInfo\(end\+1\)',s)[1:]
  L=[]
  for e in ent:
    e='sInfo(end)'+e; d={}
    for m in re.finditer(r'sInfo\(end\)\.(\w+)\s*=\s*(.*?);\s*(?=\n|\r|$|%)',e,re.S): d[m[1]]=m[2].strip()
    L.append(d)
  S[t]=L
  print(t,len(L),collections.Counter(tuple(d) for d in L))
  for i,d in enumerate(L):
    bc=re.sub(r'[\[\]{}]','',d.get('bad_comps',''));rows=[r.split() for r in bc.split(';') if r.strip()]
    print(i,d.get('file'),d.get('name'),d.get('session'),d.get('group'),d.get('nbackcond'),'|',d.get('bad_channels'),'|',d.get('bad_data','')[:90].replace('\n',' '),'|',[len(r) for r in rows])
pickle.dump(S,open('sinfo.pkl','wb'))
E
v/bin/python -I si.py
```

```
<persisted-output>
Output too large (43.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/bwlaq3faf.txt

Preview (first 2KB):
NB 144 Counter({('file', 'name', 'session', 'group', 'nbackcond', 'bad_channels', 'bad_data', 'bad_comps'): 142, ('file', 'name', 'group', 'session', 'nbackcond', 'bad_channels', 'bad_data', 'bad_comps'): 2})
0 'AB1_NB1_BDFdata_Testdata-Deci.bdf' 'AB' 'pre' 'FB' '1' | {'P1' 'PO3' 'Pz' 'Fp2' 'AF8' 'P2' 'PO4' } | { [2206 2420;119547 120626] } | [57, 57, 57, 57]
1 'AB1_NB2_BDFdata_Testdata-Deci.bdf' 'AB' 'pre' 'FB' '2' | {'P1' 'PO3' 'Pz' 'Fp2' 'AF8' 'P2' 'PO4'} | { [27022 27240;37869 38008;89400 89640;118269 118330] } | [57, 57, 57, 57]
2 'AB1_NB3_BDFdata_Testdata-Deci.bdf' 'AB' 'pre' 'FB' '3' | {'P1' 'PO3' 'Pz' 'Fp2' 'AF8' 'P2' 'PO4'} | { [32057 32085] } | [57, 57, 57, 57]
3 'AB2_NB1_BDFdata_Testdata-Deci.bdf' 'AB' 'post' 'FB' '1' | {'P1' 'P3' 'PO3' 'POz' 'Pz' 'Fp2' 'P2' 'AF7' 'AF8' 'PO4'} | { } | [54, 54]
4 'AB2_NB2_BDFdata_Testdata-Deci.bdf' 'AB' 'post' 'FB' '2' | {'P1' 'P3' 'PO3' 'POz' 'Pz' 'Fp2' 'P2' 'AF7' 'AF8' 'PO4'} | { [1233 2046;67990 68016;97884 98276;116212 116762;117208 117259] } | [54, 54]
5 'AB2_NB3_BDFdata_Testdata-Deci.bdf' 'AB' 'post' 'FB' '3' | {'P1' 'P3' 'PO3' 'POz' 'Pz' 'Fp2' 'P2' 'AF7' 'AF8' 'PO4'} | { [2334 2690;3283 4184;10202 10726;13603 13718;17638 17718;32020 32129;55885 55944;63886 6 | [54, 54]
6 'AC1_NB1_BDFdata_Testdata-Deci.bdf' 'AC' 'pre' 'FB' '1' | { 'Fp1' 'AF7' 'AF8' 'AF4' 'P1' 'P3' 'PO3' 'POz' 'Pz' 'P2' 'T8' 'PO4'} | { [103 10581;15961 16061;21994 22086;97081 97250;124978 125635] } | [52, 52]
7 'AC1_NB2_BDFdata_Testdata-Deci.bdf' 'AC' 'pre' 'FB' '2' | { 'Fp1' 'AF7' 'AF8' 'AF4' 'P1' 'P3' 'PO3' 'POz' 'Pz' 'P2' 'T8' 'PO4'} | { [24821 25103;26563 26570;54121 54218;75357 75391;80120 80211;93487 93737;122367 124159]  | [52, 52]
8 'AC1_NB3_BDFdata_Testdata-Deci.bdf' 'AC' 'pre' 'FB' '3' | { 'Fp1' 'AF7' 'AF8' 'AF4
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import pickle,pandas as pd,numpy as np
pd.set_option('display.width',250,'display.max_columns',40,'display.max_rows',500)
L=pickle.load(open('ev.pkl','rb'))
R=[]
for d in L:
  t=d.task[0]; r=dict(sub=d['sub'][0],ses=d.ses[0],task=t,n=len(d),dur=d.onset.max(),sorted=d.onset.is_monotonic_increasing)
  rt=d.value.astype(str).str.startswith('r'); s=d[~rt]; r['nstim']=len(s); r['nresp']=rt.sum(); r['soa']=s.onset.diff().median(); r['maxgap']=s.onset.diff().max()
  for k,v in s.response_type.fillna('none').value_counts().items(): r[k]=v
  if t!='LG':
    for k,v in s.value.astype(str).value_counts().items(): r['v_'+k]=v
  if 'stimulus' in d: r['targ']=(s.stimulus=='target').sum(); r['targ_hit']=((s.stimulus=='target')&(s.response_type=='hit')).sum()
  r['rtmed']=s.response_time.median(); r['rtmin']=s.response_time.min(); r['rtmax']=s.response_time.max()
  R.append(r)
R=pd.DataFrame(R).sort_values(['task','sub','ses'],ascending=[1,1,0]).round(2)
for t,g in R.groupby('task'): print(t);print(g.dropna(axis=1,how='all').drop(columns='task').to_string(index=False))
E
v/bin/python -I beh.py
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/b71a4akhb.txt

Preview (first 2KB):
LG
 sub  ses    n     dur  sorted  nstim  nresp  soa  maxgap  correct  error  none  rtmed  rtmin  rtmax
   1  pre 1638 1356.62    True    819    819 1.57   15.54    810.0    9.0   NaN   0.50   0.34   1.44
   1 post 1600 1301.84    True    800    800 1.54   18.17    790.0   10.0   NaN   0.47   0.32   1.69
   2  pre 1600 1291.28    True    800    800 1.53    8.02    775.0   25.0   NaN   0.46   0.27   1.46
   2 post 1600 1317.89    True    800    800 1.57    8.19    769.0   31.0   NaN   0.51   0.26   2.20
   3  pre 1600 1316.61    True    800    800 1.57    8.25    694.0  106.0   NaN   0.50   0.31   2.72
   3 post 1599 1410.36    True    800    799 1.60   43.65    686.0  113.0   1.0   0.53   0.08   3.45
   4  pre 1600 1341.48    True    800    800 1.57   23.09    742.0   58.0   NaN   0.50   0.30   1.39
   4 post 1087 1317.26    True    539    548 1.57   79.99    454.0   43.0  42.0   0.49   0.33  75.82
   5  pre 1599 1436.76    True    799    800 1.64   26.43    736.0   63.0   NaN   0.57   0.24   4.33
   5 post 1599 1321.99    True    800    799 1.56    9.37    768.0   31.0   1.0   0.48   0.32   1.52
   6  pre 1600 1275.88    True    800    800 1.52   12.12    747.0   53.0   NaN   0.44   0.30   1.01
   6 post 1600 1315.57    True    800    800 1.50   37.49    759.0   41.0   NaN   0.43   0.29   2.05
   7  pre 1599 1249.78    True    800    799 1.52    6.79    765.0   34.0   1.0   0.45   0.29   1.90
   7 post 1598 1236.18    True    800    798 1.51    4.88    682.0  116.0   2.0   0.44   0.15   2.16
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results; sed -n '50,160p' $D/b71a4akhb.txt | cut -c1-165
```

```
24 post 1592 1895.22    True    800    792 1.61   15.60    739.0   53.0   8.0   0.54   0.07  14.54
NB1
 sub  ses   n    dur  sorted  nstim  nresp  soa  maxgap  none  rtmed  rtmin    rtmax  hit  miss  false_alarm  v_B  v_C  v_D  v_A  targ  targ_hit  late_hit  v_5  v_6 
   1  pre 354 457.40    True    280     74 1.56    1.75 206.0 402.34 324.22   730.47 73.0   NaN          1.0 66.0 70.0 65.0 79.0  73.0      73.0       NaN  NaN  NaN 
   1 post 332 445.61    True    271     61 1.56   14.50 210.0 464.84 382.81   957.03 61.0   NaN          NaN 61.0 67.0 70.0 73.0  61.0      61.0       NaN  NaN  NaN 
   2  pre 353 463.58    True    280     73 1.56    1.71 203.0 503.91 343.75  1230.47 71.0   4.0          2.0 63.0 69.0 73.0 75.0  73.0      71.0       NaN  NaN  NaN 
   2 post 365 462.18    True    280     85 1.56    1.95 195.0 527.34 347.66  1355.47 83.0   NaN          2.0 65.0 77.0 75.0 63.0  83.0      83.0       NaN  NaN  NaN 
   3  pre 348 457.67    True    280     68 1.57    1.59 208.0 528.81 388.67  1263.18 65.0   4.0          3.0 68.0 74.0 74.0 64.0  67.0      65.0       NaN  NaN  NaN 
   3 post 344 464.50    True    280     64 1.57    1.64 206.0 550.78 441.41  1187.50 61.0  10.0          3.0 86.0 66.0 61.0 67.0  66.0      61.0       NaN  NaN  NaN 
   4  pre 356 458.88    True    280     76 1.56    1.72 194.0 564.45 390.62  1015.62 73.0  10.0          3.0 65.0 83.0 71.0 61.0  79.0      73.0       NaN  NaN  NaN 
   4 post 306 463.13    True    259     47 1.57    9.44 192.0 671.88 484.38  5570.31 41.0  18.0          8.0 52.0 76.0 75.0 52.0  51.0      41.0       NaN  1.0  1.0 
   5  pre 351 474.14    True    280     71 1.57    1.59 194.0 796.88 496.09  1351.56 70.0  15.0          1.0 68.0 74.0 71.0 67.0  78.0      70.0       NaN  NaN  NaN 
   5 post 347 483.97    True    280     67 1.57    1.75 205.0 757.81  70.31  1265.62 66.0   8.0          1.0 64.0 76.0 73.0 67.0  71.0      66.0       NaN  NaN  NaN 
   6  pre 340 462.41    True    280     60 1.57    1.67 216.0 583.50 44
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results; sed -n '160,260p' $D/b71a4akhb.txt | cut -c1-165; echo; awk -F'|' '{print substr($1,1,70)"|"substr($2,1,70)"|"length($3)"|"$4}' $D/bwlaq3faf.txt | sed 's/_BDFdata_Testdata-Deci//' | head -250
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/bwmwc9lz9.txt

Preview (first 2KB):
   4 post 318 457.32    True    276     42 1.57    6.36 170.0  984.38  62.50 1636.72 26.0  64.0         14.0 76.0 73.0 67.0 60.0  65.0      26.0       2.0
   5  pre 298 531.54    True    280     18 1.57    1.59 157.0  759.77  82.03 1398.44  9.0 105.0          9.0 74.0 60.0 76.0 70.0  71.0       9.0       NaN
   5 post 315 446.24    True    280     35 1.57    1.70 184.0  917.97  78.12 1398.44 25.0  61.0         10.0 73.0 71.0 65.0 71.0  60.0      25.0       NaN
   6  pre 384 464.76    True    280    104 1.57    1.63 135.0  755.13  67.38 1746.58 49.0  40.0         54.0 73.0 73.0 65.0 69.0  74.0      49.0       2.0
   6 post 367 454.02    True    280     87 1.57    1.59 152.0  597.66 335.94 1269.53 43.0  41.0         44.0 73.0 63.0 65.0 79.0  70.0      43.0       NaN
   7  pre 348 468.27    True    280     68 1.56    1.76 162.0  820.31  66.41 1714.84 50.0  46.0         14.0 66.0 65.0 71.0 78.0  81.0      50.0       8.0
   7 post 334 452.66    True    280     54 1.56    1.65 169.0  625.00  62.50 1558.59 40.0  57.0         14.0 79.0 59.0 67.0 75.0  72.0      40.0       NaN
   8  pre 308 458.74    True    280     28 1.57    1.60 179.0  607.67  69.34 1656.25 24.0  72.0          3.0 66.0 66.0 55.0 93.0  67.0      24.0       2.0
   8 post 308 472.93    True    280     28 1.57    1.71 152.0  474.61 394.53 1312.50 23.0 100.0          5.0 68.0 56.0 75.0 81.0  80.0      23.0       NaN
   9  pre 324 457.64    True    280     44 1.57    1.59 173.0  763.43  61.04 1525.39 30.0  63.0         14.0 68.0 68.0 81.0 63.0  66.0      30.0       NaN
   9 post 327 458.71    True    278     49 1.57    4.72 172.0  730.47 324.22 1648.44 36.0  56.0         12.0 68.0 63.0 79.0 68.0  71.0      36.0       2.0
  10  pre 323 455.04    True    280     43 1.57    1.63 148.0
[... 2 more lines not kept]
```

**Agent**

NB2 `ses-pre` looks identical for sub-006 and sub-007, and for sub-009 and sub-012. If confirmed, that is one recording filed under two people. I'm checking where it comes from.

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results; sed -n '12,110p' $D/bwmwc9lz9.txt | cut -c1-150
```

```
10  pre 323 455.04    True    280     43 1.57    1.63 148.0  472.66  70.31 1699.22 10.0  88.0         32.0 66.0 73.0 68.0 73.0  67.0      10.0      
  10 post 311 470.52    True    280     31 1.57    1.72 147.0  828.12  62.50 1535.16 10.0 102.0         21.0 58.0 66.0 85.0 71.0  66.0      10.0      
  11  pre 356 463.29    True    280     76 1.57    1.59 178.0  673.83 449.22 1738.28 64.0  25.0         11.0 66.0 75.0 72.0 67.0  80.0      64.0      
  11 post 338 467.23    True    280     58 1.57    1.59 206.0  701.17 406.25 1113.28 51.0  16.0          7.0 71.0 77.0 71.0 61.0  59.0      51.0      
  12  pre 213 334.00    True    185     28 1.56    1.64  88.0  646.48 140.62 1691.41 17.0  68.0         10.0 48.0 53.0 32.0 52.0  58.0      17.0      
  12 post 308 470.91    True    260     48 1.56    1.65 161.0  718.75 433.59 1355.47 36.0  51.0         12.0 72.0 45.0 75.0 68.0  66.0      36.0      
  13  pre 322 455.31    True    280     42 1.57    1.59 165.0  693.36 441.41 1281.25 35.0  73.0          7.0 70.0 72.0 69.0 69.0  77.0      35.0      
  13 post 332 453.70    True    280     52 1.57    1.59 164.0  785.16  74.22 1707.03 45.0  62.0          5.0 59.0 70.0 88.0 63.0  85.0      45.0      
  14  pre 314 450.49    True    280     34 1.56    1.64 165.0  554.69 214.84 1410.16 20.0  81.0         14.0 76.0 61.0 70.0 73.0  65.0      20.0      
  14 post 319 455.61    True    280     39 1.56    1.63 178.0  636.72 398.44 1226.56 30.0  63.0          9.0 70.0 82.0 63.0 65.0  66.0      30.0      
  15  pre 326 455.77    True    280     46 1.57    1.74 194.0  593.75 125.00 1457.03 41.0  40.0          5.0 64.0 55.0 91.0 70.0  65.0      41.0      
  15 post 344 455.26    True    280     64 1.57    1.59 198.0  656.25 460.94 1363.28 61.0  18.0          3.0 86.0 62.0 64.0 68.0  71.0      61.0      
  16  pre 349 459.45    True    280     69 1.57    1.59 187.0  621.09 433.59 1296.88 64.0  24.0          5.0 69.0 72.0 70.0 69.0  79.0      64.0      
  16 post 356 460.96    True    280    
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results; cd $TMPDIR/w; sed -n '1,49p' $D/b71a4akhb.txt | cut -c1-120;  cat > si2.py <<'E'
import pickle,re
S=pickle.load(open('sinfo.pkl','rb'))
for t in S:
  for i,d in enumerate(S[t]):
    bc=re.sub(r'[\[\]{}]','',d.get('bad_comps',''));rows=[len(r.split()) for r in bc.split(';') if r.strip()]
    nb=len(re.findall(r"'(.*?)'",d.get('bad_channels',''))); bd=re.findall(r'(\d+)[ ,]+(\d+)',d.get('bad_data',''))
    print(t,i//(6 if t=='NB' else 2)+1,re.sub('_BDFdata_Testdata-Deci','',d['file'])[:60],*(d.get(k,'-') for k in['name','session','group','nbackcond']),'bad',nb,'seg',len(bd),sum(int(b)-int(a) for a,b in bd)//256,'s comps',len(rows),set(rows))
E
v/bin/python -I si2.py
```

```
LG
 sub  ses    n     dur  sorted  nstim  nresp  soa  maxgap  correct  error  none  rtmed  rtmin  rtmax
   1  pre 1638 1356.62    True    819    819 1.57   15.54    810.0    9.0   NaN   0.50   0.34   1.44
   1 post 1600 1301.84    True    800    800 1.54   18.17    790.0   10.0   NaN   0.47   0.32   1.69
   2  pre 1600 1291.28    True    800    800 1.53    8.02    775.0   25.0   NaN   0.46   0.27   1.46
   2 post 1600 1317.89    True    800    800 1.57    8.19    769.0   31.0   NaN   0.51   0.26   2.20
   3  pre 1600 1316.61    True    800    800 1.57    8.25    694.0  106.0   NaN   0.50   0.31   2.72
   3 post 1599 1410.36    True    800    799 1.60   43.65    686.0  113.0   1.0   0.53   0.08   3.45
   4  pre 1600 1341.48    True    800    800 1.57   23.09    742.0   58.0   NaN   0.50   0.30   1.39
   4 post 1087 1317.26    True    539    548 1.57   79.99    454.0   43.0  42.0   0.49   0.33  75.82
   5  pre 1599 1436.76    True    799    800 1.64   26.43    736.0   63.0   NaN   0.57   0.24   4.33
   5 post 1599 1321.99    True    800    799 1.56    9.37    768.0   31.0   1.0   0.48   0.32   1.52
   6  pre 1600 1275.88    True    800    800 1.52   12.12    747.0   53.0   NaN   0.44   0.30   1.01
   6 post 1600 1315.57    True    800    800 1.50   37.49    759.0   41.0   NaN   0.43   0.29   2.05
   7  pre 1599 1249.78    True    800    799 1.52    6.79    765.0   34.0   1.0   0.45   0.29   1.90
   7 post 1598 1236.18    True    800    798 1.51    4.88    682.0  116.0   2.0   0.44   0.15   2.16
   8  pre 1600 1376.40    True    800    800 1.63   12.52    778.0   22.0   NaN   0.56   0.27   2.92
   8 post 1600 1333.19    True    800    800 1.57    9.46    774.0   26.0   NaN   0.50   0.30   3.34
   9  pre 1600 1258.57    True    800    800 1.52    8.69    754.0   46.0   NaN   0.45   0.29   2.11
   9 post 1600 1264.69    True    800    800 1.51   14.43    735.0   65.0   NaN   0.44   0.29   2.34
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > dup.py <<'E'
import pickle,re,collections,numpy as np
L=pickle.load(open('ev.pkl','rb'))
k={}
for d in L: k[(d.task[0],d['sub'][0],d.ses[0])]=d
# interval-sequence matching: fraction of stimulus interval triples shared
def sig(d):
  x=np.diff(d['sample'].values).astype(int); return set(zip(x[:-4],x[1:-3],x[2:-2],x[3:-1]))
S={a:sig(d) for a,d in k.items()}
K=list(S)
for i in range(len(K)):
  for j in range(i):
    c=len(S[K[i]]&S[K[j]])
    if c>10: print(K[i],K[j],c,len(S[K[i]]),len(S[K[j]]))
f=[x for x in pickle.load(open('files.pkl','rb')) if not x['directory'] and x['filename'].startswith('sourcedata')]
c=collections.defaultdict(list)
for x in f: c[x['id'] if not x['id'].startswith('SHA') and not x['id'].startswith('MD5') else x['id'].split('.')[0]].append((x['filename'],x['size']))
print('same checksum');[print(v) for v in c.values() if len(v)>1]
print('no')
for n in ['CC/CC1','CH/CH1','DR/DR1','GE/GE','AB/AB1_LG','YC','FL/FL1','MA/MA1_SART']:
  for x in f:
    if x['filename'].startswith('sourcedata/'+n): print(x['filename'],x['size'],x['id'][:60])
E
v/bin/python -I dup.py
```

```
<persisted-output>
Output too large (308.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/b7cpq44w5.txt

Preview (first 2KB):
Fri Jan  1 14:10:53 UTC 2027
('NB2', np.int64(24), 'pre') ('NB1', np.int64(24), 'pre') 26 251 258
('NB3', np.int64(24), 'pre') ('NB1', np.int64(24), 'pre') 16 240 258
('NB3', np.int64(24), 'pre') ('NB2', np.int64(24), 'pre') 16 240 251
('LG', np.int64(24), 'post') ('LG', np.int64(24), 'pre') 11 1575 1593
('NB1', np.int64(24), 'post') ('NB1', np.int64(24), 'pre') 15 265 258
('NB1', np.int64(24), 'post') ('NB2', np.int64(24), 'pre') 11 265 251
('NB2', np.int64(24), 'post') ('NB1', np.int64(24), 'pre') 13 237 258
('NB2', np.int64(24), 'post') ('NB2', np.int64(24), 'pre') 15 237 251
('NB2', np.int64(24), 'post') ('NB3', np.int64(24), 'pre') 15 237 240
('NB2', np.int64(24), 'post') ('NB1', np.int64(24), 'post') 15 237 265
('NB3', np.int64(24), 'post') ('NB1', np.int64(24), 'pre') 15 210 258
('NB3', np.int64(24), 'post') ('NB2', np.int64(24), 'pre') 16 210 251
('NB3', np.int64(24), 'post') ('NB3', np.int64(24), 'pre') 13 210 240
('NB3', np.int64(24), 'post') ('NB1', np.int64(24), 'post') 14 210 265
('NB3', np.int64(24), 'post') ('NB2', np.int64(24), 'post') 13 210 237
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > bdf.py <<'E'
import pickle,sys
from concurrent.futures import ThreadPoolExecutor
import requests
F=[x for x in pickle.load(open('files.pkl','rb')) if x['filename'].endswith(('.bdf','(bad)'))]
def h(x):
  b=requests.get(x['urls'][0],headers={'Range':'bytes=0-19000'},timeout=60).content
  try:
    n=int(b[252:256]); i=256+n*(16+80+8); g=lambda o,w:[b[256+n*o+w*k:256+n*o+w*k+w].decode('latin1').strip() for k in range(n)]
    return (x['filename'],x['size'],b[8:88].decode('latin1').strip(),b[88:168].decode('latin1').strip(),b[168:184].decode('latin1'),'rec',b[236:244].decode().strip(),b[244:252].decode().strip(),'nch',n,'spr',g(216,8)[0])
  except Exception as e: return (x['filename'],x['size'],b[:20],repr(e))
with ThreadPoolExecutor(24) as p: R=list(p.map(h,F))
pickle.dump(R,open('bdfh.pkl','wb'))
for r in sorted(R,key=lambda r:r[0]): print(*r)
E
v/bin/python -I bdf.py
```

```
sourcedata/AB/AB1_LG1_BDFdata_Testdata-Deci.bdf 32365056   08.12.1510.04.39 rec 648 1 nch 65 spr 256
sourcedata/AB/AB1_LG_BDFdata_Testdata-Deci.bdf 35510016   08.12.1509.44.04 rec 711 1 nch 65 spr 256
sourcedata/AB/AB1_NB1_BDFdata_Testdata-Deci.bdf 23878656   08.12.1509.06.26 rec 478 1 nch 65 spr 256
sourcedata/AB/AB1_NB2_BDFdata_Testdata-Deci.bdf 25026816   08.12.1509.15.14 rec 501 1 nch 65 spr 256
sourcedata/AB/AB1_NB3_BDFdata_Testdata-Deci.bdf 23129856   08.12.1509.24.36 rec 463 1 nch 65 spr 256
sourcedata/AB/AB1_SART_BDFdata_Testdata-Deci.bdf 19385856   08.12.1509.34.38 rec 388 1 nch 65 spr 256
sourcedata/AB/AB2_LG_BDFdata_Testdata-Deci.bdf 65262336   17.12.1510.20.04 rec 1307 1 nch 65 spr 256
sourcedata/AB/AB2_NB1_BDFdata_Testdata-Deci.bdf 22930176   17.12.1509.44.08 rec 459 1 nch 65 spr 256
sourcedata/AB/AB2_NB2_BDFdata_Testdata-Deci.bdf 23079936   17.12.1509.55.45 rec 462 1 nch 65 spr 256
sourcedata/AB/AB2_NB3_BDFdata_Testdata-Deci.bdf 24228096   17.12.1510.03.48 rec 485 1 nch 65 spr 256
sourcedata/AB/AB2_SART_BDFdata_Testdata-Deci.bdf 18637056   17.12.1510.13.18 rec 373 1 nch 65 spr 256
sourcedata/AC/AC1_LG_BDFdata_Testdata-Deci.bdf 79954176   12.01.1612.37.21 rec 1301 1 nch 80 spr 256
sourcedata/AC/AC1_NB1_BDFdata_Testdata-Deci.bdf 30617856   12.01.1611.58.48 rec 498 1 nch 80 spr 256
sourcedata/AC/AC1_NB2_BDFdata_Testdata-Deci.bdf 29819136   12.01.1612.08.22 rec 485 1 nch 80 spr 256
sourcedata/AC/AC1_NB3_BDFdata_Testdata-Deci.bdf 28160256   12.01.1612.17.40 rec 458 1 nch 80 spr 256
sourcedata/AC/AC1_SART_BDFdata_Testdata-Deci.bdf 24105216   12.01.1612.27.32 rec 392 1 nch 80 spr 256
sourcedata/AC/AC2_LG_BDFdata_Testdata-Deci.bdf 65961216   21.01.1613.15.33 rec 1321 1 nch 65 spr 256
sourcedata/AC/AC2_NB1_BDFdata_Testdata-Deci.bdf 23429376   21.01.1612.41.51 rec 469 1 nch 65 spr 256
sourcedata/AC/AC2_NB2_BDFdata_Testdata-Deci.bdf 24477696   21.01.1612.50.53 rec 490 1 nch 65 spr 256
sourcedata/AC/AC2_NB3_BDFdata_Testdata-Deci.bdf 23878656   21.01.1612.59.29 rec
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -A12 'same checksum' $HOME/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/b7cpq44w5.txt | cut -c1-400; awk 'NR>1 && /^\(/{n=$(NF-2);if(n>0.2*$NF)print}' $HOME/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/b7cpq44w5.txt | head
# one-recording look: raw or filtered, bad channel, comps
cat > one.py <<'E'
import pickle,io,re,requests,numpy as np,scipy.io,time
F={x['filename']:x for x in pickle.load(open('files.pkl','rb'))}
S=pickle.load(open('sinfo.pkl','rb'))
for n,i in [('sub-001/ses-pre/eeg/sub-001_ses-pre_task-NB2_eeg.set',1)]:
  b=requests.get(F[n]['urls'][0]).content
  t=time.time();m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False,variable_names=['data','chanlocs','srate','event']);print('load',time.time()-t)
  d=m['data'];print(d.dtype,d.mean(1)[:6],d.std(1)[:6],'commonavg',np.abs(d.mean(0)).max())
  ch=[c.labels for c in m['chanlocs']];print(ch);c=m['chanlocs'][0];print(c.X,c.Y,c.Z,c.sph_radius)
  e=m['event'];print([(x.type,x.latency) for x in e[:5]])
  r=S['NB'][i];bad=re.findall(r"'(.*?)'",r['bad_channels']);good=[c for c in ch if c not in bad]
  M=np.array([[float(z) for z in q.split()] for q in re.sub(r'[\[\]{}]','',r['bad_comps']).split(';') if q.strip()])
  for v in M: o=np.argsort(-abs(v))[:5]; print([(good[k],round(v[k],1)) for k in o], 'sum',v.sum())
E
v/bin/python -I one.py
```

```
same checksum
[('sourcedata/YC/YC1_LG_BDFdata_Testdata-Deci.bdf', 76943616), ('sourcedata/YC/YC_LG_BDFdata_Testdata-Deci.bdf', 76943616)]
[('sourcedata/GE/GE1_NB2_BDFdata_Testdata-Deci.bdf', 186118656), ('sourcedata/DR/DR1_NB2_BDFdata_Testdata-Deci.bdf', 186118656)]
[('sourcedata/CH/CH1_NB2_BDFdata_Testdata-Deci.bdf', 185719296), ('sourcedata/CC/CC1_NB2_BDFdata_Testdata-Deci.bdf', 185719296)]
no
sourcedata/CC/CC1_LG_BDFdata_Testdata-Deci.bdf 511597056 SHA256E-s511597056--bdc0035c5f7896056d503c7b84298abfb0406857
sourcedata/CC/CC1_NB1_BDFdata_Testdata-Deci.bdf 190910976 SHA256E-s190910976--e4ac8e2df6f539af3797f123e2d5bbb715ef74f5
sourcedata/CC/CC1_NB2_BDFdata_Testdata-Deci.bdf 185719296 SHA256E-s185719296--6dd5856798d570450c88a32b1127566a3efe6e55
sourcedata/CC/CC1_NB3_BDFdata_Testdata-Deci.bdf 187316736 SHA256E-s187316736--620be0b56bce7845721fbeb709e564d326eef5c7
sourcedata/CC/CC1_SART_BDFdata_Testdata-Deci.bdf 149377536 SHA256E-s149377536--93b0b0d5ab7d41f362e62031793dbe78b0e8176d
sourcedata/CH/CH1_LG_BDFdata_Testdata-Deci.bdf 77005056 SHA256E-s77005056--b60073c291a948f5ffcc084efb71c7a62050633ed
sourcedata/CH/CH1_NB1_BDFdata_Testdata-Deci.bdf 28221696 SHA256E-s28221696--17eb0bbba47395db528eb7eb3b48130db7913cf4d
sourcedata/CH/CH1_NB2_BDFdata_Testdata-Deci.bdf 185719296 SHA256E-s185719296--6dd5856798d570450c88a32b1127566a3efe6e55
('NB2', np.int64(9), 'pre') ('NB2', np.int64(12), 'pre') 312 312 312
('NB2', np.int64(6), 'pre') ('NB2', np.int64(7), 'pre') 350 350 350
('NB3', np.int64(5), 'pre') ('NB2', np.int64(5), 'pre') 54 191 217
('NB3', np.int64(5), 'post') ('NB3', np.int64(5), 'pre') 46 254 191
('NB3', np.int64(3), 'pre') ('NB2', np.int64(3), 'pre') 47 194 229
('NB3', np.int64(3), 'post') ('NB3', np.int64(5), 'pre') 45 201 191
load 0.025576114654541016
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/v1.py <<'E'
import json,urllib.request,re
for tag in ['1.0.0','1.1.1','1.1.2']:
  q='{ snapshot(datasetId: "ds004350", tag: "%s") { files(recursive: true) { filename size id directory urls } } }'%tag
  r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
  f=[x for x in json.load(urllib.request.urlopen(r))['data']['snapshot']['files'] if not x['directory']]
  print(tag,len(f),sum(x['size'] for x in f)/1e9)
  for x in f:
    if re.search(r'sub-0?0?7/|sub-07/|sub-0?12/',x['filename']) and re.search('NB|ack',x['filename']) and 'events' in x['filename'] or x['filename']=='participants.tsv': print(x['filename'],x['size'],x['id'][:20])
  if tag!='1.1.2':
    print([x['filename'] for x in f if 'sub-01/' in x['filename'] or 'sub-001/' in x['filename']][:14])
E
python3 $TMPDIR/w/v1.py; cat docs/archives.md | head -60; cat tools/entry.py | head -60; grep -n "4350" targets/openneuro.json | head
```

```
1.0.0 1205 40.297505252
participants.tsv 174 d368a79c8ac2b4087908
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-1_events.tsv 12182 e79c7c8d361e99fcda57
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-2_events.tsv 11414 d4b2bc73c4924e54877e
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-3_events.tsv 11351 19a84081ff79f2f4c28c
sub-7/ses-1/eeg/sub-7_ses-1_task-NB_run-1_events.tsv 11637 c31cfd5fd22eef41f0dc
sub-7/ses-1/eeg/sub-7_ses-1_task-NB_run-2_events.tsv 12961 8b880192561c6767ba13
sub-7/ses-1/eeg/sub-7_ses-1_task-NB_run-3_events.tsv 11873 7dee4015d7393a2a77ed
sub-12/ses-2/eeg/sub-12_ses-2_task-NB_run-1_events.tsv 10945 806c50b25a27f20fd297
sub-12/ses-2/eeg/sub-12_ses-2_task-NB_run-2_events.tsv 10374 227eac0a65bad4f9b5ca
sub-12/ses-2/eeg/sub-12_ses-2_task-NB_run-3_events.tsv 10535 6358d53f152e8b64b04f
sub-12/ses-1/eeg/sub-12_ses-1_task-NB_run-1_events.tsv 11188 a738244b28e578f5cf2d
sub-12/ses-1/eeg/sub-12_ses-1_task-NB_run-2_events.tsv 12336 ddc677132fb288c89a8d
sub-12/ses-1/eeg/sub-12_ses-1_task-NB_run-3_events.tsv 7231 44807df69734946005fe
[]
1.1.1 1205 40.297504997
participants.tsv 174 d368a79c8ac2b4087908
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-1_events.tsv 12182 e79c7c8d361e99fcda57
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-2_events.tsv 11414 d4b2bc73c4924e54877e
sub-7/ses-2/eeg/sub-7_ses-2_task-NB_run-3_events.tsv 11351 19a84081ff79f2f4c28c
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/brandmeyer-2020; cat > entries/brandmeyer-2020/battery.py <<'E'
"""Loading and measures for OPENNEURO:ds004350 (snapshot 2.0.0), the executive functioning battery of
Brandmeyer & Delorme (2020).

Where the choices come from ("M" and "O" numbers are those of claims/brandmeyer-2020.yaml):

- Correct responses are hits and true negatives (Table 1; M1). A response belongs to a letter when it
  comes before the next letter and within 1500 ms ("If no spacebar was pressed within 1500 ms of the
  stimulus presentation, a new stimulus was presented", Methods, N-back Task).
- Log reaction times are base 10 of milliseconds (O1), with no further cleaning (O2).
- The GLM has every factor and interaction, and subject nested in group (M1); sums of squares are
  type III on effect-coded factors, the default of Statistica, which the paper used.
- EEG cleaning is M2. The paper removed electrodes, epochs and ICA components by eye. The dataset holds
  the lists (code/sinfo_*_020717.m): bad channels, bad sample ranges and the scalp maps of the rejected
  components. They are used here, in place of the automatic stand-in the claims file expected (O8).
- A component is removed from its scalp map a and the data covariance C. The unmixing row of an ICA
  component with uncorrelated activations is a'pinv(C) / (a'pinv(C)a), so no new ICA is needed.
- Spectra (O6, standard choices): 1 s Hann windows, half overlapping, mean power over windows,
  10*log10, mean over 30-45 Hz. Removed electrodes are interpolated with spherical splines.
- Permutation test (O7): paired t, every sign flip (exact) within a group; for the group by session
  interaction, unpaired t on post minus pre with shuffled group labels. FDR is Benjamini-Hochberg.
"""
import io
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.io
import scipy.signal
import scipy.stats

DATASET, VERSION = "ds004350", "2.0.0"   # openneuro:ds004350/2.0.0
SEP = "_BDFdata_Testdata-Deci"
# 2-back recordings before training that are a copy of another participant's (see the notebook)
COPIES = {(7, "pre", "NB2"): 6, (12, "pre", "NB2"): 9}
FS = 256


# ---------------------------------------------------------------- reading
def list_files(tag=VERSION):
    """{path: file record} of a snapshot, from OpenNeuro's GraphQL API."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, tag))
    r = urllib.request.Request("https://openneuro.org/crn/graphql",
                               json.dumps({"query": q}).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=120) as f:
        files = json.load(f)["data"]["snapshot"]["files"]
    return {x["filename"]: x for x in files if not x["directory"]}


def fetch(rec, start=None, stop=None, tries=5):
    """Bytes of a file (or a byte range of it) at its pinned address, kept in memory."""
    for k in range(tries):
        try:
            h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
            with urllib.request.urlopen(urllib.request.Request(rec["urls"][0].replace(" ", "%20"), headers=h),
                                        timeout=120) as f:
                b = f.read()
            if start is None and len(b) != rec["size"]:
                raise OSError("short read")
            return b
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def path(sub, ses, task, suffix="eeg.set"):
    return f"sub-{sub:03d}/ses-{ses}/eeg/sub-{sub:03d}_ses-{ses}_task-{task}_{suffix}"


def groups(files):
    p = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"])), sep="\t")
    return {int(s[4:]): {"FB": "NF", "S": "sham"}[g] for s, g in zip(p.participant_id, p.group)}


def all_events(files):
    """{(sub, ses, task): events table} for the 240 recordings."""
    keys = [(s, e, t) for s in range(1, 25) for e in ("pre", "post") for t in ("NB1", "NB2", "NB3", "SART", "LG")]
    def one(k):
        return pd.read_csv(io.BytesIO(fetch(files[path(*k, "events.tsv")])), sep="\t")
    with ThreadPoolExecutor(16) as p:
        return dict(zip(keys, p.map(one, keys)))


def bdf_header(files, name):
    """Recording date, time, records and rate in the header of a source BDF file."""
    b = fetch(files[name], 0, 256)
    return dict(file=name.split("/")[-1], date=b[168:176].decode("latin1"), time=b[176:184].decode("latin1"),
                records=int(b[236:244]), channels=int(b[252:256]), checksum=files[name]["id"][-70:-50])


# ---------------------------------------------------------------- trials
def nback_trials(ev, nback, limit=1500.0):
    """One row per letter: target, answered, rt (ms), from the event codes and times alone."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.isin(v, list("ABCD")))
    letters = v[stim]
    target = np.zeros(len(stim), bool)
    target[nback:] = letters[nback:] == letters[:-nback]
    end = np.append(t[stim[1:]], np.inf)
    rts = t[v == "rt"]
    j = np.searchsorted(rts, t[stim])
    first = np.append(rts, np.inf)[j]
    rt = np.where(first < end, first - t[stim], np.nan)
    if limit:
        rt = np.where(rt <= limit, rt, np.nan)
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], target=target, rt=rt, answered=np.isfinite(rt),
                          stored=ev["response_type"].to_numpy()[stim], stored_target=ev["stimulus"].to_numpy()[stim] == "target"))
    d["hit"] = d.target & d.answered
    d["true_negative"] = ~d.target & ~d.answered
    d["correct"] = d.hit | d.true_negative
    return d


def sart_trials(ev):
    """One row per digit: is it a 3 (no-go), answered, rt (ms), correct."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.isin(v, ["target", "nontarget"]))
    nxt = np.append(v[1:], "")[stim]
    rt = np.where(nxt == "rt", np.append(t[1:], np.nan)[stim] - t[stim], np.nan)
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], nogo=v[stim] == "target", rt=rt))
    d["answered"] = np.isfinite(rt)
    d["correct"] = d.nogo != d.answered
    return d


def lg_trials(ev):
    """One row per compound letter: attended level (from the response code), congruency, rt (ms), correct."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.char.startswith(v.astype("U"), "large"))
    nxt = np.append(v[1:], "")[stim]
    ok = np.char.startswith(nxt.astype("U"), "response")
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], large=[x[5] for x in v[stim]], small=[x[-1] for x in v[stim]]))
    d["level"] = pd.Series([("global" if "Large" in n else "local") if o else None for n, o in zip(nxt, ok)], dtype=object)
    d["level"] = d.level.ffill().bfill()
    d["congruent"] = d.large == d.small
    d["answered"] = ok
    d["rt"] = np.where(ok, np.append(t[1:], np.nan)[stim] - t[stim], np.nan)
    want = np.where(d.level == "global", d.large, d.small)
    d["correct"] = ok & (np.array([n[-1:] for n in nxt]) == want)
    return d


# ---------------------------------------------------------------- GLM
class GLM:
    """Least squares with effect-coded factors, all their interactions, and subject nested in group."""

    def __init__(self, d, y, factors, subject="sub", group="group"):
        self.levels = {f: sorted(d[f].unique()) for f in factors}
        self.factors, self.group = factors, group
        n = len(d)
        cols, self.slices = [np.ones((n, 1))], {"1": slice(0, 1)}
        k = 1
        for m in sorted(range(1, 2 ** len(factors)), key=lambda m: (bin(m).count("1"), m)):
            fs = [f for i, f in enumerate(factors) if m >> i & 1]
            X = np.ones((n, 1))
            for f in fs:
                C = self._code(d[f].to_numpy(), self.levels[f])
                X = (X[:, :, None] * C[:, None, :]).reshape(n, -1)
            cols.append(X)
            self.slices[":".join(fs)] = slice(k, k + X.shape[1])
            k += X.shape[1]
        S = []
        for g in self.levels[group]:
            subs = sorted(d.loc[d[group] == g, subject].unique())
            inn = (d[group] == g).to_numpy()
            C = np.zeros((n, len(subs) - 1))
            C[inn] = self._code(d[subject].to_numpy()[inn], subs)
            S.append(C)
        cols.append(np.hstack(S))
        self.slices["subject"] = slice(k, k + cols[-1].shape[1])
        self.X, self.y = np.hstack(cols), d[y].to_numpy(float)
        self.XtXi = np.linalg.inv(self.X.T @ self.X)
        self.b = self.XtXi @ self.X.T @ self.y
        r = self.y - self.X @ self.b
        self.dfe = n - self.X.shape[1]
        self.sse = float(r @ r)
        self.mse = self.sse / self.dfe

    @staticmethod
    def _code(v, levels):
        C = np.zeros((len(v), len(levels) - 1))
        for i, l in enumerate(levels[:-1]):
            C[v == l, i] = 1
        C[v == levels[-1]] = -1
        return C

    def ss(self, term):
        s = self.slices[term]
        b = self.b[s]
        return float(b @ np.linalg.solve(self.XtXi[s, s], b)), len(b)

    def table(self):
        rows = []
        for t in self.slices:
            if t == "1":
                continue
            ss, df = self.ss(t)
            F = ss / df / self.mse
            rows.append(dict(effect=t, df=df, dfe=self.dfe, F=F, p=scipy.stats.f.sf(F, df, self.dfe),
                             partial_eta2=ss / (ss + self.sse)))
        return pd.DataFrame(rows).set_index("effect")

    def group_over_subjects(self):
        """F for group with subjects nested in group as the error term."""
        a, da = self.ss(self.group)
        b, db = self.ss("subject")
        F = a / da / (b / db)
        return F, da, db, scipy.stats.f.sf(F, da, db)

    def contrast(self, a, b):
        """Difference of two marginal means, each given as {factor: level}, by the GLM's error term."""
        def row(c):
            v = np.zeros(self.X.shape[1])
            v[0] = 1
            for t, s in self.slices.items():
                fs = t.split(":")
                if t in ("1", "subject") or any(f not in c for f in fs):
                    continue
                x = np.ones(1)
                for f in fs:
                    x = np.outer(x, self._code(np.array([c[f]]), self.levels[f])[0]).ravel()
                v[s] = x
            return v
        L = row(a) - row(b)
        est = float(L @ self.b)
        t = est / np.sqrt(self.mse * (L @ self.XtXi @ L))
        return est, t, 2 * scipy.stats.t.sf(abs(t), self.dfe)
E
cat > $TMPDIR/w/b1.py <<'E'
import sys,os;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle,numpy as np,pandas as pd
from battery import *
pd.set_option('display.width',200)
W=os.environ['TMPDIR']+'/w/'
if not os.path.exists(W+'e2.pkl'):
  f=list_files();pickle.dump((f,groups(f),all_events(f)),open(W+'e2.pkl','wb'))
f,G,E=pickle.load(open(W+'e2.pkl','rb'))
# label agreement
for t in 'NB1 NB2 NB3'.split():
  a=pd.concat([nback_trials(E[k],int(t[2])) for k in E if k[2]==t]); print(t,'target label agree',(a.target==a.stored_target).mean(),len(a), pd.crosstab([a.target,a.answered],a.stored.fillna('-')).to_string())
def rows(limit=1500,drop=True,logfirst=True):
  C,R,T=[],[],[]
  for (s,e,t),ev in E.items():
    if t[:2]!='NB' or (drop and (s,e,t) in COPIES): continue
    d=nback_trials(ev,int(t[2]),limit);b=dict(sub=s,group=G[s],ses=e,cond=t[2])
    C+= [dict(b,resp='hit',n=d.hit.sum(),p=d.hit.sum()/d.target.sum()),dict(b,resp='tn',n=d.true_negative.sum(),p=d.true_negative.sum()/(~d.target).sum())]
    x=d.rt[d.hit]; R.append(dict(b,lrt=np.log10(x).mean() if logfirst else np.log10(x.mean()),nh=len(x))); T.append(pd.DataFrame(dict(b,lrt=np.log10(x))))
  return pd.DataFrame(C),pd.DataFrame(R),pd.concat(T)
def fig7(d,lab):
  m=GLM(d,'lrt',['group','ses','cond']);t=m.table()
  ms=d.groupby(['group','ses']).lrt.mean(); print('---',lab,len(d),'dfe',m.dfe);print('  means',{k:round(v,4) for k,v in ms.items()},'g:s F %.2f p %.4f'%tuple(t.loc['group:ses',['F','p']]))
  for a,b in [(('NF','pre'),('sham','pre')),(('NF','post'),('sham','post')),(('NF','post'),('NF','pre')),(('sham','post'),('sham','pre'))]:
    c=m.contrast(dict(group=a[0],ses=a[1]),dict(group=b[0],ses=b[1])); print('   ',a,'-',b,'%.4f p %.4f'%(c[0],c[2]),end='')
  print();return m
for drop in (True,False):
  C,R,T=rows(drop=drop); print('=====drop',drop)
  m=GLM(C,'n',['group','cond','ses','resp']);print(m.table().round(4));print('group/subj',m.group_over_subjects());print(C.groupby(['cond','ses','resp']).n.mean().unstack().round(1)); print(C.groupby(['group','ses']).n.mean())
  print(GLM(C,'p',['group','cond','ses','resp']).table()[['F','p']].round(4))
  for lim in (1500,None):
    for lf in (True,False):
      C,R,T=rows(lim,drop,lf); fig7(R,f'subj means lim={lim} logfirst={lf}')
    fig7(T,f'trials lim={lim}')
  C,R,T=rows(drop=drop)
  for x,l in((R,'2back means'),(T,'2back trials')):
    d=x[x.cond=='2'];
    m=GLM(d,'lrt',['group','ses']);print(l,d.groupby(['group','ses']).lrt.mean().round(4).to_dict(),m.table().loc['group:ses',['F','p']].round(4).to_dict(),m.contrast(dict(group='NF',ses='post'),dict(group='sham',ses='post')))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/b1.py
```

```
NB1 target label agree 1.0 13348 stored              -  false_alarm   hit  late_hit  miss
target answered                                         
False  False     9812            3     0         0    88
       True         1           79     0         3     0
True   False        0            0     1         3   124
       True         0            0  3234         0     0
NB2 target label agree 0.9999250262408157 13338 stored              -  false_alarm   hit  late_hit  miss
target answered                                         
False  False     8891            3     0         0   652
       True         0          498     0        15     0
True   False        4            0     9        15   948
       True         0            1  2302         0     0
NB3 target label agree 1.0 13319 stored              -  false_alarm   hit  late_hit  miss
target answered                                         
False  False     8026            4     0         0  1169
       True         0          709     0        23     0
True   False        4            0    16        23  1693
       True         0            0  1652         0     0
=====drop True
                     df  dfe           F       p  partial_eta2
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/b2.py <<'E'
import sys,os;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle,numpy as np,pandas as pd
from battery import *
W=os.environ['TMPDIR']+'/w/'
f,G,E=pickle.load(open(W+'e2.pkl','rb'))
paper=dict(zip(['group','cond','ses','resp','group:cond','group:ses','cond:ses','group:resp','cond:resp','ses:resp','group:cond:ses','group:cond:resp','group:ses:resp','cond:ses:resp','group:cond:ses:resp'],[.36,127.36,8.60,900.74,.84,.14,None,2.0,17.82,None,.05,2.43,.39,None,1.34]))
def var(kind,drop):
  C=[]
  for (s,e,t),ev in E.items():
    if t[:2]!='NB' or (drop and (s,e,t) in COPIES): continue
    d=nback_trials(ev,int(t[2]));b=dict(sub=s,group=G[s],ses=e,cond=t[2]);st=d.stored.fillna('-')
    hit=(st=='hit')&d.target
    if kind=='stored':   a=[hit.sum(),((st=='-')&~d.target).sum()]
    if kind=='storedall':a=[(ev.response_type=='hit').sum(),(ev.response_type.isna()).sum()]
    if kind=='pct_all': a=[d.hit.mean(),d.true_negative.mean()]
    if kind=='pct_stored': a=[hit.sum()/d.target.sum(),((st=='-')&~d.target).sum()/(~d.target).sum()]
    C+=[dict(b,resp='hit',n=a[0]),dict(b,resp='tn',n=a[1])]
  return GLM(pd.DataFrame(C),'n',['group','cond','ses','resp']).table()
o=pd.DataFrame({'paper':paper})
for k in ['stored','storedall','pct_all','pct_stored']:
  for dr in (0,1): o[k+str(dr)]=var(k,dr).F
print(o.round(2).to_string())
# 2-back tests
def sm(lf,lim=1500,cond=None):
  R=[]
  for (s,e,t),ev in E.items():
    if t[:2]!='NB' or (s,e,t) in COPIES or (cond and t[2]!=cond): continue
    x=nback_trials(ev,int(t[2]),lim);x=x.rt[x.hit];R.append(dict(sub=s,group=G[s],ses=e,cond=t[2],lrt=np.log10(x).mean() if lf else np.log10(x.mean())))
  return pd.DataFrame(R)
import scipy.stats as st
for cond in ('2',None):
 for lf in (1,0):
  for lim in (1500,None):
   R=sm(lf,lim,cond);q=R.groupby(['group','sub','ses']).lrt.mean().unstack();a,b=q.loc['NF'],q.loc['sham'];dn,ds=(a.post-a.pre).dropna(),(b.post-b.pre).dropna()
   print(cond,lf,lim,'post t',st.ttest_ind(a.post,b.post)[:],'pre',st.ttest_ind(a.pre.dropna(),b.pre)[:],'NF',st.ttest_1samp(dn,0)[:],'sham',st.ttest_1samp(ds,0)[:],'int',st.ttest_ind(dn,ds)[:])
   if cond: print('  glm',GLM(R,'lrt',['group','ses']).table().loc['group:ses'].round(4).to_dict())
S,L=[],[]
for (s,e,t),ev in E.items():
  b=dict(sub=s,group=G[s],ses=e)
  if t=='SART':
    d=sart_trials(ev);go=d[~d.nogo];S.append(dict(b,go=(go.correct).sum(),nogo=d[d.nogo].correct.sum(),pgo=go.correct.mean(),pno=d[d.nogo].correct.mean(),lrt=np.log10(go.rt).mean(),lrt2=np.log10(go.rt.mean()),n=len(d)))
  if t=='LG':
    d=lg_trials(ev)
    for (lv,c),x in d.groupby(['level','congruent']):
      r=x.rt[x.correct];L.append(dict(b,level=lv,cong=str(c),n=x.correct.sum(),p=x.correct.mean(),N=len(x),lrt=np.log10(r).mean(),lrt2=np.log10(r.mean())))
S,L=pd.DataFrame(S),pd.DataFrame(L)
lg=S.melt(['sub','group','ses'],['go','nogo'],'resp','n');lp=S.melt(['sub','group','ses'],['pgo','pno'],'resp','p')
e=['ses','group:ses']
print('SART n\n',GLM(lg,'n',['group','ses','resp']).table().round(4),'\n pct',GLM(lp,'p',['group','ses','resp']).table().round(4).loc[e+['ses:resp','group:ses:resp']])
for y in('lrt','lrt2'): print('SART',y,GLM(S,y,['group','ses']).table().round(4).loc[e],S.groupby(['group','ses'])[y].mean().round(4).to_dict())
print(len(L))
for y in ('n','p','lrt','lrt2'):
  print('LG',y,GLM(L,y,['group','ses','level','cong']).table().round(4)[['F','p','partial_eta2']],L.groupby(['group','ses'])[y].mean().round(4).to_dict())
print(L.groupby(['sub','ses']).N.sum().unstack().T.to_string())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/b2.py
```

```
Exit code 1
                      paper  stored0  stored1  storedall0  storedall1  pct_all0  pct_all1  pct_stored0  pct_stored1
group                  0.36     1.10     1.09        2.17        2.01      0.02      0.09         6.12         6.22
cond                 127.36   207.50   213.73      213.84      217.61    126.62    129.16       339.57       339.10
ses                    8.60     8.82     8.97        5.10        5.33      8.38      7.54        15.41        14.75
resp                 900.74  9335.62  9507.28     1803.87     1823.48  15028.86  15178.02       285.53       284.61
group:cond             0.84     2.59     2.55        2.18        1.99      1.07      1.32         1.94         1.99
group:ses              0.14     1.37     1.40        0.40        0.46      0.37      0.21         0.07         0.05
cond:ses                NaN     3.20     3.29        2.60        2.65      1.60      1.57         2.79         2.73
group:resp             2.00     0.87     0.47        1.64        1.14      4.47      3.37         7.00         6.26
cond:resp             17.82     1.20     1.56       17.37       18.07     19.82     20.74        71.40        71.38
ses:resp                NaN     5.28     4.26        1.77        1.24      3.52      2.55         2.08         2.40
group:cond:ses         0.05     0.17     0.18        0.06        0.05      0.05      0.05         0.02         0.03
group:cond:resp        2.43     1.37     1.58        0.95        0.90      1.74      1.55         1.43         1.19
group:ses:resp         0.39     2.77     2.03        1.71        1.20      1.86      1.17         0.21         0.11
cond:ses:resp           NaN     0.60     0.49        0.14        0.03      0.21      0.03         0.34         0.39
group:cond:ses:resp    1.34     0.67     0.47        0.54        0.36      0.64      0.35         0.18         0.13
2 1 1500 post t (np.float64(-0.504039709145407), np.float64(0.6192440023775506)) pre (np.float64(0.9047148165469011), np.float64(0.3
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('b2.py').read()
a,b=s.split("# 2-back tests\n");c=b.split("S,L=[],[]\n")[1]
c=c.replace("lg=S.melt(['sub','group','ses'],['go','nogo'],'resp','n')","lg=S.melt(['sub','group','ses'],['go','nogo'],'resp','y')").replace("lp=S.melt(['sub','group','ses'],['pgo','pno'],'resp','p')","lp=S.melt(['sub','group','ses'],['pgo','pno'],'resp','y')").replace("GLM(lg,'n'","GLM(lg,'y'").replace("GLM(lp,'p'","GLM(lp,'y'")
h=s.split("paper=dict")[0]
extra='''
print(lg.groupby(['resp','group','ses']).y.mean().unstack())
for name,keep in {'without NF 24':lambda d:d[d['sub']!=24],'without 12,24':lambda d:d[~d['sub'].isin([12,24])]}.items():
  print(name,GLM(keep(lg),'y',['group','ses','resp']).table().round(4).loc[e+['ses:resp','group:ses:resp'],['F','p']].T.to_dict(), GLM(keep(S),'lrt',['group','ses']).table().round(4).loc[e,'p'].to_dict())
# attended level alone
for y,src in (('n','n'),('lrt','lrt')):
  q=L.groupby(['sub','group','ses','level'])[src].agg('sum' if y=='n' else 'mean').reset_index(); print('LG level only',y,GLM(q,src,['group','ses','level']).table().round(4)[['F','p']].T.to_dict())
for lo,hi in ((150,1500),):
  Q=[]
  for (s,e_,t),ev in E.items():
    if t=='LG':
      d=lg_trials(ev);d=d[d.correct&d.rt.between(lo,hi)]
      for (lv,c),x in d.groupby(['level','congruent']): Q.append(dict(sub=s,group=G[s],ses=e_,level=lv,cong=str(c),lrt=np.log10(x.rt).mean()))
  print('LG rt 150-1500',GLM(pd.DataFrame(Q),'lrt',['group','ses','level','cong']).table().round(4).loc[e,['F','p']].T.to_dict())
ok=pd.concat([lg_trials(ev).assign(st=ev[ev.value.str.startswith('large')].response_type.values,rt0=ev[ev.value.str.startswith('large')].response_time.values) for k,ev in E.items() if k[2]=='LG'])
print(pd.crosstab([ok.answered,ok.correct],ok.st.fillna('-')), np.nanmax(abs(ok.rt/1000-ok.rt0)))
ok=pd.concat([sart_trials(ev).assign(st=ev[ev.value!='rt'].response_type.values) for k,ev in E.items() if k[2]=='SART']);print(pd.crosstab(ok.correct,ok.st.fillna('-')))
'''
open('b3.py','w').write(h+"S,L=[],[]\n"+c+extra)
E
v/bin/python b3.py; date -u
```

```
SART n
                 df  dfe          F       p  partial_eta2
effect                                                  
group            1   66     0.3759  0.5419        0.0057
ses              1   66     0.1227  0.7272        0.0019
resp             1   66  1131.1282  0.0000        0.9449
group:ses        1   66     0.0442  0.8342        0.0007
group:resp       1   66     0.0005  0.9814        0.0000
ses:resp         1   66     0.0287  0.8661        0.0004
group:ses:resp   1   66     0.0371  0.8478        0.0006
subject         22   66     0.6809  0.8419        0.1850 
 pct                 df  dfe       F       p  partial_eta2
effect                                               
ses              1   66  0.0277  0.8683        0.0004
group:ses        1   66  0.0450  0.8327        0.0007
ses:resp         1   66  0.0604  0.8067        0.0009
group:ses:resp   1   66  0.2301  0.6331        0.0035
SART lrt            df  dfe       F       p  partial_eta2
effect                                          
ses         1   22  1.0681  0.3126        0.0463
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mm.py <<'E'
import pickle,re,numpy as np
S=pickle.load(open('sinfo.pkl','rb'));CH=['Fp1','AF7','AF3','F1','F3','F5','F7','FT7','FC5','FC3','FC1','C1','C3','C5','T7','TP7','CP5','CP3','CP1','P1','P3','P5','P7','P9','PO7','PO3','O1','Iz','Oz','POz','Pz','CPz','Fpz','Fp2','AF8','AF4','AFz','Fz','F2','F4','F6','F8','FT8','FC6','FC4','FC2','FCz','Cz','C2','C4','C6','T8','TP8','CP6','CP4','CP2','P2','P4','P6','P8','P10','PO8','PO4','O2']
for t in S:
  for i,d in enumerate(S[t]):
    bad=re.findall(r"'(.*?)'",d.get('bad_channels',''));u=set(bad);unk=[b for b in bad if b not in CH]
    rows=[len(q.split()) for q in re.sub(r'[\[\]{}]','',d.get('bad_comps','')).split(';') if q.strip()]
    n=64-len(u-set(unk))
    if unk or len(bad)!=len(u) or not rows or set(rows)!={n}: print(t,i//(6 if t=='NB' else 2)+1,d['session'],d.get('nbackcond',''),sorted(bad),'unk',unk,'good',n,'map',rows, repr(d.get('bad_comps','MISSING'))[:60])
    for a,b in re.findall(r'(-?\d+)[ ,]+(-?\d+)',d.get('bad_data','')):
      if int(b)<=int(a): print('   bad range',t,i,a,b)
E
v/bin/python -I mm.py
```

```
NB 4 'pre' '1' ['AF3', 'AF7', 'AF8', 'Fp2', 'P1', 'P2', 'P9', 'P9', 'PO3', 'PO4', 'POz'] unk [] good 54 map [54, 54] '[3.4007 0.8319 1.1886 1.2074 1.2018 0.0254 0.3194 0.3463 0.
NB 4 'pre' '2' ['AF3', 'AF7', 'AF8', 'Fp2', 'P1', 'P2', 'P9', 'P9', 'PO3', 'PO4', 'POz'] unk [] good 54 map [54, 54] '[3.4007 0.8319 1.1886 1.2074 1.2018 0.0254 0.3194 0.3463 0.
NB 4 'pre' '3' ['AF3', 'AF7', 'AF8', 'Fp2', 'P1', 'P2', 'P9', 'P9', 'PO3', 'PO4', 'POz'] unk [] good 54 map [54, 54] '[3.4007 0.8319 1.1886 1.2074 1.2018 0.0254 0.3194 0.3463 0.
   bad range NB 23 113120 113120
NB 6 'pre' '1' [] unk [] good 64 map [58, 58, 58, 58, 58] '[2.6008 2.3096 1.2702 0.4135 0.4641 0.5491 0.7256 -0.1809 -
NB 7 'post' '1' ['P1', 'P2', 'P3', 'PO3', 'PO4', 'PO4', 'POz', 'Pz'] unk [] good 57 map [57] '[-2.7358 -2.1022 -1.3059 -0.4181 -0.4535 -0.4178 -0.3553 0.
NB 7 'post' '2' ['P1', 'P2', 'P3', 'PO3', 'PO4', 'PO4', 'POz', 'Pz'] unk [] good 57 map [57] '[-2.7358 -2.1022 -1.3059 -0.4181 -0.4535 -0.4178 -0.3553 0.
NB 7 'post' '3' ['P1', 'P2', 'P3', 'PO3', 'PO4', 'PO4', 'POz', 'Pz'] unk [] good 57 map [57] '[-2.7358 -2.1022 -1.3059 -0.4181 -0.4535 -0.4178 -0.3553 0.
   bad range NB 78 104237 104237
NB 18 'pre' '1' ['AF7', 'P1', 'P1', 'P2', 'P2', 'P8', 'PO3', 'PO3', 'POz', 'T7', 'T8'] unk [] good 56 map [57, 57, 57, 57, 57] '[3.0812 1.6146 0.5170 0.6805 0.7651 0.6793 -0.1634 0.0572 0
NB 18 'pre' '2' ['AF7', 'P1', 'P1', 'P2', 'P2', 'P8', 'PO3', 'PO3', 'POz', 'T7', 'T8'] unk [] good 56 map [57, 57, 57, 57, 57] '[3.0812 1.6146 0.5170 0.6805 0.7651 0.6793 -0.1634 0.0572 0
NB 18 'pre' '3' ['AF7', 'P1', 'P1', 'P2', 'P2', 'P8', 'PO3', 'PO3', 'POz', 'T7', 'T8'] unk [] good 56 map [57, 57, 57, 57, 57] '[3.0812 1.6146 0.5170 0.6805 0.7651 0.6793 -0.1634 0.0572 0
NB 19 'pre' '1' ['Iz', 'P1', 'P2', 'PO3', 'POz'] unk [] good 59 map [58] '[-2.7897 -2.0974 -1.2800 -0.4604 -0.5095 -0.5218 -0.7090 0.
NB 19 'pre' '2' ['Iz', 'P1', 'P2', 'PO3', 'POz'] unk [] good 59 map [58] '[-2.7897 -2.0974 -1.2800 -0.4604 -0.5095 -0.521
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/brandmeyer-2020/battery.py <<'E'


# ---------------------------------------------------------------- the authors' cleaning lists
def cleaning_lists(files):
    """{(sub, ses, task): bad channels, bad sample ranges, maps of rejected components}, from code/sinfo_*."""
    out = {}
    for kind in ("NB", "SART", "LG"):
        txt = fetch(files[f"code/sinfo_{kind}_020717.m"]).decode("utf8", "replace")
        per = 6 if kind == "NB" else 2
        for i, e in enumerate(re.split(r"sInfo\(end\+1\)", txt)[1:]):
            d = {m[1]: m[2] for m in re.finditer(r"sInfo\(end\)\.(\w+)\s*=\s*(.*?);\s*(?=\n|\r|$|%)", e, re.S)}
            maps = [np.array(r.split(), float) for r in re.sub(r"[\[\]{}]", "", d.get("bad_comps", "")).split(";") if r.strip()]
            rng = [(int(a), int(b)) for a, b in re.findall(r"(\d+)[ ,]+(\d+)", d.get("bad_data", "")) if int(b) > int(a)]
            task = "NB" + d["nbackcond"].strip("' ") if kind == "NB" else kind
            out[i // per + 1, d["session"].strip("' "), task] = dict(
                name=d["name"].strip("' "), group=d["group"].strip("' "),
                bad={b.strip() for b in re.findall(r"'(.*?)'", d.get("bad_channels", ""))}, ranges=rng, maps=maps)
    return out


# ---------------------------------------------------------------- EEG
BANDS = {"gamma": (30, 45), "theta": (3.5, 6.5), "alpha": (9, 10), "beta": (12, 18)}
_SOS = scipy.signal.ellip(6, 0.1, 40, 1.0, "highpass", fs=FS, output="sos")   # M2: 1 Hz, elliptic, order 6


def read_set(rec):
    """Data (channels x samples, microvolts), channel names and unit-sphere positions of a .set file."""
    m = scipy.io.loadmat(io.BytesIO(fetch(rec)), squeeze_me=True, struct_as_record=False,
                         variable_names=["data", "chanlocs", "srate"])
    xyz = np.array([[c.X, c.Y, c.Z] for c in m["chanlocs"]], float)
    return m["data"], [c.labels for c in m["chanlocs"]], xyz / np.linalg.norm(xyz, axis=1)[:, None], float(m["srate"])


def spline_matrix(src, dst, m=4, n=50, lam=1e-5):
    """Spherical spline interpolation (Perrin et al. 1989): values at dst = matrix @ values at src."""
    k = np.arange(1, n + 1)
    coef = np.r_[0, (2 * k + 1) / (k * (k + 1.0)) ** m] / (4 * np.pi)
    g = lambda a, b: np.polynomial.legendre.legval(np.clip(a @ b.T, -1, 1), coef)
    N = len(src)
    A = np.block([[g(src, src) + lam * np.eye(N), np.ones((N, 1))], [np.ones((1, N)), np.zeros((1, 1))]])
    return (np.hstack([g(dst, src), np.ones((len(dst), 1))]) @ np.linalg.inv(A))[:, :N]


def remove_components(X, maps, keep):
    """Subtract components known by their scalp maps (rows of maps), unmixed with the covariance of X[:, keep]."""
    A = np.array(maps).T
    Ci = np.linalg.pinv(np.cov(X[:, keep]), rcond=1e-10, hermitian=True)
    return X - A @ (np.linalg.solve(A.T @ Ci @ A, A.T @ Ci) @ X)


def blink_map(X, names, keep):
    """Stand-in when the authors' maps are missing or do not fit the channels: the map of the frontal blink."""
    f = X[[names.index(c) for c in ("Fp1", "Fpz", "Fp2", "AF7", "AF8", "AF3", "AF4") if c in names]].mean(0)
    f = f - f[keep].mean()
    on = keep & (np.abs(f) > 3 * 1.4826 * np.median(np.abs(f[keep])))
    return [X[:, on] @ f[on] / (f[on] @ f[on])]


def spectra(X, starts):
    """Mean power spectrum (1 Hz bins) over 1 s Hann windows at the given first samples."""
    w = scipy.signal.windows.hann(FS, sym=False)
    P = np.zeros((X.shape[0], FS // 2 + 1))
    for c in np.array_split(np.asarray(starts), max(1, len(starts) // 200)):
        seg = X[:, c[:, None] + np.arange(FS)]
        seg = seg - seg.mean(-1, keepdims=True)
        P += (np.abs(np.fft.rfft(seg * w, axis=-1)) ** 2).sum(1)
    return 2 * P / (FS * (w ** 2).sum()) / len(starts)


def band_db(P):
    f = np.arange(P.shape[1])
    return {b: 10 * np.log10(P[:, (f >= lo) & (f <= hi)]).mean(1) for b, (lo, hi) in BANDS.items()}


def eeg_measures(job):
    """Band power per electrode of one recording, under each time range, with and without component removal."""
    rec, key, trials, clean = job
    X, names, xyz, fs = read_set(rec)
    assert fs == FS and X.shape[0] == 64
    out = dict(key=key, seconds=X.shape[1] / FS, raw_mean=float(np.abs(X.mean(1)).median() if hasattr(X, "median") else np.median(np.abs(X.mean(1)))),
               raw_ref=float(np.median(np.abs(X.mean(0)))))
    good = np.array([n not in clean["bad"] for n in names])
    gn = [n for n in names if n not in clean["bad"]]
    X = X[good].astype(float)
    X -= X.mean(1, keepdims=True)
    X -= X.mean(0)
    X = scipy.signal.sosfiltfilt(_SOS, X, axis=1)
    X -= X.mean(0)
    keep = np.ones(X.shape[1], bool)
    for a, b in clean["ranges"]:
        keep[max(a - 1, 0):b] = False
    task = key[2]
    s = trials["sample"].to_numpy(int) - 1
    step = np.diff(s, append=s[-1] + FS)
    # windows: (a) the whole task; (b) each trial from onset (2-back 0-1.5 s, as O5; other tasks 0-1 s); (c) correct trials
    csum = np.r_[0, np.cumsum(~keep)]
    clear = lambda st: st[(st >= 0) & (st + FS <= X.shape[1]) & (csum[np.clip(st + FS, 0, len(keep))] == csum[np.clip(st, 0, len(keep))])]
    off = (0, FS // 2) if task.startswith("NB") else (0,)
    win = {"a": clear(np.arange(s[0], min(s[-1] + 2 * FS, X.shape[1]) - FS, FS // 2)),
           "b": clear(np.concatenate([s + o for o in off])),
           "c": clear(np.concatenate([s[trials["correct"].to_numpy()] + o for o in off]))}
    fits = len(clean["maps"]) > 0 and all(len(m) == len(gn) for m in clean["maps"])
    Y = remove_components(X, clean["maps"] if fits else blink_map(X, gn, keep), keep)
    I = np.eye(64)[:, good]
    I[~good] = spline_matrix(xyz[good], xyz[~good])
    for lab, Z in (("ica", Y), ("noica", X)):
        Z = I @ Z
        for r, st in win.items():
            if lab == "noica" and r != "a":
                continue
            out[lab, r] = band_db(spectra(Z, st))
        if lab == "ica":
            # evoked response, for the check of the clock: -0.2 to 1 s, 1-30 Hz, by answered or not
            B = scipy.signal.sosfiltfilt(scipy.signal.butter(4, 30, fs=FS, output="sos"), Z, axis=1)
            t = np.arange(-51, 257)
            ok = (s + t[0] >= 0) & (s + t[-1] < X.shape[1])
            ok[ok] &= np.array([keep[i + t[0]:i + t[-1]].all() for i in s[ok]])
            for v in (True, False):
                u = s[ok & (trials["answered"].to_numpy() == v)]
                e = B[:, u[:, None] + t].mean(1) if len(u) else np.full((64, len(t)), np.nan)
                out["erp", v] = (e - e[:, :51].mean(1, keepdims=True)).astype(np.float32)
                out["nerp", v] = len(u)
    out.update(names=names, xyz=xyz, n_bad=int((~good).sum()), n_maps=len(clean["maps"]), maps_fit=fits,
               lost=float((~keep).mean()), windows={r: len(v) for r, v in win.items()},
               blink=float(np.std(Y[gn.index("AF3") if "AF3" in gn else 0][keep]) / np.std(X[gn.index("AF3") if "AF3" in gn else 0][keep])))
    return out


# ---------------------------------------------------------------- permutation tests
def paired_permutation(D, chunk=4096):
    """Paired t of each column of D (subjects x electrodes) and its two-sided p over every sign flip."""
    n = len(D)
    ss = (D ** 2).sum(0)
    tval = lambda m: m / np.sqrt((ss / n - m ** 2) / (n - 1))   # the sum of squares does not change with signs
    t0 = tval(D.mean(0))
    signs = 1 - 2 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    T = tval(signs @ D / n)
    return t0, (np.abs(T) >= np.abs(t0) - 1e-9).mean(0)


def unpaired_permutation(a, b, rng, n_perm=20000):
    """Two-sample t of each column and its two-sided p over shuffled group labels."""
    Z, na, nb = np.vstack([a, b]), len(a), len(b)
    tot, tot2 = Z.sum(0), (Z ** 2).sum(0)
    def tval(sa):
        ma, mb = sa / na, (tot - sa) / nb
        s2 = (tot2 - na * ma ** 2 - nb * mb ** 2) / (na + nb - 2)
        return (ma - mb) / np.sqrt(s2 * (1 / na + 1 / nb))
    t0 = tval(a.sum(0))
    pick = np.argsort(rng.random((n_perm, na + nb)), axis=1)[:, :na]
    L = np.zeros((n_perm, na + nb))
    np.put_along_axis(L, pick, 1, axis=1)
    return t0, (1 + (np.abs(tval(L @ Z)) >= np.abs(t0) - 1e-9).sum(0)) / (1 + n_perm)


def fdr(p):
    """Benjamini-Hochberg corrected p-values."""
    return scipy.stats.false_discovery_control(p)
E
sed -i 's/raw_mean=float(np.abs(X.mean(1)).median() if hasattr(X, "median") else np.median(np.abs(X.mean(1)))),/raw_mean=float(np.median(np.abs(X.mean(1)))),/' entries/brandmeyer-2020/battery.py
cat > $TMPDIR/w/e1.py <<'E'
import os;os.environ['OPENBLAS_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle,time,resource
from battery import *
W=os.environ['TMPDIR']+'/w/'
f,G,E=pickle.load(open(W+'e2.pkl','rb'));C=cleaning_lists(f);pickle.dump(C,open(W+'clean.pkl','wb'))
# synthetic: component removal equals true ICA subtraction; spline
r=np.random.default_rng(0);A=r.normal(size=(20,20));s=r.laplace(size=(20,200000));X=A@s;t=X-A[:,:2]@s[:2];y=remove_components(X,A[:,:2].T,np.ones(200000,bool));print('synthetic resid',np.abs(y-t).std()/t.std())
a=r.normal(size=(12,64));t0,p=paired_permutation(a);print('perm vs t',np.abs(p-scipy.stats.ttest_1samp(a,0).pvalue).max(),np.allclose(t0,scipy.stats.ttest_1samp(a,0).statistic));b=r.normal(size=(12,64));t0,p=unpaired_permutation(a,b,r);print(np.abs(p-scipy.stats.ttest_ind(a,b).pvalue).max(),np.allclose(t0,scipy.stats.ttest_ind(a,b).statistic))
for k in [(1,'pre','NB2'),(1,'post','LG')]:
  t=time.time();tr={'N':lambda e:nback_trials(e,2),'L':lg_trials}[k[2][0]](E[k])
  o=eeg_measures((f[path(*k)],k,tr,C[k]));print(k,round(time.time()-t,1),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,{x:o[x] for x in('raw_mean','raw_ref','n_bad','n_maps','maps_fit','lost','windows','blink')})
  for q in [('ica','a'),('ica','b'),('noica','a')]: print(q,{b:np.round(v[[36,37,16,13,0,28]],1) for b,v in o[q].items()})
  n=o['names'];xyz=o['xyz'];M=spline_matrix(xyz[[i for i in range(64) if i!=37]],xyz[[37]]);print('spline Fz top',[(np.array([x for x in n if x!='Fz'])[i],round(M[0,i],2)) for i in np.argsort(-abs(M[0]))[:4]],M.sum())
  e=o['erp',False];print('GFP peak ms',(np.argmax(e.std(0))-51)/256*1000,'Oz',np.round(e[28,51::20],1))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/e1.py
```

```
synthetic resid 0.0018995189289484748
perm vs t 0.031223091434605665 True
0.010603972289639385 True
(1, 'pre', 'NB2') 2.0 s 0.732072 {'raw_mean': 10724.248046875, 'raw_ref': 8181.5732421875, 'n_bad': 7, 'n_maps': 4, 'maps_fit': True, 'lost': 0.005161551896207585, 'windows': {'a': 861, 'b': 551, 'c': 471}, 'blink': 0.5014349435430322}
('ica', 'a') {'gamma': array([ -2.8,  -7.9, -14.2, -12.4,   2.5, -10.8]), 'theta': array([-1.1, -0.3, -3.2,  0.6,  1.2,  3.9]), 'alpha': array([ 1.1,  1.2, -1.5,  0.3,  3.4,  5.8]), 'beta': array([-2.8, -3.6, -6. , -5.1,  2.2, -0.5])}
('ica', 'b') {'gamma': array([ -2.7,  -7.9, -14.3, -12.5,   2.5, -10.8]), 'theta': array([-0.8, -0.1, -3.1,  0.7,  1.4,  4.1]), 'alpha': array([ 1.1,  1.3, -2.2,  0.2,  3.3,  5.2]), 'beta': array([-2.8, -3.6, -6.3, -5.1,  2.2, -0.6])}
('noica', 'a') {'gamma': array([ -2. ,  -8.1, -10.9, -11.9,   3.9, -10.3]), 'theta': array([ 8.3,  2.6,  5.5,  2.2, 14.7,  5.2]), 'alpha': array([2.8, 1.9, 1.9, 0.6, 5.1, 5.8]), 'beta': array([-2.5, -3.6, -2.4, -4.8,  3.4, -0.4])}
spline Fz top [(np.str_('F2'), np.float64(0.31)), (np.str_('F1'), np.float64(0.31)), (np.str_('FCz'), np.float64(0.23)), (np.str_('AFz'), np.float64(0.23))] 0.999999999999776
GFP peak ms 152.34375 Oz [ 0.9  0.9  7.   4.4 -0.9 -1.9  0.8  2.   1.2  0.6  0.8  2.   1.5]
(1, 'post', 'LG') 4.3 s 1.268192 {'raw_mean': 6204.455078125, 'raw_ref': 4031.2744140625, 'n_bad': 7, 'n_maps': 5, 'maps_fit': True, 'lost': 0.07782911725325173, 'windows': {'a': 2369, 'b': 765, 'c': 756}, 'blink': 0.5364114330002737}
('ica', 'a') {'gamma': array([ -6.9, -13. , -14.5, -13.1,   1.3, -11.5]), 'theta': array([-1.1, -0.5, -2.6, -2.6,  0.4,  3.4]), 'alpha': array([3.7, 4. , 3.2, 2.4, 4.6, 8.3]), 'beta': array([-3.6, -3.2, -3.6, -4.6,  0. ,  0.3])}
('ica', 'b') {'gamma': array([ -7. , -13.3, -14.7, -13.1,   1.1, -11.8]), 'theta': array([-0.6,  0.1, -1.8, -2.4,  0.7,  3.4]), 'alpha': array([2.2, 2.6, 2.5, 1.3, 3.7, 6.7]), 'beta': array([-4.3, -4.4, -5.2, -6.2,  0.2, -0.8])}
('n
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e2.py <<'E'
import os;os.environ['OPENBLAS_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle,time
from battery import *
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
  W=os.environ['TMPDIR']+'/w/';t=time.time()
  f,G,E=pickle.load(open(W+'e2.pkl','rb'));C=cleaning_lists(f)
  T={'NB2':lambda e:nback_trials(e,2),'SART':sart_trials,'LG':lg_trials}
  J=[(f[path(*k)],k,T[k[2]](E[k]),C[k]) for k in E if k[2] in T]
  with ProcessPoolExecutor(4) as p: R={o['key']:o for o in p.map(eeg_measures,J)}
  pickle.dump(R,open(W+'eeg.pkl','wb'));print(len(R),time.time()-t)
E
cat > $TMPDIR/w/e3.py <<'E'
import sys,os;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle,zlib
from battery import *
W=os.environ['TMPDIR']+'/w/';R=pickle.load(open(W+'eeg.pkl','rb'));_,G,E=pickle.load(open(W+'e2.pkl','rb'))
nm=next(iter(R.values()))['names'];named=['AFz','Fz','C5','C3','CP5','CP3','TP7'];ix=[nm.index(c) for c in named]
print('fit fail',[(k,o['n_maps']) for k,o in R.items() if not o['maps_fit']]);print('lost',np.percentile([o['lost'] for o in R.values()],[0,50,100]),'bad',np.percentile([o['n_bad'] for o in R.values()],[0,50,100]),'blink',np.percentile([o['blink'] for o in R.values()],[0,50,100]),'win',[min(o['windows'][r] for o in R.values()) for r in 'abc'])
def ch(task,rd,band,drop=True):
  d={'NF':[],'sham':[]}
  for s in range(1,25):
    if drop and (s,'pre',task) in COPIES: continue
    d[G[s]].append(R[s,'post',task][rd][band]-R[s,'pre',task][rd][band])
  return {g:np.array(v) for g,v in d.items()}
for task in ('NB2','SART','LG'):
  for band in (('gamma',) if task=='NB2' else ('gamma','theta','alpha','beta')):
    for rd in ((('ica','a'),('ica','b'),('ica','c'),('noica','a')) if task=='NB2' else (('ica','a'),('ica','b'),('noica','a'))):
      for drop in ((True,False) if task=='NB2' else (True,)):
        d=ch(task,rd,band,drop);o=[]
        for g in d:
          t,p=paired_permutation(d[g]);q=fdr(p);o.append(f'{g} n{len(d[g])} minp {p.min():.4f} minq {q.min():.3f} nsig {(q<.05).sum()} +{((q<.05)&(t>0)).sum()} unc {(p<.05).sum()}')
        t,p=unpaired_permutation(d['NF'],d['sham'],np.random.default_rng(1));o.append(f'int minp {p.min():.4f} minq {fdr(p).min():.3f}')
        print(task,band,rd,'drop' if drop else 'all','|',' | '.join(o))
        if task=='NB2':
          for g in d: t,p=paired_permutation(d[g]);print('    ',g,[(c,round(d[g].mean(0)[i],2),round(p[i],3)) for c,i in zip(named,ix)])
# lag of the evoked response
occ=[nm.index(c) for c in('O1','Oz','O2','PO7','PO8')]
for task in('NB2','SART','LG'):
  K=[k for k in R if k[2]==task];e=np.array([np.nansum([R[k]['erp',v][occ].mean(0)*R[k]['nerp',v] for v in(True,False) if R[k]['nerp',v]],0)/max(1,R[k]['nerp',True]+R[k]['nerp',False]) for k in K])
  L=[]
  for i,k in enumerate(K):
    g=np.delete(e,i,0).mean(0)[51:51+128];c=[np.corrcoef(g,e[i][51+l:51+128+l])[0,1] for l in range(-51,100)];j=int(np.argmax(c));L.append(((j-51)/256*1000,c[j]))
  L=np.array(L);print(task,'lag ms pct',np.percentile(L[:,0],[0,5,50,95,100]),'r',np.percentile(L[:,1],[0,5,50]),[(K[i][:2],L[i].round(2)) for i in np.flatnonzero(abs(L[:,0])>40)])
E
cd $TMPDIR/w; v/bin/python e2.py && v/bin/python e3.py
```

```
144 111.79384708404541
fit fail [((1, 'pre', 'LG'), 0), ((5, 'pre', 'LG'), 0), ((5, 'post', 'SART'), 6), ((6, 'post', 'LG'), 0), ((9, 'pre', 'SART'), 3), ((10, 'post', 'SART'), 4), ((13, 'pre', 'SART'), 5), ((17, 'pre', 'SART'), 4), ((18, 'pre', 'NB2'), 5), ((19, 'pre', 'NB2'), 1), ((19, 'pre', 'SART'), 1), ((19, 'post', 'SART'), 2), ((19, 'post', 'LG'), 0), ((20, 'post', 'SART'), 9), ((21, 'post', 'SART'), 1), ((21, 'post', 'LG'), 0), ((23, 'pre', 'LG'), 8), ((24, 'pre', 'NB2'), 0), ((24, 'pre', 'LG'), 0), ((24, 'post', 'LG'), 0)]
lost [0.         0.06440843 0.21901465] bad [ 0.  6. 18.] blink [0.14779746 0.49144498 0.93364754] win [255, 112, 110]
NB2 gamma ('ica', 'a') drop | NF n10 minp 0.0020 minq 0.018 nsig 31 +0 unc 40 | sham n12 minp 0.1318 minq 0.999 nsig 0 +0 unc 0 | int minp 0.0024 minq 0.062
     NF [('AFz', np.float64(-3.39), np.float64(0.023)), ('Fz', np.float64(-2.61), np.float64(0.006)), ('C5', np.float64(-3.3), np.float64(0.008)), ('C3', np.float64(-1.14), np.float64(0.035)), ('CP5', np.float64(-2.44), np.float64(0.021)), ('CP3', np.float64(-1.48), np.float64(0.016)), ('TP7', np.float64(-2.8), np.float64(0.012))]
     sham [('AFz', np.float64(-0.22), np.float64(0.789)), ('Fz', np.float64(-0.25), np.float64(0.543)), ('C5', np.float64(0.51), np.float64(0.685)), ('C3', np.float64(0.97), np.float64(0.338)), ('CP5', np.float64(-0.25), np.float64(0.784)), ('CP3', np.float64(0.89), np.float64(0.297)), ('TP7', np.float64(-0.61), np.float64(0.669))]
NB2 gamma ('ica', 'a') all | NF n12 minp 0.0005 minq 0.008 nsig 34 +0 unc 45 | sham n12 minp 0.1318 minq 0.999 nsig 0 +0 unc 0 | int minp 0.0009 minq 0.029
     NF [('AFz', np.float64(-3.74), np.float64(0.006)), ('Fz', np.float64(-2.84), np.float64(0.001)), ('C5', np.float64(-3.28), np.float64(0.009)), ('C3', np.float64(-0.54), np.float64(0.427)), ('CP5', np.float64(-2.45), np.float64(0.013)), ('CP3', np.float64(-1.56), np.float64(0.009)), ('TP7', np.float64(-3.4), np.float64(0.003))]
     sham [('AFz', np.float64
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e4.py <<'E'
import sys,os;sys.path.insert(0,'entries/brandmeyer-2020')
import pickle
from battery import *
W=os.environ['TMPDIR']+'/w/';R=pickle.load(open(W+'eeg.pkl','rb'));_,G,E=pickle.load(open(W+'e2.pkl','rb'))
nm=next(iter(R.values()))['names']
def best(g,x,w,L):
  a,b=51+w[0],51+w[1];g=g[:,a:b]-g[:,a:b].mean(1,keepdims=True);out=[]
  for l in L:
    y=x[:,a+l:b+l];y=y-y.mean(1,keepdims=True);out.append((g*y).sum()/np.sqrt((g**2).sum()*(y**2).sum()))
  return np.array(out)
for task,w in(('NB2',(15,180)),('SART',(15,160)),('LG',(15,160))):
  K=[k for k in R if k[2]==task and k not in COPIES and min(R[k]['nerp',True],R[k]['nerp',False])>=(10 if task!='LG' else 0)]
  if task=='LG': e=np.array([R[k]['erp',True] for k in K]);sets=[('mean',e)]
  else:
    e=np.array([(R[k]['erp',True]*R[k]['nerp',True]+R[k]['erp',False]*R[k]['nerp',False])/(R[k]['nerp',True]+R[k]['nerp',False]) for k in K]);sets=[('mean',e),('contrast',np.array([R[k]['erp',True]-R[k]['erp',False] for k in K]))]
  for lab,e in sets:
    e=e-e.mean(1,keepdims=True);e=e/e.std(axis=(1,2),keepdims=True);L=np.arange(-60,76);tot=e.sum(0);res=[]
    for i in range(len(K)):
      c=best(tot-e[i],e[i],w,L);res.append((L[c.argmax()]/.256,c.max(),c[60]))
    r=np.array(res);print(task,lab,len(K),'lag pct 0,10,50,90,100',np.percentile(r[:,0],[0,10,50,90,100]).round(0),'within 60ms',(abs(r[:,0])<=60).mean().round(2),'r at 0 med',np.median(r[:,2]).round(2),'min',r[:,2].min().round(2), 'out',[(K[i][:2],r[i].round(2).tolist()) for i in np.flatnonzero(abs(r[:,0])>60)][:12])
fz,p=nm.index('Fz'),nm.index('CP5')
for s in range(1,25):
  k=lambda e:R[s,e,'NB2']
  print(s,G[s],*(f"{k(e)['ica','a']['gamma'][fz]:.1f}" for e in('pre','post')),'| CP5',*(f"{k(e)['ica','a']['gamma'][p]:.1f}" for e in('pre','post')),'| mean64',*(f"{k(e)['ica','a']['gamma'].mean():.1f}" for e in('pre','post')),'fit',k('pre')['maps_fit'],k('post')['maps_fit'],'nmaps',k('pre')['n_maps'],k('post')['n_maps'],'bad',k('pre')['n_bad'],k('post')['n_bad'],'copy' if (s,'pre','NB2') in COPIES else '')
H={r[0]:r for r in pickle.load(open(W+'bdfh.pkl','rb'))}
C=pickle.load(open(W+'clean.pkl','rb'))
print({C[s,'pre','NB2']['name']:(s,C[s,'pre','NB2']['group'],G[s]) for s in range(1,25)})
E
cd $TMPDIR/w; v/bin/python e4.py
```

**Agent calls Bash**

```bash
python3 -c "import nbformat,yaml,jsonschema;print('ok')"; ls entries/fouke-2025; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:9]: print('-----',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
E
sed -n '60,330p' tools/entry.py
```

**Agent calls Bash**

```bash
sed -n '330,620p' tools/entry.py; cat schemas/attempt*.json | head -330 | cut -c1-220; ls schemas; tail -40 questions/README.md
```

```
NB2 mean 46 lag pct 0,10,50,90,100 [-141.  -72.   -2.   82.  293.] within 60ms 0.67 r at 0 med 0.31 min -0.1 out [((7, 'post'), [-78.12, 0.39, 0.04]), ((10, 'pre'), [70.31, 0.61, 0.31]), ((11, 'post'), [-140.62, 0.19, 0.12]), ((12, 'post'), [261.72, 0.3, -0.1]), ((13, 'post'), [70.31, 0.28, 0.05]), ((17, 'pre'), [-82.03, 0.52, 0.04]), ((17, 'post'), [-85.94, 0.55, 0.02]), ((19, 'pre'), [85.94, 0.41, 0.1]), ((19, 'post'), [101.56, 0.39, 0.19]), ((20, 'pre'), [78.12, 0.56, 0.22]), ((20, 'post'), [78.12, 0.62, 0.31]), ((22, 'pre'), [-70.31, 0.41, 0.18])]
NB2 contrast 46 lag pct 0,10,50,90,100 [-234.  -88.   16.  104.  246.] within 60ms 0.54 r at 0 med 0.25 min -0.11 out [((6, 'pre'), [-117.19, 0.29, 0.16]), ((8, 'pre'), [-234.38, 0.21, 0.05]), ((9, 'pre'), [246.09, 0.07, 0.03]), ((10, 'post'), [-101.56, 0.45, 0.29]), ((13, 'pre'), [113.28, 0.39, 0.1]), ((13, 'post'), [85.94, 0.35, 0.13]), ((14, 'post'), [-74.22, 0.18, 0.01]), ((15, 'pre'), [-93.75, 0.28, -0.06]), ((15, 'post'), [-136.72, 0.21, 0.15]), ((17, 'pre'), [-82.03, 0.38, 0.08]), ((17, 'post'), [-82.03, 0.5, 0.16]), ((18, 'pre'), [62.5, 0.21, 0.17])]
SART mean 48 lag pct 0,10,50,90,100 [-137.  -52.    4.   51.   78.] within 60ms 0.88 r at 0 med 0.37 min -0.03 out [((4, 'post'), [78.12, 0.31, 0.22]), ((9, 'pre'), [-113.28, 0.28, 0.24]), ((9, 'post'), [-136.72, 0.33, 0.12]), ((14, 'pre'), [-70.31, 0.25, 0.07]), ((14, 'post'), [-78.12, 0.34, 0.14]), ((18, 'pre'), [66.41, 0.64, -0.03])]
SART contrast 48 lag pct 0,10,50,90,100 [-234.  -48.   10.   68.  219.] within 60ms 0.81 r at 0 med 0.51 min -0.03 out [((3, 'pre'), [218.75, 0.24, 0.11]), ((4, 'post'), [66.41, 0.51, 0.17]), ((5, 'post'), [85.94, 0.77, 0.23]), ((8, 'post'), [70.31, 0.59, 0.27]), ((10, 'post'), [-234.38, 0.1, -0.03]), ((13, 'post'), [121.09, 0.52, 0.14]), ((18, 'pre'), [82.03, 0.69, 0.08]), ((18, 'post'), [62.5, 0.74, 0.34]), ((20, 'post'), [66.41, 0.28, 0.08])]
LG mean 48 lag pct 0,10,50,90,100 [-55. -27.  -4.  32.  59.] within 60ms 1.0 r at 0 med 
[... 26 more lines not kept]
```

```
ok
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown {} 55a2264c
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
[... 418 more lines not kept]
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1aed8260-fe8a-4da0-9764-969beb0c750f/tool-results/bvzazhlcm.txt

Preview (first 2KB):
        # names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
        version = re.fullmatch(r"pilot-(\d+)", str(((attempt.get("provenance") or {}).get("agent") or {}).get("protocol") or ""))
        told = not version or int(version[1]) >= 15
        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
        if path == mine[-1] and version and int(version[1]) >= 17:
            import author_notes
            import paper_records
            key = paper_records.key_of_doi(attempt["paper"])
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/srch.py <<'E'
import json,urllib.request,urllib.parse
def gq(q):
  r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"});return json.load(urllib.request.urlopen(r,timeout=60))
try:
  d=gq('{ dataset(id:"ds001787"){ latestSnapshot { tag description{Name Authors ReferencesAndLinks} readme summary{subjects tasks sessions size} } } }');s=d['data']['dataset']['latestSnapshot'];print(s['tag'],s['description'],s['summary'],(s['readme'] or '')[:900])
except Exception as e: print('ds001787',e)
for w in ('neurofeedback','brandmeyer','frontal midline theta'):
  try:
    d=gq('{ search(q:"%s", first:25){ edges{ node{ id latestSnapshot{ description{Name Authors} } } } } }'%w);print(w,d.get('errors') and d['errors'][0]['message'][:200]);[print('  ',e['node']['id'],e['node']['latestSnapshot']['description']['Name'],(e['node']['latestSnapshot']['description']['Authors'] or [])[:3]) for e in d['data']['search']['edges'] if e]
  except Exception as e: print(w,repr(e)[:200])
try:
  u='https://zenodo.org/api/records?'+urllib.parse.urlencode({'q':'Brandmeyer neurofeedback','size':10});print('zenodo',[(h['id'],h['metadata']['title']) for h in json.load(urllib.request.urlopen(u,timeout=60))['hits']['hits']])
except Exception as e: print('zenodo',repr(e)[:150])
E
python3 $TMPDIR/w/srch.py; grep -n -i "data availab" -A4 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
s=json.load(open('schemas/attempt.schema.json'))
def show(o,ind=0,name=''):
  if not isinstance(o,dict): return
  p=o.get('properties',{})
  for k,v in p.items():
    print(' '*ind+k,'*' if k in o.get('required',[]) else '',v.get('type',''),v.get('enum',''),v.get('$ref',''),v.get('pattern',''),v.get('maxLength',''))
    if k in('verifications','reconciliation','findings_review'): continue
    show(v,ind+2); 
    if 'items' in v: show(v['items'],ind+4)
show(s); print(list(s.get('$defs',{}))); print(json.dumps(s.get('allOf',''))[:1500])
for k,v in s.get('$defs',{}).items(): print(k); show(v,4)
print(json.dumps(json.load(open('schemas/entry.schema.json')))[:3000])
E
cat questions/fouke-2025.yaml 2>/dev/null | head -20; python3 tools/entry.py check entries/fouke-2025 | tail -3
```

```
schema_version *     
id * string   ^[a-z0-9]+(-[a-z0-9]+)*$ 
datasets * array    
    archive * string   ^[a-z][a-z0-9-]*$ 
    id * string    
    version * string    
    modified  string    
    doi  string   ^10\.[0-9]{4,9}/.+$ 
    relation *  ['primary', 'reuses']   
missing_datasets  array    
    archive  string    
    id  string    
    name  string    
    why * string    
paper * string   ^doi:10\.[0-9]{4,9}/.+$ 
date * string    
entry  string    
deprecated  object    
  date * string    
  reason * string    
[... 51 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/7c7ee99f6778d91349c4f8cd7ab4ee75/dataviz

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
import sys;sys.path.insert(0,'entries/brandmeyer-2020')
from battery import *
import io
for tag in('1.0.0','1.1.1','1.1.2'):
  f=list_files(tag)
  for a,b in((6,7),(9,12)):
    n=(lambda s:f'sub-{s}/ses-1/eeg/sub-{s}_ses-1_task-NB_run-2_events.tsv') if tag<'1.1.2' else (lambda s:path(s,'pre','NB2','events.tsv'))
    x,y=[pd.read_csv(io.BytesIO(fetch(f[n(s)])),sep='\t') for s in(a,b)]
    print(tag,a,b,len(x),len(y),list(x.columns)[:8],np.array_equal(x['onset'],y['onset']))
    if not np.array_equal(x['onset'],y['onset']): print(x.onset.head(3).tolist(),y.onset.head(3).tolist(),x.onset.diff().head(6).tolist(),y.onset.diff().head(6).tolist())
E
$TMPDIR/w/v/bin/python $TMPDIR/w/ver.py
```

```
1.0.0 6 7 372 372 ['onset', 'duration', 'sample', 'value'] True
1.0.0 9 12 354 354 ['onset', 'duration', 'sample', 'value'] True
1.1.1 6 7 372 372 ['onset', 'duration', 'sample', 'value'] True
1.1.1 9 12 354 354 ['onset', 'duration', 'sample', 'value'] True
1.1.2 6 7 372 372 ['onset', 'duration', 'sample', 'value', 'stimulus', 'response_type', 'response_time'] True
1.1.2 9 12 354 354 ['onset', 'duration', 'sample', 'value', 'stimulus', 'response_type', 'response_time'] True
```

**Agent**

The copied recordings are in all five snapshots' lineage that I checked (1.0.0, 1.1.1, 1.1.2 and 2.0.0). I'll pull the palette values, then build the notebook.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/7c7ee99f6778d91349c4f8cd7ab4ee75/dataviz; grep -n -i -E "slot|categorical|diverging|neutral|surface|#[0-9a-f]{6}" references/palette.md | cut -c1-220 | head -60; node scripts/validate_palette.js "#2a78d6,#eb6834" --mode light | head -20
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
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
47:## Categorical palette
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/brandmeyer-2020/battery.py <<'E'


def evoked_lag(E, w=(15, 160), lags=range(-60, 76)):
    """Shift (ms) that best aligns each recording's evoked response with the mean of the others, over all
    electrodes and about 60-620 ms after onset, and the correlation at that shift and at none."""
    E = E - E.mean(1, keepdims=True)
    E = E / E.std(axis=(1, 2), keepdims=True)
    a, b, out = 51 + w[0], 51 + w[1], []
    for i in range(len(E)):
        g = (E.sum(0) - E[i])[:, a:b]
        g = g - g.mean(1, keepdims=True)
        c = []
        for l in lags:
            y = E[i][:, a + l:b + l]
            y = y - y.mean(1, keepdims=True)
            c.append((g * y).sum() / np.sqrt((g ** 2).sum() * (y ** 2).sum()))
        c = np.array(c)
        out.append((lags[int(c.argmax())] / FS * 1000, c.max(), c[list(lags).index(0)]))
    return np.array(out)
E
cat > $TMPDIR/w/build.py <<'PYEOF'
import nbformat as nf, os
nb=nf.v4.new_notebook(); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
cells=[]
def md(s): cells.append(nf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nf.v4.new_code_cell(s.strip('\n'));
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
T='''| training-theta-group-difference, training-theta-session-difference, training-theta-increase-vs-sham | blocked, data missing |
| fig5a-nf-theta-rises-over-days, fig5a-sham-no-theta-trend | blocked, data missing |
| nonresponders-quarter, fig5b-responders-theta-rises | blocked, data missing |
| fig6-nf-spectra-pre-post, fig6-sham-spectra-no-change | blocked, data missing |
| strategy-self-report | blocked, data missing |'''
md(f'''
# Reproducing Brandmeyer & Delorme (2020) from OpenNeuro ds004350

**Paper.** Brandmeyer T, Delorme A (2020). Closed-Loop Frontal Midline Theta Neurofeedback: A Novel Approach for
Training Focused-Attention Meditation. *Frontiers in Human Neuroscience* 14:246.
[doi:10.3389/fnhum.2020.00246](https://doi.org/10.3389/fnhum.2020.00246). The claims file was written from the version of
record (PMC7344173) and the images of its figures.

**Dataset.** [OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0
(doi:10.18112/openneuro.ds004350.v2.0.0). The paper cites no version of it (its data statement names ds001787, another
study). 2.0.0 is the newest snapshot and has the group of each participant, which the 1.x snapshots' scripts describe as
added later. It holds the executive functioning battery (n-back, SART, local-global) of the day before and the day after
training, for 24 participants. It does not hold the training recordings.

**Method details taken from the dataset.** The paper removed electrodes, data segments and ICA components by eye. The
authors' lists of them are in the dataset (`code/sinfo_NB_020717.m`, `sinfo_SART_020717.m`, `sinfo_LG_020717.m`) and are
used here. Every other method is the claims file's or the passage cited in `battery.py`.

**Recordings left out.** The 2-back recordings before training of sub-007 and sub-012 are copies of sub-006's and sub-009's
(shown below). Each recording is counted once, so those two are left out; every result is also given with them in.

NF is the neurofeedback group and sham the control group; pre and post are before and after training.

| Claim | Status |
|---|---|
| fig7-nback-rt-group-session-interaction, fig7-nback-rt-means, nback-2back-rt-group-difference | tested |
| table1-nback-correct-condition, -session, -response-type, -no-group-effect | tested |
| sart-no-behavioural-change, localglobal-no-behavioural-change | tested |
| fig8-nf-gamma-increase-2back, fig8-sham-gamma-no-change-2back, gamma-no-group-interaction-2back | tested |
| sart-localglobal-eeg-no-change | tested |
{T}
''')
code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"   # before numpy: the recordings are processed in parallel
import hashlib
import io
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import battery as bt

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 10, "font.size": 9})
COLOR = {"NF": "#2a78d6", "sham": "#eb6834"}

started = time.time()
files = bt.list_files()
group = bt.groups(files)
events = bt.all_events(files)
clean = bt.cleaning_lists(files)
NBACK = ("NB1", "NB2", "NB3")
read = [bt.path(*k, s) for k in events for s in ("events.tsv", "eeg.set") if s == "events.tsv" or k[2] in ("NB2", "SART", "LG")]
read += ["participants.tsv", "code/sinfo_NB_020717.m", "code/sinfo_SART_020717.m", "code/sinfo_LG_020717.m"]
print(f"snapshot {bt.DATASET} {bt.VERSION}: {len(files)} files; {len(events)} events tables read in {time.time() - started:.0f} s")
print("files the analysis reads:", len(read), "; SHA-256 over their sorted 'path id' lines:",
      hashlib.sha256("\\n".join(sorted(f"{n} {files[n]['id']}" for n in read)).encode()).hexdigest())
for n in read[-4:]:
    print("  ", n, files[n]["id"])
''')
md('## Data check\n\nEach check of the description against the values is stated under its output.')
code('''
trials = {k: bt.nback_trials(e, int(k[2][2])) if k[2] in NBACK else bt.sart_trials(e) if k[2] == "SART" else bt.lg_trials(e)
          for k, e in events.items()}
print("Participants per group:", pd.Series(group).value_counts().to_dict())
print("Groups in participants.tsv agree with the authors' lists in code/:",
      all({"FB": "NF", "S": "sham"}[c["group"]] == group[k[0]] for k, c in clean.items()))
rows = []
for (s, ses, task), d in trials.items():
    ev = events[s, ses, task]
    on = ev.onset[~ev.value.astype(str).str.startswith("r")]
    rows.append(dict(sub=s, group=group[s], ses=ses, task=task, trials=len(d), answered=int(d.answered.sum()), onset_gap_s=on.diff().median(),
                     rt_min=d.rt.min(), rt_median=d.rt.median(), rt_max=d.rt.max(), sorted=ev.onset.is_monotonic_increasing,
                     clock=np.abs(ev.onset * 256 - ev["sample"] + 1).max()))
info = pd.DataFrame(rows)
print("\\nTrials per recording, median gap between stimuli (s) and reaction times (ms):")
print(info.groupby(["task", "group", "ses"]).agg(recordings=("sub", "size"), trials_median=("trials", "median"), trials_min=("trials", "min"),
      trials_max=("trials", "max"), gap_min=("onset_gap_s", "min"), gap_max=("onset_gap_s", "max"), rt_min=("rt_min", "min"),
      rt_median=("rt_median", "median"), rt_max=("rt_max", "max")).round(2).to_string())
print("\\nEvents in time order in every table:", bool(info.sorted.all()), "; largest difference of onset x 256 from sample - 1:", round(info.clock.max(), 3))
nb = pd.concat([trials[k] for k in trials if k[2] in NBACK])
print("n-back letters:", len(nb), "; target label equal to the one recomputed from the letters:", int((nb.target == nb.stored_target).sum()))
lg = pd.concat([trials[k].assign(stored=events[k][events[k].value.str.startswith("large")].response_type.to_numpy()) for k in trials if k[2] == "LG"])
print("local-global: answered trials whose stored correct/error label agrees:", int(((lg.stored == "correct") == lg.correct)[lg.answered].sum()), "of", int(lg.answered.sum()))
late = [(k, int((t > 1500).sum()), round(t.max())) for k in events if k[2] in NBACK
        for t in [bt.nback_trials(events[k], int(k[2][2]), None).query("hit").rt] if (t > 1500).any()]
print("n-back hits answered later than 1500 ms (left out, Methods):", sum(n for _, n, _ in late), "in", len(late), "recordings; the longest:", sorted(late, key=lambda x: -x[2])[:3])
''','sanity')
md('''
The dataset has 24 participants, 12 in each group, with five tasks in two sessions, as the paper describes. Onsets and
samples agree at 256 Hz. The stored target and correct labels match those recomputed from the letters, with one exception in
the n-back. A few n-back hits come after 1500 ms; the longest are many seconds and come where letters are missing from the
events table, so they are not reaction times.

### Problems found in the files
''')
code('''
# Two 2-back recordings are filed under two participants each. Source BDF headers carry the recording's own date and time.
names = {7: ("CH", "CC"), 12: ("GE", "DR")}
for s, src in bt.COPIES.items():
    a, b = (events[x, "pre", "NB2"] for x in (s[0], src))
    print(f"sub-{s[0]:03d} and sub-{src:03d}, ses-pre, NB2: {len(a)} and {len(b)} events, same onsets and codes:",
          bool(np.array_equal(a.onset, b.onset) and np.array_equal(a.value, b.value)))
src = [f"sourcedata/{p}/{p}1_{t}_BDFdata_Testdata-Deci.bdf" for pair in names.values() for p in pair[::-1] for t in ("NB1", "NB2", "NB3")]
src += ["sourcedata/CH/CH1_NB2_BDFdata_Testdata-Deci.bdf(bad)", "sourcedata/GE/GE1_NB2_1_BDFdata_Testdata-Deci.bdf"]
head = pd.DataFrame([bt.bdf_header(files, n) for n in src])
print("\\nHeaders of the source files (date dd.mm.yy; CC is sub-006, CH sub-007, DR sub-009, GE sub-012):")
print(head.to_string(index=False))
same = pd.Series({n: f["id"] for n, f in files.items() if n.startswith("sourcedata")})
print("\\nSource files with the same checksum:", [list(v.index.str.split("/").str[-1]) for _, v in same.groupby(same) if len(v) > 1])
for tag in ("1.0.0", "1.1.1", "1.1.2"):
    old = bt.list_files(tag)
    n = (lambda s: bt.path(s, "pre", "NB2", "events.tsv")) if tag == "1.1.2" else (lambda s: f"sub-{s}/ses-1/eeg/sub-{s}_ses-1_task-NB_run-2_events.tsv")
    on = lambda s: pd.read_csv(io.BytesIO(bt.fetch(old[n(s)])), sep="\\t").onset.to_numpy()
    print(f"snapshot {tag}: same onsets in sub-7 and sub-6:", np.array_equal(on(7), on(6)), "; sub-12 and sub-9:", np.array_equal(on(12), on(9)))

fig, axes = plt.subplots(2, 2, figsize=(10, 4.6), sharex=True, constrained_layout=True)
t = np.arange(512) / 256
for row, ((s, _, _), o) in zip(axes, bt.COPIES.items()):
    for ax, task, title in ((row[0], "NB2", "2-back, pre: one recording, filed twice"), (row[1], "NB1", "1-back, pre: two recordings (what right looks like)")):
        tr = {}
        for x, c, lw in ((o, "#9a9a9a", 4), (s, "#2a78d6", 1.2)):
            X, ch, _, _ = bt.read_set(files[bt.path(x, "pre", task)])
            y = X[ch.index("Cz"), 30000:30512].astype(float)
            tr[x] = y - y.mean()
            ax.plot(t, tr[x], color=c, lw=lw, label=f"sub-{x:03d}")
        d = np.abs(tr[s] - tr[o]).max()
        print(f"sub-{s:03d} against sub-{o:03d}, {task}, 2 s at Cz: largest difference {d:.3g} uV")
        ax.set_title(f"{title}\\nlargest difference {d:.3g} uV")
        ax.set_ylabel("Cz (uV, mean removed)")
        ax.legend(frameon=False, loc="upper right", fontsize=8)
for ax in axes[1]:
    ax.set_xlabel("time (s), from sample 30000")
plt.show()
''','finding-copied-recordings')
md('''
The 2-back recording filed under sub-007 before training was made on 15 March 2016 at 15:32, between the other tasks of
sub-006. The other recordings of sub-007's first session are from 12 January 2016, and its own 2-back file is the one marked
`(bad)`, which holds no data records. In the same way sub-012's file is sub-009's, and a 77 s fragment is what remains of
sub-012's own. Both are in the NF group. The copies are in all four snapshots looked at.
''')
code('''
# Trials per recording against the number most recordings of the task have
full = {"NB1": 280, "NB2": 280, "NB3": 280, "SART": 300, "LG": 800}
count = info.assign(frac=info.trials / info.task.map(full)).pivot(index="sub", columns=["ses", "task"], values="frac")
count = count[[(a, b) for a in ("pre", "post") for b in full]]
short = info[(info.trials / info.task.map(full) - 1).abs() > 0.1]
print("Recordings more than 10% from the usual number of trials:")
print(short.assign(usual=short.task.map(full))[["sub", "group", "ses", "task", "trials", "usual"]].to_string(index=False))
print("\\nStated by the paper and the README: n-back 280, SART 250, local-global 200 (4 runs of 50) trials")
fig, ax = plt.subplots(figsize=(7, 6), constrained_layout=True)
im = ax.imshow(np.log2(count.to_numpy()), cmap="RdBu", vmin=-1.5, vmax=1.5, aspect="auto")
for i in range(24):
    for j, (ses, task) in enumerate(count.columns):
        n = int(round(count.iloc[i, j] * full[task]))
        if abs(count.iloc[i, j] - 1) > 0.01:
            ax.text(j, i, n, ha="center", va="center", fontsize=8)
ax.set_xticks(range(10), [f"{t}\\n{s}\\n({full[t]})" for s, t in count.columns])
ax.set_yticks(range(24), [f"sub-{s:03d} {group[s]}" for s in count.index], fontsize=8)
ax.set_title("Trials per recording; white is the usual number (in brackets), numbers mark the others")
fig.colorbar(im, ax=ax, label="log2 (trials / usual number)", shrink=0.7)
plt.show()
''','finding-trial-counts')
code('''
# Letters labelled "miss" that are not targets: the stored label also goes to the letter after a missed target
lab = nb.assign(kind=np.where(nb.target, "target", "nontarget"), stored=nb.stored.fillna("(none)"))
tab = pd.crosstab([lab.kind, lab.answered], lab.stored)
print(tab.to_string())
miss = lab[lab.stored == "miss"].kind.value_counts()
unans = lab[(lab.kind == "nontarget") & ~lab.answered]
print(f"\\nletters labelled miss: {miss.sum()}, of which not targets: {miss['nontarget']}; "
      f"that is {100 * miss['nontarget'] / len(unans):.1f}% of the nontargets correctly left unanswered")
fig, ax = plt.subplots(figsize=(6, 2.6), constrained_layout=True)
per = lab[lab.stored == "miss"].assign(task=np.repeat([k[2] for k in trials if k[2] in NBACK], [len(trials[k]) for k in trials if k[2] in NBACK])[(lab.stored == "miss").to_numpy()])
c = per.groupby(["task", "kind"]).size().unstack()
ax.barh(np.arange(3) - 0.19, c["target"], 0.34, color="#2a78d6", label="targets (right)")
ax.barh(np.arange(3) + 0.19, c["nontarget"], 0.34, color="#eb6834", label="nontargets (wrong)")
ax.set_yticks(range(3), ["1-back", "2-back", "3-back"]); ax.invert_yaxis()
ax.set_xlabel("letters labelled 'miss', all recordings"); ax.set_title("The 'miss' label is also on letters that were not targets")
ax.legend(frameon=False)
plt.show()
''','finding-miss-label')
code('''
# Units of response_time, and what was done to the signals, against events.json and the README
print("stated in events.json: response_time in milliseconds, for every task")
for task in ("NB1", "NB2", "NB3", "SART", "LG"):
    v = pd.concat([events[k].response_time for k in events if k[2] == task]).dropna()
    print(f"  {task:4s} response_time median {v.median():8.3f}  ->", "milliseconds" if v.median() > 10 else "seconds")
X, ch, _, fs = bt.read_set(files[bt.path(1, "pre", "NB2")])
print(f"\\nREADME: average referenced, 1 Hz high-pass. sub-001 ses-pre NB2 (uV): median absolute channel mean {np.median(np.abs(X.mean(1))):.0f} "
      f"(0 after a high-pass), median absolute mean over channels {np.median(np.abs(X.mean(0))):.0f} (0 after average reference)")
print("\\nREADME: NB run 2 of sub-11 and SART of sub-18, session 1, were excluded. Letters and digits in their files:",
      len(trials[11, "pre", "NB2"]), len(trials[18, "pre", "SART"]))
# no plot: each of these is one number against a stated one
''','finding-descriptions')
code('''
# The SART ran at two speeds, in some participants a different one before and after training
g = info[info.task == "SART"].pivot(index="sub", columns="ses", values="onset_gap_s")[["pre", "post"]].round(2)
print("Median time between digits (s); the paper states 2 s:")
print("  recordings near 1.08 s:", int((g < 1.2).sum().sum()), "; near 1.48 s:", int((g > 1.4).sum().sum()))
print("  participants whose speed changed:", [(f"sub-{s:03d}", group[s], *g.loc[s]) for s in g.index if abs(g.pre[s] - g.post[s]) > 0.2])
print("\\nTasks in the dataset:", sorted({n.split("_task-")[1].split("_")[0] for n in files if "_task-" in n and n.endswith("_eeg.set")}),
      "; files named for training, baseline or neurofeedback:", sum(any(w in n.lower() for w in ("train", "baseline", "neurofeed", "rest")) for n in files))
# no plot for the absent training recordings: there is nothing to draw
''','finding-task-differences')
md('''
The six training blocks and two baselines of each of the eight days are not in the dataset, nor are the participants' daily
answers about their strategies. The paper's data statement names ds001787. That is the study of PubMed 27815577, in which
participants were interrupted about every two minutes during meditation, with one task and three sessions. No other public
source was found, so the ten claims on training are blocked.

### EEG: cleaning and the clock

The next cell reads the 144 recordings of the 2-back, SART and local-global tasks and reduces each to band power per
electrode.
''')
code('''
t0 = time.time()
jobs = [(files[bt.path(*k)], k, trials[k], clean[k]) for k in events if k[2] in ("NB2", "SART", "LG")]
with ProcessPoolExecutor(4) as pool:
    eeg = {o["key"]: o for o in pool.map(bt.eeg_measures, jobs)}
print(f"{len(eeg)} recordings in {time.time() - t0:.0f} s")
names = eeg[1, "pre", "NB2"]["names"]; xyz = eeg[1, "pre", "NB2"]["xyz"]
assert all(o["names"] == names for o in eeg.values())
q = pd.DataFrame([dict(task=k[2], ses=k[1], removed_electrodes=o["n_bad"], listed_components=o["n_maps"], maps_fit=o["maps_fit"],
                       lost_pct=100 * o["lost"], frontal_sd_ratio=o["blink"], **{f"windows_{r}": n for r, n in o["windows"].items()}) for k, o in eeg.items()])
print(q.groupby(["task", "ses"]).agg(["min", "median", "max"]).T.unstack().loc[:, lambda d: d.columns].round(2).to_string())
bad = [k for k, o in eeg.items() if not o["maps_fit"]]
print("\\nRecordings with no component maps, or maps that do not fit the listed channels (a frontal blink map is used instead):", len(bad))
print("  none listed:", [k for k in bad if not eeg[k]["n_maps"]])
print("  do not fit: ", [k for k in bad if eeg[k]["n_maps"]])
''','sanity')
md('''
The paper removed 0 to 15 electrodes (6 on average) and 1 to 5 components per participant; the lists give much the same. The
frontal signal (AF3) keeps about half its standard deviation after the components are removed, as expected when blinks go. Where
the maps are missing or have a different number of channels than the list leaves, only a blink component is removed. Results
without any component removal are given below for each test.
''')
code('''
# Clock: events are codes on the recording's own trigger channel. The evoked response of each recording should align with the others'.
fig, axes = plt.subplots(1, 3, figsize=(10, 2.6), sharey=True, constrained_layout=True)
for ax, task in zip(axes, ("NB2", "SART", "LG")):
    K = [k for k in eeg if k[2] == task and k not in bt.COPIES]
    E = np.array([np.nansum([eeg[k]["erp", v] * eeg[k]["nerp", v] for v in (True, False) if eeg[k]["nerp", v]], axis=0) /
                  (eeg[k]["nerp", True] + eeg[k]["nerp", False]) for k in K])
    L = bt.evoked_lag(E)
    print(f"{task:4s} {len(K)} recordings: median lag {np.median(L[:, 0]):.0f} ms, within 60 ms {np.mean(np.abs(L[:, 0]) <= 60):.0%}, median r at no shift {np.median(L[:, 2]):.2f}; "
          f"beyond 60 ms: {[(k[0], k[1], round(l)) for k, l in zip(K, L[:, 0]) if abs(l) > 60]}")
    if task == "SART":
        D = np.array([eeg[k]["erp", True] - eeg[k]["erp", False] for k in K if min(eeg[k]["nerp", True], eeg[k]["nerp", False]) >= 10])
        C = bt.evoked_lag(D)
        print(f"     answered minus unanswered, {len(D)} recordings: median lag {np.median(C[:, 0]):.0f} ms, within 60 ms {np.mean(np.abs(C[:, 0]) <= 60):.0%}")
    ax.hist(L[:, 0], np.arange(-240, 300, 20), color="#2a78d6"); ax.axvline(0, color="#333", lw=1, ls="--")
    ax.set_title({"NB2": "2-back", "SART": "SART", "LG": "local-global"}[task]); ax.set_xlabel("lag to the other recordings (ms)")
axes[0].set_ylabel("recordings")
fig.suptitle("Shift that best aligns each recording's evoked response with the others (0: same clock)", fontsize=10)
plt.show()
''','sanity')
md('''
The events share the clock of the signals in the local-global task (every recording within 60 ms) and in most SART
recordings, where the contrast of answered and unanswered digits also aligns. In the 2-back the evoked response is weaker and
differs between participants, and the recordings printed above are not settled one by one. The gamma measure of the whole
recording does not depend on event times.

## N-back reaction times
''')
code('''
def rt_cells(log="trial", limit=1500.0, copies=False, gaps=True):
    """Log10 reaction time of hits: one row per participant, session and level, and one row per hit."""
    cells, single = [], []
    for k, e in events.items():
        if k[2] not in NBACK or (not copies and k in bt.COPIES):
            continue
        d = bt.nback_trials(e, int(k[2][2]), limit)
        if not gaps:                                  # leave out letters followed by a gap in the events table
            d = d[np.append(np.diff(d["sample"]) < 1.8 * 256, True)]
        x = d.rt[d.hit].to_numpy()
        b = dict(sub=k[0], group=group[k[0]], ses=k[1], cond=k[2][2])
        cells.append(dict(b, lrt=np.log10(x).mean() if log == "trial" else np.log10(x.mean()), hits=len(x)))
        single.append(pd.DataFrame(dict(b, lrt=np.log10(x))))
    return pd.DataFrame(cells), pd.concat(single)

PAIRS = [(("NF", "pre"), ("sham", "pre")), (("NF", "post"), ("sham", "post")), (("NF", "post"), ("NF", "pre")), (("sham", "post"), ("sham", "pre"))]
LABEL = ["NF - sham, pre", "NF - sham, post", "NF, post - pre", "sham, post - pre"]

def t_tests(d):
    """O3 (b): t-tests on participant means over the levels, from participants with every level in both sessions."""
    m = d.groupby(["group", "sub", "ses"]).lrt.agg(["mean", "size"])
    ok = m["size"].unstack().min(axis=1) == d.cond.nunique()
    m = m["mean"].unstack()[ok]
    nf, sh = m.loc["NF"], m.loc["sham"]
    return [stats.ttest_ind(nf.pre, sh.pre).pvalue, stats.ttest_ind(nf.post, sh.post).pvalue, stats.ttest_rel(nf.post, nf.pre).pvalue, stats.ttest_rel(sh.post, sh.pre).pvalue]

def variants():
    for log, unit in (("trial", "mean of logs"), ("mean", "log of mean")):
        for lab, kw in (("1500 ms", {}), ("no limit", dict(limit=None)), ("no limit, no gaps", dict(limit=None, gaps=False)), ("1500 ms, with copies", dict(copies=True))):
            yield f"(a) {unit}, {lab}", rt_cells(log, **kw)[0]
    for lab, kw in (("1500 ms", {}), ("no limit", dict(limit=None)), ("1500 ms, with copies", dict(copies=True))):
        yield f"(b) single trials, {lab}", rt_cells(**kw)[1]

cells, single = rt_cells()
main = bt.GLM(cells, "lrt", ["group", "cond", "ses"])
print("GLM on participant means (O1 a i), hits within 1500 ms, copies left out:")
print(main.table().round(4).to_string())
rows = []
for lab, d in variants():
    m = bt.GLM(d, "lrt", ["group", "cond", "ses"])
    r = m.table().loc["group:ses"]
    ch = [m.contrast(dict(group=g, ses="post"), dict(group=g, ses="pre"))[0] for g in ("NF", "sham")]
    rows.append({"reading": lab, "rows": len(d), "F": r.F, "df": r.dfe, "p": r.p, "NF change": ch[0], "sham change": ch[1]})
print("\\nGroup by session interaction under every reading (change is post minus pre, log10 ms):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
w = cells.groupby(["group", "sub", "ses"]).lrt.agg(["mean", "size"])
w = w["mean"].unstack()[w["size"].unstack().min(axis=1) == 3]
chg = (w.post - w.pre)
print("\\nParticipants with all three levels in both sessions:", chg.groupby("group").size().to_dict(), "; faster after training:", (chg < 0).groupby("group").sum().to_dict(),
      "; participant-level t-test of the change between groups p = %.3f" % stats.ttest_ind(chg.NF, chg.sham).pvalue)

fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True, constrained_layout=True)
for ax, g in zip(axes, ("NF", "sham")):
    for s, r in w.loc[g].iterrows():
        ax.plot([0, 1], [r.pre, r.post], color=COLOR[g], lw=0.8, alpha=0.45, marker="o", ms=3)
    ax.plot([0, 1], w.loc[g][["pre", "post"]].mean(), color=COLOR[g], lw=3, marker="o", ms=8, label="mean here")
    ax.plot([0, 1], {"NF": (2.820, 2.799), "sham": (2.786, 2.811)}[g], color="#333", lw=1.5, ls="--", marker="D", ms=5, label="paper, Figure 7")
    ax.set_xticks([0, 1], ["pre", "post"]); ax.set_xlim(-0.25, 1.25); ax.set_title(f"{g}, n = {len(w.loc[g])}"); ax.legend(frameon=False, fontsize=8)
axes[0].set_ylabel("log10 reaction time (ms), n-back hits")
plt.show()
''','claim:fig7-nback-rt-group-session-interaction')
md('''
**Claim fig7-nback-rt-group-session-interaction.** "On correct n-back trials, the change in reaction time from before to after
training differs between the groups (a significant group by session interaction), with reaction times becoming faster in the
neurofeedback group relative to the sham group."

The 1500 ms limit is the paper's response window ("If no spacebar was pressed within 1500 ms of the stimulus presentation, a
new stimulus was presented", Methods, N-back Task). The text does not say whether later responses were dropped, or whether the
GLM was run on participant means or single trials; the claims file takes participant means as best supported (O1 a).
''')
md('''@@R1@@''')
code('''
expected = {("NF", "pre"): 2.820, ("NF", "post"): 2.799, ("sham", "pre"): 2.786, ("sham", "post"): 2.811}
paper_p = [0.004, 0.04, 0.07, 0.03]
rows, prow = [], []
for lab, d in variants():
    mu = d.groupby(["group", "ses"]).lrt.mean()
    m = bt.GLM(d, "lrt", ["group", "cond", "ses"])
    c = [m.contrast(dict(zip(("group", "ses"), a)), dict(zip(("group", "ses"), b))) for a, b in PAIRS]
    tt = t_tests(d) if lab.startswith("(a)") else [np.nan] * 4
    rows.append({"reading": lab, **{" ".join(k): mu[k] for k in expected}, "within 0.0075": sum(abs(mu[k] - v) <= 0.0075 for k, v in expected.items()),
                 "signs as paper": sum(np.sign(x[0]) == s for x, s in zip(c, (1, -1, -1, 1)))})
    for test, p in (("GLM contrast", [x[2] for x in c]), ("t-test", tt)):
        if np.isfinite(p[0]):
            prow.append({"reading": lab, "test": test, **dict(zip(LABEL, p)), "same side of 0.05": sum((a < 0.05) == (b < 0.05) for a, b in zip(p, paper_p))})
print("Group means of log10 reaction time (paper: 2.820, 2.799, 2.786, 2.811; tolerance 0.0075):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\np of the four contrasts (paper: .004, .04, .07, .03):")
print(pd.DataFrame(prow).round(4).to_string(index=False))
mu = cells.groupby(["group", "ses"]).lrt.agg(["mean", "sem"])
fig, ax = plt.subplots(figsize=(5.6, 3.4), constrained_layout=True)
for i, (k, v) in enumerate(expected.items()):
    ax.fill_between([i - 0.3, i + 0.3], v - 0.0075, v + 0.0075, color="#cfcfcf", lw=0, label="paper, with tolerance" if i == 0 else None)
    ax.plot([i - 0.3, i + 0.3], [v, v], color="#333", lw=1)
    ax.errorbar(i, mu.loc[k, "mean"], mu.loc[k, "sem"], fmt="o", ms=8, color=COLOR[k[0]], label=f"{k[0]}, here (SE over cells)" if k[1] == "pre" else None)
ax.set_xticks(range(4), [" ".join(k) for k in expected]); ax.set_ylabel("log10 reaction time (ms)"); ax.legend(frameon=False, fontsize=8)
ax.set_title("Mean reaction time of n-back hits (participant means)")
plt.show()
''','claim:fig7-nback-rt-means')
md('''
**Claim fig7-nback-rt-means.** "Mean log reaction times on correct n-back trials go from about 2.820 to 2.799 in the
neurofeedback group and from about 2.786 to 2.811 in the sham group. The sham group slows significantly (p = .03), the speeding
of the neurofeedback group is not significant (p = .07), and the groups differ both before (p = .004, neurofeedback slower) and
after training (p = .04, neurofeedback faster)."
''')
md('''@@R2@@''')
code('''
rows = []
for lab, d in variants():
    d = d[d.cond == "2"]
    m = bt.GLM(d, "lrt", ["group", "ses"])
    r = m.table().loc["group:ses"]
    c = m.contrast(dict(group="NF", ses="post"), dict(group="sham", ses="post"))
    tt = t_tests(d)[1] if lab.startswith("(a)") else np.nan
    ch = [m.contrast(dict(group=g, ses="post"), dict(group=g, ses="pre"))[0] for g in ("NF", "sham")]
    rows.append({"reading": lab, "(a) interaction F": r.F, "df": r.dfe, "(a) p": r.p, "NF change": ch[0], "sham change": ch[1],
                 "(b) NF - sham post": c[0], "(b) GLM p": c[2], "(b) t-test p": tt})
print("2-back only:")
print(pd.DataFrame(rows).round(4).to_string(index=False))
d = cells[cells.cond == "2"].pivot(index=["group", "sub"], columns="ses", values="lrt")
v = (d.post - d.pre).dropna()
print("\\nParticipants with both sessions:", v.groupby("group").size().to_dict(), "; faster after training:", (v < 0).groupby("group").sum().to_dict())
fig, axes = plt.subplots(1, 2, figsize=(8, 3.3), constrained_layout=True)
rng = np.random.default_rng(zlib.crc32(b"brandmeyer-2020/nback-2back-rt-group-difference"))   # horizontal jitter only
for i, g in enumerate(("NF", "sham")):
    for ax, y in zip(axes, (d.post.loc[g].dropna(), v.loc[g])):
        ax.plot(i + rng.uniform(-0.1, 0.1, len(y)), y, "o", ms=6, color=COLOR[g], alpha=0.7)
        ax.plot([i - 0.25, i + 0.25], [y.mean()] * 2, color="#333", lw=2)
axes[0].set_title("(b) after training"); axes[0].set_ylabel("log10 reaction time (ms), 2-back hits")
axes[1].set_title("(a) change, post minus pre"); axes[1].axhline(0, color="#999", lw=1, ls="--"); axes[1].set_ylabel("change in log10 reaction time")
for ax in axes:
    ax.set_xticks([0, 1], ["NF", "sham"]); ax.set_xlim(-0.5, 1.5)
fig.suptitle("One point per participant; the line is the group mean", fontsize=10)
plt.show()
''','claim:nback-2back-rt-group-difference')
md('''
**Claim nback-2back-rt-group-difference.** "Reaction times on correct 2-back trials were significantly faster in the
neurofeedback group compared with the sham group after training."

The criterion puts the test on one value per participant and session. Single trials are shown as a variant.
''')
md('''@@R3@@''')
md('## N-back correct responses (Table 1)')
code('''
def count_cells(copies=False, scale=None):
    rows = []
    for k, d in trials.items():
        if k[2] in NBACK and (copies or k not in bt.COPIES):
            b = dict(sub=k[0], group=group[k[0]], cond=k[2][2], ses=k[1])
            n = {"hit": d.hit.sum(), "true negative": d.true_negative.sum()}
            den = {"hit": d.target.sum(), "true negative": (~d.target).sum()} if scale == "rate" else dict.fromkeys(n, len(d) / 280 if scale == "all" else 1)
            rows += [dict(b, resp=r, y=n[r] / den[r]) for r in n]
    return pd.DataFrame(rows)

paper = {"group": (.36, .5516), "cond": (127.36, 0), "ses": (8.60, .0037), "resp": (900.74, 0), "group:cond": (.84, .4319), "group:ses": (.14, .7136),
         "group:resp": (2.00, .1582), "cond:resp": (17.82, 0), "group:cond:ses": (.05, .9542), "group:cond:resp": (2.43, .0904),
         "group:ses:resp": (.39, .5356), "group:cond:ses:resp": (1.34, .2638)}
F4 = ["group", "cond", "ses", "resp"]
counts = count_cells()
glm = bt.GLM(counts, "y", F4)
tab = glm.table()
tab["paper F"] = pd.Series({k: v[0] for k, v in paper.items()}); tab["paper p"] = pd.Series({k: v[1] for k, v in paper.items()})
print("GLM on the number of correct responses, copies left out:", len(counts), "values")
print(tab.round(4).to_string())
alt = pd.DataFrame({lab: bt.GLM(d, "y", F4).table()[["F", "p"]].round(4).agg(lambda r: f"{r.F:.2f} ({r.p:.4f})", axis=1)
                    for lab, d in (("counts, with copies", count_cells(True)), ("per 280 letters, no copies", count_cells(False, "all")),
                                   ("per 280 letters, with copies", count_cells(True, "all")), ("hit and true negative rate, no copies", count_cells(False, "rate")))})
print("\\nVariants, F (p):")
print(alt.to_string())
print("\\nMean number correct by level and response:"); print(counts.groupby(["cond", "resp"]).y.mean().unstack().round(1).to_string())
tot = counts.groupby(["group", "sub", "cond", "ses"]).y.sum()
print("\\nHits plus true negatives of 280, mean over participants:"); print(tot.groupby(["cond"]).mean().round(1).to_string())
pm = tot.unstack("cond").dropna()
print("participant sessions with 1-back > 2-back > 3-back:", int(((pm["1"] > pm["2"]) & (pm["2"] > pm["3"])).sum()), "of", len(pm))
fig, ax = plt.subplots(figsize=(5.6, 3.4), constrained_layout=True)
for (g, s), r in tot.unstack("cond").groupby(["group", "sub"]):
    ax.plot([0, 1, 2], r.mean(), color=COLOR[g], lw=0.8, alpha=0.5, marker="o", ms=3)
for g in COLOR:
    ax.plot([0, 1, 2], tot.loc[g].groupby("cond").mean(), color=COLOR[g], lw=3, marker="o", ms=8, label=f"{g} mean")
ax.set_xticks([0, 1, 2], ["1-back", "2-back", "3-back"]); ax.set_ylabel("correct responses (hits + true negatives)")
ax.set_title("Correct responses by memory load, one thin line per participant"); ax.legend(frameon=False)
plt.show()
''','claim:table1-nback-correct-condition')
md('''
**Claim table1-nback-correct-condition.** "The number of correct n-back responses depends on memory load, with more correct
responses for 1-back than 2-back and for 2-back than 3-back."
''')
md('''@@R4@@''')
code('''
r = tab.loc["ses"]
print(f"session: F({r.df:.0f}, {r.dfe:.0f}) = {r.F:.2f}, p = {r.p:.4f}, partial eta2 {r.partial_eta2:.3f} (paper F = 8.60, p = .0037)")
print("with copies and other scalings:", alt.loc["ses"].to_dict())
m = counts.groupby(["ses", "resp"]).y.mean().unstack().loc[["pre", "post"]]; print(m.round(2).to_string())
s2 = tot.groupby(["group", "sub", "ses"]).agg(["sum", "size"]); s2 = s2["sum"].unstack()[s2["size"].unstack().min(axis=1) == 3]; dd = (s2.post - s2.pre)
print("correct responses over the three levels (of 840), post minus pre: mean", round(dd.mean(), 1), "; higher after training in", int((dd > 0).sum()), "of", len(dd), "participants;",
      dd.groupby("group").mean().round(1).to_dict(), "; paired t-test p = %.3f" % stats.ttest_1samp(dd, 0).pvalue)
fig, ax = plt.subplots(figsize=(5.4, 3), constrained_layout=True)
o = dd.sort_values()
ax.bar(range(len(o)), o, 0.75, color=[COLOR[g] for g, _ in o.index]); ax.axhline(0, color="#333", lw=1)
ax.set_xticks(range(len(o)), [s for _, s in o.index], fontsize=7); ax.set_xlabel("participant"); ax.set_ylabel("change in correct responses")
ax.set_title("Correct n-back responses, post minus pre, three levels summed")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=COLOR[g]) for g in COLOR], labels=list(COLOR), frameon=False)
plt.show()
''','claim:table1-nback-correct-session')
md('''
**Claim table1-nback-correct-session.** "The number of correct n-back responses differs between the sessions before and after
training, over both groups."
''')
md('''@@R5@@''')
code('''
for e, pf in (("resp", "900.74, printed with 2 df"), ("cond:resp", "17.82")):
    r = tab.loc[e]; print(f"{e}: F({r.df:.0f}, {r.dfe:.0f}) = {r.F:.2f}, p = {r.p:.2g} (paper F = {pf}); variants {alt.loc[e].to_dict()}")
c = counts.groupby(["cond", "resp"]).y.agg(["mean", "std", "min", "max"]); print(c.round(1).to_string())
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.2), constrained_layout=True)
rng = np.random.default_rng(zlib.crc32(b"brandmeyer-2020/table1-nback-correct-response-type"))   # horizontal jitter only
for ax, r in zip(axes, ("hit", "true negative")):
    for i, q_ in enumerate("123"):
        y = counts[(counts.cond == q_) & (counts.resp == r)].y
        ax.plot(i + rng.uniform(-0.15, 0.15, len(y)), y, "o", ms=4, color="#2a78d6", alpha=0.5); ax.plot([i - 0.28, i + 0.28], [y.mean()] * 2, color="#333", lw=2)
    ax.set_xticks([0, 1, 2], ["1-back", "2-back", "3-back"]); ax.set_title(f"{r}s, all data shown"); ax.set_ylabel("number per recording")
plt.show()
''','claim:table1-nback-correct-response-type')
md('''
**Claim table1-nback-correct-response-type.** "The number of correct n-back responses depends on response type (hit or true
negative), and the effect of memory load differs between the two types."
''')
md('''@@R6@@''')
code('''
terms = [t for t in tab.index if t.startswith("group")]
print(tab.loc[terms, ["df", "dfe", "F", "p", "partial_eta2", "paper F", "paper p"]].round(4).to_string())
print("\\nterms with p < 0.05:", [t for t in terms if tab.p[t] < 0.05], "; with copies:", [t for t in terms if bt.GLM(count_cells(True), "y", F4).table().p[t] < 0.05])
print("variants:"); print(alt.loc[terms].to_string())
print("group with participants as the error term: F(%d, %d) = %.3f, p = %.3f" % (lambda x: (x[1], x[2], x[0], x[3]))(glm.group_over_subjects()))
mm = counts.groupby(["group", "ses"]).y.agg(["mean", "sem"]); print(mm.round(2).to_string())
fig, ax = plt.subplots(figsize=(6, 3), constrained_layout=True)
y = np.arange(len(terms)); ax.plot(tab.p[terms], y, "o", ms=8, color="#2a78d6", label="here"); ax.plot(tab["paper p"][terms], y, "D", ms=6, color="#333", mfc="none", label="paper, Table 1")
ax.axvline(0.05, color="#999", ls="--", lw=1); ax.text(0.055, -0.6, "0.05", fontsize=8); ax.set_yticks(y, terms); ax.invert_yaxis(); ax.set_xlim(0, 1); ax.set_xlabel("p"); ax.set_title("Group terms of the GLM on correct responses"); ax.legend(frameon=False)
plt.show()
''','claim:table1-nback-correct-no-group-effect')
md('''
**Claim table1-nback-correct-no-group-effect.** "The number of correct n-back responses shows no significant effect of group and
no significant interaction of group with session, condition or response type."
''')
md('''@@R7@@''')
md('## SART and local-global behaviour')
code('''
def change_plot(panels, title):
    fig, axes = plt.subplots(1, len(panels), figsize=(4 * len(panels), 3.2), constrained_layout=True)
    for ax, (lab, s) in zip(np.atleast_1d(axes), panels):
        rng = np.random.default_rng(0)   # horizontal jitter only
        for i, g in enumerate(("NF", "sham")):
            y = s.loc[g]; ax.plot(i + rng.uniform(-0.1, 0.1, len(y)), y, "o", ms=6, color=COLOR[g], alpha=0.7); ax.plot([i - 0.25, i + 0.25], [y.mean()] * 2, color="#333", lw=2)
        ax.axhline(0, color="#999", ls="--", lw=1); ax.set_xticks([0, 1], ["NF", "sham"]); ax.set_xlim(-0.5, 1.5); ax.set_ylabel(lab)
    fig.suptitle(title, fontsize=10); plt.show()

ST = ["ses", "group:ses"]
rows = []
for k, d in trials.items():
    if k[2] == "SART":
        go, no = d[~d.nogo], d[d.nogo]; x = go.rt[go.correct]
        rows.append(dict(sub=k[0], group=group[k[0]], ses=k[1], press=go.correct.sum(), withhold=no.correct.sum(), press_rate=go.correct.mean(), withhold_rate=no.correct.mean(),
                         lrt=np.log10(x).mean(), lrt_mean=np.log10(x.mean()), lrt_clean=np.log10(x[x.between(150, 1500)]).mean()))
sart = pd.DataFrame(rows)
def long(d, a, b):
    return pd.concat([d[["sub", "group", "ses"]].assign(resp=c, y=d[c].astype(float)) for c in (a, b)])
n_ = bt.GLM(long(sart, "press", "withhold"), "y", ["group", "ses", "resp"]).table(); rt_ = bt.GLM(sart, "lrt", ["group", "ses"]).table()
print("Number of correct responses:"); print(n_.round(4).to_string()); print("\\nLog10 reaction time of correct presses:"); print(rt_.round(4).to_string())
print("\\nVariants, p of session and of group by session:")
for lab, t in (("correct rate", bt.GLM(long(sart, "press_rate", "withhold_rate"), "y", ["group", "ses", "resp"]).table()),
               ("count without sub-012 and sub-024 (odd trial numbers)", bt.GLM(long(sart[~sart["sub"].isin([12, 24])], "press", "withhold"), "y", ["group", "ses", "resp"]).table()),
               ("log of mean reaction time", bt.GLM(sart, "lrt_mean", ["group", "ses"]).table()), ("reaction times 150-1500 ms", bt.GLM(sart, "lrt_clean", ["group", "ses"]).table()),
               ("reaction time without sub-005, 008, 022 (speed of the task changed)", bt.GLM(sart[~sart["sub"].isin([5, 8, 22])], "lrt", ["group", "ses"]).table())):
    print(f"  {lab}: {t.p['ses']:.3f}, {t.p['group:ses']:.3f}")
p_ = sart.pivot(index=["group", "sub"], columns="ses"); print("\\nMeans:"); print(sart.groupby(["group", "ses"])[["press", "withhold", "press_rate", "withhold_rate", "lrt"]].mean().round(4).to_string())
change_plot([("change in correct responses (of ~300)", (p_.press + p_.withhold).post - (p_.press + p_.withhold).pre), ("change in log10 reaction time (ms)", p_.lrt.post - p_.lrt.pre)],
            "SART, post minus pre, one point per participant (sub-024 had 600 digits before training)")
''','claim:sart-no-behavioural-change')
md('''
**Claim sart-no-behavioural-change.** "Performance on the SART before and after training showed no statistically significant
results."
''')
md('''@@R8@@''')
code('''
rows = []
for k, d in trials.items():
    if k[2] == "LG":
        for (lev, con), x in d.groupby(["level", "congruent"]):
            r = x.rt[x.correct]
            rows.append(dict(sub=k[0], group=group[k[0]], ses=k[1], level=lev, cong=str(con), n=x.correct.sum(), N=len(x), rate=x.correct.mean(), lrt=np.log10(r).mean(),
                             lrt_mean=np.log10(r.mean()), lrt_clean=np.log10(r[r.between(150, 1500)]).mean()))
lgc = pd.DataFrame(rows); F = ["group", "ses", "level", "cong"]
n_ = bt.GLM(lgc, "n", F).table(); rt_ = bt.GLM(lgc, "lrt", F).table()
print("Number of correct responses (level and congruency, O4 a):"); print(n_.round(4).to_string()); print("\\nLog10 reaction time of correct trials:"); print(rt_.round(4).to_string())
lev = lgc.groupby(["sub", "group", "ses", "level"]).agg(n=("n", "sum"), lrt=("lrt", "mean")).reset_index()
few = sorted(short[short.task == "LG"]["sub"].unique())
print("\\nVariants, p of session and of group by session:")
for lab, t in (("count, attended level alone (O4 b)", bt.GLM(lev, "n", F[:3]).table()), ("reaction time, attended level alone (O4 b)", bt.GLM(lev, "lrt", F[:3]).table()),
               ("correct rate", bt.GLM(lgc, "rate", F).table()), (f"count without participants {[int(x) for x in few]} (missing trials)", bt.GLM(lgc[~lgc["sub"].isin(few)], "n", F).table()),
               (f"reaction time without participants {[int(x) for x in few]}", bt.GLM(lgc[~lgc["sub"].isin(few)], "lrt", F).table()),
               ("log of mean reaction time", bt.GLM(lgc, "lrt_mean", F).table()), ("reaction times 150-1500 ms", bt.GLM(lgc, "lrt_clean", F).table())):
    print(f"  {lab}: {t.p['ses']:.4f}, {t.p['group:ses']:.4f}")
print("\\nMeans per cell:"); print(lgc.groupby(["group", "ses"])[["n", "N", "rate", "lrt"]].mean().round(4).to_string())
g_ = lgc.groupby(["group", "sub", "ses"]).agg(n=("n", "sum"), N=("N", "sum"), lrt=("lrt", "mean")).unstack()
print("participant-level tests of the change in log10 reaction time: session p = %.3f, between groups p = %.3f" % (stats.ttest_1samp(g_.lrt.post - g_.lrt.pre, 0).pvalue,
      stats.ttest_ind((g_.lrt.post - g_.lrt.pre).loc["NF"], (g_.lrt.post - g_.lrt.pre).loc["sham"]).pvalue))
change_plot([("change in number correct", g_.n.post - g_.n.pre), ("change in correct rate", g_.n.post / g_.N.post - g_.n.pre / g_.N.pre), ("change in log10 reaction time (ms)", g_.lrt.post - g_.lrt.pre)],
            "Local-global task, post minus pre, one point per participant; the far points on the left are recordings with missing trials")
''','claim:localglobal-no-behavioural-change')
md('''
**Claim localglobal-no-behavioural-change.** "Performance on the local-global task before and after training showed no
statistically significant results."
''')
md('''@@R9@@''')
md('''
## EEG during the tasks

Gamma is the mean of 10*log10 power over 30 to 45 Hz. Time ranges are those of O5: (a) the whole recording of the task from the
first to the last stimulus, (b) 0 to 1.5 s from each letter, (c) the same on correct trials.
''')
code('''
NAMED = {"midline": ["AFz", "Fz"], "left": ["C5", "C3", "CP5", "CP3", "TP7"]}
ALLN = sum(NAMED.values(), []); IX = [names.index(c) for c in ALLN]
def change(task, reading, band="gamma", copies=False, skip=()):
    """Post minus pre (dB), participants x electrodes, per group."""
    out = {"NF": [], "sham": []}
    for s in range(1, 25):
        if s not in skip and (copies or (s, "pre", task) not in bt.COPIES):
            out[group[s]].append(eeg[s, "post", task][reading][band] - eeg[s, "pre", task][reading][band])
    return {g: np.array(v) for g, v in out.items()}
READ = [(("ica", "a"), False, "(a) whole recording"), (("ica", "b"), False, "(b) 0-1.5 s, all letters"), (("ica", "c"), False, "(c) 0-1.5 s, correct"),
        (("noica", "a"), False, "(a), no component removal"), (("ica", "a"), True, "(a), with copies"), (("ica", "b"), True, "(b), with copies"), (("ica", "c"), True, "(c), with copies")]
def paired_row(D, lab):
    t, p = bt.paired_permutation(D); q_ = bt.fdr(p); row = {"reading": lab, "n": len(D), "smallest corrected p": q_.min()}
    for a in (0.01, 0.05):
        row[f"up<{a}"] = int(((q_ < a) & (t > 0)).sum()); row[f"down<{a}"] = int(((q_ < a) & (t < 0)).sum())
        for reg, el in NAMED.items():
            ii = [names.index(c) for c in el]; row[f"{reg} up<{a}"] = int(((q_[ii] < a) & (t[ii] > 0)).sum())
    return row, t, p, q_
def scalp(ax, v, sig, title, lim):
    th = np.arccos(np.clip(xyz[:, 2], -1, 1)); r = th / np.hypot(xyz[:, 0], xyz[:, 1]).clip(1e-9); x, y = -xyz[:, 1] * r, xyz[:, 0] * r
    im = ax.scatter(x, y, c=v, s=110, cmap="RdBu_r", vmin=-lim, vmax=lim, edgecolor=["#111" if s else "#bbb" for s in sig], linewidth=[2 if s else 0.5 for s in sig])
    for c, i in zip(ALLN, IX): ax.text(x[i], y[i] - 0.16, c, ha="center", va="top", fontsize=6)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title); return im

rows = []
for rd, cp, lab in READ:
    row, t, p, q_ = paired_row(change("NB2", rd, copies=cp)["NF"], lab); rows.append(row)
print("NF group, 2-back, post against pre: electrodes up or down at FDR-corrected p below 0.01 and 0.05, of 64, and in the named regions")
print(pd.DataFrame(rows).round(4).to_string(index=False))
D = change("NB2", ("ica", "a")); _, t, p, q_ = paired_row(D["NF"], "")
print("\\nReading (a), named electrodes:"); print(pd.DataFrame({"change dB": D["NF"].mean(0)[IX], "p": p[IX], "corrected p": q_[IX], "participants up": (D["NF"][:, IX] > 0).sum(0)}, index=ALLN).round(3).to_string())
print("significant at 0.05:", {names[i]: round(D["NF"].mean(0)[i], 1) for i in np.flatnonzero(q_ < 0.05)})
bad_maps = [18, 19, 24]; d2 = change("NB2", ("ica", "a"), skip=bad_maps)["NF"]
print(f"without the participants whose component maps did not fit {bad_maps} (n = {len(d2)}): change at Fz {d2.mean(0)[names.index('Fz')]:.2f} dB, mean of the left electrodes {d2[:, IX[2:]].mean():.2f} dB")
S_ = bt.fdr(bt.paired_permutation(D["sham"])[1])
fig = plt.figure(figsize=(11, 3.8), constrained_layout=True); ax = fig.subplots(1, 3, width_ratios=[1, 1, 1.1])
lim = np.abs(D["NF"].mean(0)).max(); im = scalp(ax[0], D["NF"].mean(0), q_ < 0.05, f"NF, n = {len(D['NF'])}", lim); scalp(ax[1], D["sham"].mean(0), S_ < 0.05, f"sham, n = {len(D['sham'])}", max(lim, np.abs(D["sham"].mean(0)).max()))
fig.colorbar(im, ax=ax[:2], shrink=0.7, label="gamma change, post - pre (dB)")
for j, (reg, el) in enumerate(NAMED.items()):
    ii = [names.index(c) for c in el]
    for i, g in enumerate(("NF", "sham")):
        y = D[g][:, ii].mean(1); xx = j * 2.4 + i; ax[2].plot(xx + np.linspace(-0.15, 0.15, len(y)), y, "o", color=COLOR[g], alpha=0.7, label=g if j == 0 else None); ax[2].plot([xx - 0.3, xx + 0.3], [y.mean()] * 2, color="#333", lw=2)
ax[2].axhline(0, color="#999", ls="--", lw=1); ax[2].set_xticks([0.5, 2.9], ["AFz, Fz", "C5, C3, CP5, CP3, TP7"]); ax[2].set_ylabel("gamma change per participant (dB)"); ax[2].set_title("the paper reports an increase in NF"); ax[2].legend(frameon=False)
fig.suptitle("2-back gamma power (30-45 Hz), post minus pre; black rings: FDR-corrected p < 0.05. Nose up", fontsize=10); plt.show()
''','claim:fig8-nf-gamma-increase-2back')
md('''
**Claim fig8-nf-gamma-increase-2back.** "In the neurofeedback group, gamma power (30-45 Hz) during the 2-back task increased
significantly from before to after training over the frontal midline and over left temporal-parietal areas."

Significant decreases do not count towards the claim (criterion).
''')
md('''@@R10@@''')
code('''
rows = []
for rd, cp, lab in READ[:4]:
    row, t, p, q_ = paired_row(change("NB2", rd)["sham"], lab); row["smallest uncorrected p"] = p.min(); rows.append(row)
print("Sham group, 2-back:"); print(pd.DataFrame(rows)[["reading", "n", "smallest uncorrected p", "smallest corrected p", "up<0.05", "down<0.05"]].round(4).to_string(index=False))
t, p = bt.paired_permutation(D["sham"])
print("\\nReading (a), named electrodes:"); print(pd.DataFrame({"change dB": D["sham"].mean(0)[IX], "95% half width": stats.t.ppf(0.975, 11) * D["sham"].std(0, ddof=1)[IX] / np.sqrt(12), "p": p[IX], "participants up": (D["sham"][:, IX] > 0).sum(0)}, index=ALLN).round(3).to_string())
fig, ax = plt.subplots(figsize=(6.5, 3), constrained_layout=True)
for g in COLOR:
    pp = np.sort(bt.paired_permutation(D[g])[1]); ax.plot(np.arange(1, 65), pp, "o", ms=4, color=COLOR[g], label=g)
ax.plot(np.arange(1, 65), 0.05 * np.arange(1, 65) / 64, color="#333", lw=1, ls="--", label="FDR 0.05 line")
ax.set_yscale("log"); ax.set_xlabel("electrodes, ranked by p"); ax.set_ylabel("permutation p"); ax.set_title("2-back gamma, post against pre: points below the line are significant"); ax.legend(frameon=False); plt.show()
''','claim:fig8-sham-gamma-no-change-2back')
md('''
**Claim fig8-sham-gamma-no-change-2back.** "In the sham group, gamma power during the 2-back task did not change significantly
from before to after training."
''')
md('''@@R11@@''')
code('''
seed = zlib.crc32(b"brandmeyer-2020/gamma-no-group-interaction-2back")
rows = []
for rd, cp, lab in READ:
    d = change("NB2", rd, copies=cp); res = [bt.fdr(bt.unpaired_permutation(d["NF"], d["sham"], np.random.default_rng(seed + k))[1]) for k in (0, 1000, 2000, 3000, 4000)]
    rows.append({"reading": lab, "n": f"{len(d['NF'])} and {len(d['sham'])}", "smallest corrected p": res[0].min(), "electrodes < 0.05": int((res[0] < 0.05).sum()),
                 "smallest corrected p, five seeds": f"{min(r.min() for r in res):.4f} to {max(r.min() for r in res):.4f}", "electrodes, five seeds": str([int((r < 0.05).sum()) for r in res])})
print("Group by session interaction, 20000 shuffles:"); print(pd.DataFrame(rows).round(4).to_string(index=False))
t, p = bt.unpaired_permutation(D["NF"], D["sham"], np.random.default_rng(seed)); dif = D["NF"].mean(0) - D["sham"].mean(0)
se = np.sqrt(D["NF"].var(0, ddof=1) / len(D["NF"]) + D["sham"].var(0, ddof=1) / len(D["sham"]))
print("\\nReading (a), named electrodes (NF change minus sham change):"); print(pd.DataFrame({"difference dB": dif[IX], "SE": se[IX], "p": p[IX], "corrected p": bt.fdr(p)[IX]}, index=ALLN).round(3).to_string())
print("electrodes with uncorrected p < 0.05:", int((p < 0.05).sum()), "of 64")
fig, ax = plt.subplots(figsize=(6.5, 3), constrained_layout=True)
ax.errorbar(range(7), dif[IX], 1.96 * se[IX], fmt="o", ms=7, color="#2a78d6"); ax.axhline(0, color="#999", ls="--", lw=1); ax.set_xticks(range(7), ALLN); ax.set_ylabel("NF change - sham change (dB)")
ax.set_title("2-back gamma: difference between the groups' changes, with 1.96 SE (uncorrected)"); plt.show()
''','claim:gamma-no-group-interaction-2back')
md('''
**Claim gamma-no-group-interaction-2back.** "The change in gamma power during the 2-back task did not differ significantly
between the neurofeedback and sham groups (no significant interaction)."
''')
md('''@@R12@@''')
code('''
seed = zlib.crc32(b"brandmeyer-2020/sart-localglobal-eeg-no-change")
rows = []
for task in ("SART", "LG"):
    for band in ("gamma", "theta", "alpha", "beta"):
        for rd, lab in ((("ica", "a"), "(a) whole recording"), (("ica", "b"), "(b) 0-1 s epochs"), (("noica", "a"), "(a), no component removal")):
            d = change(task, rd, band)
            for g in ("NF", "sham"):
                q_ = bt.fdr(bt.paired_permutation(d[g])[1]); rows.append(dict(task=task, band=band, reading=lab, test=g, change=d[g].mean(), min_corrected_p=q_.min(), electrodes=int((q_ < 0.05).sum()), seeds=""))
            res = [bt.fdr(bt.unpaired_permutation(d["NF"], d["sham"], np.random.default_rng(seed + k))[1]) for k in (0, 1000, 2000, 3000, 4000)]
            rows.append(dict(task=task, band=band, reading=lab, test="interaction", change=d["NF"].mean() - d["sham"].mean(), min_corrected_p=res[0].min(), electrodes=int((res[0] < 0.05).sum()),
                             seeds=f"{min(r.min() for r in res):.3f}-{max(r.min() for r in res):.3f} {[int((r < 0.05).sum()) for r in res]}"))
R = pd.DataFrame(rows)
print("Gamma, the test that decides (change: mean over electrodes, dB; electrodes: FDR-corrected p < 0.05 of 64; seeds: range of the smallest corrected p and electrodes under five seeds):")
print(R[R.band == "gamma"].round(3).to_string(index=False))
print("\\nOther bands (variant):"); print(R[R.band != "gamma"].round(3).to_string(index=False))
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True, constrained_layout=True)
for ax, task in zip(axes, ("SART", "LG")):
    d = change(task, ("ica", "a"))
    for g in COLOR:
        ax.plot(np.arange(1, 65), np.sort(bt.paired_permutation(d[g])[1]), "o", ms=4, color=COLOR[g], label=g)
    ax.plot(np.arange(1, 65), np.sort(bt.unpaired_permutation(d["NF"], d["sham"], np.random.default_rng(seed))[1]), "s", ms=3, color="#777", label="interaction")
    ax.plot(np.arange(1, 65), 0.05 * np.arange(1, 65) / 64, color="#333", lw=1, ls="--", label="FDR 0.05 line"); ax.set_yscale("log"); ax.set_xlabel("electrodes, ranked by p"); ax.set_title({"SART": "SART", "LG": "local-global"}[task])
axes[0].set_ylabel("permutation p"); axes[1].legend(frameon=False, fontsize=8); fig.suptitle("Gamma, whole recording: points below the line would be significant", fontsize=10); plt.show()
''','claim:sart-localglobal-eeg-no-change')
md('''
**Claim sart-localglobal-eeg-no-change.** "EEG activity during the SART and the local-global task showed no differences."

The paper names neither the measure nor the contrast. As the claims file sets out, the gamma test of Figure 8 decides, as an
assumption. The epochs of reading (b) are 0 to 1 s, as the paper gives no limits and some SART digits follow 1.07 s apart.
''')
md('''@@R13@@''')
md('''@@SUM@@''')
code('''print(f"runtime {(time.time() - started) / 60:.1f} minutes")''')
import json
R=json.load(open(os.environ['TMPDIR']+'/w/res.json')) if os.path.exists(os.environ['TMPDIR']+'/w/res.json') else {}
for c in cells:
    if c.source.startswith('@@'): c.source=R.get(c.source.strip('@'),'(pending)')
for i,c in enumerate(cells): c['id']=f'cell-{i:02d}'
nb.cells=cells
nf.write(nb,'entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb')
PYEOF
cat > entries/brandmeyer-2020/entry.yaml <<'E'
schema_version: 1
name: brandmeyer-2020
type: reproduction
title: Executive functioning before and after frontal midline theta neurofeedback (Brandmeyer & Delorme 2020)
description: Tests the findings of Brandmeyer and Delorme (2020) on the n-back, SART and local-global tasks with
  OpenNeuro ds004350, which holds the behaviour and 64-channel EEG of 24 participants before and after eight days of
  neurofeedback or sham feedback. It fits the paper's general linear models to reaction times and correct responses and
  compares gamma power before and after training. The training recordings are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_brandmeyer_2020.ipynb
  title: Reproducing Brandmeyer & Delorme (2020) from ds004350
  runtime_minutes: 5
helpers:
- battery.py
related:
- id: openneuro:ds004350/2.0.0
  relation: uses_data
- id: doi:10.3389/fnhum.2020.00246
  relation: reproduces
E
printf 'matplotlib\nnumpy\npandas\nscipy\n' > entries/brandmeyer-2020/requirements.in
date -u; $TMPDIR/w/v/bin/python $TMPDIR/w/build.py && python3 tools/entry.py lock entries/brandmeyer-2020 2>&1 | tail -3 && (time python3 tools/entry.py run entries/brandmeyer-2020) 2>&1 | tail -30
```

```
Fri Jan  1 14:21:30 UTC 2027
wrote brandmeyer-2020/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-brandmeyer-2020 in executed/brandmeyer-2020/.venv/share/jupyter/kernels/registry-brandmeyer-2020
pass  reproduce_brandmeyer_2020.ipynb  (156 s)

real	2m40.359s
user	3m14.625s
sys	0m39.608s
```

**Agent**

The notebook runs clean in 156 s. Dumping the outputs and plots so I can read both.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dump.py <<'E'
import nbformat,base64,os
o=os.environ['TMPDIR']+'/w/img';os.makedirs(o,exist_ok=True)
nb=nbformat.read('executed/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb',4);T=[]
for i,c in enumerate(nb.cells):
  if c.cell_type!='code': continue
  tag=(c.metadata.get('tags') or ['-'])[0].replace(':','_')
  T.append(f'##### {i} {tag}')
  for x in c.outputs:
    if x.output_type=='stream': T.append(x.text)
    elif 'image/png' in x.get('data',{}): open(f'{o}/{i:02d}_{tag}.png','wb').write(base64.b64decode(x.data['image/png']))
t='\n'.join(T);open(o+'/../out.txt','w').write(t);print(len(t))
E
python3 $TMPDIR/w/dump.py; ls $TMPDIR/w/img; head -c 24000 $TMPDIR/w/out.txt
```

```
47724
05_finding-copied-recordings.png
07_finding-trial-counts.png
08_finding-miss-label.png
14_sanity.png
16_claim_fig7-nback-rt-group-session-interaction.png
19_claim_fig7-nback-rt-means.png
22_claim_nback-2back-rt-group-difference.png
26_claim_table1-nback-correct-condition.png
29_claim_table1-nback-correct-session.png
32_claim_table1-nback-correct-response-type.png
35_claim_table1-nback-correct-no-group-effect.png
39_claim_sart-no-behavioural-change.png
42_claim_localglobal-no-behavioural-change.png
46_claim_fig8-nf-gamma-increase-2back.png
49_claim_fig8-sham-gamma-no-change-2back.png
52_claim_gamma-no-group-interaction-2back.png
55_claim_sart-localglobal-eeg-no-change.png
##### 1 -
snapshot ds004350 2.0.0: 1325 files; 240 events tables read in 6 s
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/w/out.txt | head -c 24000
```

```
0.79 (0.4553)
group:cond:ses:resp       0.62 (0.5402)              0.35 (0.7025)                0.64 (0.5256)                         0.06 (0.9461)
subject                   3.44 (0.0000)              2.86 (0.0000)                2.76 (0.0001)                         4.62 (0.0000)

Mean number correct by level and response:
resp   hit  true negative
cond                     
1     67.4          206.3
2     47.6          199.8
3     34.4          191.6

Hits plus true negatives of 280, mean over participants:
cond
1    273.7
2    247.4
3    226.1
participant sessions with 1-back > 2-back > 3-back: 38 of 46

##### 29 claim_table1-nback-correct-session
session: F(1, 238) = 4.75, p = 0.0303, partial eta2 0.020 (paper F = 8.60, p = .0037)
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/img; ../v/bin/python - <<'E'
import matplotlib.image as m,matplotlib.pyplot as plt,glob
f=sorted(glob.glob('*.png'))
for s in range(0,len(f),6):
  fig,a=plt.subplots(3,2,figsize=(18,18))
  for x in a.flat:x.axis('off')
  for x,n in zip(a.flat,f[s:s+6]): x.imshow(m.imread(n));x.set_title(n,fontsize=8)
  fig.tight_layout();fig.savefig(f'../sheet{s//6}.png',dpi=85);print(s)
E
```

```
0
6
12
Shell cwd was reset to
```

**Agent**

Numbers match my exploration. Now looking at the plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch.py <<'E'
import json
s=open('build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('clock=np.abs(ev.onset * 256 - ev["sample"] + 1).max()','clock=np.abs(ev.onset * 256 - ev["sample"]).max()')
r('largest difference of onset x 256 from sample - 1:','largest difference of onset x 256 from sample:')
r('''        rng = np.random.default_rng(0)   # horizontal jitter only
''','')
r('y = s.loc[g]; ax.plot(i + rng.uniform(-0.1, 0.1, len(y)), y,','y = s.loc[g]; ax.plot(i + np.linspace(-0.12, 0.12, len(y)), y,')
r('lim = np.abs(D["NF"].mean(0)).max(); im','lim = max(np.abs(D[g].mean(0)).max() for g in D); im')
r('f"sham, n = {len(D[\'sham\'])}", max(lim, np.abs(D["sham"].mean(0)).max()))','f"sham, n = {len(D[\'sham\'])}", lim)')
r('post against pre: points below the line are significant','post against pre\\nsignificant: every point up to the last one below the line')
r('Gamma, whole recording: points below the line would be significant','Gamma, whole recording: no point is below the line, so none is significant')
r('ax.set_title("Mean reaction time of n-back hits (participant means)")','ax.set_ylim(2.775, 2.84); ax.set_title("Mean reaction time of n-back hits (participant means)")')
open('build.py','w').write(s)
R={}
R['R1']='''**Result: not reproduced, on an assumption.** On participant means the group by session interaction is not significant,
F(1, 108) = 2.47, p = 0.119. The direction is the paper's: the NF group changes by -0.023 log10 ms and the sham group by +0.003.
The result depends on two choices the paper leaves open. With single trials as the unit the interaction is strong (F = 20.8, p
below 0.0001), but that treats the trials of a participant as independent, and the claims file ranks participant means first. With
no 1500 ms limit, participant means give p = 0.054 (mean of logs) and 0.011 (log of the mean); the second falls to p = 0.070 when
letters followed by a gap in the events table are left out. With the two copied recordings in, p = 0.115.'''
R['R2']='''**Result: partially reproduced.** Under every reading the four differences have the paper's signs: NF slower than sham before
training and faster after it, NF faster after training, sham slower. On participant means three of the four group means are within
0.0075 of the paper's (2.8165, 2.7960 and 2.8090 against 2.820, 2.799 and 2.811). The sham mean before training is 2.8060 against
2.786. No reading puts all four means within tolerance, or all four contrasts on the paper's side of 0.05. On participant
means neither group difference is significant (p = 0.27 before and after training), nor is the slowing of the sham group (p = 0.80).'''
R['R3']='''**Result: not reproduced, on an assumption.** After training the NF group is faster than the sham group in the 2-back by 0.011
log10 ms, which is not significant (p = 0.37 by the GLM's error term, 0.62 by t-test). The NF group speeds up more than the sham
group (-0.037 against -0.002), and this interaction is just short of the threshold, F(1, 20) = 4.10, p = 0.056 (0.101 with the log
of the mean). It rests on the 1500 ms limit: without it the interaction has p = 0.030 (mean of logs) or 0.084 (log of the mean), and
single trials give p = 0.013.'''
R['R4']='''**Result: reproduced.** The effect of memory load is F(2, 238) = 105.2, p below 0.0001 (paper 127.36 with 242 error degrees of
freedom; 102.2 here with the copies in, and 126.6 when the counts are also put on a common 280 letters). Mean correct responses
fall from 273.7 to 247.4 to 226.1 of about 280, and in this order in 38 of 46 participant sessions with all three levels.'''
R['R5']='''**Result: reproduced.** The session effect is F(1, 238) = 4.75, p = 0.030 (paper 8.60, p = .0037), and it is below 0.05 under every
variant. There are more correct responses after training, 13.9 more of 840 on average, and more in 18 of 22 participants. The
effect is weaker than the paper's on raw counts, where missing letters in sub-004 after training lower the count, and close to it
per 280 letters with the copies in (F = 8.38).'''
R['R6']='''**Result: reproduced.** Response type (p below 0.0001) and its interaction with memory load, F(2, 238) = 16.3, p below 0.0001
(paper 17.82), are both significant. Hits fall from 67.4 to 34.4 and true negatives from 206.3 to 191.6 from 1-back to 3-back. The F
of response type is 12146, far from the paper's 900.74, which is printed with 2 degrees of freedom for a factor of two levels. No
variant gives the paper's value.'''
R['R7']='''**Result: reproduced.** None of the eight group terms has p below 0.05; the smallest is group by response type, p = 0.066. Group by
session has F(1, 238) = 1.41, p = 0.24. With the two copied recordings in, group by response type has p = 0.037, which would make
the claim partially reproduced. Against participants as the error term, group has F(1, 22) = 0.003.'''
R['R8']='''**Result: reproduced.** Neither session nor group by session is significant for correct responses (p = 0.73 and 0.83) or for
reaction times (p = 0.31 and 0.090), and none is in the variants. The largest of these effects is the group by session interaction of
reaction time (partial eta2 0.125): the sham group is slower after training by 0.029 log10 ms and the NF group faster by 0.008. Three
participants had a slower task after training (see the findings); without them that interaction has p = 0.15.'''
R['R9']='''**Result: not reproduced.** By the paper's test on the number of correct responses, group by session is significant, F(1, 154) =
12.2, p = 0.0006, and reaction times differ between sessions, F(1, 154) = 8.89, p = 0.0033 (faster after training). The first comes
from missing trials, not from performance: sub-014 and sub-022 (NF) have short recordings before training and sub-004 (sham) after
it. For the rate of correct responses the interaction has p = 0.67, and without the four participants with missing trials the
count has p = 0.087. The reaction time difference does not come from missing trials (p = 0.0034 without those participants), but it is not
significant when participants are the unit (p = 0.16). With attended level alone the same two effects are significant (p = 0.023 and
0.042). The paper does not say how it treated the recordings with missing trials.'''
R['R10']='''**Result: not reproduced.** No electrode shows a significant increase at either threshold, in any time range, with or without
component removal, and with or without the copied recordings. Gamma power went down in the NF group: by 2.6 dB at Fz and 3.3 dB at
C5, in 8 or more of 10 participants at each named electrode. The decrease is significant at 31 of 64 electrodes (FDR-corrected p below 0.05) and covers both
named regions. With the copies in, 34 electrodes go down. It keeps its sign without the three participants whose component
maps did not fit. This attempt cannot say why the direction is the opposite of the text's; the claims file notes that the
maps of Figure 8 do not show the direction plainly.'''
R['R11']='''**Result: reproduced.** No electrode is significant in the sham group in any time range (smallest corrected p 0.99; 0.81 without
component removal). The mean changes at the named electrodes lie between -0.6 and +1.0 dB, with 95% half widths of 0.9 to 3.1 dB, so
changes of one or two dB are not excluded at most of them.'''
R['R12']='''**Result: reproduced.** No electrode is significant after correction in any time range, under any of the five seeds (smallest
corrected p 0.057 to 0.088 over ranges and seeds). This is close to the threshold: 24 of 64 electrodes have an uncorrected p below 0.05, and the
NF group's gamma falls 2.1 to 3.8 dB more than the sham group's at the named electrodes. With the two copied recordings in, as
deposited, the interaction is significant at 10 or 11 electrodes under the claim's seed.'''
R['R13']='''**Result: reproduced, on an assumption.** In gamma no electrode is significant in either task, for either group or the
interaction, in both time ranges (smallest corrected p 0.099, for the interaction in the local-global task) and under all five seeds. In theta, low
alpha and beta none is significant either after component removal. Without it, low alpha in the sham group changes at two
electrodes in the local-global task.'''
R['SUM']='''## Summary

| Claim | Outcome | Main numbers |
|---|---|---|
| fig7-nback-rt-group-session-interaction | not reproduced (assumption) | F(1, 108) = 2.47, p = 0.119; direction as in the paper |
| fig7-nback-rt-means | partially reproduced | 3 of 4 means within tolerance, 4 of 4 signs |
| nback-2back-rt-group-difference | not reproduced (assumption) | interaction p = 0.056; after training p = 0.37 |
| table1-nback-correct-condition | reproduced | F = 105.2 (paper 127.36) |
| table1-nback-correct-session | reproduced | F = 4.75, p = 0.030 (paper 8.60) |
| table1-nback-correct-response-type | reproduced | interaction F = 16.3 (paper 17.82) |
| table1-nback-correct-no-group-effect | reproduced | smallest p 0.066 |
| sart-no-behavioural-change | reproduced | smallest p 0.090 |
| localglobal-no-behavioural-change | not reproduced | group by session of counts p = 0.0006, from missing trials; session of reaction times p = 0.0033 |
| fig8-nf-gamma-increase-2back | not reproduced | gamma falls, at 31 of 64 electrodes |
| fig8-sham-gamma-no-change-2back | reproduced | no electrode |
| gamma-no-group-interaction-2back | reproduced | smallest corrected p 0.071 |
| sart-localglobal-eeg-no-change | reproduced (assumption) | no electrode |
| ten claims on the training recordings and the daily question | blocked, data missing | |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

**How the analysis differs from the paper's.** Two copied 2-back recordings are left out (the paper's error degrees of freedom, 242,
are those of 24 complete participants). The authors' components are removed by their listed scalp maps and the data covariance, without
running the ICA again; in 20 of 144 recordings the maps were missing or did not fit and only a blink component was removed. The
spectral estimate, the epochs and the permutation statistic are standard choices, as the paper does not give them.

**What was found about the dataset.** The 2-back recordings before training of sub-007 and sub-012 are those of sub-006 and sub-009.
Nine recordings have 10% or more trials missing or extra, apart from sub-024's double SART. The stored "miss" label is also on
1909 letters that were not targets. Reaction times are in seconds in two tasks and described as milliseconds. The signals are
unfiltered, where the README says they were filtered and re-referenced. The SART ran at two speeds. The training recordings are not
in the dataset.
'''
json.dump(R,open('res.json','w'))
E
python3 patch.py && v/bin/python build.py && cd - >/dev/null; date -u
python3 tools/entry.py run entries/brandmeyer-2020 2>&1 | tail -3; cp $TMPDIR/w/out.txt $TMPDIR/w/out_old.txt; python3 $TMPDIR/w/dump.py; diff $TMPDIR/w/out_old.txt $TMPDIR/w/out.txt
cd $TMPDIR/w/img; ../v/bin/python - <<'E'
import matplotlib.image as m,matplotlib.pyplot as plt,glob
f=[x for x in sorted(glob.glob('*.png')) if x[:2] in('19','39','42','46','49','55')]
fig,a=plt.subplots(3,2,figsize=(18,15))
for x,n in zip(a.flat,f): x.axis('off');x.imshow(m.imread(n))
fig.tight_layout();fig.savefig('../sheetF.png',dpi=80)
E
```

```
Fri Jan  1 14:25:18 UTC 2027


FAIL  reproduce_brandmeyer_2020.ipynb  (150 s)
47724
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls -la executed/brandmeyer-2020; python3 - <<'E'
import nbformat,glob
for p in glob.glob('executed/brandmeyer-2020/*.ipynb'):
  nb=nbformat.read(p,4);print(p)
  for i,c in enumerate(nb.cells):
    for o in c.get('outputs',[]):
      if o.output_type=='error': print(i,o.ename,o.evalue);print('\n'.join(o.traceback)[-900:])
E
```

```
total 1308
drwxr-xr-x 3 runner runner    4096 Jan  1 14:25 .
drwxr-xr-x 3 runner runner    4096 Jan  1 14:21 ..
drwxr-xr-x 5 runner runner    4096 Jan  1 14:25 .venv
-rw-r--r-- 1 runner runner 1322792 Jan  1 14:24 reproduce_brandmeyer_2020.ipynb
-rw-r--r-- 1 runner runner    3366 Jan  1 14:27 result.json
executed/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb
```

**Agent calls Bash**

```bash
python3 -c "
import json;print(json.load(open('executed/brandmeyer-2020/result.json')))" | tail -c 2500; grep -n "rng" entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb | head
```

```
dtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete\n    return future.result()\n           ~~~~~~~~~~~~~^^\n  File "executed/brandmeyer-2020/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1062, in async_execute_cell\n    await self._check_raise_for_error(cell, cell_index, exec_reply)\n  File "executed/brandmeyer-2020/.venv/lib/python3.13/site-packages/nbclient/client.py", line 918, in _check_raise_for_error\n    raise CellExecutionError.from_cell_and_msg(cell, exec_reply_content)\nnbclient.exceptions.CellExecutionError: An error occurred while executing the following cell:\n------------------\nrows = []\nfor rd, cp, lab in READ[:4]:\n    row, t, p, q_ = paired_row(change("NB2", rd)["sham"], lab); row["smallest uncorrected p"] = p.min(); rows.append(row)\nprint("Sham group, 2-back:"); print(pd.DataFrame(rows)[["reading", "n", "smallest uncorrected p", "smallest corrected p", "up<0.05", "down<0.05"]].round(4).to_string(index=False))\nt, p = bt.paired_permutation(D["sham"])\nprint("\\nReading (a), named electrodes:"); print(pd.DataFrame({"change dB": D["sham"].mean(0)[IX], "95% half width": stats.t.ppf(0.975, 11) * D["sham"].std(0, ddof=1)[IX] / np.sqrt(12), "p": p[IX], "participants up": (D["sham"][:, IX] > 0).sum(0)}, index=ALLN).round(3).to_string())\nfig, ax = plt.subplots(figsize=(6.5, 3), constrained_layout=True)\nfor g in COLOR:\n    pp = np.sort(bt.paired_permutation(D[g])[1]); ax.plot(np.arange(1, 65), pp, "o", ms=4, color=COLOR[g], label=g)\nax.plot(np.arange(1, 65), 0.05 * np.arange(1, 65) / 64, color="#333", lw=1, ls="--", label="FDR 0.05 line")\nax.set_yscale("log"); ax.set_xlabel("electrodes, ranked by p"); ax.set_ylabel("permutation p"); ax.set_title("2-back gamma, post against pre\nsignificant: every point up to the last one below the line"); ax.legend(frameon=False); plt.show()\n------------------\n\n\n  \x1b[36mCell\x1b[39m\x1b[36m \x1b[39m\x1b[32mIn[20]\x1b[39m\x1b[32m, line 11\x1b[39m\
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('build.py').read()
s=s.replace('post against pre\nsignificant: every','post against pre\\\\nsignificant: every')
s=s.replace("code('''\nrows = []\nfor rd, cp, lab in READ[:4]:","code('''\nrows = []\nfor rd, cp, lab in READ[:4]:")
s=s.replace("for i,c in enumerate(cells): c['id']","""i=1
while i<len(cells):
    if cells[i].source.startswith('**Claim ') and cells[i-1].cell_type=='code': cells[i-1],cells[i]=cells[i],cells[i-1]
    i+=1
for c in cells:
    if c.cell_type=='code': compile(c.source,'cell','exec')
for i,c in enumerate(cells): c['id']""")
open('build.py','w').write(s)
E
v/bin/python build.py && cd 
cat > entries/brandmeyer-2020/README.md <<'E'
# Brandmeyer & Delorme (2020) from OpenNeuro ds004350

Tests the findings of [Brandmeyer & Delorme (2020)](https://doi.org/10.3389/fnhum.2020.00246) that can be tested on
[OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0. It holds the behaviour and
64-channel EEG of 24 participants in three tasks (n-back, SART, local-global) before and after eight days of frontal midline
theta neurofeedback or sham feedback. The training recordings are not in it.

| Claim | Outcome |
|---|---|
| N-back reaction times change differently in the two groups | Not reproduced (rests on an assumption) |
| Mean n-back reaction times of Figure 7 | Partially reproduced |
| 2-back reaction times faster with neurofeedback than sham | Not reproduced (rests on an assumption) |
| Correct n-back responses fall with memory load | Reproduced |
| Correct n-back responses differ between sessions | Reproduced |
| Correct n-back responses depend on response type, and load acts differently on the two | Reproduced |
| No group effect on correct n-back responses | Reproduced |
| No behavioural change in the SART | Reproduced |
| No behavioural change in the local-global task | Not reproduced |
| Gamma power rises in the 2-back with neurofeedback | Not reproduced (it falls) |
| No gamma change in the sham group | Reproduced |
| No group by session interaction in gamma | Reproduced |
| No EEG change in the SART and local-global task | Reproduced (rests on an assumption) |
| Ten claims on the training recordings and the daily question | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Two recordings in the dataset are filed under two participants each: the 2-back before training of sub-007 is sub-006's, and that
of sub-012 is sub-009's. They are left out of sub-007 and sub-012 here, and every result is also given with them in.

Checks made on the data: the groups in `participants.tsv` against the authors' lists, trial counts, the n-back target and
local-global correct labels against the letters, reaction time units, sampling rate and onsets, copies among recordings, the dates
of the source files of the copied recordings, and the alignment of the evoked responses with the events. The alignment is clear in the local-global
task and in most SART recordings; in the 2-back it is not settled for each recording.

- `reproduce_brandmeyer_2020.ipynb`: the analysis, about three minutes, most of it reading the EEG.
- `battery.py`: reading the snapshot, the trials of each task, the authors' cleaning lists, the general linear model, the EEG
  measures and the permutation tests. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brandmeyer-2020-01.yaml`](../../attempts/brandmeyer-2020-01.yaml).
E
cat > $TMPDIR/w/att.py <<'E'
import yaml
NB='reproduce_brandmeyer_2020.ipynb'
def o(c,out,notes,dev=None,**k):
    d=dict(claim=c,outcome=out)
    if out=='blocked': d['blocked_by']=k.pop('by')
    else: d.update(notebook=NB,output='claim:'+c)
    d.update(k); d['notes']=' '.join(notes.split())
    if dev: d['deviations']=[' '.join(x.split()) for x in dev]
    return d
COPY='''The 2-back recordings before training of sub-007 and sub-012 are left out, as they are copies of sub-006's and sub-009's. The paper's 242
 error degrees of freedom are those of 24 complete participants.'''
LIM='''Hits answered after 1500 ms are not counted, taking the response window from the Methods (N-back Task, "If no spacebar was pressed within
 1500 ms of the stimulus presentation, a new stimulus was presented"). The paper does not say whether later responses were dropped.'''
UNIT='''Assumed that the GLM was run on one mean log reaction time per participant, condition and session, the unit Table 1 shows for correct responses
 (claims file, O1 a). The paper does not state the unit for reaction times.'''
CLEAN='''Electrodes, data segments and ICA components were removed by eye in the paper (Executive Functioning Data Processing). The authors' own lists in the
 dataset (code/sinfo_*_020717.m) are used. Components are subtracted from their listed scalp maps and the data covariance, without a new ICA. Where the maps are
 missing or do not fit the channels (20 of 144 recordings, 3 of them 2-back) only a blink component is removed.'''
SPEC='''Not given by the paper and set to standard choices, 1 s Hann windows with half overlap, 10*log10 of mean power averaged over 30-45 Hz, spherical spline
 interpolation of removed electrodes, a paired t statistic over every sign flip (1024 for 10 participants, 4096 for 12), and Benjamini-Hochberg correction over 64 electrodes.'''
FILT='''High-pass elliptic filter of order 6 at 1 Hz and average reference as in the Methods; its ripple and attenuation are not stated (0.1 and 40 dB here) and do not bear on 30-45 Hz.'''
MISS='''The eight days of training recordings (1 min baselines and six 5 min blocks a day) are not in ds004350, which holds only the three tasks of the executive
 functioning battery. The paper's data statement names ds001787, which is another study (meditation interrupted about every two minutes, PubMed 27815577). A search of
 Zenodo and the other OpenNeuro dataset of these authors found no public copy.'''
bl=['training-theta-group-difference','training-theta-session-difference','training-theta-increase-vs-sham','fig5a-nf-theta-rises-over-days','fig5a-sham-no-theta-trend','nonresponders-quarter','fig5b-responders-theta-rises','fig6-nf-spectra-pre-post','fig6-sham-spectra-no-change']
O=[o(c,'blocked',MISS if i==0 else 'Needs the training recordings, which are not in the dataset nor found elsewhere (see training-theta-group-difference).',by='data_missing') for i,c in enumerate(bl)]
O.append(o('strategy-self-report','blocked','The daily answers of the participants about their strategies are not in the dataset (participants.tsv holds only the group), nor found elsewhere.',by='data_missing'))
O+=[
o('fig7-nback-rt-group-session-interaction','not_reproduced','''On participant means (142 values) the group by session interaction has F(1, 108) = 2.47, p = 0.119. The change is -0.023 log10 ms in NF and +0.003 in sham,
 the paper's direction. Other readings, log of the mean p = 0.095; single trials F(1, 7041) = 20.8, p < 0.0001, which takes trials of a participant as independent; no 1500 ms limit p = 0.054 (mean of logs) and 0.011
 (log of the mean, 0.070 without letters followed by a gap in the events table); copied recordings in, p = 0.115. A t-test of participants' changes between groups gives p = 0.18 (10 NF, 12 sham). Question for the
 authors, was the GLM run on participant means or single trials, and were responses after 1500 ms dropped? The Results say only "GLM analyses on the n-back task reaction times", and Table 1 is for correct responses.''',[UNIT,LIM,COPY],assumed=True),
o('fig7-nback-rt-means','partially_reproduced','''Means (NF pre, NF post, sham pre, sham post) are 2.8165, 2.7960, 2.8060 and 2.8090; all but sham pre (paper 2.786) are within 0.0075. All four differences have the paper's sign under
 every reading. GLM contrasts give p = 0.27 (groups, pre), 0.27 (groups, post), 0.054 (NF) and 0.80 (sham) against the paper's .004, .04, .07 and .03; t-tests give 0.52, 0.51, 0.14 and 0.82. No reading puts all four means
 within tolerance or all four contrasts on the paper's side of 0.05 (single trials without the limit give three of four contrasts). Question for the authors, which test gives the p-values printed in Figure 7?''',
 ['The test behind the p-values of Figure 7 is not named; contrasts of the GLM and t-tests on participant means are both run.',LIM,COPY],measured=[2.8165,2.7960,2.8060,2.8090]),
o('nback-2back-rt-group-difference','not_reproduced','''(a) Group by session in the 2-back, F(1, 20) = 4.10, p = 0.056 (log of the mean p = 0.101), with a change of -0.037 log10 ms in NF and -0.002 in sham. (b) After training NF is faster by 0.011, p = 0.37 (GLM) and 0.62
 (t-test). The result rests on the 1500 ms limit; without it (a) has p = 0.030 (mean of logs; 0.040 without letters followed by a gap) and 0.084 (log of the mean). Single trials, not the unit of the criterion, give p = 0.013. Copied
 recordings in, p = 0.066. The same question for the authors as in fig7-nback-rt-group-session-interaction.''',
 ['Assumed that hits after the 1500 ms response window of the Methods (N-back Task) are not counted; the paper does not say.',COPY],assumed=True),
o('table1-nback-correct-condition','reproduced','''F(2, 238) = 105.2, p < 0.0001 (paper 127.36). Mean correct responses 273.7, 247.4 and 226.1 for 1, 2 and 3-back, in this order in 38 of 46 participant sessions. With the copied recordings in, F(2, 242) = 102.2; per
 280 letters with copies, 126.6.''',[COPY]),
o('table1-nback-correct-session','reproduced','''F(1, 238) = 4.75, p = 0.030 (paper 8.60, p = .0037). More correct responses after training, by 13.9 of 840 on average, in 18 of 22 participants. Below 0.05 under every variant; per 280 letters with the copies
 F = 8.38.''',[COPY]),
o('table1-nback-correct-response-type','reproduced','''Response type F(1, 238) = 12146, p < 0.0001; condition by response F(2, 238) = 16.3, p < 0.0001 (paper 17.82). The paper's F for response type is 900.74 with 2 degrees of freedom printed; no variant run gives it.''',[COPY]),
o('table1-nback-correct-no-group-effect','reproduced','''No group term has p < 0.05. Group p = 0.91, group by session F(1, 238) = 1.41, p = 0.24, smallest group by response p = 0.066. With the copied recordings in, as deposited, group by response has p = 0.037, which would be
 partially reproduced. Against participants as the error term group has F(1, 22) = 0.003. Mean number correct per cell, NF 122.4 to 126.6, sham 123.8 to 125.2.''',[COPY]),
o('sart-no-behavioural-change','reproduced','''Correct responses, session p = 0.73, group by session p = 0.83 (partial eta2 0.002 and 0.001). Reaction times, session p = 0.31, group by session p = 0.090 (0.046 and 0.125); sham slower by 0.029 log10 ms, NF faster by 0.008. Same
 with correct rates, without the two recordings with odd digit counts, and without the three participants whose task speed changed (p = 0.15 for the interaction).''',
 ['The factors are not listed in the paper; those of the n-back GLM are used (claims file, O4).','Files hold 300 digits (112 to 600 in three recordings) at 1.07 to 1.48 s, where the paper states 250 digits and 2 s.']),
o('localglobal-no-behavioural-change','not_reproduced','''Number correct, group by session F(1, 154) = 12.2, p = 0.0006 (partial eta2 0.074), session p = 0.30. Log reaction times, session F(1, 154) = 8.89, p = 0.0033 (0.055), group by session p = 0.068. The count effect comes from
 missing trials (sub-014 and sub-022 before training, sub-004 after); for correct rates the interaction has p = 0.67 and session p = 0.040, and without the four participants with missing trials the count has p = 0.087. The reaction time effect stays
 without them (p = 0.0034), but a participant-level test gives p = 0.16. Attended level alone gives p = 0.023 (count interaction) and 0.042 (reaction time, session). The paper does not say how recordings with missing trials were treated.''',
 ['Files hold 800 trials per recording (318 to 539 in the short ones), where the paper states 200.']),
o('fig8-nf-gamma-increase-2back','not_reproduced','''No electrode increases at FDR-corrected p < 0.01 or 0.05 under any time range, with or without component removal or the copied recordings. Gamma falls at 31 of 64 electrodes (p < 0.05), by 2.6 dB at Fz, 3.4 at AFz and 3.3 at C5;
 1 or 2 of 10 participants go up at each named electrode. At 0.01 none changes with 10 participants; with the copies in (12), 10 electrodes fall. The session labels agree with the dates of the source files looked at. Questions for the authors, is the change in Figure 8 pre minus post or
 post minus pre, which time range and spectral estimate were used, and were the two copied recordings in the analysis?''',
 [COPY,CLEAN,FILT,SPEC,'The time range is not given; the whole recording, 0 to 1.5 s epochs and correct trials are all run and agree.']),
o('fig8-sham-gamma-no-change-2back','reproduced','''No electrode is significant in any time range (smallest corrected p 0.99; 0.81 without component removal). Mean changes at the named electrodes are -0.6 to +1.0 dB, with 95% half widths of 0.9 to 3.1 dB.''',[CLEAN,FILT,SPEC,
 'The time range is not given; all three readings agree.']),
o('gamma-no-group-interaction-2back','reproduced','''No electrode is significant in any time range (smallest corrected p 0.071, 0.074 and 0.085; over five seeds 0.057 to 0.088, no electrode under any). The result is near the threshold, with 24 electrodes at uncorrected p < 0.05 and NF gamma falling
 2.1 to 3.8 dB more than sham at the named electrodes. With the copied recordings in, as deposited, 10 or 11 electrodes are significant under the claim's seed.''',[COPY,CLEAN,FILT,SPEC,'20000 shuffles of group labels on post minus pre, unpaired t.']),
o('sart-localglobal-eeg-no-change','reproduced','''Gamma, no electrode is significant in either task, for NF, sham or the interaction, in either time range or under any of five seeds (smallest corrected p 0.099, local-global interaction, 0.090 to 0.173 over seeds). In theta, low alpha and beta none
 either after component removal; without it low alpha changes at two electrodes in sham in the local-global task. Question for the authors, which EEG measure and contrast were tested in these tasks? The paper says only that differences "were absent".''',
 ['Assumed that the test is that of Figure 8 (30-45 Hz power by permutation), the only EEG test the paper describes for the battery; the paper names no measure for these tasks.',
  'Epochs of reading (b) are 0 to 1 s from the stimulus, as the paper gives no limits and SART digits can follow at 1.07 s.',CLEAN,FILT,SPEC],assumed=True)]
def f(kind,st,**k): return dict(kind=kind,statement=' '.join(st.split()),**k)
def nbk(t): return dict(notebook=NB,output='finding-'+t)
FI=[
f('metadata_error','''Two 2-back recordings before training are filed under two participants each. The file of sub-007 (ses-pre, NB2) is sub-006's recording, and that of sub-012 is sub-009's, with the same signals and events. The source BDF headers show whose they are; the
 file under sub-007 (CH) is dated 15.03.16 15:32, between sub-006's other tasks, while sub-007's session was on 12.01.16 and its own 2-back file is the 0-record "(bad)" one. Of sub-012's own 2-back recording a 77 s fragment remains in sourcedata. All four are in the neurofeedback group.''',
 severity='critical',versions=['1.0.0','1.1.1','1.1.2','2.0.0'],**nbk('copied-recordings')),
f('data_missing','''The recordings of the eight days of neurofeedback training, the main experiment of the paper, are not in the dataset, nor are the daily answers about strategies. Ten of 23 claims cannot be tested.''',severity='major',**nbk('task-differences')),
f('data_missing','''Trials are missing or extra in ten recordings, and the README does not say so. sub-012 has 318 to 320 of 800 local-global trials in both sessions, 112 SART digits and 185 3-back letters before training; sub-014 (513) and sub-022 (400) have short local-global
 recordings before training; sub-004 has 539 local-global trials and 201 2-back letters after training, with gaps; sub-024 has 600 SART digits before training, twice the usual number. They make the count of correct local-global responses differ between groups and sessions.''',severity='major',**nbk('trial-counts')),
f('metadata_error','''In the n-back events the response_type "miss" is also on the letter after a missed target. 1909 of the 4674 letters labelled miss are not targets and were correctly left unanswered. Counting misses or correct rejections from this column gives wrong numbers; the stimulus
 column and the responses give the right ones. The conversion script code/bids_script.m does this.''',severity='major',**nbk('miss-label')),
f('metadata_error','''events.json gives response_time in milliseconds for every task, but it is in seconds in the SART and local-global events. It also describes the response_type "incorrect" as a correct response.''',severity='minor',**nbk('descriptions')),
f('metadata_error','''The README says the signals were average referenced and high-pass filtered at 1 Hz, and that run 2 of the n-back of sub-11 and the SART of sub-18 in session 1 were excluded. The .set files hold unfiltered signals with offsets of thousands of microvolts, and
 both recordings are there.''',severity='minor',**nbk('descriptions')),
f('other','''The tasks in the files differ from the paper and the README. The SART has 300 digits (stated 250) about 1.08 s apart in 43 recordings and 1.48 s in 5 (stated 2 s), and its speed changed between sessions in sub-005, sub-008 and sub-022. The local-global task has 800 trials (stated 200).''',
 about='data',severity='minor',**nbk('task-differences')),
f('metadata_insufficient','''The lists of bad channels, bad segments and rejected components in code/sinfo_*_020717.m are not described anywhere, though they allow the paper's manual cleaning to be repeated. In 12 of the 144 recordings looked at the component maps have a different number of
 channels than the list leaves, and in 8 there are none.''',severity='minor'),
f('other','''The Data Availability Statement says the data are in OpenNeuro ds001787. That dataset is another study by the authors (meditation interrupted about every two minutes). ds004350 holds part of this paper's data.''',about='paper'),
f('methods_unavailable','''For the n-back reaction times the paper does not say whether the GLM was run on participant means or single trials, whether responses after 1500 ms were dropped, or which test gives the p-values of Figure 7. The group by session interaction is p = 0.119 on participant means
 and p < 0.0001 on single trials. Could the authors say which was used?'''),
f('methods_unavailable','''For the gamma analysis of Figure 8 the paper does not give the time range, the spectral estimate, the permutation statistic, or the direction of the change in the maps. Here gamma falls after training in the neurofeedback group under every reading, where the text reports an increase.
 Could the authors say what was computed, in which direction the change is shown, and whether the 2-back recordings filed under sub-007 and sub-012 were used?'''),
f('methods_unavailable','''The paper says that EEG differences in the SART and local-global tasks were absent, without naming the measure or the contrast. Could the authors say what was tested?'''),
f('paper_inconsistency','''Table 1 prints 2 degrees of freedom for response type, a factor with two levels (hit and true negative), which does not fit the table's 242 error degrees of freedom. Its F of 900.74 was not obtained under any variant here (499.5 to 15178).'''),
]
d=dict(schema_version=3,id='brandmeyer-2020-01',datasets=[dict(archive='openneuro',id='ds004350',version='2.0.0',doi='10.18112/openneuro.ds004350.v2.0.0',relation='primary')],paper='doi:10.3389/fnhum.2020.00246',date='2027-01-01',entry='brandmeyer-2020',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53147279014')),outcomes=O,findings=FI)
open('attempts/brandmeyer-2020-01.yaml','w').write(yaml.safe_dump(d,sort_keys=False,width=118,allow_unicode=True).replace("date: '2027-01-01'","date: 2027-01-01"))
E
python3 $TMPDIR/w/att.py; python3 tools/entry.py check entries/brandmeyer-2020
python3 tools/entry.py run entries/brandmeyer-2020 2>&1 | tail -3; python3 $TMPDIR/w/dump.py; diff <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out_old.txt) <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out.txt); ls $TMPDIR/w/img | tail -40
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 740, in <module>
    if c.cell_type=='code': compile(c.source,'cell','exec')
                            ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell", line 11
    ax.set_yscale("log"); ax.set_xlabel("electrodes, ranked by p"); ax.set_ylabel("permutation p"); ax.set_title("2-back gamma, post against pre
                                                                                                                 ^
SyntaxError: unterminated string literal (detected at line 11)
/bin/bash: line 15: entries/brandmeyer-2020/README.md: No such file or directory
Traceback (most recent call last):
  File "/tmp/claude-1001/w/att.py", line 95, in <module>
    open('attempts/brandmeyer-2020-01.yaml','w').write(yaml.safe_dump(d,sort_keys=False,width=118,allow_unicode=True).replace("date: '2027-01-01'","date: 2027-01-01"))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/brandmeyer-2020-01.yaml'
python3: can't open file '/tmp/claude-1001/w/tools/entry.py': [Errno 2] No such file or directory
python3: can't open file '/tmp/claude-1001/w/tools/entry.py': [Errno 2] No such file or directory
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 169, in read
    buf = fp.read()
          ^^^^^^^
[... 29 more lines not kept]
```

**Agent**

The compile check caught it before a run was wasted, but the failed `cd` meant the README wasn't written either. Checking the newline, then redoing both.

**Agent calls Bash**

```bash
cd  grep -n -A1 "post against pre" $TMPDIR/w/build.py | grep -n set_title -A1 | cut -c1-30,150-330
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py';s=open(p).read()
i=s.index('2-back gamma, post against pre');j=s.index('significant: every',i);print(repr(s[i:j]))
s=s[:i]+'2-back gamma, post against pre'+'\\'*2+'n'+s[j:];open(p,'w').write(s)
p=os.environ['TMPDIR']+'/w/att.py';s=open(p).read()
a=s.index('A search of\n');b=s.index("found no public copy.",a);s=s[:a]+'A search of Zenodo '+s[b:];open(p,'w').write(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py && python3 $TMPDIR/w/att.py && cat > entries/brandmeyer-2020/README.md <<'E'
# Brandmeyer & Delorme (2020) from OpenNeuro ds004350

Tests the findings of [Brandmeyer & Delorme (2020)](https://doi.org/10.3389/fnhum.2020.00246) that can be tested on
[OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0. It holds the behaviour and
64-channel EEG of 24 participants in three tasks (n-back, SART, local-global) before and after eight days of frontal midline
theta neurofeedback or sham feedback. The training recordings are not in it.

| Claim | Outcome |
|---|---|
| N-back reaction times change differently in the two groups | Not reproduced (rests on an assumption) |
| Mean n-back reaction times of Figure 7 | Partially reproduced |
| 2-back reaction times faster with neurofeedback than sham | Not reproduced (rests on an assumption) |
| Correct n-back responses fall with memory load | Reproduced |
| Correct n-back responses differ between sessions | Reproduced |
| Correct n-back responses depend on response type, and load acts differently on the two | Reproduced |
| No group effect on correct n-back responses | Reproduced |
| No behavioural change in the SART | Reproduced |
| No behavioural change in the local-global task | Not reproduced |
| Gamma power rises in the 2-back with neurofeedback | Not reproduced (it falls) |
| No gamma change in the sham group | Reproduced |
| No group by session interaction in gamma | Reproduced |
| No EEG change in the SART and local-global task | Reproduced (rests on an assumption) |
| Ten claims on the training recordings and the daily question | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Two recordings in the dataset are filed under two participants each: the 2-back before training of sub-007 is sub-006's, and that
of sub-012 is sub-009's. They are left out of sub-007 and sub-012 here, and the results are also given with them in.

Checks made on the data: the groups in `participants.tsv` against the authors' lists, trial counts, the n-back target and
local-global correct labels against the letters, reaction time units, sampling rate and onsets, copies among recordings, the
dates of the source files of the copied recordings, and the alignment of the evoked responses with the events. The alignment is
clear in the local-global task and in most SART recordings; in the 2-back it is not settled for each recording.

- `reproduce_brandmeyer_2020.ipynb`: the analysis, about three minutes, most of it reading the EEG.
- `battery.py`: reading the snapshot, the trials of each task, the authors' cleaning lists, the general linear model, the EEG
  measures and the permutation tests. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brandmeyer-2020-01.yaml`](../../attempts/brandmeyer-2020-01.yaml).
E
python3 tools/entry.py check entries/brandmeyer-2020 && rm -f $TMPDIR/w/img/*.png && python3 tools/entry.py run entries/brandmeyer-2020 2>&1 | tail -3; python3 $TMPDIR/w/dump.py; diff <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out_old.txt) <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out.txt)
cd $TMPDIR/w/img; ../v/bin/python - <<'E'
import matplotlib.image as m,matplotlib.pyplot as plt,glob
f=[x for x in sorted(glob.glob('*.png')) if any(k in x for k in('rt-means','sart-','localglobal-no','nf-gamma','sham-gamma'))];print(f)
fig,a=plt.subplots(3,2,figsize=(18,15))
for x in a.flat:x.axis('off')
for x,n in zip(a.flat,f): x.imshow(m.imread(n))
fig.tight_layout();fig.savefig('../sheetF.png',dpi=80)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheetF.png"
}
```

```
4:669:ax.set_yscale("log"); axignificant: every point up to the last one below the line"); ax.legend(frameon=False); plt.show()
5-670-''','claim:fig8-sham-gam
'2-back gamma, post against pre\\n'
0 error(s)
Installed kernelspec registry-brandmeyer-2020 in executed/brandmeyer-2020/.venv/share/jupyter/kernels/registry-brandmeyer-2020
pass  reproduce_brandmeyer_2020.ipynb  (158 s)
47720
37c37
< Events in time order in every table: True ; largest difference of onset x 256 from sample - 1: 1.0
---
> Events in time order in every table: True ; largest difference of onset x 256 from sample: 0.0
129c129
< 144 recordings in 108 s
---
> 144 recordings in 112 s
['20_claim_fig7-nback-rt-means.png', '40_claim_sart-no-behavioural-change.png', '43_claim_localglobal-no-behavioural-change.png', '47_claim_fig8-nf-gamma-increase-2back.png', '50_claim_fig8-sham-gamma-no-change-2back.png', '56_claim_sart-localglobal-eeg-no-change.png']
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py';s=open(p).read()
new="""code('''
# Are pre and post the right way round? Recording dates in the source BDF headers, from the 3-back of each session
from concurrent.futures import ThreadPoolExecutor
who = {s: clean[s, "pre", "NB3"]["name"] for s in range(1, 25)}
with ThreadPoolExecutor(8) as pool:
    hd = list(pool.map(lambda a: bt.bdf_header(files, f"sourcedata/{who[a[0]]}/{who[a[0]]}{a[1]}_NB3_BDFdata_Testdata-Deci.bdf")["date"], [(s, n) for s in who for n in (1, 2)]))
dates = pd.DataFrame(pd.to_datetime(hd, format="%d.%m.%y").to_numpy().reshape(24, 2), index=list(who), columns=["pre", "post"])
days = (dates.post - dates.pre).dt.days
print("Days from the pre to the post recording:", days.value_counts().to_dict(), "; participants other than 9 days:", {f"sub-{s:03d}": (str(dates.pre[s].date()), str(dates.post[s].date())) for s in days.index if days[s] != 9})
''','sanity')
md('''
The recordings labelled post were made after those labelled pre, nine days later as in the paper's schedule (Tuesday of the
first week to Thursday of the second). The one exception is sub-012, whose first session has a date from an unset computer clock.
''')
"""
a="code('''\n# Clock: events are codes"
assert s.count(a)==1; s=s.replace(a,new+a);open(p,'w').write(s)
p=os.environ['TMPDIR']+'/w/att.py';s=open(p).read()
s=s.replace("112 to 600 in three recordings","112 to 600 in four recordings").replace("The session labels agree with the dates of the source files looked at.","The pre and post labels agree with the recording dates in the source files (sub-012's first date is unset).")
open(p,'w').write(s)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py && python3 $TMPDIR/w/att.py
grep -n -i -E "—|–|\brather\b" entries/brandmeyer-2020/* attempts/brandmeyer-2020-01.yaml | cut -c1-120
python3 tools/entry.py all entries/brandmeyer-2020 2>&1 | tail -4; python3 $TMPDIR/w/dump.py; diff <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out_old.txt) <(sed 's/^##### [0-9]*/#####/' $TMPDIR/w/out.txt)
python3 tools/entry.py handover entries/brandmeyer-2020 | tail -3; git status --short; date -u
```

```
grep: entries/brandmeyer-2020/__pycache__: Is a directory
Installed kernelspec registry-brandmeyer-2020 in executed/brandmeyer-2020/.venv/share/jupyter/kernels/registry-brandmeyer-2020
0 error(s)
pass  reproduce_brandmeyer_2020.ipynb  (156 s)
47871
37c37
< Events in time order in every table: True ; largest difference of onset x 256 from sample - 1: 1.0
---
> Events in time order in every table: True ; largest difference of onset x 256 from sample: 0.0
146a147,149
> Days from the pre to the post recording: {9: 23, 1038: 1} ; participants other than 9 days: {'sub-012': ('2013-01-01', '2015-11-05')}
> 
> ##### sanity
327d329
< 
340a343
> 
wrote executed/brandmeyer-2020/handover
?? .bash_profile
?? .bashrc
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
rm -r entries/brandmeyer-2020/__pycache__; ls -la entries/brandmeyer-2020 scripts | head -20; ls executed/brandmeyer-2020/handover; python3 tools/entry.py check entries/brandmeyer-2020; git diff --stat
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 13:48 scripts

entries/brandmeyer-2020:
total 204
drwxr-xr-x   2 runner runner  4096 Jan  1 14:36 .
drwxr-xr-x 792 runner runner 32768 Jan  1 14:12 ..
-rw-r--r--   1 runner runner  2941 Jan  1 14:29 README.md
-rw-r--r--   1 runner runner 19740 Jan  1 14:21 battery.py
-rw-r--r--   1 runner runner   929 Jan  1 14:21 entry.yaml
-rw-r--r--   1 runner runner 78544 Jan  1 14:32 reproduce_brandmeyer_2020.ipynb
-rw-r--r--   1 runner runner    30 Jan  1 14:21 requirements.in
-rw-r--r--   1 runner runner 53060 Jan  1 14:21 requirements.lock.txt
battery.py
brandmeyer-2020.yaml
reproduce_brandmeyer_2020.ipynb
0 error(s)
```

**Agent**

The attempt is complete: 13 of the 23 claims are tested and 10 are blocked. The entry passes its checks, runs clean, and the handover package is built. Nothing is committed.

## 1. Outcomes

NF is the neurofeedback group.

| Claim | Outcome | Main result |
|---|---|---|
| `fig7-nback-rt-group-session-interaction` | not reproduced (assumed) | p = 0.119; direction as in the paper |
| `fig7-nback-rt-means` | partially reproduced | 3 of 4 means within tolerance, all 4 signs match |
| `nback-2back-rt-group-difference` | not reproduced (assumed) | interaction p = 0.056; groups after training p = 0.37 |
| `table1-nback-correct-condition` | reproduced | F = 105.2 (paper 127.36) |
| `table1-nback-correct-session` | reproduced | p = 0.030 |
| `table1-nback-correct-response-type` | reproduced | both effects p < 0.0001 |
| `table1-nback-correct-no-group-effect` | reproduced | smallest p = 0.066 |
| `sart-no-behavioural-change` | reproduced | smallest p = 0.090 |
| `localglobal-no-behavioural-change` | not reproduced | count interaction p = 0.0006, caused by missing trials; reaction time by session p = 0.0033 |
| `fig8-nf-gamma-increase-2back` | not reproduced | gamma falls, at 31 of 64 electrodes |
| `fig8-sham-gamma-no-change-2back` | reproduced | no electrode significant |
| `gamma-no-group-interaction-2back` | reproduced | smallest corrected p = 0.071, close to the threshold |
| `sart-localglobal-eeg-no-change` | reproduced (assumed) | no electrode significant |
| 9 training claims and `strategy-self-report` | blocked, `data_missing` | not in the dataset |

No outcome changed across the five seeds.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** two 2-back recordings from before training are filed under the wrong person. Sub-007's is sub-006's, and sub-012's is sub-009's. Checksums, signals and source-file dates show it. I left both out and also ran the affected tests with them in. With them in, `gamma-no-group-interaction-2back` would fail and `table1-nback-correct-no-group-effect` would be only partial.
- **Major:**
  - The training recordings are absent.
  - Ten recordings have missing or extra trials.
  - The "miss" label is also on 1,909 letters that were not targets.
- **Minor:**
  - Reaction-time units are wrong for two tasks.
  - The README says the signals were filtered, but they are raw.
  - The task settings differ from the paper's.
  - The authors' cleaning lists are not described.

**Assumptions**
- The reaction-time model uses one mean per participant, condition and session. Single trials give p < 0.0001.
- Responses after 1500 ms are not counted. Without that limit, the 2-back interaction has p = 0.030.
- The Figure 8 gamma test decides the SART and local-global EEG claim.

**Questions for the paper's authors** (in the record)
- What was the unit of the reaction-time model, were late responses dropped, and which test gave the Figure 7 p-values?
- What were the time range, spectral method and direction of change in Figure 8, and were the copied recordings used?
- Which EEG measure was tested in the SART and local-global tasks?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Copied recordings:** it says to count each once, but not what to do when the paper's own sample probably included them. I left them out and showed both versions.
2. **Cleaning lists in the dataset:** the claims file expected an automatic stand-in for the manual cleaning. I used the authors' lists. In 20 of 144 recordings the component maps were missing or did not fit, so only a blink component was removed.
3. **"Not reproduced" or "partially reproduced":** the protocol does not say which applies when the direction matches but the test misses significance and the criterion defines only "reproduced". I chose not reproduced.
4. **Claims of absence:** the local-global count effect comes from missing trials. I followed the rule to judge on the paper's test as written and showed the cleaner tests as variants.
5. **File ids in the header:** 388 files are too many to list, so the notebook prints one hash over all of them and the ids of four key files.
6. **Number of permutations:** the criterion asks for at least 2,000, but 10 participants allow only 1,024 sign flips. I ran all of them.
7. **Clock check:** it is clear for the local-global task and most SART recordings, but not for each 2-back recording. The whole-recording gamma measure does not depend on event times.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 2.6 minutes, and the work finished at 14:36 UTC.
- **Failed run:** one full run failed on a typo in a plot title, which I fixed.
- **Search for the training data:** OpenNeuro's text search returned nothing usable. I checked only ds001787 (the dataset the paper names, which is a different study) and Zenodo.

## End of run

55 turns, 28 minutes, $6.07 at API prices, result: success.
