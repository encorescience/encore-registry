# holtze-2021 · author · run 51940700449

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper claims entries tools docs
```

```
<persisted-output>
Output too large (68.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afcd328-59f7-4241-aeb6-178ada79e65b/tool-results/bzd5hoas3.txt

Preview (first 2KB):
Sat Dec 26 11:30:09 UTC 2026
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

**Agent calls Bash**

```bash
cat claims/holtze-2021.yaml; cat docs/archives/openneuro.md README.md
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6afcd328-59f7-4241-aeb6-178ada79e65b/tool-results/bseg0wvrg.txt

Preview (first 2KB):
# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
# 15:643705, on OpenNeuro ds003516.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
# Supplementary Figures S1 and S2 with their legends).
#
# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
# 3B, the test of the attended against the ignored increase, any test of the change within one
# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
[... 11 more lines not kept]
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
 "file_path": "claims/holtze-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
2	# 15:643705, on OpenNeuro ds003516.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
7	# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
8	# Supplementary Figures S1 and S2 with their legends).
9	#
10	# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
11	# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
12	# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
13	# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
14	# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
15	# 3B, the test of the attended against the ignored increase, any test of the change within one
16	# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
17	# Also read, for what its functions do: the TBT plugin at v2.5.0 (the version the Methods name;
18	# github.com/mattansb/TBT) and pop_eegfiltnew (github.com/widmann/firfilt, current master).
19	#
20	# Data the paper used: 25 native German speakers, 4 excluded (2 for hearing thresholds, 1 for
[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls . paper claims entries tools docs entries/fouke-2025; wc README.md docs/design.md attempts/fouke-2025-01.yaml entries/fouke-2025/* paper/*; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 45000 paper/10.3389-fnins.2021.643705.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat README.md entry.yaml requirements.in; head -60 omr.py; cd ../..; head -150 attempts/fouke-2025-01.yaml; tail -60 attempts/fouke-2025-01.yaml; ls questions | head -5; ls papers/author-notes papers/datasets/holtze-2021.yaml; cat papers/datasets/holtze-2021.yaml; ls attempts | grep holtze
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,sys
q='{ snapshot(datasetId: "ds003516", tag: "%s") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
for t in sys.argv[1:]:
    r=requests.post('https://openneuro.org/crn/graphql',json={'query':q%t}).json()
    json.dump(r,open(f"{__import__('os').environ['TMPDIR']}/w/{t}.json",'w'))
    f=r['data']['snapshot']['files']; print(t,len(f),sum(x['size'] for x in f)/1e9,r['data']['snapshot']['description'])
print(requests.post('https://openneuro.org/crn/graphql',json={'query':'{dataset(id:"ds003516"){snapshots{tag created}}}'}).json())
for x in f:
    if '/' not in x['filename'] or '-001' in x['filename'] or 'sub-' not in x['filename']: print(x['filename'],x['size'],x['annexed'],x['id'][:60])
E
which python python3 uv; python3 -c "import requests,mne,numpy,scipy" ; uv run --with requests python $TMPDIR/w/ls.py 1.1.0 1.1.3
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,mne,numpy,scipy
ModuleNotFoundError: No module named 'requests'
Installed 5 packages in 1ms
1.1.0 290 14.451393482 {'Name': 'EEG: Attended Speaker Paradigm (Own Name in Ignored Stream)', 'ReferencesAndLinks': ['tba'], 'HowToAcknowledge': None}
1.1.3 285 14.060346926 {'Name': 'EEG: Attended Speaker Paradigm (Own Name in Ignored Stream)', 'ReferencesAndLinks': ['https://doi.org/10.3389/fnins.2021.643705'], 'HowToAcknowledge': None}
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2021-02-12T16:15:41.000Z'}, {'tag': '1.1.0', 'created': '2021-02-12T18:15:45.000Z'}, {'tag': '1.1.1', 'created': '2021-03-22T08:15:00.000Z'}, {'tag': '1.1.2', 'created': '2022-10-04T08:07:59.000Z'}, {'tag': '1.1.3', 'created': '2022-10-04T08:24:18.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
CHANGES 498 False 511801a3538bebdfb9c3cef21b4981ea46a2f08f
README 1003 False 804be67db89d9bb610a7522952c9282e6beb39a3
dataset_description.json 426 False 81db57e198b373cfa93e79dc0ea830e0dca05e02
.gitattributes 284 False cbe8be6ae0096250c16bdc3640e50742989569e1
participants.json 1188 False 3ebf64c5af516a988425787d2b473f6fe3126e9b
participants.tsv 766 False 513362a928f18d2eaa389cc8f257c50449e85eab
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_channels.tsv 745 False 357b5ac0b4fb37ea48a9b04b8f626815821e32a2
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_coordsystem.json 99 False 091aea35af72e96956afebbbbf33d0b20feba39f
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_eeg.fdt 318501372 True MD5E-s318501372--d1e2d1a35959b2bd756748184454dc26.fdt
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '20,110p' paper/10.3389-fnins.2021.643705.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '20,110p' paper/10.3389-fnins.2021.643705.txt | tail -c +29001 | head -c 29000; grep -n -i "data avail\|zenodo\|openneuro\|github" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/meta.py <<'E'
import requests,json,os,io,scipy.io as sio,pandas as pd,numpy as np
T=os.environ['TMPDIR']+'/w/'
F={t:{x['filename']:x for x in json.load(open(T+t+'.json'))['data']['snapshot']['files']} for t in('1.1.0','1.1.3')}
a,b=F['1.1.0'],F['1.1.3']
print('only110',sorted(set(a)-set(b))); print('only113',sorted(set(b)-set(a))); print('diff',[k for k in a if k in b and a[k]['id']!=b[k]['id']])
g=lambda n,t='1.1.3':requests.get(F[t][n]['urls'][0]).content
for n in['CHANGES','README','dataset_description.json','participants.json','participants.tsv']: print('==',n);print(g(n).decode())
for n in b:
    if 'sub-001/' in n and n.endswith(('json','tsv')): print('==',n);print(g(n).decode()[:2500])
for n in b:
    if n.startswith('stimuli') and n.endswith('.mat'):
        m=sio.loadmat(io.BytesIO(g(n)))
        for k,v in m.items():
            if not k.startswith('__'): print(n,k,v.shape,v.dtype, v if v.size<200 else (v.min(),v.max()))
m=sio.loadmat(io.BytesIO(g('sourcedata/sub-001_ica_weights_and_badcomps.mat')))
for k,v in m.items():
    if not k.startswith('__'): print(k,v.shape,v.dtype,v.ravel()[:60])
E
uv run --with requests,scipy,pandas,numpy python $TMPDIR/w/meta.py
```

```
Downloading numpy (15.0MiB)
Downloading pandas (11.4MiB)
Downloading scipy (33.7MiB)
 Downloaded numpy
 Downloaded pandas
 Downloaded scipy
Installed 10 packages in 31ms
only110 ['stimuli/Block_1_32k.wav', 'stimuli/Block_2_32k.wav', 'stimuli/Block_3_32k.wav', 'stimuli/Block_4_32k.wav', 'stimuli/Block_5_32k.wav']
only113 []
diff ['CHANGES', 'README', 'dataset_description.json']
== CHANGES
1.1.3 2022-10-04
  - deleted audio files
1.1.2 2022-10-04
  - removed audio files
1.1.1 2021-03-22
  - added DOI of paper
1.1.0 2021-02-12
  - Changed name of dataset
Revision history for bjh_name dataset
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sSL -o code.zip https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction/archive/6f8f897ce1989ac1465deb5d3c63f2d8d5c32447.zip; mkdir -p code; unzip -qo code.zip -d code; find code -type f | xargs wc -l; cd code/*/; for f in $(find . -name "bjh_0[0-8]*.m"); do echo "=== $f"; grep -v '^%' $f; done | head -c 28000
```

Result: the fetched text is not kept.

**Agent**

The dataset holds the EEG, events, envelopes, ICA weights and name reports, but no content questionnaire. Next I'm reading the paper's code for the exact steps.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/*/; for f in README.txt bjh_00* bjh_01* bjh_02* bjh_03* bjh_04* bjh_05*; do echo "=== $f"; cat $f; done | head -c 28000
```

```
=== README.txt
This folder contains the analysis pipeline for the manuscript "Are they calling my name? Attention capture is reflected in the neural tracking of attended and ignored speech" (https://doi.org/10.3389/fnins.2021.643705).

The corresponding dataset can be found in the OpenNeuro repository 10.18112/openneuro.ds003516.v1.1.0.

To replicate the analysis use MATLAB R2019b and folow these steps:

1) Download all scripts into one folder.
2) Download the BIDS dataset from 10.18112/openneuro.ds003516.v1.1.0 into a folder that is on the same level as the folder containing the scripts. 
3) Download EEGLAB v13.6.5b and add the respective path within bjh_main_00_BIDS.m. 
4) Download the EEGLAB plugins ICLabel1.2.5, TBT2.5.0, and Viewprops1.5.4 into the plugin folder of EEGLAB v13.6.5b.
4) Within bjh_main_00_BIDS.m specify the name of the folder in which you downloaded the data (BIDS_dataset_folder).
5) Run bjh_main_00_BIDS.m from within the folder containing all scripts. As a result, a folder called analysis will be created on the same level as the data and script folder in which intermediate data and figures will be stored (the intermediate data will amount to 50 GB).

Within bjh_main_00_BIDS.m you can specify the string variable run_mode. Initially, it is set to "reproduce". This will use the ICA decomposed data and reject the components which we identified as artefactual. If you want to run the ICA anew and select artfectual components yourself, you have to change run_mode to "new".

If there are any remaining questions do not hesitate to contact me at bjoern.holtze[at]uol.de.
=== bjh_00_main_BIDS.m
%% bjh_00_main_BIDS
% author: Bjoern Holtze
[... 548 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/*/; for f in bjh_06* bjh_07* bjh_08* extract*; do echo "=== $f"; cat $f; done | head -c 28000
```

```
=== bjh_06_create_struct_name_erp.m
function [] = bjh_06_create_struct_name_erp(PATHIN,PATHOUT,NAMEQUESTPATH,load_name,save_name,incl_subj,con_order)
%% creates a structure containing epochs for Name ERP and info about all subjects
% input:    PATHIN:         [string] path from which .set files will be loaded
%           PATHOUT:        [string] path in which name_struct will be stored
%           NAMEQUESTPATH   [string] path from which info about detecetd names is acquired
%           load_name:      [string] name of .set file to be loaded (without 'subj_x')
%           save_name:      [string] name of struct to be stored
%           incl_subj       [string cell array] all included subjects
%           con_order       [string] condition order of all participants
%                           {'OBOB','BOBO',...}
% 
% STRUCTURE:    data_ob     omni and beam pooled (subject x electrode x frame)
%               data_cob    control words pooled for omni and beam (subject x electrode x frame)
%               data_o      omni (subject x electrode x frame)
%               data_b      beam (subject x electrode x frame)
%               data_co     control omni (subject x electrode x frame)
%               data_cb     control beam (subject x electrode x frame)
%               incl_subj   string cell array with numbers of included subjects
%               con_order   string cell array with condition order of included subjects
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/*/; for f in bjh_09_plot_xcorr_cond_pool.m bjh_09_plot_name_erp_cond_pool.m bjh_09_plot_p3*sep.m bjh_09_plot_xcorr_name_cond_pool.m; do echo "=== $f"; cat $f; done | head -c 29000
```

```
=== bjh_09_plot_xcorr_cond_pool.m
function bjh_09_plot_xcorr_cond_pool(PATHIN,PATHOUT,load_name,save_name,xlim_ms)
%% plots GFP functions of segments not time-locked to name (conditions pooled)
% input:    PATHIN:         [string] path from which .mat files will be loaded
%           PATHOUT:        [string] path in which figure will be stored
%           load_name:      [string] name of .mat file to be loaded 
%           save_name:      [string] name of figure to be stored
%           xlim_ms:        [number] limits of x-axis (in ms)
%           
% 
% author: Bjoern Holtze
% % date: 26.05.2020

    % load xcorr_struct
    load([PATHIN,load_name,'.mat']);
    
    % generate single-subject GFP functions of the cross-correlation function
    gfp_cc_attend = squeeze(std(mean(reshape(xcorr_struct.attend(:,:,:,:,2:5),[21,49,1001,480]),4),1,2));
    gfp_cc_unattend = squeeze(std(mean(reshape(xcorr_struct.unattend(:,:,:,:,2:5),[21,49,1001,480]),4),1,2));
    gfp_cc_control = squeeze(std(mean(reshape(xcorr_struct.control(:,:,:,:,2:5),[21,49,1001,480]),4),1,2));
[... 581 more lines not kept]
```

**Agent**

The code settles the remaining details: boundary-aware filtering, `movmean`, and the envelope indexing. Next I'll build the helper and test it on one or two participants.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ed4e105f429014419d7d85cc21a5c7ea/dataviz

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
cat > $TMPDIR/w/set.py <<'E'
import requests,json,os,io,scipy.io as sio,numpy as np
T=os.environ['TMPDIR']+'/w/'
F={x['filename']:x for x in json.load(open(T+'1.1.3.json'))['data']['snapshot']['files']}
b=requests.get(F['sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_eeg.set']['urls'][0]).content
print(b[:20]); m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
print([k for k in m]); E=m.get('EEG',None)
if E is None:
    E=type('x',(),m)
for k in (E._fieldnames if hasattr(E,'_fieldnames') else m):
    v=getattr(E,k); print(k, v.shape if hasattr(v,'shape') and v.size>5 else str(v)[:150])
for e in list(E.event[:6])+list(E.event[23:30]): print({k:getattr(e,k) for k in e._fieldnames})
print({k:getattr(E.chanlocs[3],k) for k in E.chanlocs[3]._fieldnames})
print([s for s in F if s.endswith('.fdt') and 'eeg' in s][:3], len({F[s]['id'] for s in F if s.endswith('.fdt')}), len([s for s in F if s.endswith('.fdt')]))
E
uv run --with requests,scipy,numpy python $TMPDIR/w/set.py; date -u
cat $TMPDIR/w/code/*/bjh_09_plot_xcorr_name_att_diff_unatt_diff_p3*3d.m | grep -n "corr\|p3_amp\|diff" | head -30
sed -n '1,80p' tools/entry.py; grep -n "tag\|def " tools/entry.py | head -80
```

```
Installed 7 packages in 24ms
b'MATLAB 5.0 MAT-file,'
['__header__', '__version__', '__globals__', 'EEG']
setname subj_01_bjh_name
filename sub-001_task-AttendedSpeakerParadigmOwnName_eeg.set
filepath C:\Users\bjh\Desktop\bjh_name\scripts\..\BIDS\bjh_name\sub-001\eeg
subject []
group []
condition []
session []
comments []
nbchan 49
trials 1
pnts 1625007
srate 500
xmin 0
xmax 3250.012
times (1625007,)
data sub-001_task-AttendedSpeakerParadigmOwnName_eeg.fdt
icaact []
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -m30 "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
mkdir -p entries/holtze-2021; cat > entries/holtze-2021/ownname.py <<'E'
"""Loading and measures for the own-name competing-speaker EEG of OpenNeuro ds003516.

Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Front. Neurosci. 15:643705,
doi:10.3389/fnins.2021.643705.

Every file is read from the pinned snapshot into memory; nothing is written to disk. One
participant's recording (49 channels, 500 Hz, about 54 min) is reduced to averages as it loads.

Where the parameters come from. "Header" is the opening comment of claims/holtze-2021.yaml, which
cites the Methods and the paper's code (github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction
at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447; "code" below).

- Artifact correction: the deposited ICA weights and rejected components, applied to the
  unfiltered data (header; code bjh_03_iclabel.m).
- Filters: Hamming windowed sinc FIR, zero phase, low-pass then high-pass, with the orders of the
  Methods ("P3 Component": 660 and 16,500; "Speech Envelope Tracking": 440 and 1,650) and the
  -6 dB cut-offs of the header. As the EEGLAB filter plugin the code calls does (firfilt.m), each
  stretch between two `boundary` events is filtered on its own, padded with its first and last
  sample.
- P3: epochs, baseline, 150 uV minimum-to-maximum threshold, the limits of 2 channels and 30% of
  epochs, 100 ms moving average, 500 to 1,200 ms window and +-50 ms (header; Methods, P3
  Component; code bjh_05_tbt.m, bjh_08_get_p3_amp_lat.m). The moving average has 50 samples, an
  even number, and is placed as MATLAB's movmean places it (25 before, the sample, 24 after).
- Tracking: header; code bjh_06_create_struct_seg_xcorr.m, bjh_06_create_struct_seg_xcorr_name.m,
  bjh_07_*.m. For segments relative to the name the code cuts the envelope one sample (2 ms)
  earlier than the EEG; this is followed, and `envelope_offset=1` undoes it.
- Spherical spline interpolation of a bad channel: order m = 4 and 7 Legendre terms, the values of
  EEGLAB's eeg_interp, with the textbook cosine (Perrin et al., 1989). A standard choice; it
  touches only the few epochs with one or two bad channels.
"""

from __future__ import annotations

import io

import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import stats
from scipy.io import loadmat
from scipy.special import eval_legendre

DATASET = "ds003516"
VERSION = "1.1.3"          # openneuro:ds003516/1.1.3
DOI = "10.18112/openneuro.ds003516.v1.1.3"
FS = 500
TASK = "task-AttendedSpeakerParadigmOwnName"
CONDS = ("omni", "beam")   # higher and lower name intelligibility (events.json; header)

EPOCH = (-250, 750)        # samples around word onset: -500 to 1500 ms
TIMES = np.arange(*EPOCH) * 1000 / FS
P3_WIN = (500, 1200)
MAXLAG = 500
LAGS = np.arange(-MAXLAG, MAXLAG + 1) * 1000 / FS
SEG = 5 * FS
SHIFTS = {"none": 0, "+102 ms": 51, "-102 ms": -51}   # variant: events moved by 102 ms (header)
MAX_BAD = {"methods": 2, "code": 1, "none": 49}       # most bad channels a kept epoch may have

_files: dict[str, dict] = {}


def files(version: str = VERSION) -> dict:
    """Every file of a snapshot: size, checksum id and pinned address, by path."""
    if version not in _files:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, version))
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        r.raise_for_status()
        _files[version] = {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
    return _files[version]


def read(path: str, version: str = VERSION) -> bytes:
    """A whole file of the snapshot, in memory, with its size checked."""
    f = files(version)[path]
    for attempt in range(4):
        try:
            r = requests.get(f["urls"][0], timeout=300)
            r.raise_for_status()
            if len(r.content) == f["size"]:
                return r.content
        except requests.RequestException:
            if attempt == 3:
                raise
    raise OSError(f"{path}: size differs from the snapshot's")


def read_tsv(path: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read(path)), sep="\t")


def read_mat(path: str) -> dict:
    return loadmat(io.BytesIO(read(path)), squeeze_me=True, struct_as_record=False)


def participants() -> pd.DataFrame:
    return read_tsv("participants.tsv").set_index("participant_id")


def name_reports() -> pd.DataFrame:
    """name_quest.mat: names reported per block, by condition, and name length in ms."""
    q = read_mat("stimuli/name_quest.mat")["name_quest"]
    df = pd.DataFrame([{k: int(getattr(x, k)) for k in ("subj", "both", "omni", "beam", "len")} for x in q])
    df.index = [f"sub-{s:03d}" for s in df.subj]
    return df


def stimuli() -> dict:
    s = {"env": {(k, b): read_mat(f"stimuli/sig{k}_{b}.mat")[f"sig{k}"].astype(float)
                 for k in (1, 2) for b in range(1, 6)}}
    n, c = read_mat("stimuli/name_time.mat"), read_mat("stimuli/control_time.mat")
    # c1 and c2 hold the times of words in story 1 and story 2, seconds from block start
    s["name"] = {k: n[f"name_time_c{k}"] for k in (1, 2)}
    s["control"] = {k: c[f"control_time_c{k}"] for k in (1, 2)}
    s["control_order"] = read_mat("stimuli/control_envelope_order.mat")["rand_array"].astype(int)
    return s


def recording(sub: str) -> tuple[np.ndarray, pd.DataFrame, np.ndarray, list[str]]:
    """EEG (channels x samples, uV), events (0-based `sample`), channel positions and names."""
    base = f"sub-{sub[-3:]}/eeg/sub-{sub[-3:]}_{TASK}_eeg"
    eeg = read_mat(base + ".set")["EEG"]
    x = np.frombuffer(read(base + ".fdt"), "<f4").reshape(int(eeg.pnts), int(eeg.nbchan)).T
    ev = pd.DataFrame([{"type": e.type, "sample": e.latency - 1} for e in eeg.event])
    xyz = np.array([[c.X, c.Y, c.Z] for c in eeg.chanlocs], float)   # x forward, y left, z up
    return x, ev, xyz, [c.labels for c in eeg.chanlocs]


def ica(sub: str):
    m = read_mat(f"sourcedata/{sub}_ica_weights_and_badcomps.mat")["icaw_badcomps"]
    return m.icawinv, m.icaweights @ m.icasphere, np.atleast_1d(m.badcomps).astype(int) - 1


def clean(x: np.ndarray, winv, w, bad) -> np.ndarray:
    """Back-project all but the rejected components."""
    keep = np.setdiff1d(np.arange(w.shape[0]), bad)
    return ((winv[:, keep] @ w[keep]).astype("f4") @ x).astype("f4")


def windowed_sinc(order: int, cutoff: float, highpass: bool = False) -> np.ndarray:
    n = np.arange(order + 1) - order / 2
    b = np.sinc(2 * cutoff / FS * n) * np.hamming(order + 1)
    b /= b.sum()
    if highpass:
        b = -b
        b[order // 2] += 1
    return b


def segments(ev: pd.DataFrame, n: int) -> list[tuple[int, int]]:
    """Continuous stretches between boundary events (half samples round up, as in firfilt)."""
    cut = np.floor(ev.loc[ev.type == "boundary", "sample"].to_numpy(float) + 0.5).astype(int)
    edges = np.unique(np.r_[0, cut[(cut > 0) & (cut < n)], n])
    return list(zip(edges[:-1], edges[1:]))


def filt(x: np.ndarray, b: np.ndarray, segs) -> np.ndarray:
    y = np.empty_like(x)
    h = (len(b) - 1) // 2
    for a, z in segs:
        n = sfft.next_fast_len(z - a + 2 * h + len(b), real=True)
        fb = sfft.rfft(b, n)
        for c in range(x.shape[0]):
            s = np.pad(x[c, a:z].astype(float), h, mode="edge")
            y[c, a:z] = sfft.irfft(sfft.rfft(s, n) * fb, n)[2 * h:2 * h + z - a]
    return y


def spline_matrix(xyz: np.ndarray, good: np.ndarray, bad: np.ndarray) -> np.ndarray:
    """Weights that give the bad channels from the good ones."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)

    def g(c):
        return sum((2 * n + 1) / (n * (n + 1)) ** 4 * eval_legendre(n, np.clip(c, -1, 1))
                   for n in range(1, 8)) / (4 * np.pi)
    k = good.size
    inv = np.linalg.pinv(np.vstack([g(u[good] @ u[good].T), np.ones(k)]))[:, :k]
    centre = np.eye(k) - 1 / k
    return g(u[bad] @ u[good].T) @ inv @ centre + 1 / k


def erps(ep: np.ndarray, types: np.ndarray, xyz: np.ndarray, rule: str) -> tuple[dict, dict]:
    """Average ERPs per word type after the channel and epoch rejection rule."""
    ep = ep.copy()
    bad = (np.ptp(ep, axis=2) > 150) if rule != "none" else np.zeros(ep.shape[:2], bool)
    always = bad.mean(0) > 0.30
    bad[:, always] = False
    nbad = bad.sum(1)
    keep = nbad <= MAX_BAD[rule]
    for i in np.flatnonzero(keep & ((nbad > 0) | always.any())):
        b = np.flatnonzero(bad[i] | always)
        g = np.setdiff1d(np.arange(ep.shape[1]), b)
        ep[i, b] = spline_matrix(xyz, g, b) @ ep[i, g]
    out = {}
    for name, sel in {"name": ("omni", "beam"), "control": ("c_omni", "c_beam"), "omni": ("omni",),
                      "beam": ("beam",), "c_omni": ("c_omni",), "c_beam": ("c_beam",)}.items():
        k = keep & np.isin(types, sel)
        out[name] = ep[k].mean(0).astype("f4")
    info = {"rejected": int((~keep).sum()), "interpolated_1": int((keep & (nbad == 1)).sum()),
            "interpolated_2": int((keep & (nbad == 2)).sum()), "channels_always": int(always.sum()),
            "kept_name": int((keep & np.isin(types, CONDS)).sum()),
            "kept_control": int((keep & ~np.isin(types, CONDS)).sum())}
    return out, info


def xcorr_mean(eeg: np.ndarray, envs: dict[str, np.ndarray], groups: dict[str, np.ndarray]) -> dict:
    """Mean normalised cross-correlation over segments.

    eeg: segments x channels x samples, segment mean removed; envs: segments x samples. A positive
    lag means that the EEG follows the envelope; each pair is divided by the root of the product
    of the energies (MATLAB xcorr, 'coeff'). Returns {envelope: {group: channels x lags}}.
    """
    n = sfft.next_fast_len(eeg.shape[2] + MAXLAG + 1, real=True)
    fe = sfft.rfft(eeg.astype(float), n, axis=2)
    ee = np.sqrt((eeg.astype(float) ** 2).sum(2))
    out = {}
    for k, v in envs.items():
        cc = sfft.irfft(fe * np.conj(sfft.rfft(v, n, axis=1))[:, None], n, axis=2)
        cc = np.concatenate([cc[..., -MAXLAG:], cc[..., :MAXLAG + 1]], axis=2)
        cc /= (ee * np.sqrt((v ** 2).sum(1))[:, None])[..., None]
        out[k] = {g: cc[s].mean(0) for g, s in groups.items()}
    return out


def participant(sub: str, order_index: int, attended: int, stim: dict) -> dict:
    """Everything the claims need from one participant.

    attended: 1 or 2, the attended story. order_index: the participant's row in
    control_envelope_order (the included participants in order, code bjh_07_create_struct_xcorr.m).
    """
    ignored = 3 - attended
    raw, ev, xyz, labels = recording(sub)
    winv, w, bad = ica(sub)
    out = {"sub": sub, "labels": labels, "xyz": xyz, "n_samples": raw.shape[1], "badcomps": len(bad),
           "raw_sd": float(np.median(raw[:, ::50].std(1))),
           "ica_error": float(np.abs(winv @ w - np.eye(len(w))).max())}
    x = clean(raw, winv, w, bad)
    del raw
    segs = segments(ev, x.shape[1])
    starts = ev.loc[ev.type == "StartTrigger", "sample"].to_numpy(int)
    names = ev[ev.type.isin(CONDS)]
    nm, cond = names["sample"].to_numpy(int), names.type.to_numpy(str)
    out |= {"starts": starts, "cond": cond, "names": nm}
    # names in the events against the deposited name times of the ignored story
    expected = np.concatenate([starts[b + 1] + np.round(stim["name"][ignored][b] * FS) for b in range(4)])
    out["name_error"] = nm - expected if len(nm) == len(expected) else None
    # control words: block start plus the control time in the ignored story (bjh_05_add_control_events.m)
    ctl = np.concatenate([starts[b + 1] + np.floor(stim["control"][ignored][b] * FS + 0.5)
                          for b in range(4)]).astype(int)
    ctl_cond = np.array(["c_" + c for c in cond])     # same condition per block of ten

    # P3
    y = filt(filt(x, windowed_sinc(660, 11.25), segs), windowed_sinc(16500, 0.05, True), segs)
    types = np.r_[cond, ctl_cond]
    out["erp"], out["erp_info"] = {}, {}
    for label, shift in SHIFTS.items():
        at = np.r_[nm, ctl] + shift
        ep = np.stack([y[:, t + EPOCH[0]:t + EPOCH[1]] for t in at]).astype(float)
        ep -= ep[:, :, TIMES <= 0].mean(2, keepdims=True)     # -500 to 0 ms, both ends included
        for rule in (MAX_BAD if shift == 0 else ("methods",)):
            out["erp"][label, rule], out["erp_info"][label, rule] = erps(ep, types, xyz, rule)
    del y

    # tracking
    x -= x.mean(0, keepdims=True)
    y = filt(filt(x, windowed_sinc(440, 16.875), segs), windowed_sinc(1650, 0.5, True), segs)
    del x
    env = stim["env"]
    order = stim["control_order"][order_index] - 1    # segments x blocks
    out["track"], out["name_track"] = {}, {}
    for label, shift in SHIFTS.items():
        blocks = {k: [] for k in ("attended", "ignored", "control")}
        for b in range(5):
            t0 = starts[b] + shift
            e = y[:, t0:t0 + 120 * SEG].reshape(49, 120, SEG).transpose(1, 0, 2)
            e = e - e.mean(2, keepdims=True)
            a, i = (env[k, b + 1][:120 * SEG].reshape(120, SEG) for k in (attended, ignored))
            cc = xcorr_mean(e, {"attended": a, "ignored": i, "control": a[order[:, b]]}, {"all": slice(None)})
            for k in blocks:
                blocks[k].append(cc[k]["all"])
        out["track"][label] = {k: np.stack(v).astype("f4") for k, v in blocks.items()}
        for offset in (0, 1) if shift == 0 else (0,):
            res = {}
            for when, first in (("before", -SEG), ("after", 300)):
                e = np.stack([y[:, t + shift + first:t + shift + first + SEG] for t in nm])
                e = e - e.mean(2, keepdims=True)
                n0 = (nm - np.repeat(starts[1:], 10)) - 1 + offset + first     # the code's index
                envs = {role: np.stack([env[k, 2 + j // 10][n0[j]:n0[j] + SEG] for j in range(40)])
                        for role, k in (("attended", attended), ("ignored", ignored))}
                cc = xcorr_mean(e, envs, {"all": slice(None), "omni": cond == "omni", "beam": cond == "beam"})
                for role in cc:
                    for g in cc[role]:
                        res[role, g, when] = cc[role][g].astype("f4")
            out["name_track"][label, offset] = res
    return out


# Measures

def movmean(x: np.ndarray, k: int = 50) -> np.ndarray:
    """MATLAB movmean along the last axis: k/2 samples before, k/2 - 1 after, shrinking at the ends."""
    c = np.concatenate([np.zeros(x.shape[:-1] + (1,)), np.cumsum(x, -1, dtype=float)], -1)
    i = np.arange(x.shape[-1])
    a, z = np.maximum(i - k // 2, 0), np.minimum(i + k // 2, x.shape[-1])
    return (c[..., z] - c[..., a]) / (z - a)


def in_window(lo: float, hi: float, axis: np.ndarray = TIMES) -> np.ndarray:
    return (axis >= lo) & (axis <= hi)


def p3(erp_pz: np.ndarray) -> tuple[float, float]:
    """Latency (ms) and amplitude (uV) of the P3 of one smoothed ERP."""
    w = np.flatnonzero(in_window(*P3_WIN))
    lat = TIMES[w[np.argmax(erp_pz[w])]]
    return float(lat), float(erp_pz[in_window(lat - 50, lat + 50)].mean())


def magnitude(cc: np.ndarray) -> np.ndarray:
    """SD over channels (divided by N) at each lag; channels are the second-last axis."""
    return cc.std(axis=-2)


def tracking_value(cc: np.ndarray) -> np.ndarray:
    return magnitude(cc)[..., in_window(0, 500, LAGS)].mean(-1)


def signrank(d, tail: str = "both") -> dict:
    """Wilcoxon signed-rank test by the normal approximation, as MATLAB's signrank (header).

    Zero differences are dropped and the variance adjusted for ties. `z`, `p` are the main form (a
    continuity correction of 0.5 for a one-sided test, none for a two-sided one); `z_other`,
    `p_other` the other form.
    """
    d = np.asarray(d, float)
    d = d[d != 0]
    n = d.size
    r = stats.rankdata(np.abs(np.round(d, 12)))
    _, t = np.unique(r, return_counts=True)
    dev = r[d > 0].sum() - n * (n + 1) / 4
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - (t ** 3 - t).sum() / 2) / 24)

    def zp(correct):
        c = 0.0
        if correct:
            c = {"right": 0.5, "left": -0.5, "both": 0.5 * np.sign(dev)}[tail]
        z = (dev - c) / sd
        return z, {"right": stats.norm.sf(z), "left": stats.norm.cdf(z), "both": 2 * stats.norm.sf(abs(z))}[tail]
    (z, p), (z2, p2) = zp(tail != "both"), zp(tail == "both")
    return {"z": float(z), "p": float(p), "z_other": float(z2), "p_other": float(p2), "n": n,
            "median": float(np.median(d)) if n else 0.0}
E
cat > $TMPDIR/w/t.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/holtze-2021'); import ownname as o, numpy as np, pickle,os
s=o.stimuli(); t=time.time()
r=o.participant('sub-001',0,1,s); print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:r[k] for k in('n_samples','badcomps','raw_sd','ica_error','starts','erp_info','name_error')})
e=o.movmean(r['erp']['none','methods']['name'][3]); print(o.p3(e), o.p3(o.movmean(r['erp']['none','methods']['control'][3])))
for k,v in r['track']['none'].items(): print(k,o.tracking_value(v[1:].mean(0)), o.LAGS[o.magnitude(v[1:].mean(0)).argmax()])
for k,v in r['name_track']['none',0].items(): print(k,o.tracking_value(v))
# checks: filter and xcorr against direct computation
rng=np.random.default_rng(0); x=rng.normal(size=(1,3000)); b=o.windowed_sinc(440,16.875)
y=np.convolve(np.pad(x[0],220,mode='edge'),b,'valid'); print(abs(y-o.filt(x,b,[(0,3000)])[0]).max())
a,v=rng.normal(size=2500),rng.normal(size=2500); c=o.xcorr_mean(a[None,None],{'v':v[None]},{'all':slice(None)})['v']['all'][0]
print(c[500+30]-(a[30:]*v[:-30]).sum()/np.sqrt((a**2).sum()*(v**2).sum()))
E
time uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/t.py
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
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 36 more lines not kept]
```

**Agent**

One participant takes 12 s and 1.2 GB, so I'm running all 21 on four processes (about a minute) and caching the reduced results for development.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/holtze-2021/ownname.py'; s=open(p).read()
s=s.replace("starts[b + 1] + np.round(stim[\"name\"][ignored][b] * FS)","starts[b + 1] + np.floor(stim[\"name\"][ignored][b] * FS + 0.5)")
s=s.replace('''# Measures

def movmean''','''def load_all(subs: list[str], attended: dict[str, int], stim: dict, workers: int = 4) -> list[dict]:
    """`participant` for each, in parallel processes with one linear-algebra thread each (about
    1.2 GB and 12 s per participant)."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context

    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as pool:
        jobs = [pool.submit(participant, s, i, attended[s], stim) for i, s in enumerate(subs)]
        return [j.result() for j in jobs]


# Measures

def movmean''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/all.py <<'E'
import os,sys,time
for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
os.environ['PYTHONPATH']='entries/holtze-2021'; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,pickle
if __name__=='__main__':
    t=time.time(); P=o.participants(); inc=list(P.index[P.incl=='incl'])
    R=o.load_all(inc,{s:1 if P.attended_ch[s]=='left' else 2 for s in inc},o.stimuli())
    pickle.dump(R,open(os.environ['TMPDIR']+'/w/R.pkl','wb')); print(time.time()-t,len(R))
E
cat > $TMPDIR/w/an.py <<'E'
import os,sys; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,pickle,numpy as np
from scipy import stats
R=pickle.load(open(os.environ['TMPDIR']+'/w/R.pkl','rb')); q=o.name_reports().loc[[r['sub'] for r in R]]
print([(r['sub'],r['n_samples'],r['badcomps'],round(r['raw_sd']),list(np.diff(r['starts'])/500),None if r['name_error'] is None else abs(r['name_error']).max(),''.join(c[0] for c in r['cond'][::10])) for r in R])
S=lambda d,t='both':{k:round(v,4) if abs(v)>1e-3 else v for k,v in o.signrank(d,t).items()}
for v in R[0]['erp']:
    I=[r['erp_info'][v] for r in R]; print('\n##',v,{k:sum(i[k] for i in I) for k in I[0]})
    pz={k:o.movmean(np.stack([r['erp'][v][k][3] for r in R])) for k in ('name','control','omni','beam')}
    m={k:x[:,o.in_window(500,1200)].mean(1) for k,x in pz.items()}
    print('3a',m['name'].mean(),m['control'].mean(),S(m['name']-m['control'],'right'),'ctl>0',S(m['control'],'right'))
    L={k:np.array([o.p3(x) for x in pz[k]]) for k in pz}
    print('GA lat',o.p3(pz['name'].mean(0)),'med',np.median(L['name'][:,0]))
    for n,d in(('avg',(q.omni+q.beam)/2),('omni',q.omni),('both',q.both)): print('3b',n,stats.spearmanr(d,L['name'][:,1],alternative='greater'))
    print('7b',S(L['omni'][:,1]-L['beam'][:,1],'right'),'7c',S(L['omni'][:,0]-L['beam'][:,0],'left'))
    sh,of=v[0],0
    for key in [k for k in R[0]['name_track'] if k[0]==sh and v[1]=='methods']:
        ch={(a,g):np.array([o.tracking_value(r['name_track'][key][a,g,'after'])-o.tracking_value(r['name_track'][key][a,g,'before']) for r in R]) for a in('attended','ignored') for g in('all','omni','beam')}
        print(key); 
        for k,d in ch.items(): print('  ',k,(d>0).sum(),S(d))
        print('  diff',S(ch['ignored','all']-ch['attended','all']),'S2',S(ch['attended','omni']-ch['attended','beam']),S(ch['ignored','omni']-ch['ignored','beam']))
        print('  r',stats.pearsonr(L['name'][:,1],ch['attended','all']),stats.pearsonr(L['name'][:,1],ch['ignored','all']),stats.pearsonr(ch['attended','all'],ch['ignored','all']))
print('7a',q[['omni','beam']].median(),S(q.omni-q.beam,'right'),(q[['omni','beam']]>0).any(axis=1).sum(), (q.omni-q.beam).values)
for sh in o.SHIFTS:
    T={k:np.stack([r['track'][sh][k][1:].mean(0) for r in R]) for k in('attended','ignored','control')}
    V={k:o.tracking_value(x) for k,x in T.items()}; G={k:o.magnitude(x).mean(0) for k,x in T.items()}
    print(sh,{k:x.mean() for k,x in V.items()},'AC',S(V['attended']-V['control'],'right'),'IC',S(V['ignored']-V['control'],'right'),'AI',S(V['attended']-V['ignored'],'right'))
    w=o.in_window(-150,500,o.LAGS)
    for k,g in G.items(): 
        a=o.in_window(100,200,o.LAGS);b=o.in_window(0,100,o.LAGS); print(k,'pk100-200',o.LAGS[a][g[a].argmax()],'pk0-100',o.LAGS[b][g[b].argmax()],'all',o.LAGS[g.argmax()],'range',np.ptp(g[w]),g[w].max())
E
OMP_NUM_THREADS=1 uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/all.py && uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/an.py; date -u
```

```
114.92767333984375 21
[('sub-001', 1625007, 5, 46, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-002', 1625007, 3, 36, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-003', 1625007, 2, 39, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-005', 1625007, 4, 38, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-006', 1625007, 6, 79, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-008', 1625007, 3, 48, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-009', 1625007, 3, 38, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-011', 1625007, 6, 39, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-012', 1625007, 3, 38, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-013', 1625007, 5, 49, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-014', 1625007, 3, 34, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-015', 1625007, 2, 30, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-017', 1625007, 2, 44, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'obob'), ('sub-018', 1625007, 3, 33, [np.float64(630.002), np.float64(630.002), np.float64(630.002), np.float64(630.002)], np.float64(0.0), 'bobo'), ('sub-019', 16250
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/topo.py <<'E'
import os,sys; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,pickle,numpy as np
R=pickle.load(open(os.environ['TMPDIR']+'/w/R.pkl','rb')); X=R[0]['xyz']; X=X/np.linalg.norm(X,axis=1)[:,None]; L=np.array(R[0]['labels'])
print('same montage',all(np.allclose(r['xyz'],R[0]['xyz']) and r['labels']==R[0]['labels'] for r in R))
eog=np.isin(L,['E19','E20']); f=X[:,0]; y=X[:,1]; tol=.01
print('mid',L[abs(y)<tol],'Cz-line',L[abs(f)<tol])
def rep(m,name):
    print('==',name,'top5',[(L[i],round(float(m[i]),4)) for i in np.argsort(-m)[:5]],'min',m.min())
for rule in('methods','code'):
    g=o.movmean(np.stack([r['erp']['none',rule]['name'] for r in R])).mean(0); lat,_=o.p3(g[3]); m=g[:,o.TIMES==lat][:,0]; rep(m,('P3',rule,lat)); print(' behind',m[f<-tol].mean(),'front',m[f>tol].mean(),'front noEOG',m[(f>tol)&~eog].mean())
for bl in(slice(1,5),slice(0,5)):
    for k,lag in(('attended',158),('ignored',50),('attended',156)):
        m=np.stack([r['track']['none'][k][bl].mean(0) for r in R]).mean(0)[:,o.LAGS==lag][:,0]; rep(m,(k,lag,bl))
        for metric,dist in(('|y| 3d',abs(y)),('angle',abs(np.arccos(np.clip(X[:,2],-1,1))*np.sin(np.arctan2(y,f))))):
          outer=np.zeros(49,bool); ok=~eog
          for s in(1,-1):
            for useeog in(0,1):
                h=np.flatnonzero((s*y>tol)&(ok|bool(useeog))); med=np.median(dist[h]); out=h[dist[h]>med-1e-9]; inn=h[dist[h]<=med-1e-9]
                if not useeog: outer[out]=True
                b=h[m[h].argmax()]; print('  ',metric,'side',s,'eog',useeog,len(out),len(inn),'best',L[b],b in out,'outer',m[out].mean().round(4),'inner',m[inn].mean().round(4))
          fc=ok&~outer&(f>=-tol); print('   FC',L[fc],'best',L[m.argmax()],fc[m.argmax()],m[fc].mean(),m[~fc].mean(),m[~fc&ok].mean())
E
cat > $TMPDIR/w/env.py <<'E'
import sys; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,numpy as np
from scipy.signal import welch
s=o.stimuli()
for k,e in s['env'].items():
    f,p=welch(e,500,nperseg=2048); c=np.cumsum(p)/p.sum(); print(k,len(e)/500,'frac>16.9',round(1-c[f<=16.9][-1],3),'>50',round(1-c[f<=50][-1],3),'frac neg',(e<0).mean().round(3),(e<-1e-4).mean())
t=np.arange(1,121)[None,:,None]; r=s['control_order']; print('fixed',(r==t).sum(),'perm',all(sorted(r[i,:,b])==list(range(1,121)) for i in range(21) for b in range(5)))
for k in(1,2):
  for b in range(4):
    d=abs(s['control'][k][b][:,None]-s['name'][k][b]); print(k,b,'min ctl-name',d.min().round(2),'gaps',np.diff(s['name'][k][b]).min().round(1),np.diff(s['control'][k][b]).min().round(1),end=' | ')
P=o.participants(); i=P[P.incl=='incl']; print('\n',P.age.mean(),P.age.std(),(P.gender=='F').sum(),i.age.mean(),i.age.std(),(i.gender=='F').sum())
print(o.name_reports())
E
cat > $TMPDIR/w/ex.py <<'E'
import sys; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,numpy as np,requests
from concurrent.futures import ThreadPoolExecutor
F=o.files()
def f(i):
    s=f'sub-{i:03d}'; n=f'{s}/eeg/{s}_{o.TASK}_eeg.fdt'; t=o.read_tsv(f'{s}/eeg/{s}_{o.TASK}_events.tsv')
    a=365054*196; r=requests.get(F[n]['urls'][0],headers={'Range':f'bytes={a}-{a+196*30000-1}'}); x=np.frombuffer(r.content,'<f4').reshape(-1,49)[:,0]
    v=t.value.value_counts(); return s,F[n]['size'],r.status_code,x,dict(v)
with ThreadPoolExecutor(8) as p: Z=list(p.map(f,range(1,26)))
for z in Z: print(z[0],z[1],z[2],z[4])
C=np.corrcoef([z[3] for z in Z]); np.fill_diagonal(C,0); print('max |r|',abs(C).max())
E
for s in topo env ex; do uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/$s.py > $TMPDIR/w/$s.out 2>&1 & done; wait; cat $TMPDIR/w/{topo,env,ex}.out
```

```
same montage True
mid ['E01' 'E04' 'E07' 'E21' 'E24' 'E39' 'E56'] Cz-line ['E01']
== ('P3', 'methods', 760.0) top5 [(np.str_('E39'), 6.9994), (np.str_('E04'), 6.8934), (np.str_('E38'), 6.2523), (np.str_('E29'), 5.9619), (np.str_('E30'), 5.9184)] min -0.46501122206527107
 behind 4.327197256001088 front 0.6067795320950097 front noEOG 0.6614143226701255
== ('P3', 'code', 760.0) top5 [(np.str_('E39'), 7.0673), (np.str_('E04'), 6.9811), (np.str_('E38'), 6.3263), (np.str_('E29'), 6.0378), (np.str_('E30'), 5.9975)] min -0.44274461799777953
 behind 4.39838703194579 front 0.6486069858060713 front noEOG 0.7075217030040895
== ('attended', 158, slice(1, 5, None)) top5 [(np.str_('E43'), 0.02), (np.str_('E42'), 0.014), (np.str_('E13'), 0.0134), (np.str_('E35'), 0.0122), (np.str_('E08'), 0.0119)] min -0.011195402
   |y| 3d side 1 eog 0 10 10 best E43 True outer 0.0061 inner -0.0012
   |y| 3d side 1 eog 1 11 10 best E43 True outer 0.0063 inner -0.0018
   |y| 3d side -1 eog 0 10 10 best E35 True outer 0.0021 inner -0.0026
   |y| 3d side -1 eog 1 11 10 best E35 True outer 0.0022 inner -0.0027
   FC ['E01' 'E02' 'E06' 'E07' 'E21' 'E22' 'E26' 'E27' 'E32' 'E33' 'E45' 'E46'
 'E51'] best E43 False 0.004035897 -0.0008613307 -0.0010932097
   angle side 1 eog 0 10 10 best E43 True outer 0.0054 inner -0.0006
   angle side 1 eog 1 11 10 best E43 True outer 0.0055 inner -0.0009
   angle side -1 eog 0 10 10 best E35 True outer 0.0019 inner -0.0024
   angle side -1 eog 1 11 10 best E35 True outer 0.0022 inner -0.0027
   FC ['E01' 'E02' 'E06' 'E07' 'E21' 'E22' 'E26' 'E27' 'E32' 'E33' 'E45' 'E46'
 'E51'] best E43 False 0.004035897 -0.0008613307 -0.0010932097
== ('ignored', 50, slice(1, 5, None)) top5 [(np.str_('E02'), 0.0083), (np.str_('E34'), 0.0071), (np.str_('E27'), 0.0069), (np.str_('E35'), 0.0066), (np.str_('E28'), 0.0065)] min -0.0076987525
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/wav.py <<'E'
import sys,io,time; sys.path.insert(0,'entries/holtze-2021'); import ownname as o,numpy as np
from scipy.io import wavfile; from scipy import signal as sg
t=time.time(); fs,w=wavfile.read(io.BytesIO(o.read('stimuli/Block_1_32k.wav','1.1.0'))); print(fs,w.shape,w.dtype,time.time()-t)
s=o.stimuli()['env']; w=w[:fs*120].astype(float)
def env(x,b):
    y=sg.lfilter(b,1,abs(sg.hilbert(x))) if len(b)<100 else sg.fftconvolve(abs(sg.hilbert(x)),b,'same')
    d=np.r_[np.diff(y),0]; d[d<0]=0; return sg.resample_poly(d,500,fs)
def ws(order,fc,wn=np.hamming):
    n=np.arange(order+1)-order/2; b=np.sinc(2*fc/fs*n)*wn(order+1); return b/b.sum()
B={'code order 4':ws(4,15),'15 Hz':ws(int(3.3/5*fs)//2*2,15)}
for k,b in B.items():
    f,h=sg.freqz(b,worN=[15,50,200,1000],fs=fs); print(k,abs(h).round(4))
    for c in range(w.shape[1]):
        e=env(w[:,c],b); ff,p=sg.welch(e,500,nperseg=2048); print('  ch',c,'frac>50',(p[ff>50].sum()/p.sum()).round(3),{q:np.corrcoef(e[500:-500],s[q,1][500:len(e)-500])[0,1].round(4) for q in(1,2)})
E
uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/wav.py; date -u
```

```
32000 (19216310, 2) int16 1.0770151615142822
code order 4 [1.     1.     0.9994 0.9853]
  ch 0 frac>50 0.152 {1: np.float64(0.9725), 2: np.float64(0.008)}
  ch 1 frac>50 0.252 {1: np.float64(0.0136), 2: np.float64(0.9494)}
15 Hz [5.004e-01 2.000e-04 0.000e+00 0.000e+00]
  ch 0 frac>50 0.001 {1: np.float64(0.1461), 2: np.float64(0.0137)}
  ch 1 frac>50 0.001 {1: np.float64(0.0067), 2: np.float64(0.135)}
Sat Dec 26 11:36:27 UTC 2026
```

**Agent calls Bash**

```bash
cat >> entries/holtze-2021/ownname.py <<'E'


# Checks of the files

def snippet(sub: str, channel: int = 0, start: int = 365054, seconds: int = 60) -> np.ndarray:
    """One channel for some seconds of a recording (start of block 2), by a range request."""
    f = files()[f"{sub}/eeg/{sub}_{TASK}_eeg.fdt"]
    row = 49 * 4
    a = start * row
    r = requests.get(f["urls"][0], timeout=300,
                     headers={"Range": f"bytes={a}-{a + row * FS * seconds - 1}"})
    r.raise_for_status()
    return np.frombuffer(r.content, "<f4").reshape(-1, 49)[:, channel]


def sinc_lowpass(order: int, cutoff: float, fs: float) -> np.ndarray:
    n = np.arange(order + 1) - order / 2
    b = np.sinc(2 * cutoff / fs * n) * np.hamming(order + 1)
    return b / b.sum()


def envelope(audio: np.ndarray, fs: int, b: np.ndarray) -> np.ndarray:
    """The steps of the code's extract_envelope.m, with low-pass filter b, centred."""
    from scipy.signal import fftconvolve, hilbert, resample_poly
    d = np.r_[np.diff(fftconvolve(np.abs(hilbert(audio)), b, "same")), 0]
    return resample_poly(np.maximum(d, 0), FS, fs)
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nf, sys
C=[]
def md(s): C.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*t):
    c=nf.v4.new_code_cell(s.strip()); 
    if t: c.metadata['tags']=list(t)
    C.append(c)
md("""# One's own name in ignored speech: Holtze et al. (2021) on ds003516

**Paper.** Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), "Are They Calling My Name? Attention Capture Is Reflected in the Neural Tracking of Attended and Ignored Speech", Frontiers in Neuroscience 15:643705, [doi:10.3389/fnins.2021.643705](https://doi.org/10.3389/fnins.2021.643705).

**Dataset.** [openneuro:ds003516/1.1.3](https://openneuro.org/datasets/ds003516/versions/1.1.3), doi:10.18112/openneuro.ds003516.v1.1.3. The paper cites version 1.1.0. Version 1.1.3 is the newest and the one this attempt was asked to use; the first cell shows that every file the analysis reads has the same checksum in both, and that 1.1.3 lacks only the five audio files. One check, of how the envelopes were made, reads the first of those audio files from 1.1.0.

**Claims.** `claims/holtze-2021.yaml`, written from the published article (full text), its supplement and its code (github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447). "Header" below is that file's opening comment.

| Claims | Tested here |
|---|---|
| `content-questionnaire` | Blocked: the answers are not in the dataset |
| `name-noticed-by-all-but-one`, `fig7a-fewer-names-detected` | Tested, on the deposited name reports |
| `fig3a-*` (3), `fig3b-detected-names-p3-amplitude`, `fig7b-p3-amplitude-condition`, `fig7c-p3-latency-condition` | Tested, on the EEG |
| `fig4-*` (6), `fig5*` (4), `fig6-*` (3), `figs2-*` (3) | Tested, on the EEG and the deposited envelopes |

The analysis has no random step, so no seed is used.""")
code("""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"          # one linear-algebra thread per process
import io, time
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import signal, stats
import ownname as o

pd.set_option("display.width", 180, "display.max_columns", 30)
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})

F, F0 = o.files("1.1.3"), o.files("1.1.0")
print("dataset", o.DATASET, o.VERSION, o.DOI, "|", len(F), "files")
print("in 1.1.0 only:", sorted(set(F0) - set(F)))
print("in 1.1.3 only:", sorted(set(F) - set(F0)))
print("different content:", [k for k in F if k in F0 and F[k]["id"] != F0[k]["id"]])
""")
code("""
P = o.participants()
subs = list(P.index[P.incl == "incl"])
attended = {s: 1 if P.attended_ch[s] == "left" else 2 for s in subs}   # story 1 is the left one (checked below)
used = ["participants.tsv"] + sorted(k for k in F if k.startswith("stimuli/")) + [
    p for s in subs for p in (f"{s}/eeg/{s}_{o.TASK}_eeg.set", f"{s}/eeg/{s}_{o.TASK}_eeg.fdt",
                              f"sourcedata/{s}_ica_weights_and_badcomps.mat")]
print("files read for the analysis, with their checksum ids:")
for p in used:
    print(" ", p, F[p]["id"])
""")
md("## Loading\n\nEach recording is read into memory, cleaned with the deposited ICA weights, filtered, and reduced to the average ERPs and cross-correlation functions the claims need. `ownname.py` says where each parameter comes from.")
code("""
t0 = time.time()
stim = o.stimuli()
R = o.load_all(subs, attended, stim)
print(f"{len(R)} participants in {time.time() - t0:.0f} s")
labels, xyz = R[0]["labels"], R[0]["xyz"] / np.linalg.norm(R[0]["xyz"], axis=1, keepdims=True)
PZ = labels.index("E04")
""")
md("""## Data check

The description against the values: participants, blocks, names, units, montage, the clock of the events, and whether any recording is deposited twice.""")
code("""
inc = P.loc[subs]
print(f"all: {len(P)} participants, {(P.gender == 'F').sum()} female, age {P.age.mean():.2f} +- {P.age.std():.2f}  (paper 25, 15, 25.24 +- 6.42)")
print(f"included: {len(inc)}, {(inc.gender == 'F').sum()} female, age {inc.age.mean():.2f} +- {inc.age.std():.2f}  (paper 21, 14, 24.19 +- 3.93)")
Q = o.name_reports()
rows = []
for r in R:
    s = r["sub"]
    order = "".join(c[0].upper() for c in r["cond"][::10])
    rows.append({"sub": s, "minutes": r["n_samples"] / o.FS / 60, "blocks": len(r["starts"]),
                 "omni": (r["cond"] == "omni").sum(), "beam": (r["cond"] == "beam").sum(),
                 "in block 1": (r["names"] < r["starts"][1]).sum(), "order": order,
                 "order ok": order == P.cond_order[s], "name time error": int(np.abs(r["name_error"]).max()),
                 "raw SD uV": r["raw_sd"], "bad ICs": r["badcomps"], "ICA error": r["ica_error"]})
T = pd.DataFrame(rows).set_index("sub")
print(T.round(12).to_string(float_format=lambda v: f"{v:.3g}"))
print("block spacing (s):", sorted({float(d) for r in R for d in np.diff(r["starts"]) / o.FS}))
print(f"rejected components: {T['bad ICs'].min()} to {T['bad ICs'].max()} of 49, mean {100 * T['bad ICs'].mean() / 49:.2f}%  (paper 2 to 6, 7.78%)")
print("same 49 channels and positions in all:", all(r["labels"] == labels and np.allclose(r["xyz"], R[0]["xyz"]) for r in R))
print("E04 (Pz) direction, x forward y left z up:", xyz[PZ].round(2))
print("envelope lengths (s):", sorted({len(e) / o.FS for e in stim["env"].values()}))
order = stim["control_order"]
print("control order", order.shape, "permutation in every block:", all(sorted(order[i, :, b]) == list(range(1, 121)) for i in range(21) for b in range(5)),
      "| segments paired with themselves:", int((order == np.arange(1, 121)[None, :, None]).sum()))
with ThreadPoolExecutor(8) as pool:
    X = np.stack(list(pool.map(o.snippet, P.index)))
c = np.corrcoef(X) - np.eye(len(X))
print(f"duplicates: 60 s of E01 in all {len(X)} recordings, largest |r| between two {np.abs(c).max():.2f}; distinct EEG checksums",
      len({F[f'{s}/eeg/{s}_{o.TASK}_eeg.fdt']['id'] for s in P.index}))
""","sanity")
md("""The counts of participants, ages, blocks, names per condition, condition orders and rejected components agree with the paper. "Name time error" is the difference in samples between the name events and the deposited name times of the story each participant ignored: zero for all 840 names, which confirms the attended story, the block starts and the name times against each other.

### Do the EEG, the events and the envelopes share a clock?

The Methods correct a delay of 102 ms between EEG and markers, and the dataset does not say whether its events are already corrected. If the clocks agree with no shift, the attended and ignored tracking peaks fall at the paper's lags, the P3 at the paper's latency, and moving the events by 102 ms moves them away.""")
code("""
def group(shift, role, blocks=slice(1, 5)):
    \"\"\"Participants x channels x lags, averaged over the segments of the given blocks.\"\"\"
    return np.stack([r["track"][shift][role][blocks].mean(0) for r in R]).astype(float)

def peak(g, lo, hi):
    w = np.flatnonzero(o.in_window(lo, hi, o.LAGS))
    return float(o.LAGS[w[np.argmax(g[w])]])

for shift in o.SHIFTS:
    a, i, c = (o.magnitude(group(shift, k)).mean(0) for k in ("attended", "ignored", "control"))
    lat = o.p3(o.movmean(np.stack([r["erp"][shift, "methods"]["name"][PZ] for r in R])).mean(0))[0]
    print(f"events moved {shift:8s}: attended peak in 100-200 ms at {peak(a, 100, 200):.0f} ms (paper 156), "
          f"ignored peak in 0-100 ms at {peak(i, 0, 100):.0f} ms (paper 50), P3 at {lat:.0f} ms (paper 760)")
print("maximum of the magnitude function per participant, attended / control:")
a, c = (o.magnitude(group("none", k)).max(1) for k in ("attended", "control"))
print("  " + ", ".join(f"{s[-3:]} {x / y:.1f}" for s, x, y in zip(subs, a, c)))
""","finding-delay-undocumented")
md("""With no shift all three values are the paper's or one sample from it. With a shift of 102 ms either way none is. The events are therefore taken as already corrected, as the paper's code takes them. The dataset does not say so.

### Problems found in the files

Each cell below shows one.""")
code("""
hits = [k for k in F if any(w in k.lower() for w in ("quest", "behav", "_beh", "content", "answer"))]
print("files that could hold questionnaire answers:", hits)
print("fields of name_quest.mat:", list(o.read_mat("stimuli/name_quest.mat")["name_quest"][0]._fieldnames))
print("columns of participants.tsv:", ["participant_id"] + list(P.columns))
""","finding-content-questionnaire-missing")
code("""
mats = [k for k in F if k.startswith("stimuli/")]
print(len(mats), "stimulus files; sidecars or text files beside them:", [k for k in F if k.startswith("stimuli/") and not k.endswith(".mat")])
for k in ("name_quest", "name_time", "control_time", "control_envelope_order", "sig1_1", "sig2_1"):
    m = o.read_mat(f"stimuli/{k}.mat")
    print(f"  {k}.mat:", {n: getattr(v, "shape", None) for n, v in m.items() if not n.startswith("__")})
readme = o.read("README").decode()
print("names mentioned in the README:", {w: w in readme for w in ("sig1", "name_quest", "name_time", "control", "envelope", "sourcedata", "102")})
""","finding-stimuli-undocumented")
code("""
from scipy.io import wavfile
fs, wav = wavfile.read(io.BytesIO(o.read("stimuli/Block_1_32k.wav", "1.1.0")))    # audio is in 1.1.0 only
wav = wav[:120 * fs].astype(float)
filters = {"order 4, as extract_envelope.m": o.sinc_lowpass(4, 15, fs), "true 15 Hz low-pass": o.sinc_lowpass(21120, 15, fs)}
def above(e, f0):
    f, p = signal.welch(e, o.FS, nperseg=2048)
    return p[f > f0].sum() / p.sum()
for (k, b), e in stim["env"].items():
    if b == 1:
        print(f"deposited sig{k}_1: share of power above 50 Hz {above(e, 50):.3f}")
for name, b in filters.items():
    gain = np.abs(signal.freqz(b, worN=[15, 50, 200], fs=fs)[1])
    print(f"{name}: gain at 15, 50, 200 Hz {gain.round(4)}")
    for ch, side in enumerate(("left", "right")):
        e = o.envelope(wav[:, ch], fs, b)
        r = [np.corrcoef(e[500:-500], stim["env"][k, 1][500:len(e) - 500])[0, 1] for k in (1, 2)]
        print(f"   {side} audio channel: above 50 Hz {above(e, 50):.3f}; correlation with sig1 {r[0]:.3f}, sig2 {r[1]:.3f}")
""","finding-envelope-not-lowpassed")
md("""The deposited envelopes match the code's filter of order 4, which at 32 kHz passes everything up to hundreds of hertz, and not a 15 Hz low-pass as the Methods describe. The analysis uses the deposited envelopes, as the paper's did. The same cell shows that sig1 is the left audio channel and sig2 the right, which the dataset does not say.""")
code("""
print([l for l in readme.replace(". ", ".\\n").splitlines() if "10 times" in l][0])
ev = o.read_tsv(f"sub-001/eeg/sub-001_{o.TASK}_events.tsv")
st = ev.onset[ev.value == "StartTrigger"].to_numpy()
n = ev.onset[ev.value.isin(o.CONDS)].to_numpy()
print("sub-001 names per block:", np.histogram(n, np.r_[st, np.inf])[0])
import json
print("participants.json, incl:", json.loads(o.read("participants.json"))["incl"], "| values in the table:", P.incl.value_counts().to_dict())
""","finding-wrong-descriptions")
code("""
for kind in ("name", "control"):
    for k in (1, 2):
        g = np.diff(stim[kind][k], axis=1)
        print(f"{kind} times in story {k}: shortest gap per block (s) {g.min(1).round(1)}, gaps under 30 s: {(g < 30).sum()} of {g.size}")
""","finding-gaps-under-30s")

md("""## Reports of the detected names

### `name-noticed-by-all-but-one`

> All but one of the 21 participants reported afterwards that they had noticed their name in the to-be-ignored narrative.""")
code("""
q = Q.loc[subs]
print(q[["both", "omni", "beam"]].T.to_string())
noticed = (q[["omni", "beam"]] > 0).any(axis=1)
print(f"participants with a value above zero in at least one condition: {noticed.sum()} of {len(q)}; the other: {list(q.index[~noticed])}")
""","claim:name-noticed-by-all-but-one")
md("**Result: reproduced.** 20 of 21 participants have a value above zero in at least one condition; sub-012 has zero in both.")
md("""### `fig7a-fewer-names-detected`

> Participants reported fewer detected names when name intelligibility was lower (median 30%) than when it was higher (median 40%).""")
code("""
def show(label, w, paper=""):
    print(f"{label}: Z = {w['z']:.2f}, p = {w['p']:.3g}, n = {w['n']} (other continuity form Z = {w['z_other']:.2f}, p = {w['p_other']:.3g}) {paper}")
d = q.omni - q.beam
print(f"median detected: higher {10 * q.omni.median():.0f}%, lower {10 * q.beam.median():.0f}%")
print(f"more in higher {(d > 0).sum()}, equal {(d == 0).sum()}, fewer {(d < 0).sum()}")
show("one-sided signed-rank, higher above lower", o.signrank(d, "right"), "paper Z = 2.58, p = 0.005")
""","claim:fig7a-fewer-names-detected")
md("**Result: reproduced.** The medians are 40% and 30%, and the test gives Z = 2.58, p = 0.005 on the 15 participants whose two values differ.")

md("""## The P3 to the name

The main analysis follows the Methods' rejection rule (more than two bad channels reject an epoch). "code" is the rule the code applies (two or more), and "none" keeps every epoch. ERPs are at Pz (E04), smoothed over 100 ms.""")
code("""
def pz(kind, rule="methods", shift="none"):
    return o.movmean(np.stack([r["erp"][shift, rule][kind][PZ] for r in R]).astype(float))
def p3s(kind, rule="methods", shift="none"):
    return np.array([o.p3(x) for x in pz(kind, rule, shift)])       # latency, amplitude
VARIANTS = [("methods", "none"), ("code", "none"), ("none", "none"), ("methods", "+102 ms"), ("methods", "-102 ms")]
print("epochs over all participants (paper: 15 with one channel interpolated, 16 rejected, no channel throughout)")
for rule, shift in VARIANTS:
    I = pd.DataFrame([r["erp_info"][shift, rule] for r in R])
    print(f"  rule {rule:8s} shift {shift:8s}", I.sum().to_dict())
I = pd.DataFrame([r["erp_info"]["none", "methods"] for r in R], index=subs)
print("participants with a rejected or interpolated epoch, main rule:")
print(I[(I.rejected > 0) | (I.interpolated_1 > 0) | (I.interpolated_2 > 0)].to_string())
""","finding-rejection-rule")
md("""The counts the paper prints, 16 rejected and 15 with one channel interpolated, are those of the code's rule and not of the rule in the Methods, which rejects 13 and interpolates two channels in 3 more. The main result keeps the Methods' rule, as the claims file says, and the code's is shown beside it.

### `fig3a-name-p3` and `fig3a-no-p3-to-control`

> One's name in the ignored stream elicits a P3, the mean amplitude from 500 to 1,200 ms being larger in response to the name than to the control words.

> No P3 is seen in response to the control words.""")
code("""
w = o.in_window(*o.P3_WIN)
for rule, shift in VARIANTS:
    n, c = (pz(k, rule, shift)[:, w].mean(1) for k in ("name", "control"))
    show(f"rule {rule}, shift {shift}: name {n.mean():.2f}, control {c.mean():.2f} uV, name larger in {(n > c).sum()} of 21;", o.signrank(n - c, "right"),
         "paper Z = 3.79, p < 0.001" if shift == "none" else "")
n, c = (pz(k)[:, w].mean(1) for k in ("name", "control"))
print("per participant, name / control (uV):", ", ".join(f"{s[-3:]} {a:.1f}/{b:.1f}" for s, a, b in zip(subs, n, c)))

fig, ax = plt.subplots(figsize=(6.5, 3.2))
for k, col in (("name", BLUE), ("control", GRAY)):
    x = pz(k); m, se = x.mean(0), x.std(0) / np.sqrt(21)
    ax.fill_between(o.TIMES, m - se, m + se, color=col, alpha=.2, lw=0); ax.plot(o.TIMES, m, color=col, lw=2, label={"name": "name", "control": "control word"}[k])
ax.axvspan(*o.P3_WIN, color=BLUE, alpha=.06, lw=0); ax.axhline(0, color="k", lw=.5); ax.axvline(0, color="k", lw=.5)
ax.set(xlabel="Time from word onset (ms)", ylabel="Pz (uV)", title="Grand average ERP, mean and SE over 21 participants", xlim=(-500, 1500)); ax.legend(frameon=False)
plt.show()
print("range of the plotted means (uV): name", pz("name").mean(0).min().round(2), "to", pz("name").mean(0).max().round(2), "; control", pz("control").mean(0).min().round(2), "to", pz("control").mean(0).max().round(2))
""","claim:fig3a-name-p3")
md("**Result: reproduced.** The mean at Pz from 500 to 1,200 ms is 4.92 uV for the name and 0.22 uV for the control words (Z = 3.68, p = 0.0001). With the code's rejection rule Z is 3.79, the paper's value. The result holds without rejection and with the events moved by 102 ms.")
code("""
show("paper's test, control below name", o.signrank(n - c, "right"))
print(f"grand mean control amplitude, 500 to 1,200 ms: {c.mean():.2f} uV (SE {c.std(ddof=1) / np.sqrt(21):.2f}), median {np.median(c):.2f}, above zero in {(c > 0).sum()} of 21; name {n.mean():.2f} uV")
show("variant, not the paper's: control above zero", o.signrank(c, "right"))
""","claim:fig3a-no-p3-to-control")
md("**Result: reproduced.** The control value is below the name value (p = 0.0001). The variant that tests the control words alone finds no positive deflection (mean 0.22 uV, p = 0.33).")
md("""### `fig3a-p3-latency-topography`

> The grand-average P3 to the name has a posterior scalp distribution and a latency of 760 ms after name onset.""")
code("""
EOG = np.isin(labels, ["E19", "E20"])
front, left, TOL = xyz[:, 0], xyz[:, 1], 0.01
for rule in ("methods", "code"):
    lat, amp = o.p3(pz("name", rule).mean(0))
    g = o.movmean(np.stack([r["erp"]["none", rule]["name"] for r in R]).mean(0).astype(float))[:, o.TIMES == lat][:, 0]
    k = int(np.argmax(g))
    print(f"rule {rule}: grand-average latency {lat:.0f} ms (paper 760), median individual latency {np.median(p3s('name', rule)[:, 0]):.0f} ms")
    print(f"   (a) largest channel {labels[k]} {g[k]:.2f} uV, forward position {front[k]:.2f} (behind Cz: {front[k] < -TOL})")
    print(f"   (b) mean behind Cz {g[front < -TOL].mean():.2f} uV ({(front < -TOL).sum()} channels), in front {g[front > TOL].mean():.2f} ({(front > TOL).sum()}), in front without EOG {g[(front > TOL) & ~EOG].mean():.2f}")
""","claim:fig3a-p3-latency-topography")
md("**Result: reproduced.** The latency is 760 ms. The largest value is at a midline channel behind the vertex (E39), and the mean over the channels behind Cz is 4.33 uV against 0.61 uV in front of it.")
md("""### `fig3b-detected-names-p3-amplitude`

> Participants who reported more detected names tended to have a larger P3 to the name, a positive but non-significant correlation (rho = 0.37, p = 0.0516).""")
code("""
avg = (q.omni + q.beam) / 2
for rule, shift in VARIANTS:
    amp = p3s("name", rule, shift)[:, 1]
    out = []
    for label, det in (("average of the two values", avg), ("higher condition only (code's figure)", q.omni)):
        t = stats.spearmanr(det, amp, alternative="greater")
        out.append(f"{label} rho = {t.statistic:.3f}, one-sided p = {t.pvalue:.4f}")
    print(f"rule {rule}, shift {shift}: " + "; ".join(out))
print("paper rho = 0.37, p = 0.0516; within tolerance from 0.333 to 0.407")
""","claim:fig3b-detected-names-p3-amplitude")
md("**Result: reproduced.** rho is 0.404 with the Methods' rejection rule, inside the tolerance (0.333 to 0.407) but near its edge, and 0.361 with the code's. The one-sided p is 0.035 with the Methods' rule, below 0.05, and 0.054 with the code's, above it, so whether the relation is significant depends on three epochs. With the higher condition's reports alone, which the code plots, rho is 0.234.")
md("""### `fig7b-p3-amplitude-condition` and `fig7c-p3-latency-condition`

> The P3 to the name is larger when name intelligibility is higher than when it is lower.

> The P3 to the name is earlier when name intelligibility is higher than when it is lower.""")
code("""
for rule, shift in VARIANTS:
    a, b = p3s("omni", rule, shift)[:, 1], p3s("beam", rule, shift)[:, 1]
    show(f"rule {rule}, shift {shift}: median higher {np.median(a):.2f}, lower {np.median(b):.2f} uV, median difference {np.median(a - b):.2f}, larger in {(a > b).sum()} of 21;",
         o.signrank(a - b, "right"), "paper Z = 3.27, p < 0.001" if shift == "none" else "")
a, b = p3s("omni")[:, 1], p3s("beam")[:, 1]
print("per participant, higher / lower (uV):", ", ".join(f"{s[-3:]} {x:.1f}/{y:.1f}" for s, x, y in zip(subs, a, b)))
""","claim:fig7b-p3-amplitude-condition")
md("**Result: reproduced.** The amplitude is larger in the higher condition by a median of 3.54 uV (Z = 3.34, p = 0.0004). The code's rejection rule gives Z = 3.27, the paper's value.")
code("""
for rule, shift in VARIANTS:
    a, b = p3s("omni", rule, shift)[:, 0], p3s("beam", rule, shift)[:, 0]
    edge = int(np.isin(np.r_[a, b], o.P3_WIN).sum())
    show(f"rule {rule}, shift {shift}: median higher {np.median(a):.0f}, lower {np.median(b):.0f} ms, median difference {np.median(a - b):.0f}, earlier in {(a < b).sum()} of 21, {edge} of 42 latencies at a window edge;",
         o.signrank(a - b, "left"), "paper Z = -2.62, p = 0.004" if shift == "none" else "")
a, b = p3s("omni")[:, 0], p3s("beam")[:, 0]
print("per participant, higher / lower (ms):", ", ".join(f"{s[-3:]} {x:.0f}/{y:.0f}" for s, x, y in zip(subs, a, b)))
""","claim:fig7c-p3-latency-condition")
md("**Result: reproduced.** @@7C@@")

md("""## Tracking of the speech envelopes

### `fig4-attended-above-control`, `fig4-ignored-above-control` and `fig4-attended-above-ignored`

> The neural tracking of the to-be-attended speech envelope is stronger than that of a control envelope that does not match the EEG.

> The neural tracking of the to-be-ignored speech envelope is stronger than that of the control envelope.

> The neural tracking of the to-be-attended speech envelope is stronger than that of the to-be-ignored one.""")
code("""
ROLES = ("attended", "ignored", "control")
V = {s: {k: o.tracking_value(group(s, k)) for k in ROLES} for s in o.SHIFTS}
def compare(x, y, paper):
    for s in o.SHIFTS:
        d = V[s][x] - V[s][y]
        show(f"shift {s}: {x} {V[s][x].mean():.5f}, {y} {V[s][y].mean():.5f}, median difference {np.median(d):.5f}, larger in {(d > 0).sum()} of 21;", o.signrank(d, "right"), paper if s == "none" else "")
compare("attended", "control", "paper Z = 4, p < 0.001")
print(pd.DataFrame(V["none"], index=[s[-3:] for s in subs]).T.to_string(float_format=lambda v: f"{v:.4f}"))

G = {k: o.magnitude(group("none", k)) for k in ROLES}
fig, ax = plt.subplots(figsize=(6.5, 3.2)); wl = o.in_window(-150, 500, o.LAGS)
for k, col in zip(ROLES, (ORANGE, BLUE, GRAY)):
    m, se = G[k].mean(0)[wl], G[k].std(0)[wl] / np.sqrt(21)
    ax.fill_between(o.LAGS[wl], m - se, m + se, color=col, alpha=.2, lw=0); ax.plot(o.LAGS[wl], m, color=col, lw=2, label=k)
ax.set(xlabel="Lag (ms)", ylabel="Cross-correlation magnitude", title="SD over channels, mean and SE over 21 participants", ylim=(0, None), xlim=(-150, 500)); ax.legend(frameon=False, ncol=3)
plt.show()
""","claim:fig4-attended-above-control")
md("**Result: reproduced.** The attended tracking value exceeds the control's (0.00781 against 0.00289 on average; Z = 4.00, p = 0.00003).")
code("""compare("ignored", "control", "paper Z = 3.96, p < 0.001")""","claim:fig4-ignored-above-control")
md("**Result: reproduced.** The ignored tracking value exceeds the control's (0.00613 against 0.00289; Z = 3.96, p = 0.00004).")
code("""compare("attended", "ignored", "paper Z = 1.88, p = 0.03")""","claim:fig4-attended-above-ignored")
md("**Result: reproduced.** The attended value exceeds the ignored one (Z = 1.91, one-sided p = 0.028), and does so with the events moved by 102 ms either way.")
md("""### `fig4-attended-peak` and `fig4-ignored-peak`

> The cross-correlation magnitude function of the attended envelope has a prominent peak at a lag of 156 ms, with the strongest positive values at bilateral temporal channels.

> The cross-correlation magnitude function of the ignored envelope has a prominent peak at a lag of 50 ms, with the strongest positive values at fronto-central channels.

The criteria split each hemisphere's channels into an outer and an inner half by distance from the midline. The distance used is the left-right coordinate on the unit sphere. The two EOG electrodes below the eyes are not over the scalp the claims speak of, so the main split leaves them out (20 channels per hemisphere). With them each hemisphere has 21 channels, and the middle one can go to either half; both are shown.""")
code("""
def halves(eog, middle_outer=True):
    outer = np.zeros(49, bool); use = np.ones(49, bool) if eog else ~EOG
    for side in (1, -1):
        h = np.flatnonzero((side * left > TOL) & use)
        h = h[np.argsort(np.abs(left[h]))]
        outer[h[len(h) // 2 if middle_outer else (len(h) + 1) // 2:]] = True
    return outer, use
SPLITS = {"scalp channels (main)": (False, True), "with EOG, middle channel outer": (True, True), "with EOG, middle channel inner": (True, False)}
BLOCKS = {"blocks 2-5": slice(1, 5), "all blocks (code)": slice(0, 5)}
g = G["attended"].mean(0); lag = peak(g, 100, 200)
print(f"attended peak {lag:.0f} ms (paper 156, tolerance 15.6), magnitude {g[o.LAGS == lag][0]:.4f}, inside 100 to 200 ms: {100 < lag < 200}; maximum over all lags at {o.LAGS[g.argmax()]:.0f} ms")
for bl, sl in BLOCKS.items():
    m = group("none", "attended", sl).mean(0)[:, o.LAGS == lag][:, 0]
    for name, a in SPLITS.items():
        outer, use = halves(*a)
        for side, label in ((1, "left"), (-1, "right")):
            h = side * left > TOL
            k = np.flatnonzero(h & use)[np.argmax(m[h & use])]
            print(f"  {bl}, {name}, {label}: (a) largest {labels[k]} {m[k]:.4f}, outer {bool(outer[k])}; (b) outer mean {m[h & outer].mean():.4f}, inner {m[h & use & ~outer].mean():.4f}")
""","claim:fig4-attended-peak")
md("**Result: reproduced.** The peak is at 158 ms. In each hemisphere the largest value is at an outer channel (E43 left, E35 right), and the outer half has the larger mean, under every split and with four or five blocks.")
code("""
g = G["ignored"].mean(0); lag = peak(g, 0, 100)
print(f"ignored peak {lag:.0f} ms (paper 50, tolerance 5), magnitude {g[o.LAGS == lag][0]:.4f}, inside 0 to 100 ms: {0 < lag < 100}; maximum from -150 to 500 ms at {peak(g, -150, 500):.0f} ms, {g[wl].max():.4f}")
for bl, sl in BLOCKS.items():
    m = group("none", "ignored", sl).mean(0)[:, o.LAGS == lag][:, 0]
    print(f"  {bl}: five largest", [(labels[i], round(float(m[i]), 4)) for i in np.argsort(-m)[:5]])
    for name, a in SPLITS.items():
        outer, use = halves(*a)
        fc = use & ~outer & (front >= -TOL); k = np.argmax(np.where(use, m, -np.inf))
        print(f"  {bl}, {name}: {fc.sum()} fronto-central channels; (a) largest {labels[k]}, one of them {bool(fc[k])}; (b) their mean {m[fc].mean():.4f}, others {m[use & ~fc].mean():.4f}")
""","claim:fig4-ignored-peak")
md("**Result: reproduced.** @@IGN@@")
md("""### `fig4-control-no-profile`

> The cross-correlation magnitude function of the control envelope has no clear temporal profile.""")
code("""
m = {k: G[k].mean(0)[wl] for k in ROLES}
for k in ROLES:
    print(f"{k}: range {np.ptp(m[k]):.5f}, maximum {m[k].max():.5f}, minimum {m[k].min():.5f} (-150 to 500 ms)")
pa, pi = G["attended"].mean(0)[o.LAGS == 158][0], G["ignored"].mean(0)[o.LAGS == 50][0]
print(f"(a) control range below both others: {np.ptp(m['control']) < min(np.ptp(m['attended']), np.ptp(m['ignored']))}")
print(f"(b) control maximum below the attended peak {pa:.5f} and the ignored peak {pi:.5f}: {m['control'].max() < min(pa, pi)}")
""","claim:fig4-control-no-profile")
md("**Result: reproduced.** The control function's range is 0.00076, against 0.00465 for the attended and 0.00255 for the ignored function, and its maximum of 0.00333 is below both peaks.")

md("""## Tracking before and after the name

### `fig5-ignored-increase`, `fig5-attended-increase`, `fig5-increase-not-different` and `fig5b-most-participants-increase`

> The neural tracking of the to-be-ignored speech envelope increases from the 5 s before to the 5 s after the name.

> Against the authors' hypothesis, the neural tracking of the to-be-attended speech envelope also increases from before to after the name.

> The increase in tracking after the name does not differ significantly between the ignored and the attended envelope.

> The increase in tracking after the name is present in most participants for both envelopes, while some show no increase or a decrease.

"Envelope +2 ms" undoes the one-sample offset of the code's envelope segments.""")
code("""
NAMEV = {"main": ("none", 0), "envelope +2 ms": ("none", 1), "events +102 ms": ("+102 ms", 0), "events -102 ms": ("-102 ms", 0)}
def value(role, cond, when, v="main"):
    return o.tracking_value(np.stack([r["name_track"][NAMEV[v]][role, cond, when] for r in R]).astype(float))
def change(role, cond="all", v="main"):
    return value(role, cond, "after", v) - value(role, cond, "before", v)
def increase(role, paper):
    for v in NAMEV:
        d = change(role, "all", v)
        show(f"{v}: {role} before {value(role, 'all', 'before', v).mean():.5f}, after {value(role, 'all', 'after', v).mean():.5f}, median change {np.median(d):.5f}, up in {(d > 0).sum()} of 21;", o.signrank(d), paper if v == "main" else "")
increase("ignored", "paper Z = 3.67, p < 0.001")

fig, axs = plt.subplots(1, 2, figsize=(6.5, 3), sharey=True)
for ax, k, col in zip(axs, ("attended", "ignored"), (ORANGE, BLUE)):
    y = np.stack([value(k, "all", "before"), value(k, "all", "after")])
    ax.plot([0, 1], y, color=GRAY, lw=.7, alpha=.6); ax.plot([0, 1], np.median(y, 1), color=col, lw=2, marker="o", ms=8)
    ax.set(xticks=[0, 1], xticklabels=["before", "after"], title=f"{k}: participants and median", xlim=(-.3, 1.3))
axs[0].set_ylabel("Cross-correlation magnitude"); axs[0].set_ylim(0, None); plt.tight_layout(); plt.show()
""","claim:fig5-ignored-increase")
md("**Result: reproduced.** The ignored envelope's tracking value rises after the name in 19 of 21 participants (Z = 3.67, p = 0.0002), and under every variant.")
code("""increase("attended", "paper Z = 2.69, p = 0.007")""","claim:fig5-attended-increase")
md("**Result: reproduced.** The attended envelope's tracking value rises in 14 of 21 participants (Z = 2.73, p = 0.006), and under every variant p is below 0.05.")
code("""
for v in NAMEV:
    d = change("ignored", "all", v) - change("attended", "all", v)
    show(f"{v}: median difference in change, ignored minus attended, {np.median(d):.5f};", o.signrank(d), "paper Z = 1.58, p = 0.114" if v == "main" else "")
""","claim:fig5-increase-not-different")
md("**Result: reproduced.** The changes do not differ significantly (Z = 1.55, p = 0.12; median difference 0.00068). With the events moved 102 ms earlier the difference would be significant (p = 0.03), but the clock check shows that no such shift applies.")
code("""
A, U = change("attended"), change("ignored")
print("change x 1000, attended / ignored:", ", ".join(f"{s[-3:]} {a * 1e3:.1f}/{u * 1e3:.1f}" for s, a, u in zip(subs, A, U)))
for k, d in (("attended", A), ("ignored", U)):
    print(f"{k}: above zero {(d > 0).sum()} of 21, zero or below {(d <= 0).sum()}; changes from {d.min():.4f} to {d.max():.4f}")
""","claim:fig5b-most-participants-increase")
md("**Result: reproduced.** The change is above zero in 14 participants for the attended and 19 for the ignored envelope, and at or below zero in 7 and 2.")
md("""### `fig6-p3-attended-change`, `fig6-p3-ignored-change` and `fig6-changes-correlation`

> Participants with a larger P3 to their name show a larger increase in the tracking of the attended envelope (r = 0.48, p = 0.03).

> Participants with a larger P3 to their name show a larger increase in the tracking of the ignored envelope (r = 0.54, p = 0.01), a relation numerically stronger than for the attended envelope.

> The changes of the attended and of the ignored envelope are positively related across participants, but not significantly (r = 0.41, p = 0.06).

The code's rejection rule is shown for the P3 here too.""")
code("""
def corr(x, y):
    t = stats.pearsonr(x, y); ci = t.confidence_interval()
    return f"r = {t.statistic:.3f}, p = {t.pvalue:.4f}, 95% CI {ci.low:.2f} to {ci.high:.2f}"
AMP = {"methods": p3s("name")[:, 1], "code": p3s("name", "code")[:, 1]}
def relation(role, paper):
    for rule, amp in AMP.items():
        print(f"P3 (rule {rule}) against {role} change: {corr(amp, change(role))}")
    for v, s in (("events +102 ms", "+102 ms"), ("events -102 ms", "-102 ms")):
        print(f"{v}: {corr(p3s('name', 'methods', s)[:, 1], change(role, 'all', v))}")
    j = [stats.pearsonr(np.delete(AMP["methods"], i), np.delete(change(role), i)).statistic for i in range(21)]
    print(f"leaving out one participant: r from {min(j):.2f} to {max(j):.2f}; {paper}")
relation("attended", "paper r = 0.48, p = 0.03 (tolerance 0.432 to 0.528)")

fig, axs = plt.subplots(1, 2, figsize=(6.5, 3), sharey=True)
for ax, k, col in zip(axs, ("attended", "ignored"), (ORANGE, BLUE)):
    ax.scatter(AMP["methods"], change(k), s=45, color=col, edgecolor="w"); ax.axhline(0, color="k", lw=.5); ax.set(xlabel="P3 amplitude (uV)", title=f"{k} envelope")
axs[0].set_ylabel("Change after the name"); plt.tight_layout(); plt.show()
print("P3 amplitudes from", AMP["methods"].min().round(1), "to", AMP["methods"].max().round(1), "uV")
""","claim:fig6-p3-attended-change")
md("**Result: reproduced.** r = 0.465, p = 0.034, within the tolerance.")
code("""
relation("ignored", "paper r = 0.54, p = 0.01 (tolerance 0.486 to 0.594)")
print("larger than for the attended envelope:", stats.pearsonr(AMP["methods"], U).statistic > stats.pearsonr(AMP["methods"], A).statistic)
""","claim:fig6-p3-ignored-change")
md("**Result: reproduced.** r = 0.538, p = 0.012, within the tolerance and numerically larger than for the attended envelope (0.465).")
code("""
for v in NAMEV:
    print(f"{v}: attended against ignored change {corr(change('attended', 'all', v), change('ignored', 'all', v))}")
print("paper r = 0.41, p = 0.06 (tolerance 0.369 to 0.451)")
""","claim:fig6-changes-correlation")
md("**Result: reproduced.** r = 0.416, p = 0.061, within the tolerance and above 0.05.")

md("""## The two name intelligibility conditions

### `figs2-attended-change-no-condition-effect`, `figs2-ignored-change-no-condition-effect` and `figs2-increase-in-both-conditions`

> The change in tracking of the attended envelope after the name does not differ between the higher and the lower name intelligibility condition.

> The change in tracking of the ignored envelope after the name does not differ between the higher and the lower name intelligibility condition.

> In both name intelligibility conditions the tracking of the attended and of the ignored envelope increases after the name.""")
code("""
def condition(role, paper):
    for v in NAMEV:
        d = change(role, "omni", v) - change(role, "beam", v)
        show(f"{v}: {role}, median change higher {np.median(change(role, 'omni', v)):.5f}, lower {np.median(change(role, 'beam', v)):.5f}, median difference {np.median(d):.5f};", o.signrank(d), paper if v == "main" else "")
condition("attended", "paper Z = 0.92, p = 0.36")
""","claim:figs2-attended-change-no-condition-effect")
md("**Result: reproduced.** Z = 0.92, p = 0.36; the median difference between conditions is 0.0016. Only with the events moved 102 ms earlier, which the clock check excludes, does p fall below 0.05 (0.046).")
code("""condition("ignored", "paper Z = 0.3, p = 0.77")""","claim:figs2-ignored-change-no-condition-effect")
md("**Result: reproduced.** Z = 0.30, p = 0.77; the median difference between conditions is -0.0003.")
code("""
for role in ("attended", "ignored"):
    for cond, label in (("omni", "higher"), ("beam", "lower")):
        d = change(role, cond)
        show(f"{role}, {label}: median change {np.median(d):.5f}, up in {(d > 0).sum()} of 21;", o.signrank(d))
""","claim:figs2-increase-in-both-conditions")
md("**Result: reproduced, on an assumption.** Reading (a) holds: the median change is above zero in all four combinations. Reading (b) does not: the increase is significant for three, but not for the attended envelope in the lower intelligibility condition (12 of 21 participants up, Z = 1.41, p = 0.16). The paper reports no test for this sentence, so (a) is adopted, as the claims file says. Whether the authors' separate tests found an increase in all four is a question for them.")
md("""## Summary

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| `content-questionnaire` | Blocked (data missing) | | 88.66% (SD 6.82%) |
| `name-noticed-by-all-but-one` | Reproduced | 20 of 21 | 20 of 21 |
| `fig3a-name-p3` | Reproduced | Z = 3.68 | Z = 3.79 |
| `fig3a-no-p3-to-control` | Reproduced | same test; control 0.22 uV | no test of its own |
| `fig3a-p3-latency-topography` | Reproduced | 760 ms, posterior | 760 ms, posterior |
| `fig3b-detected-names-p3-amplitude` | Reproduced | rho = 0.404, p = 0.035 | rho = 0.37, p = 0.0516 |
| `fig4-attended-above-control` | Reproduced | Z = 4.00 | Z = 4 |
| `fig4-ignored-above-control` | Reproduced | Z = 3.96 | Z = 3.96 |
| `fig4-attended-above-ignored` | Reproduced | Z = 1.91, p = 0.028 | Z = 1.88, p = 0.03 |
| `fig4-attended-peak` | Reproduced | 158 ms | 156 ms |
| `fig4-ignored-peak` | Reproduced (assumption) | 50 ms | 50 ms |
| `fig4-control-no-profile` | Reproduced | range 0.00076 | by eye |
| `fig5-ignored-increase` | Reproduced | Z = 3.67 | Z = 3.67 |
| `fig5-attended-increase` | Reproduced | Z = 2.73, p = 0.006 | Z = 2.69, p = 0.007 |
| `fig5-increase-not-different` | Reproduced | Z = 1.55, p = 0.12 | Z = 1.58, p = 0.114 |
| `fig5b-most-participants-increase` | Reproduced | 14 and 19 of 21 | "most" |
| `fig6-p3-attended-change` | Reproduced | r = 0.465 | r = 0.48 |
| `fig6-p3-ignored-change` | Reproduced | r = 0.538 | r = 0.54 |
| `fig6-changes-correlation` | Reproduced | r = 0.416 | r = 0.41 |
| `fig7a-fewer-names-detected` | Reproduced | 40% and 30%, Z = 2.58 | 40% and 30%, Z = 2.58 |
| `fig7b-p3-amplitude-condition` | Reproduced | Z = 3.34 | Z = 3.27 |
| `fig7c-p3-latency-condition` | Reproduced | Z = -2.68 | Z = -2.62 |
| `figs2-attended-change-no-condition-effect` | Reproduced | Z = 0.92, p = 0.36 | Z = 0.92, p = 0.36 |
| `figs2-ignored-change-no-condition-effect` | Reproduced | Z = 0.30, p = 0.77 | Z = 0.3, p = 0.77 |
| `figs2-increase-in-both-conditions` | Reproduced (assumption) | medians above zero in all four | no test reported |

**Differences from the paper's method.** The analysis is a Python version of the authors' EEGLAB pipeline. The ICA was not run again: the deposited weights and rejected components are used. The main P3 results follow the rejection rule of the Methods, where the paper's printed counts fit the rule in its code. The channel groups that stand for "posterior", "temporal" and "fronto-central" are the claims file's, as the paper judges the maps by eye.

**About the dataset.** The recordings, events, name times and name reports agree with each other and with the paper. The content questionnaire is missing. The stimulus files have no description. The envelopes were not low-passed at 15 Hz as the paper says. The dataset does not say that the 102 ms delay is already corrected. Two descriptions are wrong (names in "each" block, and the meaning of `incl`), and some words are closer together than the 30 s the paper states.""")
nb=nf.v4.new_notebook(cells=C); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
for i,c in enumerate(nb.cells): c['id']=f"c{i:03d}"
nf.write(nb,'entries/holtze-2021/reproduce_holtze_2021.ipynb')
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,pickle,nbformat; sys.path.insert(0,'entries/holtze-2021'); import matplotlib; matplotlib.use('Agg'); import ownname as o
R_=pickle.load(open(os.environ['TMPDIR']+'/w/R.pkl','rb')); o.load_all=lambda *a:R_
ns={}
for c in nbformat.read('entries/holtze-2021/reproduce_holtze_2021.ipynb',4).cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags')); exec(c.source,ns)
E
python3 -c "import nbformat,yaml,jsonschema" || echo missing
P="--with nbformat,requests,scipy,numpy,pandas,matplotlib"; uv run $P python $TMPDIR/w/build.py && uv run $P python $TMPDIR/w/dev.py > $TMPDIR/w/dev.out 2>&1; grep -v "  sub-0.*MD5\|sourcedata/.*MD5" $TMPDIR/w/dev.out | cut -c1-420
```

**Agent calls Bash**

```bash
sed -n 1,400p schemas/attempt*.json | head -c 14000; ls schemas
```

```
Downloading matplotlib (9.4MiB)
Downloading kiwisolver (1.4MiB)
Downloading fonttools (6.4MiB)
Downloading pillow (6.8MiB)
 Downloaded kiwisolver
 Downloaded fonttools
 Downloaded pillow
 Downloaded matplotlib
Installed 28 packages in 39ms
##### None
dataset ds003516 1.1.3 10.18112/openneuro.ds003516.v1.1.3 | 285 files
in 1.1.0 only: ['stimuli/Block_1_32k.wav', 'stimuli/Block_2_32k.wav', 'stimuli/Block_3_32k.wav', 'stimuli/Block_4_32k.wav', 'stimuli/Block_5_32k.wav']
in 1.1.3 only: []
different content: ['CHANGES', 'README', 'dataset_description.json']
##### None
files read for the analysis, with their checksum ids:
  participants.tsv 513362a928f18d2eaa389cc8f257c50449e85eab
  stimuli/control_envelope_order.mat MD5E-s11195--681814acf7e18ac8f164a0f5a7e36f7a.mat
  stimuli/control_time.mat MD5E-s827--0363e785d3974ca9937b3c614295ab24.mat
  stimuli/name_quest.mat MD5E-s549--80fee9b4f5f4c27d6f36d914b5437f68.mat
[... 252 more lines not kept]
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
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py'; s=open(p).read()
s=s.replace("@@7C@@","The latency is shorter in the higher condition by a median of 124 ms (Z = -2.68, p = 0.004), and earlier in 17 of 21 participants. Two of the 42 latencies lie at an edge of the window. The code's rejection rule gives the same values.")
s=s.replace("@@IGN@@","The peak is at 50 ms. With the EOG electrodes left out the largest value is at a fronto-central channel (E02) and the fronto-central mean is above that of the other channels (0.0049 against -0.0009). Leaving them out is an assumption: with them, and the middle channel counted as outer, E02 falls outside the group and reading (a) fails, while (b) holds under every split. The 50 ms peak is the largest value from 0 to 100 ms, as the criterion asks, but not over the whole function, which is slightly higher at 400 ms (0.0068 against 0.0063).")
s=s.replace('of 21;"','of 21"').replace('.5f};"','.5f}"').replace('window edge;"','window edge"')
s=s.replace("inside the tolerance (0.333 to 0.407) but near its edge, and 0.361 with the code's.","inside the tolerance (0.333 to 0.407) but near its edge, and 0.361 with the code's. With no rejection at all it is 0.414, just outside.")
s=s.replace('print([l for l in readme.replace(". ", ".\\\\n").splitlines() if "10 times" in l][0])','''for v in ("1.1.0", "1.1.3"):
    print(v, "README:", [l for l in o.read("README", v).decode().replace(". ", ".\\\\n").splitlines() if "10 times" in l][0])''')
s=s.replace('print(T.round(12).to_string(','print(T.to_string(')
assert '@@' not in s and 'for v in ("1.1.0"' in s
open(p,'w').write(s)
E
cd entries/holtze-2021
printf 'matplotlib\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: holtze-2021
type: reproduction
title: Hearing one's name in ignored speech, P3 and envelope tracking (Holtze et al. 2021)
description: Tests the findings of Holtze, Jaeger, Debener, Adiloglu and Mirkovic (2021) on OpenNeuro
  ds003516, the EEG of 21 listeners who attended to one of two narratives while their first name
  occurred in the other. It measures the P3 to the name, the tracking of the attended and ignored
  speech envelopes, how that tracking changes after the name, and the effect of attenuating the
  ignored narrative.
license: Apache-2.0
notebooks:
- path: reproduce_holtze_2021.ipynb
  title: Reproducing Holtze et al. (2021) from ds003516
  runtime_minutes: 3
helpers:
- ownname.py
related:
- id: openneuro:ds003516/1.1.3
  relation: uses_data
- id: doi:10.3389/fnins.2021.643705
  relation: reproduces
E
cat > README.md <<'E'
# Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021) from ds003516

Tests the findings of [Holtze et al. (2021)](https://doi.org/10.3389/fnins.2021.643705) on
[OpenNeuro ds003516](https://openneuro.org/datasets/ds003516/versions/1.1.3), version 1.1.3: the EEG
of 21 listeners who attended to one of two narratives while their own first name occurred in the
other.

| Claim | Outcome |
|---|---|
| 88.66% of content questions answered correctly | Blocked: data missing |
| All but one participant noticed their name | Reproduced |
| The name elicits a P3, larger than the response to control words | Reproduced |
| No P3 to the control words | Reproduced |
| The P3 is posterior, at 760 ms | Reproduced |
| Detected names and P3 amplitude, rho = 0.37 | Reproduced |
| Attended and ignored tracking above control (two claims) | Reproduced |
| Attended tracking above ignored | Reproduced |
| Attended peak at 156 ms, bilateral temporal | Reproduced |
| Ignored peak at 50 ms, fronto-central | Reproduced, on an assumption |
| No temporal profile for the control envelope | Reproduced |
| Ignored and attended tracking increase after the name (two claims) | Reproduced |
| The two increases do not differ | Reproduced |
| Most participants show an increase | Reproduced |
| P3 amplitude and the changes in tracking, three correlations | Reproduced |
| Fewer names detected at lower intelligibility | Reproduced |
| P3 larger and earlier at higher intelligibility (two claims) | Reproduced |
| No effect of condition on the changes in tracking (two claims) | Reproduced |
| Tracking increases in both conditions | Reproduced, on an assumption |

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/holtze-2021-01.yaml`](../../attempts/holtze-2021-01.yaml).

Checks made on the files, which passed: participants, ages and exclusions against the paper; five
blocks and 20 names per condition in each included recording; condition orders; name events against
the deposited name times (no difference in 840 names); the number of rejected ICA components; the
montage; no recording deposited twice; the control order pairs no segment with itself; EEG, events
and envelopes share a clock with no shift. What did not pass is in the record's findings.

- `reproduce_holtze_2021.ipynb`: the analysis. It takes about three minutes, most of it streaming
  the 21 recordings (6.7 GB) and filtering them.
- `ownname.py`: loading, cleaning, filtering, ERPs, cross-correlation and the signed-rank test.
  Other notebooks on this dataset can import it.
E
cd ../..
cat > $TMPDIR/w/rec.py <<'E'
import yaml,os
NB='reproduce_holtze_2021.ipynb'
RULE="The main analysis rejects an epoch with more than two bad channels (Methods, P3 Component), where the paper's code rejects one with two or more; the code's rule is shown as a variant."
ICA="The deposited ICA weights and rejected components are used and the ICA is not run again, as in the code's \"reproduce\" mode, because the components were chosen by eye (Methods, Neurophysiological Data, paragraph 1)."
SPL="Bad channels are interpolated with a spherical spline written for this entry in place of EEGLAB's, a standard choice; it touches 18 of 1,680 epochs."
XC="The cross-correlation is scaled by the energies of the two segments, which the Methods do not say and the code does (bjh_07_create_struct_xcorr.m, xcorr with \"coeff\")."
OFF="The envelope segments start one sample (2 ms) earlier than the EEG segments, as in the code (bjh_06_create_struct_seg_xcorr_name.m); undoing this changes no outcome."
P3=[ICA,RULE,SPL]; TR=[ICA,XC]; NM=[ICA,XC,OFF]
O=[]
def add(c,notes,dev,m=None,out='reproduced',**k):
    d={'claim':c,'outcome':out,**k}
    if out!='blocked': d.update(notebook=NB,output='claim:'+c)
    if m is not None: d['measured']=m
    d['notes']=notes
    if dev: d['deviations']=dev
    O.append(d)
add('content-questionnaire',"The answers to the content questionnaire are not in the dataset. No file of version 1.1.3 or 1.1.0 holds them, participants.tsv has no such column, and stimuli/name_quest.mat holds only the reported number of names. The paper's Data Availability Statement names no other place, and its code repository holds no data and does not score the questionnaire.",None,out='blocked',blocked_by='data_missing')
add('name-noticed-by-all-but-one',"20 of the 21 included participants have a value above zero in at least one condition. The other is sub-012, with zero in both.",None,20)
add('fig3a-name-p3',"Mean at Pz from 500 to 1,200 ms is 4.92 uV for the name and 0.22 uV for the control words, larger for the name in 18 of 21 (one-sided Z = 3.68, p = 0.0001; paper Z = 3.79). With the code's rejection rule Z = 3.79, the paper's value. Without rejection Z = 3.20; with events moved by 102 ms later or earlier Z = 3.44 and 3.65.",P3)
add('fig3a-no-p3-to-control',"The same test as fig3a-name-p3 decides (Z = 3.68, p = 0.0001), so the two outcomes are not independent. The control words' grand mean is 0.22 uV (SE 0.46), above zero in 11 of 21; the variant testing them against zero, which is not the paper's, finds nothing (Z = 0.45, p = 0.33).",P3)
add('fig3a-p3-latency-topography',"The grand-average latency is 760 ms; the median individual latency is 778 ms. Both readings of \"posterior\" hold. (a) The largest value is at E39 (7.00 uV), on the midline behind Cz. (b) The mean over the 24 channels behind Cz is 4.33 uV and over the 24 in front 0.61 uV. The code's rejection rule gives the same latency and channel.",P3+["The paper judges the map by eye; the two measures of \"posterior\" are the claims file's."],760)
add('fig3b-detected-names-p3-amplitude',"rho = 0.404 with the Methods' rejection rule, inside the tolerance (0.333 to 0.407) but near its edge, and 0.361 with the code's. The one-sided p is 0.035 with the Methods' rule, below 0.05, and 0.054 with the code's, above it as in the paper (0.0516). The statement's \"non-significant\" therefore holds only with the code's rule. With no rejection rho = 0.414, just outside the tolerance. With the higher condition's reports alone, which the code's Figure 3B plots, rho = 0.234.",P3,0.404)
add('fig4-attended-above-control',"Mean tracking value 0.00781 attended and 0.00289 control, larger in 21 of 21 (one-sided Z = 4.00, p = 0.00003; paper Z = 4).",TR)
add('fig4-ignored-above-control',"Mean tracking value 0.00613 ignored and 0.00289 control, larger in 20 of 21 (one-sided Z = 3.96, p = 0.00004; paper Z = 3.96).",TR)
add('fig4-attended-above-ignored',"Median difference 0.00119, larger for the attended envelope in 13 of 21 (one-sided Z = 1.91, p = 0.028; paper Z = 1.88, p = 0.03).",TR)
SPLIT="The claims file divides each hemisphere's channels into halves by distance from the midline without saying how to measure it or whether the two EOG electrodes count. The left-right coordinate on the unit sphere is used, and the EOG electrodes are left out, as the Methods list them apart as electrooculogram electrodes (Data Acquisition, Neurophysiological Data). Splits with them are shown."
add('fig4-attended-peak',"The peak is at 158 ms, one sample from the paper's 156, and is the maximum over all lags. Both readings of the topography hold in both hemispheres, with the largest value at E43 (left) and E35 (right), under every split of the channels and with four or five blocks.",TR+[SPLIT],158)
add('fig4-ignored-peak',"The peak from 0 to 100 ms is at 50 ms. Over the wider range shown in Figure 4A the function is slightly higher at 400 ms (0.0068 against 0.0063). With the EOG electrodes left out both readings hold, (a) the largest value is at E02, a fronto-central channel, and (b) the fronto-central mean is 0.0049 against -0.0009 elsewhere. With the EOG electrodes counted, each hemisphere has 21 channels; when the middle one is put in the outer half E02 leaves the group and (a) fails, which would make the outcome partially reproduced, and when it is put in the inner half both hold. (b) holds under every split. Question for the paper's authors, which channels do they mean by fronto-central, and is E02 one of them?",TR+["Assumption: "+SPLIT[0].lower()+SPLIT[1:]+" The choice decides reading (a)."],50,assumed=True)
add('fig4-control-no-profile',"From -150 to 500 ms the control function's range is 0.00076, against 0.00465 (attended) and 0.00255 (ignored), and its maximum of 0.00333 is below the attended (0.0103) and ignored (0.0063) peaks. Both readings hold.",TR+["The paper judges this by eye; the two measures are the claims file's."])
add('fig5-ignored-increase',"Mean tracking value 0.01086 before and 0.01569 after the name, up in 19 of 21 (two-sided Z = 3.67, p = 0.0002; paper Z = 3.67).",NM)
add('fig5-attended-increase',"Mean tracking value 0.01206 before and 0.01481 after the name, up in 14 of 21 (two-sided Z = 2.73, p = 0.006; paper Z = 2.69, p = 0.007).",NM)
add('fig5-increase-not-different',"Median difference in change, ignored minus attended, 0.00068 (two-sided Z = 1.55, p = 0.122; paper Z = 1.58, p = 0.114). With the events moved 102 ms earlier p would be 0.03, but the lags of the tracking peaks and of the P3 show that no shift applies.",NM)
add('fig5b-most-participants-increase',"The change is above zero in 14 of 21 for the attended and 19 of 21 for the ignored envelope, and at or below zero in 7 and 2.",NM)
C6=[ICA,RULE,XC,OFF]
add('fig6-p3-attended-change',"r = 0.465, two-sided p = 0.034 (paper r = 0.48, p = 0.03); 0.473 with the code's rejection rule. Leaving out one participant r is from 0.41 to 0.56.",C6,0.465)
add('fig6-p3-ignored-change',"r = 0.538, two-sided p = 0.012 (paper r = 0.54, p = 0.01), and the same with the code's rejection rule. Larger than for the attended envelope (0.465). Leaving out one participant r is from 0.41 to 0.61.",C6,0.538)
add('fig6-changes-correlation',"r = 0.416, two-sided p = 0.061, above 0.05 (paper r = 0.41, p = 0.06).",NM,0.416)
add('fig7a-fewer-names-detected',"Medians 40% (higher) and 30% (lower). 13 participants reported more names in the higher condition, 6 the same and 2 fewer (one-sided Z = 2.58, p = 0.005, as in the paper).",None,[40,30])
add('fig7b-p3-amplitude-condition',"Median difference 3.54 uV, larger in the higher condition in 17 of 21 (one-sided Z = 3.34, p = 0.0004; paper Z = 3.27). With the code's rejection rule Z = 3.27, the paper's value.",P3)
add('fig7c-p3-latency-condition',"Median difference -124 ms, earlier in the higher condition in 17 of 21 (one-sided Z = -2.68, p = 0.004; paper Z = -2.62). Two of 42 latencies are at an edge of the window. The code's rejection rule gives the same values.",P3)
add('figs2-attended-change-no-condition-effect',"Median difference between conditions 0.0016 (two-sided Z = 0.92, p = 0.36, as in the paper). With the events moved 102 ms earlier p would be 0.046, but no shift applies.",NM)
add('figs2-ignored-change-no-condition-effect',"Median difference between conditions -0.0003 (two-sided Z = 0.30, p = 0.77, as in the paper).",NM)
add('figs2-increase-in-both-conditions',"Reading (a) holds, the median change is above zero in all four combinations (attended 0.0030 higher and 0.0017 lower, ignored 0.0043 and 0.0019). Reading (b) does not, as the attended envelope in the lower condition does not increase significantly (12 of 21 up, Z = 1.41, p = 0.16); the other three do (p = 0.017, 0.002 and 0.007). Question for the paper's authors, what did the separate tests of each condition that the Methods announce (Speech Envelope Tracking, paragraph 3) give, and does the sentence rest on them?",NM+["Assumption: \"an increase\" is read as a median change above zero (reading a), not as a significant test in each condition (reading b), because the paper reports no test for the sentence; the claims file names this as the best-supported reading."],assumed=True)
F=[]
def fd(kind,st,sev=None,out=None,ver=None,about=None):
    d={'kind':kind}
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=st
    if out: d.update(notebook=NB,output=out)
    if ver: d['versions']=ver
    F.append(d)
B=['1.1.0','1.1.3']
fd('data_missing',"The answers to the content questionnaire (10 questions after each of the five blocks), from which the paper reports 88.66% correct, are not in the dataset. No behavioural file or column holds them.",'major','finding-content-questionnaire-missing',B)
fd('metadata_insufficient',"The 14 files under stimuli/ have no description. Nothing in the dataset says that sig1 and sig2 are the envelopes of the left and right narrative, that c1 and c2 in name_time and control_time are times in each of them, what the fields of name_quest mean, or that the rows of rand_array are the included participants in order. The meanings come from the paper's code; the audio of version 1.1.0 confirms the sides.",'major','finding-stimuli-undocumented')
fd('other',"The deposited speech envelopes were not low-passed at 15 Hz before the derivative, as the paper says (Methods, Speech Envelope Tracking). In the first two minutes of block 1 they match the audio of version 1.1.0 passed through the filter of order 4 in the paper's extract_envelope.m (r = 0.97 and 0.95), which at 32 kHz passes 200 Hz with a gain of 0.999, and not a 15 Hz low-pass (r = 0.15 and 0.14). They keep 10 and 21% of their power above 50 Hz. Version 1.1.3 no longer holds the audio needed to make them again.",'major','finding-envelope-not-lowpassed',B,'data')
fd('metadata_insufficient',"The dataset does not say whether the 102 ms delay between EEG and event markers, which the paper corrects, is already corrected in its events. The data show that it is. With no shift the tracking peaks fall at 158 and 50 ms and the P3 at 760 ms, as in the paper; with a shift of 102 ms either way none does.",'minor','finding-delay-undocumented')
fd('metadata_error',"Two descriptions are wrong. The README says the name occurred 10 times in each 10-minute block, but block 1 has none. participants.json describes the level incl of the column incl as \"participants were excluded for analysis\", while it marks the 21 included ones, and does not list the level excl.",'minor','finding-wrong-descriptions',B)
fd('other',"Some words are closer together than the paper states (at least 30 s apart). In name_time.mat 2 of 36 gaps between names in story 1 are shorter, the shortest 23.2 s, and in control_time.mat 3 of 72 gaps between control words, the shortest 24.4 s.",'minor','finding-gaps-under-30s',B,'data')
fd('code_mismatch',"The Methods reject an epoch when more than two channels exceed 150 uV and interpolate one or two; the code (bjh_05_tbt.m with TBT 2.5.0) rejects it from two channels on. The counts the paper prints (16 epochs rejected, a single channel interpolated in 15) are exactly those of the code's rule here; the Methods' rule gives 13 rejected, 15 with one and 3 with two channels interpolated. The rule moves the one-sided p of Figure 3B across 0.05 (0.035 and 0.054) and changes no outcome.",out='finding-rejection-rule')
fd('code_mismatch',"The code's Figure 3B plots the names detected in the higher intelligibility condition, where the Methods use the average of the two conditions. The averaged values give the paper's rho (0.361 with the code's rejection rule, paper 0.37); the plotted ones give 0.182.",out='claim:fig3b-detected-names-p3-amplitude')
fd('methods_unavailable',"The Methods say that the segments before and after the name were also tested for each intelligibility condition separately, but no result is given, while the Results say that tracking increased in both conditions. Question for the authors, what did these tests give? Here the attended envelope in the lower condition does not increase significantly (p = 0.16). It was assumed that the sentence rests on the medians of Supplementary Figure S2.",out='claim:figs2-increase-in-both-conditions')
fd('methods_unavailable',"The paper does not say which channels it calls fronto-central, temporal or posterior. Question for the authors, which channels are meant, and is E02, the largest for the ignored envelope at 50 ms, a fronto-central one? It was assumed that the EOG electrodes do not count when each hemisphere is divided into halves; counting them can take E02 out of the group.",out='claim:fig4-ignored-peak')
A={'schema_version':3,'id':'holtze-2021-01','datasets':[{'archive':'openneuro','id':'ds003516','version':'1.1.3','doi':'10.18112/openneuro.ds003516.v1.1.3','relation':'primary'}],
'paper':'doi:10.3389/fnins.2021.643705','date':'2026-12-26','entry':'holtze-2021',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51940700449'}},
'inputs':[{'what':"Audio of block 1 (stimuli/Block_1_32k.wav), used only to check how the deposited envelopes were made and which side each belongs to; version 1.1.3 no longer holds it.",'source':'OpenNeuro ds003516 version 1.1.0, doi:10.18112/openneuro.ds003516.v1.1.0'},
{'what':"The paper's analysis code, read for the parameters and the meaning of the stimulus files; no code or number is taken from it as data.",'source':'https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447'}],
'outcomes':O,'findings':F}
open('attempts/holtze-2021-01.yaml','w').write(yaml.safe_dump(A,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/w/rec.py
uv run --with nbformat python $TMPDIR/w/build.py
python3 tools/entry.py lock entries/holtze-2021 2>&1 | tail -3; time python3 tools/entry.py all entries/holtze-2021 2>&1 | tail -20; date -u; git status --short
```

```
wrote holtze-2021/requirements.lock.txt (Python 3.13, with hashes)

[36mFile [39m[32m~/work/encore-registry/encore-registry/entries/holtze-2021/ownname.py:80[39m, in [36mread[39m[34m(path, version)[39m
[32m     78[39m [38;5;28;01mtry[39;00m:
[32m     79[39m     r = requests.get(f[[33m"[39m[33murls[39m[33m"[39m][[32m0[39m], timeout=[32m300[39m)
[32m---> [39m[32m80[39m     [30;43mr[39;49m[30;43m.[39;49m[30;43mraise_for_status[39;49m[30;43m([39;49m[30;43m)[39;49m
[32m     81[39m     [38;5;28;01mif[39;00m [38;5;28mlen[39m(r.content) == f[[33m"[39m[33msize[39m[33m"[39m]:
[32m     82[39m         [38;5;28;01mreturn[39;00m r.content

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/holtze-2021/.venv/lib/python3.13/site-packages/requests/models.py:1167[39m, in [36mResponse.raise_for_status[39m[34m(self)[39m
[32m   1162[39m     http_error_msg = (
[32m   1163[39m         [33mf[39m[33m"[39m[38;5;132;01m{[39;00m[38;5;28mself[39m.status_code[38;5;132;01m}[39;00m[33m Server Error: [39m[38;5;132;01m{[39;00mreason[38;5;132;01m}[39;00m[33m for url: [39m[38;5;132;01m{[39;00m[38;5;28mself[39m.url[38;5;132;01m}[39;00m[33m"[39m
[32m   1164[39m     )
[32m   1166[39m [38;5;28;01mif[39;00m http_error_msg:
[32m-> [39m[32m1167[39m     [38;5;28;01mraise[39;00m HTTPError(http_error_msg, response=[38;5;28mself[39m)

[31mHTTPError[39m: 500 Server Error: Internal Server Error for url: https://openneuro.org/crn/datasets/ds003516/objects/60b9cb63187325b71f807bfec72ef23cac49fde9?filename=README


0 error(s)
[... 19 more lines not kept]
```

**Agent**

The only failure is the archive returning a 500 for the 1.1.0 README. I'm checking whether that persists, and adding a wait between retries.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/holtze-2021/ownname.py'; s=open(p).read()
s=s.replace("import io\n\nimport numpy","import io\nimport time\n\nimport numpy").replace("            if attempt == 3:\n                raise\n","            if attempt == 3:\n                raise\n            time.sleep(2 * 3 ** attempt)     # 2, 6, 18 s\n")
open(p,'w').write(s)
E
cat > $TMPDIR/w/rd.py <<'E'
import sys; sys.path.insert(0,'entries/holtze-2021'); import ownname as o
for v in('1.1.3','1.1.0'):
    try: print(v,o.read('README',v)[:400])
    except Exception as e: print(v,'ERR',str(e)[:90])
E
uv run --with requests,scipy,numpy,pandas python $TMPDIR/w/rd.py
```

```
1.1.3 b'Within this experiment 25 participants performed a two-competing speaker paradigm. Participants were instructed to either attend to the left or right audio book. The paradigm consisted of five 10-minute blocks of audio book presentation. In each 10-minute block the participants own name was presented 10 times, embedded within the to-be-ignored audio book. A 10-minute block could either be presente'
1.1.0 ERR 500 Server Error: Internal Server Error for url: https://openneuro.org/crn/datasets/ds0035
```

**Agent**

It persists, so the README check will use 1.1.3 only and that finding won't claim 1.1.0. I'll run the cached dev pass first to catch any other failures, then the full clean run.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/w/'
s=open(T+'build.py').read(); s=s.replace('for v in ("1.1.0", "1.1.3"):\n    print(v, "README:"','for v in ("1.1.3",):\n    print(v, "README:"'); assert 'for v in ("1.1.3",)' in s; open(T+'build.py','w').write(s)
s=open(T+'rec.py').read(); s=s.replace("'finding-wrong-descriptions',B)","'finding-wrong-descriptions')"); open(T+'rec.py','w').write(s)
E
python3 $TMPDIR/w/rec.py; P="--with nbformat,requests,scipy,numpy,pandas,matplotlib"; uv run --with nbformat python $TMPDIR/w/build.py
uv run $P python $TMPDIR/w/dev.py > $TMPDIR/w/dev.out 2>&1; tail -2 $TMPDIR/w/dev.out
(python3 tools/entry.py check entries/holtze-2021 | tail -8) && python3 tools/entry.py run entries/holtze-2021 2>&1 | tail -4; date -u
```

```
ignored, higher: median change 0.00427, up in 16 of 21: Z = 3.15, p = 0.00166, n = 21 (other continuity form Z = 3.13, p = 0.00176) 
ignored, lower: median change 0.00185, up in 16 of 21: Z = 2.69, p = 0.00707, n = 21 (other continuity form Z = 2.68, p = 0.00744) 
0 error(s)
Installed kernelspec registry-holtze-2021 in executed/holtze-2021/.venv/share/jupyter/kernels/registry-holtze-2021
pass  reproduce_holtze_2021.ipynb  (127 s)
Sat Dec 26 11:45:41 UTC 2026
```

**Agent**

The clean run passes in about 2 minutes. Next: confirm the executed outputs match the tested numbers, look at the figures, build the handover package and run the final checks.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cmp.py <<'E'
import nbformat,os,re,base64
T=os.environ['TMPDIR']+'/w/'
nb=nbformat.read('executed/holtze-2021/reproduce_holtze_2021.ipynb',4)
out='\n'.join(o.text for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='stream')
dev=set(l.rstrip() for l in open(T+'dev.out')); miss=[l for l in out.splitlines() if l.rstrip() not in dev]
print('lines',len(out.splitlines()),'differ from dev:',miss[:12])
print([o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type in('error',) or o.get('name')=='stderr'])
i=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): i+=1; open(T+f'f{i}.png','wb').write(base64.b64decode(o.data['image/png']))
from PIL import Image
im=[Image.open(T+f'f{k}.png') for k in range(1,i+1)]; W=max(x.width for x in im); C=Image.new('RGB',(W*2,max(x.height for x in im)*((i+1)//2)),'white')
for k,x in enumerate(im): C.paste(x,((k%2)*W,(k//2)*max(y.height for y in im)))
C.save(T+'all.png')
E
uv run --with nbformat,pillow python $TMPDIR/w/cmp.py; echo $TMPDIR
python3 tools/entry.py handover entries/holtze-2021; python3 tools/entry.py check entries/holtze-2021 | tail -5
grep -nE "—|\brather\b" entries/holtze-2021/{README.md,ownname.py,entry.yaml,reproduce_holtze_2021.ipynb} attempts/holtze-2021-01.yaml; ls executed/holtze-2021/handover; git status --short claims; date -u
```

```
Installed 11 packages in 5ms
lines 343 differ from dev: ['', '', '21 participants in 114 s', '', '', '', '', '', '', '', '', '']
[]
/tmp/claude-1001
wrote executed/holtze-2021/handover
0 error(s)
holtze-2021.yaml
ownname.py
reproduce_holtze_2021.ipynb
Sat Dec 26 11:46:13 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

Result: no output.

**Agent**

The attempt on `holtze-2021` is finished: of the 25 claims, 24 are reproduced (2 of them on a stated assumption) and 1 is blocked. The entry's checks give 0 errors, the clean run passed, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| `content-questionnaire` | **Blocked**, `data_missing` | not in the dataset | 88.66% |
| `name-noticed-by-all-but-one` | Reproduced | 20 of 21 | 20 of 21 |
| `fig3a-name-p3` | Reproduced | Z = 3.68 | 3.79 |
| `fig3a-no-p3-to-control` | Reproduced | same test; control 0.22 uV | no test of its own |
| `fig3a-p3-latency-topography` | Reproduced | 760 ms, posterior | 760 ms, posterior |
| `fig3b-detected-names-p3-amplitude` | Reproduced, near the tolerance edge | rho = 0.404, p = 0.035 | 0.37, p = 0.0516 |
| `fig4-attended-above-control` | Reproduced | Z = 4.00 | 4 |
| `fig4-ignored-above-control` | Reproduced | Z = 3.96 | 3.96 |
| `fig4-attended-above-ignored` | Reproduced | Z = 1.91 | 1.88 |
| `fig4-attended-peak` | Reproduced | 158 ms | 156 ms |
| `fig4-ignored-peak` | Reproduced, **assumed** | 50 ms | 50 ms |
| `fig4-control-no-profile` | Reproduced | both readings hold | by eye |
| `fig5-ignored-increase` | Reproduced | Z = 3.67 | 3.67 |
| `fig5-attended-increase` | Reproduced | Z = 2.73 | 2.69 |
| `fig5-increase-not-different` | Reproduced | p = 0.12 | 0.114 |
| `fig5b-most-participants-increase` | Reproduced | 14 and 19 of 21 | "most" |
| `fig6-p3-attended-change` | Reproduced | r = 0.465 | 0.48 |
| `fig6-p3-ignored-change` | Reproduced | r = 0.538 | 0.54 |
| `fig6-changes-correlation` | Reproduced | r = 0.416 | 0.41 |
| `fig7a-fewer-names-detected` | Reproduced | 40% and 30%, Z = 2.58 | same |
| `fig7b-p3-amplitude-condition` | Reproduced | Z = 3.34 | 3.27 |
| `fig7c-p3-latency-condition` | Reproduced | Z = -2.68 | -2.62 |
| `figs2-attended-change-no-condition-effect` | Reproduced | p = 0.36 | 0.36 |
| `figs2-ignored-change-no-condition-effect` | Reproduced | p = 0.77 | 0.77 |
| `figs2-increase-in-both-conditions` | Reproduced, **assumed** | all four medians above zero | no test reported |

In `fig3b`, the paper's "non-significant" holds only under the code's epoch rejection rule (p = 0.054), not under the rule in the Methods (p = 0.035).

## 2. Findings, assumptions and questions

**Dataset**
- **Major:** the content questionnaire answers are missing.
- **Major:** the 14 stimulus files have no description.
- **Major:** the deposited envelopes were not low-passed at 15 Hz as the paper says. They match the order-4 filter in the paper's code (r = 0.97 and 0.95) and not a true 15 Hz filter (r = 0.15 and 0.14).
- **Minor:** the dataset does not say that the 102 ms delay is already corrected. The data show that it is.
- **Minor:** two descriptions are wrong, the names "in each block" in the README and the meaning of `incl`.
- **Minor:** some words are less than the stated 30 s apart.

**Paper**
- The Methods reject an epoch with more than two bad channels, the code with two or more. The paper's printed counts (16 rejected, 15 interpolated) are exactly the code's.
- The code's Figure 3B plots one condition's name reports, where the Methods use the average of both.

**Assumptions, each with a question for the authors**
- **`fig4-ignored-peak`:** the two EOG electrodes are left out when the channels are grouped. Counting them can make this claim partially reproduced. Which channels are "fronto-central"?
- **`figs2-increase-in-both-conditions`:** "increase" is read as a median change above zero. The attended envelope in the lower condition is not significant (p = 0.16). What did the separate tests per condition give?

I asked a reader no questions.

## 3. Points about the protocol

1. **Version to pin.** The protocol says to pin the version the paper cites (1.1.0), but the prompt names 1.1.3. I used 1.1.3 and showed by checksum that every file analysed is the same in both.
2. **Reading an older version.** The protocol does not say whether one may be read for a check. I read one audio file from 1.1.0 and listed it under `inputs`.
3. **Claims header against the files.** The header repeats the paper's 15 Hz description of the envelopes, which the files contradict. The protocol has no route for this, since it is not a misreading of the paper. I used the deposited files and recorded a finding.
4. **Open details inside the claims file's own measures.** Step 1.6 covers details the paper leaves open, not ones the criterion leaves open, such as how to split the channels. I treated them the same way.
5. **Findings about the paper.** It is not said whether these should name a notebook cell. I named one for each.
6. **Whole recordings.** The archive guide says not to download whole files, but filtering needs the full recording. I read them into memory only.

## 4. Runtime and failures

- The clean run takes about 2 minutes, streaming 6.7 GB at about 1.2 GB of memory per process with four processes. All work ended by 11:46 UTC.
- The first full run failed because OpenNeuro returns a 500 error for the 1.1.0 README. That check now reads 1.1.3 only, retries now wait between attempts, and the second run passed.

## End of run

30 turns, 16 minutes, $3.64 at API prices, result: success.
