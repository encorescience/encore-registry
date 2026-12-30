# jacobsen-2022-mobile · verifier-1 · run 52678942760

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc paper/* *.py *.ipynb *.y* *.json 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat jacobsen-2022-mobile.yaml
```

```
<persisted-output>
Output too large (52.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/91035a2b-0eee-44bd-bd48-d40cbf8bf137/tool-results/bkc4eizw8.txt

Preview (first 2KB):
# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
# captures differences of walking over even and uneven terrain but not of single and dual-task
# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
# article's figures were not at hand; their legends were. No claim rests on a value that only a
# figure shows. The dataset's data and files were not looked at.
#
# Code read:
# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat gaiteeg.py
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/91035a2b-0eee-44bd-bd48-d40cbf8bf137/tool-results/bahm7dbes.txt

Preview (first 2KB):
"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).

Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.

Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.

- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
nb=json.load(open('reproduce_jacobsen_2022_mobile.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT',o['output_type'])
        if 'text' in o: print(''.join(o['text'])[:12000])
        elif 'data' in o:
            print(list(o['data'])); print(''.join(o['data'].get('text/plain',''))[:6000])
        else: print(o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/91035a2b-0eee-44bd-bd48-d40cbf8bf137/tool-results/b1yfjr6wc.txt

Preview (first 2KB):
  1752  16570 130127 /tmp/claude-1001/nb.txt

##### [0] markdown
# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).

Dataset version. Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.

Claims. They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.

Files read. From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.

From outside the dataset. The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent**

Outputs persist to files; reading them in chunks with Read.

**Agent calls Read**

```json
{
 "file_path": "jacobsen-2022-mobile.yaml",
 "allow_large": true
}
```

```
1	# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
2	# captures differences of walking over even and uneven terrain but not of single and dual-task
3	# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-29, protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
9	# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
10	# article's figures were not at hand; their legends were. No claim rests on a value that only a
11	# figure shows. The dataset's data and files were not looked at.
12	#
13	# Code read:
14	# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
15	#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
16	#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
17	#   tables were read (group statistics), not the data stored in them.
18	# - github.com/NadineJac/gaitEEGfootprint, tag v1.2 (commit 8788f1a), "the footprint code":
19	#   the folder gaitEEGfootprint_lite is the one the analysis code uses.
20	# - github.com/NadineJac/gaitEEG_postICAopt (commit b05a668), "the pipeline comparison code":
[... 739 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "gaiteeg.py",
 "allow_large": true
}
```

```
1	"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).
2	
3	Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
4	1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.
5	
6	Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
7	stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
8	code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.
9	
10	- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
11	  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
12	  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
13	  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
14	- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
15	- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
16	- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
17	  defaults of clean_rawdata 2.3.
18	
19	Substitutions, as the MATLAB tools cannot run here: extended Infomax by Picard for AMICA (both are
20	maximum-likelihood ICA; only eye components are removed), ONNX IClabel (same network), an own
[... 822 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l $TMPDIR/nb.txt; echo $TMPDIR
```

```
1752 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039
4	
5	This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).
6	
7	Dataset version. Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.
8	
9	Claims. They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.
10	
11	Files read. From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.
12	
13	From outside the dataset. The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of [Brainstorm](https://github.com/brainstorm-tools/brainstorm3) at commit c7a8356.
14	
15	| Claim | Finding | Here |
16	|---|---|---|
17	| `terrain-difficulty-rating` | Uneven terrain is rated harder to walk on (medians 2 and 1) |
[... 1736 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in 'numpy scipy pandas mne picard asrpy sklearn mne_icalabel onnxruntime'.split():
    try: print(m, importlib.import_module(m).__version__)
    except Exception as e: print(m,'ERR',repr(e)[:80])"
which pdftotext
mkdir -p $TMPDIR/code; cd $TMPDIR/code
for r in gaitEEG_task_terrain/v1.0.1 gaitEEGfootprint/v1.2; do n=${r%%/*}; t=${r##*/}; curl -sL -m 120 https://codeload.github.com/NadineJac/$n/tar.gz/refs/tags/$t | tar xz && echo ok $n; done; ls; find . -type f | grep -v -i '\.png' | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds003039\",tag:\"1.0.2\"){files(recursive:true){filename size urls}}}"}' > $TMPDIR/f102.json; python3 -c "
import json,urllib.request,io,pandas as pd
f=json.load(open('$TMPDIR/f102.json'))['data']['snapshot']['files']
print(len(f)); 
for x in f:
    if x['filename'].startswith(('sub-001','sub-018')) or '/' not in x['filename'] or x['filename'].startswith(('code','stim','source','deriv')): print(x['filename'],x['size'])
g=lambda s,k: pd.read_csv(io.BytesIO(urllib.request.urlopen(next(x['urls'][0] for x in f if x['filename'].startswith(s) and x['filename'].endswith(k))).read()),sep='\t')
e=g('sub-001','electrodes.tsv'); c=g('sub-001','channels.tsv')
print(e.to_string()); print(list(e.name[:64])==list(c.name[:64])); print(c.head(3)); print(c.tail(4))
for s in range(1,20):
    try: print(s, list(g(f'sub-{s:03d}','channels.tsv').name[:64])==list(e.name[:64]), end=' ')
    except Exception as x: print(s,x)
"
```

Result: the fetched text is not kept.

**Agent**

Nothing is installed here, so I'll make a throwaway virtual environment to test the helper functions.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numpy scipy pandas mne scikit-learn 2>&1 | tail -3; v/bin/pip -q install python-picard asrpy 2>&1 | tail -3; v/bin/pip list 2>/dev/null | grep -i -E "numpy|scipy|mne|asr|picard"; which pdftotext; v/bin/pip -q install pypdf 2>&1|tail -1
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain-1.0.1; for f in codebase/gait_ersp.m codebase/specPCAdenoising.m codebase/baselineF.m codebase/validStrides.m codebase/ASR.m task_sPCA_sensor.m task_rawERSP_sensor.m naj_neurCorGait_config.m; do echo "=== $f"; cat $f; done | cut -c1-220
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain-1.0.1; for f in task_footprint.m task_ERSP_stats.m task_clusterEffectSize.m task_prep_ICA.m task_ICA_decomp.m task_ICA_rej.m task_prepKernel_BS.m task_GA_ERSP_projectSources.m; do echo "=== $f"; cat $f; done | cut -c1-220; cat ../gaitEEGfootprint-1.2/gaitEEGfootprint_lite/*.m
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
asrpy              0.0.8
mne                1.13.2
numpy              2.6.0
python-picard      0.8.3
scipy              1.18.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
Shell cwd was reset to
```

```
=== codebase/gait_ersp.m
function [Gait_avg, ERDS, GPM, cycle_cnt, si] = gait_ersp(EEG_block, F_Rest,...
    N_freq, f_axis, FWHM,...
    gait_event,gait_timeNextHs, gait_event_order)
%UNTITLED Summary of this function goes here
%   Detailed explanation goes here

% add documentation here
N_chan = EEG_block.nbchan;
timeNextHs = gait_timeNextHs*EEG_block.srate; % time of next RHS in s

data = permute(EEG_block.data, [2, 1]); % pnts x chans! --> BS way?
% CAR (common average refrence), make sure you have 'clean' data before
data = bsxfun(@minus, data, mean(data,2));

% time frequency transform
TF = morlet_transform_fast(data,[0,1/EEG_block.srate],f_axis,1, FWHM,'n');
TF = abs(TF); %take magnitude (not power), pnts x chans x freqs

idxHS = find(strcmp({EEG_block.event.type}, gait_event));
[... 666 more lines not kept]
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/91035a2b-0eee-44bd-bd48-d40cbf8bf137/tool-results/bboeipj76.txt

Preview (first 2KB):
=== task_footprint.m
function task_footprint(sii, PATH, cfg)
% Calculate gait-related artifact footprint with and without artifact
% attenuation. Footprint calculated with
% https://github.com/NadineJac/gaitEEGfootprint/tree/master/gaitEEGfootprint_lite
% and described in: Jacobsen NSJ, Blum S, Witt K, Debener S.
% A walk in the park? Characterizing gait-related artifacts in mobile EEG recordings.
% Eur J Neurosci. 2020;
%
% load file_in from PATHIN and store file_out in PATHOUT. Reports saved as
% reportNames
%
% INPUT
% - sii: vector of subject IDs to be processed
% - PATH:   structure with all paths leading to diff processing steps
% generated in naj_neurCorGait_paths
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain-1.0.1; grep -v '^ *%' task_footprint.m | sed -n '15,110p' | cut -c1-180; for f in task_ERSP_stats.m task_clusterEffectSize.m task_prepKernel_BS.m plot_ERSP_stats.m; do echo "=== $f"; grep -v '^ *%' $f | cut -c1-180; done | head -330
```

```
runScript = naj_scriptModified([mfilename('fullpath'),'.m'], file_out);
    
    if runScript
        
        load(file_in);
        
        if contains(file_in, 'raw') % use uncorrected data
            ERSP = permute(gaitERSP.ERSP_uncor(:,cfg.idx_EEG_chan,:,:), [2 3 1 4]);
        else % otherwise data after sPCA
            ERSP = permute(gaitERSP.ERSP(:,cfg.idx_EEG_chan,:,:), [2 3 1 4]);
        end
        
        for si = sii % subject loop
            ERSPsi = ERSP(:,:,:,si); % get subjects data
            
            feature(si,1) = B_Rfreq(ERSPsi);
            
            feature(si,2) = C_lateralPowRatio(ERSPsi, cfg.lateralChanIdx);
            
            feature(si,3) = D_neckChanRatio(ERSPsi,cfg.neckChanL, cfg.neckChanR, cfg.pntsLHS, cfg.pntsRHS);
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat gaitEEGfootprint-1.2/gaitEEGfootprint_lite/{B,C,D,E,F}_*.m | grep -v '^%' ; cd gaitEEG_task_terrain-1.0.1; for f in task_prep_ICA.m task_ICA_decomp.m task_ICA_rej.m; do echo "=== $f"; grep -v '^ *%' $f | sed -n '15,140p'| cut -c1-160; done
```

```
function R = B_Rfreq(TFdata)


narginchk(1,1)

dat = squeeze(mean(TFdata));                % average over channels
Z = atanh(corr(dat','type', 'Pearson'));    % z transformed pearson correlation
triuZ = triu(Z,1);                          % only keep upper triangle of correlation matrix (w/o diagonal)
meanZ = sum(triuZ,'all')/sum(triuZ~=0, 'all');% average all nonzero elements
meanR = tanh(meanZ);                        % transform back to r
R = meanR.^2;                               % store squared mean correlation --> coefficient of Determination

endfunction [powRatio] = C_lateralPowRatio(TFdata, lateralChanIdx)


narginchk(2,2)

if any(~ismember(lateralChanIdx, 1:size(TFdata,1)))
    error('Some central channel indices exeed the numer of channels in the EEG data (dimension 1)');
end
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,urllib.request,io,sys
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
f=json.load(open('/tmp/claude-1001/f102.json'))['data']['snapshot']['files']
print(len(f))
print([ (x['filename'],x['size']) for x in f if '/' not in x['filename'] or not x['filename'].startswith('sub-')])
print([ (x['filename'],x['size']) for x in f if x['filename'].startswith('sub-001/')])
print('mocap/acc-like:',[x['filename'] for x in f if any(k in x['filename'].lower() for k in('motion','mocap','vicon','acc','foot','beh','stim'))])
def g(s,k):
    return pd.read_csv(io.BytesIO(urllib.request.urlopen(next(x['urls'][0] for x in f if x['filename'].startswith(s) and x['filename'].endswith(k)),timeout=60).read()),sep='\t')
e=g('sub-001','electrodes.tsv'); print(e.to_string())
def one(s):
    n=f'sub-{s:03d}'; c=g(n,'channels.tsv'); el=g(n,'electrodes.tsv')
    return n,list(c.name[:64])==list(e.name[:64]),list(el.name[:64])==list(e.name[:64]),len(c)
with ThreadPoolExecutor(6) as p:
    for r in p.map(one,range(1,20)): print(r)
print(g('sub-001','channels.tsv').iloc[[0,1,2,23,64,65,66]].to_string())
E
$TMPDIR/v/bin/python -I $TMPDIR/meta.py
```

```
160
[('CHANGES', 420), ('README', 281), ('dataset_description.json', 552), ('.gitattributes', 284), ('participants.json', 519), ('participants.tsv', 322), ('.datalad/.gitattributes', 125), ('.datalad/config', 63)]
[('sub-001/eeg/sub-001_task-neurCorrYoung_channels.tsv', 994), ('sub-001/eeg/sub-001_task-neurCorrYoung_coordsystem.json', 99), ('sub-001/eeg/sub-001_task-neurCorrYoung_eeg.fdt', 402013936), ('sub-001/eeg/sub-001_task-neurCorrYoung_eeg.json', 581), ('sub-001/eeg/sub-001_task-neurCorrYoung_eeg.set', 13225096), ('sub-001/eeg/sub-001_task-neurCorrYoung_electrodes.tsv', 1344), ('sub-001/eeg/sub-001_task-neurCorrYoung_events.json', 5062), ('sub-001/eeg/sub-001_task-neurCorrYoung_events.tsv', 279959)]
mocap/acc-like: []
     name     x     y     z
0     Fp1  0.95  0.31  0.00
1      Fz  0.71 -0.00  0.71
2      F3  0.67  0.55  0.50
3      F7  0.59  0.81  0.00
4      F9  0.54  0.74 -0.39
5     FT9  0.28  0.88 -0.39
6     FC1  0.37  0.36  0.86
7      C3  0.00  0.71  0.71
8      T7  0.00  1.00  0.00
9     TP9 -0.28  0.88 -0.39
10    CP5 -0.33  0.87  0.36
11    CP1 -0.37  0.36  0.86
12     Pz -0.71 -0.00  0.71
13     P3 -0.67  0.55  0.50
14     P7 -0.59  0.81  0.00
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -I - <<'E'
from pypdf import PdfReader
r=PdfReader('paper/10.3389-fspor.2022.945341.supp-Data_Sheet_1.pdf')
print('\n'.join(p.extract_text() for p in r.pages)[:26000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, gaiteeg as g, pandas as pd, time
from scipy import stats
rng=np.random.default_rng(0)
# rm_anova vs classical SS
y=rng.normal(size=(12,4))+[0,.3,.8,1.4]
r=g.rm_anova(y); Y=y.reshape(12,2,2); gm=Y.mean()
A=Y.mean(2);ssA=24*((A.mean(0)-gm)**2).sum(); err=2*((A-A.mean(1,keepdims=True)-A.mean(0)+gm)**2).sum()
print('anova F terrain',r.F['terrain'], ssA/(err/11), 'eta',r.eta2p['terrain'],ssA/(ssA+err))
# wavelets
n=2500; w=g.wavelets(n); t=np.arange(n)/250
for f,a in ((10,3.),(30,3.)):
    m=g.magnitude((a*np.sin(2*np.pi*f*t)).astype(np.float32),w); print('sine',f,'peak bin',g.FREQS[m[:,1000:1500].mean(1).argmax()],'amp',m[:,1000:1500].mean(1).max())
imp=np.zeros(n,np.float32); imp[1250]=1; m=g.magnitude(imp,w)
for f in (4,10,30):
    q=m[f//2-1]; print('FWHM',f,(q>q.max()/2).sum()/250,'expected',np.log2(f)/f)
# filters
for h,args in (('hp.2',(0.2,)),('hp1',(1,)),('hp2',(2,))):
    T=np.arange(0,120,1/250); 
    for f in (args[0]/2,args[0]):
        s=np.sin(2*np.pi*f*T)[None].astype(np.float32); o=g.highpass(s,args[0]); print(h,f,'gain',round(float(o[0,10000:20000].std()/s[0,10000:20000].std()),3),end=' ')
print()
# gait_ersp with known modulation at 20 Hz
fs=250; dur=400; T=np.arange(0,dur,1/fs); x=rng.normal(size=(4,len(T))).astype(np.float32)
hs=np.arange(110,200,1.1); st=[]
env=np.ones_like(T); wk=T>=100; ph=((T-110)/1.1)%1; env[wk]=2*(1+.4*np.cos(2*np.pi*(ph[wk]-.08)))
x[0]+=20*env*np.sin(2*np.pi*20*T)
segs={'ST even':(105,205),'DT even':(210,250),'ST uneven':(260,300),'DT uneven':(310,350)}
for c,(a,b) in segs.items():
    h=110+1.1*np.arange(np.ceil((a+1-110)/1.1),np.floor((b-1-110)/1.1)); 
    for i,j in zip(h[:-1],h[1:]): st.append(dict(cond=c,start=i,stop=j,plausible=True))
st=pd.DataFrame(st)
o=g.gait_ersp(x,0,(10,90),segs,st,{'350':(350,0,'plausible')},np.abs(x).max(0),center=False)['350']
m=o['all'][:,0,9]; print('ERSP 20Hz mean dB',m.mean(),'expect ~',20*np.log10(2),'peak % ',m.argmax()+1,'expect 8; kept',o['kept'])
# spca
E=rng.normal(size=(100,64,30)); E+=5*rng.normal(size=(1,64,1)); a,c=g.spca(E,[E]); print('spca broadband sd before/after',E.mean((0,2)).std(),a.mean((0,2)).std(), np.allclose(a,c[0]))
# cluster test false-positive rate on smooth noise + detection
from scipy.ndimage import gaussian_filter
k=0;t0=time.time();N=150
for i in range(N):
    d=gaussian_filter(rng.normal(size=(15,18,100)),(0,1.2,5)); c=g.cluster_test(d,rng,n_perm=500)[1]; k+=bool(c) and c[0]['p']<.05
print('cluster FPR',k/N,time.time()-t0)
d=gaussian_filter(rng.normal(size=(15,18,100)),(0,1.2,5)); d/=d.std(); d[:,7:12,3:16]+=1.5; t,c=g.cluster_test(d,rng); print('effect',c[0]['p'],c[0]['mask'].sum(), 't ok',np.allclose(t,stats.ttest_1samp(d,0).statistic))
# zapline
s=rng.normal(size=(20,250*300)); mix=rng.normal(size=(20,1)); L=s+3*mix*np.sin(2*np.pi*50*np.arange(s.shape[1])/250)
z,rem=g.zapline(L.astype(np.float32)); from scipy import signal
f,p0=signal.welch(s,250,nperseg=500);_,p1=signal.welch(L,250,nperseg=500);_,p2=signal.welch(z,250,nperseg=500)
i=np.argmin(abs(f-50)); print('50Hz clean/line/zap',p0[:,i].mean(),p1[:,i].mean(),p2[:,i].mean(),'removed',rem,'48',p0[:,i-4].mean(),p2[:,i-4].mean(),'20Hz',p0[:,40].mean(),p2[:,40].mean())
# strides
ev=pd.DataFrame([(0,'start_easy')]+[(1+i*.25,g.ORDER[i%4]) for i in range(17)]+[(6,'end_easy')],columns=['onset','name'])
for q,kk in enumerate(('easy_button','difficult','difficult_button')): ev=pd.concat([ev,pd.DataFrame([(10+q,'start_'+kk),(10.5+q,'end_'+kk)],columns=['onset','name'])],ignore_index=True)
s=g.strides(ev); print('strides',len(s),s.plausible.all())
E
$TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
anova F terrain 26.156178823612528 26.156178823612514 eta 0.7039523344900697 0.7039523344900694
sine 10 peak bin 10 amp 1.5
sine 30 peak bin 30 amp 1.5
FWHM 4 0.5 expected 0.5
FWHM 10 0.332 expected 0.3321928094887362
FWHM 30 0.164 expected 0.1635630198536173
hp.2 0.1 gain 0.499 hp.2 0.2 gain 0.996 hp1 0.5 gain 0.5 hp1 1 gain 0.996 hp2 1.0 gain 0.5 hp2 2 gain 0.997 
ERSP 20Hz mean dB 5.74734 expect ~ 6.020599913279624 peak %  9 expect 8; kept [87 33 32 33]
spca broadband sd before/after 5.385509147287975 4.203161540562129e-05 True
cluster FPR 0.06 4.629247426986694
effect 0.016495876030992253 65 t ok True
50Hz clean/line/zap 0.007877894820558399 5.779942562300762 0.0074259294 removed [1, 1] 48 0.008096660124327974 0.0076662255 20Hz 0.008109202550071503 0.007944189
strides 4 True
```

**Agent calls Bash**

```bash
cat > $TMPDIR/k.py <<'E'
import numpy as np,io,urllib.request,json
from scipy.io import loadmat
d='/tmp/claude-1001/code/gaitEEG_task_terrain-1.0.1/'
k=loadmat(d+'BS_kernel.mat',squeeze_me=True,struct_as_record=False)
print([x for x in k if x[0]!='_']); K=k['Inv_kernel']; print(K._fieldnames, K.GoodChannel, getattr(K,'Whitener',np.zeros(0)).shape)
for key in k:
    if key[0]!='_' and key!='Inv_kernel': print(key, getattr(k[key],'_fieldnames',type(k[key])))
M=K.ImagingKernel; print('sum over channels rel.',np.abs(M.sum(1)).max()/np.abs(M).max())
p=loadmat(d+'naj_neurCorGait_info.mat',squeeze_me=True,struct_as_record=False); print([x for x in p if x[0]!='_'])
q=p['procInfo']; print(q[0]._fieldnames)
for x in q: print(getattr(x,'ID',None),getattr(x,'rmChanNum',None),getattr(x,'rmChanLab',None),getattr(x,'IC_num',None),getattr(x,'IC_eye',None),getattr(x,'numStrides',None),getattr(x,'numValidStrides',None))
s=loadmat(d+'dummy_data_BS_headmodel.set',squeeze_me=True,struct_as_record=False); e=s.get('EEG'); ch=(e.chanlocs if e is not None else s['chanlocs'])
lab=[c.labels for c in ch]; print(lab)
e=None
v=loadmat('/tmp/claude-1001/code/gaitEEG_task_terrain-1.0.1/cfg_depT_surface.mat',squeeze_me=True,struct_as_record=False)
def show(o,i=0):
    for f in getattr(o,'_fieldnames',[]):
        a=getattr(o,f)
        if hasattr(a,'_fieldnames'): print(' '*i+f); show(a,i+2)
        else: print(' '*i+f,'=',str(a)[:80])
show(v['stats'])
# peak vertex location per channel, to check order
A=loadmat(io.BytesIO(urllib.request.urlopen("https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/c7a8356442d100f2986785a2685c1de263cd7f78/defaults/anatomy/ICBM152/tess_cortex_pial_low.mat").read()),squeeze_me=True)
V=A['Vertices']
for n in ('Cz','Oz','Fpz','T7','T8','C3','C4','PO9'):
    i=lab.index(n); w=np.argsort(-np.abs(M[:,i]))[:100]; print(n,V[w].mean(0).round(3))
E
$TMPDIR/v/bin/python -I $TMPDIR/k.py; curl -s https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/statistics/statcondfieldtrip.m | grep -n -i -E "tail|alpha|numrand|naccu|clusteralpha|minnb" | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 "https://api.osf.io/v2/nodes/a8qcm/files/osfstorage/" | python3 -c "
import json,sys
d=json.load(sys.stdin); print([ (x['attributes']['name'],x['attributes']['kind']) for x in d.get('data',[])], d.get('errors'))"
curl -s -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds003039\"){snapshots{tag}} snapshot(datasetId:\"ds003039\",tag:\"1.0.0\"){files(recursive:true){filename size}}}"}' | python3 -c "
import json,sys
d=json.load(sys.stdin)['data']; print(d['dataset']); f=d['snapshot']['files']; print(len(f)); print(sorted({x['filename'].split('_')[-1] for x in f}))"
mkdir -p $TMPDIR/pica; cd $TMPDIR/pica; curl -sL -m 120 https://codeload.github.com/NadineJac/gaitEEG_postICAopt/tar.gz/b05a668 | tar xz; find . -type f | grep '\.m$'; grep -rn -i -l "clust" . --include=*.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/statistics/statcondfieldtrip.m | sed -n '35,60p;150,200p;205,320p'; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/20200101/ft_statistics_montecarlo.m | grep -n -A12 "correcttail" | sed -n '1,110p'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/pica/gait*; for f in task_clean_c.m task_gaitERSP_clean.m task_GA_gaitERSP_clean.m task_GA_footprint.m; do echo "=== $f"; grep -v '^ *%' $f | cut -c1-170; done | head -420
```

```
=== task_clean_c.m
function task_clean_c(sii, PATH, cfg)

PATHIN = PATH.gaitERP;
PATHOUT = PATH.clean_c;

file_out = fullfile(PATHOUT,[cfg.study_name, '.study']); % output file

STUDY = []; CURRENTSTUDY = 0; ALLEEG = []; EEG =[]; CURRENTSET=[];
df = [];
for si = sii
    ID = sprintf('sub-%03d',si);
        
    file_in = fullfile(PATHIN, ID,[ID,'_gaitERP.set']);
    
        df{end+1} = {'index', si,...
            'load', file_in,...
            'subject', ID,...
            'session', 1,...
            'run', 1};
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -m 60 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/ft_statistics_montecarlo.m | grep -n -i "correcttail\|cfg.alpha\|prob" | head -60; curl -s -m 60 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/private/clusterstat.m | grep -n -i "tail\|prb_\|min(" | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/pica/gait*; grep -v '^ *%' naj_postICAopt_master.m | cut -c1-170 | head -120; grep -n "V_tsh\|fmin\|clust\|f_axis\|FWHM\|freqrange\|weights\|thresh\|RV\|rv" naj_postICAopt_config.m; for f in task_gaitERSP_cluster.m task_GA_gaitERSP_cluster.m task_clean_d.m; do echo "=== $f"; grep -v '^ *%' $f | cut -c1-170; done | head -230
```

```
PATH = naj_postICAopt_paths; %'LAPTOP-796NEANK',DESKTOP-5V16SQU --> define for further machines
cfg  = naj_postICAopt_config(fullfile(PATH.config, 'naj_postICAopt_cfg.mat')); % processing params
sii  = cfg.subjects;

task_gaitERSP_raw(sii, PATH, cfg); % time-frequency decomposition of raw data

fieldName = 'clean_a';
task_clean_a(sii, PATH, cfg); % reject ICA components
task_gaitERSP_clean(sii, PATH, cfg, fieldName);% time-frequency decomposition
task_GA_gaitERSP_clean(sii, PATH, fieldName); % aggregate over subjects

fieldName = 'clean_b';
task_clean_b(sii, PATH, cfg); % reject ICA components
task_gaitERSP_clean(sii, PATH, cfg, fieldName);% time-frequency decomposition
task_GA_gaitERSP_clean(sii, PATH, fieldName); % aggregate over subjects

task_gaitERP(sii, PATH, cfg); 

fieldName = 'clean_c';
task_clean_c(sii, PATH, cfg); % cluster data
[... 185 more lines not kept]
```

**Agent**

## A. Outcomes

The main sample is 16 distinct recordings for behaviour and 15 for EEG. All 30 claims are listed: 16 reproduced, 11 partially reproduced, 2 not reproduced, 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| terrain-difficulty-rating | reproduced | Medians are 2 and 1, T = 171, p = 0.00015, R = 1 (cell 15). The ratings come from the authors' JASP file, not the dataset. |
| stride-time-terrain | reproduced | p = 3.7e-7, ηp² = 0.830 and d = −2.14, both within tolerance (cell 17). With 19 restored people d = −1.87, outside tolerance. |
| stride-time-task | partially_reproduced | The effect holds (p = 0.0009). ηp² = 0.532 (needs 0.54 or more) and d = −1.03 (needs 1.07 or more in size) both miss (cell 19). The paper's values return only with its repeated recordings. |
| stride-time-no-interaction | reproduced | p = 0.25; every sample gives p ≥ 0.13 (cell 21). |
| stride-variability-terrain | partially_reproduced | p = 0.009 in the claimed direction, but ηp² = 0.374 and d = −0.75 miss (cell 23). |
| stride-variability-no-task-effect | reproduced | p = 0.17 (cell 25). One variant (19 restored, time limits only) gives p = 0.048. |
| stride-variability-no-interaction | reproduced | p = 0.77 (cell 27). |
| gait-detection-accuracy | blocked (data_missing) | There is no motion capture in snapshots 1.0.0 or 1.0.2, or in the OSF record. |
| gait-cycles-detected | reproduced | Reading (a) gives 211.2, 227.6, 236.5, 191.6 and 189.2, all within tolerance (cell 29). |
| eeg-preprocessing-yield | partially_reproduced | Six of seven values fit. Channels removed average 4.3, against 2 ± 0.5 (cell 34). |
| gpm-cz-pattern-all-conditions | reproduced | All signs hold in all four conditions, all variants and all seeds (cell 37). The ST-even beta effect is tiny (−0.07 and +0.03 dB). |
| gpm-terrain-effect | reproduced, fragile | p = 0.008, 20–28 Hz, 4–16% (cell 39). It becomes p = 0.087 once two misaligned gait clocks are corrected (B1). |
| gpm-terrain-cluster | partially_reproduced | Placement and signs hold under every seed. d = 1.313 fits under the first seed, but three of five seeds give 1.39–1.43, above 1.342 (cell 41). The beta cluster is gone after clock correction. |
| gpm-no-task-effect | reproduced, fragile | p = 0.15 (cell 43). It is significant in five of eleven variants, including all three with the released code's settings. |
| gpm-no-interaction | reproduced, fragile | p = 0.26 (cell 45). It fails with 19 different people (p = 0.019). |
| gpm-modulation-greater-uneven | reproduced | Alpha and beta are larger on uneven terrain under both readings (cell 47). Across participants, p = 0.23 and 0.14. |
| terrain-cluster-topography | not_reproduced | The largest absolute difference is at I1 (−0.39 dB), ahead of Cz (+0.35), under all five seeds (cell 49). Cz is the largest positive difference. |
| terrain-cluster-sources | partially_reproduced | The peak is in the left lingual region. The sensorimotor/cortex ratio is 0.935, below 1 (cell 51). |
| footprint-features-decrease | reproduced | All five features fall in every variant (cell 54). |
| footprint-distance | partially_reproduced | The test holds, but the median is 2.11 against 2.94 ± 0.294. No variant exceeds 2.30 (cell 56). |
| ersp-cz-power-decreases | not_reproduced | Only two of six band values are below 0 dB under either reading (cell 58). The released code's settings reach four or five. |
| ersp-double-support-broadband-reduced | reproduced | Reading (a) goes from 2.02 to 0.43 dB and (b) from 0.84 to 0.08, in 15 of 15 participants (cell 60). |
| ersp-beta-topography | partially_reproduced | Parts 1 to 3 hold, but the minimum is at Cz, not a parietal channel (cell 62). Part 3 is marginal (−0.058 dB). |
| ersp-beta-sources | partially_reproduced | Temporal and occipital activity fall. Afterwards limbic (43) and occipital (35) exceed parietal (28) (cell 64). |
| gpm-cz-artifact-attenuation-pattern | reproduced | All signs match in every variant and seed (cell 66). |
| gpm-cz-spectra-high-frequency-reduction | partially_reproduced | The reduction is larger above 30 Hz (0.435 against 0.069 dB). The low band is not negligible: ratios are 0.159 and 0.169, limit 0.10 (cell 68). |
| gpm-beta-topography | partially_reproduced | The neck mean falls from 1.39 to 0.36 and stays above the median. The highest non-neck channel is Oz, together and in each condition (cell 70). |
| gpm-beta-sources | reproduced | Occipital is highest without attenuation (82) and falls to 19 (cell 72). |
| supp-pipeline-comparison | partially_reproduced | E has the largest decrease, but only 4 of 10 values fit (cell 76). D beats E under one of five clustering seeds. |
| supp-dipolar-clustering-similar | reproduced, weak | Both windows are positive (+0.071 and +0.006 dB) (cell 78). The second is near zero, and one of five seeds is only partial. |

## B. Problems

1. **[affects a conclusion] Two recordings enter the main EEG analysis with wrong gait timing** (cells 9, 10, 32).
   - In sub-017, head-acceleration locking is 0.01–0.10, against 0.64 or more in the well-timed recordings. In sub-011 the phase lag drifts from 0.16 to 0.44 of a stride.
   - Keeping the stored events follows the criterion and is stated. But these two people's gait-cycle maps are not aligned to real heel strikes.
   - Correcting them changes gpm-terrain-effect from p = 0.008 to 0.087, and removes the beta cluster and its topography.
   - With 19 people and corrected clocks the significant cluster is at 6–14 Hz, 22–45%, not in beta. The conclusion must say this.

2. **[affects a conclusion] The choice of sample decides several outcomes** (cells 12, 32).
   - Dropping the repeated recordings is right, and the evidence is strong: identical checksums, and identical rows in the authors' file.
   - It leaves 15 people, so the "no effect" claims have less power than in the paper.
   - The 19 restored people change gpm-no-interaction to not reproduced and terrain-cluster-topography to reproduced. They also move stride-time-terrain outside tolerance.

3. **[affects a conclusion] The d of the terrain cluster depends on the random draw in channel rejection** (cell 41). Three of five seeds fall outside tolerance. Reporting only the first seed's "reproduced" would overstate the result.

4. **[affects a conclusion] Channel rejection removes about twice as many channels as the paper** (`bad_channels`, cell 32).
   - The mean is 4.3 and the maximum 9, against 2 and 5. Fz is rejected in 12 of 19 recordings.
   - By reading, the function follows clean_rawdata's rule and defaults, and seeds do not explain the gap. The cause is not investigated.
   - It decides eeg-preprocessing-yield and feeds every EEG result.

5. **[does not affect a conclusion] The claims file and notebook misdescribe the significance level of the authors' cluster test** (gpm-terrain-effect criterion, `cluster_test`).
   - EEGLAB 2020.0 sets `correcttail = 'alpha'`. FieldTrip then returns one-tail p-values without doubling them.
   - The authors' scripts threshold those at 0.05, which is a two-sided level of 0.10. The notebook doubles p.
   - Halving p leaves the main outcomes unchanged: terrain 0.004, task 0.075, interaction 0.13.
   - It would make the clock-corrected terrain test significant (about 0.044), in a 6–10 Hz cluster. The "released code" rows therefore do not reproduce the authors' decision rule.

6. **[does not affect a conclusion] The printed values for pipelines C and D probably come from a bug the notebook does not mention** (cell 76).
   - In `task_gaitERSP_cluster.m`, `pop_subcomp(EEG, find(kpClust), 0)` removes the first one or few components instead of keeping the cluster.
   - This would explain why the printed C and D rows look like raw data, while the notebook's do not (feature C is 1.03 and 1.00, against 1.94 and 1.79).
   - The notebook follows the supplement's text, which is right. C and D values are not among the ten judged.

7. **[affects a conclusion] The topography claim turns on using absolute differences** (cell 49).
   - The notebook follows the criterion. The paper does not say whether "greatest effect" is signed.
   - On the signed reading, Cz is the largest in the main analysis and all seeds. That reading should be stated beside the outcome.

8. **[does not affect a conclusion, as far as shown] ICA convergence is not reported** (`decompose`).
   - Picard replaces AMICA and is capped at 100 full-data iterations. `n_iter` is stored but never printed.
   - The substitution is stated and reasonable, since only eye components are removed. Fewer muscle components pass 90% than in the paper (2.53 against 6.74), which bears on pipeline B.

9. **[does not affect a conclusion] ersp-cz-power-decreases depends on two code faults** (cell 58).
   - Averaging rejected strides as zeros lowers the ERSPs, and the zapline output is discarded.
   - With both included the claim becomes partially reproduced. This is a likely source of the paper's result and worth stating.

**Checks that passed**
- **Synthetic tests:** `rm_anova`, wavelet width and amplitude, high-pass gains, stride resampling, `spca`, `zapline` and `strides` behaved as expected. `cluster_test` gave 6% false positives in 150 null runs.
- **Against the authors' code:** footprint channels, sample windows and formulas match.
- **Channel order:** it is identical in all 19 channel tables and matches the source-kernel template's channel list. The notebook never checks this.
- **Data origin and leakage:** results derive from loaded data. The typed-in numbers are the paper's values and tolerances. No train/test split is involved.

**Blocked claim**
- I listed the files of 1.0.0 and 1.0.2 through the API. They hold only EEG, events, channel, electrode and participant files.
- The OSF top level holds four experiment scripts and a stimuli folder.
- Channel tables list 64 EEG and 3 head-acceleration channels. Sub-018 has six undocumented extra channels, but without motion capture no part of the claim can be tested.

## C. What I could not check

- **ICA convergence and eye-component choice:** print `n_iter`, the final gradient, and the IClabel eye probabilities per recording.
- **Why Fz and others are rejected:** print, per channel, the share of windows below 0.8 correlation and the line-noise z. A comparison with clean_rawdata itself on one recording would help.
- **How much each misaligned recording drives the terrain effect:** add a run without sub-011 and sub-017, and a leave-one-out table of p, cluster extent and d.
- **Clock correction:** print the locking and lag of these two per condition after correction. Only pooled values are shown.
- **The authors' decision rule:** print undoubled p-values for the released-code rows.
- **ASR, IClabel, dipole fits and clustering:** I read these but did not run them. A comparison of `asr` with the asrpy or MATLAB output on one segment would settle the first.
- **The real data path:** I did not download recordings or re-run the notebook, so I rely on its printed outputs.

## End of run

27 turns, 4 minutes, $2.42 at API prices, result: success.
