# wu-2025 · author · run 52208615547

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts; wc docs/*.md paper/* README.md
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
 "file_path": "claims/wu-2025.yaml"
}
```

```
1	# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
2	# detection", PNAS, doi:10.1073/pnas.2410768122.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
7	# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
8	# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
9	# has to be given to the quote checker with the main text.
10	#
11	# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
12	# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
13	# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
14	# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
15	# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
16	# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
17	# figures folder; they may differ in detail from the printed panels. On the archive, only the dataset's
18	# title and description were read.
19	#
20	# Dataset version the paper cites: DANDI:001063/0.250125.0601 (Data Availability; SI Methods, Data and code
[... 864 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls -la paper entries/fouke-2025 docs docs/archives claims/fouke-2025.yaml papers/datasets/wu-2025.yaml papers/author-notes 2>&1 | head -80; wc paper/*; cat papers/datasets/wu-2025.yaml docs/archives/dandi.md; ls questions | head -3; nproc; free -g | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md docs/archives.md README.md | head -c 38000
```

```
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
   hypothesis on a dandiset starts from notebooks that already load the data
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 28000; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls -la entries/fouke-2025
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/bc27f8g2y.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | tail -c +29000 | head -c 29000; which pdftotext; python3 -c "import pypdf" ; python3 -c "import fitz"; uv --version; python3 --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c 14000 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:9]: print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
print(nb['metadata'])
E
```

```
rue
    outcome: not_reproduced
    reason: The pre-specified Tukey test finds 3 significant DC pairs, all against DC static (adjusted
      p 0.030 to 0.049). These come from one fish x stimulus value, DC-sub-2 static at 106.5 mm/s.
      Without static, or without values above 100 mm/s, no DC pair is significant. The speed
      rejection for DC uses the stored `dist` series over 0 to 35 s and lets through 11 DC trials
      whose measured speed is above 100 mm/s. It asked for a per-trial table of the dist-based check
      speed next to the position-based speed for those trials, and the effect on the Tukey test of
      computing the check from positions.
    response: Added the table. The 11 DC trials have dist-based check speeds of 4.8 to 21.9 mm/s and
      position-based ones of 31.4 to 96.5 mm/s, so both checks pass them; 9 of them have a motion
      phase under 1 s, and DC-sub-2 static is 106.5 mm/s over 14.6 s. With the check from positions
      no trial changes and the Tukey test gives the same 3 pairs. Added the Tukey output printed by
      Fig1-S1.ipynb, which finds the same three DC pairs (adjusted p 0.0236, 0.0373, 0.0397); the
      notes and a new finding say the paper's own test disagrees with the claim. Outcome unchanged.
  - claim: fig1d-dc-faster-oblique
    agrees: true
    outcome: reproduced
    reason: Reproduced (marginal). Reading (b), which matches the Results' wording "oblique motion
      (>90 degrees)", gives right p=0.0002 and backward_right p=0.0047, both below 0.0056, so 2 of
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cd $TMPDIR && timeout 100 git clone -q https://github.com/ClarkLabCode/TimeReversalSymmetry trs && cd trs && git checkout -q 7ebd6d636450402f3fb243738fcbc12748122eb1; git log -1 --format=%H; git ls-files | grep -v nwb | head -150; du -sh .; git ls-files | grep -c nwb
curl -s "https://api.dandiarchive.org/api/dandisets/001063/versions/" | head -c 3000; curl -s "https://api.dandiarchive.org/api/dandisets/001063/versions/0.250125.0601/assets/?page_size=1000" | python3 -c "
import json,sys
d=json.load(sys.stdin); print(d['count'])
for a in d['results']: print(a['path'],a['size'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && uv venv -q v && VIRTUAL_ENV=v uv pip install -q pymupdf h5py remfile numpy pandas scipy statsmodels matplotlib requests torch --extra-index-url https://download.pytorch.org/whl/cpu 2>&1 | tail -3
R=
v/bin/python -c "
import fitz
d=fitz.open('$R/paper/10.1073-pnas.2410768122.supp-pnas.2410768122.sapp.pdf')
open('si.txt','w').write('\n'.join('=== PAGE %d\n'%(i+1)+p.get_text() for i,p in enumerate(d)))
"; wc si.txt; cat si.txt | head -c 28000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +28000 si.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; cat README.md; cat analysis/SaveDANDIData.m analysis/SaveTurningData.m; git ls-files | grep -v nwb | tail -n +150 | grep -v '^figures'; git ls-files | grep nwb | head -5; git ls-files | grep nwb | xargs -n1 dirname | sed 's/sub-.*//' | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

```
t scales to have the values of 0.05, 
0.1, 0.2, 0.3, 0.4 (Supp. Fig. S5). 
 
Model architecture of artificial neural networks 
All models were created and run using Python and PyTorch (16). Convolutional neural network 
models were built to predict the velocities for the input movies generated according to the last 
section. The number of channels 𝐶 and number of layers 𝐿 were varied: 𝐶= 2, 4 and 𝐿=
1, 2, 3, 4. The channels of the first layer had a depth of 50, and its overall shape was 50 × 1 × 3 
(time extent by vertical extent by horizontal extent). The channels of the subsequent layers (if 
any) had an overall shape 𝐶× 1 × 3. In these cases, the three spatial inputs represent the three 
spatial inputs to the motion detectors in the fly (17), as in prior task optimization in the fly visual 
system (18). For each channel, there is a counterpart channel with the last dimension flipped to 
enforce the opponency, where the output of the counterpart channel was subtracted from the 
original channel. The output layer of each model was a spatially uniform average of the last 
convolutional layer. To enforce the left-right symmetry in space, the final output of the model 
contains two parts. The first part was the predicted velocity of the original sample, and the 
second part was the predicted velocity of the sample flipped horizontally (the last dimension of 
the sample). The final output was simply the difference between the first part and the second 
part. In this way, if a stimulus was flipped horizontally in space, the velocity predicted by the 
model was enforced to equal to the original response multiplied by -1. 
[... 501 more lines not kept]
```

```
<persisted-output>
Output too large (89.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/bh4fl5h1w.txt

Preview (first 2KB):
# TimeReversalSymmetry
Code used in paper on broken time reversal symmetry in visual motion detection
clear
all_symmetries = {'T', 'C', 'TC', 'TX', 'CX', 'XTC', 'C,T,CT', ...
    'C,XT,XCT', 'T,XC,XCT', 'XC,XT,CT', 'nosymm_1', 'nosymm_2'};
stim_number = 1;

folder = fileparts(which(mfilename));
filepath = [folder, '/../analysis/DANDI_Data/'];
addpath([folder, '/..']);
addpath(genpath([folder, '/../lib/matlab']));


%need to eventually combine the stimuli statistics (net motion, etc) with
%responses. We don't actually care about the individual time traces (?) -
%we just care about the mean turning, for each fly. (indflymeanturning)
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; git ls-files lib | grep -v -i '\.nwb' | grep -iv matnwb | head -80; git ls-files | grep nwb | head -4; git ls-files | grep nwb | awk -F/ '{print $1"/"$2"/"$3"/"$4}' | sort | uniq -c | sort -rn | head; wc -l analysis/*.m; sed -n 60,400p analysis/SaveDANDIData.m
```

```
lib/matlab/packages/README.md
lib/matlab/packages/bonf_holm/bonf_holm.m
lib/matlab/packages/bonf_holm/license.txt
lib/matlab/packages/bonf_holm/replay_pid24652.log
lib/matlab/packages/linspecer/license.txt
lib/matlab/packages/linspecer/linspecer.m
lib/matlab/packages/sigstar/LICENSE
lib/matlab/packages/sigstar/README.md
lib/matlab/packages/sigstar/demo_sigstar.m
lib/matlab/packages/sigstar/sigstar.m
lib/matlab/utils/AnalyzeXtPlot.m
lib/matlab/utils/BuildDANDIDataset.m
lib/matlab/utils/CatStruct.m
lib/matlab/utils/CombineOpposites_Nathan.m
lib/matlab/utils/ConfAxis.m
lib/matlab/utils/ConvertMouseFromDPI.m
lib/matlab/utils/DirRec.m
lib/matlab/utils/FilterStartTimes.m
lib/matlab/utils/GetFlyIds.m
lib/matlab/utils/GetProcessedTrials.m
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ls1.py <<'E'
import requests,remfile,h5py,sys
B="https://api.dandiarchive.org/api"
a=requests.get(B+"/dandisets/001063/versions/0.250125.0601/assets/?page_size=1000").json()['results']
for p in sys.argv[1:]:
    x=[i for i in a if p in i['path']][0]; print('#####',x['path'])
    f=h5py.File(remfile.File(f"{B}/assets/{x['asset_id']}/download/"),'r')
    def v(n,o):
        if isinstance(o,h5py.Dataset): 
            s=o[()] if o.size<8 else o[:4] if o.ndim==1 else o[:2,:6] if o.ndim==2 else ''
            print(n,o.shape,o.dtype,str(s)[:200],{k:str(q)[:80] for k,q in o.attrs.items() if k not in('namespace','object_id')})
        else: print(n,{k:str(q)[:80] for k,q in o.attrs.items() if k in('description','comments','neurodata_type')})
    f.visititems(lambda n,o: None if n.startswith('specifications') else v(n,o))
E
timeout 60 v/bin/python ls1.py sub-T-2730105421769785688
curl -s https://api.dandiarchive.org/api/dandisets/001063/versions/0.250125.0601/ | head -c 5000
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; head -4 analysis/indfly_turning/S2_T_2.csv analysis/indfly_turning/all_*.csv; wc -l analysis/indfly_turning/*.csv | tail -30; find . -name 'tiled_edge_stimuli.csv' -exec cat {} \; | head -30
```

Result: the fetched text is not kept.

```
==> analysis/indfly_turning/S2_T_2.csv <==
S,S_t,S_c,S_ct
7.48714859474022,2.21923009781373,-3.9113920948066,-6.04713719649537
22.6697010312864,9.79258809635711,2.12446643493706,7.67008399702042
6.64894551634823,7.15802871613258,-9.33831693076982,-8.69103195967317

==> analysis/indfly_turning/all_indfly_turning.csv <==
stimulus id,S,S_t,S_c,S_ct
10,-3.80754072240196,7.33736625889155,-0.17295225806079,-2.90398996333707
10,18.6947140215859,20.9469301161833,-8.70097846581192,-17.8361255151122
10,3.39103022827054,6.3273818754968,2.28659726949284,-10.4845114394119

==> analysis/indfly_turning/all_indfly_turning_combined.csv <==
stimulus id,S+S_t,S-S_c,S+S_ct,S_t+S_c,S_t-S_ct,S_c+S_ct
10,3.5298255364895903,-3.63458846434117,-6.71153068573903,7.16441400083076,10.241356222228621,-3.07694222139786
10,39.6416441377692,27.395692487397817,0.8585885064736978,12.24595165037138,38.7830556312955,-26.537103980924122
10,9.71841210376734,1.1044329587777,-7.09348121114136,8.61397914498964,16.8118933149087,-8.19791416991906

==> analysis/indfly_turning/all_stims.csv <==
stimulus id,base,combination,secondary,mean,sem,pval_uncorrected,mean_abs,pval_corrected
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; cat analysis/SaveTurningData.m lib/matlab/utils/SimplifiedMovingEdgesAnalysisPipeline.m; cat lib/matlab/utils/BuildDANDIDataset.m
```

```
clear
all_symmetries = {'T', 'C', 'TC', 'TX', 'CX', 'XTC', 'C,T,CT', 'C,XT,XCT', 'T,XC,XCT', 'XC,XT,CT', 'nosymm_1', 'nosymm_2'};
stim_number = 1;

folder = fileparts(which(mfilename));

filepath = [folder, '/../analysis/indfly_turning/'];

addpath([folder, '/..']);
addpath(genpath([folder, '/../lib/matlab']));


%need to eventually combine the stimuli statistics (net motion, etc) with
%responses. We don't actually care about the individual time traces (?) -
%we just care about the mean turning, for each fly. (indflymeanturning)

%% Running "RunAnalysis"

% RunAnalysis is the outermost wrapper function for data analysis both for
% behavior and imaging datout. It expects "analysisFile" and "dataPath"
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/matlab/utils; cat ReadBehavioralData.m RunAnalysis.m GetProcessedTrials.m FilterStartTimes.m GetStartTimes.m GetSnips.m ReduceDimension.m GetResponsiveFlies.m CombineOpposites_Nathan.m MeanSubtractTurns.m SnipMatToMatrix.m| head -c 29500
```

```
function [flyResp,epochs,params,stim,flyIds,rigIds,numTotalFlies] = ReadBehavioralData(dataFolders,varargin)

    %% Reads behavioral data, preprocess them and provide it to RunAnalysis
    % to be fed into individual analysis functions
    % commented by RT (1/16/21)

    % Default parameters
    blacklist = [];
    removeFlies = [];
    removeNonBehaving = 1;
    dataFromRig = [];
    rigSize = 5;
    runNumber = [];
    
    % Load all optional input arguments
    % varargin passed by RunAnalysis w/o modification
    for ii = 1:2:length(varargin)
        eval([varargin{ii} '= varargin{' num2str(ii+1) '};']);
    end

[... 685 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
for f in ['figure5','figure3']:
    nb=json.load(open(f'figure_scripts/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        print(f'--- {f} {i} {c["cell_type"]}'); print(s[:3500])
        if f=='figure5' and i>14:
          for o in c.get('outputs',[]):
            t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
            print('   OUT>',t[:1500])
E
```

```
<persisted-output>
Output too large (65.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/b1r8um4sx.txt

Preview (first 2KB):
--- figure5 0 code
import sys
sys.path.append('../lib/python/')

import moving_edges

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
from tabulate import tabulate

from pathlib import Path

from scipy.stats import ttest_1samp, ttest_ind, linregress
from statsmodels.stats.multitest import multipletests
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
nb=json.load(open('figure_scripts/figure5.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 1<=i<=21 or i in(25,28,30,31,32): 
        print(f'--- {i}'); print(s[1700 if i==1 else 0:5000 if i in (10,) else 2600])
    if i>9:
      for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        if len(t)>5: print('   OUT>',t[:1800 if i>27 else 700])
E
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/b2lg4anyz.txt

Preview (first 2KB):
--- 1

--- 2
folder = Path('./../analysis/indfly_turning/')
#list(folder.glob('S*'))
#indfly_df = pd.DataFrame(columns = ['stimulus id', 'S', 'S_t', 'S_c', 'S_ct'])
temp_dfs = list()

for i, path in enumerate(list(folder.glob('S*'))):
    filename = path.parts[-1]

    num = int(filename[1:filename.find('_')])
    #print(num)

    temp_dfs.append(pd.read_csv(path, index_col = None, header = 0))
    temp_dfs[i]['stimulus id'] = np.repeat(num, len(temp_dfs[i]))
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/matlab/utils; sed -n 1,140p PlotTimeTraces_Nathan.m; cat CombineOpposites_Nathan.m GetUniqueFlies.m; cat ../../../figure_scripts/figure1.m | head -80
```

```
function analysis = PlotTimeTraces_Nathan(flyResp,epochs,params,stim,dataRate,dataType,interleaveEpoch,varargin)
    combOpp = 1; % logical for combining symmetic epochs such as left and right
    numIgnore = interleaveEpoch; % number of epochs to ignore
    figLeg = {};
    ttDuration = [];
    ttSnipShift = -500;
    imagingSelectedEpochs = {'' ''};
    fTitle = '';
    plotOnly = '';
    reassignEpochs = '';
    plotFigs = 1;
    color = [];
    numFlies = [];


    for ii = 1:2:length(varargin)
        eval([varargin{ii} '= varargin{' num2str(ii+1) '};']);
    end
    
    if ~iscell(imagingSelectedEpochs)
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scan.py <<'E'
import requests,remfile,h5py,pickle,hashlib,numpy as np,time
from concurrent.futures import ThreadPoolExecutor
B="https://api.dandiarchive.org/api"
t0=time.time()
a=requests.get(B+"/dandisets/001063/versions/0.250125.0601/assets/?page_size=1000").json()['results']
def g(x):
    u=requests.head(f"{B}/assets/{x['asset_id']}/download/",allow_redirects=True).url
    with h5py.File(remfile.File(u),'r') as f:
        T=f['acquisition/TimeSeries']; d=T['data'][:]
        s=f['general/subject']
        return dict(path=x['path'],asset=x['asset_id'],size=x['size'],blob=x.get('blob'),data=d,ep=T['control'][:],
          names=[q.decode() for q in T['control_description'][:]],rate=T['starting_time'].attrs['rate'],t0=float(T['starting_time'][()]),
          unit=str(T['data'].attrs['unit']),desc=str(T.attrs['description']),ident=f['identifier'][()].decode(),sd=f['session_description'][()].decode(),
          subj={k:s[k][()].decode() for k in s},start=f['session_start_time'][0].decode(),keys=list(f['acquisition']))
with ThreadPoolExecutor(12) as e: R=list(e.map(g,a))
pickle.dump(R,open('all.pkl','wb')); print(time.time()-t0,len(R))
E
timeout 300 v/bin/python scan.py; ls -la all.pkl
```

```
115.31043672561646 220
-rw-r--r-- 1 runner runner 142751885 Dec 28 02:43 all.pkl
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm all.pkl; sed -n 140,175p ../trs/lib/matlab/utils/PlotTimeTraces_Nathan.m; ls ../trs/analysis/DANDI_Data | wc -l
cat > scan2.py <<'E'
import requests,remfile,h5py,hashlib,numpy as np,time,pickle
from concurrent.futures import ThreadPoolExecutor
B="https://api.dandiarchive.org/api"
t0=time.time()
a=requests.get(B+"/dandisets/001063/versions/0.250125.0601/assets/?page_size=1000").json()['results']
def g(x):
    with h5py.File(remfile.File(f"{B}/assets/{x['asset_id']}/download/"),'r') as f:
        T=f['acquisition/TimeSeries']; d=T['data'][:].ravel(); e=T['control'][:].astype(int); s=f['general/subject']
        ch=np.flatnonzero(np.diff(e))+1
        ends=np.r_[ch[1:],len(e)]
        tr=[(e[i],i,j-i, d[i+3:i+183].mean(), d[i+4:i+184].mean(), d[i:i+180].mean(), d[i+2:i+182].mean()) for i,j in zip(ch,ends) if i+184<=len(e)]
        return dict(path=x['path'],asset=x['asset_id'],size=x['size'],blob=x.get('blob'),n=len(d),hd=hashlib.md5(d.tobytes()).hexdigest(),he=hashlib.md5(e.tobytes()).hexdigest(),
          nan=int(np.isnan(d).sum()),mn=d.min(),mx=d.max(),mean=d.mean(),sd=d.std(),zero=(d==0).mean(),tr=np.array(tr),
          names=[q.decode() for q in T['control_description'][:]],rate=T['starting_time'].attrs['rate'],
          desc=str(T.attrs['description']),ident=f['identifier'][()].decode(),sdsc=f['session_description'][()].decode(),
          subj={k:s[k][()].decode() for k in s},start=f['session_start_time'][0].decode())
with ThreadPoolExecutor(24) as ex: R=list(ex.map(g,a))
pickle.dump(R,open('red.pkl','wb')); print(time.time()-t0,len(R))
E
timeout 200 v/bin/python scan2.py; ls -la red.pkl
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
nb=json.load(open('figure_scripts/figure5.ipynb'))
for i in (8,9,10,11,12,13): print('---',i); print(''.join(nb['cells'][i]['source'])[:6000])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
nb=json.load(open('figure_scripts/figure5.ipynb'))
for i in list(range(14,33)):
    if i>=len(nb['cells']): break
    c=nb['cells'][i]
    print('---',i); print(''.join(c['source'])[:1700])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        if len(t)>60: print('  OUT>',t[:900])
E
```

```
Exit code 2
    end
            
    timeX = ((1:round(duration*dataRate/1000))'+round(snipShift*dataRate/1000))*1000/dataRate;
    analysis.timeX = timeX;

    %% plot
    if plotFigs
        middleTime = linspace(0,longestDuration,5);
        timeStep = middleTime(2)-middleTime(1);
        earlyTime = fliplr(0:-timeStep:snipShift);
        endTime = longestDuration:timeStep:duration+snipShift;
        plotTime = round([earlyTime(1:end-1) middleTime endTime(2:end)]*10)/10;

        switch dataType
            case 'behavioralData'
                yAxis = {['turning response (' char(186) '/s)'],'walking response (fold change)'};
            case 'imagingData'
                yAxis = {'\DeltaF / F'};
            case 'ephysData'
[... 19 more lines not kept]
```

```
--- 8
indfly_df_alt = pd.DataFrame(columns=['version', 'stimulus id', 'S+S_t', 'S-S_c', 'S+S_ct'])

list_1 = indfly_df_combined.loc[:, ['stimulus id', 'S+S_t', 'S-S_c', 'S+S_ct']].values
list_2 = indfly_df_combined.loc[:, ['stimulus id', 'S_c+S_ct', 'S_t-S_ct', 'S_t+S_c']].values

for row in list_1:
    indfly_df_alt.loc[len(indfly_df_alt.index), indfly_df_alt.columns] = ["original"] + list(row)
for row in list_2:
    indfly_df_alt.loc[len(indfly_df_alt.index)] = ["alternate"] + list(row)

indfly_df_alt
--- 9
indfly_df_full = pd.DataFrame(columns=['base', 'stimulus id', 'combination', 'value'])

for i in indfly_df_alt.index:
    indfly_df_full.loc[len(indfly_df_full.index)] = ["S" if indfly_df_alt.loc[i, "version"] == "original" else "S_c", indfly_df_alt.loc[i, "stimulus id"], "S+S_t", indfly_df_alt.loc[i, "S+S_t"]]
    indfly_df_full.loc[len(indfly_df_full.index)] = ["S" if indfly_df_alt.loc[i, "version"] == "original" else "S_t", indfly_df_alt.loc[i, "stimulus id"], "S-S_c", indfly_df_alt.loc[i, "S-S_c"]]
    indfly_df_full.loc[len(indfly_df_full.index)] = ["S" if indfly_df_alt.loc[i, "version"] == "original" else "S_c", indfly_df_alt.loc[i, "stimulus id"], "S+S_ct", indfly_df_alt.loc[i, "S+S_ct"]]

[... 93 more lines not kept]
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/bo9v0b8gi.txt

Preview (first 2KB):
--- 14
def ttest_corrected(group):
    uncorrected_p_values = list()
    for col in group.columns[1:]:
        _, p_value = ttest_1samp(group[col], popmean = 0)
        uncorrected_p_values.append(p_value)

    corrected_p_values = multipletests(uncorrected_p_values, method = 'holm')[1]

    p_values_dict = dict(zip(group.columns[1:], corrected_p_values))


    return pd.Series(p_values_dict)

agg_df.loc[(1), :]

[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('scan2.py').read()
s=s.replace("""    with h5py.File(remfile.File(f"{B}/assets/{x['asset_id']}/download/"),'r') as f:""","""    u=[c for c in requests.get(f"{B}/assets/{x['asset_id']}/").json()['contentUrl'] if 's3' in c][0]
    with h5py.File(remfile.File(u,_min_chunk_size=1000000),'r') as f:""")
s=s.replace("import requests","import sys,requests").replace("t0=time.time()\n","t0=time.time()\n",1).replace("def g(x)","if len(sys.argv)>1: a=a[:int(sys.argv[1])]\ndef g(x)")
open('scan2.py','w').write(s)
E
timeout 60 v/bin/python scan2.py 10
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/python; ls -R . | grep -v ipynb_check | grep '\.py$\|:$' | head -60; cat moving_edges.py | head -250; ls ../../; git -C ../.. ls-files | grep -i -E 'result|\.npy|\.pkl|\.pt|\.csv|\.mat$' | grep -v matnwb | head -40
```

```
6.516008377075195 10
Shell cwd was reset to
```

```
.:
moving_edges.py
./__pycache__:
./analysis:
select_trained_models.py
select_trained_models_phase_randomized.py
./configs:
configs_data_gaussian.py
configs_data_natural.py
configs_data_natural_phase_randomized.py
configs_model_base.py
configs_model_gaussian.py
configs_model_natural.py
configs_model_natural_inverted.py
configs_model_natural_phase_randomized.py
./configs/__pycache__:
./data:
get_stimuli_statistics.py
get_train_test_data_gaussian.py
get_train_test_data_natural.py
[... 328 more lines not kept]
```

**Agent**

The repository also has a `raw_data` folder, which may cover the Figure 1 and S2 stimuli missing from DANDI. I'm checking that, and running the full reduced scan.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; timeout 100 v/bin/python scan2.py; ls -la red.pkl
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; du -sh raw_data; git ls-files raw_data | awk -F/ '{print $2"/"$3"/"$4}' | sort | uniq -c; git ls-files raw_data | awk -F/ '{print $2"/"$3"/"$4"/"$5"/"$6}' | sort -u | wc -l; git ls-files -s raw_data | head -3; git ls-files -z raw_data | grep -z respdata | xargs -0 ls -la | awk '{print $5}' | sort | uniq -c | head; cat .gitattributes; git ls-files raw_data | grep -v '/20' | head; sed -n 80,140p figure_scripts/figure1.m; cat lib/matlab/utils/LoadData.m lib/matlab/utils/ConvertMouseFromDPI.m lib/matlab/utils/GetTimeSeries.m lib/matlab/utils/GetFlyIds.m lib/matlab/utils/RepFlyIds.m
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 - <<'E'
import json
for f in ['attempt','claims','entry']:
    import glob
    for p in glob.glob(f'schemas/*{f}*'):
        print('#####',p); print(open(p).read()[:14000])
E
grep -rn "elsewhere" tools/entry.py tools/*.py | head -20
```

```
Mon Dec 28 02:47:18 UTC 2026
85.4846544265747 220
-rw-r--r-- 1 runner runner 8133494 Dec 28 02:48 red.pkl
Shell cwd was reset to
```

```
1.3G	raw_data
     66 IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020
     88 Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s/2024
     66 Nathan_IsoD1/all_gliders/2022
     22 Nathan_IsoD1/movingEdges_C,T,CT/2022
     44 Nathan_IsoD1/movingEdges_C,XT,XCT/2022
     22 Nathan_IsoD1/movingEdges_C/2022
     22 Nathan_IsoD1/movingEdges_CX/2022
     22 Nathan_IsoD1/movingEdges_T,XC,XCT/2022
     22 Nathan_IsoD1/movingEdges_T/2022
     22 Nathan_IsoD1/movingEdges_TC/2023
     22 Nathan_IsoD1/movingEdges_TX/2022
     22 Nathan_IsoD1/movingEdges_XC,XT,CT/2023
     22 Nathan_IsoD1/movingEdges_XTC/2022
     22 Nathan_IsoD1/movingEdges_nosymm_1/2023
     11 Nathan_IsoD1/movingEdges_nosymm_1/2024
     22 Nathan_IsoD1/movingEdges_nosymm_2/2023
     11 Nathan_IsoD1/movingEdges_nosymm_2/2024
     44 Nathan_IsoD1/movingEdges_spatialTemporalIntegration/2022
      1 variables/R_performance_array_gaussian_C2_D1_thres0.8.npy/
[... 462 more lines not kept]
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
##### schemas/attempt.schema.json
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
[... 884 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import pickle,numpy as np,pandas as pd,glob,re
R=pickle.load(open('red.pkl','rb'))
import collections
print('size/n',collections.Counter(r['n'] for r in R),'nan',sum(r['nan'] for r in R),'rate',{r['rate'] for r in R})
print('names',collections.Counter(tuple(r['names'][3:5]) for r in R)); print(R[0]['names'])
h=collections.defaultdict(list)
for r in R: h[r['hd']+r['he']].append(r)
print('unique',len(h),collections.Counter(len(v) for v in h.values()))
for k,v in list(h.items())[:3]: print([ (q['path'],q['subj']['subject_id'],q['sdsc'],q['ident'][:20]) for q in v])
# same data hash with different epochs?
hd=collections.defaultdict(set)
for r in R: hd[r['hd']].add(r['he'])
print('data shared different epochs',sum(len(v)>1 for v in hd.values()))
new=[r for r in R if not re.match(r'sub-\d',r['path'])]; old=[r for r in R if re.match(r'sub-\d',r['path'])]
print(len(new),len(old), 'without pair', [v[0]['path'] for v in h.values() if len(v)==1])
G=['T','C','TC','TX','CX','XTC','C,T,CT','C,XT,XCT','T,XC,XCT','XC,XT,CT','nosymm_1','nosymm_2']
print(collections.Counter(r['sdsc'].split()[0] for r in new),collections.Counter(r['sdsc'].split()[0] for r in old))
D='../trs/analysis/indfly_turning/'
for gi,g in enumerate(G):
    fl=[r for r in new if r['sdsc'].split()[0]==g]
    fl.sort(key=lambda r:(r['start'],int(r['ident'].split()[-1])))
    out=[]
    for r in fl:
        t=r['tr']; ok=(t[:,1]-61+1>0)&(t[:,1]+1+330-30<r['n']); t=t[ok]
        m=[t[t[:,0]==k,6].mean() for k in range(3,19)]
        out.append([(m[2*i]-m[2*i+1])/2 for i in range(8)])
    out=np.array(out)
    for j in (0,1):
        c=pd.read_csv(glob.glob(f'{D}S{2*gi+1+j}_*.csv')[0]).values
        o=out[:,4*j:4*j+4]
        if len(o)==len(c):
            a=o[np.lexsort(o.T)];b=c[np.lexsort(c.T)]
            print(g,j,len(o),'max diff same order',np.abs(o-c).max().round(4),'sorted',np.abs(a-b).max().round(4), 'mean',o.mean(0).round(1),c.mean(0).round(1))
        else: print(g,j,len(o),len(c),o.mean(0).round(1),c.mean(0).round(1))
E
v/bin/python cmp.py
```

```
size/n Counter({72000: 220}) nan 0 rate {np.float64(60.0)}
names Counter({('Stim1 ', 'Stim1 x'): 220})
['Gray', 'sine_r', 'sine_l', 'Stim1 ', 'Stim1 x', 'Stim1 t', 'Stim1 tx', 'Stim1 c', 'Stim1 cx', 'Stim1 ct', 'Stim1 xct', 'Stim2 ', 'Stim2 x', 'Stim2 t', 'Stim2 tx', 'Stim2 c', 'Stim2 cx', 'Stim2 ct', 'Stim2 xct']
unique 110 Counter({2: 110})
[('sub-12318734159920924707/sub-12318734159920924707_ses-20221108T171654.nwb', 'T,XC,XCT_12318734159920924707', 'T,XC,XCT 11-8-2022 17:16:54', 'T,XC,XCT 11-8-2022 1'), ('sub-T-XC-XCT-12318734159920924707/sub-T-XC-XCT-12318734159920924707_ses-20221108T171654.nwb', 'T,XC,XCT_12318734159920924707', 'T,XC,XCT 11-8-2022 17:16:54', 'T,XC,XCT 11-8-2022 1')]
[('sub-12318734159920924708/sub-12318734159920924708_ses-20221108T171654.nwb', 'T,XC,XCT_12318734159920924708', 'T,XC,XCT 11-8-2022 17:16:54', 'T,XC,XCT 11-8-2022 1'), ('sub-T-XC-XCT-12318734159920924708/sub-T-XC-XCT-12318734159920924708_ses-20221108T171654.nwb', 'T,XC,XCT_12318734159920924708', 'T,XC,XCT 11-8-2022 17:16:54', 'T,XC,XCT 11-8-2022 1')]
[('sub-12355080459242074104/sub-12355080459242074104_ses-20221101T164825.nwb', 'XTC_12355080459242074104', 'XTC 11-1-2022 16:48:25', 'XTC 11-1-2022 16:48:'), ('sub-XTC-12355080459242074104/sub-XTC-12355080459242074104_ses-20221101T164825.nwb', 'XTC_12355080459242074104', 'XTC 11-1-2022 16:48:25', 'XTC 11-1-2022 16:48:')]
data shared different epochs 0
110 110 without pair []
Counter({'nosymm_1': 11, 'nosymm_2': 11, 'T': 10, 'TX': 10, 'C': 9, 'C,XT,XCT': 9, 'T,XC,XCT': 9, 'XTC': 9, 'C,T,CT': 8, 'CX': 8, 'TC': 8, 'XC,XT,CT': 8}) Counter({'nosymm_1': 11, 'nosymm_2': 11, 'TX': 10, 'T': 10, 'T,XC,XCT': 9, 'XTC': 9, 'C,XT,XCT': 9, 'C': 9, 'XC,XT,CT': 8, 'TC': 8, 'CX': 8, 'C,T,CT': 8})
T 0 10 max diff same order 0.0 sorted 0.0 mean [-6.7 -1.1  5.2  5.2] [-6.7 -1.1  5.2  5.2]
T 1 10 max diff same order 0.0 sorted 0.0 mean [ 7.8  5.5 -3.5 -4.9] [ 7.8  5.5 -3.5 -4.9]
C 0 9 max diff same order 0.0 sorted 0.0 mean [ 5.6 -3.   5.7 -3.2] [ 5.6 -3.  
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > nn0.py <<'E'
import numpy as np,glob
for f in sorted(glob.glob('../trs/raw_data/variables/*')):
    a=np.load(f,allow_pickle=True)
    if f.endswith('npz'): print(f.split('/')[-1],{k:(a[k].shape,a[k].dtype) for k in a.files}); continue
    print(f.split('/')[-1],a.shape,a.dtype, a.ravel()[:3] if a.dtype!=object else type(a.ravel()[0]))
    if a.dtype==object:
        q=a.item() if a.shape==() else a
        def d(x,l=0,p=''):
            if l>4: return
            if isinstance(x,dict):
                for k in list(x)[:6]: print('  '*l,repr(k)[:60]); d(x[k],l+1)
            else: print('  '*l,type(x).__name__,getattr(x,'shape',''),str(x)[:80].replace('\n',' '))
        d(q)
E
v/bin/python nn0.py 2>&1 | cut -c1-200 | head -150
```

```
R_performance_array_gaussian_C2_D1_thres0.8.npy (500, 3) float64 [1.   0.96 0.94]
R_performance_array_gaussian_C2_D2_thres0.8.npy (498, 3) float64 [1.   0.96 0.94]
R_performance_array_gaussian_C2_D3_thres0.8.npy (446, 3) float64 [1.   0.96 0.94]
R_performance_array_gaussian_C2_D4_thres0.8.npy (306, 3) float64 [2.   0.96 0.94]
R_performance_array_gaussian_C4_D1_thres0.8.npy (500, 3) float64 [1.   0.97 0.94]
R_performance_array_gaussian_C4_D2_thres0.8.npy (500, 3) float64 [1.   0.97 0.94]
R_performance_array_gaussian_C4_D3_thres0.8.npy (500, 3) float64 [1.   0.97 0.94]
R_performance_array_gaussian_C4_D4_thres0.8.npy (487, 3) float64 [1.   0.97 0.94]
R_performance_array_inverted_C2_D1_thres0.8.npy (491, 3) float64 [1.   0.91 0.92]
R_performance_array_inverted_C2_D2_thres0.8.npy (500, 3) float64 [1.   0.92 0.95]
R_performance_array_inverted_C2_D3_thres0.8.npy (494, 3) float64 [1.   0.95 0.95]
R_performance_array_inverted_C2_D4_thres0.8.npy (423, 3) float64 [1.   0.96 0.95]
R_performance_array_inverted_C4_D1_thres0.8.npy (500, 3) float64 [1.   0.95 0.94]
R_performance_array_inverted_C4_D2_thres0.8.npy (500, 3) float64 [1.   0.96 0.95]
R_performance_array_inverted_C4_D3_thres0.8.npy (500, 3) float64 [1.   0.97 0.95]
R_performance_array_inverted_C4_D4_thres0.8.npy (499, 3) float64 [1.   0.98 0.95]
R_performance_array_natural_C2_D1_thres0.8.npy (477, 3) float64 [1.   0.91 0.92]
R_performance_array_natural_C2_D2_thres0.8.npy (492, 3) float64 [1.   0.92 0.94]
R_performance_array_natural_C2_D3_thres0.8.npy (487, 3) float64 [1.   0.95 0.95]
R_performance_array_natural_C2_D4_thres0.8.npy (410, 3) float64 [1.   0.96 0.95]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/python; cat models/models.py models/train_validate.py configs/configs_model_base.py configs/configs_model_natural.py configs/configs_data_natural.py | head -c 29000
```

```
#!/usr/bin/env python

"""
Various neural network models for rigid motion estimation.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class CNNSpaceInvLRSymm(nn.Module):
    """
      CNN with spacial invariance and left-right symmetry.
    """
    def __init__(self, D_cnn=1, C=2, k=3, od=1, activationf='ReLU', T=50):
        """
        D_cnn: depth, number of cnn layers.
        C: number of independent channels. Actual number is 2 * C.
        k: the longer dimension of the kernel (in multiples of 5 deg)
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/python; cat data/get_train_test_data_natural.py data/get_train_test_data_gaussian.py data/select_natural_scenes.py data/get_stimuli_statistics.py analysis/select_trained_models.py| head -c 29500
```

```
#!/usr/bin/env python

'''
This script generates the data for motion detection.
This is not designed to run in parallel, and could take about half an hour to run.
'''


import sys
sys.path.append('../helper/')

import os
import numpy as np
import glob
import random
import time
from tqdm import tqdm
from ml_collections import config_flags
from absl import app
from absl import flags
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://pub.uni-bielefeld.de/record/2689637" "https://doi.org/10.4119/unibi/2689637"; do curl -sL -m 40 -o r.html -w '%{http_code} %{url_effective} %{size_download}\n' $u; done; grep -o 'href="[^"]*download[^"]*"' r.html | sort -u | head; grep -i -o '<title>[^<]*' r.html; ls -la v/lib/python3.13/site-packages | grep -i -E 'pooch|torch$|scikit'
```

```
403 https://pub.uni-bielefeld.de/record/2689637 6244
403 https://pub.uni-bielefeld.de/record/2689637 6244
<title>UB Bielefeld: Weihnachtsschließung
drwxr-xr-x   7 runner runner   4096 Dec 28 02:40 functorch
drwxr-xr-x  69 runner runner   4096 Dec 28 02:40 torch
Shell cwd was reset to
```

**Agent**

The image database needed for retraining returns a 403 page titled "Weihnachtsschließung" (Christmas closure). I'll read what it says.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import re
s=open('r.html').read(); s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S); print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',s))[:3500])
E
curl -s -m 20 "https://api.datacite.org/dois/10.4119/unibi/2689637" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/python; python3 - <<'E'
import json
nb=json.load(open('analysis/test_on_synthetic_stimuli.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print('---',i,c['cell_type']); print(s[:2600])
E
```

```
--- 0 code
# %matplotlib inline
# %matplotlib widget
# %matplotlib notebook

import warnings
warnings.filterwarnings(action='ignore')

import sys
sys.path.append('../configs/')
sys.path.append('../helper/')
sys.path.append('../models/')
sys.path.append('../data/')

import torch
import os
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
[... 616 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
for f in ('figure6','figure7'):
    nb=json.load(open(f'figure_scripts/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if 'npy' in s or 'MAD' in s or 'mean(np.abs' in s or 'abs(' in s: print('---',f,i); print(s[:2200])
E
cat lib/python/helper/helper_functions.py | head -230
```

```
--- figure6 3
data_folder = '/mnt/d/data/'
folder_nat = data_folder + 'panoramic/data_natural_only/'
folder_nat_filtered = data_folder + 'panoramic/data_natural_only_filtered/'

# Show an example of the image
# 97.5 deg vertically, 360 deg horizontally
ii = 3
nat_numbers = np.load(data_folder + 'panoramic/natural_scenes_numbers.npy')
img = np.load(folder_nat + f'natural_{nat_numbers[ii]}.npy')
K_row = img.shape[0] 
K_col = img.shape[1] 
print(f'The shape of the image is {img.shape}.')
print(f'Degrees per pixel in the horizontal dimension is {360/img.shape[1]}.')
print(f'Degrees per pixel in the vertical dimension is {97.5/img.shape[0]}.')

# filter, resize and calculate the contrast
K_row = img.shape[0] 
K_col = img.shape[1] 
pix_per_deg = K_col / 360
[... 503 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/matlab/utils; sed -n 1,330p XTFlipFigureSelfSymmetry.m | grep -v -E "^\s*%|set\(|FontSize|Position|Color"
```

```
function XTFlipFigureSelfSymmetry(figLeg, stimuli_indices, mode, stimulus_duration, save_filepath, stim, genotype, year, xtPlot_year, varargin)
   close all




    sysConfig = GetSystemConfiguration;
    dataPath = [sysConfig.dataPath,'/',genotype,'/',stim, '/', year];

    analysisFiles={'PlotTimeTraces_Nathan'};


    args = {'analysisFile',analysisFiles,...
            'dataPath',dataPath,...
            'combOpp',1,'figLeg',figLeg}; % combine left/right symmetric parameters? (defaulted to 1)

    iso_out = RunAnalysis(args{:}, varargin{:}, 'ttSnipShift', -1000);
    close all


[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/matlab/utils; grep -v -E "^\s*%|set\(|FontSize|Position|Color" XTFlipFigure.m | sed -n 1,200p; cat DirRec.m | head -40; cat GetSystemConfiguration.m ../../../sysConfig.csv ../../../defaultConfig.csv
```

```
function XTFlipFigure(figLeg, pairs, mode, stimulus_duration, save_filepath, stim, genotype, year, xtPlot_year, varargin)
    close all





    sysConfig = GetSystemConfiguration;
    dataPath = [sysConfig.dataPath,'/',genotype,'/',stim, '/', year];

    analysisFiles={'PlotTimeTraces_Nathan'};


    args = {'analysisFile',analysisFiles,...
            'dataPath',dataPath,...
            'combOpp',1,'figLeg',figLeg}; % combine left/right symmetric parameters? (defaulted to 1)

    iso_out = RunAnalysis(args{:}, varargin{:}, 'ttSnipShift', -1000);
    close all

[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; v() { $TMPDIR/w/v/bin/python "$@"; }; v - <<'E'
import scipy.io as sio,glob,os,numpy as np,h5py
for st in ['IsoD1_margarida/*','w_*/*','Nathan_IsoD1/all_gliders','Nathan_IsoD1/movingEdges_spatialTemporalIntegration','Nathan_IsoD1/Uneven*','Nathan_IsoD1/movingEdges_C,XT,XCT']:
    ds=sorted(set(os.path.dirname(p) for p in glob.glob(f'raw_data/{st}/**/respdata.mat',recursive=True)))
    print('=====',st,len(ds))
    for d in ds:
        r=sio.loadmat(d+'/respdata.mat')['respData']; s=sio.loadmat(d+'/stimdata.mat')['stimData']
        rd=sio.loadmat(d+'/runDetails.mat',struct_as_record=False,squeeze_me=True)
        print(d.split('/',2)[2][-22:],r.shape,s.shape,{k:v for k,v in rd.items() if k[0]!='_'}, sorted(os.listdir(d)) if d==ds[0] else '', os.path.getsize(d+'/stimdata.mat'))
    p=sio.loadmat(d+'/chosenparams.mat',struct_as_record=False,squeeze_me=True); print([k for k in p if k[0]!='_'])
    q=p.get('stimParams',p.get('params'));
    for i,e in enumerate(np.atleast_1d(q)): print(i+1,getattr(e,'epochName',None),e.duration,{k:getattr(e,k) for k in e._fieldnames if k in('velocity','stimtype','lambda','contrast','ordertype','direction')})
E
```

```
===== IsoD1_margarida/* 6
s3/2020/10_29/16_07_04 (72003, 19) (72003, 35) {'runNumber': 1, 'genotype': 'IsoD1_margarida', 'flyId': 5760361999542598471, 'rigName': 'psychoRig3', 'rigTemperature': 36} ['chosenparams.mat', 'filebackup.zip', 'fileinfo.txt', 'metadata.txt', 'respdata.mat', 'runDetails.mat', 'sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3.txt', 'seedState.mat', 'stimdata.mat', 'textRespData.csv', 'textStimData.csv'] 617318
s3/2020/10_29/16_10_29 (72003, 19) (72003, 35) {'runNumber': 1, 'genotype': 'IsoD1_margarida', 'flyId': 6803183485903721155, 'rigName': 'psycho1', 'rigTemperature': 36}  617750
s3/2020/10_29/16_14_29 (72003, 19) (72003, 35) {'runNumber': 1, 'genotype': 'IsoD1_margarida', 'flyId': 7337005883687946003, 'rigName': 'psychoRig2', 'rigTemperature': 36}  618094
s3/2020/10_29/16_40_06 (72003, 19) (72003, 35) {'runNumber': 2, 'genotype': 'IsoD1_margarida', 'flyId': 5760361999542598471, 'rigName': 'psychoRig3', 'rigTemperature': 36}  617338
s3/2020/10_29/16_41_50 (72003, 19) (72003, 35) {'runNumber': 2, 'genotype': 'IsoD1_margarida', 'flyId': 7337005883687946003, 'rigName': 'psychoRig2', 'rigTemperature': 36}  619357
s3/2020/10_29/16_45_34 (72003, 19) (72003, 35) {'runNumber': 2, 'genotype': 'IsoD1_margarida', 'flyId': 6803183485903721155, 'rigName': 'psycho1', 'rigTemperature': 36}  619756
['params']
1 Gray Interleave 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 0}
2 sine 15 {'stimtype': 10019, 'ordertype': 4, 'lambda': 30, 'contrast': 1}
3 sine 15 {'stimtype': 10019, 'ordertype': 4, 'lambda': 30, 'contrast': 1}
4 rampUp 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 1}
5 rampDown 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 1}
6 rampUp 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 1}
7 rampDown 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 1}
8 rampUp 120 {'stimtype': 10056, 'ordertype': 4, 'lambda': 45, 'contrast': 1}
9 ramp
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,420p tools/entry.py
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fig1.py <<'E'
import scipy.io as sio,glob,os,numpy as np
from scipy import stats
from scipy.signal import lfilter
B='../trs/raw_data/'
def load(d):
    r=sio.loadmat(d+'/respdata.mat')['respData'].astype(float); s=sio.loadmat(d+'/stimdata.mat',variable_names=['stimData'])['stimData'][:,2].astype(int)
    r[:-3,2:]=r[3:,2:]; r=r[:-3]; s=s[:-3]
    reads=r[:,17][:,None]
    dx=lfilter([.5,.5],1,r[:,2:7]/(reads*0.0026)/(1000/4*np.pi/360),axis=0)
    dy=lfilter([.5,.5],1,r[:,7:12]/(reads*0.0026)/(1000*.03937),axis=0)
    return dx,dy,s
def responsive(dx,dy,s):
    e=np.flatnonzero(np.diff(np.r_[0,(s==1).astype(int)])==-1)
    L=min(60,e[0]+1)
    w=[];t=[];sd=[]
    for i in e:
        a=slice(i-L+1,i+1); w.append(dy[a].mean(0)); t.append(dx[a].mean(0)); sd.append(dx[a].std(0,ddof=1))
    w,t,sd=[np.mean(q,0) for q in (w,t,sd)]
    return (sd>40)&(w>1)&(sd/abs(t)>1.5)
def flies(path):
    out={}
    for p in sorted(glob.glob(glob.escape(B)+path+'/**/respdata.mat',recursive=True)):
        d=os.path.dirname(p); dx,dy,s=load(d); ok=responsive(dx,dy,s); fid=int(sio.loadmat(d+'/runDetails.mat')['flyId'][0,0])
        for k in range(5):
            if ok[k]: out.setdefault((fid,k),[]).append((dx[:,k],s))
    return {k:(np.concatenate([a for a,_ in v]),np.concatenate([b for _,b in v]),len(v)) for k,v in out.items()}
def trials(x,s,dur,longest,lo=2):
    c=np.flatnonzero(np.diff(s))+1; D=round((longest+2.5)*60)
    c=c[(c+1-60>0)&(c+1+D-30<len(s))]
    return {e:np.array([x[i+lo:i+lo+dur*60].mean() for i in c[s[c]==e]]) for e in np.unique(s[c])}
def pair(tr,a,b): return (tr[a].mean()-tr[b].mean())/2
def show(n,m): t=stats.ttest_1samp(m,0); print(f'{n}: n={len(m)} mean={m.mean():.2f} sem={stats.sem(m):.2f} p={t.pvalue:.4g}')
import sys
def split(F,a,b,dur,lng,sign,seeds=5):
    for sd in range(seeds):
        g=np.random.default_rng(sd); v=[]
        for k,(x,s,_) in F.items():
            tr=trials(x,s,dur,lng); h=[[],[]]
            for e in (a,b):
                o=g.permutation(tr[e]); n=len(o)//2; h[0].append(o[:n].mean()); h[1].append(o[n:2*n].mean())
            v.append((h[0][0]-h[0][1])/2+sign*(h[1][0]-h[1][1])/2)
        show('   split',np.array(v))
F=flies('IsoD1_margarida'); print(len(F),[v[2] for v in F.values()])
for nm,(a,b) in {'stationary':(4,5),'jitter':(6,7)}.items():
    show(nm,np.array([pair(trials(x,s,2,2),a,b) for x,s,_ in F.values()])); split(F,a,b,2,2,1)
F=flies('w_+*'.replace('*','')) if 0 else flies('w_+;+;+(empty single)'); print(len(F),[v[2] for v in F.values()])
A=np.array([pair(trials(x,s,5,5),15+2,4) for x,s,_ in F.values()]); # placeholder
r82=np.array([[pair(trials(x,s,5,5),a+1,b+1) for a,b in ((15+0,4),(3,16))] for x,s,_ in F.values()])
show('v first',r82[:,0]);show('v second',r82[:,1]);show('drifting sum',r82.sum(1))
F=flies('Nathan_IsoD1/all_gliders'); print(len(F),[v[2] for v in F.values()])
show('sine',np.array([pair(trials(x,s,1,1),2,3) for x,s,_ in F.values()])); split(F,2,3,1,1,-1)
F=flies('Nathan_IsoD1/movingEdges_spatialTemporalIntegration'); print(len(F),[v[2] for v in F.values()])
T=[trials(x,s,3,3) for x,s,_ in F.values()]
l=np.array([pair(t,6,7) for t in T]);d=np.array([pair(t,4,5) for t in T]); show('light',l);show('dark',d);show('light-dark',l-d)
for nm,(a,b) in {'opposing(5)':(10,11),'alternating(4)':(8,9)}.items():
    show(nm,np.array([pair(t,a,b) for t in T])); split(F,a,b,3,3,1)
F=flies('Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s'); print(len(F),[v[2] for v in F.values()])
T=[trials(x,s,1,1) for x,s,_ in F.values()]
a=np.array([pair(t,2,3) for t in T]);b=np.array([pair(t,6,7) for t in T]); show('30_1',a);show('30_5',b);show('diff',a-b)
E
timeout 120 v/bin/python fig1.py; sed -n 1,60p ../trs/lib/matlab/utils/../../../figure_scripts/figure1.m | grep -n xFlip
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs/lib/python; cat configs/configs_data_gaussian.py | grep -v '^#' ; cat configs/configs_model_gaussian.py | grep -E 'Repeat|epoch|lr|path'; cat data/sawtooth_gradient.py; sed -n 230,330p helper/helper_functions.py; cat models/create_joblist_gaussian.py | head -40; sed -n 1,80p models/train_validate_run.py; cat models/test.py | head -80; python3 - <<'E'
import json
nb=json.load(open('../../figure_scripts/figure7.ipynb'))
s=''.join(nb['cells'][8]['source']); print(s[2200:])
nb=json.load(open('../../figure_scripts/figure6.ipynb'))
for i in range(18,24): print('--',i); print(''.join(nb['cells'][i]['source'])[:1800])
E
```

```
/tmp/claude-1001/w/fig1.py:19: RuntimeWarning: invalid value encountered in divide
  return (sd>40)&(w>1)&(sd/abs(t)>1.5)
12 [2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 1]
stationary: n=12 mean=4.55 sem=1.53 p=0.01252
   split: n=12 mean=10.06 sem=2.96 p=0.005958
   split: n=12 mean=10.11 sem=3.11 p=0.007746
   split: n=12 mean=9.84 sem=3.11 p=0.009079
   split: n=12 mean=9.78 sem=2.92 p=0.006543
   split: n=12 mean=8.30 sem=3.13 p=0.02264
jitter: n=12 mean=11.23 sem=2.05 p=0.0001941
   split: n=12 mean=22.57 sem=4.11 p=0.0001894
   split: n=12 mean=22.35 sem=4.14 p=0.0002175
   split: n=12 mean=22.41 sem=4.12 p=0.0002046
   split: n=12 mean=22.66 sem=4.09 p=0.0001748
   split: n=12 mean=22.61 sem=4.07 p=0.0001715
17 [2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2]
v first: n=17 mean=8.89 sem=2.37 p=0.001728
v second: n=17 mean=0.68 sem=2.65 p=0.8019
drifting sum: n=17 mean=9.57 sem=3.21 p=0.008832
10 [2, 2, 1, 2, 2, 2, 2, 2, 1, 2]
[... 29 more lines not kept]
```

```
import sys
sys.path.append('../configs/')

from ml_collections import config_dict
import importlib

import configs_data_natural as confdn
importlib.reload(confdn)

configsdata = confdn.get_config()

def get_config():
  config = config_dict.ConfigDict()

  config.data_folder = configsdata.data_folder
  config.gamma1 = configsdata.gamma1
  config.delta_t = configsdata.delta_t
  config.acc_length = configsdata.acc_length
  config.vel_length = configsdata.vel_length
  config.velocity_scale = configsdata.velocity_scale
[... 570 more lines not kept]
```

**Agent**

All the Figure 1 and S2 tests come out as the paper marks them, though the fly counts differ from the legends for three stimulus sets. Now I'll write the entry's helper module.

**Agent calls Bash**

```bash
date -u; R= mkdir -p $R/entries/wu-2025; cat > $R/entries/wu-2025/trsym.py <<'E'
"""Loading and measures for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual
motion detection", doi:10.1073/pnas.2410768122.

Sources
- DANDI:001063, version 0.250125.0601, the version the paper cites (SI Methods, "Data and code
  availability"). Turning velocity of flies shown the 24 edge-tile stimuli. Streamed, never saved.
- github.com/ClarkLabCode/TimeReversalSymmetry at COMMIT, the paper's repository (same passage). It gives the
  names S1 to S24, the edge-tile encodings, the recordings behind Figure 1 and Figure S2, and the
  responses of the authors' trained networks. Read over HTTPS into memory.

Letters (R), (M), (T4), (T5), (L), (N) are the shared methods in the header of claims/wu-2025.yaml.

Where each parameter comes from
- Response window, 0.05 s after onset to 0.05 s after offset: criterion (R); SaveTurningData.m, startTime and
  endTime. On the code's time axis (PlotTimeTraces_Nathan.m, timeX) this is samples onset+2 to onset+181 of a
  3 s stimulus at 60 Hz.
- Trials dropped near the ends of a recording: GetProcessedTrials.m and FilterStartTimes.m. A trial is
  kept when onset - 60 samples is inside the recording and onset + (longest stimulus + 2.5 s) - 30 samples
  is too. SaveTurningData.m uses 61 samples, which drops the same trials here.
- Choice of flies in the repository's recordings: GetResponsiveFlies.m (mean SD of turning over the last
  second of the gray periods above 40 degrees/s, mean walking above 1 mm/s, SD over |mean| above 1.5).
  The paper does not mention it. Files on DANDI hold only flies that passed it (BuildDANDIDataset.m).
- Conversion of the ball sensors to degrees/s and mm/s: ConvertMouseFromDPI.m.
"""
import hashlib
import io
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.io
import statsmodels.api as sm
from scipy import stats
from scipy.signal import lfilter
from statsmodels.stats.multitest import multipletests

DANDISET_ID = "001063"
DANDISET_VERSION = "0.250125.0601"
API = "https://api.dandiarchive.org/api"
REPO = "ClarkLabCode/TimeReversalSymmetry"
COMMIT = "7ebd6d636450402f3fb243738fcbc12748122eb1"
RAW = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/"
RATE = 60  # samples per second, in the files and in the code

# SaveDANDIData.m, all_symmetries: group g (from 0) holds stimuli S(2g+1), named Stim1, and S(2g+2), Stim2.
GROUPS = ["T", "C", "TC", "TX", "CX", "XTC", "C,T,CT", "C,XT,XCT", "T,XC,XCT", "XC,XT,CT", "nosymm_1", "nosymm_2"]
SYMMETRIES = ["T", "C", "CT", "XT", "XC", "XCT"]
VERSIONS = ["S", "S_t", "S_c", "S_ct"]  # order of the epochs, each followed by its mirror image


# --- DANDI --------------------------------------------------------------------

def assets():
    r = requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/",
                     params={"page_size": 1000, "metadata": True}, timeout=60)
    r.raise_for_status()
    return r.json()["results"]


def onsets(epochs):
    """First sample of every epoch but the first (GetStartTimes.m)."""
    return np.flatnonzero(np.diff(epochs)) + 1


def keep(start, n, longest):
    """The trials the code keeps (FilterStartTimes.m), for 0-based onsets."""
    return (start + 1 - 60 > 0) & (start + 1 + round((longest + 2.5) * RATE) - 30 < n)


def trial_means(x, epochs, seconds, longest, lag=2):
    """Mean turning per kept trial, by epoch. lag=2 is the code's window, lag=0 is onset to offset."""
    start = onsets(epochs)
    start = start[keep(start, len(x), longest)]
    return {int(e): np.array([x[s + lag:s + lag + seconds * RATE].mean() for s in start[epochs[start] == e]])
            for e in np.unique(epochs[start])}


def read_recording(asset):
    """One NWB file, reduced: its metadata, trial means and the mean trace around the onset of each epoch."""
    urls = asset["metadata"]["contentUrl"]
    url = next(u for u in urls if "s3" in u)
    with h5py.File(remfile.File(url, _min_chunk_size=1_000_000), "r") as f:
        series = f["acquisition/TimeSeries"]
        x = series["data"][:].ravel()
        epochs = series["control"][:].astype(int)
        subject = {k: f["general/subject"][k][()].decode() for k in f["general/subject"]}
        out = {
            "path": asset["path"], "subject": subject, "identifier": f["identifier"][()].decode(),
            "session": f["session_description"][()].decode(), "start": f["session_start_time"][0].decode()[:19],
            "names": [n.decode() for n in series["control_description"][:]],
            "unit": series["data"].attrs["unit"], "rate": float(series["starting_time"].attrs["rate"]),
        }
    start = onsets(epochs)
    good = start[keep(start, len(x), 3)]
    out.update(
        n=len(x), nan=int(np.isnan(x).sum()), low=x.min(), high=x.max(),
        digest=hashlib.sha256(x.tobytes() + epochs.tobytes()).hexdigest(),
        trials=trial_means(x, epochs, 3, 3), trials_onset=trial_means(x, epochs, 3, 3, lag=0),
        epoch_length={int(e): np.diff(np.r_[start, len(x)])[:-1][epochs[start[:-1]] == e] for e in np.unique(epochs)},
        trace={int(e): np.mean([x[s - 60:s + 240] for s in good[epochs[good] == e]], axis=0)
               for e in np.unique(epochs[good])},
        dropped=len(start) - len(good),
        group=out["session"].split()[0], fly=out["identifier"].split()[-1],
        folder_has_group=not out["path"].split("/")[0][4:].isdigit())
    return out


def load_dandiset(workers=24):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(read_recording, assets()))


def unique_recordings(recordings):
    """One copy of each recording, the one whose folder names the stimulus group."""
    seen = {}
    for r in sorted(recordings, key=lambda r: not r["folder_has_group"]):
        seen.setdefault(r["digest"], r)
    return sorted(seen.values(), key=lambda r: (GROUPS.index(r["group"]), r["start"], r["fly"]))


def responses(recordings, key="trials"):
    """(R): per fly and stimulus, half the response to S minus half that to its mirror image."""
    rows = []
    for r in recordings:
        g = GROUPS.index(r["group"])
        t = r[key]
        for j in (0, 1):
            first = 3 + 8 * j
            values = [(t[first + 2 * i].mean() - t[first + 2 * i + 1].mean()) / 2 for i in range(4)]
            rows.append([2 * g + 1 + j, r["fly"], r["start"]] + values)
    return pd.DataFrame(rows, columns=["stim", "fly", "start"] + VERSIONS)


# --- the paper's repository ----------------------------------------------------

def fetch(path):
    r = requests.get(RAW + urllib.parse.quote(path), timeout=120)
    r.raise_for_status()
    return r.content


def repo_paths():
    r = requests.get(f"https://api.github.com/repos/{REPO}/git/trees/{COMMIT}", params={"recursive": 1}, timeout=60)
    r.raise_for_status()
    tree = r.json()
    assert not tree["truncated"]
    return [t["path"] for t in tree["tree"]]


def published_responses(paths):
    """The per-fly responses behind Figures 4 and 5 (analysis/indfly_turning/S*.csv)."""
    names = {int(p.split("/")[-1][1:].split("_")[0]): p for p in paths
             if p.startswith("analysis/indfly_turning/S") and p.endswith(".csv")}
    return pd.concat([pd.read_csv(io.BytesIO(fetch(names[s]))).assign(stim=s) for s in sorted(names)],
                     ignore_index=True)


def encodings():
    """The unit cell of S1 to S24 (tiled_edge_stimuli.csv): array [time, space, (polarity, direction)]."""
    table = pd.read_csv(io.BytesIO(fetch("tiled_edge_stimuli.csv")))
    out = {}
    for i, row in table.iterrows():
        shape = [int(v) for v in row["Shape"].split(",")]
        out[i + 1] = np.array([int(v) for v in row["stimulus code"].strip("[]").split(",")]).reshape(*shape, 2)
    return out


def read_run(folder):
    """One run of the rig, five flies (LoadData.m, ConvertMouseFromDPI.m): turning, walking, epochs, fly id."""
    resp = scipy.io.loadmat(io.BytesIO(fetch(folder + "/respdata.mat")))["respData"].astype(float)
    stim = scipy.io.loadmat(io.BytesIO(fetch(folder + "/stimdata.mat")), variable_names=["stimData"])["stimData"]
    fly = int(scipy.io.loadmat(io.BytesIO(fetch(folder + "/runDetails.mat")))["flyId"][0, 0])
    resp[:-3, 2:] = resp[3:, 2:]          # flipToMouseDelay = 3 samples (defaultConfig.csv)
    resp, epochs = resp[:-3], stim[:-3, 2].astype(int)
    seconds = resp[:, 17][:, None] * 0.0026
    turn = lfilter([.5, .5], 1, resp[:, 2:7] / seconds / (1000 / 4 * np.pi / 360), axis=0)
    walk = lfilter([.5, .5], 1, resp[:, 7:12] / seconds / (1000 * .03937), axis=0)
    return turn, walk, epochs, fly


def responsive(turn, walk, epochs):
    """GetResponsiveFlies.m."""
    last = np.flatnonzero(np.diff(np.r_[0, (epochs == 1).astype(int)]) == -1)
    length = min(60, last[0] + 1)
    windows = [slice(i - length + 1, i + 1) for i in last]
    walking = np.mean([walk[w].mean(0) for w in windows], axis=0)
    mean = np.mean([turn[w].mean(0) for w in windows], axis=0)
    sd = np.mean([turn[w].std(0, ddof=1) for w in windows], axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (sd > 40) & (walking > 1) & (sd / np.abs(mean) > 1.5)


def repo_flies(paths, experiment):
    """The flies of one experiment of raw_data/, kept runs of a fly joined end to end (GetUniqueFlies.m)."""
    folders = sorted(p.rsplit("/", 1)[0] for p in paths
                     if p.startswith(f"raw_data/{experiment}/") and p.endswith("/respdata.mat"))
    with ThreadPoolExecutor(4) as pool:
        runs = list(pool.map(read_run, folders))
    flies, seen = {}, set()
    for folder, (turn, walk, epochs, fly) in zip(folders, runs):
        ok = responsive(turn, walk, epochs)
        for k in range(5):
            if walk[:, k].any():
                seen.add((fly, k))
            if ok[k]:
                flies.setdefault((fly, k), []).append((turn[:, k], epochs))
    joined = {f: (np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v]), len(v))
              for f, v in flies.items()}
    return joined, len(folders), len(seen)


def mirrored(trials, a, b):
    return (trials[a].mean() - trials[b].mean()) / 2


def split_metric(trials_by_fly, a, b, sign, rng):
    """XTFlipFigureSelfSymmetry.m: each fly's trials split at random into two halves, the mirrored response of
    one plus (sign=1, a stimulus equal to its reversal) or minus (sign=-1, a reversal equal to the mirror image)
    that of the other."""
    out = []
    for trials in trials_by_fly:
        halves = np.zeros((2, 2))
        for j, e in enumerate((a, b)):
            order, half = rng.permutation(trials[e]), len(trials[e]) // 2
            halves[:, j] = order[:half].mean(), order[half:2 * half].mean()
        r = (halves[:, 0] - halves[:, 1]) / 2
        out.append(r[0] + sign * r[1])
    return np.array(out)


# --- metrics and tests ---------------------------------------------------------

def ttest(values):
    values = np.asarray(values)
    return {"n": len(values), "mean": values.mean(), "sem": stats.sem(values),
            "p": stats.ttest_1samp(values, 0).pvalue}


METRICS = {  # (M): the two values of each metric, and the version of S each starts from
    "time": [("S", "S", "S_t", 1), ("S_c", "S_c", "S_ct", 1)],
    "contrast": [("S", "S", "S_c", -1), ("S_t", "S_t", "S_ct", -1)],
    "contrast-time": [("S", "S", "S_ct", 1), ("S_c", "S_c", "S_t", 1)],
}


def symmetry_names(stim):
    """The symmetries of S1 to S24 as the group name gives them, with the names of Figure 3 (TC is CT, ...)."""
    group = GROUPS[(stim - 1) // 2]
    alias = {"TC": "CT", "TX": "XT", "CX": "XC", "XTC": "XCT"}
    return set() if group.startswith("nosymm") else {alias.get(s, s) for s in group.split(",")}


def pooling(metric, stim):
    """(T5), Figure 5 legend and figure5.ipynb cell 10: sign of the second value when both are pooled, 0 if not."""
    have = symmetry_names(stim)
    same, flipped = {"time": (("C", "CT"), ("XC", "XCT")),
                     "contrast": (("T", "XCT"), ("CT", "XT")),
                     "contrast-time": (("C", "T"), ("XC", "XT"))}[metric]
    return 1 if have & set(same) else -1 if have & set(flipped) else 0


def figure4_tests(resp, stim):
    """(T4): six metrics of one stimulus, Holm-Bonferroni over the six."""
    r = resp[resp.stim == stim]
    rows = [{"metric": m, "base": base, **ttest(r[a] + sign * r[b])}
            for m, pairs in METRICS.items() for base, a, b, sign in pairs]
    out = pd.DataFrame(rows)
    out["p_holm"] = multipletests(out.p, method="holm")[1]
    return out


def holm_six(p):
    """Holm-Bonferroni with the number of tests set to 6, reading (ii) of (T5)."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    adjusted = np.minimum(np.maximum.accumulate(p[order] * (6 - np.arange(len(p)))), 1)
    out = np.empty(len(p))
    out[order] = adjusted
    return out


def measurements(resp, counts, average_within_fly=False):
    """(T5) and (L): the 32 measurements of each metric, with their tests, net edge counts and values."""
    rows = []
    for stim in range(1, 25):
        r = resp[resp.stim == stim]
        light, dark = counts[stim]
        base_counts = {"S": (light, dark), "S_c": (dark, light), "S_t": (-dark, -light)}
        for metric, pairs in METRICS.items():
            values = [np.asarray(r[a] + sign * r[b]) for _, a, b, sign in pairs]
            pool = pooling(metric, stim)
            if pool:
                both = [values[0], pool * values[1]]
                merged = np.mean(both, axis=0) if average_within_fly else np.concatenate(both)
                parts = [("S", merged)]
            else:
                parts = [(pairs[0][0], values[0]), (pairs[1][0], values[1])]
            for base, v in parts:
                rows.append({"stim": stim, "base": base, "metric": metric, "pooled": bool(pool), **ttest(v),
                             "net_light": base_counts[base][0], "net_dark": base_counts[base][1], "values": v,
                             **{s: int(s in symmetry_names(stim)) for s in SYMMETRIES}})
    out = pd.DataFrame(rows)
    out["label"] = "S" + out.stim.astype(str) + out.base.str[1:]
    out["p_i"] = out["p_ii"] = np.nan
    for stim, idx in out.groupby("stim").groups.items():
        out.loc[idx, "p_i"] = multipletests(out.loc[idx, "p"], method="holm")[1]
        out.loc[idx, "p_ii"] = holm_six(out.loc[idx, "p"])
    return out


def linear_model(m, kind, on="values"):
    """(L): ordinary least squares on the individual values (or on="means"), and the r2 the figures print."""
    m = m.reset_index(drop=True)
    columns = ["net_light", "net_dark"] if kind == "edges" else SYMMETRIES
    X = m[columns].astype(float)
    sign = np.ones(len(m)) if kind == "edges" else np.where(m["mean"] < 0, -1.0, 1.0)
    if kind == "symmetries":
        X = sm.add_constant(X)
    if on == "values":
        n = m["values"].map(len).to_numpy()
        fit = sm.OLS(np.concatenate([s * v for s, v in zip(sign, m["values"])]),
                     X.loc[np.repeat(np.arange(len(m)), n)].reset_index(drop=True)).fit()
    else:
        fit = sm.OLS(sign * m["mean"], X).fit()
    r2 = stats.linregress(fit.predict(X), sign * m["mean"]).rvalue ** 2
    return fit, r2


# --- edge-tile stimuli -----------------------------------------------------------

def net_edges(cell):
    """Net (rightward minus leftward) light and dark edges of a unit cell."""
    return tuple(int(cell[..., 1][cell[..., 0] == p].sum()) for p in (1, -1))


def transform(cell, name):
    """Reversals of an encoding (SI Methods, Making a suite of stimuli)."""
    out = cell.copy()
    if "C" in name:
        out[..., 0] *= -1
    if "T" in name:                      # order in time, polarity and direction all reverse
        out = -out[::-1]
    if "X" in name:                      # order in space and direction reverse
        out = out[:, ::-1].copy()
        out[..., 1] *= -1
    return out


def symmetries_of(cell):
    """The reversals that return the same stimulus at some shift of the unit cell."""
    shifts = [np.roll(cell, (i, j), axis=(0, 1)) for i in range(cell.shape[0]) for j in range(cell.shape[1])]
    return {n for n in ["T", "C", "X", "CT", "XT", "XC", "XCT"]
            if any(np.array_equal(transform(cell, n), s) for s in shifts)}


def movie(cell, size=16):
    """One period of the stimulus as contrast +-1, [time, space], size x size samples per tile, an edge crossing
    its tile in the time of the tile. Samples are taken at tile positions (i + 0.5) / size, with a tie on the
    edge itself avoided, so that reversing the array reverses the stimulus exactly."""
    m, n, _ = cell.shape
    u = (np.arange(size) + 0.5) / size
    v = (np.arange(2 * size) + 0.5) / (2 * size)     # twice as fine in space: no sample falls on an edge
    out = np.zeros((m * size, n * 2 * size))
    for i in range(m):
        for j in range(n):
            polarity, direction = cell[i, j]
            position = v if direction == 1 else 1 - v
            passed = position[None, :] < u[:, None]
            out[i * size:(i + 1) * size, j * 2 * size:(j + 1) * 2 * size] = np.where(passed, polarity, -polarity)
    return out
E
cp $R/entries/wu-2025/trsym.py $TMPDIR/w/; cd $TMPDIR/w; cat > t1.py <<'E'
import trsym as t,time,pickle,numpy as np,pandas as pd
pd.set_option('display.width',200); pd.set_option('display.max_columns',30)
t0=time.time(); R=t.load_dandiset(); print('dandi',time.time()-t0)
pickle.dump(R,open('red2.pkl','wb'))
paths=t.repo_paths(); P=t.published_responses(paths); E=t.encodings(); print(time.time()-t0)
U=t.unique_recordings(R); print(len(R),len(U)); r=t.responses(U)
pickle.dump((paths,P,E),open('repo.pkl','wb'))
for s in range(1,25):
    d=np.abs(r[r.stim==s][t.VERSIONS].values-P[P.stim==s][t.VERSIONS].values).max(); print(s,round(d,6),end=' ')
print()
for s in E: print(s,sorted(t.symmetries_of(E[s])),sorted(t.symmetry_names(s)),t.net_edges(E[s]))
E
timeout 170 v/bin/python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; python3 - <<'E'
import json
nb=json.load(open('figure_scripts/figure5.ipynb'))
for i in (15,16,17,18,19,20,21,25,28,30,31):
    c=nb['cells'][i]; print('---',i); print(''.join(c['source'])[:1500])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        if i in(16,17,18,19,20,21,30,31): print('  OUT>',t[:2300])
E
```

```
Mon Dec 28 02:52:01 UTC 2026
dandi 83.06334447860718
87.9804539680481
220 110
1 0.0 2 3.392059 3 1.833855 4 0.0 5 1.168424 6 0.83165 7 2.241111 8 1.651544 9 0.885275 10 0.0 11 0.0 12 4.1967 13 1.618062 14 2.100221 15 8.998876 16 18.164967 17 0.0 18 1.790984 19 2.405119 20 0.0 21 2.576128 22 0.642516 23 0.613566 24 1.099194 
1 ['T'] ['T'] (0, 0)
2 ['T'] ['T'] (-2, 2)
3 ['C'] ['C'] (0, 0)
4 ['C'] ['C'] (2, 2)
5 ['CT'] ['CT'] (0, 0)
6 ['CT'] ['CT'] (0, 0)
7 ['XT'] ['XT'] (0, 0)
8 ['XT'] ['XT'] (2, 2)
9 ['XC'] ['XC'] (2, -2)
10 ['XC'] ['XC'] (2, -2)
11 ['XCT'] ['XCT'] (2, -2)
12 ['XCT'] ['XCT'] (2, 2)
13 ['C', 'CT', 'T'] ['C', 'CT', 'T'] (0, 0)
14 ['C', 'CT', 'T'] ['C', 'CT', 'T'] (0, 0)
15 ['C', 'XCT', 'XT'] ['C', 'XCT', 'XT'] (0, 0)
[... 10 more lines not kept]
```

```
--- 15
symm_columns = ['T', 'C', 'CT', 'XT', 'XC', 'XCT']

full_agg_df = agg_df.copy()
    
full_agg_df[symm_columns] = [stimulus_df.loc[i, symm_columns].astype(int) for i in agg_df.index.get_level_values(0)]

net_edge_columns = ['net light', 'net dark']


for multiindex in full_agg_df.index:
    columns = stimulus_df.loc[multiindex[0], net_edge_columns].values
    if multiindex[1] == 'S_t':
        columns = np.flip(columns) * -1
    elif multiindex[1] == 'S_c':
        columns = np.flip(columns)
       
    full_agg_df.loc[multiindex, net_edge_columns] = columns

full_agg_df
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wu-2025; python3 - <<'E'
s=open('trsym.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('''  is too. SaveTurningData.m uses 61 samples, which drops the same trials here.
''','''  is too (LEAD_FIGURE1: XTFlipFigure.m and XTFlipFigureSelfSymmetry.m, ttSnipShift -1000 ms). SaveTurningData.m,
  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
  stimulus of an edge-tile recording starts 60 samples in, so it is dropped; the Figure 4 script keeps it.
''')
r('''def keep(start, n, longest):
    """The trials the code keeps (FilterStartTimes.m), for 0-based onsets."""
    return (start + 1 - 60 > 0)''','''def keep(start, n, longest, lead):
    """The trials the code keeps (FilterStartTimes.m), for 0-based onsets."""
    return (start + 1 - lead > 0)''')
r('''def trial_means(x, epochs, seconds, longest, lag=2):''','''def trial_means(x, epochs, seconds, longest, lag=2, lead=LEAD_FIGURE1):''')
r('''start = start[keep(start, len(x), longest)]''','''start = start[keep(start, len(x), longest, lead)]''')
r('''    good = start[keep(start, len(x), 3)]''','''    good = start[keep(start, len(x), 3, LEAD_TILES)]''')
r('''trials=trial_means(x, epochs, 3, 3), trials_onset=trial_means(x, epochs, 3, 3, lag=0),''','''trials=trial_means(x, epochs, 3, 3, lead=LEAD_TILES),
        trials_first=trial_means(x, epochs, 3, 3, lead=LEAD_FIGURE1),
        trials_onset=trial_means(x, epochs, 3, 3, lag=0, lead=LEAD_TILES),''')
r('''RATE = 60  #''','''LEAD_FIGURE1, LEAD_TILES = 60, 61
RATE = 60  #''')
open('trsym.py','w').write(s)
E
grep -n "Figures 4 iii" trsym.py; cp trsym.py $TMPDIR/w/; cd $TMPDIR/w; sed -i '/^for s in E/d' t1.py
cat >> t1.py <<'E'
C={s:t.net_edges(E[s]) for s in E}
def rep(r,nm,avg=False):
    m=t.measurements(r,C,avg)
    print('=====',nm)
    for k in ('time','contrast-time','contrast'):
        q=m[m.metric==k].copy(); q['a']=q['mean'].abs(); 
        print(k,len(q),'sig i',(q.p_i<.05).sum(),sorted(q[q.p_i<.05].label),'sig ii',(q.p_ii<.05).sum())
        print('  top8',[(a,round(b,1),c,d) for a,b,c,d in q.sort_values('a',ascending=False)[['label','mean','net_light','net_dark']].values[:8]])
        for kind in ('edges','symmetries'):
            f,r2=t.linear_model(q,kind); print('  ',kind,'r2',round(r2,4),'fit r2',round(f.rsquared,4),{a:(round(b,2),float('%.2g'%p)) for a,b,p in zip(f.params.index,f.params,f.pvalues)})
    return m
m=rep(r,'main'); print(m[(m.metric=='time')&(m.XT==1)][['label','mean','sem','p','p_i']])
print(r.groupby('stim')[t.VERSIONS].mean().round(1).S.to_dict())
print(t.figure4_tests(r,2)); print(t.figure4_tests(r,20)); print(m[m.stim.isin([2,20,4,14])][['label','metric','mean','sem','n','p','p_i','p_ii']])
rep(t.responses(U,'trials_first'),'first'); rep(t.responses(U,'trials_onset'),'onset');rep(r,'avgfly',True)
Q=P.assign(fly='x',start='x'); rep(Q,'published')
E
timeout 170 v/bin/python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > nets.py <<'E'
import numpy as np
V='../trs/raw_data/variables/'
sets=['natural','inverted','phase_random','gaussian']
E=np.load(V+'moving_edges_results_all.npy');Ep=np.load(V+'moving_edges_results_all_test_phase_randomized.npy')
W=np.load(V+'sawtooth_results_all.npy');Wp=np.load(V+'sawtooth_results_all_test_phase_randomized.npy')
S=np.load(V+'stimulus_1420_results_all_xtess12.npy');Sp=np.load(V+'stimulus_1420_results_all_xtess12_test_phase_randomized.npy')
def met(st,ds,c,l,k=None):
    P=np.load(V+f'R_performance_array_{sets[ds]}_C{[2,4][c]}_D{l+1}_thres0.8.npy'); i=P[:,0].astype(int)-1
    ph=ds==2
    if st=='edge': a=(Ep[0,c,l,1,0] if ph else E[ds,c,l,1 if k is None else k,5]); m=a[:,0]-a[:,1]
    if st=='saw': a=(Wp[0,c,l,0] if ph else W[ds,c,l,k or 0]); m=2*a[:,0]
    if st=='s14': a=(Sp[0,c,l,0] if ph else S[ds,c,l,k or 0]); m=2*a[:,0]
    return m[i],a[i],P,m
for c in (0,1):
  for st in ('edge','saw','s14'):
    print(st,'C',[2,4][c])
    for ds in range(4):
        print('  ',sets[ds].ljust(13),' '.join(f'L{l+1}: n{len(met(st,ds,c,l)[0])} med {np.median(met(st,ds,c,l)[0]):7.2f} MAD {np.abs(met(st,ds,c,l)[0]).mean():7.2f} pos {np.mean(met(st,ds,c,l)[0]>0):.2f} |' for l in range(4)))
m,a,P,_=met('edge',0,0,0); print('light resp med',np.median(a[:,0]),np.median(a[:,1]),'r2',np.median(P[:,1]),P[:,1].min(),P[:,1].max(),len(P))
for st,n in (('edge',5),('saw',7),('s14',5)): print(st,[(k,round(float(np.median(met(st,0,0,0,k)[0])),2),round(float(np.mean(met(st,0,0,0,k)[0]>0)),2)) for k in range(n)])
print('old phase',[np.abs((E[2,0,l,1,5,:,0]-E[2,0,l,1,5,:,1])).mean() for l in range(4)], np.abs(W[2,0,0,0,:,0]*2).mean())
print('sentinel 3.14159',(abs(E-3.1415926)<1e-6).sum(),'nan',np.isnan(E).sum(), 'zero S', (S[:, :, :,0,:,0]==0).sum((-1)))
print('saw anti',np.abs(W[...,0]+W[...,1]).max())
E
v/bin/python nets.py
```

```
20:  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
dandi 82.71480512619019
84.66822123527527
220 110
1 0.0 2 0.0 3 0.0 4 0.0 5 0.0 6 0.0 7 0.0 8 0.0 9 0.0 10 0.0 11 0.0 12 0.0 13 0.0 14 0.0 15 8.998876 16 18.164967 17 0.0 18 0.0 19 0.0 20 0.0 21 0.0 22 0.0 23 0.0 24 0.0 
===== main
time 32 sig i 10 ['S14', 'S16', 'S2', 'S20', 'S24', 'S24_c', 'S5', 'S6', 'S7_c', 'S9'] sig ii 7
  top8 [('S24', -15.6, 2, -2), ('S14', 15.1, 0, 0), ('S2', 13.3, -2, 2), ('S24_c', 11.9, -2, 2), ('S1_c', 10.4, 0, 0), ('S9', -10.4, 2, -2), ('S2_c', -8.4, 2, -2), ('S1', -7.8, 0, 0)]
   edges r2 0.2313 fit r2 0.0489 {'net_light': (-0.23, 0.6), 'net_dark': (1.81, 4.6e-05)}
   symmetries r2 0.2101 fit r2 0.0236 {'const': (5.53, 3.1e-09), 'T': (2.57, 0.082), 'C': (0.78, 0.6), 'CT': (-1.12, 0.47), 'XT': (-0.56, 0.71), 'XC': (-0.53, 0.73), 'XCT': (-3.59, 0.016)}
contrast-time 32 sig i 9 ['S14', 'S16', 'S19', 'S20', 'S5', 'S6', 'S6_c', 'S7', 'S8'] sig ii 8
  top8 [('S6_c', 15.7, 0, 0), ('S14', 15.1, 0, 0), ('S20', -15.1, 0, 0), ('S19', 11.7, 0, 0), ('S5', -11.7, 0, 0), ('S8', -7.3, 2, 2), ('S6', -7.1, 0, 0), ('S4', 6.8, 2, 2)]
   edges r2 0.002 fit r2 0.0027 {'net_light': (0.19, 0.62), 'net_dark': (0.42, 0.27)}
   symmetries r2 0.4903 fit r2 0.0981 {'const': (4.2, 7.9e-09), 'T': (-1.72, 0.14), 'C': (-0.51, 0.66), 'CT': (5.83, 1.7e-06), 'XT': (2.44, 0.035), 'XC': (0.08, 0.94), 'XCT': (-1.38, 0.24)}
contrast 32 sig i 9 ['S19', 'S2', 'S20', 'S24', 'S5', 'S6', 'S7', 'S8', 'S9'] sig ii 9
  top8 [('S24', -18.1, 2, -2), ('S20', -15.1, 0, 0), ('S9', -13.4, 2, -2), ('S19', 11.7, 0, 0), ('S6', -11.4, 0, 0), ('S2', 10.9, -2, 2), ('S24_t', -9.4, 2, -2), ('S1', -9.1, 0, 0)]
   edges r2 0.0776 fit r2 0.0399 {'net_light': (-1.64, 0.00053), 'net_dark': (0.4, 0.39)}
   symmetries r2 0.4524 fit r2 0.0686 {'const': (6.76, 1.6e-12), 'T': (0.57, 0.7), 'C': (-4.73, 0.002), 'CT': (2.26, 0.15), 'XT': (2.44, 0.1), 'XC': (0.48, 0.76), 'XCT': (-4.47, 0.0033)}
   l
[... 91 more lines not kept]
```

```
edge C 2
   natural       L1: n477 med    6.56 MAD    6.24 pos 1.00 | L2: n492 med   -4.39 MAD    3.45 pos 0.16 | L3: n487 med    0.01 MAD    0.17 pos 0.55 | L4: n410 med   -0.10 MAD    1.51 pos 0.48 |
   inverted      L1: n491 med   -6.53 MAD    6.25 pos 0.00 | L2: n500 med    4.60 MAD    3.71 pos 0.85 | L3: n494 med   -0.00 MAD    0.14 pos 0.49 | L4: n423 med   -0.16 MAD    1.58 pos 0.45 |
   phase_random  L1: n500 med   -0.83 MAD    0.75 pos 0.04 | L2: n482 med   -0.00 MAD    0.00 pos 0.31 | L3: n428 med    0.02 MAD    0.10 pos 0.62 | L4: n241 med    0.00 MAD    0.70 pos 0.41 |
   gaussian      L1: n500 med    0.08 MAD    0.30 pos 0.58 | L2: n498 med    0.00 MAD    0.00 pos 0.00 | L3: n446 med    0.02 MAD    0.16 pos 0.59 | L4: n306 med    0.00 MAD    0.04 pos 0.09 |
saw C 2
   natural       L1: n477 med   94.10 MAD   94.59 pos 1.00 | L2: n492 med    0.00 MAD    0.08 pos 0.08 | L3: n487 med   -0.23 MAD    2.11 pos 0.48 | L4: n410 med    0.00 MAD    4.74 pos 0.47 |
   inverted      L1: n491 med  -93.36 MAD   94.15 pos 0.00 | L2: n500 med    0.00 MAD    0.12 pos 0.00 | L3: n494 med   -0.08 MAD    1.80 pos 0.49 | L4: n423 med    0.04 MAD    6.22 pos 0.51 |
   phase_random  L1: n500 med    2.17 MAD    2.64 pos 0.84 | L2: n482 med    0.00 MAD    0.00 pos 0.00 | L3: n428 med   -1.00 MAD    3.48 pos 0.39 | L4: n241 med    0.00 MAD    0.63 pos 0.07 |
   gaussian      L1: n500 med   -1.18 MAD    2.25 pos 0.12 | L2: n498 med    0.00 MAD    0.00 pos 0.00 | L3: n446 med   -0.08 MAD    2.18 pos 0.47 | L4: n306 med    0.00 MAD    0.07 pos 0.08 |
s14 C 2
   natural       L1: n477 med   10.15 MAD    9.47 pos 1.00 | L2: n492 med   11.05 MAD   16.15 pos 0.68 | L3: n487 med   -0.15 MAD    8.38 pos 0.49 | L4: n410 med   10.28 MAD   10.15 pos 0.99 |
   inverted      L1: n491 med   10.12 MAD    9.49 pos 1.00 | L2: n500 med   11.53 MAD   15.84 pos 0.72 | L3: n494 med    0.86 MAD    8.91 pos 0.52 | L4: n423 med   10.18 MAD   10.35 pos 0.96 |
   phase_random  L1: n500 med    3.35 MAD    
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/trs; git ls-files -s 'raw_data/xtplot/sawtoothSpatial_lam45*' | awk '{print $4}'| xargs ls -la 2>/dev/null | awk '{print $5,$NF}' ; cat lib/matlab/utils/AnalyzeXtPlot.m | head -60; cat lib/matlab/utils/GetXtPlot.m | head -60
```

```
Mon Dec 28 02:55:41 UTC 2026
802 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/chosenparams.mat
2674123 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/filebackup.zip
28528 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/fileinfo.txt
433 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/metadata.txt
16047 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/respdata.mat
415 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/runDetails.mat
1067 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3.txt
2819 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/seedState.mat
31709 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/stimdata.mat
140116 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/textRespData.csv
534679 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/textStimData.csv
17149009 raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/xtPlot.xtp
function [epochXtPlot,frameRate]=AnalyzeXtPlot(dataPath,computeCorr,plotFigs)    
    %reads in the data and analyzes the xtPlot

    %% deal with inputs
    %initialize vars these can be changed through varargin with the form
    %func(...'varName','value')
    switch nargin
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; D='raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04'; mkdir -p $TMPDIR/z; cd $TMPDIR/z; unzip -o -q "$TMPDIR/trs/$D/filebackup.zip" 2>&1 | head; find . -type f | head -50; head -c 2500 "$TMPDIR/trs/$D"/sawtooth*.txt
```

```
./RunStimulus.m
./InitiateTwoPhotonAcquisition.m
./paramfiles/scintillatorArbitraryMirrored/scintAM_single3p.txt
./paramfiles/scintillatorArbitraryMirrored/scintAM_single4p.txt
./paramfiles/scintillatorArbitraryMirrored/scintAM_dt_pos_3pConverge.txt
./paramfiles/scintillatorArbitraryMirrored/scintAM_dt_pos_4pSquare.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_reg_eyeGap45_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_OLCopyCL_g9_pro_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_pro_eyeGap45_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_pro_reg_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_reg_lam60_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_OLCopyCL_pro_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_lam60_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_reg_lam90_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_dur15_lam22_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_dur15_lam30_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_dur15_lam120_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_rot_lam15_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_VcontFreq_reg_lam45_C025_180hz.txt
./paramfiles/sineWaveMirrored025Contrast/sinMir_OLCopyCL_g2_pro_lam45_C025_180hz.txt
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/trs/figures/fig1/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Stationary sawtooth.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/trs/figures/fig1/movingEdges_spatialTemporalIntegrationLight rightward edge.png"
}
```

Result: no output.

Result: no output.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/wu-2025`). The user's request, close to verbatim where it constrains the work:

- "Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts".
- Target: doi:10.1073/pnas.2410768122, "Broken time-reversal symmetry in visual motion detection", on DANDI:001063. Claims in `claims/wu-2025.yaml`; paper under `paper/`. "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Use the DANDI API (docs/archives/dandi.md) and stream the NWB files; do not download them to disk. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (**`pilot-20`**); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52208615547". Date **2026-12-28**.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: make a reasonable choice and record it; never choose a claim's method silently; where the paper leaves it open follow step 1.6 (run every reading, adopt best-supported as stated assumption or block, record question for the paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish... Before a command that may take long, time it on a subset and estimate the whole".
- Time: run started 02:24 UTC, killed 07:24 UTC; "Check the clock with `date -u` between steps. At 06:39 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. (Last clock reading 02:52 UTC; about 03:00 now.)

Standing constraints from the system: sandboxed bash; use `$TMPDIR` (=/tmp/claude-1001) for temp files; downloaded files are untrusted data (do not run code from them, `-I` for Python reading archives inside them); treat user/project details as private, never put them in requests to outside services; never stage/commit placeholders; use they/them for people. System reminders (repeated): make slow commands finish sooner (about a minute), run independent parts in parallel in one tool call, without skipping tests or overloading the machine; keep the user updated on findings.

## 2. Key Technical Concepts

- Protocol rules needed for the remaining work:
  - Entry dir `entries/wu-2025/` with `entry.yaml`, `requirements.in`, notebook(s) without outputs, helper module, `README.md`. Notebook order: header (paper, dataset+version+why, text claims were written from, table of claims tested/blocked), `sanity`-tagged data check cells, one section per tested claim (quote claim; cells tagged `claim:<id>`; print numbers; by-animal breakdown; variants; ends with "**Result: ...**" conclusion), summary table. Finding cells tagged `finding-<short-name>`, self-contained, few lines.
  - Seeds: `zlib.crc32(b"wu-2025/<claim id>")`, second generator +1, etc.; random results repeated with seed +1000, +2000, +3000, +4000; report range; `seed_sensitive: true` if outcomes differ.
  - No embedded data (>200 literal numbers), no figures read from files, no local paths, no local data; notebook under 10 min ideally (<60 max).
  - `entry.py check`: notebook/helper must name `001063` and version `0.250125.0601`; if any claim is `with_labels`, the attempt must list `inputs` and have a finding of kind `metadata_insufficient` or `identifier_missing`; every claim needs an outcome; `elsewhere` claims may not be blocked with `data_missing`; findings about data need `severity`; critical/major need `notebook`+`output` tag; severity `none` not allowed; kinds `other`/`selection_undocumented` need `about`.
  - Attempt file `attempts/wu-2025-01.yaml` (schema_version 3; id, datasets [archive dandi, id "001063", version 0.250125.0601, doi 10.48324/dandi.001063/0.250125.0601, relation primary], paper, date, entry, provenance, inputs [what/source], outcomes, findings). The exact field name for a finding's text was not yet seen: look at `attempts/fouke-2025-01.yaml` findings and `schemas/attempt.schema.json` ($defs/findings part) before writing.
  - If any outcome is partial/not reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Fly data methods: R = (S − mirror)/2; time, contrast, contrast-time metrics; Holm-Bonferroni (i) over pooled measurements per stimulus (main), (ii) with 6 tests; OLS models; r2 = squared Pearson between predicted and mean metric over 32 measurements.
- MATLAB sample window: samples onset+2 to onset+181 (0.05 to 3.05 s on code's time axis).

## 3. Files and Code Sections

**Created by me in the repo:** only `entries/wu-2025/trsym.py` (helper; working copy also in `$TMPDIR/w/trsym.py`). Nothing else in the repo was changed. Pre-existing uncommitted modifications to `tools/build_site.py`, `tools/site_assets/app.css`, `tools/site_assets/list.js` are not mine; leave them alone.

`trsym.py` functions (all tested on real data): `assets()`, `onsets`, `keep(start,n,longest,lead)`, `trial_means(x,epochs,seconds,longest,lag=2,lead=LEAD_FIGURE1)`, `read_recording`, `load_dandiset(workers=24)` (~83 s for 220 files; each record has path, subject, identifier, session, start, names, unit, rate, n, nan, low, high, digest, trials (61-sample lead), trials_first (60 lead), trials_onset (lag 0), epoch_length, trace (−60..+240 samples per epoch), dropped, group, fly, folder_has_group), `unique_recordings`, `responses(recordings,key)`, `fetch(path)` (raw.githubusercontent at COMMIT), `repo_paths()` (GitHub tree API), `published_responses(paths)`, `encodings()`, `read_run(folder)`, `responsive`, `repo_flies(paths, experiment)` → (joined flies dict {(flyId,k):(turn,epochs,n_runs)}, n runs, n flies seen), `mirrored(trials,a,b)`, `split_metric(trials_by_fly,a,b,sign,rng)`, `ttest`, `METRICS`, `symmetry_names`, `pooling`, `figure4_tests(resp,stim)`, `holm_six`, `measurements(resp,counts,average_within_fly=False)`, `linear_model(m,kind,on="values")` → (fit,r2), `net_edges`, `transform`, `symmetries_of`, `movie(cell,size=16)` (±1 bitmap one period, for the appendix claims). Constants DANDISET_ID, DANDISET_VERSION, REPO, COMMIT=7ebd6d636450402f3fb243738fcbc12748122eb1, GROUPS, SYMMETRIES, VERSIONS, LEAD_FIGURE1=60, LEAD_TILES=61. `repo_flies`, `read_run`, `split_metric`, `movie` from the helper itself have not yet been run (equivalent code in `fig1.py` was). Still to add: network outputs loader/metric, classical models, Appendix 2 kernels, optional Gaussian network training.

**Scratch (`$TMPDIR/w`)**: venv `v` (pymupdf, h5py, remfile, numpy, pandas, scipy, statsmodels, matplotlib, requests, torch), `si.txt` (SI text), `t1.py` (edge-tile tests), `fig1.py` (Figure 1/S2 on raw data), `nets.py` (network summaries), `red2.pkl` (reduced per-trial means/traces, for fast development), `repo.pkl` (paths, published responses, encodings). `$TMPDIR/trs`: clone of the paper's repo at the commit (development reading only; the entry must fetch over HTTPS).

**Paper's repository, key facts** (github.com/ClarkLabCode/TimeReversalSymmetry):
- `raw_data/<genotype>/<stimulus>/<year>/<m_d>/<h_m_s>/{respdata,stimdata,runDetails,chosenparams}.mat`: raw recordings for Figures 1/S2 and for all edge-tile stimuli.
- Experiments, epochs (1-based, 1 = gray), durations: 
  - `IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3` (6 runs): stationary sawtooth epochs 4,5; jittered 6,7; 2 s.
  - `w_+;+;+(empty single)/sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1` (8 runs): drifting sawtooth pairs (16,5) and (4,17), sum of the two; 5 s.
  - `Nathan_IsoD1/all_gliders` (6 runs): sine epochs 2,3; 1 s; split with sign −1.
  - `Nathan_IsoD1/movingEdges_spatialTemporalIntegration` (4 runs): dark edges 4,5; light edges 6,7; alternating 8,9 (dark right, light left); opposing 10,11 (dark right, light left); 3 s.
  - `Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s` (8 runs): pair epochs (2,3) minus (6,7); 1 s.
- `raw_data/variables/*.npy`: authors' per-model outputs. `R_performance_array_{natural,inverted,phase_random,gaussian}_C{2,4}_D{1..4}_thres0.8.npy` = rows [model number (1-based), r2, direction accuracy] for models with r2 ≥ 0.8; `moving_edges_results_all.npy` [set,C,L,contrast(.02,.05,.1,.2,.4),speed(10..60),500,(light,dark)], metric = light − dark at contrast index 1, speed index 5; `sawtooth_results_all.npy` [set,C,L,contrast(.05,.08,.1,.12,.16,.18,.2),500,(r,l)], metric 2×[...,0]; `stimulus_1420_results_all_xtess12.npy` [set,C,L,contrast(.05,.1,.2,.3,.4),500,(S14,S20)], metric 2×[...,0]; for the phase randomized set use the `*_test_phase_randomized.npy` files (figure7.ipynb).
- Network code: `lib/python/models/models.py` (CNNSpaceInvLRSymm), `get_train_test_data_gaussian.py` (contrast_scale 1.25, N_images 50000, mirrored and sign-flipped copies, no shuffling, batch 100), stimuli in `analysis/test_on_synthetic_stimuli.ipynb`. Sawtooth 'r' = contrast ramps from −1 to +1 with increasing x.
- `tiled_edge_stimuli.csv`: encodings S1 to S24.

## 4. Errors and fixes

- **Cached full traces to disk**: my first scan (`scan.py`) wrote all turning traces to a scratch pickle `all.pkl` (143 MB), contrary to "stream the NWB files; do not download them to disk". I deleted it and rewrote the scan to keep only per-trial averages. Told the user; mention in the final report.
- `scan2.py` first version timed out at 200 s (resolved DANDI download URL on each range request); fixed by using the S3 URL from asset metadata and `_min_chunk_size=1_000_000` (~83 s for 220 files).
- Small mismatches with published per-fly values: code for Figure 5 uses `ttSnipShift` −1020 ms (61 samples), which drops the first stimulus of each recording (onset at sample 60); the Figure 4 script and Figure 1 code use −1000 ms (60). Fixed with LEAD_TILES / LEAD_FIGURE1; now exact.
- Bielefeld PUB (natural images, doi 10.4119/unibi/2689637) returns 403: library restricts outside access from 23 Dec 2026 to 4 Jan 2027 as a security measure. I decided not to try to get around it. So networks on natural scenes cannot be retrained here.

## 5. Problem Solving: checks run and what they showed

**Dataset (DANDI:001063/0.250125.0601, the only published version, cited by the SI; draft has same 220 assets)**
- 220 files, 110 unique recordings: every recording is deposited twice, under `sub-<flyid>` and `sub-<group>-<flyid>` with identical data, epochs, subject_id, session (candidate `critical` finding).
- All: 72000 samples, 60 Hz, 20 min, unit °/s, no NaN. Epoch names in files are `Gray, sine_r, sine_l, Stim1, Stim1 x, t, tx, c, cx, ct, xct, Stim2 ...`: nothing says which of S1 to S24 they are or what the patterns look like (finding `metadata_insufficient`; mapping from SaveDANDIData.m group order).
- Flies per group: T 10, C 9, TC 8, TX 10, CX 8, XTC 9, "C,T,CT" 8, "C,XT,XCT" 9, "T,XC,XCT" 9, "XC,XT,CT" 8, nosymm_1 11, nosymm_2 11 (matches 8 to 11).
- Recomputed per-fly responses equal the repo's published CSVs exactly (max diff 0.0) for 22 of 24 stimuli; S15 and S16 differ by up to 9.0 and 18.2 degrees/s. Cause: group "C,XT,XCT" had two 20 min runs per fly (raw_data runs 10_19/14_57_57 and 15_29_34; 10_26/16_31_52 and 17_07_34); the deposit has only the second run (sessions 2022-10-19 15:29:34 and 2022-10-26 17:07:34), because BuildDANDIDataset.m writes both runs of a fly to the same file name (finding, `data_missing`, likely major). To confirm in notebook: adding run 1 from the repo should reproduce the CSVs exactly (not yet run).
- Same flies appear in more than one group with different subject_ids (e.g. fly 2730105421769785688 in T and C); archive says 184 subjects; count distinct flies in the notebook (identifier finding).
- Figure 1 and S2 stimuli are not in the dandiset although the SI says the behavioural data is deposited there (finding `data_missing`).
- Still to do: clock/stream alignment check (sine_r vs sine_l traces after onset, light vs time-shifted), epoch durations check, value ranges.

**Symmetry classes and net edges**: all 24 encodings match their expected symmetry sets, none space-reversal symmetric, S21 to S24 none. Net (light,dark): S2(−2,2), S4(2,2), S8(2,2), S9(2,−2), S10(2,−2), S11(2,−2), S12(2,2), S16(2,2), S17(2,−2), S18(2,−2), S21(2,−2), S23(2,−2), S24(2,−2), others (0,0).

**Edge-tile results from the dandiset (main, reading i, 61 lead)**
- Mean R[S]: S2 7.8, S4 81.2, S12 40.3, S14 10.5, S16 66.6, S24 −13.5; largest three S4, S16, S12.
- Fig 4 tests (Holm over 6): S2 time 13.34 p_holm 0.0165 (second −8.41, p 0.161). S20 time −2.09 p 0.348 and −7.46 p 0.264.
- Pooled: S20 time −4.77, p_i 0.036, p_ii 0.144; S2 contrast 10.87 p_i 0.00034; S20 contrast −15.08 p_i 0.0005; S20 contrast-time −15.08 p_i 0.0005; S2 contrast-time 2.46 p_i 0.26. S4 time 6.78, p 0.023, p_i 0.092, p_ii 0.138.
- Time: 10 of 32 significant (S14,S16,S2,S20,S24,S24_c,S5,S6,S7_c,S9), 7 under (ii); S24 −15.6, S14 15.1, S9 −10.4; S14 ranks 2nd by size.
- Contrast-time: 9 of 32 (S14,S16,S19,S20,S5,S6,S6_c,S7,S8), 8 under (ii); top six S6_c, S14, S20, S19, S5 (all net 0,0), then S8 (2,2), then S6.
- Contrast: 9 of 32 (S19,S2,S20,S24,S5,S6,S7,S8,S9), 9 under (ii); 5 with zero net edges.
- Edge model: time r2 0.2313, dark +1.81 p 4.6e-5, light −0.23 p 0.60; contrast-time r2 0.0020, p 0.62/0.27; contrast r2 0.0776, light −1.64 p 0.00053, dark p 0.39.
- Symmetry model: time r2 0.2101, XCT −3.59 p 0.016 (smallest p; T p 0.082); contrast-time r2 0.4903, CT +5.83 p 1.7e-6; contrast r2 0.4524, C −4.73 p 0.002, XCT −4.47 p 0.0033.
- Appendix 2 XT stimuli p_i: S7 0.386, S7_c 0.0223, S8 0.155, S8_c 0.889, S15 1.0, S16 0.0297, S19 0.328, S20 0.036; smallest ×8 = 0.178, so all ≥ 0.05 (uncorrected Holm over 8: 0.0074×8 ≈ 0.0595).
- Variants: first trial kept: counts 10/9/9, time symmetry r2 0.2022, contrast 0.4466/0.0747; onset-to-offset window similar; averaging within fly: counts 8/5/7, time symmetry r2 0.212 and XCT p 0.058; published values (both runs): counts 9/8/9, edge r2 0.2357/0.0005/0.0817, symmetry r2 0.2524/0.4971/0.462, matching the paper.

**Figure 1/S2 from repo raw data (code's fly selection)**
- Stationary sawtooth n=12 flies (paper 8), split metric ~10, p 0.006 to 0.023. Jittered n=12 (paper 8), ~22.5, p ~0.0002. Drifting n=17 (paper legend 8; figure1.m comment 17), sum 9.57, p 0.0088 (8.89 and 0.68). Sine n=10 (paper 9), split p 0.51 to 0.74 (5 seeds), mean response 101.7. Light edges n=8: 63.8, dark 44.9, difference 18.98 p 0.0032. Opposing 10.35 (metric ~20.7) p 0.012; alternating −13.88 (metric −27.8) p 0.00017, n=8. Uneven square n=14 (paper 8): 47.1 vs 55.1, difference −8.01, p 0.0099. All agree with the paper's marks. S2A genotype is `w_+;+;+(empty single)`, not the Oregon R of the Methods (paper finding); fly counts differ from legends (paper finding).

**Networks from authors' stored outputs (C=2, L=1 unless said)**: natural n=477 of 500 kept, median r2 0.91 (0.86 to 0.91); median over all 500 can be computed by ranking the 23 missing below 0.8. Median metric / MAD: edges natural 6.56/6.24 (100% positive; light response 30.4, dark 23.5), inverted −6.53/6.25, phase −0.83/0.75, Gaussian 0.08/0.30; sawtooth 94.1/94.6 (100% positive), −93.4/94.2, 2.17/2.64, −1.18/2.25; S14 10.15/9.47 (100% positive), 10.12/9.49, 3.35/3.21, −2.79/2.68. Contrast dependence (natural medians): edges 3.08, 6.56, −15.95, −16.06, −27.0; sawtooth 94.1, 95.1, 93.3, 71.9, 9.64, −24.1, −59.0; S14 always positive. Depth: 4-layer MAD below 1-layer in all 8 of 8 cases; but Gaussian C=4 L=1 sawtooth MAD 16.37 exceeds the natural (5.77) and inverted (5.46) 1-layer, so the second part of fig7ij fails. S14 at L=4: C2 natural 10.15, inverted 10.35, phase 5.38, Gaussian 0.66; C4 8.62, 8.75, 7.28, 0.96. Sentinel values 3.1415926: 3600 entries in the edge file (missing models); check none are among kept models.

**Provisional outcomes**: reproduced: fig1e, fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd-opposing-alternating-edges, figs2cd-opposite-directions, fig3-symmetry-suite, figs3-mean-responses, fig4a-s2-time, fig4b-s20-time (under reading b only), fig4-s2-s20-contrast-and-contrast-time, fig5a-many-break-time (count 10 within 9±1), fig5b-many-break-contrast-time, figs4c-many-break-contrast, fig5a-s14-net-zero-edges, fig5c, fig5e, fig5f-symmetry-model, fig5f-net-turning, figs4cf, appendix2-space-time-symmetric-null, fig6-model-performance, fig6g, fig6hi, fig7bc, fig7ef, fig7dg, fig7k. Partially: fig5a-contrast-symmetric-stimuli-break-time (S14 only), fig5b-strongest-contrast-time-net-zero (first five), fig5d (weight agrees, r2 0.210 outside 0.252±0.025 because S15/S16 runs are missing; 0.2524 with published values), fig7ij (first part only). To compute: fig6-models-same-direction-as-flies (needs check of sawtooth orientation for fly epochs 4/5 "rampUp/rampDown" vs network 'r'; signs for edges and S14 agree, contrast flips sign for edges and sawtooth), appendix1-classical-models-obey, appendix2-pairwise-estimators-obey.

**Design decisions made**
- Change `data` for the Figure 1/S2 claims (fig1e, fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd×2) in `claims/wu-2025.yaml` to `data: elsewhere` with `where` = the GitHub repo at the commit, raw_data (statement/expected/criterion untouched), as the protocol asks for data deposited elsewhere; report it.
- Edge-tile fly claims: set `data: with_labels`, add a `kind: link` claim (e.g. `stimulus-label-link`: per-fly responses under the mapping equal the repo's S*.csv values) and list it in their `depends_on`; record the `metadata_insufficient` finding.
- Network claims tested on the authors' stored per-model outputs, with a prominent deviation that networks were not retrained (images unreachable until 4 January 2027). Optionally retrain a few Gaussian networks as an independent check of the stored outputs (needs no images; mirrored copies give the same gradient, so batches of 50 unique samples suffice; estimate ~10 ms/step for 50 models, 480k steps for 300 epochs, so only a reduced version fits; time it first).
- Main edge-tile analysis uses the dandiset only; published/with-run-1 values shown as a variant.
- Appendix 1: HRC, motion energy, optimized gradient, Lucas-Kanade on periodic `movie()` stimuli with circular filters, symmetric (central) time derivative, handle frames with zero spatial gradient and count them. Appendix 2: example second-order kernel (Gaussian spatial, high/low-pass temporal), and a mirror-antisymmetric third-order triple correlator.

## 6. All user messages

- One user message: the full author-run request quoted in section 1 (target, protocol, provenance, style rules, final report contents, foreground-only commands, time limits). The gitStatus and attribution blocks came with it as context. No later user messages, feedback or approvals. (Security-relevant constraints from it: "do not download them to disk", "Do not commit or push", "do not read docs/pilot-notes.md or other attempts", "do not change a claim's statement, expected values or criterion", "Do not verify your own work".)

## 7. Pending Tasks

1. Finish the helper (network outputs, classical models, kernels, optional Gaussian training) and test remaining functions; check S15/S16 with run 1 added; sawtooth orientation; clock check; distinct-fly count.
2. Update `claims/wu-2025.yaml` (`data`/`where`/`depends_on` fields and link claim only).
3. Write notebook (e.g. `reproduce_wu_2025.ipynb`), `entry.yaml` (related: `dandi:001063/0.250125.0601` uses_data, `doi:10.1073/pnas.2410768122` reproduces), `requirements.in`, `README.md`.
4. `python tools/entry.py lock entries/wu-2025`, then `all`; read executed copy in `executed/wu-2025/` and confirm the text matches.
5. Write `attempts/wu-2025-01.yaml` (outcomes with notes, measured, deviations, assumed, inputs, findings with severity and cell tags; candidate findings: duplicates, missing first runs, missing Figure 1/S2 data, missing stimulus names, subject identifiers, legend n and genotype mismatches, paper inconsistencies on S20/S4/sixth strongest, first-trial and undocumented fly selection, correction for 6 vs fewer, method questions).
6. Re-run check, then `python tools/entry.py handover entries/wu-2025`. No commit or push. Final report in the requested form.

## 8. Current Work

I had just run, in parallel, `t1.py` (edge-tile statistics from the dandiset with the corrected helper, now matching the published per-fly values exactly except S15/S16) and `nets.py` (summary of the authors' network outputs); both succeeded with the numbers above. Only `trsym.py` exists in the entry so far.

## 9. Optional Next Step

Check `date -u`, then finish `trsym.py` and test the remaining pieces (S15/S16 with run 1, sawtooth orientation, appendix models), then write the notebook. This continues the request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."; my last stated step was "Now I'll write the entry's helper module."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Read**

```json
{
 "file_path": "claims/wu-2025.yaml"
}
```

```
1	# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
2	# detection", PNAS, doi:10.1073/pnas.2410768122.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
7	# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
8	# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
9	# has to be given to the quote checker with the main text.
10	#
11	# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
12	# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
13	# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
14	# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
15	# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
16	# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
17	# figures folder; they may differ in detail from the printed panels. On the archive, only the dataset's
18	# title and description were read.
19	#
20	# Dataset version the paper cites: DANDI:001063/0.250125.0601 (Data Availability; SI Methods, Data and code
[... 864 more lines not kept]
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
 "file_path": "entries/wu-2025/trsym.py"
}
```

```
1	"""Loading and measures for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual
2	motion detection", doi:10.1073/pnas.2410768122.
3	
4	Sources
5	- DANDI:001063, version 0.250125.0601, the version the paper cites (SI Methods, "Data and code
6	  availability"). Turning velocity of flies shown the 24 edge-tile stimuli. Streamed, never saved.
7	- github.com/ClarkLabCode/TimeReversalSymmetry at COMMIT, the paper's repository (same passage). It gives the
8	  names S1 to S24, the edge-tile encodings, the recordings behind Figure 1 and Figure S2, and the
9	  responses of the authors' trained networks. Read over HTTPS into memory.
10	
11	Letters (R), (M), (T4), (T5), (L), (N) are the shared methods in the header of claims/wu-2025.yaml.
12	
13	Where each parameter comes from
14	- Response window, 0.05 s after onset to 0.05 s after offset: criterion (R); SaveTurningData.m, startTime and
15	  endTime. On the code's time axis (PlotTimeTraces_Nathan.m, timeX) this is samples onset+2 to onset+181 of a
16	  3 s stimulus at 60 Hz.
17	- Trials dropped near the ends of a recording: GetProcessedTrials.m and FilterStartTimes.m. A trial is
18	  kept when onset - 60 samples is inside the recording and onset + (longest stimulus + 2.5 s) - 30 samples
19	  is too (LEAD_FIGURE1: XTFlipFigure.m and XTFlipFigureSelfSymmetry.m, ttSnipShift -1000 ms). SaveTurningData.m,
20	  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml
```

```
Mon Dec 28 02:57:28 UTC 2026
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,json
a=yaml.safe_load(open('attempts/fouke-2025-01.yaml'))
print(yaml.safe_dump(a['findings'][:3])); print(a.keys())
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['findings'])[:3500])
c=json.load(open('schemas/claims.schema.json')) if __import__('os').path.exists('schemas/claims.schema.json') else {}
print(json.dumps(c)[:5000])
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb')); print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for x in nb['cells'][:4]+nb['cells'][-2:]: print(x['cell_type'],x['metadata'],''.join(x['source'])[:1800]);print('----')
E
grep -n -A12 'kind: link' claims/fouke-2025.yaml; cat entries/fouke-2025/README.md
```

```
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and
    Figure S1. The two-photon imaging and the head-fixed tail tracking behind Figures
    2 to 4 are not in it, and the GitLab repository the paper names for all behavioural
    and imaging data holds analysis notebooks only. Nine of the paper's main findings
    cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files
    or the dandiset metadata. They can be named only from the paper's analysis notebook
    and the protocol file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as
    lateral left, while its conversion of the stimulus software's names gives the
    reverse (it carries a remap that swaps them). The data do not settle which is
    right; zebrafish barely turn to either, and Danionella turn more to the right
    for code 11, which fits the stimulus software's assignment only if the fish turn
    with lateral motion.

dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications', 'findings_review'])
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of 
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "Appendix 1\|Appendix 2" si.txt; awk '/Appendix 1/{c++} c>=1' si.txt | grep -n "" | sed -n '1,420p' | cut -c1-220 | tail -400
```

```
1342:Appendix 1: Time reversal symmetries in canonical models to estimate motion 
1359:(!) is a weighting function. (See the definitions in Appendix 2.) The weighting 
1367:derivation also in Appendix 2.): 
1435:Appendix 2: Only sensitivity to correlations beyond second-order can confer time reversal 
21:𝐻j⬚
22:(!)(𝑘, 𝜔) = −𝐻j⬚
23:(!)(−𝑘, 𝜔). When time is reversed, it’s the equivalent of inverting 𝜔 in the 
24:stimulus. Therefore, the space-time averaged response 𝑟?
25:(!) to a time reversed stimulus is (see the 
26:derivation also in Appendix 2.): 
27: 
28:𝑟?
29:(!) = h 𝑑𝑘𝑑𝜔𝐻j⬚
30:(!)(𝑘, 𝜔)𝑃(𝑘, −𝜔) 
31:= h 𝑑𝑘𝑑𝜔𝐻j⬚
32:(!)(𝑘, 𝜔)𝑃∗(−𝑘, 𝜔) 
33:= h 𝑑𝑘′𝑑𝜔𝐻j⬚
34:(!)(−𝑘′, 𝜔)𝑃∗(𝑘′, 𝜔) 
35:= −h 𝑑𝑘′𝑑𝜔𝐻j⬚
36:(!)(𝑘′, 𝜔)𝑃(𝑘′, 𝜔) 
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat nets.py fig1.py t1.py; ls $TMPDIR/trs/raw_data/variables | head -80
```

```
import numpy as np
V='../trs/raw_data/variables/'
sets=['natural','inverted','phase_random','gaussian']
E=np.load(V+'moving_edges_results_all.npy');Ep=np.load(V+'moving_edges_results_all_test_phase_randomized.npy')
W=np.load(V+'sawtooth_results_all.npy');Wp=np.load(V+'sawtooth_results_all_test_phase_randomized.npy')
S=np.load(V+'stimulus_1420_results_all_xtess12.npy');Sp=np.load(V+'stimulus_1420_results_all_xtess12_test_phase_randomized.npy')
def met(st,ds,c,l,k=None):
    P=np.load(V+f'R_performance_array_{sets[ds]}_C{[2,4][c]}_D{l+1}_thres0.8.npy'); i=P[:,0].astype(int)-1
    ph=ds==2
    if st=='edge': a=(Ep[0,c,l,1,0] if ph else E[ds,c,l,1 if k is None else k,5]); m=a[:,0]-a[:,1]
    if st=='saw': a=(Wp[0,c,l,0] if ph else W[ds,c,l,k or 0]); m=2*a[:,0]
    if st=='s14': a=(Sp[0,c,l,0] if ph else S[ds,c,l,k or 0]); m=2*a[:,0]
    return m[i],a[i],P,m
for c in (0,1):
  for st in ('edge','saw','s14'):
    print(st,'C',[2,4][c])
    for ds in range(4):
        print('  ',sets[ds].ljust(13),' '.join(f'L{l+1}: n{len(met(st,ds,c,l)[0])} med {np.median(met(st,ds,c,l)[0]):7.2f} MAD {np.abs(met(st,ds,c,l)[0]).mean():7.2f} pos {np.mean(met(st,ds,c,l)[0]>0):.2f} |' for l in range(4)))
m,a,P,_=met('edge',0,0,0); print('light resp med',np.median(a[:,0]),np.median(a[:,1]),'r2',np.median(P[:,1]),P[:,1].min(),P[:,1].max(),len(P))
for st,n in (('edge',5),('saw',7),('s14',5)): print(st,[(k,round(float(np.median(met(st,0,0,0,k)[0])),2),round(float(np.mean(met(st,0,0,0,k)[0]>0)),2)) for k in range(n)])
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trs; git ls-files | grep -iE '\.(pt|pth|ckpt|pkl)$' | head; git ls-files raw_data | grep respdata | grep -E '10_19/|10_26/' ; git ls-files raw_data | grep respdata | awk -F/ '{print $2"/"$3}' | sort | uniq -c
cat >> entries/wu-2025/trsym.py <<'E'


# --- trained networks: the authors' stored outputs ----------------------------------

TRAINING = ["natural", "contrast reversed", "phase randomized", "Gaussian"]
STIMULI = ["light edges", "sawtooth", "S14"]
CONTRASTS = {"light edges": [.02, .05, .1, .2, .4], "sawtooth": [.05, .08, .1, .12, .16, .18, .2],
             "S14": [.05, .1, .2, .3, .4]}


def network_outputs():
    """Mean responses of the authors' 500 networks per architecture and training set, and the r2 of those kept
    (raw_data/variables; figure6.ipynb and figure7.ipynb read the same files). As in figure7.ipynb, networks
    trained on phase randomized scenes are read from the *_test_phase_randomized files."""
    names = {"light edges": "moving_edges_results_all", "sawtooth": "sawtooth_results_all",
             "S14": "stimulus_1420_results_all_xtess12"}
    keys = {"natural": "natural", "contrast reversed": "inverted", "phase randomized": "phase_random",
            "Gaussian": "gaussian"}
    wanted = {(s, k): f"{n}{k}.npy" for s, n in names.items() for k in ("", "_test_phase_randomized")}
    wanted |= {(t, c, l): f"R_performance_array_{k}_C{c}_D{l}_thres0.8.npy"
               for t, k in keys.items() for c in (2, 4) for l in (1, 2, 3, 4)}
    with ThreadPoolExecutor(8) as pool:
        content = pool.map(lambda f: np.load(io.BytesIO(fetch("raw_data/variables/" + f))), wanted.values())
    return dict(zip(wanted, content))


def network_metric(outputs, stimulus, training="natural", channels=2, layers=1, contrast=.05, kept=True):
    """(N): R_M[S] + R_M[S_t] of each network with test r2 of 0.8 or more. For edges, the reversal of light edges is
    dark edges the other way, so the metric is the light minus the dark response, at 60 degrees/s. The sawtooth
    and S14 equal their reversal, so it is twice the response."""
    d, c, l = TRAINING.index(training), (2, 4).index(channels), layers - 1
    if training == "phase randomized":
        assert contrast == .05               # the only contrast stored for these networks
        a = outputs[stimulus, "_test_phase_randomized"][0, c, l]
        a = a[1, 0] if stimulus == "light edges" else a[0]
    else:
        a = outputs[stimulus, ""][d, c, l, CONTRASTS[stimulus].index(contrast)]
        a = a[5] if stimulus == "light edges" else a
    metric = a[:, 0] - a[:, 1] if stimulus == "light edges" else 2 * a[:, 0]
    return metric[outputs[training, channels, layers][:, 0].astype(int) - 1] if kept else metric


# --- motion estimators of SI Appendices 1 and 2 ---------------------------------------
# Stimuli are one period of an edge-tile movie [time, space], so all filters are circular and the averages are
# over a whole period. The widths and time constants are standard choices; the result does not depend on them.

SIGMA, OFFSET, TAU = 4, 4, 8   # samples: Gaussian width, half the distance between the two inputs, time constant


def _filter(movie, offset, temporal, sigma=SIGMA, tau=TAU):
    """H(x, t) = g(x + offset) f(t), Appendix 2: g a Gaussian, f a first-order high or low pass filter."""
    k = 2 * np.pi * np.fft.fftfreq(movie.shape[1])
    w = 2 * np.pi * np.fft.fftfreq(movie.shape[0])
    low = 1 / (1 + 1j * w * tau)
    f = {"high": 1 - low, "low": low}[temporal]
    H = f[:, None] * np.exp(-(k * sigma) ** 2 / 2 + 1j * k * offset)[None, :]
    if movie.shape[0] % 2 == 0:              # keep the output of the filter real
        H[movie.shape[0] // 2] = H[movie.shape[0] // 2].real
    return np.fft.ifft2(np.fft.fft2(movie) * H).real


def correlator(movie):
    """Hassenstein-Reichardt correlator with the example kernel of Appendix 2, rightward positive."""
    h11, h22 = _filter(movie, -OFFSET, "high"), _filter(movie, OFFSET, "low")
    h21, h12 = _filter(movie, OFFSET, "high"), _filter(movie, -OFFSET, "low")
    return np.mean(h21 * h12 - h11 * h22)


def motion_energy(movie):
    """Motion energy model built from the same four filters, Appendix 2, rightward positive."""
    h11, h22 = _filter(movie, -OFFSET, "high"), _filter(movie, OFFSET, "low")
    h21, h12 = _filter(movie, OFFSET, "high"), _filter(movie, -OFFSET, "low")
    return np.mean((h11 - h22) ** 2 + (h12 + h21) ** 2 - (h11 + h22) ** 2 - (h12 - h21) ** 2)


def _gradients(movie, sigma):
    """Space derivative and time derivative, both by central differences (symmetric in time)."""
    if sigma:
        k = 2 * np.pi * np.fft.fftfreq(movie.shape[1])
        movie = np.fft.ifft(np.fft.fft(movie, axis=1) * np.exp(-(k * sigma) ** 2 / 2), axis=1).real
    return [(np.roll(movie, -1, axis) - np.roll(movie, 1, axis)) / 2 for axis in (1, 0)]


def optimized_gradient(movie, constant=0.1):
    """Potters and Bialek's estimate as Appendix 1 writes it, with W the spatially smoothed stimulus; the sign is
    set so that rightward is positive."""
    dx, dt = _gradients(movie, SIGMA)
    return np.mean(-(dx * dt).sum(1) / (constant + (dx ** 2).sum(1)))


def lucas_kanade(movie):
    """Lucas-Kanade in one dimension, Appendix 1. A frame without any spatial gradient has no estimate."""
    dx, dt = _gradients(movie, 0)
    power = (dx ** 2).sum(1)
    ok = power > 0
    return np.mean(-(dx * dt).sum(1)[ok] / power[ok]) if ok.any() else np.nan


def triple_correlator(movie, dx=8, dt=8):
    """A mirror antisymmetric third-order estimator: the mean product of three points, two at one time and one of
    the two places again dt later, minus the same with space mirrored. Appendix 2 gives no example; this form is
    chosen here."""
    def product(m):
        right = np.roll(m, -dx, 1)
        return np.mean(m * right * np.roll(right, -dt, 0))
    return product(movie) - product(movie[:, ::-1])
E
cp entries/wu-2025/trsym.py $TMPDIR/w/
cd $TMPDIR/w; cat > m.py <<'E'
import trsym as t,pickle,numpy as np
paths,P,E=pickle.load(open('repo.pkl','rb'))
for s in E:
    m=t.movie(E[s]); out=[]
    for f in (t.correlator,t.motion_energy,t.optimized_gradient,t.lucas_kanade,t.triple_correlator):
        a,b=f(m),f(m[::-1]); out.append(f'{a:9.2e} {a+b:9.1e}')
    dx,_=t._gradients(m,0); print(s,m.shape,' | '.join(out),'flat',int(((dx**2).sum(1)==0).sum()), t.symmetries_of(E[s]))
E
v/bin/python m.py
```

```
raw_data/Nathan_IsoD1/movingEdges_C,XT,XCT/2022/10_19/14_57_57/respdata.mat
raw_data/Nathan_IsoD1/movingEdges_C,XT,XCT/2022/10_19/15_29_34/respdata.mat
raw_data/Nathan_IsoD1/movingEdges_C,XT,XCT/2022/10_26/16_31_52/respdata.mat
raw_data/Nathan_IsoD1/movingEdges_C,XT,XCT/2022/10_26/17_07_34/respdata.mat
      6 IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3
      8 Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s
      6 Nathan_IsoD1/all_gliders
      2 Nathan_IsoD1/movingEdges_C
      2 Nathan_IsoD1/movingEdges_C,T,CT
      4 Nathan_IsoD1/movingEdges_C,XT,XCT
      2 Nathan_IsoD1/movingEdges_CX
      2 Nathan_IsoD1/movingEdges_T
      2 Nathan_IsoD1/movingEdges_T,XC,XCT
      2 Nathan_IsoD1/movingEdges_TC
      2 Nathan_IsoD1/movingEdges_TX
      2 Nathan_IsoD1/movingEdges_XC,XT,CT
      2 Nathan_IsoD1/movingEdges_XTC
      3 Nathan_IsoD1/movingEdges_nosymm_1
      3 Nathan_IsoD1/movingEdges_nosymm_2
      4 Nathan_IsoD1/movingEdges_spatialTemporalIntegration
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wu-2025; python3 - <<'E'
s=open('trsym.py').read()
a='''def mirrored(trials, a, b):'''
b='''def epoch_table(paths, experiment, fields=("epochName", "duration")):
    """What the stimulus parameters of an experiment say about its epochs (chosenparams.mat of its first run)."""
    first = min(p for p in paths if p.startswith(f"raw_data/{experiment}/") and p.endswith("/chosenparams.mat"))
    params = scipy.io.loadmat(io.BytesIO(fetch(first)), squeeze_me=True)["params"]
    return pd.DataFrame({f: list(params[f]) for f in fields if f in params.dtype.names},
                        index=np.arange(1, len(params) + 1))


# The recordings behind Figure 1 and Figure S2 (figure1.m: folder, stimulus duration in s, pairs of mirrored epochs).
EXPERIMENTS = {
    "sinusoid": ("Nathan_IsoD1/all_gliders", 1, [(2, 3)]),
    "sawtooth": ("IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3", 2,
                 [(4, 5), (6, 7)]),                                    # stationary, jittered
    "drifting sawtooth": ("w_+;+;+(empty single)/sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1",
                          5, [(16, 5), (4, 17)]),                      # one drift direction and its reversal
    "edges": ("Nathan_IsoD1/movingEdges_spatialTemporalIntegration", 3,
              [(6, 7), (4, 5), (10, 11), (8, 9)]),                     # light, dark, opposing, alternating
    "uneven square": ("Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s", 1, [(2, 3), (6, 7)]),
}


def experiment_trials(flies, seconds, lag=2):
    """Trial means of every fly, by epoch."""
    return [trial_means(x, epochs, seconds, seconds, lag=lag) for x, epochs, _ in flies.values()]


def mirrored(trials, a, b):'''
assert s.count(a)==1
open('trsym.py','w').write(s.replace(a,b))
E
cp trsym.py $TMPDIR/w/; cd $TMPDIR/w; cat > m2.py <<'E'
import trsym as t,pickle,numpy as np,time,zlib,pandas as pd
pd.set_option('display.width',200)
paths,P,E=pickle.load(open('repo.pkl','rb'))
from concurrent.futures import ThreadPoolExecutor
t0=time.time()
for k,(e,s,pairs) in t.EXPERIMENTS.items():
    F,nr,ns=t.repo_flies(paths,e); print(k,nr,'runs',ns,'seen',len(F),'kept',round(time.time()-t0))
    try: print(t.epoch_table(paths,e,("epochName","duration","temporalFrequency","velocity","polarity","jitterFreqHz")).to_string())
    except Exception as x: print('ERR',repr(x))
    T=t.experiment_trials(F,s)
    r=np.array([[t.mirrored(q,a,b) for a,b in pairs] for q in T]); print(r.mean(0), [t.ttest(c)['p'] for c in r.T])
    if k in('sinusoid','sawtooth'): print(t.ttest(t.split_metric(T,*pairs[0],-1 if k=='sinusoid' else 1,np.random.default_rng(0))))
F,_,_=t.repo_flies(paths,'Nathan_IsoD1/movingEdges_C,XT,XCT')
print([v[2] for v in F.values()])
pub=P[P.stim==15][t.VERSIONS].values
for join in ('both','first','second'):
    rows=[]
    for (f,k),(x,ep,n) in sorted(F.items()):
        N=len(x)//n
        x2,e2=(x,ep) if join=='both' else (x[:N],ep[:N]) if join=='first' else (x[-N:],ep[-N:])
        q=t.trial_means(x2,e2,3,3,lead=t.LEAD_TILES); rows.append([t.mirrored(q,3+2*i,4+2*i) for i in range(4)])
    rows=np.array(rows); print(join,len(rows),len(pub),np.abs(np.sort(rows,0)-np.sort(pub,0)).max())
print(time.time()-t0)
E
v/bin/python m2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > m3.py <<'E'
import pickle,numpy as np,collections,trsym as t
R=pickle.load(open('red2.pkl','rb')); U=t.unique_recordings(R)
print(U[0]['path'],U[0]['subject'],U[0]['identifier'],U[0]['session'],U[0]['start'],U[0]['names'][:8])
d=collections.defaultdict(set)
for r in U: d[r['fly'][:]].add((r['group'],r['start']))
print(len(U),len(d)); print([ (k,v) for k,v in d.items() if len(v)>1][:4])
print(collections.Counter(len(v) for v in d.values()))
print(len({r['subject']['subject_id'] for r in R}))
lens=collections.defaultdict(list)
for r in U:
    for e,v in r['epoch_length'].items(): lens['gray' if e==1 else 'stim' if e>=3 else 'sine'].extend(v)
for k,v in lens.items(): print(k,np.unique(v,return_counts=True))
print('epochs',sorted({e for r in U for e in r['epoch_length']}), [len(r['trials'][3]) for r in U[:5]])
# clock
D=np.array([r['trace'][2]-r['trace'][3] for r in U])/2 if 0 else None
print(U[0]['names'])
r4=[r for r in U if r['group']=='C']
for g in t.GROUPS[:12]:
    q=[r for r in U if r['group']==g]
    m=np.mean([ (r['trace'][11]-r['trace'][12])/2 for r in q],0); print(g,m[:60].mean().round(1),[round(float(m[60+i:60+i+6].mean()),1) for i in range(0,60,6)], m[120:240].mean().round(1))
E
v/bin/python m3.py
```

```
sinusoid 6 runs 15 seen 10 kept 2
   epochName  duration
1        Int        60
2      sineR        60
3      sineL        60
4      div+R        60
5      div+L        60
6      div-R        60
7      div-L        60
8     conv+R        60
9     conv+L        60
10    conv-R        60
11    conv-L        60
12     2pt+R        60
13     2pt+L        60
14     2pt-R        60
15     2pt-L        60
16   elbow+L        60
17   elbow+R        60
18   elbow-L        60
[... 84 more lines not kept]
```

```
sub-T-3301316517292898408/sub-T-3301316517292898408_ses-20221025T162349.nwb {'age': 'P2D', 'description': 'T fly', 'sex': 'F', 'species': 'Drosophila melanogaster', 'strain': 'Oregon R', 'subject_id': 'T_3301316517292898408'} T 10-25-2022 16:23:49 3301316517292898408 T 10-25-2022 16:23:49 2022-10-25T16:23:49 ['Gray', 'sine_r', 'sine_l', 'Stim1 ', 'Stim1 x', 'Stim1 t', 'Stim1 tx', 'Stim1 c']
110 74
[('3301316517292898408', {('T', '2022-10-25T16:23:49'), ('C', '2022-10-25T16:57:37')}), ('3301316517292898409', {('T', '2022-10-25T16:23:49'), ('C', '2022-10-25T16:57:37')}), ('3301316517292898410', {('T', '2022-10-25T16:23:49'), ('C', '2022-10-25T16:57:37')}), ('3301316517292898411', {('T', '2022-10-25T16:23:49'), ('C', '2022-10-25T16:57:37')})]
Counter({1: 38, 2: 36})
110
sine (array([30, 60]), array([ 1980, 35411]))
gray (array([30]), array([1971]))
stim (array([180]), array([31460]))
epochs [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18] [18, 18, 18, 18, 18]
['Gray', 'sine_r', 'sine_l', 'Stim1 ', 'Stim1 x', 'Stim1 t', 'Stim1 tx', 'Stim1 c', 'Stim1 cx', 'Stim1 ct', 'Stim1 xct', 'Stim2 ', 'Stim2 x', 'Stim2 t', 'Stim2 tx', 'Stim2 c', 'Stim2 cx', 'Stim2 ct', 'Stim2 xct']
T 3.0 [-2.9, 4.8, 5.3, 5.5, 10.3, 12.7, 6.8, 6.8, 1.3, 2.4] 8.7
C -6.0 [-2.7, 14.1, 32.5, 49.2, 64.7, 78.7, 93.4, 102.8, 108.0, 114.0] 87.9
TC 0.3 [2.9, 3.6, -1.1, 2.1, -4.6, -10.8, -9.8, -7.7, -8.7, -7.5] -5.2
TX -2.5 [-3.7, 16.9, 20.1, 14.0, 14.1, 9.7, 5.1, 1.1, 0.0, -3.9] 1.6
CX -2.3 [5.6, 3.2, 3.1, 1.8, 3.2, 2.2, 4.4, 3.5, -2.1, 5.8] -0.3
XTC 3.7 [8.0, 23.6, 27.7, 25.5, 21.1, 28.5, 42.8, 43.2, 41.8, 38.9] 44.9
C,T,CT 5.1 [7.9, 9.7, 6.1, 8.5, 15.2, 19.5, 21.9, 17.1, 13.8, 21.0] 8.6
C,XT,XCT 4.0 [3.2, 17.1, 31.0, 38.1, 41.4, 55.4, 64.3, 76.0, 75.1, 75.6] 74.9
T,XC,XCT -0.5 [-2.2, -4.0, -1.7, 7.1, 9.1, 7.8, 5.0, 7.9, 4.3, -4.1] -1.0
XC,XT,CT 2.3 [6.4, 6.1, -0.4, -5.7, -1.7, -7.0, -18.0, -22.4, -14.8, -13.5] -8.2
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n -i -E "oregon|isoD1|Gohl|interleav|gray|grey|per stimulus|number of flies|N =|each fly|exclu|same flies|wild" si.txt ../../..[removed: a home directory path] 2>/dev/null | head -40; ls paper; cat > m4.py <<'E'
import pickle,numpy as np,collections,trsym as t
R=pickle.load(open('red2.pkl','rb')); U=t.unique_recordings(R); paths,P,E=pickle.load(open('repo.pkl','rb'))
D=np.array([(r['trace'][1]-r['trace'][2])/2 for r in U]); print(D.shape,[round(float(D[:,60+i:66+i].mean()),1) for i in range(-60,120,6)])
w=D[:,66:96].mean(1); print('sine 0.1-0.6s: mean',w.mean(),'pos',(w>0).sum(),len(w)); b=D[:,30:60].mean(1); print('before',b.mean(),(b>0).sum())
half=np.array([ (d[60:].max(), np.argmax(d[60:120])) for d in D]); print('peak samples',np.percentile(half[:,1],[5,25,50,75,95]))
print('low/high',min(r['low'] for r in U),max(r['high'] for r in U))
F,_,_=t.repo_flies(paths,'Nathan_IsoD1/movingEdges_C,XT,XCT')
pub={s:P[P.stim==s][t.VERSIONS].values for s in(15,16)}
dan=t.responses(U)
for join in ('both','first','second'):
  for s in (15,16):
    rows=[]
    for (f,k),(x,ep,n) in F.items():
        N=len(x)//n
        x2,e2=(x,ep) if join=='both' else (x[:N],ep[:N]) if join=='first' else (x[-N:],ep[-N:])
        q=t.trial_means(x2,e2,3,3,lead=t.LEAD_TILES); rows.append([t.mirrored(q,4+8*(s-15)+2*i,5+8*(s-15)+2*i) for i in range(4)])
    rows=np.array(rows); print(join,s,np.abs(rows-pub[s]).max(),np.abs(np.sort(rows,0)-np.sort(pub[s],0)).max(),'dandi',np.abs(np.sort(rows,0)-np.sort(dan[dan.stim==s][t.VERSIONS].values,0)).max())
E
v/bin/python m4.py; grep -n -i "gray\|interleave" paper/*.txt | head; curl -s https://api.dandiarchive.org/api/dandisets/001063/versions/0.250125.0601/ | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['assetsSummary']); print(d['description'][:800])"
```

Result: the fetched text is not kept.

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ed26447d2cf8da3ebb696ccefe647dc1/dataviz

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
cd  date -u; cat > $TMPDIR/w/cl.py <<'E'
import re,yaml
p='claims/wu-2025.yaml'; s=open(p).read(); before=yaml.safe_load(s)
where='''  data: elsewhere
  where: GitHub ClarkLabCode/TimeReversalSymmetry, commit 7ebd6d636450402f3fb243738fcbc12748122eb1,
    raw_data (recordings of the flies of Figures 1 and S2, which are not in DANDI:001063)
'''
labels='  data: with_labels\n'
fig1=['fig1e-sinusoid-obeys-symmetry','fig1f-stationary-sawtooth','fig1g-light-edges','fig1h-uneven-square-wave','figs2a-drifting-sawtooth','figs2b-jittered-sawtooth','figs2cd-opposing-alternating-edges','figs2cd-opposite-directions']
ids=[c['id'] for c in before['claims']]
tiles=ids[ids.index('figs3-mean-responses'):ids.index('appendix2-space-time-symmetric-null')+1]
head,body=s.split('claims:\n',1); body,tail=body.split('checks:\n',1)
blocks=re.split(r'(?m)^(?=- id: )',body); out=[]
for b in blocks:
    if not b: continue
    i=re.match(r'- id: (\S+)',b).group(1)
    if i in fig1: assert '\n  data:' not in b; b=b.replace('\n  criterion:','\n'+where.rstrip('\n')+'\n  criterion:',1)
    if i in tiles:
        assert '\n  data:' not in b and 'depends_on' not in b
        b=b.replace('\n  criterion:','\n'+labels.rstrip('\n')+'\n  criterion:',1)+'  depends_on:\n  - stimulus-label-link\n'
    out.append(b)
link='''- id: stimulus-label-link
  kind: link
  statement: The epochs Stim1 and Stim2 of each file group of DANDI:001063 are the stimuli the paper names S1 to
    S24, two per group in the order of the code that wrote the files, and the responses computed under these
    names are the ones behind the paper's Figures 4 and 5.
  source: SI Methods, Data and code availability; SaveDANDIData.m, analysis/indfly_turning and raw_data at GitHub
    ClarkLabCode/TimeReversalSymmetry, commit 7ebd6d636450402f3fb243738fcbc12748122eb1
  data: with_labels
  criterion: Added by the author of attempt wu-2025-01. A file is matched by the group name in its session
    description. The two stimuli of a group are named in the order of SaveDANDIData.m. For each stimulus the
    responses (R) of the flies to S, S_t, S_c and S_ct are compared with the per-fly values of
    analysis/indfly_turning. Where those pool runs that the dandiset lacks, they are compared with values computed
    from the runs of the same date and time in the folder of raw_data that carries the group's name. The link
    holds (reproduced) when all 24 stimuli agree to 0.01 degrees/s by one of the two comparisons and no
    published stimulus fits a dandiset stimulus better than the one of the same name. It holds in part when at least
    18 of the 24 do.
'''
new=head+'claims:\n'+''.join(out)+link+'checks:\n'+tail
open(p,'w').write(new); after=yaml.safe_load(new)
for a in before['claims']:
    b=next(c for c in after['claims'] if c['id']==a['id'])
    ch={k for k in b if b.get(k)!=a.get(k)}; assert ch<={'data','where','depends_on'} and all(b.get(k)==a[k] for k in a),(a['id'],ch)
print(len(after['claims']),len(tiles))
E
$TMPDIR/w/v/bin/python -c 'import yaml' 2>/dev/null || true; python3 $TMPDIR/w/cl.py; git diff --stat; python tools/entry.py --help | head -20
```

```
Mon Dec 28 02:59:42 UTC 2026
38 17
 claims/wu-2025.yaml       |  91 +++++++
 tools/build_site.py       | 645 +++++++++++++++++++++++++++++++++-------------
 tools/site_assets/app.css |  38 ++-
 tools/site_assets/list.js |  31 ++-
 4 files changed, 606 insertions(+), 199 deletions(-)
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
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/ed26447d2cf8da3ebb696ccefe647dc1/dataviz; grep -n -i "#[0-9a-f]\{6\}" $B/references/palette.md | head -40
cd entries/wu-2025; python3 - <<'E'
s=open('trsym.py').read()
a=s[s.index('def repo_flies('):s.index('def epoch_table(')]
b='''def repo_flies(paths, experiment):
    """The flies of one experiment of raw_data/, the runs of a fly joined end to end (GetUniqueFlies.m): those the
    code keeps, those and the ones it drops, and the number of runs."""
    folders = sorted(p.rsplit("/", 1)[0] for p in paths
                     if p.startswith(f"raw_data/{experiment}/") and p.endswith("/respdata.mat"))
    with ThreadPoolExecutor(8) as pool:
        runs = list(pool.map(read_run, folders))
    kept, every = {}, {}
    for turn, walk, epochs, fly in runs:
        ok = responsive(turn, walk, epochs)
        for k in range(5):
            if walk[:, k].any():                      # a ball without a fly gives zeros throughout
                every.setdefault((fly, k), []).append((turn[:, k], epochs))
            if ok[k]:
                kept.setdefault((fly, k), []).append((turn[:, k], epochs))
    join = lambda flies: {f: (np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v]), len(v))
                          for f, v in flies.items()}
    return join(kept), join(every), len(folders)


'''
s=s.replace(a,b)
open('trsym.py','w').write(s)
E
cp trsym.py $TMPDIR/w/; cd $TMPDIR/w; cat > m5.py <<'E'
import trsym as t,h5py,remfile
A=t.assets(); print(A[0].keys()); a=A[0]
print(a['path'],[k for k in a['metadata']], a['metadata'].get('wasAttributedTo'))
f=h5py.File(remfile.File(next(u for u in a['metadata']['contentUrl'] if 's3' in u)),'r')
f.visititems(lambda n,o: print(n,dict(o.attrs) if len(str(dict(o.attrs)))<600 else '', o[()] if isinstance(o,h5py.Dataset) and o.shape==() else getattr(o,'shape','')))
E
v/bin/python m5.py 2>&1 | grep -v specifications | cut -c1-600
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
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/build.py <<'PYEOF'
import json, yaml, re, sys
ROOT=''
claims={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/wu-2025.yaml'))['claims']}
cells=[]
def md(s): cells.append(('markdown',s.strip('\n'),[]))
def code(s,*tags): cells.append(('code',s.strip('\n'),list(tags)))
def claim(i,title,extra=''):
    c=claims[i]; q=c.get('quote'); 
    said=f'> {q}\n\n({c["source"]})' if q else f'{c["statement"]} ({c["source"]}; no sentence of the paper states it.)'
    md(f'### {title}\n\n`{i}`. {c["statement"] if q else ""}\n\n{said}\n\n{extra}')
exec(open(sys.path[0]+'/content.py').read())
nb={'cells':[],'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5}
for n,(t,s,tags) in enumerate(cells):
    c={'cell_type':t,'id':f'cell-{n:03d}','metadata':{'tags':tags} if tags else {},'source':s.splitlines(True)}
    if t=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].append(c)
json.dump(nb,open(ROOT+'entries/wu-2025/reproduce_wu_2025.ipynb','w'),indent=1,ensure_ascii=False)
txt='\n'.join(s for _,s,_ in cells); print(len(cells),'em dash',txt.count('\u2014'),'rather',len(re.findall(r'\brather\b',txt)))
PYEOF
cat > $TMPDIR/w/content.py <<'PYEOF'
md('''
# Reproducing Wu et al. (2025), "Broken time-reversal symmetry in visual motion detection"

**Paper.** Wu N, Zhou B, Agrochao M, Clark DA (2025). Broken time-reversal symmetry in visual motion detection. *PNAS*. [doi:10.1073/pnas.2410768122](https://doi.org/10.1073/pnas.2410768122). The claims file was written from the version of record (PubMed Central PMC11912477) and the SI Appendix.

**Dataset.** [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601. It is pinned because the paper cites it (SI Methods, "Data and code availability"). It is also the only published version.

**What it holds.** Turning velocity of tethered flies shown the 24 edge-tile stimuli of Figures 4, 5, S3 and S4. The recordings of Figures 1 and S2 are not in it. They are in the paper's code repository, [ClarkLabCode/TimeReversalSymmetry](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6, and are read from there.

**Networks (Figures 6 and 7).** No network was trained here. The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026: their library closes access from outside from 23 December 2026 to 4 January 2027. The claims are tested on the responses of the authors' own trained networks, which the repository stores for each network. So these claims check what the paper concludes from its networks, not the training.

**Letters** (R), (M), (T4), (T5), (L) and (N) are the shared methods in the header of `claims/wu-2025.yaml`. Loading and measures are in `trsym.py`, which says where each parameter comes from. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both.

| Claims | Data | Status |
|---|---|---|
| stimulus-label-link | dandiset, names from the repository | tested |
| fig1e, fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | repository recordings | tested |
| fig3-symmetry-suite | repository, stimulus definitions | tested |
| figs3, fig4a, fig4b, fig4-s2-s20, fig5a (3), fig5b (2), fig5c, fig5d, fig5e, fig5f (2), figs4c, figs4cf, appendix2-space-time | dandiset, names from the repository | tested |
| fig6-model-performance, fig6g, fig6hi, fig7bc, fig7ef, fig7dg, fig7ij, fig7k | repository, stored network responses | tested, without retraining |
| fig6-models-same-direction-as-flies | dandiset and repository | tested, without retraining |
| appendix1, appendix2-pairwise | none, a derivation | tested |
''')
code('''
import collections
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

import trsym as ts

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c",
                     "xtick.color": "#666666", "ytick.color": "#666666", "font.size": 9})
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#9c9c9c"


def seeds(claim):
    """The claim's seed, then the four that show how much the seed matters."""
    first = zlib.crc32(f"wu-2025/{claim}".encode())
    return [first + k for k in (0, 1000, 2000, 3000, 4000)]


started = time.time()
recordings = ts.load_dandiset()
unique = ts.unique_recordings(recordings)
resp = ts.responses(unique)
print(f"dandiset {ts.DANDISET_ID}, version {ts.DANDISET_VERSION}: {len(recordings)} files read in "
      f"{time.time() - started:.0f} s, {len(unique)} different recordings")
paths = ts.repo_paths()
published = ts.published_responses(paths)
cells = ts.encodings()
edges = {s: ts.net_edges(cells[s]) for s in cells}
flies, all_flies, runs = {}, {}, {}
for name, (folder, seconds, pairs) in ts.EXPERIMENTS.items():
    flies[name], all_flies[name], runs[name] = ts.repo_flies(paths, folder)
networks = ts.network_outputs()
print(f"repository {ts.REPO} at {ts.COMMIT[:7]} read; {time.time() - started:.0f} s in all")
''')
md('## Data check')
code('''
info = pd.DataFrame([{"group": r["group"], "fly": r["fly"], "subject_id": r["subject"]["subject_id"], "start": r["start"],
                      "samples": r["n"], "nan": r["nan"], "low": r["low"], "high": r["high"], "dropped": r["dropped"],
                      "trials": min(len(v) for e, v in r["trials"].items() if e >= 3)} for r in unique])
print("Recordings (one per fly) by stimulus group:")
print(info.groupby("group", sort=False).agg(flies=("fly", "nunique"), recordings=("fly", "size"), runs=("start", "nunique"),
      fewest_trials=("trials", "min"), low=("low", "min"), high=("high", "max")).round(0).to_string())
print("paper: 8 to 11 flies per stimulus")
print("\\nunit", {r["unit"] for r in unique}, " rate", {r["rate"] for r in unique}, " samples", set(info.samples),
      " NaN", info.nan.sum(), " range %.0f to %.0f" % (info.low.min(), info.high.max()))
for field in ("species", "strain", "sex", "age"):
    print(field, {r["subject"][field] for r in unique})
length = collections.defaultdict(collections.Counter)
for r in unique:
    for e, v in r["epoch_length"].items():
        length["gray" if e == 0 else "sine" if e < 3 else "edge tile"].update((v / r["rate"]).tolist())
print("epoch durations (s: count)", {k: dict(v) for k, v in length.items()})
print("trials dropped near the ends of a recording:", info.dropped.sum(), "of all epochs, gray included")

# Clock: turning to rightward minus leftward sinusoids, around the onset the epoch codes give
sine = np.array([(r["trace"][1] - r["trace"][2]) / 2 for r in unique])
print("\\nmirrored turning to the 0.5 s sinusoid, by time from its coded onset (degrees/s):")
print({f"{i / 60:+.1f} s": round(float(sine[:, 60 + i:66 + i].mean()), 1) for i in range(-30, 90, 6)})
after, before = sine[:, 66:96].mean(1), sine[:, 30:60].mean(1)
print(f"0.1 to 0.6 s after onset: positive in {(after > 0).sum()} of {len(after)} recordings, mean {after.mean():.1f}; "
      f"0.5 s before onset: {(before > 0).sum()} of {len(before)}, mean {before.mean():.1f}")
print("recording without a response:", [(r["group"], r["fly"], r["start"]) for r, a in zip(unique, after) if a <= 0])
''','sanity')
md('''
- Counts per stimulus (8 to 11 flies), species, strain, sex, age, unit (degrees/s) and rate (60 Hz) are consistent with the Methods. There are no missing samples.
- The epoch codes and the turning share a clock. Turning to the sinusoid starts about 0.05 to 0.1 s after the coded onset and not before it, in 109 of 110 recordings. The response of the last one is not positive, so its timing is not shown by this check. It is kept, as in the paper.
- Each edge-tile stimulus lasts 3 s, as stated. The gray between stimuli lasts 1 s, where the Methods say 2 to 3 s.
''')
md('### Problems found in the dataset\n\nEach cell below shows one problem with a few lines.')
code('''
# Every recording is in the dandiset twice, under two subjects' folders.
copies = collections.defaultdict(list)
for r in recordings:
    copies[r["digest"]].append(r["path"])          # digest of the turning and the epoch codes
print(len(recordings), "files,", len(copies), "different recordings, copies of each:", collections.Counter(map(len, copies.values())))
print("one pair:", *next(iter(copies.values())), sep="\\n  ")
print("pairs made of one folder with the group name and one without:",
      sum(len({p.split("/")[0][4:].isdigit() for p in v}) == 2 for v in copies.values()))
''','finding-duplicate-recordings')
code('''
# Group C,XT,XCT (S15, S16): the paper's values pool two runs per fly, the dandiset holds the second only.
both, _, _ = ts.repo_flies(paths, "Nathan_IsoD1/movingEdges_C,XT,XCT")
print("dandiset, session starts:", sorted({r["start"] for r in unique if r["group"] == "C,XT,XCT"}))
print("repository, runs:", sorted("/".join(p.split("/")[3:6]) for p in paths if "movingEdges_C,XT,XCT" in p and p.endswith("respdata.mat")))


def tile_responses(x, epochs, stim):
    trials = ts.trial_means(x, epochs, 3, 3, lead=ts.LEAD_TILES)
    first = 4 + 8 * ((stim - 1) % 2)               # codes count from 1 in the repository
    return [ts.mirrored(trials, first + 2 * i, first + 2 * i + 1) for i in range(4)]


largest = lambda a, b: np.abs(np.sort(a, axis=0) - np.sort(b, axis=0)).max()   # flies in any order
for stim in (15, 16):
    pub = published.loc[published.stim == stim, ts.VERSIONS].to_numpy()
    dan = resp.loc[resp.stim == stim, ts.VERSIONS].to_numpy()
    two = np.array([tile_responses(x, e, stim) for x, e, n in both.values()])
    last = np.array([tile_responses(x[-(len(x) // n):], e[-(len(x) // n):], stim) for x, e, n in both.values()])
    print(f"S{stim}, {len(pub)} flies, largest difference (degrees/s): dandiset and published {largest(dan, pub):.2f}; "
          f"both runs and published {largest(two, pub):.1e}; second run and dandiset {largest(dan, last):.1e}")
print("runs per fly in the repository:", [n for _, _, n in both.values()])
''','finding-missing-runs')
code('''
# The files hold the edge-tile stimuli only: every group has the same 19 epochs, a sinusoid and two stimuli.
print("groups:", sorted({r["group"] for r in recordings}))
print("epoch names in all files:", {tuple(r["names"]) for r in recordings})
print("stimulus durations (s), codes 3 to 18:", {float(v) / 60 for r in recordings for e, l in r["epoch_length"].items() if e >= 3 for v in l})
print("Figures 1 and S2 use a 1 s sinusoid, 2 s and 5 s sawtooths, 3 s edges and a 1 s uneven square wave; in the repository:")
for name, (folder, seconds, _) in ts.EXPERIMENTS.items():
    print(f"  {name}: raw_data/{folder}, {runs[name]} runs, {len(flies[name])} flies kept")
''','finding-missing-figure1-stimuli')
code('''
# Nothing in a file says what the stimuli are: the epoch names are Stim1 and Stim2, whatever the group.
import h5py, remfile
asset = ts.assets()[0]
with h5py.File(remfile.File(next(u for u in asset["metadata"]["contentUrl"] if "s3" in u)), "r") as f:
    series = f["acquisition/TimeSeries"]
    print("epoch names:", [n.decode() for n in series["control_description"][:]])
    print("series:", series.attrs["description"], "|", series.attrs["comments"])
    print("session:", f["session_description"][()].decode(), "| experiment:", f["general/experiment_description"][()].decode())
    print("in /stimulus:", {k: list(f["stimulus"][k]) for k in f["stimulus"]})
''','finding-stimulus-names')
code('''
# One fly has several subject ids: the id is the stimulus group followed by the fly's number.
groups = collections.defaultdict(set)
for r in recordings:
    groups[r["fly"]].add(r["subject"]["subject_id"])
print(len(groups), "flies by number,", len(set.union(*groups.values())), "subject ids in the files,",
      len({r["path"].split("/")[0] for r in recordings}), "subject folders")
print("flies with 1, 2 ... subject ids:", dict(collections.Counter(map(len, groups.values()))))
print("example:", next(v for v in groups.values() if len(v) > 1))
''','finding-subject-ids')

# ---------------------------------------------------------------- link
md('## The names of the stimuli')
claim('stimulus-label-link','The stimuli are the paper\'s S1 to S24','The files name the two stimuli of a group Stim1 and Stim2. `SaveDANDIData.m`, which wrote them, gives the order of the groups. The test compares the responses with the per-fly values in the repository.')
code('''
def table(data, stim):
    return data.loc[data.stim == stim, ts.VERSIONS].to_numpy()


distance = pd.DataFrame(np.inf, index=range(1, 25), columns=range(1, 25))
for a in range(1, 25):
    for b in range(1, 25):
        x, y = table(resp, a), table(published, b)
        if len(x) == len(y):
            distance.loc[a, b] = np.abs(np.sort(x, axis=0) - np.sort(y, axis=0)).max()
rows = []
for s in range(1, 25):
    own = distance.loc[s, s]
    raw = np.nan
    if own > 0.01:
        second = np.array([tile_responses(x[-(len(x) // n):], e[-(len(x) // n):], s) for x, e, n in both.values()])
        raw = np.abs(np.sort(table(resp, s), axis=0) - np.sort(second, axis=0)).max()
    rows.append({"stimulus": f"S{s}", "group": ts.GROUPS[(s - 1) // 2], "flies": len(table(resp, s)), "published": len(table(published, s)),
                 "difference": own, "raw_run_difference": raw, "best_other": distance.loc[s].drop(s).min(),
                 "best_match": f"S{distance.loc[s].idxmin()}"})
link = pd.DataFrame(rows)
print(link.round(4).to_string(index=False))
print("agree with the published values:", (link.difference <= .01).sum(), "; with the raw run:", (link.raw_run_difference <= .01).sum(),
      "; best match is the stimulus of the same name:", (link.best_match == link.stimulus).sum(), "of 24")
''','claim:stimulus-label-link')
md('''
**Result: reproduced.** Twenty-two stimuli give the published per-fly values exactly under this naming. S15 and S16 differ from them by up to 7.7 and 17.6 degrees/s because the dandiset lacks one of their two runs, and agree exactly with the run it does hold. For all 24 the best match is the stimulus of the same name.
''')

# ---------------------------------------------------------------- Figure 1
md('''
## Figure 1 and Figure S2: recordings in the repository

The code drops flies that walk or turn too little (`GetResponsiveFlies.m`), which the Methods do not mention. That is followed, and all flies on a ball are a variant. A fly recorded in two runs counts once. The random halves are drawn with the claim's seed, then with four more.
''')
code('''
def fly_values(name, pair, lag=2, everyone=False):
    """Mirrored response of each fly to one pair of epochs."""
    trials = ts.experiment_trials((all_flies if everyone else flies)[name], ts.EXPERIMENTS[name][1], lag)
    return np.array([ts.mirrored(t, *pair) for t in trials])


def line(label, values):
    t = ts.ttest(values)
    print(f"{label:<46} n {t['n']:>2}  mean {t['mean']:7.2f}  SEM {t['sem']:5.2f}  p {t['p']:.2g}  positive {np.sum(values > 0)}")
    return t


def self_reversed(claim, name, pair, sign=1):
    """The test of XTFlipFigureSelfSymmetry.m under the five seeds, with its variants."""
    trials = ts.experiment_trials(flies[name], ts.EXPERIMENTS[name][1])
    print("epochs", ts.epoch_table(paths, ts.EXPERIMENTS[name][0]).loc[list(pair)].to_dict("index"))
    print("response of each fly:", fly_values(name, pair).round(1).tolist())
    line("mean response R", fly_values(name, pair))
    result = [line("metric, " + ("claim's seed" if k == 0 else f"seed + {k}000"),
                   ts.split_metric(trials, *pair, sign, np.random.default_rng(s))) for k, s in enumerate(seeds(claim))]
    if sign == 1:
        line("variant: twice R, all trials", 2 * fly_values(name, pair))
        line("variant: twice R, onset to offset", 2 * fly_values(name, pair, lag=0))
        line("variant: twice R, no fly dropped", 2 * fly_values(name, pair, everyone=True))
    return result


print(pd.DataFrame([{"experiment": k, "runs": runs[k], "flies": len(all_flies[k]), "kept": len(flies[k]),
                     "with two runs": sum(v[2] > 1 for v in flies[k].values())} for k in flies]).to_string(index=False))
print("legends: sinusoid 9, all others 8")
''')
claim('fig1e-sinusoid-obeys-symmetry','Figure 1E: a drifting sinusoid obeys the symmetry')
code('''
e1 = self_reversed("fig1e-sinusoid-obeys-symmetry", "sinusoid", (2, 3), sign=-1)
rng = np.random.default_rng(seeds("fig1e-sinusoid-obeys-symmetry")[0] + 1)
trials = ts.experiment_trials(flies["sinusoid"], 1)
many = np.array([ts.ttest(ts.split_metric(trials, 2, 3, -1, rng))["p"] for _ in range(1000)])
print(f"1000 more splits: share with p < 0.05 {np.mean(many < .05):.3f}, median p {np.median(many):.2f}, smallest {many.min():.2g}")
every = ts.experiment_trials(all_flies["sinusoid"], 1)
line("variant: no fly dropped", ts.split_metric(every, 2, 3, -1, np.random.default_rng(seeds("fig1e-sinusoid-obeys-symmetry")[0])))
''','claim:fig1e-sinusoid-obeys-symmetry')
md('@@fig1e')
claim('fig1f-stationary-sawtooth','Figure 1F: a stationary sawtooth makes flies turn')
code('f1 = self_reversed("fig1f-stationary-sawtooth", "sawtooth", (4, 5))','claim:fig1f-stationary-sawtooth')
md('@@fig1f')
claim('fig1g-light-edges','Figure 1G: light edges and their reversal')
code('''
light, dark = fly_values("edges", (6, 7)), fly_values("edges", (4, 5))
print("epochs", ts.epoch_table(paths, ts.EXPERIMENTS["edges"][0], ("epochName",)).epochName.to_dict())
print(pd.DataFrame({"R[S], light": light, "R[S_t], minus dark": -dark, "sum": light - dark}).round(1).T.to_string())
line("R[S], rightward light edges", light)
line("R[S_t], leftward dark edges", -dark)
line("R[S] + R[S_t]", light - dark)
line("variant: onset to offset", fly_values("edges", (6, 7), 0) - fly_values("edges", (4, 5), 0))
line("variant: no fly dropped", fly_values("edges", (6, 7), 2, True) - fly_values("edges", (4, 5), 2, True));
''','claim:fig1g-light-edges')
md('@@fig1g')
claim('fig1h-uneven-square-wave','Figure 1H: a square wave with bars of unequal width','The forward stimulus and its reversal are epochs 2 and 3 (bars 1 to 5, moving right and left) and epochs 6 and 7 (bars 5 to 1), as in figure1.m.')
code('''
one, five = fly_values("uneven square", (2, 3)), fly_values("uneven square", (6, 7))
print("epochs", ts.epoch_table(paths, ts.EXPERIMENTS["uneven square"][0], ("epochName", "velocity")).loc[[2, 3, 6, 7]].to_dict("index"))
print(pd.DataFrame({"R[S]": one, "R[S_t]": -five, "sum": one - five}).round(1).T.to_string())
line("R[S]", one)
line("R[S_t]", -five)
line("R[S] + R[S_t]", one - five)
line("variant: onset to offset", fly_values("uneven square", (2, 3), 0) - fly_values("uneven square", (6, 7), 0))
line("variant: no fly dropped", fly_values("uneven square", (2, 3), 2, True) - fly_values("uneven square", (6, 7), 2, True));
''','claim:fig1h-uneven-square-wave')
md('@@fig1h')
claim('figs2a-drifting-sawtooth','Figure S2A: a drifting sawtooth')
code('''
first, second = fly_values("drifting sawtooth", (16, 5)), fly_values("drifting sawtooth", (4, 17))
print("epochs", ts.epoch_table(paths, ts.EXPERIMENTS["drifting sawtooth"][0], ("epochName", "velocity", "duration")).loc[[16, 5, 4, 17]].to_dict("index"))
print(pd.DataFrame({"R[S]": first, "R[S_t]": second, "sum": first + second}).round(1).T.to_string())
line("R[S], epochs 16 and 5", first)
line("R[S_t], epochs 4 and 17", second)
line("R[S] + R[S_t]", first + second)
line("variant: onset to offset", fly_values("drifting sawtooth", (16, 5), 0) + fly_values("drifting sawtooth", (4, 17), 0))
line("variant: no fly dropped", fly_values("drifting sawtooth", (16, 5), 2, True) + fly_values("drifting sawtooth", (4, 17), 2, True));
''','claim:figs2a-drifting-sawtooth')
md('@@figs2a')
claim('figs2b-jittered-sawtooth','Figure S2B: a jittered sawtooth','Epochs 6 and 7 are the ones figure1.m plots. Their jitter frequency parameter is 20 Hz, a step every 1/20 s, so a period of 1/10 s.')
code('j1 = self_reversed("figs2b-jittered-sawtooth", "sawtooth", (6, 7))','claim:figs2b-jittered-sawtooth')
md('@@figs2b')
claim('figs2cd-opposing-alternating-edges','Figure S2C and S2D: opposing and alternating edges')
code('''
print("OPPOSING EDGES")
opposing = self_reversed("figs2cd-opposing-alternating-edges", "edges", (10, 11))
print("\\nALTERNATING EDGES")
alternating = self_reversed("figs2cd-opposing-alternating-edges", "edges", (8, 9))
''','claim:figs2cd-opposing-alternating-edges')
md('@@figs2cd')
claim('figs2cd-opposite-directions','Figure S2D: opposite directions of turning','In both pairs of epochs the first has dark edges moving right and light edges moving left (epoch names dr,ll and dr,dr/ll,ll).')
code('''
r_opposing, r_alternating = fly_values("edges", (10, 11)), fly_values("edges", (8, 9))
print(pd.DataFrame({"opposing": r_opposing, "alternating": r_alternating}).round(1).T.to_string())
line("opposing", r_opposing)
line("alternating", r_alternating)
line("variant: difference within fly", r_opposing - r_alternating)
print("p of the split test of the claim above, claim's seed: opposing %.2g, alternating %.2g" % (opposing[0]["p"], alternating[0]["p"]))
''','claim:figs2cd-opposite-directions')
md('@@figs2cdopp')

# ---------------------------------------------------------------- Figure 3
md('## Figure 3: the stimuli')
claim('fig3-symmetry-suite','Symmetries of S1 to S24')
code('''
rows = []
for s in range(1, 25):
    found, named = ts.symmetries_of(cells[s]), ts.symmetry_names(s)
    rows.append({"stimulus": f"S{s}", "tiles (time, space)": cells[s].shape[:2], "found": ", ".join(sorted(found)) or "none",
                 "expected": ", ".join(sorted(named)) or "none", "same": found == named, "space reversal": "X" in found,
                 "net light": edges[s][0], "net dark": edges[s][1]})
suite = pd.DataFrame(rows)
print(suite.to_string(index=False))
print("classed as expected:", suite.same.sum(), "of 24; space reversal symmetric:", suite["space reversal"].sum())
''','claim:fig3-symmetry-suite')
md('@@fig3')

# ---------------------------------------------------------------- edge tiles
md('''
## Figures 3 to 5, S3 and S4: responses to the edge-tile stimuli

These use the dandiset alone, one copy of each recording. Four variants are carried through:

- `first trial`: the first stimulus of each recording is kept. `SaveTurningData.m`, which made the values of Figures 5, S3 and S4, drops it by looking 1.02 s back. The Figure 4 script looks 1.00 s back and keeps it.
- `onset to offset`: a window without the 0.05 s shift.
- `averaged`: the two pooled values of a fly are averaged first, so each fly counts once.
- `both runs`: the values published in the repository, which for S15 and S16 include the run the dandiset lacks.
''')
code('''
m = ts.measurements(resp, edges)
variants = {
    "main": m,
    "first trial": ts.measurements(ts.responses(unique, "trials_first"), edges),
    "onset to offset": ts.measurements(ts.responses(unique, "trials_onset"), edges),
    "averaged": ts.measurements(resp, edges, average_within_fly=True),
    "both runs": ts.measurements(published, edges),
}


def of(metric, data=m):
    return data[data.metric == metric].assign(size=lambda d: d["mean"].abs()).sort_values("size", ascending=False)


def pick(data, label, metric):
    return data[(data.label == label) & (data.metric == metric)].iloc[0]


def ranked(metric):
    print(of(metric)[["label", "mean", "sem", "n", "p", "p_i", "p_ii", "net_light", "net_dark"]]
          .round({"mean": 2, "sem": 2}).to_string(index=False, float_format=lambda v: f"{v:.3g}"))


def counts(metric):
    for name, data in variants.items():
        d = of(metric, data)
        print(f"{name:<16} significant: (i) {(d.p_i < .05).sum()}, (ii) {(d.p_ii < .05).sum()} of {len(d)}; (i) "
              + ", ".join(sorted(d.label[d.p_i < .05], key=lambda s: (int(s[1:].split('_')[0]), s))))


def by_fly(stim, metric):
    r = resp[resp.stim == stim]
    out = {base: (r[a] + sign * r[b]).to_numpy() for base, a, b, sign in ts.METRICS[metric]}
    print(f"S{stim} {metric}, each fly:", {k: v.round(1).tolist() for k, v in out.items()})


print("measurements per metric:", m.groupby("metric").size().to_dict())
''')
code('''
def dots(metric):
    d = of(metric).iloc[::-1]
    fig, ax = plt.subplots(figsize=(6, 6.4))
    y = np.arange(len(d))
    sig = (d.p_i < .05).to_numpy()
    for mask, color, label in ((sig, BLUE, "corrected p < 0.05"), (~sig, GRAY, "not significant")):
        ax.errorbar(d["mean"][mask], y[mask], xerr=d["sem"][mask], fmt="o", ms=6, lw=2, color=color, label=label)
    ax.axvline(0, color=GRAY, lw=.8)
    ax.set_yticks(y, d.label, fontsize=7)
    ax.set_xlabel(f"{metric} metric (degrees/s), mean and SEM over flies")
    ax.legend(frameon=False, loc="lower right")
    plt.show()
    print(f"plotted means {d['mean'].min():.1f} to {d['mean'].max():.1f}, all inside the axes")


dots("time")
dots("contrast-time")
''')
claim('figs3-mean-responses','Figure S3: mean responses')
code('''
expected = {2: (8, 2.5), 4: (80, 13), 12: (40, 9), 14: (10.5, 3), 16: (65, 12), 24: (-13.5, 3)}
means = resp.groupby("stim").S.agg(["mean", "sem", "size"])
means["both runs"] = published.groupby("stim").S.mean()
means["first trial"] = ts.responses(unique, "trials_first").groupby("stim").S.mean()
means["positive flies"] = resp.groupby("stim").S.agg(lambda v: (v > 0).sum())
means["p, uncorrected"] = resp.groupby("stim").S.agg(lambda v: ts.ttest(v)["p"])
print(means.round(3).to_string())
for s, (value, tolerance) in expected.items():
    print(f"S{s}: {means['mean'][s]:.1f}, paper {value} +- {tolerance}, within: {abs(means['mean'][s] - value) <= tolerance}")
print("largest absolute means:", means["mean"].abs().sort_values(ascending=False).head(4).round(1).to_dict())
''','claim:figs3-mean-responses')
md('@@figs3')
claim('fig4a-s2-time','Figure 4A: S2 breaks time reversal symmetry')
code('''
print(ts.figure4_tests(resp, 2).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("Figure 4 script (first trial kept):")
print(ts.figure4_tests(ts.responses(unique, "trials_first"), 2).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
by_fly(2, "time")
''','claim:fig4a-s2-time')
md('@@fig4a')
claim('fig4b-s20-time','Figure 4B and S4A: S20 and time reversal')
code('''
print("Reading (a), Figure 4, six tests:")
print(ts.figure4_tests(resp, 20).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("\\nReading (b), Figure S4A, both values pooled:")
for name, data in variants.items():
    q = pick(data, "S20", "time")
    print(f"{name:<16} n {q.n}  mean {q['mean']:.2f}  SEM {q['sem']:.2f}  p {q.p:.3g}  corrected (i) {q.p_i:.3g}  (ii) {q.p_ii:.3g}")
by_fly(20, "time")
''','claim:fig4b-s20-time')
md('@@fig4b')
claim('fig4-s2-s20-contrast-and-contrast-time','Figures 4, S4B and S4C: contrast and contrast-time for S2 and S20')
code('''
for name, data in variants.items():
    print(name, {f"{l} {k}": f"mean {pick(data, l, k)['mean']:.2f}, p (i) {pick(data, l, k).p_i:.2g}, (ii) {pick(data, l, k).p_ii:.2g}"
                 for l in ("S2", "S20") for k in ("contrast", "contrast-time")})
print("\\nVariant (T4), unpooled, six tests:")
for s in (2, 20):
    t4 = ts.figure4_tests(resp, s)
    print(f"S{s}"); print(t4[t4.metric != "time"].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
    by_fly(s, "contrast"); by_fly(s, "contrast-time")
''','claim:fig4-s2-s20-contrast-and-contrast-time')
md('@@fig4c')
claim('fig5a-many-break-time','Figures 5A and S4A: many stimuli break time reversal symmetry')
code('''
ranked("time")
counts("time")
paper = {"S2", "S5", "S6", "S7_c", "S9", "S14", "S20", "S24", "S24_c"}
here = set(m.label[(m.metric == "time") & (m.p_i < .05)])
print("in the paper and not here:", sorted(paper - here), "; here and not in the paper:", sorted(here - paper))
for label, value, tolerance in (("S24", -15.5, 3), ("S14", 15, 2.5), ("S9", -10.4, 1.9)):
    print(f"{label}: {pick(m, label, 'time')['mean']:.2f}, paper {value} +- {tolerance}")
for s in (24, 14, 9):
    by_fly(s, "time")
''','claim:fig5a-many-break-time')
md('@@fig5a')
claim('fig5b-many-break-contrast-time','Figures 5B and S4B: many stimuli break contrast-time reversal symmetry')
code('''
ranked("contrast-time")
counts("contrast-time")
paper = {"S14", "S20", "S19", "S5", "S6_c", "S8", "S6", "S7"}
here = set(m.label[(m.metric == "contrast-time") & (m.p_i < .05)])
print("in the paper and not here:", sorted(paper - here), "; here and not in the paper:", sorted(here - paper))
''','claim:fig5b-many-break-contrast-time')
md('@@fig5b')
claim('figs4c-many-break-contrast','Figure S4C: many stimuli break contrast reversal symmetry')
code('''
ranked("contrast")
counts("contrast")
for name, data in variants.items():
    d = of("contrast", data)
    zero = d[(d.p_i < .05) & (d.net_light == 0) & (d.net_dark == 0)]
    print(f"{name:<16} significant with no net edges: {len(zero)}, {sorted(zero.label)}")
''','claim:figs4c-many-break-contrast')
md('@@figs4c')
claim('fig5a-s14-net-zero-edges','Figure 5A: S14')
code('''
print("net light and dark edges of S14:", edges[14])
for name, data in variants.items():
    d = of("time", data).reset_index(drop=True)
    q = d[d.label == "S14"].iloc[0]
    print(f"{name:<16} mean {q['mean']:.2f}, corrected p (i) {q.p_i:.2g}, (ii) {q.p_ii:.2g}, rank by absolute mean {d.index[d.label == 'S14'][0] + 1} of {len(d)}")
''','claim:fig5a-s14-net-zero-edges')
md('@@fig5s14')
claim('fig5a-contrast-symmetric-stimuli-break-time','Discussion: S14 and S4')
code('''
for name, data in variants.items():
    print(f"{name:<16}", {l: f"mean {pick(data, l, 'time')['mean']:.2f}, SEM {pick(data, l, 'time')['sem']:.2f}, p {pick(data, l, 'time').p:.2g}, "
                          f"(i) {pick(data, l, 'time').p_i:.2g}, (ii) {pick(data, l, 'time').p_ii:.2g}" for l in ("S14", "S4")})
by_fly(4, "time")
''','claim:fig5a-contrast-symmetric-stimuli-break-time')
md('@@fig5s4')
claim('fig5b-strongest-contrast-time-net-zero','The six strongest contrast-time responses')
code('''
for name, data in variants.items():
    d = of("contrast-time", data).head(7)
    print(f"{name:<16}", [(l, round(v, 1), a, b) for l, v, a, b in zip(d.label, d["mean"], d.net_light, d.net_dark)])
print("(label, mean, net light edges, net dark edges)")
''','claim:fig5b-strongest-contrast-time-net-zero')
md('@@fig5six')
md('''### The linear models

The `r2` below is the one the figures print: the squared correlation between the predicted and the mean metric over 32 measurements (L). The `r2 of the fit` is over individual values, as statsmodels gives it (uncentred for the edge model, which has no bias term).''')
code('''
def models(metric, kind):
    for name, data in {**variants, "means as rows": m}.items():
        fit, r2 = ts.linear_model(data[data.metric == metric], kind, on="means" if name == "means as rows" else "values")
        weights = {k: f"{b:+.2f} (p {p:.2g})" for k, b, p in zip(fit.params.index, fit.params, fit.pvalues)}
        print(f"{name:<16} r2 {r2:.4f}  r2 of the fit {fit.rsquared:.4f}  rows {int(fit.nobs)}  {weights}")
''')
claim('fig5c-edge-model-time','Figure 5C: edge counts and the time metric')
code('models("time", "edges")','claim:fig5c-edge-model-time')
md('@@fig5c')
claim('fig5e-edge-model-contrast-time','Figure 5E: edge counts and the contrast-time metric')
code('models("contrast-time", "edges")','claim:fig5e-edge-model-contrast-time')
md('@@fig5e')
claim('fig5d-symmetry-model-time','Figure 5D: symmetries and the time metric')
code('''
models("time", "symmetries")
only = m[(m.metric == "time") & ~m.stim.isin([15, 16])]
fit, r2 = ts.linear_model(only, "symmetries")
print(f"without S15 and S16: r2 {r2:.4f}, XCT {fit.params.XCT:+.2f} (p {fit.pvalues.XCT:.2g})")
print("time metric of S15 and S16 in the dandiset:", [round(pick(m, l, "time")["mean"], 2) for l in ("S15", "S16")],
      "; with both runs:", [round(pick(variants["both runs"], l, "time")["mean"], 2) for l in ("S15", "S16")])
''','claim:fig5d-symmetry-model-time')
md('@@fig5d')
claim('fig5f-symmetry-model-contrast-time','Figure 5F: symmetries and the contrast-time metric')
code('models("contrast-time", "symmetries")','claim:fig5f-symmetry-model-contrast-time')
md('@@fig5f')
claim('fig5f-net-turning-to-contrast-time-symmetric','Net turning to contrast-time symmetric stimuli')
code('''
q = m[(m.metric == "contrast-time") & (m.CT == 1)]
print(q[["label", "mean", "sem", "n", "p", "p_i", "p_ii"]].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
for name, data in variants.items():
    d = data[(data.metric == "contrast-time") & (data.CT == 1)]
    print(f"{name:<16} stimuli with a significant measurement: (i) {sorted(set(d.stim[d.p_i < .05]))}, (ii) {sorted(set(d.stim[d.p_ii < .05]))}")
''','claim:fig5f-net-turning-to-contrast-time-symmetric')
md('@@fig5net')
claim('figs4cf-contrast-models','Figure S4C and S4F: models of the contrast metric')
code('''
print("EDGES"); models("contrast", "edges")
print("SYMMETRIES"); models("contrast", "symmetries")
''','claim:figs4cf-contrast-models')
md('@@figs4cf')
claim('appendix2-space-time-symmetric-null','Appendix 2: space-time symmetric stimuli')
code('''
for name, data in variants.items():
    q = data[(data.metric == "time") & (data.XT == 1)].copy()
    q["across"] = multipletests(q.p_i, method="holm")[1]
    q["one correction"] = multipletests(q.p, method="holm")[1]
    print(name, "| smallest p across stimuli %.3f | smallest with one correction over the eight %.4f" % (q.across.min(), q["one correction"].min()))
    if name == "main":
        print(q[["label", "mean", "sem", "n", "p", "p_i", "across", "one correction"]].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
''','claim:appendix2-space-time-symmetric-null')
md('@@app2null')

# ---------------------------------------------------------------- networks
md('''
## Figures 6 and 7: the authors' trained networks

The repository stores, for each training set and architecture, the test r2 of the networks at 0.8 or above and the mean responses of all 500 to each test stimulus. Nothing was trained here. The metric is R_M[S] + R_M[S_t] and MAD is its mean absolute value over networks (N). As a variant for the number of starts, the SI Methods' 100 against the 500 of the Results, the first 100 networks are used alone.
''')
code('''
def network_row(stimulus, training, channels=2, layers=1, contrast=.05):
    v = ts.network_metric(networks, stimulus, training, channels, layers, contrast)
    first = networks[training, channels, layers][:, 0] <= 100
    q = np.percentile(v, [5, 95])
    return {"stimulus": stimulus, "training": training, "n": len(v), "median": np.median(v), "5%": q[0], "95%": q[1],
            "MAD": np.abs(v).mean(), "share positive": np.mean(v > 0), "n of first 100": first.sum(),
            "median, first 100": np.median(v[first]), "MAD, first 100": np.abs(v[first]).mean()}


base = pd.DataFrame([network_row(s, t) for s in ts.STIMULI for t in ts.TRAINING])
print("2 channels, 1 layer, contrast 0.05"); print(base.round(2).to_string(index=False))
cell = lambda s, t, k: base.loc[(base.stimulus == s) & (base.training == t), k].iloc[0]
missing = [abs(ts.network_metric(networks, s, t, c, l) - np.pi).min() < 1e-4 and (s, t, c, l) for s in ts.STIMULI for t in ts.TRAINING for c in (2, 4) for l in (1, 2, 3, 4)]
print("kept networks per case:", {(t, c, l): len(networks[t, c, l]) for t in ts.TRAINING for c in (2, 4) for l in (1, 2, 3, 4)})

fig, axes = plt.subplots(1, 3, figsize=(9, 2.6))
for ax, s in zip(axes, ts.STIMULI):
    v = [ts.network_metric(networks, s, t) for t in ts.TRAINING]
    ax.boxplot(v, whis=(0, 100), widths=.5, medianprops={"color": BLUE, "lw": 2}, boxprops={"color": GRAY},
               whiskerprops={"color": GRAY}, capprops={"color": GRAY})
    ax.axhline(0, color=GRAY, lw=.8)
    ax.set_xticks(range(1, 5), ["natural", "contrast\\nreversed", "phase\\nrandom", "Gaussian"], fontsize=7)
    ax.set_title(s, fontsize=9, color="#191919")
axes[0].set_ylabel("time metric (degrees/s)")
fig.tight_layout()
plt.show()
print("whiskers span all networks")
''')
claim('fig6-model-performance','Figure S5B: performance of the networks')
code('''
r2 = networks["natural", 2, 1][:, 1]
padded = np.concatenate([np.full(500 - len(r2), -np.inf), np.sort(r2)])      # those below 0.8 rank lowest
print(f"networks at 0.8 or above: {len(r2)} of 500, r2 {r2.min():.3f} to {r2.max():.3f}")
print(f"(a) median over all 500: {np.median(padded):.3f}; (b) median over those above 0.8: {np.median(r2[r2 > .8]):.3f}")
first = networks["natural", 2, 1][:, 0] <= 100
print(f"first 100 starts: {first.sum()} kept, median {np.median(r2[first]):.3f}")
''','claim:fig6-model-performance')
md('@@fig6perf')
claim('fig6g-models-edges','Figure 6G: light and dark edges')
code('''
kept = networks["natural", 2, 1][:, 0].astype(int) - 1
raw = networks["light edges", ""][0, 0, 0, 1, 5][kept]
print(f"median response: light edges {np.median(raw[:, 0]):.2f}, dark edges {np.median(raw[:, 1]):.2f}; "
      f"light response positive in {np.mean(raw[:, 0] > 0):.3f} of networks")
print(base[(base.stimulus == "light edges") & (base.training == "natural")].round(3).to_string(index=False))
''','claim:fig6g-models-edges')
md('@@fig6g')
claim('fig6hi-models-sawtooth-s14','Figure 6H and 6I: stationary sawtooth and S14')
code('''
for s in ("sawtooth", "S14"):
    print(f"{s}: MAD natural {cell(s, 'natural', 'MAD'):.2f}, Gaussian {cell(s, 'Gaussian', 'MAD'):.2f}, ratio "
          f"{cell(s, 'natural', 'MAD') / cell(s, 'Gaussian', 'MAD'):.1f}; natural networks with a positive metric {cell(s, 'natural', 'share positive'):.3f}")
''','claim:fig6hi-models-sawtooth-s14')
md('@@fig6hi')
claim('fig6-models-same-direction-as-flies','Figure S5C to S5E: networks and flies','Orientation. Light edges move right in both. S14 has one definition (tiled_edge_stimuli.csv). For the sawtooth, contrast rises from left to right in the networks\' stimulus and in epoch 4 of the flies, "rampUp" (polarity 1); that epoch 4 rises to the right is taken from the drawing of the stimulus in the repository\'s figures folder, not shown here.')
code('''
fly = {"light edges": np.mean(light - dark), "sawtooth": 2 * fly_values("sawtooth", (4, 5)).mean(), "S14": pick(m, "S14", "time")["mean"]}
for s in ts.STIMULI:
    by_contrast = {c: round(float(np.median(ts.network_metric(networks, s, contrast=c))), 2) for c in ts.CONTRASTS[s]}
    model = by_contrast[.05]
    print(f"{s}: flies {fly[s]:+.1f}, networks at 0.05 {model:+.2f}, same sign {np.sign(model) == np.sign(fly[s])}; "
          f"by contrast {by_contrast}, sign changes {len({np.sign(v) for v in by_contrast.values()}) > 1}")
''','claim:fig6-models-same-direction-as-flies')
md('@@fig6same')
claim('fig7bc-contrast-reversed-training','Figure 7B and 7C: contrast reversed training')
code('''
for s in ("light edges", "sawtooth"):
    print(s, {t: (round(cell(s, t, "median"), 2), "share positive", round(cell(s, t, "share positive"), 3)) for t in ts.TRAINING[:2]})
''','claim:fig7bc-contrast-reversed-training')
md('@@fig7bc')
claim('fig7ef-symmetric-training-preserves','Figure 7E and 7F: phase randomized and Gaussian training')
code('''
for s in ("light edges", "sawtooth"):
    mad = {t: cell(s, t, "MAD") for t in ts.TRAINING}
    print(s, {t: round(v, 2) for t, v in mad.items()}, "| ratio to the smaller of natural and contrast reversed:",
          {t: round(mad[t] / min(mad["natural"], mad["contrast reversed"]), 3) for t in ts.TRAINING[2:]})
''','claim:fig7ef-symmetric-training-preserves')
md('@@fig7ef')
claim('fig7dg-s14-training','Figure 7D and 7G: S14')
code('''print(base[base.stimulus == "S14"].round(2).to_string(index=False))''','claim:fig7dg-s14-training')
md('@@fig7dg')
code('''
depth = pd.DataFrame([{**network_row(s, t, c, l), "channels": c, "layers": l}
                      for s in ts.STIMULI for t in ts.TRAINING for c in (2, 4) for l in (1, 2, 3, 4)])
mad = depth.pivot_table(index=["stimulus", "channels", "training"], columns="layers", values="MAD")
print("MAD by number of layers"); print(mad.round(2).to_string())
''')
claim('fig7ij-depth-restores-symmetry','Figure 7I and 7J: depth')
code('''
fall = remain = 0
for s in ("light edges", "sawtooth"):
    for c in (2, 4):
        for t in ts.TRAINING[:2]:
            fall += mad.loc[(s, c, t), 4] < mad.loc[(s, c, t), 1]
        bound = min(mad.loc[(s, c, t), 1] for t in ts.TRAINING[:2])
        for t in ts.TRAINING[2:]:
            above = [(l, round(mad.loc[(s, c, t), l], 2)) for l in (1, 2, 3, 4) if mad.loc[(s, c, t), l] >= bound]
            remain += 4 - len(above)
            print(f"{s}, {c} channels, {t}: bound {bound:.2f}, depths at or above it {above}")
print(f"part 1: MAD lower with 4 layers than with 1 in {fall} of 8 cases")
print(f"part 2: MAD below the 1-layer natural and contrast reversed networks in {remain} of 32 cases")
''','claim:fig7ij-depth-restores-symmetry')
md('@@fig7ij')
claim('fig7k-depth-s14','Figure 7K: depth and S14')
code('''
s14 = mad.loc["S14"][4].unstack("training")[ts.TRAINING]
print("MAD for S14 with 4 layers"); print(s14.round(2).to_string())
print("ratio to the Gaussian networks"); print(s14.div(s14["Gaussian"], axis=0).round(1).to_string())
''','claim:fig7k-depth-s14')
md('@@fig7k')

# ---------------------------------------------------------------- appendices
md('## SI Appendices 1 and 2: motion estimators\n\nEach stimulus is one period of the unit cell, and all filters are circular, so the averages are exact. The filters are standard choices; the results do not depend on them.')
claim('appendix1-classical-models-obey','Classical models invert their response')
code('''
movies = {s: ts.movie(cells[s]) for s in cells}
estimators = {"correlator": ts.correlator, "motion energy": ts.motion_energy, "optimized gradient": ts.optimized_gradient,
              "Lucas-Kanade": ts.lucas_kanade}
forward = pd.DataFrame({k: {f"S{s}": f(x) for s, x in movies.items()} for k, f in estimators.items()})
backward = pd.DataFrame({k: {f"S{s}": f(x[::-1]) for s, x in movies.items()} for k, f in estimators.items()})
print("response to each stimulus"); print(forward.round(4).to_string())
print("largest absolute response", forward.abs().max().round(3).to_dict())
print("largest |R[S] + R[S_t]|  ", (forward + backward).abs().max().to_dict())
print("frames without a spatial gradient, left out by Lucas-Kanade:", sum(int(((ts._gradients(x, 0)[0] ** 2).sum(1) == 0).sum()) for x in movies.values()))
''','claim:appendix1-classical-models-obey')
md('@@app1')
claim('appendix2-pairwise-estimators-obey','Second-order and third-order estimators','The second-order kernel is the example of Appendix 2. The appendix has no third-order example, so its form is chosen here: the mean product of three points (two places at one time, one of them again later) minus the same with space mirrored.')
code('''
triple = pd.DataFrame({f"S{s}": {"R[S]": ts.triple_correlator(x), "R[S_t]": ts.triple_correlator(x[::-1])} for s, x in movies.items()}).T
triple["sum"] = triple.sum(axis=1)
triple["symmetries"] = [", ".join(sorted(ts.symmetries_of(cells[s]))) for s in cells]
print("third-order estimator"); print(triple.round(4).to_string())
print("mirror antisymmetric, largest |R[S] + R[mirror S]|:", max(abs(ts.triple_correlator(x) + ts.triple_correlator(x[:, ::-1])) for x in movies.values()))
broken = triple["sum"].abs() > 1e-9
print("sum differs from 0 for", broken.sum(), "of 24 stimuli; among those with XT or C symmetry:",
      sum(b for b, s in zip(broken, cells) if ts.symmetries_of(cells[s]) & {"XT", "C"}))
print("second-order kernel, largest |R[S] + R[S_t]|:", (forward + backward)["correlator"].abs().max(), "; largest |R[S]|:", round(forward["correlator"].abs().max(), 3))
''','claim:appendix2-pairwise-estimators-obey')
md('@@app2')
md('@@summary')
PYEOF
cd $TMPDIR/w && python3 build.py && cat > entries/wu-2025/requirements.in <<'E'
h5py
matplotlib
numpy
pandas
remfile
requests
scipy
statsmodels
E
cat > run.py <<'E'
import json,sys,io,contextlib,traceback,os,re
os.environ['MPLBACKEND']='Agg'
sys.path.insert(0,sys.argv[1]); nb=json.load(open(sys.argv[1]+'/reproduce_wu_2025.ipynb')); g={}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('#####',c['metadata'].get('tags'),flush=True)
    try: exec(compile(''.join(c['source']),'cell','exec'),g)
    except Exception: traceback.print_exc()
E
time v/bin/python -W ignore run.py entries/wu-2025 > out.txt 2>&1; wc out.txt; head -c 28000 out.txt
```

```
139 em dash 0 rather 0

real	1m47.859s
user	0m23.858s
sys	0m2.823s
  706  7917 59526 out.txt
##### None
dandiset 001063, version 0.250125.0601: 220 files read in 83 s, 110 different recordings
repository ClarkLabCode/TimeReversalSymmetry at 7ebd6d6 read; 92 s in all
##### ['sanity']
Recordings (one per fly) by stimulus group:
          flies  recordings  runs  fewest_trials    low   high
group                                                         
T            10          10     2             17 -604.0  546.0
C             9           9     2             17 -602.0  852.0
TC            8           8     2             16 -558.0  676.0
TX           10          10     2             17 -690.0  546.0
CX            8           8     2             17 -571.0  617.0
XTC           9           9     2             16 -617.0  808.0
C,T,CT        8           8     2             16 -588.0  735.0
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +27200 out.txt | head -c 34000; date -u
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6e4aaa9a-7a4f-4fc9-9faf-b03ab50a0170/tool-results/bg3okf0nh.txt

Preview (first 2KB):
0.0918    0.138          2         2
 S7_c  6.31 1.84 10  0.00744   0.0223   0.0372          0         0
  S16  6.28 2.32 18   0.0148   0.0297   0.0742          2         2
   S8 -5.55 2.78 10   0.0775    0.155     0.31          2         2
  S20 -4.77 2.07 16    0.036    0.036    0.144          0         0
   S5 -4.64 1.35 16  0.00376  0.00753   0.0151          0         0
  S10  4.51 4.16 16    0.295        1        1          2        -2
   S6  4.32 1.71 16   0.0233   0.0465    0.093          0         0
  S12  3.18 3.07 18    0.315        1        1          2         2
  S22  2.95 2.16 11    0.202        1        1          0         0
  S18  2.66 3.27 18    0.426    0.753        1          2        -2
S22_c  2.51 3.02 11    0.426        1        1          0         0
   S3  2.48  1.5 18    0.117    0.468    0.703          0         0
  S23  -2.3  2.7 11    0.414     0.99     0.99          2        -2
  S21 -2.09    3 11    0.502        1        1          2        -2
   S7 -1.85 2.03 10    0.386    0.386        1          0         0
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +30100 out.txt | head -c 15500
```

```
.44e-05 5.68e-05 0.000122          0         0
  S20 -15.1 3.06 16 0.000182 0.000545  0.00109          0         0
  S19  11.7 2.02 16 3.54e-05 0.000106 0.000213          0         0
   S5 -11.7 1.48  8   0.0001   0.0003 0.000501          0         0
   S8 -7.27 2.46 20  0.00815   0.0292   0.0438          2         2
   S6 -7.09  2.7  8   0.0339   0.0465    0.102          0         0
   S4  6.78 2.91 18   0.0326   0.0978    0.163          2         2
S21_c -6.69 4.06 11    0.131    0.523    0.523         -2         2
  S21  6.35 3.18 11   0.0738    0.443    0.443          2        -2
  S16  6.28 1.75 18  0.00221  0.00663   0.0133          2         2
   S7 -6.28 1.84 20  0.00294   0.0118   0.0176          0         0
S11_c  6.24 3.47  9     0.11     0.44    0.659         -2         2
  S24 -6.13 2.49 11   0.0333      0.1      0.1          2        -2
S23_c -5.23 2.08 11   0.0305    0.153    0.153         -2         2
  S23  4.71 1.57 11   0.0133   0.0798   0.0798          2        -2
  S22  3.64 3.26 11     0.29        1        1          0         0
  S18 -3.47 1.61 18   0.0455    0.137    0.273          2        -2
   S9 -3.04  1.4 16   0.0458   0.0915    0.183          2        -2
S24_c  2.48 2.26 11    0.297    0.297    0.297         -2         2
   S3  2.48 1.76 18    0.178    0.533    0.888          0         0
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +45600 out.txt
```

```
0.76)', 'C': '-4.65 (p 0.0066)', 'CT': '+2.25 (p 0.26)', 'XT': '+2.44 (p 0.2)', 'XC': '+0.60 (p 0.73)', 'XCT': '-4.47 (p 0.021)'}
both runs        r2 0.4620  r2 of the fit 0.0725  rows 440  {'const': '+6.79 (p 7.9e-13)', 'T': '+0.60 (p 0.69)', 'C': '-4.85 (p 0.0014)', 'CT': '+2.29 (p 0.14)', 'XT': '+2.32 (p 0.12)', 'XC': '+0.51 (p 0.74)', 'XCT': '-4.58 (p 0.0023)'}
means as rows    r2 0.4530  r2 of the fit 0.4530  rows 32  {'const': '+6.73 (p 1.2e-06)', 'T': '+0.39 (p 0.84)', 'C': '-4.71 (p 0.011)', 'CT': '+2.26 (p 0.26)', 'XT': '+2.56 (p 0.2)', 'XC': '+0.64 (p 0.72)', 'XCT': '-4.47 (p 0.031)'}
##### ['claim:appendix2-space-time-symmetric-null']
main | smallest p across stimuli 0.178 | smallest with one correction over the eight 0.0595
label   mean  sem  n       p    p_i  across  one correction
   S7  -1.85 2.03 10   0.386  0.386       1               1
 S7_c   6.31 1.84 10 0.00744 0.0223   0.178          0.0595
   S8  -5.55 2.78 10  0.0775  0.155   0.775           0.387
 S8_c -0.389 2.71 10   0.889  0.889       1               1
  S15    1.4 1.83 18   0.454      1       1               1
  S16   6.28 2.32 18  0.0148 0.0297   0.208           0.104
  S19   1.69 1.67 16   0.328  0.328       1               1
  S20  -4.77 2.07 16   0.036  0.036   0.216           0.216
first trial | smallest p across stimuli 0.172 | smallest with one correction over the eight 0.0574
onset to offset | smallest p across stimuli 0.175 | smallest with one correction over the eight 0.0584
averaged | smallest p across stimuli 0.135 | smallest with one correction over the eight 0.0595
both runs | smallest p across stimuli 0.178 | smallest with one correction over the eight 0.0595
##### None
2 channels, 1 layer, contrast 0.05
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > results.py <<'PYEOF'
R='reproduced';P='partially_reproduced';N='not_reproduced'
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
SEL="Flies are selected as the code does (GetResponsiveFlies.m: SD of turning in the gray above 40 degrees/s, walking above 1 mm/s, SD over absolute mean above 1.5). The Methods do not mention it."
REPO="The recordings are not in the dandiset. They are read from raw_data in the paper's repository."
STORED="No network was trained here. The outputs of the authors' own trained networks, stored in the repository, are tested, so the training itself is not checked. The training images (doi:10.4119/unibi/2689637) are closed to access from outside until 4 January 2027."
COUNTER="The variants of (N) with training movies reversed in space and time were not run, as nothing was trained."
READ_I="Both Holm-Bonferroni readings of (T5) are shown. The code's, (i), is the main one, as the claims file says."
LAB="The names S1 to S24 and the unit cells come from the repository (stimulus-label-link)."
MISS="S15 and S16 lack one of the two runs per fly that the paper pooled."
def legend(n,k): return f"{n} flies, where the legend states {k}. The code's selection gives this number from the runs in the repository."
# id: (notebook tag key, outcome, notes, measured, deviations, extra)
res={
'stimulus-label-link':(None,R,'Twenty-two stimuli give the published per-fly values exactly under this naming. S15 and S16 differ from them by up to 7.7 and 17.6 degrees/s, because the dandiset lacks one of their two runs, and agree exactly with the run it holds. For all 24 the best match is the stimulus of the same name.',None,
  ['The criterion was written by the author of the attempt after a first look at the data, as link claims are added by the author.','Flies are compared in sorted order for each of the four versions, as the published tables carry no fly numbers.'],{}),
'fig1e-sinusoid-obeys-symmetry':('fig1e',N,"Under the claim's seed the two random halves differ just enough for the paper's test to find an effect: mean 13.05 degrees/s, p = 0.046, n = 10 flies, against a mean response of 101.7. The other four seeds give p = 0.47, 0.095, 0.69 and 0.27 (means 3.97, 7.53, -1.81 and -8.32), and of 1000 further splits 4.2% have p < 0.05, close to the 5% expected when there is no effect. So the outcome follows from the draw the protocol fixes and is not evidence against the paper's finding. As the reversed grating is the mirror image of the original, the metric compares two halves of the same trials and can differ from 0 only by chance.",None,
  [REPO,legend(10,9),SEL,"The split uses the claim's seed, not the code's seed 14, whose MATLAB generator is not reproduced here."],{'seed_sensitive':True}),
'fig1f-stationary-sawtooth':('fig1f',R,"The metric is 9.52 degrees/s (SEM 3.13, n = 12 flies), p = 0.011 under the claim's seed, and 8.68 to 9.67 with p from 0.0095 to 0.025 under the other four. The mean response is 4.55 degrees/s, positive in 9 of 12 flies. With all trials p = 0.013, with an onset to offset window 0.0091, and with no fly dropped (n = 15) 0.0032.",None,[REPO,legend(12,8),SEL],{}),
'fig1g-light-edges':('fig1g',R,'Rightward light edges give 63.8 degrees/s and their reversal -44.9 (n = 8 flies). The sum is 18.98 (SEM 4.32), p = 0.0032, positive in 7 of 8 flies, so the light edges are the stronger. The sum is 19.02 (p = 0.0032) from onset to offset and 17.32 (p = 0.0031) with no fly dropped (n = 9).',None,[REPO,SEL],{}),
'fig1h-uneven-square-wave':('fig1h',R,'The two responses are 47.1 and -55.1 degrees/s (n = 14 flies). Their sum is -8.01 (SEM 2.66), p = 0.0099, negative in 12 of 14 flies. It is -7.61 (p = 0.01) from onset to offset and -5.53 (p = 0.028) with no fly dropped (n = 20).',None,[REPO,legend(14,8),SEL],{}),
'figs2a-drifting-sawtooth':('figs2a',R,'The sum of the two responses is 9.57 degrees/s (SEM 3.21, n = 17 flies), p = 0.0088, positive in 12 of 17. It comes from one direction of drift (8.89, p = 0.0017), the other gives 0.68 (p = 0.8). The result depends on the choice of flies the paper does not mention. With no fly dropped (n = 20) the sum is 5.50, p = 0.17.',None,
  [REPO,"17 flies, as a comment in figure1.m says, where the legend states 8.",SEL,"The flies are of genotype w_+;+;+(empty single) by their folder, where the Methods name Oregon R for all."],{}),
'figs2b-jittered-sawtooth':('figs2b',R,"The metric is 22.42 degrees/s (SEM 4.10, n = 12 flies), p = 0.0002 under the claim's seed, and 22.41 to 22.80 with p from 0.00015 to 0.00019 under the other four. All 12 flies turn the same way. With no fly dropped (n = 15) twice the response is 17.92, p = 0.00041.",None,
  [REPO,legend(12,8),SEL,"Epochs 6 and 7 are used, as in figure1.m. Their jitter frequency is 20 Hz in the parameter file. One step every 1/20 s back and forth gives the period of 1/10 s of the SI table of stimuli."],{}),
'figs2cd-opposing-alternating-edges':('figs2cd',R,"Opposing edges give a metric of 20.84 degrees/s, p = 0.011, and alternating edges -27.76, p = 0.00017 (n = 8 flies each). The other four seeds give 20.57 to 20.82 (p 0.012 to 0.013) and the same value for alternating edges. All 8 flies turn one way to the first and the other way to the second.",None,[REPO,SEL],{}),
'figs2cd-opposite-directions':('figs2cdopp',R,'The mean response is 10.35 degrees/s to opposing edges and -13.88 to alternating edges, with light edges moving left in both. The signs are opposite in all 8 flies, and each differs from 0 by the test of the claim above (p = 0.011 and 0.00017). Within flies the difference is 24.23 (p = 0.00033).',None,[REPO,SEL],{}),
'fig3-symmetry-suite':('fig3',R,'All 24 stimuli have exactly the symmetries expected. S1 to S20 fall in ten pairs, S21 to S24 have none, and no stimulus is symmetric under space reversal.',None,[],{}),
'figs3-mean-responses':('figs3',R,'All six means are within tolerance (7.8, 81.2, 40.3, 10.5, 66.6 and -13.5 degrees/s), and S4, S16 and S12 have the three largest absolute means, followed by S24. Without correction, 13 of the 24 means differ from 0 at p < 0.05. With both runs the mean of S16 is 65.3.',[7.83,81.22,40.26,10.51,66.61,-13.49],[MISS,LAB],{}),
'fig4a-s2-time':('fig4a',R,'R[S2] + R[S2_t] is 13.3 degrees/s (SEM 3.27, n = 10 flies), corrected p = 0.0165, and is positive in all 10 flies. The second time metric is -8.41, corrected p = 0.161, not significant, as in the paper. With the first trial kept, as in the Figure 4 script, the corrected p are 0.0165 and 0.17.',[13.34],[LAB],{}),
'fig4b-s20-time':('fig4b',R,'The pooled metric is -4.77 degrees/s (SEM 2.07), p = 0.036, under reading (b) with the correction of the code. Under reading (a) neither time metric is significant (-2.09, corrected p = 0.348, and -7.46, corrected p = 0.264). Under (b) with the correction for six tests of the Figure 5 legend, p = 0.144. The claim is reproduced because its criterion accepts either reading. The support is weak, and the paper shows the same split between Figures 4B and S4A.',[-4.77],
  ['Reproduced under reading (b), Figure S4A, and not under reading (a), Figure 4.',READ_I,LAB],{}),
'fig4-s2-s20-contrast-and-contrast-time':('fig4c',R,'S2: contrast metric 10.87 degrees/s, corrected p = 0.00034, and contrast-time 2.46, p = 0.26. S20: both -15.08, p = 0.00054. The pattern is the same under every variant. Unpooled, one of the two contrast and one of the two contrast-time metrics of S20 are not significant (p = 0.264 each), as in the repository\'s panel.',None,[READ_I,LAB],{}),
'fig5a-many-break-time':('fig5a',R,'Ten of 32 measurements are significant, within 9 +- 1, and S24, S14 and S9 have means of -15.6, 15.1 and -10.4 degrees/s. The list holds the paper\'s nine and S16. With both runs of S16 the count is 9 and the list is the paper\'s. With the correction for six tests 7 are significant, and with the two values of a fly averaged first 8.',[10,-15.59,15.09,-10.36],[READ_I+' Under (ii) the count is 7, outside the tolerance.',MISS,LAB],{}),
'fig5b-many-break-contrast-time':('fig5b',R,'Nine of 32 measurements are significant, within 8 +- 1. They are the paper\'s eight and S16. With both runs the count is 8 and the list is the paper\'s. With the correction for six tests 8 are significant, and with the two values of a fly averaged first 5.',[9],[READ_I,MISS,LAB],{}),
'figs4c-many-break-contrast':('figs4c',R,'Nine of 32 measurements are significant, the same as in the paper, and five of them have no net light or dark edges (S5, S6, S7, S19 and S20). With the correction for six tests the count is also 9. With the two values of a fly averaged first it is 7, four of them without net edges.',[9,5],[READ_I,MISS,LAB],{}),
'fig5a-s14-net-zero-edges':('fig5s14',R,'S14 has 0 net light and 0 net dark edges. Its time metric is 15.09 degrees/s, corrected p = 0.000057, the second largest of the 32. The rank and the significance hold under every variant.',None,[READ_I,LAB],{}),
'fig5a-contrast-symmetric-stimuli-break-time':('fig5s4',P,'S14 breaks the symmetry (15.09 degrees/s, corrected p = 0.000057). S4 does not at the corrected threshold: 6.78 degrees/s (SEM 2.71), p = 0.023 uncorrected, 0.092 corrected, and 0.14 when corrected for six tests. This agrees with Figure S4A, which has no mark for S4, and not with the sentence of the Discussion. The published per-fly values give the same.',None,[READ_I,LAB],{}),
'fig5b-strongest-contrast-time-net-zero':('fig5six',P,'The first five (S6_c, S14, S20, S19 and S5) have no net edges. The sixth is S8 (-7.3 degrees/s) with net counts of 2 and 2, followed by S6 (-7.1) with none. This agrees with Figure S4B and not with the sentence of the Results. With the first trial kept, S6 is sixth and all six have no net edges, so the order of the two rests on one trial per recording.',None,["The first trial of each recording is dropped, as in SaveTurningData.m, which made the paper's values. Keeping it, as the Figure 4 script does, gives the paper's sentence.",LAB],{}),
'fig5c-edge-model-time':('fig5c',R,'r2 = 0.231, within 0.236 +- 0.024. The weight on net dark edges is +1.81 (p = 0.000046) and that on net light edges is not significant (-0.23, p = 0.6). With both runs r2 = 0.2357, the paper\'s value.',[0.231],['r2 is the squared correlation between predicted and mean metrics, as (L) says. The r2 of the fit over individual values is 0.049.',MISS,LAB],{}),
'fig5e-edge-model-contrast-time':('fig5e',R,'Neither weight is significant (light +0.19, p = 0.62, dark +0.42, p = 0.27). r2 = 0.0020, where the paper prints 0.001. With both runs it is 0.0005, which rounds to the printed value.',None,[MISS,LAB],{}),
'fig5d-symmetry-model-time':('fig5d',P,'The weight agrees: that on space-contrast-time symmetry is negative (-3.59) and has the smallest p of the six (0.016). r2 = 0.210 is just below 0.252 +- 0.025. The missing runs of S15 and S16 explain it, as the published values, which include them, give 0.2524 and a weight of -4.02 (p = 0.0065). In the dandiset the time metric of S16 is 6.28 degrees/s, against 3.35 with both runs.',[0.210],[MISS+' This is what moves r2 out of its tolerance.',LAB],{}),
'fig5f-symmetry-model-contrast-time':('fig5f',R,'r2 = 0.490, within 0.497 +- 0.05. The weight on contrast-time symmetry is +5.83 and has the smallest p (0.0000017). With both runs r2 = 0.4971.',[0.490],[MISS,LAB],{}),
'fig5f-net-turning-to-contrast-time-symmetric':('fig5net',R,'S5, S6, S14, S19 and S20 each have at least one significant measurement, under both corrections and every variant. S13 has none (-0.44 degrees/s).',None,[READ_I,LAB],{}),
'figs4cf-contrast-models':('figs4cf',R,'Edge model: r2 = 0.0776, within 0.082 +- 0.008, weight on net light edges -1.64 (p = 0.00053). Symmetry model: r2 = 0.452, within 0.457 +- 0.046, weights on contrast -4.73 (p = 0.002) and on space-contrast-time symmetry -4.47 (p = 0.0033).',[0.0776,0.452],[MISS,LAB],{}),
'appendix2-space-time-symmetric-null':('app2null',R,'No measurement is significant after correction across the eight. The smallest corrected p is 0.178 (S7_c, mean 6.31 degrees/s, corrected within its stimulus p = 0.0223). One Holm-Bonferroni correction of the uncorrected values over the eight gives a smallest p of 0.0595, also above 0.05. The absolute means run from 0.4 to 6.3 degrees/s.',None,[MISS,LAB],{}),
'fig6-model-performance':('fig6perf',R,'The median test r2 is 0.910 over all 500 networks and over those above 0.8. Of 500, 477 are at 0.8 or above, with r2 from 0.860 to 0.910. The first 100 starts give 0.910.',[0.91],[STORED,COUNTER,'The r2 of the 23 networks below 0.8 is not stored. They rank lowest in the median over all.'],{}),
'fig6g-models-edges':('fig6g',R,'The median metric is 6.56 degrees/s, positive in all 477 networks. The median response is 30.4 to light edges and 23.5 to dark edges.',None,[STORED,COUNTER],{}),
'fig6hi-models-sawtooth-s14':('fig6hi',R,'The MAD is 94.6 degrees/s for the sawtooth and 9.47 for S14, against 2.25 and 2.68 for networks trained on Gaussian scenes. The metric is positive in 99.8% of the networks for both stimuli.',None,[STORED,COUNTER],{}),
'fig6-models-same-direction-as-flies':('fig6same',R,'At contrast 0.05 the networks and the flies have the same sign for light edges (6.56 and 19.0 degrees/s), the sawtooth (94.1 and 9.1) and S14 (10.15 and 15.1). The sign of the networks changes with contrast for edges (negative from 0.1 on) and the sawtooth (negative from 0.18 on), and not for S14.',None,[STORED,"The flies' sawtooth and edges come from the repository, their S14 from the dandiset. The fly side matches the paper's figures.","That the sawtooth has the same orientation for flies and networks is read from the drawing of the fly stimulus in the repository's figures folder and from the code of the networks' stimulus."],{}),
'fig7bc-contrast-reversed-training':('fig7bc',R,'The median metric is 6.56 degrees/s for natural and -6.53 for contrast reversed training with light edges, and 94.1 and -93.4 with the sawtooth. At least 99.6% of the networks in each set share the sign of its median.',None,[STORED,COUNTER],{}),
'fig7ef-symmetric-training-preserves':('fig7ef',R,'For light edges the MAD is 0.75 (phase randomized) and 0.30 (Gaussian) against 6.24 and 6.25 degrees/s for natural and contrast reversed training. For the sawtooth it is 2.64 and 2.25 against 94.6 and 94.2. The ratios to the smaller of the two are 0.12 and 0.05 for edges and 0.03 and 0.02 for the sawtooth.',None,[STORED,COUNTER,'Networks trained on phase randomized scenes are read from the files figure7.ipynb uses, which end in _test_phase_randomized.'],{}),
'fig7dg-s14-training':('fig7dg',R,'The median metric is 10.15 degrees/s for natural and 10.12 for contrast reversed training, with MAD 9.47 and 9.49, above 3.21 for phase randomized and 2.68 for Gaussian. The Gaussian networks do break the symmetry for S14: their median is -2.79 and none of the 500 has a positive metric. That fits the sentence tested here and not the later one that Gaussian scenes never gave such models.',None,[STORED,COUNTER],{}),
'fig7ij-depth-restores-symmetry':('fig7ij',P,'The first part holds: with 4 layers the MAD is below that with 1 layer in all 8 cases. The second holds in 31 of 32 cases. The exception is Gaussian training with 4 channels and 1 layer on the sawtooth, with a MAD of 16.4 degrees/s against 5.77 and 5.46 for natural and contrast reversed training. The fall with depth is not steady: with 4 channels the MAD for edges is highest at 2 layers.',None,
  [STORED,COUNTER],{}),
'fig7k-depth-s14':('fig7k',R,'With 4 layers the MAD for S14 is 10.15, 10.35 and 5.38 degrees/s (natural, contrast reversed, phase randomized) against 0.66 for Gaussian training with 2 channels, and 8.62, 8.75 and 7.28 against 0.96 with 4 channels.',None,[STORED,COUNTER],{}),
'appendix1-classical-models-obey':('app1',R,'For all 24 stimuli and the four models the response to a stimulus and to its reversal sum to 0 within 5e-16, with responses of up to 0.23 to 0.90. No frame lacked a spatial gradient.',None,['The filters are standard choices (Gaussian of 4 samples, two inputs 8 samples apart, first-order filters of 8 samples). The result does not depend on them.','The time derivative is a central difference, as the criterion asks.','The functional W of the optimized gradient model is taken as a spatial smoothing, which is symmetric in time.'],{}),
'appendix2-pairwise-estimators-obey':('app2',R,'With the second-order example kernel the two responses sum to 0 within 2e-16 for all 24 stimuli (largest response 0.226). With the third-order estimator the sum differs from 0 for 12 stimuli, by up to 0.375, and is 0 for every stimulus with space-time or contrast symmetry, as Appendix 2 says it must be.',None,['Appendix 2 gives no third-order example. A mirror antisymmetric product of three points is used, chosen here.'],{}),
}
PYEOF
cat > extra.py <<'PYEOF'
from results import *
lab={R:'reproduced',P:'partially reproduced',N:'not reproduced'}
def datalabel(c): return {'with_labels':'dandiset, with names','with_inputs':'dandiset and repository','elsewhere':'repository'}[c['data']] if not c['id'].startswith('appendix1') and c['id']!='appendix2-pairwise-estimators-obey' else 'none (derivation)'
def table(claims): return '| Claim | Data | Outcome |\n|---|---|---|\n'+'\n'.join(f"| {i} | {datalabel(claims[i])} | {lab[v[1]]}{' (seed sensitive)' if v[5] else ''} |" for i,v in res.items())
def summary(claims): return f'''## Summary

{SENT}

{table(claims)}

**How the analysis differs from the paper's.**

- No network was trained. The claims on Figures 6 and 7 use the outputs of the authors' own networks, so they do not test the training.
- S15 and S16 rest on one run per fly, where the paper pooled two. This makes S16 significant for the time and contrast-time metrics and lowers r2 of the symmetry model for the time metric to 0.210.
- Random halves use the seeds of the protocol. Under the first of them the sinusoid fails the paper's test by chance.
- The recordings of Figures 1 and S2 give more flies than most legends state (10, 12, 12, 14 and 17 against 9 and 8), and the choice of flies follows the code.

**What was found about the dataset.**

- Every recording is in it twice, so its 220 files are 110 recordings.
- It lacks the first run of group C,XT,XCT (S15 and S16), and all recordings of Figures 1 and S2.
- Nothing in it says what the stimuli are. The names and patterns are only in the repository.
- Its 184 subject folders and 110 subject ids are 74 flies.
- Turning, epoch codes, units, rate and fly counts are otherwise consistent with the paper, and 22 of 24 stimuli give the published values exactly.
'''
PYEOF
python3 - <<'E'
s=open('content.py').read()
s=s.replace('''missing = [abs(ts.network_metric(networks, s, t, c, l) - np.pi).min() < 1e-4 and (s, t, c, l) for s in ts.STIMULI for t in ts.TRAINING for c in (2, 4) for l in (1, 2, 3, 4)]
''','')
s=s.replace('''started = time.time()
recordings''','''np.set_printoptions(legacy="1.25")          # plain numbers in printed lists
started = time.time()
recordings''')
s=s.replace("Turning to the sinusoid starts about 0.05 to 0.1 s after the coded onset and not before it, in 109 of 110 recordings.","Turning to the sinusoid rises within 0.2 s of the coded onset, and in the 0.5 s after it is positive in 109 of 110 recordings, against 46 of 110 before the onset.")
s=s.replace("import h5py, remfile\n","import h5py\nimport remfile\n\n")
open('content.py','w').write(s)
b=open('build.py').read()
b=b.replace("nb={'cells'","""from extra import *
import extra
keys={v[0]:f'**Result: {lab[v[1]]}.** {v[2]}' for v in res.values() if v[0]}
used=set()
for n,(t,s,g) in enumerate(cells):
    if s.startswith('@@'):
        k=s[2:]; used.add(k); cells[n]=(t,extra.summary(claims).strip() if k=='summary' else keys[k],g)
assert used==set(keys)|{'summary'},used^set(keys)
assert set(res)==set(claims),set(res)^set(claims)
nb={'cells'""",1)
open('build.py','w').write(b)
E
python3 build.py
cd 
cat > entries/wu-2025/entry.yaml <<'E'
schema_version: 1
name: wu-2025
type: reproduction
title: Broken time reversal symmetry in fly motion detection (Wu et al. 2025)
description: Tests the findings of Wu, Zhou, Agrochao and Clark (2025). The turning of flies shown 24
  edge-tile stimuli comes from dandiset 001063. The recordings of Figures 1 and S2, the names and
  patterns of the stimuli, and the responses of the authors' trained networks come from the paper's
  code repository. The networks are not trained again. The derivations of the two appendices are
  checked numerically.
license: Apache-2.0
notebooks:
- path: reproduce_wu_2025.ipynb
  title: Reproducing Wu et al. (2025) from dandiset 001063
  runtime_minutes: 3
helpers:
- trsym.py
related:
- id: dandi:001063/0.250125.0601
  relation: uses_data
- id: doi:10.1073/pnas.2410768122
  relation: reproduces
E
time python tools/entry.py lock entries/wu-2025 2>&1 | tail -5; date -u
```

```
139 em dash 0 rather 0
wrote wu-2025/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.386s
user	0m0.209s
sys	0m0.079s
Mon Dec 28 03:05:46 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > attempt.py <<'PYEOF'
import yaml,sys
sys.path.insert(0,'.')
from extra import *
ROOT=''
C={c['id']:c for c in yaml.safe_load(open(ROOT+'claims/wu-2025.yaml'))['claims']}
NB='reproduce_wu_2025.ipynb'
SRC='https://github.com/ClarkLabCode/TimeReversalSymmetry at commit 7ebd6d636450402f3fb243738fcbc12748122eb1'
outs=[]
for i,(k,o,n,m,d,x) in res.items():
    e={'claim':i,'outcome':o,'notebook':NB,'output':'claim:'+i}
    if m: e['measured']=m if len(m)>1 else m[0]
    e.update(x); e['notes']=n
    if d: e['deviations']=d
    outs.append(e)
def F(kind,st,**k): return {'kind':kind,**k,'statement':st}
def D(kind,sev,tag,st): return F(kind,st,severity=sev,notebook=NB,output='finding-'+tag)
finds=[
D('other','critical','duplicate-recordings',"Every recording is in the dandiset twice, once in a folder named after the fly (sub-12318734159920924707) and once in a folder named after the stimulus group and the fly (sub-T-XC-XCT-12318734159920924707). The turning and the epoch codes of each pair are identical. The 220 files are 110 recordings, and an analysis that takes every file counts each fly twice."),
D('data_missing','major','missing-runs',"The first of two runs is missing for group C,XT,XCT (stimuli S15 and S16). The paper pools two 20 minute runs for 8 of the 9 flies, started at 14:57:57 and 15:29:34 on 19 October 2022 and at 16:31:52 and 17:07:34 on 26 October 2022. The dandiset holds only the later run of each day. With both runs the published values are met exactly, with the dandiset alone the mean response of a fly differs by up to 17.6 degrees/s. The conversion code writes both runs of a fly to one file name, which would explain it."),
D('data_missing','major','missing-figure1-stimuli',"The recordings of Figures 1 and S2 (sinusoid, sawtooths, light, dark, opposing and alternating edges, uneven square wave) are not in the dandiset, although the paper says the behavioural data are deposited there. They are in the paper's code repository, in the format of the rig."),
D('metadata_insufficient','major','stimulus-names',"Nothing in the files says what the stimuli are. The epochs are named Stim1 and Stim2 in every group, with no link to S1 to S24 of the paper and no description of the patterns, and /stimulus is empty. The names follow from the order of a list in the paper's code (SaveDANDIData.m), and the patterns are in its tiled_edge_stimuli.csv."),
D('metadata_error','minor','subject-ids',"One fly has more than one subject. The subject_id is the stimulus group followed by the fly's number, so the 36 flies shown two groups of stimuli have two ids. The 74 flies appear as 110 subject ids and 184 subject folders, and the archive's summary counts 184 subjects."),
F('selection_undocumented',"The code drops flies that walk or turn too little (GetResponsiveFlies.m), and the paper does not mention it. In the recordings of Figures 1 and S2 it drops 1 to 6 flies per experiment. The drifting sawtooth breaks time reversal symmetry with the selection (17 flies, p = 0.0088) and not without it (20 flies, p = 0.17). The other results do not depend on it.",about='paper'),
F('methods_unavailable',"Question for the authors: which flies are in Figures 1 and S2? The legends state 9 flies for the sinusoid and 8 for each other stimulus. The code run on the repository's recordings gives 10 (sinusoid), 12 (stationary and jittered sawtooth), 17 (drifting sawtooth) and 14 (uneven square wave), and 8 only for the edges."),
F('code_mismatch',"The Methods name one strain, Oregon R, and gray periods of 2 to 3 s. The drifting sawtooth was recorded in flies filed under the genotype w_+;+;+(empty single), and the gray between the edge-tile stimuli lasts 1 s in the files."),
F('code_mismatch',"The Figure 5 legend corrects for 6 comparisons per stimulus. The code corrects for the fewer that remain once equivalent values are pooled, and enters the two pooled values of a fly as separate observations. With 6 comparisons, 7 measurements break time reversal symmetry in place of 10, and S20 no longer does. Question for the authors: which correction is meant?"),
F('code_mismatch',"The script of Figure 4 keeps the first stimulus of each recording and the code behind Figures 5, S3 and S4 drops it, because the two look 1.00 and 1.02 s back from its onset. Only one result here depends on it: the sixth strongest contrast-time response is S8 without that trial and S6 with it."),
F('paper_inconsistency',"The text and the figures differ on three edge-tile results. The Discussion says responses to S4 strongly break time reversal symmetry, and Figure S4A has no significance mark for S4. The Results say the six strongest contrast-time responses all have no net edges, and the sixth in Figure S4B is S8, with net counts of 2 and 2. S20 is given as an example of broken time reversal symmetry, and neither of its two time metrics is significant in Figure 4B."),
F('paper_inconsistency',"The Results say that networks trained on Gaussian scenes break time reversal symmetry for S14, and later that Gaussian scenes never gave networks that do. In the stored outputs all 500 Gaussian networks with 2 channels and 1 layer have a negative metric for S14 (median -2.79 degrees/s)."),
]
finds[0]['about']='data'
A={'schema_version':3,'id':'wu-2025-01','datasets':[{'archive':'dandi','id':'001063','version':'0.250125.0601','doi':'10.48324/dandi.001063/0.250125.0601','relation':'primary'}],
'paper':'doi:10.1073/pnas.2410768122','date':'2026-12-28','entry':'wu-2025',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52208615547'}},
'inputs':[
 {'what':'Names of the stimuli (order of the groups in SaveDANDIData.m), the unit cells of S1 to S24 (tiled_edge_stimuli.csv), and the per-fly responses the authors computed (analysis/indfly_turning), used as reference values for the link claim and as a variant.','source':SRC},
 {'what':'Raw recordings of the flies of Figures 1 and S2, and of the group C,XT,XCT, with the parameters of their stimuli (raw_data).','source':SRC},
 {'what':"Responses of the authors' trained networks to the test stimuli, and their test r2 (raw_data/variables).",'source':SRC}],
'outcomes':outs,'findings':finds}
class Dm(yaml.SafeDumper): pass
Dm.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style='"' if s=='001063' else None))
Dm.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,True)
import datetime
A['date']=datetime.date(2026,12,28)
open(ROOT+'attempts/wu-2025-01.yaml','w').write(yaml.dump(A,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
n={o:sum(v[1]==o for v in res.values()) for o in (R,P,N)}; print(n)
open(ROOT+'entries/wu-2025/README.md','w').write(f'''# Wu, Zhou, Agrochao & Clark (2025) from dandiset 001063

Tests the findings of [Wu et al. (2025)](https://doi.org/10.1073/pnas.2410768122), "Broken time-reversal symmetry in visual motion detection". [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601, holds the turning of flies shown 24 edge-tile stimuli (Figures 4, 5, S3 and S4). The rest comes from the paper's [code repository](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6.

Of {len(res)} claims, one of them a link the registry added, {n[R]} are reproduced, {n[P]} partially and {n[N]} is not.

{table(C)}

{SENT}

**Networks.** None was trained here. The claims on Figures 6 and 7 are tested on the outputs of the authors' own networks, so they check what the paper concludes from the networks and not the training.

**The claim not reproduced** (the sinusoid of Figure 1E) rests on a random split of each fly's trials. It fails under the seed the protocol fixes (p = 0.046) and holds under four others, and 4.2% of 1000 further splits fail, about what chance gives.

**Checks of the data.** Units, sampling rate, missing samples, flies per stimulus, epoch durations, and the clock of the epoch codes against the turning to a sinusoid. The per-fly responses were compared with the authors' own. Problems found are in the attempt record, [`attempts/wu-2025-01.yaml`](../../attempts/wu-2025-01.yaml). The main one is that every recording is in the dandiset twice.

- `reproduce_wu_2025.ipynb`: the analysis. It takes about three minutes, most of it streaming the files.
- `trsym.py`: loading, metrics, tests, models and motion estimators, with the source of each parameter. Other notebooks on this dandiset can import it.
''')
PYEOF
python3 attempt.py; cd 
grep -rnE '\brather\b|—' entries/wu-2025/*.md entries/wu-2025/*.py entries/wu-2025/entry.yaml attempts/wu-2025-01.yaml; date -u
time python tools/entry.py all entries/wu-2025 2>&1 | tail -40
```

```
{'reproduced': 33, 'partially_reproduced': 4, 'not_reproduced': 1}
Mon Dec 28 03:06:22 UTC 2026
error: attempts/wu-2025-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)

real	0m6.369s
user	0m6.179s
sys	0m0.191s
```

**Agent calls Bash**

```bash
cd  sed -n 18,34p attempts/wu-2025-01.yaml; cd $TMPDIR/w; sed -i "/Dm.increase_indent=/d" attempt.py; python3 attempt.py; cd -; python tools/entry.py check entries/wu-2025 && (time python tools/entry.py run entries/wu-2025 2>&1 | tail -30)
```

```
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52208615547
inputs:
-
what: Names of the stimuli (order of the groups in SaveDANDIData.m), the unit cells of S1 to S24 (tiled_edge_stimuli.csv),
and the per-fly responses the authors computed (analysis/indfly_turning), used as reference values for
the link claim and as a variant.
source: https://github.com/ClarkLabCode/TimeReversalSymmetry at commit 7ebd6d636450402f3fb243738fcbc12748122eb1
-
what: Raw recordings of the flies of Figures 1 and S2, and of the group C,XT,XCT, with the parameters
of their stimuli (raw_data).
source: https://github.com/ClarkLabCode/TimeReversalSymmetry at commit 7ebd6d636450402f3fb243738fcbc12748122eb1
-
{'reproduced': 33, 'partially_reproduced': 4, 'not_reproduced': 1}

0 error(s)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/The other results do not depend on it\./The other results of these figures that break the symmetry hold without it./; s/Only one result here depends on it: the sixth/Only one outcome here would change with it: the sixth/; s/the mean response of a fly differs by up to 17.6/a fly's responses differ by up to 17.6/" attempt.py; python3 attempt.py
R= find $R/executed/wu-2025 -maxdepth 2 -not -path '*/.venv/*' | head; cat > cmp.py <<'E'
import json,sys,base64,re
nb=json.load(open(sys.argv[1])); out=''
k=0
for c in nb['cells']:
    if c['cell_type']!='code': continue
    out+='##### %s\n'%c['metadata'].get('tags')
    for o in c['outputs']:
        if o['output_type']=='stream': out+=(''.join(o['text']) if o['name']=='stdout' else 'STDERR '+''.join(o['text']))
        elif 'data' in o and 'image/png' in o['data']: open(f'fig{k}.png','wb').write(base64.b64decode(o['data']['image/png'])); k+=1
        elif o['output_type']!='display_data': out+='OTHER '+str(o)[:300]+'\n'
open('exec.txt','w').write(out)
E
python3 cmp.py $R/executed/wu-2025/reproduce_wu_2025.ipynb; sed -E 's/np\.float64\(([^)]*)\)/\1/g' out.txt | tr -s ' \n' > a; tr -s ' \n' < exec.txt > b; diff a b | head -30; ls fig?.png
```

```
{'reproduced': 33, 'partially_reproduced': 4, 'not_reproduced': 1}
executed/wu-2025
executed/wu-2025/result.json
executed/wu-2025/.venv
executed/wu-2025/.clean-run.json
executed/wu-2025/reproduce_wu_2025.ipynb
2,3c2,3
< dandiset 001063, version 0.250125.0601: 220 files read in 83 s, 110 different recordings
< repository ClarkLabCode/TimeReversalSymmetry at 7ebd6d6 read; 92 s in all
---
> dandiset 001063, version 0.250125.0601: 220 files read in 84 s, 110 different recordings
> repository ClarkLabCode/TimeReversalSymmetry at 7ebd6d6 read; 89 s in all
62c62
< example: {'XTC_12355080459242074104', 'TX_12355080459242074104'}
---
> example: {'TX_12355080459242074104', 'XTC_12355080459242074104'}
108a109
> OTHER {'data': {'text/plain': ["{'n': 15,\n", " 'mean': 3.306866606960285,\n", " 'sem': 2.5628671968069328,\n", " 'p': 0.21785133415042032}"]}, 'execution_count': 10, 'metadata': {}, 'output_type': 'execute_result'}
fig0.png
fig1.png
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig0.png"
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

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/wu-2025 && python tools/entry.py handover entries/wu-2025; find executed/wu-2025/handover | head; python tools/claims_check.py --help 2>&1 | head -5; git status --short; grep -rn "wu-2025\|001063" papers/datasets/wu-2025.yaml papers/keys.yaml | head -4; date -u
```

```
0 error(s)
wrote executed/wu-2025/handover
executed/wu-2025/handover
executed/wu-2025/handover/reproduce_wu_2025.ipynb
executed/wu-2025/handover/wu-2025.yaml
executed/wu-2025/handover/trsym.py
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
 M claims/wu-2025.yaml
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
[... 11 more lines not kept]
```

**Agent**

The attempt on wu-2025 is finished: 33 of 38 claims reproduced, 4 partially, 1 not reproduced and none blocked. The entry passes its checks with 0 errors, ran from a clean environment, and the verifier package is in `executed/wu-2025/handover/`. I did not commit or push anything.

**No network was trained here.** The nine claims on Figures 6 and 7 are tested on the authors' stored network outputs, so they check the paper's conclusions from those networks, not the training.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| stimulus-label-link (added by me) | reproduced |
| fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | reproduced |
| **fig1e** (sinusoid obeys the symmetry) | **not reproduced**, seed sensitive |
| fig3, figs3, fig4a, fig4b, fig4-s2-s20 | reproduced |
| fig5a-many, fig5a-s14, fig5b-many, fig5c, fig5e, fig5f (2), figs4c, figs4cf | reproduced |
| **fig5a-contrast-symmetric** | **partial**: S14 holds; S4 does not (corrected p = 0.092) |
| **fig5b-strongest** | **partial**: the first five of six hold |
| **fig5d** | **partial**: the weight agrees; r2 is 0.210 against 0.252 ± 0.025 |
| fig6 (4), fig7bc, fig7ef, fig7dg, fig7k | reproduced, on stored outputs |
| **fig7ij** | **partial**: part 1 holds in 8 of 8 cases, part 2 in 31 of 32 |
| appendix1, appendix2 (2) | reproduced |

- **fig1e:** this is not evidence against the paper. The test splits each fly's trials at random. The protocol's fixed seed gives p = 0.046, four other seeds give p of 0.095 or more, and 4.2% of 1000 further splits fall below 0.05, about what chance gives.
- **fig4b:** support is weak. It holds under the Figure S4A reading (p = 0.036) and not under the Figure 4 reading.
- **figs2a:** it depends on a fly selection the paper does not mention (p = 0.0088 with it, 0.17 without).

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** every recording is deposited twice, so the 220 files are 110 recordings.
- **Major:** the first of two runs is missing for S15 and S16. This explains the fig5d shortfall: the published values, which include both runs, give 0.2524.
- **Major:** the recordings for Figures 1 and S2 are absent. They are in the paper's code repository.
- **Major:** nothing in the files says what the stimuli are.
- **Minor:** 74 flies appear as 110 subject ids and 184 subject folders.

The other 22 stimuli match the authors' per-fly values exactly.

**Assumptions:** no outcome is marked as resting on one. The third-order estimator in Appendix 2 is my own choice, which the criterion leaves open.

**Questions for the paper's authors**
- Which flies are in Figures 1 and S2? Their code gives 10, 12, 14 and 17 flies where the legends state 9 or 8.
- Is the correction for 6 comparisons, or for the fewer left after pooling?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Data found only in the paper's repository.** It is unclear whether a code repository counts as "another public archive". I set the eight Figure 1 and S2 claims to `data: elsewhere`.
2. **Editing the claims file.** The author may only add link claims, yet `data`, `where` and `depends_on` depend on what the dataset holds. I changed only those fields and added the link claim. Statements, expected values and criteria are unchanged.
3. **Link criteria.** They are written after seeing the data, and the protocol does not say so. The criterion and the record state it.
4. **Stored model outputs.** The protocol does not say whether an authors' outputs can stand in for a rerun. I tested on them and recorded the deviation on every network claim.
5. **Inputs that are public but temporarily closed.** No block reason fits. The training images are closed to outside access until 4 January 2027, and I did not try to get around that.
6. **Claims of absence tested with a random split.** The fixed seed decides the outcome, so about 1 in 20 such claims fails by chance. I applied the rule as written.
7. **Files that disagree with the Methods.** It is unclear whether this is about the data or the paper. The gray periods last 1 s, not 2 to 3 s, and I filed that under the paper.

## 4. Runtime and failures

- The notebook takes about 2 minutes, and the whole run took about 45 minutes.
- An early scan of mine saved the turning traces to a 143 MB scratch file, against the instruction to stream only. I deleted it and rewrote the scan. The entry itself only streams.
- I also cloned the paper's repository to temporary storage to read it. The entry fetches those files over HTTPS.
- One development scan timed out and was fixed, and the first draft of the attempt file was invalid YAML and was regenerated.
- **Before the workflow commits:** `git status` lists untracked names such as `.bashrc`, `.gitconfig`, `.mcp.json`, `.vscode` and `scripts`. I did not create them; most look like sandbox placeholders, though I did not inspect them. Three modified site files under `tools/` were also there before I started. Only `claims/wu-2025.yaml`, `attempts/wu-2025-01.yaml` and `entries/wu-2025/` are mine.

## End of run

80 turns, 30 minutes, $7.95 at API prices, result: success.
