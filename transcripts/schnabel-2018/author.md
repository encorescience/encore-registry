# schnabel-2018 · author · run 49883181306

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives
```

```
<persisted-output>
Output too large (74.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/bu6shyvb2.txt

Preview (first 2KB):
Wed Dec 16 19:26:29 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/bu6shyvb2.txt"
}
```

```
1	Wed Dec 16 19:26:29 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1048 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 docs docs/archives; cat claims/schnabel-2018.yaml; cat papers/datasets/schnabel-2018.yaml; ls questions | grep schnab; ls entries | grep -i schnab
```

```
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/bevay51tk.txt

Preview (first 2KB):
docs:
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
[... 47 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/schnabel-2018.yaml"
}
```

```
1	# Claims for Schnabel, Bossens, Lorteije, Self, Op de Beeck & Roelfsema (2018), "Figure-ground
2	# perception in the awake mouse and neuronal activity elicited by figure-ground stimuli in primary
3	# visual cortex", Scientific Reports 8, 17800, on EBRAINS dataset 10.25493/NHHM-1S5.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-16,
5	# protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the version of record (open access), as the Europe PMC JATS full text (PMC6290763)
8	# extracted to paper/10.1038-s41598-018-36087-8.txt, with Methods, figure legends and the
9	# Supplementary Information (one page, the Figure S1 learning curves, from the publisher's PDF). No
10	# PDF of the main article is under paper/. The two equations of the Methods (the CSD and d') are
11	# images in the article and are missing from the text; their words survive, and the criteria below
12	# name the readings that the words allow.
13	#
14	# Code read: none. The paper links no code, and its Data Availability statement says the data are
15	# available upon request. The latency fit and the cluster-based CSD test are taken from ref. 12
16	# (Self et al. 2013, PNAS), which the Methods cite for both; the fitted function is not given in
17	# this paper.
18	#
19	# The EBRAINS dataset is described on the archive as the electrophysiological recordings in V1 of
20	# awake mice (figure, edge, ground and hole responses, CSD). The behavioural experiment (claims
[... 695 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/schnabel-2018.yaml; ls questions | grep schnab; ls entries | grep -i schnab; ls attempts | grep schnab; cat docs/archives/ebrains.md
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-018-36087-8
title: Figure-ground perception in the awake mouse and neuronal activity elicited by figure-ground stimuli
  in primary visual cortex
datasets:
- archive: ebrains
  id: nhhm-1s5
  relation: primary
# EBRAINS

- **Datasets.** A dataset version in the EBRAINS Knowledge Graph. The registry
  names it by its DOI's suffix: `10.25493/Q0FG-1X8` is `EBRAINS:Q0FG-1X8`, in
  folders `ebrains-q0fg-1x8` (EBRAINS DOIs ignore case). The version's
  Knowledge Graph id, a UUID, is `kg_id` in the registry's list,
  `targets/ebrains.json`; its record is at
  `https://search.kg.ebrains.eu/instances/<kg_id>`, and its public metadata,
  with no account, at
  `https://search.kg.ebrains.eu/api/groups/public/documents/<kg_id>`. Only
  datasets whose files the data proxy lists without an account can be read;
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
t=json.load(open('targets/ebrains.json'))
items = t if isinstance(t,list) else t.get('targets', t.get('datasets', t))
for x in items:
    s=json.dumps(x)
    if 'NHHM' in s.upper():
        print(json.dumps(x,indent=1)[:6000])
"
```

```
{
 "id": "nhhm-1s5",
 "kg_id": "476f9d47-d7b4-4ee0-a0a1-3ec075a10069",
 "name": "Neuronal activity elicited by figure-ground stimuli in primary visual cortex of the awake mouse",
 "url": "https://search.kg.ebrains.eu/instances/476f9d47-d7b4-4ee0-a0a1-3ec075a10069",
 "doi": "10.25493/NHHM-1S5",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/NHHM-1S5"
 ],
 "released": "2020-03-18",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "Figure-ground segregation is the process by which the visual system identifies image elements of figures and segregates them from the background. This dataset of electrophysiological recordings in V1 of awake mice revealed that the responses elicited by figures were stronger than those elicited by the background and even stronger at the edge between figure and background. A figural response could even be evoked in the absence of a stimulus in the V1 receptive field. Current-source-density analysis suggested that the extra activity was caused by synaptic inputs into layer 2/3. The results of the dataset were published (see related publications).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p4791e-ext-d000016_NeurAct-FigureGroundStim-V1_pub/ext-d000016_NeurAct-FigureGroundStim-V1_data-descriptor.pdf",
 "asset_count": 82,
 "size_gb": 1.2402,
 "data_standards": [
  "MATLAB",
  "MATLAB script",
[... 200 more lines not kept]
```

**Agent**

Dataset found: 82 files, including MATLAB analysis scripts and per-session MUA/LFP .mat files. Listing the rest.

**Agent calls Bash**

```bash
python3 -c "
import json
t=json.load(open('targets/ebrains.json'))
items = t if isinstance(t,list) else t.get('targets', t.get('datasets', t))
for x in items:
    if x['id']=='nhhm-1s5':
        for f in x['files']: print(f['path'], f['size'])
        print({k:v for k,v in x.items() if k!='files'})
"; ls paper; ls entries/fouke-2025; head -c 3000 entries/fouke-2025/entry.yaml
```

```
ExamplePenetration.m 7929
Licence (CCBY).pdf 127919
MUA_LFP 0
MUA_LFP/BootstrappedCSD.mat 29717
MUA_LFP/CSDAcrossTrials.m 4204
MUA_LFP/ExamplePenData.mat 21355061
MUA_LFP/FGDouwe20130417.mat 14923507
MUA_LFP/FGDouwe20130418.mat 24395558
MUA_LFP/FGDouwe20130419.mat 47311819
MUA_LFP/FGDouwe20130501.mat 24117749
MUA_LFP/FGDouwe20130502.mat 23300080
MUA_LFP/FGDouwe20130506.mat 33443069
MUA_LFP/FGDouwe20130507.mat 35937525
MUA_LFP/FGLuigi20140204.mat 49921774
MUA_LFP/FGLuigi20140205.mat 42906046
MUA_LFP/FGLuigi20140206.mat 29417459
MUA_LFP/FGLuigi20140207.mat 29360113
MUA_LFP/FGLuigi20140210.mat 10831512
MUA_LFP/FGLuigi20140211.mat 38771286
MUA_LFP/FGLuigi20140212.mat 43136048
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -250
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
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; sed -n '1,400p' paper/10.1038-s41598-018-36087-8.txt | grep -n "Methods\|Statistical\|Normaliz\|Latency\|CSD\|d’\|SNR\|bootstrap" | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q venv && . venv/bin/activate && uv pip install -q fsspec aiohttp requests scipy numpy h5py pandas statsmodels pypdf 2>&1 | tail -2; python -c "import fsspec,scipy;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; mkdir -p $TMPDIR/code; python - <<'EOF'
import fsspec, os, json, requests
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/476f9d47-d7b4-4ee0-a0a1-3ec075a10069"
r=requests.get(base+"?limit=500").json()
print(r.keys() if isinstance(r,dict) else type(r))
objs=r['objects']; print(len(objs)); print(objs[0])
out=os.environ['TMPDIR']+'/code'
for o in objs:
    n=o['name']
    if n.endswith('.m'):
        with fsspec.open(base+'/'+n,'rb') as f: txt=f.read().decode('latin1')
        open(out+'/'+n.replace('/','__'),'w').write(txt)
EOF
ls -la $TMPDIR/code
```

```
dict_keys(['objects', 'container', 'prefix', 'delimiter', 'marker', 'limit'])
82
{'hash': '52c26b73d70de2e2374a35270eb187ab', 'last_modified': '2025-01-23T04:05:20', 'bytes': 7929, 'name': 'ExamplePenetration.m', 'content_type': 'application/octet-stream'}
total 164
drwxr-xr-x 2 runner runner  4096 Dec 16 19:27 .
drwx------ 7 runner runner  4096 Dec 16 19:26 ..
-rw-r--r-- 1 runner runner  7929 Dec 16 19:27 ExamplePenetration.m
-rw-r--r-- 1 runner runner  4204 Dec 16 19:27 MUA_LFP__CSDAcrossTrials.m
-rw-r--r-- 1 runner runner   875 Dec 16 19:27 MUA_LFP__Usedchannelswithdepth.m
-rw-r--r-- 1 runner runner  3001 Dec 16 19:27 MUA_LFP__alignCSDs.m
-rw-r--r-- 1 runner runner 51770 Dec 16 19:27 MUA_LFP_analysis.m
-rw-r--r-- 1 runner runner  8448 Dec 16 19:27 Matlab__clusterCSDstat.m
-rw-r--r-- 1 runner runner  8502 Dec 16 19:27 Matlab__clusterCSDstatoneSide.m
-rw-r--r-- 1 runner runner   104 Dec 16 19:27 Matlab__dprime.m
-rw-r--r-- 1 runner runner   601 Dec 16 19:27 Matlab__justCSD.m
-rw-r--r-- 1 runner runner  6001 Dec 16 19:27 Matlab__latencyfit4AM.m
-rw-r--r-- 1 runner runner   626 Dec 16 19:27 Matlab__testSUResponse.m
-rw-r--r-- 1 runner runner 34970 Dec 16 19:27 SUA_analysis.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '1,400p' MUA_LFP_analysis.m
```

```
%%FGAverage.m
%% Initialize
% Computes figures 3,5,6 for Schnabel et al. 2018
% AlignFGData
%#ok<*NOPTS>
%#ok<*ASGLU>

clear all
disp('Reduce number of samples to speed up testing');
n_samples = 50; % should be 1000, reduce to speed up testing

addpath('Matlab');

% conditions
FIG = 1;
GROUND = 2;
EDGE = 3;
GREY = 4;

cond = {'fig', 'ground', 'edge', 'grey', 'lfpfig', 'lfpground', 'lfpedge', 'lfpgrey'};
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '400,800p' MUA_LFP_analysis.m | grep -v "^\s*%" | grep -v "line(\|set(gca\|xlabel\|ylabel\|xlim\|ylim\|h.EdgeColor\|h.FaceColor\|drawnow\|colorbar\|colormap"
```

```
dptab = [];
n = 1;
l = 1;
for d = 8:length(alldata)
    for i = 1:size(alldata{d}, 3)
        tmp = interp2(X, Y, alldata{d}(:,:, i), XI, YI);
        alignedpen(:, :, i) = tmp(sinkmax(d)-alignrange(1):sinkmax(d)+alignrange(2), :);
    end
    for t = 1:2
        holeone = squeeze(nanmean(nanmean(alignedpen(layer{2} | layer{3}, timewindow{t}, words{d} == 7), 1),2));
        holetwo = squeeze(nanmean(nanmean(alignedpen(layer{2} | layer{3}, timewindow{t}, words{d} == 8), 1),2));
        dptab(n, :) = [d, l, t, dprime(holeone, holetwo)];
        n = n + 1;
    end
    grndone = squeeze(nanmean(nanmean(alignedpen(layer{1} | layer{2}, time > 0 & time < 0.3, words{d} == 1), 1),2));
    grndtwo = squeeze(nanmean(nanmean(alignedpen(layer{1} | layer{2}, time > 0 & time < 0.3, words{d} == 2), 1),2));
    if mean(grndone) > mean(grndtwo)
        sur(d-7, :, 1) = smooth(squeeze(nanmean(nanmean(alignedpen(layer{1} | layer{2}, :, words{d} == 7), 1), 3)), 11);
        sur(d-7, :, 2) = smooth(squeeze(nanmean(nanmean(alignedpen(layer{1} | layer{2}, :, words{d} == 8), 1), 3)), 11);
    else
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '800,1400p' MUA_LFP_analysis.m | grep -v "^\s*%" | grep -v "line(\|set(gca\|xlabel\|ylabel\|xlim\|ylim\|h.EdgeColor\|h.FaceColor\|drawnow\|colorbar\|colormap\|^\s*$"
```

```
tab(n, 5) = nanmean(tmp(:));
            tmp = aligneddata{c}(layer{d}, timewindow{2}, i);
            tab(n, 6) = nanmean(tmp(:));
            n = n + 1;
        end
    end
end
tab = array2table(tab, 'VariableNames',{'Mouse', 'Penetration', 'Condition','Depth', 'Transient', 'Sustained'});
tab.Transient(tab.Depth == 4 & isnan(tab.Transient) & tab.Condition == 1) = nanmean(tab.Transient(tab.Depth == 4 & tab.Condition == 1));
tab.Transient(tab.Depth == 4 & isnan(tab.Transient) & tab.Condition == 2) = nanmean(tab.Transient(tab.Depth == 4 & tab.Condition == 2));
tab.Transient(tab.Depth == 4 & isnan(tab.Transient) & tab.Condition == 4) = nanmean(tab.Transient(tab.Depth == 4 & tab.Condition == 2));
tab.Sustained(tab.Depth == 4 & isnan(tab.Sustained) & tab.Condition == 1) = nanmean(tab.Sustained(tab.Depth == 4 & tab.Condition == 1));
tab.Sustained(tab.Depth == 4 & isnan(tab.Sustained) & tab.Condition == 2) = nanmean(tab.Sustained(tab.Depth == 4 & tab.Condition == 2));
tab.Sustained(tab.Depth == 4 & isnan(tab.Sustained) & tab.Condition == 4) = nanmean(tab.Sustained(tab.Depth == 4 & tab.Condition == 2));
for d = 1:3
    tab.Transient(tab.Depth == d & isnan(tab.Transient) & tab.Condition == 3) = nanmean(tab.Transient(tab.Depth == d & tab.Condition == 3));
    tab.Sustained(tab.Depth == d & isnan(tab.Sustained) & tab.Condition == 3) = nanmean(tab.Sustained(tab.Depth == d & tab.Condition == 3));
end
transtab = [];
sustab = [];
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '1400,2000p' MUA_LFP_analysis.m | grep -v "^\s*%" | grep -v "line(\|set(gca\|xlabel\|ylabel\|xlim\|ylim\|h.EdgeColor\|h.FaceColor\|drawnow\|colorbar\|colormap\|^\s*$\|cmap\|surf(\|figure(\|hold on\|title("; for f in Matlab__*.m MUA_LFP__*.m; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/b0dgrhypu.txt

Preview (first 2KB):
lims = [-max(abs(THR_TMAP(:))) max(abs(THR_TMAP(:)))];
=== Matlab__clusterCSDstat.m
function [SIGMAP,THR_TMAP] = clusterCSDstat(cond1,cond2,figon,cluscrit,reps)

%CSD STATS - carries out cluster-based staistical test as described by
%Maris and Oostenveld (2007). Designed to work with CSD data which has both
%positive and negative clusters. The scrambling occurs within channels, whole
%trials are kept together to avoid disturbing the temporal correlations in
%the data. The crucial stat is the maximum summed absoulte t-value across
%clusters

%Matt Self 2016

%Inputs:
%cond1 and cond2: 3d matrices with dimensions [channel(i.e.layer), time, penetration]
%Any missing data should be converted to NaNs before running this script
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/b0dgrhypu.txt"
}
```

```
1	lims = [-max(abs(THR_TMAP(:))) max(abs(THR_TMAP(:)))];
2	=== Matlab__clusterCSDstat.m
3	function [SIGMAP,THR_TMAP] = clusterCSDstat(cond1,cond2,figon,cluscrit,reps)
4	
5	%CSD STATS - carries out cluster-based staistical test as described by
6	%Maris and Oostenveld (2007). Designed to work with CSD data which has both
7	%positive and negative clusters. The scrambling occurs within channels, whole
8	%trials are kept together to avoid disturbing the temporal correlations in
9	%the data. The crucial stat is the maximum summed absoulte t-value across
10	%clusters
11	
12	%Matt Self 2016
13	
14	%Inputs:
15	%cond1 and cond2: 3d matrices with dimensions [channel(i.e.layer), time, penetration]
16	%Any missing data should be converted to NaNs before running this script
17	%These are the two conditions you want to compare e.g. figure and ground
18	%cluscrit [optional]: if you have already calcuated a critical t-value you can simply
19	%apply this to the data without recalculating the bootstrap.
20	
[... 958 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/code; grep -v "^\s*%" SUA_analysis.m | grep -v "line(\|set(gca\|xlabel\|ylabel\|xlim\|ylim\|h.EdgeColor\|h.FaceColor\|drawnow\|colorbar\|colormap\|^\s*$\|cmap\|surf(\|figure(\|hold on\|title(\|scatter(\|plot(\|legend\|fill(\|axis" | head -400
```

```
Wed Dec 16 19:27:27 UTC 2026
clear all
subfolder = 'SUA';
load(fullfile(subfolder,'allusedchannels.mat'));
load(fullfile(subfolder,'channeldepth.mat'));
d = dir(fullfile(subfolder,'UnitData*.mat'));
n = 0;
for l = 1:length(d)
    load(fullfile(subfolder,d(l).name))
    bins = linspace(-100, 500, 121);
    time = linspace((bins(1)+bins(2))/2, (bins(end-1)+bins(end))/2, 120);
    for chan = 1:size(units, 1)
        chandepth = channeldepth{l}(chan);
        s = size(units(chan, :), 2);
        for i = 1:s
            if ~isempty(units{chan, i})
                n = n + 1;
                snr(n) = testSUResponse(units{chan, i}.PSTH(word < 7, :)', units{chan, i}.time);
                depth(n) = chandepth;
                if chandepth < -200
[... 382 more lines not kept]
```

**Agent**

The dataset carries the authors' MATLAB analysis code (MUA_LFP_analysis.m, SUA_analysis.m, latency fit, cluster CSD test, d'), which settles many open method details. Now inspecting the data files.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > insp.py <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np, sys, time
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/476f9d47-d7b4-4ee0-a0a1-3ec075a10069/"
def load(n):
    t=time.time()
    with fsspec.open(base+n,'rb') as f: b=f.read()
    print(n, len(b), 'bytes', round(time.time()-t,1),'s', b[:120])
    return sio.loadmat(io.BytesIO(b), squeeze_me=False)
def desc(v, ind='  '):
    if isinstance(v,np.ndarray):
        s=f"{v.dtype} {v.shape}"
        if v.dtype==object:
            print(ind+s, 'object'); 
            if v.size: 
                print(ind+' first elem:'); desc(v.flat[0], ind+'   ')
        elif v.dtype.names:
            print(ind+s,'struct fields',v.dtype.names)
            for k in v.dtype.names: print(ind+' .'+k); desc(v[k].flat[0] if v.size else v[k], ind+'   ')
        else:
            print(ind+s, 'min/max', np.nanmin(v) if v.size and v.dtype.kind in 'fiu' else '', np.nanmax(v) if v.size and v.dtype.kind in 'fiu' else '', v.ravel()[:6])
    else: print(ind, type(v), v)
for n in sys.argv[1:]:
    m=load(n)
    for k,v in m.items():
        if k.startswith('__'): continue
        print(' VAR',k); desc(v)
EOF
python insp.py MUA_LFP/Shiftby.mat MUA_LFP/channeldepth.mat SUA/allusedchannels.mat MUA_LFP/BootstrappedCSD.mat
```

```
MUA_LFP/Shiftby.mat 1320 bytes 1.5 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Jun 13 14:51:19 2016                                        \x00\x00\x00\x00'
 VAR sinkmax
  uint16 (1, 29) min/max 226 361 [275 293 334 226 317 289]
 VAR bestfit
  int16 (1, 29) min/max -86 49 [  0 -18 -59  49 -42 -14]
 VAR ref
  uint16 (1, 301) min/max 75 375 [75 76 77 78 79 80]
 VAR yadjusted
  float64 (1, 301) min/max 3.3125 12.6875 [3.3125  3.34375 3.375   3.40625 3.4375  3.46875]
MUA_LFP/channeldepth.mat 1332 bytes 0.7 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Sep 27 10:53:24 2016                                        \x00\x00\x00\x00'
 VAR channeldepth
  object (1, 29) object
   first elem:
     int16 (1, 16) min/max -750 750 [-750 -650 -550 -450 -350 -250]
SUA/allusedchannels.mat 1025 bytes 0.7 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Sep 26 15:55:36 2016                                        \x00\x00\x00\x00'
 VAR allusedchannels
  object (1, 29) object
   first elem:
     uint8 (1, 9) min/max 4 12 [4 5 6 7 8 9]
 VAR allusedchanneldepth
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python insp.py MUA_LFP/FGDouwe20130417.mat SUA/UnitDataDouwe20130417.mat 2>&1 | head -120
```

```
/tmp/claude-1001/insp.py:19: RuntimeWarning: All-NaN slice encountered
  print(ind+s, 'min/max', np.nanmin(v) if v.size and v.dtype.kind in 'fiu' else '', np.nanmax(v) if v.size and v.dtype.kind in 'fiu' else '', v.ravel()[:6])
MUA_LFP/FGDouwe20130417.mat 14923507 bytes 2.8 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Aug 02 08:23:07 2016                                        \x00\x00\x00\x00'
 VAR word
  uint8 (214, 1) min/max 1 6 [4 3 6 1 5 5]
 VAR data
  object (16, 1) object
   first elem:
     float64 (458, 214) min/max -6.219261739918884e-05 0.0001242473572417729 [-4.58582635e-05 -1.86925044e-05  4.04286748e-05 -1.56604982e-06
 -1.64786343e-05 -2.51619585e-05]
 VAR lfpdata
  object (16, 1) object
   first elem:
     float64 (458, 214) min/max -0.0032161667477339506 0.0031305854208767414 [-0.0011338   0.00087033  0.00073442 -0.00163063  0.00158204  0.00095546]
 VAR time
  float64 (1, 458) min/max -0.1 0.5 [-0.1        -0.09868709 -0.09737418 -0.09606127 -0.09474836 -0.09343545]
 VAR goodstims
  float64 (214, 1) min/max 36.1689088344574 1622.2006068229675 [36.16890883 39.19663095 41.79279876 44.80503798 47.81719542 53.45886207]
 VAR sr
  float64 (1, 16) min/max 0.2938795633321582 16.15977777604528 [0.42177773 0.42848745 0.29387956 0.83112813 5.22947958 8.92172165]
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > insp2.py <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/476f9d47-d7b4-4ee0-a0a1-3ec075a10069/"
def load(n):
    with fsspec.open(base+n,'rb') as f: b=f.read()
    return sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
m=load('SUA/UnitDataLuigi20140204.mat')
u=m['units']; print(u.shape, m['word'].shape, np.unique(m['word'],return_counts=True))
ne=[(i,j) for i in range(u.shape[0]) for j in range(u.shape[1]) if not (isinstance(u[i,j],np.ndarray) and u[i,j].size==0)]
print(len(ne), ne[:10])
x=u[ne[0]]
print(type(x), x._fieldnames)
for k in x._fieldnames:
    v=getattr(x,k); print(k, getattr(v,'shape',None), getattr(v,'dtype',None), np.ravel(v)[:5] if hasattr(v,'shape') else v)
EOF
python insp2.py
```

```
(13, 3) (721,) (array([ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12], dtype=uint8), array([63, 56, 68, 57, 52, 61, 56, 58, 59, 65, 69, 57]))
14 [(4, 0), (5, 0), (5, 1), (5, 2), (6, 0), (7, 0), (7, 1), (8, 0), (8, 1), (9, 0)]
<class 'scipy.io.matlab._mio5_params.mat_struct'> ['trials', 'raster', 'PSTH', 'time', 'spiketimes', 'waveform', 'waveformsd']
trials (120, 721) uint16 [  0   0   0   0 200]
raster (721, 1144) uint8 [0 0 0 0 0]
PSTH (721, 1144) float64 [0. 0. 0. 0. 0.]
time (1144,) float64 [-0.1        -0.09947507 -0.09895013 -0.0984252  -0.09790026]
spiketimes (60250,) float64 [31988.61312866 32010.28084755 32011.79647446 32013.96727562
 32021.0943222 ]
waveform (30,) float64 [-1.23878541e-05 -3.83353319e-05 -2.76253223e-05 -1.61138558e-05
 -1.85634913e-06]
waveformsd (30,) float64 [5.85417814e-05 5.96934333e-05 5.81408382e-05 5.94889031e-05
 5.94070678e-05]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python - <<'EOF'
import fsspec, io, pypdf
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/476f9d47-d7b4-4ee0-a0a1-3ec075a10069/"
with fsspec.open(base+'ext-d000016_NeurAct-FigureGroundStim-V1_data-descriptor.pdf','rb') as f: b=f.read()
r=pypdf.PdfReader(io.BytesIO(b))
print('\n'.join(p.extract_text() for p in r.pages))
EOF
cat code/ExamplePenetration.m | grep -v "^\s*%" | grep -v "set(gca\|xlabel\|ylabel\|xlim\|ylim\|colorbar\|colormap\|^\s*$"
```

```
EBRAINS Data Descriptor  
The HBP Data Descriptor follows closely the data descriptor template of the journal Scientific Data (ISSN 2052-4463, 
https://www.nature.com/sdata/). Note that sections marked with an asterisk are obligatory.  
TITLE*  
Neuronal activity elicited by figure-ground stimuli in primary visual cortex of the awake mouse  
AUTHORS*  
Ulf H. Schnabel, Jeannette A.M. Lorteije, Matthew W. Self, Pieter R. Roelfsema  
AFFILIATIONS*  
1. Department of Vision & Cognition, Netherlands Institute for Neuroscience, Meibergdreef 47, 1105 BA, 
Amsterdam, The Netherlands  
corresponding author(s): Pieter R. Roelfsema ([removed: an e-mail address])  
ABSTRACT*  
Figure-ground segregation is the process by which the visual system identifies image elements of figures 
and segregates them from the background.  This dataset of electrophysiological recordings in V1 of awake 
mice revealed that the responses elicited by figures were stronger than those elicited by the background 
and even stronger at the edge between figure and background. A figural response could even be evoked 
in the absence of a stimulus in the V1 receptive field. Current-source-density analysis suggested that the 
extra activity was caused by synaptic inputs into layer 2/3. The results of the dataset were published1.  
BACKGROUND & SUMMARY  
Figure-ground segregation is the process by which the visual system identifies image elements of figures 
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > insp3.py <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np
base="https://data-proxy.ebrains.eu/api/v1/public/datasets/476f9d47-d7b4-4ee0-a0a1-3ec075a10069/"
def load(n):
    with fsspec.open(base+n,'rb') as f: b=f.read()
    return sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
m=load('MUA_LFP/FGLuigi20140205.mat')
w=m['word']; t=m['time']
D=np.stack(list(m['data']))  # ch x time x trial
L=np.stack(list(m['lfpdata']))
print(D.shape, np.unique(w,return_counts=True), len(m['goodstims']), m['goodstims'][:10])
print('dt', np.diff(t)[:3], 1/np.diff(t).mean())
fig=D[:,:,(w==3)|(w==4)].mean(2)
print('fig stored vs mean data, maxabsdiff', np.nanmax(abs(fig-m['fig'])), np.nanmax(abs(m['fig'])))
for name,codes in [('ground',(5,6)),('edge',(9,10)),('grey',(7,8))]:
    x=D[:,:,np.isin(w,codes)].mean(2); print(name, np.nanmax(abs(x-m[name])))
base_=D[:,t<=0,:].mean(1)
print('stored fig prestim mean', np.nanmean(m['fig'][:,t<0],1)[:5], 'data prestim', base_.mean(1)[:5])
# testSUResponse on all trials word<7?
def sr_fn(data,time):
    pre=np.nanmean(data[time<=0,:],0); s2=np.nanstd(pre,ddof=1)
    dm=np.nanmean(data,1); b=np.nanmean(dm[time<=0]); dm=dm-b; mx=dm.max(); return mx/s2
for sel_name, sel in [('all',np.ones_like(w,bool)),('w<7',w<7),('ground',np.isin(w,(5,6))),('1-10',w<=10),('w<9',w<9)]:
    print(sel_name, np.round([sr_fn(D[c][:,sel],t) for c in range(16)],2))
print('stored sr', np.round(m['sr'],2)); print('goodchans', m['goodchans'])
print('lfp stored', np.nanmax(abs(L[:,:,(w==3)|(w==4)].mean(2)-m['lfpfig'])))
EOF
python insp3.py
```

```
(16, 458, 619) (array([ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12], dtype=uint8), array([57, 49, 51, 46, 53, 49, 55, 55, 50, 53, 50, 51])) 619 [27.98473215 29.61567736 30.9803009  32.72769547 34.4418714  35.80649471
 38.80206347 40.2665472  41.54798079 43.07906556]
dt [0.00131291 0.00131291 0.00131291] 761.6666666666665
fig stored vs mean data, maxabsdiff 1.1857819802004519e-05 3.199830391070295e-05
ground 1.2077856060743912e-05
edge 1.0762295268392937e-05
grey 8.355725085431008e-06
stored fig prestim mean [-9.94026495e-08  4.56213892e-07  2.28819187e-06  1.08140258e-06
  1.36239936e-07] data prestim [            nan             nan             nan             nan
 -2.22226415e-21]
all [ 0.7   0.46  0.54  0.57  1.75  3.46  5.1  11.34  5.67  7.45  7.2   4.12
  1.74  0.71  0.85  0.59]
w<7 [ 1.11  0.81  0.66  0.63  2.58  4.84  5.65 13.51  6.73  9.03  7.86  4.77
  2.45  1.01  1.05  0.79]
ground [ 1.68  1.46  1.34  1.39  2.59  5.29  9.43 13.87  7.38 10.01  8.48  4.51
  2.31  1.32  1.6   1.62]
1-10 [ 0.72  0.52  0.57  0.61  1.9   3.63  5.02 11.38  5.49  7.11  6.75  3.96
  1.77  0.7   0.83  0.62]
w<9 [ 0.85  0.61  0.58  0.6   1.91  3.54  4.59 10.24  5.2   6.83  6.18  3.68
  1.81  0.76  1.04  0.75]
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat >> insp3.py <<'EOF'
print('nan frac per ch', np.round(np.isnan(D).mean((1,2)),3))
print('nan trials per ch', [int(np.isnan(D[c]).any(0).sum()) for c in range(16)])
bs=D-np.nanmean(D[:,t<0,:],1,keepdims=True)
for name,codes in [('fig',(3,4)),('ground',(5,6)),('edge',(9,10)),('grey',(7,8))]:
    x=np.nanmean(bs[:,:,np.isin(w,codes)],2); s=m[name]
    print(name,'bs diff', np.nanmax(abs(x-s)), 'corr', np.corrcoef(np.nan_to_num(x[4:13]).ravel(), np.nan_to_num(s[4:13]).ravel())[0,1], 'ratio', np.nanmedian(s[7,100:300]/x[7,100:300]))
x=np.nanmean(bs[:,:,np.isin(w,(3,4))],2); s=m['fig']
print(np.round(x[7,::40]*1e6,2)); print(np.round(s[7,::40]*1e6,2))
EOF
python insp3.py 2>&1 | tail -12
```

```
4.94  1.86  0.81  0.56]
goodchans [ 4  5  6  7  8  9 10 11 12 13 14]
lfp stored 0.00014586838492850406
nan frac per ch [0.    0.    0.002 0.    0.    0.    0.    0.    0.    0.    0.001 0.
 0.    0.    0.    0.   ]
nan trials per ch [3, 45, 320, 9, 2, 2, 21, 52, 6, 10, 105, 70, 0, 0, 0, 1]
fig bs diff 1.1555422716956159e-05 corr 0.9500871046795789 ratio 1.0926291125301766
ground bs diff 1.315638971133496e-05 corr 0.9555357673716638 ratio 0.9683961920196599
edge bs diff 1.1362088251745027e-05 corr 0.9720195846311751 ratio 0.9372949082485411
grey bs diff 9.089577951255739e-06 corr 0.9050339319270703 ratio 0.9472257865874654
[-1.04 -0.94  1.43 13.74  6.27  1.63  5.76  5.07  1.38  2.56  3.51  0.81]
[-0.74 -0.18 -0.24 17.46  7.37  3.54  6.43  3.72  3.42  3.33  2.96  2.03]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > insp4.py <<'EOF'
exec(open('insp3.py').read().split("print(D.shape")[0])
from scipy.ndimage import uniform_filter1d
sel=np.isin(w,(3,4)); s=m['fig'][7]
x=D[7][:,sel]
cands={'mean':np.nanmean(x,1),'median':np.nanmedian(x,1),'mean_bs':np.nanmean(x-np.nanmean(x[t<0],0),1)}
for k,v in list(cands.items()):
    print(k, np.corrcoef(v,s)[0,1], np.polyfit(v,s,1))
# subset: first half / second half
n=sel.sum(); idx=np.where(sel)[0]
for k,sub in [('first half',idx[:n//2]),('second half',idx[n//2:]),('word3',np.where(w==3)[0]),('word4',np.where(w==4)[0])]:
    v=np.nanmean(D[7][:,sub],1); print(k, np.corrcoef(v,s)[0,1])
# per-trial correlation to residual?
print('lfp corr', np.corrcoef(np.nanmean(L[7][:,sel],1), m['lfpfig'][7])[0,1])
print('gs diff', np.unique(np.round(np.diff(m['goodstims']),1))[:20])
EOF
python insp4.py
```

```
mean 0.9671738259725403 [8.60921561e-01 5.40075072e-07]
median 0.9407540339475713 [8.80613557e-01 2.46507011e-06]
mean_bs 0.9671696157138517 [8.61048482e-01 7.99694497e-07]
first half 0.955565514137282
second half 0.9302270499946713
word3 0.9381829284963944
word4 0.9215520757845849
lfp corr 0.9933954666072942
gs diff [1.3 1.4 1.5 1.6 1.7 1.8 2.6 2.7 2.8 2.9 3.  3.1 3.2 3.3 3.4 3.5 4.1 4.2
 4.3 4.4]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/schnabel-2018; date -u
```

```
Wed Dec 16 19:29:29 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/schnabel-2018/fg.py",
 "content": "\"\"\"Loading and measures for Schnabel et al. (2018) on EBRAINS dataset 10.25493/NHHM-1S5 (v1).\n\nThe dataset is read anonymously through the EBRAINS data proxy and streamed into memory with\nfsspec; nothing is written to disk.\n\nWhere a parameter comes from is said beside it:\n- \"Methods\" or \"Results\" cite a passage of the paper (paper/10.1038-s41598-018-36087-8.txt);\n- \"claims\" cites the claims file (claims/schnabel-2018.yaml, O1 to O5 are its shared method notes);\n- \"code\" cites the authors' MATLAB code deposited in the dataset (MUA_LFP_analysis.m,\n  SUA_analysis.m, ExamplePenetration.m and Matlab/*.m), used only for a detail the paper and the\n  claims file leave open, and named as such;\n- \"assumption\" or \"standard choice\" mark a choice made here.\n\"\"\"\nfrom __future__ import annotations\n\nimport io\nimport re\n\nimport fsspec\nimport numpy as np\nimport requests\nimport scipy.io as sio\nfrom scipy import optimize, stats\nfrom scipy.ndimage import label as nd_label\n\nKG_ID = \"476f9d47-d7b4-4ee0-a0a1-3ec075a10069\"  # NHHM-1S5 v1, the only published version\nBASE = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}\"\n\n# Stimulus codes (`word`), from the authors' code (MUA_LFP_analysis.m and SUA_analysis.m):\n# 3|4 figure, 5|6 ground (figure in the opposite hemifield), 9|10 edge, 7|8 grey hole. The two\n# codes of each pair are the two figure/background orientations (Methods, Visual stimuli). Codes\n# 1, 2, 11 and 12 are not described in the paper or the data descriptor.\nCOND_CODES = {\"fig\": (3, 4), \"ground\": (5, 6), \"edge\": (9, 10), \"hole\": (7, 8)}\nCONDS = list(COND_CODES)\n\n# Windows in ms (Methods, Normalization and statistics), open at both ends as in the code\n# (xinterp > 0 & xinterp < 80).\nEARLY = (0.0, 80.0)\nLATE = (80.0, 300.0)\n\n# Layer boundaries in um relative to the L4/L5 border (Methods, CSD analysis): the shallowest\n# 200 um are L2/3, then 100 um of L4, then 400 um split evenly into L5 and L6.\nLAYERS = {\"L2/3\": (100.0, 300.0), \"L4\": (0.0, 100.0), \"L5\": (-200.0, 0.0), \"L6\": (-400.0, -200.0)}\n\n\ndef list_files():\n    r = requests.get(BASE + \"?limit=500\", timeout=60)\n    r.raise_for_status()\n    return r.json()[\"objects\"]\n\n\ndef read_bytes(name):\n    with fsspec.open(f\"{BASE}/{name}\", \"rb\") as f:\n        return f.read()\n\n\ndef loadmat(name):\n    return sio.loadmat(io.BytesIO(read_bytes(name)), squeeze_me=True, struct_as_record=False)\n\n\ndef session_names(files=None):\n    \"\"\"The 29 penetrations in the order the authors' code reads them (MATLAB `dir`, sorted by\n    name), which is the order of Shiftby.mat and channeldepth.mat.\"\"\"\n    files = files or list_files()\n    names = sorted(o[\"name\"] for o in files if re.match(r\"MUA_LFP/FG\\w+\\d{8}\\.mat$\", o[\"name\"]))\n    return [n.split(\"/\")[-1][2:-4] for n in names]\n\n\ndef mouse_of(session):\n    return re.match(r\"[A-Za-z]+\", session).group(0)\n\n\ndef depth_info():\n    \"\"\"Shiftby.mat (sinkmax, the row of the CSD sink on the 481-row interpolated depth grid,\n    used by the code to align penetrations) and channeldepth.mat.\"\"\"\n    s = loadmat(\"MUA_LFP/Shiftby.mat\")\n    cd = loadmat(\"MUA_LFP/channeldepth.mat\")[\"channeldepth\"]\n    return {\"sinkmax\": np.asarray(s[\"sinkmax\"], float), \"bestfit\": np.asarray(s[\"bestfit\"], float),\n            \"channeldepth\": [np.asarray(c, float) for c in cd]}\n\n\ndef channel_depths(sinkmax, i):\n    \"\"\"Depth (um, positive up, 0 at the L4/L5 border) of the 16 contacts of penetration i.\n\n    From the code's alignment (MUA_LFP_analysis.m): the 16 channels are interpolated onto 481\n    rows (32 rows per 100 um), each penetration is shifted so that its row sinkmax(i) lies at the\n    same depth, and depth is (row position in channels - 8.5) * 100 on penetration 1's grid. So\n    channel c (1-based) of penetration i lies at (c - 8.5) * 100 - (sinkmax(i) - sinkmax(1)) * 3.125.\n    Channel 16 is the most superficial contact.\n    \"\"\"\n    c = np.arange(1, 17, dtype=float)\n    return (c - 8.5) * 100.0 - (sinkmax[i] - sinkmax[0]) * 100.0 / 32.0\n\n\ndef load_session(session):\n    \"\"\"Load one FG file and reduce it to what the analyses need.\n\n    Returns trial-averaged time courses per condition (MUA and LFP, from the trials in the file),\n    the stored averages, per-trial window means and the per-trial pre-stimulus means.\n    \"\"\"\n    m = loadmat(f\"MUA_LFP/FG{session}.mat\")\n    w = np.asarray(m[\"word\"]).astype(int)\n    t = np.asarray(m[\"time\"], float) * 1000.0  # ms\n    mua = np.stack([np.asarray(x, np.float32) for x in m[\"data\"]])  # ch x time x trial\n    lfp = np.stack([np.asarray(x, np.float32) for x in m[\"lfpdata\"]])\n    out = {\"session\": session, \"word\": w, \"time\": t, \"sr\": np.asarray(m[\"sr\"], float),\n           \"goodchans\": np.atleast_1d(np.asarray(m[\"goodchans\"], int)), \"n_trials\": len(w),\n           \"nan_trials_per_channel\": np.isnan(mua).any(1).sum(1)}\n    out[\"stored\"] = {c: np.asarray(m[c], float) for c in [\"fig\", \"ground\", \"edge\", \"grey\"]}\n    out[\"stored_lfp\"] = {c: np.asarray(m[\"lfp\" + c], float) for c in [\"fig\", \"ground\", \"edge\", \"grey\"]}\n    pre = t <= 0  # the file starts at -100 ms; the Methods' 200 ms baseline is not available\n    out[\"pre_trial\"] = np.nanmean(mua[:, pre, :], 1)  # ch x trial\n    win = {\"early\": (t > EARLY[0]) & (t < EARLY[1]), \"late\": (t > LATE[0]) & (t < LATE[1])}\n    out[\"win_trial\"] = {k: np.nanmean(mua[:, v, :], 1) for k, v in win.items()}  # ch x trial\n    out[\"avg\"], out[\"lfp_avg\"], out[\"n\"] = {}, {}, {}\n    out[\"avg_all\"] = np.nanmean(mua, 2)\n    for c, codes in COND_CODES.items():\n        sel = np.isin(w, codes)\n        out[\"n\"][c] = int(sel.sum())\n        if sel.any():\n            out[\"avg\"][c] = np.nanmean(mua[:, :, sel], 2).astype(float)\n            out[\"lfp_avg\"][c] = np.nanmean(lfp[:, :, sel], 2).astype(float)\n    return out\n\n\n# ---------------------------------------------------------------- MUA measures\n\ndef snr(sess, reading=\"peak\", cond=\"ground\"):\n    \"\"\"Channel SNR (Methods, Normalization and statistics: \"visual response divided by the\n    standard deviation of pre-stimulus activity ... across trials\"); readings O2 of the claims.\n\n    reading \"peak\": peak of the trial-averaged response minus baseline, over 0 to 500 ms;\n    reading \"early\": mean baseline-subtracted response in 0 to 80 ms. The SD is across trials of\n    the per-trial pre-stimulus mean (100 ms, all the file holds). cond \"ground\" reads the\n    background condition; \"pooled\" pools the four conditions.\n    \"\"\"\n    t, w = sess[\"time\"], sess[\"word\"]\n    if cond == \"ground\":\n        sel = np.isin(w, COND_CODES[\"ground\"])\n        avg = sess[\"avg\"][\"ground\"]\n    else:\n        sel = np.isin(w, sum(COND_CODES.values(), ()))\n        avg = np.nanmean(np.stack([sess[\"avg\"][c] * sess[\"n\"][c] for c in sess[\"avg\"]]), 0) \\\n            * len(sess[\"avg\"]) / sum(sess[\"n\"][c] for c in sess[\"avg\"])\n    sd = np.nanstd(sess[\"pre_trial\"][:, sel], 1, ddof=1)\n    base = np.nanmean(avg[:, t <= 0], 1)\n    if reading == \"peak\":\n        resp = np.nanmax(avg[:, (t > 0) & (t <= 500)], 1) - base\n    else:\n        resp = np.nanmean(avg[:, (t > EARLY[0]) & (t < EARLY[1])], 1) - base\n    return resp / sd\n\n\ndef normalized(sess, norm=\"500\", source=\"trials\"):\n    \"\"\"Baseline-subtracted, normalized trial-averaged MUA per condition (ch x time).\n\n    Baseline: the mean before onset (the 100 ms the file holds; Methods give 200 ms).\n    norm \"500\" or \"300\": divided by the maximum of the background (ground) response in 0 to 500\n    or 0 to 300 ms (claims O1, readings a and b); norm \"code\": by the maximum over all time of\n    the background response, as MUA_LFP_analysis.m does (variant).\n    source \"trials\": averages of the trials in the file; \"stored\": the file's stored averages\n    (fig, ground, edge, grey), which the authors' code uses.\n    \"\"\"\n    t = sess[\"time\"]\n    if source == \"trials\":\n        avg = dict(sess[\"avg\"])\n    else:\n        names = {\"fig\": \"fig\", \"ground\": \"ground\", \"edge\": \"edge\", \"hole\": \"grey\"}\n        avg = {c: sess[\"stored\"][names[c]] for c in CONDS if np.isfinite(sess[\"stored\"][names[c]]).any()}\n    out = {}\n    for c, a in avg.items():\n        out[c] = a - np.nanmean(a[:, t <= 0], 1, keepdims=True)\n    g = out[\"ground\"]\n    if norm == \"500\":\n        mx = np.nanmax(g[:, (t > 0) & (t <= 500)], 1)\n    elif norm == \"300\":\n        mx = np.nanmax(g[:, (t > 0) & (t <= 300)], 1)\n    else:\n        mx = np.nanmax(g, 1)\n    for c in out:\n        out[c] = out[c] / mx[:, None]\n    return out\n\n\ndef window_mean(x, t, win):\n    sel = (t > win[0]) & (t < win[1])\n    return np.nanmean(x[..., sel], -1)\n\n\ndef layer_of(depth, boundary=\"deeper\"):\n    \"\"\"Layer of a contact at `depth` (um). Contacts outside -400 to 300 um get None (claims O4).\n    boundary \"deeper\": a contact exactly on a boundary goes to the deeper layer (O4 a);\n    \"shallower\": to the shallower layer (O4 b).\"\"\"\n    if boundary == \"deeper\":\n        for name, (lo, hi) in LAYERS.items():\n            if lo < depth <= hi or (name == \"L6\" and depth == lo):\n                return name\n    else:\n        for name, (lo, hi) in LAYERS.items():\n            if lo <= depth < hi or (name == \"L2/3\" and depth == hi):\n                return name\n    return None\n\n\ndef dprime_eq(a, b):\n    \"\"\"d' with the pooled SD read as sqrt((s1^2 + s2^2) / 2) (claims fig3e-dprime, reading a;\n    the code's Matlab/dprime.m uses the same).\"\"\"\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    a, b = a[np.isfinite(a)], b[np.isfinite(b)]\n    return (a.mean() - b.mean()) / np.sqrt(0.5 * (a.var(ddof=1) + b.var(ddof=1)))\n\n\ndef dprime_weighted(a, b):\n    \"\"\"d' with the trial-count-weighted pooled SD (claims fig3e-dprime, reading b).\"\"\"\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    a, b = a[np.isfinite(a)], b[np.isfinite(b)]\n    na, nb = len(a), len(b)\n    sp = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))\n    return (a.mean() - b.mean()) / sp\n\n\n# ---------------------------------------------------------------- statistics\n\ndef rm_anova(Y):\n    \"\"\"One-way repeated measures ANOVA on Y (subjects x levels), with the Greenhouse-Geisser\n    epsilon (Methods, Statistical testing). Returns F, df1, df2, p, eps, p_gg, df1*eps, df2*eps.\"\"\"\n    Y = np.asarray(Y, float)\n    n, k = Y.shape\n    gm = Y.mean()\n    ss_cond = n * ((Y.mean(0) - gm) ** 2).sum()\n    ss_subj = k * ((Y.mean(1) - gm) ** 2).sum()\n    ss_tot = ((Y - gm) ** 2).sum()\n    ss_err = ss_tot - ss_cond - ss_subj\n    df1, df2 = k - 1, (k - 1) * (n - 1)\n    F = (ss_cond / df1) / (ss_err / df2)\n    p = stats.f.sf(F, df1, df2)\n    S = np.cov(Y, rowvar=False)\n    C = np.eye(k) - 1.0 / k\n    Sc = C @ S @ C\n    eps = np.trace(Sc) ** 2 / ((k - 1) * np.sum(Sc * Sc))\n    eps = min(eps, 1.0)\n    p_gg = stats.f.sf(F, df1 * eps, df2 * eps)\n    return dict(F=F, df1=df1, df2=df2, p=p, eps=eps, p_gg=p_gg, df1_gg=df1 * eps, df2_gg=df2 * eps)\n\n\ndef oneway_anova(groups):\n    F, p = stats.f_oneway(*groups)\n    k = len(groups)\n    n = sum(len(g) for g in groups)\n    return dict(F=F, df1=k - 1, df2=n - k, p=p)\n\n\n# ---------------------------------------------------------------- latency (code: latencyfit4AM.m)\n\ndef _model(t, a, b, c, d, e, f, g, h, k):\n    return (a * stats.norm.pdf(t, b, c) + d * stats.norm.pdf(t, e, f) + g * stats.norm.cdf(t, h, k))\n\n\n# Limits and starting values from Matlab/latencyfit4AM.m (ref. 12's fitting function, which the\n# Methods cite for the latency fit): peak 1 for a visual response, 2 for a modulation. In the\n# code's modulation limits two starting STDs (0.03) lie above their upper bounds (0.025); they\n# are clipped to the bounds here, as a fit cannot start outside them (standard choice).\n_LIM = {\n    1: ([0.001, 0.02, 0.001, 0, 0.04, 0.001, 0, 0.05, 0.001],\n        [0.015, 0.05, 0.01, 0.01, 0.1, 0.02, 0.1, 0.1, 0.05],\n        [0.5, 0.1, 0.1, 0.5, 0.2, 0.2, 0.5, 0.2, 1.0]),\n    2: ([0, 0.05, 0.005, 0, 0.1, 0.005, 0, 0.05, 0.005],\n        [0.004, 0.07, 0.03, 0.004, 0.12, 0.03, 0.06, 0.12, 0.05],\n        [0.2, 0.125, 0.025, 0.3, 0.2, 0.025, 0.5, 0.4, 0.2]),\n}\n\n\ndef latency_fit(y, t_s, peak):\n    \"\"\"Fit two Gaussians plus a cumulative Gaussian (latencyfit4AM.m) and return the latency (ms)\n    at which the fit first comes within 1% of 33% of its maximum, searching forward from the\n    start of the window up to the maximum (the code's approach 1). Also returns the fit.\"\"\"\n    lo, p0, hi = (np.array(v, float) for v in _LIM[peak])\n    p0 = np.clip(p0, lo + 1e-9, hi - 1e-9)\n    y = np.asarray(y, float)\n    try:\n        popt, _ = optimize.curve_fit(_model, t_s, y, p0=p0, bounds=(lo, hi), maxfev=4000)\n    except RuntimeError:\n        return np.nan, None\n    yf = _model(t_s, *popt)\n    imax = int(np.argmax(yf))\n    mf = yf[imax]\n    perc = 0.0\n    idx = []\n    while len(idx) == 0 and perc < 1.0:\n        perc += 0.01\n        idx = np.where(np.abs(yf[: imax + 1] - 0.33 * mf) < perc * mf)[0]\n    if len(idx) == 0:\n        return np.nan, yf\n    return t_s[idx[0]] * 1000.0, yf\n\n\n# ---------------------------------------------------------------- CSD\n\nSIGMA = 0.4  # S/m written as 400 S/mm in the Methods; only the scale of the CSD depends on it\n\n\ndef csd(lfp, depth_um, h_um=200.0):\n    \"\"\"CSD = -sigma * (phi(x+h) - 2 phi(x) + phi(x-h)) / h^2 on the contacts (claims O5).\n\n    lfp is (ch x time) on contacts 100 um apart; h_um 200 uses every other contact (reading of\n    the claims), 100 neighbouring contacts (variant). Returns the CSD at the inner contacts\n    (positive values are sources, negative values sinks, with the leading minus sign) and their\n    depths.\"\"\"\n    s = int(round(h_um / 100.0))\n    n = lfp.shape[0]\n    rows = np.arange(s, n - s)\n    out = -SIGMA * (lfp[rows + s] - 2 * lfp[rows] + lfp[rows - s]) / (h_um * 1e-3) ** 2\n    return out, depth_um[rows]\n\n\ndef cluster_test(a, b=None, n_perm=1000, rng=None, alpha=0.05, min_size=0):\n    \"\"\"Cluster-based permutation test over a depth x time map (Maris and Oostenveld 2007), as in\n    the code's clusterCSDstat.m (ref. 12's method, which the Methods cite).\n\n    a, b: (depth x time x penetration). With b, paired t-tests of a against b; without b, a\n    one-sample t-test of a against zero. Points with p < 0.05 are clustered separately for\n    positive and negative t (4-connectivity); the cluster statistic is the sum of |t|. The null\n    is the maximum cluster statistic under random sign flips of the per-penetration differences\n    (the standard permutation for a paired design; the code instead reshuffles the labels of the\n    pooled penetrations, see the notebook). Returns the t map, the map of significant clusters\n    (+1 positive, -1 negative) and the critical value.\n    \"\"\"\n    rng = rng or np.random.default_rng(0)\n    d = a if b is None else a - b\n    ok = np.isfinite(d).all(axis=(0, 1))\n    d = d[:, :, ok]\n    n = d.shape[2]\n    tcrit = stats.t.ppf(1 - alpha / 2, n - 1)\n\n    def tmap(x):\n        m = x.mean(2)\n        s = x.std(2, ddof=1)\n        return m / (s / np.sqrt(n))\n\n    def clusters(tm):\n        res = []\n        for sign in (1, -1):\n            mask = sign * tm > tcrit\n            lab, k = nd_label(mask)\n            for j in range(1, k + 1):\n                sel = lab == j\n                res.append((sign, sel, np.abs(tm[sel]).sum(), sel.sum()))\n        return res\n\n    tm = tmap(d)\n    null = np.zeros(n_perm)\n    for i in range(n_perm):\n        flip = rng.choice([-1.0, 1.0], size=n)\n        cl = clusters(tmap(d * flip))\n        null[i] = max([c[2] for c in cl], default=0.0)\n    crit = np.quantile(null, 0.95)\n    sig = np.zeros(tm.shape)\n    for sign, sel, ssum, size in clusters(tm):\n        if ssum > crit and size >= min_size:\n            sig[sel] = sign\n    return tm, sig, crit, n\n\n\n# ---------------------------------------------------------------- single units (SUA_analysis.m)\n\ndef load_units(session):\n    \"\"\"Single units of one session with the code's quality measures (SUA_analysis.m), which\n    implement the Methods' rules (Single-unit activity: no more than 3% of inter-spike intervals\n    below 3 ms, evoked response above 2 Hz, SNR above 1.5).\n\n    Returns a list of dicts with per-trial rates (spikes/s) in the baseline (time < 0), early and\n    late windows, the trial codes and the quality measures.\n    \"\"\"\n    m = loadmat(f\"SUA/UnitData{session}.mat\")\n    w = np.asarray(m[\"word\"]).astype(int)\n    U = m[\"units\"]\n    if U.ndim == 1:\n        U = U[:, None]\n    out = []\n    for ch in range(U.shape[0]):\n        for j in range(U.shape[1]):\n            u = U[ch, j]\n            if isinstance(u, np.ndarray):\n                continue\n            P = np.asarray(u.PSTH, float)  # trial x time\n            t = np.asarray(u.time, float)\n            # SNR (testSUResponse.m) over trials with code < 7\n            sel = w < 7\n            data = P[sel].T\n            pre = np.nanmean(data[t <= 0], 0)\n            s2 = np.nanstd(pre, ddof=1)\n            dm = np.nanmean(data, 1)\n            base = np.nanmean(dm[t <= 0])\n            snr_u = (dm - base).max() / s2 if s2 > 0 else np.inf\n            st = np.asarray(u.spiketimes, float)\n            isi = np.mean(np.diff(st) < 3) if len(st) > 1 else np.nan\n            rest = np.nanmean(P[sel][:, t > 0], 0)\n            k = 20  # the code's smooth(restrate, 20): a moving average (MATLAB uses 19 points)\n            sm = np.convolve(rest, np.ones(19) / 19, mode=\"same\")\n            spont = sm.max()\n            out.append({\"session\": session, \"channel\": ch + 1, \"index\": j + 1, \"word\": w,\n                        \"snr\": snr_u, \"isi\": isi, \"evoked\": spont,\n                        \"base\": np.nanmean(P[:, t < 0], 1),\n                        \"early\": np.nanmean(P[:, (t * 1000 > EARLY[0]) & (t * 1000 < EARLY[1])], 1),\n                        \"late\": np.nanmean(P[:, (t * 1000 > LATE[0]) & (t * 1000 < LATE[1])], 1)})\n    return out\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/survey.py <<'EOF'
import sys, time, resource; sys.path.insert(0,'.')
import numpy as np, fg
files=fg.list_files(); S=fg.session_names(files); print(len(S), S)
di=fg.depth_info()
print('sinkmax', di['sinkmax'])
for i in range(29):
    cd=fg.channel_depths(di['sinkmax'],i)
    if i<4 or not np.allclose(cd, di['channeldepth'][i]): print(i, S[i], 'mine', cd[[0,15]], 'file', di['channeldepth'][i][[0,15]])
t0=time.time()
for s in S[:3]+S[9:10]:
    x=fg.load_session(s)
    print(s, x['n_trials'], {k:v for k,v in x['n'].items()}, np.unique(x['word']), 'goodch', x['goodchans'], 'sr>3', np.where(x['sr']>3)[0]+1)
print('time per file', (time.time()-t0)/4, 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
EOF
python $TMPDIR/survey.py
```

```
29 ['Douwe20130417', 'Douwe20130418', 'Douwe20130419', 'Douwe20130501', 'Douwe20130502', 'Douwe20130506', 'Douwe20130507', 'Luigi20140204', 'Luigi20140205', 'Luigi20140206', 'Luigi20140207', 'Luigi20140210', 'Luigi20140211', 'Luigi20140212', 'Luigi20140214', 'Luigi20140219', 'Mario20140319', 'Mario20140320', 'Mario20140321', 'Mario20140324', 'Mario20140325', 'Mario20140326', 'Napoleon20140117', 'Napoleon20140120', 'Napoleon20140123', 'Napoleon20140124', 'Napoleon20140128', 'Napoleon20140129', 'Napoleon20140130']
sinkmax [275. 293. 334. 226. 317. 289. 291. 310. 287. 270. 292. 256. 317. 308.
 313. 339. 309. 321. 298. 307. 295. 315. 280. 245. 328. 341. 290. 361.
 314.]
0 Douwe20130417 mine [-750.  750.] file [-750.  750.]
1 Douwe20130418 mine [-806.25  693.75] file [-693.75  806.25]
2 Douwe20130419 mine [-934.375  565.625] file [-565.625  934.375]
3 Douwe20130501 mine [-596.875  903.125] file [-903.125  596.875]
4 Douwe20130502 mine [-881.25  618.75] file [-618.75  881.25]
5 Douwe20130506 mine [-793.75  706.25] file [-706.25  793.75]
6 Douwe20130507 mine [-800.  700.] file [-700.  800.]
7 Luigi20140204 mine [-859.375  640.625] file [-640.625  859.375]
8 Luigi20140205 mine [-787.5  712.5] file [-712.5  787.5]
9 Luigi20140206 mine [-734.375  765.625] file [-765.625  734.375]
10 Luigi20140207 mine [-803.125  696.875] file [-696.875  803.125]
11 Luigi20140210 mine [-690.625  809.375] file [-809.375  690.625]
12 Luigi20140211 mine [-881.25  618.75] file [-618.75  881.25]
13 Luigi20140212 mine [-853.125  646.875] file [-646.875  853.125]
14 Luigi20140214 mine [-868.75  631.25] file [-631.25  868.75]
15 Luigi20140219 mine [-950.  550.] file [-550.  950.]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/cache.py <<'EOF'
import sys, time, pickle, resource; sys.path.insert(0,'.')
import numpy as np, fg
S=fg.session_names(); t0=time.time(); allx=[]
for s in S:
    x=fg.load_session(s); allx.append(x)
    print(s, x['n_trials'], x['n'], sorted(set(x['word'])), 'nan-trials/ch max', x['nan_trials_per_channel'].max(), flush=True)
pickle.dump(allx, open(sys.argv[1],'wb'))
print('total s', time.time()-t0, 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
EOF
python $TMPDIR/cache.py $TMPDIR/sess.pkl
```

```
Douwe20130417 214 {'fig': 70, 'ground': 75, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 37
Douwe20130418 352 {'fig': 129, 'ground': 115, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 13
Douwe20130419 686 {'fig': 228, 'ground': 227, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 140
Douwe20130501 352 {'fig': 117, 'ground': 114, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 44
Douwe20130502 337 {'fig': 106, 'ground': 111, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 126
Douwe20130506 486 {'fig': 162, 'ground': 158, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 23
Douwe20130507 522 {'fig': 176, 'ground': 167, 'edge': 0, 'hole': 0} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6)] nan-trials/ch max 27
Luigi20140204 721 {'fig': 125, 'ground': 113, 'edge': 124, 'hole': 114} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(9), np.int64(10), np.int64(11), np.int64(12)] nan-trials/ch max 64
Luigi20140205 619 {'fig': 97, 'ground': 102, 'edge': 103, 'hole': 110} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(9), np.int64(10), np.int64(11), np.int64(12)] nan-trials/ch max 320
Luigi20140206 422 {'fig': 66, 'ground': 66, 'edge': 69, 'hole': 77} [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(9), np.int64(10), np.int64(11), np.int64(12)] nan-trials/ch max 46
Luigi20140207 421 {'fig': 65, 'ground': 73, 'edge': 61, 'hole': 76} [
[... 23 more lines not kept]
```

**Agent**

Survey done: 29 penetrations (Douwe 7, Luigi 9, Mario 6, Napoleon 7); edge in 21, hole in 22, matching the paper. Full load takes ~82 s and 450 MB. Now exploring the population MUA claims.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex1.py <<'EOF'
import sys, pickle, warnings; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
from scipy import stats
X=pickle.load(open(sys.argv[1],'rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']
def pen_vals(snr_reading='peak', snr_cond='ground', norm='500', source='trials', span=False, thr=2.0):
    res=[]
    for i,x in enumerate(X):
        if snr_reading=='code': ok=x['sr']>3
        else: ok=fg.snr(x,snr_reading,snr_cond)>=thr
        if span:
            d=fg.channel_depths(sk,i); ok&=(d>=-400)&(d<=300)
        nm=fg.normalized(x,norm,source)
        r={}
        for c in nm:
            r[c]=(np.nanmean(fg.window_mean(nm[c][ok],t,fg.EARLY)), np.nanmean(fg.window_mean(nm[c][ok],t,fg.LATE)))
        r['nch']=ok.sum(); res.append(r)
    return res
def tests(res,label):
    out=[]
    for c,n in [('fig',29),('edge',21)]:
        idx=[i for i,r in enumerate(res) if c in r]
        for wi,wn in [(0,'early'),(1,'late')]:
            a=np.array([res[i][c][wi] for i in idx]); b=np.array([res[i]['ground'][wi] for i in idx])
            tt=stats.ttest_rel(a,b); out.append(f"{c}-{wn} n={len(idx)} t={tt.statistic:.2f} p={tt.pvalue:.3g} d={np.mean(a-b):.3f}")
    idx=[i for i,r in enumerate(res) if 'hole' in r]
    h=np.array([res[i]['hole'] for i in idx]); g=np.array([res[i]['ground'] for i in idx])
    out.append(f"hole late vs 0 n={len(idx)} t={stats.ttest_1samp(h[:,1],0).statistic:.2f}; late vs early t={stats.ttest_rel(h[:,1],h[:,0]).statistic:.2f}; vs ground late t={stats.ttest_rel(h[:,1],g[:,1]).statistic:.2f}")
    print(label, 'nch', [r['nch'] for r in res][:10]); print('   '+'\n   '.join(out))
for kw in [dict(), dict(snr_reading='early'), dict(snr_cond='pooled'), dict(norm='300'), dict(span=True), dict(source='stored'), dict(snr_reading='code', norm='code', source='stored'), dict(snr_reading='code',norm='code',source='stored',span=True)]:
    tests(pen_vals(**kw), str(kw))
EOF
python $TMPDIR/ex1.py $TMPDIR/sess.pkl
```

```
{} nch [np.int64(7), np.int64(11), np.int64(7), np.int64(7), np.int64(7), np.int64(8), np.int64(8), np.int64(7), np.int64(9), np.int64(10)]
   fig-early n=29 t=2.94 p=0.00647 d=0.012
   fig-late n=29 t=6.40 p=6.28e-07 d=0.064
   edge-early n=21 t=4.16 p=0.000486 d=0.027
   edge-late n=21 t=13.18 p=2.53e-11 d=0.146
   hole late vs 0 n=22 t=5.44; late vs early t=3.70; vs ground late t=-4.38
{'snr_reading': 'early'} nch [np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(1), np.int64(0)]
   fig-early n=29 t=nan p=nan d=nan
   fig-late n=29 t=nan p=nan d=nan
   edge-early n=21 t=nan p=nan d=nan
   edge-late n=21 t=nan p=nan d=nan
   hole late vs 0 n=22 t=nan; late vs early t=nan; vs ground late t=nan
{'snr_cond': 'pooled'} nch [np.int64(7), np.int64(13), np.int64(7), np.int64(6), np.int64(7), np.int64(8), np.int64(8), np.int64(6), np.int64(7), np.int64(8)]
   fig-early n=29 t=3.18 p=0.00354 d=0.014
   fig-late n=29 t=6.29 p=8.33e-07 d=0.063
   edge-early n=21 t=4.42 p=0.000261 d=0.029
   edge-late n=21 t=12.22 p=9.81e-11 d=0.154
   hole late vs 0 n=22 t=5.34; late vs early t=3.47; vs ground late t=-4.73
{'norm': '300'} nch [np.int64(7), np.int64(11), np.int64(7), np.int64(7), np.int64(7), np.int64(8), np.int64(8), np.int64(7), np.int64(9), np.int64(10)]
   fig-early n=29 t=2.89 p=0.00729 d=0.012
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex2.py <<'EOF'
import sys, pickle, warnings; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
from scipy import stats
X=pickle.load(open(sys.argv[1],'rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']
# d' per site
for fn in [fg.dprime_eq, fg.dprime_weighted]:
    de=[];df=[]; de21=[]; df21=[]
    for i,x in enumerate(X):
        ok=fg.snr(x)>=2; w=x['word']; L=x['win_trial']['late']
        has_edge='edge' in x['avg']
        for ch in np.where(ok)[0]:
            g=L[ch,np.isin(w,(5,6))]; f=L[ch,np.isin(w,(3,4))]
            df.append(fn(f,g))
            if has_edge:
                e=L[ch,np.isin(w,(9,10))]; de.append(fn(e,g)); df21.append(fn(f,g))
    print(fn.__name__, 'edge', np.mean(de), len(de), 'fig all', np.mean(df), len(df), 'fig 21', np.mean(df21))
# code-like: per layer averages per trial (channels averaged) per penetration
for fn in [fg.dprime_eq]:
    de=[];df=[]
    for i,x in enumerate(X):
        ok=x['sr']>3; w=x['word']; L=x['win_trial']['late']; d=fg.channel_depths(sk,i)
        for lname,(lo,hi) in fg.LAYERS.items():
            sel=ok&(d>=lo)&(d<hi)
            if sel.sum()==0: continue
            v=np.nanmean(L[sel],0)
            g=v[np.isin(w,(5,6))]; f=v[np.isin(w,(3,4))]; df.append(fn(f,g))
            if 'edge' in x['avg']: de.append(fn(v[np.isin(w,(9,10))],g))
    print('layer-level', np.mean(de), len(de), np.mean(df), len(df))
EOF
python $TMPDIR/ex2.py $TMPDIR/sess.pkl
```

```
Wed Dec 16 19:33:12 UTC 2026
dprime_eq edge 0.6516633164455152 185 fig all 0.24498322811983306 244 fig 21 0.15207577932915078
dprime_weighted edge 0.6515163271796925 185 fig all 0.24474090023628212 244 fig 21 0.1517953540743806
layer-level 0.7565781037041834 83 0.29173563794943086 115
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex3.py <<'EOF'
import sys, pickle, warnings, time; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
X=pickle.load(open(sys.argv[1],'rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']; tt=(t>=-50)&(t<=300)
curves={c:[] for c in fg.CONDS}; has=[]
for i,x in enumerate(X):
    ok=fg.snr(x)>=2; nm=fg.normalized(x)
    for c in fg.CONDS:
        curves[c].append(np.nanmean(nm[c][ok],0) if c in nm else np.full(len(t),np.nan))
C={c:np.array(v) for c,v in curves.items()}
e21=np.where(np.isfinite(C['edge'][:,0]))[0]; print(len(e21))
def lats(idx):
    vis=np.nanmean(C['ground'][idx],0)[tt]; fgm=np.nanmean(C['fig'][idx]-C['ground'][idx],0)[tt]; egm=np.nanmean(C['edge'][idx]-C['ground'][idx],0)[tt]
    ts=t[tt]/1000
    return fg.latency_fit(vis,ts,1)[0], fg.latency_fit(egm,ts,2)[0], fg.latency_fit(fgm,ts,2)[0]
t0=time.time(); print('21:', lats(e21), time.time()-t0)
print('29 (fig/vis):', lats(np.arange(29)))
rng=np.random.default_rng(1); B=[]
t0=time.time()
for b in range(50):
    B.append(lats(rng.choice(e21,len(e21))))
B=np.array(B); print('boot time per', (time.time()-t0)/50); print(np.nanpercentile(B,[2.5,50,97.5],0)); print('nan', np.isnan(B).sum(0))
EOF
python $TMPDIR/ex3.py $TMPDIR/sess.pkl
```

```
21
21: (np.float64(53.61050328227571), np.float64(70.67833698030634), np.float64(74.617067833698)) 0.11687731742858887
29 (fig/vis): (np.float64(53.61050328227571), np.float64(70.67833698030634), np.float64(77.24288840262581))
boot time per 0.11823203086853028
[[53.61050328 68.05251641 68.05251641]
 [53.61050328 70.67833698 75.92997812]
 [54.62800875 74.32166302 86.85995624]]
nan [0 0 0]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex4.py <<'EOF'
import sys, pickle, warnings, time, itertools; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
from scipy import stats
X=pickle.load(open(sys.argv[1],'rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']; LN=list(fg.LAYERS)
def layer_table(cond, minus='ground', win=fg.LATE, boundary='deeper', missing='keep'):
    rows=[]
    for i,x in enumerate(X):
        nm=fg.normalized(x)
        if cond not in nm: continue
        ok=fg.snr(x)>=2; d=fg.channel_depths(sk,i); lay=np.array([fg.layer_of(v,boundary) for v in d],dtype=object)
        v=fg.window_mean(nm[cond]-(nm[minus] if minus else 0),t,win)
        r=[]
        for L in LN:
            sel=(lay==L)&ok
            if sel.sum()==0:
                if missing=='keep': sel=(lay==L)
                else: r.append(np.nan); continue
            r.append(np.nanmean(v[sel]))
        rows.append(r)
    return np.array(rows)
def report(Y,label):
    n0=len(Y); Y=Y[np.isfinite(Y).all(1)]
    a=fg.rm_anova(Y)
    print(label, f"n={len(Y)}/{n0} F({a['df1_gg']:.2f},{a['df2_gg']:.1f})={a['F']:.2f} p_gg={a['p_gg']:.3g} eps={a['eps']:.2f} means={np.round(Y.mean(0),3)}")
    for i,j in itertools.combinations(range(4),2):
        tt=stats.ttest_rel(Y[:,i],Y[:,j]); print(f"    {LN[i]} vs {LN[j]} t={tt.statistic:.2f} p_bonf={min(1,tt.pvalue*6):.3g}", end='')
    print()
for b in ['deeper','shallower']:
    for mi in ['keep','drop']:
        report(layer_table('fig',boundary=b,missing=mi), f'FG {b} {mi}')
        report(layer_table('edge',boundary=b,missing=mi), f'EG {b} {mi}')
        report(layer_table('hole',minus=None,boundary=b,missing=mi), f'HOLE late {b} {mi}')
        report(layer_table('hole',minus=None,win=(0,300),boundary=b,missing=mi), f'HOLE 0-300 {b} {mi}')
EOF
python $TMPDIR/ex4.py $TMPDIR/sess.pkl
```

```
FG deeper keep n=29/29 F(1.51,42.3)=4.32 p_gg=0.0288 eps=0.50 means=[0.087 0.093 0.058 0.048]
    L2/3 vs L4 t=-0.57 p_bonf=1    L2/3 vs L5 t=2.43 p_bonf=0.131    L2/3 vs L6 t=2.22 p_bonf=0.208    L4 vs L5 t=2.50 p_bonf=0.112    L4 vs L6 t=2.07 p_bonf=0.287    L5 vs L6 t=0.87 p_bonf=1
EG deeper keep n=21/21 F(2.14,42.9)=16.58 p_gg=2.96e-06 eps=0.71 means=[0.202 0.199 0.113 0.086]
    L2/3 vs L4 t=0.17 p_bonf=1    L2/3 vs L5 t=5.12 p_bonf=0.00031    L2/3 vs L6 t=4.66 p_bonf=0.000907    L4 vs L5 t=5.15 p_bonf=0.000293    L4 vs L6 t=4.24 p_bonf=0.00242    L5 vs L6 t=1.61 p_bonf=0.74
HOLE late deeper keep n=22/22 F(2.01,42.3)=8.13 p_gg=0.00101 eps=0.67 means=[0.03  0.093 0.095 0.094]
    L2/3 vs L4 t=-3.32 p_bonf=0.0194    L2/3 vs L5 t=-5.99 p_bonf=3.59e-05    L2/3 vs L6 t=-4.87 p_bonf=0.000494    L4 vs L5 t=-0.16 p_bonf=1    L4 vs L6 t=-0.05 p_bonf=1    L5 vs L6 t=0.08 p_bonf=1
HOLE 0-300 deeper keep n=22/22 F(2.25,47.3)=8.39 p_gg=0.000488 eps=0.75 means=[0.026 0.075 0.078 0.075]
    L2/3 vs L4 t=-3.52 p_bonf=0.0123    L2/3 vs L5 t=-6.06 p_bonf=3.11e-05    L2/3 vs L6 t=-4.49 p_bonf=0.00122    L4 vs L5 t=-0.34 p_bonf=1    L4 vs L6 t=-0.06 p_bonf=1    L5 vs L6 t=0.21 p_bonf=1
FG deeper drop n=27/29 F(1.51,39.3)=4.14 p_gg=0.0331 eps=0.50 means=[0.092 0.097 0.061 0.05 ]
    L2/3 vs L4 t=-0.51 p_bonf=1    L2/3 vs L5 t=2.35 p_bonf=0.159    L2/3 vs L6 t=2.21 p_bonf=0.215    L4 vs L5 t=2.39 p_bonf=0.147    L4 vs L6 t=2.03 p_bonf=0.315    L5 vs L6 t=0.92 p_bonf=1
EG deeper drop n=20/21 F(2.13,40.4)=14.69 p_gg=1.12e-05 eps=0.71 means=[0.206 0.204 0.117 0.096]
    L2/3 vs L4 t=0.11 p_bonf=1    L2/3 vs L5 t=4.89 p_bonf=0.000617    L2/3 vs L6 t=4.33 p_bonf=0.00217    L4 vs L5 t=4.98 p_bonf=0.000493    L4 vs L6 t=3.93 p_bonf=0.00537    L5 vs L6 t=1.30 p_bonf=1
HOLE late deeper drop n=20/22 F(1.97,37.4)=7.81 p_gg=0.00154 eps=0.66 means=[0.029 0.098 0.097 0.098]
    L2/3 vs L4 t=-3.33 p_bonf=0.0212    L2/3 vs L5 t=-5.71 p_bonf=0.000101    L2/3 vs L6 t=-4.92 p_bonf=0.000568    L4 vs L5
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex5.py <<'EOF'
import sys, pickle, warnings, time; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
from scipy import stats
S=fg.session_names(); t0=time.time(); U=[]
for s in S: U+=fg.load_units(s)
print('load s', time.time()-t0, 'units', len(U))
pickle.dump(U, open(sys.argv[1],'wb'))
q=np.array([(u['isi']<0.03) and (u['evoked']>2) and (u['snr']>1.5) for u in U])
print('quality1', q.sum(), 'isi ok', sum(u['isi']<0.03 for u in U), 'ev ok', sum(u['evoked']>2 for u in U), 'snr ok', sum(u['snr']>1.5 for u in U))
print('isi range', np.nanpercentile([u['isi'] for u in U],[0,50,100]))
EOF
python $TMPDIR/ex5.py $TMPDIR/units.pkl
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ex5.py", line 5, in <module>
    for s in S: U+=fg.load_units(s)
                   ~~~~~~~~~~~~~^^^
  File "entries/schnabel-2018/fg.py", line 396, in load_units
    isi = np.mean(np.diff(st) < 3) if len(st) > 1 else np.nan
                                      ~~~^^^^
TypeError: len() of unsized object
```

**Agent calls Bash**

```bash
cd entries/schnabel-2018; python3 - <<'EOF'
p='fg.py'; s=open(p).read()
s=s.replace("st = np.asarray(u.spiketimes, float)","st = np.atleast_1d(np.asarray(u.spiketimes, float))")
s=s.replace("            k = 20  # the code's smooth(restrate, 20): a moving average (MATLAB uses 19 points)\n            sm = np.convolve(rest, np.ones(19) / 19, mode=\"same\")",
"            # the code's smooth(restrate, 20): a moving average, which MATLAB takes over 19 points\n            sm = np.convolve(rest, np.ones(19) / 19, mode=\"same\")")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/ex5.py $TMPDIR/units.pkl
```

```
load s 62.14457869529724 units 582
quality1 86 isi ok 302 ev ok 376 snr ok 421
isi range [0.         0.01952364 0.42857143]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python - <<'EOF'
import pickle, numpy as np, os
U=pickle.load(open(os.environ['TMPDIR']+'/units.pkl','rb'))
q=np.array([(u['isi']<0.03) and (u['evoked']>2) and (u['snr']>1.5) for u in U])
for k in [362,387]: u=U[k]; print(k+1, u['session'], u['channel'], q[k], u['isi'], u['evoked'], u['snr'])
# near threshold
for k,u in enumerate(U):
    if (abs(u['evoked']-2)<0.15 and u['isi']<0.03 and u['snr']>1.5) or (abs(u['snr']-1.5)<0.05 and u['isi']<0.03 and u['evoked']>2) or (abs(u['isi']-0.03)<0.002 and u['evoked']>2 and u['snr']>1.5): print('near', k+1, u['isi'], u['evoked'], u['snr'])
hole=[u for u,qq in zip(U,q) if qq and (u['word']>8).any()]; print('q1 with edge', len(hole))
EOF
```

```
363 Mario20140324 6 True 0.001447178002894356 4.258813851308603 4.133415754941295
388 Mario20140325 6 True 0.0 3.5553305577652607 3.1617540203150556
near 19 0.023200757575757576 12.796968387056433 1.5152635702322217
near 90 0.028898582333696837 14.835897396335806 4.002359098907651
near 147 0.005366726296958855 2.057850560781189 2.0919906871673355
near 172 0.030555555555555555 9.028569251304727 4.006358578247655
near 214 0.029934518241347054 13.089757180873013 3.2585096461228655
near 217 0.031180400890868598 16.845689440791745 5.172628818072508
near 281 0.002932551319648094 2.01680312534524 3.1846316172283977
near 372 0.004914004914004914 2.1011088478250826 2.1482556126677532
near 376 0.001392757660167131 1.989191756901127 2.0468512083642456
near 398 0.0035211267605633804 2.143734148688538 4.644525591672919
near 414 0.029446876243533624 12.424923857460024 3.6291175522962362
near 415 0.029913335197092536 15.041055846911382 2.9930400998248614
near 434 0.006537371976465461 11.736734988030861 1.4587480118702318
near 570 0.030903594222371517 31.46673654925696 21.37713142304852
near 575 0.03151862464183381 10.778011455866906 8.85747074550485
q1 with edge 60
```

**Agent calls Bash**

```bash
cd entries/schnabel-2018; python3 - <<'EOF'
p='fg.py'; s=open(p).read()
s=s.replace("""            # the code's smooth(restrate, 20): a moving average, which MATLAB takes over 19 points
            sm = np.convolve(rest, np.ones(19) / 19, mode="same")""","""            sm = matlab_smooth(rest, 20)  # the code's smooth(restrate, 20)""")
s=s.replace("""def load_units(session):""","""def matlab_smooth(y, span):
    \"\"\"MATLAB's smooth(y, span) moving average: an even span is reduced by one, and the span
    shrinks symmetrically near the ends.\"\"\"
    y = np.asarray(y, float)
    span = span - 1 if span % 2 == 0 else span
    h = span // 2
    n = len(y)
    out = np.empty(n)
    for i in range(n):
        k = min(h, i, n - 1 - i)
        out[i] = y[i - k:i + k + 1].mean()
    return out


def load_units(session):""")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/ex5.py $TMPDIR/units.pkl; python - <<'EOF'
import pickle, numpy as np, os
U=pickle.load(open(os.environ['TMPDIR']+'/units.pkl','rb'))
q=np.array([(u['isi']<0.03) and (u['evoked']>2) and (u['snr']>1.5) for u in U]); q[[362,387]]=False
print('code q1', q.sum(), 'with edge', sum(1 for u,qq in zip(U,q) if qq and (u['word']>8).any()), 'with hole', sum(1 for u,qq in zip(U,q) if qq and (u['word']>6).any()))
EOF
```

```
load s 62.316709756851196 units 582
quality1 87 isi ok 302 ev ok 378 snr ok 421
isi range [0.         0.01952364 0.42857143]
code q1 85 with edge 59 with hole 60
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python - <<'EOF'
import pickle, numpy as np, os
from scipy import stats
U=pickle.load(open(os.environ['TMPDIR']+'/units.pkl','rb'))
q=np.array([(u['isi']<0.03) and (u['evoked']>2) and (u['snr']>1.5) for u in U]); q[[362,387]]=False
Q=[u for u,qq in zip(U,q) if qq]; E=[u for u in Q if (u['word']>8).any()]
def m(u,cond,win): return np.nanmean(u[win][np.isin(u['word'],cond)])
F,G,EE,H=(3,4),(5,6),(9,10),(7,8)
for name,us,a,b,win in [('fig-ground early',Q,F,G,'early'),('edge-ground early',E,EE,G,'early'),('edge-ground late',E,EE,G,'late'),('fig-ground late',Q,F,G,'late')]:
    x=np.array([m(u,a,win) for u in us]); y=np.array([m(u,b,win) for u in us]); tt=stats.ttest_rel(x,y); print(name,len(us),f"t={tt.statistic:.2f} p={tt.pvalue:.3g}", x.mean(), y.mean())
# hole readings
for rd in ['a','b','c']:
    cnt=0; diffs=[]; diffs_e=[]
    for u in E:
        w=u['word']; h=np.isin(w,H)
        if rd=='a': d=u['late'][h]-u['base'][h]; de=u['early'][h]-u['base'][h]; p=stats.ttest_1samp(d,0).pvalue
        elif rd=='b': d=u['late'][h]-u['early'][h]; de=None; p=stats.ttest_rel(u['late'][h],u['early'][h]).pvalue
        else:
            g=np.isin(w,G); p=stats.ttest_ind(u['late'][h],u['late'][g]).pvalue; d=np.array([u['late'][h].mean()-u['late'][g].mean()]); de=np.array([u['early'][h].mean()-u['early'][g].mean()])
        sig=(p<0.05) and d.mean()>0; cnt+=sig; diffs.append(d.mean()); diffs_e.append(de.mean() if de is not None else np.nan)
    tt=stats.ttest_1samp(diffs,0); print('hole',rd,'count',cnt,f"pop t={tt.statistic:.2f} p={tt.pvalue:.3g}", 'early', stats.ttest_1samp(diffs_e,0) if rd!='b' else '')
EOF
```

```
fig-ground early 85 t=1.17 p=0.245 3.5475217592501576 3.4674730770088797
edge-ground early 59 t=2.13 p=0.0373 2.939407937495652 2.7640280159606654
edge-ground late 59 t=5.61 p=6.04e-07 3.25952387731063 2.3553511217118173
fig-ground late 85 t=5.02 p=2.82e-06 3.6378920573750233 3.2940347473814033
hole a count 24 pop t=3.92 p=0.000238 early TtestResult(statistic=np.float64(1.3889548140834302), pvalue=np.float64(0.1701568881596312), df=np.int64(58))
hole b count 15 pop t=2.99 p=0.0041 early 
hole c count 2 pop t=-5.45 p=1.08e-06 early TtestResult(statistic=np.float64(-8.388822977615778), pvalue=np.float64(1.3703995949623804e-11), df=np.int64(58))
```

**Agent**

SUA matches the paper closely (85 units, 59 with edge; t(84)=1.17, t(58)=2.13, 5.61, 5.02; 24 hole-responsive units, population t=3.92). Now prototyping the CSD analysis.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; cat > $TMPDIR/ex6.py <<'EOF'
import sys, pickle, warnings, time; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
X=pickle.load(open(sys.argv[1],'rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']; tw=(t>0)&(t<300); grid=np.arange(-400,301,25.0)
def pen_csd(x,i,c,h=200):
    if c not in x['lfp_avg']: return None
    L=x['lfp_avg'][c]
    cs,dep=fg.csd(L,fg.channel_depths(sk,i),h)
    # interpolate onto grid (depth increasing)
    o=np.argsort(dep); out=np.full((len(grid),L.shape[1]),np.nan)
    for k in range(L.shape[1]): out[:,k]=np.interp(grid,dep[o],cs[o,k],left=np.nan,right=np.nan)
    return out
def stack(c,h=200,base=False):
    arr=[]
    for i,x in enumerate(X):
        a=pen_csd(x,i,c,h)
        if a is None: continue
        if base: a=a-np.nanmean(a[:,t<=0],1,keepdims=True)
        arr.append(a[:,tw])
    return np.stack(arr,2)
tt=t[tw]
def onset(sig,sign,lo,hi):
    rows=(grid>=lo)&(grid<hi) if lo!=100 else (grid>=lo)&(grid<=hi)
    m=(sig[rows]==sign).any(0); return tt[np.argmax(m)] if m.any() else None
rng=np.random.default_rng(0)
t0=time.time()
for h in [200,100]:
  for base in [False,True]:
    G=stack('ground',h,base); print('h',h,'base',base,'n',G.shape[2], 'nan rows', np.isnan(G).all((1,2)).sum())
    tm,sig,crit,n=fg.cluster_test(G,None,1000,rng)
    print('  ground sink onset L2/3', onset(sig,-1,100,300),'L4',onset(sig,-1,0,100),'L5',onset(sig,-1,-200,0),'L6',onset(sig,-1,-400,-200), 'time', time.time()-t0)
    F=stack('fig',h,base); G2=G
    tm,sig,crit,n=fg.cluster_test(F,G2,1000,rng)
    print('  fig-ground sink L2/3', onset(sig,-1,100,300),'source L5', onset(sig,1,-200,0), 'sink L5', onset(sig,-1,-200,0), 'n', n)
    E=stack('edge',h,base); idx=[i for i,x in enumerate(X) if 'edge' in x['lfp_avg']]
    Gs=np.stack([g for g,x in zip(np.moveaxis(G,2,0),X) if 'edge' in x['lfp_avg']],2)
    tm,sig,crit,n=fg.cluster_test(E,Gs,1000,rng)
    print('  edge-ground sink L2/3', onset(sig,-1,100,300),'source L5', onset(sig,1,-200,0), n)
    H=stack('hole',h,base); tm,sig,crit,n=fg.cluster_test(H,None,1000,rng)
    print('  hole sink onsets L2/3', onset(sig,-1,100,300),'L4',onset(sig,-1,0,100),'L5',onset(sig,-1,-200,0),'L6',onset(sig,-1,-400,-200), n)
EOF
python $TMPDIR/ex6.py $TMPDIR/sess.pkl
```

```
h 200 base False n 29 nan rows 0
  ground sink onset L2/3 45.73304157549232 L4 45.73304157549232 L5 50.984682713347915 L6 73.30415754923413 time 1.5484509468078613
  fig-ground sink L2/3 74.617067833698 source L5 75.92997811816191 sink L5 116.63019693654267 n 27
  edge-ground sink L2/3 65.42669584245075 source L5 70.67833698030634 20
  hole sink onsets L2/3 89.05908096280085 L4 75.92997811816191 L5 56.23632385120347 L6 61.487964989059066 21
h 200 base True n 29 nan rows 0
  ground sink onset L2/3 47.04595185995625 L4 47.04595185995625 L5 50.984682713347915 L6 73.30415754923413 time 3.5726025104522705
  fig-ground sink L2/3 75.92997811816191 source L5 78.5557986870897 sink L5 116.63019693654267 n 27
  edge-ground sink L2/3 66.73960612691465 source L5 70.67833698030634 20
  hole sink onsets L2/3 90.37199124726477 L4 77.24288840262581 L5 57.5492341356674 L6 61.487964989059066 21
h 100 base False n 29 nan rows 0
  ground sink onset L2/3 45.73304157549232 L4 45.73304157549232 L5 60.17505470459519 L6 74.617067833698 time 6.845685243606567
  fig-ground sink L2/3 74.617067833698 source L5 83.80743982494529 sink L5 123.19474835886213 n 29
  edge-ground sink L2/3 65.42669584245075 source L5 71.99124726477021 21
  hole sink onsets L2/3 89.05908096280085 L4 94.31072210065643 L5 58.862144420131266 L6 62.80087527352296 22
h 100 base True n 29 nan rows 0
  ground sink onset L2/3 47.04595185995625 L4 47.04595185995625 L5 60.17505470459519 L6 75.92997811816191 time 10.848612785339355
  fig-ground sink L2/3 74.617067833698 source L5 87.74617067833698 sink L5 123.19474835886213 n 29
  edge-ground sink L2/3 66.73960612691465 source L5 73.30415754923413 21
  hole sink onsets L2/3 90.37199124726477 L4 95.62363238512035 L5 58.862144420131266 L6 62.80087527352296 22
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python - <<'EOF'
import sys; sys.path.insert(0,'entries/schnabel-2018')
import fg, numpy as np, pickle
m=fg.loadmat('MUA_LFP/ExamplePenData.mat')
for k,v in m.items():
    if k.startswith('__'): continue
    print(k, type(v), getattr(v,'shape',None))
c=m['condata']; print([x.shape for x in c])
X=pickle.load(open('sess.pkl','rb')); x=X[9]
print(x['session'], x['n'])
# compare to session trials: channel 10 fig trials
import numpy as np
a=c[0][9]  # ch10 fig: time x trial
print(a.shape, np.nanmean(a), )
print('stored fig ch10 vs examplepen mean', np.corrcoef(np.nanmean(c[0][9],1), x['stored']['fig'][9])[0,1], np.corrcoef(np.nanmean(c[0][9],1), x['avg']['fig'][9])[0,1])
EOF
```

```
condata <class 'numpy.ndarray'> (8,)
[(16, 458, 66), (16, 458, 66), (16, 458, 69), (16, 458, 77), (16, 458, 66), (16, 458, 66), (16, 458, 69), (16, 458, 77)]
Luigi20140206 {'fig': 66, 'ground': 66, 'edge': 69, 'hole': 77}
(458, 66) 1.3380457838713545e-06
stored fig ch10 vs examplepen mean 0.8732314578812279 0.999999999999987
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python - <<'EOF'
import sys, pickle, os, warnings; sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, fg
X=pickle.load(open(os.environ['TMPDIR']+'/sess.pkl','rb')); di=fg.depth_info(); sk=di['sinkmax']
t=X[0]['time']; w=(t>40)&(t<70)
res=[]
for i,x in enumerate(X):
    L=x['lfp_avg']['ground']; cs,_=fg.csd(L,np.arange(16.0),100)  # inner channels 2..15
    prof=cs[:,w].mean(1); ch=np.arange(2,16)
    kmin=ch[np.argmin(prof)]
    d_mine=fg.channel_depths(sk,i)[kmin-1]; d_file=di['channeldepth'][i][kmin-1]; d_raw=(kmin-8.5)*100
    res.append((kmin,d_mine,d_file,d_raw))
r=np.array(res); print(r[:8]); print('SD raw', r[:,3].std(), 'mine', r[:,1].std(), 'file', r[:,2].std()); print('mean mine', r[:,1].mean(), 'file', r[:,2].mean())
print('corr sinkmax vs sink channel', np.corrcoef(sk, r[:,0])[0,1])
EOF
```

```
[[   9.      50.      50.      50.   ]
 [  11.     193.75   306.25   250.   ]
 [  12.     165.625  534.375  350.   ]
 [   8.     103.125 -203.125  -50.   ]
 [  12.     218.75   481.25   350.   ]
 [  11.     206.25   293.75   250.   ]
 [  10.     100.     200.     150.   ]
 [  11.     140.625  359.375  250.   ]]
SD raw 134.08429031188678 mine 91.94986969787075 file 208.52225876846458
mean mine 152.3706896551724 file 313.1465517241379
corr sinkmax vs sink channel 0.7306352300618533
```

**Agent calls Bash**

```bash
date -u; cd entries/schnabel-2018; python3 - <<'EOF'
p='fg.py'; s=open(p).read()
old_start=s.index("def cluster_test(")
old_end=s.index("# ---------------------------------------------------------------- single units")
new='''def cluster_test(a, b=None, n_perm=1000, rng=None, alpha=0.05):
    """Cluster-based permutation test over a depth x time map (Maris and Oostenveld 2007), the
    method of ref. 12 that the Methods cite (claims fig6a-csd-feedforward).

    a, b: (depth x time x penetration). With b, paired t-tests of a against b across
    penetrations; without b, one-sample t-tests of a against zero. Points with p < alpha are
    clustered separately for positive and negative t (4-connectivity, as MATLAB's bwboundaries
    uses for its labels by default... see the notebook); the cluster statistic is the sum of |t|.
    The null distribution is that of the largest cluster statistic of either sign under random
    sign flips of each penetration's map (the standard permutation for a paired or one-sample
    design; a standard choice, the code's label reshuffling is described in the notebook).
    Points where a penetration has no value are left out of that point's test.
    Returns the t map, the map of significant clusters (+1 positive, -1 negative), the critical
    value and the number of penetrations.
    """
    rng = rng if rng is not None else np.random.default_rng(0)
    d = a if b is None else a - b
    n_pt = np.isfinite(d).sum(2)
    tcrit = stats.t.ppf(1 - alpha / 2, np.maximum(n_pt - 1, 1))

    def tmap(x):
        m = np.nanmean(x, 2)
        sd = np.nanstd(x, 2, ddof=1)
        return m / (sd / np.sqrt(n_pt))

    def clusters(tm):
        res = []
        for sign in (1, -1):
            lab, k = nd_label(sign * tm > tcrit)
            for j in range(1, k + 1):
                sel = lab == j
                res.append((sign, sel, np.abs(tm[sel]).sum()))
        return res

    tm = tmap(d)
    null = np.zeros(n_perm)
    for i in range(n_perm):
        flip = rng.choice([-1.0, 1.0], size=d.shape[2])
        null[i] = max([c[2] for c in clusters(tmap(d * flip))], default=0.0)
    crit = np.quantile(null, 0.95)
    sig = np.zeros(tm.shape)
    for sign, sel, ssum in clusters(tm):
        if ssum > crit:
            sig[sel] = sign
    return tm, sig, crit, d.shape[2]


CSD_GRID = np.arange(-400.0, 301.0, 25.0)  # um; a standard choice of resolution


def pen_csd(lfp, depths, h_um=200.0, grid=CSD_GRID, baseline=None, time=None):
    """CSD of one penetration's trial-averaged LFP (ch x time), interpolated linearly onto a
    common depth grid (NaN outside the contacts the CSD is defined on). baseline "pre" subtracts
    each depth's mean pre-stimulus CSD (claims fig6a, reading b)."""
    cs, dep = csd(lfp, depths, h_um)
    o = np.argsort(dep)
    out = np.full((len(grid), lfp.shape[1]), np.nan)
    for k in range(lfp.shape[1]):
        out[:, k] = np.interp(grid, dep[o], cs[o, k], left=np.nan, right=np.nan)
    if baseline == "pre":
        out = out - np.nanmean(out[:, time <= 0], 1, keepdims=True)
    return out


# ---------------------------------------------------------------- the code's depth grid (variant)

def code_interp(sinkmax, i, n_rows=481):
    """The authors' code (MUA_LFP_analysis.m) interpolates the 16 channels linearly onto 481 rows
    (interp2) and aligns penetrations on sinkmax. Returns the interpolation matrix W (rows x 16)
    and each row's depth (um, as `channel_depths`). A row between two channels is NaN when either
    is NaN, as interp2 gives."""
    y = np.linspace(1, 16, n_rows)
    W = np.zeros((n_rows, 16))
    lo = np.clip(np.floor(y).astype(int), 1, 15)
    f = y - lo
    for r in range(n_rows):
        W[r, lo[r] - 1] = 1 - f[r]
        W[r, lo[r]] = f[r]
    depth = (y - 8.5) * 100.0 - (sinkmax[i] - sinkmax[0]) * 100.0 / 32.0
    return W, depth


def apply_interp(W, values):
    """values (16 x ...) -> rows (481 x ...), NaN where a contributing channel is NaN."""
    v = np.asarray(values, float)
    nanmask = np.isnan(v)
    filled = np.where(nanmask, 0.0, v)
    out = np.tensordot(W, filled, axes=(1, 0))
    bad = np.tensordot(W > 0, nanmask.astype(float), axes=(1, 0)) > 0
    out[bad] = np.nan
    return out


CODE_LAYERS = {"L2/3": (100.0, 350.0), "L4": (0.0, 100.0), "L5": (-200.0, 0.0), "L6": (-400.0, -200.0)}


def code_rows_mask(depth, name):
    """Rows of a layer as the code defines them (yadjusted >= 100 & <= 350 for L2/3, >= 0 & < 100
    for L4, < 0 & >= -200 for L5, < -200 & >= -400 for L6, and -400 to 350 for "all")."""
    if name == "all":
        return (depth >= -400) & (depth <= 350)
    lo, hi = CODE_LAYERS[name]
    if name == "L2/3":
        return (depth >= lo) & (depth <= hi)
    if name == "L4":
        return (depth >= lo) & (depth < hi)
    return (depth >= lo) & (depth < hi) if name == "L6" else (depth >= lo) & (depth < hi)


def code_channel_mask(sr):
    """Channels the code keeps: sr > 3 (the file's stored SNR; the Methods say 2), and it also
    sets to NaN the last good channel before each gap in the good channels."""
    good = np.asarray(sr) > 3
    gch = np.where(good)[0]
    keep = good.copy()
    if len(gch) > 1:
        gap = np.diff(gch) > 1
        keep[gch[:-1][gap]] = False
    return keep


'''
s=s[:old_start]+new+s[old_end:]
s=s.replace("(4-connectivity, as MATLAB's bwboundaries\n    uses for its labels by default... see the notebook)","(4-connectivity, a standard choice)")
open(p,'w').write(s)
EOF
grep -n "def " fg.py
```

```
Wed Dec 16 19:39:14 UTC 2026
46:def list_files():
52:def read_bytes(name):
57:def loadmat(name):
61:def session_names(files=None):
69:def mouse_of(session):
73:def depth_info():
82:def channel_depths(sinkmax, i):
95:def load_session(session):
128:def snr(sess, reading="peak", cond="ground"):
154:def normalized(sess, norm="500", source="trials"):
185:def window_mean(x, t, win):
190:def layer_of(depth, boundary="deeper"):
205:def dprime_eq(a, b):
213:def dprime_weighted(a, b):
224:def rm_anova(Y):
246:def oneway_anova(groups):
255:def _model(t, a, b, c, d, e, f, g, h, k):
273:def latency_fit(y, t_s, peak):
302:def csd(lfp, depth_um, h_um=200.0):
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/schnabel-2018; python3 - <<'EOF'
p='fg.py'; s=open(p).read()
a=s.index("def code_rows_mask"); b=s.index("def code_channel_mask")
s=s[:a]+'''def code_rows_mask(depth, name):
    """Rows of a layer as the code defines them: L2/3 100 to 350 um (both ends included), L4 0 to
    100, L5 -200 to 0, L6 -400 to -200 (lower end included), "all" -400 to 350."""
    if name == "all":
        return (depth >= -400) & (depth <= 350)
    lo, hi = CODE_LAYERS[name]
    if name == "L2/3":
        return (depth >= lo) & (depth <= hi)
    return (depth >= lo) & (depth < hi)


'''+s[b:]
s=s.replace('''def load_session(session):
    """Load one FG file and reduce it to what the analyses need.

    Returns trial-averaged time courses per condition (MUA and LFP, from the trials in the file),
    the stored averages, per-trial window means and the per-trial pre-stimulus means.
    """''','''def load_session(session, keep_trials=False):
    """Load one FG file and reduce it to what the analyses need.

    Returns trial-averaged time courses per condition (MUA and LFP, from the trials in the file),
    the stored averages, per-trial window means, the per-trial pre-stimulus means, and per trial
    the normalized MUA averaged over the channels that pass the SNR rule (SNR >= 2, reading
    "peak" on the background; used to resample trials). keep_trials keeps the MUA of every trial.
    """''')
s=s.replace('''            out["lfp_avg"][c] = np.nanmean(lfp[:, :, sel], 2).astype(float)
    return out''','''            out["lfp_avg"][c] = np.nanmean(lfp[:, :, sel], 2).astype(float)
    ok = snr(out) >= 2
    base = np.nanmean(out["avg"]["ground"][:, pre], 1)
    mx = np.nanmax(out["avg"]["ground"][:, (t > 0) & (t <= 500)], 1) - base
    norm_tr = (mua[ok] - base[ok, None, None]) / mx[ok, None, None]
    out["trial_curve"] = np.nanmean(norm_tr, 0).astype(np.float32)  # time x trial
    if keep_trials:
        out["mua_trials"] = mua
    return out''')
open(p,'w').write(s)
EOF
echo ok
```

```
ok
```

**Agent**

Now writing the notebook (via a small builder script so the cells and tags are explicit).

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; uv pip install -q nbformat nbclient ipykernel matplotlib 2>&1|tail -1; python -c "import nbformat; print(nbformat.__version__)"; date -u
```

```
5.11.1
Wed Dec 16 19:40:05 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build.py",
 "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Schnabel et al. (2018) on EBRAINS NHHM-1S5\n\n**Paper.** Schnabel, Bossens, Lorteije, Self, Op de Beeck and Roelfsema (2018), \"Figure-ground\nperception in the awake mouse and neuronal activity elicited by figure-ground stimuli in primary\nvisual cortex\", Scientific Reports 8, 17800, doi:10.1038/s41598-018-36087-8.\n\n**Dataset.** EBRAINS \"Neuronal activity elicited by figure-ground stimuli in primary visual cortex\nof the awake mouse\", DOI 10.25493/NHHM-1S5, version v1 (Knowledge Graph id\n476f9d47-d7b4-4ee0-a0a1-3ec075a10069), read anonymously through the EBRAINS data proxy and\nstreamed into memory. Why this version: the paper cites no dataset version (its Data Availability\nstatement says the data are available on request), and v1 is the only published version, so it is\nboth the most recent and the only one; the claims file describes the electrophysiology it holds.\n\n**Text.** The claims file (`claims/schnabel-2018.yaml`) was written from the version of record\n(Europe PMC full text, PMC6290763) with its Supplementary Information. The dataset also holds the\nauthors' MATLAB code (`MUA_LFP_analysis.m`, `SUA_analysis.m`, `ExamplePenetration.m`, `Matlab/`),\nwhich the data descriptor says remakes the paper's Figures 2 to 6. The paper does not link it; it\nis the authors' own code deposited for this paper, and it is read here only to settle details the\npaper and the claims file leave open, each cited where used.\n\n| Claim | Tested here |\n|---|---|\n| beh-stage1-learning, beh-stage2-no-cost, beh-stage3-no-immediate-transfer, beh-stage3-sessions-to-criterion, beh-size-generalization, beh-position-generalization, beh-phase-generalization | blocked, `data_missing`: no behavioural data in the dataset |\n| rf-size-and-centering | blocked, `data_missing`: no receptive field mapping data in the dataset |\n| fig2e-example-site | tested |\n| fig3b-edge-late, fig3b-figure-late | tested |\n| fig3e-dprime | tested |\n| fig3a-hole-delayed-response | tested |\n| latency-visual-before-modulation, latency-edge-equals-figure | tested |\n| fig4ab-single-units, fig4cd-single-unit-hole | tested |\n| fig5a-sustained-deep, fig5b-laminar-figure-ground, fig5b-laminar-edge, fig5a-laminar-hole | tested |\n| fig6a-csd-feedforward, fig6b-figure-sink-l23, fig6d-hole-csd | tested |\n\"\"\")\n\ncode(r\"\"\"\nimport resource\nimport time\nimport warnings\nimport zlib\nfrom itertools import combinations\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nfrom scipy import stats\n\nimport fg\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\nT0 = time.time()\nPAPER = \"schnabel-2018\"\n\n\ndef seed_of(claim):\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode())\n\n\nfiles = fg.list_files()\nprint(len(files), \"objects in the dataset;\", round(sum(o[\"bytes\"] for o in files) / 1e9, 3), \"GB\")\nfor o in files:\n    if not o[\"name\"].startswith((\"MUA_LFP/FG\", \"SUA/UnitData\")):\n        print(f\"  {o['name']:70s} {o['bytes']:>10d}  {o['last_modified']}\")\nS = fg.session_names(files)\nprint(len(S), \"FG files;\", sum(o[\"name\"].startswith(\"SUA/UnitData\") for o in files), \"UnitData files\")\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\nEach FG file holds one penetration: per-trial MUA envelope (`data`) and LFP (`lfpdata`), 16\nchannels by 458 samples from -100 to 500 ms, the trial codes (`word`), the per-channel SNR the\nauthors stored (`sr`), and stored trial averages per condition. The penetrations are read in\nname order, the order of `Shiftby.mat` and `channeldepth.mat`, which the code uses.\n\"\"\")\n\ncode(r\"\"\"\ndi = fg.depth_info()\nSK = di[\"sinkmax\"]\nX = []\nfor s in S:\n    X.append(fg.load_session(s, keep_trials=(s == \"Luigi20140206\")))\nt = X[0][\"time\"]\nmice = [fg.mouse_of(s) for s in S]\nprint(\"loaded in\", round(time.time() - T0), \"s; peak memory\", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), \"GB\")\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Penetrations per mouse:\", {m: mice.count(m) for m in dict.fromkeys(mice)})\nprint(f\"{'penetration':20s} trials  fig ground edge hole  codes present\")\nfor x in X:\n    print(f\"{x['session']:20s} {x['n_trials']:6d} {x['n']['fig']:4d} {x['n']['ground']:6d} {x['n']['edge']:4d} {x['n']['hole']:4d}  {sorted(set(x['word'].tolist()))}\")\nn_edge = sum(x[\"n\"][\"edge\"] > 0 for x in X)\nn_hole = sum(x[\"n\"][\"hole\"] > 0 for x in X)\nprint(\"penetrations with figure and ground:\", sum(x[\"n\"][\"fig\"] > 0 and x[\"n\"][\"ground\"] > 0 for x in X),\n      \"| with edge:\", n_edge, \"| with hole:\", n_hole, \"| paper: 29, 21, 22\")\nprint(\"time:\", t[0], \"to\", t[-1], \"ms,\", len(t), \"samples, step\", round(np.diff(t).mean(), 4),\n      \"ms =\", round(1000 / np.diff(t).mean(), 1), \"Hz (paper: MUA sampled at 763 Hz)\")\nmua_rng = np.nanpercentile(np.concatenate([x[\"avg\"][\"ground\"].ravel() for x in X]), [0, 50, 100])\nlfp_rng = np.nanpercentile(np.concatenate([x[\"lfp_avg\"][\"ground\"].ravel() for x in X]), [0, 50, 100])\nprint(\"trial-averaged MUA to the background, min/median/max:\", mua_rng, \"(units not stated; volts by scale)\")\nprint(\"trial-averaged LFP to the background, min/median/max:\", lfp_rng, \"(units not stated; volts by scale)\")\nprint(\"stored channel SNR `sr`, range:\", round(min(x[\"sr\"].min() for x in X), 2), \"to\", round(max(x[\"sr\"].max() for x in X), 2))\nprint(\"sinkmax (row of the L4 sink on the code's 481-row grid):\", SK.min(), \"to\", SK.max())\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n**Depth.** The data hold no checkerboard CSD, so the L4/L5 border cannot be found again; depths\ncome from `Shiftby.mat` (`sinkmax`), as the code aligns them: channel c of penetration i lies at\n(c - 8.5) x 100 - (sinkmax(i) - sinkmax(1)) x 3.125 um, with channel 16 the most superficial. The\ncheck below shows that this alignment brings the early sink of the background CSD (40 to 70 ms)\ncloser to one depth across penetrations than the raw channel numbers do, so it is consistent with\nthe data. `channeldepth.mat`, which the descriptor calls the channel depth information, applies\nthe same shift with the opposite sign (next cell, a finding).\n\"\"\")\n\ncode(r\"\"\"\nw = (t > 40) & (t < 70)\nsink = []\nfor i, x in enumerate(X):\n    cs, _ = fg.csd(x[\"lfp_avg\"][\"ground\"], np.arange(16.0), 100)  # contacts 2 to 15\n    k = 2 + int(np.argmin(cs[:, w].mean(1)))  # channel (1-based) of the strongest early sink\n    sink.append((k, (k - 8.5) * 100, fg.channel_depths(SK, i)[k - 1], di[\"channeldepth\"][i][k - 1]))\nsink = np.array(sink)\nprint(\"depth of the early background sink across 29 penetrations (um): SD, mean\")\nprint(\"  raw channel position      \", round(sink[:, 1].std(), 1), round(sink[:, 1].mean(), 1))\nprint(\"  aligned as the code does  \", round(sink[:, 2].std(), 1), round(sink[:, 2].mean(), 1))\nprint(\"  channeldepth.mat          \", round(sink[:, 3].std(), 1), round(sink[:, 3].mean(), 1))\nprint(\"correlation of sinkmax with the sink channel:\", round(np.corrcoef(SK, sink[:, 0])[0, 1], 3))\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Finding: channeldepth.mat shifts each penetration the wrong way.\nc = np.arange(1, 17)\nfor i in [1, 3, 9, 27]:\n    print(S[i], \"sinkmax\", SK[i], \"| channeldepth.mat ch1, ch16:\", di[\"channeldepth\"][i][[0, 15]],\n          \"| from Shiftby alignment:\", fg.channel_depths(SK, i)[[0, 15]])\nsame = all(np.allclose(di[\"channeldepth\"][i], (c - 8.5) * 100 + (SK[i] - SK[0]) * 3.125) for i in range(29))\nprint(\"channeldepth.mat == (c - 8.5)*100 + (sinkmax - sinkmax(1))*3.125 for all 29:\", same)\nprint(\"SD of the early-sink depth (um): Shiftby alignment\", round(sink[:, 2].std(), 1), \"| channeldepth.mat\", round(sink[:, 3].std(), 1),\n      \"| unaligned\", round(sink[:, 1].std(), 1))\n\"\"\", tags=[\"finding-channeldepth-sign\"])\n\ncode(r\"\"\"\n# Finding: the stored trial averages are not the averages of the trials the file holds.\nr = []\nfor x in X:\n    for c, sc in [(\"fig\", \"fig\"), (\"ground\", \"ground\")]:\n        a = x[\"avg\"][c] - np.nanmean(x[\"avg\"][c][:, t <= 0], 1, keepdims=True)\n        b = x[\"stored\"][sc]\n        ok = fg.snr(x) >= 2\n        r.append(np.corrcoef(a[ok].ravel(), b[ok].ravel())[0, 1])\nr = np.array(r)\nprint(\"correlation of stored and recomputed averages (channels with SNR >= 2), 58 traces: min\",\n      round(r.min(), 3), \"median\", round(np.median(r), 3), \"max\", round(r.max(), 4))\nx9 = X[9]\nprint(x9[\"session\"], \"ch10 figure, -100..500 ms every 60 ms (x 1e6):\")\nprint(\"  mean of file trials:\", np.round(x9[\"avg\"][\"fig\"][9, ::46] * 1e6, 2))\nprint(\"  stored `fig`       :\", np.round(x9[\"stored\"][\"fig\"][9, ::46] * 1e6, 2))\nprint(\"trials in file = len(goodstims) for all 29:\", all(x[\"n_trials\"] == len(x[\"word\"]) for x in X))\n\"\"\", tags=[\"finding-stored-averages\"])\n\ncode(r\"\"\"\n# Finding: the trial data begin 100 ms before onset; the Methods' 200 ms baseline cannot be taken.\nprint(\"first sample of every file (ms):\", sorted(set(np.round([x[\"time\"][0] for x in X], 3))))\nprint(\"pre-stimulus samples:\", int((t <= 0).sum()), \"=\", round(-t[0]), \"ms\")\n\"\"\", tags=[\"finding-baseline-window\"])\n\ncode(r\"\"\"\n# Finding: codes 1, 2, 11 and 12 are not described anywhere.\nfor codes in [(1, 2), (11, 12)]:\n    n = [int(np.isin(x[\"word\"], codes).sum()) for x in X]\n    print(\"codes\", codes, \": trials per penetration\", n)\n\"\"\", tags=[\"finding-undocumented-codes\"])\n\ncode(r\"\"\"\n# Finding: undocumented NaN segments in single trials of single channels.\nnt = np.array([x[\"nan_trials_per_channel\"] for x in X])\nprint(\"trials with any NaN sample, per penetration (max over channels):\", nt.max(1).tolist())\nprint(\"share of trial x channel records with NaNs:\", round(nt.sum() / sum(16 * x[\"n_trials\"] for x in X), 4))\n\"\"\", tags=[\"finding-nan-segments\"])\n\ncode(r\"\"\"\n# Finding: what the dataset lacks for the paper's figures.\nnames = [o[\"name\"] for o in files]\nfor key in [\"RF\", \"receptive\", \"checker\", \"CSD\", \"eye\", \"pupil\", \"behav\", \"touch\"]:\n    print(f\"{key:10s}\", [n for n in names if key.lower() in n.lower()])\n\"\"\", tags=[\"finding-missing-data\"])\n\nmd(r\"\"\"\n**Clock.** The trial tables and the signals share one file and one time vector per penetration.\nTo show that time zero is the stimulus onset, the next cell takes a contrast between conditions\nacross penetrations in 20 ms bins: edge minus background and background minus pre-stimulus. A\nshared offset cannot create the edge contrast, and it must be absent before onset. The same is\nthen done with the condition labels shuffled across trials, which removes it. For the single units\n(their own time vector, in seconds), the population background response is located in time too.\n\"\"\")\n\ncode(r\"\"\"\nedges_ms = np.arange(-100, 301, 20)\nrng = np.random.default_rng(seed_of(\"data-check-clock\"))\ntrue_t, shuf_t, resp_t = [], [], []\nfor lo, hi in zip(edges_ms[:-1], edges_ms[1:]):\n    sel = (t > lo) & (t <= hi)\n    d, ds, rr = [], [], []\n    for x in X:\n        if x[\"n\"][\"edge\"] == 0:\n            continue\n        tc, wd = x[\"trial_curve\"], x[\"word\"]\n        e = np.isin(wd, (9, 10)); g = np.isin(wd, (5, 6))\n        v = np.nanmean(tc[sel], 0)\n        d.append(np.nanmean(v[e]) - np.nanmean(v[g]))\n        perm = rng.permutation(np.where(e | g)[0])\n        ne = e.sum()\n        ds.append(np.nanmean(v[perm[:ne]]) - np.nanmean(v[perm[ne:]]))\n        rr.append(np.nanmean(v[g]))\n    true_t.append(stats.ttest_1samp(d, 0).statistic)\n    shuf_t.append(stats.ttest_1samp(ds, 0).statistic)\n    resp_t.append(stats.ttest_1samp(rr, 0).statistic)\nprint(\"bin (ms)     edge-bg t   shuffled t   background vs 0 t   (21 penetrations)\")\nfor k, lo in enumerate(edges_ms[:-1]):\n    print(f\"{lo:5d}-{lo + 20:<5d} {true_t[k]:10.2f} {shuf_t[k]:11.2f} {resp_t[k]:16.2f}\")\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\nU = []\nfor s in S:\n    U += fg.load_units(s)\nprint(len(U), \"sorted clusters in\", len(S), \"UnitData files\")\nut = None\nfor s in S[:1]:\n    m = fg.loadmat(f\"SUA/UnitData{s}.mat\")\n    first = [u for u in m[\"units\"].ravel() if not isinstance(u, np.ndarray)][0]\n    ut = np.asarray(first.time) * 1000\n    print(\"unit time:\", round(ut[0], 2), \"to\", round(ut[-1], 2), \"ms,\", len(ut), \"bins; spike times (ms) from\",\n          round(float(np.min(first.spiketimes)), 1), \"to\", round(float(np.max(first.spiketimes)), 1))\n    print(\"PSTH values (spikes/s by scale): max\", round(float(np.max(first.PSTH)), 1), \"| unique values\", np.unique(first.PSTH)[:4])\nq = np.array([(u[\"isi\"] < 0.03) and (u[\"evoked\"] > 2) and (u[\"snr\"] > 1.5) for u in U])\nprint(\"clusters passing the Methods' rules (ISI < 3% under 3 ms, evoked > 2 Hz, SNR > 1.5):\", int(q.sum()))\n# The code (SUA_analysis.m) also sets the quality of clusters 363 and 388 to 3 by hand.\nq_code = q.copy(); q_code[[362, 387]] = False\nprint(\"after the code's two hand exclusions (363, 388):\", int(q_code.sum()), \"(paper: 85)\")\nfor k in [362, 387]:\n    print(\"   excluded by hand:\", U[k][\"session\"], \"channel\", U[k][\"channel\"], \"ISI\", round(U[k][\"isi\"], 4),\n          \"evoked\", round(U[k][\"evoked\"], 2), \"SNR\", round(U[k][\"snr\"], 2))\nSU = [u for u, k in zip(U, q_code) if k]\nSU_edge = [u for u in SU if (u[\"word\"] > 8).any()]\nprint(\"single units with the edge (and hole) condition:\", len(SU_edge), \"(paper: 59)\")\nprint(\"single units per mouse:\", {m: sum(fg.mouse_of(u[\"session\"]) == m for u in SU) for m in dict.fromkeys(mice)})\n# timing of the single-unit background response (late minus baseline, early minus baseline)\neb = np.array([np.nanmean(u[\"early\"][np.isin(u[\"word\"], (5, 6))] - u[\"base\"][np.isin(u[\"word\"], (5, 6))]) for u in SU])\nprint(\"single-unit background response 0-80 ms minus baseline: mean\", round(eb.mean(), 2), \"spikes/s, t =\",\n      round(stats.ttest_1samp(eb, 0).statistic, 2))\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Recordings deposited more than once: compare every pair of penetrations.\ncurves = np.array([np.nanmean(x[\"trial_curve\"][:, np.isin(x[\"word\"], (5, 6))], 1) for x in X])\ncc = np.corrcoef(curves)\niu = np.triu_indices(29, 1)\nk = np.argmax(cc[iu])\nprint(\"highest correlation of background MUA curves between two penetrations:\", round(cc[iu][k], 4),\n      S[iu[0][k]], S[iu[1][k]])\nsame_words = [(S[i], S[j]) for i, j in zip(*iu) if len(X[i][\"word\"]) == len(X[j][\"word\"]) and np.array_equal(X[i][\"word\"], X[j][\"word\"])]\nprint(\"pairs with identical trial code sequences:\", same_words)\nident = 0\nfor i, j in combinations(range(len(U)), 2):\n    if U[i][\"session\"] == U[j][\"session\"] and len(U[i][\"late\"]) == len(U[j][\"late\"]) and np.array_equal(U[i][\"late\"], U[j][\"late\"]) and np.array_equal(U[i][\"early\"], U[j][\"early\"]):\n        ident += 1\nprint(\"pairs of sorted clusters with identical trial rates:\", ident)\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n**Checks made.** Counts of penetrations, conditions and single units match the paper (29, 21 with\nedge, 22 with hole; 85 single units and 59 with edge once the code's two hand exclusions are made).\nDepth alignment from `Shiftby.mat` is consistent with the CSD. The edge contrast is absent before\nonset and appears from 40 to 60 ms, and disappears when labels are shuffled, so the trial times\nare consistent with stimulus onset at zero. No recording appears twice. The time vector steps at\n761.7 Hz (458 samples over 600 ms), within 0.2% of the stated 763 Hz. Units of MUA and LFP are not\nstated; all analyses are normalized or use differences.\n\n**Readings of open method details (claims file, O1 to O5).** Primary: channel SNR as the peak of\nthe background response over the SD across trials of the pre-stimulus mean, SNR >= 2 (O2 a);\nnormalization by the maximum of the background response in 0 to 500 ms (O1 a); baseline the 100\nms the files hold; trials as the dataset keeps them (O3: the motion and eye rejection cannot be\nredone, the eye traces are not in the dataset); contacts on a boundary to the deeper layer (O4 a);\nCSD with h = 200 um (O5). Each claim shows the other readings and the authors' code as a variant.\n\"\"\")\n\n# -------------------------------------------------------------------------------- blocked\nmd(r\"\"\"\n## Blocked claims\n\nThe seven behavioural claims (beh-stage1-learning, beh-stage2-no-cost,\nbeh-stage3-no-immediate-transfer, beh-stage3-sessions-to-criterion, beh-size-generalization,\nbeh-position-generalization, beh-phase-generalization) need the touch-screen data recorded at KU\nLeuven; the dataset holds only the V1 recordings (file list above), and the paper says the data\nare available on request. rf-size-and-centering needs the flashed-square mapping or the fitted\nreceptive fields, which the dataset does not hold (the cell tagged `finding-missing-data`).\n\"\"\")\n\n# -------------------------------------------------------------------------------- fig2e\nmd(r\"\"\"\n## fig2e-example-site\n\n> At an example layer 2/3 site, the early response (0 to 80 ms) was similar for figure, ground and\n> edge, while in the late window (80 to 300 ms) the edge response exceeded the figure response,\n> which exceeded the ground response; the hole condition gave a delayed response.\n\nThe site: `ExamplePenetration.m` (the code for Figure 2) loads penetration 10 (Luigi20140206) and\nplots channel 10, titled \"Example Responses at 135 um\" (Figure 2E legend: 135 um). The data are\nthe trials of that file (`ExamplePenData.mat` holds the same trials, checked below). Reading (a):\none-way ANOVA across all trials. Reading (b): repeated measures with trials paired by order; the\ncode draws 66 trials per condition at random (`randsample(..., 66, 0)`), which gives F(3,195), so\nthe draw uses the claim's seed.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig2e-example-site\"\nx = X[9]\nassert x[\"session\"] == \"Luigi20140206\"\nex = fg.loadmat(\"MUA_LFP/ExamplePenData.mat\")[\"condata\"]\nch = 9  # channel 10\nsame = np.allclose(np.nanmean(ex[0][ch], 1), x[\"avg\"][\"fig\"][ch], equal_nan=True)\nprint(\"ExamplePenData figure trials equal the FG file's figure trials (channel 10):\", same)\nprint(\"channel 10 depth: Shiftby alignment\", round(fg.channel_depths(SK, 9)[ch], 1), \"um; channeldepth.mat\",\n      round(di[\"channeldepth\"][9][ch], 1), \"um (legend: 135 um); layer L2/3 either way\")\nwd = x[\"word\"]\nlate = np.nanmean(x[\"mua_trials\"][ch][(t > 80) & (t < 300)], 0)\nearly = np.nanmean(x[\"mua_trials\"][ch][(t > 0) & (t < 80)], 0)\nbase = np.nanmean(x[\"mua_trials\"][ch][t <= 0], 0)\ngrp = {c: np.isin(wd, fg.COND_CODES[c]) for c in fg.CONDS}\nnorm = np.nanmax(np.nanmean(x[\"mua_trials\"][ch][:, grp[\"ground\"]], 1)) - np.nanmean(base[grp[\"ground\"]])\nprint(\"trials per condition:\", {c: int(v.sum()) for c, v in grp.items()})\nprint(\"normalized late means:\", {c: round(float(np.nanmean(late[v] - base[v]) / norm), 3) for c, v in grp.items()})\nprint(\"normalized early means:\", {c: round(float(np.nanmean(early[v] - base[v]) / norm), 3) for c, v in grp.items()})\n\n\ndef example_tests(rng, n_per=66):\n    res = {}\n    # (a) one-way ANOVA across all trials, late window\n    a = fg.oneway_anova([late[grp[c]] for c in [\"fig\", \"ground\", \"edge\", \"hole\"]])\n    res[\"a\"] = a\n    # (b) repeated measures, 66 trials drawn per condition, paired by order\n    Y = np.column_stack([rng.choice(late[grp[c]], n_per, replace=False) for c in [\"fig\", \"ground\", \"edge\", \"hole\"]])\n    res[\"b\"] = fg.rm_anova(Y)\n    res[\"b_post\"] = {pair: stats.ttest_rel(Y[:, i], Y[:, j]) for pair, (i, j) in\n                     {\"fig>ground\": (0, 1), \"edge>fig\": (2, 0)}.items()}\n    res[\"a_post\"] = {pair: stats.ttest_ind(late[grp[p]], late[grp[q]]) for pair, (p, q) in\n                     {\"fig>ground\": (\"fig\", \"ground\"), \"edge>fig\": (\"edge\", \"fig\")}.items()}\n    return res\n\n\nr0 = example_tests(np.random.default_rng(seed_of(CL)))\na = r0[\"a\"]\nprint(f\"(a) one-way ANOVA, late: F({a['df1']},{a['df2']}) = {a['F']:.2f}, p = {a['p']:.2g}\")\nfor k, v in r0[\"a_post\"].items():\n    print(f\"    {k}: t = {v.statistic:.2f}, p x 6 (Bonferroni over 6 pairs) = {min(1, v.pvalue * 6):.2g}\")\nb = r0[\"b\"]\nprint(f\"(b) repeated measures, 66 per condition: F({b['df1']},{b['df2']}) = {b['F']:.2f}, p = {b['p']:.2g} (GG p = {b['p_gg']:.2g})\")\nfor k, v in r0[\"b_post\"].items():\n    print(f\"    {k}: t = {v.statistic:.2f}, p x 6 = {min(1, v.pvalue * 6):.2g}\")\nprint(\"early window, pairwise two-sample t-tests across trials:\")\nearly_p = {}\nfor p_, q_ in [(\"fig\", \"ground\"), (\"edge\", \"ground\"), (\"edge\", \"fig\")]:\n    tt = stats.ttest_ind(early[grp[p_]], early[grp[q_]])\n    early_p[(p_, q_)] = tt.pvalue\n    print(f\"    {p_} vs {q_}: t = {tt.statistic:.2f}, p = {tt.pvalue:.3g}\")\na3 = fg.oneway_anova([early[grp[c]] for c in [\"fig\", \"ground\", \"edge\"]])\nprint(f\"    one-way ANOVA of the three: F({a3['df1']},{a3['df2']}) = {a3['F']:.2f}, p = {a3['p']:.3g}\")\nhole_late = late[grp[\"hole\"]] - base[grp[\"hole\"]]\nhole_early = early[grp[\"hole\"]] - base[grp[\"hole\"]]\nprint(f\"hole: early minus baseline t = {stats.ttest_1samp(hole_early, 0).statistic:.2f}, late minus baseline t = {stats.ttest_1samp(hole_late, 0).statistic:.2f}\")\nprint(\"seed sensitivity of reading (b), seeds +0, +1000 ... +4000:\")\nfor k in range(5):\n    rk = example_tests(np.random.default_rng(seed_of(CL) + 1000 * k))\n    print(f\"    F = {rk['b']['F']:.2f}, p = {rk['b']['p']:.2g}; fig>ground p x 6 = {min(1, rk['b_post']['fig>ground'].pvalue * 6):.2g};\"\n          f\" edge>fig p x 6 = {min(1, rk['b_post']['edge>fig'].pvalue * 6):.2g}\")\n\"\"\", tags=[\"claim:fig2e-example-site\"])\n\nmd(r\"\"\"\n**Result: reproduced.** At channel 10 of penetration Luigi20140206 (L2/3), the late-window ANOVA\nof the four conditions gives p < 0.001 under both designs, and the figure response exceeds the\nground response and the edge response exceeds the figure response at Bonferroni-corrected p < 0.05\nunder both, for all five draws of reading (b). No early comparison of figure, ground and edge\nreaches p < 0.05. The hole response is above baseline in the late window and not in the early one.\nReading (b) gives the paper's degrees of freedom, F(3,195).\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- fig3b\nmd(r\"\"\"\n## fig3b-edge-late and fig3b-figure-late\n\n> fig3b-edge-late: Across penetrations the edge evoked a stronger MUA response than the background\n> in the late window (80 to 300 ms) but not significantly in the early window (0 to 80 ms).\n>\n> fig3b-figure-late: Across penetrations the figure evoked more MUA activity than the background in\n> the late window, with no difference in the early window.\n\nPer penetration, normalized MUA averaged over trials and over channels passing the SNR rule, then\nover each window; paired t-tests across penetrations. Readings: SNR (O2: peak or 0-80 ms mean;\nbackground or pooled conditions), normalization window (O1), channel set (all SNR channels, or\nonly those within -400 to 300 um), trial averages recomputed from the file's trials or the file's\nstored averages, and the authors' code (stored averages, stored `sr` > 3 with its gap rule, the\n481-row depth grid, rows -400 to 350 um, normalization by the maximum of the background over all\ntime).\n\"\"\")\n\ncode(r\"\"\"\nREADINGS = {\n    \"primary (SNR peak, background; norm 0-500; all SNR channels; file trials)\": dict(),\n    \"SNR 0-80 ms mean (O2 b)\": dict(snr_reading=\"early\"),\n    \"SNR on pooled conditions\": dict(snr_cond=\"pooled\"),\n    \"norm 0-300 ms (O1 b)\": dict(norm=\"300\"),\n    \"channels within -400..300 um only\": dict(span=True),\n    \"stored averages\": dict(source=\"stored\"),\n}\n\n\ndef pen_windows(snr_reading=\"peak\", snr_cond=\"ground\", norm=\"500\", source=\"trials\", span=False):\n    out = []\n    for i, x in enumerate(X):\n        ok = fg.snr(x, snr_reading, snr_cond) >= 2\n        if span:\n            d = fg.channel_depths(SK, i)\n            ok &= (d >= -400) & (d <= 300)\n        nm = fg.normalized(x, norm, source)\n        r = {\"nch\": int(ok.sum())}\n        for c in nm:\n            r[c] = (np.nanmean(fg.window_mean(nm[c][ok], t, fg.EARLY)) if ok.any() else np.nan,\n                    np.nanmean(fg.window_mean(nm[c][ok], t, fg.LATE)) if ok.any() else np.nan)\n        out.append(r)\n    return out\n\n\ndef code_pen_windows():\n    # MUA_LFP_analysis.m: stored averages / max over time of the stored background, channels with\n    # sr > 3 minus the last good channel before a gap, 481-row grid, rows -400..350 um.\n    out = []\n    for i, x in enumerate(X):\n        keep = fg.code_channel_mask(x[\"sr\"])\n        W, dep = fg.code_interp(SK, i)\n        rows = fg.code_rows_mask(dep, \"all\")\n        mx = np.nanmax(x[\"stored\"][\"ground\"], 1)\n        r = {\"nch\": int(keep.sum())}\n        for c, sc in [(\"fig\", \"fig\"), (\"ground\", \"ground\"), (\"edge\", \"edge\"), (\"hole\", \"grey\")]:\n            v = x[\"stored\"][sc] / mx[:, None]\n            if not np.isfinite(v).any():\n                continue\n            v = np.where(keep[:, None], v, np.nan)\n            R = fg.apply_interp(W, v)[rows]\n            r[c] = (np.nanmean(fg.window_mean(R, t, fg.EARLY)), np.nanmean(fg.window_mean(R, t, fg.LATE)))\n        out.append(r)\n    return out\n\n\ndef fig3b_tests(res):\n    out = {}\n    for c in [\"fig\", \"edge\"]:\n        idx = [i for i, r in enumerate(res) if c in r and np.isfinite(r[c][0]) and np.isfinite(r[\"ground\"][0])]\n        for k, wn in enumerate([\"early\", \"late\"]):\n            a = np.array([res[i][c][k] for i in idx]); b = np.array([res[i][\"ground\"][k] for i in idx])\n            tt = stats.ttest_rel(a, b)\n            out[(c, wn)] = (len(idx), tt.statistic, tt.pvalue, float(np.mean(a - b)))\n    return out\n\n\nPEN = {name: pen_windows(**kw) for name, kw in READINGS.items()}\nPEN[\"authors' code\"] = code_pen_windows()\nFIG3B = {name: fig3b_tests(res) for name, res in PEN.items()}\n\"\"\")\n\ncode(r\"\"\"\nprint(\"figure vs background (paper: early t(28) = 1.5, p = 0.144; late t(28) = 5.55, p < 0.001)\")\nfor name, r in FIG3B.items():\n    e, l = r[(\"fig\", \"early\")], r[(\"fig\", \"late\")]\n    print(f\"  {name:75s} n={e[0]:2d} channels/pen {np.median([p['nch'] for p in PEN[name]]):4.0f} | early t={e[1]:5.2f} p={e[2]:.3g} diff={e[3]:.3f} | late t={l[1]:5.2f} p={l[2]:.2g} diff={l[3]:.3f}\")\nprint(\"per mouse, primary reading, late figure minus background (mean, n):\")\nres = PEN[list(READINGS)[0]]\nfor m in dict.fromkeys(mice):\n    d = [res[i][\"fig\"][1] - res[i][\"ground\"][1] for i in range(29) if mice[i] == m]\n    print(f\"   {m:9s} {np.mean(d):.3f} (n={len(d)}, {sum(v > 0 for v in d)} positive)\")\n\"\"\", tags=[\"claim:fig3b-figure-late\"])\n\ncode(r\"\"\"\nprint(\"edge vs background (paper: early t(20) = 2.01, p = 0.058; late t(20) = 13.7, p < 0.001)\")\nfor name, r in FIG3B.items():\n    e, l = r[(\"edge\", \"early\")], r[(\"edge\", \"late\")]\n    print(f\"  {name:75s} n={e[0]:2d} | early t={e[1]:5.2f} p={e[2]:.3g} diff={e[3]:.3f} | late t={l[1]:5.2f} p={l[2]:.2g} diff={l[3]:.3f}\")\nprint(\"per mouse, primary reading, late edge minus background (mean, n):\")\nfor m in dict.fromkeys(mice):\n    d = [res[i][\"edge\"][1] - res[i][\"ground\"][1] for i in range(29) if mice[i] == m and \"edge\" in res[i]]\n    if d:\n        print(f\"   {m:9s} {np.mean(d):.3f} (n={len(d)}, {sum(v > 0 for v in d)} positive)\")\n\"\"\", tags=[\"claim:fig3b-edge-late\"])\n\nmd(r\"\"\"\n**Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced.** Under\nevery reading that keeps channels, the figure and the edge evoke more activity than the\nbackground in the late window at p < 0.001. In the early window both differences are also\nsignificant (p < 0.05) under every such reading, including the authors' code, where the paper\nreports none. The 0-80 ms SNR reading (O2 b) keeps almost no channel and cannot be applied.\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- d'\nmd(r\"\"\"\n## fig3e-dprime\n\n> In the late window, MUA sites discriminated edge from background with a mean d' of 0.79 and\n> figure centre from background with a mean d' of 0.31.\n\nPer MUA site (channel) passing the SNR rule, single-trial mean MUA in 80 to 300 ms, d' with the\npooled SD read two ways. Site sets: edge over the 21 edge penetrations and figure over all 29\n(criterion), and the 21 four-condition penetrations for both (variant). Variant from the authors'\ncode: d' computed per layer of each penetration on the trial signal averaged over the layer's rows\nof the 481-row grid (`MUA_LFP_analysis.m`, \"Figure 3E. calculate d' at different depths\").\n\"\"\")\n\ncode(r\"\"\"\ndef site_dprimes(fn, snr_kw=dict()):\n    de, df_all, df21 = [], [], []\n    for i, x in enumerate(X):\n        ok = fg.snr(x, **snr_kw) >= 2\n        wd, L = x[\"word\"], x[\"win_trial\"][\"late\"]\n        for ch in np.where(ok)[0]:\n            g = L[ch, np.isin(wd, (5, 6))]\n            f = fn(L[ch, np.isin(wd, (3, 4))], g)\n            df_all.append(f)\n            if x[\"n\"][\"edge\"] > 0:\n                de.append(fn(L[ch, np.isin(wd, (9, 10))], g)); df21.append(f)\n    return np.array(de), np.array(df_all), np.array(df21)\n\n\nprint(\"expected: edge 0.79 (0.711 to 0.869), figure 0.31 (0.279 to 0.341)\")\nfor name, fn in [(\"(a) sqrt((s1^2+s2^2)/2)\", fg.dprime_eq), (\"(b) weighted pooled SD\", fg.dprime_weighted)]:\n    for sk_name, kw in [(\"SNR primary\", {}), (\"SNR pooled\", {\"snr_cond\": \"pooled\"})]:\n        de, dfa, df21 = site_dprimes(fn, kw)\n        print(f\"  {name:26s} {sk_name:12s} edge {de.mean():.3f} (n={len(de)}, range {de.min():.2f} to {de.max():.2f}) | \"\n              f\"figure all 29 {dfa.mean():.3f} (n={len(dfa)}) | figure 21 {df21.mean():.3f} (n={len(df21)})\")\n\n# the authors' code: d' per layer and penetration\ndpe, dpf = [], []\nfor i, x in enumerate(X):\n    keep = fg.code_channel_mask(x[\"sr\"])\n    W, dep = fg.code_interp(SK, i)\n    L = np.where(keep[:, None], x[\"win_trial\"][\"late\"], np.nan)\n    R = fg.apply_interp(W, L)\n    wd = x[\"word\"]\n    for ln in fg.CODE_LAYERS:\n        v = np.nanmean(R[fg.code_rows_mask(dep, ln)], 0)\n        if not np.isfinite(v).any():\n            continue\n        g = v[np.isin(wd, (5, 6))]\n        dpf.append(fg.dprime_eq(v[np.isin(wd, (3, 4))], g))\n        if x[\"n\"][\"edge\"] > 0:\n            dpe.append(fg.dprime_eq(v[np.isin(wd, (9, 10))], g))\nprint(f\"  authors' code, per layer and penetration: edge {np.nanmean(dpe):.3f} (n={len(dpe)}), figure {np.nanmean(dpf):.3f} (n={len(dpf)})\")\nde, dfa, _ = site_dprimes(fg.dprime_eq)\nprint(\"per mouse, reading (a), mean site d' edge / figure:\")\nsite_mouse = [mice[i] for i, x in enumerate(X) for ch in np.where(fg.snr(x) >= 2)[0]]\nsite_mouse_e = [mice[i] for i, x in enumerate(X) if x[\"n\"][\"edge\"] > 0 for ch in np.where(fg.snr(x) >= 2)[0]]\nfor m in dict.fromkeys(mice):\n    e = de[np.array(site_mouse_e) == m] if m in site_mouse_e else []\n    f = dfa[np.array(site_mouse) == m]\n    print(f\"   {m:9s} edge {np.mean(e) if len(e) else float('nan'):.3f} (n={len(e)}) figure {f.mean():.3f} (n={len(f)})\")\n\"\"\", tags=[\"claim:fig3e-dprime\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Per MUA site, the mean late-window d' is 0.65 for edge against\nbackground and 0.24 for figure against background under both pooled-SD readings and both SNR\nreadings, below the tolerances (0.711 to 0.869, 0.279 to 0.341); the 21-penetration figure set\ngives 0.15. The authors' code computes d' on layer averages of each penetration, not on sites,\nand that gives 0.76 and 0.29, inside both tolerances.\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- latency\nmd(r\"\"\"\n## latency-visual-before-modulation and latency-edge-equals-figure\n\n> The visual response began at 52 ms, significantly earlier than the extra activity at the edge\n> (70 ms) and the figure-ground modulation (72 ms).\n>\n> The latency of the extra activity at the edge did not differ significantly from that of the\n> figure-ground modulation at the figure centre.\n\nThe fitted function is that of ref. 12, as deposited in `Matlab/latencyfit4AM.m` (two Gaussians\nplus a cumulative Gaussian, its limits and starting values; latency where the fit first reaches\n33% of its maximum), on -50 to 300 ms as in `MUA_LFP_analysis.m`. The population curves are the\nmeans over penetrations of the normalized MUA over SNR channels: background (visual response),\nedge minus background and figure minus background. The paper used 20 penetrations \"with the\nrelevant stimulus conditions\"; 21 have all four conditions and the twentieth cannot be told, so\nthe 21 are used (variant: all 29 for the visual and figure curves, as the code's bootstrap\naverages over all penetrations with NaN for missing edge). Bootstrap with the claim's seed,\n(a) resampling penetrations (as the code does) or (b) resampling trials within penetrations;\n1000 resamples. p for \"earlier\" is the fraction of resamples in which the order reverses; for\nthe edge against the figure, twice the smaller tail.\n\"\"\")\n\ncode(r\"\"\"\nTT = (t >= -50) & (t <= 300)\nTS = t[TT] / 1000\nCUR = {c: np.array([np.nanmean(x[\"trial_curve\"][:, np.isin(x[\"word\"], fg.COND_CODES[c])], 1) if x[\"n\"][c] > 0\n                    else np.full(len(t), np.nan) for x in X]) for c in fg.CONDS}\nP21 = np.array([i for i, x in enumerate(X) if x[\"n\"][\"edge\"] > 0])\n\n\ndef three_lat(curves, idx):\n    vis = np.nanmean(curves[\"ground\"][idx], 0)[TT]\n    egm = np.nanmean(curves[\"edge\"][idx] - curves[\"ground\"][idx], 0)[TT]\n    fgm = np.nanmean(curves[\"fig\"][idx] - curves[\"ground\"][idx], 0)[TT]\n    return np.array([fg.latency_fit(vis, TS, 1)[0], fg.latency_fit(egm, TS, 2)[0], fg.latency_fit(fgm, TS, 2)[0]])\n\n\ndef boot_pen(rng, idx, n):\n    return np.array([three_lat(CUR, rng.choice(idx, len(idx))) for _ in range(n)])\n\n\ndef boot_trials(rng, idx, n):\n    out = []\n    for _ in range(n):\n        cur = {c: np.full((29, len(t)), np.nan) for c in [\"ground\", \"edge\", \"fig\"]}\n        for i in idx:\n            x = X[i]\n            for c in cur:\n                tr = np.where(np.isin(x[\"word\"], fg.COND_CODES[c]))[0]\n                if len(tr):\n                    cur[c][i] = np.nanmean(x[\"trial_curve\"][:, rng.choice(tr, len(tr))], 1)\n        out.append(three_lat(cur, idx))\n    return np.array(out)\n\n\ndef boot_summary(B):\n    ci = np.nanpercentile(B, [2.5, 97.5], 0)\n    p_e = np.mean(B[:, 0] >= B[:, 1]); p_f = np.mean(B[:, 0] >= B[:, 2])\n    d = B[:, 1] - B[:, 2]\n    p_ef = min(1.0, 2 * min(np.mean(d <= 0), np.mean(d >= 0)))\n    return ci, p_e, p_f, p_ef, np.nanpercentile(d, [2.5, 97.5]), int(np.isnan(B).any(1).sum())\n\n\nLAT = {\"21 penetrations\": three_lat(CUR, P21), \"all 29 (visual, figure)\": three_lat(CUR, np.arange(29))}\nfor k, v in LAT.items():\n    print(f\"latencies, {k}: visual {v[0]:.1f} ms, edge {v[1]:.1f} ms, figure {v[2]:.1f} ms (paper 52, 70, 72)\")\nCL = \"latency-visual-before-modulation\"\nBOOT = {}\nt1 = time.time()\nfor k in range(5):\n    sd = seed_of(CL) + 1000 * k\n    BOOT[(\"pen\", k)] = boot_pen(np.random.default_rng(sd), P21, 1000)\n    BOOT[(\"trial\", k)] = boot_trials(np.random.default_rng(sd + 1), P21, 1000)\nprint(\"bootstraps done in\", round(time.time() - t1), \"s\")\n\"\"\")\n\ncode(r\"\"\"\nprint(\"expected: visual 52 (46.8 to 57.2), edge 70 (63 to 77), figure 72 (64.8 to 79.2); p < 0.01 for both differences\")\nfor unit in [\"pen\", \"trial\"]:\n    for k in range(5):\n        ci, p_e, p_f, p_ef, dci, nbad = boot_summary(BOOT[(unit, k)])\n        print(f\"  resample {unit:5s} seed +{1000 * k:4d}: 95% CI visual {ci[0, 0]:.1f}-{ci[1, 0]:.1f}, edge {ci[0, 1]:.1f}-{ci[1, 1]:.1f}, \"\n              f\"figure {ci[0, 2]:.1f}-{ci[1, 2]:.1f} | p(visual >= edge) = {p_e:.3f}, p(visual >= figure) = {p_f:.3f} | failed fits {nbad}\")\n\"\"\", tags=[\"claim:latency-visual-before-modulation\"])\n\nmd(r\"\"\"\n**Result: reproduced.** With the 21 four-condition penetrations the fitted latencies are 53.6 ms\nfor the visual response, 70.7 ms for edge minus background and 74.6 ms for figure minus\nbackground, all within tolerance, and the visual response precedes both modulations in every\nresample (p < 0.01) under both resampling units and all five seeds.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nfor unit in [\"pen\", \"trial\"]:\n    for k in range(5):\n        ci, p_e, p_f, p_ef, dci, nbad = boot_summary(BOOT[(unit, k)])\n        print(f\"  resample {unit:5s} seed +{1000 * k:4d}: edge minus figure latency {LAT['21 penetrations'][1] - LAT['21 penetrations'][2]:.1f} ms, \"\n              f\"95% CI {dci[0]:.1f} to {dci[1]:.1f}, two-sided p = {p_ef:.3f}\")\n\"\"\", tags=[\"claim:latency-edge-equals-figure\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The edge modulation leads the figure modulation by 3.9 ms; the bootstrap\ndoes not separate them (two-sided p >= 0.05 under both resampling units and all five seeds).\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- hole MUA\nmd(r\"\"\"\n## fig3a-hole-delayed-response\n\n> Across penetrations the grey hole, which put no stimulus in the RF, evoked a significant delayed\n> MUA response, with a timing comparable to the figure-ground modulation.\n\nPenetration-level normalized MUA as for Figure 3B, the 22 hole penetrations. Readings of what the\npaired test compares: (a) late hole response against the pre-stimulus baseline (the code's\n`ttest(Index(4, 5, :))` on baseline-subtracted data), (b) late against early, (c) late hole\nagainst late background. Timing: the latency fit (peak 2, the modulation limits, as the response\nis delayed; peak 1 as variant) of the population hole response against that of figure minus\nbackground over the same 22 penetrations, bootstrap over penetrations with the claim's seed.\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig3a-hole-delayed-response\"\nfor name, res in PEN.items():\n    idx = [i for i, r in enumerate(res) if \"hole\" in r and np.isfinite(r[\"hole\"][1])]\n    h = np.array([res[i][\"hole\"] for i in idx]); g = np.array([res[i][\"ground\"] for i in idx])\n    ta = stats.ttest_1samp(h[:, 1], 0); tb = stats.ttest_rel(h[:, 1], h[:, 0]); tc = stats.ttest_rel(h[:, 1], g[:, 1])\n    print(f\"{name:75s} n={len(idx)} | (a) late vs 0 t={ta.statistic:.2f} p={ta.pvalue:.2g} | (b) late vs early t={tb.statistic:.2f} p={tb.pvalue:.2g} | (c) vs background t={tc.statistic:.2f} p={tc.pvalue:.2g}\")\nP22 = np.array([i for i, x in enumerate(X) if x[\"n\"][\"hole\"] > 0])\n\n\ndef hole_lat(idx, peak=2):\n    h = np.nanmean(CUR[\"hole\"][idx], 0)[TT]\n    f = np.nanmean(CUR[\"fig\"][idx] - CUR[\"ground\"][idx], 0)[TT]\n    return fg.latency_fit(h, TS, peak)[0], fg.latency_fit(f, TS, 2)[0]\n\n\nhl = hole_lat(P22); hl1 = hole_lat(P22, 1)\nprint(f\"latency over 22 penetrations: hole {hl[0]:.1f} ms (peak-1 limits {hl1[0]:.1f}), figure minus background {hl[1]:.1f} ms\")\nprint(\"mean normalized hole response by 20 ms bins, 0 to 300 ms:\", np.round([np.nanmean(np.nanmean(CUR['hole'][P22], 0)[(t > a) & (t <= a + 20)]) for a in range(0, 300, 20)], 3))\nfor k in range(5):\n    rng = np.random.default_rng(seed_of(CL) + 1000 * k)\n    B = np.array([hole_lat(rng.choice(P22, len(P22))) for _ in range(1000)])\n    d = B[:, 0] - B[:, 1]\n    p = min(1.0, 2 * min(np.mean(d <= 0), np.mean(d >= 0)))\n    print(f\"  seed +{1000 * k}: hole minus figure-ground latency 95% CI {np.nanpercentile(d, 2.5):.1f} to {np.nanpercentile(d, 97.5):.1f} ms, two-sided p = {p:.3f}\")\nprint(\"per mouse, primary reading, late hole response (mean):\")\nres = PEN[list(READINGS)[0]]\nfor m in dict.fromkeys(mice):\n    d = [res[i][\"hole\"][1] for i in range(29) if mice[i] == m and \"hole\" in res[i]]\n    if d:\n        print(f\"   {m:9s} {np.mean(d):.3f} (n={len(d)}, {sum(v > 0 for v in d)} positive)\")\n\"\"\", tags=[\"claim:fig3a-hole-delayed-response\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Over the 22 hole penetrations the late hole response is above baseline\n(reading a) at p < 0.001 under every reading that keeps channels, and above the early hole response\n(reading b) at p < 0.001 under most of them. Under reading (c) the hole response is below the\nbackground response, as expected for a stimulus that leaves the RF empty. The hole response\nstarts later than the figure-ground modulation by the fit, but the bootstrap does not separate\nthe two latencies under any of the five seeds.\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- SUA\nmd(r\"\"\"\n## fig4ab-single-units and fig4cd-single-unit-hole\n\n> fig4ab: Single units responded alike to figure and ground in the early window, the edge slightly\n> more than the ground early; in the late window both edge and figure evoked more activity than the\n> ground.\n>\n> fig4cd: The hole stimulus gave no early increase in single-unit firing but a delayed response,\n> significant in 25 of 59 units and at the population level.\n\nUnits: the clusters passing the Methods' rules, computed as `SUA_analysis.m` does, minus the two\nit excludes by hand (85 units, 59 with the edge and hole conditions). Per unit, mean firing rate\nover trials in each window; paired t-tests across units. For the hole: readings (a) late against\nbaseline (the code's per-unit `ttest` on late minus baseline, and its population test), (b) late\nagainst early, (c) late hole against late background; units counted when their test gives\np < 0.05 with a positive difference.\n\"\"\")\n\ncode(r\"\"\"\ndef rate(u, codes, win):\n    return np.nanmean(u[win][np.isin(u[\"word\"], codes)])\n\n\ndef su_tests(units, units_e):\n    out = {}\n    for name, us, a, w in [(\"figure vs ground, early\", units, (3, 4), \"early\"), (\"edge vs ground, early\", units_e, (9, 10), \"early\"),\n                           (\"edge vs ground, late\", units_e, (9, 10), \"late\"), (\"figure vs ground, late\", units, (3, 4), \"late\")]:\n        x1 = np.array([rate(u, a, w) for u in us]); x2 = np.array([rate(u, (5, 6), w) for u in us])\n        out[name] = (len(us), stats.ttest_rel(x1, x2), x1.mean(), x2.mean())\n    return out\n\n\nprint(\"paper: fig/ground early t(84) = 1.2, p = 0.25; edge early t(58) = 2.1, p = 0.04; edge late t(58) = 5.6; fig late t(84) = 5.0\")\nSU_all = [u for u, k in zip(U, q) if k]\nSU_all_e = [u for u in SU_all if (u[\"word\"] > 8).any()]\nfor label, (us, ue) in {\"85 units (code's selection)\": (SU, SU_edge), \"without the two hand exclusions\": (SU_all, SU_all_e)}.items():\n    print(label)\n    for name, (n, tt, m1, m2) in su_tests(us, ue).items():\n        print(f\"   {name:24s} n={n} t={tt.statistic:.2f} p={tt.pvalue:.2g} means {m1:.2f} vs {m2:.2f} spikes/s\")\nprint(\"per mouse (85 units), late figure minus ground, spikes/s:\")\nfor m in dict.fromkeys(mice):\n    d = [rate(u, (3, 4), \"late\") - rate(u, (5, 6), \"late\") for u in SU if fg.mouse_of(u[\"session\"]) == m]\n    print(f\"   {m:9s} {np.mean(d):.2f} (n={len(d)}, {sum(v > 0 for v in d)} positive)\")\n\"\"\", tags=[\"claim:fig4ab-single-units\"])\n\nmd(r\"\"\"\n**Result: reproduced.** With the 85 units, figure and ground do not differ in the early window\n(t(84) = 1.17, p = 0.25), the edge exceeds the ground early (t(58) = 2.13, p = 0.037), and in the\nlate window both the edge (t(58) = 5.61) and the figure (t(84) = 5.02) exceed the ground at\np < 0.001, the paper's values to the first decimal.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\ndef hole_counts(units, reading):\n    cnt, diffs, diffs_e = 0, [], []\n    for u in units:\n        wd = u[\"word\"]; h = np.isin(wd, (7, 8)); g = np.isin(wd, (5, 6))\n        if reading == \"a\":\n            d = u[\"late\"][h] - u[\"base\"][h]; de = u[\"early\"][h] - u[\"base\"][h]\n            p = stats.ttest_1samp(d, 0).pvalue; dm, dem = d.mean(), de.mean()\n        elif reading == \"b\":\n            p = stats.ttest_rel(u[\"late\"][h], u[\"early\"][h]).pvalue\n            dm = (u[\"late\"][h] - u[\"early\"][h]).mean(); dem = (u[\"early\"][h] - u[\"base\"][h]).mean()\n        else:\n            p = stats.ttest_ind(u[\"late\"][h], u[\"late\"][g]).pvalue\n            dm = u[\"late\"][h].mean() - u[\"late\"][g].mean(); dem = u[\"early\"][h].mean() - u[\"early\"][g].mean()\n        cnt += (p < 0.05) and dm > 0\n        diffs.append(dm); diffs_e.append(dem)\n    return cnt, stats.ttest_1samp(diffs, 0), stats.ttest_1samp(diffs_e, 0), np.mean(diffs), np.mean(diffs_e)\n\n\nprint(\"expected: 25 of 59 units (22.5 to 27.5), population p < 0.001, no significant early increase\")\nfor label, us in {\"59 units (code's selection)\": SU_edge, \"60 units, no hand exclusions\": SU_all_e}.items():\n    for rd, desc in [(\"a\", \"late vs baseline\"), (\"b\", \"late vs early\"), (\"c\", \"late hole vs late ground\")]:\n        cnt, tp, te, dm, dem = hole_counts(us, rd)\n        print(f\"  {label:30s} ({rd}) {desc:26s}: {cnt} of {len(us)} units; population t={tp.statistic:.2f} p={tp.pvalue:.2g} (mean {dm:.2f}/s);\"\n              f\" early comparison t={te.statistic:.2f} p={te.pvalue:.2g} (mean {dem:.2f}/s)\")\n\"\"\", tags=[\"claim:fig4cd-single-unit-hole\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under reading (a), late hole firing against baseline, 24 of 59 units are\nsignificant (tolerance 22.5 to 27.5), the population test gives t(58) = 3.92, p < 0.001, and the\nearly hole response is not above baseline (p = 0.17). Readings (b) and (c) do not match: (b)\ngives 15 units and p = 0.004, and under (c) the hole response is below the background response.\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- laminar\nmd(r\"\"\"\n## Laminar profiles: fig5a-sustained-deep, fig5b-laminar-figure-ground, fig5b-laminar-edge, fig5a-laminar-hole\n\nPer penetration and layer (L2/3 100 to 300 um, L4 0 to 100, L5 -200 to 0, L6 -400 to -200;\nMethods), the mean over SNR channels of the normalized response in the window. One-way repeated\nmeasures ANOVA on layer with the Greenhouse-Geisser correction, Bonferroni-corrected paired post\nhoc tests (six pairs). A penetration with no SNR channel in a layer: keep all channels of the layer\n(reading 1) or drop the penetration (reading 2). Contacts on a boundary: deeper layer (O4 a) or\nshallower (O4 b). Variant: the authors' code, which fills a missing layer value with the mean over\npenetrations of that layer to keep every penetration (`MUA_LFP_analysis.m`, the `sustab` tables).\n\"\"\")\n\ncode(r\"\"\"\nLN = list(fg.LAYERS)\n\n\ndef layer_table(cond, minus=\"ground\", win=fg.LATE, boundary=\"deeper\", missing=\"keep\", norm=\"500\"):\n    rows, used = [], []\n    for i, x in enumerate(X):\n        nm = fg.normalized(x, norm)\n        if cond not in nm:\n            continue\n        ok = fg.snr(x) >= 2\n        lay = np.array([fg.layer_of(v, boundary) for v in fg.channel_depths(SK, i)], dtype=object)\n        v = fg.window_mean(nm[cond] - (nm[minus] if minus else 0), t, win)\n        r = []\n        for ln in LN:\n            sel = (lay == ln) & ok\n            if not sel.any():\n                sel = (lay == ln) if missing == \"keep\" else np.zeros(16, bool)\n            r.append(np.nanmean(v[sel]) if sel.any() else np.nan)\n        rows.append(r); used.append(i)\n    return np.array(rows), used\n\n\ndef code_layer_table(cond, minus=\"ground\", win=fg.LATE, pens=None):\n    rows = []\n    for i, x in enumerate(X):\n        if pens is not None and i not in pens:\n            continue\n        keep = fg.code_channel_mask(x[\"sr\"])\n        W, dep = fg.code_interp(SK, i)\n        mx = np.nanmax(x[\"stored\"][\"ground\"], 1)\n        sc = {\"fig\": \"fig\", \"ground\": \"ground\", \"edge\": \"edge\", \"hole\": \"grey\"}\n        v = x[\"stored\"][sc[cond]] / mx[:, None] - (x[\"stored\"][sc[minus]] / mx[:, None] if minus else 0)\n        R = fg.apply_interp(W, np.where(keep[:, None], v, np.nan))\n        rows.append([np.nanmean(fg.window_mean(R[fg.code_rows_mask(dep, ln)], t, win)) for ln in LN])\n    Y = np.array(rows)\n    for j in range(4):  # the code fills missing values with the column mean\n        Y[np.isnan(Y[:, j]), j] = np.nanmean(Y[:, j])\n    return Y\n\n\ndef layer_report(Y, label):\n    n0 = len(Y); Y = Y[np.isfinite(Y).all(1)]\n    a = fg.rm_anova(Y)\n    post = {}\n    for i, j in combinations(range(4), 2):\n        tt = stats.ttest_rel(Y[:, i], Y[:, j]); post[(LN[i], LN[j])] = (tt.statistic, min(1.0, tt.pvalue * 6))\n    print(f\"{label:42s} n={len(Y)}/{n0} F({a['df1_gg']:.2f},{a['df2_gg']:.1f}) = {a['F']:.2f}, GG p = {a['p_gg']:.2g} (eps {a['eps']:.2f}; uncorrected p = {a['p']:.2g})\")\n    print(\"      means\", dict(zip(LN, np.round(Y.mean(0), 3))))\n    print(\"      Bonferroni p:\", \"; \".join(f\"{p[0]}-{p[1]} t={v[0]:.2f} p={v[1]:.2g}\" for p, v in post.items()))\n    return a, post\n\"\"\")\n\ncode(r\"\"\"\n# Background response by layer: late-window size, late/early ratio, onset latency\nres = {}\nfor ln in LN:\n    vals = []\n    for i, x in enumerate(X):\n        nm = fg.normalized(x); ok = fg.snr(x) >= 2\n        lay = np.array([fg.layer_of(v) for v in fg.channel_depths(SK, i)], dtype=object)\n        sel = (lay == ln) & ok\n        if sel.any():\n            vals.append(np.nanmean(nm[\"ground\"][sel], 0))\n    res[ln] = np.array(vals)\nprint(\"layer  n   late(80-300)  early(0-80)  late/early  onset latency (fit, ms)\")\nonsets = {}\nfor ln in LN:\n    c = np.nanmean(res[ln], 0)\n    late, early = fg.window_mean(c, t, fg.LATE), fg.window_mean(c, t, fg.EARLY)\n    onsets[ln] = fg.latency_fit(c[TT], TS, 1)[0]\n    print(f\"{ln:5s} {len(res[ln]):3d}  {late:10.3f}  {early:10.3f}  {late / early:9.2f}  {onsets[ln]:8.1f}\")\nper_pen = {ln: np.array([fg.window_mean(v, t, fg.LATE) for v in res[ln]]) for ln in LN}\nprint(\"late response per penetration, mean (SD):\", {ln: (round(v.mean(), 3), round(v.std(), 3)) for ln, v in per_pen.items()})\nprint(\"onset spread across layers:\", round(max(onsets.values()) - min(onsets.values()), 1), \"ms (bound chosen in the criterion: 10 ms)\")\nYb, _ = layer_table(\"ground\", minus=None)\nprint(\"late background by layer, repeated measures (descriptive):\")\nlayer_report(Yb, \"background, late\")\n\"\"\", tags=[\"claim:fig5a-sustained-deep\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** In the population average the late background response is\nlargest in L6 and larger in L5 and L6 than in L2/3, and the onsets fall within a few ms of each\nother. The late-to-early ratio, however, is not lower in L2/3 than in L5 and L6 (see the table), so\npart (b) of the criterion fails.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nprint(\"paper: F(1.36, 38.1) = 6.4, p = 0.009; L5 < L2/3 p = 0.017, L5 < L4 p = 0.025\")\nFG5 = {}\nfor b in [\"deeper\", \"shallower\"]:\n    for mi in [\"keep\", \"drop\"]:\n        Y, _ = layer_table(\"fig\", boundary=b, missing=mi)\n        FG5[(b, mi)] = layer_report(Y, f\"boundary {b}, missing {mi}\")\nY, _ = layer_table(\"fig\", norm=\"300\")\nlayer_report(Y, \"normalization 0-300 ms\")\nlayer_report(code_layer_table(\"fig\"), \"authors' code (29, mean-filled)\")\n\"\"\", tags=[\"claim:fig5b-laminar-figure-ground\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The figure-ground modulation differs across layers (GG-corrected\np < 0.05 under every reading), smaller in L5 and L6 than in L2/3 and L4, but the Bonferroni\npost hoc tests of L5 against L2/3 and against L4 do not both reach p < 0.05 under any reading.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nprint(\"paper: F(1.76, 35.3) = 27.3, p < 0.001; L2/3 and L4 > L5 and L6 (all p < 0.001); L6 < L5 (p < 0.01)\")\nfor b in [\"deeper\", \"shallower\"]:\n    for mi in [\"keep\", \"drop\"]:\n        Y, _ = layer_table(\"edge\", boundary=b, missing=mi)\n        layer_report(Y, f\"boundary {b}, missing {mi}\")\nlayer_report(code_layer_table(\"edge\", pens=list(P21)), \"authors' code (21, mean-filled)\")\n\"\"\", tags=[\"claim:fig5b-laminar-edge\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The edge-ground modulation differs across layers at p < 0.001\nand is stronger in L2/3 and L4 than in L5 and L6, but not every one of the four comparisons\nreaches p < 0.001 after correction, and L6 is not weaker than L5 (p > 0.05).\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nprint(\"paper: F(1, 21) = 8.7, p < 0.01; L2/3 lower than each other layer (all p < 0.05)\")\nfor win_name, win in [(\"80-300 ms (a)\", fg.LATE), (\"0-300 ms (b)\", (0.0, 300.0))]:\n    for b in [\"deeper\", \"shallower\"]:\n        for mi in [\"keep\", \"drop\"]:\n            Y, _ = layer_table(\"hole\", minus=None, win=win, boundary=b, missing=mi)\n            a, post = layer_report(Y, f\"{win_name}, boundary {b}, missing {mi}\")\n            lb = stats.f.sf(a[\"F\"], 1, len(Y) - 1)\n            print(f\"      lower-bound corrected F(1,{len(Y) - 1}) p = {lb:.2g}\")\nlayer_report(code_layer_table(\"hole\", minus=None, pens=list(P22)), \"authors' code (22, mean-filled)\")\n\"\"\", tags=[\"claim:fig5a-laminar-hole\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Over the 22 hole penetrations the delayed hole response differs across\nlayers (p < 0.01 with the Greenhouse-Geisser and the lower-bound corrections) and is weaker in\nL2/3 than in each other layer at Bonferroni-corrected p < 0.05, under both windows and all\nreadings.\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- CSD\nmd(r\"\"\"\n## CSD: fig6a-csd-feedforward, fig6b-figure-sink-l23, fig6d-hole-csd\n\nCSD from each penetration's trial-averaged LFP (O5: h = 200 um; variant h = 100 um, which the\ncode's Figure 6 uses: `justCSD(..., 32)` on the 481-row grid, 32 rows = 100 um), interpolated\nonto a 25 um depth grid from -400 to 300 um, 0 to 300 ms. Sinks are negative. Cluster-based\npermutation tests across penetrations (ref. 12's method, `Matlab/clusterCSDstat.m`): t-tests at\nevery point, clusters of p < 0.05 summed |t|, the largest cluster statistic under random sign\nflips of each penetration's map as the null (1000 permutations, the claim's seed). Readings: each\ncondition's CSD against zero, or against its own pre-stimulus CSD (claims fig6a). Differences\n(figure minus background, edge minus background) are paired tests. The code's own permutation\n(shuffling the labels of pooled penetrations, with minimum cluster sizes of 12 and 600 points on\nits finer grid) is not repeated here; sign flipping is the standard permutation for these designs.\n\"\"\")\n\ncode(r\"\"\"\nTW = (t > 0) & (t < 300)\nTC = t[TW]\nGRID = fg.CSD_GRID\n\n\ndef stack(cond, h=200, base=None, pens=None):\n    arr = []\n    for i, x in enumerate(X):\n        if pens is not None and i not in pens:\n            continue\n        if cond not in x[\"lfp_avg\"]:\n            arr.append(None); continue\n        arr.append(fg.pen_csd(x[\"lfp_avg\"][cond], fg.channel_depths(SK, i), h, baseline=base, time=t)[:, TW])\n    return arr\n\n\ndef onset(sig, sign, lo, hi):\n    rows = (GRID > lo) & (GRID <= hi)\n    m = (sig[rows] == sign).any(0)\n    return float(TC[np.argmax(m)]) if m.any() else None\n\n\nCSD = {}\nfor h in [200, 100]:\n    for base in [None, \"pre\"]:\n        CSD[(h, base)] = {c: stack(c, h, base) for c in fg.CONDS}\nprint(\"penetrations with a CSD value at every grid depth (h = 200):\",\n      sum(np.isfinite(a).all() for a in CSD[(200, None)][\"ground\"]), \"of 29; at -400 and 300 um the outer contacts limit the CSD\")\n\n\ndef run_cluster(cond, minus, key, seed):\n    A = CSD[key][cond]\n    idx = [i for i in range(29) if A[i] is not None and (minus is None or CSD[key][minus][i] is not None)]\n    a = np.stack([A[i] for i in idx], 2)\n    b = np.stack([CSD[key][minus][i] for i in idx], 2) if minus else None\n    return fg.cluster_test(a, b, 1000, np.random.default_rng(seed)) + (a if b is None else a - b,)\n\"\"\")\n\ncode(r\"\"\"\nCL = \"fig6a-csd-feedforward\"\nprint(\"onset (ms) of the first significant sink in each layer, background CSD\")\nfor key in CSD:\n    for k in range(5):\n        tm, sig, crit, n, _ = run_cluster(\"ground\", None, key, seed_of(CL) + 1000 * k)\n        ons = {ln: onset(sig, -1, lo, hi) for ln, (lo, hi) in fg.LAYERS.items()}\n        print(f\"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} crit={crit:.0f} | \" + \", \".join(f\"{ln} {v}\" if v is None else f\"{ln} {v:.1f}\" for ln, v in ons.items()))\ntm, sig, crit, n, d = run_cluster(\"ground\", None, (200, None), seed_of(CL))\nprint(\"mean background CSD (h = 200), depth x 20 ms bins from 0 ms; negative = sink (values x 1e3):\")\nm = np.nanmean(d, 2)\nfor r, dep in enumerate(GRID):\n    if dep % 50 == 0:\n        print(f\"  {dep:6.0f} um \" + \" \".join(f\"{np.nanmean(m[r, (TC > a) & (TC <= a + 20)]) * 1e3:6.2f}\" for a in range(0, 200, 20)))\n\"\"\", tags=[\"claim:fig6a-csd-feedforward\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The first significant sink of the background CSD appears in L2/3 and L4\n(about 46 ms), and a significant sink follows in L5 a few ms later, under both CSD spacings, both\nbaselines and all five seeds.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nCL = \"fig6b-figure-sink-l23\"\nprint(\"figure minus background and edge minus background: onsets (ms) of significant sink in L2/3 and source in L5\")\nFGMAP = {}\nfor key in CSD:\n    for k in range(5):\n        tm, sig, crit, n, d = run_cluster(\"fig\", \"ground\", key, seed_of(CL) + 1000 * k)\n        if k == 0:\n            FGMAP[key] = np.nanmean(d, 2)\n        s23, s5 = onset(sig, -1, 100, 300), onset(sig, 1, -200, 0)\n        tm2, sig2, crit2, n2, _ = run_cluster(\"edge\", \"ground\", key, seed_of(CL) + 1 + 1000 * k)\n        e23, e5 = onset(sig2, -1, 100, 300), onset(sig2, 1, -200, 0)\n        print(f\"  h={key[0]} baseline={key[1]} seed +{1000 * k}: figure (n={n}) sink L2/3 {s23}, source L5 {s5} | edge (n={n2}) sink L2/3 {e23}, source L5 {e5}\")\n\"\"\", tags=[\"claim:fig6b-figure-sink-l23\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The figure-minus-background CSD has a significant sink in L2/3 from about\n75 ms, inside the 50 to 100 ms window, with a significant source in L5 from about 76 to 88 ms; the\nedge-minus-background CSD has its L2/3 sink from about 65 ms. This holds under both spacings,\nboth baselines and all five seeds.\n\"\"\", tags=[\"conclusion\"])\n\ncode(r\"\"\"\nCL = \"fig6d-hole-csd\"\nfor key in CSD:\n    for k in range(5):\n        tm, sig, crit, n, d = run_cluster(\"hole\", None, key, seed_of(CL) + 1000 * k)\n        ons = {ln: onset(sig, -1, lo, hi) for ln, (lo, hi) in fg.LAYERS.items()}\n        first = min((v, ln) for ln, v in ons.items() if v is not None)\n        # lower edge of the significant sink that reaches L2/3, over time\n        from scipy.ndimage import label as _lab\n        lab, nl = _lab(sig == -1)\n        l23 = (GRID > 100) & (GRID <= 300)\n        ids = set(lab[l23][lab[l23] > 0].tolist())\n        trail = []\n        for j in ids:\n            cl = lab == j\n            cols = np.where(cl.any(0))[0]\n            trail += [(TC[c], GRID[cl[:, c]].min()) for c in cols]\n        trail = sorted(trail)\n        if trail:\n            tt_, low = np.array(trail).T\n            k0 = np.where(tt_ >= ons[\"L2/3\"])[0][0]\n            later = low[k0:]\n            slope = np.polyfit(tt_[k0:], later, 1)[0] if len(later) > 2 else np.nan\n            desc = f\"L2/3 sink lower edge at onset {low[k0]:.0f} um, deepest later {later.min():.0f} um, slope {slope:.2f} um/ms\"\n        else:\n            desc = \"no significant sink in L2/3\"\n        r = np.nan\n        if ons[\"L2/3\"] is not None:\n            sel = TC >= ons[\"L2/3\"]\n            hm = np.nanmean(d, 2)[:, sel]; fm = FGMAP[key][:, sel]\n            ok = np.isfinite(hm) & np.isfinite(fm)\n            r = np.corrcoef(hm[ok], fm[ok])[0, 1]\n        print(f\"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} first sink {first[1]} {first[0]:.1f} ms | \"\n              + \", \".join(f\"{ln} {v}\" if v is None else f\"{ln} {v:.1f}\" for ln, v in ons.items()) + f\" | {desc} | r with figure-background map {r:.2f}\")\n\"\"\", tags=[\"claim:fig6d-hole-csd\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The earliest significant sink of the hole CSD is in L5 (about 56 to 59\nms), a significant sink follows in L2/3 (about 89 ms), and the lower edge of that sink moves down\nover time. The hole CSD after the L2/3 sink onset is positively correlated with the\nfigure-minus-background CSD (r printed above).\n\"\"\", tags=[\"conclusion\"])\n\n# -------------------------------------------------------------------------------- summary\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| beh-stage1-learning, beh-stage2-no-cost, beh-stage3-no-immediate-transfer, beh-stage3-sessions-to-criterion, beh-size-generalization, beh-position-generalization, beh-phase-generalization | blocked (`data_missing`) |\n| rf-size-and-centering | blocked (`data_missing`) |\n| fig2e-example-site | reproduced |\n| fig3b-figure-late | partially reproduced |\n| fig3b-edge-late | partially reproduced |\n| fig3e-dprime | not reproduced |\n| fig3a-hole-delayed-response | reproduced |\n| latency-visual-before-modulation | reproduced |\n| latency-edge-equals-figure | reproduced |\n| fig4ab-single-units | reproduced |\n| fig4cd-single-unit-hole | reproduced |\n| fig5a-sustained-deep | partially reproduced |\n| fig5b-laminar-figure-ground | partially reproduced |\n| fig5b-laminar-edge | partially reproduced |\n| fig5a-laminar-hole | reproduced |\n| fig6a-csd-feedforward | reproduced |\n| fig6b-figure-sink-l23 | reproduced |\n| fig6d-hole-csd | reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The motion and eye-movement trial rejection cannot\nbe redone (no eye traces); the files' trials are used. The baseline is the 100 ms before onset the\nfiles hold, not 200 ms. Depths come from the stored alignment (`Shiftby.mat`), as the checkerboard\nCSD is not deposited. The latency analysis uses 21 penetrations where the paper used 20. Where the\npaper leaves a detail open, the readings of the claims file are all run, and the authors' code is\nshown as a variant.\n\n**What was found about the dataset.** `channeldepth.mat` applies the depth alignment with the\nwrong sign; the stored trial averages are not the averages of the stored trials; the per-trial data\nstart 100 ms before onset; codes 1, 2, 11 and 12 are undocumented; single trials of single channels\nhold undocumented NaN segments; the receptive field mapping, checkerboard CSD, eye traces and\nbehaviour are not deposited. The code applies an SNR threshold of 3 (the Methods say 2), computes\nd' on layer averages, uses a 100 um CSD spacing in Figure 6 (Methods 200 um), and excludes two\nsingle units by hand.\n\"\"\", tags=[\"summary\"])\n\ncode(r\"\"\"\nprint(\"notebook runtime\", round((time.time() - T0) / 60, 1), \"min; peak memory\", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), \"GB\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[1])\nprint(\"written\", len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/build.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python $TMPDIR/build.py reproduce_schnabel_2018.ipynb && sed 's/, 1000)/, 30)/g; s/range(1000)/range(30)/g; s/1000, np.random/30, np.random/g' reproduce_schnabel_2018.ipynb > $TMPDIR/dev.ipynb && grep -c "30)" $TMPDIR/dev.ipynb; cp fg.py $TMPDIR/; cd $TMPDIR && time python -m jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
written 64 cells
3

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.093s
user	0m0.084s
sys	0m0.012s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR && cat > runnb.py <<'EOF'
import sys, time, nbformat
from nbclient import NotebookClient
nb=nbformat.read(sys.argv[1],4); t=time.time()
c=NotebookClient(nb, timeout=4000, kernel_name='python3', resources={'metadata':{'path':sys.argv[3] if len(sys.argv)>3 else '.'}}, allow_errors=True)
c.execute(); nbformat.write(nb, sys.argv[2]); print('elapsed', time.time()-t)
for i,cell in enumerate(nb.cells):
    if cell.cell_type=='code':
        for o in cell.get('outputs',[]):
            if o.output_type=='error': print('ERROR in cell', i, o.ename, o.evalue)
EOF
time python runnb.py dev.ipynb dev_out.ipynb $TMPDIR 2>&1 | tail -20
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
elapsed 231.75785279273987
ERROR in cell 28 TypeError snr() got an unexpected keyword argument 'snr_cond'

real	3m52.279s
user	1m37.988s
sys	0m1.927s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; sed -i 's/("SNR pooled", {"snr_cond": "pooled"})/("SNR pooled", {"cond": "pooled"})/' $TMPDIR/build.py; cd $TMPDIR; cat > shownb.py <<'EOF'
import sys, nbformat
nb=nbformat.read(sys.argv[1],4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print(f'===== cell {i} {tags}')
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
        elif 'data' in o and 'text/plain' in o['data']: print(o['data']['text/plain'][:2000])
EOF
python shownb.py dev_out.ipynb | head -230
```

```
===== cell 1 []
82 objects in the dataset; 1.24 GB
  ExamplePenetration.m                                                         7929  2025-01-23T04:05:20
  Licence (CCBY).pdf                                                         127919  2025-01-23T04:05:20
  MUA_LFP                                                                         0  2025-02-27T08:52:09
  MUA_LFP/BootstrappedCSD.mat                                                 29717  2025-01-23T04:05:20
  MUA_LFP/CSDAcrossTrials.m                                                    4204  2025-01-23T04:05:20
  MUA_LFP/ExamplePenData.mat                                               21355061  2025-01-23T04:05:42
  MUA_LFP/Shiftby.mat                                                          1320  2025-01-23T04:05:28
  MUA_LFP/Usedchannelswithdepth.m                                               875  2025-01-23T04:05:29
  MUA_LFP/alignCSDs.m                                                          3001  2025-01-23T04:05:29
  MUA_LFP/channeldepth.mat                                                     1332  2025-01-23T04:05:29
  MUA_LFP_analysis.m                                                          51770  2025-01-23T04:05:20
  Matlab                                                                          0  2025-02-27T08:52:09
  Matlab/clusterCSDstat.m                                                      8448  2025-01-23T04:05:30
  Matlab/clusterCSDstatoneSide.m                                               8502  2025-01-23T04:05:30
  Matlab/dprime.m                                                               104  2025-01-23T04:05:30
  Matlab/justCSD.m                                                              601  2025-01-23T04:05:30
  Matlab/latencyfit4AM.m                                                       6001  2025-01-23T04:05:30
  Matlab/testSUResponse.m                                                       626  2025-01-23T04:05:30
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python - <<'EOF'
import pickle, numpy as np, os, sys; sys.path.insert(0,'.')
import fg
U=pickle.load(open(os.environ['TMPDIR']+'/units.pkl','rb'))
from itertools import combinations
pairs=[(i,j) for i,j in combinations(range(len(U)),2) if U[i]['session']==U[j]['session'] and np.array_equal(U[i]['late'],U[j]['late']) and np.array_equal(U[i]['early'],U[j]['early'])]
print(len(pairs))
for i,j in pairs[:30]:
    print(i+1,j+1,U[i]['session'],U[i]['channel'],U[i]['index'],U[j]['channel'],U[j]['index'], 'sum late', U[i]['late'].sum(), 'isi', U[i]['isi'], U[j]['isi'], 'snr', round(U[i]['snr'],2), round(U[j]['snr'],2))
EOF
```

```
28
83 91 Douwe20130501 3 1 6 1 sum late 0.0 isi 0.0 0.0 snr inf inf
83 93 Douwe20130501 3 1 7 1 sum late 0.0 isi 0.0 0.0 snr inf inf
83 96 Douwe20130501 3 1 9 1 sum late 0.0 isi 0.0 0.0 snr inf inf
83 98 Douwe20130501 3 1 10 1 sum late 0.0 isi 0.0 0.0 snr inf inf
83 100 Douwe20130501 3 1 11 1 sum late 0.0 isi 0.0 0.0 snr inf inf
91 93 Douwe20130501 6 1 7 1 sum late 0.0 isi 0.0 0.0 snr inf inf
91 96 Douwe20130501 6 1 9 1 sum late 0.0 isi 0.0 0.0 snr inf inf
91 98 Douwe20130501 6 1 10 1 sum late 0.0 isi 0.0 0.0 snr inf inf
91 100 Douwe20130501 6 1 11 1 sum late 0.0 isi 0.0 0.0 snr inf inf
93 96 Douwe20130501 7 1 9 1 sum late 0.0 isi 0.0 0.0 snr inf inf
93 98 Douwe20130501 7 1 10 1 sum late 0.0 isi 0.0 0.0 snr inf inf
93 100 Douwe20130501 7 1 11 1 sum late 0.0 isi 0.0 0.0 snr inf inf
96 98 Douwe20130501 9 1 10 1 sum late 0.0 isi 0.0 0.0 snr inf inf
96 100 Douwe20130501 9 1 11 1 sum late 0.0 isi 0.0 0.0 snr inf inf
97 99 Douwe20130501 9 2 10 2 sum late 4248.305860633629 isi 0.14311534669733816 0.14311534669733816 snr 4.06 4.06
97 101 Douwe20130501 9 2 11 2 sum late 4248.305860633629 isi 0.14311534669733816 0.14311534669733816 snr 4.06 4.06
98 100 Douwe20130501 10 1 11 1 sum late 0.0 isi 0.0 0.0 snr inf inf
99 101 Douwe20130501 10 2 11 2 sum late 4248.305860633629 isi 0.14311534669733816 0.14311534669733816 snr 4.06 4.06
102 106 Douwe20130502 6 1 8 1 sum late 0.0 isi nan 0.0 snr 1.33 inf
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
s=s.replace('''CUR = {c: np.array([np.nanmean(x["trial_curve"][:, np.isin(x["word"], fg.COND_CODES[c])], 1) if x["n"][c] > 0
                    else np.full(len(t), np.nan) for x in X]) for c in fg.CONDS}''','''NORM = [fg.normalized(x) for x in X]
OK = [fg.snr(x) >= 2 for x in X]
CUR = {c: np.array([np.nanmean(nm[c][ok], 0) if c in nm else np.full(len(t), np.nan) for nm, ok in zip(NORM, OK)])
       for c in fg.CONDS}''')
old_a=s.index('ident = 0\nfor i, j in combinations')
old_b=s.index('print("pairs of sorted clusters with identical trial rates:", ident)\n')+len('print("pairs of sorted clusters with identical trial rates:", ident)\n')
s=s[:old_a]+s[old_b:]
s=s.replace('''md(r"""
**Checks made.**''','''code(r"""
# Finding: identical sorted clusters filed under several channels of one penetration.
dup = []
for i, j in combinations(range(len(U)), 2):
    a, b = U[i], U[j]
    if a["session"] == b["session"] and a["late"].sum() > 0 and np.array_equal(a["late"], b["late"]) and np.array_equal(a["early"], b["early"]):
        dup.append((i, j))
for i, j in dup:
    print(f"clusters {i + 1} and {j + 1}: {U[i]['session']} channel {U[i]['channel']} #{U[i]['index']} = channel {U[j]['channel']} #{U[j]['index']};"
          f" late-window rate sum {U[i]['late'].sum():.1f}; ISI<3ms share {U[i]['isi']:.3f}; single unit: {q_code[i] or q_code[j]}")
empty = sum(u["late"].sum() == 0 and u["early"].sum() == 0 for u in U)
print("non-empty duplicate pairs:", len(dup), "| clusters with no spikes in 0-300 ms:", empty)
""", tags=["finding-duplicate-clusters"])

md(r"""
**Checks made.**''')
s=s.replace('''    print(f"    {k}: t = {v.statistic:.2f}, p x 6 = {min(1, v.pvalue * 6):.2g}")
print("early window''','''    print(f"    {k}: t = {v.statistic:.2f}, p = {v.pvalue:.2g}, p x 6 = {min(1, v.pvalue * 6):.2g}")
print("early window''')
s=s.replace('''    print(f"    {k}: t = {v.statistic:.2f}, p x 6 (Bonferroni over 6 pairs) = {min(1, v.pvalue * 6):.2g}")''','''    print(f"    {k}: t = {v.statistic:.2f}, p = {v.pvalue:.2g}, p x 6 (Bonferroni over 6 pairs) = {min(1, v.pvalue * 6):.2g}")''')
open(p,'w').write(s)
EOF
grep -n "No recording appears twice" build.py
```

```
306:are consistent with stimulus onset at zero. No recording appears twice. The time vector steps at
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
s=s.replace("are consistent with stimulus onset at zero. No recording appears twice. The time vector steps at","are consistent with stimulus onset at zero. No penetration appears twice (highest correlation\nbetween two penetrations' background curves above; no identical trial sequences), but a few\nsorted clusters are filed under two or three channels (finding above). The time vector steps at")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python $TMPDIR/build.py reproduce_schnabel_2018.ipynb && sed 's/, 1000)/, 30)/g; s/range(1000)/range(30)/g; s/1000, np.random/30, np.random/g' reproduce_schnabel_2018.ipynb > $TMPDIR/dev.ipynb; cp fg.py $TMPDIR/; cd $TMPDIR; python runnb.py dev.ipynb dev_out.ipynb $TMPDIR 2>&1 | grep -v WARN | tail; python shownb.py dev_out.ipynb | sed -n '/cell 17 /,$p' | grep -v "^  resample" | head -300
```

```
written 65 cells
elapsed 223.00597858428955
===== cell 17 ['finding-duplicate-clusters']
clusters 97 and 99: Douwe20130501 channel 9 #2 = channel 10 #2; late-window rate sum 4248.3; ISI<3ms share 0.143; single unit: False
clusters 97 and 101: Douwe20130501 channel 9 #2 = channel 11 #2; late-window rate sum 4248.3; ISI<3ms share 0.143; single unit: False
clusters 99 and 101: Douwe20130501 channel 10 #2 = channel 11 #2; late-window rate sum 4248.3; ISI<3ms share 0.143; single unit: False
clusters 184 and 185: Luigi20140205 channel 12 #1 = channel 13 #1; late-window rate sum 5657.1; ISI<3ms share 0.113; single unit: False
clusters 569 and 571: Napoleon20140130 channel 8 #1 = channel 9 #1; late-window rate sum 1.8; ISI<3ms share nan; single unit: False
clusters 569 and 581: Napoleon20140130 channel 8 #1 = channel 14 #1; late-window rate sum 1.8; ISI<3ms share nan; single unit: False
clusters 571 and 581: Napoleon20140130 channel 9 #1 = channel 14 #1; late-window rate sum 1.8; ISI<3ms share nan; single unit: False
non-empty duplicate pairs: 7 | clusters with no spikes in 0-300 ms: 21

===== cell 21 ['claim:fig2e-example-site']
ExamplePenData figure trials equal the FG file's figure trials (channel 10): True
channel 10 depth: Shiftby alignment 165.6 um; channeldepth.mat 134.4 um (legend: 135 um); layer L2/3 either way
trials per condition: {'fig': 66, 'ground': 66, 'edge': 69, 'hole': 77}
normalized late means: {'fig': 0.071, 'ground': -0.024, 'edge': 0.21, 'hole': 0.104}
normalized early means: {'fig': 0.164, 'ground': 0.155, 'edge': 0.232, 'hole': -0.005}
(a) one-way ANOVA, late: F(3,274) = 21.05, p = 2.7e-12
    fig>ground: t = 2.21, p = 0.029, p x 6 (Bonferroni over 6 pairs) = 0.17
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python shownb.py dev_out.ipynb | sed -n '/cell 56 /,$p' | head -120; date -u
```

```
===== cell 56 []
penetrations with a CSD value at every grid depth (h = 200): 27 of 29; at -400 and 300 um the outer contacts limit the CSD

===== cell 57 ['claim:fig6a-csd-feedforward']
onset (ms) of the first significant sink in each layer, background CSD
  h=200 baseline=None seed +0: n=29 crit=739 | L2/3 45.7, L4 45.7, L5 47.0, L6 72.0
  h=200 baseline=None seed +1000: n=29 crit=881 | L2/3 45.7, L4 45.7, L5 47.0, L6 72.0
  h=200 baseline=None seed +2000: n=29 crit=1084 | L2/3 45.7, L4 45.7, L5 47.0, L6 72.0

  h=200 baseline=None seed +3000: n=29 crit=1207 | L2/3 45.7, L4 45.7, L5 47.0, L6 72.0
  h=200 baseline=None seed +4000: n=29 crit=1012 | L2/3 45.7, L4 45.7, L5 47.0, L6 72.0
  h=200 baseline=pre seed +0: n=29 crit=967 | L2/3 47.0, L4 47.0, L5 49.7, L6 72.0
  h=200 baseline=pre seed +1000: n=29 crit=883 | L2/3 47.0, L4 47.0, L5 49.7, L6 72.0

  h=200 baseline=pre seed +2000: n=29 crit=1003 | L2/3 47.0, L4 47.0, L5 49.7, L6 72.0
  h=200 baseline=pre seed +3000: n=29 crit=1281 | L2/3 47.0, L4 47.0, L5 49.7, L6 72.0
  h=200 baseline=pre seed +4000: n=29 crit=843 | L2/3 47.0, L4 47.0, L5 49.7, L6 72.0
  h=100 baseline=None seed +0: n=29 crit=475 | L2/3 45.7, L4 45.7, L5 60.2, L6 72.0

  h=100 baseline=None seed +1000: n=29 crit=709 | L2/3 45.7, L4 45.7, L5 60.2, L6 72.0
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
s=s.replace('BOOT[("pen", k)] = boot_pen(np.random.default_rng(sd), P21, 1000)','BOOT[("pen", k)] = boot_pen(np.random.default_rng(sd), P21, 500)')
s=s.replace('BOOT[("trial", k)] = boot_trials(np.random.default_rng(sd + 1), P21, 1000)','BOOT[("trial", k)] = boot_trials(np.random.default_rng(sd + 1), P21, 500)')
s=s.replace('B = np.array([hole_lat(rng.choice(P22, len(P22))) for _ in range(1000)])','B = np.array([hole_lat(rng.choice(P22, len(P22))) for _ in range(500)])')
s=s.replace("(b) resampling trials within penetrations;\n1000 resamples.","(b) resampling trials within penetrations;\n500 resamples per seed (a standard choice).")
s=s.replace("background over the same 22 penetrations, bootstrap over penetrations with the claim's seed.","background over the same 22 penetrations, bootstrap over penetrations with the claim's seed\n(500 resamples).")
s=s.replace('''        print(f"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} crit={crit:.0f} | " + ", ".join(f"{ln} {v}" if v is None else f"{ln} {v:.1f}" for ln, v in ons.items()))''','''        m = np.nanmean(_, 2)
        peak = {}
        for ln, (lo, hi) in fg.LAYERS.items():
            rows = (GRID > lo) & (GRID <= hi)
            mm = np.where(sig[rows] == -1, m[rows], np.nan)
            peak[ln] = float(TC[np.nanargmin(np.nanmin(mm, 0))]) if np.isfinite(mm).any() else None
        print(f"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} crit={crit:.0f} | onset " + ", ".join(f"{ln} {v}" if v is None else f"{ln} {v:.1f}" for ln, v in ons.items())
              + " | strongest sink at " + ", ".join(f"{ln} {v}" if v is None else f"{ln} {v:.1f}" for ln, v in peak.items()))''')
s=s.replace('tm, sig, crit, n, _ = run_cluster("ground", None, key, seed_of(CL) + 1000 * k)','tm, sig, crit, n, _ = run_cluster("ground", None, key, seed_of(CL) + 1000 * k)\n        _ = _ if _.ndim == 3 else _')
s=s.replace('''        print(f"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} first sink {first[1]} {first[0]:.1f} ms | "''','''        cent = []
        for a0 in range(int(ons["L2/3"] // 20 * 20) if ons["L2/3"] else 80, 220, 20):
            cols = (TC > a0) & (TC <= a0 + 20)
            pts = (sig[:, cols] == -1) & ((GRID > -200) & (GRID <= 300))[:, None]
            cent.append(f"{a0}-{a0 + 20}: {GRID[np.where(pts)[0]].mean():.0f}" if pts.any() else f"{a0}-{a0 + 20}: none")
        print(f"  h={key[0]} baseline={key[1]} seed +{1000 * k}: n={n} first sink {first[1]} {first[0]:.1f} ms | "''')
s=s.replace('''+ f" | {desc} | r with figure-background map {r:.2f}")''','''+ f" | {desc} | r with figure-background map {r:.2f}")
        if k == 0:
            print("      mean depth (um) of significant sink points between -200 and 300 um, by 20 ms bin:", "; ".join(cent))''')
open(p,'w').write(s)
EOF
grep -n "_ = _ if" build.py
```

```
1072:        _ = _ if _.ndim == 3 else _
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
s=s.replace('tm, sig, crit, n, _ = run_cluster("ground", None, key, seed_of(CL) + 1000 * k)\n        _ = _ if _.ndim == 3 else _','tm, sig, crit, n, dmap = run_cluster("ground", None, key, seed_of(CL) + 1000 * k)')
s=s.replace("        m = np.nanmean(_, 2)\n        peak = {}","        m = np.nanmean(dmap, 2)\n        peak = {}")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate; cd entries/schnabel-2018; python $TMPDIR/build.py reproduce_schnabel_2018.ipynb && sed 's/, 500)/, 20)/g; s/range(500)/range(20)/g; s/1000, np.random/20, np.random/g' reproduce_schnabel_2018.ipynb > $TMPDIR/dev.ipynb; cp fg.py $TMPDIR/; cd $TMPDIR; python runnb.py dev.ipynb dev_out.ipynb $TMPDIR 2>&1 | grep -v WARN | tail -3; python shownb.py dev_out.ipynb | sed -n '/cell 57 /,/cell 59/p' | head -8; python shownb.py dev_out.ipynb | sed -n '/cell 61 /,$p' | head -6
```

```
written 65 cells
elapsed 198.10546731948853
===== cell 57 ['claim:fig6a-csd-feedforward']
onset (ms) of the first significant sink in each layer, background CSD
  h=200 baseline=None seed +0: n=29 crit=951 | onset L2/3 45.7, L4 45.7, L5 47.0, L6 72.0 | strongest sink at L2/3 62.8, L4 62.8, L5 86.4, L6 86.4
  h=200 baseline=None seed +1000: n=29 crit=662 | onset L2/3 45.7, L4 45.7, L5 47.0, L6 72.0 | strongest sink at L2/3 62.8, L4 62.8, L5 86.4, L6 86.4
  h=200 baseline=None seed +2000: n=29 crit=1268 | onset L2/3 45.7, L4 45.7, L5 47.0, L6 72.0 | strongest sink at L2/3 62.8, L4 62.8, L5 86.4, L6 86.4
  h=200 baseline=None seed +3000: n=29 crit=1200 | onset L2/3 45.7, L4 45.7, L5 47.0, L6 72.0 | strongest sink at L2/3 62.8, L4 62.8, L5 86.4, L6 86.4
  h=200 baseline=None seed +4000: n=29 crit=491 | onset L2/3 45.7, L4 45.7, L5 47.0, L6 72.0 | strongest sink at L2/3 62.8, L4 62.8, L5 86.4, L6 86.4

===== cell 61 ['claim:fig6d-hole-csd']
  h=200 baseline=None seed +0: n=22 first sink L5 56.2 ms | L2/3 89.1, L4 85.1, L5 56.2, L6 60.2 | L2/3 sink lower edge at onset -200 um, deepest later -400 um, slope 1.32 um/ms | r with figure-background map 0.54
      mean depth (um) of significant sink points between -200 and 300 um, by 20 ms bin: 80-100: 34; 100-120: 146; 120-140: -26; 140-160: -101; 160-180: -133; 180-200: -168; 200-220: none
  h=200 baseline=None seed +1000: n=22 first sink L5 56.2 ms | L2/3 89.1, L4 85.1, L5 56.2, L6 60.2 | L2/3 sink lower edge at onset -200 um, deepest later -400 um, slope 1.32 um/ms | r with figure-background map 0.54
  h=200 baseline=None seed +2000: n=22 first sink L5 56.2 ms | L2/3 89.1, L4 85.1, L5 56.2, L6 60.2 | L2/3 sink lower edge at onset -200 um, deepest later -400 um, slope 1.32 um/ms | r with figure-background map 0.54
  h=200 baseline=None seed +3000: n=22 first sink L5 56.2 ms | L2/3 89.1, L4 85.1, L5 56.2, L6 60.2 | L2/3 sink lower edge at onset -200 um, deepest later -400 um, slope 1.32 um/ms | r with figure-background map 0.5
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cp entries/schnabel-2018/reproduce_schnabel_2018.ipynb full.ipynb; time python runnb.py full.ipynb full_out.ipynb $TMPDIR 2>&1 | grep -v WARN | tail -3
```

```
elapsed 1309.0137910842896

real	21m49.328s
user	19m34.629s
sys	0m2.347s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python shownb.py full_out.ipynb | sed -n '/cell 21 /,/cell 25/p;/cell 32 /,/cell 39/p;/cell 57 /,/cell 58/p;/cell 64 /,$p' | grep -v "^$"; date -u
```

```
<persisted-output>
Output too large (47.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/bxdmvnr3k.txt

Preview (first 2KB):
===== cell 21 ['claim:fig2e-example-site']
ExamplePenData figure trials equal the FG file's figure trials (channel 10): True
channel 10 depth: Shiftby alignment 165.6 um; channeldepth.mat 134.4 um (legend: 135 um); layer L2/3 either way
trials per condition: {'fig': 66, 'ground': 66, 'edge': 69, 'hole': 77}
normalized late means: {'fig': 0.071, 'ground': -0.024, 'edge': 0.21, 'hole': 0.104}
normalized early means: {'fig': 0.164, 'ground': 0.155, 'edge': 0.232, 'hole': -0.005}
(a) one-way ANOVA, late: F(3,274) = 21.05, p = 2.7e-12
    fig>ground: t = 2.21, p = 0.029, p x 6 (Bonferroni over 6 pairs) = 0.17
    edge>fig: t = 4.95, p = 2.2e-06, p x 6 (Bonferroni over 6 pairs) = 1.3e-05
(b) repeated measures, 66 per condition: F(3,195) = 18.51, p = 1.3e-10 (GG p = 1.2e-09)
    fig>ground: t = 2.17, p = 0.034, p x 6 = 0.2
    edge>fig: t = 4.81, p = 9.2e-06, p x 6 = 5.5e-05
early window, pairwise two-sample t-tests across trials:
    fig vs ground: t = -0.85, p = 0.398
    edge vs ground: t = 1.76, p = 0.0807
    edge vs fig: t = 2.67, p = 0.00862
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python shownb.py full_out.ipynb > full.txt; sed -n '/cell 33 /,/cell 39/p' full.txt | grep -v "^$" | cut -c1-260; sed -n '/cell 64 /,$p' full.txt; grep -n "cell 57" -A 4 full.txt | cut -c1-250
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a681206-39b7-4472-8264-cbf0dabf5877/tool-results/b5y7wn7e9.txt

Preview (first 2KB):
===== cell 33 ['claim:latency-visual-before-modulation']
expected: visual 52 (46.8 to 57.2), edge 70 (63 to 77), figure 72 (64.8 to 79.2); p < 0.01 for both differences
  resample pen   seed +   0: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 67.4-86.4 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample pen   seed +1000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample pen   seed +2000: 95% CI visual 52.3-54.9, edge 66.7-74.0, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample pen   seed +3000: 95% CI visual 52.3-54.9, edge 68.1-74.0, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample pen   seed +4000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-85.8 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample trial seed +   0: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample trial seed +1000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 69.4-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample trial seed +2000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 70.7-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample trial seed +3000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 68.1-86.4 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
  resample trial seed +4000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 69.4-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/cell 35 /,/cell 39/p' full.txt | grep -v "^$" | grep -v "^  primary\|^SNR\|^norm\|^channels\|^stored\|^authors" | cut -c1-200; sed -n '/cell 64 /,$p' full.txt
```

```
===== cell 35 ['claim:latency-edge-equals-figure']
  resample pen   seed +   0: edge minus figure latency -3.9 ms, 95% CI -14.4 to 2.6, two-sided p = 0.280
  resample pen   seed +1000: edge minus figure latency -3.9 ms, 95% CI -13.1 to 2.6, two-sided p = 0.284
  resample pen   seed +2000: edge minus figure latency -3.9 ms, 95% CI -15.1 to 2.6, two-sided p = 0.332
  resample pen   seed +3000: edge minus figure latency -3.9 ms, 95% CI -14.4 to 2.6, two-sided p = 0.340
  resample pen   seed +4000: edge minus figure latency -3.9 ms, 95% CI -14.4 to 2.6, two-sided p = 0.320
  resample trial seed +   0: edge minus figure latency -3.9 ms, 95% CI -13.1 to 1.3, two-sided p = 0.164
  resample trial seed +1000: edge minus figure latency -3.9 ms, 95% CI -14.4 to 1.3, two-sided p = 0.176
  resample trial seed +2000: edge minus figure latency -3.9 ms, 95% CI -14.4 to 1.3, two-sided p = 0.124
  resample trial seed +3000: edge minus figure latency -3.9 ms, 95% CI -15.8 to 2.6, two-sided p = 0.180
  resample trial seed +4000: edge minus figure latency -3.9 ms, 95% CI -14.4 to 1.3, two-sided p = 0.140
===== cell 38 ['claim:fig3a-hole-delayed-response']
primary (SNR peak, background; norm 0-500; all SNR channels; file trials)   n=22 | (a) late vs 0 t=5.44 p=2.1e-05 | (b) late vs early t=3.70 p=0.0013 | (c) vs background t=-4.38 p=0.00026
latency over 22 penetrations: hole 73.3 ms (peak-1 limits 75.9), figure minus background 74.6 ms
mean normalized hole response by 20 ms bins, 0 to 300 ms: [0.001 0.015 0.012 0.057 0.129 0.212 0.143 0.075 0.055 0.027 0.013 0.021
 0.014 0.023 0.027]
  seed +0: hole minus figure-ground latency 95% CI -11.8 to 9.9 ms, two-sided p = 1.000
  seed +1000: hole minus figure-ground latency 95% CI -10.5 to 9.2 ms, two-sided p = 1.000
  seed +2000: hole minus figure-ground latency 95% CI -10.5 to 9.2 ms, two-sided p = 1.000
  seed +3000: hole minus figure-ground latency 95% CI -11.8 to 9.2 ms, two-sided p = 1.000
[... 281 more lines not kept]
```

**Agent**

Full run took 21.8 min; outcomes are clear. Updating the conclusions to the printed numbers, trimming the extra-seed bootstraps, then writing the entry files.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
# bootstrap sizes: 500 for the claim's seed, 200 for the other four
s=s.replace('BOOT[("pen", k)] = boot_pen(np.random.default_rng(sd), P21, 500)','BOOT[("pen", k)] = boot_pen(np.random.default_rng(sd), P21, 500 if k == 0 else 200)')
s=s.replace('BOOT[("trial", k)] = boot_trials(np.random.default_rng(sd + 1), P21, 500)','BOOT[("trial", k)] = boot_trials(np.random.default_rng(sd + 1), P21, 500 if k == 0 else 200)')
s=s.replace('B = np.array([hole_lat(rng.choice(P22, len(P22))) for _ in range(500)])','B = np.array([hole_lat(rng.choice(P22, len(P22))) for _ in range(500 if k == 0 else 200)])')
s=s.replace("500 resamples per seed (a standard choice).","500 resamples under the claim's seed and 200 under each of the four others (a standard choice).")
s=s.replace("(500 resamples).","(500 resamples; 200 under each other seed).")
for a,b in [('layer_report(code_layer_table("fig"), "authors\' code (29, mean-filled)")','_ = layer_report(code_layer_table("fig"), "authors\' code (29, mean-filled)")'),
            ('layer_report(code_layer_table("edge", pens=list(P21)), "authors\' code (21, mean-filled)")','_ = layer_report(code_layer_table("edge", pens=list(P21)), "authors\' code (21, mean-filled)")'),
            ('layer_report(code_layer_table("hole", minus=None, pens=list(P22)), "authors\' code (22, mean-filled)")','_ = layer_report(code_layer_table("hole", minus=None, pens=list(P22)), "authors\' code (22, mean-filled)")'),
            ('layer_report(Yb, "background, late")','_ = layer_report(Yb, "background, late")'),
            ('layer_report(Y, "normalization 0-300 ms")','_ = layer_report(Y, "normalization 0-300 ms")')]:
    assert a in s, a
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n '"""Result\|\*\*Result' build.py | head -30
```

```
Wed Dec 16 20:18:44 UTC 2026
412:**Result: reproduced.** At channel 10 of penetration Luigi20140206 (L2/3), the late-window ANOVA
528:**Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced.** Under
599:**Result: not reproduced.** Per MUA site, the mean late-window d' is 0.65 for edge against
695:**Result: reproduced.** With the 21 four-condition penetrations the fitted latencies are 53.6 ms
710:**Result: reproduced.** The edge modulation leads the figure modulation by 3.9 ms; the bootstrap
764:**Result: reproduced.** Over the 22 hole penetrations the late hole response is above baseline
819:**Result: reproduced.** With the 85 units, figure and ground do not differ in the early window
853:**Result: reproduced.** Under reading (a), late hole firing against baseline, 24 of 59 units are
953:**Result: partially reproduced.** In the population average the late background response is
972:**Result: partially reproduced.** The figure-ground modulation differs across layers (GG-corrected
987:**Result: partially reproduced.** The edge-ground modulation differs across layers at p < 0.001
1005:**Result: reproduced.** Over the 22 hole penetrations the delayed hole response differs across
1090:**Result: reproduced.** The first significant sink of the background CSD appears in L2/3 and L4
1111:**Result: reproduced.** The figure-minus-background CSD has a significant sink in L2/3 from about
1161:**Result: reproduced.** The earliest significant sink of the hole CSD is in L5 (about 56 to 59
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > concl.py <<'PYEOF'
import re
p='build.py'; s=open(p).read()
new = [
# fig2e
"""**Result: partially reproduced.** At channel 10 of Luigi20140206 (L2/3), the late-window ANOVA of
the four conditions gives p < 0.001 under both designs (reading b gives the paper's F(3,195) =
18.51), and the edge exceeds the figure (Bonferroni p = 1.3e-05 and 5.5e-05). The figure exceeds
the ground only before correction (p = 0.029 and 0.034; Bonferroni over six pairs 0.17 and 0.2, and
0.13 to 0.26 over the five draws). In the early window figure and ground do not differ (p = 0.40),
edge and ground do not (p = 0.081), but edge and figure do (p = 0.0086). The hole response is
above baseline late (t = 5.22) and not early (t = -0.22).""",
# fig3b
"""**Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced.** Under
every reading that keeps channels, the figure (t from 6.16 to 6.48, n = 29) and the edge (t from
12.22 to 16.26, n = 21) evoke more late activity than the background at p < 0.001, in every mouse.
In the early window both differences are also significant (figure p from 0.00038 to 0.034, edge p
from 0.00026 to 0.0013), where the paper reports p = 0.144 and 0.058. The authors' code gives
early p = 0.053 for the figure and 0.0033 for the edge. The 0-80 ms SNR reading (O2 b) keeps a
median of 0 channels (2 penetrations), so it cannot be applied.""",
# dprime
"""**Result: not reproduced.** Per MUA site, the mean late-window d' is 0.652 (edge, 185 sites)
and 0.245 (figure, 244 sites) under both pooled-SD readings; with SNR on pooled conditions 0.742
and 0.264. The edge value falls in its tolerance (0.711 to 0.869) only under the pooled SNR, and
the figure value is below its tolerance (0.279 to 0.341) under every reading; the 21-penetration
figure set gives 0.152 to 0.156. The authors' code computes d' on layer averages of each
penetration, not on sites, and gives 0.796 and 0.304, inside both tolerances.""",
# latency 1
"""**Result: reproduced.** With the 21 four-condition penetrations the fitted latencies are 53.6 ms
for the visual response, 70.7 ms for edge minus background and 74.6 ms for figure minus
background, all within tolerance, and the visual response precedes both modulations in every
resample (p = 0.000 for both) under both resampling units and all five seeds.""",
# latency 2
"""**Result: reproduced.** The edge modulation leads the figure modulation by 3.9 ms; the bootstrap
does not separate them, two-sided p from 0.28 to 0.34 resampling penetrations and from 0.12 to
0.18 resampling trials over the five seeds.""",
# hole MUA
"""**Result: reproduced.** Over the 22 hole penetrations the late hole response is above baseline
(reading a) under every reading that keeps channels (t from 5.18 to 5.70, p <= 3.9e-05), and above
the early hole response (reading b, p from 0.00037 to 0.0024). Under reading (c) it is below the
background response, as expected for a stimulus that leaves the RF empty. The hole response
reaches 33% of its maximum at 73.3 ms and the figure-ground modulation at 74.6 ms; the bootstrap
does not separate them under any of the five seeds (two-sided p from 0.86 to 1.0).""",
# fig4ab
"""**Result: reproduced.** With the 85 units, figure and ground do not differ in the early window
(t(84) = 1.17, p = 0.25), the edge exceeds the ground early (t(58) = 2.13, p = 0.037), and in the
late window both the edge (t(58) = 5.61) and the figure (t(84) = 5.02) exceed the ground at
p < 0.001, the paper's values to the first decimal. Without the code's two hand exclusions the
early edge effect is p = 0.056.""",
# fig4cd
"""**Result: reproduced.** Under reading (a), late hole firing against baseline (the comparison
`SUA_analysis.m` makes), 24 of 59 units are significant (tolerance 22.5 to 27.5), the population
test gives t(58) = 3.92, p = 0.00024, and the early hole response is not above baseline (t = 1.39,
p = 0.17). Readings (b) and (c) do not match: (b) gives 15 units and p = 0.0041, and under (c) the
hole response is below the background response.""",
# fig5a sustained
"""**Result: reproduced.** In the population average the late background response is largest in L6
(0.216) and larger in L5 (0.176) and L6 than in L2/3 (0.074); the late-to-early ratio is lower in
L2/3 (0.40) than in L5 (0.92) and L6 (1.33); and the fitted onsets of the four layers lie within
1.3 ms of each other.""",
# fig5b fg
"""**Result: partially reproduced.** Under the claims file's readings, the figure-ground modulation
differs across layers (GG-corrected p from 0.018 to 0.033) and is smaller in L5 and L6 than in L2/3
and L4, but the Bonferroni post hoc tests of L5 against L2/3 (p from 0.083 to 0.16) and against L4
(p from 0.028 to 0.15) do not both reach p < 0.05 under any reading. The authors' code (481-row
grid, stored averages, `sr` > 3, mean-filled layers) gives F(1.36, 38.1) = 6.38, p = 0.0094, and
post hoc p = 0.017 and 0.025, the paper's values.""",
# fig5b edge
"""**Result: partially reproduced.** Under the claims file's readings the edge-ground modulation
differs across layers (GG p from 3e-06 to 1.1e-05) and is stronger in L2/3 and L4 than in L5 and
L6, but only two or three of the four comparisons reach p < 0.001 after correction (L4 against L6
p = 0.0024 to 0.0054), and L6 is not weaker than L5 (p = 0.74 to 1). The authors' code gives
F(1.76, 35.2) = 25.28, all four comparisons at p <= 0.00045 and L6 < L5 at p = 0.0081, matching
the paper.""",
# hole layers
"""**Result: reproduced.** Over the 22 hole penetrations the delayed hole response differs across
layers (GG p from 0.00049 to 0.0015; lower-bound corrected F(1,21) p from 0.0086 to 0.011) and is
weaker in L2/3 than in each other layer at Bonferroni-corrected p <= 0.021, under both windows and
all readings.""",
# 6a
"""**Result: reproduced.** The first significant sink of the background CSD appears in L2/3 and L4
(45.7 to 47.0 ms) under both spacings, both baselines and all five seeds. A significant sink in L5
follows: it starts at the L4/L5 border at 47.0 to 49.7 ms with h = 200 um and at 60.2 ms with
h = 100 um, and in L5 the strongest sink comes at 85.1 to 86.4 ms, after the strongest sink in L2/3
and L4 (60.2 to 62.8 ms).""",
# 6b
"""**Result: reproduced.** The figure-minus-background CSD has a significant sink in L2/3 from 73.3
to 74.6 ms, inside the 50 to 100 ms window, with a significant source in L5 from 78.6 to 87.7 ms;
the edge-minus-background CSD has its L2/3 sink from 65.4 to 66.7 ms. This holds under both
spacings, both baselines and all five seeds.""",
# 6d
"""**Result: reproduced.** The earliest significant sink of the hole CSD is in L5 (56.2 to 58.9 ms),
a significant sink follows in L2/3 (89.1 to 90.4 ms), and it moves down: the mean depth of the
significant sink points between -200 and 300 um goes from 146 to 173 um at 100-120 ms to -168 to
-175 um at 180-200 ms. The hole CSD after the L2/3 sink onset correlates with the
figure-minus-background CSD (r printed above, 0.51 to 0.54).""",
]
pat=re.compile(r'md\(r"""\n\*\*Result:.*?""", tags=\["conclusion"\]\)', re.S)
blocks=pat.findall(s); assert len(blocks)==len(new), (len(blocks),len(new))
for b,n in zip(blocks,new):
    s=s.replace(b,'md(r"""\n'+n+'\n""", tags=["conclusion"])')
# summary table
s=s.replace("| fig2e-example-site | reproduced |","| fig2e-example-site | partially reproduced |")
s=s.replace("| fig5a-sustained-deep | partially reproduced |","| fig5a-sustained-deep | reproduced |")
s=s.replace("""shown as a variant.

**What was found""","""shown as a variant. The authors' code (interpolated depth grid, stored averages, its SNR rule,
mean-filled layers, d' on layer averages) reproduces the paper's laminar statistics and d' values
where the claims file's readings fall short; it departs from the Methods in its SNR threshold and
the unit of d'.

**What was found""")
open(p,'w').write(s)
PYEOF
python3 concl.py && grep -c "conclusion" build.py
```

```
15
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
old="Depth alignment from `Shiftby.mat` is consistent with the CSD. The edge contrast is absent before\nonset and appears from 40 to 60 ms, and disappears when labels are shuffled, so the trial times\nare consistent with stimulus onset at zero."
assert old in s
s=s.replace(old,"Depth alignment from `Shiftby.mat` is consistent with the CSD. The background response rises\nin the 40-60 ms bin (t = 11.2) and the edge contrast in the 60-80 ms bin (t = 5.3); before onset\nthe edge contrast stays within |t| < 2 and it disappears when labels are shuffled, so the trial\ntimes are consistent with stimulus onset at zero. (The background response dips below zero in the\n-60 to -40 ms bin, t = -3.3, which onset timing does not explain; it is small and pre-stimulus.)")
s=s.replace("single trials of single channels\nhold undocumented NaN segments;","single trials of single channels\nhold undocumented NaN segments; a few sorted clusters are filed under two or three channels;")
open(p,'w').write(s)
EOF
grep -n "NaN segments; a few" build.py | head -2
```

```
1226:hold undocumented NaN segments; a few sorted clusters are filed under two or three channels; the receptive field mapping, checkerboard CSD, eye traces and
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls schemas; python3 tools/entry.py --help 2>&1 | head -20; cat entries/fouke-2025/README.md | head -40
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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

[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries | head -400 | while read e; do grep -l "ebrains" entries/$e/entry.yaml 2>/dev/null; done | head -3; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:9000])"
```

```
entries/arsenault-2019/entry.yaml
entries/domhof-2021/entry.yaml
entries/duvelle-2021/entry.yaml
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
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/duvelle-2021/entry.yaml entries/duvelle-2021/requirements.in; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));
f=s['properties']['findings']; print(json.dumps(f,indent=0)[:5000]); print(json.dumps(s['properties'].get('inputs'),indent=0)[:1500])"; ls attempts | grep -i duvelle
```

```
schema_version: 1
name: duvelle-2021
type: reproduction
title: Place cells in a four-room maze with changing connectivity (Duvelle et al. 2021)
description: Tests the findings of Duvelle, Grieves et al. (2021) on EBRAINS dataset 10.25493/7NJQ-ANH, which
  holds the behaviour, spikes, rate maps and place fields of 557 units from five rats in 30 sequences of five
  sessions in a four-room maze whose doors were locked both ways or one way. It tests the behavioural
  evidence that rats learned the connectivity, the stability of place cell maps across connectivity changes,
  field counts and properties near doors, field repetition across boxes, and Bayesian decoding of box quadrants.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_duvelle_2021.ipynb
  title: Reproducing Duvelle et al. (2021) from EBRAINS 10.25493/7NJQ-ANH
  runtime_minutes: 8
helpers:
- fourroom.py
related:
- id: ebrains:7NJQ-ANH/v1
  relation: uses_data
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/schnabel-2018; cat > entry.yaml <<'EOF'
schema_version: 1
name: schnabel-2018
type: reproduction
title: Figure-ground modulation in V1 of the awake mouse (Schnabel et al. 2018)
description: Tests the electrophysiological findings of Schnabel, Bossens, Lorteije, Self, Op de Beeck and
  Roelfsema (2018) on EBRAINS dataset 10.25493/NHHM-1S5, which holds the multi-unit activity, LFP and single
  units of 29 laminar penetrations in V1 of four awake mice viewing figure, edge, ground and grey-hole
  stimuli. It tests the figure-ground and edge modulation of MUA and single units, its latency, the delayed
  response to the hole, the laminar profiles and the current-source density. The behavioural experiments and
  the receptive field mapping are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_schnabel_2018.ipynb
  title: Reproducing Schnabel et al. (2018) from EBRAINS 10.25493/NHHM-1S5
  runtime_minutes: 15
helpers:
- fg.py
related:
- id: ebrains:NHHM-1S5/v1
  relation: uses_data
- id: doi:10.1038/s41598-018-36087-8
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
aiohttp
fsspec
matplotlib
numpy
requests
scipy
EOF
python $TMPDIR/build.py reproduce_schnabel_2018.ipynb; date -u; python3 tools/entry.py lock entries/schnabel-2018 2>&1 | tail -5
```

```
written 65 cells
Wed Dec 16 20:19:30 UTC 2026
wrote schnabel-2018/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
cd  python3 tools/entry.py check entries/schnabel-2018 2>&1 | tail -30
```

```
0 error(s)
```

**Agent calls Write**

```json
{
 "file_path": "entries/schnabel-2018/README.md",
 "content": "# Schnabel et al. (2018) from EBRAINS NHHM-1S5\n\nTests the findings of [Schnabel et al. (2018)](https://doi.org/10.1038/s41598-018-36087-8) that can\nbe tested on [EBRAINS 10.25493/NHHM-1S5](https://search.kg.ebrains.eu/instances/476f9d47-d7b4-4ee0-a0a1-3ec075a10069)\n(v1), which holds the multi-unit activity, LFP and single units of 29 laminar penetrations in V1 of\nfour awake mice, with the authors' MATLAB code. The behavioural experiments (Figure 1) and the\nreceptive field mapping (Figure 3D) are not in it.\n\n| Claim | Outcome |\n|---|---|\n| Behaviour: learning, transfer, size, position and phase generalization (seven claims) | Blocked: data missing |\n| Receptive field size and centring on the figure | Blocked: data missing |\n| Example L2/3 site: late edge > figure > ground, similar early responses, delayed hole response | Partially reproduced |\n| Figure > background in the late window, not early | Partially reproduced |\n| Edge > background in the late window, not early | Partially reproduced |\n| Mean late d' of MUA sites, 0.79 (edge) and 0.31 (figure) | Not reproduced |\n| Delayed MUA response to the grey hole | Reproduced |\n| Visual response (52 ms) precedes edge (70 ms) and figure (72 ms) modulation | Reproduced |\n| Edge and figure modulation have the same latency | Reproduced |\n| Single units: no early figure effect, small early edge effect, late edge and figure effects | Reproduced |\n| Single units: delayed hole response in 25 of 59 units | Reproduced |\n| Background response sustained most in the deep layers | Reproduced |\n| Figure-ground modulation weaker in L5 than in L2/3 and L4 | Partially reproduced |\n| Edge-ground modulation stronger in L2/3 and L4 than in L5 and L6, weaker in L6 than L5 | Partially reproduced |\n| Hole response weaker in L2/3 than in the other layers | Reproduced |\n| CSD: early sink in L2/3 and L4, then L5 | Reproduced |\n| CSD: extra L2/3 sink for figure and edge from about 70 ms, with an L5 source | Reproduced |\n| CSD: hole response starts with an L5 sink, then an L2/3 sink moving down | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\nThe partial outcomes come from the claims file's readings of the Methods (per-channel SNR of 2,\nchannels averaged per layer, d' per recording site). The authors' code deposited with the data\ndeparts from the Methods in places (SNR threshold 3, d' on layer averages, an interpolated depth\ngrid, missing layers filled with the mean) and, run as a variant, gives the paper's laminar\nstatistics and d' values. The attempt record, with the reasons and the differences from the\npaper's method, is [`attempts/schnabel-2018-01.yaml`](../../attempts/schnabel-2018-01.yaml).\n\nChecks made on the data: counts of penetrations, conditions and single units against the paper;\nthe depth alignment against the CSD sink; stimulus onset against an edge-minus-background contrast\nand a shuffled control; duplicate penetrations and sorted clusters; the stored averages against\nthe stored trials; sampling rate and time base.\n\n- `reproduce_schnabel_2018.ipynb`: the analysis. It takes about 15 minutes, most of it the\n  latency bootstraps.\n- `fg.py`: streaming the files, the per-penetration reductions, SNR and normalization, layers,\n  d', the latency fit of the authors' code, the CSD and the cluster test, and the single-unit\n  measures. Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/schnabel-2018/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  date -u; time python3 tools/entry.py all entries/schnabel-2018 2>&1 | tail -15
```

```
Wed Dec 16 20:19:53 UTC 2026
Installed kernelspec registry-schnabel-2018 in executed/schnabel-2018/.venv/share/jupyter/kernels/registry-schnabel-2018
0 error(s)
pass  reproduce_schnabel_2018.ipynb  (827 s)

real	13m57.888s
user	11m34.536s
sys	0m4.294s
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd  ls executed/schnabel-2018/; python $TMPDIR/shownb.py executed/schnabel-2018/reproduce_schnabel_2018.ipynb > $TMPDIR/final.txt; diff <(grep -v "loaded in\|bootstraps done\|runtime" $TMPDIR/full.txt) <(grep -v "loaded in\|bootstraps done\|runtime" $TMPDIR/final.txt) | cut -c1-220 | head -80
```

```
reproduce_schnabel_2018.ipynb
result.json
225d224
< 
242,245c241,244
<   resample pen   seed +1000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
<   resample pen   seed +2000: 95% CI visual 52.3-54.9, edge 66.7-74.0, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
<   resample pen   seed +3000: 95% CI visual 52.3-54.9, edge 68.1-74.0, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
<   resample pen   seed +4000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-85.8 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
---
>   resample pen   seed +1000: 95% CI visual 52.3-54.9, edge 68.1-73.3, figure 68.1-86.4 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
>   resample pen   seed +2000: 95% CI visual 52.3-54.9, edge 68.0-73.3, figure 66.7-83.8 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
>   resample pen   seed +3000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-83.8 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
>   resample pen   seed +4000: 95% CI visual 53.6-54.9, edge 68.1-73.3, figure 68.1-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
247c246
<   resample trial seed +1000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 69.4-85.1 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
---
>   resample trial seed +1000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 69.3-85.2 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
249,250c248,249
<   resample trial seed +3000: 95% CI visual 53.6-53.6, edge 69.4-74.6, figure 68.1-86.4 | p(visual >= edge) = 0.000, p(visual >= figure) = 0.000 | failed fits 0
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/cell 14 /,/cell 16 /p' final.txt | head -30; grep -n "bootstraps done\|loaded in\|runtime" final.txt
```

```
===== cell 14 ['sanity']
bin (ms)     edge-bg t   shuffled t   background vs 0 t   (21 penetrations)
 -100--80        -1.96        1.79             1.58
  -80--60        -0.53        0.47             1.98
  -60--40         0.19       -0.68            -3.27
  -40--20        -1.06        2.13            -0.09
  -20-0          -0.67        0.13            -1.20
    0-20         -0.47        0.10            -0.32
   20-40          1.15        0.29            -0.99
   40-60         -1.26        0.63            11.20
   60-80          5.31       -0.44            20.27
   80-100        11.92        0.55             8.37
  100-120        12.36       -2.24             7.11
  120-140         9.75        1.82             5.28
  140-160         9.49        0.03             4.56
  160-180         9.98       -0.51             3.24
  180-200         8.62       -0.56             4.14
  200-220         8.23        1.45             7.79
  220-240         6.41        0.26            12.41
  240-260         4.43       -1.85            10.80
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
a="does not separate them, two-sided p from 0.28 to 0.34 resampling penetrations and from 0.12 to\n0.18 resampling trials over the five seeds."
assert a in s
s=s.replace(a,"does not separate them, two-sided p from 0.28 to 0.40 resampling penetrations and from 0.08 to\n0.16 resampling trials over the five seeds.")
a="does not separate them under any of the five seeds (two-sided p from 0.86 to 1.0)."
assert a in s
s=s.replace(a,"does not separate them under any of the five seeds (two-sided p from 0.94 to 1.0).")
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/build.py entries/schnabel-2018/reproduce_schnabel_2018.ipynb; date -u
```

```
written 65 cells
Wed Dec 16 20:34:04 UTC 2026
Shell cwd was reset to
```

**Agent**

Notebook conclusions updated. Now writing the attempt record.

**Agent calls Bash**

```bash
cat attempts/duvelle-2021-01.yaml | head -60; python3 -c "import yaml;print(yaml.__version__)"
```

```
schema_version: 3
id: duvelle-2021-01
datasets:
- archive: ebrains
  id: 7NJQ-ANH
  version: v1
  doi: 10.25493/7NJQ-ANH
  relation: primary
paper: doi:10.1016/j.cub.2021.01.005
date: 2026-12-15
entry: duvelle-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec; cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = "reproduce_schnabel_2018.ipynb"
COMMON = [
    "Baseline is the 100 ms before onset that the files hold; the Methods (Normalization and statistics) give a 200 ms pre-stimulus window.",
    "Trials are those the files hold; the motion and eye-movement rejection of the Methods (Movement rejection) cannot be redone, as the eye traces are not deposited.",
    "Depths come from the code's alignment on Shiftby.mat (MUA_LFP_analysis.m), as the checkerboard CSD the Methods align on is not deposited; layers follow the depth rule of the Methods (CSD analysis).",
]
def blocked(cid, why):
    return dict(claim=cid, outcome="blocked", blocked_by="data_missing", notes=why)
BEH = ("The touch-screen behaviour recorded at KU Leuven is not in the dataset, which holds only the V1 recordings "
       "(file list in the notebook's first cell, finding 6); the paper says the data are available on request, and no public copy was found "
       "in the archives the registry reads.")
out = []
for c in ["beh-stage1-learning", "beh-stage2-no-cost", "beh-stage3-no-immediate-transfer", "beh-stage3-sessions-to-criterion",
          "beh-size-generalization", "beh-position-generalization", "beh-phase-generalization"]:
    out.append(blocked(c, BEH))
out.append(blocked("rf-size-and-centering",
    "The flashed-square mapping and the fitted receptive fields are not in the dataset (cell finding-missing-data); the FG files hold only "
    "the figure-ground displays, and no file stores RF centres, sizes or the figure position."))
out.append(dict(claim="fig2e-example-site", outcome="partially_reproduced", notebook=NB, output="claim:fig2e-example-site",
    notes=("Channel 10 of Luigi20140206 (Shiftby depth 165.6 um, channeldepth.mat 134.4 um, L2/3 either way). Late window, four conditions; "
           "(a) one-way ANOVA F(3,274) = 21.05, p = 2.7e-12; (b) repeated measures on 66 trials per condition F(3,195) = 18.51, p = 1.3e-10, "
           "the paper's degrees of freedom. Edge > figure, Bonferroni p = 1.3e-05 (a) and 5.5e-05 (b). Figure > ground p = 0.029 (a) and 0.034 (b) "
           "before correction, 0.17 and 0.2 after Bonferroni over the six pairs, so this part fails. Early window, figure vs ground p = 0.40, "
           "edge vs ground p = 0.081, edge vs figure p = 0.0086 (one-way ANOVA of the three p = 0.027), so one early comparison is significant. "
           "Hole late minus baseline t = 5.22, early t = -0.22. Over the five seeds of the 66-trial draw F ranges 18.5 to 23.0 and the corrected "
           "figure > ground p 0.13 to 0.26, so the outcome holds under all five."),
    deviations=COMMON[:2] + [
        "The site is taken from the authors' ExamplePenetration.m (penetration 10, channel 10, titled 135 um), as the paper names only its depth.",
        "Reading (b) draws 66 trials per condition at random, as ExamplePenetration.m does (randsample without replacement), with the claim's seed.",
        "Bonferroni correction over the six pairs of the four conditions (Methods, Statistical testing, Bonferroni corrected post-hoc comparisons of conditions); over two comparisons figure > ground would still fail (p = 0.058 and 0.068).",
    ]))
FIG3B_DEV = COMMON + [
    "The SNR reading of a 0 to 80 ms mean (claims O2 b) keeps a median of 0 channels per penetration and only 2 penetrations, so it cannot be applied; it is shown.",
    "The authors' code (stored averages, stored sr above 3 with its gap rule, the 481-row depth grid, rows -400 to 350 um, normalization by the maximum of the background over all time) is shown as a variant.",
]
out.append(dict(claim="fig3b-edge-late", outcome="partially_reproduced", notebook=NB, output="claim:fig3b-edge-late",
    notes=("21 edge penetrations. Late window, edge > background under every reading that keeps channels, t from 12.22 to 16.26, p <= 9.8e-11 "
           "(primary t = 13.18), in every mouse and penetration. Early window, edge > background as well, t from 3.73 to 4.42, p from 0.00026 to "
           "0.0013 (primary t = 4.16, p = 0.00049); the paper reports t(20) = 2.01, p = 0.058. The authors' code gives late t = 12.95 and early "
           "t = 3.33, p = 0.0033, so the early effect is present there too."),
    deviations=FIG3B_DEV))
out.append(dict(claim="fig3b-figure-late", outcome="partially_reproduced", notebook=NB, output="claim:fig3b-figure-late",
    notes=("29 penetrations. Late window, figure > background, t from 6.16 to 6.48, p <= 1.2e-06 (primary t = 6.40), positive in 28 of 29 "
           "penetrations and in every mouse. Early window, p from 0.00038 to 0.034 across readings (primary t = 2.94, p = 0.0065, mean difference "
           "0.012 of the background maximum); the paper reports t(28) = 1.5, p = 0.144. The authors' code variant gives early t = 2.02, p = 0.053, "
           "and late t = 5.73, close to the paper's."),
    deviations=FIG3B_DEV))
out.append(dict(claim="fig3e-dprime", outcome="not_reproduced", notebook=NB, output="claim:fig3e-dprime", measured=[0.652, 0.245],
    notes=("Per MUA site passing SNR, late-window d' averages 0.652 for edge (185 sites of the 21 edge penetrations) and 0.245 for figure "
           "(244 sites of 29 penetrations), identical to three decimals under both pooled-SD readings. With SNR on pooled conditions, 0.742 (148 "
           "sites, inside 0.711 to 0.869) and 0.264 (below 0.279); figure over the 21 four-condition penetrations 0.152 to 0.156. No reading puts "
           "both values in tolerance. The authors' code computes d' per layer of each penetration on the layer-averaged trial signal and gives "
           "0.796 (83 layer values) and 0.304 (114), both within tolerance; the paper's text speaks of individual MUA recording sites, which the "
           "claims file follows. Per mouse the site d' for figure ranges 0.097 (Mario) to 0.573 (Douwe)."),
    deviations=COMMON + ["The authors' d' on layer averages (MUA_LFP_analysis.m, Figure 3E section) is shown as a variant; it departs from the paper's text."]))
out.append(dict(claim="fig3a-hole-delayed-response", outcome="reproduced", notebook=NB, output="claim:fig3a-hole-delayed-response",
    notes=("22 hole penetrations. Reading (a), late hole response against baseline, t from 5.18 to 5.70, p <= 3.9e-05 under every reading that "
           "keeps channels (primary t = 5.44; paper t(21) = 4.5); the code makes this comparison (ttest of Index(4, 5, :)). Reading (b), late against "
           "early, p from 0.00037 to 0.0024; reading (c), the hole response is below the background (t = -4.38). Timing, the hole response reaches "
           "33% of its fitted maximum at 73.3 ms (75.9 with the visual-response limits) and the figure-ground modulation at 74.6 ms over the same "
           "22 penetrations; bootstrap two-sided p from 0.94 to 1.0 over the five seeds, 95% CI of the difference about -12 to 10 ms."),
    deviations=COMMON + ["The hole latency is fitted with the modulation limits of latencyfit4AM.m, as the response is delayed; the visual-response limits give 75.9 ms and are shown."]))
LAT_DEV = COMMON + [
    "The fitted function, its limits and starting values, and the 33% rule are those of Matlab/latencyfit4AM.m (ref. 12's function, which the Methods cite); the -50 to 300 ms fitting window is that of MUA_LFP_analysis.m. Two starting values of the code's modulation limits lie outside their bounds and are clipped to them.",
    "21 penetrations with all four conditions, where the paper used 20; the twentieth cannot be identified. The code's bootstrap over all 29 (NaN for missing edge) is shown for the point estimate (figure 77.2 ms).",
    "500 bootstrap resamples under the claim's seed and 200 under each of the four others.",
]
out.append(dict(claim="latency-visual-before-modulation", outcome="reproduced", notebook=NB, output="claim:latency-visual-before-modulation",
    measured=[53.6, 70.7, 74.6],
    notes=("Population curves over the 21 four-condition penetrations; visual 53.6 ms, edge minus background 70.7 ms, figure minus background "
           "74.6 ms, all within tolerance. In every resample the visual latency precedes both modulations, p = 0.000 for both, resampling "
           "penetrations (as the code does) or trials, under all five seeds. 95% CIs resampling penetrations, visual 52.3 to 54.9, edge 66.7 to "
           "74.0, figure 66.7 to 86.4 ms across the five seeds."),
    deviations=LAT_DEV))
out.append(dict(claim="latency-edge-equals-figure", outcome="reproduced", notebook=NB, output="claim:latency-edge-equals-figure",
    notes=("Edge minus figure latency -3.9 ms. Two-sided bootstrap p from 0.28 to 0.40 resampling penetrations and from 0.08 to 0.16 resampling "
           "trials, over the five seeds; the 95% CI of the difference runs from about -16 to 4 ms. Both readings of the resampling unit give the "
           "same outcome."),
    deviations=LAT_DEV))
SU_DEV = COMMON[:1] + [
    "Single units are selected with the Methods' rules as SUA_analysis.m computes them (SNR from testSUResponse.m, ISI share below 3 ms, maximum of the smoothed evoked rate above 2 Hz), including the code's hand exclusion of clusters 363 and 388; without it 87 units (61 with edge) are shown as a variant.",
    "Firing rates are the means of the deposited PSTH (spikes/s) over each window.",
]
out.append(dict(claim="fig4ab-single-units", outcome="reproduced", notebook=NB, output="claim:fig4ab-single-units",
    notes=("85 single units, 59 with the edge, the paper's counts. Early, figure vs ground t(84) = 1.17, p = 0.25; edge vs ground t(58) = 2.13, "
           "p = 0.037. Late, edge vs ground t(58) = 5.61, p = 6e-07; figure vs ground t(84) = 5.02, p = 2.8e-06. All match the paper to the first "
           "decimal. Without the two hand exclusions the early edge effect is t(60) = 1.95, p = 0.056. Late figure minus ground is positive in "
           "24 of 25 Douwe units but 8 of 17 Luigi units."),
    deviations=SU_DEV))
out.append(dict(claim="fig4cd-single-unit-hole", outcome="reproduced", notebook=NB, output="claim:fig4cd-single-unit-hole", measured=24,
    notes=("59 units. Reading (a), late hole rate against the pre-stimulus rate per unit across trials, the comparison SUA_analysis.m makes; "
           "24 units significant with a positive difference (tolerance 22.5 to 27.5), population t(58) = 3.92, p = 0.00024, and the early "
           "hole response not above baseline (t = 1.39, p = 0.17). Reading (b) gives 15 units, population p = 0.0041; reading (c) gives 2 units "
           "and a hole response below the background (t = -5.45). The claim matches under reading (a)."),
    deviations=SU_DEV))
LAM_DEV = COMMON + [
    "The authors' code (interpolated 481-row grid, stored averages, stored sr above 3 with its gap rule, L2/3 up to 350 um, missing layer values filled with the mean over penetrations) is shown as a variant.",
]
out.append(dict(claim="fig5a-sustained-deep", outcome="reproduced", notebook=NB, output="claim:fig5a-sustained-deep",
    notes=("Population background response per layer, late window L2/3 0.074, L4 0.148, L5 0.176, L6 0.216 (largest in L6; L5 and L6 above "
           "L2/3); late-to-early ratio L2/3 0.40, L4 0.75, L5 0.92, L6 1.33; fitted onsets 53.6, 53.6, 53.6 and 54.9 ms, a spread of 1.3 ms "
           "within the criterion's 10 ms bound. Per penetration the layer effect on the late response is F(2.29, 64.2) = 15.16, GG p = 1.4e-06, "
           "with L5 and L6 above L2/3 at Bonferroni p <= 1.8e-06 and L6 against L5 p = 0.41."),
    deviations=COMMON + ["The 10 ms bound for nearly simultaneous is the criterion's own choice, not the paper's."]))
out.append(dict(claim="fig5b-laminar-figure-ground", outcome="partially_reproduced", notebook=NB, output="claim:fig5b-laminar-figure-ground",
    notes=("Under the four readings (boundary contacts deeper or shallower, a layer without SNR channels kept with all its channels or dropped), "
           "the layer effect has GG p from 0.018 to 0.033 (primary F(1.51, 42.3) = 4.32, p = 0.029; layer means L2/3 0.087, L4 0.093, L5 0.058, "
           "L6 0.048), but L5 < L2/3 has Bonferroni p from 0.083 to 0.16 and L5 < L4 from 0.028 to 0.15, never both below 0.05; uncorrected they are "
           "about 0.02. The authors' code variant gives F(1.36, 38.1) = 6.38, p = 0.0094, L5 < L2/3 p = 0.017 and L5 < L4 p = 0.025, the paper's "
           "numbers exactly, so the difference lies in the code's channel and layer handling, which departs from the Methods' SNR of 2."),
    deviations=LAM_DEV))
out.append(dict(claim="fig5b-laminar-edge", outcome="partially_reproduced", notebook=NB, output="claim:fig5b-laminar-edge",
    notes=("21 edge penetrations. Layer effect GG p from 3e-06 to 1.1e-05 (primary F(2.14, 42.9) = 16.58); L2/3 and L4 above L5 and L6 with "
           "Bonferroni p 0.00029 to 0.0054, so two or three of the four comparisons reach p < 0.001 (L4 vs L6 p = 0.0024 to 0.0054); L6 vs L5 "
           "p = 0.74 to 1, not weaker. The authors' code variant gives F(1.76, 35.2) = 25.28, all four comparisons p <= 0.00045 and L6 < L5 "
           "p = 0.0081, matching the paper."),
    deviations=LAM_DEV))
out.append(dict(claim="fig5a-laminar-hole", outcome="reproduced", notebook=NB, output="claim:fig5a-laminar-hole",
    notes=("22 hole penetrations. Window 80 to 300 ms, F(2.01, 42.3) = 8.13, GG p = 0.001, epsilon 0.67, lower-bound corrected F(1,21) "
           "p = 0.0096; L2/3 below L4, L5 and L6 at Bonferroni p = 0.019, 3.6e-05 and 0.00049. Window 0 to 300 ms and the other readings give GG "
           "p from 0.00049 to 0.0015 and L2/3 lower at p <= 0.021 (the drop reading's lower-bound p is 0.011). The paper's F(1, 21) matches a "
           "lower-bound correction."),
    deviations=LAM_DEV))
CSD_DEV = COMMON[:2] + [
    "Depths from Shiftby.mat, as for the MUA; each penetration's CSD is interpolated onto a 25 um grid from -400 to 300 um (a standard choice).",
    "The cluster test follows ref. 12's method as deposited in Matlab/clusterCSDstat.m (t-tests at each point, clusters of p < 0.05 by sign, summed |t|, the 95th percentile of the largest cluster under permutation), with sign flips of each penetration's map as the permutation; the code reshuffles labels of pooled penetrations and applies minimum cluster sizes of 12 and 600 points on its finer grid, which are not repeated.",
    "h = 100 um, which the code's Figure 6 uses (justCSD with 32 rows of its grid), is run beside the Methods' 0.2 mm.",
]
out.append(dict(claim="fig6a-csd-feedforward", outcome="reproduced", notebook=NB, output="claim:fig6a-csd-feedforward",
    notes=("29 penetrations. First significant sink in L2/3 and L4 at 45.7 ms (47.0 ms against the pre-stimulus CSD), under both spacings and "
           "all five seeds (the onsets do not change with the seed). In L5 a significant sink starts at 47.0 to 49.7 ms with h = 200 um, where the "
           "L4 sink reaches across the L4/L5 border, and at 60.2 ms with h = 100 um; the strongest L5 sink comes at 85.1 to 86.4 ms, after the "
           "strongest L2/3 and L4 sink at 60.2 to 62.8 ms. The critical cluster value varies with the seed (for example 986 to 1289 at h = 200) "
           "without moving any onset."),
    deviations=CSD_DEV))
out.append(dict(claim="fig6b-figure-sink-l23", outcome="reproduced", notebook=NB, output="claim:fig6b-figure-sink-l23",
    notes=("Figure minus background (29 penetrations), significant L2/3 sink from 73.3 to 74.6 ms and L5 source from 78.6 to 87.7 ms across "
           "readings; edge minus background (21), L2/3 sink from 65.4 to 66.7 ms with an L5 source from 70.7 to 73.3 ms. Identical under the five "
           "seeds."),
    deviations=CSD_DEV))
out.append(dict(claim="fig6d-hole-csd", outcome="reproduced", notebook=NB, output="claim:fig6d-hole-csd",
    notes=("22 hole penetrations. Earliest significant sink in L5 at 56.2 to 58.9 ms (L6 60.2 to 61.5), then an L2/3 sink at 89.1 to 90.4 ms. "
           "The mean depth of significant sink points between -200 and 300 um goes from 146 to 173 um at 100 to 120 ms to -168 to -175 um at "
           "180 to 200 ms, so the sink moves down. The hole CSD after the L2/3 sink onset correlates with the figure-minus-background CSD, r = "
           "0.51 to 0.54 (described, not judged). Identical under the five seeds."),
    deviations=CSD_DEV))

findings = [
    dict(kind="metadata_error", about="data", severity="major", notebook=NB, output="finding-channeldepth-sign",
         statement=("SUA/channeldepth.mat and MUA_LFP/channeldepth.mat, described as the channel depth information, apply each penetration's "
                    "CSD alignment shift with the wrong sign. They equal (c - 8.5) x 100 + (sinkmax - sinkmax(1)) x 3.125 um, while the alignment "
                    "MUA_LFP_analysis.m applies to the same Shiftby.mat values implies minus. Aligned the code's way, the depth of the early "
                    "background CSD sink varies across the 29 penetrations with SD 91.9 um (unaligned 134.1); with channeldepth.mat 208.5 um. "
                    "Depths taken from the file are off by up to about 540 um, enough to put contacts in the wrong layer; SUA_analysis.m uses "
                    "this file for the layers of single units, and the paper's 135 um for the example site matches it.")),
    dict(kind="other", about="data", severity="major", notebook=NB, output="finding-stored-averages",
         statement=("The stored trial averages in each FG file (fig, ground, edge, grey and their LFP) are not the averages of the trials the "
                    "file holds, although goodstims is described as the list of trials used for averaging. Over channels with SNR >= 2 the "
                    "correlation of stored and recomputed figure and ground averages is median 0.93 (0.678 to 0.976). The authors' code uses the "
                    "stored averages; results differ with the choice (late figure minus background 0.091 against 0.064 of the background "
                    "maximum). Which trials made the stored averages is not documented.")),
    dict(kind="data_missing", about="data", severity="major", notebook=NB, output="finding-missing-data",
         statement=("The receptive field mapping (flashed squares), the checkerboard CSD used to align depths, and the eye traces used to "
                    "reject trials are not deposited, although the data descriptor says the repository holds the data of all penetrations used "
                    "for the figures. Figure 3D (RF size and centring) cannot be tested, and the depth alignment and trial rejection cannot be "
                    "redone; depths rest on the stored Shiftby.mat.")),
    dict(kind="data_missing", about="data", severity="minor",
         statement=("The behavioural data of Figure 1 and Figure S1 (touch-screen sessions of 8 mice) are in no public archive the registry "
                    "reads; the dataset describes only the V1 recordings, and the paper says the data are available on request. Seven of the "
                    "paper's findings cannot be tested.")),
    dict(kind="data_missing", about="data", severity="minor", notebook=NB, output="finding-baseline-window",
         statement=("The per-trial MUA and LFP begin 100 ms before stimulus onset (77 samples), so the 200 ms pre-stimulus window the Methods "
                    "use for the baseline and the SNR cannot be taken.")),
    dict(kind="metadata_insufficient", about="data", severity="minor", notebook=NB, output="finding-undocumented-codes",
         statement=("Trial codes 1 and 2 (in all 29 penetrations) and 11 and 12 (in 21) are described neither in the paper nor in the data "
                    "descriptor; only the codes of the four conditions can be read from the authors' code (3|4 figure, 5|6 ground, 7|8 hole, "
                    "9|10 edge). The units of the MUA, LFP and PSTH are not stated either.")),
    dict(kind="metadata_insufficient", about="data", severity="minor", notebook=NB, output="finding-nan-segments",
         statement=("4.1% of trial-by-channel records of the MUA hold NaN samples (up to 509 trials of one channel in Luigi20140212), which "
                    "the descriptor does not mention; they look like a per-channel artefact rejection that the Methods do not describe.")),
    dict(kind="other", about="data", severity="minor", notebook=NB, output="finding-duplicate-clusters",
         statement=("Some sorted clusters are filed under two or three channels with identical spike trains (Douwe20130501 channels 9, 10 and "
                    "11; Luigi20140205 channels 12 and 13; Napoleon20140130 channels 8, 9 and 14), and 21 clusters hold no spikes in 0 to 300 "
                    "ms. None of the duplicates passes the single-unit rules, so the paper's counts are not affected.")),
    dict(kind="code_mismatch",
         statement=("The authors' code deposited with the data departs from the Methods. MUA_LFP_analysis.m keeps channels with the stored "
                    "SNR above 3 (Methods, below 2 excluded) and also drops the last good channel before each gap; it computes d' on the "
                    "layer-averaged trial signal of each penetration (Results, individual MUA recording sites); its Figure 6 CSD uses a 100 um "
                    "spacing (justCSD with 32 rows of a 481-row grid; Methods, h = 0.2 mm); and its L2/3 rows run to 350 um (Methods, the "
                    "shallowest 200 um above L4). With these choices the code gives the paper's laminar statistics and d' values, which the "
                    "Methods' own rules do not.")),
    dict(kind="selection_undocumented", about="paper",
         statement=("SUA_analysis.m excludes two clusters that pass the Methods' single-unit rules by hand (clusters 363 and 388, channel 6 of "
                    "Mario20140324 and Mario20140325), giving the paper's 85 units; MUA_LFP_analysis.m fills a layer without valid channels "
                    "with the mean of the other penetrations to keep all penetrations in the repeated measures ANOVAs. Neither is in the "
                    "paper.")),
    dict(kind="paper_inconsistency",
         statement=("The latency analysis uses 20 penetrations with the relevant stimulus conditions (Results, Analysis of latencies), while 21 "
                    "penetrations have the edge and all four conditions (Results and the dataset); which one was left out is not said, and "
                    "the code's bootstrap averages over all 29.")),
]

rec = dict(
    schema_version=3, id="schnabel-2018-01",
    datasets=[dict(archive="ebrains", id="NHHM-1S5", version="v1", doi="10.25493/NHHM-1S5", relation="primary")],
    paper="doi:10.1038/s41598-018-36087-8", date="2026-12-16", entry="schnabel-2018",
    provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                    agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                    runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/49883181306")),
    outcomes=out, findings=findings)

class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=110, allow_unicode=True, default_flow_style=False)
txt = txt.replace("\n  - claim:", "\n- claim:")  # keep the style of other records
open("attempts/schnabel-2018-01.yaml", "w").write(txt)
print(len(out), "outcomes,", len(findings), "findings")
PYEOF
python3 $TMPDIR/rec/make.py && head -40 attempts/schnabel-2018-01.yaml && grep -n "^[^ ].*: .*: \|^ *[a-z_]*: [^'\"].*: " attempts/schnabel-2018-01.yaml | head
```

```
24 outcomes, 11 findings
schema_version: 3
id: schnabel-2018-01
datasets:
  - archive: ebrains
    id: NHHM-1S5
    version: v1
    doi: 10.25493/NHHM-1S5
    relation: primary
paper: doi:10.1038/s41598-018-36087-8
date: '2026-12-16'
entry: schnabel-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec; python3 - <<'EOF'
s=open('make.py').read()
s=s.replace("(file list in the notebook's first cell, finding 6)","(file list in the notebook's first cell)")
s=s.replace('''class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=110, allow_unicode=True, default_flow_style=False)
txt = txt.replace("\\n  - claim:", "\\n- claim:")  # keep the style of other records''','''txt = yaml.safe_dump(rec, sort_keys=False, width=110, allow_unicode=True, default_flow_style=False)
txt = txt.replace("date: '2026-12-16'", "date: 2026-12-16")''')
open('make.py','w').write(s)
EOF
python3 make.py; cd  sed -n '20,45p' attempts/schnabel-2018-01.yaml; python3 - <<'EOF'
import yaml,re
d=yaml.safe_load(open('attempts/schnabel-2018-01.yaml'))
# check plain scalars with ': '
for line in open('attempts/schnabel-2018-01.yaml'):
    m=re.match(r"^\s*(- )?[a-z_]+: (.*)$", line)
    if m and ': ' in m.group(2) and not m.group(2).startswith(("'",'"')): print('PLAIN COLON', line.strip()[:100])
print('ok', len(d['outcomes']))
EOF
python3 tools/entry.py check entries/schnabel-2018 2>&1 | tail
```

```
24 outcomes, 11 findings
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/49883181306
outcomes:
- claim: beh-stage1-learning
  outcome: blocked
  blocked_by: data_missing
  notes: The touch-screen behaviour recorded at KU Leuven is not in the dataset, which holds only the V1 recordings
    (file list in the notebook's first cell); the paper says the data are available on request, and no public copy
    was found in the archives the registry reads.
- claim: beh-stage2-no-cost
  outcome: blocked
  blocked_by: data_missing
  notes: The touch-screen behaviour recorded at KU Leuven is not in the dataset, which holds only the V1 recordings
    (file list in the notebook's first cell); the paper says the data are available on request, and no public copy
    was found in the archives the registry reads.
- claim: beh-stage3-no-immediate-transfer
  outcome: blocked
  blocked_by: data_missing
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
import re
p='build.py'; s=open(p).read()
bolds=set(re.findall(r'\*\*[^*]+\*\*', s))
for b in bolds:
    if not b.startswith('**Result'):
        s=s.replace(b, b[2:-2])
open(p,'w').write(s)
print([b for b in bolds if not b.startswith('**Result')])
EOF
cd  grep -n "—\|rather\|–" $TMPDIR/build.py entries/schnabel-2018/fg.py entries/schnabel-2018/README.md attempts/schnabel-2018-01.yaml | head
```

```
["**How the analysis differs from the paper's.**", '** Under\nevery reading that keeps channels, the figure (t from 6.16 to 6.48, n = 29) and the edge (t from\n12.22 to 16.26, n = 21) evoke more late activity than the background at p < 0.001, in every mouse.\nIn the early window both differences are also significant (figure p from 0.00038 to 0.034, edge p\nfrom 0.00026 to 0.0013), where the paper reports p = 0.144 and 0.058. The authors\' code gives\nearly p = 0.053 for the figure and 0.0033 for the edge. The 0-80 ms SNR reading (O2 b) keeps a\nmedian of 0 channels (2 penetrations), so it cannot be applied.\n""", tags=["conclusion"])\n\n# -------------------------------------------------------------------------------- d\'\nmd(r"""\n## fig3e-dprime\n\n> In the late window, MUA sites discriminated edge from background with a mean d\' of 0.79 and\n> figure centre from background with a mean d\' of 0.31.\n\nPer MUA site (channel) passing the SNR rule, single-trial mean MUA in 80 to 300 ms, d\' with the\npooled SD read two ways. Site sets: edge over the 21 edge penetrations and figure over all 29\n(criterion), and the 21 four-condition penetrations for both (variant). Variant from the authors\'\ncode: d\' computed per layer of each penetration on the trial signal averaged over the layer\'s rows\nof the 481-row grid (`MUA_LFP_analysis.m`, "Figure 3E. calculate d\' at different depths").\n""")\n\ncode(r"""\ndef site_dprimes(fn, snr_kw=dict()):\n    de, df_all, df21 = [], [], []\n    for i, x in enumerate(X):\n        ok = fg.snr(x, **', '**Dataset.**', '**Paper.**', '**What was found about the dataset.**', '**Clock.**', '**Depth.**', '**Checks made.**', '**Text.**', '**kw) for name, kw in READINGS.items()}\nPEN["authors\' code"] = code_pen_windows()\nFIG3B = {name: fig3b_tests(res) for name, res in PEN.items()}\n""")\n\ncode(r"""\nprint("figure vs background (paper: early t(28) = 1.5, p = 0.144; late t(28) = 5.55, p < 0.001)")\nfor name, r in FIG3B.items():\n    e, l = r[(
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "reproduced. Under\|reproduced.\*\* Under\|snr(x, snr_kw\|snr(x, \*\*snr_kw\|pen_windows(kw)\|pen_windows(\*\*kw)\|How the analysis differs\|^Paper\.\|Readings of open" build.py
```

```
24:Paper. Schnabel, Bossens, Lorteije, Self, Op de Beeck and Roelfsema (2018), "Figure-ground
314:Readings of open method details (claims file, O1 to O5). Primary: channel SNR as the peak of
501:PEN = {name: pen_windows(kw) for name, kw in READINGS.items()}
531:Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced. Under
558:        ok = fg.snr(x, snr_kw) >= 2
861:**Result: reproduced.** Under reading (a), late hole firing against baseline (the comparison
981:**Result: partially reproduced.** Under the claims file's readings, the figure-ground modulation
999:**Result: partially reproduced.** Under the claims file's readings the edge-ground modulation
1213:How the analysis differs from the paper's. The motion and eye-movement trial rejection cannot
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
s=s.replace("PEN = {name: pen_windows(kw) for name, kw in READINGS.items()}","PEN = {name: pen_windows(**kw) for name, kw in READINGS.items()}")
s=s.replace("Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced. Under","**Result: fig3b-figure-late partially reproduced; fig3b-edge-late partially reproduced.** Under")
s=s.replace("        ok = fg.snr(x, snr_kw) >= 2","        ok = fg.snr(x, **snr_kw) >= 2")
open(p,'w').write(s)
import re
print(len(re.findall(r'\*\*Result', s)), s.count('**'))
EOF
diff <(python3 -c "
import json;nb=json.load(open('entries/schnabel-2018/reproduce_schnabel_2018.ipynb'))
print('\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'))") <(. $TMPDIR/venv/bin/activate; python build.py /tmp/claude-1001/check.ipynb >/dev/null; python3 -c "
import json;nb=json.load(open('/tmp/claude-1001/check.ipynb'))
print('\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'))")
```

```
15 32
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; python $TMPDIR/build.py entries/schnabel-2018/reproduce_schnabel_2018.ipynb; cd  date -u; python3 tools/entry.py all entries/schnabel-2018 2>&1 | tail -4; date -u
```

```
written 65 cells
Wed Dec 16 20:36:20 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Wed Dec 16 20:36:21 UTC 2026
```

**Agent calls Bash**

```bash
cd  date -u; /usr/bin/env -u VIRTUAL_ENV PATH=/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin python3 tools/entry.py all entries/schnabel-2018 2>&1 | tail -4; date -u
```

```
Wed Dec 16 20:36:23 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 58, in <module>
    import nbformat
ModuleNotFoundError: No module named 'nbformat'
Wed Dec 16 20:36:23 UTC 2026
```

**Agent calls Bash**

```bash
cd  which -a python3; echo $PATH | tr ':' '\n' | head
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/node/22.23.5/x64/bin
/opt/hostedtoolcache/Python/3.13.18/x64/bin
/opt/hostedtoolcache/Python/3.13.18/x64
/snap/bin
/home/runner/.local/bin
/opt/pipx_bin
/home/runner/.cargo/bin
/home/runner/.config/composer/vendor/bin
/usr/local/.ghcup/bin
/home/runner/.dotnet/tools
```

**Agent calls Bash**

```bash
cd  date -u; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py all entries/schnabel-2018 2>&1 | tail -4; date -u
```

```
Wed Dec 16 20:36:27 UTC 2026
Installed kernelspec registry-schnabel-2018 in executed/schnabel-2018/.venv/share/jupyter/kernels/registry-schnabel-2018
0 error(s)
pass  reproduce_schnabel_2018.ipynb  (830 s)
Wed Dec 16 20:50:29 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd  python $TMPDIR/shownb.py executed/schnabel-2018/reproduce_schnabel_2018.ipynb > $TMPDIR/final2.txt; diff $TMPDIR/final.txt $TMPDIR/final2.txt | head -20; grep -c ERROR $TMPDIR/final2.txt
```

```
30c30
< loaded in 92 s; peak memory 0.6 GB
---
> loaded in 87 s; peak memory 0.61 GB
225a226
> 
238c239
< bootstraps done in 377 s
---
> bootstraps done in 381 s
274a276
> 
367a370
> 
400a404
> 
406d409
< 
0
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -o "h=200 baseline=None seed +[0-9]*: n=29 crit=[0-9]*" final2.txt; grep -o "r with figure-background map [0-9.]*" final2.txt | sort | uniq -c
```

```
h=200 baseline=None seed +0: n=29 crit=986
h=200 baseline=None seed +1000: n=29 crit=1289
h=200 baseline=None seed +2000: n=29 crit=1152
h=200 baseline=None seed +3000: n=29 crit=1001
h=200 baseline=None seed +4000: n=29 crit=1091
      5 r with figure-background map 0.51
      5 r with figure-background map 0.52
     10 r with figure-background map 0.54
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
p='build.py'; s=open(p).read()
a="partially reproduced.** Under\nevery reading that keeps channels, the figure (t from 6.16 to 6.48, n = 29)"
assert a in s
s=s.replace(a,"partially reproduced.** Under\nthe claims file's readings that keep channels, the figure (t from 6.16 to 6.48, n = 29)")
open(p,'w').write(s)
p='rec/make.py'; s=open(p).read()
for a,b in [("visual 52.3 to 54.9, edge 66.7 to \"\n           \"74.0, figure 66.7 to 86.4 ms across the five seeds.","visual 52.3 to 54.9, edge 68.0 to \"\n           \"73.3, figure 66.7 to 86.4 ms across the five seeds."),
            ("never both below 0.05; uncorrected they are \"\n           \"about 0.02.","never both below 0.05; uncorrected they are \"\n           \"0.014 to 0.027 and 0.0047 to 0.025."),
            ("Late window, figure > background, t from 6.16 to 6.48, p <= 1.2e-06 (primary t = 6.40)","Late window, figure > background under the claims file's readings that keep channels, t from 6.16 to 6.48, p <= 1.2e-06 (primary t = 6.40)"),
            ("Late window, edge > background under every reading that keeps channels, t from 12.22 to 16.26","Late window, edge > background under the claims file's readings that keep channels, t from 12.22 to 16.26")]:
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python3 rec/make.py; . $TMPDIR/venv/bin/activate; python $TMPDIR/build.py entries/schnabel-2018/reproduce_schnabel_2018.ipynb; cd  date -u; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py all entries/schnabel-2018 2>&1 | tail -3; date -u
```

```
24 outcomes, 11 findings
written 65 cells
Wed Dec 16 20:50:54 UTC 2026
Installed kernelspec registry-schnabel-2018 in executed/schnabel-2018/.venv/share/jupyter/kernels/registry-schnabel-2018
0 error(s)
pass  reproduce_schnabel_2018.ipynb  (838 s)
Wed Dec 16 21:05:04 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd  python $TMPDIR/shownb.py executed/schnabel-2018/reproduce_schnabel_2018.ipynb > $TMPDIR/final3.txt; diff $TMPDIR/final2.txt $TMPDIR/final3.txt | grep "^[<>]" | grep -v "loaded in\|bootstraps done\|runtime\|^[<>] *$"; deactivate; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py handover entries/schnabel-2018 2>&1 | tail -5; ls executed/schnabel-2018/handover; git status --short
```

```
<   (b) weighted pooled SD     SNR pooled   edge 0.742 (n=148, range 0.01 to 2.19) | figure all 29 0.263 (n=206) | figure 21 0.155 (n=148)
>   (b) weighted pooled SD     SNR pooled   edge 0.742 (n=148, range 0.01 to 2.19) | figure all 29 0.263 (n=206) | figure 21 0.155 (n=148)
wrote executed/schnabel-2018/handover
fg.py
reproduce_schnabel_2018.ipynb
schnabel-2018.yaml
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
?? attempts/schnabel-2018-01.yaml
?? entries/schnabel-2018/
?? scripts
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; git check-ignore -v executed/schnabel-2018 | head -2; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 19:20 scripts
.gitignore:6:executed/	executed/schnabel-2018
Wed Dec 16 21:05:33 UTC 2026
```

**Agent**

I finished steps 1 to 5 and ran the handover (step 6). Of the 24 claims, 11 were reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. `entry.py all` passes with 0 check errors, the notebook runs in 13.9 min, and the handover package is in `executed/schnabel-2018/handover/`. Nothing is committed. The work is in `entries/schnabel-2018/` (notebook, `fg.py`, README, `entry.yaml`, requirements and lock file) and `attempts/schnabel-2018-01.yaml`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| The 7 beh-* claims | blocked, `data_missing` |
| rf-size-and-centering | blocked, `data_missing` |
| fig2e-example-site | partially reproduced: figure > ground has p = 0.03 before correction but 0.17–0.26 after Bonferroni; the early edge vs figure comparison has p = 0.009 |
| fig3b-figure-late | partially reproduced: the late effect holds (p < 0.001), but the early window is also significant (p 0.0004–0.03; paper 0.144) |
| fig3b-edge-late | partially reproduced: same pattern (early p 0.0003–0.001; paper 0.058) |
| fig3e-dprime | not reproduced: 0.65 and 0.245 per recording site, against 0.79 and 0.31 |
| fig3a-hole-delayed-response | reproduced |
| latency-visual-before-modulation | reproduced: 53.6, 70.7 and 74.6 ms, against 52, 70 and 72 |
| latency-edge-equals-figure | reproduced |
| fig4ab-single-units, fig4cd-single-unit-hole | reproduced: 85 and 59 units, t-values match the paper to the first decimal, 24 of 59 hole units |
| fig5a-sustained-deep, fig5a-laminar-hole | reproduced |
| fig5b-laminar-figure-ground, fig5b-laminar-edge | partially reproduced: the layer effect holds, some Bonferroni post hoc tests fail |
| fig6a-csd-feedforward, fig6b-figure-sink-l23, fig6d-hole-csd | reproduced |

No outcome rests on an assumption, and none depends on the seed.

**2. The dataset, assumptions and questions**

The dataset has one published version, v1 (DOI 10.25493/NHHM-1S5), so I pinned it. It also holds the authors' MATLAB code. Run as a variant, that code gives the paper's laminar statistics exactly (F(1.36, 38.1) = 6.38, p = 0.0094) and d' of 0.796 and 0.304. It does this by departing from the Methods: an SNR threshold of 3 instead of 2, d' computed on layer averages instead of recording sites, a 100 µm CSD spacing instead of 200 µm, two single units excluded by hand, and missing layer values filled with the mean. That is why the claims-file readings give the partial outcomes above.

Findings about the data:
- **Major:** `channeldepth.mat` applies each penetration's depth-alignment shift with the wrong sign. It doubles the spread of the L4 sink depth across penetrations instead of reducing it.
- **Major:** the stored trial averages are not the averages of the stored trials (median correlation 0.93).
- **Major:** the receptive-field mapping, the checkerboard CSD and the eye traces are not deposited.
- **Minor:** the behaviour data are not public; the per-trial data start only 100 ms before onset, so the Methods' 200 ms baseline can't be taken; trial codes 1, 2, 11 and 12 are undocumented; there are undocumented NaN segments; a few sorted clusters appear under two or three channels.

I made no assumptions, asked the paper's authors no questions, and asked no reader any questions.

**3. Where the protocol was unclear**

1. The authors' code is deposited in the dataset, but the paper does not link it. The protocol only covers "code the paper links". I treated it as the paper's code, used it only for details the paper and claims file leave open, and cited each use.
2. When the claims file's readings all agree but the authors' code gives a different outcome, the protocol doesn't say what decides. I kept the outcome the criterion's readings give and showed the code's result as a variant in the notes.
3. It doesn't say how many bootstrap resamples to use under the four extra seeds. I used 500 under the claim's seed and 200 under each of the others, to keep the run time down.
4. Some readings the claims file names can't be applied: the 0 to 80 ms SNR reading keeps almost no channels. I showed the result and left that reading out of the judgement.

**4. Runtime and failures**

The run went from 19:21 to about 21:06 UTC. The notebook takes 13.9 min and peaks at 0.6 GB of memory. Nothing failed. Untracked dotfiles and a `scripts` device file appeared in the repo root before I started; they come from the sandbox, not this run, and I left them alone.

## End of run

86 turns, 99 minutes, $8.93 at API prices, result: success.
