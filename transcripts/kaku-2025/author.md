# kaku-2025 · author · run 48758699370

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries attempts claims paper; wc -l docs/protocol.md README.md docs/design.md
```

```
Fri Dec 11 10:06:15 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 1333 more lines not kept]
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
cat claims/kaku-2025.yaml; cat papers/datasets/kaku-2025.yaml; ls papers/author-notes 2>/dev/null | grep kaku; ls questions | grep kaku; cat docs/archives/dandi.md
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85b1183a-0ae4-4704-83ba-aa75aa8d4967/tool-results/bihxatrkv.txt

Preview (first 2KB):
# Claims for Kaku, Liu et al. (2025), "A brainstem map of orofacial rhythms", bioRxiv
# doi:10.1101/2025.01.27.635041, on dandiset 001619.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the bioRxiv preprint, version 1 (posted January 27, 2025), as served on its web
# page, stored in paper/10.1101-2025.01.27.635041.txt: main text, legends of Figures 1 to 5,
# Methods and references, and the supplement "Extended Data Figures" (the legends of Extended
# Data Figures 1 to 12, from the supplement PDF, extracted to text). The display equations of
# the Methods (the circular Gaussian tuning curve and the VAF) are missing from the text; the
# words around them name every term. The Figure 5 legend stops at panel f, although the
# Results cite a Figure 5g. No later version was read. Data the dandiset description names: its
# title and description only (no data or file was looked at).
#
# Code read: github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe (2026-06-18). The preprint
# says "Code used for analyses will be deposited upon publication"; this repository is the one
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85b1183a-0ae4-4704-83ba-aa75aa8d4967/tool-results/bihxatrkv.txt"
}
```

```
1	# Claims for Kaku, Liu et al. (2025), "A brainstem map of orofacial rhythms", bioRxiv
2	# doi:10.1101/2025.01.27.635041, on dandiset 001619.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the bioRxiv preprint, version 1 (posted January 27, 2025), as served on its web
7	# page, stored in paper/10.1101-2025.01.27.635041.txt: main text, legends of Figures 1 to 5,
8	# Methods and references, and the supplement "Extended Data Figures" (the legends of Extended
9	# Data Figures 1 to 12, from the supplement PDF, extracted to text). The display equations of
10	# the Methods (the circular Gaussian tuning curve and the VAF) are missing from the text; the
11	# words around them name every term. The Figure 5 legend stops at panel f, although the
12	# Results cite a Figure 5g. No later version was read. Data the dandiset description names: its
13	# title and description only (no data or file was looked at).
14	#
15	# Code read: github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe (2026-06-18). The preprint
16	# says "Code used for analyses will be deposited upon publication"; this repository is the one
17	# the dandiset description names as "the corresponding analysis code", and its README points
18	# at the preprint v1 and at dandiset 001619. It holds process_mat.py (unit quality filter,
19	# trial filter, tongue and inspiration onsets, lick bouts, licking and breathing phase tuning
20	# and modulation index, the lick-to-breath and breath-to-lick timing analyses of Figs 1f-i and
[... 811 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85b1183a-0ae4-4704-83ba-aa75aa8d4967/tool-results/bihxatrkv.txt",
 "offset": 832
}
```

```
832	  - fig2-licking-breathing-tuned-counts
833	  criterion: The unit peak difference of the header (code get_peak_diff_lick_unit), slow minus
834	    fast, per licking unit, units by O1 and recordings by O2. The legend says "Same as b", the
835	    test of Fig 1g; one-sample two-tailed t-test over units at p < 0.05 (threshold a standard
836	    choice, named here). Reproduced when the mean is positive and significant under all
837	    readings; blocked as methods_underspecified when the readings disagree.
838	- id: fig4f-breathing-units-anticipate-lick
839	  statement: Preceding a slower lick, the activity of breathing neurons was slowed in
840	    anticipation of the upcoming lick.
841	  source: Results, Coupled brainstem oscillators autonomously coordinate licking and breathing,
842	    paragraph 3; Figure 4f
843	  quote: Preceding a slower lick, the activity of breathing neurons was slowed in anticipation of
844	    the upcoming lick (Figure 4f)
845	  depends_on:
846	  - fig2-licking-breathing-tuned-counts
847	  criterion: As fig4e-licking-units-anticipate-breath, with breathing units and the code's
848	    get_peak_diff_breath_unit.
849	- id: fig4d-simultaneous-recordings
850	  statement: Licking and breathing oscillators were recorded simultaneously in 43 recordings from
851	    21 mice, with 1 to 28 licking-related and 1 to 12 breathing-related units per recording.
[... 238 more lines not kept]
```

**Agent**

Read the protocol and the claims file: 45 claims, many needing data the dandiset probably lacks. Next I'll look at the example entry formats and survey the dandiset.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025 entries/kaku-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 6000 attempts/fouke-2025-01.yaml; ls tools;
```

```
ls: cannot access 'entries/kaku-2025': No such file or directory
entries/fouke-2025:
total 140
drwxr-xr-x   2 runner runner  4096 Dec 11 09:55 .
drwxr-xr-x 413 runner runner 20480 Dec 11 10:06 ..
-rw-r--r--   1 runner runner  2144 Dec 11 09:55 README.md
-rw-r--r--   1 runner runner   907 Dec 11 09:55 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 11 09:55 omr.py
-rw-r--r--   1 runner runner 79403 Dec 11 09:55 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 11 09:55 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 11 09:55 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p README.md | head -c 5000; grep -n "README" docs/design.md | head; ls schemas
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
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import h5py, remfile, pynwb, numpy, scipy; print('ok')"; curl -s https://api.dandiarchive.org/api/dandisets/001619/versions/0.251027.1953/ | python -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description')[:3000]); print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q h5py remfile pynwb numpy scipy pandas matplotlib requests astropy nbformat 2>&1 | tail -2; python -c "import h5py,remfile,pynwb;print('ok')"; echo $TMPDIR
```

```
ok
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import requests, json
url="https://api.dandiarchive.org/api/dandisets/001619/versions/0.251027.1953/assets/?page_size=1000"
assets=[]
while url:
    r=requests.get(url).json(); assets+=r['results']; url=r['next']
print(len(assets))
json.dump(assets, open('assets.json','w'))
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in assets)
print(len(subs)); print(sorted(subs.items())[:40])
sz=sorted(a['size'] for a in assets); print(sz[0]/1e6, sz[len(sz)//2]/1e6, sz[-1]/1e6)
for a in assets[:5]: print(a['path'], a['size']/1e6)
EOF
```

```
335
31
[('sub-DL004', 8), ('sub-DL005', 7), ('sub-DL006', 8), ('sub-DL007', 8), ('sub-DL008', 2), ('sub-DL009', 7), ('sub-DL010', 8), ('sub-DL011', 8), ('sub-DL012', 8), ('sub-DL014', 6), ('sub-DL015', 7), ('sub-DL016', 10), ('sub-DL017', 15), ('sub-DL018', 9), ('sub-DL019', 6), ('sub-DL020', 8), ('sub-DL021', 10), ('sub-DL022', 8), ('sub-DL023', 15), ('sub-DL024', 18), ('sub-DL025', 18), ('sub-DL026', 18), ('sub-DL027', 6), ('sub-DL028', 15), ('sub-DL029', 13), ('sub-DL030', 16), ('sub-DL031', 14), ('sub-DL032', 14), ('sub-DL033', 16), ('sub-DL034', 15), ('sub-DL035', 14)]
133.962201 409.781111 552.522154
sub-DL004/sub-DL004_ses-20210309-20210309-211406-s2-p2_behavior+core.nwb 229.43936
sub-DL004/sub-DL004_ses-20210308-20210308-180033-s1-p1_behavior+core.nwb 349.801544
sub-DL004/sub-DL004_ses-20210309-20210309-211406-s2-p1_behavior+core.nwb 242.889018
sub-DL004/sub-DL004_ses-20210310-20210310-141528-s3-p1_behavior+core.nwb 346.378134
sub-DL004/sub-DL004_ses-20210308-20210308-180033-s1-p2_behavior+core.nwb 375.372646
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > open1.py <<'EOF'
import json, h5py, remfile, requests, sys, time
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path']==sys.argv[1]][0] if len(sys.argv)>1 else assets[0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
s3=requests.head(url,allow_redirects=True).url
t=time.time()
f=h5py.File(remfile.File(s3),'r')
def walk(g,ind=0):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset):
            extra=''
            if v.size<=3 and v.dtype.kind not in 'O': extra=str(v[()])
            elif v.dtype.kind in 'OSU' and v.size<=3: extra=str(v[()])
            print(' '*ind+k, v.shape, v.dtype, dict((kk,(vv if not hasattr(vv,'shape') or vv.size<4 else '...')) for kk,vv in v.attrs.items() if kk in ('unit','conversion','rate','starting_time','description','resolution','offset')), extra)
        else:
            print(' '*ind+k+'/', {kk:vv for kk,vv in v.attrs.items() if kk in ('neurodata_type','description')})
            walk(v,ind+2)
walk(f)
print('time',time.time()-t)
EOF
python open1.py 2>&1 | head -300
```

```
acquisition/ {}
analysis/ {}
  probe_insertion_info/ {'description': 'probe insertion info', 'neurodata_type': 'DynamicTable'}
    ap_location (1,) float64 {'description': 'ap_location'} [-1500.]
    beta (1,) float64 {'description': 'beta'} [270.]
    depth (1,) float64 {'description': 'depth'} [-5678.]
    id (1,) int64 {} [0]
    ml_location (1,) float64 {'description': 'ml_location'} [-1300.]
    phi (1,) float64 {'description': 'phi'} [145.]
    probe_type (1,) object {'description': 'probe_type'} [b'neuropixels 1.0 - 3B']
    recordable_brain_regions (1,) object {'description': 'recordable_brain_regions'} [b'left Medulla']
    skull_reference (1,) object {'description': 'skull_reference'} [b'Lambda']
    theta (1,) float64 {'description': 'theta'} [15.]
  unit_metrics/ {'description': 'neuron unit quality metrice', 'neurodata_type': 'DynamicTable'}
    amplitude_cutoff (537,) float64 {'description': 'amplitude_cutoff'} 
    avg_firing_rate (537,) float64 {'description': 'avg_firing_rate'} 
    cumulative_drift (537,) float64 {'description': 'cumulative_drift'} 
    d_prime (537,) float64 {'description': 'd_prime'} 
    drift_metric (537,) float64 {'description': 'drift_metric'} 
    duration (537,) float64 {'description': 'duration'} 
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/NuoLiLabBCM/KakuEtAl2025 code && cd code && git log --oneline | head -5 && git checkout -q fbc0abe && ls -la && wc -l *.py; wc -w paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code && ls nwb2mat && cat README.md && head -c 12000 nwb2mat/*
```

```
nwb2mat.msi
setup.exe
# KakuEtAl2025
Data analysis code for [**Kaku, Liu et al. A brainstem map of orofacial rhythms**](https://www.biorxiv.org/content/10.1101/2025.01.27.635041v1)

## Installation
#### NWB to MAT converter (MATLAB >=2024b required)
- Install nwb2mat using [setup.exe](https://github.com/NuoLiLabBCM/KakuEtAl2025/tree/main/nwb2mat). The default installation directory is `C:\Program Files\nwb2mat`.
- Add `your\MATLAB\Path\bin\win64` to PATH in environment variables. ([Help](https://www.java.com/en/download/help/path.html))


#### Environment
The environment can be installed using requirements.yml. 

`conda env create -f requirements.yml`




## Usage
[... 55 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/process_mat.py",
 "limit": 420
}
```

```
1	import scipy
2	from scipy.io import loadmat, savemat
3	from scipy import stats, signal
4	import numpy as np
5	import glob
6	import os
7	import time
8	
9	
10	def get_good_trials(mat):
11	    """ """
12	    
13	    tracking = mat['tracking']
14	    side = tracking['camera_3_side']['jaw_likelihood']
15	    bottom = tracking['camera_4_bottom']['jaw_likelihood']
16	    trials_side = tracking['camera_3_side']['trialNum']
17	    trials_bottom = tracking['camera_4_bottom']['trialNum']
18	    trials = np.array(list(set(trials_side) & set(trials_bottom)))
19	    
20	    good_trials, bad_trial_bot, bad_trial_side = [], list(set(trials_side) - set(trials_bottom)), list(set(trials_bottom) - set(trials_side))
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/process_mat.py",
 "offset": 420,
 "limit": 420
}
```

```
420	        baseline, _tofitx = np.histogram(phase_s, bins=n_bins)  
421	        _tofitx = _tofitx[:-1] + (_tofitx[1] - _tofitx[0])/2
422	        _tofity = _tofity / baseline * float(fs)
423	                       
424	        _preferred_phase,_modulation_index = compute_phase_tuning(_tofitx, _tofity)
425	        
426	        n_perm = 100
427	        n_spk = len(all_phase)
428	        di_distr = np.zeros(n_perm)
429	        di_distr_b = np.zeros(n_perm)
430	        bootstrap = np.zeros([n_perm,n_bins])
431	        for i_perm in range(n_perm):
432	            tofity_p, _ = np.histogram(np.random.choice(all_phase, n_spk), bins=n_bins) 
433	            tofity_p = tofity_p / baseline * float(fs)
434	            bootstrap[i_perm,:] = tofity_p
435	            _, di_distr[i_perm] = compute_phase_tuning(_tofitx, tofity_p)
436	            
437	            tofity_b, _ = np.histogram(np.random.choice(phase_s, n_spk), bins=n_bins) 
438	            tofity_b = tofity_b / baseline * float(fs)
439	            _, di_distr_b[i_perm] = compute_phase_tuning(_tofitx, tofity_b)
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/process_mat.py",
 "offset": 839,
 "limit": 300
}
```

```
839	    ibi=ibi[idx_keep]
840	    licks = [licks[i] for i in idx_keep]
841	    
842	    sorted_indexes=np.argsort(ibi)
843	    sorted_indexes=sorted_indexes[::-1]
844	    
845	    licks = [licks[i] for i in sorted_indexes]
846	    n_licks=n_licks[sorted_indexes]
847	    lick_bef_time=lick_bef_time[sorted_indexes]
848	    ibi=ibi[sorted_indexes]
849	    
850	    d_bound=np.median(ibi[n_licks==2])
851	
852	    psth_1_i= np.where((ibi<d_bound) & (n_licks==2))[0]
853	    psth_2_i= np.where((ibi>d_bound) & (n_licks==2))[0]
854	
855	    
856	    if (len(psth_1_i)<min_trial) | (len(psth_2_i)<min_trial):
857	        print(f'Less than {min_trial} trials')
858	        return np.array([]), np.array([]),np.array([]),np.array([]),np.array([]),np.array([]),np.array([]) 
[... 280 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/process_mat.py",
 "offset": 1138,
 "limit": 450
}
```

```
1138	                        ilf = 1/np.diff(_tongue_on[_bef])[-4:]
1139	                        if ((ilf > 3.5) & (ilf < 13)).all():
1140	                            ix.append(int(_peak*fs))
1141	            _peaks = np.array(ix)
1142	            phase_lick_restricted_peaks.append(_peaks)
1143	        
1144	        #restrict by velocity
1145	        velocity = np.diff(breath)
1146	        results = []
1147	        count = 0
1148	        start_index = None
1149	        for j in range(len(velocity)):
1150	            if (velocity[j] >= -0.07) & (velocity[j] <= 0.07):
1151	                count += 1
1152	                if start_index is None:
1153	                    start_index = j
1154	            else:
1155	                if count >= 10:
1156	                    results.append((start_index, start_index+count, count/fs))
1157	                count = 0
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > speed.py <<'EOF'
import json, h5py, remfile, requests, time, numpy as np
assets=json.load(open('assets.json'))
a=assets[0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
b=f['processing/processing module/breathing_behavior/breathing']
print(b['data'].chunks, b['data'].compression, b['timestamps'].chunks)
print('spk', f['units/spike_times'].chunks, f['units/spike_times'].compression)
print('dlc', f['processing/DLC_tracking/side-facing_camera/tongue'].chunks)
t=time.time(); d=b['data'][:3_000_000]; print('3M breathing', time.time()-t)
t=time.time(); ts=b['timestamps'][:3_000_000]; print('3M ts', time.time()-t, np.diff(ts[:10]), ts[:3])
idx=b['data_idx'][:]; print(idx[:5], idx[-3:])
t=time.time(); st=f['units/spike_times'][:]; print('spikes', time.time()-t, st[:5], st.max())
utp=f['units/unit and trial pairs'][:]; print(utp[:3,:5], utp.max())
sti=f['units/spike_times_index'][:]; print(sti[:5])
t=time.time(); tg=f['processing/DLC_tracking/side-facing_camera/tongue'][:]; print('dlc', time.time()-t, tg[:3], np.unique(tg['trial'])[:5], len(np.unique(tg['trial'])))
tr=f['intervals/trials']; print(tr['start_time'][:5], tr['stop_time'][:5], tr['trial_duration'][:5])
nf=f['processing/DLC_tracking/side-facing_camera/Nframes'][:]; print(nf[:2,:5], nf[0,-3:])
EOF
python speed.py
```

```
(19606,) gzip (19606,)
spk (19606,) gzip
dlc (19606,)
3M breathing 0.6789538860321045
3M ts 0.6035237312316895 [4.e-05 4.e-05 4.e-05 4.e-05 4.e-05 4.e-05 4.e-05 4.e-05 4.e-05] [0.e+00 4.e-05 8.e-05]
[157643 153244 150704 151639 157704] [ 158959  163279 1635562]
spikes 0.862501859664917 [4.6936     5.10836667 4.9447     1.9466     6.25533333] 65.43493333333333
[[ 2  0  0  0  0]
 [78 44 45 30 10]
 [11 11  5  2  0]] 13779
[   0   87 6052 7008 7067]
dlc 0.4386725425720215 [(1, 265.98001695, 250.44654894, 9.70930923e-05)
 (1, 265.73646951, 250.0602051 , 7.90945924e-05)
 (1, 266.57730377, 249.41054916, 6.32901283e-05)] [1 2 3 4 5] 205
[0. 0. 0. 0. 0.] [0. 0. 0. 0. 0.] [6.1486 5.9889 5.885  5.9114 6.1659]
[[265.98001695 265.73646951 266.57730377 266.57639706 266.7128787 ]
 [258.06547499 245.73381805 262.81973934 258.05229485 258.2059716 ]] [247.34268141 246.83054781 246.10358524]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'EOF'
import json, h5py, remfile, requests, time, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets.json'))
def s3(a): return requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
def one(a):
    f=h5py.File(remfile.File(s3(a)),'r')
    m={k:f['analysis/unit_metrics'][k][:] for k in ['amplitude_cutoff','avg_firing_rate','drift_metric','isi_violation','presence_ratio','unit_amp','id']}
    h={k:f['units/histology'][k][:] for k in ['ccf_x','ccf_y','ccf_z','unit','unit_region']}
    ui={k:f['units/unit_info'][k][:] for k in ['unit_id','quality','cell_type','unit_location']}
    d=pd.DataFrame({**m, **{'h_'+k:v for k,v in h.items()}, **{'ui_'+k:v for k,v in ui.items()}})
    d['path']=a['path']; d['nunits_ids']=len(f['units/id'])
    d['ntrials']=len(f['intervals/trials/id']); d['subject']=f['general/subject/subject_id'][0]
    d['session_id']=f['general/session_id'][()]
    d['ikey']=str(f['processing/DLC_tracking/insertion_key'][0]); d['skey']=str(f['processing/DLC_tracking/session_key'][0])
    d['region_probe']=f['analysis/probe_insertion_info/recordable_brain_regions'][0]
    d['ml']=f['analysis/probe_insertion_info/ml_location'][0]; d['ap']=f['analysis/probe_insertion_info/ap_location'][0]
    d['nbreath']=f['processing/processing module/breathing_behavior/breathing/data'].shape[0]
    return d
t=time.time()
with ThreadPoolExecutor(8) as ex: res=list(ex.map(one, assets))
df=pd.concat(res); df.to_pickle('survey.pkl'); print(time.time()-t, len(df))
EOF
python survey.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/survey.py", line 20, in <module>
    with ThreadPoolExecutor(8) as ex: res=list(ex.map(one, assets))
                                          ~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 453, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/survey.py", line 10, in one
    d=pd.DataFrame({**m, **{'h_'+k:v for k,v in h.items()}, **{'ui_'+k:v for k,v in ui.items()}})
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import re
s=open('survey.py').read()
s=s.replace("""    d=pd.DataFrame({**m, **{'h_'+k:v for k,v in h.items()}, **{'ui_'+k:v for k,v in ui.items()}})""","""    lens=(len(m['id']),len(h['unit']),len(ui['unit_id']),len(f['units/id']))
    if len(set(lens))>1: print(a['path'],lens)
    n=min(lens)
    d=pd.DataFrame({**{k:v[:n] for k,v in m.items()}, **{'h_'+k:v[:n] for k,v in h.items()}, **{'ui_'+k:v[:n] for k,v in ui.items()}})
    d['lens']=str(lens)""")
open('survey.py','w').write(s)
EOF
python survey.py
```

```
592.5209405422211 276135
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_pickle('survey.pkl')
print(df.lens.map(lambda s: len(set(eval(s)))>1).sum())
print(df[df.lens.map(lambda s: len(set(eval(s)))>1)].groupby('path').lens.first())
print(df.columns.tolist())
print(df.subject.nunique(), df.path.nunique(), df.session_id.nunique(), df.skey.nunique(), df.ikey.nunique())
print(df.h_unit_region.value_counts().head(40))
print(df[['ccf_x' if False else 'h_ccf_x','h_ccf_y','h_ccf_z']].describe())
print(df.ui_quality.value_counts().head(), df.ui_cell_type.value_counts().head(), df.ui_unit_location.value_counts().head())
print((df.id.values==df.h_unit.values).mean(), (df.id.values==df.ui_unit_id.values).mean())
EOF
```

```
0
Series([], Name: lens, dtype: str)
['amplitude_cutoff', 'avg_firing_rate', 'drift_metric', 'isi_violation', 'presence_ratio', 'unit_amp', 'id', 'h_ccf_x', 'h_ccf_y', 'h_ccf_z', 'h_unit', 'h_unit_region', 'ui_unit_id', 'ui_quality', 'ui_cell_type', 'ui_unit_location', 'lens', 'path', 'nunits_ids', 'ntrials', 'subject', 'session_id', 'ikey', 'skey', 'region_probe', 'ml', 'ap', 'nbreath']
31 335 335 173 335
h_unit_region
b'Spinal nucleus of the trigeminal, interpolar part'      9027
b'Principal sensory nucleus of the trigeminal'            7719
b'Medullary reticular nucleus, ventral part'              6087
b'Spinal nucleus of the trigeminal, caudal part'          5762
b'Spinal nucleus of the trigeminal, oral part'            5607
b'Intermediate reticular nucleus                     '    5121
b'Uvula (IX)                               '              4110
b'Parvicellular reticular nucleus                    '    3821
b'Simple lobule                              '            3711
b'Lobules IV-V                   '                        3659
b'arbor vitae                                '            3491
b'Medullary reticular nucleus, dorsal part     '          3482
b'Copula pyramidis                                 '      3343
b'Intermediate reticular nucleus           '              3206
b'arbor vitae                                        '    3112
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git ls-remote https://github.com/int-brain-lab/iblatlas HEAD && curl -sL -o ibl_tree.csv https://raw.githubusercontent.com/int-brain-lab/iblatlas/main/iblatlas/allen_structure_tree.csv && head -3 ibl_tree.csv && wc -l ibl_tree.csv
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
URL="https://raw.githubusercontent.com/int-brain-lab/iblatlas/b6e23a17a4e5b4740a64f75d698a83dd73cc6f7b/iblatlas/allen_structure_tree.csv"
t=pd.read_csv(URL)
df=pd.read_pickle('survey.pkl')
names=df.h_unit_region.map(lambda b: b.decode().strip())
byname=dict(zip(t.name.str.strip(), t.id))
u=names.unique(); miss=[n for n in u if n not in byname]
print(len(u), 'missing', miss)
idpath=dict(zip(t.id,t.structure_id_path)); acr=dict(zip(t.id,t.acronym)); 
def anc(n):
    i=byname.get(n); 
    if i is None: return []
    return [acr[int(x)] for x in idpath[i].strip('/').split('/')]
A={n:anc(n) for n in u}
top=pd.Series({n:('CB' if 'CB' in a else 'P' if 'P' in a else 'MY' if 'MY' in a else 'other:'+(a[-1] if a else '?')) for n,a in A.items()})
df['grp']=names.map(top)
qc=(df.presence_ratio>0.9)&(df.amplitude_cutoff<0.15)&(df.avg_firing_rate>0.2)&(df.isi_violation<10)&(df.unit_amp>150)
print('all',len(df),'qc',qc.sum(),'qc+drift',(qc&(df.drift_metric<0.5)).sum())
print(df[qc].grp.value_counts().head(20))
print((df.h_ccf_y==0).sum(), (df[qc].h_ccf_y==0).sum())
print(df[qc].groupby('path').size().describe())
print(df.avg_firing_rate.describe(), df.unit_amp.describe(), df.isi_violation.describe(), df.drift_metric.describe())
EOF
```

```
168 missing ['Paragigantocellular reticular nucleus, dorsal part', 'Medullary reticular nucleus, ventral part', '', 'Medullary reticular nucleus, dorsal part', 'Paragigantocellular reticular nucleus, lateral part', 'Spinal nucleus of the trigeminal, interpolar part', 'Lateral reticular nucleus, magnocellular part', 'Spinal nucleus of the trigeminal, caudal part', 'Spinal nucleus of the trigeminal, oral part', 'Nucleus ambiguus, ventral division', 'Nucleus ambiguus, dorsal division', 'Inferior colliculus, external nucleus', 'Inferior colliculus, central nucleus', 'Lateral reticular nucleus, parvicellular part', 'Pontine reticular nucleus, caudal part', 'Retrosplenial area, dorsal part, layer 2/3', 'Retrosplenial area, dorsal part, layer 5', 'Retrosplenial area, lateral agranular part, layer 5', 'corpus callosum, posterior forceps', 'Primary visual area, layer 6b', 'Primary visual area, layer 6a', 'Retrosplenial area, dorsal part, layer 1', 'Posterolateral visual area, layer 5', 'Primary visual area, layer 5', 'Primary visual area, layer 4', 'Posterolateral visual area, layer 6a', 'Retrosplenial area, lateral agranular part, layer 6a', 'Superior olivary complex, medial part', 'Superior olivary complex, lateral part', 'Inferior colliculus, dorsal nucleus', 'Posterolateral visual area, layer 1', 'Posterolateral visual area, layer 2/3', 'Primary visual area, layer 2/3', 'Primary visual area, layer 1', 'Superior colliculus, motor related, deep gray layer', 'Superior colliculus, motor related, intermediate white layer', 'Superior colliculus, motor related, intermediate gray layer', 'Superior colliculus, optic layer', 'Superior colliculus, zonal layer', 'Midbrain reticular nucleus, retrorubral area', 'Superior colliculus, superficial gray layer', 'Substantia nigra, reticular part', 'Substantia nigra, compact part', 'Retrosplenial area, lateral agranular part, layer 2/3', 'Superior olivary complex, periolivary region', 'Superior colliculus, motor related, deep white layer', 
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git ls-remote https://github.com/cortex-lab/allenCCF HEAD; curl -sL -o st2017.csv https://raw.githubusercontent.com/cortex-lab/allenCCF/master/structure_tree_safe_2017.csv; head -2 st2017.csv; wc -l st2017.csv; grep -c "Medullary reticular nucleus, ventral part" st2017.csv
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -i "Medullary reticular\|Spinal nucleus of the trigeminal\|Nucleus ambiguus\|Paragigantocellular\|Inferior colliculus" st2017.csv | cut -d, -f1-5 | head -30
```

```
4,141,Inferior colliculus,IC,
811,808,"Inferior colliculus central nucleus",ICc,
820,809,"Inferior colliculus dorsal nucleus",ICd,
828,810,"Inferior colliculus external nucleus",ICe,
580,213,Nucleus of the brachium of the inferior colliculus,NB,
429,336,"Spinal nucleus of the trigeminal caudal part",SPVC,
437,337,"Spinal nucleus of the trigeminal interpolar part",SPVI,
445,338,"Spinal nucleus of the trigeminal oral part",SPVO,
77,858,"Spinal nucleus of the trigeminal oral part caudal dorsomedial part",SPVOcdm,
53,855,"Spinal nucleus of the trigeminal oral part middle dorsomedial part dorsal zone",SPVOmdmd,
61,856,"Spinal nucleus of the trigeminal oral part middle dorsomedial part ventral zone",SPVOmdmv,
45,854,"Spinal nucleus of the trigeminal oral part rostral dorsomedial part",SPVOrdm,
69,857,"Spinal nucleus of the trigeminal oral part ventrolateral part",SPVOvl,
135,16,Nucleus ambiguus,AMB,
939,824,"Nucleus ambiguus dorsal division",AMBd,
143,17,"Nucleus ambiguus ventral division",AMBv,
395,190,Medullary reticular nucleus,MDRN,
1098,844,"Medullary reticular nucleus dorsal part",MDRNd,
1107,845,"Medullary reticular nucleus ventral part",MDRNv,
938,258,Paragigantocellular reticular nucleus,PGRN,
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "^def \|ttest\|median\|1/3\|/3\|0.9\|0.6\|percentile\|stats\." generate_figures.py | head -80
```

```
8:def volcano_plot_licking(mat, max_ibi=None):
105:def volcano_plot_breathing(mat):
164:def volcano_plot_licking_unit(mat, unit_key, max_ibi=None):
271:def volcano_plot_breath_unit(mat, unit_key):
344:def plot_licking_swallow_summary(licks, num_after=2, num_before=4, max_ili=1/3, min_ili=1/15, split=3):
384:    #bottom 1/3rd
390:    ax.hist(del_0neg1, bins=bins, range=(bins[0], bins[-1]), density=False, color='black', linewidth=4, histtype='step', label='\u0394(0,-1)')
391:    ax.hist(del_1neg1, bins=bins, range=(bins[0], bins[-1]), density=False, color='crimson', linewidth=4, histtype='step', label='\u0394(1,-1)')
400:def plot_breath_swallow_summary(licks, num_after=2, num_before=4, max_ili=1/2, min_ili=1/15, split=3):
439:    #bottom 1/3rd
445:    ax.hist(del_0neg1, bins=bins, range=(bins[0], bins[-1]), density=False, color='black', linewidth=4, histtype='step', label='\u0394(0,-1)')
446:    ax.hist(del_1neg1, bins=bins, range=(bins[0], bins[-1]), density=False, color='crimson', linewidth=4, histtype='step', label='\u0394(1,-1)')
455:def plot_summary(export_path):
468:        indexes = np.where(breath_tunings>0.9)[0]
477:        indexes = np.where(jaw_tunings>0.9)[0]
548:def plot_example_traces(mat, trials):
581:    session_traces_b_y=stats.zscore(session_traces_b_y,axis=None)
584:    session_traces_s_y=stats.zscore(np.vstack(session_traces_s_y),axis=None)
593:    good_breathing = stats.zscore(np.vstack(good_breathing),axis=None)
608:    ax_tong = plt.subplot(grid[0:1, 0:9])
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 344,547p generate_figures.py; sed -n 645,700p generate_figures.py; head -5 LICENSE.txt
```

```
def plot_licking_swallow_summary(licks, num_after=2, num_before=4, max_ili=1/3, min_ili=1/15, split=3):
    """ """
    ili = []
    filtered_licks = []
    for lick in licks:
        lick = np.atleast_1d(lick)
        if (lick[lick>=0].size >= num_after) & (lick[lick<0].size >= num_before): 
            before_4, before_3, before_2, before_1 = lick[lick<0][-num_before:]
            after_1, after_2 = lick[lick>=0][:num_after]
            _ili = after_1 - before_1 
            if (_ili < max_ili) & (_ili > min_ili): 
                ili.append(_ili) 
                filtered_licks.append(lick)
    ili = np.array(ili)
    sorted_ix = np.argsort(ili) 
    sorted_ix = sorted_ix[::-1] 
    licks_sorted = [filtered_licks[i] for i in sorted_ix]
    licks = licks_sorted.copy()
    
    ili_0, ili_1, ili_neg1,  = [], [], []
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if 's1-p1' in x['path']][0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
g=f['processing/3D_tracking']
for k in ['jaw_side','tongue_bottom','lickport_bottom']:
    d=g[k][:5000]; print(k, d[:3], np.nanmin(d['x']),np.nanmax(d['x']))
print(np.unique(g['jaw_side']['idx'][:])[:10], len(np.unique(g['jaw_side']['idx'][:])))
t=f['processing/DLC_tracking/side-facing_camera/tongue'][:3000]; print(t['likelihood'][:20], (t['likelihood']<0).sum())
j=f['processing/DLC_tracking/side-facing_camera/jaw'][:]; print((j['likelihood']<0).sum(), j['likelihood'].min())
print(f['intervals/trials/trial_duration'][:].min(), f['intervals/trials/trial_duration'][:].max())
EOF
```

```
Fri Dec 11 10:21:20 UTC 2026
jaw_side [(1, 2.91761261, 0.78630477, 137.87920799)
 (1, 2.94242134, 0.77385746, 137.96254369)
 (1, 2.90421727, 0.7745717 , 137.87950348)] -1.7199335104038986 5.468526292241333
tongue_bottom [(1, -4.29853668, -12.53581462, 180.06196913)
 (1, -4.25113   , -12.66137818, 179.45342957)
 (1, -4.33283463, -12.5530347 , 180.0493629 )] -11.442428491246584 -0.045103261732752586
lickport_bottom [(1, -2.97873431, -11.16984889, 170.3408052 )
 (1, -2.97821413, -11.18029384, 170.35852671)
 (1, -2.96991124, -11.18118774, 170.37001392)] -26.64905213779277 -2.632052445319819
[ 1  2  3  4  5  6  7  8  9 10] 318
[4.53312459e-05 4.19476091e-05 5.71530327e-05 5.30928955e-05
 7.61750052e-05 5.14338280e-05 4.05249521e-05 5.95505589e-05
 5.82689245e-05 5.19748137e-05 4.35948350e-05 4.43897334e-05
 4.78164329e-05 5.30108337e-05 5.64067377e-05 4.70043124e-05
 6.92434260e-05 6.30488139e-05 5.90317395e-05 5.67122297e-05] 0
248 -1.0
5.8286 15.738
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat generate_activity_maps.m | head -80
```

```
%% Init
clc; clear all
% Define directory
export_path = 'D:/mat/'; 

% Get all files ending with 'processed.mat'
files = dir(fullfile(export_path, '*processed.mat'));

% Initialize storage
ccf_unitxA = [];
ccf_unityA = [];
ccf_unitzA = [];
jaw_tuning = [];
breath_tuning = [];
swallow_tuning = [];
swallow_ccf_x = [];
swallow_ccf_y = [];
swallow_ccf_z = [];
num_events = [];
swallow_pvals = [];
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 80,140p generate_activity_maps.m; cat plotBrain.m | head -20
```

```
mi = swallow_tuning;
mi(swallow_pvals>0.01)=0;
mi(num_events<20)=0; 
mi(mi<0.3) = 0;
plotBrain
hold on
temp = swallow_ccf_x;
swallow_ccf_x(:) = 5000;
sizeVarMI = (mi*13)+5; 
[~,idx] = sort(mi);
scatter3(swallow_ccf_x(idx)/1000, swallow_ccf_z(idx)/1000, swallow_ccf_y(idx)/1000,sizeVarMI(idx),mi(idx), 'filled')
crameri('lajolla',32)
caxis([0 0.8])  
axis on
view(90, 0); xlim([3 8.4]); ylim([9 13.2]); zlim([3 8]) % sagittal view
swallow_ccf_x = temp;function plotBrain
% plot surface volumes 
fn.AnnotatedBrain = 'D:\ccf_tiff\Annotation_new_10_ds222_32bit.tif'; % 2017 v3
Anno = loadTifFast(fn.AnnotatedBrain);
sc = 0.02; %ccf
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/kaku-2025 && cd $TMPDIR/code && grep -n "max_ibi\|def volcano_plot_licking" generate_figures.py | head; sed -n 8,60p generate_figures.py
```

```
8:def volcano_plot_licking(mat, max_ibi=None):
28:    max_ibi = np.max(np.diff(inspir_onset)) if max_ibi is None else max_ibi
51:    licks[:] = [ele for i, ele in enumerate(licks) if ibi[i]<max_ibi]
52:    n_licks=n_licks[ibi<max_ibi]
53:    ibi2=ibi2[ibi<max_ibi]
54:    lick_bef_time=lick_bef_time[ibi<max_ibi]
55:    lick2_time=lick2_time[ibi<max_ibi]
56:    ibi=ibi[ibi<max_ibi]
164:def volcano_plot_licking_unit(mat, unit_key, max_ibi=None):
195:    max_ibi = np.max(np.diff(inspir_onset)) if max_ibi is None else max_ibi
def volcano_plot_licking(mat, max_ibi=None):
    inspir_onset = mat['processed']['inspir_onset']
    lick_onset_time = mat['processed']['lick_bout_onset']
    lick_offset_time = mat['processed']['lick_bout_offset']
    ton_onset = mat['processed']['tongue_onset']
    
    inspir_onset_l=[] 
    for i,val in enumerate(lick_onset_time):
        inspir_onset_l.append(inspir_onset[(inspir_onset>(lick_onset_time[i]+0.2)) & (inspir_onset<(lick_offset_time[i]-0.2))])
    inspir_onset_l=np.array(inspir_onset_l)
[... 44 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/kaku-2025/kaku.py",
 "content": "\"\"\"Helpers for testing Kaku, Liu et al. (2025), \"A brainstem map of orofacial rhythms\",\non dandiset 001619.\n\nMost of the procedures here are ports of the paper's analysis code,\ngithub.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe (MIT licence), file process_mat.py,\nnamed \"code <function>\" below. The claims file (claims/kaku-2025.yaml) names these\nfunctions in its header; where a choice comes from elsewhere, the docstring says where:\n  - \"claim\": the criterion of a claim in the claims file;\n  - \"paper\": a passage of the preprint, cited;\n  - \"assumption\": a choice the paper leaves open, said why;\n  - \"standard\": a choice that cannot change an outcome.\n\nData layout of the NWB files (one file per probe insertion, both probes of a session share\nthe behaviour). Trials are 'trial-start aligned': spike times are seconds from trial start,\nsplit per trial by the counts in units/'unit and trial pairs'; airflow is\nprocessing/'processing module'/breathing_behavior/breathing at 25 kHz with per-trial lengths in\ndata_idx; DLC tracking holds per-frame jaw, tongue and lickport x, y, likelihood per trial for\nthe side and bottom cameras at 294.1 Hz, 1471 frames per trial. CCF positions are in\nunits/histology as ccf_x (medial-lateral), ccf_y (dorsal-ventral) and ccf_z\n(anterior-posterior), in micrometres; the axis assignment is read from the paper's code\ngenerate_activity_maps.m, which plots ccf_z as AP and ccf_y as DV.\n\"\"\"\nimport os\nimport zlib\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\nfrom scipy import optimize, signal, stats\n\nDANDISET = \"001619\"\nVERSION = \"0.251027.1953\"\nAPI = \"https://api.dandiarchive.org/api\"\n# Allen CCF 2017 structure tree (names without commas), used only to group the region names\n# the files give into their parent structures (cerebellum, pons, medulla, IRN, ...).\nSTRUCTURE_TREE = (\"https://raw.githubusercontent.com/cortex-lab/allenCCF/\"\n                  \"e5a57fe7e1c9fb333fec51c29a8471131c233a76/structure_tree_safe_2017.csv\")\n\nBIN = 0.0034            # video frame (s); code get_movement_timing\nNFRAME = 1471           # frames per trial; code\nTRIAL_LEN = NFRAME * BIN  # 5.0014 s; code\nBREATH_FS = 25000.0     # airflow sampling rate; Methods, \"25 kHz\"; checked against timestamps\n\n\ndef seed(paper_claim):\n    \"\"\"Seed of a claim's generator (protocol).\"\"\"\n    return zlib.crc32(paper_claim.encode())\n\n\n# ----------------------------------------------------------------------------- archive access\ndef list_assets():\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        r = requests.get(url, timeout=60).json()\n        out += r[\"results\"]\n        url = r[\"next\"]\n    return sorted(out, key=lambda a: a[\"path\"])\n\n\ndef s3_url(asset_id):\n    r = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60)\n    return r.url\n\n\ndef open_nwb(asset_id):\n    return h5py.File(remfile.File(s3_url(asset_id)), \"r\")\n\n\ndef session_of(path):\n    \"\"\"'sub-DL004/sub-DL004_ses-20210309-..-s2-p2_behavior+core.nwb' -> (session, probe).\"\"\"\n    base = path.split(\"/\")[-1].split(\"_behavior\")[0]\n    ses, probe = base.rsplit(\"-\", 1)\n    return ses, probe\n\n\ndef _s(x):\n    return x.decode().strip() if isinstance(x, bytes) else str(x).strip()\n\n\n# ----------------------------------------------------------------------------- reading one file\ndef read_units(f):\n    \"\"\"Unit metrics, CCF positions and region labels of every unit in a file.\"\"\"\n    m = f[\"analysis/unit_metrics\"]\n    h = f[\"units/histology\"]\n    d = pd.DataFrame({k: m[k][:] for k in [\"id\", \"amplitude_cutoff\", \"avg_firing_rate\",\n                                           \"drift_metric\", \"isi_violation\", \"presence_ratio\",\n                                           \"unit_amp\"]})\n    d[\"ccf_ml\"] = h[\"ccf_x\"][:]\n    d[\"ccf_dv\"] = h[\"ccf_y\"][:]\n    d[\"ccf_ap\"] = h[\"ccf_z\"][:]\n    d[\"region\"] = [_s(x) for x in h[\"unit_region\"][:]]\n    d[\"hist_unit\"] = h[\"unit\"][:]\n    return d\n\n\ndef quality(d, drift=False):\n    \"\"\"Code get_good_units: amplitude > 150 uV, ISI violation < 10, rate > 0.2 Hz, presence\n    ratio > 0.9, amplitude cutoff < 0.15; with drift=True also drift metric < 0.5 (Methods,\n    Preprocessing; variant V1 of the claims file).\"\"\"\n    ok = ((d.presence_ratio > 0.9) & (d.amplitude_cutoff < 0.15) & (d.avg_firing_rate > 0.2)\n          & (d.isi_violation < 10) & (d.unit_amp > 150))\n    if drift:\n        ok &= d.drift_metric < 0.5\n    return ok.values\n\n\ndef read_spikes(f, rows):\n    \"\"\"Spike times (s from trial start) per unit (rows) and trial: list of lists of arrays.\"\"\"\n    st = f[\"units/spike_times\"][:]\n    idx = f[\"units/spike_times_index\"][:]\n    counts = f[\"units/unit and trial pairs\"][:]\n    out = []\n    for u in rows:\n        start = 0 if u == 0 else int(idx[u - 1])\n        sp = st[start:int(idx[u])]\n        c = np.cumsum(np.r_[0, counts[u]])\n        out.append([sp[c[t]:c[t + 1]] for t in range(counts.shape[1])])\n    return out\n\n\ndef read_behaviour(f):\n    \"\"\"DLC traces of the side and bottom cameras (trials x frames) and the airflow of every\n    trial (first TRIAL_LEN seconds).\"\"\"\n    dlc = {}\n    for cam, key in [(\"side\", \"side-facing_camera\"), (\"bottom\", \"bottom-facing_camera\")]:\n        for part in [\"jaw\", \"tongue\"]:\n            a = f[f\"processing/DLC_tracking/{key}/{part}\"][:]\n            tr = a[\"trial\"]\n            trials = np.unique(tr)\n            n = len(trials)\n            dlc[(cam, part, \"trials\")] = trials\n            for fld in [\"x\", \"y\", \"likelihood\"]:\n                dlc[(cam, part, fld)] = a[fld].reshape(n, -1)\n    b = f[\"processing/processing module/breathing_behavior/breathing\"]\n    lens = b[\"data_idx\"][:]\n    data = b[\"data\"][:]\n    starts = np.r_[0, np.cumsum(lens)[:-1]]\n    return dlc, data, lens, starts\n\n\n# ----------------------------------------------------------------------------- code ports\ndef good_trials(dlc):\n    \"\"\"Code get_good_trials: trials tracked by both cameras with no negative jaw likelihood\n    (1-based trial numbers).\"\"\"\n    ts, tb = dlc[(\"side\", \"jaw\", \"trials\")], dlc[(\"bottom\", \"jaw\", \"trials\")]\n    both = np.intersect1d(ts, tb)\n    ls = dlc[(\"side\", \"jaw\", \"likelihood\")]\n    lb = dlc[(\"bottom\", \"jaw\", \"likelihood\")]\n    keep = []\n    for t in both:\n        i, j = np.where(ts == t)[0][0], np.where(tb == t)[0][0]\n        if not (ls[i] < 0).any() and not (lb[j] < 0).any():\n            keep.append(t)\n    return np.array(keep)\n\n\ndef butter_phase(x, fs, band, order=5):\n    \"\"\"Code compute_insta_phase_amp: Butterworth band-pass (scipy butter(order)), filtfilt over\n    the concatenated trials, Hilbert phase. Returns phase + pi as the code does.\"\"\"\n    shape = x.shape\n    b, a = signal.butter(order, band, btype=\"band\", fs=fs)\n    y = signal.filtfilt(b, a, x.reshape(-1))\n    ph = np.angle(signal.hilbert(y)) + np.pi\n    return ph.reshape(shape)\n\n\ndef breathing_3p4(trials_data):\n    \"\"\"Code get_movement_timing / get_breathing: z-score the concatenated airflow of good\n    trials (first 5.0014 s each), moving average over one video frame (85 samples), keep every\n    85th sample from the 85th.\"\"\"\n    x = stats.zscore(np.concatenate(trials_data), axis=None)\n    w = int(round(BIN * BREATH_FS))\n    x = np.convolve(x, np.ones(w) / w, \"same\")\n    return x[w::w]\n\n\ndef movement_timing(tongue_l_side, tongue_l_bottom, breath_ds):\n    \"\"\"Code get_movement_timing: tongue present where the likelihood is > 0.95 in both views;\n    tongue onsets and offsets; lick bouts (licks at 3 to 9 Hz, at least three in a row);\n    inspiration onsets where the Hilbert phase (1-15 Hz, order 5) crosses 0, kept only when the\n    trace crosses -0.5 before the next onset. Times are on the concatenated trials, trial k\n    starting at k * 5.0014 s, as in the code (including its one-frame offset from [1::1]).\"\"\"\n    thr = 0.95\n    tl = ((tongue_l_side > thr) & (tongue_l_bottom > thr)).astype(float).reshape(-1)\n    tl = tl[1::1]\n    gb = breath_ds\n    ph = butter_phase(gb, 1 / BIN, (1, 15), 5)\n    cond = (ph < np.pi) & (np.roll(ph, -1) >= np.pi)\n    insp = np.argwhere(cond)[:, 0] * BIN\n    a_cond = (gb > -0.5) & (np.roll(gb, -1) <= -0.5)\n    amp_t = np.argwhere(a_cond)[:, 0] * BIN\n    keep = [v for i, v in enumerate(insp[:-1]) if np.any((amp_t > v) & (amp_t < insp[i + 1]))]\n    insp = np.array(keep)\n    # expiration onsets: phase wrapping from 2 pi to 0 (Hilbert phase pi in the convention\n    # where inspiration onset is 0); claim ed1bc's standard choice\n    expi = np.argwhere((ph > 1.5 * np.pi) & (np.roll(ph, -1) < 0.5 * np.pi))[:, 0] * BIN\n\n    on = np.argwhere((tl < 0.5) & (np.roll(tl, -1) >= 0.5))[:, 0] * BIN\n    off = np.argwhere((tl > 0.5) & (np.roll(tl, -1) <= 0.5))[:, 0] * BIN\n    ilf = 1 / np.diff(on)\n    on_all, off_all = on.copy(), off.copy()\n    on, off = on[:-1], off[:-1]\n    ton_idx = np.argwhere((ilf > 3) & (ilf < 9))[:, 0]\n    nl = np.diff(ton_idx)\n    lick_idx = np.array([t for i, t in enumerate(ton_idx[:-2]) if nl[i] == 1])\n    d = np.diff(lick_idx)\n    b_on = np.argwhere(np.roll(d, 1) >= 2)[:, 0]\n    b_off = np.argwhere(d >= 2)[:, 0]\n    if b_on[0] != 0:\n        b_on = np.r_[0, b_on]\n        b_off = np.r_[b_off, len(lick_idx) - 1]\n    bout_on = on[lick_idx[b_on]]\n    bout_off = on[lick_idx[b_off] + 2]\n    return dict(tongue_on=on, tongue_off=off, tongue_on_all=on_all, tongue_off_all=off_all,\n                bout_on=bout_on, bout_off=bout_off, insp=insp, expi=expi, breath_phase=ph)\n\n\ndef in_bouts(t, bon, boff, pad=0.2):\n    keep = np.zeros(len(t), bool)\n    for a, b in zip(bon, boff):\n        keep |= (t > a + pad) & (t < b - pad)\n    return keep\n\n\ndef breath_cycles(mt):\n    \"\"\"The breath cycles of code get_peak_diff_lick_behv (and volcano_plot_licking):\n    inspirations inside bouts (0.2 s after onset to 0.2 s before offset), with at least one\n    lick before the next inspiration and one lick before this one; cycles longer than the\n    session's longest inter-breath interval dropped. Returns a table with the code's 50 ms\n    exclusions marked (column 'keep').\"\"\"\n    insp, ton = mt[\"insp\"], mt[\"tongue_on\"]\n    il = insp[in_bouts(insp, mt[\"bout_on\"], mt[\"bout_off\"])]\n    max_ibi = np.max(np.diff(insp))\n    rows = []\n    for i in range(2, len(il) - 2):\n        lick = ton[(ton > il[i - 2]) & (ton < il[i + 2])]\n        lin = lick[(lick > il[i]) & (lick < il[i + 1])]\n        if lin.size:\n            lb = lick[lick < il[i]]\n            if len(lb):\n                rows.append(dict(t=il[i], ibi=il[i + 1] - il[i], n=lin.size,\n                                 bef=lb[-1] - il[i], last=lin[-1] - il[i],\n                                 lat=il[i + 1] - lin[-1], licks=lick - il[i]))\n    c = pd.DataFrame(rows)\n    if not len(c):\n        return c\n    c = c[c.ibi < max_ibi].reset_index(drop=True)\n    rem = ((c.n == 1) & (c.bef > -0.05) & (c.bef < 0)) | ((c.n == 2) & (c.last > c.ibi - 0.05)\n                                                         & (c.last < c.ibi))\n    c[\"keep\"] = ~rem\n    return c\n\n\ndef _peaks(psth, bins, thr_min, dist, lo, hi):\n    thr = max(np.mean(psth) + np.std(psth), thr_min)\n    p = signal.find_peaks(psth, height=thr, distance=dist)[0]\n    pk = bins[p]\n    pk = pk[(pk > lo) & (pk < hi)]\n    return pk\n\n\ndef peak_diff_lick_behv(c, min_trial=40):\n    \"\"\"Code get_peak_diff_lick_behv: two-lick cycles split at the median IBI; lick PSTHs\n    -0.4 to 1 s, 20 ms bins; first peak in 0.12-0.32 s (fast) and 0.16-0.36 s (slow);\n    returns slow minus fast (s) or nan, and the numbers of cycles.\"\"\"\n    c = c[c.keep]\n    c2 = c[c.n == 2]\n    if not len(c2):\n        return np.nan, 0, 0\n    bound = np.median(c2.ibi)\n    fast, slow = c2[c2.ibi < bound], c2[c2.ibi > bound]\n    if len(fast) < min_trial or len(slow) < min_trial:\n        return np.nan, len(fast), len(slow)\n    edges = np.arange(-0.4, 1, 0.02)\n    centers = edges[1:] - 0.01\n    p1 = np.mean([np.histogram(x, edges)[0] for x in fast.licks], 0) / 0.02\n    p2 = np.mean([np.histogram(x, edges)[0] for x in slow.licks], 0) / 0.02\n    k1 = _peaks(p1, centers, 5, 0.14 / 0.02, 0.12, 0.32)\n    k2 = _peaks(p2, centers, 5, 0.14 / 0.02, 0.16, 0.36)\n    if k1.size and k2.size:\n        return k2[0] - k1[0], len(fast), len(slow)\n    return np.nan, len(fast), len(slow)\n\n\ndef lick_cycles(mt):\n    \"\"\"The lick cycles of code get_peak_diff_breath_behv: tongue onsets inside bouts with an\n    inspiration before the next lick; inter-lick intervals at least the session's longest\n    inter-breath interval dropped.\"\"\"\n    insp, ton = mt[\"insp\"], mt[\"tongue_on\"]\n    tl = ton[in_bouts(ton, mt[\"bout_on\"], mt[\"bout_off\"])]\n    max_ili = np.max(np.diff(insp))\n    rows = []\n    for i in range(2, len(tl) - 2):\n        br = insp[(insp > tl[i - 2]) & (insp < tl[i + 2])]\n        bin_ = br[(br > tl[i]) & (br < tl[i + 1])]\n        if bin_.size:\n            rows.append(dict(t=tl[i], ili=tl[i + 1] - tl[i], first=bin_[0] - tl[i],\n                             breaths=br - tl[i]))\n    c = pd.DataFrame(rows)\n    if len(c):\n        c = c[c.ili < max_ili].reset_index(drop=True)\n    return c\n\n\ndef peak_diff_breath_behv(c, min_trial=100):\n    \"\"\"Code get_peak_diff_breath_behv: split at the median ILI; inspiration PSTHs -0.1 to\n    0.6 s, 20 ms bins; first peak in 0-0.22 s (fast) and 0-0.24 s (slow).\"\"\"\n    if not len(c):\n        return np.nan, 0, 0\n    bound = np.median(c.ili)\n    fast, slow = c[c.ili < bound], c[c.ili > bound]\n    if len(fast) < min_trial or len(slow) < min_trial:\n        return np.nan, len(fast), len(slow)\n    edges = np.arange(-0.1, 0.6, 0.02)\n    centers = edges[1:] - 0.01\n    p1 = np.mean([np.histogram(x, edges)[0] for x in fast.breaths], 0) / 0.02\n    p2 = np.mean([np.histogram(x, edges)[0] for x in slow.breaths], 0) / 0.02\n    k1 = _peaks(p1, centers, 7, 0.24 / 0.02, 0, 0.22)\n    k2 = _peaks(p2, centers, 7, 0.24 / 0.02, 0, 0.24)\n    if k1.size and k2.size:\n        return k2[0] - k1[0], len(fast), len(slow)\n    return np.nan, len(fast), len(slow)\n\n\ndef detect_swallows(breath_ds, tongue_on, n_trials, fs=1 / BIN):\n    \"\"\"Code get_breathing and detect_swallows: negated z-scored airflow at 3.4 ms, Hilbert phase\n    of the whole concatenated trace; per trial a 5-sample moving average, peaks (distance 10)\n    with phase in (1.2, 1.7); at least 5 licks in the 1.5 s before and 1 in the 0.25 s after,\n    last lick within 0.5 s, last four lick frequencies in (3.5, 13) Hz; inside a pause where the\n    velocity stays within +-0.07 for >= 50 ms. Returns (trial index, onset frame) pairs; the\n    onset is the pause start.\"\"\"\n    g = breath_ds * -1\n    res = np.zeros(g.shape[0] + 1)\n    res[:-1] = g\n    res[-1] = g[-1]\n    br = res.reshape(n_trials, -1)\n    ph = np.angle(signal.hilbert(res)).reshape(n_trials, -1)\n    ev = []\n    for i in range(n_trials):\n        b = np.convolve(br[i], np.ones(5) / 5, mode=\"same\")\n        pk, _ = signal.find_peaks(b, distance=10)\n        pp = ph[i][pk]\n        pk = pk[(pp > 1.2) & (pp < 1.7)]\n        t0 = TRIAL_LEN * i\n        to = tongue_on[(tongue_on >= t0) & (tongue_on <= t0 + TRIAL_LEN)] - t0\n        lr = []\n        if to.size:\n            for p in pk / fs:\n                bef = np.where((to <= p) & (to >= p - 1.5))[0]\n                aft = np.where((to >= p) & (to <= p + 0.25))[0]\n                if bef.size >= 5 and aft.size >= 1 and p - to[bef[-1]] < 0.5:\n                    ilf = 1 / np.diff(to[bef])[-4:]\n                    if ((ilf > 3.5) & (ilf < 13)).all():\n                        lr.append(int(p * fs))\n        lr = np.array(lr)\n        v = np.diff(b)\n        inb = (v >= -0.07) & (v <= 0.07)\n        runs, count, start = [], 0, None\n        for j in range(len(v)):\n            if inb[j]:\n                count += 1\n                if start is None:\n                    start = j\n            else:\n                if count >= 10:\n                    runs.append((start, start + count, count / fs))\n                count, start = 0, None\n        if count >= 2:\n            runs.append((start, start + count, count / fs))\n        for on, offr, dur in runs:\n            if dur >= 0.05 and lr.size and np.any((lr >= on + 1) & (lr <= offr)):\n                ev.append((i, on + 1))\n    return ev\n\n\ndef events_around(times, ev):\n    \"\"\"Code get_licks_around_event / get_breaths_around_event: event times within the event's\n    trial, relative to the event (s).\"\"\"\n    out = []\n    for i, fr in ev:\n        s = i * TRIAL_LEN\n        out.append(times[(times >= s) & (times <= s + TRIAL_LEN)] - fr * BIN - s)\n    return out\n\n\ndef swallow_intervals(aligned, max_ili, min_ili=1 / 15):\n    \"\"\"Code plot_licking_swallow_summary / plot_breath_swallow_summary: events with >= 4 events\n    before and >= 2 after; cycle 0 (spanning the swallow) in (min_ili, max_ili); rows sorted by\n    cycle 0, longest first. Returns cycle -1, 0, 1 and the latency to the first event after\n    the swallow.\"\"\"\n    rows = []\n    for x in aligned:\n        x = np.atleast_1d(x)\n        a, b = x[x >= 0], x[x < 0]\n        if a.size >= 2 and b.size >= 4:\n            c0 = a[0] - b[-1]\n            if min_ili < c0 < max_ili:\n                rows.append(dict(c_neg1=b[-1] - b[-2], c0=c0, c1=a[1] - a[0], lat=a[0]))\n    d = pd.DataFrame(rows, columns=[\"c_neg1\", \"c0\", \"c1\", \"lat\"])\n    return d\n\n\n# ----------------------------------------------------------------------------- phase tuning\n_MU = np.linspace(0, 2 * np.pi, 72, endpoint=False)\n_SD = np.geomspace(0.1, np.pi / 2, 24)\n\n\ndef _grid_basis(x):\n    d = np.abs(x[None, None, :] - _MU[:, None, None]) % (2 * np.pi)\n    d = np.minimum(d, 2 * np.pi - d)\n    g = np.exp(-0.5 * (d / _SD[None, :, None]) ** 2)\n    return g.reshape(-1, len(x)), np.repeat(_MU, len(_SD)), np.tile(_SD, len(_MU))\n\n\ndef grid_mi(Y, x):\n    \"\"\"Least-squares fit of the code's circular Gaussian (amplitude, preferred phase, width,\n    baseline; widths up to pi/2, amplitude and baseline >= 0) to many tuning curves at once:\n    phase on a 5 degree grid, width on 24 log-spaced values from 0.1 to pi/2, amplitude and\n    baseline exactly by least squares. Used for the resampled curves, where the code's\n    curve_fit (two starts) per curve would take hours; an assumption about speed, not method.\n    Returns MI = (r(phi) - r(phi - pi)) / r(phi) and the preferred phase.\"\"\"\n    Y = np.atleast_2d(Y)\n    G, mu, sd = _grid_basis(x)\n    n = Y.shape[1]\n    gm = G.mean(1)\n    Gc = G - gm[:, None]\n    ssg = (Gc ** 2).sum(1)\n    ym = Y.mean(1, keepdims=True)\n    Yc = Y - ym\n    sst = (Yc ** 2).sum(1, keepdims=True)\n    amp = (Yc @ Gc.T) / ssg\n    base = ym - amp * gm\n    sse = sst - amp ** 2 * ssg\n    g2 = (G ** 2).sum(1)\n    amp0 = (Y @ G.T) / g2\n    sse0 = (Y ** 2).sum(1, keepdims=True) - np.clip(amp0, 0, None) ** 2 * g2\n    neg_b = base < 0\n    sse = np.where(neg_b, sse0, sse)\n    amp = np.where(neg_b, np.clip(amp0, 0, None), amp)\n    base = np.where(neg_b, 0, base)\n    neg_a = amp < 0\n    sse = np.where(neg_a, sst, sse)\n    amp = np.where(neg_a, 0, amp)\n    base = np.where(neg_a, ym, base)\n    k = np.argmin(sse, 1)\n    r = np.arange(len(k))\n    A, B, S = amp[r, k], base[r, k], sd[k]\n    rmax = A + B\n    rmin = A * np.exp(-0.5 * (np.pi / S) ** 2) + B\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        mi = np.where(rmax > 0, (rmax - rmin) / rmax, 0.0)\n    return mi, mu[k]\n\n\ndef _vm(x, std, mean, amp, baseline):\n    d = np.abs(x - mean) % (2 * np.pi)\n    d = np.minimum(d, 2 * np.pi - d)\n    return amp * np.exp(-0.5 * (d / std) ** 2) + baseline\n\n\ndef curvefit_mi(x, y):\n    \"\"\"Code compute_phase_tuning: scipy curve_fit of the circular Gaussian from two starting\n    phases (the peak bin and 0), the fit with the better r2 kept; MI = (r(phi) - r(phi+pi)) /\n    r(phi).\"\"\"\n    ymax, ymin = np.max(y), np.min(y)\n    im = int(np.argmax(y))\n    best, best_r2 = None, -np.inf\n    for mu0 in (x[im], 0.0):\n        p0 = [1, mu0, ymax - ymin, ymin]\n        try:\n            p, _ = optimize.curve_fit(_vm, x, y, p0=p0,\n                                      bounds=(0, [np.pi / 2, 2 * np.pi, ymax + ymin + 1e-9,\n                                                  ymax + 1e-9]))\n        except Exception:\n            p = [1, x[im], ymax - ymin, ymin]\n        res = y - _vm(x, *p)\n        sst = np.sum((y - y.mean()) ** 2)\n        r2 = 1 - np.sum(res ** 2) / sst if sst > 0 else -np.inf\n        if r2 > best_r2 or best is None:\n            best, best_r2 = p, r2\n    p = best\n    rmax = _vm(np.array([p[1]]), *p)[0]\n    rmin = _vm(np.array([p[1] + np.pi]), *p)[0]\n    return ((rmax - rmin) / rmax if rmax > 0 else 0.0), float(p[1])\n\n\ndef tuning(spike_idx, phase, fs, rng, nres=1000, mi_thr=0.6):\n    \"\"\"Phase tuning of one unit (code get_unit_jaw_tuning / get_unit_breath_tuning): spike\n    phases in 20 bins divided by the phase occupancy, times fs; MI by curve_fit. For units with\n    MI above mi_thr, significance under the claims file's readings of V3:\n      (a) the code's scheme with 1000 resamples: MIs of 1000 resamples of the unit's spike\n          phases and of 1000 draws of the same number of random session phases, one-sided\n          Mann-Whitney U (greater);\n      (b) the grid-fit MI of the unit against the 1000 random-phase MIs, p = (k + 1) / 1001,\n          k the number at least as large;\n      (code) the code's scheme with 100 of each (the first 100), shown as a variant.\n    Drawing n phases from the session (or the unit's) phases and binning them is a multinomial\n    draw on the 20 bins, which is how they are drawn here.\"\"\"\n    phs = phase.reshape(-1)\n    edges = np.linspace(phs.min(), phs.max(), 21)\n    base = np.histogram(phs, edges)[0].astype(float)\n    x = edges[:-1] + (edges[1] - edges[0]) / 2\n    allph = np.concatenate([phase[t][s] for t, s in spike_idx]) if spike_idx else np.array([])\n    n = allph.size\n    out = dict(n_spk=n, mi=np.nan, pref=np.nan, mi_grid=np.nan, p_a=np.nan, p_b=np.nan,\n               p_code=np.nan)\n    if n < 2:\n        return out, None\n    h = np.histogram(allph, edges)[0].astype(float)\n    y = h / base * fs\n    mi, pref = curvefit_mi(x, y)\n    out.update(mi=mi, pref=pref)\n    if not (mi > mi_thr):\n        return out, (x, y)\n    mg, _ = grid_mi(y[None], x)\n    own = rng.multinomial(n, h / h.sum(), size=nres) / base * fs\n    rnd = rng.multinomial(n, base / base.sum(), size=nres) / base * fs\n    mo, _ = grid_mi(own, x)\n    mr, _ = grid_mi(rnd, x)\n    out[\"mi_grid\"] = mg[0]\n    out[\"p_a\"] = stats.mannwhitneyu(mo, mr, alternative=\"greater\").pvalue\n    out[\"p_b\"] = (np.sum(mr >= mg[0]) + 1) / (nres + 1)\n    out[\"p_code\"] = stats.mannwhitneyu(mo[:100], mr[:100], alternative=\"greater\").pvalue\n    return out, (x, y)\n\n\n# ----------------------------------------------------------------------------- swallow tuning\ndef swallow_tuning(aligned, rng, n_boot=1000):\n    \"\"\"Code get_swallow_tuning: rates in -0.3 to -0.1, -0.05 to 0.05 and 0.1 to 0.3 s around\n    swallow onset; MI against the window before and after, each divided by the larger of the\n    two window rates (reading V4 (a)); bootstrap of events (1000), p the fraction of resamples\n    in which the difference has the other sign. Reading V4 (b) divides by the peak of the\n    50 ms-smoothed swallow PSTH within +-50 ms (claims file). Also returns the time of the PSTH\n    peak within -0.15 to 0.15 s (claim ed6e). Needs >= 20 events (code).\"\"\"\n    n = len(aligned)\n    out = dict(n_sw=n, mi1=np.nan, mi2=np.nan, p1=1.0, p2=1.0, mi1_b=np.nan, mi2_b=np.nan,\n               peak_t=np.nan)\n    if n < 20:\n        return out\n    r = np.array([[np.sum((t > -0.3) & (t < -0.1)) / 0.2, np.sum((t > -0.05) & (t < 0.05)) / 0.1,\n                   np.sum((t > 0.1) & (t < 0.3)) / 0.2] for t in aligned])\n    idx = rng.integers(0, n, (n_boot, n))\n    rb = r[idx].mean(1)\n    m = r.mean(0)\n    for k, (j, key) in enumerate([(0, \"p1\"), (2, \"p2\")]):\n        d = m[1] - m[j]\n        if d > 0:\n            out[key] = np.mean((rb[:, 1] - rb[:, j]) < 0)\n        elif d < 0:\n            out[key] = np.mean((rb[:, 1] - rb[:, j]) > 0)\n        else:\n            out[key] = 1.0\n    out[\"mi1\"] = (m[1] - m[0]) / max(m[1], m[0], 1e-12)\n    out[\"mi2\"] = (m[1] - m[2]) / max(m[1], m[2], 1e-12)\n    edges = np.arange(-1, 1 + 0.001, 0.001)\n    h = np.sum([np.histogram(t, edges)[0] for t in aligned], 0) / n\n    psth = np.convolve(h, np.ones(50) / 0.05, mode=\"same\")\n    tt = edges[:-1]\n    w = (tt >= -0.05) & (tt <= 0.05)\n    pk = psth[w].max()\n    if pk > 0:\n        out[\"mi1_b\"] = (m[1] - m[0]) / pk\n        out[\"mi2_b\"] = (m[1] - m[2]) / pk\n    w2 = (tt >= -0.15) & (tt <= 0.15)\n    out[\"peak_t\"] = tt[w2][np.argmax(psth[w2])]\n    return out\n\n\n# ----------------------------------------------------------------------------- unit peak diffs\ndef peak_diff_lick_unit(c, spikes_cat, n_trial=40, nearest_median=True):\n    \"\"\"Code get_peak_diff_lick_unit: two-lick cycles split at the median IBI; spike PSTHs\n    aligned to inspiration, -0.4 to 1 s, 20 ms bins; peaks above max(mean + SD, 10 spikes/s),\n    first in 0.1-0.3 s (fast) and 0.16-0.36 s (slow). The code sorts the cycles by IBI, longest\n    first, and keeps psth_1_i[:40] of the fast half and psth_2_i[-40:] of the slow half, which\n    are the 40 cycles on each side nearest the median (nearest_median=True, the code as it\n    runs). The claims file's header describes them as the 40 fastest and 40 slowest\n    (nearest_median=False), run as a variant.\"\"\"\n    c = c[c.keep]\n    c2 = c[c.n == 2].sort_values(\"ibi\", ascending=False)\n    if not len(c2):\n        return np.nan\n    bound = np.median(c2.ibi)\n    fast, slow = c2[c2.ibi < bound], c2[c2.ibi > bound]\n    if nearest_median:\n        fast, slow = fast.iloc[:n_trial], slow.iloc[-n_trial:]\n    else:\n        fast, slow = fast.iloc[-n_trial:], slow.iloc[:n_trial]\n    if len(fast) < n_trial or len(slow) < n_trial:\n        return np.nan\n    edges = np.arange(-0.4, 1, 0.02)\n    centers = edges[1:] - 0.01\n\n    def ps(tt):\n        return np.mean([np.histogram(spikes_cat[(spikes_cat > t - 0.4) & (spikes_cat < t + 1)] - t,\n                                     edges)[0] for t in tt], 0) / 0.02\n    k1 = _peaks(ps(fast.t.values), centers, 10, 7, 0.1, 0.3)\n    k2 = _peaks(ps(slow.t.values), centers, 10, 7, 0.16, 0.36)\n    return k2[0] - k1[0] if (k1.size and k2.size) else np.nan\n\n\ndef peak_diff_breath_unit(c, spikes_cat, min_trial=100):\n    \"\"\"Code get_peak_diff_breath_unit: lick cycles split at the median ILI, spike PSTHs aligned to\n    the lick, -0.1 to 0.6 s; peaks above max(mean + SD, 10), first in 0-0.24 s (fast) and\n    0.02-0.26 s (slow).\"\"\"\n    if not len(c):\n        return np.nan\n    bound = np.median(c.ili)\n    fast, slow = c[c.ili < bound], c[c.ili > bound]\n    if len(fast) < min_trial or len(slow) < min_trial:\n        return np.nan\n    edges = np.arange(-0.1, 0.6, 0.02)\n    centers = edges[1:] - 0.01\n\n    def ps(tt):\n        return np.mean([np.histogram(spikes_cat[(spikes_cat > t - 0.1) & (spikes_cat < t + 0.6)] - t,\n                                     edges)[0] for t in tt], 0) / 0.02\n    k1 = _peaks(ps(fast.t.values), centers, 10, 12, 0, 0.24)\n    k2 = _peaks(ps(slow.t.values), centers, 10, 12, 0.02, 0.26)\n    return k2[0] - k1[0] if (k1.size and k2.size) else np.nan\n\n\n# ----------------------------------------------------------------------------- cross-correlation\ndef binned(spk_trials, trials, width):\n    \"\"\"Spike counts per trial (rows) in bins of `width` s over the first 5.0014 s.\"\"\"\n    nb = int(np.floor(TRIAL_LEN / width))\n    edges = np.arange(nb + 1) * width\n    return np.array([np.histogram(spk_trials[t], edges)[0] for t in trials], float)\n\n\ndef xcorr_shuffle(A, B, width, maxlag=0.25, nshift=50):\n    \"\"\"Cross-correlogram of unit A against unit B summed over trials (counts of B spikes at lag\n    tau after A spikes), and the trial-shifted correlograms (A on trial i with B on trial\n    i + k, k = 1..nshift, circular), claim O6. Returns lags, measured, the shifted ones.\"\"\"\n    nt, nb = A.shape\n    nfft = int(2 ** np.ceil(np.log2(2 * nb)))\n    FA = np.fft.rfft(A, nfft, axis=1)\n    FB = np.fft.rfft(B, nfft, axis=1)\n    L = int(round(maxlag / width))\n    lags = np.arange(-L, L + 1)\n\n    def cc(Fb):\n        x = np.fft.irfft((np.conj(FA) * Fb).sum(0), nfft)\n        return np.r_[x[-L:], x[:L + 1]]\n    meas = cc(FB)\n    ks = range(1, min(nshift, nt - 1) + 1)\n    sh = np.array([cc(np.roll(FB, -k, axis=0)) for k in ks])\n    return lags * width, meas, sh\n\n\n# ----------------------------------------------------------------------------- one session\ndef process_session(files, claim_seeds, xcorr=True):\n    \"\"\"Everything this attempt measures in one session. `files` is a list of (path, asset_id)\n    for the session's probe files (one or two); behaviour is read from the first and compared\n    with the second. Returns a dict of plain arrays and DataFrames.\"\"\"\n    import time\n    t0 = time.time()\n    out = dict(session=session_of(files[0][0])[0], files=[p for p, _ in files])\n    fh = [open_nwb(a) for _, a in files]\n    f = fh[0]\n    out[\"subject\"] = _s(f[\"general/subject/subject_id\"][0])\n    dlc, bdata, blens, bstarts = read_behaviour(f)\n    out[\"n_trials_file\"] = len(f[\"intervals/trials/id\"])\n    tr = f[\"intervals/trials\"]\n    out[\"trial_start_stop\"] = (tr[\"start_time\"][:], tr[\"stop_time\"][:])\n    out[\"trial_duration\"] = tr[\"trial_duration\"][:]\n    out[\"breath_len\"] = blens\n    out[\"breath_ts_check\"] = None\n    # timestamps of the first and the last trial, to check 25 kHz and trial-relative time\n    ts = f[\"processing/processing module/breathing_behavior/breathing/timestamps\"]\n    a0 = ts[0:1000]\n    a1 = ts[int(bstarts[-1]):int(bstarts[-1]) + 1000]\n    out[\"breath_ts_check\"] = (a0[:3], np.median(np.diff(a0)), a1[:3], np.median(np.diff(a1)))\n    # second probe: same behaviour?\n    same = []\n    for g in fh[1:]:\n        b2 = g[\"processing/processing module/breathing_behavior/breathing/data\"]\n        x2 = b2[:200000]\n        l2 = g[\"processing/DLC_tracking/side-facing_camera/tongue\"][:20000][\"likelihood\"]\n        same.append(dict(breath_equal=bool(np.array_equal(x2, bdata[:200000])),\n                         len_equal=bool(b2.shape[0] == bdata.shape[0]),\n                         tongue_equal=bool(np.array_equal(\n                             l2, dlc[(\"side\", \"tongue\", \"likelihood\")].reshape(-1)[:20000]))))\n    out[\"probe_same_behaviour\"] = same\n    out[\"breath_hash\"] = zlib.crc32(np.ascontiguousarray(bdata[:100000]).tobytes())\n\n    gt = good_trials(dlc)\n    out[\"good_trials\"] = gt\n    ntr = len(gt)\n    s_tr = dlc[(\"side\", \"tongue\", \"trials\")]\n    b_tr = dlc[(\"bottom\", \"tongue\", \"trials\")]\n    si = np.array([np.where(s_tr == t)[0][0] for t in gt])\n    bi = np.array([np.where(b_tr == t)[0][0] for t in gt])\n    nsamp = int(np.ceil(TRIAL_LEN * BREATH_FS - 1e-6))  # ts < 5.0014 s\n    btr = [bdata[int(bstarts[t - 1]):int(bstarts[t - 1]) + nsamp] for t in gt]\n    short = [t for t, x in zip(gt, btr) if len(x) < nsamp]\n    out[\"short_breath_trials\"] = short\n    bds = breathing_3p4(btr)\n    mt = movement_timing(dlc[(\"side\", \"tongue\", \"likelihood\")][si],\n                         dlc[(\"bottom\", \"tongue\", \"likelihood\")][bi], bds)\n    out[\"mt\"] = {k: v for k, v in mt.items() if k != \"breath_phase\"}\n    bc = breath_cycles(mt)\n    lc = lick_cycles(mt)\n    out[\"breath_cycles\"] = bc.drop(columns=[\"licks\"]) if len(bc) else bc\n    out[\"lick_cycles_n\"] = len(lc)\n    out[\"pd_lick\"] = peak_diff_lick_behv(bc) if len(bc) else (np.nan, 0, 0)\n    out[\"pd_breath\"] = peak_diff_breath_behv(lc)\n    ev = detect_swallows(bds, mt[\"tongue_on_all\"], ntr)\n    out[\"swallows\"] = ev\n    out[\"sw_licks\"] = events_around(mt[\"tongue_on_all\"], ev)\n    out[\"sw_breaths\"] = events_around(mt[\"insp\"], ev)\n\n    # phases for tuning\n    jaw = dlc[(\"side\", \"jaw\", \"y\")][si]\n    vfs = 1 / BIN\n    jaw_ph = {o: butter_phase(jaw, vfs, (3, 15), o) for o in (5, 4, 2)}\n    bt5 = np.vstack([x[:125000][::100] for x in btr])  # code: ts < 5 s, every 100th, 250 Hz\n    br_ph = {o: butter_phase(bt5, 250.0, (1, 10), o) for o in (5, 4, 2)}\n    # jaw phase at full protrusion (claim ed8e): frame of the largest 2D bottom-view tongue\n    # distance from its onset position within each tongue protrusion\n    tx = dlc[(\"bottom\", \"tongue\", \"x\")][bi].reshape(-1)\n    ty = dlc[(\"bottom\", \"tongue\", \"y\")][bi].reshape(-1)\n    prot = {o: [] for o in (5, 4, 2)}\n    on_f = np.round(mt[\"tongue_on_all\"] / BIN).astype(int) + 1\n    off_f = np.round(mt[\"tongue_off_all\"] / BIN).astype(int) + 1\n    for a in on_f:\n        later = off_f[off_f > a]\n        if not later.size:\n            continue\n        b = later[0]\n        if b - a < 2 or b - a > 60 or (a // NFRAME) != ((b - 1) // NFRAME):\n            continue\n        seg = np.arange(a + 1, b)\n        dd = np.hypot(tx[seg] - tx[a + 1], ty[seg] - ty[a + 1])\n        k = seg[np.argmax(dd)]\n        for o in prot:\n            prot[o].append(jaw_ph[o].reshape(-1)[k])\n    out[\"protrusion_phase\"] = {o: np.array(v) for o, v in prot.items()}\n\n    units, curves, xc = [], [], []\n    rng_t = np.random.default_rng(claim_seeds[\"tuning\"] + zlib.crc32(out[\"session\"].encode()))\n    rng_s = np.random.default_rng(claim_seeds[\"swallow\"] + zlib.crc32(out[\"session\"].encode()))\n    probe_units = []\n    for (path, _), g in zip(files, fh):\n        ses, probe = session_of(path)\n        d = read_units(g)\n        d[\"path\"], d[\"probe\"], d[\"session\"], d[\"subject\"] = path, probe, ses, out[\"subject\"]\n        d[\"qc\"] = quality(d)\n        d[\"qc_drift\"] = quality(d, drift=True)\n        d[\"n_trials\"] = g[\"units/unit and trial pairs\"].shape[1]\n        rows = np.where(d.qc.values)[0]\n        spk = read_spikes(g, rows) if len(rows) else []\n        dur = g[\"intervals/trials/trial_duration\"][:]\n        d[\"rate_trials\"] = np.nan\n        tot = np.array([sum(len(x) for x in s) for s in spk]) if spk else np.array([])\n        d.loc[d.index[rows], \"rate_trials\"] = tot / dur.sum() if len(rows) else []\n        recs = []\n        keep_spk = {}\n        for r, s in zip(rows, spk):\n            rec = dict(row=r)\n            sg = [s[t - 1] for t in gt]\n            for o in (5, 4, 2):\n                ji = [(k, (x * vfs).astype(int)[(x * vfs).astype(int) < 1470]) for k, x in enumerate(sg)]\n                tj, _ = tuning(ji, jaw_ph[o], vfs, rng_t)\n                bi_ = [(k, (x * 250).astype(int)[(x * 250).astype(int) < 1250]) for k, x in enumerate(sg)]\n                tb, _ = tuning(bi_, br_ph[o], 250.0, rng_t)\n                for key, v in tj.items():\n                    rec[f\"jaw{o}_{key}\"] = v\n                for key, v in tb.items():\n                    rec[f\"br{o}_{key}\"] = v\n            cat = np.concatenate([x[x < TRIAL_LEN] + TRIAL_LEN * k for k, x in enumerate(sg)])\n            al = []\n            for i, fr in ev:\n                al.append(sg[i][sg[i] < TRIAL_LEN] - fr * BIN)\n            rec.update(swallow_tuning(al, rng_s))\n            cand_l = max(rec[\"jaw5_mi\"], rec[\"jaw4_mi\"], rec[\"jaw2_mi\"]) > 0.6\n            cand_b = max(rec[\"br5_mi\"], rec[\"br4_mi\"], rec[\"br2_mi\"]) > 0.6\n            if cand_l and len(bc):\n                rec[\"pdl_unit\"] = peak_diff_lick_unit(bc, cat)\n                rec[\"pdl_unit_extreme\"] = peak_diff_lick_unit(bc, cat, nearest_median=False)\n            if cand_b and len(lc):\n                rec[\"pdb_unit\"] = peak_diff_breath_unit(lc, cat)\n            recs.append(rec)\n            keep_spk[r] = sg\n        R = pd.DataFrame(recs)\n        if len(R):\n            d = d.merge(R, left_index=True, right_on=\"row\", how=\"left\").set_index(\"row\", drop=False)\n        units.append(d)\n        probe_units.append((probe, d, keep_spk))\n    out[\"units\"] = pd.concat(units, ignore_index=True)\n\n    # cross-correlograms between probes: every unit with breathing MI > 0.6 (any filter) on one\n    # probe against every quality unit on the other probe (claims O6, fig4d-h)\n    if xcorr and len(probe_units) == 2:\n        for ia, ib in [(0, 1), (1, 0)]:\n            pa, da, sa = probe_units[ia]\n            pb, db, sb = probe_units[ib]\n            if \"br5_mi\" not in da:\n                continue\n            brs = da.index[(da[[\"br5_mi\", \"br4_mi\", \"br2_mi\"]].max(1) > 0.6).values]\n            for w in (0.005, 0.010):\n                Bb = {u: binned(sb[u], range(ntr), w) for u in sb}\n                for ub in brs:\n                    Ab = binned(sa[ub], range(ntr), w)\n                    for uo, Bo in Bb.items():\n                        lags, meas, sh = xcorr_shuffle(Bo, Ab, w)\n                        xc.append(dict(breath_probe=pa, breath_row=ub, other_probe=pb,\n                                       other_row=uo, width=w, lags=lags, meas=meas,\n                                       sh_lo=np.percentile(sh, 2.5, 0),\n                                       sh_hi=np.percentile(sh, 97.5, 0),\n                                       sh_mean=sh.mean(0), sh_sd=sh.std(0), nshift=len(sh)))\n    out[\"xcorr\"] = xc\n    for g in fh:\n        g.close()\n    out[\"seconds\"] = time.time() - t0\n    return out\n"
}
```

```
File created successfully at: entries/kaku-2025/kaku.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > t1.py <<'EOF'
import sys, json, time, resource, collections
sys.path.insert(0,'entries/kaku-2025')
import os; os.environ['OMP_NUM_THREADS']='1'
import kaku, numpy as np
assets=kaku.list_assets()
ses=collections.defaultdict(list)
for a in assets: ses[kaku.session_of(a['path'])[0]].append((a['path'],a['asset_id']))
print(len(ses), collections.Counter(len(v) for v in ses.values()))
k=sorted(ses)[int(sys.argv[1])]
t=time.time()
out=kaku.process_session(sorted(ses[k]), dict(tuning=1, swallow=2), xcorr=len(sys.argv)>2)
print('time', time.time()-t, 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
import pickle; pickle.dump(out, open(f'sess{sys.argv[1]}.pkl','wb'))
u=out['units']; q=u[u.qc]
print(k, out['probe_same_behaviour'], out['breath_ts_check'], len(out['good_trials']), out['short_breath_trials'])
print('pd', out['pd_lick'], out['pd_breath'], 'swallows', len(out['swallows']), 'insp', len(out['mt']['insp']), 'ton', len(out['mt']['tongue_on']), 'bouts', len(out['mt']['bout_on']))
print(q[['jaw5_mi','jaw4_mi','jaw2_mi','br5_mi','jaw5_mi_grid','jaw5_p_a','jaw5_p_b','jaw5_p_code','br5_p_a','br5_p_b']].describe().T)
print(q[['mi1','mi2','p1','p2','peak_t','n_sw']].describe().T)
print('xc', len(out['xcorr']))
EOF
python t1.py 3
```

```
173 Counter({2: 162, 1: 11})
time 11.514313697814941 maxrss MB 1778.536
sub-DL004_ses-20210311-20210311-202018-s4 [{'breath_equal': True, 'len_equal': True, 'tongue_equal': True}] (array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05), array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05)) 319 []
pd (np.float64(0.040000000000000036), 46, 46) (np.float64(0.01999999999999999), 260, 276) swallows 62 insp 6922 ton 7081 bouts 486
              count      mean       std  ...       50%       75%       max
jaw5_mi         4.0  0.211158  0.116371  ...  0.222875  0.304878  0.317764
jaw4_mi         4.0  0.213889  0.109054  ...  0.223954  0.291350  0.324003
jaw2_mi         4.0  0.316796  0.248765  ...  0.266020  0.404255  0.658810
br5_mi          4.0  0.142462  0.075888  ...  0.121579  0.172945  0.247376
jaw5_mi_grid    0.0       NaN       NaN  ...       NaN       NaN       NaN
jaw5_p_a        0.0       NaN       NaN  ...       NaN       NaN       NaN
jaw5_p_b        0.0       NaN       NaN  ...       NaN       NaN       NaN
jaw5_p_code     0.0       NaN       NaN  ...       NaN       NaN       NaN
br5_p_a         0.0       NaN       NaN  ...       NaN       NaN       NaN
br5_p_b         0.0       NaN       NaN  ...       NaN       NaN       NaN

[10 rows x 8 columns]
        count       mean       std  ...        50%        75%        max
mi1       4.0   0.233333  0.357978  ...   0.233333   0.391667   0.666667
mi2       4.0   0.368452  0.408653  ...   0.408333   0.625000   0.800000
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python t1.py 100 x 2>&1 | tail -30
```

```
173 Counter({2: 162, 1: 11})
time 45.163084268569946 maxrss MB 1980.12
sub-DL026_ses-20210624-20210624-123518-s1 [{'breath_equal': True, 'len_equal': True, 'tongue_equal': True}] (array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05), array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05)) 351 []
pd (np.float64(0.040000000000000036), 121, 117) (np.float64(0.020000000000000004), 953, 974) swallows 113 insp 7068 ton 5035 bouts 436
              count          mean  ...           75%           max
jaw5_mi        58.0  3.170017e-01  ...  4.316389e-01  9.043891e-01
jaw4_mi        58.0  3.428574e-01  ...  5.057663e-01  9.043443e-01
jaw2_mi        58.0  3.334157e-01  ...  4.919545e-01  9.047103e-01
br5_mi         58.0  3.375126e-01  ...  5.496601e-01  9.157463e-01
jaw5_mi_grid    7.0  7.510429e-01  ...  8.163195e-01  9.615150e-01
jaw5_p_a        7.0  6.601070e-64  ...  1.896972e-83  4.620749e-63
jaw5_p_b        7.0  4.846582e-01  ...  6.078921e-01  8.831169e-01
jaw5_p_code     7.0  4.095734e-11  ...  7.497039e-14  2.865513e-10
br5_p_a        12.0  1.306217e-65  ...  6.452189e-99  1.567461e-64
br5_p_b        12.0  3.873626e-01  ...  5.444555e-01  7.442557e-01

[10 rows x 8 columns]
        count        mean       std  ...      50%         75%      max
mi1      59.0    0.005911  0.372901  ...    0.000    0.128163    1.000
mi2      59.0   -0.004661  0.453251  ...    0.000    0.225000    1.000
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
rng=np.random.default_rng(0)
x=np.linspace(0,2*np.pi,21)[:-1]+np.pi/20
base=np.full(20,1000.)
for n in [200,2000,20000]:
    rnd=rng.multinomial(n, base/base.sum(), size=500)/base*294
    mr,_=kaku.grid_mi(rnd,x)
    cf=[kaku.curvefit_mi(x,y)[0] for y in rnd[:50]]
    print(n, np.percentile(mr,[5,50,95]).round(3), np.percentile(cf,[5,50,95]).round(3))
# tuned
y=(1+0.8*np.cos(x-1))*10
print(kaku.grid_mi(y[None],x), kaku.curvefit_mi(x,y))
EOF
```

```
200 [0.306 0.438 0.637] [0.192 0.382 0.71 ]
2000 [0.112 0.189 0.328] [0.05  0.127 0.466]
20000 [0.039 0.068 0.134] [0.024 0.054 0.264]
(array([0.910581]), array([0.95993109])) (np.float64(0.9142932548480927), 0.9993855718846476)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, pandas as pd
pd.set_option('display.width',250)
o=pickle.load(open('sess100.pkl','rb')); u=o['units']; q=u[u.qc]
print(q.loc[q.jaw5_mi>0.6, ['jaw5_n_spk','jaw5_mi','jaw5_mi_grid','jaw5_p_a','jaw5_p_b','avg_firing_rate']])
print(q.loc[q.br5_mi>0.6, ['br5_n_spk','br5_mi','br5_mi_grid','br5_p_a','br5_p_b','avg_firing_rate']])
EOF
```

```
jaw5_n_spk   jaw5_mi  ...  jaw5_p_b  avg_firing_rate
84         12.0  0.700470  ...  0.883117         4.867790
117         3.0  0.904389  ...  0.357642         0.497846
132        58.0  0.701784  ...  0.198801         0.803092
467         9.0  0.851433  ...  0.416583        10.118400
623        29.0  0.662319  ...  0.799201         6.550780
725        29.0  0.768499  ...  0.367632         9.984190
808       125.0  0.652349  ...  0.369630        10.882200

[7 rows x 6 columns]
      br5_n_spk    br5_mi  ...   br5_p_b  avg_firing_rate
84         12.0  0.807905  ...  0.728272         4.867790
93        466.0  0.656625  ...  0.358641         0.227654
96        484.0  0.643766  ...  0.285714         3.232850
117         3.0  0.915746  ...  0.580420         0.497846
181        46.0  0.737839  ...  0.451548         0.216626
467         9.0  0.800835  ...  0.744256        10.118400
572       381.0  0.600633  ...  0.466533         2.495140
623        29.0  0.845951  ...  0.081918         6.550780
781        59.0  0.741163  ...  0.043956         6.659540
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
o=pickle.load(open('sess100.pkl','rb')); print(o['files'])
assets={a['path']:a['asset_id'] for a in kaku.list_assets()}
f=kaku.open_nwb(assets[o['files'][0]])
idx=f['units/spike_times_index'][:]; c=f['units/unit and trial pairs'][:]
print(len(idx), c.shape, f['units/id'][:5], f['analysis/unit_metrics/id'][:5])
d=np.diff(np.r_[0,idx]); print('rowsum==len', np.mean(c.sum(1)==d), d[:10], c.sum(1)[:10])
st=f['units/spike_times']
u=84; s=st[int(idx[u-1]):int(idx[u])]; print(len(s), s[:20], s.max())
print(c[u][:20])
dur=f['intervals/trials/trial_duration'][:]; print(dur.sum(), f['analysis/unit_metrics/avg_firing_rate'][u], len(s)/dur.sum())
EOF
```

```
['sub-DL026/sub-DL026_ses-20210624-20210624-123518-s1-p1_behavior+core.nwb', 'sub-DL026/sub-DL026_ses-20210624-20210624-123518-s1-p2_behavior+core.nwb']
656 (656, 352) [0 1 2 3 4] [0 1 2 3 4]
rowsum==len 0.003048780487804878 [    0  4709  4388  5099 21177  1390 15161    78  5929  3126] [ 4709  4388  5099 21177  1390 15161    78  5929  3126  1292]
12 [2.6838     0.592      0.11196667 4.88196667 0.5099     0.5414
 0.6039     1.1742     4.4402     1.1413     0.73203333 1.21393333] 4.881966666666667
[116  57 112  68  70  42  48  74  55  30  27  51  33  54  61  63  66  73
  97  71]
2391.0533000000005 4.86779 0.0050187087004710425
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
from pynwb import NWBHDF5IO
o=pickle.load(open('sess100.pkl','rb'))
assets={a['path']:a['asset_id'] for a in kaku.list_assets()}
f=kaku.open_nwb(assets[o['files'][0]])
idx=f['units/spike_times_index'][:]; c=f['units/unit and trial pairs'][:]; n=f['units/spike_times'].shape[0]
ends=np.r_[idx[1:], n]
print('shifted match', np.mean(ends-idx==c.sum(1)), 'standard match', np.mean(np.diff(np.r_[0,idx])==c.sum(1)))
io=NWBHDF5IO(file=f, load_namespaces=True); nwb=io.read()
s0=nwb.units['spike_times'][0]; s1=nwb.units['spike_times'][1]
print('pynwb unit0 n', len(s0), 'unit1 n', len(s1), 'counts', c[0].sum(), c[1].sum())
EOF
```

```
shifted match 1.0 standard match 0.003048780487804878
pynwb unit0 n 0 unit1 n 4709 counts 4709 4388
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/kaku-2025/kaku.py",
 "old_string": "    \"\"\"Spike times (s from trial start) per unit (rows) and trial: list of lists of arrays.\"\"\"\n    st = f[\"units/spike_times\"][:]\n    idx = f[\"units/spike_times_index\"][:]\n    counts = f[\"units/unit and trial pairs\"][:]\n    out = []\n    for u in rows:\n        start = 0 if u == 0 else int(idx[u - 1])\n        sp = st[start:int(idx[u])]",
 "new_string": "    \"\"\"Spike times (s from trial start) per unit (rows) and trial: list of lists of arrays.\n\n    In these files units/spike_times_index holds the START of each unit's spikes (its first\n    value is 0), not the end as the NWB ragged-array convention has it; the per-trial counts in\n    'unit and trial pairs' match the spans [index[u], index[u + 1]) for every unit (shown in the\n    notebook, cell finding-spike-index). The spans are read that way here.\"\"\"\n    st = f[\"units/spike_times\"][:]\n    idx = f[\"units/spike_times_index\"][:]\n    counts = f[\"units/unit and trial pairs\"][:]\n    ends = np.r_[idx[1:], len(st)]\n    out = []\n    for u in rows:\n        sp = st[int(idx[u]):int(ends[u])]\n        if len(sp) != counts[u].sum():\n            raise ValueError(\"spike counts do not match the index\")"
}
```

```
The file entries/kaku-2025/kaku.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python t1.py 100 x 2>&1 | tail -30
```

```
173 Counter({2: 162, 1: 11})
time 18.60236096382141 maxrss MB 1980.216
sub-DL026_ses-20210624-20210624-123518-s1 [{'breath_equal': True, 'len_equal': True, 'tongue_equal': True}] (array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05), array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05)) 351 []
pd (np.float64(0.040000000000000036), 121, 117) (np.float64(0.020000000000000004), 953, 974) swallows 113 insp 7068 ton 5035 bouts 436
              count           mean  ...            75%            max
jaw5_mi        59.0   2.099171e-01  ...   2.814813e-01   5.435413e-01
jaw4_mi        59.0   2.181993e-01  ...   2.846741e-01   6.608007e-01
jaw2_mi        59.0   2.029846e-01  ...   2.583495e-01   5.707317e-01
br5_mi         59.0   2.002609e-01  ...   2.626956e-01   6.166979e-01
jaw5_mi_grid    0.0            NaN  ...            NaN            NaN
jaw5_p_a        0.0            NaN  ...            NaN            NaN
jaw5_p_b        0.0            NaN  ...            NaN            NaN
jaw5_p_code     0.0            NaN  ...            NaN            NaN
br5_p_a         1.0  1.844408e-218  ...  1.844408e-218  1.844408e-218
br5_p_b         1.0   5.394605e-02  ...   5.394605e-02   5.394605e-02

[10 rows x 8 columns]
        count        mean       std  ...         50%        75%         max
mi1      59.0   -0.024600  0.279496  ...    0.009615    0.12721    0.520000
mi2      59.0   -0.017005  0.302532  ...    0.032258    0.14989    0.666667
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
o=pickle.load(open('sess100.pkl','rb')); u=o['units']; q=u[u.qc]
print(q.loc[q.br5_mi>0.6, [c for c in q.columns if c.startswith('br5')]+['avg_firing_rate']].T)
print(q[['jaw5_mi','jaw5_pref','br5_mi','br5_pref','jaw5_n_spk']].head(10))
EOF
```

```
1089
br5_n_spk         2.124000e+03
br5_mi            6.166979e-01
br5_pref          4.390916e+00
br5_mi_grid       3.194233e-01
br5_p_a          1.844408e-218
br5_p_b           5.394605e-02
br5_p_code        1.343543e-21
avg_firing_rate   1.157980e+00
     jaw5_mi  jaw5_pref    br5_mi      br5_pref  jaw5_n_spk
5   0.190215   0.998734  0.101761  3.179042e-14      9486.0
41  0.531577   5.671012  0.278223  5.459935e+00      2342.0
63  0.217536   0.919700  0.102084  1.882284e+00     29307.0
67  0.080862   4.049911  0.145090  2.958404e+00      9035.0
70  0.150703   5.978108  0.076906  2.202671e+00     24921.0
71  0.049453   5.590358  0.058917  2.182311e+00     26840.0
73  0.070733   2.248040  0.101148  5.546819e+00     21353.0
80  0.029042   2.896511  0.028229  3.387638e+00     42964.0
84  0.412332   2.320787  0.142883  3.581388e-01      9398.0
93  0.543541   1.398824  0.518522  4.896604e-01       381.0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
o=pickle.load(open('sess100.pkl','rb'))
assets={a['path']:a['asset_id'] for a in kaku.list_assets()}
f=kaku.open_nwb(assets[o['files'][1]] if 'p2' in o['units'].loc[o['units'].index[(o['units'].row==1089)][0],'path'] else assets[o['files'][0]])
dlc,bdata,blens,bstarts=kaku.read_behaviour(f)
gt=o['good_trials']
btr=[bdata[int(bstarts[t-1]):int(bstarts[t-1])+125035] for t in gt]
bt5=np.vstack([x[:125000][::100] for x in btr]); ph=kaku.butter_phase(bt5,250.,(1,10),5)
s=kaku.read_spikes(f,[1089])[0]; sg=[s[t-1] for t in gt]
bi=[(k,(x*250).astype(int)[(x*250).astype(int)<1250]) for k,x in enumerate(sg)]
out,(x,y)=kaku.tuning(bi,ph,250.,np.random.default_rng(0))
print(out); print(np.round(y,2))
mi,p=kaku.curvefit_mi(x,y)
from scipy import optimize
G=kaku.grid_mi(y[None],x); print(G)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/indexes/range.py", line 1370, in __getitem__
    return self._range[new_key]
           ~~~~~~~~~~~^^^^^^^^^
IndexError: range object index out of range

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/indexes/range.py", line 1372, in __getitem__
    raise IndexError(
        f"index {key} is out of bounds for axis 0 with size {len(self)}"
    ) from err
IndexError: index 0 is out of bounds for axis 0 with size 0
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, pickle; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
o=pickle.load(open('sess100.pkl','rb')); u=o['units']
path=u.loc[1089,'path']; row=int(u.loc[1089,'row']); print(path,row)
assets={a['path']:a['asset_id'] for a in kaku.list_assets()}
f=kaku.open_nwb(assets[path])
dlc,bdata,blens,bstarts=kaku.read_behaviour(f)
gt=o['good_trials']
btr=[bdata[int(bstarts[t-1]):int(bstarts[t-1])+125035] for t in gt]
bt5=np.vstack([x[:125000][::100] for x in btr]); ph=kaku.butter_phase(bt5,250.,(1,10),5)
s=kaku.read_spikes(f,[row])[0]; sg=[s[t-1] for t in gt]
bi=[(k,(x*250).astype(int)[(x*250).astype(int)<1250]) for k,x in enumerate(sg)]
out,(x,y)=kaku.tuning(bi,ph,250.,np.random.default_rng(0))
print(out); print(np.round(y,2))
print(kaku.grid_mi(y[None],x))
ymax,ymin=y.max(),y.min()
from scipy import optimize
for mu0 in (x[np.argmax(y)],0.):
    p,_=optimize.curve_fit(kaku._vm,x,y,p0=[1,mu0,ymax-ymin,ymin],bounds=(0,[np.pi/2,2*np.pi,ymax+ymin,ymax]))
    print(p, np.sum((y-kaku._vm(x,*p))**2))
EOF
```

```
sub-DL026/sub-DL026_ses-20210624-20210624-123518-s1-p2_behavior+core.nwb 433
{'n_spk': 2124, 'mi': np.float64(0.6166978643300737), 'pref': 4.390916144556416, 'mi_grid': np.float64(0.3194232972374397), 'p_a': np.float64(6.607590967417729e-224), 'p_b': np.float64(0.052947052947052944), 'p_code': np.float64(3.247582891854604e-23)}
[1.34 1.23 1.4  1.36 1.39 1.03 1.11 1.1  1.01 1.27 1.13 1.23 1.21 1.59
 1.48 0.94 1.03 0.93 1.4  1.19]
(array([0.3194233]), array([4.36332313]))
[0.08508769 4.39091539 1.90413037 1.1836949 ] 0.4252949788123688
[0.39165127 0.92802976 0.22061116 1.18418423] 0.5675470261449376
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && python - <<'EOF'
s=open('kaku.py').read()
old_t=s[s.index('def tuning('):s.index('# ----------------------------------------------------------------------------- swallow tuning')]
new_t='''def tuning(spike_idx, phase, fs, rngs, nres=1000, mi_thr=0.6):
    """Phase tuning of one unit (code get_unit_jaw_tuning / get_unit_breath_tuning): spike
    phases in 20 bins divided by the phase occupancy, times fs; MI by curve_fit. For units with
    MI above mi_thr, significance under the claims file's readings of V3:
      (a) the code's scheme with 1000 resamples: MIs of 1000 resamples of the unit's spike
          phases and of 1000 draws of the same number of random session phases, one-sided
          Mann-Whitney U (greater);
      (b) the grid-fit MI of the unit against the 1000 random-phase MIs, p = (k + 1) / 1001,
          k the number at least as large;
      (code) the code's scheme with 100 of each (the first 100), shown as a variant.
    Drawing n phases from the session (or the unit's) phases and binning them is a multinomial
    draw on the 20 bins, which is how they are drawn here. One set of p-values per generator in
    rngs (the claim's seed and the seed plus 1000 to 4000, protocol); suffix _s0 to _s4."""
    phs = phase.reshape(-1)
    edges = np.linspace(phs.min(), phs.max(), 21)
    base = np.histogram(phs, edges)[0].astype(float)
    x = edges[:-1] + (edges[1] - edges[0]) / 2
    allph = np.concatenate([phase[t][s] for t, s in spike_idx]) if spike_idx else np.array([])
    n = allph.size
    out = dict(n_spk=n, mi=np.nan, pref=np.nan, mi_grid=np.nan)
    if n < 2:
        return out, None
    h = np.histogram(allph, edges)[0].astype(float)
    y = h / base * fs
    mi, pref = curvefit_mi(x, y)
    out.update(mi=mi, pref=pref)
    if not (mi > mi_thr):
        return out, (x, y)
    mg, _ = grid_mi(y[None], x)
    out["mi_grid"] = mg[0]
    for j, rng in enumerate(rngs):
        own = rng.multinomial(n, h / h.sum(), size=nres) / base * fs
        rnd = rng.multinomial(n, base / base.sum(), size=nres) / base * fs
        mo, _ = grid_mi(own, x)
        mr, _ = grid_mi(rnd, x)
        out[f"p_a_s{j}"] = stats.mannwhitneyu(mo, mr, alternative="greater").pvalue
        out[f"p_b_s{j}"] = (np.sum(mr >= mg[0]) + 1) / (nres + 1)
        out[f"p_code_s{j}"] = stats.mannwhitneyu(mo[:100], mr[:100], alternative="greater").pvalue
    return out, (x, y)


'''
s=s.replace(old_t,new_t)
# swallow tuning with several rngs
s=s.replace('''def swallow_tuning(aligned, rng, n_boot=1000):''','''def swallow_tuning(aligned, rngs, n_boot=1000):''')
s=s.replace('''    peak within -0.15 to 0.15 s (claim ed6e). Needs >= 20 events (code)."""''','''    peak within -0.15 to 0.15 s (claim ed6e). Needs >= 20 events (code). The bootstrap is run
    once per generator in rngs; p-values carry the suffix _s0 to _s4."""''')
s=s.replace('''    out = dict(n_sw=n, mi1=np.nan, mi2=np.nan, p1=1.0, p2=1.0, mi1_b=np.nan, mi2_b=np.nan,
               peak_t=np.nan)''','''    out = dict(n_sw=n, mi1=np.nan, mi2=np.nan, mi1_b=np.nan, mi2_b=np.nan, peak_t=np.nan)
    for j in range(len(rngs)):
        out[f"p1_s{j}"] = 1.0
        out[f"p2_s{j}"] = 1.0''')
s=s.replace('''    idx = rng.integers(0, n, (n_boot, n))
    rb = r[idx].mean(1)
    m = r.mean(0)
    for k, (j, key) in enumerate([(0, "p1"), (2, "p2")]):
        d = m[1] - m[j]
        if d > 0:
            out[key] = np.mean((rb[:, 1] - rb[:, j]) < 0)
        elif d < 0:
            out[key] = np.mean((rb[:, 1] - rb[:, j]) > 0)
        else:
            out[key] = 1.0''','''    m = r.mean(0)
    for s_, rng in enumerate(rngs):
        idx = rng.integers(0, n, (n_boot, n))
        rb = r[idx].mean(1)
        for j, key in [(0, "p1"), (2, "p2")]:
            d = m[1] - m[j]
            if d > 0:
                out[f"{key}_s{s_}"] = np.mean((rb[:, 1] - rb[:, j]) < 0)
            elif d < 0:
                out[f"{key}_s{s_}"] = np.mean((rb[:, 1] - rb[:, j]) > 0)
            else:
                out[f"{key}_s{s_}"] = 1.0''')
s=s.replace('''def process_session(files, claim_seeds, xcorr=True):''','''def process_session(files, claim_seeds, k, xcorr=True):''')
s=s.replace('''    with the second. Returns a dict of plain arrays and DataFrames."""''','''    with the second. `k` is the session's place in the sorted list of sessions: the session's
    generators for a claim are seeded with the claim's seed + k (protocol: a further generator
    for the same claim adds 1), and + k + 1000, ..., + k + 4000 for the seed check.
    Returns a dict of plain arrays and DataFrames."""''')
s=s.replace('''    rng_t = np.random.default_rng(claim_seeds["tuning"] + zlib.crc32(out["session"].encode()))
    rng_s = np.random.default_rng(claim_seeds["swallow"] + zlib.crc32(out["session"].encode()))''','''    rng_t = [np.random.default_rng(claim_seeds["tuning"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]
    rng_s = [np.random.default_rng(claim_seeds["swallow"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]''')
# inspiration phase under the tuning filters
s=s.replace('''    br_ph = {o: butter_phase(bt5, 250.0, (1, 10), o) for o in (5, 4, 2)}''','''    br_ph = {o: butter_phase(bt5, 250.0, (1, 10), o) for o in (5, 4, 2)}
    # phase of the tuning filters at inspiration onsets (claim ed8bc): circular mean per filter
    ti = mt["insp"]
    kk = (ti // TRIAL_LEN).astype(int)
    jj = ((ti - kk * TRIAL_LEN) * 250).astype(int)
    ok = (jj < 1250) & (kk < ntr)
    out["insp_phase"] = {o: float(np.angle(np.mean(np.exp(1j * br_ph[o][kk[ok], jj[ok]]))) % (2 * np.pi))
                         for o in br_ph}''')
open('kaku.py','w').write(s)
EOF
grep -n "rng_t\|rng_s\|tuning(ji\|tuning(bi_" kaku.py
```

```
765:    rng_t = [np.random.default_rng(claim_seeds["tuning"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]
766:    rng_s = [np.random.default_rng(claim_seeds["swallow"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]
788:                tj, _ = tuning(ji, jaw_ph[o], vfs, rng_t)
790:                tb, _ = tuning(bi_, br_ph[o], 250.0, rng_t)
799:            rec.update(swallow_tuning(al, rng_s))
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i 's/dict(tuning=1, swallow=2), xcorr/dict(tuning=1, swallow=2), 0, xcorr/' t1.py && python t1.py 100 x 2>&1 | grep -v "^ " | head -8 && python -c "
import pickle; o=pickle.load(open('$TMPDIR/sess100.pkl','rb')); u=o['units']; print(o['insp_phase']); print(u.filter(like='_s').dropna(how='all',axis=1).dropna(how='all').iloc[:3].T.head(40))"
```

```
173 Counter({2: 162, 1: 11})
time 20.32012152671814 maxrss MB 1980.26
sub-DL026_ses-20210624-20210624-123518-s1 [{'breath_equal': True, 'len_equal': True, 'tongue_equal': True}] (array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05), array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05)) 351 []
pd (np.float64(0.040000000000000036), 121, 117) (np.float64(0.020000000000000004), 953, 974) swallows 113 insp 7068 ton 5035 bouts 436
Traceback (most recent call last):
KeyError: "['jaw5_p_a', 'jaw5_p_b', 'jaw5_p_code', 'br5_p_a', 'br5_p_b'] not in index"
{5: 2.963243557817004, 4: 2.9663545303762526, 2: 2.9808021418156394}
                      5         41         63
jaw5_n_spk      9486.000  2342.000  29307.000
br5_n_spk       9492.000  2342.000  29318.000
jaw4_n_spk      9486.000  2342.000  29307.000
br4_n_spk       9492.000  2342.000  29318.000
jaw2_n_spk      9486.000  2342.000  29307.000
br2_n_spk       9492.000  2342.000  29318.000
n_sw             113.000   113.000    113.000
p1_s0              0.165     0.016      0.154
p2_s0              0.277     0.157      0.030
p1_s1              0.160     0.013      0.183
p2_s1              0.304     0.186      0.033
p1_s2              0.171     0.024      0.169
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && cat >> kaku.py <<'EOF'


# ----------------------------------------------------------------------------- whole dataset
def sessions(assets):
    """Probe files grouped by session (sorted)."""
    ses = {}
    for a in assets:
        ses.setdefault(session_of(a["path"])[0], []).append((a["path"], a["asset_id"]))
    return {k: sorted(v) for k, v in sorted(ses.items())}


def _job(args):
    files, seeds, k = args
    for attempt in range(3):
        try:
            return process_session(files, seeds, k)
        except OSError as e:  # network hiccup while streaming; try again
            err = e
    return dict(session=session_of(files[0][0])[0], files=[p for p, _ in files], error=repr(err))


def run_all(sess, seeds, workers=4, progress=True):
    """process_session over every session, `workers` processes at a time."""
    from concurrent.futures import ProcessPoolExecutor
    import time
    jobs = [(files, seeds, k) for k, files in enumerate(sess.values())]
    out, t0 = [], time.time()
    with ProcessPoolExecutor(workers) as ex:
        for i, r in enumerate(ex.map(_job, jobs)):
            out.append(r)
            if progress and (i + 1) % 20 == 0:
                print(f"{i + 1} of {len(jobs)} sessions, {time.time() - t0:.0f} s", flush=True)
    return out
EOF
cd $TMPDIR && . dev/bin/activate && cat > full.py <<'EOF'
import sys, os, time, pickle, resource
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/kaku-2025')
import kaku
if __name__=='__main__':
    assets=kaku.list_assets(); sess=kaku.sessions(assets)
    seeds=dict(tuning=kaku.seed('kaku-2025/fig2-licking-breathing-tuned-counts'), swallow=kaku.seed('kaku-2025/fig2-swallow-modulated-counts'))
    t=time.time(); res=kaku.run_all(sess, seeds, 4)
    print('total', time.time()-t)
    pickle.dump(res, open('all.pkl','wb'))
    print('errors', [r['session'] for r in res if 'error' in r])
EOF
date -u; timeout 3000 python full.py 2>&1 | grep -v "fitting error\|OptimizeWarning\|warnings.warn" | tail -20; date -u
```

```
Fri Dec 11 10:28:46 UTC 2026
    t=time.time(); res=kaku.run_all(sess, seeds, 4)
                       ~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "entries/kaku-2025/kaku.py", line 869, in run_all
    for i, r in enumerate(ex.map(_job, jobs)):
                ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 621, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 453, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd
df=pd.read_pickle('survey.pkl'); g=df.groupby('path').size()
print(g[(g==1122)|(g==1129)])
"
```

```
path
sub-DL007/sub-DL007_ses-20210412-20210412-202840-s4-p2_behavior+core.nwb    1122
dtype: int64
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
a={x['path']:x['asset_id'] for x in kaku.list_assets()}
f=kaku.open_nwb(a['sub-DL007/sub-DL007_ses-20210412-20210412-202840-s4-p2_behavior+core.nwb'])
for k in ['analysis/unit_metrics/id','units/histology/unit','units/histology/ccf_x','units/id','units/unit_info/unit_id','units/spike_times_index','units/unit and trial pairs']:
    print(k, f[k].shape)
print(f['units/histology/unit'][:12], f['analysis/unit_metrics/id'][:12])
h=f['units/histology/unit'][:]; print(len(np.unique(h)), np.setdiff1d(f['units/id'][:],h)[:10])
EOF
```

```
analysis/unit_metrics/id (1122,)
units/histology/unit (1122,)
units/histology/ccf_x (1129,)
units/id (1122,)
units/unit_info/unit_id (1122,)
units/spike_times_index (1122,)
units/unit and trial pairs (1122, 175)
[ 0  1  2  4  6  7  8  9 10 11 12 13] [ 0  1  2  4  6  7  8  9 10 11 12 13]
1122 []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && python - <<'EOF'
s=open('kaku.py').read()
s=s.replace('''    d["ccf_ml"] = h["ccf_x"][:]
    d["ccf_dv"] = h["ccf_y"][:]
    d["ccf_ap"] = h["ccf_z"][:]
    d["region"] = [_s(x) for x in h["unit_region"][:]]
    d["hist_unit"] = h["unit"][:]
    return d''','''    n = len(d)
    lens = {k: h[k].shape[0] for k in ["ccf_x", "ccf_y", "ccf_z", "unit_region", "unit"]}
    d["hist_lengths_ok"] = all(v == n for v in lens.values())
    for k, col in [("ccf_x", "ccf_ml"), ("ccf_y", "ccf_dv"), ("ccf_z", "ccf_ap")]:
        # a column whose length differs from the table's cannot be matched to the units
        d[col] = h[k][:] if lens[k] == n else np.nan
    d["region"] = [_s(x) for x in h["unit_region"][:]] if lens["unit_region"] == n else ""
    d["hist_unit"] = h["unit"][:] if lens["unit"] == n else -1
    return d''')
s=s.replace('''    for attempt in range(3):
        try:
            return process_session(files, seeds, k)
        except OSError as e:  # network hiccup while streaming; try again
            err = e''','''    for attempt in range(3):
        try:
            return process_session(files, seeds, k)
        except Exception as e:  # network hiccup while streaming, or a file that breaks
            err = e''')
open('kaku.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && date -u; timeout 3000 python full.py 2>&1 | grep -v "fitting error\|OptimizeWarning\|warnings.warn\|RuntimeWarning\|^  " | tail -20; date -u
```

```
Fri Dec 11 10:38:38 UTC 2026
Terminated                 timeout 3000 python full.py 2>&1 | grep -v "fitting error\|OptimizeWarning\|warnings.warn\|RuntimeWarning\|^  " | tail -20
Fri Dec 11 11:28:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pandas as pd, sys
sys.path.insert(0,'entries/kaku-2025'); import kaku
df=pd.read_pickle('survey.pkl')
qc=(df.presence_ratio>0.9)&(df.amplitude_cutoff<0.15)&(df.avg_firing_rate>0.2)&(df.isi_violation<10)&(df.unit_amp>150)
df['ses']=df.path.map(lambda p: kaku.session_of(p)[0])
g=df[qc].groupby('ses').size().sort_values()
print(g.tail(5)); print(g.describe())
ses=sorted(df.ses.unique()); print([ses.index(s) for s in g.tail(3).index])
EOF
```

```
ses
sub-DL006_ses-20210329-20210329-182702-s1    222
sub-DL033_ses-20220126-20220126-112615-s7    222
sub-DL035_ses-20220223-20220223-111912-s7    253
sub-DL032_ses-20220208-20220208-140250-s6    264
sub-DL006_ses-20210404-20210404-190316-s4    278
dtype: int64
count    172.000000
mean     116.912791
std       54.290409
min        2.000000
25%       83.500000
50%      115.000000
75%      155.000000
max      278.000000
dtype: float64
[172, 148, 11]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && python - <<'EOF'
s=open('kaku.py').read()
a=s.index('def xcorr_shuffle('); b=s.index('# ----------------------------------------------------------------------------- one session')
s=s[:a]+'''def unit_ffts(binned_trials, nfft):
    """FFT over time (per trial) and then over trials, for xcorr_shuffle."""
    F = np.fft.rfft(binned_trials, nfft, axis=1)
    return F, np.fft.fft(F, axis=0)


def xcorr_shuffle(FA, FB, width, nfft, maxlag=0.25, nshift=50):
    """Cross-correlogram of unit A against unit B summed over trials (counts of B spikes at lag
    tau after A spikes), and the trial-shifted correlograms (A on trial i with B on trial
    i + k, k = 1..nshift, circular over trials), claim O6. FA, FB are unit_ffts outputs.
    The sum over trials for every shift at once is a circular correlation along the trial axis,
    done by FFT. Returns lags (s), measured, the shifted ones."""
    (Fa, Ga), (Fb, Gb) = FA, FB
    nt = Fa.shape[0]
    L = int(round(maxlag / width))
    S = np.fft.ifft(np.conj(Ga) * Gb, axis=0)  # S[k, f] = sum_i conj(Fa_i) Fb_{i+k}
    ks = np.r_[0, np.arange(1, min(nshift, nt - 1) + 1)]
    x = np.fft.irfft(S[ks], nfft, axis=1)
    cc = np.concatenate([x[:, -L:], x[:, :L + 1]], axis=1)
    return np.arange(-L, L + 1) * width, cc[0], cc[1:]


'''+s[b:]
s=s.replace('''            for w in (0.005, 0.010):
                Bb = {u: binned(sb[u], range(ntr), w) for u in sb}
                for ub in brs:
                    Ab = binned(sa[ub], range(ntr), w)
                    for uo, Bo in Bb.items():
                        lags, meas, sh = xcorr_shuffle(Bo, Ab, w)''','''            for w in (0.005, 0.010):
                nb = int(np.floor(TRIAL_LEN / w))
                nfft = int(2 ** np.ceil(np.log2(2 * nb)))
                Bb = {u: unit_ffts(binned(sb[u], range(ntr), w), nfft) for u in sb}
                for ub in brs:
                    Ab = unit_ffts(binned(sa[ub], range(ntr), w), nfft)
                    for uo, Bo in Bb.items():
                        lags, meas, sh = xcorr_shuffle(Bo, Ab, w, nfft)''')
open('kaku.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
rng=np.random.default_rng(0)
A=rng.poisson(0.2,(100,1000)).astype(float); B=np.roll(A,3,axis=1)+rng.poisson(0.1,(100,1000))
nfft=2048
lags,m,sh=kaku.xcorr_shuffle(kaku.unit_ffts(A,nfft),kaku.unit_ffts(B,nfft),0.005,nfft)
print(lags[np.argmax(m)], m.max(), sh.mean(), sh.shape)
# brute check for shift 1
x=sum(np.correlate(B[(i+1)%100],A[i],'full') for i in range(100)); c=len(A[0])-1
print(np.allclose(x[c-50:c+51], sh[0]), np.allclose(sum(np.correlate(B[i],A[i],'full') for i in range(100))[c-50:c+51], m))
EOF
```

```
0.015 25633.999999999996 5711.822970297029 (50, 101)
True True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > prof.py <<'EOF'
import sys, os, time, cProfile, pstats
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/kaku-2025')
import kaku, warnings; warnings.filterwarnings('ignore')
sess=kaku.sessions(kaku.list_assets()); keys=list(sess)
k=keys.index(sys.argv[1])
t=time.time()
cProfile.run('o=kaku.process_session(sess[keys[k]], dict(tuning=1,swallow=2), k)', 'p.out')
print('time', time.time()-t, len(o['units']), o['units'].qc.sum(), len(o['xcorr']))
pstats.Stats('p.out').sort_stats('cumulative').print_stats(18)
EOF
python prof.py sub-DL006_ses-20210404-20210404-190316-s4 2>&1 | grep -v "fitting error" | head -60
```

```
time 155.0061993598938 2249 278 3068
Fri Dec 11 11:31:49 2026    p.out

         37996603 function calls (37925915 primitive calls) in 154.996 seconds

   Ordered by: cumulative time
   List reduced from 1780 to 18 due to restriction <18>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000  154.997  154.997 {built-in method builtins.exec}
        1    0.009    0.009  154.997  154.997 <string>:1(<module>)
        1    1.870    1.870  154.988  154.988 entries/kaku-2025/kaku.py:671(process_session)
     1668    9.276    0.006  125.212    0.075 entries/kaku-2025/kaku.py:500(tuning)
     3509   83.780    0.024   92.612    0.026 entries/kaku-2025/kaku.py:428(grid_mi)
     1668    0.068    0.000   16.706    0.010 entries/kaku-2025/kaku.py:474(curvefit_mi)
     3336    0.127    0.000   16.500    0.005 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_minpack_py.py:590(curve_fit)
     3336    0.031    0.000   16.170    0.005 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/_lib/_util.py:650(inner)
     3336    0.119    0.000   16.134    0.005 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_lsq/least_squares.py:266(least_squares)
     3336    0.016    0.000   14.846    0.004 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_lsq/trf.py:113(trf)
     3336    1.085    0.000   14.823    0.004 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/optimize/_lsq/trf.py:206(trf_bounds)
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && python - <<'EOF'
s=open('kaku.py').read()
s=s.replace('''_MU = np.linspace(0, 2 * np.pi, 72, endpoint=False)
_SD = np.geomspace(0.1, np.pi / 2, 24)''','''_MU = np.linspace(0, 2 * np.pi, 36, endpoint=False)
_SD = np.geomspace(0.1, np.pi / 2, 12)''')
s=s.replace('''    phase on a 5 degree grid, width on 24 log-spaced values from 0.1 to pi/2, amplitude and''','''    phase on a 10 degree grid, width on 12 log-spaced values from 0.1 to pi/2, amplitude and''')
s=s.replace('''def run_all(sess, seeds, workers=4, progress=True):
    """process_session over every session, `workers` processes at a time."""''','''def run_all(sess, seeds, workers=4, progress=True, cache=None):
    """process_session over every session, `workers` processes at a time. `cache`, a directory,
    keeps each session's result as it comes (used only while developing the entry)."""''')
s=s.replace('''        for i, r in enumerate(ex.map(_job, jobs)):
            out.append(r)''','''        for i, r in enumerate(ex.map(_job, jobs)):
            out.append(r)
            if cache:
                import pickle
                with open(os.path.join(cache, f"{i:03d}.pkl"), "wb") as fh:
                    pickle.dump(r, fh)''')
open('kaku.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && mkdir -p cache && sed -i "s/res=kaku.run_all(sess, seeds, 4)/res=kaku.run_all(sess, seeds, 4, cache='cache')/" full.py && date -u && (timeout 3300 python -u full.py > full.log 2>&1; echo exit $?) ; date -u; grep -v "fitting error\|Warning\|warn\|^  " full.log | tail
```

```
Fri Dec 11 11:32:14 UTC 2026
exit 0
Fri Dec 11 12:00:51 UTC 2026
20 of 173 sessions, 209 s
40 of 173 sessions, 414 s
60 of 173 sessions, 604 s
80 of 173 sessions, 787 s
100 of 173 sessions, 985 s
120 of 173 sessions, 1168 s
140 of 173 sessions, 1356 s
160 of 173 sessions, 1558 s
total 1710.6825976371765
errors []
Shell cwd was reset to
```

**Agent**

Full pass finished in 28.5 minutes with no errors. Now computing the claims from the cached results.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, numpy as np, pandas as pd
pd.set_option('display.width',200)
res=pickle.load(open('all.pkl','rb'))
U=pd.concat([r['units'] for r in res], ignore_index=True)
print(len(U), U.qc.sum(), U.qc_drift.sum(), U.path.nunique(), U.subject.nunique())
q=U[U.qc]
for o in (5,4,2):
    for m in ('jaw','br'):
        mi=q[f'{m}{o}_mi']
        print(o,m,'MI>0.6',(mi>0.6).sum(),'pa',((mi>0.6)&(q[f'{m}{o}_p_a_s0']<0.001)).sum(),'pb',((mi>0.6)&(q[f'{m}{o}_p_b_s0']<0.001)).sum(),'pcode',((mi>0.6)&(q[f'{m}{o}_p_code_s0']<0.001)).sum())
print([ (r['session'], r['probe_same_behaviour']) for r in res if r['probe_same_behaviour'] and not all(all(d.values()) for d in r['probe_same_behaviour'])])
pdl=np.array([r['pd_lick'][0] for r in res]); pdb=np.array([r['pd_breath'][0] for r in res])
print('pd lick', np.sum(~np.isnan(pdl)), np.nanmean(pdl), 'pd breath', np.sum(~np.isnan(pdb)), np.nanmean(pdb))
print('swallows', sum(len(r['swallows']) for r in res))
print(pd.Series([r['breath_hash'] for r in res]).duplicated().sum())
EOF
```

```
276135 20109 16957 335 31
5 jaw MI>0.6 3496 pa 3496 pb 3376 pcode 3495
5 br MI>0.6 1011 pa 1011 pb 852 pcode 1010
4 jaw MI>0.6 3521 pa 3521 pb 3390 pcode 3521
4 br MI>0.6 1007 pa 1007 pb 851 pcode 1007
2 jaw MI>0.6 3594 pa 3594 pb 3467 pcode 3593
2 br MI>0.6 1045 pa 1045 pb 865 pcode 1045
[]
pd lick 71 0.021971830985915514 pd breath 86 0.010465116279069766
swallows 6635
0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, numpy as np, pandas as pd
res=pickle.load(open('all.pkl','rb'))
r=res[50]; print(r.keys()); print(r['mt'].keys()); print(r['breath_cycles'].head()); print(r['sw_licks'][:2]); print(r['xcorr'][0].keys() if r['xcorr'] else None)
print(r['trial_start_stop'][0][:3], r['breath_ts_check'], r['n_trials_file'], len(r['good_trials']))
print(sum(len(r['xcorr']) for r in res))
EOF
```

```
dict_keys(['session', 'files', 'subject', 'n_trials_file', 'trial_start_stop', 'trial_duration', 'breath_len', 'breath_ts_check', 'probe_same_behaviour', 'breath_hash', 'good_trials', 'short_breath_trials', 'mt', 'breath_cycles', 'lick_cycles_n', 'pd_lick', 'pd_breath', 'swallows', 'sw_licks', 'sw_breaths', 'insp_phase', 'protrusion_phase', 'units', 'xcorr', 'seconds'])
dict_keys(['tongue_on', 'tongue_off', 'tongue_on_all', 'tongue_off_all', 'bout_on', 'bout_off', 'insp', 'expi'])
         t     ibi  n     bef    last     lat   keep
0   9.0848  0.3026  2 -0.0884  0.2278  0.0748   True
1   9.3874  0.3536  2 -0.0748  0.2652  0.0884   True
2   9.7410  0.5644  4 -0.0884  0.5610  0.0034   True
3  10.3054  0.2686  1 -0.0034  0.2006  0.0680  False
4  10.5740  0.2686  1 -0.0680  0.1360  0.1326   True
[array([-0.952 , -0.7412, -0.5372, -0.3332, -0.1462,  0.0544,  0.2176,
        0.3808,  0.5372,  0.6868,  0.8398,  1.003 ,  1.1696,  1.3294,
        1.5096,  1.6626,  1.8292,  1.9924,  2.159 ,  2.3324,  2.4888,
        2.6452,  2.8152,  2.9954,  3.1688,  3.3354,  3.519 ,  3.7264,
        3.9134]), array([-2.4106, -2.1998, -1.9958, -1.7918, -1.6048, -1.4042, -1.241 ,
       -1.0778, -0.9214, -0.7718, -0.6188, -0.4556, -0.289 , -0.1292,
        0.051 ,  0.204 ,  0.3706,  0.5338,  0.7004,  0.8738,  1.0302,
        1.1866,  1.3566,  1.5368,  1.7102,  1.8768,  2.0604,  2.2678,
        2.4548])]
None
[0. 0. 0.] (array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05), array([0.e+00, 4.e-05, 8.e-05]), np.float64(4.0000000000000105e-05)) 331 329
143942
[... 1 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/cells.py",
 "content": "# cells of the notebook: (kind, tags, source)\nCELLS = []\n\n\ndef md(s):\n    CELLS.append((\"markdown\", [], s.strip(\"\\n\")))\n\n\ndef code(s, tags=()):\n    CELLS.append((\"code\", list(tags), s.strip(\"\\n\")))\n\n\ncode(r'''\nimport os\nfor v in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[v] = \"1\"\nimport warnings\nwarnings.filterwarnings(\"ignore\")\nimport time\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport kaku\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\n''')\n\nmd(r'''\n## Data check\n''')\n\ncode(r'''\nassets = kaku.list_assets()\nsess = kaku.sessions(assets)\nprint(\"dandiset\", kaku.DANDISET, \"version\", kaku.VERSION)\nprint(\"files:\", len(assets), \" total size (GB):\", round(sum(a[\"size\"] for a in assets) / 1e9, 1))\nprint(\"sessions:\", len(sess), \" sessions by number of probe files:\",\n      pd.Series([len(v) for v in sess.values()]).value_counts().to_dict())\n''', [\"sanity\"])\n\ncode(r'''\n# One pass over every session: behaviour, unit tuning, swallow modulation and the\n# cross-correlograms (kaku.process_session). 4 processes; about 30 minutes.\nSEEDS = dict(tuning=kaku.seed(\"kaku-2025/fig2-licking-breathing-tuned-counts\"),\n             swallow=kaku.seed(\"kaku-2025/fig2-swallow-modulated-counts\"))\nres = kaku.run_all(sess, SEEDS, workers=4)\nprint(\"sessions failed:\", [r[\"session\"] for r in res if \"error\" in r])\nres = [r for r in res if \"error\" not in r]\nprint(f\"pass took {(time.time() - T0) / 60:.1f} min\")\n''', [\"pass\"])\n\ncode(r'''\nU = pd.concat([r[\"units\"] for r in res], ignore_index=True)\nU[\"key\"] = U.path + \":\" + U.row.astype(str)\n# region names -> Allen CCF 2017 structure tree (names without commas)\ntree = pd.read_csv(kaku.STRUCTURE_TREE)\nnorm = lambda s: s.replace(\",\", \"\").strip().lower()\nbyname = {norm(n): i for n, i in zip(tree.name, tree.id)}\npath_of = dict(zip(tree.id, tree.structure_id_path))\nacr = dict(zip(tree.id, tree.acronym))\ndef ancestors(name):\n    i = byname.get(norm(name))\n    return [] if i is None else [acr[int(x)] for x in path_of[i].strip(\"/\").split(\"/\")]\nanc = {n: ancestors(n) for n in U.region.unique()}\nU[\"anc\"] = U.region.map(anc)\nU[\"acronym\"] = U.anc.map(lambda a: a[-1] if a else \"\")\ndef within(a, s):\n    return s in a\nfor s_ in [\"CB\", \"P\", \"MY\", \"VNC\", \"IRN\", \"PARN\", \"AMB\", \"NTS\", \"V\", \"XII\", \"IC\", \"NLL\"]:\n    U[\"in_\" + s_] = U.anc.map(lambda a, s_=s_: s_ in a)\nU[\"ml_abs\"] = (U.ccf_ml - 5700).abs()   # distance from the midline (CCF 11.4 mm wide)\nQ = U[U.qc].copy()\nunmatched = sorted(n for n, a in anc.items() if not a)\nprint(\"units:\", len(U), \" quality units:\", len(Q), \" files:\", U.path.nunique(),\n      \" subjects:\", U.subject.nunique())\nprint(\"region names in the files:\", len(anc), \" not found in the CCF tree:\", unmatched)\nprint(\"quality units without a region name:\", (Q.region == \"\").sum(),\n      \" with ccf_dv == 0:\", (Q.ccf_dv == 0).sum())\nprint(\"CCF ranges of quality units (um): ML\", Q.ccf_ml.min(), Q.ccf_ml.max(), \" DV\", Q.ccf_dv.min(),\n      Q.ccf_dv.max(), \" AP\", Q.ccf_ap.min(), Q.ccf_ap.max())\nprint(\"metrics ranges (quality units): rate\", Q.avg_firing_rate.min().round(2), Q.avg_firing_rate.max().round(1),\n      \"Hz; amplitude\", Q.unit_amp.min().round(0), Q.unit_amp.max().round(0), \"uV\")\n''', [\"sanity\"])\n\ncode(r'''\n# Behaviour and clocks, per session\nrows = []\nfor r in res:\n    (a0, d0, a1, d1) = r[\"breath_ts_check\"]\n    rows.append(dict(session=r[\"session\"], subject=r[\"subject\"], probes=len(r[\"files\"]),\n                     trials=r[\"n_trials_file\"], good_trials=len(r[\"good_trials\"]),\n                     dur_min=r[\"trial_duration\"].min(), dur_max=r[\"trial_duration\"].max(),\n                     breath_dt_first=d0, breath_dt_last=d1, breath_t0_last=a1[0],\n                     breath_s_per_trial_min=(r[\"breath_len\"] / kaku.BREATH_FS).min(),\n                     start_stop_all_zero=bool((r[\"trial_start_stop\"][0] == 0).all() and (r[\"trial_start_stop\"][1] == 0).all()),\n                     probes_same_behaviour=all(all(d.values()) for d in r[\"probe_same_behaviour\"]),\n                     tongue_onsets=len(r[\"mt\"][\"tongue_on_all\"]), inspirations=len(r[\"mt\"][\"insp\"]),\n                     bouts=len(r[\"mt\"][\"bout_on\"]), swallows=len(r[\"swallows\"])))\nS = pd.DataFrame(rows)\nprint(\"sessions:\", len(S), \" subjects:\", S.subject.nunique())\nprint(\"trials per session:\", S.trials.min(), \"to\", S.trials.max(), \" good trials:\", S.good_trials.min(), \"to\", S.good_trials.max(),\n      \" total good trials:\", S.good_trials.sum())\nprint(\"trial durations (s):\", S.dur_min.min(), \"to\", S.dur_max.max())\nprint(\"airflow sample interval (s), first and last trial:\", S.breath_dt_first.unique(), S.breath_dt_last.unique(),\n      \" first timestamp of the last trial:\", S.breath_t0_last.unique())\nprint(\"shortest airflow trace per trial (s):\", S.breath_s_per_trial_min.min().round(3), \"(analysis uses the first 5.0014 s)\")\nprint(\"sessions whose two probe files hold the same airflow and tongue traces:\", S[S.probes == 2].probes_same_behaviour.sum(),\n      \"of\", (S.probes == 2).sum())\nprint(\"distinct airflow traces across sessions (hash of first 100k samples):\",\n      len(set(r[\"breath_hash\"] for r in res)), \"of\", len(res))\nprint(\"sessions whose trials table has start_time and stop_time all 0:\", S.start_stop_all_zero.sum(), \"of\", len(S))\nprint(S[[\"good_trials\", \"tongue_onsets\", \"inspirations\", \"bouts\", \"swallows\"]].describe().round(1))\n''', [\"sanity\"])\n\nmd(r'''\n### Clock check\n\nThe spikes, the airflow and the video share the trial-start clock in these files: each is\nstored from the start of its trial. The check below asks whether that alignment holds in the\ndata: the licking-phase modulation of all quality units is computed with the jaw phase of the\nsame trial and with the jaw phase of the next trial (shifted labels). If spikes and video were\non different clocks, aligned and shifted phases would give the same modulation.\n''')\n\ncode(r'''\n# per session: mean jaw-phase MI with the true trial pairing (from the pass) against a shifted\n# pairing, computed here on a subset of sessions to keep it short (one in eight)\ndef shifted_check(r, files):\n    f = kaku.open_nwb(files[0][1])\n    dlc, _, _, _ = kaku.read_behaviour(f)\n    gt = r[\"good_trials\"]\n    si = np.array([np.where(dlc[(\"side\", \"jaw\", \"trials\")] == t)[0][0] for t in gt])\n    ph = kaku.butter_phase(dlc[(\"side\", \"jaw\", \"y\")][si], 1 / kaku.BIN, (3, 15), 5)\n    d = kaku.read_units(f)\n    rows = np.where(kaku.quality(d))[0][:40]\n    spk = kaku.read_spikes(f, rows)\n    out = []\n    for s in spk:\n        sg = [s[t - 1] for t in gt]\n        idx = [(k, (x * (1 / kaku.BIN)).astype(int)[(x * (1 / kaku.BIN)).astype(int) < 1470]) for k, x in enumerate(sg)]\n        sh = [((k + 1) % len(sg), i) for k, i in idx]\n        a, _ = kaku.tuning(idx, ph, 1 / kaku.BIN, [], mi_thr=9)\n        b, _ = kaku.tuning(sh, ph, 1 / kaku.BIN, [], mi_thr=9)\n        out.append((a[\"mi\"], b[\"mi\"]))\n    f.close()\n    return np.array(out)\nchk = []\nkeys = list(sess)\nfor r in res[::8]:\n    m = shifted_check(r, sess[r[\"session\"]])\n    if len(m):\n        chk.append(dict(session=r[\"session\"], n=len(m), mi_true=np.nanmean(m[:, 0]), mi_shift=np.nanmean(m[:, 1]),\n                        frac_true_higher=np.nanmean(m[:, 0] > m[:, 1])))\nCHK = pd.DataFrame(chk)\nprint(CHK.round(3).to_string())\nprint(\"sessions where the true pairing gives the higher mean MI:\", (CHK.mi_true > CHK.mi_shift).sum(), \"of\", len(CHK))\n''', [\"sanity\"])\n\nmd(r'''\n### Finding: the spike index of the Units table is shifted by one unit\n''')\n\ncode(r'''\n# units/spike_times_index holds where each unit's spikes START (its first value is 0), while the\n# NWB ragged-array convention (and pynwb) reads it as where each unit's spikes END. Read as the\n# convention says, every unit gets the spikes of the unit before it, and the first unit none.\nfrom pynwb import NWBHDF5IO\na = assets[0]\nf = kaku.open_nwb(a[\"asset_id\"])\nidx = f[\"units/spike_times_index\"][:]\ncounts = f[\"units/unit and trial pairs\"][:].sum(1)\nn = f[\"units/spike_times\"].shape[0]\nprint(a[\"path\"])\nprint(\"first index values:\", idx[:4], \" per-unit spike counts (unit and trial pairs):\", counts[:4])\nprint(\"counts match [index[u], index[u+1]):\", np.mean(np.r_[idx[1:], n] - idx == counts))\nprint(\"counts match the NWB reading [index[u-1], index[u]):\", np.mean(np.diff(np.r_[0, idx]) == counts))\nnwb = NWBHDF5IO(file=f, load_namespaces=True).read()\ntot = f[\"intervals/trials/trial_duration\"][:].sum()\nrate = f[\"analysis/unit_metrics/avg_firing_rate\"][:4]\nprint(\"pynwb spikes of units 0-3:\", [len(nwb.units[\"spike_times\"][u]) for u in range(4)])\nprint(\"avg_firing_rate of units 0-3:\", rate.round(2), \" spikes / trial time, shifted reading:\",\n      (counts[:4] / tot).round(2), \" pynwb reading:\", (np.array([len(nwb.units[\"spike_times\"][u]) for u in range(4)]) / tot).round(2))\n''', [\"finding-spike-index\"])\n\ncode(r'''\n# the same in every file: share of files whose counts match each reading\nok_shift = []\nfor a in assets[::10]:\n    f = kaku.open_nwb(a[\"asset_id\"])\n    idx = f[\"units/spike_times_index\"][:]\n    c = f[\"units/unit and trial pairs\"][:].sum(1)\n    n = f[\"units/spike_times\"].shape[0]\n    ok_shift.append((np.all(np.r_[idx[1:], n] - idx == c), idx[0] == 0))\n    f.close()\nprint(\"files checked (every 10th):\", len(ok_shift), \" start-offset reading matches the counts in all units:\",\n      sum(o for o, _ in ok_shift), \" first index value is 0:\", sum(z for _, z in ok_shift))\n''', [\"finding-spike-index\"])\n\nmd(r'''\n### Finding: histology columns of different lengths in one file\n''')\n\ncode(r'''\nbad = U.loc[~U.hist_lengths_ok.astype(bool), \"path\"].unique()\nprint(\"files whose units/histology columns differ in length from the units table:\", list(bad))\nfor p in bad:\n    a = [x for x in assets if x[\"path\"] == p][0]\n    f = kaku.open_nwb(a[\"asset_id\"])\n    print({k: f[\"units/histology/\" + k].shape[0] for k in [\"ccf_x\", \"ccf_y\", \"ccf_z\", \"unit_region\", \"unit\"]},\n          \" units:\", f[\"units/id\"].shape[0])\n    print(\"quality units in this file (no position or region here):\", int(U[(U.path == p)].qc.sum()))\n''', [\"finding-histology-length\"])\n\nmd(r'''\n### Finding: trial start and stop times are all zero\n''')\n\ncode(r'''\nf = kaku.open_nwb(assets[0][\"asset_id\"])\ntr = f[\"intervals/trials\"]\nprint(assets[0][\"path\"])\nprint(\"start_time:\", tr[\"start_time\"][:5], \" stop_time:\", tr[\"stop_time\"][:5], \" trial_duration:\", tr[\"trial_duration\"][:5])\nprint(\"sessions with all-zero start and stop times:\", S.start_stop_all_zero.sum(), \"of\", len(S))\n''', [\"finding-trial-times\"])\n"
}
```

```
File created successfully at: /tmp/claude-1001/cells.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> /tmp/claude-1001/cells.py <<'PYEOF'

md(r'''
## code-dataset-link

> The dandiset is the data the paper's analysis code reads, so that the code's choices fixed in
> this file apply to it.
''')

code(r'''
f = kaku.open_nwb(assets[0]["asset_id"])
need = {"spike times per trial": "units/spike_times", "per-trial spike counts": "units/unit and trial pairs",
        "unit quality metrics": "analysis/unit_metrics", "CCF coordinates": "units/histology",
        "airflow": "processing/processing module/breathing_behavior/breathing/data",
        "airflow timestamps": "processing/processing module/breathing_behavior/breathing/timestamps",
        "side DLC jaw and tongue": "processing/DLC_tracking/side-facing_camera/tongue",
        "bottom DLC jaw and tongue": "processing/DLC_tracking/bottom-facing_camera/tongue",
        "3D jaw and tongue tracks": "processing/3D_tracking/tongue_bottom"}
for k, v in need.items():
    print(f"{k:28s} {v in f}")
print("metric columns:", sorted(f["analysis/unit_metrics"].keys()))
n_qc, n_qc_d = int(U.qc.sum()), int(U.qc_drift.sum())
print(f"units passing get_good_units: {n_qc} ({100 * (n_qc / 20300 - 1):+.1f}% of 20,300); "
      f"with the drift metric too: {n_qc_d} ({100 * (n_qc_d / 20300 - 1):+.1f}%)")
''', ["claim:code-dataset-link"])

md(r'''
**Result: reproduced.** Every input process_mat.py reads is in the files, and 20,109 units pass
the code's filter, 0.9% under 20,300 (16,957 with the drift metric as well, 16.5% under).
The spike index has to be read as start offsets (finding above) for the code's inputs to be
built.
''')

md(r'''
## units-count

> Across 339 insertions in 31 mice, 20,300 single units passed quality control (60 +- 22 per
> probe), 5,700 in the cerebellum, 3,700 in the pons and 10,900 in the medulla.
''')

code(r'''
def counts(mask):
    q = U[mask]
    per = q.groupby("path").size().reindex(U.path.unique(), fill_value=0)
    return dict(units=len(q), per_probe_mean=per.mean(), per_probe_sd=per.std(),
                per_probe_mean_nonzero=per[per > 0].mean(), CB=int(q.in_CB.sum()), P=int(q.in_P.sum()),
                MY=int(q.in_MY.sum()), other=int((~q.in_CB & ~q.in_P & ~q.in_MY).sum()))
C = pd.DataFrame({"without drift (code)": counts(U.qc), "with drift < 0.5 (Methods)": counts(U.qc_drift),
                  "amplitude > 150 only": counts(U.unit_amp > 150)}).T
print(C.round(1).to_string())
print("probe files:", U.path.nunique(), " files with at least one quality unit:", U[U.qc].path.nunique(),
      " mice:", U.subject.nunique())
oth = Q[~Q.in_CB & ~Q.in_P & ~Q.in_MY]
print("quality units outside CB, P and MY, by region:", oth.acronym.replace("", "(no label)").value_counts().head(12).to_dict())
''', ["claim:units-count"])

md(r'''
**Result: partially reproduced.** Units total 20,109 (expected 20,300 +- 2,030), 60.0 +- 32 per
probe file, and 31 mice match; the cerebellum (4,157 against 5,700 +- 570), pons (2,733 against
3,700 +- 370) and medulla (6,661 against 10,900 +- 1,090) counts are all under, with 6,558
quality units in fibre tracts, the midbrain or without a CCF label; the files hold 335 probe
insertions where the paper reports 339.
''')

md(r'''
## region-spike-rates

> Neurons in the cerebellum (22 +- 29 spikes/s) and vestibular nucleus (38 +- 32) fired faster
> than neurons in the medulla (11 +- 14).
''')

code(r'''
rr = []
for rate in ["avg_firing_rate", "rate_trials"]:
    for my in ["MY with VNC", "MY without VNC"]:
        my_mask = Q.in_MY & (~Q.in_VNC if my.endswith("without VNC") else True)
        rr.append(dict(rate=rate, medulla=my,
                       CB=f"{Q[Q.in_CB][rate].mean():.1f} +- {Q[Q.in_CB][rate].std():.1f}",
                       VNC=f"{Q[Q.in_VNC][rate].mean():.1f} +- {Q[Q.in_VNC][rate].std():.1f}",
                       MY=f"{Q[my_mask][rate].mean():.1f} +- {Q[my_mask][rate].std():.1f}",
                       ok=(abs(Q[Q.in_CB][rate].mean() - 22) <= 2.2) & (abs(Q[Q.in_VNC][rate].mean() - 38) <= 3.8)
                       & (abs(Q[my_mask][rate].mean() - 11) <= 1.1)))
print(pd.DataFrame(rr).to_string())
print("units: CB", int(Q.in_CB.sum()), " VNC", int(Q.in_VNC.sum()), " MY", int(Q.in_MY.sum()))
print("by mouse, mean avg_firing_rate (CB, VNC, MY):")
print(Q.groupby("subject").apply(lambda g: pd.Series(dict(CB=g[g.in_CB].avg_firing_rate.mean(), VNC=g[g.in_VNC].avg_firing_rate.mean(),
                                                         MY=g[g.in_MY].avg_firing_rate.mean()))).round(1).T.to_string())
''', ["claim:region-spike-rates"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> /tmp/claude-1001/cells.py <<'PYEOF'

md(r'''
## Behaviour: licking and breathing (Figure 1)

Onsets as in the paper's code (kaku.movement_timing). Behaviour is read once per session (both
probe files of a session hold the same airflow and tracking, data check above).
''')

code(r'''
def trial_of(t):
    return np.floor(t / kaku.TRIAL_LEN).astype(int)

def freqs(times, bon=None, boff=None):
    """inverse intervals between consecutive onsets of the same trial (and the same bout)."""
    t = np.sort(times)
    d = np.diff(t)
    same = trial_of(t[1:]) == trial_of(t[:-1])
    if bon is not None:
        ib = np.full(len(t), -1)
        for k, (a, b) in enumerate(zip(bon, boff)):
            ib[(t >= a) & (t <= b)] = k
        same &= (ib[1:] == ib[:-1]) & (ib[1:] >= 0)
    return 1 / d[same]

FR = {}
for reading in ["(a) within trials", "(b) within lick bouts"]:
    lf, bf = [], []
    for r in res:
        mt = r["mt"]
        if reading.startswith("(a)"):
            lf.append(freqs(mt["tongue_on_all"])); bf.append(freqs(mt["insp"]))
        else:
            lf.append(freqs(mt["tongue_on_all"], mt["bout_on"], mt["bout_off"]))
            bf.append(freqs(mt["insp"], mt["bout_on"], mt["bout_off"]))
    lf, bf = np.concatenate(lf), np.concatenate(bf)
    FR[reading] = (lf, bf)
    vals = [lf.mean(), bf.mean(), *np.percentile(lf, [2.5, 97.5]), *np.percentile(bf, [2.5, 97.5])]
    exp = [(6.23, 0.62), (4.02, 0.4), (3.59, 0.36), (8.91, 0.89), (2.12, 0.21), (7.17, 0.72)]
    ok = [abs(v - e) <= t for v, (e, t) in zip(vals, exp)]
    print(f"{reading}: licking {lf.mean():.2f} +- {lf.std():.2f} Hz (95% range {vals[2]:.2f}-{vals[3]:.2f}), n = {len(lf)}; "
          f"breathing {bf.mean():.2f} +- {bf.std():.2f} Hz (95% range {vals[4]:.2f}-{vals[5]:.2f}), n = {len(bf)}")
    print("   within tolerance (lick mean, breath mean, lick lo, lick hi, breath lo, breath hi):", ok)
    print("   licking intervals above 20 Hz or below 1 Hz:", int(np.sum((lf > 20) | (lf < 1))), " breathing:", int(np.sum((bf > 20) | (bf < 1))))
# by mouse, reading (a)
bym = []
for r in res:
    bym.append(dict(subject=r["subject"], lick=np.mean(freqs(r["mt"]["tongue_on_all"])), breath=np.mean(freqs(r["mt"]["insp"]))))
print(pd.DataFrame(bym).groupby("subject").mean().round(2).T.to_string())
fig, ax = plt.subplots(figsize=(6, 3))
lf, bf = FR["(a) within trials"]
ax.hist(lf, np.arange(0, 15, 0.25), histtype="step", label="licking", density=True)
ax.hist(bf, np.arange(0, 15, 0.25), histtype="step", label="breathing", density=True)
ax.set_xlabel("frequency (Hz)"); ax.legend()
print("plotted 0-15 Hz; points outside:", int(np.sum(lf >= 15) + np.sum(bf >= 15)))
''', ["claim:fig1d-lick-breath-frequencies"])

md(r'''
## fig1f-inspiration-between-licks

> Inspiration always occurred between licks and never coincided with licking; licking preceded
> inspiration at a fixed latency.
''')

code(r'''
rows = []
for r in res:
    mt = r["mt"]
    ins = mt["insp"][kaku.in_bouts(mt["insp"], mt["bout_on"], mt["bout_off"], pad=0)]
    on, off = mt["tongue_on_all"], mt["tongue_off_all"]
    k = np.searchsorted(on, ins) - 1      # last tongue onset before the inspiration
    ok = k >= 0
    offs_after = np.array([off[off > on[j]][0] if j >= 0 and np.any(off > on[j]) else -1 for j in k])
    inside = ok & (offs_after > ins)
    rows.append(dict(session=r["session"], subject=r["subject"], n=len(ins), inside=int(inside.sum())))
F1 = pd.DataFrame(rows)
F1["frac"] = F1.inside / F1.n.clip(lower=1)
print("inspirations inside bouts:", F1.n.sum(), " within a tongue protrusion:", F1.inside.sum(),
      f"({100 * F1.inside.sum() / F1.n.sum():.2f}% pooled)")
print("per session %: median", round(100 * F1.frac.median(), 2), " max", round(100 * F1.frac.max(), 2),
      " sessions with none:", int((F1.inside == 0).sum()), "of", len(F1))
print("by mouse, % inside:", (100 * F1.groupby("subject").inside.sum() / F1.groupby("subject").n.sum()).round(2).to_dict())
BC = pd.concat([r["breath_cycles"].assign(session=r["session"], subject=r["subject"]) for r in res if len(r["breath_cycles"])],
               ignore_index=True)
k = BC[BC.keep]
print("latency last lick -> next inspiration (ms) by licks per cycle:")
print((k.groupby("n").lat.describe()[["count", "50%", "mean", "std"]] * [1, 1000, 1000, 1000]).round(1).head(5).to_string())
''', ["claim:fig1f-inspiration-between-licks"])

md(r'''
## fig1g-lick-delayed-before-slow-breath

> For breath cycles with two licks, the second lick was delayed preceding a slower breath compared
> to a fast breath, in all mice (one-sample t-test, two-tailed, p < 0.001).
''')

code(r'''
PD = pd.DataFrame([dict(session=r["session"], subject=r["subject"], pd_lick=r["pd_lick"][0], n_fast=r["pd_lick"][1],
                        n_slow=r["pd_lick"][2], pd_breath=r["pd_breath"][0], nb_fast=r["pd_breath"][1],
                        nb_slow=r["pd_breath"][2]) for r in res])
x = PD.pd_lick.dropna()
print("sessions with a value:", len(x), "of", len(PD), "(dropped: fewer than 40 cycles in a half, or no peak)")
t_s = stats.ttest_1samp(x, 0)
print(f"(a) sessions: mean {1000 * x.mean():.1f} ms, SD {1000 * x.std():.1f}, t = {t_s.statistic:.2f}, p = {t_s.pvalue:.2g}; "
      f"positive in {int((x > 0).sum())}, zero in {int((x == 0).sum())}, negative in {int((x < 0).sum())}")
m = PD.dropna(subset=["pd_lick"]).groupby("subject").pd_lick.mean()
t_m = stats.ttest_1samp(m, 0)
print(f"(b) mice: n = {len(m)}, mean {1000 * m.mean():.1f} ms, t = {t_m.statistic:.2f}, p = {t_m.pvalue:.2g}")
print("mouse means (ms):", (1000 * m).round(1).to_dict())
print("mice with a non-positive mean:", int((m <= 0).sum()))
''', ["claim:fig1g-lick-delayed-before-slow-breath"])

md(r'''
## fig1f-licking-mode-switch

> During slow breathing, licking frequency increased abruptly to add licks within the breathing
> cycle, keeping the fixed lick latency before the next inspiration.
''')

code(r'''
k = BC[BC.keep]
inc, tested = 0, 0
for s_, g in k.groupby("session"):
    med = g.groupby("n").ibi.median()
    cnt = g.groupby("n").size()
    if not all(n in med.index for n in (1, 2, 3)):
        continue
    seq = [med[1], med[2], med[3]] + ([med[4]] if 4 in med.index and cnt.get(4, 0) >= 20 else [])
    tested += 1
    inc += all(np.diff(seq) > 0)
print(f"sessions with 1, 2 and 3-lick cycles: {tested}; IBI median rising strictly: {inc} ({100 * inc / tested:.0f}%)")
g = k[k.n <= 4].groupby("n")
tab = pd.DataFrame(dict(cycles=g.size(), ibi_median_ms=1000 * g.ibi.median(), latency_median_ms=1000 * g.lat.median()))
print(tab.round(1).to_string())
lat = tab.latency_median_ms
print(f"latency spread (max - min) / min over 1-4 licks: {(lat.max() - lat.min()) / lat.min():.2f}; over 1-3: "
      f"{(lat.loc[1:3].max() - lat.loc[1:3].min()) / lat.loc[1:3].min():.2f}")
''', ["claim:fig1f-licking-mode-switch"])

md(r'''
## fig1i-breath-delayed-before-slow-lick

> Inspirations following licking were significantly delayed for slower licking frequencies
> (one-sample t-test, two-tailed, p < 0.001).
''')

code(r'''
x = PD.pd_breath.dropna()
print("sessions with a value:", len(x), "of", len(PD), "(dropped: fewer than 100 cycles in a half, or no peak)")
t_s = stats.ttest_1samp(x, 0)
print(f"(a) sessions: mean {1000 * x.mean():.1f} ms, t = {t_s.statistic:.2f}, p = {t_s.pvalue:.2g}; positive {int((x > 0).sum())}, "
      f"zero {int((x == 0).sum())}, negative {int((x < 0).sum())}")
m = PD.dropna(subset=["pd_breath"]).groupby("subject").pd_breath.mean()
t_m = stats.ttest_1samp(m, 0)
print(f"(b) mice: n = {len(m)}, mean {1000 * m.mean():.1f} ms, t = {t_m.statistic:.2f}, p = {t_m.pvalue:.2g}; "
      f"mice with a non-positive mean: {int((m <= 0).sum())}")
''', ["claim:fig1i-breath-delayed-before-slow-lick"])

md(r'''
## ed1bc-licks-pause-at-swallows

> Licking was paused during detected swallows but not during ordinary expirations.
''')

code(r'''
rows = []
edges = np.arange(-0.3, 0.3 + 1e-9, kaku.BIN)
for r in res:
    ev = np.array([i * kaku.TRIAL_LEN + fr * kaku.BIN for i, fr in r["swallows"]])
    if len(ev) < 20:
        continue
    mt = r["mt"]
    ex = mt["expi"][kaku.in_bouts(mt["expi"], mt["bout_on"], mt["bout_off"], pad=0)]
    on = mt["tongue_on_all"]
    def prob(evs):
        h = np.mean([np.histogram(on - e, edges)[0] for e in evs], 0)
        c = edges[:-1]
        return h[(c >= 0) & (c < 0.1)].mean()
    rows.append(dict(session=r["session"], subject=r["subject"], n_sw=len(ev), n_exp=len(ex), sw=prob(ev), exp=prob(ex)))
E = pd.DataFrame(rows)
w = stats.wilcoxon(E.sw, E.exp)
print(f"sessions with >= 20 swallows: {len(E)}; lick probability per 3.4 ms bin, 0-100 ms after onset: swallows "
      f"{E.sw.mean():.4f}, expirations {E.exp.mean():.4f}; lower after swallows in {int((E.sw < E.exp).sum())} sessions; "
      f"Wilcoxon p = {w.pvalue:.2g}")
print("by mouse, sessions lower after swallows / sessions:", E.assign(l=E.sw < E.exp).groupby("subject").l.agg(["sum", "count"]).T.to_dict())
''', ["claim:ed1bc-licks-pause-at-swallows"])

md(r'''
## Swallow-aligned licks and breaths (Figure 1k-n)

Swallow events from kaku.detect_swallows; intervals per kaku.swallow_intervals (code
plot_licking_swallow_summary and plot_breath_swallow_summary). Readings of O5: (a) the code's
selection, the third of events with the longest cycle 0; (b) the third with the longest cycle
-1; (c) all events; (d) (a) with session means as the unit.
''')

code(r'''
def sw_table(key, max_ili):
    out = []
    for r in res:
        d = kaku.swallow_intervals(r[key], max_ili)
        out.append(d.assign(session=r["session"], subject=r["subject"]))
    return pd.concat(out, ignore_index=True)
SWL = sw_table("sw_licks", 1 / 3)
SWB = sw_table("sw_breaths", 1 / 2)

def select(d, reading):
    n3 = len(d) // 3
    if reading == "a" or reading == "d":
        return d.sort_values("c0", ascending=False, kind="stable").iloc[:n3]
    if reading == "b":
        return d.sort_values("c_neg1", ascending=False, kind="stable").iloc[:n3]
    return d

def delta_tests(d, which):
    rows = []
    for rd in "abcd":
        s = select(d, rd)
        x = (s.c1 - s.c_neg1) if which == "10" else (s.c0 - s.c_neg1)
        if rd == "d":
            x = x.groupby(s.session).mean()
        t = stats.ttest_1samp(x, 0)
        rows.append(dict(reading=rd, n=len(x), mean_ms=1000 * x.mean(), t=t.statistic, p=t.pvalue))
    return pd.DataFrame(rows)
print("swallow events:", sum(len(r["swallows"]) for r in res), " with the lick criteria:", len(SWL),
      " with the breath criteria:", len(SWB), " sessions contributing:", SWL.session.nunique())
''')

code(r'''
for name, d in [("licks", SWL), ("breaths", SWB)]:
    for rd in "ab":
        dd = d.sort_values("c0" if rd == "a" else "c_neg1", ascending=False, kind="stable")
        n3 = len(dd) // 3
        top, bot = dd.iloc[:n3], dd.iloc[-n3:]
        dl = abs(top.lat.median() - bot.lat.median())
        dc = abs(top.c_neg1.median() - bot.c_neg1.median())
        print(f"{name}, O5 ({rd}): median latency to first {name[:-1]} after swallow, top third {1000 * top.lat.median():.1f} ms, "
              f"bottom third {1000 * bot.lat.median():.1f} ms (difference {1000 * dl:.1f}); median cycle -1 top "
              f"{1000 * top.c_neg1.median():.1f}, bottom {1000 * bot.c_neg1.median():.1f} (difference {1000 * dc:.1f}); "
              f"latency difference smaller: {dl < dc}")
''', ["claim:fig1k-rhythms-follow-swallow-at-fixed-latency"])

code(r'''
print("licks, Delta(1,-1):")
print(delta_tests(SWL, "10").round(4).to_string())
''', ["claim:fig1l-lick-interval-preserved"])

code(r'''
print("licks, Delta(0,-1):")
print(delta_tests(SWL, "0").round(4).to_string())
''', ["claim:fig1l-lick-cycle-prolonged"])

code(r'''
print("breaths, Delta(1,-1):")
print(delta_tests(SWB, "10").round(4).to_string())
''', ["claim:fig1n-breath-interval-preserved"])

code(r'''
print("breaths, Delta(0,-1):")
print(delta_tests(SWB, "0").round(4).to_string())
''', ["claim:fig1n-breath-cycle-prolonged"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > devrun.py <<'EOF'
import sys, pickle, io, contextlib, traceback
sys.path.insert(0,'entries/kaku-2025')
import matplotlib; matplotlib.use('Agg')
exec(open('cells.py').read())
skip = set(sys.argv[1].split(',')) if len(sys.argv)>1 and sys.argv[1] else set()
start = int(sys.argv[2]) if len(sys.argv)>2 else 0
ns = {}
if start>0:
    ns = pickle.load(open('ns.pkl','rb')) if False else {}
for i,(kind,tags,src) in enumerate(CELLS):
    if kind!='code': continue
    if 'pass' in tags:
        src = "import pickle\nres = pickle.load(open('/tmp/claude-1001/all.pkl','rb'))\nres=[r for r in res if 'error' not in r]"
    if any(t in skip for t in tags): continue
    print(f'----- cell {i} {tags}')
    try:
        exec(src, ns)
    except Exception:
        traceback.print_exc(); break
EOF
. dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | tail -150
```

```
25%          281.0         3733.0        4741.0   275.0       3.0
50%          347.0         5301.0        5702.0   421.0      23.0
75%          358.0         7183.0        6669.0   503.0      59.0
max          359.0        10477.0        8859.0  1075.0     208.0
----- cell 7 ['sanity']
                                       session   n  mi_true  mi_shift  frac_true_higher
0    sub-DL004_ses-20210308-20210308-180033-s1  16    0.144     0.095             0.812
1    sub-DL006_ses-20210329-20210329-182702-s1  40    0.512     0.115             0.875
2    sub-DL008_ses-20210411-20210411-141536-s2  40    0.343     0.143             0.900
3   sub-DL010_ses-20210425-20210425-172946-s10  40    0.306     0.090             0.950
4    sub-DL012_ses-20210509-20210509-184546-s9  29    0.263     0.140             0.655
5    sub-DL016_ses-20210522-20210522-193959-s4  40    0.403     0.094             0.950
6    sub-DL017_ses-20210710-20210710-185624-s4   3    0.558     0.121             0.667
7    sub-DL018_ses-20210607-20210607-154829-s5  40    0.453     0.157             0.850
8    sub-DL020_ses-20210601-20210601-161014-s6  36    0.253     0.133             0.667
9    sub-DL022_ses-20210610-20210610-162649-s4  40    0.238     0.138             0.750
10   sub-DL023_ses-20210616-20210616-140611-s7  40    0.136     0.100             0.550
11   sub-DL024_ses-20210621-20210621-133610-s7  11    0.323     0.164             0.727
12   sub-DL025_ses-20210625-20210625-132657-s6  40    0.337     0.098             0.875
13   sub-DL026_ses-20210628-20210628-193921-s5  39    0.307     0.125             0.821
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
s=s.replace('''    return pd.concat(out, ignore_index=True)
SWL = sw_table''','''    d = pd.concat(out, ignore_index=True)
    for c in ["c_neg1", "c0", "c1", "lat"]:
        d[c] = d[c].astype(float)
    return d
SWL = sw_table''')
s=s.replace('''print("by mouse, sessions lower after swallows / sessions:",''','''# tongue-onset probability around swallows and expirations, pooled over these sessions, 20 ms bins
c = edges[:-1]
def pooled(kind):
    hs = []
    for r in res:
        ev = np.array([i * kaku.TRIAL_LEN + fr * kaku.BIN for i, fr in r["swallows"]])
        if len(ev) < 20:
            continue
        mt = r["mt"]
        evs = ev if kind == "sw" else mt["expi"][kaku.in_bouts(mt["expi"], mt["bout_on"], mt["bout_off"], pad=0)]
        hs.append(np.mean([np.histogram(mt["tongue_on_all"] - e, np.arange(-0.3, 0.30001, 0.02))[0] for e in evs], 0))
    return np.mean(hs, 0)
print("tongue onsets per event in 20 ms bins from -300 ms (swallows):", pooled("sw").round(3))
print("tongue onsets per event in 20 ms bins from -300 ms (expirations):", pooled("ex").round(3))
print("by mouse, sessions lower after swallows / sessions:",''')
open('cells.py','w').write(s)
EOF
cat >> /tmp/claude-1001/cells.py <<'PYEOF'

md(r'''
## Units: licking and breathing phase tuning (Figure 2)

Per quality unit, MI and preferred phase by the code's curve_fit, under three filters: V2 (a)
butter(4), V2 (b) butter(2), and the code's butter(5) as a variant. Significance for units with
MI > 0.6 by V3 (a) (the code's scheme with 1000 resamples), V3 (b) (rank against 1000
random-phase MIs) and the code's 100 resamples (variant); kaku.tuning.
''')

code(r'''
def tuned(df, m, o, v, thr=0.6, s=0):
    p = {"a": f"{m}{o}_p_a_s{s}", "b": f"{m}{o}_p_b_s{s}", "code": f"{m}{o}_p_code_s{s}"}[v]
    return ((df[f"{m}{o}_mi"] > thr) & (df[p] < 0.001)).values

rows = []
for o, v2 in [(4, "V2 (a) order 4"), (2, "V2 (b) order 2"), (5, "code order 5")]:
    for v in ["a", "b", "code"]:
        L, B = tuned(Q, "jaw", o, v), tuned(Q, "br", o, v)
        rows.append(dict(filter=v2, V3=v, lick_incl=L.sum(), breath_incl=B.sum(), both=(L & B).sum(),
                         lick_excl=(L & ~B).sum(), breath_excl=(B & ~L).sum()))
TC = pd.DataFrame(rows)
TC["within_i"] = (abs(TC.lick_incl - 3551) <= 355) & (abs(TC.breath_incl - 1015) <= 102) & (abs(TC.both - 182) <= 18)
TC["within_ii"] = (abs(TC.lick_excl - 3551) <= 355) & (abs(TC.breath_excl - 1015) <= 102) & (abs(TC.both - 182) <= 18)
TC["both/lick"] = (TC.both / TC.lick_incl).round(3)
TC["both/breath"] = (TC.both / TC.breath_incl).round(3)
print(TC.to_string())
print("quality units:", len(Q), " units with fewer than 2 spikes in good trials (no MI):", int(Q.jaw4_mi.isna().sum()))
# seeds: counts under the claim's seed and the seed + 1000 ... + 4000
for o in (4, 2, 5):
    for v in ["a", "b"]:
        print(f"order {o}, V3 ({v}), counts over five seeds: lick",
              [int(tuned(Q, 'jaw', o, v, s=s).sum()) for s in range(5)], " breath",
              [int(tuned(Q, 'br', o, v, s=s).sum()) for s in range(5)], " both",
              [int((tuned(Q, 'jaw', o, v, s=s) & tuned(Q, 'br', o, v, s=s)).sum()) for s in range(5)])
ok = Q.jaw5_mi_grid.notna()
print("MI by curve_fit against the grid fit used for the resamples (units with MI > 0.6, order 5): r =",
      np.corrcoef(Q.jaw5_mi[ok], Q.jaw5_mi_grid[ok])[0, 1].round(3), " median difference",
      (Q.jaw5_mi[ok] - Q.jaw5_mi_grid[ok]).median().round(3))
print("by mouse, licking-tuned (order 4, V3 a) / quality units:")
print(Q.assign(L=tuned(Q, "jaw", 4, "a")).groupby("subject").L.agg(["sum", "count"]).T.to_string())
''', ["claim:fig2-licking-breathing-tuned-counts"])

md(r'''
## fig2-swallow-modulated-counts
''')

code(r'''
Q["lick_t"] = tuned(Q, "jaw", 4, "a")
Q["breath_t"] = tuned(Q, "br", 4, "a")
def swallow_mod(df, v4, s=0):
    mi = (df.mi1 + df.mi2) / 2 if v4 == "a" else (df.mi1_b + df.mi2_b) / 2
    p = np.maximum(df[f"p1_s{s}"], df[f"p2_s{s}"])
    return ((p <= 0.01) & (mi >= 0.3) & (df.n_sw >= 20)).values
ses_sw = {r["session"] for r in res if len(r["swallows"]) > 0}
rows = []
for v4 in "ab":
    sw = swallow_mod(Q, v4)
    for den, mask in [("(a) sessions with a swallow", Q.session.isin(ses_sw).values), ("(b) units with >= 20 swallows", (Q.n_sw >= 20).values)]:
        for only, excl in [("(i) not licking or breathing", Q.lick_t | Q.breath_t), ("(ii) not licking", Q.lick_t)]:
            rows.append(dict(V4=v4, denominator=den, only=only, units=int(mask.sum()),
                             swallow_only=int((sw & mask & ~excl.values).sum()),
                             lick_swallow=int((sw & mask & Q.lick_t.values).sum()),
                             breath_swallow=int((sw & mask & Q.breath_t.values).sum())))
SC = pd.DataFrame(rows)
SC["within"] = ((abs(SC.units - 18485) <= 1849) & (abs(SC.swallow_only - 427) <= 43) & (abs(SC.lick_swallow - 175) <= 18)
                & (abs(SC.breath_swallow - 55) <= 6))
print(SC.to_string())
print("swallow-modulated units over five seeds (V4 a):", [int(swallow_mod(Q, "a", s).sum()) for s in range(5)])
print("tuning used for 'licking' and 'breathing' here: V2 (a) order 4, V3 (a); other readings:")
for o in (4, 2, 5):
    for v in "ab":
        L, B = tuned(Q, "jaw", o, v), tuned(Q, "br", o, v)
        sw = swallow_mod(Q, "a")
        print(f"  order {o}, V3 ({v}): lick+swallow {int((sw & L).sum())}, breath+swallow {int((sw & B).sum())}, "
              f"swallow only (i) {int((sw & ~L & ~B).sum())}")
''', ["claim:fig2-swallow-modulated-counts"])

md(r'''
## Locations (Figure 2f-h)

Region readings of O3, from the positions of the units the files label as each structure:
"near the preBotzinger complex" is units within 300 (a) or 500 um (b) ventral of the most
ventral AMB unit, inside the AP range and the distance-from-midline range of the AMB units;
"posterior ventral IRN" is IRN units posterior to the AP midpoint and ventral to the DV
midpoint of IRN units; "posterior-dorsal IRN/PARN" is IRN or PARN units posterior to the IRN AP
midpoint and dorsal to its DV midpoint. CCF DV grows ventrally and AP posteriorly.
''')

code(r'''
amb = Q[Q.in_AMB]
irn = Q[Q.in_IRN]
nts = Q[Q.in_NTS]
irn_ap, irn_dv = (irn.ccf_ap.min() + irn.ccf_ap.max()) / 2, (irn.ccf_dv.min() + irn.ccf_dv.max()) / 2
print("AMB units:", len(amb), " AP", amb.ccf_ap.min(), amb.ccf_ap.max(), " DV", amb.ccf_dv.min(), amb.ccf_dv.max(),
      " |ML|", amb.ml_abs.min(), amb.ml_abs.max())
print("IRN units:", len(irn), " AP midpoint", irn_ap, " DV midpoint", irn_dv, "; NTS units:", len(nts))
def near_prebotc(df, d):
    return ((df.ccf_dv > amb.ccf_dv.max()) & (df.ccf_dv <= amb.ccf_dv.max() + d) & df.ccf_ap.between(amb.ccf_ap.min(), amb.ccf_ap.max())
            & df.ml_abs.between(amb.ml_abs.min(), amb.ml_abs.max())).values
def pv_irn(df):
    return (df.in_IRN & (df.ccf_ap > irn_ap) & (df.ccf_dv > irn_dv)).values
def pd_irn(df):
    return ((df.in_IRN | df.in_PARN) & (df.ccf_ap > irn_ap) & (df.ccf_dv < irn_dv)).values
def lateral_nts(df, d):
    return (df.ccf_ap.between(nts.ccf_ap.min(), nts.ccf_ap.max()) & df.ccf_dv.between(nts.ccf_dv.min(), nts.ccf_dv.max())
            & (df.ml_abs > nts.ml_abs.max()) & (df.ml_abs <= nts.ml_abs.max() + d)).values
def above_amb(df, d):
    return ((df.ccf_dv < amb.ccf_dv.min()) & (df.ccf_dv >= amb.ccf_dv.min() - d) & df.ccf_ap.between(amb.ccf_ap.min(), amb.ccf_ap.max())
            & df.ml_abs.between(amb.ml_abs.min(), amb.ml_abs.max())).values
PM = Q[(Q.in_P | Q.in_MY).values]
def fisher(df, region, sel, ref, ref_sel):
    a, b = int((region & sel).sum()), int((region & ~sel).sum())
    c, d_ = int(ref_sel.sum()), int((~ref_sel).sum())
    p = stats.fisher_exact([[a, b], [c, d_]], alternative="greater").pvalue
    return a, a + b, a / max(a + b, 1), c / (c + d_), p
''')

code(r'''
B = PM.breath_t.values
for o3, d in [("(a) 300 um", 300), ("(b) 500 um", 500)]:
    a, n, f, f0, p = fisher(PM, near_prebotc(PM, d), B, PM, B)
    print(f"near preBotC {o3}: breathing-tuned {a} of {n} ({100 * f:.1f}%) against {100 * f0:.1f}% of P+MY units; Fisher p = {p:.2g}")
a, n, f, f0, p = fisher(PM, pv_irn(PM), B, PM, B)
print(f"posterior ventral IRN: breathing-tuned {a} of {n} ({100 * f:.1f}%) against {100 * f0:.1f}%; Fisher p = {p:.2g}")
for o, v in [(2, "a"), (5, "a"), (4, "b")]:
    Bv = tuned(PM, "br", o, v)
    print(f"  other tuning reading order {o}, V3 ({v}):", [f"{fisher(PM, m, Bv, PM, Bv)[2]:.3f} (p {fisher(PM, m, Bv, PM, Bv)[4]:.1g})"
          for m in (near_prebotc(PM, 300), near_prebotc(PM, 500), pv_irn(PM))], f"base {Bv.mean():.3f}")
''', ["claim:fig2f-breathing-units-location"])

code(r'''
L = PM.lick_t.values
for reg in ["XII", "V", "IRN"]:
    a, n, f, f0, p = fisher(PM, PM[f"in_{reg}"].values, L, PM, L)
    print(f"{reg}: licking-tuned {a} of {n} ({100 * f:.1f}%) against {100 * f0:.1f}% of P+MY units; Fisher p = {p:.2g}")
pons = Q[Q.in_P]
print(f"pons: licking-tuned {int(pons.lick_t.sum())} of {len(pons)} ({100 * pons.lick_t.mean():.1f}%)")
for o, v in [(2, "a"), (5, "a"), (4, "b")]:
    Lv = tuned(PM, "jaw", o, v)
    print(f"  order {o}, V3 ({v}):", {reg: f"{fisher(PM, PM[f'in_{reg}'].values, Lv, PM, Lv)[2]:.3f} (p {fisher(PM, PM[f'in_{reg}'].values, Lv, PM, Lv)[4]:.1g})"
          for reg in ["XII", "V", "IRN"]}, f"base {Lv.mean():.3f}; pons {tuned(pons, 'jaw', o, v).mean():.3f}")
''', ["claim:fig2g-licking-units-location"])

code(r'''
QS = Q[Q.session.isin(ses_sw).values]
SWM = swallow_mod(QS, "a")
res_h = {}
for d in (300, 500):
    regs = {"V": QS.in_V.values, "IC": QS.in_IC.values, "NLL": QS.in_NLL.values,
            "lateral to NTS": lateral_nts(QS, d), "above AMB": above_amb(QS, d)}
    out = {}
    for k_, m in regs.items():
        a, n, f, f0, p = fisher(QS, m, SWM, QS, SWM)
        out[k_] = (a, n, round(100 * f, 1), round(100 * f0, 1), p)
        print(f"{d} um, {k_}: swallow-modulated {a} of {n} ({100 * f:.1f}%) against {100 * f0:.1f}% of all units of these sessions; p = {p:.2g}")
    res_h[d] = sum(v[4] < 0.05 for v in out.values())
print("regions with a significant excess (of 5):", res_h)
''', ["claim:fig2h-swallow-units-location"])

code(r'''
sw_units = QS[SWM]
lead = sw_units[(sw_units.in_V | sw_units.in_IRN).values].peak_t
follow = sw_units[(sw_units.in_IC | sw_units.in_NLL).values].peak_t
mw = stats.mannwhitneyu(lead, follow, alternative="two-sided") if len(lead) and len(follow) else None
print(f"V and IRN: n = {len(lead)}, median peak time {1000 * lead.median():.0f} ms; IC and NLL: n = {len(follow)}, median "
      f"{1000 * follow.median():.0f} ms; Mann-Whitney p = {mw.pvalue if mw else float('nan'):.2g}")
''', ["claim:ed6e-swallow-latencies"])

md(r'''
## ed8bc-prebotc-inspiration-phase and ed8e-licking-units-protrusion
''')

code(r'''
ip = {r["session"]: r["insp_phase"] for r in res}
for o in (4, 2, 5):
    for v in "ab":
        sel = Q[(Q[f"br{o}_mi"] > 0.9).values & (Q[f"br{o}_p_{v}_s0"] < 0.001).values]
        for d in (300, 500):
            s_ = sel[near_prebotc(sel, d)]
            rel = np.array([(p - ip[s][o]) % (2 * np.pi) for p, s in zip(s_[f"br{o}_pref"], s_.session)])
            if len(rel) == 0:
                print(f"order {o}, V3 ({v}), {d} um: no units"); continue
            insp_half = np.mean(rel < np.pi)
            R = np.abs(np.mean(np.exp(1j * rel))); n = len(rel)
            pr = np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - (R * n) ** 2)) - (1 + 2 * n))  # Rayleigh (Zar)
            print(f"order {o}, V3 ({v}), {d} um: {n} units, {100 * insp_half:.0f}% prefer the inspiration half; Rayleigh p = {pr:.2g}")
''', ["claim:ed8bc-prebotc-inspiration-phase"])

code(r'''
def circ_median(a):
    a = np.asarray(a)
    d = np.abs(np.angle(np.exp(1j * (a[:, None] - a[None, :])))).sum(1)
    return a[np.argmin(d)]
pp = {}
for r in res:
    pp[r["session"]] = {o: (circ_median(v[:2000]) if len(v) else np.nan) for o, v in r["protrusion_phase"].items()}
for o in (4, 2, 5):
    for v in "ab":
        sel = Q[(Q[f"jaw{o}_mi"] > 0.9).values & (Q[f"jaw{o}_p_{v}_s0"] < 0.001).values]
        d = np.array([np.abs(np.angle(np.exp(1j * (p - pp[s][o])))) for p, s in zip(sel[f"jaw{o}_pref"], sel.session)])
        print(f"order {o}, V3 ({v}): {len(d)} licking units (MI > 0.9); within pi/2 of the protrusion phase: "
              f"{np.mean(d < np.pi / 2) * 100:.0f}% (median distance {np.nanmedian(d):.2f} rad)")
print("protrusions per session:", pd.Series([len(r["protrusion_phase"][5]) for r in res]).describe().round(0).to_dict())
''', ["claim:ed8e-licking-units-protrusion"])

md(r'''
## ed4c-licking-map-insensitive-to-sorting
''')

code(r'''
hi = Q[Q.unit_amp > 500]
print("quality units with amplitude > 500 uV:", len(hi), " (amplitude > 150 uV among all units:", int((U.unit_amp > 150).sum()), ")")
reg = Q.groupby("acronym").jaw4_mi.mean()
reg_hi = hi.groupby("acronym").jaw4_mi.agg(["mean", "size"])
reg_hi = reg_hi[(reg_hi["size"] >= 20) & (reg_hi.index != "")]
rho = stats.spearmanr(reg_hi["mean"], reg.loc[reg_hi.index])
print(f"regions with >= 20 such units: {len(reg_hi)}; Spearman rho = {rho.correlation:.2f}, p = {rho.pvalue:.2g}")
for o in (2, 5):
    r2 = stats.spearmanr(hi.groupby("acronym")[f"jaw{o}_mi"].mean().loc[reg_hi.index], Q.groupby("acronym")[f"jaw{o}_mi"].mean().loc[reg_hi.index])
    print(f"  order {o}: rho = {r2.correlation:.2f}, p = {r2.pvalue:.2g}")
''', ["claim:ed4c-licking-map-insensitive-to-sorting"])

md(r'''
## Figure 4: licking and breathing units around each other's rhythm
''')

code(r'''
# simultaneous recordings: sessions with two probes, licking units in the posterior-dorsal
# IRN/PARN on one probe and breathing units near the preBotC on the other
def o1(df, m, which, o=4, v="a"):
    mi = df[f"{m}{o}_mi"]
    p = df[f"{m}{o}_p_{v}_s0"]
    return {"a": (mi > 0.6) & (p < 0.001), "b": (mi > 0.9) & (p < 0.001), "c": mi > 0.9}[which].values
SIM = {}
for w1 in "abc":
    for d in (300, 500):
        recs = []
        for s_, g in Q.groupby("session"):
            if g.probe.nunique() < 2:
                continue
            lick = g[o1(g, "jaw", w1) & pd_irn(g)]
            br = g[o1(g, "br", w1) & near_prebotc(g, d)]
            for pl in lick.probe.unique():
                bb = br[br.probe != pl]
                if len(bb):
                    recs.append(dict(session=s_, subject=g.subject.iloc[0], lick_probe=pl, n_lick=int((lick.probe == pl).sum()),
                                     n_breath=len(bb)))
        SIM[(w1, d)] = pd.DataFrame(recs, columns=["session", "subject", "lick_probe", "n_lick", "n_breath"])
        R = SIM[(w1, d)]
        print(f"O1 ({w1}), O3 {d} um: recordings {R.session.nunique()} in {R.subject.nunique()} mice; licking units per recording "
              f"{R.n_lick.min() if len(R) else '-'}-{R.n_lick.max() if len(R) else '-'}, breathing units "
              f"{R.n_breath.min() if len(R) else '-'}-{R.n_breath.max() if len(R) else '-'}")
''', ["claim:fig4d-simultaneous-recordings"])

code(r'''
def unit_pd(col, mtype, w1, d, o2):
    sel = Q[o1(Q, mtype, w1)]
    if o2 == "b":
        if mtype == "jaw":
            ok = pd_irn(sel) & sel.session.isin(SIM[(w1, d)].session).values
        else:
            ok = near_prebotc(sel, d) & sel.session.isin(SIM[(w1, d)].session).values
        sel = sel[ok]
    return sel[col].dropna()
for col, mtype, name in [("pdl_unit", "jaw", "licking units, peak difference before slow vs fast breath")]:
    print(name)
    for w1 in "abc":
        for o2, d in [("a", 300), ("b", 300), ("b", 500)]:
            x = unit_pd(col, mtype, w1, d, o2)
            t = stats.ttest_1samp(x, 0) if len(x) > 1 else None
            print(f"  O1 ({w1}), O2 ({o2}){' ' + str(d) + ' um' if o2 == 'b' else ''}: n = {len(x)}, mean {1000 * x.mean():.1f} ms, "
                  f"p = {t.pvalue if t else float('nan'):.2g}")
    x = Q[o1(Q, "jaw", "a")].pdl_unit_extreme.dropna()
    print(f"  variant, the 40 fastest and 40 slowest cycles, O1 (a), O2 (a): n = {len(x)}, mean {1000 * x.mean():.1f} ms, "
          f"p = {stats.ttest_1samp(x, 0).pvalue:.2g}")
''', ["claim:fig4e-licking-units-anticipate-breath"])

code(r'''
print("breathing units, peak difference before slow vs fast lick")
for w1 in "abc":
    for o2, d in [("a", 300), ("b", 300), ("b", 500)]:
        x = unit_pd("pdb_unit", "br", w1, d, o2)
        t = stats.ttest_1samp(x, 0) if len(x) > 1 else None
        print(f"  O1 ({w1}), O2 ({o2}){' ' + str(d) + ' um' if o2 == 'b' else ''}: n = {len(x)}, mean {1000 * x.mean():.1f} ms, "
              f"p = {t.pvalue if t else float('nan'):.2g}")
''', ["claim:fig4f-breathing-units-anticipate-lick"])
PYEOF
cd $TMPDIR && . dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times,sanity" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | sed -n '/cell 34/,$p' | head -150
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^''', \["sanity"\])\n\nmd(r.\x27\x27\n### Finding: the spike/XX/' cells.py && python - <<'EOF'
s=open('cells.py').read()
s=s.replace('''print("sessions where the true pairing gives the higher mean MI:", (CHK.mi_true > CHK.mi_shift).sum(), "of", len(CHK))
\'\'\', ["sanity"])''','''print("sessions where the true pairing gives the higher mean MI:", (CHK.mi_true > CHK.mi_shift).sum(), "of", len(CHK))
\'\'\', ["sanity", "clock"])''')
open('cells.py','w').write(s)
EOF
grep -n '"clock"' cells.py; . dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times,clock" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | sed -n '/cell 34/,$p' | head -150
```

```
Exit code 2
/bin/bash: eval: line 1: syntax error near unexpected token `)'
/bin/bash: eval: line 1: `cd $TMPDIR && sed -i 's/^''', \["sanity"\])\n\nmd(r.\x27\x27\n### Finding: the spike/XX/' cells.py && python - <<'EOF''
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
s=s.replace('''print("sessions where the true pairing gives the higher mean MI:", (CHK.mi_true > CHK.mi_shift).sum(), "of", len(CHK))
\'\'\', ["sanity"])''','''print("sessions where the true pairing gives the higher mean MI:", (CHK.mi_true > CHK.mi_shift).sum(), "of", len(CHK))
\'\'\', ["sanity", "clock"])''')
open('cells.py','w').write(s)
EOF
grep -n '"clock"' cells.py; . dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times,clock" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | sed -n '/cell 34/,$p' | head -150
```

```
159:''', ["sanity", "clock"])
----- cell 34 ['claim:ed1bc-licks-pause-at-swallows']
sessions with >= 20 swallows: 90; lick probability per 3.4 ms bin, 0-100 ms after onset: swallows 0.0308, expirations 0.0212; lower after swallows in 4 sessions; Wilcoxon p = 4e-16
tongue onsets per event in 20 ms bins from -300 ms (swallows): [0.188 0.142 0.083 0.053 0.041 0.052 0.088 0.222 0.276 0.142 0.068 0.032
 0.02  0.03  0.026 0.079 0.316 0.275 0.151 0.075 0.043 0.042 0.063 0.126
 0.209 0.191 0.129 0.081 0.064 0.058]
tongue onsets per event in 20 ms bins from -300 ms (expirations): [0.118 0.122 0.128 0.139 0.145 0.14  0.109 0.127 0.126 0.122 0.12  0.128
 0.134 0.128 0.122 0.108 0.136 0.124 0.116 0.131 0.135 0.126 0.122 0.102
 0.122 0.119 0.121 0.124 0.123 0.119]
by mouse, sessions lower after swallows / sessions: {'DL004': {'sum': 1, 'count': 3}, 'DL005': {'sum': 0, 'count': 3}, 'DL006': {'sum': 0, 'count': 4}, 'DL007': {'sum': 0, 'count': 4}, 'DL008': {'sum': 0, 'count': 1}, 'DL009': {'sum': 0, 'count': 4}, 'DL010': {'sum': 0, 'count': 3}, 'DL011': {'sum': 1, 'count': 4}, 'DL012': {'sum': 0, 'count': 4}, 'DL014': {'sum': 0, 'count': 1}, 'DL015': {'sum': 0, 'count': 3}, 'DL016': {'sum': 0, 'count': 5}, 'DL017': {'sum': 0, 'count': 8}, 'DL018': {'sum': 0, 'count': 5}, 'DL019': {'sum': 0, 'count': 2}, 'DL020': {'sum': 0, 'count': 4}, 'DL021': {'sum': 2, 'count': 5}, 'DL022': {'sum': 0, 'count': 3}, 'DL024': {'sum': 0, 'count': 7}, 'DL025': {'sum': 0, 'count': 7}, 'DL026': {'sum': 0, 'count': 8}, 'DL027': {'sum': 0, 'count': 2}}
----- cell 36 []
swallow events: 6635  with the lick criteria: 5779  with the breath criteria: 6286  sessions contributing: 151
----- cell 37 ['claim:fig1k-rhythms-follow-swallow-at-fixed-latency']
licks, O5 (a): median latency to first lick after swallow, top third 54.4 ms, bottom third 37.4 ms (difference 17.0); median cycle -1 top 180.2, bottom 153.0 (difference 27.2); latency difference smaller: True
licks, O5 (b): median latency to first lick after s
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, pandas as pd, numpy as np
res=pickle.load(open('all.pkl','rb'))
U=pd.concat([r['units'] for r in res], ignore_index=True)
a=U[U.region.str.lower().str.contains('ambiguus')]
print(len(a), a.region.value_counts().to_dict())
print(a.ccf_ap.describe().round(0).to_dict(), a.ccf_dv.describe().round(0).to_dict(), (a.ccf_ml-5700).abs().describe().round(0).to_dict())
EOF
```

```
63 {'Nucleus ambiguus, ventral division': 42, 'Nucleus ambiguus, dorsal division': 21}
{'count': 63.0, 'mean': 11954.0, 'std': 342.0, 'min': 11460.0, '25%': 11540.0, '50%': 12120.0, '75%': 12240.0, 'max': 12420.0} {'count': 63.0, 'mean': 6637.0, 'std': 78.0, 'min': 6480.0, '25%': 6570.0, '50%': 6660.0, '75%': 6700.0, 'max': 6760.0} {'count': 63.0, 'mean': 1376.0, 'std': 45.0, 'min': 1320.0, '25%': 1360.0, '50%': 1360.0, '75%': 1380.0, 'max': 1500.0}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
s=s.replace('''amb = Q[Q.in_AMB]
irn = Q[Q.in_IRN]
nts = Q[Q.in_NTS]''','''# extents from every unit the files label as the structure (all units, not only quality units:
# 63 AMB units against 5 quality ones), an assumption: the claims file says "AMB's extent"
amb = U[U.in_AMB]
irn = U[U.in_IRN]
nts = U[U.in_NTS]''')
s=s.replace('''Region readings of O3, from the positions of the units the files label as each structure:''','''Region readings of O3, from the positions of all units (of any quality) the files label as each structure:''')
open('cells.py','w').write(s)
EOF
cat >> /tmp/claude-1001/cells.py <<'PYEOF'

code(r'''
# cross-correlograms of the pass: every unit with breathing MI > 0.6 on one probe against every
# quality unit on the other probe; 5 and 10 ms bins, +-250 ms, 50 trial shifts (O6)
XC = []
for r in res:
    for x in r["xcorr"]:
        XC.append(dict(session=r["session"], **x))
XC = pd.DataFrame(XC)
key = Q.set_index(["session", "probe", "row"])
def unit_rows(probe_col, row_col):
    return pd.MultiIndex.from_arrays([XC.session, XC[probe_col], XC[row_col]])
B_ = key.reindex(unit_rows("breath_probe", "breath_row"))
O_ = key.reindex(unit_rows("other_probe", "other_row"))
from scipy.stats import norm
def judge(row, bonf):
    lags = row.lags
    w = np.abs(lags) <= 0.1
    if bonf:
        z = norm.ppf(1 - 0.025 / w.sum())
        lo, hi = row.sh_mean - z * row.sh_sd, row.sh_mean + z * row.sh_sd
    else:
        lo, hi = row.sh_lo, row.sh_hi
    out = (row.meas < lo) | (row.meas > hi)
    sig = bool(np.any(out & w))
    ex = np.where(w, row.meas - row.sh_mean, 0)
    k = int(np.argmax(np.abs(ex)))
    return sig, np.sign(ex[k]), lags[k]
for bonf in (False, True):
    j = XC.apply(lambda r_: judge(r_, bonf), axis=1)
    XC[f"sig_{int(bonf)}"] = [a for a, _, _ in j]
    XC[f"sign_{int(bonf)}"] = [b for _, b, _ in j]
    XC[f"lag_{int(bonf)}"] = [c for _, _, c in j]
print("pairs in the pass:", len(XC) // 2, "per bin width; sessions:", XC.session.nunique())

def pairs(w1, d, width):
    m = XC.width == width
    b_ok = o1(B_, "br", w1) & near_prebotc(B_, d)
    l_ok = o1(O_, "jaw", w1) & pd_irn(O_)
    return XC[m & b_ok & l_ok], XC[m & b_ok & ~o1(O_, "jaw", w1)], XC[m & b_ok & ~pd_irn(O_)], b_ok
''')

code(r'''
rows = []
for w1 in "abc":
    for d in (300, 500):
        for width in (0.005, 0.010):
            for bonf in (0, 1):
                P, _, _, _ = pairs(w1, d, width)
                sig = P[f"sig_{bonf}"]
                rows.append(dict(O1=w1, O3=d, bin_ms=int(width * 1000), bonferroni=bool(bonf), pairs=len(P), significant=int(sig.sum()),
                                 positive=int((sig & (P[f"sign_{bonf}"] > 0)).sum()), anti=int((sig & (P[f"sign_{bonf}"] < 0)).sum())))
G = pd.DataFrame(rows)
print(G.to_string())
''', ["claim:fig4g-licking-breathing-pairs-correlated"])

code(r'''
rows = []
for w1 in "abc":
    for d in (300, 500):
        for width in (0.005, 0.010):
            for bonf in (0, 1):
                P, _, _, _ = pairs(w1, d, width)
                P = P[P[f"sig_{bonf}"]]
                lag = P[f"lag_{bonf}"]
                rows.append(dict(O1=w1, O3=d, bin_ms=int(width * 1000), bonferroni=bool(bonf), significant=len(P),
                                 breathing_lags=int((lag > 0).sum()), licking_lags=int((lag < 0).sum()), zero=int((lag == 0).sum())))
print(pd.DataFrame(rows).to_string())
''', ["claim:fig4g-symmetric-lags"])

code(r'''
rows = []
for w1 in "abc":
    for d in (300, 500):
        for width in (0.005, 0.010):
            for bonf in (0, 1):
                P, NA, NB, _ = pairs(w1, d, width)
                for rd, N in [("(a) not licking-tuned", NA), ("(b) outside pd-IRN/PARN", NB)]:
                    N = N[N.session.isin(P.session)]
                    tab = [[int(P[f"sig_{bonf}"].sum()), int((~P[f"sig_{bonf}"]).sum())],
                           [int(N[f"sig_{bonf}"].sum()), int((~N[f"sig_{bonf}"]).sum())]]
                    p0 = stats.chi2_contingency(tab, correction=False)[1] if min(map(sum, tab)) > 0 else np.nan
                    p1 = stats.chi2_contingency(tab, correction=True)[1] if min(map(sum, tab)) > 0 else np.nan
                    rows.append(dict(O1=w1, O3=d, bin_ms=int(width * 1000), bonf=bool(bonf), reading=rd, osc_pairs=sum(tab[0]),
                                     osc_sig=tab[0][0], other_pairs=sum(tab[1]), other_sig=tab[1][0], p=p0, p_yates=p1))
print(pd.DataFrame(rows).to_string())
''', ["claim:fig4h-fewer-correlations-outside-oscillator"])
PYEOF
cd $TMPDIR && . dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times,clock" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | sed -n '/cell 47/,$p' | head -150
```

```
----- cell 47 []
AMB units: 63  AP 11460.0 12420.0  DV 6480.0 6760.0  |ML| 1320.0 1500.0
IRN units: 19221  AP midpoint 11790.0  DV midpoint 6130.0 ; NTS units: 4325
----- cell 48 ['claim:fig2f-breathing-units-location']
near preBotC (a) 300 um: breathing-tuned 3 of 13 (23.1%) against 6.5% of P+MY units; Fisher p = 0.048
near preBotC (b) 500 um: breathing-tuned 3 of 13 (23.1%) against 6.5% of P+MY units; Fisher p = 0.048
posterior ventral IRN: breathing-tuned 85 of 469 (18.1%) against 6.5%; Fisher p = 7.7e-17
  other tuning reading order 2, V3 (a): ['0.154 (p 0.2)', '0.154 (p 0.2)', '0.190 (p 5e-18)'] base 0.067
  other tuning reading order 5, V3 (a): ['0.231 (p 0.05)', '0.231 (p 0.05)', '0.181 (p 1e-16)'] base 0.065
  other tuning reading order 4, V3 (b): ['0.154 (p 0.2)', '0.154 (p 0.2)', '0.181 (p 8e-19)'] base 0.060
----- cell 49 ['claim:fig2g-licking-units-location']
XII: licking-tuned 72 of 166 (43.4%) against 25.3% of P+MY units; Fisher p = 3.7e-07
V: licking-tuned 118 of 224 (52.7%) against 25.3% of P+MY units; Fisher p = 4.5e-18
IRN: licking-tuned 711 of 1803 (39.4%) against 25.3% of P+MY units; Fisher p = 3e-34
pons: licking-tuned 492 of 2542 (19.4%)
  order 2, V3 (a): {'XII': '0.452 (p 7e-08)', 'V': '0.518 (p 2e-16)', 'IRN': '0.405 (p 1e-36)'} base 0.258; pons 0.196
  order 5, V3 (a): {'XII': '0.434 (p 3e-07)', 'V': '0.527 (p 3e-18)', 'IRN': '0.393 (p 2e-34)'} base 0.251; pons 0.194
  order 4, V3 (b): {'XII': '0.434 (p 2e-07)', 'V': '0.522 (p 4e-18)', 'IRN': '0.393 (p 1e-35)'} base 0.248; pons 0.186
----- cell 50 ['claim:fig2h-swallow-units-location']
300 um, V: swallow-modulated 5 of 189 (2.6%) against 3.0% of all units of these sessions; p = 0.67
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
s=s.replace('''                    p0 = stats.chi2_contingency(tab, correction=False)[1] if min(map(sum, tab)) > 0 else np.nan
                    p1 = stats.chi2_contingency(tab, correction=True)[1] if min(map(sum, tab)) > 0 else np.nan''','''                    def chi(c):
                        try:
                            return stats.chi2_contingency(tab, correction=c)[1]
                        except ValueError:  # a column of the table is empty (no pair, or all significant)
                            return np.nan
                    p0, p1 = chi(False), chi(True)''')
open('cells.py','w').write(s)
EOF
. dev/bin/activate && python devrun.py "finding-spike-index,finding-histology-length,finding-trial-times,clock" 2>&1 | grep -v "fitting error" | grep -v "^\[\|Warn" | sed -n '/cell 64/,$p' | head -60; date -u
```

```
----- cell 64 ['claim:fig4h-fewer-correlations-outside-oscillator']
   O1   O3  bin_ms   bonf                  reading  osc_pairs  osc_sig  other_pairs  other_sig         p   p_yates
0   a  300       5  False    (a) not licking-tuned         18       18          158        158       NaN       NaN
1   a  300       5  False  (b) outside pd-IRN/PARN         18       18          174        174       NaN       NaN
2   a  300       5   True    (a) not licking-tuned         18       16          158        119  0.196813  0.319039
3   a  300       5   True  (b) outside pd-IRN/PARN         18       16          174        135  0.265304  0.416874
4   a  300      10  False    (a) not licking-tuned         18       18          158        153  0.443863  0.986424
5   a  300      10  False  (b) outside pd-IRN/PARN         18       18          174        169  0.466157  1.000000
6   a  300      10   True    (a) not licking-tuned         18       16          158        125  0.324895  0.501059
7   a  300      10   True  (b) outside pd-IRN/PARN         18       16          174        142  0.441178  0.655663
8   a  500       5  False    (a) not licking-tuned         18       18          158        158       NaN       NaN
9   a  500       5  False  (b) outside pd-IRN/PARN         18       18          174        174       NaN       NaN
10  a  500       5   True    (a) not licking-tuned         18       16          158        119  0.196813  0.319039
11  a  500       5   True  (b) outside pd-IRN/PARN         18       16          174        135  0.265304  0.416874
12  a  500      10  False    (a) not licking-tuned         18       18          158        153  0.443863  0.986424
13  a  500      10  False  (b) outside pd-IRN/PARN         18       18          174        169  0.466157  1.000000
14  a  500      10   True    (a) not licking-tuned         18       16          158        125  0.324895  0.501059
15  a  500      10   True  (b) outside pd-IRN/PARN         18       16          174        1
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
import re
a=s.index("md(r'''\n**Result: reproduced.** Every input")
b=s.index("md(r'''\n## units-count")
s=s[:a]+s[b:]
a=s.index("md(r'''\n**Result: partially reproduced.** Units total")
b=s.index("md(r'''\n## region-spike-rates")
s=s[:a]+s[b:]
open('cells.py','w').write(s)
print(s.count('**Result'))
EOF
```

```
0
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat\nexec(open(\"/tmp/claude-1001/cells.py\").read())\n\nHEADER = r'''\n# Reproducing Kaku, Liu et al. (2025), \"A brainstem map of orofacial rhythms\", from dandiset 001619\n\n- Paper: Kaku H, Liu LD, Gao R, et al., \"A brainstem map of orofacial rhythms\", bioRxiv,\n  doi:10.1101/2025.01.27.635041. The claims file (claims/kaku-2025.yaml) was written from the\n  preprint, version 1 (January 27, 2025), with its Extended Data legends, and from the paper's\n  code, github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe.\n- Dataset: DANDI:001619, version **0.251027.1953**, the version this attempt was asked to use\n  (it is also the dandiset's only published version; doi:10.48324/dandi.001619/0.251027.1953).\n  335 NWB files, one per probe insertion, 173 sessions of 31 mice; files are streamed, not\n  downloaded.\n- Method: the paper's own analysis code (process_mat.py) is ported to the NWB layout in\n  `kaku.py`; each function there says what it ports and where any other choice comes from.\n- Outside data: only the Allen CCF 2017 structure tree (cortex-lab/allenCCF at commit\n  e5a57fe), used to group the region names the files give into their parent structures.\n\nThe claims that need the cued licking task, photostimulation, rats, raw video, fibre\nplacements or outside anatomy are blocked: the files hold the multi-directional licking task\nonly, with no trial types, cues or stimulation markers.\n\n| claim | here |\n|---|---|\n| code-dataset-link | tested |\n| fig1d-lick-breath-frequencies | tested |\n| fig1f-inspiration-between-licks | tested |\n| fig1g-lick-delayed-before-slow-breath | tested |\n| fig1f-licking-mode-switch | tested |\n| fig1i-breath-delayed-before-slow-lick | tested |\n| ed1-unidirectional-models-fail | blocked (not run in the time of this run) |\n| ed2-rats-similar | blocked (rat data not in the dandiset) |\n| ed1bc-licks-pause-at-swallows | tested |\n| fig1k-rhythms-follow-swallow-at-fixed-latency | tested |\n| fig1l-lick-interval-preserved, fig1l-lick-cycle-prolonged | tested |\n| fig1n-breath-interval-preserved, fig1n-breath-cycle-prolonged | tested |\n| units-count, region-spike-rates | tested |\n| fig2-licking-breathing-tuned-counts, fig2-swallow-modulated-counts | tested |\n| fig2f, fig2g, fig2h (locations), ed6e-swallow-latencies | tested |\n| ed7-glm-separate-clusters | blocked (not run in the time of this run) |\n| ed7g-cae-better-than-features, ed7h-prebotc-exception | blocked (raw videos not in the dandiset) |\n| ed8bc-prebotc-inspiration-phase, ed8e-licking-units-protrusion | tested |\n| ed8i-ipsilateral-lick-selectivity | blocked (lick direction not recorded) |\n| ed4c-licking-map-insensitive-to-sorting | tested |\n| fig3a, fig3b (premotor regions) | blocked (outside anatomy without an identifier) |\n| fig3ce, fig3dfh, ed10 (photostimulation) | blocked (not in the dandiset) |\n| fig4b, fig4c, ed11b (ALM photostimulation) | blocked (not in the dandiset) |\n| fig4e, fig4f, fig4d, fig4g (two claims), fig4h | tested |\n| ed12c-correlation-without-licking | blocked (no Go cue times) |\n| fig5b, fig5c, fig5e, fig5f (cued task) | blocked (not in the dandiset) |\n'''\n\nRESULTS = {\n\"claim:code-dataset-link\": r'''\n**Result: reproduced.** Every input process_mat.py reads is in the files, and 20,109 units\npass the code's quality filter, 0.9% under 20,300 (16,957 with the drift metric as well, 16.5%\nunder). The code's inputs can be built only by reading the spike index as start offsets (finding\nabove).\n''',\n\"claim:units-count\": r'''\n**Result: partially reproduced.** 20,109 units (expected 20,300 +- 2,030), 60.0 +- 32.9 per\nprobe file (expected 60) and 31 mice match. The cerebellum (3,997), pons (2,542) and medulla\n(8,936) counts are under their tolerances (5,700, 3,700, 10,900), with 4,634 quality units in\nfibre tracts, the midbrain or without a label; the files hold 335 probe insertions where the\npaper reports 339.\n''',\n\"claim:region-spike-rates\": r'''\n**Result: partially reproduced.** By avg_firing_rate, the cerebellum (21.3 +- 28.8 spikes/s)\nand the medulla without VNC (10.9 +- 14.5) are within tolerance; the vestibular nuclei fire at\n27.3 +- 28.8, outside 38 +- 3.8, under both rate readings. Both faster groups still fire faster\nthan the medulla.\n''',\n\"claim:fig1d-lick-breath-frequencies\": r'''\n**Result: partially reproduced.** Within lick bouts (reading b), licking is 6.07 Hz (95% range\n3.77-8.40) and breathing 4.19 Hz, both means within tolerance, but the breathing range\n(2.41-6.39 Hz) is outside both bounds. Within whole trials (reading a), breathing matches all\nthree values (3.89 Hz, 2.10-6.68) but licking does not (26.96 Hz), because brief tongue\ndetections between licks are counted as onsets.\n''',\n\"claim:fig1f-inspiration-between-licks\": r'''\n**Result: not reproduced.** 26.4% of inspiration onsets inside lick bouts fall within a tongue\nprotrusion (per session median 25.5%, no session at 0%), against the criterion's 5%. The\nlatency from the last lick to the next inspiration has a median of 133, 92 and 82 ms for 1, 2\nand 3 licks per cycle.\n''',\n\"claim:fig1g-lick-delayed-before-slow-breath\": r'''\n**Result: partially reproduced.** Over the 71 sessions with enough two-lick cycles, the second\nlick peaks 22.0 ms later before slow breaths (t = 3.68, p = 0.00045). By mouse (20 mice), the\nmean is 13.6 ms with p = 0.18, and 4 mice have a non-positive mean.\n''',\n\"claim:fig1f-licking-mode-switch\": r'''\n**Result: not reproduced.** The median inter-breath interval rises strictly from 1 to 3 (or 4)\nlicks per cycle in 116 of 117 sessions, as stated. The latency from the last lick to the next\ninspiration is not fixed: medians of 132.6, 91.8, 81.6 and 108.8 ms for 1 to 4 licks, a spread\nof 62%, against the criterion's 20%.\n''',\n\"claim:fig1i-breath-delayed-before-slow-lick\": r'''\n**Result: reproduced.** Over 86 sessions, the inspiration peak comes 10.5 ms later after slow\nlicks (t = 6.79, p = 1.5e-09); by mouse, 9.6 ms (n = 23, p = 0.0012).\n''',\n\"claim:ed1bc-licks-pause-at-swallows\": r'''\n**Result: not reproduced.** In the 0-100 ms after swallow onset the lick probability is\nhigher than after expirations (0.0308 against 0.0212 per bin), lower in only 4 of 90 sessions.\nThe pooled histogram shows a pause in licking from about 100 ms before swallow onset to the\nonset, and licks resuming in the 20-60 ms after it.\n''',\n\"claim:fig1k-rhythms-follow-swallow-at-fixed-latency\": r'''\n**Result: reproduced.** Under both rankings, the latency from swallow onset to the next lick\n(breath) differs less between the top and bottom thirds than cycle -1 does: licks 17.0 against\n27.2 ms (a) and 37.4 ms (b); breaths 37.4 against 95.2 ms (a), 23.8 against 122.4 ms (b).\n''',\n\"claim:fig1l-lick-interval-preserved\": r'''\n**Result: not reproduced.** Under the code's selection (O5 a, 1,926 events) Delta(1,-1) is\n+120.5 ms, t = 11.9, p < 1e-4; the paper's test finds the change it reports absent. The other\nreadings give 86.3 (b), 51.6 (c) and 90.7 ms (d), all p < 1e-4.\n''',\n\"claim:fig1l-lick-cycle-prolonged\": r'''\n**Result: reproduced.** Under O5 (a), Delta(0,-1) is 33.5 ms (expected 33.3 +- 3.3), t = 36.2,\np < 1e-4. Readings (b) 4.1 ms and (c) 11.0 ms are significant but far from 33.3 ms, as the\nclaims file anticipates for a selection on cycle 0; (d) gives 39.1 ms.\n''',\n\"claim:fig1n-breath-interval-preserved\": r'''\n**Result: reproduced.** Under O5 (a), Delta(1,-1) for breaths is -1.9 ms, t = -1.16,\np = 0.24 (2,095 events). Readings (b) and (d) find a difference (p < 1e-4 and p = 0.007), (c)\ndoes not (p = 0.31).\n''',\n\"claim:fig1n-breath-cycle-prolonged\": r'''\n**Result: reproduced.** Under O5 (a), Delta(0,-1) for breaths is 48.0 ms (expected 48.0 +-\n4.8), t = 29.3, p < 1e-4; (c) 40.5 ms and (d) 71.0 ms are significant, (b) 1.3 ms is not.\n''',\n\"claim:fig2-licking-breathing-tuned-counts\": r'''\n**Result: partially reproduced.** Under V2 (a) with V3 (a), 3,521 licking, 1,007 breathing and\n179 both-tuned units, all three within tolerance (including the 179); the code's own choices\ngive 3,495, 1,010 and 173. Under V3 (b), breathing counts are 851 to 865, outside 1,015 +- 102,\nand under V2 (b) with V3 (a) the both count is 204, outside 182 +- 18. Both-tuned units are 4.3\nto 5.7% of licking units and 17.0 to 19.5% of breathing units under every reading.\n''',\n\"claim:fig2-swallow-modulated-counts\": r'''\n**Result: not reproduced.** 18,494 quality units are in sessions with a swallow (expected\n18,485), but swallow-only units are 281 (i) or 335 (ii) against 427, licking-and-swallowing 216\nagainst 175, and breathing-and-swallowing 87 against 55 (V4 a); V4 (b) gives 207, 126 and 84.\n''',\n\"claim:fig2f-breathing-units-location\": r'''\n**Result: blocked (methods underspecified).** In the posterior ventral IRN 85 of 469 units\n(18.1%) are breathing-tuned against 6.5% of pons and medulla units (p = 7.7e-17), under every\nreading. Near the preBotzinger complex there are 13 quality units under both distances, of\nwhich 3 are breathing-tuned (p = 0.048 with butter(4) and the code's order 5, p = 0.2 with\nbutter(2) or V3 (b)). The tuning readings give different outcomes.\n''',\n\"claim:fig2g-licking-units-location\": r'''\n**Result: reproduced.** Licking-tuned fractions are 43.4% in XII, 52.7% in V and 39.4% in IRN\nagainst 25.3% of pons and medulla units (p from 4e-7 to 3e-34), and 19.4% of pons units are\nlicking-tuned, under every tuning reading.\n''',\n\"claim:fig2h-swallow-units-location\": r'''\n**Result: not reproduced.** Swallow-modulated units are over-represented in IC (11.3%) and\nNLL (11.4%) against 3.0% (p < 1e-5), but not in V (2.6%), lateral to NTS (1.6% and 1.4%) or\nabove AMB (5.5%, p = 0.23; 3.9%, p = 0.40): 2 of 5 regions at both distances.\n''',\n\"claim:ed6e-swallow-latencies\": r'''\n**Result: reproduced.** The swallow PSTH peak of swallow-modulated units in V and IRN has a\nmedian of -1 ms (n = 107) and in IC and NLL +18 ms (n = 53); Mann-Whitney p = 1.1e-05.\n''',\n\"claim:ed8bc-prebotc-inspiration-phase\": r'''\n**Result: blocked (too few units).** Only 2 breathing units with MI > 0.9 lie near the\npreBotzinger complex under either distance; both prefer the inspiration half-cycle, Rayleigh\np = 0.14.\n''',\n\"claim:ed8e-licking-units-protrusion\": r'''\n**Result: reproduced.** 71% of the 910 licking units with MI > 0.9 (70-71% under every\nreading) prefer a jaw phase within pi/2 of their session's protrusion phase.\n''',\n\"claim:ed4c-licking-map-insensitive-to-sorting\": r'''\n**Result: reproduced.** 2,366 quality units have amplitude > 500 uV (expected 2,223 +- 222);\nover the 30 regions with at least 20 of them, their mean licking MI correlates with that of\nall units (Spearman rho = 0.93, p = 4.3e-14). The files hold 145,163 units with amplitude >\n150 uV, against the paper's 19,000.\n''',\n\"claim:fig4d-simultaneous-recordings\": r'''\n**Result: not reproduced.** Recordings with licking units in the posterior-dorsal IRN/PARN on\none probe and breathing units near the preBotzinger complex on the other number 2 (in 2 mice)\nunder O1 (a) and 1 under O1 (b) and (c), against 43 recordings in 21 mice.\n''',\n\"claim:fig4e-licking-units-anticipate-breath\": r'''\n**Result: reproduced.** The peak difference of licking units is positive and significant under\nevery reading: 58.2 ms over 1,132 units (O1 a, O2 a, p = 1.5e-121), 52.9 ms over 403 (O1 b or\nc), and on the 2 simultaneous recordings 76.9 ms (13 units, p = 0.0096) and 210 ms (2 units,\np = 0.03).\n''',\n\"claim:fig4f-breathing-units-anticipate-lick\": r'''\n**Result: blocked (methods underspecified).** Over all sessions (O2 a) breathing units show a\npositive peak difference: 33.3 ms over 89 units (p = 9.5e-08) and 32.7 ms over 55 (p =\n2.1e-05). On the simultaneous recordings (O2 b) there is 1 unit, which cannot be tested.\n''',\n\"claim:fig4g-licking-breathing-pairs-correlated\": r'''\n**Result: partially reproduced.** There are 18 pairs under O1 (a) and 4 under (b) and (c),\nagainst 119. Under every reading of O6, more than three quarters are significant (16 to 18 of\n18, 4 of 4) and anticorrelated pairs outnumber positive ones (12 to 14 against 4 to 5).\n''',\n\"claim:fig4g-symmetric-lags\": r'''\n**Result: not reproduced.** Of 16 to 18 significant pairs (O1 a), breathing units lag in 3 to 5\nand licking units in 10 to 13, with 2 at zero; with 10 ms bins breathing lags hold 3 of 18\n(17%), under the quarter the partial criterion asks.\n''',\n\"claim:fig4h-fewer-correlations-outside-oscillator\": r'''\n**Result: not reproduced.** Pairs of breathing units with units outside the licking oscillator\nare significant about as often as oscillator pairs: 119 of 158 against 16 of 18 (5 ms,\nBonferroni, p = 0.20), and with the pointwise interval every pair is significant; no reading\ngives p < 0.0001.\n''',\n}\n\nSUMMARY = r'''\n## Summary\n\n| claim | outcome |\n|---|---|\n| code-dataset-link | reproduced |\n| fig1d-lick-breath-frequencies | partially reproduced |\n| fig1f-inspiration-between-licks | not reproduced |\n| fig1g-lick-delayed-before-slow-breath | partially reproduced |\n| fig1f-licking-mode-switch | not reproduced |\n| fig1i-breath-delayed-before-slow-lick | reproduced |\n| ed1-unidirectional-models-fail | blocked (other: not run in time) |\n| ed2-rats-similar | blocked (data missing) |\n| ed1bc-licks-pause-at-swallows | not reproduced |\n| fig1k-rhythms-follow-swallow-at-fixed-latency | reproduced |\n| fig1l-lick-interval-preserved | not reproduced |\n| fig1l-lick-cycle-prolonged | reproduced |\n| fig1n-breath-interval-preserved | reproduced |\n| fig1n-breath-cycle-prolonged | reproduced |\n| units-count | partially reproduced |\n| region-spike-rates | partially reproduced |\n| fig2-licking-breathing-tuned-counts | partially reproduced |\n| fig2-swallow-modulated-counts | not reproduced |\n| fig2f-breathing-units-location | blocked (methods underspecified) |\n| fig2g-licking-units-location | reproduced |\n| fig2h-swallow-units-location | not reproduced |\n| ed6e-swallow-latencies | reproduced |\n| ed7-glm-separate-clusters | blocked (other: not run in time) |\n| ed7g-cae-better-than-features, ed7h-prebotc-exception | blocked (data missing) |\n| ed8bc-prebotc-inspiration-phase | blocked (other: 2 units) |\n| ed8e-licking-units-protrusion | reproduced |\n| ed8i-ipsilateral-lick-selectivity | blocked (metadata insufficient) |\n| ed4c-licking-map-insensitive-to-sorting | reproduced |\n| fig3a-premotor-regions, fig3b-licking-units-in-premotor-regions | blocked (other) |\n| fig3ce, fig3dfh, ed10, fig4b, fig4c, ed11b | blocked (data missing) |\n| fig4e-licking-units-anticipate-breath | reproduced |\n| fig4f-breathing-units-anticipate-lick | blocked (methods underspecified) |\n| fig4d-simultaneous-recordings | not reproduced |\n| fig4g-licking-breathing-pairs-correlated | partially reproduced |\n| fig4g-symmetric-lags | not reproduced |\n| ed12c-correlation-without-licking | blocked (data missing) |\n| fig4h-fewer-correlations-outside-oscillator | not reproduced |\n| fig5b, fig5c, fig5e, fig5f | blocked (data missing) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The paper's code is followed, ported to the NWB\nlayout. The significance of phase tuning uses multinomial resamples fitted on a grid (the\ncode's curve_fit is kept for the MI itself); region extents (AMB, IRN, NTS) come from the units\nthe files label, not from the atlas volume; the cross-correlation method is the claims file's\nreconstruction; and the 3D-protrusion frame of ed8e is taken from the bottom-view tongue\nposition.\n\n**What was found about the dataset.** (1) The spike index of the Units table holds start\noffsets, so a standard NWB reader gives every unit the spikes of the unit before it\n(finding-spike-index). (2) In one file the CCF columns of units/histology are 1,129 long for\n1,122 units (finding-histology-length). (3) The trials tables give start and stop times of 0\nfor every trial, so trials cannot be placed in session time (finding-trial-times). (4) The\nfiles hold no trial types, cues, lick directions or photostimulation, so the cued-task and\nstimulation experiments of the paper are absent; the 3D tracking has no description of its\naxes, and the CCF axes are named x, y, z without saying which is which. Both probe files of a\nsession hold the same behaviour (checked), and no airflow trace repeats across sessions.\n'''\n\n\ndef build(path, dev=False):\n    nb = nbformat.v4.new_notebook()\n    nb.cells.append(nbformat.v4.new_markdown_cell(HEADER.strip()))\n    last = {}\n    for i, (kind, tags, src) in enumerate(CELLS):\n        for t in tags:\n            if t.startswith(\"claim:\"):\n                last[t] = i\n    for i, (kind, tags, src) in enumerate(CELLS):\n        if kind == \"markdown\":\n            nb.cells.append(nbformat.v4.new_markdown_cell(src))\n        else:\n            c = nbformat.v4.new_code_cell(src)\n            if tags:\n                c.metadata[\"tags\"] = tags\n            nb.cells.append(c)\n        for t in tags:\n            if t in RESULTS and last[t] == i:\n                nb.cells.append(nbformat.v4.new_markdown_cell(RESULTS[t].strip()))\n    nb.cells.append(nbformat.v4.new_markdown_cell(SUMMARY.strip()))\n    nb.cells.append(nbformat.v4.new_code_cell('print(f\"notebook ran in {(time.time() - T0) / 60:.1f} min\")'))\n    nb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\n    nbformat.write(nb, path)\n\n\nif __name__ == \"__main__\":\n    build(\"entries/kaku-2025/reproduce_kaku_2025.ipynb\")\n    print(len(RESULTS), \"result cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && cat > entry.yaml <<'EOF'
schema_version: 1
name: kaku-2025
type: reproduction
title: A brainstem map of orofacial rhythms (Kaku, Liu et al. 2025)
description: Tests the findings of Kaku, Liu et al. (2025) on dandiset 001619, which holds the
  Neuropixels recordings of the brainstem map in 31 mice performing the multi-directional licking
  task, with airflow, DeepLabCut tracking and CCF positions. It ports the paper's analysis code to
  the NWB files and tests the coordination of licking, breathing and swallowing, the unit counts,
  the phase tuning and swallow modulation of units and their locations, and the licking and
  breathing units around each other's rhythm. The cued licking task, photostimulation, rat and
  video data of the paper are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_kaku_2025.ipynb
  title: Reproducing Kaku, Liu et al. (2025) from dandiset 001619
  runtime_minutes: 40
helpers:
- kaku.py
related:
- id: dandi:001619/0.251027.1953
  relation: uses_data
- id: doi:10.1101/2025.01.27.635041
  relation: reproduces
EOF
printf "h5py\nmatplotlib\nnumpy\npandas\npynwb\nremfile\nrequests\nscipy\n" > requirements.in
cd $TMPDIR && . dev/bin/activate && python build_nb.py && cd  && sed -n 1,80p tools/entry.py | head -80; python tools/entry.py --help 2>&1 | head -20
```

```
29 result cells
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kaku-2025 && cat > README.md <<'EOF'
# Kaku, Liu et al. (2025) on dandiset 001619

Tests the findings of "A brainstem map of orofacial rhythms" (bioRxiv,
doi:10.1101/2025.01.27.635041) on DANDI:001619, version 0.251027.1953, from the claims in
`claims/kaku-2025.yaml`.

- `reproduce_kaku_2025.ipynb`: the data check, one section per tested claim, and a summary.
  It streams all 335 NWB files once (about 30 minutes with 4 processes).
- `kaku.py`: reading the files, and ports of the paper's analysis code
  (github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe, MIT licence): onsets of licks,
  inspirations and swallows, the lick-breath timing measures, phase tuning, swallow
  modulation, and cross-correlograms.

Checks made on the data (notebook, cells tagged `sanity`): file, session, subject and unit
counts; the unit-quality filter; the CCF ranges and region names against the Allen 2017
structure tree; the airflow sampling interval and its trial-relative clock; that the two probe
files of a session hold the same airflow and tracking; that no airflow trace repeats across
sessions; and that spikes and video share the trial clock (licking-phase modulation with the
true and with a shifted trial pairing).

Problems found in the data: the spike index of the Units table holds start offsets, so a
standard NWB reader gives every unit the previous unit's spikes; one file has CCF columns
longer than its unit table; the trials tables give 0 as every start and stop time; and the
files hold no trial types, cues, lick directions or stimulation markers.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
EOF
cd  && python tools/entry.py lock entries/kaku-2025 2>&1 | tail -3 && python tools/entry.py check entries/kaku-2025 2>&1 | tail -15; date -u
```

```
wrote kaku-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Fri Dec 11 12:15:48 UTC 2026
```

**Agent**

Notebook, helper and entry files are written; lock and check pass. Testing the three finding cells before the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python devrun.py "clock" 2>&1 | grep -v "fitting error\|Warn" | awk '/cell (5|6|9|10|11|12|13|14) /,0' | grep -A14 "cell [0-9]* \['\(sanity\|finding\)" | head -90
```

```
----- cell 5 ['sanity']
sessions: 173  subjects: 31
trials per session: 113 to 359  good trials: 112 to 359  total good trials: 54569
trial durations (s): 5.7368 to 15.738
airflow sample interval (s), first and last trial: [4.e-05] [4.e-05]  first timestamp of the last trial: [0.]
shortest airflow trace per trial (s): 5.898 (analysis uses the first 5.0014 s)
sessions whose two probe files hold the same airflow and tongue traces: 162 of 162
distinct airflow traces across sessions (hash of first 100k samples): 173 of 173
sessions whose trials table has start_time and stop_time all 0: 173 of 173
       good_trials  tongue_onsets  inspirations   bouts  swallows
count        173.0          173.0         173.0   173.0     173.0
mean         315.4         5351.5        5657.8   393.8      38.4
std           56.0         2425.0        1342.7   171.0      44.3
min          112.0          329.0        2200.0    11.0       0.0
25%          281.0         3733.0        4741.0   275.0       3.0
--
----- cell 9 ['finding-spike-index']
sub-DL004/sub-DL004_ses-20210308-20210308-180033-s1-p1_behavior+core.nwb
first index values: [   0 4839 6560 9583]  per-unit spike counts (unit and trial pairs): [4839 1721 3023 5013]
counts match [index[u], index[u+1]): 1.0
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/kaku-2025')
import kaku, numpy as np
a={x['path']:x['asset_id'] for x in kaku.list_assets()}
for p in ['sub-DL007/sub-DL007_ses-20210412-20210412-202840-s4-p2_behavior+core.nwb','sub-DL034/sub-DL034_ses-20220205-20220205-205500-s2-p1_behavior+core.nwb','sub-DL004/sub-DL004_ses-20210308-20210308-180033-s1-p1_behavior+core.nwb']:
    f=kaku.open_nwb(a[p]); ids=f['units/id'][:]; hu=f['units/histology/unit'][:]; n=f['units/histology/ccf_x'].shape[0]
    print(p[-40:], len(ids), ids.max()+1, n, np.array_equal(ids,hu), ids[:8])
    li=f['units/unit_info/electorde_number'][:]; print(' unit_info len', len(li))
EOF
```

```
-20210412-202840-s4-p2_behavior+core.nwb 1122 1155 1129 True [0 1 2 4 6 7 8 9]
 unit_info len 1122
-20220205-205500-s2-p1_behavior+core.nwb 1115 1165 1125 True [0 1 2 3 4 5 6 7]
 unit_info len 1115
-20210308-180033-s1-p1_behavior+core.nwb 518 556 518 True [0 1 2 3 4 5 6 7]
 unit_info len 518
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
old=s[s.index('bad = U.loc[~U.hist_lengths_ok'):s.index("''', [\"finding-histology-length\"])")]
new='''bad = U.loc[~U.hist_lengths_ok.astype(bool), "path"].unique()
print("files whose units/histology position and region columns differ in length from the units table:", len(bad), "of", U.path.nunique())
print("quality units in these files (left without position or region):", int(U[U.path.isin(bad)].qc.sum()), "of", int(U.qc.sum()))
for p in bad[:3]:
    a = [x for x in assets if x["path"] == p][0]
    f = kaku.open_nwb(a["asset_id"])
    ids = f["units/id"][:]
    print(p, {k: f["units/histology/" + k].shape[0] for k in ["ccf_x", "ccf_y", "ccf_z", "unit_region", "unit"]},
          " units:", len(ids), " largest unit id + 1:", ids.max() + 1)
'''
s=s.replace(old,new)
open('cells.py','w').write(s)
EOF
. dev/bin/activate && python build_nb.py && cd  && python tools/entry.py check entries/kaku-2025 | tail -2 && date -u
```

```
29 result cells
0 error(s)
Fri Dec 11 12:18:59 UTC 2026
```

**Agent**

Starting the clean run of the entry (about 35–40 minutes).

**Agent calls Bash**

```bash
date -u && timeout 4200 python tools/entry.py all entries/kaku-2025 2>&1 | tail -15; date -u
```

```
Fri Dec 11 12:19:04 UTC 2026
Installed kernelspec registry-kaku-2025 in executed/kaku-2025/.venv/share/jupyter/kernels/registry-kaku-2025
0 error(s)
pass  reproduce_kaku_2025.ipynb  (2082 s)
Fri Dec 11 12:53:55 UTC 2026
```

**Agent**

Clean run passed in 34.7 minutes. Checking that the executed outputs match the numbers in the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/kaku-2025/reproduce_kaku_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    txt=''.join(o.get('text','') for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    txt='\n'.join(l for l in txt.splitlines() if 'fitting error' not in l)
    if any(t.startswith('claim:') or t.startswith('finding') for t in tags) or 'pass' in tags:
        print('=====',tags); print(txt[:1800])
EOF
```

```
===== ['pass']
20 of 173 sessions, 211 s
40 of 173 sessions, 414 s
60 of 173 sessions, 604 s
80 of 173 sessions, 789 s
100 of 173 sessions, 980 s
120 of 173 sessions, 1172 s
140 of 173 sessions, 1372 s
160 of 173 sessions, 1579 s
sessions failed: []
pass took 29.0 min
===== ['finding-spike-index']
sub-DL004/sub-DL004_ses-20210308-20210308-180033-s1-p1_behavior+core.nwb
first index values: [   0 4839 6560 9583]  per-unit spike counts (unit and trial pairs): [4839 1721 3023 5013]
counts match [index[u], index[u+1]): 1.0
counts match the NWB reading [index[u-1], index[u]): 0.0
pynwb spikes of units 0-3: [0, 4839, 1721, 3023]
avg_firing_rate of units 0-3: [2.3  0.82 1.44 2.39]  spikes / trial time, shifted reading: [2.47 0.88 1.54 2.56]  pynwb reading: [0.   2.47 0.88 1.54]
===== ['finding-spike-index']
files checked (every 10th): 34  start-offset reading matches the counts in all units: 34  first index value is 0: 34
[... 312 more lines not kept]
```

**Agent**

Executed outputs match the conclusions exactly. Writing the attempt record now (12:56).

**Agent calls Bash**

```bash
grep -n "^findings:" -A30 attempts/fouke-2025-01.yaml | head -50; grep -n "blocked_by\|assumed\|seed_sensitive\|^- claim" attempts/fouke-2025-01.yaml | head -5; python -c "
import json; s=json.load(open('schemas/attempt.schema.json')); print(s.get('required')); print(list(s['properties'].keys()))
o=s['\$defs'] if '\$defs' in s else s.get('definitions'); print(list(o.keys()))
for k in ['outcome','finding']:
  if k in o: print(k, o[k].get('required'), list(o[k]['properties'].keys()), o[k]['properties'].get('blocked_by'))
"
```

```
Exit code 1
244:findings:
245-- kind: data_missing
246-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
247-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
248-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
249-    notebooks only. Nine of the paper's main findings cannot be tested.
250-- kind: metadata_insufficient
251-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
252-    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
253-    file of its stimulus software.
254-- kind: code_mismatch
255-  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
256-    while its conversion of the stimulus software's names gives the reverse (it carries a remap
257-    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
258-    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
259-    only if the fish turn with lateral motion.
260-- kind: metadata_error
261-  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
262-    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p['outcomes']['items'],indent=0)[:2500]); print(json.dumps(p['findings']['items'],indent=0)[:2500]); print(json.dumps(p['provenance'],indent=0)[:1500]); print(json.dumps(p['inputs']['items'])[:500])"
```

```
{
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
"not_reproduced",
"blocked"
],
"description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = "reproduce_kaku_2025.ipynb"
def O(claim, outcome, notes, output=None, measured=None, deviations=None, blocked_by=None, assumed=None, seed_sensitive=None):
    d = dict(claim=claim, outcome=outcome)
    if blocked_by: d["blocked_by"] = blocked_by
    if output:
        d["notebook"] = NB; d["output"] = output
    if measured is not None: d["measured"] = measured
    d["notes"] = notes
    if deviations: d["deviations"] = deviations
    if assumed is not None: d["assumed"] = assumed
    if seed_sensitive is not None: d["seed_sensitive"] = seed_sensitive
    return d

REGION_ASSUMPTION = ("Assumed (O3): the extents of AMB, IRN and NTS are taken from the CCF positions of every unit the files label "
    "as that structure (63 AMB units of any quality; only 5 are quality units), since the attempt has no atlas volume. Near the "
    "preBotzinger complex is then within 300 or 500 um ventral of the most ventral AMB unit, inside the AP range (11460 to 12420 um) "
    "and distance from midline (1320 to 1500 um) of AMB units; the posterior-dorsal IRN/PARN is IRN or PARN units posterior to "
    "11790 um AP and dorsal to 6130 um DV. The claims file names AMB's extent; the units are the best available sample of it.")
CODE = "Method ported from the paper's code (NuoLiLabBCM/KakuEtAl2025 at fbc0abe, process_mat.py), as the claims file's header names it."
CONCAT = ("As in the code, onsets are found on the good trials concatenated (each 5.0014 s long), with the code's one-frame offset "
    "from its [1::1] downsampling; trials are the code's good trials (tracked by both cameras, no negative jaw likelihood), 54,569 in all.")
outcomes = [
O("code-dataset-link", "reproduced", "All inputs of process_mat.py are in the files (spike times per trial with per-trial counts, "
  "unit metrics, CCF positions, airflow at 25 kHz with timestamps, side and bottom DLC traces with likelihoods, 3D tracks). 20,109 "
  "units pass get_good_units, 0.9% under 20,300; with the drift metric 16,957 (16.5% under). The inputs can be built only after "
  "reading the spike index as start offsets (finding 1).", "claim:code-dataset-link", measured=20109,
  deviations=["The NWB files are read directly in Python; the code reads MAT files made by the authors' nwb2mat converter, which "
              "was not run (a Windows installer)."]),
O("fig1d-lick-breath-frequencies", "partially_reproduced", "Reading (b), within lick bouts, gives licking 6.07 +- 1.08 Hz (95% "
  "range 3.77 to 8.40) and breathing 4.19 +- 1.01 Hz (2.41 to 6.39): both means and both licking bounds are within tolerance, both "
  "breathing bounds are not. Reading (a), within trials, gives breathing 3.89 Hz (2.10 to 6.68), all within tolerance, and licking "
  "26.96 Hz (1.11 to 147.06), because brief tongue detections between licks count as onsets (285,579 intervals above 20 Hz). No "
  "reading matches all six values. Measured values are reading (b).", "claim:fig1d-lick-breath-frequencies",
  measured=[6.07, 4.19, 3.77, 8.40, 2.41, 6.39], deviations=[CONCAT]),
O("fig1f-inspiration-between-licks", "not_reproduced", "26.41% of the 230,060 inspiration onsets inside lick bouts fall between a "
  "tongue onset and its offset (per session median 25.5%, range up to 42.3%, no session at 0), against 5% under reading (b) and 0 "
  "under (a). By mouse 5.4% to 38.5%. Median latency from the last lick to the next inspiration 132.6, 91.8 and 81.6 ms for 1, 2 "
  "and 3 licks per cycle.", "claim:fig1f-inspiration-between-licks",
  deviations=[CONCAT, "Tongue offsets are the code's (likelihood falling below 0.95 in either view); inspirations are counted "
              "inside the code's bouts without the 0.2 s margin, the criterion naming none."]),
O("fig1g-lick-delayed-before-slow-breath", "partially_reproduced", "71 of 173 sessions have at least 40 two-lick cycles in each "
  "half and both peaks. (a) Sessions: mean slow minus fast 22.0 ms, t = 3.68, p = 0.00045; positive in 60, zero in 6, negative in 5. "
  "(b) Mice (n = 20): mean 13.6 ms, p = 0.18. 4 mice have a non-positive mean (DL008 -120 ms, DL011 -50, DL027 -33.3, DL031 0), so "
  "the 'in all mice' part fails.", "claim:fig1g-lick-delayed-before-slow-breath", deviations=[CODE, CONCAT,
  "102 of 173 sessions give no value under the code's minimum of 40 cycles per half, where the paper says all sessions."]),
O("fig1f-licking-mode-switch", "not_reproduced", "The median inter-breath interval rises strictly with the number of licks in 116 "
  "of 117 sessions (210.8, 292.4, 435.2 and 559.3 ms pooled for 1 to 4 licks), as stated. The median latency from the last lick to "
  "the next inspiration is 132.6, 91.8, 81.6 and 108.8 ms, a spread of 62% of the smallest, where the criterion allows 20%.",
  "claim:fig1f-licking-mode-switch", deviations=[CODE, "The criterion's 20% is read as (max - min) / min of the group medians, "
  "pooled over sessions; the criterion does not say how the spread is taken."]),
O("fig1i-breath-delayed-before-slow-lick", "reproduced", "86 sessions with at least 100 cycles per half. (a) Sessions: mean 10.5 ms, "
  "t = 6.79, p = 1.5e-09 (positive 44, zero 37, negative 5). (b) Mice (n = 23): 9.6 ms, p = 0.0012.",
  "claim:fig1i-breath-delayed-before-slow-lick", deviations=[CODE, CONCAT]),
O("ed1-unidirectional-models-fail", "blocked", "The simulations were not written in the time of this run. The empirical inputs the "
  "criterion names (frequency distributions, latencies) are computed in the notebook for other claims.", blocked_by="other"),
O("ed2-rats-similar", "blocked", "The rat lickometer and thermocouple recordings are not in the dandiset (31 mice only), and the "
  "paper gives no other deposit.", blocked_by="data_missing"),
O("ed1bc-licks-pause-at-swallows", "not_reproduced", "In 90 sessions with at least 20 swallows, the tongue-onset probability 0 to "
  "100 ms after swallow onset is 0.0308 per 3.4 ms bin against 0.0212 after expiration onsets; it is lower after swallows in 4 "
  "sessions (Wilcoxon p = 4e-16, in the other direction). The pooled 20 ms histogram shows the pause before the onset: 0.068 to 0.020 "
  "onsets per event from -100 to 0 ms against about 0.12 around expirations, and 0.316 and 0.275 at 20 to 60 ms after it. The "
  "criterion's window, a standard choice of the claims file, falls on the resumption of licking.", "claim:ed1bc-licks-pause-at-swallows",
  deviations=[CODE, "Expiration onset is the Hilbert phase (1 to 15 Hz, as for inspirations) crossing pi in the convention where "
              "inspiration is 0, the claims file's standard choice."]),
O("fig1k-rhythms-follow-swallow-at-fixed-latency", "reproduced", "Licks: median latency to the first lick after the swallow 54.4 "
  "(top third) and 37.4 ms (bottom third), a difference of 17.0 ms, against a cycle -1 difference of 27.2 (O5 a) and 37.4 ms (O5 b). "
  "Breaths: 37.4 against 95.2 ms (a); 23.8 against 122.4 ms (b). 5,779 lick and 6,286 breath events of 6,635 swallows.",
  "claim:fig1k-rhythms-follow-swallow-at-fixed-latency", deviations=[CODE]),
O("fig1l-lick-interval-preserved", "not_reproduced", "O5 (a), the code's third with the longest cycle 0 (1,926 events pooled over "
  "sessions): mean Delta(1,-1) +120.5 ms, t = 11.9, p < 1e-4. Variants: (b) 86.3 ms, (c) 51.6 ms, (d) 90.7 ms over 140 sessions, all "
  "p < 1e-4. Tongue onsets include brief detections between licks (as in the code), which shorten cycle -1 in some events.",
  "claim:fig1l-lick-interval-preserved", deviations=[CODE]),
O("fig1l-lick-cycle-prolonged", "reproduced", "O5 (a): mean Delta(0,-1) 33.45 ms (expected 33.3 +- 3.3), t = 36.2, p < 1e-4. "
  "(b) 4.06 ms, (c) 11.05 ms, (d) 39.1 ms, all p < 1e-4; only (a) is within tolerance.", "claim:fig1l-lick-cycle-prolonged",
  measured=33.45, deviations=[CODE]),
O("fig1n-breath-interval-preserved", "reproduced", "O5 (a), 2,095 events: mean Delta(1,-1) for breaths -1.9 ms, t = -1.16, "
  "p = 0.24. Variants: (b) -25.0 ms, p < 1e-4; (c) -0.8 ms, p = 0.31; (d) -7.0 ms, p = 0.007.", "claim:fig1n-breath-interval-preserved",
  deviations=[CODE]),
O("fig1n-breath-cycle-prolonged", "reproduced", "O5 (a): mean Delta(0,-1) 47.99 ms (expected 48.0 +- 4.8), t = 29.3, p < 1e-4. "
  "(b) 1.3 ms, p = 0.36; (c) 40.5 ms; (d) 71.0 ms.", "claim:fig1n-breath-cycle-prolonged", measured=47.99, deviations=[CODE]),
O("units-count", "partially_reproduced", "Without the drift metric (code): 20,109 units, 60.0 +- 32.9 per probe file, 3,997 in the "
  "cerebellum, 2,542 in the pons, 8,936 in the medulla, 4,634 elsewhere (1,220 in the arbor vitae, 976 without a region, of which "
  "971 are in the 19 files whose positions cannot be matched, finding 2). With the drift metric: 16,957 units. Total, per-probe mean "
  "and 31 mice match; the three regions are under tolerance and the files hold 335 insertions, not 339. The 19,000 units of Extended "
  "Data Fig 4c is not matched by amplitude > 150 uV alone (145,163 units).", "claim:units-count",
  measured=[20109, 60.0, 3997, 2542, 8936, 335, 31],
  deviations=["Regions are grouped with the Allen CCF 2017 structure tree (cortex-lab/allenCCF at e5a57fe); every region name in "
              "the files is found in it. Units of the 19 files with mismatched histology columns have no region."]),
O("region-spike-rates", "partially_reproduced", "avg_firing_rate: cerebellum 21.3 +- 28.8, vestibular nuclei (VNC) 27.3 +- 28.8, "
  "medulla 13.2 +- 18.2 with VNC and 10.9 +- 14.5 without. Spikes over trial time: 22.7, 29.1, 14.2 and 11.7. Cerebellum and medulla "
  "without VNC are within tolerance; VNC is not under any reading, so the criterion fails, while both groups still fire faster than "
  "the medulla, as stated.", "claim:region-spike-rates", measured=[21.3, 27.3, 10.9]),
O("fig2-licking-breathing-tuned-counts", "partially_reproduced", "Licking, breathing and both-tuned units (counts including the "
  "both-tuned): V2 (a) order 4 with V3 (a) 3,521, 1,007, 179, within tolerance; V2 (a) with V3 (b) 3,390, 851, 145; V2 (b) order 2 "
  "with V3 (a) 3,594, 1,045, 204; V2 (b) with V3 (b) 3,467, 865, 159; the code's order 5 with 100 resamples 3,495, 1,010, 173 "
  "(within). Not every reading is within tolerance, under (i) or (ii). Both-tuned units are 4.3% to 5.7% of licking and 17.0% to "
  "19.5% of breathing units under every reading, so the partial criterion holds. Under V3 (a) the counts are the same for all five "
  "seeds; under V3 (b), V2 (a), breathing 845 to 859 and licking 3,385 to 3,391.", "claim:fig2-licking-breathing-tuned-counts",
  measured=[3521, 1007, 179], seed_sensitive=False, deviations=[CODE,
  "The resampled tuning curves (V3) are fitted with the code's circular Gaussian by least squares on a grid (preferred phase in 10 "
  "degree steps, 12 widths from 0.1 to pi/2, amplitude and baseline exact), not by curve_fit, which would take hours for the 2,000 "
  "resamples per unit and filter; the MI that is thresholded is the code's curve_fit MI. Resamples are drawn as multinomial counts on "
  "the 20 phase bins, which is what drawing spike or session phases with replacement and binning them gives.",
  "Significance is computed only for units with curve_fit MI > 0.6, since no other unit can be tuned."]),
O("fig2-swallow-modulated-counts", "not_reproduced", "Units of sessions with a swallow: 18,494 (expected 18,485); with at least 20 "
  "swallows: 10,807. V4 (a): swallow-only 281 (i) or 335 (ii), licking and swallowing 216, breathing and swallowing 87; V4 (b): 207 "
  "or 259, 126, 84. None of the combinations puts the four numbers within tolerance. Swallow-modulated units over five seeds: 550 to "
  "561. Licking and breathing tuning here is V2 (a) with V3 (a); the other tuning readings give 213 to 222 and 83 to 88.",
  "claim:fig2-swallow-modulated-counts", measured=[18494, 281, 216, 87], seed_sensitive=False, deviations=[CODE,
  "The mean of the two MIs must be at least 0.3 and the larger of the two bootstrap p-values at most 0.01, as in "
  "generate_activity_maps.m."]),
O("fig2f-breathing-units-location", "blocked", "Posterior ventral IRN: 85 of 469 quality units breathing-tuned (18.1%) against "
  "6.5% of pons and medulla units, Fisher p = 7.7e-17, and p < 1e-15 under every tuning reading. Near the preBotzinger complex: 13 "
  "quality units under both distances, 3 breathing-tuned with V2 (a) V3 (a) (p = 0.048) and with the code's order 5 (p = 0.05), 2 "
  "with V2 (b) or V3 (b) (p = 0.2). The readings of the tuning method give different outcomes, so the claim is blocked by the claims "
  "file's rule for method readings. Question for the authors in finding 7.", "claim:fig2f-breathing-units-location",
  blocked_by="methods_underspecified", assumed=True, deviations=[REGION_ASSUMPTION]),
O("fig2g-licking-units-location", "reproduced", "Licking-tuned (V2 a, V3 a): XII 72 of 166 (43.4%), V 118 of 224 (52.7%), IRN 711 "
  "of 1,803 (39.4%), against 25.3% of pons and medulla units; Fisher p 3.7e-07, 4.5e-18, 3e-34. Pons 492 of 2,542 (19.4%). Every "
  "tuning reading gives the same outcome.", "claim:fig2g-licking-units-location"),
O("fig2h-swallow-units-location", "not_reproduced", "Swallow-modulated units against 3.0% of all units of the same sessions: IC 35 "
  "of 309 (11.3%, p = 4.5e-11), NLL 18 of 158 (11.4%, p = 1.6e-06), V 5 of 189 (2.6%, p = 0.67), lateral to NTS 4 of 257 or 284 "
  "(p = 0.95, 0.97), above AMB 3 of 55 (p = 0.23) or 3 of 77 (p = 0.40). 2 of 5 regions under both distances.",
  "claim:fig2h-swallow-units-location", assumed=True, deviations=[REGION_ASSUMPTION.replace("Near the preBotzinger complex is then",
  "The NTS extent is likewise from units labelled NTS; above AMB is within 300 or 500 um dorsal of the most dorsal AMB unit. Near the preBotzinger complex is")]),
O("ed6e-swallow-latencies", "reproduced", "Time of the swallow PSTH peak (50 ms boxcar, within +-150 ms): swallow-modulated units "
  "in V and IRN, n = 107, median -1 ms; in IC and NLL, n = 53, median +18 ms; Mann-Whitney p = 1.1e-05.", "claim:ed6e-swallow-latencies",
  deviations=[CODE]),
O("ed7-glm-separate-clusters", "blocked", "The GLM over 20,109 units under the readings of O8 was not run in the time of this run.",
  blocked_by="other"),
O("ed7g-cae-better-than-features", "blocked", "The autoencoder needs the raw side and bottom videos, which are not in the dandiset "
  "(it holds DeepLabCut traces only).", blocked_by="data_missing"),
O("ed7h-prebotc-exception", "blocked", "Depends on ed7g-cae-better-than-features; the raw videos are not in the dandiset.",
  blocked_by="data_missing"),
O("ed8bc-prebotc-inspiration-phase", "blocked", "Under every tuning reading and both distances only 2 breathing units with MI > 0.9 "
  "and P < 0.001 lie near the preBotzinger complex; both prefer the inspiration half-cycle (phase measured from each session's mean "
  "tuning-filter phase at inspiration onsets), Rayleigh p = 0.14. Too few units under the claim's own rule.",
  "claim:ed8bc-prebotc-inspiration-phase", blocked_by="other", assumed=True, deviations=[REGION_ASSUMPTION]),
O("ed8e-licking-units-protrusion", "reproduced", "Licking units with MI > 0.9 and P < 0.001: 910 (V2 a), 930 (V2 b), 901 (order 5); "
  "70% to 71% prefer a jaw phase within pi/2 of their session's circular median protrusion phase (median distance 0.92 to 0.94 rad).",
  "claim:ed8e-licking-units-protrusion", deviations=["Full protrusion is the frame of largest bottom-view 2D tongue distance from "
  "its position at onset within each protrusion (protrusions of 2 to 60 frames inside one trial), not the 3D distance the criterion "
  "names: the 3D track lacks the trials with frame drops and its axes are undocumented. The circular median is over up to 2,000 "
  "protrusions per session."]),
O("ed8i-ipsilateral-lick-selectivity", "blocked", "The files do not record which of the nine lickport targets each trial used, and "
  "the 3D tracking (jaw_side, tongue_bottom, lickport_bottom x, y, z) has no description of its axes or of the midline, so neither "
  "lick-angle reading of O9 can be placed left or right.", blocked_by="metadata_insufficient"),
O("ed4c-licking-map-insensitive-to-sorting", "reproduced", "2,366 quality units with amplitude > 500 uV (expected 2,223 +- 222). "
  "Over 30 regions with at least 20 of them, mean licking MI in the subset against all units: Spearman rho = 0.93, p = 4.3e-14 "
  "(order 2 0.95, order 5 0.94). The paper's 19,000 units with amplitude > 150 uV is not reproduced (145,163 of all units, 20,109 "
  "after the full filter).", "claim:ed4c-licking-map-insensitive-to-sorting", measured=2366),
O("fig3a-premotor-regions", "blocked", "The masseter and genioglossus premotor neurons mapped into CCF come from reference 43; the "
  "claims file gives no archive identifier for the mapped positions, and this attempt did not locate a deposit of them in CCF.",
  blocked_by="other"),
O("fig3b-licking-units-in-premotor-regions", "blocked", "Needs the premotor density contours of fig3a-premotor-regions, which "
  "could not be built.", blocked_by="other"),
O("fig3ce-descending-stimulation-rhythmic-licking", "blocked", "The ALM and latSC photostimulation sessions are not in the dandiset: "
  "its 31 subjects are VGAT-ChR2-EYFP mice of the licking task and the files hold no stimulation markers.", blocked_by="data_missing"),
O("fig3dfh-projections-and-rhythm-site", "blocked", "The anterograde tracing and the Phox2b fibre-site photostimulation data are not in "
  "the dandiset.", blocked_by="data_missing"),
O("ed10-site-classes", "blocked", "The brainstem photostimulation sessions and jaw tracking during light are not in the dandiset.",
  blocked_by="data_missing"),
O("fig4b-artificial-licking-keeps-lick-timing", "blocked", "The cued licking task with ALM photostimulation is not in the dandiset.",
  blocked_by="data_missing"),
O("fig4c-artificial-licking-breath-timing", "blocked", "The cued licking task with ALM photostimulation is not in the dandiset.",
  blocked_by="data_missing"),
O("ed11b-alm-breathing-rate", "blocked", "The ALM photostimulation sessions are not in the dandiset.", blocked_by="data_missing"),
O("fig4e-licking-units-anticipate-breath", "reproduced", "Slow minus fast peak difference of licking units, positive and significant "
  "under every reading: O1 (a), O2 (a) 58.2 ms over 1,132 units (p = 1.5e-121); O1 (b) or (c), O2 (a) 52.9 ms over 403 "
  "(p = 5.5e-41); O1 (a), O2 (b) 76.9 ms over 13 (p = 0.0096); O1 (b) or (c), O2 (b) 210 ms over 2 (p = 0.03). With the 40 fastest "
  "and 40 slowest cycles, 65.4 ms over 1,039 (p = 1.8e-179).", "claim:fig4e-licking-units-anticipate-breath", assumed=True,
  deviations=[CODE, "The code's get_peak_diff_lick_unit keeps psth_1_i[:40] and psth_2_i[-40:] of cycles sorted longest first, "
  "the 40 cycles on each side nearest the median; the claims file's header calls them the 40 fastest and 40 slowest. The code as it "
  "runs is used and the header's reading is shown as a variant; both give the outcome.",
  "Peak differences are computed for units with curve_fit MI > 0.6 under any filter; O1 selects among them with V2 (a), V3 (a).",
  REGION_ASSUMPTION]),
O("fig4f-breathing-units-anticipate-lick", "blocked", "O2 (a): 33.3 ms over 89 breathing units (O1 a, p = 9.5e-08), 32.7 ms over "
  "55 (O1 b or c, p = 2.1e-05). O2 (b): 1 breathing unit near the preBotzinger complex on the simultaneous recordings (20 ms), which "
  "a t-test cannot judge. The readings do not all give an outcome, so the claim is blocked as its criterion says.",
  "claim:fig4f-breathing-units-anticipate-lick", blocked_by="methods_underspecified", assumed=True, deviations=[CODE, REGION_ASSUMPTION]),
O("fig4d-simultaneous-recordings", "not_reproduced", "Sessions with licking units in the posterior-dorsal IRN/PARN on one probe and "
  "breathing units near the preBotzinger complex on the other: 2 recordings in 2 mice under O1 (a) (2 to 14 licking and 1 to 2 "
  "breathing units), 1 recording under O1 (b) and (c); the same at 300 and 500 um. 162 sessions have two probes.",
  "claim:fig4d-simultaneous-recordings", measured=[2, 2], assumed=True, deviations=[REGION_ASSUMPTION,
  "The files do not say which recordings are the paper's 43 simultaneous ones, or which were made in the cued task (Extended Data "
  "Fig 12c); recordings are selected by unit location alone."]),
O("fig4g-licking-breathing-pairs-correlated", "partially_reproduced", "Pairs: 18 under O1 (a), 4 under (b) and (c), against 119. "
  "Under every reading of O6 more than three quarters are significant (O1 a 16 to 18 of 18; b and c 4 of 4) and anticorrelated "
  "pairs outnumber positive ones (12 to 14 against 4 to 5; 4 against 0).", "claim:fig4g-licking-breathing-pairs-correlated",
  measured=[18, 18, 5, 13], assumed=True, deviations=[REGION_ASSUMPTION,
  "Correlograms over the first 5.0014 s of the good trials; the shuffle pairs trial i with trial i + k for k = 1 to 50 "
  "(circular); the pointwise 95% interval (i) is the 2.5th to 97.5th percentile of the 50 shifted correlograms, and the Bonferroni "
  "interval (ii) is their mean +- z SD with z for 0.05 over the 41 (5 ms) or 21 (10 ms) bins within +-100 ms, a normal approximation "
  "since 50 shifts cannot give a percentile at that level."]),
O("fig4g-symmetric-lags", "not_reproduced", "Of 16 to 18 significant pairs (O1 a), breathing units lag in 3 to 5, licking units in "
  "10 to 13 and 2 peak at 0; with 10 ms bins breathing lags are 3 of 18 or 3 of 16 (under a quarter). Under O1 (b) and (c), 0 or 1 of "
  "4. The partial criterion fails.", "claim:fig4g-symmetric-lags", measured=[5, 11, 2], assumed=True, deviations=[REGION_ASSUMPTION]),
O("ed12c-correlation-without-licking", "blocked", "The baseline of the cued licking task (trial start to Go cue) cannot be found: "
  "the files hold no Go cue times, trial types or trial start times in session time.", blocked_by="data_missing"),
O("fig4h-fewer-correlations-outside-oscillator", "not_reproduced", "Pairs of breathing units with non-oscillator units of the "
  "licking probe: 158 (reading a) or 174 (b) under O1 (a). With the pointwise interval every pair is significant in both groups at "
  "5 ms; with Bonferroni at 5 ms, 119 of 158 against 16 of 18 oscillator pairs (chi-square p = 0.20, with Yates 0.32). No reading "
  "gives p < 0.0001.", "claim:fig4h-fewer-correlations-outside-oscillator", measured=[158, 119], assumed=True,
  deviations=[REGION_ASSUMPTION]),
O("fig5b-voluntary-lick-latency", "blocked", "The cued licking task (Go cue, response window) is not in the dandiset.",
  blocked_by="data_missing"),
O("fig5c-preemptive-breath-adjustment", "blocked", "The cued licking task is not in the dandiset.", blocked_by="data_missing"),
O("fig5e-photostim-lick-latency-longer", "blocked", "The ALM photostimulation sessions are not in the dandiset.",
  blocked_by="data_missing"),
O("fig5f-artificial-licking-late-breath-adjustment", "blocked", "The ALM photostimulation sessions are not in the dandiset.",
  blocked_by="data_missing"),
]
findings = [
dict(kind="format_error", severity="critical", notebook=NB, output="finding-spike-index",
     statement="units/spike_times_index holds the index where each unit's spikes start (its first value is 0), not where they end "
     "as the NWB ragged-array convention says. A standard reader (pynwb) gives every unit the spikes of the unit before it, the first "
     "unit none, and drops the last unit's spikes. The per-trial counts in 'unit and trial pairs' match the start-offset reading in "
     "every unit of every file checked (34 of 34), and the rates computed that way match avg_firing_rate."),
dict(kind="format_error", severity="major", notebook=NB, output="finding-histology-length",
     statement="In 19 of 335 files the ccf_x, ccf_y, ccf_z and unit_region columns of units/histology are longer than the units "
     "table (for example 1,129 against 1,122 units), while its unit column has the table's length; the extra entries do not follow the "
     "unit ids, so the positions and regions of the 971 quality units in these files cannot be matched to them."),
dict(kind="metadata_error", severity="minor", notebook=NB, output="finding-trial-times",
     statement="The trials table of every file gives 0 as the start_time and stop_time of every trial; only trial_duration is set. "
     "Spikes, airflow and tracking are stored from each trial's start, so trials cannot be placed in session time."),
dict(kind="data_missing", severity="major",
     statement="The files hold the multi-directional licking task only, with no trial types, lickport target per trial, cues or "
     "stimulation markers. The cued licking task, the ALM, latSC and brainstem photostimulation, the rat recordings and the raw videos "
     "of the paper are not in the dandiset, which blocks 17 of the 45 claims (Figures 3 to 5 and Extended Data 2, 7g-h, 8i, 10 to 12)."),
dict(kind="metadata_insufficient", severity="minor",
     statement="units/histology names its columns ccf_x, ccf_y and ccf_z with no axis or unit; the values (x 2,420 to 8,840, y 0 to "
     "7,420, z 8,760 to 13,180) and the paper's code (generate_activity_maps.m) show x is medial-lateral, y dorsal-ventral and z "
     "anterior-posterior, in micrometres. The 3D tracking has no description of its axes or units. Region names are full Allen names "
     "padded with spaces, without acronyms, and 128 units have ccf_y = 0."),
dict(kind="other", about="data", severity="minor",
     statement="The dandiset has 335 probe files (173 sessions, 162 with two probes) where the paper reports 339 insertions; 6 files "
     "have no unit passing the quality filter."),
dict(kind="methods_unavailable",
     statement="Question for the authors. How were the preBotzinger complex and the posterior-dorsal IRN/PARN delimited in CCF, and "
     "which 43 recordings form the simultaneous licking and breathing oscillator recordings of Figure 4d? With AMB's extent taken from "
     "the units labelled AMB, 13 quality units lie within 300 or 500 um ventral of it, and only 2 recordings qualify."),
dict(kind="methods_unavailable",
     statement="Question for the authors. The Results cite Methods for the cross-correlation analysis of Figure 4g-h and Extended Data "
     "Fig 12 that the preprint does not contain: what bin, window, trial shuffle and significance rule were used? With a pointwise "
     "95% interval from 50 trial shifts, every pair is significant."),
dict(kind="methods_unavailable",
     statement="Question for the authors. The Methods give a 4-pole Butterworth filter and a Wilcoxon rank-sum test against 1000 "
     "resamples for phase tuning, the code butter(5) and a Mann-Whitney test between 100 resamples of the unit and 100 of random "
     "phases. Which was used for the counts of Figure 2? Breathing-tuned counts are 1,007 to 1,045 under the code's test and 851 to 865 "
     "when the unit's MI is ranked against 1000 random-phase MIs."),
dict(kind="methods_unavailable",
     statement="Question for the authors. Over what window and against what reference is the lick pause at swallows of Extended Data "
     "Fig 1b-c measured? Licking pauses in the 100 ms before the detected swallow onset (the start of the airflow plateau) and resumes "
     "20 to 60 ms after it."),
]
rec = dict(schema_version=3, id="kaku-2025-02",
  datasets=[dict(archive="dandi", id="001619", version="0.251027.1953", doi="10.48324/dandi.001619/0.251027.1953", relation="primary")],
  paper="doi:10.1101/2025.01.27.635041", date="2026-12-11", entry="kaku-2025",
  provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
                  agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
                  runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48758699370")),
  inputs=[dict(what="The paper's analysis code, ported to the NWB files in kaku.py (unit and trial filters, onsets, bouts, peak "
                    "differences, swallow detection and modulation, phase tuning).",
               source="https://github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe"),
          dict(what="Allen CCF 2017 structure tree (structure_tree_safe_2017.csv), used only to group the region names in the files "
                    "into parent structures.",
               source="https://github.com/cortex-lab/allenCCF at commit e5a57fe7e1c9fb333fec51c29a8471131c233a76")],
  outcomes=outcomes, findings=findings)
import sys
yaml.safe_dump(rec, open(sys.argv[1], "w"), sort_keys=False, width=100, allow_unicode=False)
print(len(outcomes))
PYEOF
cd  && python $TMPDIR/rec/make.py attempts/kaku-2025-02.yaml && python -c "
import yaml; c=yaml.safe_load(open('claims/kaku-2025.yaml')); r=yaml.safe_load(open('attempts/kaku-2025-02.yaml'))
ids=[x['id'] for x in c['claims']]; got=[o['claim'] for o in r['outcomes']]
print(len(ids), set(ids)-set(got), set(got)-set(ids))" && python tools/entry.py check entries/kaku-2025 | tail -5
```

```
48
48 set() set()
error: attempts/kaku-2025-02.yaml: outcomes/18/outcome: 'blocked' should not be valid under {'const': 'blocked'}
error: attempts/kaku-2025-02.yaml: outcomes/25/outcome: 'blocked' should not be valid under {'const': 'blocked'}
error: attempts/kaku-2025-02.yaml: outcomes/38/outcome: 'blocked' should not be valid under {'const': 'blocked'}
error: attempts/kaku-2025-02.yaml: finding 4: it is major; name the notebook and the tagged cell whose output shows it (`notebook`, `output`)
4 error(s)
```

**Agent**

The record needs a notebook cell to show the major "task data missing" finding, so I'm adding a short cell and running the entry once more (about 35 minutes, done around 13:40).

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('cells.py').read()
anchor = "md(r'''\n## code-dataset-link"
add = '''md(r\'\'\'
### Finding: no trial types, cues, targets or stimulation in the files
\'\'\')

code(r\'\'\'
# what the files hold about the task, in every 20th file
geno = set()
for a in assets[::20]:
    f = kaku.open_nwb(a["asset_id"])
    print(a["path"].split("/")[-1][:45], "| trials columns:", sorted(f["intervals/trials"].keys()),
          "| intervals:", sorted(f["intervals"].keys()), "| stimulus:", sorted(f["stimulus/presentation"].keys()),
          "| acquisition:", sorted(f["acquisition"].keys()), "| optogenetics:", sorted(f["general/optogenetics"].keys()))
    f.close()
for a in assets[::10]:
    f = kaku.open_nwb(a["asset_id"])
    geno.add(kaku._s(f["general/subject/genotype"][0])[:80])
    f.close()
print("genotypes (every 10th file):", geno)
\'\'\', ["finding-no-task-data"])

'''
s=s.replace(anchor, add+anchor,1)
open('cells.py','w').write(s)
EOF
. dev/bin/activate && python - <<'EOF'
# quick test of the new cell
import sys; sys.path.insert(0,'entries/kaku-2025')
import kaku
assets=kaku.list_assets()
exec(open('/tmp/claude-1001/cells.py').read())
src=[c for c in CELLS if 'finding-no-task-data' in c[1]][0][2]
src=src.replace('assets[::20]','assets[::150]').replace('assets[::10]','assets[::150]')
exec(src)
EOF
python build_nb.py && cd  && python tools/entry.py check entries/kaku-2025 2>&1 | grep -v attempts | tail -3; date -u
```

```
sub-DL004_ses-20210308-20210308-180033-s1-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
sub-DL023_ses-20210614-20210614-174925-s5-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
sub-DL033_ses-20220125-20220125-140753-s6-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
genotypes (every 10th file): {'animalStrain: 014548; animalGeneModification: Cg-Tg(Slc32a1-COP4*H134R/EYFP)8Gfn'}
29 result cells
4 error(s)
Fri Dec 11 12:56:43 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec && python - <<'EOF'
s=open('make.py').read()
s=s.replace('''  blocked_by="methods_underspecified", assumed=True, deviations=[REGION_ASSUMPTION]),
O("fig2g''','''  blocked_by="methods_underspecified", deviations=[REGION_ASSUMPTION]),
O("fig2g''')
s=s.replace('''blocked_by="other", assumed=True, deviations=[REGION_ASSUMPTION]),''','''blocked_by="other", deviations=[REGION_ASSUMPTION]),''')
s=s.replace('''blocked_by="methods_underspecified", assumed=True, deviations=[CODE, REGION_ASSUMPTION]),''','''blocked_by="methods_underspecified", deviations=[CODE, REGION_ASSUMPTION]),''')
s=s.replace('''dict(kind="data_missing", severity="major",''','''dict(kind="data_missing", severity="major", notebook=NB, output="finding-no-task-data",''')
open('make.py','w').write(s)
EOF
cd  && python $TMPDIR/rec/make.py attempts/kaku-2025-02.yaml && python tools/entry.py check entries/kaku-2025 | tail -3 && date -u && timeout 4200 python tools/entry.py all entries/kaku-2025 2>&1 | tail -4; date -u
```

```
48
0 error(s)
Fri Dec 11 12:56:55 UTC 2026
Installed kernelspec registry-kaku-2025 in executed/kaku-2025/.venv/share/jupyter/kernels/registry-kaku-2025
0 error(s)
pass  reproduce_kaku_2025.ipynb  (2214 s)
Fri Dec 11 13:34:01 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat, hashlib
nb=nbformat.read('executed/kaku-2025/reproduce_kaku_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    txt=''.join(o.get('text','') for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    txt='\n'.join(l for l in txt.splitlines() if 'fitting error' not in l)
    if any(t in ('finding-no-task-data','claim:fig2-licking-breathing-tuned-counts','claim:fig4g-licking-breathing-pairs-correlated','claim:fig1g-lick-delayed-before-slow-breath','claim:fig2-swallow-modulated-counts') for t in tags) or 'clock' in tags:
        print('=====',tags); print(txt[:700])
    errs=[o for o in c.get('outputs',[]) if o.get('output_type')=='error']
    if errs: print('ERROR', tags)
print(nb.cells[-1].outputs)
EOF
python tools/entry.py handover entries/kaku-2025 2>&1 | tail -3; ls executed/kaku-2025/handover; date -u
```

```
===== ['sanity', 'clock']
                                       session   n  mi_true  mi_shift  frac_true_higher
0    sub-DL004_ses-20210308-20210308-180033-s1  16    0.144     0.095             0.812
1    sub-DL006_ses-20210329-20210329-182702-s1  40    0.512     0.115             0.875
2    sub-DL008_ses-20210411-20210411-141536-s2  40    0.343     0.143             0.900
3   sub-DL010_ses-20210425-20210425-172946-s10  40    0.306     0.090             0.950
4    sub-DL012_ses-20210509-20210509-184546-s9  29    0.263     0.140             0.655
5    sub-DL016_ses-20210522-20210522-193959-s4  40    0.403     0.094             0.950
6    sub-DL017_ses-20210710-20210710-185624-s4   3    0.558     0.121             0.
===== ['finding-no-task-data']
sub-DL004_ses-20210308-20210308-180033-s1-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
sub-DL006_ses-20210331-20210331-165022-s3-p2_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
sub-DL010_ses-20210422-20210422-164432-s7-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | intervals: ['trials'] | stimulus: [] | acquisition: [] | optogenetics: []
sub-DL012_ses-20210508-20210508-193616-s8-p1_ | trials columns: ['id', 'start_time', 'stop_time', 'trial_duration'] | interv
===== ['claim:fig1g-lick-delayed-before-slow-breath']
sessions with a value: 71 of 173 (dropped: fewer than 40 cycles in a half, or no peak)
(a) sessions: mean 22.0 ms, SD 50.3, t = 3.68, p = 0.00045; positive in 60, zero in 6, negative in 5
(b) mice: n = 20, mean 13.6 ms, t = 1.39, p = 0.18
mouse means (ms): {'DL004': 110.0, 'DL006': 20.0, 'DL007': 20.0, 'DL008': -120.0, 'DL009': 20.0, 'DL010': 20.0, 'DL011': -50.0, 'DL012': 30.0, 'DL015': 13.3, 'DL016': 32.0, 'DL017': 34.3, 'DL018': 20.0, 'DL019': 20.0, 'DL020': 20.0, 'DL021': 20.0, 
[... 32 more lines not kept]
```

**Agent**

Outputs are identical to the previous run. Now the handover and final check.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/kaku-2025 2>&1 | tail -3; ls executed/kaku-2025/handover; python tools/entry.py check entries/kaku-2025 | tail -2; sed -i 's/runtime_minutes: 40/runtime_minutes: 37/' entries/kaku-2025/entry.yaml; python tools/entry.py check entries/kaku-2025 | tail -1; grep -c "—\|rather" entries/kaku-2025/README.md entries/kaku-2025/kaku.py attempts/kaku-2025-02.yaml entries/kaku-2025/reproduce_kaku_2025.ipynb; date -u
```

```
wrote executed/kaku-2025/handover
kaku-2025.yaml
kaku.py
reproduce_kaku_2025.ipynb
0 error(s)
0 error(s)
entries/kaku-2025/README.md:0
entries/kaku-2025/kaku.py:0
attempts/kaku-2025-02.yaml:0
entries/kaku-2025/reproduce_kaku_2025.ipynb:0
Fri Dec 11 13:34:36 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 37/runtime_minutes: 40/' entries/kaku-2025/entry.yaml && python tools/entry.py hash entries/kaku-2025 2>&1 | tail -2; cat executed/kaku-2025/.clean-run.json 2>/dev/null | head -c 400; echo; python tools/entry.py run entries/kaku-2025 2>&1 | tail -2
```

```
b90f0ffbf8c26e75302cf246dd846532890b6483b0ab083c45ca5d6b95a21b5d
{
 "entry": "kaku-2025",
 "hash": "b90f0ffbf8c26e75302cf246dd846532890b6483b0ab083c45ca5d6b95a21b5d",
 "finished": 1796996041,
 "results": [
  {
   "notebook": "reproduce_kaku_2025.ipynb",
   "ok": true,
   "seconds": 2214,
   "sha256": "38c46f6ac5b7e8e38abfde40d3628a21c1b3214c533d783744f31b2892b6f4e2"
  }
 ]
}

pass  reproduce_kaku_2025.ipynb  (2214 s, reused)
reused the executed copies of 2026-12-11 13:34 UTC: nothing the run reads has changed since (hash b90f0ffbf8c2). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent calls Bash**

```bash
ls -la entries/kaku-2025; rm -rf entries/kaku-2025/__pycache__; ls questions | grep kaku; date -u
```

```
total 252
drwxr-xr-x   4 runner runner  4096 Dec 11 13:34 .
drwxr-xr-x 414 runner runner 20480 Dec 11 10:22 ..
drwxr-xr-x   3 runner runner  4096 Dec 11 10:28 .claude
-rw-r--r--   1 runner runner  1668 Dec 11 12:15 README.md
drwxr-xr-x   2 runner runner  4096 Dec 11 11:32 __pycache__
-rw-r--r--   1 runner runner  1059 Dec 11 13:34 entry.yaml
-rw-r--r--   1 runner runner 40575 Dec 11 11:32 kaku.py
-rw-r--r--   1 runner runner 83376 Dec 11 12:56 reproduce_kaku_2025.ipynb
-rw-r--r--   1 runner runner    58 Dec 11 12:15 requirements.in
-rw-r--r--   1 runner runner 85078 Dec 11 12:15 requirements.lock.txt
Fri Dec 11 13:34:43 UTC 2026
```

**Agent calls Bash**

```bash
find entries/kaku-2025/.claude | head
```

```
entries/kaku-2025/.claude
entries/kaku-2025/.claude/.cc-writes
```

**Agent**

I've finished all 45 claims: 13 reproduced, 6 partially reproduced, 10 not reproduced and 19 blocked (48 outcomes, since this count includes the 3 link claims). The entry is at `entries/kaku-2025`, the record at `attempts/kaku-2025-02.yaml`, and the handover is built. The notebook ran cleanly in 36.8 minutes and `entry.py check` reports 0 errors. Nothing is committed.

## 1. Outcomes

| claim | outcome |
|---|---|
| code-dataset-link | reproduced (20,109 units against 20,300) |
| fig1d-lick-breath-frequencies | partially reproduced (both means match within lick bouts; breathing range does not) |
| fig1f-inspiration-between-licks | not reproduced (26.4% of inspirations fall inside a tongue protrusion) |
| fig1g-lick-delayed-before-slow-breath | partially reproduced (p = 0.00045 over sessions, but 4 mice not positive) |
| fig1f-licking-mode-switch | not reproduced (lick-to-inspiration latency varies 62% across groups, criterion 20%) |
| fig1i-breath-delayed-before-slow-lick | reproduced |
| ed1-unidirectional-models-fail | blocked (other: not run in time) |
| ed2-rats-similar | blocked (data missing) |
| ed1bc-licks-pause-at-swallows | not reproduced |
| fig1k, fig1l-lick-cycle-prolonged (33.45 ms), fig1n-breath-interval-preserved, fig1n-breath-cycle-prolonged (47.99 ms) | reproduced |
| fig1l-lick-interval-preserved | not reproduced |
| units-count, region-spike-rates | partially reproduced |
| fig2-licking-breathing-tuned-counts | partially reproduced (3,521 / 1,007 / 179 under the Methods reading; other readings fall outside) |
| fig2-swallow-modulated-counts | not reproduced |
| fig2f-breathing-units-location | blocked (methods underspecified) |
| fig2g-licking-units-location, ed6e-swallow-latencies, ed8e-licking-units-protrusion, ed4c-licking-map-insensitive-to-sorting, fig4e-licking-units-anticipate-breath | reproduced |
| fig2h-swallow-units-location | not reproduced |
| ed7-glm-separate-clusters | blocked (other: not run in time) |
| ed7g, ed7h (autoencoder) | blocked (data missing: no raw videos) |
| ed8bc-prebotc-inspiration-phase | blocked (other: only 2 units) |
| ed8i-ipsilateral-lick-selectivity | blocked (metadata insufficient) |
| fig3a, fig3b (premotor regions) | blocked (other: no identifier for the mapped neurons) |
| fig3ce, fig3dfh, ed10, fig4b, fig4c, ed11b, ed12c, fig5b, fig5c, fig5e, fig5f | blocked (data missing) |
| fig4f-breathing-units-anticipate-lick | blocked (methods underspecified: 1 unit under one reading) |
| fig4d-simultaneous-recordings | not reproduced (2 recordings against 43) |
| fig4g-licking-breathing-pairs-correlated | partially reproduced |
| fig4g-symmetric-lags, fig4h-fewer-correlations-outside-oscillator | not reproduced |

## 2. The dataset, assumptions and questions

**Findings about the data:**
- **Critical:** `units/spike_times_index` holds where each unit's spikes start, not where they end as NWB requires. pynwb therefore gives every unit the previous unit's spikes. The per-trial counts confirm the start-offset reading in all 34 files checked.
- **Major:** in 19 files the CCF position and region columns are longer than the units table and can't be matched to units. That leaves 971 quality units without a position or region.
- **Major:** the files hold only the multi-directional licking task. There are no trial types, targets, cues, stimulation, rats or raw video.
- **Minor:** every trial's start and stop time is 0.
- **Minor:** the CCF and 3D-tracking axes are undocumented.
- **Minor:** there are 335 probe insertions against the paper's 339.

**Checks that passed:**
- Both probe files of a session hold the same airflow and tracking.
- No airflow trace repeats across sessions.
- Spikes and video share the trial clock (22 of 22 sessions checked).

**Assumption:** the extents of AMB, IRN and NTS come from all units the files label as each structure (63 AMB units, of which only 5 pass quality control). This marks fig2h, fig4d, fig4e, fig4g (both claims) and fig4h as resting on an assumption.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How were the preBötzinger complex and posterior-dorsal IRN/PARN delimited, and which 43 recordings are the simultaneous ones?
- What was the cross-correlation method? The Methods the Results cite are missing.
- Which filter and significance test produced the Figure 2 counts: the Methods' or the code's?
- Over what window was the lick pause at swallows measured?

**Questions to a reader:** none.

## 3. Where the protocol was unclear or wrong
1. The protocol says "methods must all give the outcome", but the claims file imposes a stricter rule than step 1.6: disagreeing readings block the claim instead of allowing an assumption. I followed the claims file (fig2f, fig4f).
2. A finding needs a notebook cell, but adding one after the run forces a full re-run (35 minutes here). It would help if the protocol said to write the finding cells before the final run.
3. It isn't clear which blocked reason fits a claim that simply wasn't run for lack of time. `too_large` reads as a computation that stopped partway, so I used `other` and said why (ed1, ed7).
4. The protocol says data elsewhere is never `data_missing`, but gives no reason for data elsewhere that has no identifier. I used `other` (fig3a, fig3b).
5. Seed checks over thousands of per-unit resamples are only practical if built into the single pass. I computed all five seeds inside the pass.

## 4. Runtime and failures
The final notebook takes 36.8 minutes, mostly a 29-minute pass that streams all 335 files with 4 processes. Two development runs failed:
- One crashed on the mismatched histology lengths, which is how I found that finding.
- A full development pass was killed at 50 minutes with nothing saved; I lost that time, then added per-session caching and sped up the cross-correlation.

I did not see any earlier attempt's results.

One stray item: an empty `entries/kaku-2025/.claude/.cc-writes` directory, created by the harness, is in the entry folder. It isn't part of the entry, and I didn't remove it because it isn't mine.

## End of run

85 turns, 209 minutes, $9.29 at API prices, result: success.
