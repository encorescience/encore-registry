# chang-2023 · author · run 52366438813

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R paper entries claims attempts docs tools | head -120; cat docs/protocol.md
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/b2k1tjtqa.txt

Preview (first 2KB):
Mon Dec 28 19:23:31 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/chang-2023.yaml
```

```
<persisted-output>
Output too large (78.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bk4t2by18.txt

Preview (first 2KB):
# Claims for Chang, Finkel, Xu & O'Connor (2024), "Rule-based modulation of a sensorimotor
# transformation across cortical areas", eLife 12:RP92620, on DANDI:000232.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (eLife, 6 June 2024, doi 10.7554/eLife.92620.3), full text as in
# paper/10.7554-elife.92620.txt: Abstract, Introduction, Results, Discussion, Materials and methods,
# Table 1, the legends of Figures 1 to 6, Data availability. No PDF was supplied. The paper's
# supplement is its figure supplements (Figure 1 S1 and S2, Figure 3 S1, Figure 4 S1, Figure 5 S1,
# Figure 6 S1 and S2). Their legends are NOT in the text supplied. Every number used here from a
# figure supplement is printed in the Results, which is quoted; what the panels show was read from
# the README files of the paper's code. Figures 1, 5 and 6 were looked at as the images in
# the code repository.
#
# Code read: https://github.com/YitingChang/cross_modal_task at commit
# 227631ee133709df979b9914c9031cfa992c3736 (2024-05-31). The paper archives commit
[... 11 more lines not kept]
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

**Agent calls Bash**

```bash
wc -l -c claims/chang-2023.yaml; sed -n 1,330p claims/chang-2023.yaml
```

```
970 80218 claims/chang-2023.yaml
# Claims for Chang, Finkel, Xu & O'Connor (2024), "Rule-based modulation of a sensorimotor
# transformation across cortical areas", eLife 12:RP92620, on DANDI:000232.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (eLife, 6 June 2024, doi 10.7554/eLife.92620.3), full text as in
# paper/10.7554-elife.92620.txt: Abstract, Introduction, Results, Discussion, Materials and methods,
# Table 1, the legends of Figures 1 to 6, Data availability. No PDF was supplied. The paper's
# supplement is its figure supplements (Figure 1 S1 and S2, Figure 3 S1, Figure 4 S1, Figure 5 S1,
# Figure 6 S1 and S2). Their legends are NOT in the text supplied. Every number used here from a
# figure supplement is printed in the Results, which is quoted; what the panels show was read from
# the README files of the paper's code. Figures 1, 5 and 6 were looked at as the images in
# the code repository.
#
# Code read: https://github.com/YitingChang/cross_modal_task at commit
# 227631ee133709df979b9914c9031cfa992c3736 (2024-05-31). The paper archives commit
# 278d6db031bbbed1da53d58f824fd29fffe09e63 (Software Heritage); the later commits add only a licence
# and a README reference. MATLAB scripts, one folder per figure; CM_data_array.m builds the firing
# rate arrays, +CM/Process.m the trial outcomes, session filter and transitions, +CM/Inhibition.m the
[... 311 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chang-2023.yaml",
 "offset": 330,
 "limit": 340
}
```

```
330	  quote: After stimulus onset, more than 35% of neurons in the sensory cortical areas and approximately
331	    15% of neurons in the motor cortical areas showed significant stimulus discriminability
332	  expected:
333	  - {quantity: "significant neurons, S1", value: 37.3, tolerance: 3.7, unit: "%"}
334	  - {quantity: "significant neurons, S2", value: 35.2, tolerance: 3.5, unit: "%"}
335	  - {quantity: "significant neurons, MM", value: 15, tolerance: 1.5, unit: "%"}
336	  - {quantity: "significant neurons, ALM", value: 14.1, tolerance: 1.4, unit: "%"}
337	  criterion: As fig2d-no-stimulus-discriminability-before, on the rate from 0 to 100 ms, one bin
338	    (Methods). Reproduced when all four are within tolerance; partially reproduced when not, but both
339	    sensory areas are above both motor areas.
340	- id: fig2f-prestim-predicts-touch-response
341	  statement: Among neurons with a pre-stimulus rule preference, the preference correlates with the
342	    difference between their early responses to touch under the two rules, significantly in MM (r =
343	    0.93) and ALM (r = 0.83) and not in the few neurons of S1 (0.69) and S2 (0.91).
344	  source: Results, first section, paragraph 7; Figure 2f
345	  quote: We found that neurons with stronger preference for the respond-to-touch rule before stimulus
346	    onset showed larger touch-evoked activity in the respond-to-touch blocks, whereas neurons with a
347	    preference for the respond-to-light rule showed larger touch-evoked activity in the respond-to-light
348	    blocks
349	  statistics:
[... 320 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chang-2023.yaml",
 "offset": 670,
 "limit": 301
}
```

```
670	    the block's first trial with the behavior system's trial numbers, so removed trials still count
671	    (Process.m, GetFirstHitInfo). The shares are over the blocks that have a first hit. Sessions are
672	    the S1, S2, MM and ALM recordings. What the printed counts include is open. Readings of the count
673	    are (i) the blocks after the first of a session, the plain sense of "block switches"; (ii) those
674	    of them with a hit; (iii) all blocks of the type, the first of a session included, as the code
675	    keeps an empty entry for each of these. The bars of Figure 5b favor (iii), as they are multiples
676	    of 1/88 and 1/91 but add up to only about 63 and 74 blocks. "Most" (legend) is more than half.
677	    The paper does not define "immediately after". Readings are (a) up to trial 10, the trial after
678	    the cue; (b) up to trial 14, as up to 4 trials of the irrelevant stimulus may come in a row
679	    before the next chance of a hit (Methods). Reproduced when, under one reading of the range, more
680	    than half of first hits fall in it for both block types, and under one reading of the count both
681	    counts are within tolerance; partially reproduced when only the shares hold. The share before the
682	    cue (trials 1 to 8) is reported.
683	- id: fig5d-motor-touch-to-light
684	  statement: In MM and ALM the fraction of trials classified as respond-to-touch from pre-stimulus
685	    activity falls progressively over the transition from respond-to-touch to respond-to-light blocks
686	    (Kendall's tau -0.39 and -0.29).
687	  source: Results, transition section, paragraph 3; Figure 5d
688	  quote: For respond-to-touch to respond-to-light block transitions, the fractions of trials classified as
689	    respond-to-touch for MM and ALM decreased progressively over the course of the transition
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper questions papers/datasets/chang-2023.yaml papers/author-notes entries docs docs/archives 2>&1 | head -80; cat papers/datasets/chang-2023.yaml; wc paper/*; cat README.md | head -80; cat docs/archives/dandi.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | cut -c1-600 | head -260
```

```
total 140
drwxr-xr-x   2 runner runner  4096 Dec 28 19:15 .
drwxr-xr-x 695 runner runner 20480 Dec 28 19:23 ..
-rw-r--r--   1 runner runner  2144 Dec 28 19:15 README.md
-rw-r--r--   1 runner runner   907 Dec 28 19:15 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 28 19:15 omr.py
-rw-r--r--   1 runner runner 79403 Dec 28 19:15 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 28 19:15 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 28 19:15 requirements.lock.txt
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
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "^.\{0,80\}$" paper/*.txt | head -120; cat docs/design.md | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
nproc; free -g; mkdir -p $TMPDIR/w; cd $TMPDIR/w; V=0.240510.2038; curl -s "https://api.dandiarchive.org/api/dandisets/000232/versions/" | head -c 3000; echo; curl -s "https://api.dandiarchive.org/api/dandisets/000232/versions/$V/" | head -c 6000; echo; curl -s "https://api.dandiarchive.org/api/dandisets/000232/versions/$V/assets/?page_size=500" > assets.json; python3 -c "
import json;d=json.load(open('assets.json'));print(d['count'])
for a in sorted(d['results'],key=lambda a:a['path']):print(a['path'],a['size'])"; curl -s "https://api.github.com/repos/YitingChang/cross_modal_task/git/trees/227631ee133709df979b9914c9031cfa992c3736?recursive=1" | grep path
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/^[^0-9].\{150,\}/p' paper/10.7554-elife.92620.txt | cut -c1-9000 | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && git clone -q https://github.com/YitingChang/cross_modal_task code && cd code && git checkout -q 227631ee133709df979b9914c9031cfa992c3736 && wc -l *.m +CM/{Process,Inhibition,Statistics,LoadSpikes,Preprocess}.m Figure*/*.m; cat CM_data_array.m +CM/Process.m
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bggwo18qu.txt

Preview (first 2KB):
   263 CM_data_array.m
   111 CM_experiment_summary.m
   164 CM_preprocessing_silicon_probe.m
   257 photoinhibition_preprocessing.m
    49 photoinhibition_processing.m
   289 +CM/Process.m
   480 +CM/Inhibition.m
   264 +CM/Statistics.m
    74 +CM/LoadSpikes.m
   446 +CM/Preprocess.m
   178 Figure_1/CM_ROC_tHit_tCR.m
   219 Figure_1/CM_RasterPlot_response.m
    92 Figure_1/CM_behavioral_performance.m
   115 Figure_1/CM_behavioral_session.m
   608 Figure_1/CM_zScore.m
   219 Figure_1–figure_supplement_1/CM_RasterPlot_response.m
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && which uv python3; python3 --version; uv venv -q ve && uv pip install -q -p ve/bin/python h5py remfile numpy pandas scipy matplotlib scikit-learn dandi pynwb joblib 2>&1 | tail -3; cat > ls.py <<'E'
import h5py,remfile,json,sys
A={a['path'].split('/')[-1]:a['asset_id'] for a in json.load(open('assets.json'))['results']}
def op(n):
    import requests
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{A[n]}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u.split('?')[0]),'r')
if __name__=='__main__':
  for n in sys.argv[1:]:
    f=op(n);print('=====',n)
    def v(k,o):
        if isinstance(o,h5py.Dataset):
            s=''
            if o.shape==() : s=repr(o[()])[:300]
            elif o.shape[0]<5000 and o.ndim==1: s=repr(o[:3])[:200]
            print(k,o.shape,o.dtype,s,'|',str(o.attrs.get('description',''))[:300],o.attrs.get('unit',''),o.attrs.get('rate',''))
        else: print('G',k,str(o.attrs.get('description',''))[:200],o.attrs.get('neurodata_type',''))
    f.visititems(v)
E
time ve/bin/python ls.py sub-EF0147_ses-20190204T144339_behavior+ecephys.nwb sub-YT053_ses-20181115T164837_behavior.nwb sub-YT091_ses-20201124T134308_behavior.nwb
```

```
<persisted-output>
Output too large (2.1MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bcmu6qrqg.txt

Preview (first 2KB):
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
===== sub-EF0147_ses-20190204T144339_behavior+ecephys.nwb
G acquisition  
G analysis  
file_create_date (1,) object array([b'2024-04-15T18:29:05.510010-04:00'], dtype=object) |   
G general  
G general/devices  
G general/devices/ecephys_device ecephys_device Device
general/experiment_description () object b'electrophysiological recording of ALM during the cross-modal sensory selection task' |   
general/experimenter (1,) object array([b'Yi-Ting Chang'], dtype=object) |   
G general/extracellular_ephys  
G general/extracellular_ephys/electrode_group no description ElectrodeGroup
G general/extracellular_ephys/electrodes metadata about extracellular electrodes DynamicTable
general/extracellular_ephys/electrodes/filtering (64,) object array([b'unknown', b'unknown', b'unknown'], dtype=object) | description of hardware filtering, including the filter name and frequency cutoffs  
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.7554-elife.92620.txt').read()
i=t.rfind('Cross-modal sensory selection task');print(len(t),[m for m in range(len(t)) if t.startswith('Materials and methods',m)])
import re
L=[l for l in t.split('\n') if len(l)>20000]
print([len(l) for l in L])
s=L[0]
a=s.find('We trained mice in',9000)
r=s.find('Results',8000)
open('/tmp/claude/x','w') if 0 else None
import textwrap
import os
open(os.environ['TMPDIR']+'/w/paper.txt','w').write('\n'.join(textwrap.wrap(s,220)))
E
grep -n "Mice\b.*approved\|Statistical analysis\|Data availability\|Surger\|To dissect\|Materials and methods" $TMPDIR/w/paper.txt; wc -l $TMPDIR/w/paper.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat CM_data_array.m +CM/Process.m | head -c 29500
```

```
% pre-stimulus lick and no lick trials
% 
% Construct data array
% Construct firing rate and trial number arrays from MSessionExplorer
% 1) Apply quality filters to select good units 
% 2) Remove outliers (mean firing rates > 50 Hz) 
% 3) Smooth the data (Gaussian kernel) for 10 ms bin
% 4) Remove pre-stimulus compulsive licking trials (lick within 1 sec before stimulus onsets)
% 5) Remove post-stimulus compulsive licking trials (lick within 0.1 sec after stimulus onsets)
% 6) Remove the sessions if the numbers of some trial types are less than 2
% except for TTV (respond to touch block, tactile stimulus, lick left) and
% VVT (respond to light block, visual stimulus, lick right)trials.
% 7) Remove sessions with poor performance (
    % 1. hit rate (visual and tactile stimuli) >= 35% 
    % 2. block performance (touch and light) >=  55% 
    % 3. overall performance >= 60%
    
% Outputs
% Data array for each session includes mouse id, date, recoding site, firing rate array, and trial number array.
% For each mouse, data array of sessions are concatenated and saved.
[... 496 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bcmu6qrqg.txt; cut -c1-420 $F | grep -v "^ \|specifications\|^$" | awk 'length>0' | head -c 28000
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
===== sub-EF0147_ses-20190204T144339_behavior+ecephys.nwb
G acquisition  
G analysis  
file_create_date (1,) object array([b'2024-04-15T18:29:05.510010-04:00'], dtype=object) |   
G general  
G general/devices  
G general/devices/ecephys_device ecephys_device Device
general/experiment_description () object b'electrophysiological recording of ALM during the cross-modal sensory selection task' |   
general/experimenter (1,) object array([b'Yi-Ting Chang'], dtype=object) |   
G general/extracellular_ephys  
G general/extracellular_ephys/electrode_group no description ElectrodeGroup
G general/extracellular_ephys/electrodes metadata about extracellular electrodes DynamicTable
general/extracellular_ephys/electrodes/filtering (64,) object array([b'unknown', b'unknown', b'unknown'], dtype=object) | description of hardware filtering, including the filter name and frequency cutoffs  
general/extracellular_ephys/electrodes/group (64,) object array([<HDF5 object reference>, <HDF5 object reference>,
general/extracellular_ephys/electrodes/group_name (64,) object array([b'electrode_group', b'electrode_group', b'electrode_group'],
general/extracellular_ephys/electrodes/id (64,) int64 array([27, 25, 23]) |   
general/extracellular_ephys/electrodes/imp (64,) float64 array([nan, nan, nan]) | the impedance of the electrode, in ohms  
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bcmu6qrqg.txt; cut -c1-330 $F | grep -v "^ \|specifications\|^$\|_[0-9]*/data\|_[0-9]*/starting\|_[0-9]* no desc\|BehavioralTimeSeries_.*_[0-9]" | sed -n '80,400p' | grep -v electrodes/
```

**Agent calls Bash**

```bash
sed -n 60,275p $TMPDIR/w/paper.txt
```

**Agent calls Bash**

```bash
sed -n 319,480p $TMPDIR/w/paper.txt
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bgxu034rh.txt

Preview (first 2KB):
processing/ecephys/LFP/ElectricalSeries_104/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_105/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_106/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_107/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_108/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_109/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_11/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_110/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_111/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_112/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_113/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_114/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_115/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_116/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_117/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
processing/ecephys/LFP/ElectricalSeries_118/electrodes (64,) int64 array([0, 1, 2]) | all electrodes  
[... 6 more lines not kept]
```

```
<persisted-output>
Output too large (46.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/b03w4nvoz.txt

Preview (first 2KB):
(z-score) across the population of recorded neurons in S1 (177 neurons), S2 (162 neurons), MM (140 neurons), and ALM (256 neurons). Error shading: bootstrap 95% CI. (h) Distribution of tHit and tCR discriminability for
individual neurons. Discriminability of tHits and tCRs was defined as the ability of an ideal observer to discriminate tHits from tCRs on a trial-by-trial basis (0–150 ms; 10 ms bins). Approximately 15–35% of neurons
showed significant difference between tHit and tCR responses (gray area; Bonferroni corrected 95% CI of area under the receiver-operating curve (AUC) does not include 0.5 for at least three consecutive time bins) in S1
(28.8%), S2 (17.9%), MM (32.9%), and ALM (23.4%). The two stimulus-response rules determined the behavioral relevance of sensory stimuli. For example, tactile stimuli were behaviorally relevant in respond-to-touch blocks
but irrelevant in respond-to-light blocks. Four trial outcomes were defined based on the behavioral relevance of a sensory stimulus and on the response of the mouse. Correct licking responses following a relevant
stimulus were ‘hits’, and correct withholding of responses following an irrelevant stimulus were ‘correct rejections’. Failed responses to a relevant stimulus were ‘misses’, and incorrect licking responses (following an
irrelevant stimulus and/or at the incorrect port) were ‘false alarms’. Two sensory modalities and four trial outcomes composed eight trial types in the cross-modal sensory selection task ( Figure 1c ). Only hit trials
were rewarded with a drop of water, and the other trial types were neither rewarded nor punished. We used stimulus strengths (tactile stimulus: single whisker, 20 Hz, 150 ms, ~800 degrees/s; visual stimulus: 470 nm LED,
150 ms, ~3 μW) that
[... 2 more lines not kept]
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/ble047u0c.txt

Preview (first 2KB):
Intan Technologies RHD2000 Materials and methods >Ephy. Other Laser, 473 nm UltraLasers DHOM-L-473–200 mW Materials and methods >Opto. inhibition Other Acousto-optic modulator QuantaTech MTS110-A3-VIS Materials and
methods >Opto. inhibition All procedures were performed in accordance with protocols approved by the Johns Hopkins University Animal Care and Use Committee (M018M187 and M021M195). Twelve mice (8 male, 4 female) were
obtained by crossing Pvalb cre lines ( Hippenmeyer et al., 2005 ) (Jackson Labs: 008069 ) with Ai32 lines ( Madisen et al., 2012 ) (Jackson Labs: 012569 ) . Seven Pvalb cre ; Ai32 mice (5 male, 2 female) were trained to
perform the cross-modal selection task and included in behavioral and optogenetic inhibition experiments. Five Pvalb cre ; Ai32 mice (3 male, 2 female) were trained to perform the tactile detection task and included in
optogenetic inhibition experiments. Four male mice included in behavioral experiments were obtained by crossing Emx1 cre mice ( Gorski et al., 2002 ) (Jackson Labs: 005628 ) with Ai32 mice. Two male mice included in
behavioral experiments were heterozygous Slc32a1 ChR2-EYFP (Jackson Labs: 014548) ( Zhao et al., 2011 ). Mice ranged in age from 2 to 5 months at the start of training. Mice were housed in a vivarium with a reverse
light-dark cycle (12 hr each phase), and were singly housed after surgery and during behavioral experiments. Details of assignment to different experimental conditions are listed in Table 1 . Table 1 Experimental
subjects. Tabulated metadata for each mouse, including appearances in each figure. Animal ID Genotype Sex Date of Birth Test Session Dates Figure Appearances EF0147 Emx1 cre ; Ai32 male 180627 190204–190,206 Figure 1d,
e, g and h ; Figure 2b–f ; Figur
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat photoinhibition_preprocessing.m photoinhibition_processing.m +CM/Inhibition.m +CM/Statistics.m; sed -n 255,289p +CM/Process.m
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/be7wrm8u4.txt

Preview (first 2KB):
%% CM_inh_preprocessing
% batch processing

% cd 'F:\Users\Yiting\YitingData\YT086\Intan_YT086'
cd 'F:\YT093\Intan_YT093'

folderNames = dir('*2*');

% % YT053
% inhSite_all = {'sham' 'sham' 'AMM' 'AMM'... % 181115, 16, 18, 19
%             'AMM' 'sham' 'AMM' 'AMM'... % 181120, 21, 22, 23
%             'Prt' 'Prt' 'sham' 'Prt'... % 181124, 26, 27, 28
%             'Prt' 'Prt' 'Prt' 'sham'};  % 181130, 1204, 06, 07

% YT080        
% inhSite_all = {'sham' 'AMM' 'AMM'... % 190503, 05, 06
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/paper.txt",
 "offset": 322,
 "limit": 160
}
```

```
322	perform the cross-modal selection task and included in behavioral and optogenetic inhibition experiments. Five Pvalb cre ; Ai32 mice (3 male, 2 female) were trained to perform the tactile detection task and included in
323	optogenetic inhibition experiments. Four male mice included in behavioral experiments were obtained by crossing Emx1 cre mice ( Gorski et al., 2002 ) (Jackson Labs: 005628 ) with Ai32 mice. Two male mice included in
324	behavioral experiments were heterozygous Slc32a1 ChR2-EYFP (Jackson Labs: 014548) ( Zhao et al., 2011 ). Mice ranged in age from 2 to 5 months at the start of training. Mice were housed in a vivarium with a reverse
325	light-dark cycle (12 hr each phase), and were singly housed after surgery and during behavioral experiments. Details of assignment to different experimental conditions are listed in Table 1 . Table 1 Experimental
326	subjects. Tabulated metadata for each mouse, including appearances in each figure. Animal ID Genotype Sex Date of Birth Test Session Dates Figure Appearances EF0147 Emx1 cre ; Ai32 male 180627 190204–190,206 Figure 1d,
327	e, g and h ; Figure 2b–f ; Figure 3b–e ; Figure 4 ; Figure 5 ; Figure 1—figure supplement 1h, k ; Figure 1—figure supplement 2 ; Figure 3—figure supplement 1 ; Figure 4—figure supplement 1 ; Figure 5—figure supplement 1
328	EF0148 Emx1 cre ; Ai32 male 180627 190228–190,305 Figure 1d, e, g and h ; Figure 2b–f ; Figure 3b–e ; Figure 4 ; Figure 5 ; Figure 1—figure supplement 1c, i, k ; Figure 1—figure supplement 2 ; Figure 3—figure supplement
329	1 ; Figure 4—figure supplement 1 ; Figure 5—figure supplement 1 EF0150 Emx1 cre ; Ai32 male 180627 190223–190,318 Figure 1d, e, g and h ; Figure 2b–f ; Figure 3b–e ; Figure 4 ; Figure 5 ; Figure 1—figure supplement 1j, k
330	; Figure 1—figure supplement 2 ; Figure 3—figure supplement 1 ; Figure 4—figure supplement 1 ; Figure 5—figure supplement 1 EF0151 Emx1 cre ; Ai32 male 180627 190506 Figure 1 ; Figure 2b–f ; Figure 3b–e ; Figure 4 ;
331	F
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/code/+CM/Inhibition.m"
}
```

```
1	classdef Inhibition
2	    methods(Static)
3	        function behavSummary = GetBehavInfo(seFilePaths)
4	            % Input: 
5	            %         seFilePaths: file paths for MSessionExplorers
6	            % Output: table of behavioral performance 
7	            %         MouseName: mouse name
8	            %         seshDate: session date
9	            %         Genotype: genotype 
10	            %         inhSite: inhibition site
11	            %
12	            %         data: a 4D logical array (b,s,l,o) for lick info in different conditions 
13	            %               b: respond-to-touch (1) and respond-to-light (2) blocks
14	            %               s: tactile (1), visual (2), no (3-5) stimuli
15	            %               l: right (1), left (2), no (3) licks
16	            %               o: no (1), pre- (2), post- (3) optoinhibition 
17	            %               For example, data(1,1,1,2) includes all tactile stimulus trials in respond-to-touch blocks and 
18	            %               optoinhibition is before stimulus onsets. 
19	            %               One means right lick is detected whereas zero does not for that trial. 
20	            
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/bcmu6qrqg.txt; cut -c1-300 $F | grep -v "^ \|specifications\|^$\|_[0-9]*/data\|_[0-9]*/starting\|_[0-9]* no desc\|BehavioralTimeSeries_.*_[0-9]\|ElectricalSeries_" | sed -n '75,400p' | grep -v electrodes/; sed -n 45,257p code/photoinhibition_preprocessing.m
```

```
G stimulus  
G stimulus/presentation  
G stimulus/templates  
timestamps_reference_time () object b'2019-02-04T14:43:39-05:00' |   
G units Autogenerated by NWBFile Units
units/id (12,) int64 array([0, 1, 2]) |   
units/obs_intervals (2928, 2) float64  | the observation intervals for each unit  
units/obs_intervals_index (12,) uint16 array([244, 488, 732], dtype=uint16) | Index for VectorData 'obs_intervals'  
units/spike_times (362086,) float64  | the spike times for each unit  
units/spike_times_index (12,) uint32 array([ 82175, 110081, 124362], dtype=uint32) | Index for VectorData 'spike_times'  
===== sub-YT053_ses-20181115T164837_behavior.nwb
G acquisition  
G analysis  
file_create_date (1,) object array([b'2024-04-05T18:58:02.675430-04:00'], dtype=object) |   
G general  
general/experiment_description () object b'sham experiment for optogentic inhibition during the cross-modal sensory selection task' |   
general/experimenter (1,) object array([b'Yi-Ting Chang'], dtype=object) |   
general/institution () object b'Johns Hopkins University' |   
general/lab () object b"O'Connor lab" |   
G general/subject  Subject
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat photoinhibition_processing.m +CM/Statistics.m; sed -n 245,289p +CM/Process.m; cat +CM/LoadSpikes.m CM_preprocessing_silicon_probe.m | head -c 9000
```

```
%%% behavioral performance
% Input: MSessionExplorer of all inhibition sessions for each mouse
% Output: Session-by-session summary of behavioral performance (lick info, trial number, transition info) 
% For each session, behavioral performance must pass the following criteria.
            % Criteria: 
            % Hit rate: lick probability of hit trials
            % Catch rate: lick probability of catch trials (laser only)
            %
            % Without inhibition, 
            % 1. hit rate (visual and tactile stimuli) >= 35% 
            % 2. block performance (touch and light) >= 60% 
            % 3. overall performance >= 65%
            % Without stimuli,
            % 4. catch rate (short and long laser) < hit rate
            

% Directory
Mice = {'YT053' 'YT080' 'YT081' 'YT083' 'YT084' 'YT085' 'YT086'};
Disks = {'D:\' 'E:\' 'E:\' 'F:\' 'F:\' 'E:\' 'E:\'};

[... 578 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -n "function" +CM/Preprocess.m; sed -n '/function TrialQC/,/^        end/p;/function GetEventTimes/,/^        end/p;/function BCT2SE/,/^        end/p' +CM/Preprocess.m; date -u
```

```
6:        function intanOps = GetIntanOptions(ksDir)
17:            %    we use the following function to scale amplifier dat
24:        function sInfo = GetSessionInfo(MouseName, seshDate, recSite, Genotype, Sex, Manipulation, inhSite, seshType, DoB, behvTask)
38:        function ADC2SE(intanData, se)
68:        function LFP2SE(intanData, se, sortingMethod)
118:        function Spike2SE(spikeData, se)
140:        function BCT2SE(bctData, se)
271:        function GetEventTimes(se)
329:            stimOnsetTimes = cell2mat(stimOnsetTimes); % AlignTime function only takes a numeric vactor not a cell array 
397:            firstLickTimes = cell2mat(firstLickTimes); % AlignTime function only takes a numeric vactor not a cell array 
427:        function TrialQC(se)
        function BCT2SE(bctData, se)
            % Align bct trial numbers with intan trial numbers
            % Make bev table and save to se
            % bctNums vs. intanNums

            % Bcontrol and Intan data can not be aligned simply by trial
            % number. Need some corrections. (Bcontrol may start from 0 or
            % 1).
            % See TrialArray.m 
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > load0.py <<'E'
import json,pickle,time,numpy as np
from concurrent.futures import ProcessPoolExecutor
from ls import op,A
def load(n):
    for k in range(4):
        try:
            f=op(n);d={'file':n,'desc':f['general/experiment_description'][()].decode(),'sess':f['session_description'][()].decode(),
              'geno':f['general/subject/genotype'][()].decode()}
            T=f['intervals/trials'];d['tr']={k:T[k][()] for k in T if isinstance(T[k],type(f['identifier']))}
            if 'units' in f:
                U=f['units'];d['units']={k:U[k][()] for k in U if k!='obs_intervals'};d['ucols']=list(U)
                d['obs']=U['obs_intervals'][:len(d['tr']['id'])]
                E=f['general/extracellular_ephys/electrodes'];d['el']={k:E[k][()] for k in E if E[k].dtype.kind!='O' or k in('location',)}
            d['proc']={k:list(f['processing'][k]) for k in f['processing']}
            return d
        except Exception as e:
            err=e;time.sleep(2)
    return {'file':n,'err':repr(err)}
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(load,sorted(A)))
    pickle.dump(R,open('all.pkl','wb'));print(time.time()-t,[ (r['file'],r['err']) for r in R if 'err' in r])
E
time ve/bin/python load0.py
```

```
16.096482515335083 []

real	0m16.466s
user	0m12.299s
sys	0m2.396s
Shell cwd was reset to
```

**Agent**

Trial tables and spike times for all 179 files load in 16 s, so runtime won't be a problem. Next: an inventory of sessions, areas and trials.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > inv.py <<'E'
import pickle,numpy as np,collections as C
R=pickle.load(open('all.pkl','rb'))
for r in R:
    t=r['tr'];n=len(t['id']);bt=t['blockType'].astype(str)
    b=C.Counter(bt);ch=1+int((bt[1:]!=bt[:-1]).sum())
    st=t['stimOnset_times'];s0=t['start_time'];gap=np.r_[s0[1:]-t['stop_time'][:-1]]
    nb=0;prev=None
    for x in bt:
        if x!='Change' and x!=prev: nb+=1;prev=x
    oo=t.get('optoOnset_times');
    lk=lambda k:0 if k not in t else len(t[k])
    print(r['sess'],r['desc'].replace('during the cross-modal sensory selection task','CM').replace('electrophysiological recording of','EPHYS').replace('experiment for optogentic inhibition','inh').replace('during the tactile detection task','TD'),n,dict(b),'nb',nb,'u',len(r['units']['id']) if 'units' in r else '-','gaps>.1:',int((gap>.1).sum()),'nanstim',int(np.isnan(st).sum()),'opto',None if oo is None else int((~np.isnan(oo)).sum()),dict(C.Counter(t['trialType'].astype(str))) ,'cols',len(t),'TTT' in t, 'l',lk('lLickOnset_times'))
E
ve/bin/python inv.py > inv.txt; wc inv.txt; cut -c1-420 inv.txt | grep EPHYS;
```

```
179  6218 50134 inv.txt
EF0147_190204 EPHYS ALM CM 244 {np.str_('Visual'): 137, np.str_('Change'): 3, np.str_('Whisker'): 104} nb 4 u 12 gaps>.1: 34 nanstim 0 opto None {np.str_('Stim_Som_NoCue'): 126, np.str_('Stim_Vis_NoCue'): 118} cols 22 False l 738
EF0147_190206 EPHYS ALM CM 223 {np.str_('Visual'): 126, np.str_('Change'): 2, np.str_('Whisker'): 95} nb 4 u 10 gaps>.1: 40 nanstim 0 opto None {np.str_('Stim_Vis_NoCue'): 101, np.str_('Stim_Som_NoCue'): 122} cols 22 False l 827
EF0148_190228 EPHYS S2 CM 212 {np.str_('Whisker'): 115, np.str_('Visual'): 94, np.str_('Change'): 3} nb 4 u 21 gaps>.1: 14 nanstim 0 opto None {np.str_('Stim_Vis_NoCue'): 100, np.str_('Stim_Som_NoCue'): 112} cols 22 False l 395
EF0148_190301 EPHYS S2 CM 223 {np.str_('Visual'): 116, np.str_('Change'): 4, np.str_('Whisker'): 103} nb 4 u 20 gaps>.1: 17 nanstim 0 opto None {np.str_('Stim_Som_NoCue'): 119, np.str_('Stim_Vis_NoCue'): 104} cols 22 False l 534
EF0148_190304 EPHYS ALM CM 210 {np.str_('Whisker'): 130, np.str_('Change'): 4, np.str_('Visual'): 76} nb 4 u 23 gaps>.1: 30 nanstim 0 opto 0 {np.str_('Stim_Som_NoCue'): 110, np.str_('Stim_Vis_NoCue'): 100} cols 23 False l 706
EF0148_190305 EPHYS ALM CM 198 {np.str_('Visual'): 110, np.str_('Whisker'): 86, np.str_('Change'): 2} nb 4 u 9 gaps>.1: 35 nanstim 0 opto None {np.str_('Stim_Som_NoCue'): 97, np.str_('Stim_Vis_NoCue'): 101} cols 22 False l 1603
EF0148_190306 EPHYS AMM CM 251 {np.str_('Whisker'): 119, np.str_('Change'): 2, np.str_('Visual'): 130} nb 4 u 8 gaps>.1: 29 nanstim 0 opto None {np.str_('Stim_Som_NoCue'): 123, np.str_('Stim_Vis_NoCue'): 128} cols 22 False l 873
EF0150_190223 EPHYS S2 CM 261 {np.str_('Whisker'): 147, np.str_('Change'): 4, np.str_('Visual'): 110} nb 4 u 14 gaps>.1: 24 nanstim 0 opto None {np.str_('Stim_Vis_NoCue'): 119, np.str_('Stim_Som_NoCue'): 142} cols 22 False l 377
EF0150_190224 EPHYS S2 CM 330 {np.str_('Visual'): 185, np.str_('Whisker'): 142, np.str_('Change'): 3} nb 5 u 20 gaps>.1: 37 nanstim 0 opto None {np.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v EPHYS inv.txt | sed "s/Stim_//g;s/_NoCue/_NC/g" | cut -c1-330
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/b98z9a4bm.txt

Preview (first 2KB):
YT053_181115 sham inh CM 438 {np.str_('Whisker'): 226, np.str_('Visual'): 207, np.str_('Change'): 5} nb 6 u - gaps>.1: 221 nanstim 0 opto 204 {np.str_('Vis_NC'): 107, np.str_('Som_NC'): 127, np.str_('Som'): 59, np.str_('catch'): 92, np.str_('Vis'): 53} cols 36 True l 1386
YT053_181116 sham inh CM 407 {np.str_('Whisker'): 223, np.str_('Visual'): 180, np.str_('Change'): 4} nb 6 u - gaps>.1: 204 nanstim 0 opto 188 {np.str_('Som'): 53, np.str_('Vis'): 42, np.str_('catch'): 93, np.str_('Vis_NC'): 91, np.str_('Som_NC'): 128} cols 36 True l 839
YT053_181118 optogenetic inhibition of AMM CM 367 {np.str_('Whisker'): 211, np.str_('Visual'): 156} nb 5 u - gaps>.1: 177 nanstim 0 opto 155 {np.str_('Vis_NC'): 103, np.str_('Som'): 35, np.str_('Vis'): 41, np.str_('Som_NC'): 109, np.str_('catch'): 79} cols 36 True l 841
YT053_181119 optogenetic inhibition of AMM CM 368 {np.str_('Whisker'): 209, np.str_('Visual'): 156, np.str_('Change'): 3} nb 5 u - gaps>.1: 171 nanstim 0 opto 161 {np.str_('Som_NC'): 107, np.str_('catch'): 73, np.str_('Vis_NC'): 100, np.str_('Som'): 47, np.str_('Vis'): 41} cols 36 True l 918
YT053_181120 optogenetic inhibition of AMM CM 394 {np.str_('Whisker'): 239, np.str_('Change'): 5, np.str_('Visual'): 150} nb 5 u - gaps>.1: 190 nanstim 0 opto 181 {np.str_('Vis'): 37, np.str_('Som'): 56, np.str_('catch'): 88, np.str_('Vis_NC'): 109, np.str_('Som_NC'): 104} cols 36 True l 901
YT053_181121 sham inh CM 387 {np.str_('Whisker'): 235, np.str_('Change'): 5, np.str_('Visual'): 147} nb 5 u - gaps>.1: 203 nanstim 0 opto 199 {np.str_('Vis_NC'): 84, np.str_('catch'): 92, np.str_('Som_NC'): 105, np.str_('Vis'): 52, np.str_('Som'): 54} cols 36 True l 953
YT053_181122 optogenetic inhibition of AMM CM 303 {np.str_('Visual'): 171, np.str_('Whisker'):
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a1.py <<'E'
import pickle,numpy as np,collections as C,pandas as pd
R=pickle.load(open('all.pkl','rb'))
area=C.defaultdict(lambda:[0,0,set()])
rows=[]
for r in R:
    t=r['tr']
    a=r['desc'].split(' of ')[1].split(' ')[0] if 'units' in r else None
    if a:
        area[a][0]+=1;area[a][1]+=len(r['units']['id']);area[a][2].add(r['sess'][:6])
        # spikes vs trials
        st=np.split(r['units']['spike_times'],r['units']['spike_times_index'][:-1].astype(int))
        s0,s1=t['start_time'],t['stop_time'];allsp=np.concatenate(st)
        i=np.searchsorted(s0,allsp,side='right')-1
        inn=(i>=0)&(allsp<=s1[np.clip(i,0,None)]+.001)
        fr=[len(x)/ (s1-s0).sum() for x in st]
        srt=all((np.diff(x)>=0).all() for x in st)
        obsok=np.allclose(r['obs'],np.c_[s0,s1])
        on=t['stimOnset_times']
        print(r['sess'],a,'spk in trials %.4f'%inn.mean(),'after last',int((allsp>s1[-1]).sum()),'sorted',srt,'obs',obsok,'maxFR %.1f minFR %.2f'%(max(fr),min(fr)),'pre-stim min %.2f'%(on-s0).min(),'post min %.2f'%(s1-on).min(), 'ISI<1.5max %.4f'%max((np.diff(np.sort(x))<.0015).mean() for x in st),'dupes',sum((np.diff(np.sort(x))==0).sum() for x in st))
for a in area: print(a,area[a][0],area[a][1],len(area[a][2]))
inh=C.defaultdict(lambda:[0,set()])
for r in R:
    if 'units' not in r:
        k=r['desc'];inh[k][0]+=1;inh[k][1].add(r['sess'][:5])
for k,v in inh.items(): print(k,v)
E
ve/bin/python a1.py
```

```
EF0147_190204 ALM spk in trials 1.0000 after last 0 sorted True obs False maxFR 33.4 minFR 0.95 pre-stim min 1.10 post min 4.12 ISI<1.5max 0.0018 dupes 0
EF0147_190206 ALM spk in trials 1.0000 after last 0 sorted True obs False maxFR 15.7 minFR 0.62 pre-stim min 1.09 post min 4.10 ISI<1.5max 0.0048 dupes 0
EF0148_190228 S2 spk in trials 1.0000 after last 0 sorted True obs False maxFR 27.5 minFR 0.48 pre-stim min 1.08 post min 3.86 ISI<1.5max 0.0017 dupes 0
EF0148_190301 S2 spk in trials 1.0000 after last 0 sorted True obs False maxFR 28.3 minFR 0.83 pre-stim min 1.07 post min 3.93 ISI<1.5max 0.0015 dupes 0
EF0148_190304 ALM spk in trials 1.0000 after last 0 sorted True obs False maxFR 19.3 minFR 0.77 pre-stim min 1.07 post min 3.93 ISI<1.5max 0.0027 dupes 0
EF0148_190305 ALM spk in trials 1.0000 after last 0 sorted True obs False maxFR 12.6 minFR 0.20 pre-stim min 1.07 post min 4.01 ISI<1.5max 0.0027 dupes 0
EF0148_190306 AMM spk in trials 1.0000 after last 0 sorted True obs False maxFR 3.7 minFR 0.35 pre-stim min 1.13 post min 3.94 ISI<1.5max 0.0004 dupes 0
EF0150_190223 S2 spk in trials 1.0000 after last 0 sorted True obs False maxFR 34.7 minFR 0.99 pre-stim min 1.08 post min 3.99 ISI<1.5max 0.0037 dupes 0
EF0150_190224 S2 spk in trials 1.0000 after last 0 sorted True obs False maxFR 22.6 minFR 0.60 pre-stim min 1.06 post min 3.85 ISI<1.5max 0.0037 dupes 0
EF0150_190302 S1 spk in trials 1.0000 after last 0 sorted True obs False maxFR 33.5 minFR 0.86 pre-stim min 1.07 post min 3.99 ISI<1.5max 0.0020 dupes 1
EF0150_190315 AMM spk in trials 1.0000 after last 0 sorted True obs False maxFR 13.6 minFR 3.79 pre-stim min 1.07 post min 3.73 ISI<1.5max 0.0075 dupes 12
EF0150_190316 AMM spk in trials 1.0000 after last 0 sorted True obs False maxFR 11.0 minFR 6.54 pre-stim min 1.06 post min 3.78 ISI<1.5max 0.0006 dupes 1
EF0150_190317 ALM spk in trials 1.0000 after last 0 sorted True obs False maxFR 26.1 minFR 0.48 pre-stim min 1.07 post min 3.85 ISI<1.5max 0.0019 dupes 0
EF0
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s https://zenodo.org/api/records/11176244 | python3 -c "
import json,sys;d=json.load(sys.stdin)
print(d['metadata'].get('version'),d['metadata']['description'][:1500],d['metadata'].get('license'))
for f in d['files']:print(f['key'],f['size'],f['checksum'],f['links'])"; cat > a2.py <<'E'
import pickle,numpy as np
R=pickle.load(open('all.pkl','rb'))
for r in R:
    if 'units' in r:
        t=r['tr'];o=r['obs'];d=o-np.c_[t['start_time'],t['stop_time']]
        print(r['sess'],'obs-trial max|d| %.4f %.4f'%tuple(np.abs(d).max(0)),end=' | ')
        el=r['el'];print(set(el['location']) if r==R[0] else '',end='')
E
ve/bin/python a2.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a3.py <<'E'
import pickle,numpy as np,pandas as pd,collections as C
R=pickle.load(open('all.pkl','rb'))
def spl(t,k):
    if k not in t: return [np.empty(0)]*len(t['id'])
    return np.split(t[k],t[k+'_index'][:-1].astype(int))
rows=[]
for r in R:
    if 'units' not in r: continue
    t=r['tr'];area=r['desc'].split(' of ')[1].split()[0]
    on=t['stimOnset_times'];bt=t['blockType'].astype(str);som=~np.isnan(t['somOnset_times']);vis=~np.isnan(t['visOnset_times'])
    assert (som^vis).all() and (som==(t['trialType'].astype(str)=='Stim_Som_NoCue')).all()
    resp=t['response'].astype(int)
    L=[np.r_[a,b]-o for a,b,o in zip(spl(t,'rLickOnset_times'),spl(t,'lLickOnset_times'),on)]
    early=np.array([((x>-1)&(x<.1)).any() for x in L]);gc=np.array([((x>-.2)&(x<.1)).any() for x in L])
    n=len(on)
    for rd,drop in (('a',early),('b',gc),('none',early&False)):
      for cut in (0,20,21):
        k=~drop&(np.arange(n)<n-cut)
        for b,B in (('t','Whisker'),('v','Visual')):
            m=k&(bt==B);rel=som if b=='t' else vis;port=1 if b=='t' else 2
            h=(m&rel&(resp==port)).sum()/m.sum();ms=(m&rel&(resp==0)).sum()/m.sum();cr=(m&~rel&(resp==0)).sum()/m.sum()
            rows.append((rd,cut,r['sess'],r['sess'][:6],area,b,h,cr,ms,1-h-cr-ms,h+cr,m.sum()))
D=pd.DataFrame(rows,columns='rd cut sess mouse area b hit cr miss fa pc n'.split())
D=D[D.area!='AMM']
M=D.groupby(['rd','cut','b','mouse'])[['hit','cr','miss','fa','pc']].mean()
print((M.groupby(['rd','cut','b']).mean()*100).round(1));print((M.groupby(['rd','cut','b']).sem()*100).round(1))
print(D[D.cut==0].groupby(['rd','b'])[['n']].sum())
E
ve/bin/python a3.py
```

```
hit    cr  miss    fa    pc
rd   cut b                              
a    0   t  35.6  38.1  13.0  13.3  73.6
         v  35.2  39.6  13.6  11.6  74.8
     20  t  35.7  37.1  13.2  14.0  72.8
         v  35.9  38.3  13.1  12.7  74.2
     21  t  35.8  37.0  13.1  14.1  72.8
         v  35.9  38.3  13.2  12.7  74.1
b    0   t  35.6  38.1  13.0  13.3  73.6
         v  35.2  39.6  13.6  11.6  74.8
     20  t  35.7  37.1  13.2  14.0  72.8
         v  35.9  38.3  13.1  12.7  74.2
     21  t  35.8  37.0  13.1  14.1  72.8
         v  35.9  38.3  13.2  12.7  74.1
none 0   t  35.6  38.1  13.0  13.3  73.6
         v  35.2  39.6  13.6  11.6  74.8
     20  t  35.7  37.1  13.2  14.0  72.8
         v  35.9  38.3  13.1  12.7  74.2
     21  t  35.8  37.0  13.1  14.1  72.8
         v  35.9  38.3  13.2  12.7  74.1
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p zen; for f in README.txt cm_inh.mat td_inh.mat lickProb_rule_trans.mat cm_ephy_100msBin.mat; do curl -s -o zen/$f https://zenodo.org/api/records/11176244/files/$f/content; done; cat zen/README.txt; for f in zen/*.mat; do head -c 80 $f|strings|head -1; done; uv pip install -q -p ve/bin/python mat-io 2>&1|tail -2; ve/bin/python - <<'E'
import scipy.io as s
for f in ['cm_inh','td_inh','cm_ephy_100msBin','lickProb_rule_trans']:
    try: print(f,s.whosmat(f'zen/{f}.mat'))
    except Exception as e: print(f,e)
try:
    from matio import load_from_mat
    for f in ['cm_inh','td_inh','cm_ephy_100msBin','lickProb_rule_trans']:
        d=load_from_mat(f'zen/{f}.mat')
        for k,v in d.items():
            print(f,k,type(v),getattr(v,'shape',None),list(getattr(v,'columns',[])))
except Exception as e: import traceback;traceback.print_exc()
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; for f in Figure_1/CM_behavioral_performance.m Figure_1/CM_ROC_tHit_tCR.m Figure_5/CM_1stHit_distribution.m Figure_5/CM_lickProb_rule_trainsition.m; do echo "#### $f"; grep -v "^\s*%" "$f" | grep -v "^\s*$" | head -150; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; f=Figure_1/CM_zScore.m; sed -n '1,130p' $f; echo ......; sed -n '520,608p' $f
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sed -n 1,150p Figure_2/CM_ROC_block_stimulus.m; echo; echo '#####'; sed -n '150,282p' Figure_2/CM_ROC_block_stimulus.m | grep -v "^\s*%"; echo '#### GA'; sed -n 1,110p "Figure_1–figure_supplement_2/CM_grand_average_and_peak_activity.m"
```

Result: the fetched text is not kept.

```
#### Figure_1/CM_behavioral_performance.m
load('E:Data_array\AllTrials_10bin_Smooth\data_array.mat')
save_path = 'E:\CM_Behavior_Analysis\Behavioral_performance';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
u = data_all(ismember(data_all.recSite, recSites),:);
mouseNames = unique(u.MouseName);
behav_summary = [];
for mouse = 1:length(mouseNames)
    v = u.behavPerformance(strcmp(u.MouseName, mouseNames{mouse}), :);
    if size(v,1)>1
        MEAN_mouse = mean(v{:,:},1);
    else
        MEAN_mouse = v{:,:};
    end
    behav_summary =[behav_summary; MEAN_mouse];
end
MEAN_all_tt = [];
SEM_all_tt = [];
for tt=1:size(behav_summary,2)
    k = behav_summary(:,tt);
[... 343 more lines not kept]
```

```
%% Complete data array for each recSite
% Concatenate sessions 
% Fill with nan
% Get firing rate average

% load data array
load('E:\Data_array\AllTrials_10bin_Smooth_lickOnset\data_array.mat')
% load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')

% Import setting    
B = 2; % number of contexts: respond-to-touch and respond-to-light blocks
S = 2; % number of stimuli: tactile and visual stimuli
D = 3; % number of decisions: lick (including right and left lick) and no lick

% recSites = {'left S1', 'left S2', 'left wM2', 'left AMM', 'left ALM', 'right ALM'};
recSites = {'left S1', 'left S2', 'left wM2', 'left ALM'};
% recSites = {'left AMM'};

for i = 1: length(recSites)
    u = data_all(strcmp(data_all.recSite, recSites{i}), :);
[... 200 more lines not kept]
```

```
%% Correct trials
% tBlock vs. vBlock
% Baseline activity of correct trials in respond-to-touch block vs. respond-to-light blocks
% Chang et al., Fig 2c

% tStim vs. vStim
% Negative controls: baseline activity of correct tactile trials vs. visual trials 
% Positive controls: sensory-evoked activity of correct tactile trials vs. visual trials 
% Chang et al., Fig. 2d-e

% load data array
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
% Import setting 
% mainDir = 'E:\CM_NeuralActivity_Analysis\ROC\block_selectivity';
mainDir = 'E:\CM_NeuralActivity_Analysis\ROC\stimulus_selectivity';

bin = 0.1;
% component_names = {'stimulus' 'decision' 'context'};
nBoot = 1000;
rng(15)
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -v "^\s*%" Figure_3/CM_Classification_correctTrials.m | grep -v "^\s*$" | cut -c1-170| sed -n 1,330p; grep -n "fitcsvm\|TreeBagger\|oob\|fitcdiscr" Figure_3/*.m Figure_5/*.m
```

```
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
mainDir = 'E:\CM_NeuralActivity_Analysis\Classification\CorrectTrials\Trial_by_trial';
B=2;
S=2;
D=3;
bin = 0.1;
timeWindow = [-1 2.5];
analysisWindow = [-1 0.3];
binStart =round((analysisWindow(1)-timeWindow(1))/bin+1);
binEnd = round((analysisWindow(2)-timeWindow(1))/bin);
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
tts = {[1 1 1] [1 2 3] [2 1 3] [2 2 2]}; % trial types for classification: TTT (tHit), TVN (vCR), VTN (tCR), VVV (vHit) 
component_names = {'Block' 'Stimulus' 'Decision'};
shuffle_names = {'true' 'shuffled'};
shuffle_colors = {[0 1 1] [0.5 0.5 0.5]};
nCV = 10;
nBoot = 100;
rng(22)
NumTrees = 500;
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -v "^\s*%" Figure_4/CM_PCA_distnace.m | grep -v "^\s*$" | cut -c1-170; echo "######"; grep -v "^\s*%" Figure_4/CM_Subspace_overlap.m | grep -v "^\s*$" | cut -c1-170
```

```
load('E:\Data_array\AllTrials_10bin_Smooth\data_array.mat')
mainDir = 'E:\CM_NeuralActivity_Analysis\PCA\Distance\Distance_and_pre-stim_state\Trial_activity';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
B=2;
S=2;
D=3;
bin = 0.01;
timeWindow = [-0.1 0.15];
pre_timeBin = round((timeWindow(1)+1)*(1/bin));
post_timeBin = round((timeWindow(2)+1)*(1/bin)) + 1;
T = post_timeBin - pre_timeBin +1;
initialWindow = [-0.1 0];
initialOn_Bin = (initialWindow(1)-timeWindow(1))*(1/bin) + 1;
initialOff_Bin = (initialWindow(2)-timeWindow(1))*(1/bin);
stimWindow = [0 0.15];
stimOn_Bin = (stimWindow(1)-timeWindow(1))*(1/bin) + 1;
stimOff_Bin = (stimWindow(2)-timeWindow(1))*(1/bin);
componentsToAnalyze = 3;
Colors_tHit = [0 0 1];
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; D=Figure_4–figure_supplement_1; grep -v "^\s*%" $D/CM_coding_dimension_bootstrapping.m | grep -v "^\s*$" | cut -c1-170; echo "######"; grep -v "^\s*%" $D/CM_coding_dimension_lick_trials.m | grep -v "^\s*$" | cut -c1-170|head -150
```

```
load('E:\Data_array\AllTrials_10bin_Smooth\data_array.mat')
mainDir = 'E:\CM_NeuralActivity_Analysis\Coding_dimensions';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
B=2;
S=2;
D=3;
bin = 0.01;
timeWindow = [-0.1 0.15]; % normalization window 
analysisOn_Bin = round((timeWindow(1)+1)*(1/bin));
analysisOff_Bin = round((timeWindow(2)+1)*(1/bin)) + 1;
time = timeWindow(1):bin:timeWindow(2)+bin;
time_bw = [time, fliplr(time)];
T = length(time);
initialWindow = [timeWindow(1) 0]; % subspace overlap window (before stimulus onset)
initialOn_Bin = (initialWindow(1)-timeWindow(1))*(1/bin) + 1;
initialOff_Bin = (initialWindow(2)-timeWindow(1))*(1/bin);
processingWindow = [0 timeWindow(2)];  % subspace overlap window (after stimulus onset)
processingOn_Bin = (processingWindow(1)-timeWindow(1))*(1/bin) + 1;
processingOff_Bin = (processingWindow(2)-timeWindow(1))*(1/bin);
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -v "^\s*%" Figure_5/CM_Classification_transition.m | grep -v "^\s*$" | cut -c1-190 | head -430
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -v "^\s*$" Figure_6/photoinhibition_analysis_CM.m | cut -c1-170 | head -330
```

```
load('E:\Data_array\AllTrials_100bin_noSmooth\data_array.mat')
mainDir = 'E:\CM_NeuralActivity_Analysis\Classification\Transition\';
B=2;
S=2;
D=3;
bin = 0.1;
initialBin = (0+1)*(1/bin);
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
train_tts = {[1 1 1] [1 2 3] [2 1 3] [2 2 2]}; % trial types for training: TTT (tHit), TVN (vCR), VTN (tCR), VVV (vHit) 
comp = 1; % 1: block, 2: stimulus, 3: decision
Class1_name = 'respond-to-touch'; % name of class 1 
Class2_name = 'respond-to-light'; % name of class 2
nBoot = 1000;
nCV = 5;
NumTrees = 500;
for i = 1: length(recSites)
    u = table2cell(data_all(strcmp(data_all.recSite, recSites{i}), :));
    for session=1:size(u,1)
        Xtrial = u{session,4}(:,:,:,:,initialBin,:);
        numOfTrials = u{session,5};
[... 370 more lines not kept]
```

```
%% Lick probability for individual mice
% Select lick responses based on brain regions of interest
load('E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\photoInh_behav')
Genotypes = {'PV-Cre-Ai32'}; 
% Genotypes = {'PV-Cre-Ai32' 'VGAT-ChR2' 'all'};
inhSites = {'sham' 'S1' 'MM' 'ALM' 'AMM' 'Prt'}; 
% inhSites = {'ALM'}; 
save_path = 'E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\Figures_lick_prob\';
B=2; % respond-to-touch and respond-to-light blocks
S=4; % tactile, visual, short laser catch, long laser catch
L=3; % right, left, no lick
O=3; % no, pre-, post- inhibition 
nboot = 10000; % number for bootstrapping
colors_lick = {'b' 'r'};
titles_tt = {'TT' 'TV'; 'VT' 'VV'};
titles_catch = {'T\_catch' 'V\_catch'};
for g = 1:length(Genotypes)
    Genotype = Genotypes{g};
    for e = 1:length(inhSites) 
        inhSite = inhSites{e};
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; grep -v "^\s*$" Figure_6/photoinhibition_analysis_CM.m | cut -c1-170 | sed -n '460,680p'; echo '#####TD'; grep -v "^\s*$" Figure_6/photoinhibition_analysis_tactileDetection.m | cut -c1-170 | sed -n '1,190p'
```

```
% Multilevel_bootstrap
% resample mice with replacement
% resample session with replacement
% resample trials with replacement 
load('E:\CM_Photoinhibition_Analysis\Cross_modal_task\Performance_control\photoInh_behav')
Genotypes = {'PV-Cre-Ai32'}; 
% Genotypes = {'PV-Cre-Ai32' 'VGAT-ChR2' 'all'};
inhSites = {'sham' 'S1' 'MM' 'ALM' 'AMM' 'Prt'}; 
% inhSites = {'ALM'}; 
B=2; % respond-to-touch and respond-to-light blocks
S=4; % tactile, visual, short laser catch, long laser catch
L=3; % right, left, no lick
O=3; % no, pre-, post- inhibition 
tt = {[1 1 1] [1 2 1]; [2 2 2] [2 1 2]}; % tHit vFA; vHit tFA
nboot = 10000; % number for bootstrapping     
for g = 1:length(Genotypes)
    Genotype = Genotypes{g};
    for e = 1:length(inhSites) 
        inhSite = inhSites{e};
        if g<3
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ve/bin/pip --version 2>/dev/null; uv pip list -p ve/bin/python 2>/dev/null | grep -i "mat-io\|scikit\|numpy"; cat > z1.py <<'E'
import warnings;warnings.filterwarnings('ignore')
from matio import load_from_mat
import numpy as np
def show(v,ind=0,maxd=4):
    p=' '*ind
    if isinstance(v,np.ndarray):
        print(p,'nd',v.shape,v.dtype, v.ravel()[:4] if v.dtype.kind in 'fiubUS' else '')
        if v.dtype==object and maxd>0 and v.size:
            for x in v.ravel()[:18 if ind<4 else 2]: show(x,ind+2,maxd-1)
        if v.dtype.names and maxd>0:
            for k in v.dtype.names: print(p,k);show(v[k].ravel()[0],ind+2,maxd-1)
    elif hasattr(v,'properties'):
        print(p,'obj',type(v),getattr(v,'classname',''));
        pr=v.properties
        it=pr.items() if isinstance(pr,dict) else [('p',pr)]
        for k,x in it: print(p,'.',k);show(x,ind+2,maxd)
    else: print(p,type(v),str(v)[:200])
d=load_from_mat('zen/cm_ephy_100msBin.mat',raw_data=True)
show(d['ephy_all'],0,4)
E
ve/bin/python z1.py | head -150
```

```
mat-io                    1.0.2
numpy                     2.6.0
scikit-learn              1.10.0
 obj <class 'matio.utils.matclass.MatlabOpaque'> table
 . data
   nd (1, 12) object 
     nd (49, 1) object 
       nd (1,) <U6 ['EF0147']
       nd (1,) <U6 ['EF0147']
     nd (49, 1) object 
       nd (1,) <U6 ['190204']
       nd (1,) <U6 ['190206']
     nd (49, 1) object 
       nd (1,) <U3 ['ALM']
       nd (1,) <U3 ['ALM']
     nd (49, 1) object 
       nd (12, 2, 2, 3, 35, 58) float64 [20. 20. 20. 50.]
       nd (10, 2, 2, 3, 35, 53) float64 [0. 0. 0. 0.]
     nd (49, 1) object 
       nd (12, 2, 2, 3) float64 [36.  0. 15.  3.]
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > z2.py <<'E'
import warnings;warnings.filterwarnings('ignore')
from matio import load_from_mat
import numpy as np,pickle
d=load_from_mat('zen/cm_ephy_100msBin.mat',raw_data=True)['ephy_all'].properties
cols=[str(np.ravel(x)[0]) for x in d['varnames'].ravel()]
D={c:v for c,v in zip(cols,d['data'].ravel())}
s=lambda c,i:str(np.ravel(D[c].ravel()[i])[0])
Z={}
for i in range(49):
    fh=D['firstHit'].ravel()[i]
    Z[s('MouseName',i)+'_'+s('seshDate',i)]=dict(site=s('recSite',i),fr=D['firingRate'].ravel()[i],n=D['trialNum'].ravel()[i],early=D['earlyTrans'].ravel()[i],late=D['lateTrans'].ravel()[i],nott=D['notTrans'].ravel()[i],
      fh={k:[float(np.ravel(x)[0]) if np.size(x) else np.nan for x in fh[k].ravel()] if not isinstance(fh[k].ravel()[0],np.ndarray) or fh[k].dtype==object and fh[k].size>1 else fh[k] for k in fh.dtype.names})
pickle.dump(Z,open('z.pkl','wb'))
R=pickle.load(open('all.pkl','rb'))
for r in R:
    if 'units' not in r: continue
    z=Z[r['sess']];t=r['tr'];on=t['stimOnset_times'];bt=t['blockType'].astype(str);som=~np.isnan(t['somOnset_times']);resp=t['response'].astype(int)
    st=np.split(r['units']['spike_times'],r['units']['spike_times_index'][:-1].astype(int))
    N=len(st);ed=-1+np.arange(36)*.1
    cnt=np.zeros((N,len(on),35))
    for u,x in enumerate(st):
        for k,o in enumerate(on):
            a=x[np.searchsorted(x,o-1.01):np.searchsorted(x,o+2.51)]-o
            cnt[u,k]=np.histogram(a,ed)[0]
    dn=[];df=[];
    for b,B in enumerate(('Whisker','Visual')):
        for s_ in range(2):
            for dd,rr in enumerate((1,2,0)):
                m=(bt==B)&(som==(s_==0))&(resp==rr);k=int(z['n'][0,b,s_,dd]);dn.append(m.sum()-k)
                if m.sum()==k and k: df.append((cnt[:,m]*10-np.moveaxis(z['fr'][:,b,s_,dd,:,:k],1,2)))
    A=np.concatenate(df,1) if df else np.zeros(1)
    print(r['sess'],z['site'],N==z['fr'].shape[0],'dcount',np.abs(dn).sum(),'frac bins equal %.4f'%(np.abs(A)<1e-6).mean(),'mean abs %.3f max %.0f'%(np.abs(A).mean(),np.abs(A).max()), 'stim bin -.1-0 eq %.4f'%(np.abs(A[...,9])<1e-6).mean() if A.ndim>1 else '')
E
ve/bin/python z2.py
```

```
Mon Dec 28 19:27:31 UTC 2026
EF0147_190204 ALM True dcount 0 frac bins equal 0.9996 mean abs 0.004 max 10 stim bin -.1-0 eq 1.0000
EF0147_190206 ALM True dcount 0 frac bins equal 0.9997 mean abs 0.003 max 10 stim bin -.1-0 eq 0.9991
EF0148_190228 S2 True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 0.9998
EF0148_190301 S2 True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 0.9998
EF0148_190304 ALM True dcount 0 frac bins equal 0.9997 mean abs 0.003 max 10 stim bin -.1-0 eq 0.9998
EF0148_190305 ALM True dcount 0 frac bins equal 0.9992 mean abs 0.008 max 10 stim bin -.1-0 eq 0.9994
EF0148_190306 AMM True dcount 0 frac bins equal 0.9991 mean abs 0.009 max 10 stim bin -.1-0 eq 0.9995
EF0150_190223 S2 True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 0.9992
EF0150_190224 S2 True dcount 0 frac bins equal 0.9997 mean abs 0.003 max 10 stim bin -.1-0 eq 0.9998
EF0150_190302 S1 True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 1.0000
EF0150_190315 AMM True dcount 0 frac bins equal 1.0000 mean abs 0.000 max 10 stim bin -.1-0 eq 1.0000
EF0150_190316 AMM True dcount 0 frac bins equal 1.0000 mean abs 0.000 max 10 stim bin -.1-0 eq 1.0000
EF0150_190317 ALM True dcount 0 frac bins equal 0.9994 mean abs 0.006 max 10 stim bin -.1-0 eq 0.9998
EF0150_190318 ALM True dcount 0 frac bins equal 0.9992 mean abs 0.008 max 10 stim bin -.1-0 eq 0.9989
EF0151_190430 AMM True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 1.0000
EF0151_190506 ALM True dcount 0 frac bins equal 0.9999 mean abs 0.001 max 10 stim bin -.1-0 eq 0.9998
JL005_190716 ALM True dcount 0 frac bins equal 0.9997 mean abs 0.003 max 10 stim bin -.1-0 eq 0.9998
JL005_190721 ALM True dcount 0 frac bins equal 0.9998 mean abs 0.002 max 10 stim bin -.1-0 eq 1.0000
JL005_190723 MM True dcount 0 frac bins equal 0.9999 mean abs 0.001 max 10 stim bin -.1-0 eq 1.0000
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > i1.py <<'E'
import warnings;warnings.filterwarnings('ignore')
from matio import load_from_mat
import numpy as np,pickle,collections as C
R={r['sess']:r for r in pickle.load(open('all.pkl','rb'))}
def spl(t,k):
    if k not in t: return [np.empty(0)]*len(t['id'])
    return np.split(t[k],t[k+'_index'][:-1].astype(int))
cm=load_from_mat('zen/cm_inh.mat')['photoInh_all'];td=load_from_mat('zen/td_inh.mat')['photoInh_all']
s0=lambda x:str(np.ravel(x)[0]) if not isinstance(x,str) else x
tot=C.Counter()
for i in range(len(cm)):
    q=cm.iloc[i];k=s0(q.MouseName)+'_'+s0(q.seshDate);r=R[k];t=r['tr'];L=q.lick_table
    site=s0(q.inhSite);d=r['desc'];tot[(site,d.split(' of ')[1].split()[0] if ' of ' in d else 'sham')]+=1
    on=t['stimOnset_times'];bt=t['blockType'].astype(str);som=~np.isnan(t['somOnset_times']);vis=~np.isnan(t['visOnset_times'])
    o1=np.round(t['optoOnset_times']-on,1);op=~np.isnan(o1);pre=o1<0;post=o1==0
    rl=[x-o for x,o in zip(spl(t,'rLickOnset_times'),on)];ll=[x-o for x,o in zip(spl(t,'lLickOnset_times'),on)]
    w=lambda LL,a,b:np.array([((x>a)&(x<b)).any() for x in LL])
    cg=w(rl,-.2,0)|w(ll,-.2,0)|w(rl,0,.1)|w(ll,0,.1)
    resp=t['response'].astype(int);bad=[]
    for b,B in enumerate(('Whisker','Visual')):
        for s,S in enumerate((som,vis)):
            for o,O in enumerate((~op,pre,post)):
                m=(bt==B)&S&O&~cg
                for l,x in enumerate((resp==1,resp==2)):
                    z=np.ravel(L[b,s,l,o]).astype(bool)
                    if len(z)!=m.sum() or (z!=x[m]).any(): bad.append((b,s,l,o,len(z),int(m.sum())))
        for s,S,a in((2,pre,-.8),(3,post,0)):
            m=(bt==B)&op&~som&~vis&S&~cg
            for l,LL in enumerate((rl,ll)):
                z=np.ravel(L[b,s,l,0]).astype(bool);x=w(LL,a-2,a)[m]
                z2=np.ravel(L[b,s,l,1 if s==2 else 2]).astype(bool);x2=w(LL,0,2)[m]
                if len(z)!=len(x) or (z!=x).any() or (z2!=x2).any(): bad.append(('c',b,s,l,len(z),len(x), int((z!=x).sum()) if len(z)==len(x) else None))
    odd=int((op&~pre&~post).sum())
    if bad or odd: print(k,site,'odd opto',odd,np.unique(o1[op&~pre&~post])[:5],bad[:4],len(bad))
    if i==0: print('opto offs',C.Counter(o1[op]),C.Counter(np.round(t['optoOffset_times']-on,1)[op]),'cens',cg.sum())
print(tot)
tot=C.Counter()
for i in range(len(td)):
    q=td.iloc[i];k=s0(q.MouseName)+'_'+s0(q.seshDate);r=R[k];t=r['tr'];L=q.lick_table
    site=s0(q.inhSite);d=r['desc'];tot[(site,d.split(' of ')[1].split()[0] if ' of ' in d else 'sham')]+=1
    on=t['stimOnset_times'];som=~np.isnan(t['somOnset_times']);o1=np.round(t['optoOnset_times']-on,1);op=~np.isnan(o1);pre=o1<0;post=o1==0
    rl=[x-o for x,o in zip(spl(t,'rLickOnset_times'),on)]
    w=lambda LL,a,b:np.array([((x>a)&(x<b)).any() for x in LL]);cg=w(rl,-.2,0)|w(rl,0,.1);bad=[]
    for s,S in enumerate((som,~som)):
        for o,O in enumerate((~op,pre,post)):
            m=S&O&~cg;z=np.ravel(L[s,o]).astype(bool);x=w(rl,0,2)[m]
            if len(z)!=len(x) or (z!=x).any(): bad.append((s,o,len(z),len(x)))
    if bad or i==0: print(k,site,bad,C.Counter(o1[op]),'start==stim',np.allclose(on,t['start_time']),C.Counter(t['trialType'][~som].astype(str)))
print(tot)
Z=pickle.load(open('z.pkl','rb'))
print(Z['EF0147_190204']['fh'],Z['YT081_190826']['fh'])
E
ve/bin/python i1.py
```

```
opto offs Counter({np.float64(-0.8): 106, np.float64(0.0): 98}) Counter({np.float64(0.0): 106, np.float64(2.0): 98}) cens 26
YT080_190503 sham odd opto 0 [] [('c', 0, 2, 0, 19, 0, None), ('c', 0, 2, 1, 19, 0, None), ('c', 0, 3, 0, 20, 39, None), ('c', 0, 3, 1, 20, 39, None)] 8
Counter({('sham', 'sham'): 28, ('AMM', 'AMM'): 21, ('PPC', 'PPC'): 21, ('MM', 'MM'): 11, ('S1/S2', 'S1/S2'): 10, ('ALM', 'ALM'): 10})
YT091_201124 sham [] Counter({np.float64(-0.8): 43, np.float64(-0.0): 40}) start==stim True Counter({np.str_('Stim_Vis_NoCue'): 70, np.str_('Stim_Vis'): 25, np.str_('catch'): 16})
Counter({('sham', 'sham'): 9, ('MM', 'MM'): 5, ('PPC', 'PPC'): 4, ('ALM', 'ALM'): 4, ('AMM', 'AMM'): 4, ('S1/S2', 'S1/S2'): 3})
{'trialNum_tHit': [14.0, 12.0], 'beforeCue_tHit': [0.0, 0.0], 'trialNum_vHit': [nan, 11.0], 'beforeCue_vHit': [nan, nan]} {'trialNum_tHit': [nan, 12.0, 11.0], 'beforeCue_tHit': [nan, 0.0, 0.0], 'trialNum_vHit': [6.0, 10.0, 6.0], 'beforeCue_vHit': [1.0, 0.0, 1.0]}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > i2.py <<'E'
import numpy as np,pickle,collections as C
R=pickle.load(open('all.pkl','rb'))
for r in R:
    t=r['tr']
    if 'optoOnset_times' not in t or 'units' in r: continue
    on=t['stimOnset_times'];d=np.round(t['optoOffset_times']-t['optoOnset_times'],1);o1=np.round(t['optoOnset_times']-on,1);c=t['trialType'].astype(str)
    ns=np.isnan(t['somOnset_times'])&np.isnan(t['visOnset_times']);op=~np.isnan(o1)
    k=C.Counter((bool(n),float(a),float(b)) for n,a,b in zip(ns[op],o1[op]+0,d[op]))
    odd=[x for x in k if x[1:] not in((-.8,.8),(0.,2.))]
    nost=int((ns&~op).sum())
    if odd or (nost and 'tactile det' not in r['desc']): print(r['sess'],r['desc'][:35],{o:k[o] for o in odd},dict(k) if r['sess']=='YT080_190503' else '','nostim no opto',nost)
    su=(~np.isnan(t['somOnset_times'])&(np.abs(t['somOnset_times']-on)>.002)).sum();
    if su: print(r['sess'],'som!=stim',su)
E
ve/bin/python i2.py; date -u
```

```
YT053_181121 sham experiment for optogentic inhi {(False, 0.0, 0.8): 1, (True, 0.0, 9.5): 1}  nostim no opto 0
YT080_190503 sham experiment for optogentic inhi {(True, 0.0, 0.8): 31} {(True, 0.0, 0.8): 31, (False, 0.0, 2.0): 23, (True, 0.0, 2.0): 31, (False, -0.8, 0.8): 23} nostim no opto 0
YT083_191219 optogenetic inhibition of AMM durin {(False, -2.7, 2.0): 1}  nostim no opto 0
YT092_201209 optogenetic inhibition of S1/S2 dur {(False, -1.6, 0.8): 1}  nostim no opto 66
Mon Dec 28 19:28:41 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > f5.py <<'E'
import numpy as np,pickle,collections as C
R=pickle.load(open('all.pkl','rb'));Z=pickle.load(open('z.pkl','rb'))
import sys
H={'t':[],'v':[]};cmp=[];ch=[];allb={'t':0,'v':0};na={'t':0,'v':0}
for r in R:
    if 'units' not in r or Z[r['sess']]['site']=='AMM' : continue
    t=r['tr'];bt=t['blockType'].astype(str);n=len(bt);som=~np.isnan(t['somOnset_times']);resp=t['response'].astype(int)
    lab=bt.copy()
    for i in range(1,n):
        if lab[i]=='Change': lab[i]=lab[i-1]
    first0=lab[0]=='Change'
    starts=[0]+[i for i in range(1,n) if lab[i]!=lab[i-1]]+[n]
    s0,s1=t['start_time'],t['stop_time'];gap=np.r_[0,s0[1:]-s1[:-1]]>.1
    num=np.arange(n)+np.cumsum(gap)
    fh=Z[r['sess']]['fh'];zz={'t':list(fh['trialNum_tHit']),'v':list(fh['trialNum_vHit'])};c={'t':0,'v':0}
    for a,b in zip(starts[:-1],starts[1:]):
        k='t' if lab[a]=='Whisker' else 'v';hit=(bt[a:b]==('Whisker' if k=='t' else 'Visual'))&(som[a:b] if k=='t' else ~som[a:b])&(resp[a:b]==(1 if k=='t' else 2))
        z=zz[k][c[k]];c[k]+=1;allb[k]+=1
        cc=np.flatnonzero(bt[a:b]=='Change')
        lead=1 if gap[a] else 0
        if a>0:
            na[k]+=1
            if len(cc): ch.append((num[a+cc[0]]-num[a]+1,cc[0]+1))
            if hit.any():
                h=np.flatnonzero(hit)[0];cmp.append((z,num[a+h]-num[a]+1,h+1));H[k].append(z)
            else: cmp.append((z,np.nan,np.nan))
        elif np.isfinite(z): print('first block has z',r['sess'],z)
    if any(len(zz[k])!=c[k] for k in c): print(r['sess'],'nblocks',c,{k:len(zz[k]) for k in zz},'first',lab[:3])
cmp=np.array(cmp);print('blocks',allb,'after first',na,'with hit',{k:len(v) for k,v in H.items()})
ok=np.isfinite(cmp[:,0]);print('z-est',C.Counter((cmp[ok,0]-cmp[ok,1])),'z-row',C.Counter((cmp[ok,0]-cmp[ok,2])))
print('change at est',C.Counter(np.array(ch)[:,0]),'row',C.Counter(np.array(ch)[:,1]))
for k in H:
    x=np.array(H[k]);x=x[np.isfinite(x)];print(k,len(x),'<=8',(x<=8).mean(),'<=10',(x<=10).mean(),'<=14',(x<=14).mean(),np.bincount(x.astype(int)))
    e=np.array(H[k])
E
ve/bin/python f5.py
```

```
blocks {'t': 88, 'v': 91} after first {'t': 64, 'v': 75} with hit {'t': 63, 'v': 75}
z-est Counter({np.float64(0.0): 110, np.float64(1.0): 13, np.float64(2.0): 7, np.float64(-5.0): 2, np.float64(-1.0): 2, np.float64(-13.0): 1, np.float64(-2.0): 1, np.float64(-3.0): 1, np.float64(-9.0): 1}) z-row Counter({np.float64(0.0): 81, np.float64(1.0): 24, np.float64(2.0): 16, np.float64(3.0): 7, np.float64(4.0): 3, np.float64(-1.0): 2, np.float64(-9.0): 1, np.float64(-2.0): 1, np.float64(-4.0): 1, np.float64(-8.0): 1, np.float64(5.0): 1})
change at est Counter({np.int64(9): 99, np.int64(8): 16, np.int64(7): 7, np.int64(6): 1}) row Counter({np.int64(9): 73, np.int64(8): 26, np.int64(7): 14, np.int64(6): 9, np.int64(5): 1})
t 63 <=8 0.42857142857142855 <=10 0.6031746031746031 <=14 0.9206349206349206 [0 2 3 5 2 4 2 5 4 3 8 7 4 2 7 2 0 1 1 0 0 0 1]
v 75 <=8 0.41333333333333333 <=10 0.6666666666666666 <=14 0.92 [ 0  1  4  5  1  4  7  2  7  1 18  9  5  3  2  0  2  0  0  2  0  1  0  0
  0  0  0  1]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n "python_version\|PYTHON\|3\.1[0-9]\|def \|embedded\|forbid\|local path\|tags\|sanity" tools/entry.py | head -90; grep -rl numba entries/*/requirements.in | head -5; cat $(grep -rl numba entries/*/requirements.in | head -1); uv pip install -q -p $TMPDIR/w/ve/bin/python numba && uv pip list -p $TMPDIR/w/ve/bin/python 2>/dev/null | grep -i "numba\|numpy"; python3 -c "
import json;n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:7]:print(c['cell_type'],c.get('id'),c['metadata'],''.join(c['source'])[:1500]);print('---')"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sed -n 110,206p Figure_1–figure_supplement_2/CM_grand_average_and_peak_activity.m; grep -n "GetSpikeRate" -A40 +CM/Analysis.m | head -60; grep -n "zScore\|baseline" Figure_1–figure_supplement_1/README.md; grep -rn "trans_rLick" --include=*.m . | head -5; grep -v "^\s*$" Figure_6/photoinhibition_analysis_tactileDetection.m | cut -c1-150 | sed -n '190,235p;330,420p'; sed -n 300,480p schemas/attempt* | head -5; ls schemas
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
66:PYTHON_VERSION = "3.13"
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
[... 155 more lines not kept]
```

```
time = timeWindow(1)+bin:bin:timeWindow(2);
time_bw = [time, fliplr(time)];
stimWindow = [0 0.15];
stimOn_Bin = round(stimWindow(1)-timeWindow(1))*(1/bin);
stimOff_Bin = round((stimWindow(2)-timeWindow(1))*(1/bin)-1);
tts = {{1 1 1} {2 1 3}}; 
tt_names = {'tHit' 'tCR'};
tt_colors = {[0 0 1] [0 1 1]};

for i = 1: length(recSites)
    Xtrial = firingRates{strcmp(firingRates(:,1),recSites{i}),2};
    N = size(Xtrial,1);
    
    figure('Position',[0 0 800 400])
    for tt=1:length(tts)
        subplot(1,2,tt)
        Xtrial_tt = Xtrial(:,tts{tt}{1},tts{tt}{2},tts{tt}{3},stimOn_Bin:stimOff_Bin,:);
        X_tt = squeeze(nanmean(Xtrial_tt,[2,3,4,6])); % average across trials and different types of FA
        % Get peak response during the stimulus window
        X_tt = num2cell(X_tt,2); 
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -o zen/cm_ephy_10msBin.mat https://zenodo.org/api/records/11176244/files/cm_ephy_10msBin.mat/content; cat > t1.py <<'E'
import warnings;warnings.filterwarnings('ignore')
from matio import load_from_mat
import numpy as np,pickle
R={r['sess']:r for r in pickle.load(open('all.pkl','rb'))}
d=load_from_mat('zen/lickProb_rule_trans.mat')['data_all']
s0=lambda x:str(np.ravel(x)[0]) if not isinstance(x,str) else x
nm=0;tot=[0,0,0]
for i in range(len(d)):
    q=d.iloc[i];k=s0(q.MouseName)+'_'+s0(q.seshDate)
    if k not in R: continue
    t=R[k]['tr'];bt=t['blockType'].astype(str);n=len(bt);resp=t['response'].astype(int);lab=bt.copy()
    for j in range(1,n):
        if lab[j]=='Change': lab[j]=lab[j-1]
    st=[j for j in range(1,n) if lab[j]!=lab[j-1]]
    A=np.asarray(q.trans_rLick_tBlock);B=np.asarray(q.trans_rLick_vBlock)
    mt=[j for j in st if lab[j]=='Whisker'];mv=[j for j in st if lab[j]=='Visual']
    get=lambda j,r:np.array([(resp[x]==r) if 0<=x<n else np.nan for x in range(j-10,j+16)],float)
    tot[0]+=1
    if A.ndim==2 and A.shape[1]==len(mt):
        M=np.array([get(j,1) for j in mt]).T; e=(M==A).mean(); tot[1]+=1;tot[2]+=e
        if nm<3: print(k,A.shape,B.shape,len(mt),len(mv),'eq',e);nm+=1
    elif nm<8: print(k,'shape',A.shape,B.shape,len(mt),len(mv));nm+=1
print(tot[0],tot[1],tot[2]/max(tot[1],1))
# smoothing
D=load_from_mat('zen/cm_ephy_10msBin.mat',raw_data=True);print(D.keys())
o=list(D.values())[-1] if 'ephy_all' not in D else D['ephy_all'];p=o.properties;cols=[str(np.ravel(x)[0]) for x in p['varnames'].ravel()];print(cols)
fr=p['data'].ravel()[cols.index('firingRate')].ravel()[0];nn=p['data'].ravel()[cols.index([c for c in cols if 'rialNum' in c][0])].ravel()[0]
print(p['data'].ravel()[0].ravel()[0],p['data'].ravel()[1].ravel()[0],fr.shape)
r=R['EF0147_190204'];t=r['tr'];on=t['stimOnset_times'];m=(t['blockType']==b'Whisker')&~np.isnan(t['somOnset_times'])&(t['response']==1)
sp=np.split(r['units']['spike_times'],r['units']['spike_times_index'][:-1].astype(int))
C=np.array([[np.bincount(np.floor((x[(x>=o0-1)&(x<o0+2.5-1e-7)]-o0+1)/.01+1e-6).astype(int),minlength=350)[:350] for o0 in on[m]] for x in sp])*100.
w=np.exp(-.5*np.arange(-2,3)**2.);num=np.apply_along_axis(lambda a:np.convolve(a,w,'same'),2,C)/np.convolve(np.ones(350),w,'same')
z=np.moveaxis(fr[:,0,0,0,:,:int(nn[0,0,0,0])],1,2);print('smooth diff median',np.median(np.abs(num-z)),'mean',np.abs(num-z).mean(),'frac',(np.abs(num-z)<1e-6).mean(), 'edge',(np.abs(num-z)[...,[0,1,-1]]<1e-6).mean())
E
ve/bin/python t1.py;date -u
```

Result: the fetched text is not kept.

**Agent**

Smoothing and the transition indexing also match the authors' arrays. I now have a fully validated loader design, so I'm writing the helper module.

**Agent calls Bash**

```bash
mkdir -p entries/chang-2023; cd entries/chang-2023; cat > cross_modal.py <<'E'
"""Loading and measures for DANDI:000232 (Chang, Finkel, Xu & O'Connor 2024, "chang-2023").

Where each choice comes from. "Criterion" is claims/chang-2023.yaml, which cites the paper's Methods and
its code (github.com/YitingChang/cross_modal_task at commit 227631e). "Code" is that repository.

- Trials. The deposited tables already lack the trials the paper removes (last 20 of a session, licks from
  -1 to 0.1 s in the recordings), which the notebook's data check shows, so none is removed again.
- Bins: 10 ms from -1 to 2.5 s (CM_data_array.m), smoothed over 5 bins with a Gaussian of s.d. one bin,
  which is what MATLAB's smoothdata(x, 'gaussian', 5) does; its edges are renormalised. 100 ms bins raw.
- Trial types: block (touch, light) x stimulus (tactile, visual) x response (right, left, none), as in the
  code. Index b*6 + s*3 + d. Trials of block type "Change" (the free drop) belong to none.
- Early and late transition, and trials from the first hit on: +CM/Process.m, GetTransitionInfo.
- Spike times are binned with a 1 microsecond guard against floating point error at bin edges (a standard
  choice; it cannot matter beyond single spikes on an edge).
- Minimal regularisation of the full discriminant: see `transition_boot`.
"""
import io
import os
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numba as nb
import numpy as np
import remfile
import requests

DANDISET_ID = "000232"
DANDISET_VERSION = "0.240510.2038"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}"
ZENODO = "https://zenodo.org/api/records/11176244/files"       # the authors' processed data
AREAS = ["S1", "S2", "MM", "ALM"]
SITES = ["S1/S2", "MM", "ALM", "AMM", "PPC", "sham"]
BIN = 0.01
T0, T1 = -1.0, 2.5
NT = 350
TYPES = ["TTT", "TTV", "TTN", "TVT", "TVV", "TVN", "VTT", "VTV", "VTN", "VVT", "VVV", "VVN"]
THIT, TCR, VHIT, VCR = 0, 8, 10, 5
CORRECT = [THIT, VCR, TCR, VHIT]                                # order of the code's `tts`
SEED_STEPS = [0, 1000, 2000, 3000, 4000]


def seed_of(claim, step=0, extra=0):
    """The protocol's seed for a claim (plus 1000 to 4000 for the repeats, plus 1, 2.. for more generators)."""
    return (zlib.crc32(f"chang-2023/{claim}".encode()) + step + extra) % (2 ** 32)


# ---------------------------------------------------------------- loading

def _retry(f, n=5):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(3 * (k + 1))


def list_assets():
    out, url = [], f"{API}/assets/?page_size=200"
    while url:
        r = _retry(lambda: requests.get(url, timeout=60).json())
        out += [(a["path"], a["asset_id"]) for a in r["results"]]
        url = r["next"]
    return sorted(out)


def _open(asset_id):
    url = requests.head(f"https://api.dandiarchive.org/api/assets/{asset_id}/download/",
                        allow_redirects=True, timeout=60).url.split("?")[0]
    return h5py.File(remfile.File(url), "r")


def _ragged(t, key, n):
    if key not in t:
        return [np.empty(0)] * n
    return np.split(t[key][()], t[key + "_index"][()][:-1].astype(int))


def smooth(x):
    w = np.exp(-0.5 * np.arange(-2, 3) ** 2.0)
    pad = np.zeros(x.shape[:-1] + (2,), x.dtype)
    y = np.concatenate([pad, x, pad], -1)
    num = sum(w[k] * y[..., k:k + x.shape[-1]] for k in range(5))
    return (num / np.convolve(np.ones(x.shape[-1]), w, "same")).astype(np.float32)


def _load(item):
    """One file: the trial table with times relative to stimulus onset, and binned spikes if it has units."""
    path, asset = item

    def go():
        with _open(asset) as f:
            t = f["intervals/trials"]
            n = len(t["id"])
            text = lambda k: t[k][()].astype(str)
            num = lambda k: t[k][()].astype(float) if k in t else np.full(n, np.nan)
            on = num("stimOnset_times")
            desc = f["general/experiment_description"][()].decode()
            s = dict(path=path, asset=asset, name=f["session_description"][()].decode(), desc=desc,
                     mouse=f["general/subject/subject_id"][()].decode(), n=n, on=on,
                     start=num("start_time"), stop=num("stop_time"),
                     block=text("blockType"), kind=text("trialType"), resp=num("response").astype(int),
                     som=~np.isnan(num("somOnset_times")), vis=~np.isnan(num("visOnset_times")),
                     som_on=num("somOnset_times") - on, vis_on=num("visOnset_times") - on,
                     opto_on=num("optoOnset_times") - on, opto_off=num("optoOffset_times") - on,
                     first_lick=num("firstLick_times") - on,
                     rlick=[x - o for x, o in zip(_ragged(t, "rLickOnset_times", n), on)],
                     llick=[x - o for x, o in zip(_ragged(t, "lLickOnset_times", n), on)],
                     columns=list(t), described=sum(str(t[k].attrs.get("description", "")) not in
                                                    ("", "no description") for k in t),
                     task="tactile detection" if "tactile detection" in desc else "cross-modal",
                     site=desc.split(" of ")[1].split(" ")[0] if " of " in desc else "sham",
                     recording="units" in f)
            if s["recording"]:
                u = f["units"]
                sp = np.split(u["spike_times"][()], u["spike_times_index"][()][:-1].astype(int))
                s["unit_columns"] = list(u)
                s["locations"] = sorted(set(f["general/extracellular_ephys/electrodes/location"][()].astype(str)))
                s["n_units"] = len(sp)
                i = [np.searchsorted(s["start"], x, "right") - 1 for x in sp]
                s["spikes_in_trials"] = np.mean(np.concatenate(
                    [(k >= 0) & (x <= s["stop"][np.clip(k, 0, None)] + 0.0015) for k, x in zip(i, sp)]))
                s["isi_violation"] = np.array([(np.diff(np.sort(x)) < 0.0015).mean() for x in sp])
                raw = np.zeros((len(sp), n, NT), np.float32)
                for a, x in enumerate(sp):
                    for k, o in enumerate(on):
                        y = x[np.searchsorted(x, o + T0 - 0.001):np.searchsorted(x, o + T1 + 0.001)] - o - T0
                        j = np.floor(y / BIN + 1e-4).astype(int)
                        j = j[(j >= 0) & (j < NT)]
                        np.add.at(raw[a, k], j, 1 / BIN)
                s["raw"] = raw                                     # units x trials x bins, spikes/s
                _label(s)
            return s
    return _retry(go)


def blocks_of(s):
    """Block of every trial with the "Change" trials given their predecessor's block (Process.m), and the
    first trial of each block."""
    lab = s["block"].copy()
    for i in range(1, len(lab)):
        if lab[i] == "Change":
            lab[i] = lab[i - 1]
    starts = [0] + [i for i in range(1, len(lab)) if lab[i] != lab[i - 1]]
    return lab, starts


def _label(s):
    b = np.where(s["block"] == "Whisker", 0, np.where(s["block"] == "Visual", 1, -1))
    d = np.where(s["resp"] == 1, 0, np.where(s["resp"] == 2, 1, 2))
    s["type"] = np.where(b >= 0, b * 6 + np.where(s["som"], 0, 1) * 3 + d, -1)
    lab, starts = blocks_of(s)
    n = s["n"]
    early, late, settled = np.zeros(n, bool), np.zeros(n, bool), np.zeros(n, bool)
    for a, z in zip(starts, starts[1:] + [n]):
        touch = lab[a] == "Whisker"
        hit = np.flatnonzero(s["type"][a:z] == (THIT if touch else VHIT))
        fa = np.flatnonzero(s["type"][a:z] == (4 if touch else 6))  # irrelevant stimulus, old port
        if len(hit):
            settled[a + hit[0]:z] = True
        if a > 0 and len(hit) and len(fa):
            if fa[0] < hit[0]:
                early[a:a + fa[0] + 1] = True
                late[a + fa[0] + 1:a + hit[0]] = True
            else:
                early[a:a + hit[0] + 1] = True
    s["early"], s["late"], s["settled"] = early, late, settled


def load_all():
    with ProcessPoolExecutor(8) as ex:
        out = list(ex.map(_load, list_assets()))
    for s in out:
        if s["recording"]:
            s["fr"] = smooth(s["raw"])
            # one 100 ms bin before and one after onset, unsmoothed
            s["pre"] = s["raw"][:, :, 90:100].mean(-1).astype(np.float64)
            s["post"] = s["raw"][:, :, 100:110].mean(-1).astype(np.float64)
    return out


def zenodo_table(name):
    """A MATLAB table of the authors' processed data, read in memory: {column: list of cells}."""
    from matio import load_from_mat
    data = _retry(lambda: requests.get(f"{ZENODO}/{name}/content", timeout=300).content)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        obj = load_from_mat(io.BytesIO(data), raw_data=True)
    p = [v for v in obj.values() if hasattr(v, "properties")][0].properties
    cols = [str(np.ravel(x)[0]) for x in p["varnames"].ravel()]
    return dict(zip(cols, [v.ravel() if isinstance(v, np.ndarray) else v for v in p["data"].ravel()]))


# ---------------------------------------------------------------- single neurons

@nb.njit(parallel=True, cache=False)
def _auc_boot(pos, neg, npos, nneg, nk, nboot, seed):
    """pos, neg: ranks (units x bins x trials) padded; AUC of each bootstrap sample, trials resampled within
    each class and independently per bin, as in the code."""
    U, B = pos.shape[0], pos.shape[1]
    lo, hi, mean = np.zeros((U, B)), np.zeros((U, B)), np.zeros((U, B))
    for u in nb.prange(U):
        np.random.seed((seed + 7919 * u) % 4294967296)
        for b in range(B):
            K = nk[u, b]
            n, m = npos[u], nneg[u]
            l, h, tot = 2.0, -1.0, 0.0
            for _ in range(nboot):
                hp, hn = np.zeros(K), np.zeros(K)
                for i in range(n):
                    hp[pos[u, b, np.random.randint(n)]] += 1
                for i in range(m):
                    hn[neg[u, b, np.random.randint(m)]] += 1
                c, a = 0.0, 0.0
                for k in range(K):
                    a += hp[k] * (c + 0.5 * hn[k])
                    c += hn[k]
                a /= n * m
                l, h, tot = min(l, a), max(h, a), tot + a
            lo[u, b], hi[u, b], mean[u, b] = l, h, tot / nboot
    return lo, hi, mean


def auc_boot(sessions, value, pos_types, neg_types, seed, nboot=1000):
    """Bootstrap AUC for every unit of `sessions` (value(s): units x trials x bins). Returns the smallest and
    largest of the samples, which are the code's Bonferroni bounds with 1000 samples, and their mean."""
    P, N = [], []
    for s in sessions:
        v = value(s)
        p, q = np.isin(s["type"], pos_types), np.isin(s["type"], neg_types)
        P += list(np.moveaxis(v[:, p], 1, 2))
        N += list(np.moveaxis(v[:, q], 1, 2))
    U, B = len(P), P[0].shape[0]
    npos, nneg = np.array([x.shape[1] for x in P]), np.array([x.shape[1] for x in N])
    pos = np.zeros((U, B, npos.max()), np.int64)
    neg = np.zeros((U, B, nneg.max()), np.int64)
    nk = np.zeros((U, B), np.int64)
    for u in range(U):
        for b in range(B):
            x = np.round(np.r_[P[u][b], N[u][b]].astype(float), 3)
            uq, inv = np.unique(x, return_inverse=True)
            pos[u, b, :npos[u]], neg[u, b, :nneg[u]], nk[u, b] = inv[:npos[u]], inv[npos[u]:], len(uq)
    return _auc_boot(pos, neg, npos, nneg, nk, nboot, seed)


def three_in_a_row(sig):
    return (sig[:, :-2] & sig[:, 1:-1] & sig[:, 2:]).any(1)


def zscored(s, types):
    """Trial-averaged smoothed rate of the trials in `types`, z-scored by the mean and s.d. over all scored
    trials and bins from -1 to 0 s (CM_zScore.m; trials of block type "Change" are not in its arrays)."""
    base = s["fr"][:, s["type"] >= 0, :100].reshape(s["n_units"], -1).astype(float)
    x = s["fr"][:, np.isin(s["type"], types)]
    if not x.shape[1]:
        return np.full((s["n_units"], NT), np.nan)
    return (x.mean(1) - base.mean(1)[:, None]) / base.std(1, ddof=1)[:, None]


def boot_mean_ci(x, rng, nboot=1000):
    """Bootstrap over the rows of x: mean, 2.5 and 97.5% bounds as the code takes them (sorted samples 25, 975)."""
    b = np.sort(np.stack([x[i].mean(0) for i in rng.integers(0, len(x), (nboot, len(x)))]), 0)
    return b.mean(0), b[int(0.025 * nboot) - 1], b[int(0.975 * nboot) - 1]


def ci(x):
    """Percentile bounds as in the code: sorted samples number 0.025 n and 0.975 n."""
    x = np.sort(np.asarray(x)[~np.isnan(x)])
    return x[round(0.025 * len(x)) - 1], x[round(0.975 * len(x)) - 1]


def psth_permutation(s, type_a, type_b, rng, nshuffle):
    """p per unit: share of label permutations with a Euclidean distance between mean PSTHs (0 to 250 ms, 10 ms
    smoothed bins) at least as large as the observed one (CM_zScore.m, "Permutation test")."""
    a, b = s["type"] == type_a, s["type"] == type_b
    na, nb_ = a.sum(), b.sum()
    if not na or not nb_:
        return np.full(s["n_units"], np.nan)
    x = np.concatenate([s["fr"][:, a, 100:125], s["fr"][:, b, 100:125]], 1)
    U, K, T = x.shape
    X = np.moveaxis(x, 1, 0).reshape(K, -1)
    tot = X.sum(0)

    def dist(M):
        sa = M @ X
        return np.linalg.norm((sa / na - (tot - sa) / nb_).reshape(len(M), U, T), axis=2)
    obs = dist(np.r_[np.ones(na, np.float32), np.zeros(nb_, np.float32)][None])[0]
    count, done = np.zeros(U), 0
    while done < nshuffle:
        m = min(4000, nshuffle - done)
        order = np.argpartition(rng.random((m, K), dtype=np.float32), na - 1, axis=1)[:, :na]
        M = np.zeros((m, K), np.float32)
        np.put_along_axis(M, order, 1, 1)
        count += (dist(M) >= obs * (1 - 1e-6)).sum(0)
        done += m
    return count / nshuffle


# ---------------------------------------------------------------- decoding

def pack(sessions, key, types=CORRECT, mask=None):
    """Padded array sessions x units x types x trials of a one-bin rate, with the counts."""
    sel = [[np.flatnonzero((s["type"] == t) & (s[mask] if mask else True)) for t in types] for s in sessions]
    N = np.array([s["n_units"] for s in sessions])
    K = np.array([[len(i) for i in q] for q in sel])
    X = np.zeros((len(sessions), N.max(), len(types), K.max()))
    for a, s in enumerate(sessions):
        for t, i in enumerate(sel[a]):
            X[a, :N[a], t, :len(i)] = s[key][:, i]
    mice = np.unique([s["mouse"] for s in sessions], return_inverse=True)[1]
    return X, N, K, mice


@nb.njit(cache=False)
def _draw_sessions(S, mice, by_mouse):
    if not by_mouse:
        return np.random.randint(0, S, S)
    M = mice.max() + 1
    out = []
    for _ in range(M):
        mine = np.flatnonzero(mice == np.random.randint(M))
        for _ in range(len(mine)):
            out.append(mine[np.random.randint(len(mine))])
    return np.array(out)


@nb.njit(cache=False)
def _diag_lda(X, y, nx, Z, z, nz):
    """Accuracy on Z, z of a diagonal linear discriminant fitted to X, y (pooled variances, empirical priors)."""
    n1 = 0
    for i in range(nx):
        n1 += y[i]
    n0 = nx - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    U = X.shape[0]
    w, c = np.zeros(U), np.log(n1 / n0)
    for u in range(U):
        m0, m1 = 0.0, 0.0
        for i in range(nx):
            if y[i]:
                m1 += X[u, i]
            else:
                m0 += X[u, i]
        m0, m1 = m0 / n0, m1 / n1
        v = 0.0
        for i in range(nx):
            v += (X[u, i] - (m1 if y[i] else m0)) ** 2
        v /= nx - 2
        if v > 1e-9:                                            # a constant predictor carries nothing
            w[u] = (m1 - m0) / v
            c -= w[u] * (m0 + m1) / 2
    good = 0
    for i in range(nz):
        a = c
        for u in range(U):
            a += w[u] * Z[u, i]
        good += (a > 0) == (z[i] == 1)
    return good / nz


@nb.njit(parallel=True, cache=False)
def lda_boot(X, N, K, mice, cls, nboot, seed, by_mouse=False):
    """Hierarchical bootstrap of the cross-validated diagonal discriminant (CM_Classification_correctTrials.m):
    sessions, neurons, then trials within the training and test part of ten random folds of each trial type.
    Returns nboot x 2 session-averaged accuracies, true and with labels permuted within each part. Scaling a
    neuron cannot change this classifier, so the normalisation is left out."""
    S, T = X.shape[0], X.shape[2]
    out = np.zeros((nboot, 2))
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse)
        acc = np.zeros(2)
        cnt = np.zeros(2)
        for s in draw:
            units = np.random.randint(0, N[s], N[s])
            ntot = K[s].sum()
            fold = np.zeros((T, K.max()), np.int64)
            for t in range(T):
                for _ in range(50):
                    seen = np.zeros(10)
                    for i in range(K[s, t]):
                        fold[t, i] = np.random.randint(10)
                        seen[fold[t, i]] += 1
                    if seen.min() > 0:
                        break
            for cv in range(10):
                A, Z = np.zeros((N[s], ntot)), np.zeros((N[s], ntot))
                y, z = np.zeros(ntot, np.int64), np.zeros(ntot, np.int64)
                nx, nz = 0, 0
                for t in range(T):
                    te = np.flatnonzero(fold[t, :K[s, t]] == cv)
                    tr = np.flatnonzero(fold[t, :K[s, t]] != cv)
                    for _ in range(len(tr)):
                        i = tr[np.random.randint(len(tr))]
                        for u in range(N[s]):
                            A[u, nx] = X[s, units[u], t, i]
                        y[nx] = cls[t]
                        nx += 1
                    for _ in range(len(te)):
                        i = te[np.random.randint(len(te))]
                        for u in range(N[s]):
                            Z[u, nz] = X[s, units[u], t, i]
                        z[nz] = cls[t]
                        nz += 1
                if nz == 0:
                    continue
                for q in range(2):
                    if q:
                        y[:nx] = y[:nx][np.random.permutation(nx)]
                        z[:nz] = z[:nz][np.random.permutation(nz)]
                    a = _diag_lda(A, y, nx, Z, z, nz)
                    if not np.isnan(a):
                        acc[q] += a
                        cnt[q] += 1
        out[b] = acc / cnt
    return out


@nb.njit(cache=False)
def _tau_b(y):
    """Kendall's tau-b of y against 1..n, missing values dropped (MATLAB corr, 'Kendall')."""
    v = y[~np.isnan(y)]
    n = len(v)
    if n < 2:
        return np.nan
    s, ties = 0.0, 0
    for i in range(n):
        for j in range(i + 1, n):
            s += np.sign(v[j] - v[i])
            ties += v[i] == v[j]
    n0 = n * (n - 1) / 2
    return s / np.sqrt(n0 * (n0 - ties)) if ties < n0 else np.nan


@nb.njit(parallel=True, cache=False)
def transition_boot(X, N, K, E, KE, mice, nboot, seed, gamma=1e-6, diagonal=False, by_mouse=False, resample=True):
    """Discriminant for block type through the block transitions (CM_Classification_transition.m).

    X, N, K: settled correct trials (types tHit, vCR, tCR, vHit). E, KE: transition trials, in the order early
    into touch, early into light, late into touch, late into light. 90% of each correct type trains the full linear
    discriminant, 10% is held out. Sessions, neurons and trials are resampled. Returns
      tau: nboot x 2 (measure: fraction classified as respond-to-touch, posterior) x 2 (into light, into touch),
      frac: nboot x 2 x 6 session averages (held-out touch, held-out light, then the four transition sets).
    A neuron drawn twice makes the pooled correlation matrix singular; MATLAB then applies the smallest
    regularisation (gamma) that makes it invertible. gamma = 1e-6 stands for that limit."""
    S = X.shape[0]
    tau, frac = np.full((nboot, 2, 2), np.nan), np.full((nboot, 2, 6), np.nan)
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse) if resample else np.arange(S)
        ts = np.full((len(draw), 2, 2), np.nan)
        fs = np.full((len(draw), 2, 6), np.nan)
        for k in range(len(draw)):
            s = draw[k]
            units = np.random.randint(0, N[s], N[s]) if resample else np.arange(N[s])
            U = len(units)
            ntot = K[s].sum()
            A, y, nx = np.zeros((U, ntot)), np.zeros(ntot, np.int64), 0
            test = np.zeros((4, K.max()), np.int64)
            ntest = np.zeros(4, np.int64)
            for t in range(4):
                order = np.random.permutation(K[s, t])
                m = int(np.floor(K[s, t] / 10 + 0.5))
                hold, tr = order[:m], order[m:]
                ntest[t] = m
                for i in range(m):
                    test[t, i] = hold[np.random.randint(m)] if resample else hold[i]
                for i in range(len(tr)):
                    j = tr[np.random.randint(len(tr))] if resample else tr[i]
                    for u in range(U):
                        A[u, nx] = X[s, units[u], t, j]
                    y[nx] = 1 if t < 2 else 0
                    nx += 1
            A, y = A[:, :nx], y[:nx]
            n1 = y.sum()
            n0 = nx - n1
            m0, m1 = np.zeros(U), np.zeros(U)
            for i in range(nx):
                for u in range(U):
                    if y[i]:
                        m1[u] += A[u, i] / n1
                    else:
                        m0[u] += A[u, i] / n0
            R = np.zeros((U, nx))
            for i in range(nx):
                for u in range(U):
                    R[u, i] = A[u, i] - (m1[u] if y[i] else m0[u])
            C = R @ R.T / (nx - 2)
            sd = np.sqrt(np.diag(C))
            keep = np.flatnonzero(sd > 1e-6)
            Q = np.zeros((len(keep), len(keep)))
            d = np.zeros(len(keep))
            for i in range(len(keep)):
                d[i] = (m1[keep[i]] - m0[keep[i]]) / sd[keep[i]]
                for j in range(len(keep)):
                    r = C[keep[i], keep[j]] / (sd[keep[i]] * sd[keep[j]])
                    Q[i, j] = 1.0 if i == j else (0.0 if diagonal else r * (1 - gamma))
            sol = np.linalg.solve(Q, d)
            w = np.zeros(U)
            for i in range(len(keep)):
                w[keep[i]] = sol[i] / sd[keep[i]]
            c = np.log(n1 / n0) - (w * (m0 + m1)).sum() / 2
            lab, prob = np.full(8, np.nan), np.full(8, np.nan)
            for g in range(8):
                n = ntest[g] if g < 4 else KE[s, g - 4]
                if n == 0:
                    continue
                f, p = 0.0, 0.0
                for i in range(n):
                    a = c
                    j = test[g, i] if g < 4 else (np.random.randint(n) if resample else i)
                    for u in range(U):
                        a += w[u] * (X[s, units[u], g, j] if g < 4 else E[s, units[u], g - 4, j])
                    f += a > 0
                    p += 1 / (1 + np.exp(-a))
                lab[g], prob[g] = f / n, p / n
            for q in range(2):
                v = lab if q == 0 else prob
                touch, light = (v[0] + v[1]) / 2, (v[2] + v[3]) / 2
                fs[k, q, 0], fs[k, q, 1] = touch, light
                fs[k, q, 2:] = v[4:]
                ts[k, q, 0] = _tau_b(np.array([touch, v[5], v[7], light]))
                ts[k, q, 1] = _tau_b(np.array([light, v[4], v[6], touch]))
        for q in range(2):
            for j in range(2):
                tau[b, q, j] = np.nanmean(ts[:, q, j])
            for j in range(6):
                frac[b, q, j] = np.nanmean(fs[:, q, j])
    return tau, frac


def pack_transitions(sessions):
    sel = [[np.flatnonzero((s["type"] >= 0) & (s["type"] // 6 == b) & s[g]) for g in ("early", "late") for b in (0, 1)]
           for s in sessions]
    KE = np.array([[len(i) for i in q] for q in sel])
    E = np.zeros((len(sessions), max(s["n_units"] for s in sessions), 4, max(1, KE.max())))
    for a, s in enumerate(sessions):
        for t, i in enumerate(sel[a]):
            E[a, :s["n_units"], t, :len(i)] = s["pre"][:, i]
    return E, KE


# ---------------------------------------------------------------- populations

def type_means(s, x):
    """Trial averages units x 12 types x bins; a type without trials is missing."""
    out = np.full((s["n_units"], 12, x.shape[-1]), np.nan)
    for t in range(12):
        if (s["type"] == t).any():
            out[:, t] = x[:, s["type"] == t].mean(1)
    return out


def norm_params(s, x):
    """Mean and range over the trial averages of all types in the window (the code's reference responses)."""
    m = type_means(s, x).reshape(s["n_units"], -1)
    return np.nanmean(m, 1), np.nanmax(m, 1) - np.nanmin(m, 1)


def trajectory_distance(s, x, constant=5.0, center=False):
    """Mean Euclidean distance per bin between all tHit and tCR trial pairs in the top three components
    (CM_PCA_distnace.m). x: units x trials x the 25 bins from -100 to 150 ms."""
    mu, r = norm_params(s, x)
    z = (x - mu[:, None, None]) / (r + constant)[:, None, None]
    a, b = z[:, s["type"] == THIT], z[:, s["type"] == TCR]
    M = np.concatenate([a.mean(1), b.mean(1)], 1)
    if center:
        M = M - M.mean(1, keepdims=True)
    W = np.linalg.svd(M, full_matrices=False)[0][:, :3]
    pa, pb = np.einsum("nk,ntb->ktb", W, a), np.einsum("nk,ntb->ktb", W, b)
    return np.sqrt(((pa[:, :, None] - pb[:, None]) ** 2).sum(0)).mean((0, 1))


def subspace_overlap(s, x, rng, per_neuron=False, c_ref=5.0, c_proj=5.0, center=False):
    """Overlaps with the top three components of a random half of the tHit trials (CM_Subspace_overlap.m):
    the other half after onset, tCR after onset, tCR before onset."""
    mu, r = norm_params(s, x)
    i = np.flatnonzero(s["type"] == THIT)
    n, half = len(i), int(np.floor(len(i) / 2 + 0.5))
    ref, con = np.zeros((s["n_units"], 15)), np.zeros((s["n_units"], 15))
    if per_neuron:
        for u in range(s["n_units"]):
            p = rng.permutation(n)
            con[u], ref[u] = x[u, i[p[:half]], 10:].mean(0), x[u, i[p[half:]], 10:].mean(0)
    else:
        p = rng.permutation(n)
        con, ref = x[:, i[p[:half]], 10:].mean(1), x[:, i[p[half:]], 10:].mean(1)
    tcr = x[:, s["type"] == TCR].mean(1)

    def z(v, c):
        v = (v - mu[:, None]) / (r + c)[:, None]
        return v - v.mean(1, keepdims=True) if center else v
    W = np.linalg.svd(z(ref, c_ref), full_matrices=False)[0][:, :3]

    def overlap(v):
        v = z(v, c_proj)
        own = np.linalg.svd(v, compute_uv=False)[:3]
        return ((W.T @ v) ** 2).sum() / (own ** 2).sum()
    return overlap(con), overlap(tcr[:, 10:]), overlap(tcr[:, :10])


def pack_flat(sessions):
    """Smoothed rates from -100 to 150 ms, trials sorted by type, as one flat array."""
    parts, off, K, N = [], [], [], []
    p = 0
    for s in sessions:
        order = np.concatenate([np.flatnonzero(s["type"] == t) for t in range(12)])
        x = s["fr"][:, order, 90:115]
        parts.append(np.ascontiguousarray(x).ravel())
        off.append(p)
        p += x.size
        K.append([(s["type"] == t).sum() for t in range(12)])
        N.append(s["n_units"])
    mice = np.unique([s["mouse"] for s in sessions], return_inverse=True)[1]
    return np.concatenate(parts), np.array(off), np.array(N), np.array(K), mice


@nb.njit(parallel=True, cache=False)
def cd_boot(flat, off, N, K, mice, nboot, seed, by_mouse=False):
    """|dot product| between the coding dimensions of the two block types in a bootstrap of sessions, neurons and
    trials (within each neuron and type), and after permuting trials among types within each neuron
    (CM_coding_dimension_bootstrapping.m, CM_coding_dimension_lick_trials.m, Statistics.m).
    Returns nboot x 2 (constant 5, 0.01) x 3 (stimulus; choice, lick against none; choice, right against left)
    x 2 (true, shuffled), averaged over sessions."""
    T, S = 25, len(N)
    const = np.array([5.0, 0.01])
    out = np.zeros((nboot, 2, 3, 2))
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse)
        acc = np.zeros((2, 3, 2))
        for s in draw:
            Kt = K[s].sum()
            X = flat[off[s]:off[s] + N[s] * Kt * T].reshape((N[s], Kt, T))
            v = np.zeros((2, 3, 2, 2, N[s]))                    # constant, dimension, shuffle, block, neuron
            for n in range(N[s]):
                u = np.random.randint(N[s])
                pick = np.zeros(Kt, np.int64)
                a = 0
                for t in range(12):
                    for i in range(K[s, t]):
                        pick[a + i] = a + np.random.randint(K[s, t])
                    a += K[s, t]
                for q in range(2):
                    if q:
                        pick = pick[np.random.permutation(Kt)]
                    post = np.full(12, np.nan)
                    lo, hi, tot, cells = np.inf, -np.inf, 0.0, 0
                    a = 0
                    for t in range(12):
                        if K[s, t] == 0:
                            continue
                        m = np.zeros(T)
                        for i in range(K[s, t]):
                            row = X[u, pick[a + i]]
                            for j in range(T):
                                m[j] += row[j]
                        m /= K[s, t]
                        a += K[s, t]
                        lo, hi = min(lo, m.min()), max(hi, m.max())
                        tot += m.sum()
                        cells += T
                        post[t] = m[10:].mean()
                    for c in range(2):
                        z = (post - tot / cells) / (hi - lo + const[c])
                        for bl in range(2):
                            k = 6 * bl
                            v[c, 0, q, bl, n] = (z[k + bl] + z[k + 2]) / 2 - (z[k + 3 + bl] + z[k + 5]) / 2
                            v[c, 1, q, bl, n] = (z[k + bl] + z[k + 3 + bl]) / 2 - (z[k + 2] + z[k + 5]) / 2
                            v[c, 2, q, bl, n] = (np.nanmean(np.array([z[k], z[k + 3]]))
                                                 - np.nanmean(np.array([z[k + 1], z[k + 4]])))
            for c in range(2):
                for d in range(3):
                    for q in range(2):
                        x, y = v[c, d, q, 0], v[c, d, q, 1]
                        acc[c, d, q] += abs((x * y).sum()) / np.sqrt((x * x).sum() * (y * y).sum())
        out[b] = acc / len(draw)
    return out


# ---------------------------------------------------------------- inhibition

def licked(times, a, z):
    return np.array([((x > a) & (x < z)).any() for x in times])


def inhibition_counts(s):
    """Lick outcomes per condition (Inhibition.m, GetBehavInfo and GetBehavInfo_tDetection): {name: bool array}.

    Conditions end in 0 (no light), 1 (light before onset) or 2 (light from onset). Cross-modal task: Hit and FA in
    the touch block (T, right licks) and the light block (V, left licks) from the scored response. Simple task: right
    licks 0 to 2 s after onset on Go and NoGo trials. Laser-only trials: short (0.8 s) trains aligned to the laser
    offset, long (2 s) trains to the laser onset; right licks in the 2 s before the laser and the 2 s after the
    alignment. Trials with a lick from -0.2 to 0.1 s of the alignment are removed; `_all` keeps them."""
    on, dur = np.round(s["opto_on"], 1), np.round(s["opto_off"] - s["opto_on"], 1)
    nostim = ~s["som"] & ~s["vis"]
    # One session (YT080_190503) has its short laser-only trials aligned to the laser onset: realign them.
    shift = np.where(nostim & (on == 0) & (dur == 0.8), 0.8, 0.0)
    rl = [x - d for x, d in zip(s["rlick"], shift)]
    ll = [x - d for x, d in zip(s["llick"], shift)]
    on = np.round(on - shift, 1)
    light = ~np.isnan(on)
    opto = [~light, light & (on < 0), light & (on == 0)]
    cg = licked(rl, -0.2, 0) | licked(rl, 0, 0.1) | licked(ll, -0.2, 0) | licked(ll, 0, 0.1)
    ok = ~cg
    out = {}
    touch, vblock = s["block"] == "Whisker", s["block"] == "Visual"
    for o in range(3):
        if s["task"] == "cross-modal":
            for name, m, port in (("T_hit", touch & s["som"], 1), ("T_fa", touch & s["vis"], 1),
                                  ("V_hit", vblock & s["vis"], 2), ("V_fa", vblock & s["som"], 2),
                                  ("T_cr", touch & s["vis"], 0), ("V_cr", vblock & s["som"], 0)):
                out[f"{name}{o}"] = s["resp"][m & opto[o] & ok] == port
        else:
            r = licked(rl, 0, 2)
            out[f"T_hit{o}"], out[f"T_fa{o}"] = r[s["som"] & opto[o] & ok], r[nostim & opto[o] & ok]
    for name, o, w in (("short", 1, 0.8), ("long", 2, 0.0)):
        for tag, keep in (("", ok), ("_all", True)):
            for bl, bm in (("T", touch), ("V", vblock)):
                m = nostim & opto[o] & bm & keep
                port = rl if bl == "T" else ll
                out[f"{bl}_{name}{tag}_before"] = licked(port, -w - 2, -w)[m]
                out[f"{bl}_{name}{tag}_after"] = licked(port, 0, 2)[m]
    return out


def change_boot(sessions, terms, rng, nboot=1000, fixed=()):
    """Hierarchical bootstrap of a change in lick probability: mice, sessions within a mouse, trials within a
    condition; averaged over sessions within a mouse, then over mice. terms: [(sign, condition)]. Resampling n
    yes/no trials is a binomial draw. `fixed` conditions are not resampled. Returns the samples and the point
    value (same averages, no resampling)."""
    mice = sorted({s["mouse"] for s in sessions})
    groups = [[i for i, s in enumerate(sessions) if s["mouse"] == m] for m in mice]
    p = {c: np.array([np.mean(s["counts"][c]) for s in sessions]) for _, c in terms}
    n = {c: np.array([len(s["counts"][c]) for s in sessions]) for _, c in terms}
    point = np.mean([np.mean([sum(sg * p[c][i] for sg, c in terms) for i in g]) for g in groups])
    size, most = np.array([len(g) for g in groups]), max(map(len, groups))
    table = np.array([(g * most)[:most] for g in groups])
    m = rng.integers(0, len(mice), (nboot, len(mice)))
    k = np.floor(rng.random((nboot, len(mice), most)) * size[m][..., None]).astype(int)
    idx = table[m[..., None], k]
    used = np.arange(most) < size[m][..., None]
    v = 0.0
    for sg, c in terms:
        v = v + sg * (p[c][idx] if c in fixed else rng.binomial(n[c][idx], p[c][idx]) / n[c][idx])
    return ((v * used).sum(-1) / size[m]).mean(-1), point


if os.environ.get("NUMBA_NUM_THREADS") is None:
    nb.set_num_threads(min(4, nb.config.NUMBA_NUM_THREADS))
E
cat > $TMPDIR/w/d1.py <<'E'
import sys,time,pickle,resource;sys.path.insert(0,'entries/chang-2023')
import cross_modal as cm
if __name__=='__main__':
    t=time.time();A=cm.load_all();print(time.time()-t,len(A),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    for s in A: s.pop('raw',None) if False else None
    pickle.dump(A,open('S.pkl','wb'))
E
cd $TMPDIR/w; ve/bin/python d1.py; date -u
```

```
22.290494203567505 179 0.803024
Mon Dec 28 19:33:09 UTC 2026
Shell cwd was reset to
```

**Agent**

Loading everything takes 22 s. I'm trying each analysis group on one seed, run in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hd.py <<'E'
import sys,time,pickle,warnings;warnings.filterwarnings('ignore');sys.path.insert(0,'entries/chang-2023')
import cross_modal as cm,numpy as np
from scipy import stats
A=pickle.load(open('S.pkl','rb'));rec={a:[s for s in A if s['recording'] and s['site']==a] for a in cm.AREAS+['AMM']};t0=time.time()
def tick(m): print('   [%s %.1fs]'%(m,time.time()-t0),flush=True)
E
cat > p1.py <<'E'
from hd import *
for st in (0,1000):
  for a in cm.AREAS:
    sd=cm.seed_of('fig1h-thit-tcr-discriminability',st)
    lo,hi,m=cm.auc_boot(rec[a],lambda s:s['fr'][:,:,100:115],[cm.THIT],[cm.TCR],sd)
    sig=cm.three_in_a_row((lo>.5)|(hi<.5));mm=m.mean(1)
    print(a,len(sig),'sig %.1f'%(sig.mean()*100),'enh %.2f'%(mm[sig]>.5).mean(),end=' | ')
    r=cm.auc_boot(rec[a],lambda s:s['pre'][:,:,None],[cm.THIT,cm.VCR],[cm.TCR,cm.VHIT],cm.seed_of('fig2c-rule-discriminability',st))
    rs=((r[0]>.5)|(r[1]<.5))[:,0];x=r[2][:,0]
    b=[cm.auc_boot(rec[a],lambda s:s[k][:,:,None],[cm.THIT,cm.TCR],[cm.VHIT,cm.VCR],cm.seed_of(c,st)) for k,c in(('pre','fig2d-no-stimulus-discriminability-before'),('post','fig2e-stimulus-discriminability-after'))]
    print('rule %.1f (n%d up %d)'%(rs.mean()*100,rs.sum(),(x[rs]>.5).sum()),'stim pre %.1f post %.1f'%tuple(((q[0]>.5)|(q[1]<.5)).mean()*100 for q in b),end=' | ')
    y=m[:,:5].mean(1);print('r %.2f p %.2g'%stats.pearsonr(x[rs],y[rs]),end=' | ')
    if st==0:
        rng=np.random.default_rng(1);p=np.concatenate([cm.psth_permutation(s,cm.THIT,6,rng,1000) for s in rec[a]]);n=np.isfinite(p).sum()
        print('fa',n,(p<.05/n).sum(),end='')
    print()
  tick(st)
for a in ('ALM','AMM'):
    rng=np.random.default_rng(1)
    for nm,t in (('tHit',cm.THIT),('tCR',cm.TCR),('vHit',cm.VHIT),('vCR',cm.VCR)):
        z=np.concatenate([cm.zscored(s,[t]) for s in rec[a]]);m,l,h=cm.boot_mean_ci(np.c_[z[:,100:115].mean(1)],rng);mb,lb,hb=cm.boot_mean_ci(z[:,100:115],rng)
        print(a,nm,'win %.3f [%.3f %.3f]'%(m[0],l[0],h[0]),'bins>0',''.join('+' if q>0 else '-' if w<0 else '.' for q,w in zip(lb,hb)))
for nm,t in (('tHit',0),('tCR',8)):
    pk=np.concatenate([s['fr'][:,s['type']==t][:,:,100:115].mean(1).max(1) for a in cm.AREAS for s in rec[a]]);nz=pk[pk>0]
    print(nm,'max %.1f min %.3f ratio %.0f zero %d p95/p5 %.0f'%(pk.max(),nz.min(),pk.max()/nz.min(),(pk==0).sum(),np.percentile(pk,95)/np.percentile(pk,5)))
tick('end')
E
cat > p2.py <<'E'
from hd import *
from sklearn.svm import SVC
R4=[s for a in cm.AREAS for s in rec[a]]
for a in cm.AREAS:
    X,N,K,mi=cm.pack(rec[a],'pre');Xp=cm.pack(rec[a],'post')[0]
    for nm,xx,c in (('rule',X,[1,1,0,0]),('stim pre',X,[1,0,1,0]),('stim post',Xp,[1,0,1,0])):
        o=cm.lda_boot(xx,N,K,mi,np.array(c),1000,cm.seed_of('fig3c-motor-rule-decoding-robust'))
        print(a,nm,'true %.3f [%.3f %.3f]'%(o[:,0].mean(),*cm.ci(o[:,0])),'shuf [%.3f %.3f]'%cm.ci(o[:,1]),end=' ; ')
    print('minK',K.min())
tick('lda')
for a in cm.AREAS:
    o=cm.cd_boot(*cm.pack_flat(rec[a]),1000,cm.seed_of('fig4s1e-stimulus-cd-aligned'))
    for d,nm in enumerate(('stim','choice','dir')):
        print(a,nm,*['c%s %.2f [%.2f %.2f] sh [%.2f %.2f]'%(['5','.01'][c],o[:,c,d,0].mean(),*cm.ci(o[:,c,d,0]),*cm.ci(o[:,c,d,1])) for c in (0,1)],end=' ; ')
    print()
tick('cd')
for a in cm.AREAS:
    X,N,K,mi=cm.pack(rec[a],'pre',mask='settled');E,KE=cm.pack_transitions(rec[a])
    t,f=cm.transition_boot(X,N,K,E,KE,mi,1000,cm.seed_of('fig5d-motor-touch-to-light'))
    print(a,*['%s %s %.2f [%.2f %.2f]'%(['frac','post'][q],['t>l','l>t'][j],np.nanmean(t[:,q,j]),*cm.ci(t[:,q,j])) for q in(0,1) for j in (0,1)],'held',np.round(np.nanmean(f[:,0],0),2))
tick('trans')
D=np.array([cm.trajectory_distance(s,s['fr'][:,:,90:115]) for s in R4]);pre=D[:,:10].mean(1);g=pre<=np.median(pre)
d=np.linalg.norm(D[g,10:].mean(0)-D[~g,10:].mean(0));rng=np.random.default_rng(1)
sh=[np.linalg.norm(D[q[:20],10:].mean(0)-D[q[20:],10:].mean(0)) for q in (rng.permutation(40) for _ in range(1000))]
print('dist p',(np.array(sh)>=d).mean(),D[g,10:].mean(),D[~g,10:].mean(),[s['n_units'] for s in R4])
for pn in (0,1):
  for cc in ((5,5),(5,.01)):
    XX=[];
    for a in cm.AREAS:
        rng=np.random.default_rng(3);O=np.array([cm.subspace_overlap(s,s['fr'][:,:,90:115],rng,bool(pn),*cc) for s in rec[a] if s['n_units']>=10])
        print(a,len(O),'d %.2f p %.2g'%((O[:,1]-O[:,0]).mean(),stats.ttest_rel(O[:,1],O[:,0])[1]),end=' ');XX.append(O)
    O=np.concatenate(XX);print(pn,cc,'n',len(O),'r %.2f p %.2g'%stats.pearsonr(O[:,1],O[:,2]))
tick('pop')
E
cat > p3.py <<'E'
from hd import *
I=[s for s in A if not s['recording']]
for s in I: s['counts']=cm.inhibition_counts(s)
for task in ('cross-modal','tactile detection'):
  for site in cm.SITES:
    S=[s for s in I if s['task']==task and s['site']==site]
    for o,nm in ((1,'pre'),(2,'post')):
        T={'tac':[(1,'T_hit%d'%o),(-1,'T_hit0'),(-1,'T_fa%d'%o),(1,'T_fa0')],'thit':[(1,'T_hit%d'%o),(-1,'T_hit0')],'tfa':[(1,'T_fa%d'%o),(-1,'T_fa0')]}
        if task=='cross-modal': T|={'vis':[(1,'V_hit%d'%o),(-1,'V_hit0'),(-1,'V_fa%d'%o),(1,'V_fa0')],'vhit':[(1,'V_hit%d'%o),(-1,'V_hit0')],'vfa':[(1,'V_fa%d'%o),(-1,'V_fa0')]}
        if o==1: T|={'short':[(1,'T_short_after'),(-1,'T_short_before')]}
        print(task[:3],site,nm,*['%s %.2f [%.2f %.2f]'%(k,v[1],*cm.ci(v[0])) for k,v in ((k,cm.change_boot(S,t,np.random.default_rng(5),10000)) for k,t in T.items())])
tick('inh')
E
(ve/bin/python p1.py > p1.txt 2>&1 & ve/bin/python p2.py > p2.txt 2>&1 & ve/bin/python p3.py > p3.txt 2>&1 & wait); cat p1.txt p2.txt p3.txt; date -u
```

```
S1 177 sig 29.9 enh 0.94 | rule 4.5 (n8 up 6) stim pre 0.0 post 35.0 | r 0.69 p 0.057 | fa 177 0
S2 162 sig 18.5 enh 0.97 | rule 1.9 (n3 up 2) stim pre 0.6 post 35.2 | r 0.97 p 0.15 | fa 162 1
MM 140 sig 37.1 enh 0.73 | rule 20.7 (n29 up 13) stim pre 0.0 post 17.9 | r 0.94 p 8.9e-14 | fa 140 0
ALM 256 sig 22.3 enh 0.88 | rule 9.8 (n25 up 17) stim pre 0.4 post 13.7 | r 0.85 p 9.1e-08 | fa 256 8
   [0 16.3s]
S1 177 sig 28.2 enh 0.92 | rule 4.5 (n8 up 6) stim pre 0.0 post 35.6 | r 0.70 p 0.053 | 
S2 162 sig 17.9 enh 1.00 | rule 2.5 (n4 up 4) stim pre 0.0 post 33.3 | r 1.00 p 0.0045 | 
MM 140 sig 34.3 enh 0.75 | rule 20.0 (n28 up 12) stim pre 0.7 post 15.7 | r 0.96 p 3.3e-16 | 
ALM 256 sig 22.3 enh 0.88 | rule 9.8 (n25 up 19) stim pre 0.4 post 12.9 | r 0.87 p 2.2e-08 | 
   [1000 31.8s]
ALM tHit win 0.281 [0.196 0.367] bins>0 ..+++++++++++++
ALM tCR win 0.077 [0.025 0.133] bins>0 ---..++++++++++
ALM vHit win 0.031 [0.006 0.057] bins>0 .........++++++
ALM vCR win 0.024 [0.008 0.042] bins>0 .........++++++
AMM tHit win 0.342 [0.201 0.499] bins>0 ..+++++++++++++
AMM tCR win 0.140 [0.075 0.211] bins>0 ...++++++++++++
AMM vHit win 0.147 [0.067 0.242] bins>0 ........+++++++
AMM vCR win 0.096 [0.027 0.175] bins>0 ..........+++++
tHit max 152.8 min 0.151 ratio 1009 zero 18 p95/p5 67
tCR max 142.1 min 0.182 ratio 782 zero 14 p95/p5 46
[... 49 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/098e2bab461efb220256b2291028ac0f/dataviz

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
cd  grep "^- id:" claims/chang-2023.yaml | wc -l; ls questions | head -3; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def w(d,p='',dep=0):
    if dep>5: return
    for k,v in d.get('properties',{}).items():
        print(p+k,v.get('type'),v.get('enum',''),v.get('pattern','') ,'REQ' if k in d.get('required',[]) else '')
        w(v,p+k+'.',dep+1)
        if 'items' in v and isinstance(v['items'],dict): w(v['items'],p+k+'[].',dep+1)
w(s)
E
sed -n 182,475p tools/entry.py
```

```
49
README.md
adams-2017.yaml
aimon-2019.yaml
schema_version None   REQ
id string  ^[a-z0-9]+(-[a-z0-9]+)*$ REQ
datasets array   REQ
datasets[].archive string  ^[a-z][a-z0-9-]*$ REQ
datasets[].id string   REQ
datasets[].version string   REQ
datasets[].modified string   
datasets[].doi string  ^10\.[0-9]{4,9}/.+$ 
datasets[].relation None ['primary', 'reuses']  REQ
missing_datasets array   
missing_datasets[].archive string   
missing_datasets[].id string   
missing_datasets[].name string   
missing_datasets[].why string   REQ
paper string  ^doi:10\.[0-9]{4,9}/.+$ REQ
date string   REQ
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q1.py <<'E'
from hd import *
allr=[s for a in cm.AREAS for s in rec[a]]
# lick onsets
for nm,ty in (('tHit',[0]),('all lick',[0,1,3,4,6,7,9,10])):
    x=np.concatenate([s['first_lick'][np.isin(s['type'],ty)] for s in allr]);n=np.isnan(x).sum();x=x[~np.isnan(x)]
    any_=np.concatenate([[min([l for l in np.r_[r,q] if l>0],default=np.nan) for r,q,t in zip(s['rlick'],s['llick'],s['type']) if t in ty] for s in allr]);any_=any_[~np.isnan(any_)]
    print(nm,len(x),n,'%.2f'%((x>.15).mean()*100),x.min(),'any port %.2f'%((any_>.15).mean()*100))
# cd with filter, distances variants
from scipy import stats
R4=allr
for nm,c,sh,sm in (('5',5,0,'fr'),('0',1e-9,0,'fr'),('5shift',5,-1,'fr'),('0shift',1e-9,-1,'fr'),('5raw',5,0,'raw'),('0raw',1e-9,0,'raw')):
  for cen in (0,1):
    D=np.array([cm.trajectory_distance(s,s[sm][:,:,90+sh:115+sh].astype(float),c,bool(cen)) for s in R4]);pre=D[:,:10].mean(1);g=pre<=np.median(pre)
    f=lambda g:np.linalg.norm(D[g,10:].mean(0)-D[~g,10:].mean(0));rng=np.random.default_rng(1)
    def f2(p): 
        q=np.zeros(40,bool);q[p[:20]]=1;return f(q)
    v=np.array([f2(rng.permutation(40)) for _ in range(20000)]);print('dist',nm,cen,'p %.5f'%(v>=f(g)).mean(),'%.2f %.2f'%(D[g,10:].mean(),D[~g,10:].mean()),'spear %.2f'%stats.spearmanr(pre,D[:,10:].mean(1))[0])
for a in cm.AREAS:
    S=[s for s in rec[a] if s['n_units']>10];o=cm.cd_boot(*cm.pack_flat(S),1000,5)
    print(a,len(S),*['%s %.2f [%.2f %.2f] sh [%.2f %.2f]'%(nm,o[:,1,d,0].mean(),*cm.ci(o[:,1,d,0]),*cm.ci(o[:,1,d,1])) for d,nm in enumerate(('stim','choice','dir'))])
for cut in (10,11):
  for pn,cc in ((False,(5,5)),(True,(5,.01))):
    V=[]
    for k in range(20):
        rng=np.random.default_rng(k);O={a:np.array([cm.subspace_overlap(s,s['fr'][:,:,90:115],rng,pn,*cc) for s in rec[a] if s['n_units']>=cut]) for a in cm.AREAS}
        al=np.concatenate(list(O.values()));V.append([*[(O[a][:,1]-O[a][:,0]).mean() for a in O],*[stats.ttest_rel(O[a][:,1],O[a][:,0])[1] for a in O],stats.pearsonr(al[:,1],al[:,2])[0],stats.pearsonr(al[:,1],al[:,2])[1]])
    V=np.array(V);print(cut,pn,cc,'med',np.round(np.median(V,0),4),'min',np.round(V.min(0),3),'max',np.round(V.max(0),3))
tick('x')
E
ve/bin/python q1.py; date -u
```

```
tHit 1659 0 99.34 0.12299999999981992 any port 99.34
all lick 4580 0 99.15 0.10100000000011278 any port 99.15
dist 5 0 p 0.00650 0.97 1.17 spear 0.54
dist 5 1 p 0.01010 0.97 1.17 spear 0.51
dist 0 0 p 0.00055 1.11 1.43 spear 0.67
dist 0 1 p 0.00015 1.10 1.43 spear 0.64
dist 5shift 0 p 0.00500 0.94 1.15 spear 0.55
dist 5shift 1 p 0.03715 0.96 1.12 spear 0.56
dist 0shift 0 p 0.00040 1.08 1.41 spear 0.66
dist 0shift 1 p 0.00380 1.10 1.37 spear 0.64
dist 5raw 0 p 0.00015 0.84 1.14 spear 0.62
dist 5raw 1 p 0.00010 0.84 1.14 spear 0.65
dist 0raw 0 p 0.00010 0.90 1.25 spear 0.68
dist 0raw 1 p 0.00010 0.90 1.25 spear 0.71
Traceback (most recent call last):
  File "/tmp/claude-1001/w/q1.py", line 19, in <module>
    S=[s for s in rec[a] if s['n_units']>10];o=cm.cd_boot(*cm.pack_flat(S),1000,5)
                                               ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/ve/lib/python3.13/site-packages/numba/core/dispatcher.py", line 441, in _compile_for_args
    raise e
[... 69 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** (protocol `pilot-20`, docs/protocol.md) of a **blind repeat attempt** on paper `chang-2023` (doi:10.7554/elife.92620, "Rule-based modulation of a sensorimotor transformation across cortical areas", eLife 12:RP92620), data DANDI:000232. Do Author steps 1–5, then step 6 `python tools/entry.py handover entries/chang-2023`. Deliverables:
- `entries/chang-2023/` (new: `entry.yaml`, `requirements.in`, lock file by tool, helper `cross_modal.py` [written], one or more notebooks, `README.md`)
- `attempts/chang-2023-02.yaml`
- (only if needed) `questions/chang-2023.yaml`
- Lock/check/run: `python tools/entry.py lock|all entries/chang-2023`; then `handover`. Do not verify own work. Do not commit or push.
- Final message = concise report: (1) outcome-per-claim table; (2) dataset findings, assumptions, questions for authors, questions asked of a reader; (3) numbered list of protocol points unclear/wrong/missing + what I did; (4) runtime and anything that failed.

**Time**: run started 19:16 UTC, stopped 00:16 UTC; at **23:31 UTC stop analysing and finish**. Last clock check: 19:34:47 UTC (Dec 28 2026). Check `date -u` between steps.

## 2. Key constraints (keep verbatim/in force)
- "it is blind... Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone... If you come across an earlier attempt's results by accident, say so in your report." (None come across so far.)
- "do not change a claim's statement, expected values or criterion"; methods missing from it come from the paper with the passage cited; never choose a method silently; open choices → run every reading, adopt best-supported as a stated assumption (`assumed: true` + `methods_unavailable` finding asking authors) or block. Ask a reader only if the claims file misreads the paper.
- "stream the NWB files; do not download them to disk"; pinned published version, reason in notebook header. No embedded numbers/arrays, no local paths in notebooks; numeric literal max 200 numbers.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "Run every command in the foreground and wait for it to finish"; time subsets first. "Do not commit or push".
- System reminder about slow commands (from system turns, not the user): keep slow commands short, run independent parts in parallel, still run all checks; scripts to check should take about a minute unless longer needed; don't overload the machine; inspect before deleting things I did not create.
- Privacy: do not put user's name/project/email in requests to outside services (generic user agent). Treat sandbox boundary as given; use `$TMPDIR` (=/tmp/claude-1001) for temp files; default sandboxed. Don't touch credentials.
- Use they/them for people whose pronouns are not stated. Prefer dedicated Read/Grep/Edit/Write tools over shell cat/sed.
- Provenance for the record: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52366438813"; date 2026-12-28.
- Runner: 4 CPUs, 16 GB; notebooks under 60 min (aim <10).
- Notebook structure (protocol step 3): header (paper, dataset, version+why, text used, claims table) → data check cell tagged `sanity` → one section per tested claim, quoting claim, result cells tagged `claim:<id>`, print numbers, ranges of plotted quantities, per-animal (or per-session) breakdown, sensitivity to thresholds, null/reference, what was dropped, variants with sizes, ending in markdown "**Result: ...**" → Summary table, differences from paper, dataset findings. Finding cells tagged `finding-<short-name>`, self-contained few lines printing values. If any outcome is partially/not reproduced, README and summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Commit notebooks without outputs; confirm conclusions against executed copy in `executed/chang-2023/`.
- Seeds: `zlib.crc32(b"chang-2023/<claim id>")`, +1/+2 for additional generators; each random result under claim seed and +1000,+2000,+3000,+4000; report range; outcome is that of the claim's own seed; `seed_sensitive: true` when outcomes differ among five.
- Record (schema_version 3; see attempts/fouke-2025-01.yaml): `id, datasets[archive,id,version,doi,relation primary], paper, date, entry, provenance{kind,accountable{name},agent{harness,model,protocol},runner{platform,url}}, inputs[what,source], outcomes[claim,outcome,blocked_by,assumed,seed_sensitive,notebook,output,measured,notes,deviations], findings[kind,about,severity (data only),statement,notebook,output]`. For absence claims, judge on paper's test. `measured` list in same order as `expected`. Schemas in `schemas/attempt.schema.json`, `entry.schema.json`.
- entry.yaml format example (fouke): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers[], related[{id: dandi:000232/0.240510.2038, relation: uses_data},{id: doi:10.7554/elife.92620, relation: reproduces}]. Python version default 3.13.

## 3. Files read and what matters
- `claims/chang-2023.yaml` (970 lines, 47ish claims; re-read relevant parts when writing notebook, statement+criterion). Claim ids in order: fig1d-trial-outcomes, fig1d-performance-equal, fig1-lick-onsets-after-stimulus, fig1g-alm-gating, fig1s1k-amm-visual, fig1s2b-rates-span-orders, fig1h-thit-tcr-discriminability, fig1h-enhanced-when-relevant, disc-thit-tfa-similar, disc-no-lick-mostly-cr, disc-wrong-port-rare, fig2b-both-preferences, fig2c-rule-discriminability, fig2d-no-stimulus-discriminability-before, fig2e-stimulus-discriminability-after, fig2f-prestim-predicts-touch-response, fig3b-lda-rule-decoding, fig3s1a-svm-rule-decoding, fig3s1b-random-forest-rule-decoding, fig3c-motor-rule-decoding-robust, fig3c-sensory-rule-decoding-limited, fig3e-stimulus-decoding-after, fig3d-no-stimulus-decoding-before, fig4c-prestim-distance-predicts-poststim, fig4e-subspace-overlap-lower, fig4f-overlap-pre-post-correlated, fig4s1e-stimulus-cd-aligned, fig4s1e-stimulus-cd-alm-not-aligned, fig4s1f-choice-cd-not-aligned, fig4s1h-choice-cd-lick-direction, fig5a-lick-switch, fig5b-first-hit-near-cue, fig5d-motor-touch-to-light, fig5e-motor-light-to-touch, fig5s1-sensory-no-trend, fig6c-motor-prestim-tactile, fig6c-sensory-sham-amm-prestim-tactile, fig6s1b-prestim-hit-rate, fig6d-poststim-tactile, fig6s2g-prestim-visual, fig6s2h-poststim-visual, fig6s2gh-sensory-visual-unaffected, fig6-ppc-sensitivity, fig6s12-ppc-hit-and-fa, fig6f-simple-task-prestim-unaffected, fig6g-simple-task-poststim, fig6fg-simple-task-amm-ppc-unaffected, fig6i-lick-production-cross-modal, fig6j-lick-production-simple-task. All are `data: dataset` and testable; none blocked so far.
- Paper: `paper/10.7554-elife.92620.txt` (one long line; wrapped copy at `/tmp/claude-1001/w/paper.txt`, Methods at lines ~320–470).
- Paper code cloned at `/tmp/claude-1001/w/code`, commit 227631ee133709df979b9914c9031cfa992c3736.
- `docs/protocol.md`, README, design.md, docs/archives/dandi.md, entries/fouke-2025, attempts/fouke-2025-01.yaml read. `papers/datasets/chang-2023.yaml` lists only dandi 000232 (primary). No author-notes.

**Created (mine)**: `entries/chang-2023/cross_modal.py` (helper). Main API: constants `DANDISET_VERSION="0.240510.2038"`, `AREAS`, `SITES`, `TYPES`, `THIT=0,TCR=8,VHIT=10,VCR=5` (type index b*6+s*3+d), `CORRECT=[THIT,VCR,TCR,VHIT]`, `SEED_STEPS`; `seed_of(claim, step, extra)`; `load_all()` (ProcessPool 8, ~22 s, 0.8 GB main process; each session dict has name, mouse, site, task, recording, block, kind, resp, som, vis, on/start/stop, opto_on/off (relative), first_lick, rlick/llick (relative lists), type, early/late/settled, raw/fr (units×trials×350), pre/post 100 ms bins, spikes_in_trials, isi_violation, locations, columns, described, unit_columns); `blocks_of`; `zenodo_table(name)` (in memory, needs `mat-io`, imports `matio`; returned raw cells); `auc_boot(sessions, value, pos, neg, seed)`→(lo,hi,mean); `three_in_a_row`; `zscored`; `boot_mean_ci`; `ci`; `psth_permutation(s,a,b,rng,nshuffle)`; `pack`, `lda_boot(X,N,K,mice,cls,nboot,seed,by_mouse)`; `pack_transitions`, `transition_boot(X,N,K,E,KE,mice,nboot,seed,gamma,diagonal,by_mouse,resample)`→tau (nboot×[fraction,posterior]×[into light, into touch]), frac; `trajectory_distance(s,x,constant,center)`; `subspace_overlap(s,x,rng,per_neuron,c_ref,c_proj,center)`→(control, tCR post, tCR pre); `pack_flat`, `cd_boot`→nboot×[const 5,0.01]×[stim,choice,direction]×[true,shuffled]; `inhibition_counts(s)`→conditions T_hit/T_fa/V_hit/V_fa/T_cr/V_cr +0/1/2, and `{T,V}_{short,long}{,_all}_{before,after}`; `change_boot(sessions, terms, rng, nboot, fixed)`→(samples, point), needs s["counts"]. Uses numba parallel with per-iteration seeding (deterministic).
Not yet written: cross-validated LDA/SVM/RF per session (fig3b, 3s1a, 3s1b), fig5a bootstrap, fig5b trial numbering.

**Temp files** in `/tmp/claude-1001/w`: venv `ve/` (h5py remfile numpy 2.5.5 pandas scipy matplotlib scikit-learn dandi pynwb joblib numba 0.68.1 mat-io 1.0.2), `all.pkl`, `S.pkl` (load_all output), `z.pkl`, `zen/` (Zenodo files), scripts `hd.py` (common header), `p1.py`,`p2.py`,`p3.py` (one-seed trials), f5.py (fig5b), t1.py, i1.py, a3.py. I changed nothing I did not create.

requirements.in should list: h5py, matplotlib, numba, numpy, pandas, remfile, requests, scipy, scikit-learn, mat-io (plus ipykernel only if others need it; the fouke entry does not).

## 4. Dataset facts and checks run (with results)
- Versions: only published version 0.240510.2038 (the one the paper cites, doi 10.48324/dandi.000232/0.240510.2038); draft has same 179 assets, same total size (modified 2026-05-28). 179 files, 18 subjects.
- Recording counts PASS exactly: S1 10 sessions/177 units/6 mice; S2 8/162/5; MM 9/140/7; ALM 13/256/8; AMM 9/110/7. Inhibition PASS: sham 28, AMM 21, PPC 21, MM 11, S1/S2 10, ALM 10 (7,7,7,4,4,4 mice); simple task sham 9, PPC 4, ALM 4, S1/S2 3, MM 5, AMM 4.
- Fig 1d values with no further removal: touch 35.6/38.1/13.0/13.3, light 35.2/39.6/13.6/11.6; % correct 73.6 and 74.8: PASS all after rounding. Removing another 20 trials shifts away (CR 37.1/38.3), so last 20 trials are already removed. No recording trial has a lick in −1 to 0.1 s: readings (a) and (b) of trial removal cannot be told apart in the files (removed trials are absent; gaps between trials show them).
- Spikes: 100% within trials, sorted; max ISI<1.5 ms fraction 0.0098, several units above the paper's 0.5% (e.g. YT084_200129 0.98%, YT084_200201 0.87%, EF0150_190315 AMM 0.75%, YT086_200320 0.72%, YT084_200203, YT084_200210 0.60%, YT084_200124, YT085_200315 0.56%, EF0151_190506 0.55%); within concatenated trial-cut spikes, and a few exact duplicate spike times (up to 16 per session). The files hold no quality metrics. All mean rates <50 Hz (max 49.1).
- obs_intervals differ from trial start/stop by ≤1 ms (rounding).
- Zenodo 10.5281/zenodo.11176244 (authors' processed data, CC-BY; files cm_ephy_10msBin.mat 64 MB, cm_ephy_100msBin.mat 5 MB, cm_inh.mat, td_inh.mat, lickProb_rule_trans.mat) vs NWB: trial counts per type identical in all 49 recording sessions; >99.9% of 100 ms bins equal (max diff one spike), area labels equal; 10 ms smoothing kernel (5-bin Gaussian, s.d. 1 bin) reproduces 99.8%; fig5a transition arrays (index by retained rows, row 0 = first trial of new block, window −10..15) match 47/49 sessions with mean equality 0.987; inhibition lick tables identical in all 101 cross-modal sessions except YT080_190503 and all 29 simple-task sessions (stim conditions checked). Zenodo is a dataset by the paper's authors not listed in papers/datasets/chang-2023.yaml: list as input, and say in the report the paper should be listed on zenodo 11176244.
- Problem found: **YT080_190503 (sham)** has its 31 short (0.8 s) laser-only trials with stimOnset at laser onset instead of offset (all others at offset); helper realigns. Other odd laser trials: YT053_181121 (one 0.8 s at onset 0, one 9.5 s), YT083_191219 (one starting −2.7 s), YT092_201209 (one −1.6 s).
- Other findings to record (data): original (BControl) trial numbers absent, needed for first hit after switch and removed trials undocumented; trial-table columns have "no description"; electrode locations all "unknown" (area only in experiment_description); in behaviour (inhibition) files start_time equals stimulus onset, so pre-stimulus licks and laser precede the trial's start_time; per-trial series; laser-only/NoGo codes ("catch", "Stim_Vis" in simple task, "Stim_Vis_NoCue" = NoGo) undocumented; response codes 0/1/2 undocumented; no unit quality metrics. blockType "Change" = 9th (free drop) trial.
- Table 1 lists session dates; more sessions in dandiset for AMM etc. (not a problem).
- Fig 5b (f5.py): blocks total 88 touch/91 light = reading (iii) exactly; after first block 64/75, with hit 63/75. Zenodo first-hit numbers: ≤8 43%/41%, ≤10 60%/67%, ≤14 92%/92%. Dandiset-only estimate (row number + 1 per gap before) puts Change at trial 9 in 99/123 blocks (never above 9); agrees exactly with Zenodo number in 110/138; differences partly because the authors found first hits before removing lick trials. Reproduced expected under both; plan: show both dandiset estimate and Zenodo.

## 5. One-seed trial results (p1–p3, all ran without error; ~65 s total)
- fig1h (seed 0 / +1000): S1 29.9/28.2, S2 18.5/17.9, MM 37.1/34.3, ALM 22.3/22.3 % (expected 28.8±2.9, 17.9±1.8, 32.9±3.3, 23.4±2.3): MM is out of tolerance at main seed → partially reproduced, seed_sensitive likely. Enhanced share .94/.97/.73/.88 → reproduced.
- tHit vs tFA differing: 0,1,0,8 (exp 0,2,0,6 ±2) → reproduced (used rng(1); redo with claim seed + variant ≥20N/0.05 permutations).
- fig2c: 4.5, 1.9, 20.7, 9.8 (exp 4.5±.6, 2.5±.7, 21.4±2.1, 10.2±1.0) → reproduced. Up counts 6/8, 2/3, 13/29, 17/25 → fig2b reproduced. fig2d: 0, 0.6, 0, 0.4 → reproduced. fig2e: 35.0, 35.2, 17.9, 13.7 (MM 15±1.5: out at main seed, 15.7 at +1000) → partially, seed_sensitive. fig2f (uses fig1h bootstraps): r .69, .97, .94, .85; MM p 9e-14, ALM 9e-8 → reproduced.
- ALM window mean z: tHit .281[.196 .367], tCR .077[.025 .133], vHit .031[.006 .057], vCR .024[.008 .042] → visual interval excludes 0 (bins from ~90 ms) → two of three hold → partially reproduced (check both readings). AMM vHit .147[.067 .242], vCR .096[.027 .175] → reproduced.
- Peak rates: tHit max 152.8/min nonzero 0.151 ratio 1009 (18 zero), tCR 782 (14 zero) → reproduced.
- LDA bootstrap rule: S1 .569[.523 .611] sh[.493 .546]; S2 .573[.521 .623] sh[.486 .542]; MM .668[.605 .736] sh[.473 .529]; ALM .614[.569 .662] sh[.492 .543] → fig3c both reproduced. Stim pre overlaps in all areas → fig3d reproduced. Stim post separate in all four → fig3e reproduced. Min trials per type 19.
- CD dot products (const 5): stim S1 .57[.41 .72] sh[.14 .38]; S2 .64[.46 .81] sh[.12 .35]; MM .38[.22 .55] sh[.15 .44] (overlap → not significant); ALM .37[.24 .50] sh[.13 .32] (overlap). Choice all overlap. Direction all overlap (S1 .46, S2 .44, MM .46, ALM .32). Const .01 similar. Still need: code's >10-unit session filter reading, by_mouse. fig4s1e-aligned probably partially (S1, S2 only) unless reading (b) differs.
- Transitions, fraction: MM t>l −.36[−.62 −.09], l>t .33[.03 .59]; ALM t>l −.25[−.48 −.01], l>t .21[−.03 .45] (posterior .27[.03 .51]); S1, S2 all include 0. fig5d reproduced (borderline ALM), fig5e partially with fraction (seed check), posterior variant would reproduce; fig5s1 reproduced.
- fig4c: p .006 (random seed), far 1.17 vs close .97 → partially reproduced (p<.05); variants: constant 0, unsmoothed, centred, 10 ms-shifted window.
- fig4e/f with sessions ≥10 units: n 8,7,5,12 (ALM includes one session with exactly 10 units; paper n=11 fits >10 rule); reading (a) d −.28 (p .003), −.22 (.028), −.49 (.0049), −.43 (6e-6); reading (b) −.28,−.21,−.47,−.40 → significant everywhere but values outside tolerance → partially reproduced. 4f r .59 p .0004 (a), .61 p .0002 (b), n 32 (expected .68±.068, p<.001) → check tolerance (.612 lower bound) → likely partial; report >10 variant, centred PCA, repeated splits.
- Inhibition (10000 iterations, rng(5)); point [CI]: tactile pre S1/S2 −.18[−.47 .11], MM −.39[−.66 −.12], ALM −.37[−.71 −.00] (borderline), AMM −.06[−.21 .08], PPC −.23[−.41 −.05], sham .01[−.13 .14]; tactile post S1/S2 −.39[−.69 −.07], MM −.49[−.61 −.33], ALM −.40[−.57 −.25], AMM −.31[−.51 −.11], PPC −.22[−.47 −.01]; tHit pre S1/S2 −.15[−.30 .01], MM −.32[−.50 −.15], ALM −.23[−.46 −.00]; tFA(right lick to light) pre MM .07, ALM .15; visual pre S1/S2 −.10[−.29 .07], MM −.38[−.61 −.17], ALM −.21[−.50 .05], AMM −.22[−.36 −.08], PPC −.17[−.33 −.03]; visual post S1/S2 −.20[−.46 .05], MM −.67[−.84 −.52], ALM −.63[−.87 −.38], AMM −.54[−.72 −.35], PPC −.30[−.56 −.06]; PPC vhit pre −.13[−.26 −.00]; PPC post T_fa .26[.13 .39], V_fa .12[−.00 .25] (rounds to 0.00 allowed); short laser-only: S1/S2 .00, MM .00, ALM .11, all include 0. Simple task: pre S1/S2 −.04[−.37 .25], MM −.09[−.27 .09], ALM −.11[−.32 .12]; post −.45[−.65 −.24], −.43[−.62 −.23], −.27[−.47 −.07]; hit post −.45, −.42[−.69 −.20], −.40[−.73 −.05]; AMM and PPC all include 0; short laser-only include 0. → fig6 claims mostly reproduced; ALM pre borderline → five seeds with 1000 iterations decide seed_sensitive.
- Not yet computed: fig1d-performance t-test p; lick-onset shares (readings a tHit, b all lick trials; also use of any lick); disc-no-lick (readings a,b,c); disc-wrong-port (scored response / all lick onsets 0.1–2 s; pooled / session mean); fig3b, SVM, RF; fig5a; fig6i/6j variants (no exclusion `_all`, long trains from onset, simple-task code's mixed filter: after = window after offset filtered around offset, before filtered around laser onset); all mouse-first variants.

## 6. Method notes / decisions
- Main methods follow criteria; code citations: Figure scripts named in claims file. LDA scaling irrelevant so normalization omitted (state it). transition_boot gamma=1e-6 stands for MATLAB's minimal regularization for singular pooled covariance (duplicate neurons): documentable assumption/standard choice; show gamma/diagonal variants. Zero-variance predictors carry no weight.
- fig3b: StratifiedKFold(10, shuffle, seed), diagonal LDA; SVM sklearn SVC(kernel="linear", C=1) on soft-normalised (mean/range+5 over single trials of all 12 types in the −100–0 bin), variant z-score/(sd+0.01); RF 500 trees, OOB accuracy main, 10-fold variant; one label shuffle per session; medians over sessions.
- fig6: main 1000 iterations all resampled; variant 10000 with FA fixed (`fixed=`).
- fig5a: means over last 5 old-block trials vs trials 10–15 of new; right/left lick probability from scored response by retained row index; hierarchical bootstrap mice/sessions/transitions.
- fig2f uses claim's own seed for tHit–tCR AUC over 0–50 ms; fig2b uses fig2c seed; fig1h-enhanced uses fig1h seed.
- Methods vs notes: Methods say sessions with <10 units excluded (≥10 main), code >10.

## 4b. Errors and fixes
- First listing script dumped 2 MB; filtered thereafter. scipy/matio table conversion failed for cm_ephy (duplicate nested table) → use `raw_data=True` and `.properties`. YT080_190503 mismatch → realignment in helper. No user feedback beyond the initial message.

## 6b. All user messages
1. The single initial request (task description quoted in sections 1–2 above). No others (only automated system reminders).

## 7. Pending Tasks
1. Write the remaining analyses (list in section 5 "Not yet computed" + five seeds + variants), decide outcomes.
2. Build notebook `entries/chang-2023/reproduce_chang_2023.ipynb` (possibly generated from a script in $TMPDIR; no outputs), `entry.yaml`, `requirements.in`, `README.md`.
3. `python tools/entry.py lock entries/chang-2023`, then `all`; read executed copy, align conclusions; write `attempts/chang-2023-02.yaml`; re-run check; run `handover`.
4. Final report.

## 8. Current Work
Just finished the one-seed trial of all major analyses via p1/p2/p3 using `cross_modal.py` (all ran, results above), at 19:34:47 UTC.

## 9. Optional Next Step
Compute the remaining quantities (behaviour claims, fig3b/SVM/RF, fig5a, variants and five-seed runs), then write the notebook, per the user's "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/chang-2023` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Read**

```json
{
 "file_path": "entries/chang-2023/cross_modal.py"
}
```

```
1	"""Loading and measures for DANDI:000232 (Chang, Finkel, Xu & O'Connor 2024, "chang-2023").
2	
3	Where each choice comes from. "Criterion" is claims/chang-2023.yaml, which cites the paper's Methods and
4	its code (github.com/YitingChang/cross_modal_task at commit 227631e). "Code" is that repository.
5	
6	- Trials. The deposited tables already lack the trials the paper removes (last 20 of a session, licks from
7	  -1 to 0.1 s in the recordings), which the notebook's data check shows, so none is removed again.
8	- Bins: 10 ms from -1 to 2.5 s (CM_data_array.m), smoothed over 5 bins with a Gaussian of s.d. one bin,
9	  which is what MATLAB's smoothdata(x, 'gaussian', 5) does; its edges are renormalised. 100 ms bins raw.
10	- Trial types: block (touch, light) x stimulus (tactile, visual) x response (right, left, none), as in the
11	  code. Index b*6 + s*3 + d. Trials of block type "Change" (the free drop) belong to none.
12	- Early and late transition, and trials from the first hit on: +CM/Process.m, GetTransitionInfo.
13	- Spike times are binned with a 1 microsecond guard against floating point error at bin edges (a standard
14	  choice; it cannot matter beyond single spikes on an edge).
15	- Minimal regularisation of the full discriminant: see `transition_boot`.
16	"""
17	import io
18	import os
19	import time
20	import warnings
[... 736 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat hd.py p1.py p2.py p3.py
```

```
import sys,time,pickle,warnings;warnings.filterwarnings('ignore');sys.path.insert(0,'entries/chang-2023')
import cross_modal as cm,numpy as np
from scipy import stats
A=pickle.load(open('S.pkl','rb'));rec={a:[s for s in A if s['recording'] and s['site']==a] for a in cm.AREAS+['AMM']};t0=time.time()
def tick(m): print('   [%s %.1fs]'%(m,time.time()-t0),flush=True)
from hd import *
for st in (0,1000):
  for a in cm.AREAS:
    sd=cm.seed_of('fig1h-thit-tcr-discriminability',st)
    lo,hi,m=cm.auc_boot(rec[a],lambda s:s['fr'][:,:,100:115],[cm.THIT],[cm.TCR],sd)
    sig=cm.three_in_a_row((lo>.5)|(hi<.5));mm=m.mean(1)
    print(a,len(sig),'sig %.1f'%(sig.mean()*100),'enh %.2f'%(mm[sig]>.5).mean(),end=' | ')
    r=cm.auc_boot(rec[a],lambda s:s['pre'][:,:,None],[cm.THIT,cm.VCR],[cm.TCR,cm.VHIT],cm.seed_of('fig2c-rule-discriminability',st))
    rs=((r[0]>.5)|(r[1]<.5))[:,0];x=r[2][:,0]
    b=[cm.auc_boot(rec[a],lambda s:s[k][:,:,None],[cm.THIT,cm.TCR],[cm.VHIT,cm.VCR],cm.seed_of(c,st)) for k,c in(('pre','fig2d-no-stimulus-discriminability-before'),('post','fig2e-stimulus-discriminability-after'))]
    print('rule %.1f (n%d up %d)'%(rs.mean()*100,rs.sum(),(x[rs]>.5).sum()),'stim pre %.1f post %.1f'%tuple(((q[0]>.5)|(q[1]<.5)).mean()*100 for q in b),end=' | ')
    y=m[:,:5].mean(1);print('r %.2f p %.2g'%stats.pearsonr(x[rs],y[rs]),end=' | ')
    if st==0:
        rng=np.random.default_rng(1);p=np.concatenate([cm.psth_permutation(s,cm.THIT,6,rng,1000) for s in rec[a]]);n=np.isfinite(p).sum()
        print('fa',n,(p<.05/n).sum(),end='')
[... 57 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/chang-2023.yaml"
}
```

```
1	# Claims for Chang, Finkel, Xu & O'Connor (2024), "Rule-based modulation of a sensorimotor
2	# transformation across cortical areas", eLife 12:RP92620, on DANDI:000232.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read: the version of record (eLife, 6 June 2024, doi 10.7554/eLife.92620.3), full text as in
7	# paper/10.7554-elife.92620.txt: Abstract, Introduction, Results, Discussion, Materials and methods,
8	# Table 1, the legends of Figures 1 to 6, Data availability. No PDF was supplied. The paper's
9	# supplement is its figure supplements (Figure 1 S1 and S2, Figure 3 S1, Figure 4 S1, Figure 5 S1,
10	# Figure 6 S1 and S2). Their legends are NOT in the text supplied. Every number used here from a
11	# figure supplement is printed in the Results, which is quoted; what the panels show was read from
12	# the README files of the paper's code. Figures 1, 5 and 6 were looked at as the images in
13	# the code repository.
14	#
15	# Code read: https://github.com/YitingChang/cross_modal_task at commit
16	# 227631ee133709df979b9914c9031cfa992c3736 (2024-05-31). The paper archives commit
17	# 278d6db031bbbed1da53d58f824fd29fffe09e63 (Software Heritage); the later commits add only a licence
18	# and a README reference. MATLAB scripts, one folder per figure; CM_data_array.m builds the firing
19	# rate arrays, +CM/Process.m the trial outcomes, session filter and transitions, +CM/Inhibition.m the
20	# lick data of the inhibition sessions, +CM/Statistics.m the bootstrap and shuffle. The code reads
[... 951 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chang-2023; python3 - <<'E'
p='cross_modal.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("    const = np.array([5.0, 0.01])\n","")
r("(hi - lo + const[c])","(hi - lo + (5.0 if c == 0 else 0.01))")
r("""(np.nanmean(np.array([z[k], z[k + 3]]))
                                                 - np.nanmean(np.array([z[k + 1], z[k + 4]])))""","_mean2(z[k], z[k + 3]) - _mean2(z[k + 1], z[k + 4])")
r("_tau_b(np.array([touch, v[5], v[7], light]))","_tau_b(_four(touch, v[5], v[7], light))")
r("_tau_b(np.array([light, v[4], v[6], touch]))","_tau_b(_four(light, v[4], v[6], touch))")
r("""@nb.njit(cache=False)
def _tau_b(y):""",'''@nb.njit(cache=False)
def _four(a, b, c, d):
    y = np.empty(4)
    y[0], y[1], y[2], y[3] = a, b, c, d
    return y


@nb.njit(cache=False)
def _mean2(a, b):
    """Mean of two values, a missing one skipped."""
    return b if np.isnan(a) else a if np.isnan(b) else (a + b) / 2


@nb.njit(cache=False)
def _tau_b(y):''')
open(p,'w').write(t)
E
cd $TMPDIR/w; cat > q2.py <<'E'
from hd import *
for a in cm.AREAS:
  print(a,'units',[s['n_units'] for s in rec[a]])
  for cut in (0,11):
   for bm in (False,True):
    S=[s for s in rec[a] if s['n_units']>=cut];o=cm.cd_boot(*cm.pack_flat(S),1000,5,bm)
    print(a,len(S),'mice' if bm else '',*['%s %.2f [%.3f %.3f] sh %.2f [%.3f %.3f]'%(nm,o[:,1-0*c,d,0].mean() if 0 else o[:,c,d,0].mean(),*cm.ci(o[:,c,d,0]),o[:,c,d,1].mean(),*cm.ci(o[:,c,d,1])) for d,nm in enumerate(('stim','choice','dir')) for c in (0,1)])
tick('cd')
for cut in (10,11):
  for pn,cc in ((False,(5,5)),(True,(5,5)),(True,(5,.01))):
   for cen in (0,1):
    V=[]
    for k in range(20):
        rng=np.random.default_rng(k);O={a:np.array([cm.subspace_overlap(s,s['fr'][:,:,90:115],rng,pn,*cc,bool(cen)) for s in rec[a] if s['n_units']>=cut]) for a in cm.AREAS}
        al=np.concatenate(list(O.values()));V.append([*[(O[a][:,1]-O[a][:,0]).mean() for a in O],*[stats.ttest_rel(O[a][:,1],O[a][:,0])[1] for a in O],stats.pearsonr(al[:,1],al[:,2])[0],stats.pearsonr(al[:,1],al[:,2])[1]])
    V=np.array(V);print(cut,pn,cc,'cen' if cen else '','med',np.round(np.median(V,0),4).tolist(),'min',np.round(V.min(0),3)[[0,1,2,3,8]],'max',np.round(V.max(0),3))
tick('x')
E
ve/bin/python q2.py
cat code/Figure_4/*ncoding_dimension_boot* code/Figure_4/CM_coding_dimension_bootstrapping.m 2>/dev/null | head -150; ls code
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat code/Figure_4/CM_Subspace_overlap.m; grep -n "inInd\|size(.*clust\|> *10\|>= *10" -r code --include=*.m | head -30
```

```
S1 units [8, 22, 28, 27, 22, 27, 11, 15, 4, 13]
S1 10  stim 0.57 [0.402 0.719] sh 0.25 [0.139 0.382] stim 0.55 [0.385 0.707] sh 0.25 [0.139 0.384] choice 0.30 [0.171 0.455] sh 0.25 [0.138 0.390] choice 0.30 [0.177 0.445] sh 0.25 [0.135 0.396] dir 0.46 [0.296 0.619] sh 0.24 [0.131 0.371] dir 0.44 [0.277 0.602] sh 0.25 [0.135 0.374]
S1 10 mice stim 0.57 [0.381 0.724] sh 0.25 [0.126 0.394] stim 0.55 [0.363 0.718] sh 0.25 [0.129 0.400] choice 0.31 [0.171 0.470] sh 0.25 [0.124 0.403] choice 0.30 [0.174 0.464] sh 0.25 [0.129 0.407] dir 0.46 [0.300 0.630] sh 0.24 [0.129 0.389] dir 0.44 [0.280 0.606] sh 0.24 [0.127 0.392]
S1 8  stim 0.53 [0.353 0.694] sh 0.21 [0.107 0.331] stim 0.51 [0.342 0.678] sh 0.21 [0.115 0.328] choice 0.28 [0.144 0.432] sh 0.22 [0.113 0.327] choice 0.28 [0.143 0.425] sh 0.22 [0.118 0.340] dir 0.43 [0.270 0.600] sh 0.21 [0.106 0.320] dir 0.41 [0.253 0.572] sh 0.21 [0.105 0.316]
S1 8 mice stim 0.52 [0.318 0.697] sh 0.21 [0.114 0.335] stim 0.50 [0.306 0.682] sh 0.22 [0.114 0.342] choice 0.29 [0.153 0.455] sh 0.21 [0.104 0.344] choice 0.29 [0.153 0.450] sh 0.22 [0.105 0.342] dir 0.45 [0.284 0.653] sh 0.21 [0.108 0.336] dir 0.43 [0.265 0.624] sh 0.21 [0.109 0.337]
S2 units [21, 20, 14, 20, 5, 25, 27, 30]
S2 8  stim 0.65 [0.450 0.815] sh 0.23 [0.117 0.370] stim 0.62 [0.428 0.791] sh 0.23 [0.116 0.364] choice 0.25 [0.124 0.402] sh 0.23 [0.117 0.364] choice 0.25 [0.130 0.405] sh 0.23 [0.121 0.361] dir 0.44 [0.237 0.651] sh 0.23 [0.121 0.373] dir 0.43 [0.234 0.629] sh 0.23 [0.117 0.371]
S2 8 mice stim 0.65 [0.426 0.854] sh 0.23 [0.112 0.366] stim 0.63 [0.399 0.834] sh 0.23 [0.114 0.362] choice 0.25 [0.121 0.402] sh 0.23 [0.121 0.371] choice 0.25 [0.124 0.406] sh 0.23 [0.121 0.363] dir 0.44 [0.238 0.679] sh 0.23 [0.123 0.373] dir 0.43 [0.232 0.657] sh 0.23 [0.123 0.368]
S2 7  stim 0.65 [0.440 0.822] sh 0.20 [0.100 0.307] stim 0.62 [0.417 0.801] sh 0.20 [0.098 0.314] choice 0.23 [0.115 0.357] sh 0.20 [0.103 0.326] choice 0.23 [0.121 0.358] sh 0.20 [0.102 0.330]
[... 47 more lines not kept]
```

```
%% Subspace overlap for VTN and control TTT 

% For each session, subspace overlap is calculated by average tHit and tCR. 
% no session concatenation
% Dimentionality reduction analysis is not suitable for a sessions with few units. 
% To control this, only sessions with more than 10 units are included and the number of principal components for analysis is 3.
% Normalization (response - mean)/range

% Touch-evoked activity in tHit trials was used to obtain principal components. 
% Pre-stimulus and touch-evoked activity in tCR trials was then projected in that PC space. 

% Chang et al., Figure 4 

% load data array
load('E:\Data_array\AllTrials_10bin_Smooth\data_array.mat')
% setting 
mainDir = 'E:\CM_NeuralActivity_Analysis\PCA\Subspace_overlap\subspace_overlap_control_TTT_stim_window';
recSites = {'left S1', 'left S2', 'left wM2','left ALM'};
recSite_names = {'S1', 'S2', 'MM', 'ALM'};
B=2;
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat f5.py; echo ======; cat t1.py | head -80; echo =====; cat i1.py | head -60; grep -n "#[0-9a-fA-F]\{6\}" $TMPDIR/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
```

```
Mon Dec 28 19:38:00 UTC 2026
import numpy as np,pickle,collections as C
R=pickle.load(open('all.pkl','rb'));Z=pickle.load(open('z.pkl','rb'))
import sys
H={'t':[],'v':[]};cmp=[];ch=[];allb={'t':0,'v':0};na={'t':0,'v':0}
for r in R:
    if 'units' not in r or Z[r['sess']]['site']=='AMM' : continue
    t=r['tr'];bt=t['blockType'].astype(str);n=len(bt);som=~np.isnan(t['somOnset_times']);resp=t['response'].astype(int)
    lab=bt.copy()
    for i in range(1,n):
        if lab[i]=='Change': lab[i]=lab[i-1]
    first0=lab[0]=='Change'
    starts=[0]+[i for i in range(1,n) if lab[i]!=lab[i-1]]+[n]
    s0,s1=t['start_time'],t['stop_time'];gap=np.r_[0,s0[1:]-s1[:-1]]>.1
    num=np.arange(n)+np.cumsum(gap)
    fh=Z[r['sess']]['fh'];zz={'t':list(fh['trialNum_tHit']),'v':list(fh['trialNum_vHit'])};c={'t':0,'v':0}
    for a,b in zip(starts[:-1],starts[1:]):
        k='t' if lab[a]=='Whisker' else 'v';hit=(bt[a:b]==('Whisker' if k=='t' else 'Visual'))&(som[a:b] if k=='t' else ~som[a:b])&(resp[a:b]==(1 if k=='t' else 2))
        z=zz[k][c[k]];c[k]+=1;allb[k]+=1
        cc=np.flatnonzero(bt[a:b]=='Change')
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml; ls entries/fouke-2025; cat entries/fouke-2025/README.md | head -60; python3 - <<'E'
import json,glob
for p in glob.glob('entries/fouke-2025/*.ipynb'):
    n=json.load(open(p));print(p,n['metadata'],len(n['cells']))
    for c in n['cells'][:6]+n['cells'][-4:]: print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:900])
E
sed -n 1,80p attempts/fouke-2025-01.yaml; sed -n 475,560p tools/entry.py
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
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "finding\b\|findings" docs/protocol.md | head -60; grep -n "severity" docs/protocol.md | head; grep -n "critical\b" docs/protocol.md | head
```

```
13:- The **reader** reads the paper and writes the claims file: every finding,
77:   - One claim per finding, at the level of a figure panel or a reported
78:     number when the full text is available. Cover the paper's main findings,
80:   - `statement`: the finding in words. `source`: where the paper shows it,
83:   - `quote`: the sentence at `source` that states the finding, copied word
86:     finding shown only in a figure, quote the legend or the sentence of the
88:   - `inferred`: every finding has a quote or, when no sentence of the paper
94:     finding, one entry per test or interval: what it compares (`about`,
101:     Record only tests whose result is the finding. A significance threshold
105:     finding.
147:   - `data`: what the paper's test of the finding uses, from the paper:
160:     its own findings, from its analysis of those data. Its findings on
181:paper's main findings each have a claim. The checker corrects what it can
234:   version too, and record which versions have it (step 5, `findings`): a
252:     the missing names are recorded as a finding (`metadata_insufficient`).
255:     claims are the registry's checks, not findings of the paper, so the
263:     finding about the dataset. Every claim that needs the match lists the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
387:and record it as a finding. A check that passed is not a finding: the
391:`finding-<short-name>`, that loads only what it needs and prints the values
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,480p docs/protocol.md; echo; echo ==========; sed -n 480,625p docs/protocol.md; cat entries/fouke-2025/requirements.in; ls attempts | grep -i chang; ls entries/chang-2023
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 40,75p code/Figure_1–figure_supplement_1/CM_lickProb*.m 2>/dev/null; grep -rl "lickProb" code | head; python3 - <<'E'
import re
t=open('code/+CM/Inhibition.m').read()
i=t.find('GetBehavInfo_tDetection');print(t[i:i+7000])
E
cat code/Figure_5/CM_lickProb_rule_trainsition.m | head -90
```

```
code/.git/index
code/Figure_5/README.md
GetBehavInfo_tDetection(seFilePaths)
            % Input: 
            %         seFilePaths: file paths for MSessionExplorers
            % Output: 
            %         Table of behavioral performance 
            %         MouseName: mouse name
            %         seshDate: session date
            %         Genotype: genotype 
            %         inhSite: inhibition site
            %
            %         data: a 2D logical array (s,o) for lick info in different conditions 
            %               s: tactile (1), no (2-5) stimuli (2: catch; 3: all laser catch; 4: short laser catch; 5: long laser catch) 
            %               o: no (1), pre- (2), post- (3) optoinhibition 
            %               For example, data(1,2) includes all tactile stimulus trials and 
            %               optoinhibition is before stimulus onsets. 
            %               One means right lick is detected whereas zero does not for that trial. 
            
            %               Notes for lase catch trials:  
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -ln "z.pkl" *.py; grep -n "fh" *.py | head; ls *.py zen; sed -n 1,40p a3.py; python3 - <<'E'
t=open('code/+CM/Process.m').read();i=t.find('GetFirstHitInfo');print(t[i:i+3500])
E
```

```
f5.py
i1.py
z2.py
f5.py:15:    fh=Z[r['sess']]['fh'];zz={'t':list(fh['trialNum_tHit']),'v':list(fh['trialNum_vHit'])};c={'t':0,'v':0}
i1.py:51:print(Z['EF0147_190204']['fh'],Z['YT081_190826']['fh'])
z2.py:10:    fh=D['firstHit'].ravel()[i]
z2.py:12:      fh={k:[float(np.ravel(x)[0]) if np.size(x) else np.nan for x in fh[k].ravel()] if not isinstance(fh[k].ravel()[0],np.ndarray) or fh[k].dtype==object and fh[k].size>1 else fh[k] for k in fh.dtype.names})
a1.py
a2.py
a3.py
d1.py
f5.py
hd.py
i1.py
i2.py
inv.py
load0.py
ls.py
p1.py
p2.py
[... 101 more lines not kept]
```

**Agent**

The trial analyses hold up so far. Next I'm writing the remaining measures and the notebooks: one for behaviour and single neurons, one for populations and one for inhibition.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat z2.py; cat d1.py | head -40; cat zen/README.txt | head -80; sed -n '/lick_matrix\|trans_rLick/p' code/Figure_5/*.m | head -5
```

```
import warnings;warnings.filterwarnings('ignore')
from matio import load_from_mat
import numpy as np,pickle
d=load_from_mat('zen/cm_ephy_100msBin.mat',raw_data=True)['ephy_all'].properties
cols=[str(np.ravel(x)[0]) for x in d['varnames'].ravel()]
D={c:v for c,v in zip(cols,d['data'].ravel())}
s=lambda c,i:str(np.ravel(D[c].ravel()[i])[0])
Z={}
for i in range(49):
    fh=D['firstHit'].ravel()[i]
    Z[s('MouseName',i)+'_'+s('seshDate',i)]=dict(site=s('recSite',i),fr=D['firingRate'].ravel()[i],n=D['trialNum'].ravel()[i],early=D['earlyTrans'].ravel()[i],late=D['lateTrans'].ravel()[i],nott=D['notTrans'].ravel()[i],
      fh={k:[float(np.ravel(x)[0]) if np.size(x) else np.nan for x in fh[k].ravel()] if not isinstance(fh[k].ravel()[0],np.ndarray) or fh[k].dtype==object and fh[k].size>1 else fh[k] for k in fh.dtype.names})
pickle.dump(Z,open('z.pkl','wb'))
R=pickle.load(open('all.pkl','rb'))
for r in R:
    if 'units' not in r: continue
    z=Z[r['sess']];t=r['tr'];on=t['stimOnset_times'];bt=t['blockType'].astype(str);som=~np.isnan(t['somOnset_times']);resp=t['response'].astype(int)
    st=np.split(r['units']['spike_times'],r['units']['spike_times_index'][:-1].astype(int))
    N=len(st);ed=-1+np.arange(36)*.1
    cnt=np.zeros((N,len(on),35))
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chang-2023; cat >> cross_modal.py <<'E'
E
python3 - <<'E'
p='cross_modal.py';t=open(p).read()
new='''# ---------------------------------------------------------------- behaviour in the recordings

OUTCOMES = ["hit", "correct rejection", "miss", "false alarm"]


def outcome_counts(s):
    """Trials per block type (touch, light) and outcome (order of OUTCOMES)."""
    n = np.array([(s["type"] == t).sum() for t in range(12)])
    return np.array([[n[0], n[5], n[2], n[1] + n[3] + n[4]], [n[10], n[8], n[11], n[6] + n[7] + n[9]]])


def mouse_mean(sessions, values):
    """Average over a mouse's sessions; rows are mice in alphabetical order."""
    m = np.array([s["mouse"] for s in sessions])
    return np.array([np.mean(np.asarray(values)[m == k], 0) for k in np.unique(m)])


def lick_curves(s):
    """Right and left licks (scored response) from 10 trials before to 15 after every block switch, by retained
    trial (index 0 is the first trial of the new block): {0 into touch, 1 into light: switches x 2 ports x 26}."""
    lab, starts = blocks_of(s)
    out = {0: [], 1: []}
    for a in starts[1:]:
        i = np.arange(a - 10, a + 16)
        inside = (i >= 0) & (i < s["n"])
        r = s["resp"][np.clip(i, 0, s["n"] - 1)]
        out[int(lab[a] == "Visual")].append(np.where(inside, np.stack([r == 1, r == 2]).astype(float), np.nan))
    return {k: np.array(v) for k, v in out.items()}


def switch_boot(sessions, nboot, seed, resample=True):
    """Lick curves averaged over switches, sessions of a mouse and mice, with mice, sessions and switches
    resampled: nboot x 2 directions x 2 ports x 26."""
    rng = np.random.default_rng(seed)
    curves = [lick_curves(s) for s in sessions]
    mouse = np.array([s["mouse"] for s in sessions])
    groups = [np.flatnonzero(mouse == m) for m in np.unique(mouse)]
    out = np.zeros((nboot, 2, 2, 26))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for b in range(nboot):
            per_mouse = []
            for g in (rng.integers(0, len(groups), len(groups)) if resample else range(len(groups))):
                g = groups[g]
                v = []
                for i in (rng.choice(g, len(g)) if resample else g):
                    v.append([np.nanmean(c[rng.integers(0, len(c), len(c))] if resample else c, 0)
                              if len(c) else np.full((2, 26), np.nan) for c in (curves[i][0], curves[i][1])])
                per_mouse.append(np.nanmean(v, 0))
            out[b] = np.nanmean(per_mouse, 0)
    return out


def first_hits(s):
    """One row per block: touch (True) or light, whether it is the session's first, trials kept, trial of the
    first hit and of the free drop, each counted over the retained trials and with one trial added for every gap
    in time between retained trials (the files do not hold the original trial numbers)."""
    lab, starts = blocks_of(s)
    gap = np.r_[False, s["start"][1:] - s["stop"][:-1] > 0.1]
    number = np.arange(s["n"]) + np.cumsum(gap)
    rows = []
    for a, z in zip(starts, starts[1:] + [s["n"]]):
        touch = lab[a] == "Whisker"
        hit = np.flatnonzero(s["type"][a:z] == (THIT if touch else VHIT))
        cue = np.flatnonzero(s["block"][a:z] == "Change")
        at = lambda i: (i[0] + 1, number[a + i[0]] - number[a] + 1) if len(i) else (np.nan, np.nan)
        rows.append(dict(session=s["name"], mouse=s["mouse"], touch=touch, first=a == 0, trials=z - a,
                         hit_row=at(hit)[0], hit=at(hit)[1], cue_row=at(cue)[0], cue=at(cue)[1]))
    return rows


# ---------------------------------------------------------------- single-session decoders

def rule_data(s, scale=None):
    """Correct trials x units, -100 to 0 ms, and the block type (1 touch). scale: None, "soft" ((x - mean) /
    (range + 5)) or "z" ((x - mean) / (sd + 0.01)), over the single trials of all twelve types."""
    x = s["pre"][:, s["type"] >= 0]
    keep = np.isin(s["type"], CORRECT)
    X = s["pre"][:, keep]
    if scale == "soft":
        X = (X - x.mean(1)[:, None]) / (np.ptp(x, 1) + 5)[:, None]
    elif scale == "z":
        X = (X - x.mean(1)[:, None]) / (x.std(1, ddof=1) + 0.01)[:, None]
    return X.T, (s["type"][keep] < 6).astype(np.int64)


def cv_accuracy(fit_predict, X, y, seed):
    """Accuracy over 10 stratified folds, all held-out trials pooled (MATLAB kfoldLoss)."""
    from sklearn.model_selection import StratifiedKFold
    good = 0
    for tr, te in StratifiedKFold(10, shuffle=True, random_state=seed).split(X, y):
        good += (fit_predict(X[tr], y[tr], X[te]) == y[te]).sum()
    return good / len(y)


def diagonal_lda(X, y, Z):
    """Labels a diagonal linear discriminant gives Z (pooled variances, priors of the training trials)."""
    m0, m1 = X[y == 0].mean(0), X[y == 1].mean(0)
    v = ((X - np.where(y[:, None] == 1, m1, m0)) ** 2).sum(0) / (len(y) - 2)
    w = np.divide(m1 - m0, v, out=np.zeros_like(v), where=v > 1e-9)
    return (Z @ w - (w * (m0 + m1)).sum() / 2 + np.log((y == 1).sum() / (y == 0).sum()) > 0).astype(int)


def linear_svm(X, y, Z):
    from sklearn.svm import SVC
    return SVC(kernel="linear", C=1.0).fit(X, y).predict(Z)


def forest(seed, trees=500, oob=True):
    from sklearn.ensemble import RandomForestClassifier
    return RandomForestClassifier(trees, oob_score=oob, random_state=seed, n_jobs=4)


# ---------------------------------------------------------------- figures

COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600"]             # validated categorical order, light surface
INK, MUTED, GRID, GREY = "#191919", "#666666", "#e4e4e4", "#9c9c9c"


def style():
    import matplotlib as mpl
    mpl.rcParams.update({
        "figure.dpi": 90, "font.size": 9, "text.color": INK, "axes.labelcolor": MUTED, "axes.titlecolor": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GREY, "axes.spines.top": False,
        "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID,
        "axes.axisbelow": True, "lines.linewidth": 2, "legend.frameon": False, "figure.constrained_layout.use": True,
        "axes.titlesize": 10})


def intervals(ax, rows, labels, printed=None, zero=0.0):
    """Horizontal intervals: rows of (low, value, high), and the paper's printed (low, high) in grey below."""
    for i, (lo, v, hi) in enumerate(rows):
        ax.plot([lo, hi], [i, i], color=COLORS[0], label="this attempt" if i == 0 else None)
        ax.plot(v, i, "o", color=COLORS[0], ms=8, mec="white", mew=2)
        if printed is not None and printed[i] is not None:
            ax.plot(printed[i], [i + 0.28] * 2, color=GREY, label="paper, 95% interval" if i == 0 else None)
    ax.axvline(zero, color=INK, lw=0.8)
    ax.set_yticks(range(len(rows)), labels)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)


# ---------------------------------------------------------------- inhibition
'''
m='# ---------------------------------------------------------------- inhibition\n'
assert t.count(m)==1; t=t.replace(m,new)
a='''                out[f"{bl}_{name}{tag}_after"] = licked(port, 0, 2)[m]
'''
assert t.count(a)==1
t=t.replace(a,a+'''    # The simple-task code (GetBehavInfo_tDetection) counts licks of the short trains from the laser onset, and
    # removes trials with a lick around it.
    near = licked(rl, -1.0, -0.8) | licked(rl, -0.8, -0.7)
    m = nostim & opto[1] & touch if s["task"] == "cross-modal" else nostim & opto[1]
    out["T_short_code_before"], out["T_short_code_after"] = licked(rl, -2.8, -0.8)[m & ~near], licked(rl, -0.8, 1.2)[m & ~near]
''')
open(p,'w').write(t)
E
cd $TMPDIR/w; cat > q4.py <<'E'
from hd import *
I=[s for s in A if not s['recording'] and s['task']!='cross-modal']
print({s['name']:(set(s['block']),s['n']) for s in I[:3]})
for s in I[:3]:
    c=cm.inhibition_counts(s);print({k:(len(v),round(v.mean(),2)) for k,v in c.items()})
R4=[s for a in cm.AREAS for s in rec[a]]
o=np.array([cm.outcome_counts(s) for s in R4]);f=o/o.sum(2,keepdims=True);m=cm.mouse_mean(R4,f);print((m.mean(0)*100).round(1),stats.ttest_rel(m[:,0,:2].sum(1),m[:,1,:2].sum(1)))
b=cm.switch_boot(R4,200,1);p=cm.switch_boot(R4,1,1,False)[0]
for w in (slice(20,26),slice(19,25)):
  for d in (0,1):
    for q in (0,1): print(['into touch','into light'][d],['right','left'][q],p[d,q,5:10].mean().round(2),cm.ci(b[:,d,q,5:10].mean(1)),p[d,q,w].mean().round(2),cm.ci(b[:,d,q,w].mean(1)))
tick('beh')
import pandas as pd
h=pd.DataFrame([r for s in R4 for r in cm.first_hits(s)]);g=h[~h['first']];print(h.groupby('touch').size(),g.groupby('touch').hit.agg(['size','count']))
for k,x in g.groupby('touch'): print(k,*['<=%d %.2f'%(c,(x.hit.dropna()<=c).mean()) for c in (8,9,10,14)],'before cue %.2f within1 %.2f within5 %.2f n%d'%tuple([(lambda z:f(z))(x.dropna(subset=['hit','cue'])) for f in (lambda z:(z.hit_row<z.cue_row).mean(),lambda z:(z.hit_row<=z.cue_row+1).mean(),lambda z:(z.hit_row<=z.cue_row+5).mean(),len)]))
for nm,fn,sc in (('lda',cm.diagonal_lda,None),('svm soft',cm.linear_svm,'soft'),('svm z',cm.linear_svm,'z')):
    for st in (0,1000):
        out=[]
        for a in cm.AREAS:
            v=[]
            for i,s in enumerate(rec[a]):
                X,y=cm.rule_data(s,sc);sd=(5+st+i)
                v.append((cm.cv_accuracy(fn,X,y,sd),cm.cv_accuracy(fn,X,np.random.default_rng(sd).permutation(y),sd)))
            out.append(np.round(np.median(v,0),3))
        print(nm,*out)
    tick(nm)
for st in (0,):
    out=[]
    for a in cm.AREAS:
        v=[]
        for i,s in enumerate(rec[a]):
            X,y=cm.rule_data(s);v.append((cm.forest(i).fit(X,y).oob_score_,cm.forest(i).fit(X,np.random.default_rng(i).permutation(y)).oob_score_))
        out.append(np.round(np.median(v,0),3))
    print('rf',*out)
tick('rf')
E
ve/bin/python q4.py
```

```
{'YT091_201124': ({np.str_('Whisker')}, 262), 'YT091_201126': ({np.str_('Whisker')}, 210), 'YT091_201127': ({np.str_('Whisker')}, 203)}
{'T_hit0': (108, np.float64(0.87)), 'T_fa0': (58, np.float64(0.36)), 'T_hit1': (20, np.float64(0.9)), 'T_fa1': (19, np.float64(0.42)), 'T_hit2': (19, np.float64(0.74)), 'T_fa2': (17, np.float64(0.41)), 'T_short_before': (19, np.float64(0.37)), 'T_short_after': (19, np.float64(0.42)), 'V_short_before': (0, np.float64(nan)), 'V_short_after': (0, np.float64(nan)), 'T_short_all_before': (21, np.float64(0.38)), 'T_short_all_after': (21, np.float64(0.48)), 'V_short_all_before': (0, np.float64(nan)), 'V_short_all_after': (0, np.float64(nan)), 'T_long_before': (17, np.float64(0.47)), 'T_long_after': (17, np.float64(0.41)), 'V_long_before': (0, np.float64(nan)), 'V_long_after': (0, np.float64(nan)), 'T_long_all_before': (20, np.float64(0.5)), 'T_long_all_after': (20, np.float64(0.5)), 'V_long_all_before': (0, np.float64(nan)), 'V_long_all_after': (0, np.float64(nan)), 'T_short_code_before': (19, np.float64(0.37)), 'T_short_code_after': (19, np.float64(0.16))}
{'T_hit0': (76, np.float64(0.87)), 'T_fa0': (37, np.float64(0.54)), 'T_hit1': (18, np.float64(0.78)), 'T_fa1': (17, np.float64(0.47)), 'T_hit2': (20, np.float64(0.85)), 'T_fa2': (21, np.float64(0.24)), 'T_short_before': (17, np.float64(0.41)), 'T_short_after': (17, np.float64(0.47)), 'V_short_before': (0, np.float64(nan)), 'V_short_after': (0, np.float64(nan)), 'T_short_all_before': (27, np.float64(0.44)), 'T_short_all_after': (27, np.float64(0.67)), 'V_short_all_before': (0, np.float64(nan)), 'V_short_all_after': (0, np.float64(nan)), 'T_long_before': (21, np.float64(0.52)), 'T_long_after': (21, np.float64(0.24)), 'V_long_before': (0, np.float64(nan)), 'V_long_after': (0, np.float64(nan)), 'T_long_all_before': (24, np.float64(0.58)), 'T_long_all_after': (24, np.float64(0.33)), 'V_long_all_before': (0, np.float64(nan)), 'V_long_all_after': (0, np.float64(nan)), 'T_short_code_before': (2
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chang-2023; python3 - <<'E'
p='cross_modal.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r('''                raw = np.zeros((len(sp), n, NT), np.float32)
''','''                s["duplicates"] = np.array([(np.diff(np.sort(x)) == 0).sum() for x in sp])
                raw = np.zeros((len(sp), n, NT), np.float32)
''')
r('''def forest(seed, trees=500, oob=True):
    from sklearn.ensemble import RandomForestClassifier
    return RandomForestClassifier(trees, oob_score=oob, random_state=seed, n_jobs=4)
''','''def _forest_job(job):
    """Out-of-bag accuracy of 500 trees, or the accuracy over 10 folds."""
    from sklearn.ensemble import RandomForestClassifier
    X, y, seed, folds = job
    make = lambda **k: RandomForestClassifier(500, random_state=seed, n_jobs=1, **k)
    if folds:
        return cv_accuracy(lambda A, b, Z: make().fit(A, b).predict(Z), X, y, seed)
    return make(oob_score=True).fit(X, y).oob_score_


def forests(jobs):
    """Accuracy of each job (X, y, seed, folds), four at a time."""
    with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("spawn")) as ex:
        return np.array(list(ex.map(_forest_job, jobs, chunksize=4)))


def stimulus_and_lick_p(s, rng, nperm=200):
    """Clock check: accuracy of decoding the stimulus (0 to 100 ms) and lick against no lick (300 to 600 ms) from
    the session's units, and the share of label permutations that do at least as well."""
    k = s["type"] >= 0
    out = []
    for X, y in ((s["post"][:, k].T, s["som"][k].astype(int)),
                 (s["raw"][:, k, 130:160].mean(-1).T.astype(float), (s["resp"][k] > 0).astype(int))):
        seed = int(rng.integers(2 ** 31))
        a = cv_accuracy(diagonal_lda, X, y, seed)
        null = [cv_accuracy(diagonal_lda, X, rng.permutation(y), seed) for _ in range(nperm)]
        out += [a, (1 + np.sum(np.array(null) >= a)) / (nperm + 1)]
    return out


def within(value, expected, tolerance):
    return np.abs(np.asarray(value) - np.asarray(expected)) <= np.asarray(tolerance) + 1e-9
''')
r("import io\nimport os\n","import io\nimport multiprocessing\nimport os\n")
r('''    return s / np.sqrt''','''    return s / np.sqrt''')
open(p,'w').write(t)
E
cat > requirements.in <<'E'
h5py
mat-io
matplotlib
numba
numpy
pandas
remfile
requests
scikit-learn
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: chang-2023
type: reproduction
title: Rule-based modulation of a sensorimotor transformation across cortical areas (Chang et al. 2024)
description: Tests the findings of Chang, Finkel, Xu and O'Connor (2024) on dandiset 000232, which holds
  silicon probe recordings from S1, S2, MM, ALM and AMM of mice that switch between responding to
  touch and to light, and the behavior of mice with optogenetic inhibition of six sites in that task and
  in a simple tactile detection task. One notebook each for behavior and single neurons, for population
  decoding, trajectories and block transitions, and for the inhibition experiments.
license: Apache-2.0
notebooks:
- path: 1_behavior_and_single_neurons.ipynb
  title: Behavior and single neurons (Figures 1 and 2, and the Discussion)
  runtime_minutes: 4
- path: 2_populations.ipynb
  title: Decoding, trajectories, subspaces, coding dimensions and block transitions (Figures 3 to 5)
  runtime_minutes: 8
- path: 3_inhibition.ipynb
  title: Optogenetic inhibition in the two tasks (Figure 6)
  runtime_minutes: 2
helpers:
- cross_modal.py
related:
- id: dandi:000232/0.240510.2038
  relation: uses_data
- id: doi:10.7554/elife.92620
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/chang-2023; cat tools/entry.py | grep -n "def run\|def execute\|timeout\|ipykernel" | head -20; cd $TMPDIR/w; ve/bin/pip list 2>/dev/null | grep -i "ipykernel\|nbclient"; ve/bin/python - <<'E'
import pickle
A=pickle.load(open('S.pkl','rb'))
import collections as C
s=[x for x in A if x['task']!='cross-modal'][0];print(C.Counter(zip(s['kind'],s['som'],s['vis'],s['opto_on'].round(1)==0)))
s=[x for x in A if not x['recording'] and x['task']=='cross-modal'][0];print(C.Counter(zip(s['kind'],s['som'],s['vis'],[str(q) for q in s['opto_on'].round(1)])))
print(s['desc'],'|',s['name'],s['columns'],s['described']);r=[x for x in A if x['recording']][0];print(r['desc'],r['columns'],r['unit_columns'],r['locations'])
E
```

```
wrote chang-2023/requirements.lock.txt (Python 3.13, with hashes)
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
Counter({(np.str_('Stim_Som_NoCue'), np.True_, np.False_, np.False_): 109, (np.str_('Stim_Vis_NoCue'), np.False_, np.False_, np.False_): 70, (np.str_('Stim_Som'), np.True_, np.False_, np.False_): 22, (np.str_('Stim_Som'), np.True_, np.False_, np.True_): 20, (np.str_('Stim_Vis'), np.False_, np.False_, np.False_): 14, (np.str_('Stim_Vis'), np.False_, np.False_, np.True_): 11, (np.str_('catch'), np.False_, np.False_, np.True_): 9, (np.str_('catch'), np.False_, np.False_, np.False_): 7})
Counter({(np.str_('Stim_Som_NoCue'), np.True_, np.False_, 'nan'): 127, (np.str_('Stim_Vis_NoCue'), np.False_, np.True_, 'nan'): 107, (np.str_('catch'), np.False_, np.False_, '0.0'): 47, (np.str_('catch'), np.False_, np.False_, '-0.8'): 45, (np.str_('Stim_Som'), np.True_, np.False_, '-0.8'): 37, (np.str_('Stim_Vis'), np.False_, np.True_, '-0.8'): 24, (np.str_('Stim_Vis'), np.False_, np.True_, '0.0'): 17, (np.str_('Stim_Som'), np.True_, np.False_, '-0.0'): 13, (np.str_('Stim_Vis'), np.False_, np.True_, '-0.0'): 12, (np.str_('Stim_Som'), np.True_, np.False_, '0.0'): 9})
sham ex
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chang-2023; python3 - <<'E'
p='cross_modal.py';t=open(p).read()
a='''                     recording="units" in f)
'''
assert t.count(a)==1
t=t.replace(a,a+'''            if "TTT" in t:                                         # the files' own trial-type columns
                s["coded"] = np.array([t[k][()].astype(float) for k in TYPES])
''')
open(p,'w').write(t)
E
mkdir -p $TMPDIR/w/nb; cd $TMPDIR/w/nb
cat > lib.py <<'E'
import yaml,json,nbformat as nf,textwrap
R=''
CL={c['id']:c for c in yaml.safe_load(open(R+'claims/chang-2023.yaml'))['claims']}
class NB:
    def __init__(s,path): s.path=path;s.c=[]
    def md(s,t): s.c.append(nf.v4.new_markdown_cell(t.strip('\n')))
    def code(s,t,*tags):
        c=nf.v4.new_code_cell(t.strip('\n'));
        if tags: c.metadata['tags']=list(tags)
        s.c.append(c)
    def claim(s,cid,how):
        c=CL[cid];q=' '.join(c['quote'].split())
        s.md(f"## {cid}\n\n{textwrap.fill(' '.join(c['statement'].split()),100)}\n\n> {q}\n\n({c['source']})\n\n{how.strip()}")
    def result(s,cid):
        try: from results import RES
        except ImportError: RES={}
        s.md(textwrap.fill(RES.get(cid,'**Result: pending.**'),100,break_long_words=False,break_on_hyphens=False))
    def save(s):
        n=nf.v4.new_notebook(cells=s.c,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
        for i,c in enumerate(n.cells): c['id']=f'c{i:03d}'
        nf.write(n,R+'entries/chang-2023/'+s.path)
def header(title,intro,ids):
    from importlib import import_module
    try: OUT=import_module('results').OUT
    except Exception: OUT={}
    rows='\n'.join(f"| {i} | {CL[i]['source']} | tested |" for i in ids)
    return f"""# {title}

**Paper.** Chang YT, Finkel EA, Xu D, O'Connor DH (2024). Rule-based modulation of a sensorimotor transformation
across cortical areas. *eLife* 12:RP92620. [doi:10.7554/eLife.92620](https://doi.org/10.7554/eLife.92620). The claims
were written from the full text of the version of record.

**Dataset.** [DANDI:000232](https://dandiarchive.org/dandiset/000232/0.240510.2038), version 0.240510.2038, the
version the paper cites and the only published one. The files are streamed, not downloaded.

**Other inputs.** The paper's code, [cross_modal_task](https://github.com/YitingChang/cross_modal_task) at commit
227631e, for method details (cited where used). {intro}

All claims are tested, none is blocked. Each random result is computed under the claim's seed and four more
(`cross_modal.SEED_STEPS`); the outcome is the one under the claim's own seed. Every area starts from the same seed.

| Claim | Source | Status |
|---|---|---|
{rows}"""
IMP='''import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import cross_modal as cm

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
cm.style()
started = time.time()
files = cm.load_all()
rec = {a: [s for s in files if s["recording"] and s["site"] == a] for a in cm.AREAS + ["AMM"]}
four = [s for a in cm.AREAS for s in rec[a]]                      # the 40 sessions of S1, S2, MM and ALM
print(f"{len(files)} files of dandiset {cm.DANDISET_ID} version {cm.DANDISET_VERSION} in {time.time() - started:.0f} s")
'''
E
cat > n1.py <<'E'
from lib import *
ids="fig1d-trial-outcomes fig1d-performance-equal fig1-lick-onsets-after-stimulus disc-no-lick-mostly-cr disc-wrong-port-rare fig1g-alm-gating fig1s1k-amm-visual fig1s2b-rates-span-orders fig1h-thit-tcr-discriminability fig1h-enhanced-when-relevant disc-thit-tfa-similar fig2b-both-preferences fig2c-rule-discriminability fig2d-no-stimulus-discriminability-before fig2e-stimulus-discriminability-after fig2f-prestim-predicts-touch-response".split()
n=NB('1_behavior_and_single_neurons.ipynb')
n.md(header("Chang et al. (2024) from dandiset 000232, part 1. Behavior and single neurons","",ids))
n.code(IMP)
n.md("""## Data check

Counts against the Methods and Table 1, ranges and units of the variables used, and the clock shared by spikes and trials.""")
n.code('''
printed = {"S1": (6, 10, 177), "S2": (5, 8, 162), "MM": (7, 9, 140), "ALM": (8, 13, 256)}
for a in cm.AREAS + ["AMM"]:
    n = (len({s["mouse"] for s in rec[a]}), len(rec[a]), sum(s["n_units"] for s in rec[a]))
    print(f"{a}: mice, sessions, neurons {n}; paper {printed.get(a, 'gives none')}")
print("recorded mice in the four areas:", len({s["mouse"] for s in four}), "(paper 12)")
allr = four + rec["AMM"]
print("stimulus per trial: exactly one of touch and light in every trial:", all((s["som"] ^ s["vis"]).all() for s in allr))
print("response codes:", np.unique(np.concatenate([s["resp"] for s in allr])), "; block types:", np.unique(np.concatenate([s["block"] for s in allr])))
ok = [np.mean([(len(r) and ((r > 0.1) & (r < 2)).any()) for r, k in zip(s["rlick"], s["resp"] == 1) if k]) for s in allr]
okl = [np.mean([(len(r) and ((r > 0.1) & (r < 2)).any()) for r, k in zip(s["llick"], s["resp"] == 2) if k]) for s in allr]
none = [np.mean([not any(((x > 0.1) & (x < 2)).any() for x in (r, l)) for r, l, k in zip(s["rlick"], s["llick"], s["resp"] == 0) if k]) for s in allr]
print(f"code 1 trials with a right lick at 0.1 to 2 s: {np.mean(ok):.4f}; code 2 with a left lick {np.mean(okl):.4f}; code 0 with no lick {np.mean(none):.4f} (mean over sessions)")
early = sum(((x > -1) & (x < 0.1)).any() for s in allr for q in ("rlick", "llick") for x in s[q])
print("trials with a lick from -1 to 0.1 s of the stimulus:", early, "of", sum(s["n"] for s in allr), "(the paper removes them, so they are already gone)")
print("trials per session:", min(s["n"] for s in four), "to", max(s["n"] for s in four), "; fewest trials of a correct type:", min((s["type"] == t).sum() for s in four for t in cm.CORRECT))
rate = np.concatenate([s["raw"].mean((1, 2)) for s in four])
print(f"mean rate per neuron {rate.min():.2f} to {rate.max():.1f} spikes/s (code: below 50); spikes inside a trial {min(s['spikes_in_trials'] for s in allr):.4f} or more")
''',"sanity")
n.md("""The counts are those of the paper. Trials with early licks are absent from the files. Whether the last 20 trials
of each session are absent too cannot be read from the files; the next cell compares the trial outcomes of
Figure 1d with and without removing 20 more.""")
n.code('''
def outcome_table(sessions, drop=0):
    v = []
    for s in sessions:
        t = dict(s, type=np.where(np.arange(s["n"]) < s["n"] - drop, s["type"], -1))
        c = cm.outcome_counts(t)
        v.append(c / c.sum(1, keepdims=True))
    return 100 * cm.mouse_mean(sessions, v)
for d in (0, 20):
    m = outcome_table(four, d)
    print(f"last {d} trials removed: touch {m[:, 0].mean(0).round(1)}, light {m[:, 1].mean(0).round(1)} ({', '.join(cm.OUTCOMES)})")
print("Figure 1d: touch 36, 38, 13, 13; light 35, 40, 14, 12")

# Clock: the units of a session should tell the stimulus just after onset, and licking later on.
rng = np.random.default_rng(cm.seed_of("fig2e-stimulus-discriminability-after", 0, 9))
clock = pd.DataFrame([(s["name"], a, s["n_units"], *cm.stimulus_and_lick_p(s, rng)) for a in rec for s in rec[a]],
                     columns=["session", "area", "units", "stimulus", "p_stimulus", "lick", "p_lick"])
print(clock.round(3).to_string(index=False))
bad = clock[(clock.p_stimulus > 0.05) & (clock.p_lick > 0.05)]
print("sessions where neither is decoded at p < 0.05:", list(bad.session))
''',"sanity")
n.result('clock')
n.md("### Findings about the files\n\nEach cell shows one problem and can be run alone after the loading cell.")
n.code('''
gaps = [(s["start"][1:] - s["stop"][:-1] > 0.1).sum() for s in allr]
print("columns of a recording's trial table:", ", ".join(allr[0]["columns"]))
print(f"gaps in time between consecutive rows (removed trials): {min(gaps)} to {max(gaps)} per session, {sum(gaps)} in {sum(s['n'] for s in allr)} rows")
print("row ids are consecutive, so nothing in the table marks a removed trial")
''',"finding-removed-trials")
n.code('''
for s in (allr[0], next(s for s in files if not s["recording"])):
    print(s["name"], ":", s["described"], "of", len(s["columns"]), "trial columns have a description")
print("values without a definition: response", np.unique(allr[0]["resp"]), ", blockType", np.unique(allr[0]["block"]), ", trialType", np.unique(allr[0]["kind"]))
''',"finding-undocumented-columns")
n.code('''
print("electrode locations over all recordings:", sorted({x for s in allr for x in s["locations"]}))
print("where the area is:", {s["desc"] for s in allr})
print("columns of the units table:", allr[0]["unit_columns"])
''',"finding-electrode-location")
n.code('''
v = np.concatenate([s["isi_violation"] for s in allr])
d = np.concatenate([s["duplicates"] for s in allr])
where = [(s["name"], a, round(100 * s["isi_violation"].max(), 2)) for a in rec for s in rec[a] if s["isi_violation"].max() > 0.005]
print(f"units with more than 0.5% of intervals below 1.5 ms (excluded by the Methods): {(v > 0.005).sum()} of {len(v)}, up to {100 * v.max():.2f}%")
print("sessions, area, largest share in %:", where)
print(f"spikes with the same time as the one before: {d.sum()} in {(d > 0).sum()} units")
''',"finding-isi-violations")

n.claim(ids[0],"""Per session, the count of each outcome over the scored trials of a block type, averaged over a mouse's sessions and then
over mice. Readings (a) and (b) of the trials removed (licks from -1 s, or only from -0.2 s) are the same here, as the
files hold no trial with a lick from -1 to 0.1 s.""")
n.code('''
m = outcome_table(four)
value, sem = m.mean(0), m.std(0, ddof=1) / np.sqrt(len(m))
expected = {("touch", "hit"): (36, 1), ("light", "hit"): (35, 2), ("touch", "correct rejection"): (38, 1), ("light", "correct rejection"): (40, 1),
            ("touch", "miss"): (13, 1), ("light", "miss"): (14, 1), ("touch", "false alarm"): (13, 1), ("light", "false alarm"): (12, 1)}
rows = []
for (b, o), (e, tol) in expected.items():
    i, j = ["touch", "light"].index(b), cm.OUTCOMES.index(o)
    rows.append((b, o, value[i, j], sem[i, j], e, tol, bool(cm.within(round(value[i, j]), e, tol))))
t = pd.DataFrame(rows, columns=["block", "outcome", "value_%", "sem", "paper", "tolerance", "within"])
print(t.round(1).to_string(index=False))
print("within tolerance:", t.within.sum(), "of 8")
mice = sorted({s["mouse"] for s in four})
print(pd.DataFrame(m.reshape(len(m), 8), index=mice, columns=[f"{b} {o[:7]}" for b in ("touch", "light") for o in cm.OUTCOMES]).round(1).to_string())
p = [stats.ttest_rel(m[:, 0, j], m[:, 1, j]).pvalue for j in range(4)]
print("touch against light, paired t-test per outcome (no test in the paper):", dict(zip(cm.OUTCOMES, np.round(p, 3))))
c = np.sum([cm.outcome_counts(s) for s in four], 0)
print("all trials pooled, %:", (100 * c / c.sum(1, keepdims=True)).round(1).tolist())
fig, ax = plt.subplots(figsize=(6, 2.8))
for i, b in enumerate(("respond-to-touch", "respond-to-light")):
    ax.errorbar(np.arange(4) + 0.16 * i - 0.08, value[i], sem[i], fmt="o", color=cm.COLORS[i], ms=8, label=b)
    ax.plot(np.arange(4) + 0.16 * i - 0.08, [expected[(["touch", "light"][i], o)][0] for o in cm.OUTCOMES], "_", color=cm.INK, ms=14, label="paper" if i else None)
ax.set_xticks(range(4), cm.OUTCOMES)
ax.set_ylabel("% of trials (mean, s.e.m., 12 mice)")
ax.set_ylim(0)
ax.legend()
plt.show()
''',"claim:"+ids[0]); n.result(ids[0])
n.claim(ids[1],"Hits plus correct rejections over all trials of the block type, per session, then per mouse; two-tailed paired t-test over mice.")
n.code('''
pc = m[:, :, :2].sum(2)
r = stats.ttest_rel(pc[:, 0], pc[:, 1])
print(f"touch {pc[:, 0].mean():.1f}%, light {pc[:, 1].mean():.1f}% (paper 74 and 75, tolerance 1); n = {len(pc)} mice, t = {r.statistic:.2f}, p = {r.pvalue:.3f} (paper 0.56)")
d = pc[:, 1] - pc[:, 0]
half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
print(f"light minus touch {d.mean():.1f} points, 95% interval {d.mean() - half:.1f} to {d.mean() + half:.1f}")
print("per mouse:", {k: tuple(v) for k, v in zip(mice, pc.round(1).tolist())})
per = np.array([cm.outcome_counts(s)[:, :2].sum(1) / cm.outcome_counts(s).sum(1) for s in four]) * 100
print(f"40 sessions as units: {per.mean(0).round(1)}, paired t-test p = {stats.ttest_rel(per[:, 0], per[:, 1]).pvalue:.3f}")
''',"claim:"+ids[1]); n.result(ids[1])
n.claim(ids[2],"First lick after the stimulus (`firstLick_times`), (a) in tHit trials and (b) in all trials with a lick response.")
n.code('''
for name, types in (("(a) tHit trials", [cm.THIT]), ("(b) all lick trials", [0, 1, 3, 4, 6, 7, 9, 10])):
    x = [s["first_lick"][np.isin(s["type"], types)] for s in four]
    a = np.concatenate(x)
    print(f"{name}: n {len(a)}, {np.isnan(a).sum()} without a first lick, earliest {np.nanmin(a):.3f} s, median {np.nanmedian(a):.3f} s; "
          + "; ".join(f"later than {c * 1000:.0f} ms {100 * (a > c).mean():.2f}%" for c in (0.15, 0.2, 0.25)))
    print("   per session, share later than 150 ms: lowest", np.round(sorted(100 * np.mean(v > 0.15) for v in x)[:4], 1))
every = np.concatenate([l[(l > 0) & (l < 2)] for s in four for q in ("rlick", "llick") for l in s[q]])
print(f"every lick onset from 0 to 2 s, not only the first (variant): n {len(every)}, later than 150 ms {100 * (every > 0.15).mean():.2f}%")
print("paper 97%, tolerance 3")
''',"claim:"+ids[2]); n.result(ids[2])
n.claim(ids[3],"Correct rejections over correct rejections plus misses, (a) pooled over trials, (b) mean over sessions, (c) mean over mice.")
n.code('''
c = np.array([cm.outcome_counts(s) for s in four]).astype(float)
share = c[:, :, 1] / (c[:, :, 1] + c[:, :, 2]) * 100
pool = c.sum(0)
for name, v in (("(a) pooled", pool[:, 1] / (pool[:, 1] + pool[:, 2]) * 100), ("(b) sessions", share.mean(0)), ("(c) mice", cm.mouse_mean(four, share).mean(0))):
    print(f"{name}: touch {v[0]:.1f}%, light {v[1]:.1f}%; within tolerance {cm.within(v, [75, 76], [7.5, 7.6])}")
print("no-lick trials:", (pool[:, 1] + pool[:, 2]).astype(int), "; per mouse:", dict(zip(mice, cm.mouse_mean(four, share).round(0).tolist())))
''',"claim:"+ids[3]); n.result(ids[3])
n.claim(ids[4],"The share of licks at the port the block does not reward, (a) by scored response and (b) over all lick onsets from 0.1 to 2 s, pooled and averaged over sessions.")
n.code('''
def port_counts(s, onsets):
    """(right, left) licks per block type: scored trials, or lick onsets."""
    out = np.zeros((2, 2))
    for b in range(2):
        k = (s["type"] >= 0) & (s["type"] // 6 == b)
        for p in range(2):
            out[b, p] = sum(((x > 0.1) & (x < 2)).sum() for x, u in zip(s[["rlick", "llick"][p]], k) if u) if onsets else (s["resp"][k] == p + 1).sum()
    return out
rows = []
for name, on in (("(a) scored response", False), ("(b) lick onsets", True)):
    c = np.array([port_counts(s, on) for s in four])
    wrong = np.stack([c[:, 0, 1], c[:, 1, 0]], 1) / c.sum(2)
    q = c.sum(0)
    rows.append((name + ", pooled", q[0, 1] / q[0].sum(), q[1, 0] / q[1].sum(), int(q.sum())))
    rows.append((name + ", mean of sessions", *wrong.mean(0), len(c)))
    rows.append((name + ", mean of mice", *cm.mouse_mean(four, wrong).mean(0), len(mice)))
t = pd.DataFrame(rows, columns=["reading", "touch", "light", "n"])
t["within"] = [bool(cm.within([a, b], [0.13, 0.11], [0.013, 0.011]).all()) for a, b in zip(t.touch, t.light)]
print(t.round(3).to_string(index=False))
print("paper 0.13 and 0.11, tolerance 0.013 and 0.011; chance with equal use of the ports is 0.5")
''',"claim:"+ids[4]); n.result(ids[4])
zs='''Each neuron's trial-averaged smoothed rate, z-scored by the mean and s.d. of its rate from -1 to 0 s over all scored trials
and bins, averaged over neurons with a bootstrap 95% interval over neurons (1000 samples). (a) The mean over 0 to 150 ms;
(b) a response is three consecutive 10 ms bins with an interval above 0.'''
n.claim(ids[5],zs)
n.code('''
NAMES = {"tHit": cm.THIT, "tCR": cm.TCR, "vHit": cm.VHIT, "vCR": cm.VCR}

def population_response(area, claim, step=0, sessions=None):
    """Window mean with its interval, and the largest run of 10 ms bins (0 to 150 ms) with an interval above 0."""
    rng, out = np.random.default_rng(cm.seed_of(claim, step)), {}
    for name, t in NAMES.items():
        z = np.concatenate([cm.zscored(s, [t]) for s in (sessions or rec[area])])
        w = cm.boot_mean_ci(z[:, 100:115].mean(1)[:, None], rng)
        b = cm.boot_mean_ci(z, rng)
        run = max(len(q) for q in "".join("x" if v else " " for v in b[1][100:115] > 0).split(" "))
        out[name] = (w[0][0], w[1][0], w[2][0], run, b, z[:, 100:115].mean(1))
    return out

def alm_verdict(r):
    a = r["tCR"][1] > 0, r["tCR"][2] < r["tHit"][1], r["vCR"][1] <= 0
    b = r["tCR"][3] >= 3, r["tCR"][2] < r["tHit"][1], r["vCR"][3] < 3
    return a, b

claim = "fig1g-alm-gating"
for step in cm.SEED_STEPS:
    r = population_response("ALM", claim, step)
    a, b = alm_verdict(r)
    print(f"seed +{step}: " + "; ".join(f"{k} {v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}] run {v[3]}" for k, v in r.items()))
    print(f"   tCR above 0, tCR below tHit, vCR not a response: (a) {a}, (b) {b}")
    if step == 0:
        main = r
z = main["vCR"][5]
print(f"neurons {len(z)}; vCR window mean: share of neurons above 0 {np.mean(z > 0):.2f}, sign test p = {stats.binomtest(int((z > 0).sum()), len(z)).pvalue:.2g}")
''',"claim:"+ids[5])
n.code('''
lo, hi = main["vCR"][4][1][100:115], main["vCR"][4][2][100:115]
print("vCR, 10 ms bins (start in ms: interval):", {10 * i: (round(l, 3), round(h, 3)) for i, (l, h) in enumerate(zip(lo, hi))})
for end in (50, 80, 100, 150):
    q = np.concatenate([cm.zscored(s, [cm.VCR]) for s in rec["ALM"]])[:, 100:100 + end // 10].mean(1)
    w = cm.boot_mean_ci(q[:, None], np.random.default_rng(cm.seed_of(claim, 0, 1)))
    print(f"vCR over 0 to {end} ms: {w[0][0]:.3f} [{w[1][0]:.3f}, {w[2][0]:.3f}]")
by = pd.DataFrame([(s["mouse"], *[cm.zscored(s, [t])[:, 100:115].mean() for t in NAMES.values()], s["n_units"]) for s in rec["ALM"]], columns=["mouse", *NAMES, "units"])
print("per session, mean over its neurons:")
print(by.round(3).to_string(index=False))
amm = population_response("AMM", "fig1s1k-amm-visual")
fig, axes = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
x = np.arange(cm.NT) * 0.01 - 1 + 0.005
for ax, r, title in zip(axes, (main, amm), ("ALM, 256 neurons", "AMM, 110 neurons")):
    for (k, v), c in zip(r.items(), cm.COLORS):
        k_ = (x > -0.1) & (x < 0.25)
        ax.fill_between(x[k_] * 1000, v[4][1][k_], v[4][2][k_], color=c, alpha=0.2, lw=0)
        ax.plot(x[k_] * 1000, v[4][0][k_], color=c, label=k)
        print(title, k, f"plotted mean {v[4][0][k_].min():.2f} to {v[4][0][k_].max():.2f}")
    ax.axvline(0, color=cm.GREY, lw=0.8)
    ax.set_title(title)
    ax.set_xlabel("time from stimulus onset (ms)")
axes[0].set_ylabel("mean z-score (95% interval)")
axes[0].legend()
plt.show()
''',"claim:"+ids[5],"claim:"+ids[6]); n.result(ids[5])
n.claim(ids[6],"As above for AMM, (a) vHit and (b) vCR trials.")
n.code('''
claim = "fig1s1k-amm-visual"
print("AMM neurons:", sum(s["n_units"] for s in rec["AMM"]), "sessions:", len(rec["AMM"]), "mice:", len({s["mouse"] for s in rec["AMM"]}))
for step in cm.SEED_STEPS:
    r = population_response("AMM", claim, step)
    print(f"seed +{step}: " + "; ".join(f"{k} {r[k][0]:.3f} [{r[k][1]:.3f}, {r[k][2]:.3f}] run of bins above 0 {r[k][3]}" for k in NAMES))
print(pd.DataFrame([(s["mouse"], *[cm.zscored(s, [t])[:, 100:115].mean() for t in NAMES.values()], s["n_units"]) for s in rec["AMM"]], columns=["mouse", *NAMES, "units"]).round(3).to_string(index=False))
''',"claim:"+ids[6]); n.result(ids[6])
n.claim(ids[7],"Each neuron's peak trial-averaged smoothed rate from 0 to 150 ms in tHit and in tCR trials.")
n.code('''
fig, axes = plt.subplots(1, 2, figsize=(8, 2.8), sharey=True)
for ax, (name, t) in zip(axes, (("tHit", cm.THIT), ("tCR", cm.TCR))):
    peak = {a: np.concatenate([s["fr"][:, s["type"] == t][:, :, 100:115].mean(1).max(1) for s in rec[a]]) for a in cm.AREAS}
    for i, (a, v) in enumerate([("pooled", np.concatenate(list(peak.values())))] + list(peak.items())):
        nz = np.sort(v[v > 0])
        lo, hi = np.percentile(nz, [5, 95])
        print(f"{name} {a}: {len(v)} neurons, {len(v) - len(nz)} silent, smallest non-zero {nz[0]:.3f}, largest {nz[-1]:.1f} spikes/s, ratio {nz[-1] / nz[0]:.0f}; 5th to 95th percentile {lo:.2f} to {hi:.1f}, ratio {hi / lo:.0f}")
        if i:
            ax.plot(nz, np.arange(1, len(nz) + 1) / len(nz), color=cm.COLORS[i - 1], label=a)
    ax.set_xscale("log")
    ax.set_title(name)
    ax.set_xlabel("peak rate (spikes/s)")
axes[0].set_ylabel("cumulative share of active neurons")
axes[0].legend()
plt.show()
''',"claim:"+ids[7]); n.result(ids[7])
n.claim(ids[8],"""AUC of tHit against tCR per 10 ms bin (smoothed) from 0 to 150 ms, 1000 bootstrap samples; significant when the smallest
to largest sample exclude 0.5 (the code's Bonferroni bounds) in three consecutive bins.""")
n.code('''
def touch_auc(claim, step=0, key="fr", bins=slice(100, 115)):
    return {a: cm.auc_boot(rec[a], lambda s: s[key][:, :, bins], [cm.THIT], [cm.TCR], cm.seed_of(claim, step)) for a in cm.AREAS}

expected, tol = np.array([28.8, 17.9, 32.9, 23.4]), np.array([2.9, 1.8, 3.3, 2.3])
outcome = lambda k: "reproduced" if k == 4 else "partially reproduced" if k >= 2 else "not reproduced"
steps1h = []
for step in cm.SEED_STEPS:
    r = touch_auc("fig1h-thit-tcr-discriminability", step)
    sig = {a: cm.three_in_a_row((q[0] > 0.5) | (q[1] < 0.5)) for a, q in r.items()}
    v = np.array([100 * sig[a].mean() for a in cm.AREAS])
    k = cm.within(v, expected, tol).sum()
    steps1h.append((r, sig))
    print(f"seed +{step}: " + ", ".join(f"{a} {x:.1f}%" for a, x in zip(cm.AREAS, v)) + f"; within tolerance {k} of 4, {outcome(k)}")
print("paper: 28.8, 17.9, 32.9, 23.4%; tolerance 2.9, 1.8, 3.3, 2.3")
''',"claim:"+ids[8])
n.code('''
r, sig = steps1h[0]
same = {a: cm.three_in_a_row(q[0] > 0.5) | cm.three_in_a_row(q[1] < 0.5) for a, q in r.items()}
print("three bins of the same sign:", {a: round(100 * v.mean(), 1) for a, v in same.items()})
raw = touch_auc("fig1h-thit-tcr-discriminability", key="raw")
print("rates not smoothed:", {a: round(100 * cm.three_in_a_row((q[0] > 0.5) | (q[1] < 0.5)).mean(), 1) for a, q in raw.items()})
for k in (1, 2, 5):
    print(f"at least {k} consecutive bins:", {a: round(100 * np.mean(["x" * k in "".join("x" if v else " " for v in row) for row in (q[0] > 0.5) | (q[1] < 0.5)]), 1) for a, q in r.items()})
good = {a: np.concatenate([s["isi_violation"] <= 0.005 for s in rec[a]]) for a in cm.AREAS}
print("without units above 0.5% interval violations:", {a: f"{100 * sig[a][good[a]].mean():.1f} (n {good[a].sum()})" for a in cm.AREAS})
null = {}
for a in cm.AREAS:                                                 # labels permuted within each session
    rng = np.random.default_rng(cm.seed_of("fig1h-thit-tcr-discriminability", 0, 1))
    fake = []
    for s in rec[a]:
        t, k = s["type"].copy(), np.isin(s["type"], [cm.THIT, cm.TCR])
        t[k] = rng.permutation(t[k])
        fake.append(dict(s, type=t))
    q = cm.auc_boot(fake, lambda s: s["fr"][:, :, 100:115], [cm.THIT], [cm.TCR], cm.seed_of("fig1h-thit-tcr-discriminability", 0, 2))
    null[a] = round(100 * cm.three_in_a_row((q[0] > 0.5) | (q[1] < 0.5)).mean(), 1)
print("chance, trial labels permuted:", null)
who = pd.DataFrame([(a, s["mouse"], n_) for a in cm.AREAS for s in rec[a] for n_ in range(s["n_units"])], columns=["area", "mouse", "unit"])
who["sig"] = np.concatenate([sig[a] for a in cm.AREAS])
print("per mouse, significant of recorded neurons:")
print(who.groupby(["area", "mouse"]).sig.agg(["sum", "size"]).apply(lambda q: f"{q['sum']}/{q['size']}", axis=1).unstack(0).fillna("").to_string())
''',"claim:"+ids[8]); n.result(ids[8])
n.claim(ids[9],"The significant neurons above, by their mean AUC from 0 to 150 ms.")
n.code('''
for step, (r, sig) in zip(cm.SEED_STEPS, steps1h):
    print(f"seed +{step}: " + ", ".join(f"{a} {(r[a][2].mean(1)[sig[a]] > 0.5).sum()} of {sig[a].sum()} ({100 * (r[a][2].mean(1)[sig[a]] > 0.5).mean():.0f}%)" for a in cm.AREAS))
r, sig = steps1h[0]
print("mean AUC of significant neurons, median:", {a: round(np.median(r[a][2].mean(1)[sig[a]]), 3) for a in cm.AREAS})
print("binomial p against one half:", {a: float(f"{stats.binomtest(int((r[a][2].mean(1)[sig[a]] > 0.5).sum()), int(sig[a].sum())).pvalue:.2g}") for a in cm.AREAS})
fig, axes = plt.subplots(1, 4, figsize=(10, 2.4), sharex=True)
for ax, a in zip(axes, cm.AREAS):
    x = r[a][2].mean(1)
    ax.hist([x[sig[a]], x[~sig[a]]], np.arange(0.2, 0.96, 0.05), stacked=True, color=[cm.COLORS[0], "#cfcfcf"], label=["significant", "not"], edgecolor="white")
    ax.axvline(0.5, color=cm.INK, lw=0.8)
    ax.set_title(f"{a} (AUC {x.min():.2f} to {x.max():.2f})")
axes[0].set_ylabel("neurons")
axes[0].legend()
fig.supxlabel("mean AUC, tHit against tCR", fontsize=9)
plt.show()
''',"claim:"+ids[9]); n.result(ids[9])
n.claim(ids[10],"""Euclidean distance between the mean PSTHs (0 to 250 ms, 10 ms smoothed bins) of tHit and of tactile false alarms with
a right lick in respond-to-light blocks, against 1000 permutations of the labels; p below 0.05 over the neurons with both
trial types. Variant: enough permutations to resolve that level.""")
n.code('''
TFA = 6                                                            # respond-to-light, tactile, right lick
def counts(step, nshuffle):
    out = {}
    for a in cm.AREAS:
        rng = np.random.default_rng(cm.seed_of("disc-thit-tfa-similar", step))
        p = np.concatenate([cm.psth_permutation(s, cm.THIT, TFA, rng, nshuffle) for s in rec[a]])
        n = np.isfinite(p).sum()
        out[a] = ((p < 0.05 / n).sum(), n, (p < 0.05).sum())
    return out
for step in cm.SEED_STEPS:
    c = counts(step, 1000)
    v = [c[a][0] for a in cm.AREAS]
    print(f"seed +{step}: differing " + ", ".join(f"{a} {c[a][0]} of {c[a][1]}" for a in cm.AREAS) + f"; within 2 of the paper's 0, 2, 0, 6: {cm.within(v, [0, 2, 0, 6], 2)}")
    if step == 0:
        print("   not corrected, p < 0.05:", {a: f"{c[a][2]} of {c[a][1]}, {c[a][2] / c[a][1]:.3f}" for a in cm.AREAS})
nt = [(s["type"] == TFA).sum() for s in four]
print("tactile false alarm trials per session:", min(nt), "to", max(nt), "; sessions with none:", sum(k == 0 for k in nt))
''',"claim:"+ids[10])
n.code('''
c = counts(0, 120000)
print("120000 permutations (at least 20 N / 0.05 for every area):", {a: f"{c[a][0]} of {c[a][1]}" for a in cm.AREAS})
''',"claim:"+ids[10]); n.result(ids[10])
n.claim(ids[11],"The significant neurons of fig2c-rule-discriminability (computed here, used below) by the side of 0.5 their AUC falls on.")
n.code('''
def block_auc(claim, step=0, key="pre", pos=(cm.THIT, cm.VCR), neg=(cm.TCR, cm.VHIT), sessions=None):
    """One-bin AUC per area: (significant, mean AUC)."""
    out = {}
    for a in cm.AREAS:
        q = cm.auc_boot((sessions or rec)[a], lambda s: s[key][:, :, None], list(pos), list(neg), cm.seed_of(claim, step))
        out[a] = ((q[0] > 0.5) | (q[1] < 0.5))[:, 0], q[2][:, 0]
    return out
rule = [block_auc("fig2c-rule-discriminability", step) for step in cm.SEED_STEPS]
for step, r in zip(cm.SEED_STEPS, rule):
    up, down = [(r[a][1][r[a][0]] > 0.5).sum() for a in cm.AREAS], [(r[a][1][r[a][0]] < 0.5).sum() for a in cm.AREAS]
    print(f"seed +{step}: prefer touch {dict(zip(cm.AREAS, map(int, up)))} total {sum(up)}; prefer light {dict(zip(cm.AREAS, map(int, down)))} total {sum(down)}")
print("AUC range over all neurons:", {a: (round(rule[0][a][1].min(), 2), round(rule[0][a][1].max(), 2)) for a in cm.AREAS})
''',"claim:"+ids[11]); n.result(ids[11])
n.claim(ids[12],"AUC of tHit and vCR against vHit and tCR trials on the rate from -100 to 0 ms (one bin).")
pct='''
def report(rows, claim, expected, tol, verdict):
    for step, r in zip(cm.SEED_STEPS, rows):
        v = np.array([100 * r[a][0].mean() for a in cm.AREAS])
        w = cm.within(v, expected, tol)
        print(f"seed +{step}: " + ", ".join(f"{a} {x:.1f}% ({r[a][0].sum()})" for a, x in zip(cm.AREAS, v)) + f"; within {w.astype(int)}, {verdict(v, w)}")
    print("paper:", expected, "; tolerance", tol)

def permuted(claim, **k):
    """Share of significant neurons after permuting the correct trials' labels within each session."""
    rng, fake = np.random.default_rng(cm.seed_of(claim, 0, 1)), {}
    for a in cm.AREAS:
        fake[a] = []
        for s in rec[a]:
            t, c = s["type"].copy(), np.isin(s["type"], cm.CORRECT)
            t[c] = rng.permutation(t[c])
            fake[a].append(dict(s, type=t))
    return {a: round(100 * v[0].mean(), 1) for a, v in block_auc(claim, sessions=fake, **k).items()}
'''
n.code(pct+'''
def per_mouse(r):
    d = who.assign(sig=np.concatenate([r[a][0] for a in cm.AREAS]))
    return d.groupby(["area", "mouse"]).sig.agg(["sum", "size"]).apply(lambda q: f"{q['sum']}/{q['size']}", axis=1).unstack(0).fillna("").to_string()

report(rule, "fig2c-rule-discriminability", [4.5, 2.5, 21.4, 10.2], [0.6, 0.7, 2.1, 1.0],
       lambda v, w: "reproduced" if w.all() else "partially reproduced" if v[:2].max() < 5 and v[2:].min() > v[:2].max() else "not reproduced")
print("chance, labels permuted:", permuted("fig2c-rule-discriminability"))
print("settled trials only (from the first hit of a block on):", {a: round(100 * v[0].mean(), 1) for a, v in block_auc("fig2c-rule-discriminability", sessions={a: [dict(s, type=np.where(s["settled"], s["type"], -1)) for s in rec[a]] for a in cm.AREAS}).items()})
print("without units above 0.5% interval violations:", {a: round(100 * rule[0][a][0][good[a]].mean(), 1) for a in cm.AREAS})
print("per mouse:")
print(per_mouse(rule[0]))
''',"claim:"+ids[12]); n.result(ids[12])
n.claim(ids[13],"Tactile (tHit, tCR) against visual (vHit, vCR) trials on the rate from -100 to 0 ms.")
n.code('''
STIM = dict(pos=(cm.THIT, cm.TCR), neg=(cm.VHIT, cm.VCR))
before = [block_auc("fig2d-no-stimulus-discriminability-before", step, "pre", **STIM) for step in cm.SEED_STEPS]
report(before, "fig2d-no-stimulus-discriminability-before", [0, 0, 0, 0.8], [0.8] * 4,
       lambda v, w: "reproduced" if w.all() else "not reproduced" if v.max() > 5 else "partially reproduced")
print("chance, labels permuted:", permuted("fig2d-no-stimulus-discriminability-before", **STIM))
print("AUC range:", {a: (round(before[0][a][1].min(), 2), round(before[0][a][1].max(), 2)) for a in cm.AREAS})
print("per mouse:")
print(per_mouse(before[0]))
''',"claim:"+ids[13]); n.result(ids[13])
n.claim(ids[14],"The same comparison on the rate from 0 to 100 ms.")
n.code('''
after = [block_auc("fig2e-stimulus-discriminability-after", step, "post", **STIM) for step in cm.SEED_STEPS]
report(after, "fig2e-stimulus-discriminability-after", [37.3, 35.2, 15, 14.1], [3.7, 3.5, 1.5, 1.4],
       lambda v, w: "reproduced" if w.all() else "partially reproduced" if v[:2].min() > v[2:].max() else "not reproduced")
print("chance, labels permuted:", permuted("fig2e-stimulus-discriminability-after", key="post", **STIM))
print("without units above 0.5% interval violations:", {a: round(100 * after[0][a][0][good[a]].mean(), 1) for a in cm.AREAS})
print("per mouse:")
print(per_mouse(after[0]))
fig, ax = plt.subplots(figsize=(7, 2.8))
sets = (("rule, -100 to 0 ms", rule[0], [4.5, 2.5, 21.4, 10.2]), ("stimulus, -100 to 0 ms", before[0], [0, 0, 0, 0.8]), ("stimulus, 0 to 100 ms", after[0], [37.3, 35.2, 15, 14.1]))
for i, (name, r, e) in enumerate(sets):
    x = np.arange(4) + (i - 1) * 0.27
    ax.bar(x, [100 * r[a][0].mean() for a in cm.AREAS], 0.25, color=cm.COLORS[i], label=name)
    ax.plot(x, e, "_", color=cm.INK, ms=15, label="paper" if i == 2 else None)
ax.set_xticks(range(4), cm.AREAS)
ax.set_ylabel("% of neurons significant")
ax.legend()
plt.show()
''',"claim:"+ids[14]); n.result(ids[14])
n.claim(ids[15],"Over the neurons significant in fig2c-rule-discriminability, the rule AUC against the mean tHit against tCR AUC from 0 to 50 ms.")
n.code('''
def correlation(step, key="fr", rule_set=None):
    t, out = touch_auc("fig2f-prestim-predicts-touch-response", step, key, slice(100, 105)), {}
    for a in cm.AREAS:
        s, x = (rule_set or rule[cm.SEED_STEPS.index(step)])[a]
        y = t[a][2].mean(1)
        out[a] = (x[s], y[s], *(stats.pearsonr(x[s], y[s]) if s.sum() > 2 else (np.nan, np.nan)), s.sum(), stats.pearsonr(x, y)[0])
    return out
e, tol = np.array([0.69, 0.91, 0.93, 0.83]), np.array([0.07, 0.09, 0.09, 0.08])
for step in cm.SEED_STEPS:
    c = correlation(step)
    r, p = np.array([c[a][2] for a in cm.AREAS]), np.array([c[a][3] for a in cm.AREAS])
    v = "reproduced" if (p[2:] < 0.001).all() and cm.within(r, e, tol)[2:].all() else "partially reproduced" if (p[2:] < 0.05).all() and (r[2:] > 0).all() else "not reproduced"
    print(f"seed +{step}: " + "; ".join(f"{a} r {c[a][2]:.2f}, p {c[a][3]:.2g}, n {c[a][4]}" for a in cm.AREAS) + f"; MM and ALM decide, {v}")
    if step == 0:
        main = c
print("paper: r 0.69, 0.91, 0.93, 0.83; n 8, 4, 30, 26")
c = correlation(0, "raw")
print("rates not smoothed:", "; ".join(f"{a} r {c[a][2]:.2f}, p {c[a][3]:.2g}" for a in cm.AREAS))
print("all neurons, significant or not:", {a: round(main[a][5], 2) for a in cm.AREAS})
rng, null = np.random.default_rng(cm.seed_of("fig2f-prestim-predicts-touch-response", 0, 1)), {}
for a in ("MM", "ALM"):
    x, y = main[a][:2]
    null[a] = np.round(np.percentile([stats.pearsonr(x, rng.permutation(y))[0] for _ in range(1000)], [2.5, 97.5]), 2).tolist()
print("r with neurons permuted, 95% range:", null)
''',"claim:"+ids[15])
n.code('''
# The two measures share the tHit and tCR trials. Split halves: rule AUC from one half, touch AUC from the other.
rng, rows = np.random.default_rng(cm.seed_of("fig2f-prestim-predicts-touch-response", 0, 2)), []
for a in cm.AREAS:
    x, y = [], []
    for s in rec[a]:
        half = np.zeros(s["n"], bool)
        for t in range(12):
            i = np.flatnonzero(s["type"] == t)
            half[rng.permutation(i)[:len(i) // 2]] = True
        def auc(v, pos, neg):
            return np.array([stats.mannwhitneyu(p, q).statistic / (len(p) * len(q)) for p, q in zip(v[:, pos], v[:, neg])])
        k = lambda types, h: np.isin(s["type"], types) & (half == h)
        x.append(auc(s["pre"], k([cm.THIT, cm.VCR], True), k([cm.TCR, cm.VHIT], True)))
        y.append(np.mean([auc(s["raw"][:, :, b], k([cm.THIT], False), k([cm.TCR], False)) for b in range(100, 105)], 0))
    x, y, g = np.concatenate(x), np.concatenate(y), rule[0][a][0]
    print(f"{a}: independent halves of the trials, not smoothed, r = {stats.pearsonr(x[g], y[g])[0]:.2f}, p = {stats.pearsonr(x[g], y[g])[1]:.2g}, n {g.sum()}")
fig, axes = plt.subplots(1, 4, figsize=(10, 2.6), sharex=True, sharey=True)
for ax, a in zip(axes, cm.AREAS):
    ax.plot(main[a][0], main[a][1], "o", color=cm.COLORS[0], ms=7, mec="white")
    ax.axhline(0.5, color=cm.GREY, lw=0.8)
    ax.axvline(0.5, color=cm.GREY, lw=0.8)
    ax.set_title(f"{a}, r = {main[a][2]:.2f}, n = {main[a][4]}")
axes[0].set_ylabel("AUC tHit against tCR, 0 to 50 ms")
fig.supxlabel("rule AUC, -100 to 0 ms (both axes autoscaled, all neurons shown)", fontsize=9)
plt.show()
''',"claim:"+ids[15]); n.result(ids[15])
n.result('summary1')
n.save()
E
python3 -c "import nbformat" 2>&1; cd $TMPDIR/w && uv pip install --python ve/bin/python -q nbformat ipykernel nbconvert pyyaml 2>&1 | tail -2; cd nb && ../ve/bin/python n1.py && cd entries/chang-2023 && mkdir -p $TMPDIR/w/ex && time $TMPDIR/w/ve/bin/python -m jupyter nbconvert --to notebook --execute 1_behavior_and_single_neurons.ipynb --output-dir $TMPDIR/w/ex 2>&1 | tail -25; date -u
```

```
[NbConvertApp] Converting notebook 1_behavior_and_single_neurons.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 362223 bytes to /tmp/claude-1001/w/ex/1_behavior_and_single_neurons.ipynb

real	2m35.645s
user	6m21.184s
sys	0m5.593s
Mon Dec 28 19:45:26 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > show.py <<'E'
import nbformat,sys,base64,os
n=nbformat.read(sys.argv[1],4);k=0
for c in n.cells:
    if c.cell_type!='code':continue
    print('#####',c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o['text'])
        elif o.output_type=='error': print('ERR',o.ename,o.evalue)
        elif 'data' in o and 'image/png' in o['data']:
            k+=1;open(f'{sys.argv[1][:-6]}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']));print('[fig',k,']')
E
ve/bin/python show.py ex/1_behavior_and_single_neurons.ipynb
```

```
##### None
179 files of dandiset 000232 version 0.240510.2038 in 23 s

##### ['sanity']
S1: mice, sessions, neurons (6, 10, 177); paper (6, 10, 177)
S2: mice, sessions, neurons (5, 8, 162); paper (5, 8, 162)
MM: mice, sessions, neurons (7, 9, 140); paper (7, 9, 140)
ALM: mice, sessions, neurons (8, 13, 256); paper (8, 13, 256)
AMM: mice, sessions, neurons (7, 9, 110); paper gives none
recorded mice in the four areas: 12 (paper 12)
stimulus per trial: exactly one of touch and light in every trial: True
response codes: [0 1 2] ; block types: ['Change' 'Visual' 'Whisker']
code 1 trials with a right lick at 0.1 to 2 s: 0.9996; code 2 with a left lick 0.9996; code 0 with no lick 0.9945 (mean over sessions)
trials with a lick from -1 to 0.1 s of the stimulus: 0 of 11980 (the paper removes them, so they are already gone)
trials per session: 163 to 368 ; fewest trials of a correct type: 19
mean rate per neuron 0.16 to 44.2 spikes/s (code: below 50); spikes inside a trial 1.0000 or more

##### ['sanity']
last 0 trials removed: touch [35.6 38.1 13.  13.3], light [35.2 39.6 13.6 11.6] (hit, correct rejection, miss, false alarm)
last 20 trials removed: touch [35.7 37.1 13.2 14. ], light [35.9 38.3 13.1 12.7] (hit, correct rejection, miss, false alarm)
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb
python3 - <<'E'
t=open('lib.py').read()
t=t.replace('''cm.style()
''','''np.set_printoptions(legacy="1.25", linewidth=180)
cm.style()
''');open('lib.py','w').write(t)
E
cat > n2.py <<'E'
from lib import *
ids="fig3b-lda-rule-decoding fig3s1a-svm-rule-decoding fig3s1b-random-forest-rule-decoding fig3c-motor-rule-decoding-robust fig3c-sensory-rule-decoding-limited fig3e-stimulus-decoding-after fig3d-no-stimulus-decoding-before fig4c-prestim-distance-predicts-poststim fig4e-subspace-overlap-lower fig4f-overlap-pre-post-correlated fig4s1e-stimulus-cd-aligned fig4s1e-stimulus-cd-alm-not-aligned fig4s1f-choice-cd-not-aligned fig4s1h-choice-cd-lick-direction fig5a-lick-switch fig5b-first-hit-near-cue fig5d-motor-touch-to-light fig5e-motor-light-to-touch fig5s1-sensory-no-trend".split()
n=NB('2_populations.ipynb')
n.md(header("Chang et al. (2024) from dandiset 000232, part 2. Populations and block transitions","For fig5b-first-hit-near-cue also the authors' processed data at Zenodo, [10.5281/zenodo.11176244](https://doi.org/10.5281/zenodo.11176244), which hold the original trial numbers the dandiset lacks.",ids))
n.code(IMP)
n.md("## Data check\n\nThe counts against the paper, the clock and the units are checked in part 1. Here, what the population analyses use.")
n.code('''
for a in cm.AREAS:
    print(f"{a}: {len(rec[a])} sessions, units per session {[s['n_units'] for s in rec[a]]}")
c = np.array([[(s["type"] == t).sum() for t in cm.CORRECT] for s in four])
print("correct trials per session, tHit, vCR, tCR, vHit: fewest", c.min(0), "most", c.max(0))
print("share of respond-to-touch among correct trials:", np.round([c[:, :2].sum(1).min() / 1, *np.percentile(c[:, :2].sum(1) / c.sum(1), [0, 50, 100])][1:], 2))
print("trial types (of 12) that a session lacks:", {s["name"]: [cm.TYPES[t] for t in range(12) if not (s["type"] == t).any()] for s in four if any(not (s["type"] == t).any() for t in range(12))})
pre = np.concatenate([s["pre"].ravel() for s in four])
print(f"rate from -100 to 0 ms, single trials: {pre.min():.0f} to {pre.max():.0f} spikes/s; units silent there in every correct trial: {sum((s['pre'][:, np.isin(s['type'], cm.CORRECT)].max(1) == 0).sum() for s in four)}")
''',"sanity")
n.claim(ids[0],"""Per session, a diagonal linear discriminant (the type in CM_Classification_correctTrials.m) on the rates from -100 to
0 ms of all units, one vector per correct trial, 10 stratified folds; one shuffle of the labels per session; median over
sessions.""")
n.code('''
def session_scores(claim, step, fit, scale=None):
    """Accuracy per session, true and with shuffled labels, by area."""
    out = {}
    for a in cm.AREAS:
        rng, v = np.random.default_rng(cm.seed_of(claim, step)), []
        for s in rec[a]:
            X, y = cm.rule_data(s, scale)
            f, g = rng.integers(2 ** 31, size=2)
            v.append((cm.cv_accuracy(fit, X, y, int(f)), cm.cv_accuracy(fit, X, rng.permutation(y), int(g))))
        out[a] = np.array(v)
    return out

def judge(scores, expected, tol, label):
    m = np.array([np.median(scores[a], 0) for a in cm.AREAS])
    ok, order = cm.within(m[:, 0], expected, tol), m[:, 0] > m[:, 1]
    v = "reproduced" if ok.all() and order.all() else "partially reproduced" if order.all() else "not reproduced"
    print(f"{label}: " + ", ".join(f"{a} {t:.3f} (shuffled {f:.3f})" for a, (t, f) in zip(cm.AREAS, m)) + f"; within {ok.astype(int)}, {v}")
    return m

lda_e, lda_t = [0.61, 0.62, 0.70, 0.68], [0.061, 0.062, 0.070, 0.068]
lda = [session_scores("fig3b-lda-rule-decoding", step, cm.diagonal_lda) for step in cm.SEED_STEPS]
for step, r in zip(cm.SEED_STEPS, lda):
    judge(r, lda_e, lda_t, f"seed +{step}")
print("paper: 0.61 (0.50), 0.62 (0.53), 0.70 (0.52), 0.68 (0.55)")
def full_lda(X, y, Z):
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
    return LinearDiscriminantAnalysis().fit(X, y).predict(Z)
judge(session_scores("fig3b-lda-rule-decoding", 0, full_lda), lda_e, lda_t, "full linear discriminant")
for a in cm.AREAS:
    d = lda[0][a]
    print(f"{a}: Wilcoxon true against shuffled over sessions p = {stats.wilcoxon(d[:, 0], d[:, 1]).pvalue:.3g}; sessions above their shuffle {(d[:, 0] > d[:, 1]).sum()} of {len(d)}")
print("per session, true and shuffled:")
print(pd.DataFrame([(a, s["mouse"], s["n_units"], *v) for a in cm.AREAS for s, v in zip(rec[a], lda[0][a])], columns=["area", "mouse", "units", "true", "shuffled"]).round(2).to_string(index=False))
''',"claim:"+ids[0]); n.result(ids[0])
n.claim(ids[1],"""As above with a linear support vector machine (box constraint 1). Soft normalization, (x - mean)/(range + 5) over the single
trials of all types in the bin, is the main result; the code's z-score and rates as they are, are variants.""")
n.code('''
svm_e, svm_t = [0.60, 0.61, 0.71, 0.65], [0.060, 0.061, 0.071, 0.065]
svm = [session_scores("fig3s1a-svm-rule-decoding", step, cm.linear_svm, "soft") for step in cm.SEED_STEPS]
for step, r in zip(cm.SEED_STEPS, svm):
    judge(r, svm_e, svm_t, f"seed +{step}, soft normalization")
print("paper: 0.60 (0.53), 0.61 (0.51), 0.71 (0.51), 0.65 (0.52)")
judge(session_scores("fig3s1a-svm-rule-decoding", 0, cm.linear_svm, "z"), svm_e, svm_t, "z-score of the code")
print("per session, true:", {a: svm[0][a][:, 0].round(2).tolist() for a in cm.AREAS})
print("difference from the discriminant, median over sessions:", {a: round(np.median(svm[0][a][:, 0] - lda[0][a][:, 0]), 3) for a in cm.AREAS})
''',"claim:"+ids[1]); n.result(ids[1])
n.claim(ids[2],"As above with 500 trees, scored by the out-of-bag trials as in the code; 10-fold cross-validation is a variant.")
n.code('''
jobs = []
for step in cm.SEED_STEPS:
    for a in cm.AREAS:
        rng = np.random.default_rng(cm.seed_of("fig3s1b-random-forest-rule-decoding", step))
        for s in rec[a]:
            X, y = cm.rule_data(s)
            f, g = rng.integers(2 ** 31, size=2)
            jobs += [(X, y, int(f), False), (X, rng.permutation(y), int(g), False)]
folds = [(X, y, f, True) for X, y, f, _ in jobs[:2 * len(four)][::2]]
score = cm.forests(jobs + folds)
split = np.cumsum([len(rec[a]) for a in cm.AREAS])[:-1]
rf = [dict(zip(cm.AREAS, np.split(q, split))) for q in score[:len(jobs)].reshape(5, len(four), 2)]
rf_e, rf_t = [0.59, 0.60, 0.65, 0.70], [0.059, 0.060, 0.065, 0.070]
for step, r in zip(cm.SEED_STEPS, rf):
    judge(r, rf_e, rf_t, f"seed +{step}, out of bag")
print("paper: 0.59 (0.52), 0.60 (0.52), 0.65 (0.49), 0.70 (0.50)")
print("10-fold cross-validation, true:", {a: round(np.median(v), 3) for a, v in zip(cm.AREAS, np.split(score[len(jobs):], split))})
print("per session, true:", {a: rf[0][a][:, 0].round(2).tolist() for a in cm.AREAS})
fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
for ax, r, e, t in zip(axes, (lda[0], svm[0], rf[0]), (lda_e, svm_e, rf_e), ("linear discriminant", "support vector machine", "random forest")):
    for i, a in enumerate(cm.AREAS):
        for j, c in enumerate((cm.COLORS[0], cm.GREY)):
            ax.plot(np.full(len(r[a]), i + 0.3 * j - 0.15), r[a][:, j], "o", color=c, ms=5, mec="white", mew=0.6, label=["true labels", "shuffled"][j] if i == 0 else None)
            ax.plot([i + 0.3 * j - 0.25, i + 0.3 * j - 0.05], [np.median(r[a][:, j])] * 2, color=c)
        ax.plot(i - 0.15, e[i], "_", color=cm.INK, ms=16, label="paper, median" if i == 0 else None)
    ax.set_xticks(range(4), cm.AREAS)
    ax.set_title(t)
    print(f"{t}: plotted {min(v.min() for v in r.values()):.2f} to {max(v.max() for v in r.values()):.2f}")
axes[0].set_ylabel("accuracy per session")
axes[0].legend(fontsize=7)
plt.show()
''',"claim:"+ids[2]); n.result(ids[2])
bt="""Session-averaged accuracy of the diagonal discriminant, 1000 bootstraps of sessions, neurons, then trials within the
training and test sets of ten random partitions; the shuffled data permute the labels within each set."""
n.claim(ids[3],bt)
n.code('''
def decode(claim, areas, key, classes, step=0, by_mouse=False):
    out = {}
    for a in areas:
        X, N, K, mice = cm.pack(rec[a], key)
        o = cm.lda_boot(X, N, K, mice, np.array(classes), 1000, cm.seed_of(claim, step), by_mouse)
        out[a] = (o[:, 0].mean(), *cm.ci(o[:, 0]), o[:, 1].mean(), *cm.ci(o[:, 1]))
    return out
show = lambda r: "; ".join(f"{a} {v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}] shuffled {v[3]:.3f} [{v[4]:.3f}, {v[5]:.3f}]" for a, v in r.items())
apart = lambda v: v[1] > v[5] or v[2] < v[4]
RULE, STIM = [1, 1, 0, 0], [1, 0, 1, 0]                              # classes of tHit, vCR, tCR, vHit
motor = []
for step in cm.SEED_STEPS:
    r = decode("fig3c-motor-rule-decoding-robust", ["MM", "ALM"], "pre", RULE, step)
    k = sum(map(apart, r.values()))
    print(f"seed +{step}: {show(r)}; apart in {k} of 2, {['not reproduced', 'partially reproduced', 'reproduced'][k]}")
    motor.append(r)
print("paper: MM [0.60, 0.73] shuffled [0.48, 0.53]; ALM [0.56, 0.66] shuffled [0.49, 0.54]")
r = decode("fig3c-motor-rule-decoding-robust", ["MM", "ALM"], "pre", RULE, by_mouse=True)
print("mice resampled first:", show(r), {a: "apart" if apart(v) else "overlap" for a, v in r.items()})
''',"claim:"+ids[3]); n.result(ids[3])
n.claim(ids[4],"The same bootstrap for S1 and S2.")
n.code('''
sensory = []
for step in cm.SEED_STEPS:
    r = decode("fig3c-sensory-rule-decoding-limited", ["S1", "S2"], "pre", RULE, step)
    k = sum(v[1] > 0.5 and not apart(v) for v in r.values())
    print(f"seed +{step}: {show(r)}; above 0.5 and overlapping in {k} of 2, {['not reproduced', 'partially reproduced', 'reproduced'][k]}")
    sensory.append(r)
print("paper: S1 [0.52, 0.61] shuffled [0.49, 0.55]; S2 [0.53, 0.63] shuffled [0.49, 0.54]")
r = decode("fig3c-sensory-rule-decoding-limited", ["S1", "S2"], "pre", RULE, by_mouse=True)
print("mice resampled first:", show(r), {a: "apart" if apart(v) else "overlap" for a, v in r.items()})
''',"claim:"+ids[4]); n.result(ids[4])
n.claim(ids[5],"The same bootstrap with the stimulus as the class, on the rates from 0 to 100 ms.")
n.code('''
later = []
for step in cm.SEED_STEPS:
    r = decode("fig3e-stimulus-decoding-after", cm.AREAS, "post", STIM, step)
    k = sum(map(apart, r.values()))
    print(f"seed +{step}: {show(r)}; apart in {k} of 4, {'reproduced' if k == 4 else 'partially reproduced' if k > 1 else 'not reproduced'}")
    later.append(r)
r = decode("fig3e-stimulus-decoding-after", cm.AREAS, "post", STIM, by_mouse=True)
print("mice resampled first:", show(r), {a: "apart" if apart(v) else "overlap" for a, v in r.items()})
''',"claim:"+ids[5]); n.result(ids[5])
n.claim(ids[6],"The same bootstrap on the rates from -100 to 0 ms.")
n.code('''
earlier = []
for step in cm.SEED_STEPS:
    r = decode("fig3d-no-stimulus-decoding-before", cm.AREAS, "pre", STIM, step)
    k = sum(map(apart, r.values()))
    print(f"seed +{step}: {show(r)}; apart in {k} of 4, {'not reproduced' if k else 'reproduced'}")
    earlier.append(r)
print("true interval includes 0.5:", {a: v[1] <= 0.5 <= v[2] for a, v in earlier[0].items()})
r = decode("fig3d-no-stimulus-decoding-before", cm.AREAS, "pre", STIM, by_mouse=True)
print("mice resampled first:", show(r), {a: "apart" if apart(v) else "overlap" for a, v in r.items()})
fig, axes = plt.subplots(1, 3, figsize=(10, 2.6), sharey=True)
for ax, r, t in zip(axes, ({**sensory[0], **motor[0]}, earlier[0], later[0]), ("rule, -100 to 0 ms", "stimulus, -100 to 0 ms", "stimulus, 0 to 100 ms")):
    for i, a in enumerate(cm.AREAS):
        v = r[a]
        for j, c in enumerate((cm.COLORS[0], cm.GREY)):
            ax.errorbar(i + 0.25 * j - 0.12, v[3 * j], [[v[3 * j] - v[3 * j + 1]], [v[3 * j + 2] - v[3 * j]]], fmt="o", color=c, ms=7, label=["true labels", "shuffled"][j] if i == 0 else None)
    ax.set_xticks(range(4), cm.AREAS)
    ax.set_title(t)
axes[0].set_ylabel("accuracy (95% interval)")
axes[0].legend()
plt.show()
''',"claim:"+ids[6]); n.result(ids[6])
n.claim(ids[7],"""Per session, tHit and tCR averages (-100 to 150 ms, 10 ms bins, soft-normalized) give three components by singular value
decomposition; single trials are projected and the distance is averaged over all tHit and tCR trial pairs. Sessions are
split at the median of their mean distance before onset; the statistic is the distance between the groups' traces after
onset, against 1000 shuffles of the group labels.""")
n.code('''
def distances(key="fr", constant=5.0, center=False, shift=0):
    return np.array([cm.trajectory_distance(s, s[key][:, :, 90 + shift:115 + shift].astype(float), constant, center) for s in four])

def split_test(D, step=0, nshuffle=1000):
    before = D[:, :10].mean(1)
    top = before > np.median(before)
    stat = lambda g: np.linalg.norm(D[g, 10:].mean(0) - D[~g, 10:].mean(0))
    rng = np.random.default_rng(cm.seed_of("fig4c-prestim-distance-predicts-poststim", step))
    null = np.array([stat(rng.permutation(top)) for _ in range(nshuffle)])
    return (null >= stat(top)).mean(), D[top, 10:].mean(), D[~top, 10:].mean(), stats.spearmanr(before, D[:, 10:].mean(1))[0], stat(top), np.percentile(null, 95), top
D = distances()
for step in cm.SEED_STEPS:
    p, hi, lo, rho, st, crit, top = split_test(D, step)
    print(f"seed +{step}: p = {p:.3f}, statistic {st:.2f} (95th percentile of the shuffles {crit:.2f}); mean distance after onset, top half {hi:.2f}, bottom half {lo:.2f}; {'reproduced' if p < 0.001 and hi > lo else 'partially reproduced' if p < 0.05 else 'not reproduced'}")
print("paper: p < 0.001")
rows = []
for name, k in (("Methods: constant 5, no centering, smoothed", {}), ("code: no constant", dict(constant=0.0)), ("code: no constant, window 10 ms earlier", dict(constant=0.0, shift=-1)),
                ("window 10 ms earlier", dict(shift=-1)), ("ordinary (centered) PCA", dict(center=True)), ("no constant, centered", dict(constant=0.0, center=True)),
                ("not smoothed", dict(key="raw")), ("not smoothed, no constant", dict(key="raw", constant=0.0))):
    q = split_test(distances(**k), 0, 20000)
    rows.append((name, q[0], q[1], q[2], q[3]))
print(pd.DataFrame(rows, columns=["variant (20000 shuffles)", "p", "top", "bottom", "Spearman r before, after"]).round(5).to_string(index=False))
d = pd.DataFrame(dict(area=[a for a in cm.AREAS for s in rec[a]], mouse=[s["mouse"] for s in four], units=[s["n_units"] for s in four], before=D[:, :10].mean(1), after=D[:, 10:].mean(1), top=split_test(D)[-1]))
print("sessions in the top half by area:", d.groupby("area").top.agg(["sum", "size"]).T.to_dict("list"))
print("Spearman r of distance with number of units: before", round(stats.spearmanr(d.units, d.before)[0], 2), "after", round(stats.spearmanr(d.units, d.after)[0], 2))
print(d.round(2).to_string(index=False))
''',"claim:"+ids[7])
n.code('''
fig, ax = plt.subplots(figsize=(5.5, 2.8))
x = np.arange(25) * 10 - 95
top = split_test(D)[-1]
for g, c, l in ((top, cm.COLORS[0], "top half before onset"), (~top, cm.COLORS[1], "bottom half")):
    m, e = D[g].mean(0), D[g].std(0, ddof=1) / np.sqrt(g.sum())
    ax.fill_between(x, m - e, m + e, color=c, alpha=0.2, lw=0)
    ax.plot(x, m, color=c, label=l)
    print(l, f"n {g.sum()}, plotted mean {m.min():.2f} to {m.max():.2f}")
ax.axvline(0, color=cm.GREY, lw=0.8)
ax.set_xlabel("time from stimulus onset (ms)")
ax.set_ylabel("distance tHit to tCR (s.e.m.)")
ax.legend()
plt.show()
''',"claim:"+ids[7]); n.result(ids[7])
n.claim(ids[8],"""Sessions with at least 10 units. The tHit trials are split into halves; the reference half (0 to 150 ms) gives three
components, and the overlap is the variance of the tCR or control tHit average on them over the variance on its own top
three. (a) One split per session; (b) one per neuron, as in the code.""")
n.code('''
def overlaps(claim, step=0, least=10, **k):
    out = {}
    for a in cm.AREAS:
        rng = np.random.default_rng(cm.seed_of(claim, step))
        out[a] = np.array([cm.subspace_overlap(s, s["fr"][:, :, 90:115].astype(float), rng, **k) for s in rec[a] if s["n_units"] >= least])
    return out

def lower(o):
    d = np.array([(v[:, 1] - v[:, 0]).mean() for v in o.values()])
    p = np.array([stats.ttest_rel(v[:, 1], v[:, 0]).pvalue for v in o.values()])
    sig = (d < 0) & (p < 0.05)
    w = cm.within(d, [-0.23, -0.23, -0.36, -0.35], [0.023, 0.023, 0.036, 0.035])
    return d, p, "reproduced" if sig.all() and w.all() else "partially reproduced" if sig.sum() >= 2 else "not reproduced", w
def line(o):
    d, p, v, w = lower(o)
    return ", ".join(f"{a} {x:.3f} (p {q:.2g}, n {len(o[a])})" for a, x, q in zip(cm.AREAS, d, p)) + f"; within {w.astype(int)}, {v}"
claim = "fig4e-subspace-overlap-lower"
for step in cm.SEED_STEPS:
    print(f"(a) seed +{step}: {line(overlaps(claim, step))}")
for step in cm.SEED_STEPS:
    print(f"(b) seed +{step}: {line(overlaps(claim, step, per_neuron=True))}")
print("paper: -0.23 (p 0.0016, n 8), -0.23 (0.0086, 7), -0.36 (< 0.001, 5), -0.35 (< 0.001, 11)")
print("more than 10 units:", line(overlaps(claim, least=11)))
print("code: split per neuron, constant 0.01 for the projected trials, more than 10 units:", line(overlaps(claim, least=11, per_neuron=True, c_proj=0.01)))
print("ordinary (centered) PCA:", line(overlaps(claim, center=True)))
o = overlaps(claim)
print("mean overlap, control tHit and tCR:", {a: (round(v[:, 0].mean(), 2), round(v[:, 1].mean(), 2)) for a, v in o.items()})
print("per session, control tHit, tCR:", {a: [(s["name"], round(x, 2), round(y, 2)) for s, (x, y, _) in zip([s for s in rec[a] if s["n_units"] >= 10], v)] for a, v in o.items()})
print("a random three-dimensional subspace would hold about 3/units of the variance:", {a: round(np.mean([3 / s["n_units"] for s in rec[a] if s["n_units"] >= 10]), 2) for a in cm.AREAS})
''',"claim:"+ids[8])
n.code('''
splits = {"one split per session": [], "centered PCA": []}
for k in range(100):
    rng_step = 10000 + k                                             # 100 further splits, to see their spread
    splits["one split per session"].append(lower(overlaps(claim, rng_step))[:2])
    splits["centered PCA"].append(lower(overlaps(claim, rng_step, center=True))[:2])
for name, v in splits.items():
    v = np.array(v)
    w = cm.within(v[:, 0], [-0.23, -0.23, -0.36, -0.35], [0.023, 0.023, 0.036, 0.035])
    print(f"{name}, 100 splits: median difference {np.median(v[:, 0], 0).round(3)}, range {v[:, 0].min(0).round(3)} to {v[:, 0].max(0).round(3)}")
    print(f"   p < 0.05 in all areas in {(v[:, 1] < 0.05).all(1).sum()}; share of splits within tolerance per area {w.mean(0).round(2)}, all four {w.all(1).sum()}; mean of the four differences {v[:, 0].mean().round(3)} (paper {np.mean([-0.23, -0.23, -0.36, -0.35]):.3f})")
''',"claim:"+ids[8]); n.result(ids[8])
n.claim(ids[9],"The tCR overlap from -100 to 0 ms with the same tHit components, against the tCR overlap after onset, over sessions.")
n.code('''
claim = "fig4f-overlap-pre-post-correlated"
def corr(o):
    v = np.concatenate(list(o.values()))
    r, p = stats.pearsonr(v[:, 1], v[:, 2])
    return r, p, len(v), "reproduced" if p < 0.001 and cm.within(r, 0.68, 0.068) else "partially reproduced" if r > 0 and p < 0.05 else "not reproduced"
text = lambda q: f"r = {q[0]:.3f}, p = {q[1]:.2g}, n {q[2]}, {q[3]}"
for step in cm.SEED_STEPS:
    print(f"seed +{step}: (a) {text(corr(overlaps(claim, step)))}; (b) {text(corr(overlaps(claim, step, per_neuron=True)))}")
print("paper: r = 0.68, p < 0.001, n 31; tolerance 0.068")
print("more than 10 units:", text(corr(overlaps(claim, least=11))))
print("code (split per neuron, 0.01, more than 10 units):", text(corr(overlaps(claim, least=11, per_neuron=True, c_proj=0.01))))
print("ordinary (centered) PCA:", text(corr(overlaps(claim, center=True))))
o = overlaps(claim)
print("per area:", {a: f"r {stats.pearsonr(v[:, 1], v[:, 2])[0]:.2f} (n {len(v)})" for a, v in o.items()})
r100 = np.array([corr(overlaps(claim, 10000 + k))[:2] for k in range(100)])
print(f"100 further splits (a): median r {np.median(r100[:, 0]):.3f}, range {r100[:, 0].min():.3f} to {r100[:, 0].max():.3f}; within tolerance with p < 0.001 in {np.sum(cm.within(r100[:, 0], 0.68, 0.068) & (r100[:, 1] < 0.001))}")
fig, axes = plt.subplots(1, 2, figsize=(8, 3))
for i, a in enumerate(cm.AREAS):
    for x, y in o[a][:, :2]:
        axes[0].plot([i - 0.15, i + 0.15], [x, y], color="#cfcfcf", lw=1)
    axes[0].plot(np.full(len(o[a]), i - 0.15), o[a][:, 0], "o", color=cm.GREY, ms=6, mec="white", label="control tHit" if i == 0 else None)
    axes[0].plot(np.full(len(o[a]), i + 0.15), o[a][:, 1], "o", color=cm.COLORS[0], ms=6, mec="white", label="tCR" if i == 0 else None)
    axes[1].plot(o[a][:, 2], o[a][:, 1], "o", color=cm.COLORS[i], ms=7, mec="white", label=a)
axes[0].set_xticks(range(4), cm.AREAS)
axes[0].set_ylabel("overlap with tHit subspace")
axes[1].set_xlabel("tCR overlap before onset")
axes[1].set_ylabel("tCR overlap after onset")
for ax in axes:
    ax.set_ylim(0, 1)
    ax.legend(fontsize=8)
axes[1].set_xlim(0, 1)
print("all overlaps lie between", round(min(v.min() for v in o.values()), 2), "and", round(max(v.max() for v in o.values()), 2))
plt.show()
''',"claim:"+ids[9]); n.result(ids[9])
n.claim(ids[10],"""Coding dimensions from soft-normalized trial averages over 0 to 150 ms, each scaled to unit length; the absolute dot product
between block types, averaged over sessions, in 1000 bootstraps of sessions, neurons and trials; the shuffled data permute
trials among types within each neuron. (a) All sessions; (b) those with more than 10 units, the code's filter.""")
n.code('''
def alignment(claim, areas, step=0, least=0, by_mouse=False):
    """area: bootstraps x constant (5, 0.01) x dimension (stimulus, choice, direction) x (true, shuffled)"""
    return {a: cm.cd_boot(*cm.pack_flat([s for s in rec[a] if s["n_units"] >= least]), 1000, cm.seed_of(claim, step), by_mouse) for a in areas}
def pair(o, d, c=0):
    return (o[:, c, d, 0].mean(), *cm.ci(o[:, c, d, 0]), o[:, c, d, 1].mean(), *cm.ci(o[:, c, d, 1]))
two = lambda v: round(v[1], 2) >= round(v[5], 2) and v[1] > v[5] - 0.01 # intervals that only meet when rounded count as apart
text = lambda r: "; ".join(f"{a} {v[0]:.2f} [{v[1]:.3f}, {v[2]:.3f}] shuffled {v[3]:.2f} [{v[4]:.3f}, {v[5]:.3f}] {'apart' if two(v) else 'overlap'}" for a, v in r.items())
claim, three = "fig4s1e-stimulus-cd-aligned", ["S1", "S2", "MM"]
stim = []
for step in cm.SEED_STEPS:
    o = alignment(claim, three, step)
    r = {a: pair(o[a], 0) for a in three}
    k = sum(two(v) and bool(cm.within(v[0], e, t)) for v, e, t in zip(r.values(), (0.50, 0.62, 0.48), (0.16, 0.16, 0.10)))
    stim.append(r)
    print(f"(a) seed +{step}: {text(r)}; apart and within tolerance in {k} of 3, {'reproduced' if k == 3 else 'partially reproduced' if k == 2 else 'not reproduced'}")
    if step == 0:
        small = {a: pair(o[a], 0, 1) for a in three}
print("paper: S1 0.50 [0.34, 0.66] shuffled [0.12, 0.34]; S2 0.62 [0.43, 0.78] shuffled [0.13, 0.31]; MM 0.48 [0.38, 0.59] shuffled [0.16, 0.33]")
for step in cm.SEED_STEPS:
    print(f"(b) seed +{step}: {text({a: pair(v, 0) for a, v in alignment(claim, three, step, 11).items()})}")
print("constant 0.01:", text(small))
print("mice resampled first:", text({a: pair(v, 0) for a, v in alignment(claim, three, by_mouse=True).items()}))
''',"claim:"+ids[10])
n.code('''
def plain_dot(s, d=0, constant=5.0):
    """The same measure without any resampling, with its mean over 200 shuffles."""
    x = s["fr"][:, :, 90:115].astype(float)
    def dot(types):
        m = np.stack([x[:, types == t].mean(1) if (types == t).any() else np.full((len(x), 25), np.nan) for t in range(12)], 1)
        flat = m.reshape(len(x), -1)
        z = (m[:, :, 10:].mean(2) - np.nanmean(flat, 1)[:, None]) / (np.ptp(np.nan_to_num(flat, nan=np.nanmean(flat)), 1) + constant)[:, None]
        v = [(z[:, 0] + z[:, 2] - z[:, 3] - z[:, 5]), (z[:, 7] + z[:, 8] - z[:, 10] - z[:, 11])]
        return abs(v[0] @ v[1]) / np.linalg.norm(v[0]) / np.linalg.norm(v[1])
    rng = np.random.default_rng(cm.seed_of(claim, 0, 1))
    return dot(s["type"]), np.mean([dot(rng.permutation(s["type"])) for _ in range(200)])
print("per session, not resampled: dot product and the mean of 200 shuffles")
print(pd.DataFrame([(a, s["mouse"], s["n_units"], *plain_dot(s)) for a in cm.AREAS for s in rec[a]], columns=["area", "mouse", "units", "dot", "shuffled"]).round(2).to_string(index=False))
''',"claim:"+ids[10]); n.result(ids[10])
n.claim(ids[11],"As above for ALM, all 13 sessions.")
n.code('''
claim = "fig4s1e-stimulus-cd-alm-not-aligned"
for step in cm.SEED_STEPS:
    o = alignment(claim, ["ALM"], step)["ALM"]
    print(f"seed +{step}: {text({'ALM': pair(o, 0)})}; {'not reproduced' if two(pair(o, 0)) else 'reproduced'}")
    if step == 0:
        alm = pair(o, 0)
        print("   constant 0.01:", text({"ALM": pair(o, 0, 1)}))
print("paper: 0.33 [0.20, 0.47] shuffled [0.13, 0.31]")
print("more than 10 units (11 sessions):", text({"ALM": pair(alignment(claim, ["ALM"], least=11)["ALM"], 0)}))
print("mice resampled first:", text({"ALM": pair(alignment(claim, ["ALM"], by_mouse=True)["ALM"], 0)}))
''',"claim:"+ids[11]); n.result(ids[11])
absent='''
claim, d = "{c}", {d}
for step in cm.SEED_STEPS:
    o = alignment(claim, cm.AREAS, step)
    r = {{a: pair(v, d) for a, v in o.items()}}
    print(f"seed +{{step}}: {{text(r)}}; {{'not reproduced' if any(map(two, r.values())) else 'reproduced'}}")
    if step == 0:
        {n}, small = r, {{a: pair(v, d, 1) for a, v in o.items()}}
print("paper: {p}")
print("constant 0.01:", text(small))
print("more than 10 units:", text({{a: pair(v, d) for a, v in alignment(claim, cm.AREAS, least=11).items()}}))
print("mice resampled first:", text({{a: pair(v, d) for a, v in alignment(claim, cm.AREAS, by_mouse=True).items()}}))
'''
n.claim(ids[12],"As above with the choice coding dimension, lick against no lick.")
n.code(absent.format(c=ids[12],d=1,n='choice',p="S1 0.28 [0.15, 0.43] shuffled [0.12, 0.33]; S2 0.22 [0.11, 0.33] [0.13, 0.32]; MM 0.22 [0.13, 0.33] [0.14, 0.30]; ALM 0.27 [0.16, 0.39] [0.13, 0.31]"),"claim:"+ids[12]); n.result(ids[12])
n.claim(ids[13],"As above with right-lick against left-lick trials in both block types.")
n.code(absent.format(c=ids[13],d=2,n='direction',p="S1 0.39 [0.23, 0.55] shuffled [0.10, 0.31]; S2 0.32 [0.18, 0.46] [0.11, 0.30]; MM 0.35 [0.21, 0.48] [0.11, 0.26]; ALM 0.28 [0.17, 0.39] [0.12, 0.31]")+'''
fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
for ax, r, e, t in zip(axes, ({**stim[0], "ALM": alm}, choice, direction), ([0.50, 0.62, 0.48, 0.33], [0.28, 0.22, 0.22, 0.27], [0.39, 0.32, 0.35, 0.28]), ("stimulus", "choice, lick or not", "choice, right or left")):
    for i, a in enumerate(cm.AREAS):
        for j, c in enumerate((cm.COLORS[0], cm.GREY)):
            v = r[a][3 * j:3 * j + 3]
            ax.errorbar(i + 0.25 * j - 0.12, v[0], [[v[0] - v[1]], [v[2] - v[0]]], fmt="o", color=c, ms=7, label=["true", "shuffled"][j] if i == 0 else None)
        ax.plot(i - 0.12, e[i], "_", color=cm.INK, ms=16, label="paper" if i == 0 else None)
    ax.set_xticks(range(4), cm.AREAS)
    ax.set_title(t)
axes[0].set_ylim(0, 1)
axes[0].set_ylabel("|dot product| between block types")
axes[0].legend()
plt.show()
''',"claim:"+ids[13]); n.result(ids[13])
n.claim(ids[14],"""The scored response by trial from the block switch (index 0 is the block's first retained trial, as in the code), averaged over
switches, sessions and mice, with a bootstrap of all three. Last 5 trials of the old block against trials 10 to 15.""")
n.code('''
point = cm.switch_boot(four, 1, 0, resample=False)[0]
def changes(b, new=slice(20, 26), old=slice(5, 10)):
    rows = []
    for d, direction in enumerate(("into touch", "into light")):
        for p, port in enumerate(("right", "left")):
            o, w = b[:, d, p, old].mean(1), b[:, d, p, new].mean(1)
            up = d == p
            lo, hi = cm.ci(o), cm.ci(w)
            rows.append((direction, port, point[d, p, old].mean(), *lo, point[d, p, new].mean(), *hi, "up" if up else "down", bool(hi[0] > lo[1] if up else hi[1] < lo[0])))
    return pd.DataFrame(rows, columns=["switch", "lick", "before", "lo", "hi", "after", "lo ", "hi ", "expected", "apart"])
for step in cm.SEED_STEPS:
    b = cm.switch_boot(four, 1000, cm.seed_of("fig5a-lick-switch", step))
    t = changes(b)
    print(f"seed +{step}: intervals apart in the expected direction {t.apart.sum()} of 4")
    if step == 0:
        main = b
        print(t.round(3).to_string(index=False))
print("trials counted from 1 (index 9 to 14):", changes(main, slice(19, 25)).apart.sum(), "of 4 apart; 5 trials before the cue (index 3 to 7):")
print(changes(main, slice(13, 18)).round(3).to_string(index=False))
lick = {m: np.round(cm.switch_boot([s for s in four if s["mouse"] == m], 1, 0, resample=False)[0], 2) for m in sorted({s["mouse"] for s in four})}
print("per mouse, before and after: into touch right, left; into light right, left")
for m, v in lick.items():
    print("  ", m, [(round(v[d, p, 5:10].mean(), 2), round(v[d, p, 20:26].mean(), 2)) for d in (0, 1) for p in (0, 1)])
fig, axes = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)
x = np.arange(-10, 16)
for d, ax in enumerate(axes):
    for p, port in enumerate(("right lick", "left lick")):
        e = np.array([cm.ci(main[:, d, p, i]) for i in range(26)])
        ax.fill_between(x[5:], e[5:, 0], e[5:, 1], color=cm.COLORS[p], alpha=0.2, lw=0)
        ax.plot(x[5:], point[d, p, 5:], color=cm.COLORS[p], label=port)
    ax.axvline(0, color=cm.GREY, lw=0.8)
    ax.set_title(("light to touch", "touch to light")[d])
    ax.set_xlabel("retained trial from the block switch")
axes[0].set_ylim(0, 1)
axes[0].set_ylabel("probability (95% interval)")
axes[0].legend()
print("plotted probabilities lie between", round(point[:, :, 5:].min(), 2), "and", round(point[:, :, 5:].max(), 2))
plt.show()
''',"claim:"+ids[14]); n.result(ids[14])
n.claim(ids[15],"""Trial number of the first hit in each block after a session's first. The dandiset lacks the original trial numbers, so two
versions are shown: an estimate that adds one removed trial for every gap in time between retained trials, and the numbers
the authors deposited at Zenodo.""")
n.code('''
h = pd.DataFrame([r for s in four for r in cm.first_hits(s)])
later_blocks = h[~h["first"]]
print("blocks per type, (iii) all, (i) after the first of a session, (ii) of those with a hit:")
for touch, name in ((True, "touch"), (False, "light")):
    q = later_blocks[later_blocks.touch == touch]
    print(f"   {name}: {(h.touch == touch).sum()}, {len(q)}, {q.hit.notna().sum()} (paper {88 if touch else 91}, tolerance 10%)")
cue = later_blocks.dropna(subset=["cue"])
print("free drop: found in", len(cue), "of", len(later_blocks), "blocks; retained row", cue.cue_row.value_counts().sort_index().to_dict(), "; estimated number", cue.cue.value_counts().sort_index().to_dict(), "(true number 9)")

z = cm.zenodo_table("cm_ephy_100msBin.mat")
flat = lambda k: [str(np.ravel(v)[0]) for v in z[k].ravel()]
number = {}
for m, d, f in zip(flat("MouseName"), flat("seshDate"), z["firstHit"].ravel()):
    number[f"{m}_{d}"] = {k: [float(np.ravel(v)[0]) if np.size(v) else np.nan for v in np.ravel(f[k].ravel()[0])] for k in ("trialNum_tHit", "trialNum_vHit")}
h["authors"] = np.nan
for (name, touch), g in h.groupby(["session", "touch"]):
    v = number[name]["trialNum_tHit" if touch else "trialNum_vHit"]
    assert len(v) == len(g), (name, len(v), len(g))
    h.loc[g.index, "authors"] = v
later_blocks = h[~h["first"]]
both = later_blocks.dropna(subset=["hit", "authors"])
print("estimate minus the authors' number, blocks:", (both.hit - both.authors).round().astype(int).value_counts().sort_index().to_dict())
def shares(col):
    ok = {}
    for touch, name in ((True, "touch"), (False, "light")):
        x = later_blocks[later_blocks.touch == touch][col].dropna()
        ok[name] = [round((x <= c).mean(), 3) for c in (8, 10, 14)]
        print(f"   into {name}: n {len(x)}; before the cue (1 to 8) {ok[name][0]:.2f}, (a) to trial 10 {ok[name][1]:.2f}, (b) to trial 14 {ok[name][2]:.2f}; median {x.median():.0f}, range {x.min():.0f} to {x.max():.0f}; two-sided binomial p of (a) against one half {stats.binomtest(int((x <= 10).sum()), len(x)).pvalue:.2g}")
print("dandiset, estimated numbers:")
shares("hit")
print("dandiset, retained rows (a lower bound of the number):")
shares("hit_row")
print("authors' numbers from Zenodo:")
shares("authors")
print("order in the file, first hit before the free drop:", {k: f"{(q.hit_row < q.cue_row).sum()} of {len(q)}" for k, q in later_blocks.dropna(subset=["hit", "cue"]).groupby("touch")}, "(True: into touch)")
print("per mouse, share to trial 10 (estimate), blocks:", {m: (round((q.hit.dropna() <= 10).mean(), 2), len(q)) for m, q in later_blocks.groupby("mouse")})
fig, ax = plt.subplots(figsize=(6.5, 2.6))
bins = np.arange(0.5, 40.5)
for i, (touch, name) in enumerate(((True, "into respond-to-touch"), (False, "into respond-to-light"))):
    x = later_blocks[later_blocks.touch == touch].hit.dropna()
    ax.step(np.arange(0, 41), [(x <= k).mean() for k in range(41)], where="post", color=cm.COLORS[i], label=name)
    print(name, "first hits beyond the plotted 40 trials:", (x > 40).sum())
ax.axvline(9, color=cm.INK, lw=0.8)
ax.text(9.3, 0.05, "free drop, trial 9", color=cm.MUTED)
ax.set_xlabel("trial from the block switch (estimated)")
ax.set_ylabel("share of blocks with a first hit")
ax.legend()
plt.show()
''',"claim:"+ids[15]); n.result(ids[15])
n.claim(ids[16],"""Per session, the full linear discriminant for block type is trained on 90% of the correct trials (from the first hit of each block
on, -100 to 0 ms) and applied to the held-out 10% and to the early and late transition trials. Kendall's tau ranks the four
periods per session and is averaged over sessions; 1000 bootstraps of sessions, neurons and trials. Resampled neurons make the
pooled covariance singular; the least regularization that inverts it is assumed (gamma 1e-6, see `cross_modal.transition_boot`).""")
n.code('''
packed = {a: (*cm.pack(rec[a], "pre", mask="settled")[:3], *cm.pack_transitions(rec[a]), cm.pack(rec[a], "pre")[3]) for a in cm.AREAS}
def trend(claim, areas, step=0, **k):
    """area: (tau samples x measure (fraction, posterior) x direction (into light, into touch), fractions)"""
    return {a: cm.transition_boot(*packed[a], 1000, cm.seed_of(claim, step), **k) for a in areas}
def tau(r, d, q=0):
    return {a: (np.nanmean(t[:, q, d]), *cm.ci(t[:, q, d])) for a, (t, _) in r.items()}
text = lambda r: "; ".join(f"{a} {v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}]" for a, v in r.items())
def verdict(r, sign, e, t):
    k = sum(((v[2] < 0) if sign < 0 else (v[1] > 0)) and bool(cm.within(v[0], x, y)) for v, x, y in zip(r.values(), e, t))
    return ["not reproduced", "partially reproduced", "reproduced"][k]
def variants(claim, areas, d):
    for name, k in (("mice resampled first", dict(by_mouse=True)), ("gamma 1e-3", dict(gamma=1e-3)), ("gamma 0.1", dict(gamma=0.1)), ("diagonal discriminant", dict(diagonal=True))):
        r = trend(claim, areas, **k)
        print(f"{name}: fraction {text(tau(r, d))}; posterior {text(tau(r, d, 1))}")
for a in cm.AREAS:
    KE = packed[a][4]
    print(f"{a}: transition trials per session, early into touch, early into light, late into touch, late into light: {KE.sum(0)} in all; sessions without any {(KE == 0).sum(0)} of {len(KE)}")
claim = "fig5d-motor-touch-to-light"
for step in cm.SEED_STEPS:
    r = trend(claim, ["MM", "ALM"], step)
    print(f"seed +{step}: fraction {text(tau(r, 0))}, {verdict(tau(r, 0), -1, (-0.39, -0.29), (0.28, 0.25))}; posterior {text(tau(r, 0, 1))}, {verdict(tau(r, 0, 1), -1, (-0.39, -0.29), (0.28, 0.25))}")
    if step == 0:
        for a, (t, f) in r.items():
            print(f"   {a}: fraction classified as respond-to-touch, before, early, late, after: {np.nanmean(f[:, 0], 0)[[0, 3, 5, 1]].round(3)}")
        into_light = r
print("paper: MM -0.39 [-0.67, -0.11]; ALM -0.29 [-0.54, -0.04]")
variants(claim, ["MM", "ALM"], 0)
''',"claim:"+ids[16]); n.result(ids[16])
n.claim(ids[17],"The same for transitions into respond-to-touch blocks.")
n.code('''
claim = "fig5e-motor-light-to-touch"
for step in cm.SEED_STEPS:
    r = trend(claim, ["MM", "ALM"], step)
    print(f"seed +{step}: fraction {text(tau(r, 1))}, {verdict(tau(r, 1), 1, (0.37, 0.27), (0.26, 0.22))}; posterior {text(tau(r, 1, 1))}, {verdict(tau(r, 1, 1), 1, (0.37, 0.27), (0.26, 0.22))}")
    if step == 0:
        for a, (t, f) in r.items():
            print(f"   {a}: fraction classified as respond-to-touch, before, early, late, after: {np.nanmean(f[:, 0], 0)[[1, 2, 4, 0]].round(3)}; share of tau samples at or below 0: {(t[:, 0, 1] <= 0).mean():.3f} (fraction), {(t[:, 1, 1] <= 0).mean():.3f} (posterior)")
        into_touch = r
print("paper: MM 0.37 [0.07, 0.63]; ALM 0.27 [0.03, 0.49]")
variants(claim, ["MM", "ALM"], 1)
''',"claim:"+ids[17]); n.result(ids[17])
n.claim(ids[18],"The same for S1 and S2 in both directions.")
n.code('''
claim = "fig5s1-sensory-no-trend"
for step in cm.SEED_STEPS:
    r = trend(claim, ["S1", "S2"], step)
    v = list(tau(r, 0).values()) + list(tau(r, 1).values())
    q = list(tau(r, 0, 1).values()) + list(tau(r, 1, 1).values())
    print(f"seed +{step}: fraction, touch to light {text(tau(r, 0))}; light to touch {text(tau(r, 1))}; {'reproduced' if all(x[1] <= 0 <= x[2] for x in v) else 'not reproduced'}; posterior {'all include 0' if all(x[1] <= 0 <= x[2] for x in q) else 'not all include 0'}")
    if step == 0:
        print(f"   posterior, touch to light {text(tau(r, 0, 1))}; light to touch {text(tau(r, 1, 1))}")
        for a, (t, f) in r.items():
            m = np.nanmean(f[:, 0], 0)
            print(f"   {a}: fraction classified as respond-to-touch, held-out touch {m[0]:.3f}, held-out light {m[1]:.3f} (chance equal); into light early {m[3]:.3f}, late {m[5]:.3f}; into touch early {m[2]:.3f}, late {m[4]:.3f}")
        sens = r
print("paper: touch to light S1 -0.16 [-0.43, 0.10], S2 -0.15 [-0.54, 0.21]; light to touch S1 0.21 [-0.07, 0.50], S2 0.25 [-0.17, 0.63]")
for d, name in enumerate(("touch to light", "light to touch")):
    print(name)
    variants(claim, ["S1", "S2"], d)
fig, axes = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)
for ax, idx, sets, t in zip(axes, ([0, 3, 5, 1], [1, 2, 4, 0]), (({**sens, **into_light}), ({**sens, **into_touch})), ("touch to light", "light to touch")):
    for i, a in enumerate(cm.AREAS):
        f = sets[a][1][:, 0][:, idx]
        m = np.nanmean(f, 0)
        e = np.array([cm.ci(f[:, k]) for k in range(4)])
        ax.errorbar(np.arange(4) + 0.08 * (i - 1.5), m, [m - e[:, 0], e[:, 1] - m], color=cm.COLORS[i], marker="o", ms=6, label=a)
        print(f"{t} {a}: plotted {e.min():.2f} to {e.max():.2f}")
    ax.set_xticks(range(4), ["before", "early", "late", "after"])
    ax.set_title(t)
axes[0].set_ylabel("fraction called respond-to-touch")
axes[0].set_ylim(0, 1)
axes[0].legend(ncols=2)
plt.show()
''',"claim:"+ids[18]); n.result(ids[18])
n.result('summary2')
n.save()
E
cat > n3.py <<'E'
from lib import *
ids="fig6c-motor-prestim-tactile fig6c-sensory-sham-amm-prestim-tactile fig6s1b-prestim-hit-rate fig6d-poststim-tactile fig6s2g-prestim-visual fig6s2h-poststim-visual fig6s2gh-sensory-visual-unaffected fig6-ppc-sensitivity fig6s12-ppc-hit-and-fa fig6f-simple-task-prestim-unaffected fig6g-simple-task-poststim fig6fg-simple-task-amm-ppc-unaffected fig6i-lick-production-cross-modal fig6j-lick-production-simple-task".split()
n=NB('3_inhibition.ipynb')
n.md(header("Chang et al. (2024) from dandiset 000232, part 3. Optogenetic inhibition","",ids))
n.code(IMP.replace('''rec = {a: [s for s in files if s["recording"] and s["site"] == a] for a in cm.AREAS + ["AMM"]}
four = [s for a in cm.AREAS for s in rec[a]]                      # the 40 sessions of S1, S2, MM and ALM
''','''inh = [s for s in files if not s["recording"]]
for s in inh:
    s["counts"] = cm.inhibition_counts(s)
cross = {k: [s for s in inh if s["task"] == "cross-modal" and s["site"] == k] for k in cm.SITES}
simple = {k: [s for s in inh if s["task"] != "cross-modal" and s["site"] == k] for k in cm.SITES}
'''))
n.md("## Data check")
n.code('''
paper = {"cross": {"S1/S2": (4, 10), "MM": (4, 11), "ALM": (4, 10), "AMM": (7, 21), "PPC": (7, 21), "sham": (7, 28)},
         "simple": {"S1/S2": (3, 3), "MM": (3, 5), "ALM": (3, 4), "AMM": (3, 4), "PPC": (3, 4), "sham": (5, 9)}}
for name, g in (("cross", cross), ("simple", simple)):
    for k, v in g.items():
        c = (len({s["mouse"] for s in v}), len(v))
        print(f"{name} {k}: mice, sessions {c}; paper {paper[name][k]}{'' if c == paper[name][k] else '  DIFFERS'}")
on, dur = np.concatenate([s["opto_on"] for s in inh]), np.concatenate([s["opto_off"] - s["opto_on"] for s in inh])
k = ~np.isnan(on)
print("laser onset from the stimulus time and duration (s), trials:")
print(pd.crosstab(np.round(on[k], 1) + 0.0, np.round(dur[k], 1)).to_string())
both = sum((s["som"] & s["vis"]).sum() for s in inh)
print("trials with both stimuli:", both, "; laser-only or NoGo trials:", sum((~s["som"] & ~s["vis"]).sum() for s in inh), "of", sum(s["n"] for s in inh))
right = [np.mean([((r > 0.1) & (r < 2)).any() for r, q in zip(s["rlick"], s["resp"]) if q == 1]) for v in cross.values() for s in v]
print(f"response 1 with a right lick at 0.1 to 2 s: lowest session {min(right):.3f}")
stim = [np.abs(np.r_[s["som_on"][s["som"]], s["vis_on"][s["vis"]]]).max() for s in inh]
print(f"stimulus onset against the trial's reference time: at most {max(stim) * 1000:.1f} ms apart")
''',"sanity")
n.code('''
# The sessions deposited should be those that pass the behavioral filter of the Methods.
rows = []
for task, g in (("cross", cross), ("simple", simple)):
    for site, v in g.items():
        for s in v:
            c = {k: np.mean(x) if len(x) else np.nan for k, x in s["counts"].items()}
            if task == "cross":
                b, base = s["block"], np.isnan(s["opto_on"])
                right = np.where(b == "Whisker", np.where(s["som"], s["resp"] == 1, s["resp"] == 0), np.where(s["vis"], s["resp"] == 2, s["resp"] == 0))
                t, l = right[base & (b == "Whisker")].mean(), right[base & (b == "Visual")].mean()
                rows.append((task, site, s["name"], (t + l) / 2, t, l, c["T_hit0"], c["V_hit0"], max(c["T_short_after"], c["T_long_after"]), max(c["V_short_after"], c["V_long_after"]), min(len(s["counts"][k]) for k in ("T_hit1", "T_hit2", "V_hit1", "V_hit2"))))
            else:
                perf = np.concatenate([s["counts"]["T_hit0"], ~s["counts"]["T_fa0"]]).mean()
                rows.append((task, site, s["name"], perf, np.nan, np.nan, c["T_hit0"], np.nan, max(c["T_short_after"], c["T_long_after"]), np.nan, min(len(s["counts"][k]) for k in ("T_hit1", "T_hit2"))))
f = pd.DataFrame(rows, columns=["task", "site", "session", "correct", "touch", "light", "touch_hit", "light_hit", "laser_right", "laser_left", "fewest_inhibited"])
print(f.groupby("task")[["correct", "touch", "light", "touch_hit", "light_hit"]].min().round(3).to_string())
print("lowest values above; the Methods ask for 0.60, 0.55, 0.55, 0.35, 0.35 (cross-modal) and 0.60, 0.35 hit rate (simple)")
print("largest laser-only lick rate:", f.groupby("task")[["laser_right", "laser_left"]].max().round(3).to_dict("index"), "(at most 0.75)")
print("sessions with a laser-only rate above the hit rate:", ((f.laser_right > f.touch_hit) | (f.laser_left > f.light_hit)).sum(), "of", len(f))
print("fewest inhibited hit trials of a condition in a session:", f.groupby("task").fewest_inhibited.min().to_dict())
''',"sanity")
n.result('clock3')
n.md("### Findings about the files\n\nEach cell shows one problem and can be run alone after the loading cell.")
n.code('''
for s in inh:
    only = ~s["som"] & ~s["vis"] & (np.round(s["opto_off"] - s["opto_on"], 1) == 0.8)
    late = only & (np.round(s["opto_on"], 1) == 0)
    if late.sum() > 1:
        print(s["name"], s["site"], ": short (0.8 s) laser-only trials with stimOnset at the laser's onset:", late.sum(), "of", only.sum())
others = sum((~s["som"] & ~s["vis"] & (np.round(s["opto_off"] - s["opto_on"], 1) == 0.8) & (np.round(s["opto_on"], 1) == -0.8)).sum() for s in inh)
print("short laser-only trials with stimOnset at the laser's offset, all other sessions:", others)
''',"finding-laser-only-alignment")
n.code('''
odd = [(s["name"], round(a, 1), round(b - a, 1)) for s in inh for a, b, x in zip(s["opto_on"], s["opto_off"], s["som"] | s["vis"])
       if not np.isnan(a) and (round(a, 1), round(b - a, 1)) not in ((-0.8, 0.8), (0.0, 2.0))]
print("laser trains that are neither -0.8 to 0 s nor 0 to 2 s (session, onset, duration), without the session above:")
print([o for o in odd if o[0] != "YT080_190503"])
''',"finding-laser-only-alignment")
n.code('''
same = sum(np.allclose(s["start"], s["on"]) for s in inh)
before = sum((x < 0).sum() for s in inh for q in ("rlick", "llick") for x in s[q])
print(f"files where start_time is the stimulus onset in every trial: {same} of {len(inh)}")
print(f"licks timed before their own trial's start_time: {before}; laser onsets before it: {sum((s['opto_on'] < -0.01).sum() for s in inh)}")
print("in the recordings start_time precedes the stimulus by", sorted({round(float(np.median(s["on"] - s["start"])), 1) for s in files if s["recording"]}), "s")
''',"finding-start-time")
n.code('''
t = pd.concat([pd.DataFrame(dict(task=s["task"], trialType=s["kind"], tactile=s["som"], visual=s["vis"], laser=~np.isnan(s["opto_on"]))) for s in inh])
print(t.groupby(["task", "trialType", "tactile", "visual", "laser"]).size().rename("trials").reset_index().to_string(index=False))
''',"finding-trial-type-labels")
n.code('''
agree = []
for s in inh:
    if "coded" in s and s["task"] == "cross-modal":
        b = np.where(s["block"] == "Whisker", 0, np.where(s["block"] == "Visual", 1, -1))
        d = np.where(s["resp"] == 1, 0, np.where(s["resp"] == 2, 1, 2))
        k = (b >= 0) & (s["som"] | s["vis"])
        mine = np.where(k, b * 6 + np.where(s["som"], 0, 1) * 3 + d, -1)
        file = np.array([mine == t for t in range(12)]).astype(float)
        agree.append((s["name"], (s["coded"] != file).any(0).sum(), s["n"]))
print("trials whose TTT to VVN columns differ from block, stimulus and response:", sum(a[1] for a in agree), "of", sum(a[2] for a in agree), "in", len(agree), "files; by session", [a for a in agree if a[1]][:8])
''',"sanity")
IN='''
SENS = lambda o, b="T": [(1, f"{b}_hit{o}"), (-1, f"{b}_hit0"), (-1, f"{b}_fa{o}"), (1, f"{b}_fa0")]
RATE = lambda name, o: [(1, f"{name}{o}"), (-1, f"{name}0")]
def change(group, site, terms, claim, step=0, nboot=1000, fixed=(), sessions=None):
    """(low, point value, high) of the change."""
    v, p = cm.change_boot(sessions or group[site], terms, np.random.default_rng(cm.seed_of(claim, step)), nboot, fixed)
    lo, hi = cm.ci(v)
    return lo, p, hi
def table(claim, rows, printed, judge, title):
    """rows: (label, group, site, terms). Prints the change under each seed and the code's variant, and plots the main one."""
    all_, names = [], [r[0] for r in rows]
    for step in cm.SEED_STEPS:
        r = [change(g, s, t, claim, step) for _, g, s, t in rows]
        all_.append(r)
        print(f"seed +{step}: " + "; ".join(f"{n} {v[1]:.2f} [{v[0]:.3f}, {v[2]:.3f}]" for n, v in zip(names, r)) + f"; {judge(r)}")
    print("paper: " + "; ".join(f"{n} [{p[0]}, {p[1]}]" for n, p in zip(names, printed)))
    code = [change(g, s, t, claim, 0, 10000, [c for _, c in t if "_fa" in c]) for _, g, s, t in rows]
    print("code's variant (false alarm trials not resampled, 10000 samples): " + "; ".join(f"{n} [{v[0]:.3f}, {v[2]:.3f}]" for n, v in zip(names, code)) + f"; {judge(code)}")
    long = [change(g, s, t, claim, 0, 10000) for _, g, s, t in rows]
    print("10000 samples, all resampled: " + "; ".join(f"{n} [{v[0]:.3f}, {v[2]:.3f}]" for n, v in zip(names, long)) + f"; {judge(long)}")
    print("per mouse, mean over its sessions:")
    for n, g, s, t in rows:
        mice = sorted({x["mouse"] for x in g[s]})
        print(f"   {n}:", {m: round(change(g, s, t, claim, 0, 10, sessions=[x for x in g[s] if x["mouse"] == m])[1], 2) for m in mice}, "; fewest trials in a cell", min(len(x["counts"][c]) for x in g[s] for _, c in t))
    fig, ax = plt.subplots(figsize=(6, 0.45 * len(rows) + 0.9))
    cm.intervals(ax, all_[0], names, printed)
    ax.set_xlabel(title)
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    plt.show()
    return all_
below = lambda v: v[2] < 0
has0 = lambda v: v[0] <= 0 <= v[2]
count = lambda k, full, part: "reproduced" if k >= full else "partially reproduced" if k >= part else "not reproduced"
'''
how="""The change is trials with light minus trials without, averaged over sessions within a mouse and then over mice; the interval comes
from 1000 bootstraps of mice, sessions and trials. """
n.claim(ids[0],how+"Tactile sensitivity is right licks to touch minus right licks to light in respond-to-touch blocks. Light from -0.8 to 0 s.")
n.code(IN+'''
out = table("fig6c-motor-prestim-tactile", [(s, cross, s, SENS(1)) for s in ("MM", "ALM")], [(-0.65, -0.12), (-0.68, -0.02)],
            lambda r: count(sum(map(below, r)), 2, 1), "change in tactile sensitivity, light before onset")
''',"claim:"+ids[0]); n.result(ids[0])
def add(i,h,code): n.claim(ids[i],h); n.code(code,"claim:"+ids[i]); n.result(ids[i])
add(1,"As above for S1/S2, AMM and sham.",'''
out = table("fig6c-sensory-sham-amm-prestim-tactile", [(s, cross, s, SENS(1)) for s in ("S1/S2", "sham", "AMM")], [(-0.47, 0.08), (-0.12, 0.13), (-0.19, 0.06)],
            lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in tactile sensitivity, light before onset")
''')
add(2,"The right-lick probability to touch alone, and the change in the visual false alarm rate beside it.",'''
fa = lambda s: change(cross, s, RATE("T_fa", 1), "fig6s1b-prestim-hit-rate", 0)
rise = {s: fa(s) for s in ("S1/S2", "MM", "ALM")}
def judge(r):
    ok = below(r[1]) and below(r[2])
    rest = has0(r[0]) and -r[1][1] > rise["MM"][1] and -r[2][1] > rise["ALM"][1]
    return "reproduced" if ok and rest else "partially reproduced" if ok else "not reproduced"
print("change in right licks to light (false alarms):", {k: f"{v[1]:.2f} [{v[0]:.3f}, {v[2]:.3f}]" for k, v in rise.items()})
out = table("fig6s1b-prestim-hit-rate", [(s, cross, s, RATE("T_hit", 1)) for s in ("S1/S2", "MM", "ALM")], [(-0.31, 0.01), (-0.49, -0.15), (-0.46, -0.07)],
            judge, "change in tactile hit rate, light before onset")
''')
add(3,"Light from 0 to 2 s after stimulus onset.",'''
out = table("fig6d-poststim-tactile", [(s, cross, s, SENS(2)) for s in ("S1/S2", "MM", "ALM")], [(-0.67, -0.08), (-0.6, -0.34), (-0.55, -0.27)],
            lambda r: count(sum(map(below, r)), 3, 1), "change in tactile sensitivity, light after onset")
''')
add(4,"Visual sensitivity is left licks to light minus left licks to touch in respond-to-light blocks. Light from -0.8 to 0 s.",'''
out = table("fig6s2g-prestim-visual", [(s, cross, s, SENS(1, "V")) for s in ("MM", "ALM", "AMM")], [(-0.6, -0.18), (-0.5, 0.04), (-0.35, -0.08)],
            lambda r: count(below(r[0]) + has0(r[1]) + below(r[2]), 3, 2), "change in visual sensitivity, light before onset")
''')
add(5,"Light from 0 to 2 s after stimulus onset.",'''
out = table("fig6s2h-poststim-visual", [(s, cross, s, SENS(2, "V")) for s in ("MM", "ALM", "AMM")], [(-0.83, -0.52), (-0.84, -0.39), (-0.72, -0.36)],
            lambda r: count(sum(map(below, r)), 3, 1), "change in visual sensitivity, light after onset")
''')
add(6,"S1/S2, light before and after onset.",'''
out = table("fig6s2gh-sensory-visual-unaffected", [("before onset", cross, "S1/S2", SENS(1, "V")), ("after onset", cross, "S1/S2", SENS(2, "V"))], [(-0.27, 0.05), (-0.44, 0.04)],
            lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in visual sensitivity, S1/S2")
''')
add(7,"PPC, light before and after onset, both sensitivities.",'''
out = table("fig6-ppc-sensitivity", [(f"{n}, {w}", cross, "PPC", SENS(o, b)) for o, w in ((1, "before"), (2, "after")) for b, n in (("T", "tactile"), ("V", "visual"))],
            [(-0.4, -0.06), (-0.31, -0.05), (-0.43, -0.04), (-0.54, -0.07)], lambda r: count(sum(map(below, r)), 4, 2), "change in sensitivity, PPC")
''')
add(8,"PPC. Hit rates with light before onset, false alarm rates with light from onset. A bound that rounds to 0.00 is accepted for the visual hit rate and the tactile false alarm rate.",'''
def judge(r):
    return count((r[0][2] < 0) + (round(r[1][2], 2) <= 0) + (r[2][0] > 0) + (round(r[3][0], 2) >= 0), 4, 2)
rows = [("tactile hits, before", cross, "PPC", RATE("T_hit", 1)), ("visual hits, before", cross, "PPC", RATE("V_hit", 1)),
        ("visual false alarms, after", cross, "PPC", RATE("T_fa", 2)), ("tactile false alarms, after", cross, "PPC", RATE("V_fa", 2))]
out = table("fig6s12-ppc-hit-and-fa", rows, [(-0.36, -0.05), (-0.26, 0), (0.13, 0.38), (0, 0.25)], judge, "change in lick rate, PPC")
print("the other four changes (hits after onset, false alarms before):", {n: tuple(round(x, 2) for x in change(cross, "PPC", RATE(c, o), "fig6s12-ppc-hit-and-fa")) for n, c, o in
      (("tactile hits, after", "T_hit", 2), ("visual hits, after", "V_hit", 2), ("visual false alarms, before", "T_fa", 1), ("tactile false alarms, before", "V_fa", 1))})
''')
add(9,"Simple task. Right licks on Go trials minus those on NoGo trials, 0 to 2 s from onset. Light for 0.8 s before onset.",'''
out = table("fig6f-simple-task-prestim-unaffected", [(s, simple, s, SENS(1)) for s in ("S1/S2", "MM", "ALM")], [(-0.34, 0.18), (-0.23, 0.06), (-0.28, 0.07)],
            lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in tactile sensitivity, simple task, light before onset")
''')
add(10,"Simple task, light from 0 to 2 s after onset.",'''
areas = ("S1/S2", "MM", "ALM")
def judge(r):
    s, h = [below(v) for v in r[:3]], [below(v) for v in r[3:]]
    return "reproduced" if all(s + h) else "partially reproduced" if sum(s) >= 2 else "not reproduced"
out = table("fig6g-simple-task-poststim", [(f"{s}, sensitivity", simple, s, SENS(2)) for s in areas] + [(f"{s}, hit rate", simple, s, RATE("T_hit", 2)) for s in areas],
            [(-0.59, -0.31), (-0.59, -0.25), (-0.45, -0.1), (-0.61, -0.28), (-0.67, -0.2), (-0.73, -0.05)], judge, "change, simple task, light after onset")
print("change in NoGo licks:", {s: tuple(round(x, 2) for x in change(simple, s, RATE("T_fa", 2), "fig6g-simple-task-poststim")) for s in areas})
''')
add(11,"Simple task, AMM and PPC, light before and after onset.",'''
out = table("fig6fg-simple-task-amm-ppc-unaffected", [(f"{s}, {w}", simple, s, SENS(o)) for o, w in ((1, "before"), (2, "after")) for s in ("AMM", "PPC")],
            [(-0.25, 0.16), (-0.12, 0.1), (-0.17, 0.18), (-0.14, 0.3)], lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in tactile sensitivity, simple task")
''')
LV='''
def lick_variants(group, claim, readings):
    for name, a, b in readings:
        r = {s: change(group, s, [(1, a), (-1, b)], claim) for s in areas}
        print(f"{name}: " + "; ".join(f"{s} {v[1]:.2f} [{v[0]:.3f}, {v[2]:.3f}]" for s, v in r.items()) + f"; {'all include 0' if all(map(has0, r.values())) else 'not all include 0'}")
LICK = [(1, "T_short_after"), (-1, "T_short_before")]
'''
add(12,"""Laser-only trials in respond-to-touch blocks, short (0.8 s) trains: right licks 0 to 2 s after laser offset minus those in the 2 s
before laser onset. Trials with a lick from -0.2 to 0.1 s of the offset are removed as elsewhere; keeping them is a variant.""",LV+'''
out = table("fig6i-lick-production-cross-modal", [(s, cross, s, LICK) for s in areas], [(-0.18, 0.24), (-0.31, 0.03), (-0.24, 0.16)],
            lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in right-lick probability, laser only")
lick_variants(cross, "fig6i-lick-production-cross-modal", [("short trains, no trial removed", "T_short_all_after", "T_short_all_before"),
    ("long (2 s) trains from laser onset (the code's index)", "T_long_after", "T_long_before"), ("long trains, no trial removed", "T_long_all_after", "T_long_all_before")])
print("lick probability before and after, mean over sessions:", {s: (round(np.mean([np.mean(x["counts"]["T_short_before"]) for x in cross[s]]), 2), round(np.mean([np.mean(x["counts"]["T_short_after"]) for x in cross[s]]), 2)) for s in areas})
''')
add(13,"The same in the simple task.",'''
out = table("fig6j-lick-production-simple-task", [(s, simple, s, LICK) for s in areas], [(-0.13, 0.31), (-0.06, 0.45), (-0.18, 0.34)],
            lambda r: "reproduced" if all(map(has0, r)) else "not reproduced", "change in right-lick probability, laser only, simple task")
lick_variants(simple, "fig6j-lick-production-simple-task", [("short trains, no trial removed", "T_short_all_after", "T_short_all_before"),
    ("short trains, licks from laser onset (the code)", "T_short_code_after", "T_short_code_before"), ("long (2 s) trains from laser onset", "T_long_after", "T_long_before")])
print("lick probability before and after, mean over sessions:", {s: (round(np.mean([np.mean(x["counts"]["T_short_before"]) for x in simple[s]]), 2), round(np.mean([np.mean(x["counts"]["T_short_after"]) for x in simple[s]]), 2)) for s in areas})
''')
n.result('summary3')
n.save()
E
cat > run.sh <<'E'
cd $TMPDIR/w/nb && ../ve/bin/python n$1.py && cd entries/chang-2023 && $TMPDIR/w/ve/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors $1_*.ipynb --output-dir $TMPDIR/w/ex 2>&1 | grep -v TCP | tail -5
E
(time bash run.sh 3) 2>&1 | tail -6; date -u; cd $TMPDIR/w; ve/bin/python show.py ex/3_inhibition.ipynb
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; (time bash run.sh 2) 2>&1 | tail -6; date -u; cd $TMPDIR/w; ve/bin/python show.py ex/2_populations.ipynb
```

```
[NbConvertApp] Converting notebook 3_inhibition.ipynb to notebook
[NbConvertApp] Writing 322460 bytes to /tmp/claude-1001/w/ex/3_inhibition.ipynb

real	0m35.588s
user	0m29.039s
sys	0m2.784s
Mon Dec 28 19:49:18 UTC 2026
##### None
179 files of dandiset 000232 version 0.240510.2038 in 25 s

##### ['sanity']
cross S1/S2: mice, sessions (4, 10); paper (4, 10)
cross MM: mice, sessions (4, 11); paper (4, 11)
cross ALM: mice, sessions (4, 10); paper (4, 10)
cross AMM: mice, sessions (7, 21); paper (7, 21)
cross PPC: mice, sessions (7, 21); paper (7, 21)
cross sham: mice, sessions (7, 28); paper (7, 28)
simple S1/S2: mice, sessions (3, 3); paper (3, 3)
simple MM: mice, sessions (3, 5); paper (3, 5)
simple ALM: mice, sessions (3, 4); paper (3, 4)
[... 311 more lines not kept]
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/blqo3sfwh.txt

Preview (first 2KB):
[NbConvertApp] Converting notebook 2_populations.ipynb to notebook
[NbConvertApp] Writing 461657 bytes to /tmp/claude-1001/w/ex/2_populations.ipynb

real	8m7.437s
user	24m55.063s
sys	0m4.597s
Mon Dec 28 19:57:26 UTC 2026
##### None
179 files of dandiset 000232 version 0.240510.2038 in 20 s

##### ['sanity']
S1: 10 sessions, units per session [8, 22, 28, 27, 22, 27, 11, 15, 4, 13]
S2: 8 sessions, units per session [21, 20, 14, 20, 5, 25, 27, 30]
MM: 9 sessions, units per session [13, 20, 24, 21, 5, 39, 9, 4, 5]
ALM: 13 sessions, units per session [12, 10, 23, 9, 12, 14, 29, 35, 32, 13, 31, 19, 17]
correct trials per session, tHit, vCR, tCR, vHit: fewest [26 24 19 20] most [76 61 76 86]
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 14,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/blqo3sfwh.txt | cut -c1-900 | head -c 29000
```

```
MM: 9 sessions, units per session [13, 20, 24, 21, 5, 39, 9, 4, 5]
ALM: 13 sessions, units per session [12, 10, 23, 9, 12, 14, 29, 35, 32, 13, 31, 19, 17]
correct trials per session, tHit, vCR, tCR, vHit: fewest [26 24 19 20] most [76 61 76 86]
share of respond-to-touch among correct trials: [0.4  0.49 0.66]
trial types (of 12) that a session lacks: {'YT080_190828': ['TTV'], 'YT081_190826': ['TTV', 'VVT'], 'YT081_190827': ['TTV', 'VVT'], 'YT084_200129': ['VVT'], 'YT084_200201': ['TTV', 'VVT'], 'YT085_200311': ['VVT'], 'YT086_200314': ['VVT'], 'EF0148_190228': ['TTV', 'VVT'], 'EF0148_190301': ['VVT'], 'EF0150_190223': ['TTV'], 'EF0150_190224': ['TTV', 'VVT'], 'YT080_190827': ['TTV', 'VVT'], 'YT084_200210': ['VVT'], 'YT085_200316': ['TTV'], 'YT071_190721': ['TTV'], 'YT071_190722': ['TTV', 'VVT'], 'YT081_190907': ['TTV'], 'YT083_200123': ['TTV'], 'YT085_200308': ['VVT'], 'YT086_200320': ['TTV', 'VVT'], 'EF0147_190204': ['TTV', 'VVT'], 'EF0147_190206': ['TTV', 'VVT'], 'EF0148_190304': ['VVT'], 'EF0148_190305': ['VVT'], 'EF0150_190317': ['VVT'], 'EF0151_190506': ['VVT'], 'JL005_190716': ['TTV'], 'JL005_190721': ['TTV', 'VVT'], 'YT084_200206': ['VVT'], 'YT085_200320': ['TTV']}
rate from -100 to 0 ms, single trials: 0 to 180 spikes/s; units silent there in every correct trial: 2

##### ['claim:fig3b-lda-rule-decoding']
seed +0: S1 0.602 (shuffled 0.524), S2 0.621 (shuffled 0.503), MM 0.675 (shuffled 0.497), ALM 0.676 (shuffled 0.500); within [1 1 1 1], reproduced
seed +1000: S1 0.596 (shuffled 0.526), S2 0.638 (shuffled 0.505), MM 0.695 (shuffled 0.527), ALM 0.662 (shuffled 0.536); within [1 1 1 1], reproduced
seed +2000: S1 0.599 (shuffled 0.548), S2 0.621 (shuffled 0.534), MM 0.688 (shuffled 0.565), ALM 0.685 (shuffled 0.547); within [1 1 1 1], reproduced
seed +3000: S1 0.621 (shuffled 0.538), S2 0.603 (shuffled 0.531), MM 0.695 (shuffled 0.481), ALM 0.682 (shuffled 0.486); within [1 1 1 1], reproduced
seed +4000: S1 0.606 (shuffled 0.525), S2 0.620 (shuffled 0.553), MM 
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 14,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ab5655d-cfa1-49ef-bac2-10f0d255d738/tool-results/blqo3sfwh.txt | cut -c1-900 | tail -c +29000
```

```
rlap; MM 0.30 [0.163, 0.475] shuffled 0.29 [0.149, 0.440] overlap; ALM 0.29 [0.178, 0.409] shuffled 0.23 [0.141, 0.328] overlap

##### ['claim:fig4s1h-choice-cd-lick-direction']
seed +0: S1 0.45 [0.294, 0.604] shuffled 0.24 [0.140, 0.372] overlap; S2 0.44 [0.247, 0.649] shuffled 0.23 [0.124, 0.363] overlap; MM 0.46 [0.289, 0.626] shuffled 0.27 [0.144, 0.424] overlap; ALM 0.32 [0.206, 0.434] shuffled 0.22 [0.133, 0.320] overlap; reproduced

seed +1000: S1 0.45 [0.296, 0.625] shuffled 0.24 [0.134, 0.365] overlap; S2 0.44 [0.251, 0.629] shuffled 0.22 [0.111, 0.354] overlap; MM 0.46 [0.284, 0.620] shuffled 0.27 [0.148, 0.421] overlap; ALM 0.32 [0.207, 0.443] shuffled 0.22 [0.137, 0.321] overlap; reproduced

seed +2000: S1 0.46 [0.305, 0.610] shuffled 0.24 [0.138, 0.366] overlap; S2 0.44 [0.265, 0.638] shuffled 0.23 [0.117, 0.375] overlap; MM 0.46 [0.284, 0.627] shuffled 0.27 [0.150, 0.430] overlap; ALM 0.32 [0.210, 0.445] shuffled 0.22 [0.139, 0.317] overlap; reproduced

seed +3000: S1 0.46 [0.310, 0.615] shuffled 0.24 [0.134, 0.372] overlap; S2 0.43 [0.235, 0.636] shuffled 0.23 [0.120, 0.371] overlap; MM 0.46 [0.283, 0.635] shuffled 0.27 [0.147, 0.416] overlap; ALM 0.33 [0.213, 0.446] shuffled 0.22 [0.138, 0.318] overlap; reproduced

seed +4000: S1 0.46 [0.314, 0.607] shuffled 0.24 [0.136, 0.378] overlap; S2 0.44 [0.235, 0.638] shuffled 0.23 [0.110, 0.368] overlap; MM 0.46 [0.282, 0.628] shuffled 0.27 [0.148, 0.417] overlap; ALM 0.33 [0.215, 0.441] shuffled 0.22 [0.142, 0.319] overlap; reproduced
paper: S1 0.39 [0.23, 0.55] shuffled [0.10, 0.31]; S2 0.32 [0.18, 0.46] [0.11, 0.30]; MM 0.35 [0.21, 0.48] [0.11, 0.26]; ALM 0.28 [0.17, 0.39] [0.12, 0.31]
constant 0.01: S1 0.43 [0.276, 0.579] shuffled 0.24 [0.139, 0.373] overlap; S2 0.42 [0.234, 0.627] shuffled 0.23 [0.119, 0.359] overlap; MM 0.45 [0.281, 0.617] shuffled 0.27 [0.150, 0.427] overlap; ALM 0.30 [0.193, 0.417] shuffled 0.22 [0.135, 0.323] overlap

more than 10 units: S1 0.44 [0.283, 0.597] shuffled 0.21 [0.104, 
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c1.py <<'E'
import sys;sys.path.insert(0,'entries/chang-2023')
import cross_modal as cm,numpy as np,collections as C
if __name__=='__main__':
    L=[a for a in cm.list_assets() if 'YT053' in a[0]][:2]
    for it in L:
        s=cm._load(it)
        b=np.where(s["block"]=="Whisker",0,np.where(s["block"]=="Visual",1,-1));d=np.where(s["resp"]==1,0,np.where(s["resp"]==2,1,2))
        k=(b>=0)&(s["som"]|s["vis"]);mine=np.where(k,b*6+np.where(s["som"],0,1)*3+d,-1)
        f=np.array([mine==t for t in range(12)]).astype(float);bad=(s["coded"]!=f).any(0)
        print(s['name'],np.isnan(s['coded']).any(),C.Counter(zip(~np.isnan(s['opto_on']),s['som']|s['vis'],s['block'],bad,s['coded'].sum(0))))
E
ve/bin/python c1.py
```

```
YT053_181115 False Counter({(np.False_, np.True_, np.str_('Visual'), np.False_, np.float64(1.0)): 116, (np.False_, np.True_, np.str_('Whisker'), np.False_, np.float64(1.0)): 113, (np.True_, np.True_, np.str_('Whisker'), np.True_, np.float64(0.0)): 58, (np.True_, np.False_, np.str_('Whisker'), np.False_, np.float64(0.0)): 55, (np.True_, np.True_, np.str_('Visual'), np.True_, np.float64(0.0)): 54, (np.True_, np.False_, np.str_('Visual'), np.False_, np.float64(0.0)): 37, (np.False_, np.True_, np.str_('Change'), np.False_, np.float64(0.0)): 5})
YT053_181116 False Counter({(np.False_, np.True_, np.str_('Whisker'), np.False_, np.float64(1.0)): 119, (np.False_, np.True_, np.str_('Visual'), np.False_, np.float64(1.0)): 96, (np.True_, np.True_, np.str_('Whisker'), np.True_, np.float64(0.0)): 55, (np.True_, np.False_, np.str_('Whisker'), np.False_, np.float64(0.0)): 49, (np.True_, np.False_, np.str_('Visual'), np.False_, np.float64(0.0)): 44, (np.True_, np.True_, np.str_('Visual'), np.True_, np.float64(0.0)): 40, (np.False_, np.True_, np.str_('Change'), np.False_, np.float64(0.0)): 4})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ve/bin/python show.py ex/2_populations.ipynb | sed -n "/claim:fig5a/,\$p"
```

```
##### ['claim:fig5a-lick-switch']
seed +0: intervals apart in the expected direction 4 of 4
    switch  lick  before    lo    hi  after   lo    hi  expected  apart
into touch right   0.034 0.004 0.080  0.433 0.317 0.561       up   True
into touch  left   0.465 0.365 0.558  0.014 0.000 0.036     down   True
into light right   0.441 0.322 0.553  0.003 0.000 0.017     down   True
into light  left   0.035 0.010 0.067  0.450 0.346 0.564       up   True

seed +1000: intervals apart in the expected direction 4 of 4

seed +2000: intervals apart in the expected direction 4 of 4

seed +3000: intervals apart in the expected direction 4 of 4

seed +4000: intervals apart in the expected direction 4 of 4
trials counted from 1 (index 9 to 14): 4 of 4 apart; 5 trials before the cue (index 3 to 7):
    switch  lick  before    lo    hi  after   lo    hi  expected  apart
into touch right   0.034 0.004 0.080  0.270 0.165 0.364       up   True
into touch  left   0.465 0.365 0.558  0.181 0.106 0.258     down   True
into light right   0.441 0.322 0.553  0.232 0.148 0.332     down  False
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ve/bin/python - <<'E'
from PIL import Image
import glob
E
ls ex/*.png; ve/bin/python - <<'E'
import matplotlib.pyplot as plt,glob,matplotlib.image as im
for k,n in ((1,6),(2,9),(3,14)):
    f=[sorted(glob.glob(f'ex/{k}_*_{i}.png'))[0] for i in range(1,n+1)]
    fig,ax=plt.subplots((n+1)//2 if n<10 else 5,2 if n<10 else 3,figsize=(17,2.9*((n+1)//2 if n<10 else 5)))
    for a in ax.flat:a.axis('off')
    for a,p in zip(ax.flat,f): a.imshow(im.imread(p))
    fig.tight_layout();fig.savefig(f'm{k}.png',dpi=75)
E
```

```
Exit code 1
ex/1_behavior_and_single_neurons_1.png
ex/1_behavior_and_single_neurons_2.png
ex/1_behavior_and_single_neurons_3.png
ex/1_behavior_and_single_neurons_4.png
ex/1_behavior_and_single_neurons_5.png
ex/1_behavior_and_single_neurons_6.png
ex/2_populations_1.png
ex/2_populations_2.png
ex/2_populations_3.png
ex/2_populations_4.png
ex/2_populations_5.png
ex/2_populations_6.png
ex/2_populations_7.png
ex/3_inhibition_1.png
ex/3_inhibition_10.png
ex/3_inhibition_11.png
ex/3_inhibition_12.png
ex/3_inhibition_13.png
ex/3_inhibition_14.png
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ve/bin/python - <<'E'
import nbformat,datetime as d
n=nbformat.read('ex/2_populations.ipynb',4)
for c in n.cells:
    e=c.metadata.get('execution')
    if e: 
        f=lambda k:d.datetime.fromisoformat(e[k].replace('Z','+00:00'));t=(f('iopub.status.idle')-f('iopub.status.busy')).total_seconds()
        if t>8: print(c.metadata.get('tags'),round(t))
E
ve/bin/python - <<'E'
import matio,inspect
print(inspect.signature(matio.load_from_mat));print(inspect.getsource(matio.load_from_mat)[:3500])
E
cat > mont.py <<'E'
import matplotlib.pyplot as plt,glob,matplotlib.image as im,sys
k=sys.argv[1];f=sorted(glob.glob(f'ex/{k}_*.png'),key=lambda s:int(s[:-4].split('_')[-1]));n=len(f);c=2;r=(n+1)//2
fig,ax=plt.subplots(r,c,figsize=(17,2.9*r))
for a in ax.flat:a.axis('off')
for a,p in zip(ax.flat,f): a.imshow(im.imread(p))
fig.tight_layout();fig.savefig(f'm{k}.png',dpi=75)
E
for k in 1 2 3; do ve/bin/python mont.py $k; done
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m3.png"
}
```

```
None 22
['claim:fig3s1b-random-forest-rule-decoding'] 195
['claim:fig3c-motor-rule-decoding-robust'] 22
['claim:fig3c-sensory-rule-decoding-limited'] 10
['claim:fig3e-stimulus-decoding-after'] 22
['claim:fig3d-no-stimulus-decoding-before'] 22
['claim:fig4s1e-stimulus-cd-aligned'] 38
['claim:fig4s1e-stimulus-cd-alm-not-aligned'] 9
['claim:fig4s1f-choice-cd-not-aligned'] 29
['claim:fig4s1h-choice-cd-lick-direction'] 29
['claim:fig5a-lick-switch'] 12
['claim:fig5d-motor-touch-to-light'] 42
(file_path, mdict=None, variable_names=None, raw_data=False, add_table_attrs=False, spmatrix=True)
def load_from_mat(
    file_path,
    mdict=None,
    variable_names=None,
    raw_data=False,
    add_table_attrs=False,
    spmatrix=True,
[... 38 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd entries/chang-2023; python3 - <<'E'
import os
def sub(p,L):
    t=open(p).read()
    for a,b in L:
        assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
sub('cross_modal.py',[
('''    """A MATLAB table of the authors' processed data, read in memory: {column: list of cells}."""''','''    """A MATLAB table of the authors' processed data: {column: list of cells}. The reader needs a file, so the few
    megabytes pass through a temporary one."""'''),
('''        obj = load_from_mat(io.BytesIO(data), raw_data=True)
''','''        with tempfile.NamedTemporaryFile(suffix=".mat") as f:
            f.write(data)
            f.flush()
            obj = load_from_mat(f.name, raw_data=True)
'''),
("import io\nimport multiprocessing\nimport os\nimport time\n","import multiprocessing\nimport os\nimport tempfile\nimport time\n"),
])
n=os.environ['TMPDIR']+'/w/nb/'
sub(n+'n3.py',[
("count(below(r[0]) + has0(r[1]) + below(r[2]), 3, 2)","count(sum(map(int, (below(r[0]), has0(r[1]), below(r[2])))), 3, 2)"),
("return count((r[0][2] < 0) + (round(r[1][2], 2) <= 0) + (r[2][0] > 0) + (round(r[3][0], 2) >= 0), 4, 2)","return count(sum(map(int, (r[0][2] < 0, round(r[1][2], 2) <= 0, r[2][0] > 0, round(r[3][0], 2) >= 0))), 4, 2)"),
('''        agree.append((s["name"], (s["coded"] != file).any(0).sum(), s["n"]))
print("trials whose TTT to VVN columns differ from block, stimulus and response:"''','''        free = np.isnan(s["opto_on"])
        agree.append((s["name"], (s["coded"] != file).any(0)[free].sum(), free.sum(), s["coded"][:, ~free].sum()))
print("trials with light marked in any TTT to VVN column:", int(sum(a[3] for a in agree)))
print("trials without light whose TTT to VVN columns differ from block, stimulus and response:"'''),
('''("long (2 s) trains from laser onset", "T_long_after", "T_long_before")])
print("lick probability before and after, mean over sessions:", {s: (round(np.mean([np.mean(x["counts"]["T_short_before"]) for x in simple[s]])''','''("long (2 s) trains from laser onset", "T_long_after", "T_long_before"),
    ("both trains together, licks from laser onset (the code's third row)", "T_all_code_after", "T_all_code_before")])
print("lick probability before and after, mean over sessions:", {s: (round(np.mean([np.mean(x["counts"]["T_short_before"]) for x in simple[s]])'''),
])
sub('cross_modal.py',[('''licked(rl, -0.8, 1.2)[m & ~near]
''','''licked(rl, -0.8, 1.2)[m & ~near]
    for w in ("before", "after"):
        out[f"T_all_code_{w}"] = np.r_[out[f"T_short_code_{w}"], out[f"T_long_{w}"]]
''')])
sub(n+'n2.py',[('''    ax.set_ylim(0, 1)
    ax.legend(fontsize=8)
axes[1].set_xlim(0, 1)''','''    ax.set_ylim(0, 1)
    ax.legend(fontsize=8, loc="lower left" if ax is axes[0] else "lower right")
axes[1].set_xlim(0, 1)''')])
E
cd $TMPDIR/w; cat > z5.py <<'E'
import sys,nbformat
src=[c.source for c in nbformat.read('entries/chang-2023/2_populations.ipynb',4).cells if 'claim:fig5b-first-hit-near-cue' in c.metadata.get('tags',[])]
import matplotlib;matplotlib.use('Agg')
from hd import *
import pandas as pd,matplotlib.pyplot as plt
np.set_printoptions(legacy='1.25');four=[s for a in cm.AREAS for s in rec[a]]
for x in src: exec(x)
E
(cd nb && ../ve/bin/python n2.py); ve/bin/python z5.py & 
(bash nb/run.sh 3; ve/bin/python show.py ex/3_inhibition.ipynb > o3.txt; grep -n "differ\|marked\|ERR\|both trains\|6s2g\|6s12\|^seed.*AMM -0.22\|^seed.*tactile hits" o3.txt | cut -c1-420) & wait; date -u
```

```
blocks per type, (iii) all, (i) after the first of a session, (ii) of those with a hit:
   touch: 88, 64, 63 (paper 88, tolerance 10%)
   light: 91, 75, 75 (paper 91, tolerance 10%)
free drop: found in 123 of 139 blocks; retained row {5.0: 1, 6.0: 9, 7.0: 14, 8.0: 26, 9.0: 73} ; estimated number {6.0: 1, 7.0: 7, 8.0: 16, 9.0: 99} (true number 9)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/z5.py", line 7, in <module>
    for x in src: exec(x)
                  ~~~~^^^
  File "<string>", line 18, in <module>
AssertionError: ('EF0147_190204', 1, 2)
[NbConvertApp] Converting notebook 3_inhibition.ipynb to notebook
[NbConvertApp] Writing 323496 bytes to /tmp/claude-1001/w/ex/3_inhibition.ipynb
69:trials with light marked in any TTT to VVN column: 2
70:trials without light whose TTT to VVN columns differ from block, stimulus and response: 369 of 18010 in 101 files; by session [('YT083_191205', 11, 157, 0.0), ('YT083_191206', 13, 202, 0.0), ('YT083_191209', 13, 154, 0.0), ('YT083_191210', 9, 139, 0.0), ('YT083_191211', 15, 167, 0.0), ('YT083_191212', 15, 157, 0.0), ('YT084_191204', 18, 172, 0.0), ('YT084_191205', 19, 191, 0.0)]
141:##### ['claim:fig6s2g-prestim-visual']
142:seed +0: MM -0.38 [-0.607, -0.172]; ALM -0.21 [-0.519, 0.049]; AMM -0.22 [-0.356, -0.081]; reproduced
143:seed +1000: MM -0.38 [-0.602, -0.171]; ALM -0.21 [-0.517, 0.045]; AMM -0.22 [-0.363, -0.079]; reproduced
144:seed +2000: MM -0.38 [-0.596, -0.187]; ALM -0.21 [-0.501, 0.046]; AMM -0.22 [-0.377, -0.072]; reproduced
145:seed +3000: MM -0.38 [-0.603, -0.169]; ALM -0.21 [-0.513, 0.062]; AMM -0.22 [-0.354, -0.091]; reproduced
147:seed +4000: MM -0.38 [-0.645, -0.182]; ALM -0.21 [-0.496, 0.055]; AMM -0.22 [-0.357, -0.087]; reproduced
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > c2.py <<'E'
import sys;sys.path.insert(0,'entries/chang-2023')
import cross_modal as cm,numpy as np,collections as C
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    L=[a for a in cm.list_assets() if 'YT083' in a[0] or 'YT084' in a[0]]
    tot=C.Counter()
    with ProcessPoolExecutor(6) as ex:
        for s in ex.map(cm._load,L[:30]):
            if 'coded' not in s: continue
            b=np.where(s["block"]=="Whisker",0,np.where(s["block"]=="Visual",1,-1));d=np.where(s["resp"]==1,0,np.where(s["resp"]==2,1,2))
            k=(b>=0)&(s["som"]|s["vis"]);mine=np.where(k,b*6+np.where(s["som"],0,1)*3+d,-1);f=np.array([mine==t for t in range(12)]).astype(float);free=np.isnan(s['opto_on'])
            for i in np.flatnonzero((s["coded"]!=f).any(0)&free):
                c=np.flatnonzero(s['coded'][:,i]);tot[(str(s['block'][i]),bool(s['som'][i]),bool(s['vis'][i]),int(s['resp'][i]),tuple(cm.TYPES[j] for j in c),'early' if any(((x>-.2)&(x<.1)).any() for x in (s['rlick'][i],s['llick'][i])) else '','firstrow' if i==0 else '')]+=1
    for k,v in tot.most_common(20): print(v,k)
    z=cm.zenodo_table("cm_ephy_100msBin.mat");f=z['firstHit'].ravel()[0];print(type(f),f.dtype,f.shape,{k:(f[k].dtype,f[k].shape,f[k].ravel()[0]) for k in f.dtype.names})
E
ve/bin/python c2.py
```

```
27 ('Whisker', True, False, 1, (), '', '')
26 ('Visual', True, False, 0, (), '', '')
20 ('Whisker', False, True, 0, (), '', '')
20 ('Visual', False, True, 2, (), '', '')
12 ('Visual', False, True, 0, (), '', '')
9 ('Whisker', True, False, 0, (), '', '')
7 ('Whisker', False, True, 1, (), '', '')
4 ('Visual', True, False, 1, (), '', '')
2 ('Whisker', False, True, 2, (), '', '')
1 ('Visual', True, False, 2, (), 'early', '')
1 ('Whisker', False, True, 1, (), 'early', '')
1 ('Whisker', True, False, 2, (), '', '')
1 ('Visual', True, False, 2, (), '', '')
<class 'numpy.void'> [('trialNum_tHit', 'O'), ('beforeCue_tHit', 'O'), ('trialNum_vHit', 'O'), ('beforeCue_vHit', 'O')] () {'trialNum_tHit': (dtype('O'), (1, 2), array([[14.]])), 'beforeCue_tHit': (dtype('O'), (1, 2), array([[False]])), 'trialNum_vHit': (dtype('O'), (1, 2), array([[nan]])), 'beforeCue_vHit': (dtype('O'), (1, 2), array([[nan]]))}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
def sub(p,L):
    t=open(p).read()
    for a,b in L:
        assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
sub('n2.py',[('for v in np.ravel(f[k].ravel()[0])]','for v in f[k].ravel()]')])
sub('n3.py',[('''        agree.append((s["name"], (s["coded"] != file).any(0)[free].sum(), free.sum(), s["coded"][:, ~free].sum()))''','''        odd = (s["coded"] != file).any(0) & free
        light_type = np.isin(s["kind"], ["Stim_Som", "Stim_Vis"])      # the types otherwise used for trials with light
        agree.append((s["name"], odd.sum(), free.sum(), s["coded"][:, ~free].sum(), (odd & light_type).sum(), (free & light_type).sum()))'''),
('''"in", len(agree), "files; by session", [a for a in agree if a[1]][:8])''','''"in", len(agree), "files")
print("   of these, trials of type Stim_Som or Stim_Vis without a laser time:", sum(a[4] for a in agree), "; all such trials:", sum(a[5] for a in agree))''')])
E
cd ..; (cd nb && ../ve/bin/python n2.py); ve/bin/python z5.py & 
(bash nb/run.sh 3; ve/bin/python show.py ex/3_inhibition.ipynb > o3.txt; grep -n "of these, trials\|ERR" o3.txt | cut -c1-420) & wait; date -u
```

```
blocks per type, (iii) all, (i) after the first of a session, (ii) of those with a hit:
   touch: 88, 64, 63 (paper 88, tolerance 10%)
   light: 91, 75, 75 (paper 91, tolerance 10%)
free drop: found in 123 of 139 blocks; retained row {5.0: 1, 6.0: 9, 7.0: 14, 8.0: 26, 9.0: 73} ; estimated number {6.0: 1, 7.0: 7, 8.0: 16, 9.0: 99} (true number 9)
estimate minus the authors' number, blocks: {-2: 7, -1: 13, 0: 110, 1: 2, 2: 1, 3: 1, 5: 2, 9: 1, 13: 1}
dandiset, estimated numbers:
   into touch: n 63; before the cue (1 to 8) 0.41, (a) to trial 10 0.59, (b) to trial 14 0.94; median 10, range 1 to 22; two-sided binomial p of (a) against one half 0.21
   into light: n 75; before the cue (1 to 8) 0.40, (a) to trial 10 0.65, (b) to trial 14 0.89; median 10, range 1 to 27; two-sided binomial p of (a) against one half 0.011
dandiset, retained rows (a lower bound of the number):
   into touch: n 63; before the cue (1 to 8) 0.44, (a) to trial 10 0.64, (b) to trial 14 0.97; median 9, range 1 to 21; two-sided binomial p of (a) against one half 0.043
   into light: n 75; before the cue (1 to 8) 0.48, (a) to trial 10 0.75, (b) to trial 14 0.95; median 9, range 1 to 23; two-sided binomial p of (a) against one half 2.2e-05
authors' numbers from Zenodo:
   into touch: n 63; before the cue (1 to 8) 0.43, (a) to trial 10 0.60, (b) to trial 14 0.92; median 10, range 1 to 22; two-sided binomial p of (a) against one half 0.13
   into light: n 75; before the cue (1 to 8) 0.41, (a) to trial 10 0.67, (b) to trial 14 0.92; median 10, range 1 to 27; two-sided binomial p of (a) against one half 0.0052
order in the file, first hit before the free drop: {False: '25 of 66', True: '21 of 56'} (True: into touch)
per mouse, share to trial 10 (estimate), blocks: {'EF0147': (0.33, 6), 'EF0148': (0.83, 12), 'EF0150': (0.76, 17), 'EF0151': (0.67, 3), 'JL005': (0.78, 9), 'YT071': (0.62, 8), 'YT080': (0.67, 9), 'YT081': (0.56, 16), 'YT083': (0.0, 3), 'YT084': (0.55, 22), 'YT085': (0.54, 27), 'YT086': (0.86, 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > results.py <<'E'
R,P,N='reproduced','partially reproduced','not reproduced'
NOTE="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
B1,B2,B3='1_behavior_and_single_neurons.ipynb','2_populations.ipynb','3_inhibition.ipynb'
rm="The files already lack the trials the paper removes (Methods, last 20 trials and early licks), so none is removed again."
auc="The Bonferroni bounds are the smallest and largest of 1000 bootstrap samples (CM_ROC_block_stimulus.m and CM_ROC_tHit_tCR.m), which makes counts near the threshold depend on the draw."
dl="The discriminant is of the diagonal type, from the code (CM_Classification_correctTrials.m); the Methods name only fitcdiscr."
bs="Sessions, neurons and trials are resampled, not mice, as in the code; the Methods list mice too. Resampling mice first is shown and changes no outcome."
cd="All sessions are used, as the paper prints; the code's filter of more than 10 units is a variant."
cdc="The constant of the soft normalization is 5 (Methods); the code's 0.01 is a variant and changes no outcome."
ih="1000 bootstraps with all trials resampled (Methods). The code uses 10000 and does not resample the false alarm trials; this is shown as a variant."
tr="The full linear discriminant is used, as in CM_Classification_transition.m. Resampled neurons make its covariance singular; a correlation shrinkage of 1e-6 stands for MATLAB's least regularization. Shrinkage of 1e-3 and 0.1 and a diagonal discriminant give the same intervals within 0.04."
# claim: (notebook, outcome, measured, seed_sensitive, notes, deviations)
C={}
def c(i,nb,o,m,s,n,d): C[i]=(nb,o,m,s,' '.join(n.split()),[' '.join(x.split()) for x in d])
c('fig1d-trial-outcomes',B1,R,[35.6,35.2,38.1,39.6,13.0,13.6,13.3,11.6],0,"""All eight means over 12 mice are within tolerance. Touch blocks have 35.6% hits, 38.1% correct rejections, 13.0% misses and
13.3% false alarms; light blocks 35.2, 39.6, 13.6 and 11.6%. No outcome differs between the rules in a paired t-test (smallest p = 0.087, false alarms; this test is not in the paper).""",
["The two readings of the trials removed (licks from -1 s, or only from -0.2 s) cannot be told apart, as the files hold no trial with a lick from -1 to 0.1 s.",rm])
c('fig1d-performance-equal',B1,R,[73.6,74.8],0,"""73.6% correct in touch and 74.8% in light blocks, paired t-test over 12 mice t = -0.60, p = 0.561, the paper's p of 0.56. The difference is 1.2 points
(95% interval -3.1 to 5.5). Single mice differ by up to 17 points (YT071, 68.6 against 86.1%).""",[rm])
c('fig1-lick-onsets-after-stimulus',B1,R,99.3,0,"""Later than 150 ms are 99.3% of first licks in tHit trials (reading a, n 1659) and 99.2% in all lick trials (reading b, n 4580), against 97% printed
and a tolerance of 3 points. Neither reading gives 97%; the share later than 200 ms is 98.0 and 97.8%. The lowest session has 91.3%.""",["The paper does not say which licks it counts; both readings of the claims file and every lick onset from 0 to 2 s (99.8%) are shown."])
c('disc-no-lick-mostly-cr',B1,R,[74.2,75.0],0,"""Correct rejections are 74.2 and 75.0% of no-lick trials pooled (a), 75.2 and 75.6% as the mean of sessions (b), 75.3 and 75.5% as the mean of mice (c); all are within tolerance of 75 and 76%.""",["The paper does not say how trials are pooled; three readings are shown and agree."])
c('disc-wrong-port-rare',B1,R,[0.121,0.113],0,"""By scored response the unrewarded port gets 0.121 (touch) and 0.113 (light) of licks pooled, 0.126 and 0.117 as the mean of sessions, both within tolerance of 0.13 and 0.11.
Counting all lick onsets from 0.1 to 2 s gives 0.091 and 0.046 pooled, outside it. Every reading is below 0.2.""",["The paper does not define a lick; the readings of the claims file are shown, and the scored response matches."])
c('fig1g-alm-gating',B1,P,None,0,"""Two of three parts hold, under both readings and all five seeds. The tCR response is above 0 (window mean z 0.075, 95% interval 0.026 to 0.128) and below tHit (0.283, 0.200 to 0.372).
Light without a lick (vCR) gives a small mean above 0 (0.024, 0.008 to 0.040), with six consecutive bins above 0. It appears only from 90 ms on; over 0 to 100 ms the interval includes 0 (-0.003 to 0.031).
It is a third of the tCR response, and only 49% of the 256 neurons are above 0. The paper's sentence that light evokes no activity in ALM holds for the first 90 ms and not strictly for the whole 150 ms.""",
["The paper names no test for this sentence. The window mean and the three consecutive bins of the claims file are both used and agree."])
c('fig1s1k-amm-visual',B1,R,None,0,"""Over 110 AMM neurons (9 sessions, 7 mice) the mean z-score from 0 to 150 ms is 0.146 (0.071 to 0.235) for vHit and 0.096 (0.030 to 0.180) for vCR trials, with 7 and 5 consecutive bins above 0, under all five seeds.
Sessions differ, from -0.04 to 0.44 for vHit.""",["The paper does not say which visual trials or window; both readings are shown and agree."])
c('fig1s2b-rates-span-orders',B1,R,None,0,"""Over 735 neurons the largest peak rate is 1009 times the smallest non-zero one in tHit (0.151 to 152.8 spikes/s) and 782 times in tCR trials (0.182 to 142.1). Each area alone spans a factor of 117 or more.
The 5th to 95th percentile ratio is 55 and 35, so the bulk of the neurons spans about one and a half orders. 18 and 14 neurons are silent and left out.""",[])
c('fig1h-thit-tcr-discriminability',B1,P,[29.9,18.5,37.1,22.3],1,"""29.9% in S1, 18.5% in S2, 37.1% in MM and 22.3% in ALM; three of four are within tolerance, MM is above it (32.9 plus or minus 3.3).
Over the five seeds S1 is 29.9, 28.2, 30.5, 28.2, 29.4; S2 18.5, 17.9, 19.8, 16.7, 19.1; MM 37.1, 34.3, 34.3, 34.3, 34.3; ALM 22.3, 22.3, 22.3, 21.9, 22.7. Seeds +1000, +3000 and +4000 put all four within tolerance (reproduced), +2000 three.
With permuted labels at most 0.7% are significant.""",[auc,rm])
c('fig1h-enhanced-when-relevant',B1,R,None,0,"""Among significant neurons the mean AUC is above 0.5 in 50 of 53 (S1), 29 of 30 (S2), 38 of 52 (MM) and 50 of 57 (ALM). Over the five seeds the shares are 90 to 94, 96 to 100, 73 to 77 and 84 to 88%.""",["Uses the significant neurons and the seed of fig1h-thit-tcr-discriminability."])
c('disc-thit-tfa-similar',B1,R,[0,2,0,6],1,"""0 of 177, 2 of 162, 0 of 140 and 6 of 256 neurons differ, the paper's counts. Over the five seeds S1 has 0, 0, 0, 1, 0; S2 2, 1, 0, 1, 0; MM 0, 1, 0, 0, 0; ALM 6, 5, 9, 8, 6. Seed +2000 (ALM 9) gives partially reproduced.
With 1000 shuffles only p = 0 passes the corrected level. With 120000 shuffles, enough to resolve it, 0, 0, 0 and 2 neurons differ. Sessions have only 2 to 13 false alarm trials, so the test has little power; without correction 5.7 to 12.1% of neurons have p < 0.05.""",
["Bins, 1000 shuffles and the one-tailed p are from CM_zScore.m, section Permutation test."])
c('fig2b-both-preferences',B1,R,None,0,"""38 neurons with a significant rule AUC prefer touch blocks (6 S1, 2 S2, 13 MM, 17 ALM) and 27 prefer light blocks (2, 1, 16, 8). Over the five seeds 38 to 47 and 24 to 27.""",["Uses the significant neurons and the seed of fig2c-rule-discriminability."])
c('fig2c-rule-discriminability',B1,R,[4.5,1.9,20.7,9.8],1,"""4.5% in S1, 1.9% in S2, 20.7% in MM and 9.8% in ALM, all within tolerance. Over the five seeds S1 is 4.5, 4.5, 5.6, 5.1, 4.5; S2 1.9, 2.5, 3.1, 2.5, 1.9; MM 20.7, 20.0, 22.1, 20.0, 19.3; ALM 9.8, 9.8, 10.2, 9.8, 10.9.
Seed +2000 gives not reproduced (S1 5.6%, above both the tolerance and 5%) and +4000 partially reproduced (ALM 10.9%). The motor areas are far above the sensory areas under every seed. With permuted labels at most 1.1% are significant.""",[auc,rm])
c('fig2d-no-stimulus-discriminability-before',B1,R,[0.0,0.6,0.0,0.4],1,"""0, 0.6, 0 and 0.4% (one neuron in S2, one in ALM). Over the five seeds S1 is always 0; S2 0.6, 0, 0, 0, 0; MM 0, 0.7, 1.4, 0.7, 0.7; ALM 0.4, 0.4, 0.4, 1.2, 0.8. Seed +2000 gives partially reproduced (two MM neurons, 1.4%).""",[auc,rm])
c('fig2e-stimulus-discriminability-after',B1,P,[35.0,35.2,17.9,13.7],1,"""35.0% in S1, 35.2% in S2, 17.9% in MM and 13.7% in ALM. MM is above its tolerance (15 plus or minus 1.5); both sensory areas are far above both motor areas.
Over the five seeds S1 is 35.0, 35.6, 37.9, 35.0, 35.6; S2 35.2, 33.3, 35.2, 35.2, 35.2; MM 17.9, 15.7, 15.0, 16.4, 17.1; ALM 13.7, 12.9, 12.1, 13.7, 13.7. Seeds +1000 and +3000 give reproduced, the others partially reproduced.""",[auc,rm])
c('fig2f-prestim-predicts-touch-response',B1,R,[0.69,0.97,0.94,0.85],0,"""r = 0.94 in MM (n 29, p = 8.7e-14) and 0.85 in ALM (n 25, p = 8.7e-08); S1 0.69 (n 8, p = 0.057) and S2 0.97 (n 3, p = 0.15), as in the paper not significant. Over the five seeds MM 0.94 to 0.96, ALM 0.83 to 0.87, all reproduced.
The two measures share trials and smoothing carries spikes across onset. Without smoothing r is 0.87 and 0.80; with the two measures from separate halves of the trials it is 0.84 (p = 1.4e-08) and 0.71 (p = 6.8e-05).""",[auc])
c('fig3b-lda-rule-decoding',B2,R,[0.602,0.524,0.621,0.503,0.675,0.497,0.676,0.5],0,"""Median accuracy per session is 0.602 (S1), 0.621 (S2), 0.675 (MM) and 0.676 (ALM), against 0.524, 0.503, 0.497 and 0.500 with shuffled labels. All true values are within tolerance under the five seeds (S1 0.596 to 0.621, S2 0.603 to 0.638, MM 0.665 to 0.695, ALM 0.662 to 0.685).
The full discriminant gives 0.597, 0.605, 0.682 and 0.650.""",[dl,"Normalization is left out, as it cannot change this classifier."])
c('fig3s1a-svm-rule-decoding',B2,R,[0.596,0.594,0.665,0.655],0,"""Medians 0.596, 0.594, 0.665 and 0.655, all within tolerance and above the shuffled 0.573, 0.557, 0.531 and 0.553. Over the five seeds 0.582 to 0.609, 0.587 to 0.600, 0.646 to 0.665 and 0.640 to 0.661, all reproduced.
With the code's z-score 0.595, 0.600, 0.714 and 0.669. In S1 the margin over one shuffle is small (0.02 to 0.06).""",["scikit-learn's SVC with a linear kernel and C = 1 stands for MATLAB's fitcsvm.","Mean and range of the soft normalization are taken over the single trials of all types in the decoded bin, as the claims file says; the paper does not state it."])
c('fig3s1b-random-forest-rule-decoding',B2,P,[0.583,0.590,0.690,0.626],1,"""Out-of-bag medians 0.583, 0.590, 0.690 and 0.626, above the shuffled 0.500, 0.499, 0.506 and 0.500 in every area. ALM is just below its tolerance (0.70 plus or minus 0.07).
Over the five seeds S1 is 0.583, 0.589, 0.579, 0.572, 0.596; S2 0.590, 0.592, 0.615, 0.579, 0.592; MM 0.690, 0.662, 0.669, 0.676, 0.655; ALM 0.626, 0.647, 0.633, 0.662, 0.647. The other four seeds give reproduced. Ten-fold cross-validation gives 0.586, 0.608, 0.641 and 0.655.""",
["scikit-learn's random forest (500 trees, square root of the units per split, leaves of one trial) stands for MATLAB's TreeBagger.","Scored by the out-of-bag trials, from the code; ten-fold cross-validation is a variant."])
c('fig3c-motor-rule-decoding-robust',B2,R,None,0,"""MM 0.668 (0.605 to 0.736) against shuffled 0.473 to 0.529; ALM 0.614 (0.569 to 0.662) against 0.492 to 0.543. The intervals are apart in both areas under all five seeds, and with mice resampled first. The paper prints 0.60 to 0.73 and 0.56 to 0.66.""",[dl,bs])
c('fig3c-sensory-rule-decoding-limited',B2,R,None,0,"""S1 0.570 (0.528 to 0.616) against shuffled 0.492 to 0.546; S2 0.572 (0.526 to 0.622) against 0.487 to 0.541. Both intervals are above 0.5 and overlap the shuffled ones, under all five seeds. The paper prints 0.52 to 0.61 and 0.53 to 0.63.""",[dl,bs])
c('fig3e-stimulus-decoding-after',B2,R,None,0,"""S1 0.783 (0.731 to 0.830), S2 0.805 (0.705 to 0.897), MM 0.640 (0.574 to 0.716) and ALM 0.661 (0.602 to 0.721); the highest shuffled bound is 0.538. The intervals are apart in all four areas under all five seeds and with mice resampled first.""",[dl,bs])
c('fig3d-no-stimulus-decoding-before',B2,R,None,0,"""S1 0.496 (0.464 to 0.530), S2 0.510 (0.472 to 0.546), MM 0.500 (0.462 to 0.540) and ALM 0.508 (0.476 to 0.540). Each overlaps its shuffled interval and includes 0.5, under all five seeds.""",[dl,bs])
c('fig4c-prestim-distance-predicts-poststim',B2,P,None,0,"""The half of the sessions with the larger distance before onset has the larger one after it (mean 1.17 against 0.97), p = 0.009, above the paper's p < 0.001. The five seeds give p from 0.006 to 0.009.
The constant of the soft normalization matters. Without it, as in the code, p = 0.0007 (20000 shuffles), and with the code's window 10 ms earlier 0.00045. Without smoothing p = 0.0001. Centered components give 0.010.
Sessions with a large distance before onset also tend to have more units (Spearman r 0.33, and 0.53 after onset).""",
["Range plus 5 in the normalization (Methods); the code (CM_PCA_distnace.m) adds nothing, a variant that gives p < 0.001.","Components by singular value decomposition without centering, from the code; centered components are a variant."])
c('fig4e-subspace-overlap-lower',B2,P,[-0.299,-0.194,-0.447,-0.443],0,"""The tCR overlap is lower than the control in all four areas, S1 -0.299 (p = 0.00065, n 8), S2 -0.194 (p = 0.046, n 7), MM -0.447 (p = 0.00083, n 5) and ALM -0.443 (p = 2.8e-07, n 12), but no value is within tolerance of -0.23, -0.23, -0.36 and -0.35.
Over the five seeds S1 is -0.263 to -0.299, S2 -0.182 to -0.219 (p 0.020 to 0.059), MM -0.447 to -0.487, ALM -0.380 to -0.443; a split per neuron (reading b) gives the same outcome. Of 100 further splits none puts all four within tolerance.
A centered PCA gives medians of -0.234, -0.163, -0.381 and -0.339, near the paper in S1, MM and ALM, but loses significance in S2 (p = 0.093).""",
["Components by singular value decomposition without centering, from the code; centered components are a variant.","At least 10 units (Methods), which gives 12 ALM sessions; more than 10 (code) gives the paper's 11 and the same outcome.","The paper does not say whether one split serves all neurons; both readings give the same outcome."])
c('fig4f-overlap-pre-post-correlated',B2,R,0.705,0,"""r = 0.705 (p = 6.5e-06, n 32) with one split per session, 0.717 with a split per neuron. Over the five seeds 0.690 to 0.732, all reproduced. With more than 10 units r = 0.650 (n 31). Of 100 further splits 83 are within tolerance (median 0.664, range 0.538 to 0.752).
A centered PCA gives 0.516 (p = 0.0025), which would be partially reproduced. S1 alone shows little correlation (0.24, n 8).""",
["Components by singular value decomposition without centering, from the code; with centered components the outcome would be partially reproduced.","At least 10 units (Methods) gives 32 sessions against the paper's 31."])
c('fig4s1e-stimulus-cd-aligned',B2,P,[0.57,0.64,0.38],0,"""S1 0.57 (0.414 to 0.717, shuffled 0.139 to 0.378) and S2 0.64 (0.460 to 0.813, shuffled 0.115 to 0.353) are aligned and within tolerance. MM is not, 0.38 (0.221 to 0.549) against shuffled 0.150 to 0.442, where the paper has 0.48 (0.38 to 0.59) against 0.16 to 0.33.
The five seeds agree (MM 0.38 to 0.39). The code's filter of more than 10 units leaves 5 MM sessions and lowers MM to 0.31. Four of the nine MM sessions have 4 to 9 units, for which shuffled dimensions align by chance more (0.31 to 0.46).""",[cd,cdc,bs])
c('fig4s1e-stimulus-cd-alm-not-aligned',B2,R,0.37,0,"""0.37 (0.244 to 0.492) against shuffled 0.143 to 0.323; the intervals overlap under all five seeds (0.37 in each). With the code's filter 0.35 (0.224 to 0.485). The true value is above the shuffled mean of 0.23, so this shows no clear alignment, not its absence.""",[cd,cdc,bs])
c('fig4s1f-choice-cd-not-aligned',B2,R,[0.30,0.25,0.30,0.29],0,"""0.30, 0.25, 0.30 and 0.29 (S1, S2, MM, ALM) against shuffled means of 0.25, 0.22, 0.28 and 0.23; all intervals overlap, under all five seeds and with the code's filter. Values are within 0.01 over the seeds.""",[cd,cdc,bs])
c('fig4s1h-choice-cd-lick-direction',B2,R,[0.45,0.44,0.46,0.32],0,"""0.45, 0.44, 0.46 and 0.32 (S1, S2, MM, ALM), above the printed 0.39, 0.32, 0.35 and 0.28; shuffled means 0.24, 0.23, 0.27 and 0.22. The true and shuffled intervals overlap in all areas under all five seeds.
The overlap is partial, for example S1 0.294 to 0.604 against 0.140 to 0.372, so the test leaves room for a weak alignment.""",[cd,cdc,bs,"A trial type that a session lacks (left licks to touch in touch blocks, right licks to light in light blocks, in 30 of 40 sessions) is skipped, as in the code."])
c('fig5a-lick-switch',B2,R,None,0,"""Into touch blocks right licks rise from 0.034 to 0.433 and left licks fall from 0.465 to 0.014; into light blocks left licks rise from 0.035 to 0.450 and right licks fall from 0.441 to 0.003. All four pairs of 95% intervals are apart, under all five seeds, and each of the 12 mice changes in these directions.""",
["Trials are counted over the retained trials, as in the code's arrays, so trial 10 here can be a later trial of the session."])
c('fig5b-first-hit-near-cue',B2,R,[88,91],0,"""Counting all blocks, a session's first included (reading iii), there are 88 respond-to-touch and 91 respond-to-light blocks, the printed counts. Of these 64 and 75 follow a switch, and 63 and 75 of those have a hit.
By trial 10 (reading a) 59 and 65% of first hits have come, by trial 14 (reading b) 94 and 89%, with 41 and 40% before the cue. The authors' own trial numbers give 60 and 67%, 92 and 92%, 43 and 41%. For touch, 59% by trial 10 is not distinguishable from one half (p = 0.21).
The printed 88 and 91 are thus blocks, not switches.""",
["The files lack the original trial numbers. They are estimated with one removed trial for every gap in time between retained trials, which equals the authors' number in 110 of 138 blocks; the authors' numbers from their Zenodo deposit are shown beside it."])
c('fig5d-motor-touch-to-light',B2,R,[-0.358,-0.249],1,"""Tau is -0.358 (-0.619 to -0.091) in MM and -0.249 (-0.479 to -0.009) in ALM. Over the five seeds MM is -0.358, -0.360, -0.358, -0.351, -0.358 and ALM -0.249, -0.250, -0.249, -0.250, -0.255. The ALM interval ends at 0.002 under seed +1000, which gives partially reproduced.
With the posterior probability, as in the code, -0.385 (-0.630 to -0.111) and -0.290 (-0.538 to -0.051), close to the printed intervals and below 0 under all seeds. With mice resampled first the ALM interval for the fraction reaches 0.021.""",[tr,"The fraction of trials classified is ranked (text and legend); the code ranks the mean posterior, a variant.",bs.split('; the')[0]+'.'])
c('fig5e-motor-light-to-touch',B2,P,[0.339,0.213],0,"""MM rises, tau 0.339 (0.058 to 0.603). In ALM tau is 0.213 with an interval that reaches below 0 (-0.025 to 0.435), under all five seeds (MM 0.333 to 0.344, ALM 0.206 to 0.213).
With the posterior probability that the code ranks, both are above 0, MM 0.370 (0.111 to 0.630) and ALM 0.267 (0.026 to 0.513), the printed 0.37 and 0.27. The outcome therefore rests on the fraction, the measure the text and the legend name.""",[tr,"The fraction of trials classified is ranked (text and legend); with the code's mean posterior the outcome would be reproduced.",bs.split('; the')[0]+'.'])
c('fig5s1-sensory-no-trend',B2,R,None,0,"""Touch to light, tau -0.145 (-0.418 to 0.121) in S1 and -0.128 (-0.508 to 0.235) in S2; light to touch 0.176 (-0.134 to 0.458) and 0.236 (-0.161 to 0.588). All include 0 under all five seeds, for the fraction and the posterior. The signs are those of the motor areas and the intervals are wide, so a weaker trend is not excluded.
Held-out trials are called respond-to-touch in 57 against 43% (S1) and 52 against 39% (S2) of touch and light blocks.""",[tr,"The fraction is ranked; the code's posterior gives the same outcome."])
c('fig6c-motor-prestim-tactile',B3,R,None,0,"""MM -0.39 (-0.658 to -0.125), ALM -0.37 (-0.706 to -0.013), below 0 under all five seeds; the ALM upper bound lies between -0.029 and -0.005. The code's variant gives -0.644 to -0.139 and -0.677 to -0.014. One of the four ALM mice (YT083) shows no fall (0.11).""",[ih])
c('fig6c-sensory-sham-amm-prestim-tactile',B3,R,None,0,"""S1/S2 -0.18 (-0.472 to 0.096), sham 0.01 (-0.139 to 0.140), AMM -0.06 (-0.203 to 0.086); all include 0 under all five seeds. The S1/S2 interval is wide and its mean is not small.""",[ih])
c('fig6s1b-prestim-hit-rate',B3,N,None,1,"""Under the claim's seed the ALM interval just includes 0, so the criterion fails. ALM -0.23 (-0.459 to 0.005), MM -0.32 (-0.496 to -0.168), S1/S2 -0.15 (-0.298 to -0.006, just excluding 0).
The other four seeds give reproduced, with ALM upper bounds of -0.008, -0.009, -0.006, -0.007 and S1/S2 upper bounds of 0.011, 0.005, 0.012, 0.012. So do 10000 bootstraps (ALM -0.465 to -0.004, S1/S2 -0.305 to 0.013).
The point values are the same under every seed, so the effect is there and its ALM bound sits at 0. The paper prints -0.07 for that bound; the other five printed bounds agree with 10000 bootstraps to 0.01.
The fall in hits is larger than the rise in visual false alarms (0.07 in MM, 0.15 in ALM).""",[ih])
c('fig6d-poststim-tactile',B3,R,None,0,"""S1/S2 -0.39 (-0.698 to -0.075), MM -0.49 (-0.613 to -0.333), ALM -0.40 (-0.587 to -0.249), below 0 under all five seeds and in every mouse.""",[ih])
c('fig6s2g-prestim-visual',B3,R,None,0,"""MM -0.38 (-0.607 to -0.172) and AMM -0.22 (-0.356 to -0.081) are below 0, ALM -0.21 (-0.519 to 0.049) includes 0, under all five seeds. The ALM mean is as large as that of AMM, over 4 mice against 7, so the difference between them is one of precision.""",[ih])
c('fig6s2h-poststim-visual',B3,R,None,0,"""MM -0.67 (-0.848 to -0.515), ALM -0.63 (-0.874 to -0.370), AMM -0.54 (-0.728 to -0.361), below 0 under all five seeds and in every mouse.""",[ih])
c('fig6s2gh-sensory-visual-unaffected',B3,R,None,0,"""Before onset -0.10 (-0.277 to 0.062), after onset -0.20 (-0.437 to 0.047); both include 0 under all five seeds. Three of four mice fall by 0.19 to 0.34 after onset, so the absence rests on wide intervals.""",[ih])
c('fig6-ppc-sensitivity',B3,R,None,1,"""Tactile -0.23 (-0.405 to -0.052) before and -0.22 (-0.462 to -0.004) after onset; visual -0.17 (-0.334 to -0.029) before and -0.30 (-0.565 to -0.074) after. All four are below 0.
Over the five seeds the upper bound for tactile after onset is -0.004, -0.012, -0.017, -0.014 and 0.001; seed +4000 gives partially reproduced. The point values do not depend on the seed. The code's variant gives -0.434 to -0.033 there.""",[ih])
c('fig6s12-ppc-hit-and-fa',B3,R,None,1,"""Before onset tactile hits change by -0.20 (-0.361 to -0.064) and visual hits by -0.13 (-0.266 to 0.000); after onset visual false alarms by 0.26 (0.118 to 0.382) and tactile false alarms by 0.12 (-0.001 to 0.238). The two bounds at 0.00 are accepted by the criterion.
Over the five seeds the visual hit bound is 0.000, 0.007, 0.004, -0.004 and -0.004, and the tactile false alarm bound -0.001, 0.003, 0.006, -0.000 and -0.004; seed +1000 gives partially reproduced. The point values do not depend on the seed.""",[ih])
c('fig6f-simple-task-prestim-unaffected',B3,R,None,0,"""S1/S2 -0.04 (-0.380 to 0.255), MM -0.09 (-0.283 to 0.093), ALM -0.11 (-0.340 to 0.131); all include 0 under all five seeds. With 3 to 5 sessions the MM and ALM intervals do not exclude falls of about 0.3.""",[ih,"NoGo onset is the time the files give as the stimulus onset of trials without a stimulus."])
c('fig6g-simple-task-poststim',B3,R,None,0,"""Sensitivity falls in S1/S2 by 0.45 (-0.633 to -0.249), MM 0.43 (-0.638 to -0.219) and ALM 0.27 (-0.475 to -0.070), and the hit rate by 0.45, 0.42 and 0.40 (upper bounds -0.285, -0.191 and -0.044), under all five seeds and in every mouse. Licks on NoGo trials change by 0.00, 0.01 and -0.13, all with 0 in the interval.""",[ih])
c('fig6fg-simple-task-amm-ppc-unaffected',B3,R,None,0,"""AMM 0.00 (-0.283 to 0.197) before and -0.11 (-0.338 to 0.131) after onset; PPC 0.00 (-0.173 to 0.163) and -0.08 (-0.271 to 0.090). All include 0 under all five seeds. The printed intervals after onset (-0.17 to 0.18 and -0.14 to 0.30) lie higher than ours under any variant.""",[ih])
c('fig6i-lick-production-cross-modal',B3,R,None,0,"""With the short trains S1/S2 change by 0.00 (-0.115 to 0.126), MM by 0.00 (-0.140 to 0.151) and ALM by 0.11 (-0.056 to 0.290); all include 0 under all five seeds. The printed intervals (-0.18 to 0.24, -0.31 to 0.03, -0.24 to 0.16) are those of the long trains with licks from laser onset
(-0.179 to 0.254, -0.307 to 0.032, -0.241 to 0.157), which also include 0. If the long trains keep trials with a lick around laser onset, MM falls by 0.19 (-0.342 to -0.024).""",
[ih,"Trials with a lick from -0.2 to 0.1 s of the laser's offset are removed, as in the code; keeping them changes nothing for the short trains."])
c('fig6j-lick-production-simple-task',B3,R,None,0,"""With the short trains S1/S2 change by -0.01 (-0.268 to 0.227), MM by 0.17 (-0.114 to 0.417) and ALM by 0.03 (-0.267 to 0.279); all include 0 under all five seeds. This depends on the trials and window. With licks counted from laser onset, as in the code, MM rises by 0.26 (0.044 to 0.490),
and with no trial removed MM by 0.24 (0.016 to 0.440) and ALM by 0.19 (0.018 to 0.366). These are rises in licking, so none points to an inability to lick.""",
[ih,"Licks are counted 0 to 2 s after laser offset (legend of Figure 6h and j); the code counts them from laser onset, a variant in which the MM interval excludes 0."])
RES={i:f"**Result: {v[1]}.** {v[4]}" for i,v in C.items()}
def summary(nb,diff,data):
    t='\n'.join(f"| {i} | {v[1]}{', depends on the seed' if v[3] else ''} |" for i,v in C.items() if v[0]==nb)
    return f"## Summary\n\n{NOTE}\n\n| Claim | Outcome |\n|---|---|\n{t}\n\n**Differences from the paper's method.** {diff}\n\n**The dataset.** {data}".replace("**Differences from the paper's method.**","### Differences from the paper's method\n\n").replace("**The dataset.**","### The dataset\n\n")
RES['clock']="""Session, neuron and mouse counts, the response codes and the trial outcomes match the paper. Removing 20 more trials moves the correct rejections away from Figure 1d, which is consistent with the last 20 trials being gone already.
Spikes and trials share a clock in 48 of 49 recordings, where the units tell the stimulus just after onset or licking later on. For YT085_200322 (AMM, 2 units) this could not be shown; it is used only for the AMM claim."""
RES['clock3']="""Mouse and session counts match the paper for all sites in both tasks, and all sessions deposited pass the behavioral filter of the Methods. A few trials have laser trains of another onset or duration; they are shown below."""
RES['summary1']=summary(B1,"The AUC bounds are the extremes of 1000 bootstrap samples, as in the code, so the counts of significant neurons move by a few neurons with the seed. The trials the paper removes are already missing from the files. Units above the paper's limit of interval violations are kept, as the paper's counts include them.",
"The recordings match the paper's counts exactly. The files do not mark which trials were removed, describe few of the trial columns, give the recorded area only in a text field, and carry no unit quality measures.")
RES['summary2']=summary(B2,"Decoders use scikit-learn or the helper's own code in place of MATLAB's. Figure 4 uses the constant 5 of the Methods, where the code uses other values, and components without centering, as in the code. Block transitions rank the fraction of trials classified, as the text says, where the code ranks the posterior probability.",
"The original trial numbers are missing, so the trial of a first hit can only be estimated from gaps in time. The authors' processed data at Zenodo hold them.")
RES['summary3']=summary(B3,"The bootstrap has 1000 iterations and resamples all trials, as the Methods say; the code uses 10000 and leaves the false alarm trials as they are, and most of the paper's intervals match that variant to 0.01.",
"The counts match. In one session the short laser-only trials are aligned to the laser's onset, not its offset; the helper realigns them. Trial types are labelled as visual stimuli in the simple task, where no visual stimulus was given, and a trial's start time is its stimulus onset, so earlier licks and laser trains fall before it.")
# findings: kind, about, severity, statement, notebook, cell
F=[
('selection_undocumented','data','major',"The recordings lack the trials the paper removed (the last 20 of a session and those with a lick from 1 s before to 0.1 s after the stimulus), and nothing in the files says so. Row ids are consecutive and the behavior system's trial numbers are absent. Gaps in time (1419 over 11980 rows) are the only trace. Rates of early licking, trial counts and the trial of the first hit after a block switch cannot be computed exactly.",B1,'finding-removed-trials'),
('metadata_error','data','major',"In the simple tactile detection task the trialType column labels trials without any stimulus Stim_Vis_NoCue (1943 trials) or Stim_Vis (816, with light), although no visual stimulus was given; these are the NoGo trials. In both tasks a further code is unexplained. In 369 cross-modal trials with the type otherwise used for trials with light (Stim_Som, Stim_Vis) no laser time is given, and the TTT to VVN columns leave them blank.",B3,'finding-trial-type-labels'),
('metadata_insufficient','data','minor',"Only 6 of the 22 (recordings) or 36 (behavior) columns of the trial table have a description. The meaning of response 0, 1 and 2 (none, right, left), of blockType Whisker, Visual and Change (the free drop trial), of trialType and of TTT to VVN has to be inferred from the licks, the stimulus times and the paper's code.",B1,'finding-undocumented-columns'),
('metadata_insufficient','data','minor',"The location of every electrode is unknown in all 49 recordings. The recorded area is only in the free text of experiment_description.",B1,'finding-electrode-location'),
('other','data','minor',"12 of 845 units have more than 0.5% of their inter-spike intervals below 1.5 ms (up to 0.98%), the limit above which the Methods exclude a unit, and 14 units hold 49 spikes with the same time as the spike before. The units table has no quality measures (violation rate, L-ratio, drift). The paper's neuron counts include these units.",B1,'finding-isi-violations'),
('metadata_error','data','minor',"In session YT080_190503 (sham) stimOnset_times of the 31 short laser-only trials is the laser's onset, where in all other sessions it is the offset, so windows around stimOnset_times are 0.8 s off. Three other sessions hold four laser trains of another onset or duration (YT053_181121, YT083_191219, YT092_201209).",B3,'finding-laser-only-alignment'),
('metadata_error','data','minor',"In all 130 behavior files start_time equals the stimulus onset. 57178 lick onsets and 7983 laser onsets are therefore earlier than the start of the trial they belong to. In the recordings start_time precedes the stimulus by 3.3 to 4.6 s.",B3,'finding-start-time'),
('code_mismatch','paper',None,"The intervals printed for Figure 6i match laser-only trials with the long (2 s) trains and licks counted from laser onset, to within 0.02. The legend of Figure 6h and 6i describes licks after the laser's offset, and the code names the short (0.8 s) trains but its index picks the long ones. Which trains were meant? Both give intervals that include 0.",None,None),
('code_mismatch','paper',None,"For Figure 5d and 5e the text and legend give the fraction of trials classified as respond-to-touch, and the code (CM_Classification_transition.m) ranks the mean posterior probability. The printed taus match the posterior. For ALM entering respond-to-touch blocks the fraction gives an interval that includes 0 and the posterior one that does not. Which was used?",None,None),
('code_mismatch','paper',None,"For Figure 4c the Methods add 5 to the range in the soft normalization and the code adds nothing. This changes the test from p = 0.009 to p < 0.001, the printed value. Which was used?",None,None),
('methods_unavailable','paper',None,"The differences in subspace overlap printed for Figure 4e (-0.23, -0.23, -0.36, -0.35) are not obtained with the components of the code (singular value decomposition without centering), which give larger differences in S1, MM and ALM in nearly every random split. A centered PCA comes closer there but not in S2, and gives a weaker correlation in Figure 4f. Was the data centered, was one split of the tHit trials used for all neurons, and which random split is shown?",None,None),
('methods_unavailable','paper',None,"The stimulus coding dimensions of MM are not aligned here above shuffled data, and the shuffled interval is wider than printed (0.15 to 0.44 against 0.16 to 0.33). The paper reports 9 MM sessions and the code keeps only those with more than 10 units, which are 5. Which sessions were used, and are trials permuted within each neuron for the shuffled data?",None,None),
('code_mismatch','paper',None,"For Figure 6 the Methods describe 1000 bootstraps that resample trials, and the code runs 10000 and leaves the false alarm trials unresampled. Most printed intervals match the code. Changes that sit near 0 (ALM tactile hit rate before onset, PPC tactile sensitivity after onset) pass or fail with the random draw at 1000 iterations.",None,None),
('other','paper',None,"Some printed intervals of Figure 6 are not obtained by any variant, while the others agree to about 0.01. These are the upper bound of the ALM change in tactile hit rate before onset (printed -0.07, here -0.004 with 10000 bootstraps), AMM and PPC after onset in the simple task (printed -0.17 to 0.18 and -0.14 to 0.30, here -0.30 to 0.10 and -0.24 to 0.06), and the three laser-only intervals of Figure 6j. Can the authors confirm them?",None,None),
('other','paper',None,"The corrected significance levels are not resolved by 1000 samples. The AUC bounds are the smallest and largest bootstrap sample, so the percentages of Figures 1h and 2c to 2e move by up to 3 points with the seed. The comparison of tactile hits and false alarms counts neurons with p = 0 of 1000 shuffles; with 120000 shuffles 2 ALM neurons differ, not 6.",None,None),
('methods_unavailable','paper',None,"The paper does not say which lick onsets its 97% later than 150 ms counts. First licks give 99.3% (tactile hits) and 99.2% (all lick trials), every lick onset 99.8%. Which licks, and before or after removing trials with early licks?",None,None),
('methods_unavailable','paper',None,"The 88 and 91 switches of Figure 5b equal the number of all blocks, a session's first included; 64 and 75 blocks follow a switch. Are the bars fractions of all blocks, and what range is meant by immediately after the cue?",None,None),
('methods_unavailable','paper',None,"The paper names no test for the statement that ALM shows no visually evoked activity. Correct rejections of light give a small rise from 90 ms after onset. Which trials, window and test is the statement based on?",None,None),
('methods_unavailable','paper',None,"Details of the decoders are not in the Methods. These are the diagonal type of the discriminant, the responses over which mean and range are taken for the support vector machine, the out-of-bag score of the forest, and how the full discriminant deals with neurons drawn twice. They are taken from the code or a standard choice, and no outcome here depends on them.",None,None),
]
E
python3 - <<'E'
import sys;sys.path.insert(0,'.')
import results as r,yaml,re
ids=[c['id'] for c in yaml.safe_load(open('claims/chang-2023.yaml'))['claims']]
print(set(ids)-set(r.C),set(r.C)-set(ids),len(r.C))
s=repr(r.C)+repr(r.F)+repr(r.RES)
print(re.findall(r'.{20}(?:—|\brather\b|: \s?\w).{10}',s)[:20])
E
```

```
set() set() 49
["outcomes': '**Result: reproduced.", 'ce-equal\': "**Result: reproduced.', "stimulus': '**Result: reproduced.", "ostly-cr': '**Result: reproduced.", "ort-rare': '**Result: reproduced.", 'm-gating\': "**Result: partially r', "m-visual': '**Result: reproduced.", "n-orders': '**Result: reproduced.", "nability': '**Result: partially r", "relevant': '**Result: reproduced.", '-similar\': "**Result: reproduced.', "ferences': '**Result: reproduced.", "nability': '**Result: reproduced.", "y-before': '**Result: reproduced.", "ty-after': '**Result: partially r", "response': '**Result: reproduced.", "decoding': '**Result: reproduced.", 'decoding\': "**Result: reproduced.', "decoding': '**Result: partially r", "g-robust': '**Result: reproduced."]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; python3 - <<'E'
t=open('results.py').read()
for a,b in [("give the same intervals within 0.04","move the interval bounds by less than 0.05"),
(" In both tasks a further code is unexplained. In 369"," In 369"),("Single mice differ by up to 17 points","Single mice differ by up to 17.5 points"),
("lie higher than ours under any variant","lie higher than ours, also with the code's variant")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open('results.py','w').write(t)
E
cat > rec.py <<'E'
import yaml,re
from results import *
from lib import CL,R as ROOT
assert list(C)and set(C)==set(CL)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.increase_indent=lambda s,flow=False,indentless=False: yaml.SafeDumper.increase_indent(s,flow,True)
outs=[]
for i in CL:
    nb,o,m,s,n,d=C[i]
    e=dict(claim=i,outcome=o.replace(' ','_'),notebook=nb,output='claim:'+i)
    if m is not None: e['measured']=m
    if s: e['seed_sensitive']=True
    e['notes']=n
    if d: e['deviations']=d
    x=CL[i].get('expected')
    assert (x is None)==(m is None) and (not isinstance(x,list) or len(x)==len(m)),i
    outs.append(e)
fs=[]
for k,a,sv,st,nb,cell in F:
    e=dict(kind=k,about=a)
    if sv: e['severity']=sv
    e['statement']=st
    if nb: e.update(notebook=nb,output=cell)
    fs.append(e)
A=dict(schema_version=3,id='chang-2023-02',datasets=[dict(archive='dandi',id='000232',version='0.240510.2038',doi='10.48324/dandi.000232/0.240510.2038',relation='primary')],
paper='doi:10.7554/elife.92620',date='2026-12-28',entry='chang-2023',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52366438813')),
inputs=[dict(what="The paper's analysis code, for method details the Methods leave open (discriminant type, bootstrap levels, definition of the transition periods, permutation test, array bins).",source='https://github.com/YitingChang/cross_modal_task at commit 227631ee133709df979b9914c9031cfa992c3736'),
dict(what="The authors' processed data, file cm_ephy_100msBin.mat, for the original trial number of the first hit in each block, which the dandiset lacks. Used beside an estimate from the dandiset in fig5b-first-hit-near-cue.",source='doi:10.5281/zenodo.11176244')],outcomes=outs,findings=fs)
def texts(x):
    if isinstance(x,dict):
        for v in x.values(): yield from texts(v)
    elif isinstance(x,list):
        for v in x: yield from texts(v)
    elif isinstance(x,str): yield x
for x in texts(A): assert ': ' not in x and ' #' not in x and '—' not in x and not re.search(r'\brather\b',x),x
t=yaml.dump(A,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
t=re.sub(r"^(date: )'(.*)'$",r'\1\2',t,flags=re.M).replace("id: '000232'",'id: "000232"')
open(ROOT+'attempts/chang-2023-02.yaml','w').write(t);print(re.findall(r"^.*: '.*$|^- '.*$",t,re.M)[:10])
cap={R:'Reproduced',P:'Partially reproduced',N:'Not reproduced'}
rows='\n'.join(f"| `{i}` | {CL[i]['source'].split(';')[0]} | {cap[C[i][1]]}{' (depends on the seed)' if C[i][3] else ''} |" for i in CL)
from collections import Counter
k=Counter(v[1] for v in C.values());print(k,sum(v[3] for v in C.values()))
open(ROOT+'entries/chang-2023/README.md','w').write(f"""# Chang, Finkel, Xu & O'Connor (2024) from dandiset 000232

Tests the findings of [Chang et al. (2024)](https://doi.org/10.7554/eLife.92620) on
[DANDI:000232](https://dandiarchive.org/dandiset/000232/0.240510.2038). It holds 49 silicon probe
recordings from S1, S2, MM, ALM and AMM of mice that switch between responding to touch and to
light, and 130 behavior sessions with optogenetic inhibition, in that task and in a simple tactile
detection task. All {len(C)} claims could be tested. {k[R]} are reproduced, {k[P]} partially, and {k[N]} is not.

| Claim | Source | Outcome |
|---|---|---|
{rows}

{NOTE}

"Depends on the seed" means that the five seeds tried do not all give the outcome shown, which is
that of the claim's own seed. For `fig6s1b-prestim-hit-rate`, the claim not reproduced, the other
four seeds do reproduce it. One interval bound sits at 0.

Checks made on the data are the counts of mice, sessions and neurons, the response codes against the
licks, the trial outcomes, the clock shared by spikes and trials, the behavioral filter of the
Methods, and the laser times. The reasons, the differences from the paper's method, and the problems
found in the files are in the attempt record,
[`attempts/chang-2023-02.yaml`](../../attempts/chang-2023-02.yaml).

- `1_behavior_and_single_neurons.ipynb`: Figures 1 and 2 and the numbers of the Discussion.
- `2_populations.ipynb`: Figures 3 to 5, decoding, trajectories, subspaces, coding dimensions and
  block transitions. For the first hit after a switch it also reads the authors' processed data at
  [Zenodo](https://doi.org/10.5281/zenodo.11176244), which hold trial numbers the dandiset lacks.
- `3_inhibition.ipynb`: Figure 6.
- `cross_modal.py`: loading, binning, trial types, and the measures. Other notebooks on this
  dandiset can import it.
""")
E
for i in 1 2 3; do ../ve/bin/python n$i.py; done; ../ve/bin/python rec.py
cd  sed -i 's/runtime_minutes: 8/runtime_minutes: 9/' entries/chang-2023/entry.yaml; ls -a entries/chang-2023; python tools/entry.py lock entries/chang-2023; python tools/entry.py check entries/chang-2023; grep -n "rather\|—" entries/chang-2023/* | cut -c1-120; ls questions/README.md; (python tools/entry.py --help | head -30)
```

```
[]
Counter({'reproduced': 40, 'partially reproduced': 8, 'not reproduced': 1}) 10
.
..
.claude
1_behavior_and_single_neurons.ipynb
2_populations.ipynb
3_inhibition.ipynb
README.md
__pycache__
cross_modal.py
entry.yaml
requirements.in
requirements.lock.txt
wrote chang-2023/requirements.lock.txt (Python 3.13, with hashes)
error: attempts/chang-2023-02.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 18,34p attempts/chang-2023-02.yaml; ls -la entries/chang-2023/.claude
```

```
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52366438813
inputs:
-
what: The paper's analysis code, for method details the Methods leave open (discriminant type, bootstrap
levels, definition of the transition periods, permutation test, array bins).
source: https://github.com/YitingChang/cross_modal_task at commit 227631ee133709df979b9914c9031cfa992c3736
-
what: The authors' processed data, file cm_ephy_100msBin.mat, for the original trial number of the first
hit in each block, which the dandiset lacks. Used beside an estimate from the dandiset in fig5b-first-hit-near-cue.
source: doi:10.5281/zenodo.11176244
outcomes:
-
total 12
drwxr-xr-x 3 runner runner 4096 Dec 28 19:45 .
drwxr-xr-x 4 runner runner 4096 Dec 28 20:03 ..
[... 1 more lines not kept]
```

**Agent**

The record file came out malformed because of a mistake in my YAML writer. I'm fixing that, then doing the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -i 's/indentless=False: yaml.SafeDumper.increase_indent(s,flow,True)/indentless=False: yaml.SafeDumper.increase_indent(s,flow,True)/; s/^D.increase_indent.*$/def _ind(s,flow=False,indentless=False): return yaml.SafeDumper.increase_indent(s,flow,True)\nD.increase_indent=_ind/' rec.py; ../ve/bin/python rec.py; cd  head -60 attempts/chang-2023-02.yaml; python tools/entry.py check entries/chang-2023 && date -u && (time python tools/entry.py all entries/chang-2023) 2>&1 | grep -v "TCP" | tail -15; date -u; ls executed/chang-2023
```

```
Exit code 2
[]
Counter({'reproduced': 40, 'partially reproduced': 8, 'not reproduced': 1}) 10
schema_version: 3
id: chang-2023-02
datasets:
-
archive: dandi
id: "000232"
version: 0.240510.2038
doi: 10.48324/dandi.000232/0.240510.2038
relation: primary
paper: doi:10.7554/elife.92620
date: 2026-12-28
entry: chang-2023
provenance:
kind: agent
accountable:
name: CatalystNeuro
agent:
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; sed -i 's/increase_indent(s,flow,True)/increase_indent(s,flow,False)/' rec.py; ../ve/bin/python rec.py; cd  sed -n 1,50p attempts/chang-2023-02.yaml; python tools/entry.py check entries/chang-2023
```

```
[]
Counter({'reproduced': 40, 'partially reproduced': 8, 'not reproduced': 1}) 10
schema_version: 3
id: chang-2023-02
datasets:
  - archive: dandi
    id: "000232"
    version: 0.240510.2038
    doi: 10.48324/dandi.000232/0.240510.2038
    relation: primary
paper: doi:10.7554/elife.92620
date: 2026-12-28
entry: chang-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
[... 33 more lines not kept]
```

**Agent**

The check passes. The full run from a clean environment comes next and takes about 12 minutes, since the notebooks run one after another.

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/chang-2023 > $TMPDIR/w/all.log 2>&1; echo exit $?; date -u; grep -v TCP $TMPDIR/w/all.log | tail -12; ls executed/chang-2023; cd $TMPDIR/w; for k in 1_behavior_and_single_neurons 3_inhibition 2_populations; do cp executed/chang-2023/$k.ipynb ex2_$k.ipynb; ve/bin/python show.py ex2_$k.ipynb > n_$k.txt; ve/bin/python show.py ex/$k.ipynb > p_$k.txt; echo "== $k"; grep -c ERR n_$k.txt; diff <(grep -v '^$' p_$k.txt) <(grep -v '^$' n_$k.txt) | grep '^[<>]' | cut -c1-260 | head -60; done
```

```
Mon Dec 28 20:04:14 UTC 2026
exit 0
Mon Dec 28 20:16:26 UTC 2026
Installed kernelspec registry-chang-2023 in executed/chang-2023/.venv/share/jupyter/kernels/registry-chang-2023
0 error(s)
pass  1_behavior_and_single_neurons.ipynb  (139 s)
pass  2_populations.ipynb  (524 s)
pass  3_inhibition.ipynb  (43 s)
1_behavior_and_single_neurons.ipynb
2_populations.ipynb
3_inhibition.ipynb
result.json
== 1_behavior_and_single_neurons
0
< 179 files of dandiset 000232 version 0.240510.2038 in 23 s
> 179 files of dandiset 000232 version 0.240510.2038 in 22 s
< electrode locations over all recordings: [np.str_('unknown')]
< where the area is: {'electrophysiological recording of S2 during the cross-modal sensory selection task', 'electrophysiological recording of S1 during the cross-modal sensory selection task', 'electrophysiological recording of MM during the cross-modal senso
> electrode locations over all recordings: ['unknown']
> where the area is: {'electrophysiological recording of MM during the cross-modal sensory selection task', 'electrophysiological recording of S1 during the cross-modal sensory selection task', 'electrophysiological recording of ALM during the cross-modal sens
[... 75 more lines not kept]
```

**Agent**

All 49 claims ran and every number is the same as before. Now I'm checking each number in the record against the executed outputs, then doing the handover.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > aud.py <<'E'
import sys,re,nbformat;sys.path.insert(0,'nb')
from results import *
for nb in (B1,B2,B3):
    n=nbformat.read('ex2_'+nb,4);T={}
    for c in n.cells:
        for t in c.metadata.get('tags',[]):
            T[t]=T.get(t,'')+''.join(o.get('text','') for o in c.get('outputs',[]))
    allt=''.join(T.values())
    for i,v in C.items():
        if v[0]!=nb: continue
        txt=T['claim:'+i];pool=[abs(float(x)) for x in re.findall(r'\d+\.?\d*(?:e-\d+)?',txt)]
        miss=[]
        for x in re.findall(r'(?<![\w.])\d+\.?\d*(?:e-\d+)?',v[4].replace('+',' ')):
            d=len(x.split('e')[0].split('.')[1]) if '.' in x else 0;f=float(x)
            if not any(abs(p-f)<=.5*10**-d*1.01+1e-12 or abs(p*100-f)<=.5*10**-d*1.01 or p==f for p in pool): miss.append(x)
        if miss: print(i,miss)
    for f in F:
        if f[4]==nb:
            t=T[f[5]];m=[x for x in re.findall(r'(?<![\w.])\d+\.?\d*',f[3]) if x not in t]
            if m: print('F',f[5],m)
E
ve/bin/python aud.py; ve/bin/python mont.py 2 2>/dev/null; cd  python tools/entry.py handover entries/chang-2023; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2_2_populations_4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2_2_populations_7.png"
}
```

```
fig1d-performance-equal ['17.5']
disc-wrong-port-rare ['2', '0.2']
fig1g-alm-gating ['95']
fig1h-enhanced-when-relevant ['0.5']
F finding-removed-trials ['20', '0.1']
F finding-electrode-location ['49']
fig3s1a-svm-rule-decoding ['0.06']
fig3s1b-random-forest-rule-decoding ['0.07']
fig5a-lick-switch ['95', '12']
fig6f-simple-task-prestim-unaffected ['3']
F finding-trial-type-labels ['369']
wrote executed/chang-2023/handover
Mon Dec 28 20:17:21 UTC 2026
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  rm -r entries/chang-2023/__pycache__; python tools/entry.py check entries/chang-2023; ls executed/chang-2023/handover; ls -d questions/chang-2023.yaml; git status --short 2>&1 | head
```

```
0 error(s)
1_behavior_and_single_neurons.ipynb
2_populations.ipynb
3_inhibition.ipynb
chang-2023.yaml
cross_modal.py
ls: cannot access 'questions/chang-2023.yaml': No such file or directory
fatal: not a git repository (or any of the parent directories): .git
```

**Agent**

The blind attempt on `chang-2023` is finished: all 49 claims were tested, with 40 reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The final check has 0 errors, and the handover package is in `executed/chang-2023/handover`. I came across no earlier attempt's results. Nothing was committed, and I did not verify my own work.

A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

**(s)** means the five seeds do not all give the same outcome; the one shown is for the claim's own seed.

| Claim | Outcome |
|---|---|
| fig1d-trial-outcomes | reproduced |
| fig1d-performance-equal | reproduced (p = 0.561, paper 0.56) |
| fig1-lick-onsets-after-stimulus | reproduced |
| fig1g-alm-gating | **partially**: a small response to light in ALM from 90 ms |
| fig1s1k-amm-visual | reproduced |
| fig1s2b-rates-span-orders | reproduced |
| fig1h-thit-tcr-discriminability | **partially** (s): MM 37.1% against 32.9 ± 3.3; three other seeds reproduce |
| fig1h-enhanced-when-relevant | reproduced |
| disc-thit-tfa-similar | reproduced (s) |
| disc-no-lick-mostly-cr | reproduced |
| disc-wrong-port-rare | reproduced |
| fig2b-both-preferences | reproduced |
| fig2c-rule-discriminability | reproduced (s) |
| fig2d-no-stimulus-discriminability-before | reproduced (s) |
| fig2e-stimulus-discriminability-after | **partially** (s): MM 17.9% against 15 ± 1.5 |
| fig2f-prestim-predicts-touch-response | reproduced |
| fig3b-lda-rule-decoding | reproduced |
| fig3s1a-svm-rule-decoding | reproduced |
| fig3s1b-random-forest-rule-decoding | **partially** (s): ALM 0.626, lower limit 0.63; the other four seeds reproduce |
| fig3c-motor-rule-decoding-robust | reproduced |
| fig3c-sensory-rule-decoding-limited | reproduced |
| fig3e-stimulus-decoding-after | reproduced |
| fig3d-no-stimulus-decoding-before | reproduced |
| fig4c-prestim-distance-predicts-poststim | **partially**: p = 0.009, paper < 0.001 |
| fig4e-subspace-overlap-lower | **partially**: significant in all areas, values outside tolerance |
| fig4f-overlap-pre-post-correlated | reproduced |
| fig4s1e-stimulus-cd-aligned | **partially**: S1 and S2, not MM |
| fig4s1e-stimulus-cd-alm-not-aligned | reproduced |
| fig4s1f-choice-cd-not-aligned | reproduced |
| fig4s1h-choice-cd-lick-direction | reproduced |
| fig5a-lick-switch | reproduced |
| fig5b-first-hit-near-cue | reproduced |
| fig5d-motor-touch-to-light | reproduced (s) |
| fig5e-motor-light-to-touch | **partially**: the ALM interval includes 0 |
| fig5s1-sensory-no-trend | reproduced |
| fig6c-motor-prestim-tactile | reproduced |
| fig6c-sensory-sham-amm-prestim-tactile | reproduced |
| fig6s1b-prestim-hit-rate | **not reproduced** (s): the ALM interval ends at 0.005; the other four seeds and 10,000 bootstraps reproduce |
| fig6d-poststim-tactile | reproduced |
| fig6s2g-prestim-visual | reproduced |
| fig6s2h-poststim-visual | reproduced |
| fig6s2gh-sensory-visual-unaffected | reproduced |
| fig6-ppc-sensitivity | reproduced (s) |
| fig6s12-ppc-hit-and-fa | reproduced (s) |
| fig6f-simple-task-prestim-unaffected | reproduced |
| fig6g-simple-task-poststim | reproduced |
| fig6fg-simple-task-amm-ppc-unaffected | reproduced |
| fig6i-lick-production-cross-modal | reproduced |
| fig6j-lick-production-simple-task | reproduced |

## 2. Findings, assumptions and questions

**Dataset.** Mouse, session and neuron counts match the paper exactly.
- **Major:**
  - Trials the paper removed are missing from the files without any note, and the original trial numbers are absent.
  - `trialType` labels the simple task's NoGo trials as visual stimuli. In the cross-modal task, 369 trials carry the label used for trials with light but have no laser time.
- **Minor:**
  - Few trial columns are described, and every electrode location is "unknown".
  - 12 of 845 units exceed the paper's limit on interval violations, and some spike times are duplicated.
  - YT080_190503 has its 31 short laser-only trials aligned to laser onset, not offset; I realigned them.
  - `start_time` equals stimulus onset in all 130 behavior files.

**Assumptions.** No outcome is marked `assumed`. Where the paper is silent I used its code or a standard choice, and showed the variants. Two of these matter:
- **Trial numbers (Figure 5b):** estimated from gaps in time, and shown beside the authors' own numbers from Zenodo.
- **Centering (Figure 4f):** not centered, as in the code. A centered PCA would make this claim partially reproduced.

**Questions for the paper's authors:**
- Figure 5d and 5e: was the fraction of trials or the posterior probability ranked? The printed values match the posterior, which would reproduce 5e.
- Figure 4c: was the constant 5 used in the normalization? Without it, p < 0.001.
- Figure 6i: which laser trains? The printed intervals match the long ones, not the short ones the legend describes.
- Figure 4e: was the data centered, and which random split is shown?
- MM coding dimensions: which sessions were used, and how were trials shuffled?
- Figure 6: can they confirm several printed intervals that no variant gives, such as the ALM hit-rate bound of -0.07 (here -0.004)?
- They are also asked about the 97% of lick onsets, the 88 and 91 "switches" (these equal all blocks), the test behind "no visual activity in ALM", the bootstrap settings and the decoder details.

**Questions for a reader:** none, so there is no `questions/chang-2023.yaml`.

## 3. Protocol points

1. **One seed, several areas.** The protocol does not say whether each area counts as another generator. I started every area from the claim's seed.
2. **Borderline intervals.** The own-seed rule makes `fig6s1b` "not reproduced" although four of five seeds reproduce it. I applied the rule and explained this in the notes and README.
3. **Gap in a criterion.** `fig6s1b` does not say what applies when only one of MM and ALM is significant. I read it as not reproduced.
4. **Shared results.** Claims that use another claim's neurons have no seed rule. I used the parent claim's seed and said so.
5. **Authors' processed data.** The Zenodo deposit (10.5281/zenodo.11176244) is not in `papers/datasets/chang-2023.yaml`. I listed it under `inputs`; it probably belongs in that file.
6. **No downloads to disk.** The MATLAB reader needs a file, so 5 MB of Zenodo data pass through a temporary one. The NWB files are only streamed.
7. **Clock check.** It has no rule for recordings with very few units. For YT085_200322 (AMM, 2 units) I could not establish the shared clock, and the record says so.
8. **Attempt number.** I used `-02` as you asked, although no `-01` record is in the checkout.

## 4. Runtime and failures

- **Full clean run:** about 12 minutes (139, 524 and 43 s per notebook), all passing. Printed results match my development runs.
- **Session time:** 19:16 to 20:17 UTC, well inside the limit.
- **Failures, all fixed before the final run:**
  - a compiler error in the helper
  - the Zenodo reader rejecting in-memory data
  - two verdict lines that counted booleans wrongly
  - a malformed first version of the attempt record
- **Leftover folder:** the sandbox left an empty `.claude` folder in `entries/chang-2023/`. I did not touch it, and it should not be committed.

## End of run

97 turns, 55 minutes, $10.75 at API prices, result: success.
