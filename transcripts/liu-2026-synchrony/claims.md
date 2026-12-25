# liu-2026-synchrony · claims · run 51774972239

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md; ls -la paper
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 184 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1113-jp290937.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text includes the Methods and the appendix tables. Next is the linked analysis code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/EmanuelLab/Liu_Worthy_Emanuel_2026 repo 2>&1 | tail -5; git -C repo log --format='%H %ad %s' | head; find repo -path repo/.git -prune -o -type f -printf '%s %p\n' | head -100; sed -n 1,400p tools/claims_check.py | head -60
```

```
Cloning into 'repo'...
441def484f6497f31f64e0b7445b88e37cf78561 Tue Jul 14 13:53:25 2026 -0400 Remove unused modules
51fed0d23fe21659275596fa0ba1d781a2345404 Tue Jul 14 13:44:18 2026 -0400 Add files via upload
7fda4776471d7481c9c5331cb19d587ce287f33b Tue Jul 14 13:42:29 2026 -0400 update directory references and packages
c6263d2e74b565ffe22d76dce57ec04aa10c7b84 Tue Jul 14 13:34:46 2026 -0400 update path references in Fig1
9c0de11e396184dfa8a26e9ad04b885513de94b2 Tue Jul 14 13:31:39 2026 -0400 upload data files
1444307733fd5685b8e4fba80e1e371ff4cd3ce2 Thu Apr 23 15:41:52 2026 -0400 Add files via upload
dac5f8d1187db7f46588737367e81d8387e7fff9 Thu Apr 23 15:41:31 2026 -0400 Delete notebook/plot_Fig1E_DRG_summary.ipynb
b3fc1d5eb1079e989bc57a02163ab15293e6e336 Thu Apr 23 13:15:25 2026 -0400 Delete notebook/plot_Fig1_DRG_example.ipynb
82d6c225523b273e73409f8d98045027b4ed8262 Thu Apr 23 13:14:51 2026 -0400 Delete notebook/laser_recfield_MU_OE_PCA_BPV4_cleanversion_savedata.ipynb
117a87bd53f2f9be2cd043a574c063b19eb3e026 Thu Apr 23 13:14:33 2026 -0400 Updated code
36694 repo/notebook/plot_Fig1_DRG_example.ipynb
50807 repo/notebook/plot_Fig3D4D_npads.ipynb
66342 repo/notebook/plot_Fig7B_LFP_avg.ipynb
393945 repo/notebook/plot_Fig5_6_S1_heatmap.ipynb
106750 repo/notebook/plot_Fig7A_LFP_example.ipynb
479320 repo/notebook/plot_Fig3_4_S1.ipynb
122625 repo/notebook/plot_Fig2B_S1center.ipynb
73 repo/README.md
1106 repo/data/npads_df_mice_FP.csv
[... 146 more lines not kept]
```

**Agent**

The repository also holds derived data in `data/`, which a reader shouldn't see. I'll read the notebooks' source cells only, without outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('code/repo/notebook/*.ipynb')):
    print('=====',f)
    n=json.load(open(f))
    for i,c in enumerate(n['cells']):
        s=''.join(c['source'])
        if s.strip(): print(f'--[{i}] {c["cell_type"]}\n{s}')
E
```

```
<persisted-output>
Output too large (111.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/244e6fc5-db01-4f32-84c1-e4e4a19d4b90/tool-results/bx3g8h27i.txt

Preview (first 2KB):
===== code/repo/notebook/plot_Fig1_DRG_example.ipynb
--[0] code
### plot Fig 1 example DRG unit raster and RF - BPV4
--[1] code
import numpy as np
import os
import pickle
import seaborn as sns
import matplotlib.pyplot as plt
%matplotlib inline

import matplotlib

matplotlib.rcParams['font.size'] = 7
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['font.sans-serif'] = 'Arial'
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers/datasets | grep -i liu; cat papers/datasets/liu-2026-synchrony.yaml; cat $TMPDIR/code/repo/README.md; for f in chinta-2023 brudner-2026; do head -60 claims/$f.yaml; done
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
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -I - <<'E' > src.txt
import json,glob,re
for f in sorted(glob.glob('code/repo/notebook/*.ipynb')):
    print('=====',f)
    n=json.load(open(f))
    for i,c in enumerate(n['cells']):
        s=''.join(c['source'])
        s='\n'.join(l for l in s.split('\n') if l.strip() and not re.match(r'\s*(ax|axs|axes|plt|fig|cbar|sns\.despine|g)\w*(\[.*?\])*\.(set_|spines|tick|xaxis|yaxis|xticks|yticks|subplots_adj|tight|savefig|show|text)|\s*import |\s*matplotlib|\s*from ',l))
        if s.strip(): print(f'--[{i}] {s}')
E
wc src.txt; grep -n '=====' src.txt; grep -n -i 'zeta\|0\.05\|levene\|ttest\|anova\|lmer\|argmax\|np.max\|std(\|weighted\|savgol\|filter' src.txt | cut -c1-200
```

```
1523  6637 96740 src.txt
1:===== code/repo/notebook/plot_Fig1_DRG_example.ipynb
161:===== code/repo/notebook/plot_Fig2B_S1center.ipynb
262:===== code/repo/notebook/plot_Fig3D4D_npads.ipynb
458:===== code/repo/notebook/plot_Fig3_4_S1.ipynb
730:===== code/repo/notebook/plot_Fig5_6_S1_heatmap.ipynb
1262:===== code/repo/notebook/plot_Fig7A_LFP_example.ipynb
1346:===== code/repo/notebook/plot_Fig7B_LFP_avg.ipynb
200:zfr_std_physio = np.std(zfr_dict['physio'], axis=0)
201:zfr_std_5Hz = np.std(zfr_dict['5Hz'], axis=0)
202:zfr_std_20Hz = np.std(zfr_dict['20Hz'], axis=0)
203:zfr_std_40Hz = np.std(zfr_dict['40Hz'], axis=0)
355:ax[0].plot([x_plot[0],x_plot[0]], [np.mean(sync_TrkC_array)-np.std(sync_TrkC_array),np.mean(sync_TrkC_array)+np.std(sync_TrkC_array)],c=line_color,lw=2,zorder=zorder_line)
356:ax[0].plot([x_plot[1],x_plot[1]], [np.mean(async_TrkC_array)-np.std(async_TrkC_array),np.mean(async_TrkC_array)+np.std(async_TrkC_array)],c=line_color,lw=2,zorder=zorder_line)
357:ax[0].plot([x_plot[2],x_plot[2]], [np.mean(sync_TrkB_array)-np.std(sync_TrkB_array),np.mean(sync_TrkB_array)+np.std(sync_TrkB_array)],c=line_color,lw=2,zorder=zorder_line)
358:ax[0].plot([x_plot[3],x_plot[3]], [np.mean(async_TrkB_array)-np.std(async_TrkB_array),np.mean(async_TrkB_array)+np.std(async_TrkB_array)],c=line_color,lw=2,zorder=zorder_line)
443:ax[0].plot([x_plot[0],x_plot[0]], [np.mean(sync_TrkC_array)-np.std(sync_TrkC_array),np.mean(sync_TrkC_array)+np.std(sync_TrkC_array)],c=line_color,lw=2,zorder=zorder_line)
444:ax[0].plot([x_plot[1],x_plot[1]], [np.mean(async_TrkC_array)-np.std(async_TrkC_array),np.mean(async_TrkC_array)+np.std(async_TrkC_array)],c=line_color,lw=2,zorder=zorder_line)
445:ax[0].plot([x_plot[2],x_plot[2]], [np.mean(sync_TrkB_array)-np.std(sync_TrkB_array),np.mean(sync_TrkB_array)+np.std(sync_TrkB_array)],c=line_color,lw=2,zorder=zorder_line)
446:ax[0].plot([x_plot[3],x_plot[3]], [np.mean(async_TrkB_array)-np.std(async_TrkB_array),np.mean(async_TrkB_array)+np.std(async_TrkB_a
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '60,340p;455,640p' src.txt | cut -c1-260
```

```
# psth_laser = iunit_psth_laser1_array
rf_spk_count_file = os.path.join(data_dir, 'DRG_RF_spkcount_40Hz.npy')
rf_psth_file = os.path.join(data_dir, 'DRG_RF_psth_40Hz.npy').replace('\\','/')
trig_start_samp_file = os.path.join(data_dir, 'DRG_RF_40Hz_trig_start_samp.npy').replace('\\','/')
RF_spk_samp_file = os.path.join(data_dir, 'DRG_RF_40Hz_spk_samp.npy').replace('\\','/')
rf_spk_count = np.load(rf_spk_count_file)
psth_laser = np.load(rf_psth_file)
trig_start_samp = np.load(trig_start_samp_file)
RF_spk_samp = np.load(RF_spk_samp_file)
--[10] rf_trial_file = os.path.join(data_dir, 'DRG_RF_trial.pickle')
with open(rf_trial_file, 'rb') as handle:
    rf_trial = pickle.load(handle)
nx = rf_trial['nx']
ny = rf_trial['ny']
ntrial_idx = rf_trial['ntrial_idx']
dtbin = rf_trial['dtbin']
--[11] # rotate xy axis
twin_laser = np.arange(500,1000)
for i in range(1):
    iunit_psth_laser_rf_array = psth_laser
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '640,1125p' src.txt | cut -c1-240
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/244e6fc5-db01-4f32-84c1-e4e4a19d4b90/tool-results/bmton86vg.txt

Preview (first 2KB):
### plot example unit raster
iunit_dict = unit_dict_examples[igroup]
psth_laser1 = iunit_dict['psth_laser1']
trial_order_laser1 = iunit_dict['trial_order_laser1']
spk_time_laser1 = iunit_dict['spk_time_laser1']
y1 = 0
y2 = 0
yplot = -27 # sync traces
yplot0 = yplot
for icond in range(5): # plot sync 0-4
    trials_icond = np.where(trial_order_laser1 == icond)[0]
    for itrial in trials_icond:
        itrial_spktime = spk_time_laser1[itrial]
        ax[0,0].vlines(itrial_spktime-1, ymin=y1, ymax=y1+3,linewidth=0.5,color=colors[icond])
        y1 += 1
for icond in range(5,10): # plot async 5-9
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '1150,1181p;1262,1523p' src.txt | cut -c1-240
```

```
mfr_diff_layers_mice = {}
    mfr_diff_layers_concat = pd.DataFrame(columns=['unitGroup','genoGroup','animalID','cond','diffON','diffSUS','layer'])
    mfr_diff_layers_mice_concat = pd.DataFrame(columns=['genoGroup','animalID','cond','diffON','diffSUS','layer'])
    for i,ilayer in enumerate(layers_list):
        mfr_df_ilayer = mfr_df[(mfr_df['layer']==ilayer)]
        mfr_df_ilayer_sync = mfr_df_ilayer[mfr_df_ilayer['cond'] == 'sync']
        mfr_df_ilayer_async = mfr_df_ilayer[mfr_df_ilayer['cond'] == 'async']
        mfr_df_ilayer_diff = mfr_df_ilayer_sync[['unitGroup','genoGroup','animalID','cond']].copy()
        mfr_df_ilayer_diff['diffON'] = np.array(mfr_df_ilayer_sync['mfrON']) - np.array(mfr_df_ilayer_async['mfrON'])
        mfr_df_ilayer_diff['diffSUS'] = np.array(mfr_df_ilayer_sync['mfrSUS']) - np.array(mfr_df_ilayer_async['mfrSUS'])
        mfr_df_ilayer_diff['layer'] = ilayer
        mfr_df_ilayer_diff_mice = mfr_df_ilayer_diff.groupby(['genoGroup','animalID','cond'], as_index=False)[['diffON','diffSUS']].mean()
        mfr_df_ilayer_diff_mice['layer'] = ilayer
        mfr_diff_layers[ilayer] = mfr_df_ilayer_diff
        mfr_diff_layers_mice[ilayer] = mfr_df_ilayer_diff_mice
        mfr_df_ilayer_diff_mice['sex'] = mfr_df_ilayer_diff_mice['animalID'].map(sex_map)
        mfr_df_ilayer_diff_mice_TrkC = mfr_df_ilayer_diff_mice[mfr_df_ilayer_diff_mice['genoGroup'].isin(['TrkC','TrkC_S1HP'])]
        mfr_df_ilayer_diff_mice_TrkB = mfr_df_ilayer_diff_mice[mfr_df_ilayer_diff_mice['genoGroup'].isin(['TrkB','TrkB_S1HP'])]
        n_TrkC = len(mfr_df_ilayer_diff_mice_TrkC) # number of animals per geno
        n_TrkB = len(mfr_df_ilayer_diff_mice_TrkB)
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n '730,1060p' src.txt | cut -c1-220 | grep -v 'scatter(\|\.plot(\|vlines\|hlines\|heatmap(' ; sed -n 1085,1165p src.txt | cut -c1-200; python3 -I -c "
import json
n=json.load(open('code/repo/notebook/plot_Fig5_6_S1_heatmap.ipynb'))
for c in n['cells']:
  s=''.join(c['source'])
  for l in s.split('\n'):
    if 'label' in l or 'ylabel' in l or 'ylim' in l: print(l[:160])"
```

```
===== code/repo/notebook/plot_Fig5_6_S1_heatmap.ipynb
--[0] # Fig 5 heatmap raster
# Fig 5 compare sync vs async, layers, cell types
--[1] %matplotlib inline
--[2] dir = os.getcwd()
base_dir = os.path.dirname(dir)
data_dir = os.path.join(base_dir, 'data')
--[3] laser_samp_dir = os.path.join(data_dir, 'sync_samp')
recording_groups = ['TrkC','TrkB','TrkC_S1HP','TrkB_S1HP']
--[4] male_list = ['BRC2','BRC5','BRN5','BTT1','BTT3','BPO5','BPU4','BQD3','BTK4','BTM2','BTM3']
female_list = ['BQQ4','BRD2','BRO3','BRO4','BUF4','BPP1','BPV4','BPV5','BQE3','BTN4','BTR5']
sex_map = {name: 'Male' for name in male_list}
sex_map.update({name: 'Female' for name in female_list})
--[5] # load data
units_select_groups = {}
nunits_cum_sum_layer_groups = {}
units_select_maxpad_sync = {}
units_select_maxpad_async = {}
units_select_maxpad_sync_bydepth = {}
units_select_maxpad_async_bydepth = {}
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for c in $(git rev-list HEAD); do git ls-tree -r --name-only $c; done | sort -u | grep -v '^data/' ; git log --stat --format='%h %s' -- '*.R' '*.py' '*.m' | head; for f in npads_df_FP mfr_df_TrkC; do head -1 data/$f.csv; done; which gh; python3 -I -c "
import json,glob
for f in glob.glob('notebook/*Fig7B*')+glob.glob('notebook/*Fig2*'):
  for c in json.load(open(f))['cells']:
    for l in ''.join(c['source']).split('\n'):
      if 'ylabel' in l or 'title' in l: print(f[-25:],l.strip()[:150])"
```

```
LICENSE
README.md
notebook/laser_recfield_MU_OE_PCA_BPV4_cleanversion.ipynb
notebook/laser_recfield_MU_OE_PCA_BPV4_cleanversion_savedata.ipynb
notebook/plot_Fig1E_DRG_summary.ipynb
notebook/plot_Fig1_DRG_example.ipynb
notebook/plot_Fig2B_S1center.ipynb
notebook/plot_Fig2B_S1center_ok.ipynb
notebook/plot_Fig3D4D_npads.ipynb
notebook/plot_Fig3D4D_npads_260618.ipynb
notebook/plot_Fig3D4D_npads_ok.ipynb
notebook/plot_Fig3_4_S1.ipynb
notebook/plot_Fig3_4_S1_ok.ipynb
notebook/plot_Fig5_6_S1_heatmap.ipynb
notebook/plot_Fig5_6_S1_heatmap_260618.ipynb
notebook/plot_Fig5_6_S1_heatmap_ok.ipynb
notebook/plot_Fig7A_LFP_example.ipynb
notebook/plot_Fig7A_LFP_example_ok.ipynb
notebook/plot_Fig7B_LFP_avg.ipynb
notebook/plot_Fig7B_LFP_avg_ok.ipynb
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 30 https://api.dandiarchive.org/api/dandisets/001788/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
v=d.get('most_recent_published_version') or d['draft_version']
print(v['version'],v['name'])"; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/001788/versions/draft/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print(d.get('name')); print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent**

Earlier commits contain other notebook versions, which may include the statistics code. I'll check their sources for details the current notebooks lack.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in $(for c in $(git rev-list HEAD); do git ls-tree -r --name-only $c; done | sort -u | grep '^notebook/'); do git log --format=%H -- $f | while read c; do git cat-file -e $c:$f 2>/dev/null && echo "$(git rev-parse $c:$f) $c $f"; done; done | sort -u -k1,1 > ../blobs.txt; cut -c1-12,42- ../blobs.txt; mkdir -p ../src; python3 -I - <<'E'
import subprocess,json,re
for l in open('../blobs.txt'):
    b,c,f=l.split()
    n=json.loads(subprocess.check_output(['git','cat-file','blob',b]))
    s='\n'.join(f'--[{i}]\n'+''.join(x['source']) for i,x in enumerate(n['cells']))
    open(f'../src/{f.split("/")[1][:-6]}.{c[:7]}.txt','w').write(s)
E
grep -n -i 'zeta\|levene\|ttest\|anova\|lmer\|mixedlm\|max_pad\b.*=\|argmax\|p_val\|pval *=\|rmbase\|bonferroni\|weight\|latency\|butter' ../src/* | cut -c1-230 | sort -u -t: -k3 | head -120
```

```
107adb1a7b707fda4776471d7481c9c5331cb19d587ce287f33b notebook/plot_Fig5_6_S1_heatmap.ipynb
1b07bd46d4c57fda4776471d7481c9c5331cb19d587ce287f33b notebook/plot_Fig3D4D_npads.ipynb
217b61bb6870441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig3D4D_npads.ipynb
3659c8ee4721441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig1_DRG_example.ipynb
515a256c566c1444307733fd5685b8e4fba80e1e371ff4cd3ce2 notebook/plot_Fig1_DRG_example.ipynb
578a3fedd291117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig5_6_S1_heatmap.ipynb
623c4bb29744c6263d2e74b565ffe22d76dce57ec04aa10c7b84 notebook/plot_Fig1_DRG_example.ipynb
628679e8cb53441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig7A_LFP_example.ipynb
6b853114129f51fed0d23fe21659275596fa0ba1d781a2345404 notebook/plot_Fig3D4D_npads_260618.ipynb
733a0510080f117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig3D4D_npads.ipynb
8b3c7bce5db2117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig2B_S1center.ipynb
9ddfc50ffb34117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig1E_DRG_summary.ipynb
9f9118cb57e051fed0d23fe21659275596fa0ba1d781a2345404 notebook/plot_Fig5_6_S1_heatmap_260618.ipynb
b29967358323441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig7B_LFP_avg.ipynb
b427e8891fed117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig7B_LFP_avg.ipynb
b477dd2b2b7e441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig2B_S1center.ipynb
bbaaade15892117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig7A_LFP_example.ipynb
c44b5a165fdc441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig3_4_S1.ipynb
d98042ac86ff117a87bd53f2f9be2cd043a574c063b19eb3e026 notebook/plot_Fig3_4_S1.ipynb
ec59591722c8441def484f6497f31f64e0b7445b88e37cf78561 notebook/plot_Fig5_6_S1_heatmap.ipynb
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src && sed -n 15,75p plot_Fig1E*; echo =======; sed -n 335,380p laser_rec*; grep -n -i 'prob\|follow\|15\b' laser_rec* | head -40; diff plot_Fig5_6_S1_heatmap.7fda477.txt plot_Fig5_6_S1_heatmap_260618* | head -40; echo; diff plot_Fig3D4D_npads.7fda477.txt plot_Fig3D4D_npads_260618* | head -40; cat $OLDPWD/tools/claims_check.py 2>/dev/null | sed -n 60,200p
```

```
matplotlib.rcParams['font.sans-serif'] = 'Arial'
--[1]
dir = r'N:/Liu_Wanyi/forGithub'
data_dir = os.path.join(dir, 'data')
--[2]
# load data - all DRG units
drg_dict_file = os.path.join(data_dir,'drg_dict.pickle')
with open(drg_dict_file, 'rb') as handle:
    drg_units = pickle.load(handle)
--[3]
units_latency_median = []
units_latency_median_FP = []
units_latency_median_HP = []
units_nspk_sync = []
units_nspk_opto = []
for i in range(9):
    units_latency_median.append(drg_units[i]['latency_median'])
    units_nspk_sync.append(drg_units[i]['nspk_sync'])
    units_nspk_opto.append(drg_units[i]['nspk_opto'])
    if i < 4:
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,220p tools/claims_check.py; grep -n -A8 'Ambiguous\|open' docs/protocol.md | sed -n 1,20p
```

```
return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
        if m == "1":
            out.add(f"10{e}")
    if 0 < abs(v) < 0.001:
        plain = f"{v:.12f}".rstrip("0")
        out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src && sed -n 376,700p laser_rec* | grep -v 'ax\.\|plt\.' | head -260; python3 -c "
from scipy import stats as s
print(2*s.t.sf(1.80,13),2*s.t.sf(1.80,21),2*s.t.sf(1.672,7), s.f.sf(4.492,1,1466), s.f.sf(8.062,1,456))
print(88/273,70/273,71/273,695/1469,773/1282,174/456,284/504)"
```

```
Exit code 1
--[50]
##### OPTOTAG FILE
--[51]
# files for optotag
recording_path_optotag = r'N:\Liu_Wanyi\processing_data\251017_BPV4_DRG\01_raw\2025-10-17_14-51-03\Record Node 101\experiment4\recording1'
data_dir_optotag =  os.path.join(recording_path_optotag, 'continuous\Acquisition_Board-100.Rhythm Data')
pickle_dir = r"N:\Liu_Wanyi\processing_data\251017_BPV4_DRG\00_npy"
data_file_optotag = os.path.join(data_dir_optotag, 'continuous.dat').replace('\\', '/')
pickle_file_optotag = os.path.join(pickle_dir, 'optotag_20251017_153752.pickle').replace('\\', '/')### plot response to optotag
--[52]
data_raw = np.memmap(data_file_optotag, dtype = 'int16', mode='r')
--[53]
nchan = 32
# sync_idx = 384
chan_select = 7 # the channel to select

sig_threshold = 6 # number of std from mean to threshold as MU

reshaped_waveform = data_raw.reshape(int(len(data_raw) / nchan), nchan)
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def p(t,df):
    n=200000;h=60/n;c=math.gamma((df+1)/2)/math.gamma(df/2)/math.sqrt(df*math.pi)
    return 2*sum(c*(1+(t+(i+.5)*h)**2/df)**(-(df+1)/2) for i in range(n))*h
print(p(1.80,13),p(1.80,21),p(1.672,7))
E
cat > claims/liu-2026-synchrony.yaml <<'E'
# Claims for Liu, Worthy & Emanuel (2026, The Journal of Physiology), "Synchrony within Aβ
# mechanoreceptor subtypes governs signal propagation to primary somatosensory cortex",
# doi:10.1113/jp290937.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read. The version of record, full text from PubMed Central (PMC13626730, JATS flattened to
# paper/10.1113-jp290937.txt), with its Methods, all figure legends and the appendix "Full Summaries
# of LME and ANOVA Tests" (Figs. 3D, 4D, 6A to 6L and 7B). No PDF is stored, so no figure was seen;
# panels are known from their legends, the Results and the plotting code. The text refers to no
# other supplement.
#
# Archive. Only the title and description of DANDI:001788 were read ("Primary somatosensory cortex
# and sensory neuron multielectrode array recordings of responses to optogenetic activation of
# CatCh-expressing Abeta LTMRs"). No file or file list was opened.
#
# Code. https://github.com/EmanuelLab/Liu_Worthy_Emanuel_2026 at commit
# 441def484f6497f31f64e0b7445b88e37cf78561 (2026-07-14). It holds plotting notebooks for Figs. 1B-D,
# 2, 3, 4, 5, 6 and 7, and intermediate results under data/. Only the source cells were read. The
# notebook outputs and the files in data/ were not (one listing of file names and the header row of
# two csv files were seen), as they are computed from the dataset's recordings. The history was read
# too: notebook/plot_Fig1E_DRG_summary.ipynb at commit 117a87b and
# notebook/laser_recfield_MU_OE_PCA_BPV4_cleanversion.ipynb at commit 7c2ddb8 (deleted since) show
# how DRG spikes were detected and counted. The repository does NOT hold the ZETA tests, the
# z-scoring, the choice of the largest-response pad, the LFP extraction, the LME fits, the ANOVAs,
# Levene's tests or the t-tests. Its notebooks load the results of those steps.
#
# What the code settles where the Methods are silent.
#   - Time axis of the S1 rate arrays: 20 ms bins, first pulse at bin 50 (1 s). Onset is bins 50 to
#     52 (0 to 60 ms), sustained is bins 60 to 74 (200 to 500 ms), the whole stimulus is 50 to 74.
#   - Conditions 0 to 4 are synchronous and 5 to 9 asynchronous, pads in the same order in each.
#   - Difference scores are synchronous minus asynchronous z-scored rate, per unit.
#   - LFP values are baseline-subtracted and "not-normalized", in microvolts, one per session and
#     pattern, drawn on an inverted axis, then averaged over the sessions of an animal.
#   - Sex by animal. Male BRC2, BRC5, BRN5, BTT1, BTT3, BPO5, BPU4, BQD3, BTK4, BTM2, BTM3. Female
#     BQQ4, BRD2, BRO3, BRO4, BUF4, BPP1, BPV4, BPV5, BQE3, BTN4, BTR5.
#   - Sessions (plot_Fig7B_LFP_avg.ipynb). Forepaw TrkC BQQ4 days 1-3, BRD2 days 1-2, BRC2 days 1-2,
#     BRC5 day 2, BRN5 day 1, BRO4 days 1-2, BTT3 day 7, BRO3 day 7. Forepaw TrkB BPP1 day 2, BPU4
#     days 1-2, BPO5 day 2, BPV4 days 1-2, BQE3 days 1 and 3, BQD3 day 2, BPV5 day 2. Hindpaw TrkC
#     BTT1 day 3, BUF4 day 2, BTT3 day 2, BRO3 day 3. Hindpaw TrkB BTR5 day 1, BTM2 day 1, BTN4 day 1,
#     BTK4 day 2, BTM3 day 1.
#
# The data the paper describes. Mice expressing CatCh-EYFP in Aβ SAI-LTMRs (TrkC-CreER;Avil-FlpO;
# Ai80, "TrkC") or in Aβ RAI-LTMRs (TrkB-CreER;Avil-FlpO;Ai80, "TrkB"). Light is a 445 nm laser,
# 0.3 ms pulses.
#   1. DRG recordings under anaesthesia (32-channel probe, L4 or C7). 4 L4 LTMRs from 4 animals and 5
#      C7 LTMRs from 4 animals. Receptive field grid of 40 Hz trains, a 2, 5, 10, 20, 40 Hz series
#      (2 s each, 10 trials in the code) and the irregular 10-pulse, 0.5 s train (30 trials in the
#      code).
#   2. Paw-centre experiment, awake S1 recordings (Neuropixels 1.0). 4 TrkC mice, 8 sessions, 273
#      light-responsive units. 5, 20, 40 Hz and "physiological" 0.5 s trains, 50 trials each in
#      blocks, 5 s between trials. The physiological train copies one unit of Emanuel et al. 2021.
#   3. Forepaw S1, synchronous or asynchronous trains (10 pulses in 0.5 s) at five spots of one of
#      five pads, 30 trials per pad and pattern, 300 interleaved trials per session. TrkC 13 sessions
#      from 8 mice, 1469 units, 695 responsive (248 FS, 447 RS). TrkB 10 sessions from 7 mice, 1282
#      units, 773 responsive (257 FS, 516 RS).
#   4. The same in hindpaw S1. TrkC 4 sessions from 4 mice, 456 units, 174 responsive (63 FS, 111 RS).
#      TrkB 5 sessions from 5 mice, 504 units, 284 responsive (84 FS, 200 RS).
#   LFP was recorded at 2.5 kHz in experiments 3 and 4. Histology of paw skin and electrode tracks.
#
# Inconsistencies in the paper that bear on the claims.
#   - Sustained responses in experiment 2: 70 of 273 is 25.6% and 71 of 273 is 26.0%, while the text
#     pairs 26.0% with 70 (40 Hz) and 25.6% with 71 (physiological).
#   - Forepaw responsive fractions: "t(13) = 1.80, p = 0.0867". With 13 degrees of freedom (15
#     animals) t = 1.80 gives p = 0.095; with 21 (23 sessions) it gives p = 0.086.
#   - Fig. 1E legend calls all nine DRG units Aβ RAI-LTMRs; the Results say CatCh-expressing Aβ LTMRs.
#   - The Results on Fig. 6I-L name the factors loosely ("cell type and genotype or fixed effects of
#     layer" for both the layer and the cell type panels). The claims follow the appendix models.
#   - The model lines printed for Figs. 6G and 6H contain slips ("cond:enoGroup", and the pad-count
#     model repeated for 6H). They are read as the Fig. 6A and 6B models on hindpaw units.
#   - Fig. 6I: one coefficient, layer V by genotype, has p = 0.042, while the ANOVA of the interaction
#     has p = 0.137. The paper reports no interaction, which is the ANOVA.
#   - The Methods list 13 TrkB mice as 5 males and 7 females.
#   - In plot_Fig2B_S1center.ipynb the 40 Hz grand mean is computed from the 20 Hz array, so the mean
#     line of the 40 Hz panel of Fig. 2D may be the 20 Hz one.
#   - Methods give 0.4 ms between synchronous pulses at adjacent spots; a code variable has 0.8 ms.
#   - Earlier commits print other p-values in the panels of Figs. 3 and 6. The appendix is followed.
#
# Not made into claims. The abstract says asynchronous SAI activation "rarely produced sustained
# responses", but the Results give no count or test of it; fig6b covers what they report. The
# sentence on 5 of 834 units is a result of Emanuel et al. 2021.
schema_version: 2
paper: doi:10.1113/jp290937
claims:
- id: fig1a-selective-expression
  statement: CatCh-EYFP axons innervate Merkel cells but not Meissner corpuscles in forepaw skin of
    TrkC mice, and Meissner corpuscles but not Merkel cells in TrkB mice.
  source: Results, Activation of the opsin CatCh generates high-frequency firing in Aβ LTMRs,
    paragraph 1; Figure 1A
  quote: Meissner corpuscles, but not Merkel cells, were associated with CatCh-EYFP axons in TrkB
  criterion: >-
    Judged on the immunostained skin sections (GFP, S100, Troma1; Methods, Histology). The paper
    shows example images and gives no count or test, so it can only be judged by inspection. It needs
    the images; electrophysiology cannot test it.
- id: fig1b-terminal-follows-nerve-does-not
  statement: Action potentials follow a 40 Hz train of 10 pulses reliably when the light is on the
    distal part of the optical receptive field (the axon terminal), while at more proximal sites (the
    nerve) an action potential follows only the first pulse.
  source: Results, Activation of the opsin CatCh generates high-frequency firing in Aβ LTMRs,
    paragraph 1; Figure 1B
  quote: action potentials followed the laser patterns reliably. Less reliable responses were achieved
    when the laser was directed to more proximal sites ... in that an action potential only fired in
    response to the first laser pulse
  criterion: >-
    From the receptive field mapping of the Figure 1B unit, an Aβ RAI-LTMR of the hindpaw (animal
    BPV4 in the code), with 10 pulses in 0.25 s at each grid spot. The measure is spikes in the train
    window divided by 10 pulses, averaged over the trials at a spot, as in
    plot_Fig1_DRG_example.ipynb (window 0 to 500 ms after the first pulse). The code draws three
    terminal spots (grid indices 15,10; 16,10; 15,11) and three nerve spots (4,18; 5,18; 5,17). The
    paper gives no numbers. Reproduced when, at the three terminal spots, the measure is at least 0.9
    (the paper's "reliably" has no number; 0.9 is this file's rule, near the 92.5% the example
    neuron reaches at 40 Hz), and at the three nerve spots trials hold one spike, following the first
    pulse. If the grid indices cannot be matched to the dataset, the spots are taken from the map
    itself, the distal and the proximal cluster of responding spots, and this is a deviation.
- id: fig1cd-example-neuron-follows-trains
  statement: In the example neuron the probability of an action potential after each pulse was 100% for
    2 to 20 Hz trains, 92.5% at 40 Hz, and 100% for the irregular 20 Hz train.
  source: Results, Activation of the opsin CatCh generates high-frequency firing in Aβ LTMRs,
    paragraph 2; Figure 1C and 1D
  quote: In the example neuron, the probability of action potentials after each laser pulse was 100% for
    trains at frequencies between 2 and 20 Hz and was 92.5% for trains at a frequency of 40 Hz
  expected:
  - quantity: probability of an action potential per pulse, lowest of the 2, 5, 10 and 20 Hz trains
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: probability of an action potential per pulse, 40 Hz train
    value: 92.5
    tolerance: 9.25
    unit: "%"
  - quantity: probability of an action potential per pulse, irregular 20 Hz train
    value: 100
    tolerance: 10
    unit: "%"
  criterion: >-
    The example is the unit of animal BPV4 in the code. How a pulse is scored is not stated. The
    readings are (a) the code's, spikes in each 2 s block divided by pulses in it, over 10 trials
    (plot_Fig1E_DRG_summary.ipynb; irregular train, spikes divided by 300 pulses), and (b) the share
    of pulses followed by at least one spike within 15 ms (the latency window of the code's
    receptive field notebook) or before the next pulse. Reproduced when all three values are within
    tolerance under one reading. If spikes have to be detected from the raw signal, the code's steps
    for this unit are a third-order Butterworth high-pass at 300 Hz (filtfilt) and a negative
    threshold of 6 SD (frequency series) or 7 SD (irregular train).
- id: fig1e-ltmrs-follow-up-to-40hz
  statement: Across nine LTMRs the probability of an action potential per pulse was above 95% for 2 to
    20 Hz trains, 74.9% ± 37.3% at 40 Hz and 86.3% ± 22.5% for the irregular train.
  source: Results, Activation of the opsin CatCh generates high-frequency firing in Aβ LTMRs,
    paragraph 2; Figure 1E
  quote: The probability of action potentials after each laser pulse was greater than 95% for 2–20 Hz
    pulse trains and was 74.9% ± 37.3% for the 40 Hz and 86.3% ± 22.5% the irregular-pulse train
  expected:
  - quantity: mean probability over LTMRs, 40 Hz train
    value: 74.9
    tolerance: 37.3
    unit: "%"
  - quantity: mean probability over LTMRs, irregular train
    value: 86.3
    tolerance: 22.5
    unit: "%"
  criterion: >-
    Per LTMR (4 from L4, 5 from C7) the probability as in fig1cd-example-neuron-follows-trains, with
    the same two readings of a scored pulse. Reproduced when, under one reading, the mean over LTMRs
    is above 95% at each of 2, 5, 10 and 20 Hz and the two values above are within tolerance (the
    paper's SD). The text can also be read as every LTMR being above 95%; both are shown.
- id: drg-response-latency
  statement: Responses to laser pulses had a latency of 6.09 ± 0.83 ms in the L4 DRG and 4.87 ± 0.55 ms
    in the C7 DRG.
  source: Results, Activation of the opsin CatCh generates high-frequency firing in Aβ LTMRs,
    paragraph 2
  quote: The latency of responses to laser pulses in the L4 DRG was 6.09 ± 0.83 ms (mean ± SD) and the
    latency in C7 DRG was 4.87 ± 0.55 ms
  expected:
  - quantity: mean latency, L4 DRG LTMRs
    value: 6.09
    tolerance: 0.83
    unit: ms
  - quantity: mean latency, C7 DRG LTMRs
    value: 4.87
    tolerance: 0.55
    unit: ms
  criterion: >-
    Per LTMR the median latency (plot_Fig1E_DRG_summary.ipynb loads "latency_median" per unit), then
    the mean and SD over the 4 L4 and the 5 C7 units. The latency is from pulse onset to the first
    spike, kept when between 0 and 15 ms (the code's receptive field notebook). Which pulses enter is
    not stated. The readings are (a) all pulses of the frequency series, (b) the pulses of the
    irregular train, (c) the first pulse of the receptive field trains, as in that notebook.
    Reproduced when both means are within tolerance under one reading.
- id: fig2-centre-stimulation-drives-s1
  statement: Stimulating Aβ SAI-LTMRs at the centre of the forepaw drives forepaw S1 units (273
    light-responsive units from 8 sessions in 4 mice), and at 5 Hz the units respond to each pulse.
  source: Results, Selective activation of Aβ SAI-LTMRs drives S1 neurons, paragraph 1; Figure 2B to 2D
  quote: optical stimulation directed to the centre of the forepaw generated robust S1 responses.
    Light-responsive units (n = 273 from 8 recording sessions) are shown in Fig. 2 . At a low
    stimulation frequency (5 Hz), units generated a response to each laser pulse
  expected:
  - quantity: light-responsive units in the paw-centre experiment
    value: 273
    tolerance: 27.3
    unit: units
  criterion: >-
    Light-responsive means a ZETA test with p < 0.05 for time-locked modulation by the optical
    stimulus (Methods, Analysis of optically evoked spiking activity). How the four patterns are
    combined is not stated. The readings are (a) p < 0.05 for any of the four patterns, and (b) p <
    0.05 in one test on the trials of all patterns together. The test window is not stated either.
    The readings are the 0.5 s of the stimulus, and the toolbox's default window. For the 5 Hz
    statement, rates are z-scored in 20 ms bins against the 0.8 s baseline (readings in
    fig6a-onset-interaction) and averaged over units (the grand mean of Figure 2D); it holds when the
    grand mean rises above every one of its baseline bins after each of the three pulses (0, 200 and
    400 ms in the code). The paper gives no test of this, so that rule is this file's. Reproduced when
    the unit count is within tolerance under one reading and the 5 Hz statement holds; partially
    reproduced when only one of the two does.
- id: fig2-sustained-fraction
  statement: The spike pattern in the sustained phase differed from baseline in 32.2% ± 18.8% of
    light-responsive units at 20 Hz (88 of 273), 26.0% ± 13.0% at 40 Hz (70 of 273) and 25.6% ± 22.5%
    for the physiological train (71 of 273).
  source: Results, Selective activation of Aβ SAI-LTMRs drives S1 neurons, paragraph 1; Figure 2
  quote: the spike patterns in the sustained phase of 32.2% ± 18.8% (weighted mean ± weighted SD; 88 of
    273 total units) and 26.0% ± 13.0% (70 of 273) of units differed from baseline periods at 20 and
    40 Hz, respectively ... the spiking pattern during the sustained phase differed from that at
    baseline in 25.6% ± 22.5% of units (71 of 273)
  expected:
  - quantity: units with a sustained response, 20 Hz
    value: 32.2
    tolerance: 18.8
    unit: "%"
  - quantity: units with a sustained response, 40 Hz
    value: 26.0
    tolerance: 13.0
    unit: "%"
  - quantity: units with a sustained response, physiological train
    value: 25.6
    tolerance: 22.5
    unit: "%"
  depends_on:
  - fig2-centre-stimulation-drives-s1
  criterion: >-
    Among the light-responsive units, those with p < 0.05 in a ZETA test applied to the sustained
    window, 200 to 500 ms after the first pulse, per pattern (Methods, Analysis of optically evoked
    spiking activity). The Results say "differed from baseline", but the Methods name no comparison
    with baseline beyond this test, so the test decides. Percentages are means over sessions weighted
    by units, with a weighted SD (Methods, Statistics). Reproduced when the three percentages are
    within tolerance (the paper's weighted SD). The counts are reported beside 88, 70 and 71; the
    text's percentages for 40 Hz and the physiological train appear exchanged (70 of 273 is 25.6%),
    which the tolerances absorb.
- id: fig3b-forepaw-responsive-sai
  statement: 47.3% ± 12.5% of forepaw S1 units (695 of 1469, 13 sessions, 8 mice) responded to optical
    activation of Aβ SAI-LTMRs, typically with an increase in firing rate.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 2;
    Figure 3B
  quote: Many S1 units (47.3% ± 12.5%; 695 of 1469 units collected in 13 recording sessions from 8 mice
    [4 female]) responded to optical activation of Aβ SAI-LTMRs with a change in firing pattern,
    typically an increase in firing rate
  expected:
  - quantity: responsive forepaw units, TrkC, weighted mean over sessions
    value: 47.3
    tolerance: 12.5
    unit: "%"
  - quantity: forepaw single units recorded, TrkC
    value: 1469
    tolerance: 146.9
    unit: units
  - quantity: responsive forepaw units, TrkC
    value: 695
    tolerance: 69.5
    unit: units
  criterion: >-
    A unit is responsive when a ZETA test finds time-locked modulation by the optical stimulus with p
    < 0.05 (Methods, Analysis of optically evoked spiking activity; the code's units_select, "select
    units based on zeta test results"). The paper does not say how the ten conditions (five pads by
    two patterns) are combined. The readings are (a) p < 0.05 in at least one of the ten conditions,
    uncorrected, as the paper names no correction and counts responsive pads per pattern (Figure
    3D), and (b) p < 0.05 in one test on all 300 trials. The test window is not stated. The readings
    are the 0.5 s of the stimulus, and the toolbox's default window. The number of resamplings is not
    stated; the toolbox default is a standard choice. Single units only. Reproduced when the three
    values are within tolerance under one reading, and more responsive units have a higher than a
    lower mean rate in 0 to 500 ms than in the 0.8 s baseline, over the trials of the condition with
    the largest response (fig6a-onset-interaction). Partially reproduced when the percentage is within
    tolerance and a count is not.
- id: fig3c-forepaw-responsive-rai-similar
  statement: 60.3% ± 23.5% of forepaw S1 units (773 of 1282, 10 sessions, 7 mice) responded to
    activation of Aβ RAI-LTMRs, a fraction that does not differ significantly from that for Aβ
    SAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 2;
    Figure 3C
  quote: A similar fraction (60.3% ± 23.5%; 773 of 1282 units collected in 10 recording sessions from 7
    mice [4 female]; t(13) = 1.80, p = 0.0867) responded to optical activation of Aβ RAI-LTMRs
  statistics:
  - test: Student's t-test
    statistic: t(13) = 1.80
    p: 0.0867
    n: 13 TrkC sessions from 8 mice and 10 TrkB sessions from 7 mice
  expected:
  - quantity: responsive forepaw units, TrkB, weighted mean over sessions
    value: 60.3
    tolerance: 23.5
    unit: "%"
  - quantity: forepaw single units recorded, TrkB
    value: 1282
    tolerance: 128.2
    unit: units
  - quantity: responsive forepaw units, TrkB
    value: 773
    tolerance: 77.3
    unit: units
  depends_on:
  - fig3b-forepaw-responsive-sai
  criterion: >-
    Responsive units as in fig3b-forepaw-responsive-sai, with the same reading. The absence of a
    difference is judged on a two-sided Student's t-test (equal variances) of the responsive
    fractions, TrkC against TrkB (Methods, Statistics). The unit of the test is unclear, as t(13)
    means 15 animals while the printed p fits 21 degrees of freedom, 23 sessions. The printed
    degrees of freedom decide, so the test is on one fraction per animal; sessions of an animal are
    combined by the mean of their fractions (the paper does not say; pooling its units is shown as a
    variant), and the test on sessions is shown beside it. Reproduced when p >= 0.05 and the values
    are within tolerance; not reproduced when p < 0.05; partially reproduced when p >= 0.05 and a
    value is out of tolerance.
- id: fig3d-sync-recruits-more-pads-forepaw
  statement: In forepaw S1, synchronous stimulation of Aβ LTMRs recruits responses from more pads per
    unit than asynchronous stimulation.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 3;
    Figure 3D; appendix, Fig. 3D table, row condsync
  quote: the number of pads recruited with activation of Aβ LTMRs was greater with synchronous
    stimulation than with asynchronous stimulation
  statistics:
  - about: fixed effect of stimulus condition (synchronous against asynchronous)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.493, t(10.997) = 3.263
    p: 0.00755
    ci:
      level: 0.95
      low: 0.211
      high: 0.776
    n: 695 TrkC units from 8 mice and 773 TrkB units from 7 mice
  expected:
  - quantity: LME estimate for condsync
    value: 0.493
    tolerance: 0.283
    unit: pads
  depends_on:
  - fig3b-forepaw-responsive-sai
  - fig3c-forepaw-responsive-rai-similar
  criterion: >-
    Per responsive unit and pattern, the number of the five pads that evoked a response (0 to 5). The
    paper does not say what makes a pad responsive. The reading its Methods support is a ZETA test
    with p < 0.05 on the 30 trials of that pad and pattern, with the window readings of
    fig3b-forepaw-responsive-sai. A header comment in the code's plot_Fig3D4D_npads.ipynb names
    another, a paired t-test of stimulus against baseline rate per pad and pattern, which is run as a
    variant at p < 0.05. The model is the appendix's, npads ~ cond + geno + sex + cond:geno +
    cond:sex + (cond|animalID) + (1|animalID:unitID), fitted with lme4 and lmerTest at their
    defaults, p-values by Satterthwaite's method. From the term names the reference levels are async,
    TrkB and female, so condsync is the effect in TrkB females. Reproduced when condsync is positive
    with p < 0.05 and the estimate is within tolerance (half the paper's 95% interval); partially
    reproduced when it is positive with p < 0.05 and outside the tolerance.
- id: fig3d-sai-recruits-fewer-pads-forepaw
  statement: In forepaw S1, stimulation of Aβ SAI-LTMRs recruits responses from fewer pads per unit than
    stimulation of Aβ RAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 3;
    Figure 3D; appendix, Fig. 3D table, row genoTrkC
  quote: the number of pads recruited with stimulation of Aβ SAI-LTMRs was smaller than the number of
    pads recruited with Aβ RAI-LTMRs
  statistics:
  - about: fixed effect of genotype (TrkC against TrkB)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.623, t(11.220) = -2.469
    p: 0.03078
    ci:
      level: 0.95
      low: -1.094
      high: -0.151
    n: 695 TrkC units from 8 mice and 773 TrkB units from 7 mice
  expected:
  - quantity: LME estimate for genoTrkC
    value: -0.623
    tolerance: 0.472
    unit: pads
  depends_on:
  - fig3d-sync-recruits-more-pads-forepaw
  criterion: >-
    The pad counts, readings and model of fig3d-sync-recruits-more-pads-forepaw, row genoTrkC.
    Reproduced when it is negative with p < 0.05 and within tolerance (half the paper's 95%
    interval); partially reproduced when it is negative with p < 0.05 and outside the tolerance.
- id: fig3d-no-interaction-forepaw
  statement: In forepaw S1 no interaction between stimulus condition and genotype was detected for the
    number of pads recruited.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 3;
    Figure 3D; appendix, Fig. 3D table, row condsync:genoTrkC
  quote: We did not detect an interaction between these fixed effects
  statistics:
  - about: interaction of stimulus condition and genotype
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.173, t(11.714) = 0.948
    p: 0.36233
    ci:
      level: 0.95
      low: -0.169
      high: 0.514
  depends_on:
  - fig3d-sync-recruits-more-pads-forepaw
  criterion: >-
    A claim of absence, judged on row condsync:genoTrkC of the model of
    fig3d-sync-recruits-more-pads-forepaw, with pads counted by the ZETA test. Reproduced when p >=
    0.05, not reproduced when p < 0.05. The estimate is given either way.
- id: fig3e-recording-sites-forepaw
  statement: Forepaw S1 recording locations were tightly clustered near the targeted coordinates (2.10
    mm lateral, 0.00 mm posterior to bregma).
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 3;
    Figure 3E; Methods, Histology and Surgery and craniotomy
  quote: Histological examination of the electrode tracks revealed that recording locations across
    sessions were tightly clustered near the targeted coordinates ( Fig. 3E )
  criterion: >-
    Needs the coordinates found by histology, recovered for 11 of 23 forepaw sessions (Methods,
    Histology). Targeted coordinates alone cannot test it. The paper gives no distance or test for
    "tightly clustered", so no threshold is set here. If histological coordinates are available, their
    mean, SD and distance from the target are reported and the claim is judged descriptively.
- id: fig4b-hindpaw-responsive-sai
  statement: 38.2% ± 10.6% of hindpaw S1 units (174 of 456, 4 sessions, 4 mice) responded to optical
    activation of Aβ SAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 4;
    Figure 4B
  quote: 38.2% ± 10.6% of hindpaw S1 units (174 of 456 units collected in 4 recording sessions from 4
    mice) responded to optical activation of Aβ SAI-LTMRs
  expected:
  - quantity: responsive hindpaw units, TrkC, weighted mean over sessions
    value: 38.2
    tolerance: 10.6
    unit: "%"
  - quantity: hindpaw single units recorded, TrkC
    value: 456
    tolerance: 45.6
    unit: units
  - quantity: responsive hindpaw units, TrkC
    value: 174
    tolerance: 17.4
    unit: units
  criterion: >-
    Responsive units by the ZETA test and the readings of fig3b-forepaw-responsive-sai. Reproduced
    when the three values are within tolerance under one reading; partially reproduced when the
    percentage is within tolerance and a count is not.
- id: fig4c-hindpaw-responsive-rai-similar
  statement: 56.3% ± 14.6% of hindpaw S1 units (284 of 504, 5 sessions, 5 mice) responded to activation
    of Aβ RAI-LTMRs, a fraction statistically indistinguishable from that for Aβ SAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 4;
    Figure 4C
  quote: A statistically indistinguishable fraction of hindpaw S1 units (56.3% ± 14.6%; 284 of 504 units
    collected in 5 recording sessions from 5 mice; t(7) = 1.672, p = 0.138) responded to optical
    activation of Aβ RAI-LTMRs
  statistics:
  - test: Student's t-test
    statistic: t(7) = 1.672
    p: 0.138
    n: 4 TrkC and 5 TrkB sessions, one per mouse
  expected:
  - quantity: responsive hindpaw units, TrkB, weighted mean over sessions
    value: 56.3
    tolerance: 14.6
    unit: "%"
  - quantity: hindpaw single units recorded, TrkB
    value: 504
    tolerance: 50.4
    unit: units
  - quantity: responsive hindpaw units, TrkB
    value: 284
    tolerance: 28.4
    unit: units
  depends_on:
  - fig4b-hindpaw-responsive-sai
  criterion: >-
    Responsive units as in fig4b-hindpaw-responsive-sai, with the same reading. The absence of a
    difference is judged on a two-sided Student's t-test (equal variances) of the responsive
    fractions, one per animal, TrkC against TrkB (Methods, Statistics). Reproduced when p >= 0.05 and
    the values are within tolerance; not reproduced when p < 0.05; partially reproduced when p >=
    0.05 and a value is out of tolerance.
- id: fig4d-sync-recruits-more-pads-hindpaw
  statement: In hindpaw S1, synchronous stimulation of Aβ LTMRs recruits responses from more pads per
    unit than asynchronous stimulation.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 5;
    Figure 4D; appendix, Fig. 4D table, row condsync
  quote: activation of Aβ LTMRs with synchronous stimulation recruited hindpaw S1 responses from more
    pads than with asynchronous stimulation
  statistics:
  - about: fixed effect of stimulus condition (synchronous against asynchronous)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.658, t(5.647) = 3.076
    p: 0.02353
    ci:
      level: 0.95
      low: 0.266
      high: 1.037
    n: 174 TrkC units from 4 mice and 284 TrkB units from 5 mice
  expected:
  - quantity: LME estimate for condsync
    value: 0.658
    tolerance: 0.386
    unit: pads
  depends_on:
  - fig4b-hindpaw-responsive-sai
  - fig4c-hindpaw-responsive-rai-similar
  criterion: >-
    The pad count, its readings, the model and the reference levels of
    fig3d-sync-recruits-more-pads-forepaw, on the responsive hindpaw units (the appendix prints the
    same formula). Reproduced when condsync is positive with p < 0.05 and within tolerance (half the
    paper's 95% interval); partially reproduced when it is positive with p < 0.05 and outside the
    tolerance.
- id: fig4d-sai-recruits-fewer-pads-hindpaw
  statement: In hindpaw S1, stimulation of Aβ SAI-LTMRs recruits responses from fewer pads per unit than
    stimulation of Aβ RAI-LTMRs, with no interaction between stimulus condition and genotype.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 5;
    Figure 4D; appendix, Fig. 4D table, rows genoTrkC and condsync:genoTrkC
  quote: stimulation of Aβ SAI-LTMRs recruited responses from fewer pads than stimulation of Aβ RAI-LTMRs
    (significant fixed effects of stimulus condition and genotype with no interaction; Fig. 4D )
  statistics:
  - about: fixed effect of genotype (TrkC against TrkB)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.782, t(5.683) = -2.613
    p: 0.04203
    ci:
      level: 0.95
      low: -1.324
      high: -0.253
    n: 174 TrkC units from 4 mice and 284 TrkB units from 5 mice
  - about: interaction of stimulus condition and genotype
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.025, t(5.807) = -0.103
    p: 0.92127
    ci:
      level: 0.95
      low: -0.444
      high: 0.426
  expected:
  - quantity: LME estimate for genoTrkC
    value: -0.782
    tolerance: 0.536
    unit: pads
  depends_on:
  - fig4d-sync-recruits-more-pads-hindpaw
  criterion: >-
    The model of fig4d-sync-recruits-more-pads-hindpaw. Reproduced when genoTrkC is negative with p <
    0.05 and within tolerance (half the paper's 95% interval) and condsync:genoTrkC has p >= 0.05;
    partially reproduced when genoTrkC is negative with p < 0.05 and one of the other two conditions
    fails.
- id: fig4e-recording-sites-hindpaw
  statement: Hindpaw S1 recording locations were tightly clustered near the targeted coordinates (1.65
    mm lateral, 0.60 mm posterior to bregma).
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 5;
    Figure 4E; Methods, Histology and Surgery and craniotomy
  quote: Post hoc histological examination of the electrode tracks revealed that recording locations
    across sessions were tightly clustered near the targeted coordinates ( Fig. 4E )
  criterion: >-
    As fig3e-recording-sites-forepaw, for the 8 of 9 hindpaw sessions whose track was recovered
    (Methods, Histology). The paper gives no distance or test, so no threshold is set here; with
    histological coordinates the claim is judged descriptively, and without them it cannot be tested.
- id: fig6a-onset-interaction
  statement: In forepaw S1 the effect of synchrony on the onset response depends on the LTMR subtype
    (significant interaction of stimulus condition and genotype).
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 7;
    Figure 6A; appendix, Fig. 6A table, row condsync:genoTrkC
  quote: We found a significant interaction ( Fig. 6A ) between the fixed effects of stimulus condition
    and genotype when predicting the onset response
  statistics:
  - about: interaction of stimulus condition and genotype
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.303, t(11.162) = 4.361
    p: 0.0011
    ci:
      level: 0.95
      low: 0.171
      high: 0.432
    n: 695 TrkC units from 8 mice and 773 TrkB units from 7 mice
  expected:
  - quantity: LME estimate for condsync:genoTrkC, onset
    value: 0.303
    tolerance: 0.131
    unit: z-score
  depends_on:
  - fig3b-forepaw-responsive-sai
  - fig3c-forepaw-responsive-rai-similar
  criterion: >-
    Per responsive unit, firing rates in 20 ms bins are z-scored with the mean and SD of the baseline,
    0.8 s before the first pulse (Methods, Analysis of optically evoked spiking activity). The onset
    response is the mean z over 0 to 60 ms after the first pulse (Results, paragraph 6; code bins 50
    to 52). The paper does not say over what the baseline mean and SD are taken. The readings are (a)
    each trial's own 40 baseline bins, then the mean over trials ("in each trial"; a trial with a
    silent baseline has no z-score and is left out), (b) the baseline bins of all the unit's trials
    together (the code keeps one baseline rate per unit), (c) the 40 baseline bins of the
    trial-averaged histogram of the condition. For each unit the condition with the largest response
    among the ten is found, and synchronous and asynchronous stimulation of its pad are compared
    (Results, paragraph 6). How "largest" is measured is not stated. The readings are the highest
    mean z over (i) the 0.5 s of the stimulus (the code defines this window), (ii) 0 to 60 ms, and
    (iii) as (i) but the largest absolute mean z. The three and three are crossed and every
    combination is shown. The model is the appendix's, mfrON ~ cond + geno + sex + cond:geno +
    cond:sex + (cond|animalID) + (1|animalID:unitID), with lme4 and lmerTest at their defaults,
    p-values by Satterthwaite's method, reference levels async, TrkB and female (from the term
    names). Reproduced when, under one combination, condsync:genoTrkC is positive with p < 0.05 and
    within tolerance (half the paper's 95% interval); partially reproduced when it is positive with p
    < 0.05 and outside the tolerance.
- id: fig6a-sync-larger-onset-sai-only
  statement: Synchronous stimulation of Aβ SAI-LTMRs gives larger onset responses in forepaw S1 than
    asynchronous stimulation, and this is not so for Aβ RAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 7;
    Figure 6A
  quote: post hoc paired t-tests revealed that synchronous stimulation of Aβ SAI-LTMRs produced larger
    onset responses than asynchronous stimulation, but the same was not true of stimulation of Aβ
    RAI-LTMRs
  depends_on:
  - fig6a-onset-interaction
  criterion: >-
    The paper prints no p-value for these tests. On the onset z-scores of fig6a-onset-interaction,
    with its readings, two-sided paired t-tests of synchronous against asynchronous within each
    genotype, at the level of animals (mean over an animal's units) and of units, with Bonferroni
    correction (Methods, Statistics), at 0.05. The number of comparisons is not stated. The readings
    are two (one per genotype, within each level) and four (both levels). Reproduced when, for TrkC,
    synchronous is larger and significant at both levels, and for TrkB synchronous is not
    significantly larger at either level. Partially reproduced when the TrkC effect holds at one
    level only and the TrkB condition holds. Not reproduced otherwise.
- id: fig6b-sync-larger-sustained-forepaw
  statement: Synchronous stimulation of either Aβ LTMR subtype gives larger sustained responses in
    forepaw S1 than asynchronous stimulation, with no interaction with genotype.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 7;
    Figure 6B; appendix, Fig. 6B table, rows condsync and condsync:genoTrkC
  quote: There was no interaction ( Fig. 6B ) between the fixed effects when predicting the sustained
    response and both fixed effects of stimulus condition and genotype were significant, indicating that
    synchronous stimulation of either Aβ LTMR subtype results in larger sustained responses
  statistics:
  - about: fixed effect of stimulus condition (synchronous against asynchronous)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.286, t(10.108) = 5.327
    p: 0.00032
    ci:
      level: 0.95
      low: 0.185
      high: 0.386
    n: 695 TrkC units from 8 mice and 773 TrkB units from 7 mice
  - about: interaction of stimulus condition and genotype
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.098, t(11.135) = -1.491
    p: 0.1637
    ci:
      level: 0.95
      low: -0.221
      high: 0.025
  expected:
  - quantity: LME estimate for condsync, sustained
    value: 0.286
    tolerance: 0.101
    unit: z-score
  depends_on:
  - fig6a-onset-interaction
  criterion: >-
    As fig6a-onset-interaction, with the same readings of the z-score and of the largest response,
    for the sustained response, the mean z over 200 to 500 ms after the first pulse (Results,
    paragraph 6; code bins 60 to 74), and the same model with mfrSUS as the outcome. Reproduced when,
    under one combination, condsync is positive with p < 0.05 and within tolerance (half the paper's
    95% interval) and condsync:genoTrkC has p >= 0.05; partially reproduced when condsync is positive
    with p < 0.05 and one of the other two conditions fails.
- id: fig6b-rai-larger-sustained-forepaw
  statement: Sustained responses in forepaw S1 are larger after activation of Aβ RAI-LTMRs than after
    activation of Aβ SAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 7;
    Figure 6B; appendix, Fig. 6B table, row genoTrkC
  quote: responses after activation of Aβ RAI-LTMRs were larger than those after activation of Aβ
    SAI-LTMRs
  statistics:
  - about: fixed effect of genotype (TrkC against TrkB)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.113, t(12.253) = -2.450
    p: 0.03024
    ci:
      level: 0.95
      low: -0.198
      high: -0.024
    n: 695 TrkC units from 8 mice and 773 TrkB units from 7 mice
  expected:
  - quantity: LME estimate for genoTrkC, sustained
    value: -0.113
    tolerance: 0.087
    unit: z-score
  depends_on:
  - fig6b-sync-larger-sustained-forepaw
  criterion: >-
    The model and readings of fig6b-sync-larger-sustained-forepaw, row genoTrkC. Reproduced when it is
    negative with p < 0.05 and within tolerance (half the paper's 95% interval); partially reproduced
    when it is negative with p < 0.05 and outside the tolerance.
- id: fig6cd-no-layer-effect-forepaw
  statement: In forepaw S1 the effect of synchrony (synchronous minus asynchronous response) does not
    depend on cortical layer, at onset or in the sustained period, with no layer by genotype
    interaction.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 8;
    Figure 6C and 6D; appendix, Fig. 6C and 6D ANOVA tables
  quote: There were no interactions between layer and genotype or fixed effects of layer when we used
    LMEs to predict the difference in z-scored firing rates between responses to synchronous and
    asynchronous stimulation at onset or sustained periods ( Figs. 6C - D )
  statistics:
  - about: layer, onset
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 1433.184) = 1.487
    p: 0.21618
  - about: layer by genotype, onset
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 1432.579) = 0.357
    p: 0.78432
  - about: layer, sustained
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 1433.020) = 0.572
    p: 0.63334
  - about: layer by genotype, sustained
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 1432.393) = 0.052
    p: 0.98455
  depends_on:
  - fig6a-onset-interaction
  - fig6b-sync-larger-sustained-forepaw
  criterion: >-
    A claim of absence, judged on the paper's test. Per unit, the synchronous minus asynchronous z of
    fig6a-onset-interaction (onset) and fig6b-sync-larger-sustained-forepaw (sustained), under the
    readings used there. The model is the appendix's, diff ~ layer + geno + sex + layer:geno +
    layer:sex + (1|animalID), and the test is the ANOVA table of lmerTest at its defaults, whose
    columns the appendix prints. Layers are II/III (119 to 416.5 µm), IV (416.5 to 535.5), V (535.5 to
    952) and VI (952 to 1200), after shifting depths so that the centre of layer IV, the earliest
    current sink, is at 476 µm (Methods, Laminar and cell-type identification). Units in no layer are
    left out, as the code keeps the four layers only. The Methods take the sink at the onset of skin
    indentation, but describe no indentation in these sessions. The readings are the layer or
    registered depth the dataset gives, and, where it gives none, the sink at indentation if it was
    recorded or else at the first laser pulse. Reproduced when layer and layer:geno have p >= 0.05 for
    both periods; not reproduced when any has p < 0.05, with the ones that do named.
- id: fig6c-genotype-onset-difference
  statement: In forepaw S1 the gain in onset response from synchrony is larger for Aβ SAI-LTMRs than for
    Aβ RAI-LTMRs in the by-layer model, matching the interaction of Figure 6A.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 8;
    Figure 6C; appendix, Fig. 6C tables
  quote: The fixed effect of genotype was significant at the onset response ( Fig. 6C ), reflecting the
    interaction reported in Fig. 6A
  statistics:
  - about: genotype, onset
    test: ANOVA of the linear mixed effects model
    statistic: F(1, 13.129) = 14.656
    p: 0.00206
  - about: genotype coefficient (TrkC against TrkB, layer II/III), onset
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.310, t(46.587) = 3.019
    p: 0.0041
    ci:
      level: 0.95
      low: 0.117
      high: 0.502
  depends_on:
  - fig6cd-no-layer-effect-forepaw
  criterion: >-
    The onset model of fig6cd-no-layer-effect-forepaw. Reproduced when genotype has p < 0.05 in the
    ANOVA table and the difference is larger in TrkC (positive genoTrkC estimate).
- id: fig6ef-no-cell-type-effect-forepaw
  statement: In forepaw S1 the effect of synchrony is similar in regular-spiking and fast-spiking units,
    at onset and in the sustained period, with no cell type by genotype interaction.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 8;
    Figure 6E and 6F; appendix, Fig. 6E and 6F tables
  quote: there were no interactions between cell type and genotype, or fixed effects of cell type when we
    used separate LMEs to predict the difference in z-scored firing rates between responses to
    synchronous and asynchronous stimulation at onset or sustained periods ( Figs. 6E - F )
  statistics:
  - about: cell type (RS against FS), onset
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.035, t(1455.790) = 0.635
    p: 0.52534
  - about: cell type by genotype, onset
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.014, t(1457.189) = -0.194
    p: 0.84585
  - about: cell type (RS against FS), sustained
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.057, t(1455.568) = -1.126
    p: 0.26038
  - about: cell type by genotype, sustained
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.044, t(1456.941) = 0.673
    p: 0.50119
  depends_on:
  - fig6a-onset-interaction
  - fig6b-sync-larger-sustained-forepaw
  criterion: >-
    A claim of absence, judged on the paper's test. The difference scores of
    fig6cd-no-layer-effect-forepaw for all responsive units, with the appendix's model, diff ~
    cellType + geno + sex + cellType:geno + cellType:sex + (1|animalID), rows cellTypeRS and
    cellTypeRS:genoTrkC. RS units have a trough-to-peak time above 0.55 ms and FS units 0.55 ms or
    less, on the channel with the largest amplitude (Methods, Laminar and cell-type identification).
    Reproduced when both rows have p >= 0.05 for both periods; not reproduced when any has p < 0.05,
    with the ones that do named. The FS and RS counts are reported beside the paper's (TrkC 248 and
    447, TrkB 257 and 516; Figure 5B legend).
- id: fig6g-no-onset-effect-hindpaw
  statement: In hindpaw S1 neither stimulus condition nor genotype has a significant effect on the onset
    response.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 9;
    Figure 6G; appendix, Fig. 6G table
  quote: For hindpaw S1, we did not find a significant fixed effect of stimulus condition or genotype on
    the onset response ( Fig. 6G )
  statistics:
  - about: fixed effect of stimulus condition (synchronous against asynchronous)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.149, t(3.943) = 2.292
    p: 0.08462
    ci:
      level: 0.95
      low: 0.035
      high: 0.265
    n: 174 TrkC units from 4 mice and 284 TrkB units from 5 mice
  - about: fixed effect of genotype (TrkC against TrkB)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.145, t(15.313) = -1.614
    p: 0.12697
    ci:
      level: 0.95
      low: -0.327
      high: 0.031
  depends_on:
  - fig4b-hindpaw-responsive-sai
  - fig4c-hindpaw-responsive-rai-similar
  criterion: >-
    A claim of absence, judged on the paper's test. The onset measure, readings and model of
    fig6a-onset-interaction on the responsive hindpaw units. Reproduced when condsync and genoTrkC
    both have p >= 0.05, not reproduced when either has p < 0.05. The estimates are given either way,
    as the paper's 95% interval for condsync leaves out zero.
- id: fig6h-sync-larger-sustained-hindpaw
  statement: In hindpaw S1 synchronous stimulation of Aβ LTMRs gives stronger sustained responses than
    asynchronous stimulation.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 9;
    Figure 6H; appendix, Fig. 6H table, row condsync
  quote: For the sustained response, fixed effects of stimulus condition and genotype were both
    significant, indicating that synchronous stimulation of Aβ LTMRs resulted in stronger sustained
    responses than asynchronous stimulation of Aβ LTMRs
  statistics:
  - about: fixed effect of stimulus condition (synchronous against asynchronous)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.202, t(5.914) = 3.879
    p: 0.00842
    ci:
      level: 0.95
      low: 0.104
      high: 0.292
    n: 174 TrkC units from 4 mice and 284 TrkB units from 5 mice
  expected:
  - quantity: LME estimate for condsync, sustained, hindpaw
    value: 0.202
    tolerance: 0.094
    unit: z-score
  depends_on:
  - fig6g-no-onset-effect-hindpaw
  criterion: >-
    The sustained measure, readings and model of fig6b-sync-larger-sustained-forepaw on the
    responsive hindpaw units (the appendix prints the pad-count formula above this table, read as a
    slip). Reproduced when condsync is positive with p < 0.05 and within tolerance (half the paper's
    95% interval); partially reproduced when it is positive with p < 0.05 and outside the tolerance.
- id: fig6h-sai-smaller-sustained-hindpaw
  statement: In hindpaw S1 activation of Aβ SAI-LTMRs gives smaller sustained responses than activation
    of Aβ RAI-LTMRs.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 9;
    Figure 6H; appendix, Fig. 6H table, row genoTrkC
  quote: Aβ SAI-LTMRs resulted in smaller sustained responses than Aβ RAI-LTMRs ( Fig. 6H )
  statistics:
  - about: fixed effect of genotype (TrkC against TrkB)
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.130, t(269.647) = -4.231
    p: 0.00003
    ci:
      level: 0.95
      low: -0.191
      high: -0.069
    n: 174 TrkC units from 4 mice and 284 TrkB units from 5 mice
  expected:
  - quantity: LME estimate for genoTrkC, sustained, hindpaw
    value: -0.13
    tolerance: 0.061
    unit: z-score
  depends_on:
  - fig6h-sync-larger-sustained-hindpaw
  criterion: >-
    The model and readings of fig6h-sync-larger-sustained-hindpaw, row genoTrkC. Reproduced when it is
    negative with p < 0.05 and within tolerance (half the paper's 95% interval); partially reproduced
    when it is negative with p < 0.05 and outside the tolerance.
- id: fig6ij-no-layer-effect-hindpaw
  statement: In hindpaw S1 the effect of synchrony does not depend on cortical layer, at onset or in the
    sustained period, with no layer by genotype interaction.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 9;
    Figure 6I and 6J; appendix, Fig. 6I and 6J ANOVA tables
  quote: the effect of stimulus condition (synchronous versus asynchronous) was similar in both
    regular-spiking (RS) and fast-spiking (FS) hindpaw S1 units and across layers. There were no
    interactions between cell type and genotype or fixed effects of layer when we used LMEs to predict
    the difference in z-scored firing rates between responses to synchronous and asynchronous stimulation
    at onset or sustained periods ( Figs. 6I - J )
  statistics:
  - about: layer, onset
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 441.956) = 0.953
    p: 0.41475
  - about: layer by genotype, onset
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 442.007) = 1.855
    p: 0.1365
  - about: layer, sustained
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 442.237) = 1.037
    p: 0.37607
  - about: layer by genotype, sustained
    test: ANOVA of the linear mixed effects model
    statistic: F(3, 442.277) = 0.653
    p: 0.58114
  depends_on:
  - fig6g-no-onset-effect-hindpaw
  - fig6h-sync-larger-sustained-hindpaw
  criterion: >-
    A claim of absence, judged on the paper's test. The layers, model and ANOVA table of
    fig6cd-no-layer-effect-forepaw on the responsive hindpaw units. The sentence quoted says "cell
    type and genotype"; the panels and the appendix show layer and genotype. Reproduced when layer and
    layer:geno have p >= 0.05 for both periods; not reproduced when any has p < 0.05, with the ones
    that do named. Single coefficients do not decide (the paper's layer V by genotype coefficient at
    onset has p = 0.04235). The layer by sex interaction, which the appendix has significant and the
    Results do not mention, is reported.
- id: fig6kl-no-cell-type-effect-hindpaw
  statement: In hindpaw S1 the effect of synchrony is similar in regular-spiking and fast-spiking units,
    at onset and in the sustained period, with no cell type by genotype interaction.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 9;
    Figure 6K and 6L; appendix, Fig. 6K and 6L tables
  quote: the effect of stimulus condition (synchronous versus asynchronous) was similar in both
    regular-spiking (RS) and fast-spiking (FS) hindpaw S1 units and across layers ... there were no
    interactions between cell type and genotype or fixed effects of layer when we used separate LMEs to
    predict the difference in z-scored firing rates between responses to synchronous and asynchronous
    stimulation at onset or sustained periods ( Figs. 6K - L )
  statistics:
  - about: cell type (RS against FS), onset
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.070, t(452.000) = -0.825
    p: 0.40969
  - about: cell type by genotype, onset
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.002, t(450.086) = 0.022
    p: 0.9825
  - about: cell type (RS against FS), sustained
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = -0.039, t(451.937) = -0.570
    p: 0.56929
  - about: cell type by genotype, sustained
    test: linear mixed effects model, Satterthwaite's method
    statistic: estimate = 0.063, t(450.983) = 0.814
    p: 0.41605
  depends_on:
  - fig6g-no-onset-effect-hindpaw
  - fig6h-sync-larger-sustained-hindpaw
  criterion: >-
    A claim of absence, judged on the paper's test. The cell types, model and rows of
    fig6ef-no-cell-type-effect-forepaw on the responsive hindpaw units. The sentence quoted says
    "fixed effects of layer"; the panels and the appendix show cell type. Reproduced when both rows
    have p >= 0.05 for both periods; not reproduced when any has p < 0.05, with the ones that do
    named. The FS and RS counts are reported beside the paper's (TrkC 63 and 111, TrkB 84 and 200;
    Figure 5B legend).
- id: rai-larger-variability-forepaw
  statement: In forepaw S1 responses vary more between units after activation of Aβ RAI-LTMRs than of Aβ
    SAI-LTMRs, for onset and sustained responses and for both stimulation patterns.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 10
  quote: "In both forepaw S1 and hindpaw S1, stimulation of Aβ RAI-LTMRs, whether synchronous or
    asynchronous, generated larger variability in onset and sustained responses between individual units
    than stimulation of Aβ SAI-LTMRs (S1 forepaw: ON: synchronous: F(1, 1466) = 4.492, p = 0.0342"
  statistics:
  - about: onset, synchronous
    test: Levene's test
    statistic: F(1, 1466) = 4.492
    p: 0.0342
  - about: onset, asynchronous
    test: Levene's test
    statistic: F(1, 1466) = 16.158
    p: 0.001
    p_relation: "<"
  - about: sustained, synchronous
    test: Levene's test
    statistic: F(1, 1466) = 35.548
    p: 0.001
    p_relation: "<"
  - about: sustained, asynchronous
    test: Levene's test
    statistic: F(1, 1466) = 32.764
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig6a-onset-interaction
  - fig6b-sync-larger-sustained-forepaw
  criterion: >-
    Levene's test on the responses of the responsive units (695 and 773, which gives the printed
    degrees of freedom), TrkC against TrkB, for each period and pattern (Methods, Statistics). Two
    details are open. The response is (a) the z-scored rate of Figure 6, under the readings of
    fig6a-onset-interaction, or (b) the baseline-subtracted rate in Hz of Figure 5B, same pad. The
    test's centre is the mean or the median. All are shown. Reproduced when, under one reading, all
    four tests have p < 0.05 with the larger variance in TrkB; partially reproduced when two or three
    do.
- id: rai-larger-variability-hindpaw
  statement: In hindpaw S1 responses vary more between units after activation of Aβ RAI-LTMRs than of Aβ
    SAI-LTMRs, for onset and sustained responses and for both stimulation patterns.
  source: Results, Synchronous activation of Aβ LTMRs generates sustained S1 activity, paragraph 10
  quote: "In both forepaw S1 and hindpaw S1, stimulation of Aβ RAI-LTMRs, whether synchronous or
    asynchronous, generated larger variability in onset and sustained responses between individual units
    than stimulation of Aβ SAI-LTMRs ... S1 hindpaw: ON: synchronous: F(1, 456) = 8.062, p = 0.00472"
  statistics:
  - about: onset, synchronous
    test: Levene's test
    statistic: F(1, 456) = 8.062
    p: 0.00472
  - about: onset, asynchronous
    test: Levene's test
    statistic: F(1, 456) = 9.225
    p: 0.00252
  - about: sustained, synchronous
    test: Levene's test
    statistic: F(1, 456) = 28.249
    p: 0.001
    p_relation: "<"
  - about: sustained, asynchronous
    test: Levene's test
    statistic: F(1, 456) = 29.587
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig6g-no-onset-effect-hindpaw
  - fig6h-sync-larger-sustained-hindpaw
  criterion: >-
    As rai-larger-variability-forepaw, with its readings, on the 174 TrkC and 284 TrkB responsive
    hindpaw units. Reproduced when, under one reading, all four tests have p < 0.05 with the larger
    variance in TrkB; partially reproduced when two or three do.
- id: fig7a-lfp-largest-in-layer-iv
  statement: Trial-averaged LFP responses to optical activation of either LTMR subtype are largest in
    layer IV.
  source: Results, Synchronous activation of Aβ SAI-LTMRs generates stronger sustained local field
    potentials in forepaw S1, paragraph 1; Figure 7A
  quote: Trial-averaged LFPs revealed responses to optical activation of either cell type that were
    largest in layer IV ( Fig. 7A )
  criterion: >-
    LFP band-pass filtered at 1 to 250 Hz (third-order Butterworth), aligned to the first pulse and
    averaged over trials per pad and pattern (Methods, Analysis of local field potential response),
    then over the channels of each layer, with layers assigned as in fig6cd-no-layer-effect-forepaw.
    The size of a response is the magnitude of fig7b-lfp-onset-no-difference, with its readings, on
    the pad with the largest response. Which period and sessions the sentence rests on is not stated;
    the figure shows one example TrkC session (animal BRC5, day 2, in the code). The onset window (0
    to 60 ms) is used, as it holds the largest response, and the sustained window is shown. Per
    genotype, the magnitude of each layer is averaged over patterns and then over the forepaw
    sessions. Reproduced when layer IV has the largest of the four in both genotypes; partially
    reproduced when it does in one genotype. The example session is shown on its own.
- id: fig7b-lfp-onset-no-difference
  statement: The layer IV LFP onset response does not differ between stimulus conditions or genotypes, in
    forepaw S1 or in hindpaw S1.
  source: Results, Synchronous activation of Aβ SAI-LTMRs generates stronger sustained local field
    potentials in forepaw S1, paragraph 1; Figure 7B; appendix, Fig. 7B, Forepaw S1 ON and Hindpaw S1 ON
  quote: The magnitude of the onset response did not differ between stimulus conditions or genotypes for
    both forepaw S1 and hindpaw S1 ( Fig. 7B )
  statistics:
  - about: stimulus condition, forepaw
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 13) = 0.102
    p: 0.75399
    n: 8 TrkC and 7 TrkB animals
  - about: genotype, forepaw
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 13) = 2.555
    p: 0.13395
    n: 8 TrkC and 7 TrkB animals
  - about: stimulus condition, hindpaw
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 7) = 0.365
    p: 0.56487
    n: 4 TrkC and 5 TrkB animals
  - about: genotype, hindpaw
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 7) = 0.142
    p: 0.71756
    n: 4 TrkC and 5 TrkB animals
  criterion: >-
    A claim of absence, judged on the paper's test. LFP band-pass filtered at 1 to 250 Hz with a
    third-order Butterworth filter, aligned to the first pulse, averaged over the 30 trials of each
    pad and pattern and over all layer IV channels (Methods, Analysis of local field potential
    response), with layer IV as in fig6cd-no-layer-effect-forepaw. The filter's direction is not
    stated; zero-phase filtering is used, as the code's DRG notebook does with its own filter.
    Baseline is subtracted and values stay in microvolts (code, "lfp_on_rmbase", "not-normalized").
    The baseline window for the LFP is not stated; the 0.8 s before the first pulse, the paper's
    baseline for spikes, is used as a standard choice. The magnitude in the window (onset 0 to 60 ms,
    sustained 200 to 500 ms) is not defined. The readings are (a) the size of the mean in the window,
    and (b) the size of the largest deflection from baseline in it. The code draws signed values on
    an inverted axis, so the response is negative, and a more negative value counts as larger. One pad
    per session is used, the one with the largest response; its measure is not stated. The readings
    are the largest magnitude over the ten conditions (i) in the onset window and (ii) over the 0.5 s
    of the stimulus, with both patterns then taken from that pad, as for spikes. Sessions of an animal
    are averaged. The test is a two-way ANOVA on animals, stimulus condition within and genotype
    between, for each S1 region. Reproduced when neither main effect has p < 0.05 in either region;
    not reproduced when any has. The interactions (forepaw p = 0.38777, hindpaw p = 0.06534 in the
    appendix) are reported.
- id: fig7b-sync-larger-sustained-lfp-forepaw
  statement: In forepaw S1 synchronous activation of both LTMR subtypes gives stronger sustained layer IV
    LFP activity than asynchronous activation.
  source: Results, Synchronous activation of Aβ SAI-LTMRs generates stronger sustained local field
    potentials in forepaw S1, paragraph 1; Figure 7B; appendix, Fig. 7B, Forepaw S1 sustained
  quote: For forepaw S1, synchronous activation of both Aβ LTMR subtypes generated stronger sustained LFP
    activity than asynchronous activation ( Fig. 7B )
  statistics:
  - about: stimulus condition
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 13) = 29.395
    p: 0.00012
    n: 8 TrkC and 7 TrkB animals
  - about: interaction of stimulus condition and genotype
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 13) = 0.263
    p: 0.61693
    n: 8 TrkC and 7 TrkB animals
  depends_on:
  - fig7b-lfp-onset-no-difference
  criterion: >-
    The LFP measure, readings and ANOVA of fig7b-lfp-onset-no-difference in the sustained window (200
    to 500 ms), forepaw animals. Reproduced when, under one reading, stimulus condition has p < 0.05,
    the mean magnitude is larger for synchronous stimulation in each genotype, and the interaction has
    p >= 0.05; partially reproduced when the effect of condition holds with synchronous larger overall
    and one of the other two conditions fails.
- id: fig7b-hindpaw-sustained-lfp-genotype-only
  statement: In hindpaw S1 the sustained layer IV LFP response is larger for Aβ RAI-LTMRs than for Aβ
    SAI-LTMRs, with no significant difference between synchronous and asynchronous activation.
  source: Results, Synchronous activation of Aβ SAI-LTMRs generates stronger sustained local field
    potentials in forepaw S1, paragraph 1; Figure 7B; appendix, Fig. 7B, Hindpaw S1 sustained
  quote: the responses evoked by Aβ RAI-LTMRs were larger than those evoked by Aβ SAI-LTMRs and we did
    not detect any significant differences between synchronous and asynchronous activation ( Fig. 7B )
  statistics:
  - about: genotype
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 7) = 35.851
    p: 0.00055
    n: 4 TrkC and 5 TrkB animals
  - about: stimulus condition
    test: two-way ANOVA with stimulus condition as repeated measure
    statistic: F(1, 7) = 5.142
    p: 0.05768
    n: 4 TrkC and 5 TrkB animals
  depends_on:
  - fig7b-lfp-onset-no-difference
  criterion: >-
    The LFP measure, readings and ANOVA of fig7b-lfp-onset-no-difference in the sustained window (200
    to 500 ms), hindpaw animals. The sentence does not name the window; the appendix has a genotype
    effect in the sustained window only, and the Results say the onset does not differ. Reproduced when
    genotype has p < 0.05 with the larger magnitude in TrkB and stimulus condition has p >= 0.05;
    partially reproduced when only one of the two holds.
- id: fig7b-hindpaw-lfp-smaller-than-forepaw
  statement: LFP responses in hindpaw S1 are smaller than in forepaw S1.
  source: Results, Synchronous activation of Aβ SAI-LTMRs generates stronger sustained local field
    potentials in forepaw S1, paragraph 1; Figure 7B
  quote: S1 hindpaw LFP responses were smaller than S1 forepaw LFP responses
  depends_on:
  - fig7b-lfp-onset-no-difference
  criterion: >-
    The paper reports no test of this comparison and does not name the window or the condition. With
    the per-animal layer IV magnitudes and readings of fig7b-lfp-onset-no-difference, the mean over
    animals is compared between hindpaw and forepaw for each window, genotype and pattern (eight
    comparisons, the panels of Figure 7B), without a test. Reproduced when, under one reading, the
    hindpaw mean is smaller in all eight; partially reproduced when it is smaller for both windows
    after averaging over genotypes and patterns, but not in all eight.
E
python tools/claims_check.py claims/liu-2026-synchrony.yaml paper/10.1113-jp290937.txt; grep -n '—\|rather' claims/liu-2026-synchrony.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/liu-2026-synchrony.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')],[y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/liu-2026-synchrony.yaml';s=open(p).read()
a="""The onset window (0
    to 60 ms) is used, as it holds the largest response, and the sustained window is shown. Per
    genotype,"""
b="""The readings are the
    onset window (0 to 60 ms) and the sustained window (200 to 500 ms). Per genotype,"""
assert a in s
s=s.replace(a,b)
a2="partially\n    reproduced when it does in one genotype. The example"
assert a2 in s
s=s.replace("Reproduced when layer IV has the largest of the four in both genotypes;","Reproduced when, under one reading, layer IV has the largest of the four in both genotypes;")
import re
s=re.sub(r"half(\s+)the(\s+)paper's(\s+)95%(\s+)interval",r"half\1the\2width\3of the paper's 95%\4interval",s)
open(p,'w').write(s)
E
python tools/claims_check.py claims/liu-2026-synchrony.yaml paper/10.1113-jp290937.txt; awk 'length>112' claims/liu-2026-synchrony.yaml; rm -rf "$TMPDIR/code" "$TMPDIR/src.txt"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/liu-2026-synchrony.yaml` with 37 claims. The quote checker reports 0 problems.

## Text and code read
- **Paper:** the version of record from PubMed Central (PMC13626730). It includes the Methods, all figure legends and the appendix of mixed-model (LME) and ANOVA tables. The text refers to no other supplement.
- **Figures:** no PDF is stored, so I did not see any figure panels.
- **Code:** `EmanuelLab/Liu_Worthy_Emanuel_2026` at commit `441def4`, plus deleted notebooks in its history. I read source cells only, because `data/` and the notebook outputs are derived from the dataset. I did see the file names there and the header rows of two CSV files.
- **Archive:** only the title and description of DANDI:001788.

## Claims
| | Count |
|---|---|
| Claims | 37 |
| With quotes | 37 |
| With statistics | 23 (80 checked p-values and interval bounds) |
| With expected values | 18 |
| With criteria | 37 |

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| Responsive unit (ZETA test) | Any condition at p < 0.05, or one test on all trials; window of 0.5 s, or the toolbox default |
| Responsive pad | ZETA test per pad and pattern; the paired t-test named in a code comment is a variant |
| Baseline for z-scores | Per trial, pooled over the unit's trials, or from the trial average |
| Pad with the "largest response" (spikes) | Mean z over 0.5 s, mean z over 0 to 60 ms, or largest absolute mean z |
| Fig. 6A post hoc correction | Two or four comparisons |
| Levene's test | z-scored or baseline-subtracted rates; centred on the mean or the median |
| LFP magnitude, and pad choice | Window mean or peak deflection; pad chosen on the onset window or the full 0.5 s |
| Fig. 7A window | Onset or sustained |
| Layer IV depth | The dataset's own layers, or the current sink at skin indentation or first laser pulse; the paper describes no indentation in these sessions |
| DRG pulse scoring and latency | Spikes per pulse, or share of pulses followed by a spike; three possible sets of pulses for latency |

Standard choices are stated for the LFP baseline window and filter direction. Where the paper gives no rule, I set my own and said so for Fig. 1B "reliably" and the Fig. 2 response to each 5 Hz pulse. The Fig. 7B hindpaw and forepaw comparison has no test in the paper, so its criterion compares means.

## Missing from the paper or code
- **Analysis code:** the repository has no code for the ZETA tests, z-scoring, pad choice, LFP extraction, LME fits, ANOVAs, Levene's tests or t-tests.
- **Post hoc p-values:** none are printed for Fig. 6A.
- **Recording sites:** no distance or test supports "tightly clustered" (Figs. 3E and 4E), so those claims can only be judged descriptively. Fig. 1A needs the histology images.
- **"Rarely produced sustained responses":** this abstract statement has no count or test in the Results, so it is not a claim.

## Inconsistencies in the paper
These are also recorded in the file's opening comment.
- **Fig. 2 percentages:** 26.0% and 25.6% appear swapped against their counts (70 and 71 of 273).
- **Forepaw t-test:** the printed t(13) = 1.80 gives p = 0.095. The printed p = 0.0867 fits about 21 degrees of freedom, which suggests a test on sessions, not animals. The criterion uses animals and shows the session test beside it.
- **Appendix formulas:** those printed for Figs. 6G and 6H contain slips.
- **Fig. 2D code:** the 40 Hz mean is computed from the 20 Hz array.

## End of run

22 turns, 6 minutes, $2.69 at API prices, result: success.
