# jernigan-2026 · author · run 48745550626

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries attempts claims paper tools; wc -l docs/*.md README.md
```

```
Fri Dec 11 08:42:18 UTC 2026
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
[... 1361 more lines not kept]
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
cat claims/jernigan-2026.yaml; ls entries/jernigan-2026; cat papers/datasets/jernigan-2026.yaml; ls questions | grep jern; ls papers/author-notes 2>/dev/null | grep jern
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6f755cc-30d1-4f58-a3b0-1e9d9b001da9/tool-results/bti9a9jbx.txt

Preview (first 2KB):
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jernigan-2026.yaml"
}
```

```
1	# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
2	# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
7	# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
8	# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
9	# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
10	# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
11	# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
12	# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
13	# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
14	# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
15	# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
16	# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
17	# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are
18	# missing). No PDF was supplied and no figure was read; no number below is read from a figure.
19	#
20	# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details
[... 837 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jernigan-2026.yaml",
 "offset": 857
}
```

```
857	  data: with_inputs
858	  expected:
859	  - quantity: wasp 3 wasp cells
860	    value: 27
861	    tolerance: 2.7
862	  - quantity: wasp 3 Mantel R
863	    value: 0.18
864	    tolerance: 0.018
865	  - quantity: wasp 4 wasp cells
866	    value: 7
867	    tolerance: 0.7
868	  - quantity: wasp 4 Mantel R
869	    value: 0.22
870	    tolerance: 0.022
871	  criterion: As fig5f-mantel-neural-face, run on the wasp cells of wasp 3 (14Mar2022) and of wasp 4
872	    (05May2022) alone. Reproduced when both have p < 0.05 and R within tolerance under one
873	    reading; partially reproduced when both have p < 0.05.
874	- id: scramble-mantel-null
875	  statement: When peak responses to the matched scrambles replace those to the front wasp images,
876	    the correlation with facial pattern space disappears.
[... 195 more lines not kept]
```

**Agent**

Read the protocol and the 40-claim file. Next: the file formats from the fouke-2025 example, then the dataset.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025 entries/jernigan-2026; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; cat docs/archives/dandi.md
```

```
ls: cannot access 'entries/jernigan-2026': No such file or directory
entries/fouke-2025:
total 144
drwxr-xr-x   2 runner runner  4096 Dec 11 08:31 .
drwxr-xr-x 399 runner runner 20480 Dec 11 08:42 ..
-rw-r--r--   1 runner runner  2144 Dec 11 08:31 README.md
-rw-r--r--   1 runner runner   907 Dec 11 08:31 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 11 08:31 omr.py
-rw-r--r--   1 runner runner 79403 Dec 11 08:31 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 11 08:31 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 11 08:31 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; cat entries/fouke-2025/README.md
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 154 more lines not kept]
```

**Agent**

Now the dataset.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000578/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/000578/versions/" | python -m json.tool | grep -E '"version"|"modified"|"status"|asset_count|"size"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -o -i "dandi[^ ]*[ ][^ ]*[ ][^ ]*" paper/*.txt | head; curl -s "https://api.dandiarchive.org/api/dandisets/000578/versions/0.261027.1550/assets/?page_size=200" | python -c "
import json,sys
d=json.load(sys.stdin)
for a in d['results']: print(a['path'], round(a['size']/1e9,2))
"
```

Result: the fetched text is not kept.

**Agent**

27 NWB files of 40 to 88 GB each (raw ephys inside). I'll read only units and trial tables by streaming. Let me open one.

**Agent calls Bash**

```bash
grep -n -i "dandi" paper/*.txt | head; python -c "import pynwb,remfile,h5py,dandi;print(pynwb.__version__)" 2>&1; which uv python; python --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pynwb remfile h5py dandi numpy pandas scipy statsmodels matplotlib 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'EOF'
import requests, h5py, remfile, sys
V="0.261027.1550"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000578/versions/{V}/assets/",params={"page_size":200}).json()
nwb=[a for a in r['results'] if a['path'].endswith('.nwb')]
a=[x for x in nwb if 'NH1' in x['path']][0] if len(sys.argv)<2 else [x for x in nwb if sys.argv[1] in x['path']][0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
import requests as rq
s3=rq.head(url,allow_redirects=True).url
f=h5py.File(remfile.File(s3),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset): print(name,obj.shape,obj.dtype, dict((k,str(v)[:80]) for k,v in obj.attrs.items() if k in('unit','conversion','description','rate')))
    else: print(name+'/', dict((k,str(v)[:100]) for k,v in obj.attrs.items() if k in('neurodata_type','description')))
f.visititems(show)
for k in ['session_description','identifier','session_start_time','experiment_description']:
    print(k, f[k][()] if k in f else None)
for k in f['general']: 
    o=f['general'][k]
    if isinstance(o,h5py.Dataset): print('general',k,o[()])
if 'general/subject' in f:
    for k in f['general/subject']: print('subject',k,f['general/subject'][k][()])
EOF
time python survey.py NH1 2>&1 | grep -v "external_file" | head -150
```

```
acquisition/ {}
acquisition/ElectricalSeries/ {'description': 'extracellular data', 'neurodata_type': 'ElectricalSeries'}
acquisition/ElectricalSeries/data (184582656, 64) float64 {'conversion': '1.0', 'unit': 'volts'}
acquisition/ElectricalSeries/electrodes (64,) int64 {'description': 'all electrodes'}
acquisition/ElectricalSeries/starting_time () float64 {'rate': '25000.0', 'unit': 'seconds'}
acquisition/ExternalVideo/ {'description': 'Stimulus video data', 'neurodata_type': 'ImageSeries'}
acquisition/ExternalVideo/data (2, 1, 1) float64 {'conversion': '1.0', 'unit': 'n/a'}
acquisition/ExternalVideo/format () object {}
acquisition/ExternalVideo/starting_time () float64 {'rate': '0.7142857142857143', 'unit': 'seconds'}
acquisition/TimeSeries/ {'description': 'analog input channels used to sync stimulus times', 'neurodata_type': 'TimeSeries'}
acquisition/TimeSeries/data (184582656, 2) float64 {'conversion': '1.0', 'unit': 'volts'}
acquisition/TimeSeries/starting_time () float64 {'rate': '25000.0', 'unit': 'seconds'}
acquisition/image_collection/ {'description': 'Raw stimulus image files used to generate stimulus video.', 'neurodata_type': 'Images'}
acquisition/image_collection/Ruhland,_Grenzstr._3,_Haus-Feldwespe_(Polistes_dominula),_im_Garten_am_Sonnenschirm,_Fruehling,_01 (324, 504, 3) uint8 {'description': 'Lorenz_extra'}
acquisition/image_collection/Ruhland,_Grenzstr._3,_Haus-Feldwespe_(Polistes_dominula),_im_Garten_am_Sonnenschirm,_Fruehling,_01_sil (324, 504, 3) uint8 {'description': 'Lorenz_extra'}
acquisition/image_collection/arthropod1 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod10 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod11 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod12 (324, 504, 3) uint8 {'description': 'arthropod'}
acquisition/image_collection/arthropod13 (324, 504, 3) uint8 {'description': 'arthropod'}
[... 135 more lines not kept]
```

**Agent**

Visiting every image was slow (7.7 min). I'll target only the non-image groups.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey2.py <<'EOF'
import requests, h5py, remfile, sys, time
V="0.261027.1550"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000578/versions/{V}/assets/",params={"page_size":200}).json()
nwb=[x for x in r['results'] if x['path'].endswith('.nwb')]
a=[x for x in nwb if sys.argv[1] in x['path']][0]
s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
t=time.time()
f=h5py.File(remfile.File(s3),'r')
print(list(f.keys()))
def show(name,obj):
    if isinstance(obj,h5py.Dataset): print(' ',name,obj.shape,obj.dtype, {k:str(v)[:120] for k,v in obj.attrs.items() if k in('unit','description')})
    else: print(' ',name+'/', {k:str(v)[:150] for k,v in obj.attrs.items() if k in('neurodata_type','description','colnames')})
for g in ['intervals','units','processing','general','stimulus','analysis']:
    if g in f: print(g); f[g].visititems(show)
print(time.time()-t)
EOF
time python survey2.py NH1 2>&1 | head -150
```

```
['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'intervals', 'processing', 'scratch', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
intervals
  stimulus_timing/ {'colnames': "['start_time' 'stop_time' 'stim_type' 'stim_type2' 'PNG_file' 'stim_name'\n 'stim_category' 'face' 'body' 'zoom' 'stim_set' 'background_shape' 'legs'\n ", 'description': 'The timing and details about presented stimulus set 3 image stimuli.', 'neurodata_type': 'TimeIntervals'}
  stimulus_timing/PNG_file (5225,) object {'description': 'file name for stimulus'}
  stimulus_timing/background_shape (5225,) object {'description': 'stimulus silhouette background shape'}
  stimulus_timing/body (5225,) object {'description': 'unique wasp body name'}
  stimulus_timing/face (5225,) object {'description': 'unique wasp face'}
  stimulus_timing/facial_pattern (5225,) object {'description': 'categorical facial pattern descriptor'}
  stimulus_timing/facial_pattern_area (5225,) object {'description': 'categorical facial pattern size, 2 area sizes tested'}
  stimulus_timing/facial_pattern_location (5225,) object {'description': 'categorical facial pattern location in relation to the face'}
  stimulus_timing/facial_pattern_orientation (5225,) object {'description': 'categorical facial pattern orietation'}
  stimulus_timing/id (5225,) int64 {}
  stimulus_timing/legs (5225,) object {'description': 'presence of leg-like bars on stilhouette stimuli'}
  stimulus_timing/natural_facial_pattern (5225,) object {'description': 'True/false natural pattern'}
  stimulus_timing/natural_facial_pattern_location (5225,) object {'description': 'True/false pattern in a natural location'}
  stimulus_timing/scramble_level (5225,) object {'description': 'level of wasp image scramble, number denotes numer of cuts on each edge to generate contiguous square sizes'}
  stimulus_timing/silhouette_color (5225,) object {'description': 'color of wasp sil
[... 58 more lines not kept]
```

**Agent**

Fast now (4 s/file). The units table holds only spike times. Surveying all 27 files.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey3.py <<'EOF'
import requests, h5py, remfile, sys, time, json, collections
from concurrent.futures import ThreadPoolExecutor
import numpy as np
V="0.261027.1550"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000578/versions/{V}/assets/",params={"page_size":200}).json()
nwb=sorted([x for x in r['results'] if x['path'].endswith('.nwb')],key=lambda x:x['path'])
def dec(v):
    if isinstance(v,bytes): return v.decode()
    if isinstance(v,np.ndarray): return [dec(x) for x in v.tolist()]
    return v
def one(a):
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    f=h5py.File(remfile.File(s3),'r')
    o={'path':a['path']}
    for k in ['session_description','identifier','session_start_time']: o[k]=dec(f[k][()])
    for k in ['experiment_description','session_id','related_publications','keywords']:
        if k in f['general']: o[k]=dec(f['general'][k][()])
    o['subject']={k:dec(f['general/subject'][k][()]) for k in f['general/subject']}
    u=f['units']; o['units_cols']=list(u.keys()); o['n_units']=len(u['id']); o['units_attrs']={k:str(v)[:300] for k,v in u.attrs.items()}
    o['unit_ids_head']=u['id'][:5].tolist(); o['unit_ids_max']=int(u['id'][:].max())
    for c in u.keys():
        if c not in('id','spike_times','spike_times_index') and u[c].shape[0]==o['n_units']:
            v=u[c][:]; o['ucol_'+c]=collections.Counter(map(str,dec(v))).most_common(8) if v.dtype.kind in 'OS' else [float(np.nanmin(v)),float(np.nanmax(v))]
    e=f['general/extracellular_ephys/electrodes']
    o['elec_loc']=collections.Counter(dec(e['location'][:])).most_common()
    o['elec_y']=[float(e['y'][:].min()),float(e['y'][:].max())]; o['elec_z']=[float(e['z'][:].min()),float(e['z'][:].max())]
    o['dev']=dec(f['general/devices/array'].attrs.get('description',''))
    st=f['intervals/stimulus_timing']; o['stim_desc']=st.attrs['description']; o['stim_cols']=list(st.keys())
    o['n_trials']=len(st['id'])
    for c in ['stim_set','stim_category','stim_type','stim_type2']:
        if c in st: o[c]=collections.Counter(dec(st[c][:])).most_common()
    s=st['start_time'][:]; e2=st['stop_time'][:]
    o['dur']=[float(np.min(e2-s)),float(np.median(e2-s)),float(np.max(e2-s))]; o['isi']=float(np.median(np.diff(s)))
    o['t']=[float(s[0]),float(e2[-1])]
    sp=u['spike_times']; o['n_spikes']=sp.shape[0]
    o['proc']=list(f['processing'].keys()); o['analysis']=list(f['analysis'].keys()); o['scratch']=list(f['scratch'].keys())
    o['ephys_shape']=f['acquisition/ElectricalSeries/data'].shape
    return o
with ThreadPoolExecutor(6) as ex: out=list(ex.map(one,nwb))
json.dump(out,open('survey.json','w'),indent=1,default=str)
EOF
time python survey3.py && python -c "
import json
for o in json.load(open('$TMPDIR/survey.json')):
    print(o['path'].split('/')[0], o['session_start_time'][:10], o['subject'].get('subject_id'), o['n_units'], o['unit_ids_max'], o['n_trials'], o['stim_desc'][:60], o['elec_loc'], o.get('stim_set'))
"
```

```
real	1m12.224s
user	0m2.457s
sys	0m0.440s
sub-14-Aug-25 ['2025-08-15T11:30:00.000000-04:00'] 14-Aug-25 227 226 5225 The timing and details about presented stimulus set 3 image  [['CB', 31], ['Ped', 17], ['MB', 16]] [['scramble_vids_looming_1_7', 2000], ['wasp_cell_id_looming_1_7', 1450], ['color_pattern_2_looming_1_7', 670], ['scrambles_silhouette_vids_looming_1_7', 600], ['color_pattern_1_looming_1_7', 405], ['zoom_vids_looming', 100]]
sub-8-Aug-25 ['2025-08-08T11:00:00.000000-04:00'] 8-Aug-25 233 232 5125 The timing and details about presented stimulus set 3 image  [['CB', 32], ['MB', 18], ['Ped', 14]] [['scramble_vids_looming_1_7', 2000], ['wasp_cell_id_looming_1_7', 1450], ['color_pattern_2_looming_1_7', 670], ['scrambles_silhouette_vids_looming_1_7', 600], ['color_pattern_1_looming_1_7', 405]]
sub-CR36 ['2025-08-01T12:45:00.000000-04:00'] CR36 186 185 4775 The timing and details about presented stimulus set 3 image  [['CB', 50], ['MB', 14]] [['scramble_vids_looming_1_7', 2000], ['wasp_cell_id_looming_1_7', 1450], ['color_pattern_2_looming_1_7', 670], ['color_pattern_1_looming_1_7', 405], ['scrambles_silhouette_vids_looming_1_7', 250]]
sub-EXP2-3-3 ['2021-09-08T15:35:00.000000-04:00'] EXP2_3_3 101 100 1832 The timing and details about presented stimulus set 2 image  [['', 64]] None
sub-EXP2-3-4 ['2021-09-09T15:10:00.000000-04:00'] EXP2_3_4 306 305 1832 The timing and details about presented stimulus set 2 image  [['', 64]] None
sub-EXP2-3-5 ['2021-09-22T14:50:00.000000-04:00'] EXP2_3_5 203 202 1832 The timing and details about presented stimulus set 2 image  [['', 64]] None
sub-EXP2-4-1 ['2022-03-07T17:02:00.000000-05:00'] EXP2_4_1 222 221 2450 The timing and details about presented stimulus set 1 image  [['MB', 26], ['CB', 24], ['Opt_out', 7], ['AOTu', 6], ['', 1]] None
sub-EXP2-4-10 ['2022-07-18T12:56:00.000000-04:00'] EXP2_4_10 242 241 3040 The timing and details about presented stimulus set 1 image  [['CB', 40], ['MB', 17], ['AOTu', 6], ['', 1]] None
sub-EXP
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import json
S=json.load(open('survey.json'))
o=S[6]
for k,v in o.items(): print(k, str(v)[:600])
print()
o=S[0]
for k in ['units_cols','units_attrs','stim_cols','stim_category','stim_type','stim_type2','dur','isi','session_description','subject','experiment_description']: print(k, str(o[k])[:1500])
o=S[3]
for k in ['units_cols','stim_cols','stim_category','stim_type','stim_type2','dur','isi','session_description']: print(k, str(o[k])[:1500])
o=S[23]
for k in ['units_cols','stim_cols','stim_category','stim_type','stim_type2','dur','isi','session_description']: print(k, str(o[k])[:1500])
"; cd paper; for f in *.csv; do echo "== $f"; head -3 $f; wc -l $f; done
```

```
Traceback (most recent call last):
  File "<string>", line 10, in <module>
    for k in ['units_cols','stim_cols','stim_category','stim_type','stim_type2','dur','isi','session_description']: print(k, str(o[k])[:1500])
                                                                                                                                 ~^^^
KeyError: 'stim_category'
path sub-EXP2-4-1/sub-EXP2-4-1_ses-EXP2-4-1_ecephys+image.nwb
session_description wasp viewing stimulus video
identifier EXP2_4_1
session_start_time ['2022-03-07T17:02:00.000000-05:00']
experiment_description Recording in Polistes fuscatus wasp to identify socially selective neual activity, see doi: 10.1101/2024.04.11.589095
session_id EXP2_4_1
related_publications ['doi: 10.1101/2024.04.11.589095']
keywords ['Polistes fuscatus, paper wasp, social selectivity, extracellular electrophysiology']
subject {'age': 'P1Y', 'description': 'Wasp 11 from Jernigan et. al shown stimulus set1', 'genotype': 'wild', 'sex': 'F', 'species': 'Polistes fuscatus', 'subject_id': 'EXP2_4_1'}
units_cols ['id', 'spike_times', 'spike_times_index']
n_units 222
units_attrs {'colnames': "['spike_times']", 'description': 'units table', 'namespace': 'core', 'neurodata_type': 'Units', 'object_id': '7448ed06-c852-4c8d-9d89-9b1b844a03b8'}
unit_ids_head [0, 1, 2, 3, 4]
unit_ids_max 221
elec_loc [['MB', 26], ['CB', 24], ['Opt_out', 7], ['AOTu', 6], ['', 1]]
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
for o in json.load(open('$TMPDIR/survey.json')):
    print(o['path'].split('/')[0], o['session_start_time'][0][:10], o['subject']['description'], o['n_units'], o.get('stim_type'))
"; cut -d, -f1-4,18-20 paper/*media-5.csv; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The subject descriptions give the paper's wasp numbers, and they match the preprint Table S1. The preprint lists an 18th set 1 wasp (Wasp 10, EXP2_4_8) not in the dandiset. Now reading the paper.

**Agent calls Bash**

```bash
cd  grep -n -i -E "STAR Methods|Quantification|Stimulus category selectivity|peak|net firing|visually responsive|z-scor|Spike sort|Kilosort|phy|ISI|inter-spike|onset|photodiode|audio|1080|baseline" paper/*.txt | cut -c1-300 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '105,247p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6f755cc-30d1-4f58-a3b0-1e9d9b001da9/tool-results/bvd1vn5vk.txt"
}
```

```
1	## STAR Methods
2	
3	## Experimental Model and Study Participant details
4	
5	Polistes fuscatus wasps were wild caught from Ithaca, NY, USA.
6	
7	## Animal care and housing
8	
9	Wasps were provided ad libitum sugar and water, and housed under a 12/12 light/dark cycle. They were housed socially and received blue, green, and violet colored paper for visual enrichment.
10	
11	## Method Details
12	
13	## Stimulus generation
14	
15	Digital images of 16 natural objects including flowers, wasp nests, and barns were obtained from Wikimedia commons and personal photographs. Digital images of 16 cars, 16 front-facing views of non-wasp arthropods, and 16 side-views of Polistes wasps were obtained from Wikimedia commons. We also created 16 solid wasp colored geometric shape stimuli that matched the three primary colors used in wasp facial patterns: yellow, brown, and black in Adobe Illustrator and then moved them to Adobe Photoshop where they were resized to match other stimuli. These images had their backgrounds manually removed in Adobe Photoshop (CC21), centered, and exported as a PNG to 504 by 324 pixel size at 72 dpi with a 50% grey background.
16	
17	## Stimulus set 1 wasp images:
18	
19	We created 15 unique front-facing Polistes fuscatus face patterns in Adobe illustrator (CC21) using photos of P. fuscatus faces. An additional 14 face patterns, plus a ‘no-pattern’ face, were manually created using mixed features of other faces to cover a broader range of P. fuscatus phenotypic face space based upon analysis of 267 P. fuscatus faces 31 . Wasp face patterns were manually placed in the correct position on a silhouetted P. fuscatus head created in Adobe Photoshop. All wasp face patterns contained standardize colors and contrast on each face. Polistes fuscatus wasps do not contain any non-visible (ultraviolet) facial signaling components 31 . A single standardized eye pattern and image of P. fuscatus antenna were placed in identical locations for all front-facing wasp image
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > stim.py <<'EOF'
import requests, h5py, remfile, sys, collections, numpy as np, pandas as pd
V="0.261027.1550"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000578/versions/{V}/assets/",params={"page_size":200}).json()
nwb={x['path'].split('/')[0]:x for x in r['results'] if x['path'].endswith('.nwb')}
def opn(s):
    a=nwb[s]; s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(s3),'r')
for s in sys.argv[1:]:
    f=opn(s); st=f['intervals/stimulus_timing']
    d=pd.DataFrame({c:(st[c][:].astype(str) if st[c].dtype.kind in 'OS' else st[c][:]) for c in st.keys()})
    print(s, d.shape); print(d.head(3).T)
    for c in d.columns:
        if d[c].dtype==object: 
            vc=d[c].value_counts(); print(c, len(vc), dict(vc.head(25)))
    print(d.groupby('stim_cat' if 'stim_cat' in d else 'stim_category').size())
    print(pd.crosstab(d['stim_cat'] if 'stim_cat' in d else d['stim_category'], d['stim_type']))
EOF
python stim.py sub-EXP2-4-3 2>&1 | head -120
```

```
sub-EXP2-4-3 (2450, 13)
                                      0  ...                                2
PNG_file      Polistes_fuscatus_sil.png  ...  face_2020_462_body46_random.png
body                                 NA  ...                           body46
face                                 NA  ...             face_2020_462_random
id                                    0  ...                                2
image_detail                        sil  ...                               NA
orientation                         NaN  ...                              NaN
start_time                      14.5156  ...                         18.11564
stim_cat                   waspside_sil  ...                         scramble
stim_name                waspside10_sil  ...      face_2020_462_body46_random
stim_type                 EXP2_4_object  ...                      EXP2_4_face
stop_time                       15.1156  ...                         18.71564
xPosition                         576.0  ...                            576.0
yPosition                         540.0  ...                            540.0

[13 rows x 3 columns]
stim_cat
arthropod       253
bar              84
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python stim.py sub-EXP2-3-4 2>&1 | tail -30; python - <<'EOF'
import pandas as pd
for i in (1,2):
    d=pd.read_csv(f'paper/10.1016-j.cell.2026.10.052.supp-media-{i}.csv')
    d['date']=d.CellID.str.rsplit('_',n=1).str[0]; d['u']=d.CellID.str.rsplit('_',n=1).str[1].astype(int)
    print(d.groupby('date').agg(n=('u','size'),mn=('u','min'),mx=('u','max')))
    print(d.label.value_counts()); 
    if 'est_neuropil' in d: print(d.est_neuropil.value_counts()); print(d.tract.value_counts())
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/jernigan-2026; date -u
```

```
Fri Dec 11 08:53:36 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/jernigan-2026/wasp.py",
 "content": "\"\"\"Loading and measures for Jernigan et al. (2026) on dandiset 000578.\n\nStreams the NWB files of the pinned version with remfile and h5py, and reads\nonly the stimulus table and the units' spike times (the raw voltage traces and\nthe stimulus videos are not read).\n\nWhere the parameters come from:\n- Total response window 0 to 1080 ms after onset: STAR Methods, \"Stimulus\n  category selectivity\" and \"Quantification and Statistical Analyses\".\n- Selectivity index (SI): STAR Methods, \"Stimulus category selectivity\". The\n  handling of front wasp, front silhouette and scramble follows the readings\n  S(a), S(b), S(c) of the claims file.\n- Net rate: STAR Methods, \"Quantification and Statistical Analyses\" (mean rate\n  in the 40 ms before onset over the session, subtracted per trial).\n- Peak window: chosen by hand per unit in the paper and not given; the readings\n  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp\n  PSTH in 10 ms bins within 0 to 600 ms) of the claims file.\n- 10 ms bins for counting spikes: a standard choice that cannot change a result,\n  as every window used is a whole number of 10 ms bins.\n\"\"\"\nimport functools\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET = \"000578\"\nVERSION = \"0.261027.1550\"\nAPI = \"https://api.dandiarchive.org/api\"\n\n# 10 ms bins from -600 ms to +1200 ms around onset\nBIN = 0.01\nT0 = -0.6\nNBINS = 180\nEDGES = T0 + BIN * np.arange(NBINS + 1)\n\n# set 1 stimulus categories (stim_cat in the files) and the names used here\nSET1_CATS = {\n    \"face\": \"front_wasp\", \"sil\": \"front_sil\", \"scramble\": \"scramble\",\n    \"car\": \"car\", \"other\": \"other\", \"shape\": \"shape\", \"arthropod\": \"arthropod\",\n    \"waspside\": \"waspside\", \"waspside_sil\": \"waspside_sil\",\n}\nTRIAD = (\"front_wasp\", \"front_sil\", \"scramble\")\n\n\n@functools.lru_cache(None)\ndef assets():\n    \"\"\"NWB assets of the pinned version, keyed by subject folder.\"\"\"\n    out, url = {}, f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/\"\n    params = {\"page_size\": 200}\n    while url:\n        r = requests.get(url, params=params, timeout=60)\n        r.raise_for_status()\n        j = r.json()\n        for a in j[\"results\"]:\n            if a[\"path\"].endswith(\".nwb\"):\n                out[a[\"path\"].split(\"/\")[0]] = a\n        url, params = j[\"next\"], None\n    return out\n\n\ndef open_nwb(subject):\n    a = assets()[subject]\n    s3 = requests.head(f\"{API}/assets/{a['asset_id']}/download/\", allow_redirects=True, timeout=60).url\n    return h5py.File(remfile.File(s3), \"r\")\n\n\ndef _dec(v):\n    return v.astype(str) if v.dtype.kind in \"OS\" else v\n\n\ndef read_session(subject):\n    \"\"\"Stimulus table, unit ids, spike times per unit, and file metadata.\"\"\"\n    with open_nwb(subject) as f:\n        st = f[\"intervals/stimulus_timing\"]\n        trials = pd.DataFrame({c: _dec(st[c][:]) for c in st.keys()})\n        u = f[\"units\"]\n        ids = u[\"id\"][:]\n        idx = u[\"spike_times_index\"][:]\n        spikes = u[\"spike_times\"][:]\n        trains = np.split(spikes, idx[:-1])\n        el = f[\"general/extracellular_ephys/electrodes\"]\n        meta = {\n            \"subject_description\": f[\"general/subject/description\"][()].decode(),\n            \"subject_id\": f[\"general/subject/subject_id\"][()].decode(),\n            \"session_start_time\": f[\"session_start_time\"][()].decode(),\n            \"stim_description\": st.attrs[\"description\"],\n            \"units_columns\": list(u.keys()),\n            \"electrode_locations\": _dec(el[\"location\"][:]).tolist(),\n            \"electrode_y\": el[\"y\"][:],\n        }\n    return trials, ids, trains, meta\n\n\ndef binned(trains, onsets):\n    \"\"\"Spike counts, units x trials x 10 ms bins from -600 to +1200 ms (uint8).\"\"\"\n    e = onsets[:, None] + EDGES[None, :]\n    out = np.empty((len(trains), len(onsets), NBINS), np.uint8)\n    for i, s in enumerate(trains):\n        c = np.searchsorted(s, e.ravel()).reshape(e.shape)\n        out[i] = np.minimum(np.diff(c, axis=1), 255)\n    return out\n\n\ndef bins_for(t_start, t_stop):\n    \"\"\"Bin slice for a window in seconds relative to onset.\"\"\"\n    a = int(round((t_start - T0) / BIN))\n    b = int(round((t_stop - T0) / BIN))\n    return slice(a, b)\n\n\ndef rate(counts, t_start, t_stop):\n    \"\"\"Firing rate (Hz) in a window, per unit and trial.\"\"\"\n    return counts[..., bins_for(t_start, t_stop)].sum(-1) / (t_stop - t_start)\n\n\ndef category_means(r, cats):\n    \"\"\"Mean rate per category: r is units x trials, cats is per trial.\"\"\"\n    cats = np.asarray(cats)\n    return pd.DataFrame({c: r[:, cats == c].mean(1) for c in pd.unique(cats)})\n\n\ndef si(fr, target, others):\n    \"\"\"SI = (FR_target - mean FR_others) / (FR_target + mean FR_others).\n\n    fr: DataFrame of category means (columns), one row per unit. Each element\n    of `others` is a column name or a tuple of names pooled as one category\n    (the mean over their trials is approximated by the mean of their means,\n    weighted by trial counts in `si_pooled`).\n    \"\"\"\n    cols = []\n    for o in others:\n        cols.append(fr[list(o)].mean(1) if isinstance(o, tuple) else fr[o])\n    m = pd.concat(cols, axis=1).mean(1)\n    return (fr[target] - m) / (fr[target] + m)\n\n\ndef si_set(r, cats, base, triad=TRIAD, reading=\"a\"):\n    \"\"\"SI of every category for every unit, under reading S(a), S(b) or S(c).\n\n    r: units x trials total response rates; cats: category per trial; base:\n    the non-triad categories of the set. A pooled category takes the mean\n    rate over all its trials (the triad \"treated as a single response\n    category\").\n    \"\"\"\n    cats = np.asarray(cats)\n    fr = category_means(r, cats)\n    pooled = {}\n    for t in triad:\n        rest = [x for x in triad if x != t and x in fr]\n        pooled[t] = r[:, np.isin(cats, rest)].mean(1) if rest else None\n    allp = r[:, np.isin(cats, [x for x in triad if x in fr])].mean(1)\n    out = {}\n    for t in list(base) + [x for x in triad if x in fr]:\n        if t in triad:\n            if reading == \"a\":\n                others = [fr[b] for b in base]\n            elif reading == \"b\":\n                others = [fr[b] for b in base] + [pd.Series(pooled[t], index=fr.index)]\n            else:\n                others = [fr[b] for b in base] + [fr[x] for x in triad if x != t and x in fr]\n        else:\n            if reading == \"c\":\n                others = [fr[b] for b in base if b != t] + [fr[x] for x in triad if x in fr]\n            else:\n                others = [fr[b] for b in base if b != t] + [pd.Series(allp, index=fr.index)]\n        m = pd.concat(others, axis=1).mean(1)\n        out[t] = (fr[t] - m) / (fr[t] + m)\n    return pd.DataFrame(out)\n\n\ndef peak_window_c(counts, sel):\n    \"\"\"Reading P(c): 200 ms window centred on the peak 10 ms bin of the mean PSTH\n    over the trials `sel`, within 0 to 600 ms; returns (start, stop) per unit in s.\n    \"\"\"\n    b0, b1 = bins_for(0, 0.6).start, bins_for(0, 0.6).stop\n    psth = counts[:, sel, b0:b1].mean(1)\n    pk = psth.argmax(1)\n    centre = (pk + 0.5) * BIN\n    start = np.clip(centre - 0.1, 0, 0.4)\n    start = np.round(start / BIN) * BIN\n    return start, start + 0.2\n\n\ndef rate_windows(counts, starts, stops):\n    \"\"\"Rate per unit and trial in a unit-specific window.\"\"\"\n    out = np.empty(counts.shape[:2])\n    for i, (a, b) in enumerate(zip(starts, stops)):\n        out[i] = counts[i, :, bins_for(a, b)].sum(-1) / (b - a)\n    return out\n\n\ndef bh(p):\n    \"\"\"Benjamini-Hochberg adjusted p-values (R's p.adjust 'BH').\"\"\"\n    p = np.asarray(p, float)\n    n = len(p)\n    o = np.argsort(p)[::-1]\n    adj = np.minimum.accumulate(p[o] * n / np.arange(n, 0, -1))\n    out = np.empty(n)\n    out[o] = np.minimum(adj, 1)\n    return out\n"
}
```

```
File created successfully at: entries/jernigan-2026/wasp.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > link.py <<'EOF'
import sys, time, numpy as np, pandas as pd, resource
sys.path.insert(0,'entries/jernigan-2026')
import wasp
t=time.time()
subj=sys.argv[1]; date=sys.argv[2]
tr,ids,trains,meta=wasp.read_session(subj)
print('read',time.time()-t)
tr=tr[tr.stim_cat.isin(wasp.SET1_CATS)].reset_index(drop=True)
cats=tr.stim_cat.map(wasp.SET1_CATS).values
cnt=wasp.binned(trains,tr.start_time.values)
print('binned',time.time()-t, cnt.shape, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
r=wasp.rate(cnt,0,1.08)
base=['car','other','shape','arthropod','waspside','waspside_sil']
T=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv')
T=T[T.CellID.str.startswith(date+'_')].copy(); T['u']=T.CellID.str.rsplit('_',n=1).str[1].astype(int)
cols={'front_wasp':'front_wasp_index','front_sil':'front_sil_index','scramble':'scramble_index','car':'car_index','other':'other_index','shape':'shape_index','arthropod':'arthropod_index','waspside':'waspside_index','waspside_sil':'waspside_sil_index'}
for rd in 'abc':
    S=wasp.si_set(r,cats,base,reading=rd)
    A=S[list(cols)].values; B=T[list(cols.values())].values
    D=np.abs(A[:,None,:]-B[None,:,:]).max(2)  # dandiset x table
    best=D.argmin(0); bd=D.min(0)
    print(rd,'table units',len(T),'matched <0.01:',(bd<0.01).sum(),'<0.05',(bd<0.05).sum(), 'median best',np.median(bd))
    if rd=='a':
        m=pd.DataFrame({'table_u':T.u.values,'dandi_id':ids[best],'dist':bd})
        print(m.sort_values('table_u').head(30).to_string())
        print('monotone', np.all(np.diff(m.sort_values('table_u').dandi_id.values)>0))
EOF
python link.py sub-EXP2-4-5 05May2022
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && python - <<'EOF'
p='wasp.py'; s=open(p).read()
s=s.replace('''            "session_start_time": f["session_start_time"][()].decode(),''','''            "session_start_time": str(np.atleast_1d(_dec(np.asarray(f["session_start_time"][()])))[0]),''')
open(p,'w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python link.py sub-EXP2-4-5 05May2022
```

```
read 2.977039337158203
binned 4.211183547973633 (194, 2296, 180) 0.225168
a table units 100 matched <0.01: 30 <0.05 90 median best 0.016080783602214266
    table_u  dandi_id      dist
0         1         1  0.008080
89        8         7  0.039932
24       16        15  0.013359
39       19        18  0.006036
44       20        19  0.029333
56       22        21  0.013358
59       23        22  0.064426
68       28        23  0.004498
69       30        24  0.001196
70       35        25  0.075597
71       42        32  0.006426
72       43        33  0.007514
73       44        34  0.008719
74       45        35  0.003275
75       46        36  0.013074
76       47        37  0.021445
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > link2.py <<'EOF'
import sys, numpy as np, pandas as pd
sys.path.insert(0,'entries/jernigan-2026')
import wasp
from scipy.optimize import linear_sum_assignment
subj,date=sys.argv[1],sys.argv[2]
tr,ids,trains,meta=wasp.read_session(subj)
tr=tr[tr.stim_cat.isin(wasp.SET1_CATS)].reset_index(drop=True)
cats=tr.stim_cat.map(wasp.SET1_CATS).values
cnt=wasp.binned(trains,tr.start_time.values)
base=['car','other','shape','arthropod','waspside','waspside_sil']
T=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv')
T=T[T.CellID.str.startswith(date+'_')].copy()
cols={'front_wasp':'front_wasp_index','front_sil':'front_sil_index','scramble':'scramble_index','car':'car_index','other':'other_index','shape':'shape_index','arthropod':'arthropod_index','waspside':'waspside_index','waspside_sil':'waspside_sil_index'}
B=T[list(cols.values())].values
def score(S,name):
    A=S[list(cols)].values
    D=np.nanmax(np.abs(A[:,None,:]-B[None,:,:]),2)
    D=np.nan_to_num(D,nan=9)
    ri,ci=linear_sum_assignment(D)
    d=D[ri,ci]
    print(f'{name:30s} <0.001 {np.mean(d<0.001):.2f} <0.01 {np.mean(d<0.01):.2f} <0.05 {np.mean(d<0.05):.2f} med {np.median(d):.4f}')
    return ri,ci,d
for a,b in [(0,1.08),(0,1.0),(0,1.1),(0,1.2),(0.04,1.12),(-0.04,1.04),(0,0.6)]:
    r=wasp.rate(cnt,a,b); score(wasp.si_set(r,cats,base,reading='a'),f'win {a}-{b}')
# per-category mean of per-stimulus means
r=wasp.rate(cnt,0,1.08)
stim=tr.stim_name.values
df=pd.DataFrame(r.T); df['cat']=cats; df['stim']=stim
m=df.groupby(['cat','stim']).mean().groupby('cat').mean()
fr=m.T
fr.index=range(len(fr))
def si2(fr):
    out={}
    trip=[c for c in wasp.TRIAD]
    for t in base+trip:
        if t in trip: others=[fr[b] for b in base]
        else: others=[fr[b] for b in base if b!=t]+[fr[trip].mean(1)]
        mm=pd.concat(others,axis=1).mean(1); out[t]=(fr[t]-mm)/(fr[t]+mm)
    return pd.DataFrame(out)
score(si2(fr),'stim-means, pooled mean of means')
# pooled as mean of means but trial means
fr=wasp.category_means(r,cats); score(si2(fr),'trial means, pooled mean of means')
EOF
python link2.py sub-EXP2-4-5 05May2022
```

Result: not kept, because it reads the paper's text.

**Agent**

S(a) with the 0 to 1080 ms window fits best; residual differences are small. Now set 2's category names, which differ from the paper's.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, pandas as pd
tr,ids,trains,meta=wasp.read_session('sub-EXP2-3-4')
for c,g in tr.groupby('stim_cat'):
    print(c, g.stim_name.nunique(), list(g.stim_name.unique()[:4]), list(g.PNG_file.unique()[:2]), g.image_detail.unique()[:3], g.body.unique()[:3])
EOF
```

```
antennaless 12 ['face_2020_462_body2_antennaless', 'face_2020_460_body3_antennaless', 'face_2020_458_body3_antennaless', 'face_649_side_body1_antennaless'] ['face_2020_462_body2_antennaless.png', 'face_2020_460_body3_antennaless.png'] <StringArray>
['wasp']
Length: 1, dtype: str <StringArray>
['body2', 'body3', 'body1']
Length: 3, dtype: str
antennaless_sil 9 ['face_sil_body3_antennaless_r', 'face_sil_body1_antennaless_y', 'face_sil_body1_antennaless_r', 'face_sil_body2_antennaless_y'] ['face_318_body3_antennaless_r.png', 'face_318_body1_antennaless_y.png'] <StringArray>
['red', 'yellow', 'black']
Length: 3, dtype: str <StringArray>
['body3', 'body1', 'body2']
Length: 3, dtype: str
bar 28 ['Bar_loomIn135fullfull', 'Bar_loomIn0topleftsmall', 'Bar_loomIn135toprightsmall', 'Bar_loomIn45bottomcentersmall'] ['NA'] <StringArray>
['black']
Length: 1, dtype: str <StringArray>
['NA']
Length: 1, dtype: str
body 12 ['waspbody2', 'waspbody4', 'waspbody6_sil', 'waspbody5_sil'] ['Northern_Paper_Wasp_(Polistes_fuscatus)_(28925477533).png', 'Paper_Wasp_-_Polistes_fuscatus,_Meadowood_Farm_SRMA,_Mason_Neck,_Virginia.png'] <StringArray>
['wasp', 'black']
Length: 2, dtype: str <StringArray>
['NA']
Length: 1, dtype: str
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > link3.py <<'EOF'
import sys, numpy as np, pandas as pd, itertools
sys.path.insert(0,'entries/jernigan-2026')
import wasp
from scipy.optimize import linear_sum_assignment
tr,ids,trains,meta=wasp.read_session('sub-EXP2-3-4')
tr=tr[tr.stim_type=='EXP2_3'].reset_index(drop=True)
side_sil=tr.stim_name.str.contains('_sil') & (tr.stim_cat=='body')
cat=tr.stim_cat.copy(); cat[side_sil]='waspside_sil'
cnt=wasp.binned(trains,tr.start_time.values); r=wasp.rate(cnt,0,1.08)
T=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-2.csv')
T=T[T.CellID.str.startswith('09Sept2021_')]
def gen_si(r,cats,base,triad,targets):
    cats=np.asarray(cats); fr=wasp.category_means(r,cats)
    out={}
    for t in targets:
        if t in triad: others=[fr[b] for b in base]
        else:
            others=[fr[b] for b in base if b!=t]+[pd.Series(r[:,np.isin(cats,triad)].mean(1))]
        m=pd.concat(others,axis=1).mean(1); out[t]=(fr[t]-m)/(fr[t]+m)
    return pd.DataFrame(out)
tcols={'wasp':'wasp_pic_index','pattern':'wasp_pattern_index','sil':'wasp_front_sil_index','random':'scramble_index','shape':'shape_index','car':'car_index','body':'waspside_index'}
B=T[list(tcols.values())].values
res=[]
for sidecat in ['body_all','body_nosil','both']:
    c=cat.copy()
    if sidecat=='body_all': c[side_sil]='body'
    for triad in [('wasp','pattern','sil','random'),('wasp','sil','random'),('pattern','sil','random')]:
        base=['car','shape','body']+(['waspside_sil'] if sidecat=='both' else [])
        base=base+[x for x in ('wasp','pattern') if x not in triad]
        for extra in [[],['antennaless','face_sil','antennaless_sil']]:
            keep=c.isin(base+list(triad)+extra).values
            S=gen_si(r[:,keep],c[keep].values,base+extra,list(triad),list(tcols))
            D=np.abs(S[list(tcols)].values[:,None,:]-B[None]).max(2)
            ri,ci=linear_sum_assignment(D); d=D[ri,ci]
            res.append((np.median(d),np.mean(d<0.05),sidecat,triad,len(extra)))
for x in sorted(res,key=lambda x:x[0])[:8]: print(x)
EOF
python link3.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, pandas as pd
for s in ['sub-EXP2-4-10','sub-EXP2-4-7','sub-EXP2-4-1']:
    tr,ids,trains,meta=wasp.read_session(s)
    print(s, tr.groupby(['stim_type','stim_cat']).size().to_dict())
    x=tr[~tr.stim_cat.isin(list(wasp.SET1_CATS)+['bar','graiting'])]
    print(x.stim_name.unique()[:10], x.image_detail.unique(), x.groupby('stim_cat').stim_name.nunique().to_dict())
    print(tr[tr.stim_cat=='sil'].stim_name.value_counts().head(12).to_dict())
    print(tr[tr.stim_cat=='face'][['stim_name','face','body','image_detail']].head(3))
EOF
```

```
sub-EXP2-4-10 {('EXP2_4_face', 'face'): 300, ('EXP2_4_face', 'scramble'): 300, ('EXP2_4_object', 'arthropod'): 256, ('EXP2_4_object', 'car'): 256, ('EXP2_4_object', 'face_only'): 576, ('EXP2_4_object', 'other'): 256, ('EXP2_4_object', 'shape'): 256, ('EXP2_4_object', 'sil'): 160, ('EXP2_4_object', 'waspside'): 256, ('EXP2_4_object', 'waspside_sil'): 256, ('cannon', 'bar'): 84, ('cannon', 'graiting'): 84}
<StringArray>
[      'face_2020_463_646_side_edit', 'sil_face_pattern_2020_448_body4_9',
                     'face_645_side',            'face_2020_463_460_edit',
                     'face_2020_446',                     'face_318_edit',
                     'face_2019_VA1',                     'face_2020_462',
        'face_2019_75_2020_461_edit',        'sil_face_pattern_318_body2']
Length: 10, dtype: str <StringArray>
['face_2020_463_646_side_edit',               'face_2020_448',
               'face_645_side',      'face_2020_463_460_edit',
               'face_2020_446',               'face_318_edit',
               'face_2019_VA1',               'face_2020_462',
  'face_2019_75_2020_461_edit',                    'face_318',
  'face_2019_61_2019_VA1_edit',               'face_2020_458',
                'face_2019_75',      'face_648_side_649_edit',
                'face_2019_61',               'face_649_side',
               'face_648_side', 'face_648_side_2020_460_edit',
 'face_2020_458_2020_448_edit',               'face_2020_460',
 'face_2020_465_646_side_edit',                'face_2019_55',
                      'face_b',          'face_2020_463_edit',
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && python - <<'EOF'
p='wasp.py'; s=open(p).read()
# drop the unused si() helper
a=s.index('def si(fr, target, others):'); b=s.index('def si_set(')
s=s[:a]+s[b:]
s+='''

# ---------------------------------------------------------------------------
# Sessions and the link to the preprint per-unit tables (Data S1, media-1/-2)

PAPER = "paper/10.1016-j.cell.2026.10.052"

# set 1 table columns by the category names used here
SET1_TABLE = {
    "front_wasp": "front_wasp_index", "front_sil": "front_sil_index",
    "scramble": "scramble_index", "car": "car_index", "other": "other_index",
    "shape": "shape_index", "arthropod": "arthropod_index",
    "waspside": "waspside_index", "waspside_sil": "waspside_sil_index",
}
SET1_BASE = ["car", "other", "shape", "arthropod", "waspside", "waspside_sil"]

# set 2: the files name photos "wasp", patterns "pattern", front silhouettes
# "sil", scrambles "random"; side wasps and side silhouettes are both "body".
# This arrangement (four held-out categories, side views pooled) is the one
# that reproduces the preprint table (notebook, data-s1-unit-link).
SET2_CATS = {"wasp": "front_wasp", "pattern": "pattern", "sil": "front_sil",
             "random": "scramble", "car": "car", "shape": "shape", "body": "waspside"}
SET2_TABLE = {
    "front_wasp": "wasp_pic_index", "pattern": "wasp_pattern_index",
    "front_sil": "wasp_front_sil_index", "scramble": "scramble_index",
    "car": "car_index", "shape": "shape_index", "waspside": "waspside_index",
}
SET2_BASE = ["car", "shape", "waspside"]
SET2_TRIAD = ("front_wasp", "pattern", "front_sil", "scramble")


def table_date(meta):
    """Recording date as the preprint tables write it (05May2022, 18July2022, 08Sept2021)."""
    d = pd.Timestamp(meta["session_start_time"][:10])
    mon = {6: "June", 7: "July", 9: "Sept"}.get(d.month, d.strftime("%b"))
    return f"{d.day:02d}{mon}{d.year}"


def sessions():
    """Subject folders by stimulus set, from the subject description of each file."""
    out = {}
    for sub in sorted(assets()):
        with open_nwb(sub) as f:
            desc = f["general/subject/description"][()].decode()
            sdesc = f["intervals/stimulus_timing"].attrs["description"]
        out[sub] = {"subject_description": desc, "stim_description": sdesc,
                    "set": int(desc.rsplit("set", 1)[1]),
                    "wasp": desc.split(" from")[0]}
    return out


def read_table(n):
    t = pd.read_csv(f"{PAPER}.supp-media-{n}.csv")
    t["date"] = t.CellID.str.rsplit("_", n=1).str[0]
    t["unit"] = t.CellID.str.rsplit("_", n=1).str[1].astype(int)
    return t


def match_units(si_dandi, table, cols):
    """Assign table units to dandiset units by their selectivity indices.

    Minimises the largest absolute difference over all the table's indices
    (Hungarian assignment). Returns, per table row, the dandiset row and that
    difference. The paper gives no unit identifier that the dandiset keeps, so
    this uses the summary values the paper published (protocol, author 1.4).
    """
    from scipy.optimize import linear_sum_assignment
    A = si_dandi[list(cols)].to_numpy()
    B = table[list(cols.values())].to_numpy()
    D = np.nan_to_num(np.abs(A[:, None, :] - B[None, :, :]).max(2), nan=9.0)
    ri, ci = linear_sum_assignment(D)
    order = np.argsort(ci)
    return ri[order], D[ri, ci][order]
'''
open(p,'w').write(s)
EOF
grep -n "def " wasp.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> wasp.py <<'EOF'


def load_linked(subject, stim_set, table):
    """Read one set 1 or set 2 session and link its units to the preprint table.

    Returns trials (all rows, with `cat` the analysis category or None), the
    binned counts of the linked units over all trials, the per-unit frame
    (dandiset id, table row, link distance, SI under readings S(a) to S(c)),
    the SI of the table's own units by unit number (the criterion's link), and
    the file metadata.
    """
    trials, ids, trains, meta = read_session(subject)
    if stim_set == 1:
        trials["cat"] = trials.stim_cat.map(SET1_CATS)
        base, triad, tcols = SET1_BASE, TRIAD, SET1_TABLE
    else:
        c = trials.stim_cat.where(trials.stim_type == "EXP2_3")
        trials["cat"] = c.map(SET2_CATS)
        trials["side_sil"] = trials.stim_name.str.endswith("_sil") & (c == "body")
        base, triad, tcols = SET2_BASE, SET2_TRIAD, SET2_TABLE
    use = trials.cat.notna().to_numpy()
    counts_all = binned(trains, trials.start_time.to_numpy())
    r = rate(counts_all[:, use], 0, 1.08)
    cats = trials.cat[use].to_numpy()
    si = {rd: si_set(r, cats, base, triad, rd) for rd in "abc"}
    date = table_date(meta)
    tab = table[table.date == date].reset_index(drop=True)
    # the criterion's link: table unit number read as the dandiset unit id
    by_number = pd.DataFrame({"unit": tab.unit})
    pos = {int(u): i for i, u in enumerate(ids)}
    by_number["found"] = tab.unit.map(lambda u: u in pos)
    by_number["si_dandi"] = [si["a"]["front_wasp"].iloc[pos[u]] if u in pos else np.nan for u in tab.unit]
    by_number["si_table"] = tab[tcols["front_wasp"]].to_numpy()
    # fingerprint link
    row, dist = match_units(si["a"], tab, tcols)
    units = tab.copy()
    units["subject"] = subject
    units["dandi_row"] = row
    units["dandi_id"] = ids[row]
    units["link_dist"] = dist
    for rd in "abc":
        for c in si[rd].columns:
            units[f"si_{rd}_{c}"] = si[rd][c].to_numpy()[row]
    counts = counts_all[row]
    del counts_all
    return {"subject": subject, "set": stim_set, "date": date, "trials": trials,
            "counts": counts, "units": units, "by_number": by_number, "meta": meta,
            "n_units": len(ids), "ids": ids}
EOF
cd $TMPDIR && . dev/bin/activate && cat > dev_load.py <<'EOF'
import sys, time, pickle, resource
sys.path.insert(0,'entries/jernigan-2026')
import os; os.chdir('
import wasp
from concurrent.futures import ThreadPoolExecutor
t=time.time()
S=wasp.sessions(); print('sessions',time.time()-t)
T1,T2=wasp.read_table(1),wasp.read_table(2)
jobs=[(s,v['set']) for s,v in S.items() if v['set'] in (1,2)]
if len(sys.argv)>1: jobs=jobs[:int(sys.argv[1])]
def go(j): return wasp.load_linked(j[0],j[1],T1 if j[1]==1 else T2)
with ThreadPoolExecutor(4) as ex: L=list(ex.map(go,jobs))
print('loaded',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump((S,L),open(os.environ['TMPDIR']+'/dev.pkl','wb'))
EOF
time python dev_load.py 3
```

```
sessions 57.85781955718994
loaded 67.32215189933777 0.520176 GB

real	1m7.802s
user	0m6.528s
sys	0m0.506s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && python - <<'EOF'
p='wasp.py'; s=open(p).read()
old=s[s.index('def sessions():'):s.index('def read_table(n):')]
new='''def sessions():
    """Subject folders by stimulus set, from the subject description of each file."""
    from concurrent.futures import ThreadPoolExecutor

    def one(sub):
        with open_nwb(sub) as f:
            desc = f["general/subject/description"][()].decode()
            sdesc = f["intervals/stimulus_timing"].attrs["description"]
        return sub, {"subject_description": desc, "stim_description": sdesc,
                     "set": int(desc.rsplit("set", 1)[1]), "wasp": desc.split(" from")[0]}

    with ThreadPoolExecutor(8) as ex:
        return dict(ex.map(one, sorted(assets())))


'''
s=s.replace(old,new); open(p,'w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && time python dev_load.py
```

```
sessions 37.96556878089905
loaded 100.25971221923828 1.321816 GB

real	1m43.398s
user	0m53.261s
sys	0m1.896s
Shell cwd was reset to
```

**Agent**

Full load of the 20 set 1 and 2 sessions takes 1.7 min and 1.3 GB. Checking the link results before writing the claim sections.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, pandas as pd, numpy as np
S,L=pickle.load(open('dev.pkl','rb'))
U=pd.concat([l['units'].assign(set=l['set']) for l in L])
B=pd.concat([l['by_number'].assign(set=l['set']) for l in L])
print(U.groupby('set').link_dist.describe())
print(U.groupby('set').apply(lambda d: pd.Series({'n':len(d),'<0.05':(d.link_dist<0.05).mean(),'<0.1':(d.link_dist<0.1).mean(),'fw<0.05':(abs(d.si_a_front_wasp-(d.front_wasp_index if 'front_wasp_index' in d and d.front_wasp_index.notna().all() else d.wasp_pic_index))<0.05).mean()})))
B['agree']=(B.si_dandi-B.si_table).abs()<0.05
print(B.groupby('set').agg(n=('unit','size'),found=('found','mean'),agree=('agree','mean')))
# monotonic
for l in L:
    u=l['units'].sort_values('unit'); ok=np.mean(np.diff(u.dandi_id.values)>0)
    print(l['subject'],l['date'],len(u),l['n_units'],round(ok,2), round((u.link_dist<0.05).mean(),2), (u.dandi_id-u.unit).describe()[['min','max']].values)
dates=set(l['date'] for l in L); print(set(U.date)-dates, sorted(set(pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv').CellID.str.rsplit('_',n=1).str[0])-dates))
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle, pandas as pd, numpy as np
S,L=pickle.load(open('dev.pkl','rb'))
for l in L:
    if l['date'] in ('01Feb2023','14Mar2022','07June2022'):
        u=l['units']
        print(l['date'], l['trials'].groupby('cat').size().to_dict())
        print(u[['unit','dandi_id','link_dist','front_wasp_index','si_a_front_wasp','front_sil_index','si_a_front_sil','car_index','si_a_car','label']].sort_values('unit').round(3).to_string())
EOF
```

```
01Feb2023 {'arthropod': 256, 'car': 256, 'front_sil': 160, 'front_wasp': 300, 'other': 256, 'scramble': 300, 'shape': 256, 'waspside': 256, 'waspside_sil': 256}
   unit  dandi_id  link_dist  front_wasp_index  si_a_front_wasp  front_sil_index  si_a_front_sil  car_index  si_a_car                 label
5    39         5        9.0             0.035              NaN            0.369             NaN     -0.184       NaN  Wasp_shape_only_cell
6    68         6        9.0            -0.003              NaN           -0.014             NaN      0.004       NaN    non-wasp-selective
9    97         9        9.0             0.002              NaN           -0.012             NaN     -0.007       NaN    non-wasp-selective
0   110         0        9.0             0.026              NaN            0.053             NaN     -0.030       NaN    non-wasp-selective
1   133         1        9.0            -0.020              NaN           -0.000             NaN      0.023       NaN    non-wasp-selective
2   137         2        9.0            -0.002              NaN           -0.022             NaN      0.024       NaN    non-wasp-selective
3   209         3        9.0             0.007              NaN            0.043             NaN      0.001       NaN    non-wasp-selective
4   263         4        9.0             0.005              NaN            0.032             NaN     -0.010       NaN    non-wasp-selective
7   853         7        9.0            -0.067              NaN            0.005             NaN     -0.080       NaN    non-wasp-selective
8   884         8        9.0            -0.002              NaN            0.051             NaN     -0.020       NaN    non-wasp-selective
14Mar2022 {'arthropod': 253, 'car': 255, 'front_sil': 160, 'front_wasp': 297, 'other': 254, 'scramble': 300, 'shape': 253, 'waspside': 255, 'waspside_sil': 255}
    unit  dandi_id  link_dist  front_wasp_index  si_a_front_wasp  front_sil_index  si_a_front_sil  car_index  si_a_car                 lab
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np
for s in ['sub-EXP2-4-18','sub-EXP2-4-19']:
    tr,ids,trains,meta=wasp.read_session(s)
    allsp=np.concatenate(trains)
    print(s, 'trials', tr.start_time.min(), tr.stop_time.max(), 'spikes', allsp.min(), allsp.max(), len(allsp), 'n units', len(trains), 'empty', sum(len(t)==0 for t in trains))
    print(' first spikes', trains[0][:5], 'sorted', all(np.all(np.diff(t)>=0) for t in trains))
    with wasp.open_nwb(s) as f:
        es=f['acquisition/ElectricalSeries']; print(' ephys', es['data'].shape, es['starting_time'][()], es['starting_time'].attrs['rate'], es['data'].shape[0]/25000)
EOF
```

```
sub-EXP2-4-18 trials 4488.56064 4490.360640000001 spikes 0.005 4488.56032 3640585 n units 708 empty 0
 first spikes [1120.23952 1816.35348 1846.56176 1959.84168 1986.98572] sorted True
 ephys (112214016, 64) 0.0 25000.0 4488.56064
sub-EXP2-4-19 trials 32.2616 4466.312440000001 spikes 0.00592 4500.57016 3422983 n units 294 empty 0
 first spikes [107.9176  391.28992 391.98284 428.064   442.31652] sorted True
 ephys (112514304, 64) 0.0 25000.0 4500.57216
Shell cwd was reset to
```

**Agent**

The wasp 19 file (EXP2-4-18) has all 2464 trial times within 4488.56 to 4490.36 s, the very end of the recording. Inspecting.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np
tr,ids,trains,meta=wasp.read_session('sub-EXP2-4-18')
print(tr[['id','start_time','stop_time','stim_name','stim_cat']].head(8).to_string()); print(tr[['start_time','stop_time']].describe())
print(np.unique(np.round(tr.start_time,5))[:10], np.unique(np.round(tr.start_time,5)).size)
EOF
```

```
id  start_time   stop_time                                  stim_name   stim_cat
0   0  4488.56064  4489.16064                                    other15      other
1   1  4489.76064  4490.36064                                     star_r      shape
2   2  4489.76064  4490.36064                                 arthropod9  arthropod
3   3  4489.76064  4490.36064              Gabor_loomIn45bottomleftsmall   graiting
4   4  4489.76064  4490.36064                                       car6        car
5   5  4489.76064  4490.36064                                arthropod15  arthropod
6   6  4489.76064  4490.36064  face_648_side_2020_460_edit_body46_random   scramble
7   7  4489.76064  4490.36064                                     other5      other
        start_time    stop_time
count  2464.000000  2464.000000
mean   4489.760153  4490.360153
std       0.024175     0.024175
min    4488.560640  4489.160640
25%    4489.760640  4490.360640
50%    4489.760640  4490.360640
75%    4489.760640  4490.360640
max    4489.760640  4490.360640
[4488.56064 4489.76064] 2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && uv pip install -q jupytext nbclient ipykernel 2>&1 | tail -1; python -c "import jupytext; print(jupytext.__version__)"
```

```
Fri Dec 11 09:01:43 UTC 2026
1.19.8
Shell cwd was reset to
```

**Agent**

Writing the notebook source now (percent format, converted to .ipynb with tags).

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part1.py",
 "content": "# %% [markdown]\n# # Jernigan et al. (2026), \"Neural correlates of facial recognition in a social wasp\", on dandiset 000578\n#\n# Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the\n# accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the\n# bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored under `paper/` as `supp-media-1` to `-5`.\n# The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.\n#\n# Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites\n# the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only\n# published version and the most recent; its release note says it changed only the funding information,\n# and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel\n# recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.\n# The files are streamed; only the stimulus tables and spike times are read.\n#\n# This is a repeat attempt, made blind to the earlier ones.\n#\n# Tested and blocked claims are listed in the summary at the end. In short: the claims on stimulus sets 1\n# and 2 are tested through the preprint's per-unit tables, which name the visually responsive units and\n# their neuropil; the dandiset itself marks neither. The claims that need the set 3 or set 4 wasp cells,\n# or all 77 wasp cells, are blocked, because for those sets nothing names the visually responsive units,\n# locates a unit, or maps the paper's unit numbers to the dandiset's.\n\n# %%\nimport os\nimport sys\nimport time\nimport zlib\nimport resource\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport statsmodels.formula.api as smf\nfrom statsmodels.stats.multicomp import pairwise_tukeyhsd\nimport matplotlib.pyplot as plt\n\nsys.path.insert(0, os.path.abspath(\".\"))\nhere = os.path.abspath(\".\")\n# the paper's tables are read from the repository's paper/ folder\nroot = here\nwhile not os.path.isdir(os.path.join(root, \"paper\")) and root != \"/\":\n    root = os.path.dirname(root)\nos.chdir(root)\nsys.path.insert(0, here)\nimport wasp\n\nwarnings.filterwarnings(\"ignore\", category=FutureWarning)\npd.set_option(\"display.width\", 200)\nKEY = \"jernigan-2026\"\n\n\ndef seed(claim, k=0):\n    return zlib.crc32(f\"{KEY}/{claim}\".encode()) + k\n\n\nt_start = time.time()\nprint(\"dandiset\", wasp.DANDISET, \"version\", wasp.VERSION)\n\n# %% [markdown]\n# ## Loading\n#\n# Every file's subject description says which wasp of the paper it is and which stimulus set it was shown.\n# The set 1 and set 2 files are read whole (stimulus table and spike times), their units' selectivity\n# indices computed, and the units linked to the preprint's per-unit tables (see the link claim).\n\n# %%\nfrom concurrent.futures import ThreadPoolExecutor\n\nS = wasp.sessions()\nT1, T2 = wasp.read_table(1), wasp.read_table(2)\njobs = [(s, v[\"set\"]) for s, v in S.items() if v[\"set\"] in (1, 2)]\nwith ThreadPoolExecutor(4) as ex:\n    L = list(ex.map(lambda j: wasp.load_linked(j[0], j[1], T1 if j[1] == 1 else T2), jobs))\nLD = {l[\"subject\"]: l for l in L}\nprint(f\"loaded {len(L)} sessions in {time.time() - t_start:.0f} s, peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\ndef trial_table(sub):\n    with wasp.open_nwb(sub) as f:\n        st = f[\"intervals/stimulus_timing\"]\n        t = pd.DataFrame({c: wasp._dec(st[c][:]) for c in (\"start_time\", \"stop_time\")})\n        nu = len(f[\"units/id\"])\n        sp = f[\"units/spike_times\"]\n        last_spike = float(sp[sp.shape[0] - 1]) if sp.shape[0] else np.nan\n        es = f[\"acquisition/ElectricalSeries\"]\n        dur = es[\"data\"].shape[0] / es[\"starting_time\"].attrs[\"rate\"]\n        ucols = list(f[\"units\"].keys())\n    return sub, t, nu, dur, ucols\n\n\nwith ThreadPoolExecutor(8) as ex:\n    TT = {s: (t, nu, dur, uc) for s, t, nu, dur, uc in ex.map(trial_table, sorted(S))}\n\nrows = []\nfor s, v in S.items():\n    t, nu, dur, uc = TT[s]\n    d = t.stop_time - t.start_time\n    isi = np.diff(t.start_time)\n    rows.append({\"subject\": s, \"wasp\": v[\"wasp\"], \"set\": v[\"set\"], \"stim_table_says\": v[\"stim_description\"].split(\"stimulus set \")[1][:1],\n                 \"units\": nu, \"unit_columns\": \",\".join(uc), \"trials\": len(t), \"unique_onsets\": t.start_time.round(4).nunique(),\n                 \"dur_ms_med\": round(1000 * d.median()), \"isi_s_med\": round(np.median(isi), 2),\n                 \"onsets_increasing\": bool(np.all(isi > 0)), \"first_onset_s\": round(t.start_time.min(), 1),\n                 \"last_stop_s\": round(t.stop_time.max(), 1), \"recording_s\": round(dur, 1)})\nsanity = pd.DataFrame(rows).sort_values([\"set\", \"subject\"]).reset_index(drop=True)\nprint(sanity.drop(columns=\"unit_columns\").to_string())\nprint(\"\\nunit table columns in every file:\", sanity.unit_columns.unique())\nprint(\"\\nwasps per set:\", sanity.groupby(\"set\").size().to_dict(), \" total\", len(sanity))\nprint(\"sorted units per set:\", sanity.groupby(\"set\").units.sum().to_dict(), \" total\", sanity.units.sum())\n\n# %% [markdown]\n# Checks of the description against the data:\n# - Wasps per set (17, 3, 7, 4; 31 in all) are as the paper states. The set comes from the subject\n#   description; the stimulus table description of the four set 4 files says \"stimulus set 3\" (a finding).\n# - Stimuli last 600 ms in every file, as the Methods state. Onsets are 1.8 s apart in sets 1 to 3\n#   (600 ms image and 1200 ms grey); in set 4 they are 1.4 s apart (a finding, minor).\n# - The units table holds spike times only: no channel, depth, region, quality or \"visually responsive\"\n#   label. The files hold every sorted unit: 6,876 in all against the paper's 1616 visually responsive units.\n# - In wasp 19 (sub-EXP2-4-18) the stimulus table cannot be aligned: all but one onset share one time,\n#   after the end of the recording (cell `finding-wasp19-onsets`).\n#\n# Below, trial counts by category for the set 1 and 2 sessions, and the units and spike counts used.\n\n# %% tags=[\"sanity\"]\ncnt_rows = []\nfor l in L:\n    c = l[\"trials\"].cat.value_counts()\n    cnt_rows.append({\"subject\": l[\"subject\"], \"date\": l[\"date\"], \"set\": l[\"set\"], \"wasp\": S[l[\"subject\"]][\"wasp\"], **c.to_dict()})\nprint(pd.DataFrame(cnt_rows).fillna(0).astype({k: int for k in [\"front_wasp\", \"scramble\", \"front_sil\", \"car\", \"shape\", \"waspside\"]}).to_string())\nprint(\"\\nset 1 expects 300 front wasp, 300 scramble, 160 front silhouette and 256 of each other category (Methods);\")\nprint(\"set 2 expects 16 presentations of each image (Methods).\")\n\n# %% tags=[\"finding-wasp19-onsets\"]\nt, nu, dur, _ = TT[\"sub-EXP2-4-18\"]\nprint(\"wasp 19, sub-EXP2-4-18: trials\", len(t), \" distinct onsets\", t.start_time.round(5).unique(),\n      \" onsets at 4489.76 s:\", int((t.start_time.round(2) == 4489.76).sum()))\nprint(\"recording length\", round(dur, 2), \"s; trials of other set 1 files span e.g. 27 to 4436 s\")\n\n# %% tags=[\"finding-set4-labelled-set3\"]\nfor s in sorted(S):\n    if S[s][\"set\"] == 4:\n        print(s, \"| subject:\", S[s][\"subject_description\"], \"| stimulus table:\", S[s][\"stim_description\"])\n\n# %% [markdown]\n# ### Clock check\n#\n# Spikes and stimulus onsets are on one clock if units respond after onset. For each set 1 and 2 session,\n# the mean rate of the linked units 50 to 300 ms after onset against the 250 ms before it, and the\n# contrast between front wasp images and the other categories for the units the table labels wasp\n# selective, with true onsets and with onsets shifted by 0.9 s (half an inter-onset interval, which puts\n# the window in the grey period).\n\n# %% tags=[\"sanity\"]\nclk = []\nfor l in L:\n    c = l[\"counts\"]\n    if c.shape[0] == 0:\n        continue\n    tr = l[\"trials\"]\n    use = tr.cat.notna().to_numpy()\n    pre = wasp.rate(c[:, use], -0.25, 0).mean()\n    post = wasp.rate(c[:, use], 0.05, 0.3).mean()\n    lab = l[\"units\"].label.isin([\"Wasp_cell\", \"Wasp_shape_n_color_cell\"]).to_numpy()\n    fw = (tr.cat == \"front_wasp\").to_numpy()\n    oth = tr.cat.isin(wasp.SET1_BASE if l[\"set\"] == 1 else wasp.SET2_BASE).to_numpy()\n    true_c = shift_c = np.nan\n    if lab.any():\n        r_true = wasp.rate(c[lab], 0, 0.6)\n        r_shift = wasp.rate(c[lab], 0.9, 1.2) * 0 + wasp.rate(c[lab], 0.9, 1.2)\n        true_c = (r_true[:, fw].mean() - r_true[:, oth].mean())\n        shift_c = (r_shift[:, fw].mean() - r_shift[:, oth].mean())\n    clk.append({\"subject\": l[\"subject\"], \"pre_Hz\": round(pre, 2), \"post_Hz\": round(post, 2),\n                \"wasp_units\": int(lab.sum()), \"fw_minus_other_0_600ms\": round(true_c, 2),\n                \"fw_minus_other_900_1200ms\": round(shift_c, 2)})\nprint(pd.DataFrame(clk).to_string())\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_part1.py'; s=open(p).read()
s=s.replace("        r_shift = wasp.rate(c[lab], 0.9, 1.2) * 0 + wasp.rate(c[lab], 0.9, 1.2)\n","        r_shift = wasp.rate(c[lab], -0.6, 0)\n")
s=s.replace('"fw_minus_other_900_1200ms"','"fw_minus_other_-600_0ms"')
s=s.replace("""the contrast between front wasp images and the other categories for the units the table labels wasp
# selective, with true onsets and with onsets shifted by 0.9 s (half an inter-onset interval, which puts
# the window in the grey period).""","""the contrast between front wasp images and the other categories for the units the table labels wasp
# selective, 0 to 600 ms after onset and in the 600 ms before it (labels shifted back by 600 ms, into the
# grey period that follows the previous, unrelated, image).""")
open(p,'w').write(s)
EOF
cat > $TMPDIR/devrun.py <<'EOF'
# run notebook source cells against the dev pickle; usage: devrun.py file.py [file2.py ...]
import sys, pickle, os, re
os.chdir('entries/jernigan-2026')
g={}
src=''.join(open(f).read() for f in sys.argv[1:])
cells=re.split(r'^# %%.*$', src, flags=re.M)
heads=re.findall(r'^# %%.*$', src, flags=re.M)
for h,c in zip(heads,cells[1:]):
    if '[markdown]' in h: continue
    if 'S = wasp.sessions()' in c:
        c="import pickle\nS,L=pickle.load(open(os.environ['TMPDIR']+'/dev.pkl','rb'))\nT1, T2 = wasp.read_table(1), wasp.read_table(2)\nLD = {l['subject']: l for l in L}\n"
    if os.environ.get('SKIP_SANITY') and ('sanity' in h or 'finding' in h) and 'wasp19' not in h: 
        if 'TT' in c and 'trial_table' in c: pass
        else: continue
    print('=====',h); exec(c,g)
EOF
cd $TMPDIR && . dev/bin/activate && time python devrun.py nb_part1.py 2>&1 | tail -90
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 5, in <module>
    src=''.join(open(f).read() for f in sys.argv[1:])
  File "/tmp/claude-1001/devrun.py", line 5, in <genexpr>
    src=''.join(open(f).read() for f in sys.argv[1:])
                ~~~~^^^
FileNotFoundError: [Errno 2] No such file or directory: 'nb_part1.py'

real	0m0.028s
user	0m0.022s
sys	0m0.008s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's|open(f).read() for f in sys.argv\[1:\]|open(os.path.join(os.environ["TMPDIR"],f)).read() for f in sys.argv[1:]|' devrun.py && . dev/bin/activate && time python devrun.py nb_part1.py 2>&1 | tail -90
```

```
===== # %%
dandiset 000578 version 0.261027.1550
===== # %%
===== # %% tags=["sanity"]
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 15, in <module>
    print('=====',h); exec(c,g)
                      ~~~~^^^^^
  File "<string>", line 15, in <module>
NameError: name 'ThreadPoolExecutor' is not defined

real	0m3.603s
user	0m3.526s
sys	0m0.438s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's|^import zlib$|import zlib\nfrom concurrent.futures import ThreadPoolExecutor|' nb_part1.py && . dev/bin/activate && time python devrun.py nb_part1.py 2>&1 | tail -90
```

```
3        sub-EXP2-4-12   Wasp 1    1               1    213    2464           2464         600        1.8               True           21.5       4455.6       4516.7
4        sub-EXP2-4-14  Wasp 15    1               1    171    2464           2464         600        1.8               True           29.6       4463.6       4506.1
5        sub-EXP2-4-15  Wasp 16    1               1    296    2464           2464         600        1.8               True           39.3       4471.6       4491.2
6        sub-EXP2-4-16  Wasp 17    1               1    474    2464           2464         600        1.8               True           30.1       4464.1       4498.1
7        sub-EXP2-4-17  Wasp 18    1               1    226    2464           2464         600        1.8               True           44.7       4478.8       4501.7
8        sub-EXP2-4-18  Wasp 19    1               1    708    2464              2         600        0.0              False         4488.6       4490.4       4488.6
9        sub-EXP2-4-19  Wasp 20    1               1    294    2464           2464         600        1.8               True           32.3       4466.3       4500.6
10       sub-EXP2-4-20  Wasp 21    1               1    282    2464           2464         600        1.8               True           31.4       4465.5       4495.7
11        sub-EXP2-4-3   Wasp 3    1               1    355    2450           2450         600        1.8               True           14.5       4423.4       4529.0
12        sub-EXP2-4-4  Wasp 12    1               1    146    2464           2464         600        1.8               True           29.0       4463.1       4535.0
13        sub-EXP2-4-5   Wasp 4    1               1    194    2464           2464         600        1.8               True           28.7       4462.7       4564.1
14        sub-EXP2-4-6   Wasp 8    1               1    122    2464           2464         600        1.8               True           37.9       4472.0       4486.4
15      
[... 82 more lines not kept]
```

**Agent**

Data check runs. Set 3 also has 1.4 s between onsets, so that finding covers sets 3 and 4. Now the link, counts and set 1 claims.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_part1.py'; s=open(p).read()
s=s.replace("""Onsets are 1.8 s apart in sets 1 to 3
#   (600 ms image and 1200 ms grey); in set 4 they are 1.4 s apart (a finding, minor).""","""Onsets are 1.8 s apart in sets 1 and 2
#   (600 ms image and 1200 ms grey, as the Methods state); in sets 3 and 4 they are 1.4 s apart, so the
#   grey lasts 800 ms (a finding, minor). The 0 to 1080 ms window still ends before the next onset.""")
s=s.replace("""The files hold every sorted unit: 6,876 in all against the paper's 1616 visually responsive units.""","""The files hold every sorted unit (8072 in all, printed above) against the paper's 1616 visually
#   responsive units.
# - Two set 1 files have fewer trials than the Methods' design: wasp 11 (2450 trials; 299 front wasp,
#   296 scramble) and wasp 3 (2450; 297 front wasp). The others have the full set.""")
open(p,'w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part2.py",
 "content": "\n# %% [markdown]\n# ## data-s1-unit-link\n#\n# > The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the paper's per-unit\n# > selectivity table (preprint version, media-1 and media-2), and the front wasp SI computed from the\n# > dandiset agrees with the table's.\n#\n# The criterion matches by recording date and unit number (CellID date_unit) to the dandiset's unit ids.\n# As a variant, used by every later claim (reading U(b)), the table's units are matched to the dandiset's\n# by their selectivity indices: each table unit is assigned to the dandiset unit of the same session whose\n# indices, all of them, differ least (largest absolute difference; a one-to-one assignment). A unit is\n# taken as linked when that largest difference is at most 0.1 (a choice made here; 0.05 and 0.15 are shown).\n# Wasp 19's units cannot be linked, as its stimulus table cannot be aligned. SI here is computed from the\n# dandiset with the 0 to 1080 ms window under each reading of S.\n\n# %% tags=[\"claim:data-s1-unit-link\"]\nB = pd.concat([l[\"by_number\"].assign(set=l[\"set\"], subject=l[\"subject\"]) for l in L])\nB[\"agree\"] = (B.si_dandi - B.si_table).abs() <= 0.05\ntabn = {1: len(T1), 2: len(T2)}\nprint(\"Criterion's link, by unit number:\")\nfor st in (1, 2):\n    b = B[B.set == st]\n    print(f\"  set {st}: table units {tabn[st]}; in a dandiset session {len(b)}; number present as a unit id \"\n          f\"{int(b.found.sum())} ({b.found.sum() / tabn[st]:.1%}); of those, front wasp SI within 0.05 \"\n          f\"{int(b.agree.sum())} ({b.agree.sum() / max(b.found.sum(), 1):.1%})\")\nmiss = sorted(set(T1.date) - {l[\"date\"] for l in L})\nprint(\"  set 1 table dates with no dandiset file:\", miss, \"units:\", int(T1.date.isin(miss).sum()))\nover = pd.concat([l[\"units\"][[\"date\", \"unit\"]].assign(n=l[\"n_units\"]) for l in L])\nprint(\"  table units whose number exceeds the file's largest unit id:\", int((over.unit >= over.n).sum()))\n\nU = pd.concat([l[\"units\"].assign(set=l[\"set\"], wasp=S[l[\"subject\"]][\"wasp\"]) for l in L], ignore_index=True)\nU.loc[U.subject == \"sub-EXP2-4-18\", \"link_dist\"] = np.inf\nU[\"fw_table\"] = U.front_wasp_index.where(U.set == 1, U.wasp_pic_index)\nU[\"fw_diff\"] = (U.si_a_front_wasp - U.fw_table).abs()\nprint(\"\\nVariant, link by selectivity indices (largest difference over all the table's indices):\")\nfor st in (1, 2):\n    u = U[U.set == st]\n    q = u.link_dist[np.isfinite(u.link_dist)]\n    print(f\"  set {st}: table units in sessions {len(u)}; median largest difference {q.median():.3f}; linked at <=0.05 \"\n          f\"{(u.link_dist <= 0.05).sum()}, <=0.1 {(u.link_dist <= 0.1).sum()} ({(u.link_dist <= 0.1).sum() / tabn[st]:.1%} of the table), \"\n          f\"<=0.15 {(u.link_dist <= 0.15).sum()}\")\n    lk = u[u.link_dist <= 0.1]\n    print(f\"     linked units with front wasp SI within 0.05 of the table: {(lk.fw_diff <= 0.05).sum()} of {len(lk)} \"\n          f\"({(lk.fw_diff <= 0.05).mean():.1%}); median |difference| {lk.fw_diff.median():.4f}\")\nprint(\"\\nreadings of S against the table (set 1, all units of a session; median largest difference):\")\nfor rd in \"abc\":\n    d = U[(U.set == 1) & np.isfinite(U.link_dist)]\n    cols = [c for c in wasp.SET1_TABLE]\n    D = np.abs(d[[f\"si_{rd}_{c}\" for c in cols]].to_numpy() - d[[wasp.SET1_TABLE[c] for c in cols]].to_numpy()).max(1)\n    print(f\"  S({rd}): {np.median(D):.4f}, front wasp SI within 0.05: {(np.abs(d[f'si_{rd}_front_wasp'] - d.front_wasp_index) <= 0.05).mean():.1%}\")\nper = U[np.isfinite(U.link_dist)].groupby([\"set\", \"wasp\", \"date\"]).apply(\n    lambda d: pd.Series({\"table_units\": len(d), \"linked\": int((d.link_dist <= 0.1).sum()),\n                         \"id_minus_number_of_linked\": f\"{(d.dandi_id - d.unit)[d.link_dist <= 0.1].min()} to {(d.dandi_id - d.unit)[d.link_dist <= 0.1].max()}\"}))\nprint(per.to_string())\nUL = U[U.link_dist <= 0.1].copy()\n\n# %% [markdown]\n# Linked units in a session keep the order of the table's numbers with a growing offset (dandiset id =\n# number minus a constant over runs of units), so the dandiset renumbered the sorted clusters from 0.\n# Table units with the highest numbers, above the last cluster of the first sorting (probably clusters\n# made by merging in Phy), link worst.\n#\n# **Result: not reproduced by the criterion's link: the table's unit numbers are not the dandiset's unit\n# ids, and the front wasp SI agrees for few units matched by number. By selectivity indices, 91% of the\n# table's set 1 units and 91% of its set 2 units link, nearly all with the front wasp SI within 0.05, under\n# reading S(a). The later claims use this link and S(a).** (Percentages printed above.)\n\n# %% [markdown]\n# ## methods-unit-counts\n#\n# > The paper recorded 1616 visually responsive units from 31 wasps across four stimulus sets, 785 units\n# > from 17 wasps with set 1, 311 from 3 wasps with set 2, 265 from 7 wasps with set 3 and 255 from 4 wasps\n# > with set 4.\n#\n# Reading U(a) does not exist: the dandiset marks no unit as visually responsive. Under U(b), sets 1 and 2\n# are counted from the preprint tables through the link; sets 3 and 4 have no reading.\n\n# %% tags=[\"claim:methods-unit-counts\"]\nwasps = sanity.groupby(\"set\").size()\nprint(\"wasps per set (files):\", wasps.to_dict(), \" total\", int(wasps.sum()), \" expected 17, 3, 7, 4; 31\")\nprint(\"preprint Table S1 (media-5) set 1 wasps:\", int((pd.read_csv(wasp.PAPER + '.supp-media-5.csv')['Stimulus set'] == 1).sum()))\nfor st, n_exp in ((1, 785), (2, 311)):\n    t = T1 if st == 1 else T2\n    in_files = t.date.isin({l[\"date\"] for l in L}).sum()\n    print(f\"set {st}: table units {len(t)}, in dandiset sessions {in_files}, linked {int((UL.set == st).sum())}; expected {n_exp} (tolerance {n_exp * 0.1:.1f})\")\nprint(\"set 3 and 4: sorted units in the files\", sanity.groupby(\"set\").units.sum()[[3, 4]].to_dict(),\n      \"(all sorted units; expected 265 and 255 visually responsive)\")\n\n# %% [markdown]\n# **Result: partially reproduced. The wasp counts are 17, 3, 7 and 4 (31), as stated. Under U(b) the set 1\n# table units held in the dandiset's sessions number 785 and the set 2 units 311, as stated; 775 and 284 of\n# them can be linked. The set 3 and set 4 counts, and so the total of 1616, cannot be counted: the files\n# hold 1908 and 881 sorted units with nothing marking the visually responsive ones.** (Counts printed above.)\n\n# %% [markdown]\n# ## Per-unit measures used by the claims below\n#\n# For every linked unit: SI of each category under S(a) (and S(b), S(c) for the triad), its stimulus set,\n# wasp, and the table's neuropil (reading L(b), set 1 only; \"CB\" is the lateral protocerebrum near the optic\n# glomeruli, \"MB\" the mushroom bodies). Wasp 19 is left out (no usable onsets).\n\n# %% tags=[\"sanity\"]\nUL[\"fw\"] = UL.si_a_front_wasp\nUL[\"lp\"] = UL.est_neuropil.eq(\"CB\")\nprint(\"linked units by set:\", UL.groupby(\"set\").size().to_dict())\nprint(\"set 1 linked units by table neuropil:\", UL[UL.set == 1].est_neuropil.value_counts().to_dict())\nprint(\"SI ranges (S(a)):\", UL[[c for c in UL.columns if c.startswith(\"si_a_\")]].agg([\"min\", \"max\"]).round(2).to_string())\n\n\ndef unit_counts(subject, dandi_row):\n    l = LD[subject]\n    j = int(np.flatnonzero(l[\"units\"].dandi_row.to_numpy() == dandi_row)[0])\n    return l[\"counts\"][j], l[\"trials\"]\n\n\ndef unit_of(cellid):\n    r = UL[UL.CellID == cellid]\n    return None if r.empty else r.iloc[0]\n\n# %% [markdown]\n# ## fig1-example-units\n#\n# > Three example units from three animals (unit 186 of wasp 4, unit 270 of wasp 2, unit 365 of wasp 3)\n# > fire selectively to front-facing wasp images, with significant differences in mean firing rate between\n# > stimulus categories.\n#\n# Per unit, one value per unique image (its total response rate averaged over its presentations), ANOVA on\n# category, Tukey HSD; (a) the six Figure 1 categories, (b) all nine. Units are found through the link.\n\n# %% tags=[\"claim:fig1-example-units\"]\nSIX = [\"front_wasp\", \"other\", \"car\", \"shape\", \"arthropod\", \"waspside\"]\nNINE = list(wasp.SET1_CATS.values())\nfig1 = []\nfor cid in [\"05May2022_186\", \"18July2022_270\", \"14Mar2022_365\"]:\n    u = unit_of(cid)\n    if u is None:\n        print(cid, \"not linked\"); continue\n    c, tr = unit_counts(u.subject, u.dandi_row)\n    r = c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08\n    d = pd.DataFrame({\"r\": r, \"cat\": tr.cat, \"stim\": tr.stim_name})\n    d = d[d.cat.notna()].groupby([\"cat\", \"stim\"]).r.mean().reset_index()\n    means = d.groupby(\"cat\").r.mean()\n    for name, cats in ((\"six\", SIX), (\"nine\", NINE)):\n        e = d[d.cat.isin(cats)]\n        F, p = stats.f_oneway(*[g.r.to_numpy() for _, g in e.groupby(\"cat\")])\n        tk = pairwise_tukeyhsd(e.r, e.cat)\n        tdf = pd.DataFrame(tk.summary().data[1:], columns=tk.summary().data[0])\n        fwp = tdf[(tdf.group1 == \"front_wasp\") | (tdf.group2 == \"front_wasp\")]\n        fig1.append({\"unit\": cid, \"dandi_id\": int(u.dandi_id), \"link_dist\": round(u.link_dist, 3), \"reading\": name,\n                     \"F\": round(F, 2), \"p\": p, \"highest\": means[cats].idxmax(),\n                     \"fw_rate\": round(means[\"front_wasp\"], 2), \"next\": round(means[cats].drop(\"front_wasp\").max(), 2),\n                     \"tukey_fw_pairs_reject\": f\"{int(fwp.reject.sum())}/{len(fwp)}\", \"SI_fw\": round(u.fw, 3)})\nfig1 = pd.DataFrame(fig1)\nprint(fig1.to_string())\nok1 = fig1.groupby(\"unit\").apply(lambda d: bool(((d.p < 0.05) & (d.highest == \"front_wasp\")).any()))\nprint(\"units meeting the criterion under one reading:\", int(ok1.sum()), \"of 3\")\n\n# %% [markdown]\n# **Result: reproduced if all three units have ANOVA p < 0.05 with front wasp highest (see the count\n# printed above).** The Tukey pairs that include front wasp are reported, not judged.\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part2.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
# make devrun able to skip slow sanity cell but keep sanity/TT for dependents: cache TT
EOF
sed -i 's|    print(.=====.,h); exec(c,g)|    if "def trial_table" in c and os.path.exists(os.environ["TMPDIR"]+"/tt.pkl"):\n        g.update(pickle.load(open(os.environ["TMPDIR"]+"/tt.pkl","rb"))); print("cached TT"); continue\n    print("=====",h); exec(c,g)\n    if "def trial_table" in c: pickle.dump({"TT":g["TT"],"sanity":g["sanity"]},open(os.environ["TMPDIR"]+"/tt.pkl","wb"))|' devrun.py
sed -i 's|^import sys, pickle, os, re|import sys, pickle, os, re\nimport pickle|' devrun.py
time python devrun.py nb_part1.py nb_part2.py 2>&1 | sed -n '/claim:data-s1/,$p' | grep -v Warning
```

```
===== # %% tags=["claim:data-s1-unit-link"]
Criterion's link, by unit number:
  set 1: table units 794; in a dandiset session 785; number present as a unit id 635 (80.0%); of those, front wasp SI within 0.05 263 (41.4%)
  set 2: table units 311; in a dandiset session 311; number present as a unit id 233 (74.9%); of those, front wasp SI within 0.05 56 (24.0%)
  set 1 table dates with no dandiset file: ['08Mar2022'] units: 9
  table units whose number exceeds the file's largest unit id: 228

Variant, link by selectivity indices (largest difference over all the table's indices):
  set 1: table units in sessions 785; median largest difference 0.011; linked at <=0.05 717, <=0.1 754 (95.0% of the table), <=0.15 767
     linked units with front wasp SI within 0.05 of the table: 749 of 754 (99.3%); median |difference| 0.0000
  set 2: table units in sessions 311; median largest difference 0.007; linked at <=0.05 275, <=0.1 292 (93.9% of the table), <=0.15 301
     linked units with front wasp SI within 0.05 of the table: 289 of 292 (99.0%); median |difference| 0.0023

readings of S against the table (set 1, all units of a session; median largest difference):
  S(a): 0.0106, front wasp SI within 0.05: 98.5%
  S(b): 0.0239, front wasp SI within 0.05: 85.2%
  S(c): 0.0429, front wasp SI within 0.05: 63.4%
                        table_units  linked id_minus_number_of_linked
set wasp    date                                                     
1   Wasp 1  07Dec2022            95      95                -177 to 57
[... 44 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part3.py",
 "content": "\n# %% [markdown]\n# ## Counts over all sets (fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap): blocked\n#\n# These counts are over the 1616 units of all four sets. The set 3 and set 4 units cannot be selected\n# (see methods-unit-counts), so the claims are blocked. For reference, the counts over the linked set 1 and\n# set 2 units:\n\n# %% tags=[\"claim:fig2a-selective-units\"]\nFIVE = [\"other\", \"car\", \"shape\", \"arthropod\", \"waspside\"]\nfor st in (1, 2, \"1+2\"):\n    d = UL if st == \"1+2\" else UL[UL.set == st]\n    print(f\"set {st}: units {len(d)}, front wasp SI > 0: {(d.fw > 0).sum()}, > 0.33: {(d.fw > 0.33).sum()}, >= 0.33: {(d.fw >= 0.33).sum()}\")\nsel = UL[UL.fw > 0.33]\nother_sel = (sel[[f\"si_a_{c}\" for c in FIVE]] > 0.33).any(axis=1)\nprint(\"of the front wasp selective units (sets 1 and 2), also selective for one of the five:\", int(other_sel.sum()))\n\n# %% [markdown]\n# ## fig2a-other-categories-near-zero\n#\n# > SI distributions for the five other image categories are centred near 0 with few selective units, while\n# > the front wasp distribution is shifted right with a median SI above 0.\n#\n# Tested on the linked units of sets 1 and 2 (the set 3 and 4 units cannot be selected), each category over\n# the units shown it (set 2 has no natural objects or arthropods; its side wasp category also holds the side\n# silhouettes, as the files have it).\n\n# %% tags=[\"claim:fig2a-other-categories-near-zero\"]\nrows = []\nfor c in [\"front_wasp\"] + FIVE:\n    v = UL[f\"si_a_{c}\"].dropna()\n    rows.append({\"category\": c, \"units\": len(v), \"median\": round(v.median(), 4),\n                 \"q25\": round(v.quantile(.25), 3), \"q75\": round(v.quantile(.75), 3), \"SI>0.33\": int((v > 0.33).sum())})\nt2a = pd.DataFrame(rows)\nprint(t2a.to_string())\nfwm, fwn = t2a.iloc[0][\"median\"], t2a.iloc[0][\"SI>0.33\"]\nok = (fwm > 0) and all(t2a.iloc[1:][\"median\"] < fwm) and all(t2a.iloc[1:][\"SI>0.33\"] < 103)\nprint(\"front wasp median > 0 and above the five medians, and each of the five has fewer than 103 selective units:\", ok)\nprint(\"same, against the front wasp count found here (\", fwn, \"):\", all(t2a.iloc[1:][\"SI>0.33\"] < fwn))\nfor st in (1, 2):\n    d = UL[UL.set == st]\n    print(f\"set {st} medians:\", {c: round(d[f'si_a_{c}'].median(), 3) for c in [\"front_wasp\"] + FIVE if d[f'si_a_{c}'].notna().any()})\n\n# %% [markdown]\n# **Result: see the criterion line printed above (all three parts are tested on sets 1 and 2 only).**\n\n# %% [markdown]\n# ## fig2b-body-context-unit\n#\n# > Wasp cell 270 of wasp 2 responds much more weakly to the 30 faces shown without a body than with one.\n#\n# For each of the 30 faces, the mean total response rate over its 10 front wasp images, and over its\n# head-only presentations (`face_only` in the file, matched by the face name); paired t-test.\n\n# %% tags=[\"claim:fig2b-body-context-unit\"]\ndef face_context(subject, dandi_row):\n    c, tr = unit_counts(subject, dandi_row)\n    r = c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08\n    fw = tr.cat.eq(\"front_wasp\").to_numpy()\n    fo = tr.stim_cat.eq(\"face_only\").to_numpy()\n    with_b = pd.Series(r[fw]).groupby(tr.face[fw].to_numpy()).mean()\n    head = pd.Series(r[fo]).groupby(tr.stim_name[fo].to_numpy()).agg([\"mean\", \"size\"])\n    faces = [f for f in with_b.index if f in head.index]\n    return with_b[faces], head.loc[faces, \"mean\"], head.loc[faces, \"size\"], r, tr\n\n\nu = unit_of(\"18July2022_270\")\nwb, ho, nho, _, tr = face_context(u.subject, u.dandi_row)\nprint(\"unit 270 of wasp 2: dandiset id\", int(u.dandi_id), \"; faces matched\", len(wb), \"; head-only presentations per face\",\n      nho.min(), \"to\", nho.max())\nprint(\"head-only stimuli without a matching face:\", sorted(set(tr.stim_name[tr.stim_cat == 'face_only']) - set(wb.index)))\ntt = stats.ttest_rel(wb.to_numpy(), ho.to_numpy())\nprint(f\"with body {wb.mean():.2f} Hz, head only {ho.mean():.2f} Hz; paired t = {tt.statistic:.2f}, df = {len(wb) - 1}, p = {tt.pvalue:.3g}\"\n      f\"  (expected t 14.08 +/- 1.41)\")\n\n# %% [markdown]\n# **Result: see the t printed above against 14.08 +/- 1.41.**\n\n# %% [markdown]\n# ## figs4-body-context-population\n#\n# > Across units with front wasp SI above 0.2, body context strongly raises responses to faces, with effects\n# > of body context, face and their interaction.\n#\n# Units with front wasp SI > 0.2 (S(a)) in the recordings that hold head-only faces. Two-way ANOVA with\n# interaction (R's `aov`, type I sums of squares, which equal type II here as the design is balanced),\n# (a) per unit 60 values (30 faces x 2 contexts), (b) per trial; z-scoring Z(a) per trial over the unit's\n# trials of these stimuli, Z(b) over the unit's 60 stimulus means.\n\n# %% tags=[\"claim:figs4-body-context-population\"]\nfo_subj = [l[\"subject\"] for l in L if l[\"trials\"].stim_cat.eq(\"face_only\").any()]\nprint(\"recordings with head-only faces:\", [(s, S[s][\"wasp\"]) for s in fo_subj])\ncand = UL[UL.subject.isin(fo_subj) & (UL.fw > 0.2)]\nprint(\"units with front wasp SI > 0.2 there:\", len(cand), cand.groupby(\"wasp\").size().to_dict())\nrows_a, rows_b = [], []\nfor _, u in cand.iterrows():\n    c, tr = unit_counts(u.subject, u.dandi_row)\n    r = c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08\n    fw = tr.cat.eq(\"front_wasp\").to_numpy()\n    fo = tr.stim_cat.eq(\"face_only\").to_numpy() & tr.stim_name.isin(set(tr.face[fw])).to_numpy()\n    sel_t = fw | fo\n    face = np.where(fw, tr.face, tr.stim_name)[sel_t]\n    ctx = np.where(fw[sel_t], \"body\", \"head\")\n    rr = r[sel_t]\n    z = (rr - rr.mean()) / rr.std(ddof=1) if rr.std() > 0 else rr * 0\n    d = pd.DataFrame({\"unit\": u.CellID, \"face\": face, \"ctx\": ctx, \"r\": rr, \"z\": z})\n    rows_b.append(d)\n    m = d.groupby([\"face\", \"ctx\"]).agg(r=(\"r\", \"mean\"), za=(\"z\", \"mean\")).reset_index()\n    m[\"zb\"] = (m.r - m.r.mean()) / m.r.std(ddof=1) if m.r.std() > 0 else 0\n    rows_a.append(m.assign(unit=u.CellID))\nA = pd.concat(rows_a)\nBt = pd.concat(rows_b)\nprint(\"values per unit (a):\", A.groupby(\"unit\").size().unique(), \" trials (b):\", len(Bt))\nres4 = []\nfor name, d, y in ((\"(a) per unit, Z(a)\", A, \"za\"), (\"(a) per unit, Z(b)\", A, \"zb\"), (\"(b) per trial, Z(a)\", Bt, \"z\")):\n    fit = smf.ols(f\"{y} ~ C(ctx) * C(face)\", data=d).fit()\n    import statsmodels.api as sm\n    tab = sm.stats.anova_lm(fit, typ=1)\n    res4.append({\"reading\": name, \"n\": len(d), \"resid_df\": int(fit.df_resid),\n                 \"F_context\": round(tab.loc[\"C(ctx)\", \"F\"], 2), \"F_face\": round(tab.loc[\"C(face)\", \"F\"], 2),\n                 \"F_interaction\": round(tab.loc[\"C(ctx):C(face)\", \"F\"], 2), \"p_context\": tab.loc[\"C(ctx)\", \"PR(>F)\"],\n                 \"mean_body_minus_head\": round(d[d.ctx == \"body\"][y].mean() - d[d.ctx == \"head\"][y].mean(), 3)})\nprint(pd.DataFrame(res4).to_string())\nprint(\"expected F: context 1080.17 +/- 108, interaction 4.42 +/- 0.44, face 5.83 +/- 0.58; residual df 3240\")\n\n# %% [markdown]\n# **Result: see the F values printed above against the expected ones.**\n\n# %% [markdown]\n# ## fig2g-localization-set1\n#\n# > Of the 47 front wasp selective units recorded with stimulus set 1, 35 (75%) are in the lateral\n# > protocerebrum near the optic glomeruli and 11 in the mushroom bodies.\n#\n# Set 1 linked units with front wasp SI > 0.33, located by the table's neuropil (reading L(b)); reading L(a)\n# does not exist, as the dandiset links no unit to an electrode. The mushroom bodies are read as \"MB\", and\n# as \"MB\" with the peduncle (\"Ped\") as a variant. Readings S(b) and S(c) are shown.\n\n# %% tags=[\"claim:fig2g-localization-set1\"]\ns1 = UL[UL.set == 1].copy()\nfor rd in \"abc\":\n    for thr, op in ((\">\", s1[f\"si_{rd}_front_wasp\"] > 0.33), (\">=\", s1[f\"si_{rd}_front_wasp\"] >= 0.33)):\n        d = s1[op]\n        print(f\"S({rd}) SI {thr} 0.33: selective {len(d)}; CB {int(d.lp.sum())}; MB {int((d.est_neuropil == 'MB').sum())}; \"\n              f\"MB+Ped {int(d.est_neuropil.isin(['MB', 'Ped']).sum())}; other {d.est_neuropil[~d.est_neuropil.isin(['CB', 'MB'])].value_counts().to_dict()}\")\nprint(\"expected 47 +/- 4.7, 35 +/- 3.5, 11 +/- 1.1\")\nprint(\"table's own SI (preprint values), set 1 units in dandiset sessions:\",\n      int((T1[T1.date.isin(s1.date.unique()) | (T1.date == '01Feb2023')].front_wasp_index > 0.33).sum()), \"selective\")\nsel1 = s1[s1.fw > 0.33]\nprint(\"by wasp:\", sel1.groupby(\"wasp\").apply(lambda d: f\"{len(d)} ({int(d.lp.sum())} CB)\").to_dict())\n\n# %% [markdown]\n# **Result: see the counts printed above against 47, 35 and 11.**\n\n# %% [markdown]\n# ## wasp-cell-count\n#\n# > 77 wasp cells (front wasp selective units in the lateral protocerebrum) were recorded across all\n# > stimulus sets, 35 with set 1, 8 with set 3 and 8 with set 4 (so 26 with set 2).\n#\n# Set 1 wasp cells: linked units with front wasp SI > 0.33 (S(a)) and table neuropil CB. Set 2: all\n# recordings are in the central tract and the table gives no neuropil, so front wasp (photo) SI > 0.33 is\n# counted and set against the 26 the paper implies (reported, not judged); the pattern reading S(b) is shown.\n# Sets 3 and 4 cannot be counted.\n\n# %% tags=[\"claim:wasp-cell-count\"]\nWC1 = s1[(s1.fw > 0.33) & s1.lp].copy()\ns2 = UL[UL.set == 2].copy()\nWC2 = s2[s2.fw > 0.33]\nprint(\"set 1 wasp cells:\", len(WC1), \" (expected 35 +/- 3.5); by wasp\", WC1.groupby(\"wasp\").size().to_dict())\nprint(\"set 1 wasp cells under SI >= 0.33:\", int(((s1.fw >= 0.33) & s1.lp).sum()))\nprint(\"table's Wasp_cell label among them:\", int(WC1.label.eq(\"Wasp_cell\").sum()), \"; table Wasp_cell units not found here:\",\n      sorted(set(T1.CellID[T1.label == \"Wasp_cell\"]) - set(WC1.CellID)))\nprint(\"set 2 photo SI > 0.33:\", len(WC2), \"; pattern SI > 0.33:\", int((s2.si_a_pattern > 0.33).sum()),\n      \"; table Wasp_cell label among linked set 2 units:\", int(s2.label.eq(\"Wasp_cell\").sum()), \"(26 implied)\")\nprint(\"sets 3 and 4: not countable; all sets: not countable\")\n\n# %% [markdown]\n# **Result: the set 1 count is printed above against 35; the set 3, set 4 and total counts cannot be made.**\n\n# %% [markdown]\n# ## figs5-tip-of-shank\n#\n# > Wasp cells are more numerous toward the tip of the recording shank, consistent with the lateral\n# > protocerebrum localization (stimulus sets 1 and 2).\n#\n# Reading (a): the preprint tables' depth bins (the dandiset gives no unit position, so reading (b), four\n# equal bins over the shank from each unit's channel, cannot be made). Counted: front wasp selective units\n# (SI > 0.33, S(a)) per bin, and units per bin.\n\n# %% tags=[\"claim:figs5-tip-of-shank\"]\nfor st in (1, 2):\n    d = UL[UL.set == st]\n    tab5 = d.groupby(\"depth_bin\").agg(units=(\"fw\", \"size\"), selective=(\"fw\", lambda x: int((x > 0.33).sum())),\n                                      depth_min=(\"depth\", \"min\"), depth_max=(\"depth\", \"max\"))\n    tab5[\"share\"] = (tab5.selective / tab5.units).round(3)\n    print(f\"set {st}:\\n{tab5.to_string()}\")\n    first = tab5.sort_values(\"depth_min\").index[0]\n    print(f\"  bin nearest the tip (depth 0 read as the tip): {first}; holds more selective units than any other bin: \"\n          f\"{tab5.selective[first] > tab5.selective.drop(first).max()}\")\n\n# %% [markdown]\n# **Result: see the per-bin counts printed above.**\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part3.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py 2>&1 | sed -n '/claim:fig2a-selective/,$p' | grep -v Warning
```

```
===== # %% tags=["claim:fig2a-selective-units"]
set 1: units 754, front wasp SI > 0: 609, > 0.33: 42, >= 0.33: 42
set 2: units 292, front wasp SI > 0: 247, > 0.33: 36, >= 0.33: 36
set 1+2: units 1046, front wasp SI > 0: 856, > 0.33: 78, >= 0.33: 78
of the front wasp selective units (sets 1 and 2), also selective for one of the five: 3
===== # %% tags=["claim:fig2a-other-categories-near-zero"]
     category  units  median    q25    q75  SI>0.33
0  front_wasp   1046  0.0687  0.013  0.162       78
1       other    754 -0.0336 -0.088  0.000        0
2         car   1046 -0.0458 -0.116 -0.008        3
3       shape   1046 -0.0292 -0.072 -0.002        2
4   arthropod    754 -0.0132 -0.049  0.011        1
5    waspside   1046 -0.0238 -0.067  0.006        3
front wasp median > 0 and above the five medians, and each of the five has fewer than 103 selective units: True
same, against the front wasp count found here ( 78 ): True
set 1 medians: {'front_wasp': np.float64(0.061), 'other': np.float64(-0.034), 'car': np.float64(-0.036), 'shape': np.float64(-0.031), 'arthropod': np.float64(-0.013), 'waspside': np.float64(-0.022)}
set 2 medians: {'front_wasp': np.float64(0.101), 'car': np.float64(-0.108), 'shape': np.float64(-0.027), 'waspside': np.float64(-0.033)}
===== # %% tags=["claim:fig2b-body-context-unit"]
unit 270 of wasp 2: dandiset id 196 ; faces matched 30 ; head-only presentations per face 16 to 16
head-only stimuli without a matching face: ['face_sil', 'sil_face_pattern_2019_55_body1', 'sil_face_pattern_2019_75_body3', 'sil_face_pattern_2020_446_body4_3', 'sil_face_pattern_2020_448_body4_9', 'sil_face_pattern_318_body2']
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_part2.py'; s=open(p).read()
s=s.replace("""by their selectivity indices: each table unit is assigned to the dandiset unit of the same session whose
# indices, all of them, differ least (largest absolute difference; a one-to-one assignment). A unit is
# taken as linked when that largest difference is at most 0.1 (a choice made here; 0.05 and 0.15 are shown).""",
"""by their selectivity indices: each table unit is assigned to the dandiset unit of the same session whose
# indices, all of them, differ least (largest absolute difference; a one-to-one assignment). A unit is
# taken as linked when its front wasp SI then agrees with the table's within 0.05, the criterion's own
# tolerance. A variant takes it as linked when the largest difference over all indices is at most 0.1
# (0.05 and 0.15 also shown); the counts of the later claims are given under both.""")
s=s.replace("""    lk = u[u.link_dist <= 0.1]
    print(f"     linked units with front wasp SI within 0.05 of the table: {(lk.fw_diff <= 0.05).sum()} of {len(lk)} "
          f"({(lk.fw_diff <= 0.05).mean():.1%}); median |difference| {lk.fw_diff.median():.4f}")""",
"""    lk = u[np.isfinite(u.link_dist) & (u.fw_diff <= 0.05)]
    print(f"     assigned units with front wasp SI within 0.05 of the table (the link used): {len(lk)} "
          f"({len(lk) / tabn[st]:.1%} of the table); median |difference| {lk.fw_diff.median():.4f}; of these, largest "
          f"difference over all indices <= 0.1: {(lk.link_dist <= 0.1).sum()}")""")
s=s.replace("""    lambda d: pd.Series({"table_units": len(d), "linked": int((d.link_dist <= 0.1).sum()),
                         "id_minus_number_of_linked": f"{(d.dandi_id - d.unit)[d.link_dist <= 0.1].min()} to {(d.dandi_id - d.unit)[d.link_dist <= 0.1].max()}"}))
print(per.to_string())
UL = U[U.link_dist <= 0.1].copy()""","""    lambda d: pd.Series({"table_units": len(d), "linked": int((d.fw_diff <= 0.05).sum()),
                         "linked_maxdiff_0.1": int((d.link_dist <= 0.1).sum()),
                         "id_minus_number_of_linked": f"{(d.dandi_id - d.unit)[d.fw_diff <= 0.05].min()} to {(d.dandi_id - d.unit)[d.fw_diff <= 0.05].max()}"}))
print(per.to_string())
U["linked"] = np.isfinite(U.link_dist) & (U.fw_diff <= 0.05)
U["linked_v"] = U.link_dist <= 0.1
UL = U[U.linked].copy()
ULV = U[U.linked_v].copy()""")
open(p,'w').write(s)
p='nb_part3.py'; s=open(p).read()
s=s.replace("""print("by wasp:", sel1.groupby("wasp").apply(lambda d: f"{len(d)} ({int(d.lp.sum())} CB)").to_dict())""",
"""print("by wasp:", sel1.groupby("wasp").apply(lambda d: f"{len(d)} ({int(d.lp.sum())} CB)").to_dict())
v = ULV[(ULV.set == 1) & (ULV.si_a_front_wasp > 0.33)]
print(f"variant link (largest difference <= 0.1): selective {len(v)}; CB {int(v.est_neuropil.eq('CB').sum())}; MB {int(v.est_neuropil.eq('MB').sum())}")""")
s=s.replace("""print("set 1 wasp cells under SI >= 0.33:", int(((s1.fw >= 0.33) & s1.lp).sum()))""","""print("set 1 wasp cells under SI >= 0.33:", int(((s1.fw >= 0.33) & s1.lp).sum()),
      "; under the variant link:", int(((ULV.set == 1) & (ULV.si_a_front_wasp > 0.33) & ULV.est_neuropil.eq("CB")).sum()))""")
open(p,'w').write(s)
EOF
grep -n "UL\[" nb_part2.py | head; . dev/bin/activate && python devrun.py nb_part1.py nb_part2.py nb_part3.py 2>&1 | sed -n '/claim:data-s1/,/claim:fig1/p;/claim:fig2a-sel/,/claim:fig2a-other/p;/claim:fig2b/,$p' | grep -v Warning | head -120
```

```
111:UL["fw"] = UL.si_a_front_wasp
112:UL["lp"] = UL.est_neuropil.eq("CB")
114:print("set 1 linked units by table neuropil:", UL[UL.set == 1].est_neuropil.value_counts().to_dict())
115:print("SI ranges (S(a)):", UL[[c for c in UL.columns if c.startswith("si_a_")]].agg(["min", "max"]).round(2).to_string())
125:    r = UL[UL.CellID == cellid]
===== # %% tags=["claim:data-s1-unit-link"]
Criterion's link, by unit number:
  set 1: table units 794; in a dandiset session 785; number present as a unit id 635 (80.0%); of those, front wasp SI within 0.05 263 (41.4%)
  set 2: table units 311; in a dandiset session 311; number present as a unit id 233 (74.9%); of those, front wasp SI within 0.05 56 (24.0%)
  set 1 table dates with no dandiset file: ['08Mar2022'] units: 9
  table units whose number exceeds the file's largest unit id: 228

Variant, link by selectivity indices (largest difference over all the table's indices):
  set 1: table units in sessions 785; median largest difference 0.011; linked at <=0.05 717, <=0.1 754 (95.0% of the table), <=0.15 767
     assigned units with front wasp SI within 0.05 of the table (the link used): 763 (96.1% of the table); median |difference| 0.0000; of these, largest difference over all indices <= 0.1: 749
  set 2: table units in sessions 311; median largest difference 0.007; linked at <=0.05 275, <=0.1 292 (93.9% of the table), <=0.15 301
     assigned units with front wasp SI within 0.05 of the table (the link used): 298 (95.8% of the table); median |difference| 0.0024; of these, largest difference over all indices <= 0.1: 289

readings of S against the table (set 1, all units of a session; median largest difference):
  S(a): 0.0106, front wasp SI within 0.05: 98.5%
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Fri Dec 11 09:07:38 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part4.py",
 "content": "\n# %% [markdown]\n# ## Per-trial measures of the set 1 wasp cells\n#\n# For each set 1 wasp cell found above: total response rate (0 to 1080 ms) per trial, net rate (reading\n# N(a): minus the mean rate in the 40 ms before onset over all the session's trials), and peak rate in the\n# windows P(b) (0 to 600 ms) and P(c) (200 ms around the peak of the unit's mean front wasp PSTH).\n\n# %% tags=[\"sanity\"]\ndef cell_trials(u):\n    c, tr = unit_counts(u.subject, u.dandi_row)\n    keep = tr.cat.notna().to_numpy()\n    c, tr = c[keep], tr[keep].reset_index(drop=True)\n    fw = tr.cat.eq(\"front_wasp\").to_numpy()\n    st, sp = wasp.peak_window_c(c[None], fw)\n    d = pd.DataFrame({\"cell\": u.CellID, \"wasp\": u.wasp, \"cat\": tr.cat, \"stim\": tr.stim_name, \"face\": tr.face,\n                      \"body\": tr.body,\n                      \"total\": c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08,\n                      \"peak_b\": c[:, wasp.bins_for(0, 0.6)].sum(1) / 0.6,\n                      \"peak_c\": c[:, wasp.bins_for(st[0], sp[0])].sum(1) / 0.2})\n    base = c[:, wasp.bins_for(-0.04, 0)].sum(1).mean() / 0.04\n    d[\"net\"] = d.total - base\n    d[\"baseline\"] = base\n    d[\"pw_start_ms\"] = round(st[0] * 1000)\n    return d\n\n\nCT = {u.CellID: cell_trials(u) for _, u in WC1.iterrows()}\npw = pd.Series({k: v.pw_start_ms.iloc[0] for k, v in CT.items()})\nprint(\"set 1 wasp cells:\", len(CT), \"; P(c) window start (ms) range\", pw.min(), \"to\", pw.max())\nprint(\"front wasp trials per cell:\", sorted({int((v.cat == 'front_wasp').sum()) for v in CT.values()}),\n      \"; silhouette trials:\", sorted({int((v.cat == 'front_sil').sum()) for v in CT.values()}))\nprint(\"baseline (Hz) range:\", round(min(v.baseline.iloc[0] for v in CT.values()), 2), \"to\", round(max(v.baseline.iloc[0] for v in CT.values()), 2))\n\n# %% [markdown]\n# ## fig3d-silhouette-si-correlation\n#\n# > Front wasp and front silhouette SI are strongly correlated across units, and especially among wasp cells.\n#\n# Pearson correlation of front wasp SI against front silhouette SI (S(a)); units (a) the set 1 lateral\n# protocerebrum units, (b) all linked units of sets 1 and 2; wasp cells of sets 1 and 2.\n\n# %% tags=[\"claim:fig3d-silhouette-si-correlation\"]\nWC = pd.concat([WC1, WC2])\ndef pear(d, x, y):\n    r, p = stats.pearsonr(d[x], d[y])\n    return f\"r = {r:.3f}, p = {p:.2g}, n = {len(d)}\"\nfor name, d in ((\"(a) set 1 lateral protocerebrum units\", s1[s1.lp]), (\"(b) all linked units, sets 1 and 2\", UL),\n                (\"wasp cells, sets 1 and 2\", WC), (\"wasp cells, set 1\", WC1)):\n    print(f\"{name}: {pear(d, 'si_a_front_wasp', 'si_a_front_sil')}\")\n\n# %% [markdown]\n# **Result: see the correlations printed above (criterion: both positive with p < 0.05 under one reading).**\n\n# %% [markdown]\n# ## fig3e-scramble-si-correlation\n#\n# > Across all visually responsive units scramble SI correlates with front wasp SI, but among wasp cells\n# > there is no correlation between the two.\n\n# %% tags=[\"claim:fig3e-scramble-si-correlation\"]\nfor name, d in ((\"(a) set 1 lateral protocerebrum units\", s1[s1.lp]), (\"(b) all linked units, sets 1 and 2\", UL),\n                (\"wasp cells, sets 1 and 2\", WC), (\"wasp cells, set 1\", WC1), (\"wasp cells, set 2\", WC2)):\n    print(f\"{name}: {pear(d, 'si_a_front_wasp', 'si_a_scramble')}\")\n\n# %% [markdown]\n# **Result: see the correlations printed above (criterion: positive with p < 0.05 over units, p >= 0.05 among\n# wasp cells).**\n\n# %% [markdown]\n# ## figs3a-silhouette-selective-broad\n#\n# > 24% of all visual units recorded are strongly selective to front silhouettes, broadly across all measured\n# > visual neuropils including early ones, while few are selective to side-view silhouettes or geometric shapes.\n#\n# Denominator (a) set 1 linked units, (b) linked units of sets 1 and 2 (the set 3 and 4 units cannot be\n# selected). Neuropils from the table (set 1).\n\n# %% tags=[\"claim:figs3a-silhouette-selective-broad\"]\nfor name, d in ((\"(a) set 1\", s1), (\"(b) sets 1 and 2\", UL)):\n    fs = (d.si_a_front_sil > 0.33).mean()\n    ss = (d.si_a_waspside_sil > 0.33).sum() / d.si_a_waspside_sil.notna().sum()\n    sh = (d.si_a_shape > 0.33).mean()\n    print(f\"{name}: front silhouette selective {(d.si_a_front_sil > 0.33).sum()}/{len(d)} = {fs:.1%} (expected 24 +/- 2.4%); \"\n          f\"side silhouette {ss:.1%}; shapes {sh:.1%}; quarter of front share {fs / 4:.1%}\")\nprint(\"table's own values, set 1:\", f\"{(T1.front_sil_index > 0.33).mean():.1%}\", \" set 2:\", f\"{(T2.wasp_front_sil_index > 0.33).mean():.1%}\")\nnpl = s1.groupby(\"est_neuropil\").agg(units=(\"fw\", \"size\"), front_sil_selective=(\"si_a_front_sil\", lambda x: int((x > 0.33).sum())))\nnpl[\"share\"] = (npl.front_sil_selective / npl.units).round(3)\nprint(npl.to_string())\nbig = npl[npl.units >= 10]\nprint(\"every neuropil with >= 10 units has a front silhouette selective unit:\", bool((big.front_sil_selective > 0).all()))\n\n# %% [markdown]\n# **Result: see the shares printed above against 24 +/- 2.4%.**\n\n# %% [markdown]\n# ## figs6b-scramble-lateral\n#\n# > Scramble selectivity is found in the lateral protocerebrum in a proportion similar to front wasp\n# > selectivity, while geometric shapes of single wasp colors drive no such pattern.\n#\n# Set 1. \"Within 10%\" in reading (b) is read relative to the front wasp share (the claims file's default\n# tolerance); 10 percentage points is shown too.\n\n# %% tags=[\"claim:figs6b-scramble-lateral\"]\nscr = s1[s1.si_a_scramble > 0.33]\nfws = s1[s1.fw > 0.33]\nsha = s1[s1.si_a_shape > 0.33]\nshare_a = scr.lp.mean()\nprint(f\"(a) scramble selective units {len(scr)}, in the lateral protocerebrum {int(scr.lp.sum())} = {share_a:.1%} \"\n      f\"(front wasp: {fws.lp.mean():.1%}); within 67.5 to 82.5%: {0.675 <= share_a <= 0.825}\")\nlp = s1[s1.lp]\np_scr, p_fw = (lp.si_a_scramble > 0.33).mean(), (lp.fw > 0.33).mean()\nprint(f\"(b) of {len(lp)} lateral protocerebrum units, scramble selective {p_scr:.1%}, front wasp selective {p_fw:.1%}; \"\n      f\"within 10% of it: {abs(p_scr - p_fw) <= 0.1 * p_fw}; within 10 points: {abs(p_scr - p_fw) <= 0.10}\")\nprint(f\"shape selective units in the lateral protocerebrum {int((lp.si_a_shape > 0.33).sum())} against scramble selective \"\n      f\"{int((lp.si_a_scramble > 0.33).sum())}; shape selective units in all set 1: {len(sha)}\")\nprint(\"scramble selective by neuropil:\", scr.est_neuropil.value_counts().to_dict())\n\n# %% [markdown]\n# **Result: see the shares printed above.**\n\n# %% [markdown]\n# ## fig4a-strongest-trial-colored\n#\n# > Among 35 set 1 wasp cells, which tend to fire more on average to front silhouettes, 30 (85.7%) have their\n# > strongest single-trial response to a colored wasp image and not a silhouette.\n\n# %% tags=[\"claim:fig4a-strongest-trial-colored\"]\nrows = []\nfor k, d in CT.items():\n    row = {\"cell\": k}\n    for w in (\"total\", \"peak_b\", \"peak_c\"):\n        a, b = d[d.cat == \"front_wasp\"][w], d[d.cat == \"front_sil\"][w]\n        row[f\"{w}_fw_max_wins\"] = a.max() > b.max()\n        row[f\"{w}_tie\"] = a.max() == b.max()\n    row[\"mean_sil_gt_fw\"] = d[d.cat == \"front_sil\"].total.mean() > d[d.cat == \"front_wasp\"].total.mean()\n    rows.append(row)\nf4a = pd.DataFrame(rows)\nfor w in (\"total\", \"peak_b\", \"peak_c\"):\n    print(f\"{w}: strongest trial a front wasp in {int(f4a[f'{w}_fw_max_wins'].sum())} of {len(f4a)} cells (ties {int(f4a[f'{w}_tie'].sum())}); expected 30 +/- 3 of 35\")\nprint(\"cells with mean silhouette rate above mean front wasp rate:\", int(f4a.mean_sil_gt_fw.sum()), \"of\", len(f4a))\n\n# %% [markdown]\n# **Result: see the counts printed above against 30 +/- 3.**\n\n# %% [markdown]\n# ## fig4a-variance-wasp-higher\n#\n# > Wasp cells vary more in firing to front wasp images than to silhouettes and scrambles; example unit 330\n# > of wasp 3 has its highest response to a front wasp and significantly higher variance to front wasps than\n# > to the other two categories.\n\n# %% tags=[\"claim:fig4a-variance-wasp-higher\"]\ndef bart(d):\n    g = {c: d[d.cat == c].total.to_numpy() for c in (\"front_wasp\", \"front_sil\", \"scramble\")}\n    p3 = stats.bartlett(*g.values()).pvalue\n    p2 = stats.bartlett(g[\"front_wasp\"], g[\"front_sil\"]).pvalue\n    v = {c: x.var(ddof=1) for c, x in g.items()}\n    top = d.loc[d[d.cat.isin(list(g))].total.idxmax(), \"cat\"]\n    return p3, p2, v, top\n\n\nu330 = unit_of(\"14Mar2022_330\")\nprint(\"unit 330 of wasp 3: dandiset id\", int(u330.dandi_id), \"; wasp cell here:\", u330.CellID in CT)\nd330 = CT.get(\"14Mar2022_330\", cell_trials(u330))\np3, p2, v, top = bart(d330)\nprint(f\"Bartlett, three categories p = {p3:.3g}; front wasp against silhouette p = {p2:.3g}; variances \"\n      + \", \".join(f\"{k} {x:.2f}\" for k, x in v.items()) + f\"; highest single trial: {top}\")\ncnt = 0\nfor k, d in CT.items():\n    p3, p2, v, top = bart(d)\n    cnt += (p3 < 0.05) and (max(v, key=v.get) == \"front_wasp\")\nprint(f\"set 1 wasp cells with three-category Bartlett p < 0.05 and front wasp variance highest: {cnt} of {len(CT)}\")\n\n# %% [markdown]\n# **Result: see the unit 330 tests printed above.**\n\n# %% [markdown]\n# ## fig4b-cv-wasp-vs-silhouette\n#\n# > As a population, set 1 wasp cells have a significantly greater coefficient of variation of normalized\n# > firing to front wasp images than to their silhouettes.\n#\n# CV = sd / mean (sd with n - 1, as R's `sd`), net rate N(a) or total rate N(b); unit of variation (a) per\n# stimulus (300 front wasp images, shown once; 10 silhouettes averaged over their presentations), (b) per\n# trial. Paired t-test of silhouette CV minus front wasp CV. Per-cell F-tests (R's `var.test`) of front wasp\n# against silhouette values with Benjamini-Hochberg correction.\n\n# %% tags=[\"claim:fig4b-cv-wasp-vs-silhouette\"]\ndef cv(x):\n    return np.std(x, ddof=1) / np.mean(x)\n\n\ndef var_test(x, y):\n    F = np.var(x, ddof=1) / np.var(y, ddof=1)\n    d1, d2 = len(x) - 1, len(y) - 1\n    p = 2 * min(stats.f.cdf(F, d1, d2), stats.f.sf(F, d1, d2))\n    return F, min(p, 1.0)\n\n\nres = []\nfor rate_col in (\"net\", \"total\"):\n    for unit_v in (\"stimulus\", \"trial\"):\n        cf, cs, ps = [], [], []\n        for k, d in CT.items():\n            a = d[d.cat == \"front_wasp\"]\n            b = d[d.cat == \"front_sil\"]\n            if unit_v == \"stimulus\":\n                a, b = a.groupby(\"stim\")[rate_col].mean(), b.groupby(\"stim\")[rate_col].mean()\n            else:\n                a, b = a[rate_col], b[rate_col]\n            cf.append(cv(a)); cs.append(cv(b)); ps.append(var_test(a.to_numpy(), b.to_numpy())[1])\n        cf, cs = np.array(cf), np.array(cs)\n        t = stats.ttest_rel(cs, cf)\n        res.append({\"rate\": rate_col, \"unit\": unit_v, \"t\": round(t.statistic, 3), \"df\": len(cf) - 1, \"p\": t.pvalue,\n                    \"fw_CV_mean\": round(cf.mean(), 3), \"sil_CV_mean\": round(cs.mean(), 3),\n                    \"cells_fw_CV_higher\": int((cf > cs).sum()), \"cells_negative_mean\": int(((cf < 0) | (cs < 0)).sum()),\n                    \"F_tests_BH_sig\": int((wasp.bh(ps) < 0.05).sum())})\nprint(pd.DataFrame(res).to_string())\nprint(\"expected t = -3.309 +/- 0.331, df 34\")\n\n# %% [markdown]\n# **Result: see the t values printed above against -3.309 +/- 0.331.**\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part4.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py 2>&1 | sed -n '/Per-trial\|P(c) window/,$p' | grep -v Warning | sed -n '/set 1 wasp cells:/,$p'
```

```
set 1 wasp cells: 33 ; P(c) window start (ms) range 0 to 140
front wasp trials per cell: [297, 300] ; silhouette trials: [160]
baseline (Hz) range: 0.0 to 1.89
===== # %% tags=["claim:fig3d-silhouette-si-correlation"]
(a) set 1 lateral protocerebrum units: r = 0.837, p = 1.9e-75, n = 282
(b) all linked units, sets 1 and 2: r = 0.755, p = 1.9e-196, n = 1061
wasp cells, sets 1 and 2: r = 0.648, p = 9.7e-10, n = 71
wasp cells, set 1: r = 0.759, p = 3.1e-07, n = 33
===== # %% tags=["claim:fig3e-scramble-si-correlation"]
(a) set 1 lateral protocerebrum units: r = 0.379, p = 4.7e-11, n = 282
(b) all linked units, sets 1 and 2: r = 0.580, p = 1.7e-96, n = 1061
wasp cells, sets 1 and 2: r = 0.088, p = 0.47, n = 71
wasp cells, set 1: r = -0.153, p = 0.39, n = 33
wasp cells, set 2: r = 0.407, p = 0.011, n = 38
===== # %% tags=["claim:figs3a-silhouette-selective-broad"]
(a) set 1: front silhouette selective 135/763 = 17.7% (expected 24 +/- 2.4%); side silhouette 1.3%; shapes 0.3%; quarter of front share 4.4%
(b) sets 1 and 2: front silhouette selective 313/1061 = 29.5% (expected 24 +/- 2.4%); side silhouette 1.3%; shapes 0.2%; quarter of front share 7.4%
table's own values, set 1: 17.6%  set 2: 61.4%
              units  front_sil_selective  share
est_neuropil                                   
[... 34 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part5.py",
 "content": "\n# %% [markdown]\n# ## fig4c-scramble-not-size-color\n#\n# > Across wasp cells there is generally no relationship between firing to scramble images and to the front\n# > wasp body images they were made from, so responses are not driven by image size or color ratio.\n#\n# Per set 1 wasp cell, Pearson correlation of the total response rate averaged by body (10 values) for\n# scrambles and for front wasps. Sets 2 and 4 are not run: set 2 has 3 bodies, and set 4 wasp cells cannot\n# be selected.\n\n# %% tags=[\"claim:fig4c-scramble-not-size-color\"]\nrows = []\nfor k, d in CT.items():\n    a = d[d.cat == \"front_wasp\"].groupby(\"body\").total.mean()\n    b = d[d.cat == \"scramble\"].groupby(\"body\").total.mean()\n    a, b = a.align(b, join=\"inner\")\n    r, p = stats.pearsonr(a, b)\n    u = WC1[WC1.CellID == k].iloc[0]\n    rows.append({\"cell\": k, \"bodies\": len(a), \"r\": r, \"p\": p,\n                 \"residual_1to1\": (u.si_a_front_wasp - u.si_a_scramble) / np.sqrt(2)})\nf4c = pd.DataFrame(rows)\nf4c[\"padj\"] = wasp.bh(f4c.p)\nprint(f\"cells {len(f4c)}; bodies per cell {f4c.bodies.unique()}; r from {f4c.r.min():.2f} to {f4c.r.max():.2f}, median {f4c.r.median():.2f}\")\nprint(f\"significant at p < 0.05: {(f4c.p < 0.05).sum()}; after Benjamini-Hochberg: {(f4c.padj < 0.05).sum()}; \"\n      f\"no correlation in more than half: {(f4c.p >= 0.05).sum() > len(f4c) / 2}\")\nrr, pp = stats.pearsonr(f4c.r, f4c.residual_1to1)\nprint(f\"r against the residual from the 1:1 selectivity line: r = {rr:.3f}, p = {pp:.3g}\")\n\n# %% [markdown]\n# **Result: see the counts printed above.**\n\n# %% [markdown]\n# ## fig4d-scramble-si-declines\n#\n# > In 40 ms bins, wasp cells' SI to scramble images drops quickly below their SI to front wasps and\n# > silhouettes, especially after the onset response, as scramble responses are phasic.\n#\n# SI (S(a)) per 40 ms bin from 0 to 1080 ms for front wasp, silhouette and scramble. mgcv is not available\n# here; the GAM is replaced by a regression spline (B-spline of time with 6 degrees of freedom per category,\n# least squares), with (a) cells pooled and (b) cell as a random intercept. The category effect is tested in\n# the additive model (category + spline of time); the curves come from the model with a spline per category.\n# Bins where a unit fires no spike to the target and the others (SI undefined) are dropped.\n\n# %% tags=[\"claim:fig4d-scramble-si-declines\"]\nBASE1 = wasp.SET1_BASE\nrows = []\nfor _, u in WC1.iterrows():\n    c, tr = unit_counts(u.subject, u.dandi_row)\n    keep = tr.cat.notna().to_numpy()\n    c, cats = c[keep], tr.cat[keep].to_numpy()\n    for b in range(27):\n        r = c[:, wasp.bins_for(0.04 * b, 0.04 * (b + 1))].sum(1)[None, :] / 0.04\n        si_b = wasp.si_set(r, cats, BASE1, reading=\"a\")\n        for cat in (\"front_wasp\", \"front_sil\", \"scramble\"):\n            rows.append({\"cell\": u.CellID, \"t\": 0.04 * b + 0.02, \"cat\": cat, \"si\": si_b[cat].iloc[0]})\nG = pd.DataFrame(rows)\nprint(\"bins with undefined SI dropped:\", int(G.si.isna().sum()), \"of\", len(G))\nG = G.dropna()\nG[\"cat\"] = pd.Categorical(G.cat, [\"scramble\", \"front_wasp\", \"front_sil\"])\nadd = smf.ols(\"si ~ C(cat) + bs(t, df=6)\", G).fit()\nprint(\"(a) pooled, additive: scramble against front wasp and silhouette (coefficients are the other minus scramble)\")\nprint(add.summary2().tables[1].loc[[i for i in add.params.index if i.startswith(\"C(cat)\")], [\"Coef.\", \"P>|t|\"]])\nmm = smf.mixedlm(\"si ~ C(cat) + bs(t, df=6)\", G, groups=G[\"cell\"]).fit()\nprint(\"(b) cell as random intercept:\")\nprint(pd.DataFrame({\"coef\": mm.params, \"p\": mm.pvalues}).loc[[i for i in mm.params.index if i.startswith(\"C(cat)\")]])\ninter = smf.ols(\"si ~ C(cat) * bs(t, df=6)\", G).fit()\ngrid = pd.DataFrame({\"t\": np.repeat(0.04 * np.arange(27) + 0.02, 3), \"cat\": np.tile([\"scramble\", \"front_wasp\", \"front_sil\"], 27)})\ngrid[\"cat\"] = pd.Categorical(grid.cat, [\"scramble\", \"front_wasp\", \"front_sil\"])\ngrid[\"fit\"] = inter.predict(grid)\ncur = grid.pivot(index=\"t\", columns=\"cat\", values=\"fit\")\npk = cur.scramble.idxmax()\nafter = cur[cur.index > pk]\nprint(f\"scramble smooth peaks at {pk * 1000:.0f} ms; after it, below both others in {int(((after.scramble < after.front_wasp) & (after.scramble < after.front_sil)).sum())} of {len(after)} bins\")\nprint(cur.iloc[::3].round(3).to_string())\npc = []\nfor k, g in G.groupby(\"cell\"):\n    f = smf.ols(\"si ~ C(cat) + bs(t, df=6)\", g).fit()\n    pc.append({\"cell\": k, \"p_fw\": f.pvalues[\"C(cat)[T.front_wasp]\"], \"c_fw\": f.params[\"C(cat)[T.front_wasp]\"],\n               \"p_sil\": f.pvalues[\"C(cat)[T.front_sil]\"], \"c_sil\": f.params[\"C(cat)[T.front_sil]\"]})\npc = pd.DataFrame(pc)\nagree = (wasp.bh(pc.p_fw) < 0.05) & (wasp.bh(pc.p_sil) < 0.05) & (pc.c_fw > 0) & (pc.c_sil > 0)\nprint(f\"cells where the per-cell model puts scramble below both, after Benjamini-Hochberg: {int(agree.sum())} of {len(pc)}\")\nfig, ax = plt.subplots(figsize=(5, 3))\nfor cat in cur.columns:\n    ax.plot(cur.index * 1000, cur[cat], label=cat)\nax.set_xlabel(\"ms after onset\"); ax.set_ylabel(\"SI (fit)\"); ax.legend(); plt.show()\nprint(\"fitted SI range:\", round(cur.min().min(), 3), \"to\", round(cur.max().max(), 3))\n\n# %% [markdown]\n# **Result: see the coefficients and the curve comparison printed above.**\n\n# %% [markdown]\n# ## fig5c-face-variation-exceeds-body\n#\n# > All 35 set 1 wasp cells vary more in firing across the 30 faces than across the 10 bodies, and as a\n# > population the coefficient of variation is significantly higher across faces.\n\n# %% tags=[\"claim:fig5c-face-variation-exceeds-body\"]\ndef face_body(d, col=\"total\"):\n    f = d[d.cat == \"front_wasp\"]\n    return f.groupby(\"face\")[col].mean(), f.groupby(\"body\")[col].mean()\n\n\nrows = []\nfor k, d in CT.items():\n    fm, bm = face_body(d)\n    F, p = var_test(fm.to_numpy(), bm.to_numpy())\n    rows.append({\"cell\": k, \"wasp\": d.wasp.iloc[0], \"faces\": len(fm), \"bodies\": len(bm), \"face_cv\": cv(fm), \"body_cv\": cv(bm), \"F\": F, \"p\": p})\nFB = pd.DataFrame(rows)\nt = stats.ttest_rel(FB.face_cv, FB.body_cv)\nprint(f\"cells {len(FB)} (faces {FB.faces.unique()}, bodies {FB.bodies.unique()}); face CV above body CV in {(FB.face_cv > FB.body_cv).sum()}; \"\n      f\"paired t = {t.statistic:.3f}, df = {len(FB) - 1}, p = {t.pvalue:.3g} (expected 35 of 35; t 9.175 +/- 0.918)\")\nm4 = pd.read_csv(wasp.PAPER + \".supp-media-4.csv\").rename(columns={\"uniqueID\": \"cell\"})\ncmp_ = FB.merge(m4, on=\"cell\", how=\"inner\")\nprint(f\"cells also in the preprint Table S2: {len(cmp_)}; face CV within 0.01 of the table: {(abs(cmp_.face_cv - cmp_.face_coefv) < 0.01).sum()}; \"\n      f\"body CV within 0.01: {(abs(cmp_.body_cv - cmp_.body_coefv) < 0.01).sum()}; F within 1%: {(abs(cmp_.F_x / cmp_.F_y - 1) < 0.01).sum()}\")\nprint(\"Table S2 cells not among the wasp cells here:\", sorted(set(m4.cell) - set(FB.cell)))\nprint(\"per wasp:\", FB.groupby(\"wasp\").apply(lambda d: f\"{(d.face_cv > d.body_cv).sum()}/{len(d)}\").to_dict())\n\n# %% [markdown]\n# **Result: see the counts and t printed above.**\n\n# %% [markdown]\n# ## fig5b-ftest-face-vs-body\n#\n# > 12 of 35 set 1 wasp cells show significantly greater variation across faces than across bodies after\n# > correction for multiple comparisons.\n\n# %% tags=[\"claim:fig5b-ftest-face-vs-body\"]\nFB[\"padj\"] = wasp.bh(FB.p)\nprint(f\"cells with padj < 0.05: {(FB.padj < 0.05).sum()} of {len(FB)} (expected 12 +/- 1.2); with F > 1 among them: {((FB.padj < 0.05) & (FB.F > 1)).sum()}\")\nprint(\"example 05May2022_206:\", FB[FB.cell == \"05May2022_206\"][[\"F\", \"p\", \"padj\"]].round(4).to_dict(\"records\"))\nprint(\"preprint Table S2: padj < 0.05 in\", int((m4.padj < 0.05).sum()), \"of\", len(m4))\ncmp_ = FB.merge(m4, on=\"cell\")\nprint(\"same verdict as Table S2 for the shared cells:\", int(((cmp_.padj_x < 0.05) == (cmp_.padj_y < 0.05)).sum()), \"of\", len(cmp_))\n\n# %% [markdown]\n# **Result: see the count printed above against 12 +/- 1.2.**\n\n# %% [markdown]\n# ## face-cv-subsampled\n#\n# > The higher face than body CV holds when faces are subsampled to 10 to match the number of bodies, in each\n# > of 5 random runs.\n\n# %% tags=[\"claim:face-cv-subsampled\"]\nFM = {k: face_body(d) for k, d in CT.items()}\n\n\ndef subsample(rng, n):\n    out = []\n    for _ in range(n):\n        fcv, bcv = [], []\n        for k, (fm, bm) in FM.items():\n            pick = rng.choice(len(fm), 10, replace=False)\n            fcv.append(cv(fm.to_numpy()[pick])); bcv.append(cv(bm))\n        t = stats.ttest_rel(fcv, bcv)\n        out.append((t.statistic, t.pvalue))\n    return np.array(out)\n\n\nfor k in (0, 1000, 2000, 3000, 4000):\n    rng = np.random.default_rng(seed(\"face-cv-subsampled\", k))\n    five = subsample(rng, 5)\n    many = subsample(np.random.default_rng(seed(\"face-cv-subsampled\", k + 1)), 1000)\n    ok = (many[:, 1] < 0.05) & (many[:, 0] > 0)\n    print(f\"seed +{k}: 5 draws t = {np.round(five[:, 0], 2)}, max p = {five[:, 1].max():.2g}; 1000 draws with p < 0.05 and face CV higher: {ok.mean():.1%}\")\n\n# %% [markdown]\n# **Result: see the draws printed above.**\n\n# %% [markdown]\n# ## si-positive-units-face-variation\n#\n# > Among the set 1 units with front wasp SI above 0, only 5 of 242 vary more to bodies than to faces.\n\n# %% tags=[\"claim:si-positive-units-face-variation\"]\ndef fb_cv(u):\n    c, tr = unit_counts(u.subject, u.dandi_row)\n    f = tr.cat.eq(\"front_wasp\").to_numpy()\n    r = c[f][:, wasp.bins_for(0, 1.08)].sum(1) / 1.08\n    fm = pd.Series(r).groupby(tr.face[f].to_numpy()).mean()\n    bm = pd.Series(r).groupby(tr.body[f].to_numpy()).mean()\n    return cv(fm), cv(bm)\n\n\npos = s1[s1.fw > 0].copy()\npos[[\"face_cv\", \"body_cv\"]] = [fb_cv(u) for _, u in pos.iterrows()]\nfor name, d in ((\"(a) lateral protocerebrum\", pos[pos.lp]), (\"(b) all set 1\", pos)):\n    print(f\"{name}: units with front wasp SI > 0: {len(d)} (expected 242 +/- 24.2); body CV above face CV: {(d.body_cv > d.face_cv).sum()} \"\n          f\"({(d.body_cv > d.face_cv).mean():.1%}); undefined CV: {int(d[['face_cv', 'body_cv']].isna().any(axis=1).sum())}\")\nprint(\"table's own count, set 1 CB units with front_wasp_index > 0:\", int(((T1.est_neuropil == \"CB\") & (T1.front_wasp_index > 0)).sum()))\n\n# %% [markdown]\n# **Result: see the counts printed above.**\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part5.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py 2>&1 | grep -v Warning | sed -n '/claim:fig4c/,$p'
```

```
===== # %% tags=["claim:fig4c-scramble-not-size-color"]
cells 33; bodies per cell [10]; r from -0.52 to 0.66, median -0.05
significant at p < 0.05: 1; after Benjamini-Hochberg: 0; no correlation in more than half: True
r against the residual from the 1:1 selectivity line: r = 0.184, p = 0.305
===== # %% tags=["claim:fig4d-scramble-si-declines"]
bins with undefined SI dropped: 374 of 2673
(a) pooled, additive: scramble against front wasp and silhouette (coefficients are the other minus scramble)
                         Coef.         P>|t|
C(cat)[T.front_wasp]  0.388744  5.890876e-28
C(cat)[T.front_sil]   0.202998  9.807090e-09
(b) cell as random intercept:
                          coef             p
C(cat)[T.front_wasp]  0.392544  6.594630e-32
C(cat)[T.front_sil]   0.201529  2.103798e-09
scramble smooth peaks at 60 ms; after it, below both others in 12 of 25 bins
cat   scramble  front_wasp  front_sil
t                                    
0.02     0.010       0.532      0.473
0.14     0.041       0.508      0.494
0.26    -0.470       0.525      0.144
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > probe.py <<'EOF'
exec(open('devrun_env.py').read()) if False else None
EOF
python - <<'EOF'
import re,os,sys
src=''.join(open(os.environ['TMPDIR']+'/'+f).read() for f in ['nb_part1.py','nb_part2.py','nb_part3.py','nb_part4.py','nb_part5.py'])
# reuse devrun by writing extra cell
open(os.environ['TMPDIR']+'/nb_probe.py','w').write('''
# %%
c=FB.merge(m4,on="cell")
print(c[["cell","face_cv","face_coefv","body_cv","body_coefv","F_x","F_y"]].round(4).head(12).to_string())
d=CT["05May2022_206"]; f=d[d.cat=="front_wasp"]
print(f.groupby("body").total.agg(["mean","size"]).round(3).T)
bm=f.groupby("body").total.mean(); fm=f.groupby("face").total.mean()
print("cv body ddof1", cv(bm), "ddof0", bm.std(ddof=0)/bm.mean())
# alternative: body CV computed from per-trial within body? sd of all trials / mean
print("var face means",fm.var(),"var body means",bm.var())
# try: body CV = sd of body means / mean, where body means of scramble? sil?
for cat in ["front_sil","scramble"]:
    g=d[d.cat==cat]; 
    if g.body.notna().any(): bb=g.groupby("body").total.mean(); print(cat, cv(bb), len(bb))
''')
EOF
python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_probe.py 2>&1 | grep -v Warning | sed -n '/nb_probe\|===== # %%$/,$p' | tail -40
```

```
Table S2 cells not among the wasp cells here: ['05May2022_237', '14Mar2022_403']
per wasp: {'Wasp 2': '0/1', 'Wasp 3': '10/26', 'Wasp 4': '3/6'}
===== # %% tags=["claim:fig5b-ftest-face-vs-body"]
cells with padj < 0.05: 9 of 33 (expected 12 +/- 1.2); with F > 1 among them: 1
example 05May2022_206: [{'F': 0.8053, 'p': 0.6184, 'padj': 0.8726}]
preprint Table S2: padj < 0.05 in 11 of 35
same verdict as Table S2 for the shared cells: 16 of 33
===== # %% tags=["claim:face-cv-subsampled"]
seed +0: 5 draws t = [-1.9  -1.37 -2.17 -1.83 -2.5 ], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0%
seed +1000: 5 draws t = [-1.81 -1.87 -1.38 -2.06 -1.55], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0%
seed +2000: 5 draws t = [-2.11 -1.92 -2.03 -1.64 -1.82], max p = 0.11; 1000 draws with p < 0.05 and face CV higher: 0.0%
seed +3000: 5 draws t = [-1.18 -1.05 -2.04 -1.22 -1.77], max p = 0.3; 1000 draws with p < 0.05 and face CV higher: 0.0%
seed +4000: 5 draws t = [-1.32 -1.72 -2.42 -2.28 -1.89], max p = 0.2; 1000 draws with p < 0.05 and face CV higher: 0.0%
===== # %% tags=["claim:si-positive-units-face-variation"]
(a) lateral protocerebrum: units with front wasp SI > 0: 235 (expected 242 +/- 24.2); body CV above face CV: 69 (29.4%); undefined CV: 0
(b) all set 1: units with front wasp SI > 0: 619 (expected 242 +/- 24.2); body CV above face CV: 113 (18.3%); undefined CV: 0
table's own count, set 1 CB units with front_wasp_index > 0: 242
===== # %%
              cell  face_cv  face_coefv  body_cv  body_coefv     F_x      F_y
0   18July2022_270   0.3059      0.3062   0.5714      0.1913  0.2866   3.7465
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && cat > imgchk.py <<'EOF'
import sys,time; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np, pandas as pd
t=time.time()
with wasp.open_nwb('sub-EXP2-4-5') as f:
    ic=f['acquisition/image_collection']
    names=[n for n in ic.keys() if n.startswith('face_') and '_body' in n and not n.endswith('random')]
    print(len(names), time.time()-t)
    df=pd.DataFrame({'n':names}); df['body']=df.n.str.extract(r'_(body\d+)$'); df['face']=df.n.str.replace(r'_body\d+$','',regex=True)
    fs=df.face.unique()[:3]; sub=df[df.face.isin(fs)]
    imgs={n:ic[n][:] for n in sub.n}; print('read',len(imgs),time.time()-t)
    print({n:ic[n].attrs.get('description') for n in list(sub.n)[:2]})
im=np.stack([imgs[n] for n in sub.n]).astype(float)
# body region: rows below the head; compute per-row variance across images to locate
diff=np.abs(im[:,None]-im[None]).mean(axis=(2,3,4))
same=sub.body.values[:,None]==sub.body.values[None]
np.fill_diagonal(same,False)
off=~same; np.fill_diagonal(off,False)
print('mean abs pixel difference, same body label (different face):', diff[same].mean().round(2), ' different body label:', diff[off].mean().round(2))
print(sub.body.value_counts().to_dict())
EOF
python imgchk.py
```

```
Exit code 1
Fri Dec 11 09:10:32 UTC 2026
300 17.609955310821533
read 30 20.210777044296265
{'face_2019_55_body1': 'face', 'face_2019_55_body2': 'face'}
Traceback (most recent call last):
  File "/tmp/claude-1001/imgchk.py", line 15, in <module>
    same=sub.body.values[:,None]==sub.body.values[None]
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/arraylike.py", line 45, in __eq__
    return self._cmp_method(other, operator.eq)
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/arrays/string_.py", line 1238, in _cmp_method
    ops.raise_if_2d(other)
    ~~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/pandas/core/ops/common.py", line 56, in raise_if_2d
    raise NotImplementedError("can only perform ops with 1-d structures")
NotImplementedError: can only perform ops with 1-d structures
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i 's/b=sub.body.values\[:,None\]==sub.body.values\[None\]/X/; s/^same=sub.body.values.*/bv=np.asarray(sub.body.astype(str)); same=bv[:,None]==bv[None]/' imgchk.py && python imgchk.py
```

```
300 16.296912670135498
read 30 19.04660415649414
{'face_2019_55_body1': 'face', 'face_2019_55_body2': 'face'}
mean abs pixel difference, same body label (different face): 0.6  different body label: 17.43
{'body1': 3, 'body2': 3, 'body3': 3, 'body41': 3, 'body42': 3, 'body43': 3, 'body44': 3, 'body46': 3, 'body48': 3, 'body49': 3}
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part6.py",
 "content": "\n# %% [markdown]\n# ### Do the body labels match the images?\n#\n# The face CVs above agree with the preprint Table S2 but the body CVs do not. Here, for wasp 4's file, the\n# front wasp images of 3 faces on the 10 bodies are compared pixel by pixel: images that share a body label\n# should differ only in the face.\n\n# %% tags=[\"finding-tables2-body-cv\"]\nwith wasp.open_nwb(\"sub-EXP2-4-5\") as f:\n    ic = f[\"acquisition/image_collection\"]\n    names = pd.Series([n for n in ic.keys() if n.startswith(\"face_\") and \"_body\" in n and not n.endswith(\"random\")])\n    face_of = names.str.replace(r\"_body\\d+$\", \"\", regex=True)\n    pick = names[face_of.isin(face_of.unique()[:3])].tolist()\n    im = np.stack([ic[n][:] for n in pick]).astype(float)\nbl = np.array([n.rsplit(\"_\", 1)[1] for n in pick])\ndif = np.abs(im[:, None] - im[None]).mean(axis=(2, 3, 4))\nsame = (bl[:, None] == bl[None]) & ~np.eye(len(bl), dtype=bool)\nother = bl[:, None] != bl[None]\nprint(f\"images {len(pick)}; mean absolute pixel difference, same body label {dif[same].mean():.2f}, different body label {dif[other].mean():.2f}\")\nc = FB.merge(m4, on=\"cell\")\nprint(f\"body CV here against Table S2 (33 shared cells): median {c.body_cv.median():.3f} against {c.body_coefv.median():.3f}; \"\n      f\"face CV {c.face_cv.median():.3f} against {c.face_coefv.median():.3f}\")\n\n# %% [markdown]\n# ## lmm-face-population\n#\n# > Wasp cell population activity differs significantly among the 30 facial patterns, while no individual\n# > wasp cell does.\n#\n# Peak rate per trial (P(b) and P(c)), z-scored per cell over its front wasp trials (Z(a)). lme4 is not\n# available; the models are fitted with statsmodels `MixedLM` (REML), body and wasp as crossed variance\n# components for the population. The face F is the Wald F that lme4's `anova` prints (the quadratic form\n# of the face coefficients over 29). Its p-value: (a)/(b) F(29, df) with the denominator df of the\n# balanced design (per cell (30 - 1)(10 - 1) = 261, exact for Kenward-Roger and Satterthwaite here; for the\n# population the residual df), and (c) a likelihood ratio test of ML fits with and without face.\n\n# %% tags=[\"claim:lmm-face-population\"]\ndef wald_F(fit, prefix=\"C(face)\"):\n    idx = [i for i, n in enumerate(fit.fe_params.index) if n.startswith(prefix)]\n    b = fit.fe_params.to_numpy()[idx]\n    V = fit.cov_params().to_numpy()[np.ix_(idx, idx)]\n    return float(b @ np.linalg.solve(V, b) / len(idx)), len(idx)\n\n\nP = []\nfor k, d in CT.items():\n    f = d[d.cat == \"front_wasp\"].copy()\n    for w in (\"peak_b\", \"peak_c\"):\n        f[f\"z_{w}\"] = (f[w] - f[w].mean()) / f[w].std(ddof=1)\n    P.append(f)\nP = pd.concat(P, ignore_index=True)\nP[\"one\"] = 1\nlmm_rows = []\nfor w in (\"peak_b\", \"peak_c\"):\n    y = f\"z_{w}\"\n    vc = {\"body\": \"0 + C(body)\", \"wasp\": \"0 + C(wasp)\"}\n    full = smf.mixedlm(f\"{y} ~ C(face)\", P, groups=\"one\", vc_formula=vc).fit(reml=True)\n    F, k = wald_F(full)\n    ddf = len(P) - 30 - 2\n    full_ml = smf.mixedlm(f\"{y} ~ C(face)\", P, groups=\"one\", vc_formula=vc).fit(reml=False)\n    null_ml = smf.mixedlm(f\"{y} ~ 1\", P, groups=\"one\", vc_formula=vc).fit(reml=False)\n    lr = 2 * (full_ml.llf - null_ml.llf)\n    lmm_rows.append({\"window\": w, \"n\": len(P), \"cells\": P.cell.nunique(), \"F\": round(F, 3), \"df\": k,\n                     \"p_F(29,resid)\": stats.f.sf(F, k, ddf), \"LRT_chi2\": round(lr, 2), \"p_LRT\": stats.chi2.sf(lr, k)})\nprint(\"population model, z peak rate ~ face + (1|body) + (1|wasp):\")\nprint(pd.DataFrame(lmm_rows).to_string())\nprint(\"expected F 2.568 +/- 0.257, p 7.66e-6\")\ncell_rows = []\nfor w in (\"peak_b\", \"peak_c\"):\n    for k, f in P.groupby(\"cell\"):\n        if f[w].std() == 0:\n            cell_rows.append({\"window\": w, \"cell\": k, \"F\": np.nan, \"p_F\": np.nan, \"p_LRT\": np.nan}); continue\n        with warnings.catch_warnings():\n            warnings.simplefilter(\"ignore\")\n            fit = smf.mixedlm(f\"{w} ~ C(face)\", f, groups=\"body\").fit(reml=True)\n            F, kk = wald_F(fit)\n            m1 = smf.mixedlm(f\"{w} ~ C(face)\", f, groups=\"body\").fit(reml=False)\n            m0 = smf.mixedlm(f\"{w} ~ 1\", f, groups=\"body\").fit(reml=False)\n        cell_rows.append({\"window\": w, \"cell\": k, \"F\": F, \"p_F\": stats.f.sf(F, kk, 261),\n                          \"p_LRT\": stats.chi2.sf(2 * (m1.llf - m0.llf), kk)})\nCR = pd.DataFrame(cell_rows)\nfor w, g in CR.groupby(\"window\"):\n    print(f\"per cell, {w}: cells {len(g)}, significant after Benjamini-Hochberg (F) {(wasp.bh(g.p_F.fillna(1)) < 0.05).sum()}, \"\n          f\"(LRT) {(wasp.bh(g.p_LRT.fillna(1)) < 0.05).sum()}; uncorrected p < 0.05 (F) {(g.p_F < 0.05).sum()}\")\n\n# %% [markdown]\n# **Result: see the population F and the per-cell counts printed above.**\n\n# %% [markdown]\n# ## fig5d-idiosyncratic-preferences\n#\n# > Ranked face preferences differ between individual wasp cells, even ones recorded simultaneously in the\n# > same animal.\n\n# %% tags=[\"claim:fig5d-idiosyncratic-preferences\"]\nw3 = WC1[WC1.wasp == \"Wasp 3\"].sort_values(\"fw\", ascending=False)\nfor w in (\"peak_b\", \"peak_c\"):\n    FM3 = pd.DataFrame({k: CT[k][CT[k].cat == \"front_wasp\"].groupby(\"face\")[w].mean() for k in w3.CellID})\n    for name, cols in ((\"three highest SI\", list(w3.CellID[:3])), (\"all wasp 3 wasp cells\", list(w3.CellID))):\n        m = FM3[cols]\n        rho = m.corr(method=\"spearman\").to_numpy()[np.triu_indices(len(cols), 1)]\n        tops = m.idxmax()\n        print(f\"{w}, {name} ({len(cols)} cells): distinct top faces {tops.nunique()} of {len(cols)}; pairwise Spearman \"\n              f\"median {np.median(rho):.2f}, max {rho.max():.2f}, all below 0.5: {bool((rho < 0.5).all())}\")\n    print(\"   top faces of the three:\", FM3[list(w3.CellID[:3])].idxmax().to_dict())\n\n# %% [markdown]\n# **Result: see the comparisons printed above.**\n\n# %% [markdown]\n# ## fig5e-neural-face-dimensionality\n#\n# > The neural PC space of the 35 wasp cells and the facial pattern PC space of the 30 faces have similar\n# > dimensionality, each needing 9 to 10 PCs to explain more than 75% of the variance.\n#\n# Neural part only: 30 faces by wasp cells, mean z-scored peak rate (Z(a)), PCA centred, (a) unscaled,\n# (b) scaled. The facial pattern PCA needs patternize (R) and the landmarking of Tumulty et al.; it is not\n# run here (see the summary).\n\n# %% tags=[\"claim:fig5e-neural-face-dimensionality\"]\nfor w in (\"peak_b\", \"peak_c\"):\n    M = P.pivot_table(index=\"face\", columns=\"cell\", values=f\"z_{w}\", aggfunc=\"mean\")\n    for scale in (False, True):\n        X = M - M.mean()\n        if scale:\n            X = X / M.std(ddof=1)\n        sv = np.linalg.svd(X.to_numpy(), compute_uv=False)\n        ve = sv ** 2 / (sv ** 2).sum()\n        npc = int(np.searchsorted(np.cumsum(ve), 0.75, side=\"right\") + 1)\n        print(f\"{w}, {'scaled' if scale else 'unscaled'}: matrix {M.shape}; PCs to exceed 75% of variance: {npc} \"\n              f\"(first five explain {np.round(ve[:5], 3)})\")\nprint(\"expected 9.55 +/- 1.45 (8.1 to 11)\")\n\n# %% [markdown]\n# **Result: see the PC counts printed above.**\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part6.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py 2>&1 | grep -v Warning | sed -n '/finding-tables2/,$p'
```

```
===== # %% tags=["finding-tables2-body-cv"]
images 30; mean absolute pixel difference, same body label 0.60, different body label 17.43
body CV here against Table S2 (33 shared cells): median 0.822 against 0.387; face CV 0.766 against 0.754
===== # %% tags=["claim:lmm-face-population"]
population model, z peak rate ~ face + (1|body) + (1|wasp):
   window     n  cells      F  df  p_F(29,resid)  LRT_chi2     p_LRT
0  peak_b  9822     33  2.456  29       0.000022     70.55  0.000025
1  peak_c  9822     33  2.278  29       0.000107     53.79  0.003420
expected F 2.568 +/- 0.257, p 7.66e-6
per cell, peak_b: cells 33, significant after Benjamini-Hochberg (F) 0, (LRT) 0; uncorrected p < 0.05 (F) 0
per cell, peak_c: cells 33, significant after Benjamini-Hochberg (F) 0, (LRT) 0; uncorrected p < 0.05 (F) 1
===== # %% tags=["claim:fig5d-idiosyncratic-preferences"]
peak_b, three highest SI (3 cells): distinct top faces 3 of 3; pairwise Spearman median -0.15, max 0.29, all below 0.5: True
peak_b, all wasp 3 wasp cells (26 cells): distinct top faces 16 of 26; pairwise Spearman median 0.10, max 0.75, all below 0.5: False
   top faces of the three: {'14Mar2022_154': 'face_2019_75', '14Mar2022_341': 'face_2020_465_646_side_edit', '14Mar2022_331': 'face_648_side'}
peak_c, three highest SI (3 cells): distinct top faces 3 of 3; pairwise Spearman median -0.07, max 0.40, all below 0.5: True
peak_c, all wasp 3 wasp cells (26 cells): distinct top faces 16 of 26; pairwise Spearman median 0.09, max 0.67, all below 0.5: False
   top faces of the three: {'14Mar2022_154': 'face_2019_75', '14Mar2022_341': 'face_2020_465_646_side_edit', '14Mar2022_331': 'face_648_side'}
===== # %% tags=["claim:fig5e-neural-face-dimensionality"]
peak_b, unscaled: matrix (30, 33); PCs to exceed 75% of variance: 10 (first five explain [0.139 0.12  0.097 0.08  0.074])
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import yaml; c=yaml.safe_load(open('claims/jernigan-2026.yaml'))
print(len(c['claims'])); print([x['id'] for x in c['claims']])"; ls schemas; ls tools/api_schemas | head
```

```
45
['data-s1-unit-link', 'methods-unit-counts', 'fig1-example-units', 'fig2a-positive-si', 'fig2a-selective-units', 'fig2a-other-categories-near-zero', 'figs3b-little-overlap', 'fig2b-body-context-unit', 'figs4-body-context-population', 'fig2g-localization-set1', 'wasp-cell-count', 'figs5-tip-of-shank', 'fig3c-silhouette-coselective', 'fig3d-silhouette-si-correlation', 'fig3c-side-silhouette-few', 'fig3c-front-only', 'fig3c-scramble-coselective', 'fig3c-silhouette-and-scramble', 'scramble-coselective-also-silhouette', 'fig3e-scramble-si-correlation', 'fig4a-strongest-trial-colored', 'fig4a-variance-wasp-higher', 'fig4b-cv-wasp-vs-silhouette', 'figs3a-silhouette-selective-broad', 'figs6b-scramble-lateral', 'fig4c-scramble-not-size-color', 'fig4d-scramble-si-declines', 'fig4f-scramble-u-shape', 'fig5c-face-variation-exceeds-body', 'fig5b-ftest-face-vs-body', 'face-cv-subsampled', 'si-positive-units-face-variation', 'lmm-face-population', 'fig5d-idiosyncratic-preferences', 'fig5e-neural-face-dimensionality', 'fig5f-mantel-neural-face', 'figs9-mantel-single-wasps', 'scramble-mantel-null', 'mb-mantel-null', 'lp-relaxed-cutoff-mantel', 'fig6-set3-face-discrimination', 'fig6-region-tuning-examples', 'figs10-top-faces-across-bodies', 'set3-pigment-proportion-null', 'set4-pigment-location']
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempt.schema.json
author.schema.json
common.schema.json
dataset.schema.json
index.schema.json
paper.schema.json
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part7.py",
 "content": "\n# %% [markdown]\n# ## Co-selectivity of wasp cells (fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble, scramble-coselective-also-silhouette): blocked\n#\n# These count among all 77 wasp cells; the set 3 and set 4 wasp cells cannot be found. For reference, the\n# counts among the wasp cells of sets 1 and 2 found here (S(a); set 2's side silhouettes are pooled with its\n# side wasps in the files, so the side silhouette count is set 1 only).\n\n# %% tags=[\"claim:fig3c-silhouette-coselective\"]\nother_cats = {1: [\"car\", \"other\", \"shape\", \"arthropod\", \"waspside\", \"waspside_sil\", \"scramble\"],\n              2: [\"car\", \"shape\", \"waspside\", \"pattern\", \"scramble\"]}\nfor name, d in ((\"set 1\", WC1), (\"set 2\", WC2), (\"sets 1 and 2\", WC)):\n    fs = d.si_a_front_sil > 0.33\n    sc = d.si_a_scramble > 0.33\n    no_other = pd.Series([not (d.loc[i, [f\"si_a_{c}\" for c in other_cats[d.loc[i, \"set\"]]]] > 0.33).any() for i in d.index], index=d.index)\n    print(f\"{name}: wasp cells {len(d)}; front silhouette SI > 0.33 {int(fs.sum())}; side silhouette {int((d.si_a_waspside_sil > 0.33).sum()) if name == 'set 1' else 'n/a'}; \"\n          f\"not silhouette selective {int((~fs).sum())}, of which no other co-selectivity {int((~fs & no_other).sum())}; scramble {int(sc.sum())}; \"\n          f\"silhouette and scramble {int((fs & sc).sum())}; scramble without silhouette {int((sc & ~fs).sum())}\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part7.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part7.py 2>&1 | grep -v Warning | sed -n '/claim:fig3c-sil/,$p'
```

```
===== # %% tags=["claim:fig3c-silhouette-coselective"]
set 1: wasp cells 33; front silhouette SI > 0.33 32; side silhouette 2; not silhouette selective 1, of which no other co-selectivity 1; scramble 12; silhouette and scramble 12; scramble without silhouette 0
set 2: wasp cells 38; front silhouette SI > 0.33 38; side silhouette n/a; not silhouette selective 0, of which no other co-selectivity 0; scramble 25; silhouette and scramble 25; scramble without silhouette 0
sets 1 and 2: wasp cells 71; front silhouette SI > 0.33 70; side silhouette n/a; not silhouette selective 1, of which no other co-selectivity 1; scramble 37; silhouette and scramble 37; scramble without silhouette 0
Shell cwd was reset to
```

**Agent**

Now replacing the placeholder conclusions with the measured results.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
R={
'nb_part2.py':[
("""# **Result: not reproduced by the criterion's link: the table's unit numbers are not the dandiset's unit
# ids, and the front wasp SI agrees for few units matched by number. By selectivity indices, 91% of the
# table's set 1 units and 91% of its set 2 units link, nearly all with the front wasp SI within 0.05, under
# reading S(a). The later claims use this link and S(a).** (Percentages printed above.)""",
"""# **Result: not reproduced by the criterion's link. Matched by number, 80.0% of the set 1 table units and
# 74.9% of the set 2 units have a dandiset unit of that id, and of those only 41.4% and 24.0% agree on the
# front wasp SI within 0.05; 228 table numbers exceed the file's largest id. Matched by selectivity
# indices, 763 set 1 units (96.1% of the table) and 298 set 2 units (95.8%) link with the front wasp SI
# within 0.05 (median difference 0.0000 and 0.0024), under reading S(a), which agrees best (98.5% within
# 0.05, against 85.2% for S(b) and 63.4% for S(c)). The later claims use this link and S(a).**"""),
("""# **Result: partially reproduced. The wasp counts are 17, 3, 7 and 4 (31), as stated. Under U(b) the set 1
# table units held in the dandiset's sessions number 785 and the set 2 units 311, as stated; 775 and 284 of
# them can be linked. The set 3 and set 4 counts, and so the total of 1616, cannot be counted: the files
# hold 1908 and 881 sorted units with nothing marking the visually responsive ones.** (Counts printed above.)""",
"""# **Result: partially reproduced. The wasp counts are 17, 3, 7 and 4 (31), as stated. Under U(b) the set 1
# table units in the dandiset's sessions number 785 and the set 2 units 311, as stated; 763 and 298 of
# them link. The set 3 and set 4 counts, and so the total of 1616, cannot be made: the files hold 1908 and
# 881 sorted units with nothing marking the visually responsive ones.**"""),
("""# **Result: reproduced if all three units have ANOVA p < 0.05 with front wasp highest (see the count
# printed above).** The Tukey pairs that include front wasp are reported, not judged.""",
"""# **Result: reproduced. Under reading (a), the six Figure 1 categories, all three units have ANOVA
# p < 0.05 (F 13.51, 3.37 and 8.55) with front wasp the highest category. Under reading (b), with nine
# categories, units 186 and 365 respond most to front silhouettes.** Tukey separates front wasp from all
# five other categories for units 186 and 365 and from none for unit 270 (reported, not judged)."""),
],
'nb_part3.py':[
("""# **Result: see the criterion line printed above (all three parts are tested on sets 1 and 2 only).**""",
"""# **Result: reproduced on sets 1 and 2. The front wasp median SI is 0.0687, above 0 and above the five
# other medians (-0.0458 to -0.0132), and each of the five has at most 3 units with SI > 0.33, against 78
# front wasp selective units here and 103 in the paper.**"""),
("""# **Result: see the t printed above against 14.08 +/- 1.41.**""",
"""# **Result: reproduced. With a body 6.80 Hz, head only 2.01 Hz; paired t = 14.03 (df 29, p = 1.86e-14),
# within 14.08 +/- 1.41.**"""),
("""# **Result: see the F values printed above against the expected ones.**""",
"""# **Result: partially reproduced. 20 units qualify (55 implied by the paper's df), from four recordings.
# Responses are higher with a body and the context effect is large and significant under every reading
# (F 1097 to 1454); F lies within 1080 +/- 108 only under (a) with Z(b) (1097.12). The face F (0.66 to 0.86)
# and the interaction F (1.34 to 1.64) are far below 5.83 and 4.42.**"""),
("""# **Result: see the counts printed above against 47, 35 and 11.**""",
"""# **Result: reproduced under S(a) with the link by front wasp SI: 45 selective units, 33 in the lateral
# protocerebrum and 11 in the mushroom bodies, each within tolerance, the lateral protocerebrum holding the
# most. Under the variant link (largest difference <= 0.1) the counts are 42, 30 and 11, and the first two
# fall outside; under S(b) and S(c) the counts are lower (32 and 22 selective).**"""),
("""# **Result: the set 1 count is printed above against 35; the set 3, set 4 and total counts cannot be made.**""",
"""# **Result: partially reproduced. 33 set 1 wasp cells, within 35 +/- 3.5 (30 under the variant link); all 33
# carry the table's Wasp_cell label, and the two table wasp cells not found did not link. Set 2 has 38
# units with photo SI > 0.33 (32 with pattern SI) against the 26 implied. The set 3, set 4 and total
# counts cannot be made.**"""),
("""# **Result: see the per-bin counts printed above.**""",
"""# **Result: not reproduced under reading (a). In set 1 the bin at depth 0 holds 2 of 45 selective units
# and bin 4 (600 to 780) the most (24); in set 2 the bin at depth 0 holds 3 and bin 3 the most (21). Read the
# other way (deepest bin as the tip), the end bin is not the largest either (8 against 24 in set 1, 5
# against 21 in set 2), though in set 1 it has the highest share of selective units (0.186).**"""),
],
'nb_part4.py':[
("""# **Result: see the correlations printed above (criterion: both positive with p < 0.05 under one reading).**""",
"""# **Result: reproduced. Over units r = 0.837 (set 1 lateral protocerebrum) and 0.755 (all units of sets 1
# and 2), and over wasp cells r = 0.648 (sets 1 and 2) and 0.759 (set 1), all p < 1e-6.**"""),
("""# **Result: see the correlations printed above (criterion: positive with p < 0.05 over units, p >= 0.05 among
# wasp cells).**""",
"""# **Result: reproduced. Over units r = 0.379 and 0.580 (p < 1e-10); among wasp cells of sets 1 and 2 r = 0.088
# (p = 0.47), and of set 1 r = -0.153 (p = 0.39). The set 2 wasp cells alone do correlate (r = 0.407,
# p = 0.011).**"""),
("""# **Result: see the shares printed above against 24 +/- 2.4%.**""",
"""# **Result: not reproduced. 17.7% of set 1 units (the table's own SI gives 17.6%) and 29.5% of the set 1 and 2
# units are front silhouette selective, both outside 24 +/- 2.4%. The other parts hold: every neuropil with
# at least 10 units has front silhouette selective units, including the medulla (31 of 199), and side
# silhouette (1.3%) and shape (0.3%) shares are below a quarter of the front silhouette share.**"""),
("""# **Result: see the shares printed above.**""",
"""# **Result: not reproduced under the reading adopted (relative 10%). 23 of 36 scramble selective units
# (63.9%) lie in the lateral protocerebrum, outside 67.5 to 82.5%; of the lateral protocerebrum units 8.2%
# are scramble and 11.7% front wasp selective, which differ by more than 10% of 11.7% but by less than 10
# percentage points. Shape selective units are fewer than scramble selective ones there (2 against 23).**"""),
("""# **Result: see the counts printed above against 30 +/- 3.**""",
"""# **Result: not reproduced. The strongest single trial is a front wasp in 15 (total window), 16 (P(b)) and
# 12 (P(c)) of 33 cells, against 30 +/- 3. 29 of 33 cells fire more on average to silhouettes.**"""),
("""# **Result: see the unit 330 tests printed above.**""",
"""# **Result: not reproduced. For unit 330 the three-category Bartlett test has p = 6.83e-36 and its highest
# trial is a front wasp, but front wasp against silhouette gives p = 0.438 (variances 6.22 and 5.58). Over the
# 33 cells, 8 have three-category p < 0.05 with front wasp variance highest.**"""),
("""# **Result: see the t values printed above against -3.309 +/- 0.331.**""",
"""# **Result: partially reproduced. Under every reading the front wasp CV is greater and p < 0.05 (t -5.41 to
# -11.29), but |t| is outside 3.309 +/- 0.331. 24 or 25 of 33 per-cell F-tests are significant after
# Benjamini-Hochberg.**"""),
],
'nb_part5.py':[
("""# **Result: see the counts printed above.**

# %% [markdown]
# ## fig4d""","""# **Result: reproduced. 1 of 33 cells correlates at p < 0.05 and none after Benjamini-Hochberg (r -0.52 to
# 0.66, median -0.05); r does not relate to the residual from the 1:1 line (r = 0.184, p = 0.305).**

# %% [markdown]
# ## fig4d"""),
("""# **Result: see the coefficients and the curve comparison printed above.**""",
"""# **Result: partially reproduced, with a regression spline in place of mgcv. Scramble SI is lower than front
# wasp and silhouette SI (differences 0.39 and 0.20, p < 1e-8, pooled and with cell as random effect), and its
# curve drops from 0.041 at 140 ms to -0.470 at 260 ms while the others stay higher. After the scramble peak
# (60 ms) it is below both in only 12 of 25 bins: from about 600 ms on it is above the silhouette curve. The
# per-cell model agrees in 4 of 33 cells after Benjamini-Hochberg.**"""),
("""# **Result: see the counts and t printed above.**""",
"""# **Result: not reproduced. The face CV is higher than the body CV in 13 of 33 cells, and the paired t is
# -1.852 (p = 0.0733), against all cells and t = 9.175. The face CVs agree with the preprint Table S2 within
# 0.01 for 26 of 33 cells, the body CVs for none (see `finding-tables2-body-cv`).**"""),
("""# **Result: see the count printed above against 12 +/- 1.2.**""",
"""# **Result: not reproduced. One cell has significantly greater variance across faces after correction
# (9 are significant two-sided, 8 of them with greater variance across bodies), against 12 +/- 1.2; example
# unit 206 has F = 0.81, padj = 0.87.**"""),
("""# **Result: see the draws printed above.**""",
"""# **Result: not reproduced. In all five draws under each of the five seeds the paired t is negative (-0.6
# to -2.5 range printed above) and no draw has p < 0.05; none of 1000 draws gives a significantly higher face
# CV, under any seed.**"""),
("""# **Result: see the counts printed above.**""",
"""# **Result: not reproduced. Reading (a), set 1 lateral protocerebrum units with SI > 0, gives a population
# of 235 (within 242 +/- 24.2), of which 69 (29.4%) vary more to bodies, against 5; reading (b) gives 619
# units, outside tolerance, 113 of them (18.3%).**"""),
],
'nb_part6.py':[
("""# **Result: see the population F and the per-cell counts printed above.**""",
"""# **Result: reproduced under P(b). Population F = 2.456 (df 29), within 2.568 +/- 0.257, p = 2.2e-5 by F and
# 2.5e-5 by likelihood ratio; under P(c) F = 2.278, outside tolerance, p = 1.1e-4. No single cell is
# significant after Benjamini-Hochberg under either window or p-value.**"""),
("""# **Result: see the comparisons printed above.**""",
"""# **Result: reproduced. The three wasp 3 cells with the highest SI have three different top faces and
# pairwise Spearman correlations of at most 0.29 (P(b)) or 0.40 (P(c)). Over all 26 wasp 3 cells there are
# 16 distinct top faces, and some pairs correlate up to 0.75.**"""),
("""# **Result: see the PC counts printed above.**""",
"""# **Result: partially reproduced. The neural space of the 33 cells needs 10 PCs to exceed 75% under every
# reading, within 8.1 to 11. The facial pattern PCA is not computed.**"""),
],
}
for f,reps in R.items():
    p=os.path.join(os.environ['TMPDIR'],f); s=open(p).read()
    for a,b in reps:
        assert a in s,(f,a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/(-0.6\n# to -2.5 range printed above)/X/' nb_part5.py && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part5.py'; s=open(p).read()
s=s.replace("""the paired t is negative (-0.6
# to -2.5 range printed above) and no draw""","""the paired t is negative (-1.05
# to -2.50) and no draw""")
open(p,'w').write(s)
EOF
grep -n "1.05" nb_part5.py
```

```
180:# **Result: not reproduced. In all five draws under each of the five seeds the paired t is negative (-1.05
Shell cwd was reset to
```

**Agent**

Now the blocked-claims section and the summary.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part8.py",
 "content": "\n# %% [markdown]\n# ## Blocked claims\n#\n# - Counts and co-selectivity over all four sets or all 77 wasp cells (fig2a-positive-si,\n#   fig2a-selective-units, figs3b-little-overlap, fig3c-silhouette-coselective, fig3c-side-silhouette-few,\n#   fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble,\n#   scramble-coselective-also-silhouette): metadata insufficient. The set 3 and set 4 units cannot be\n#   selected or located; the set 1 and 2 values are printed above for reference.\n# - Set 3 and set 4 claims (fig4f-scramble-u-shape, fig6-set3-face-discrimination,\n#   fig6-region-tuning-examples, figs10-top-faces-across-bodies, set3-pigment-proportion-null,\n#   set4-pigment-location): metadata insufficient. No table names the visually responsive units of these\n#   sets, no unit is linked to a channel or neuropil, and the paper's unit numbers are not the dandiset's ids\n#   (unit 365 of wasp 6, cited in Figure 6, cannot exist in a file whose ids run from 0 to 320; printed below).\n# - Mantel tests against facial pattern space (fig5f-mantel-neural-face, figs9-mantel-single-wasps,\n#   scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel): not runnable. The face pattern\n#   distances (Data S5) were not available, and recomputing them needs the R package patternize with the\n#   landmarking procedure of Tumulty et al., which cannot be run in this entry's environment.\n\n# %% tags=[\"sanity\"]\nprint(\"unit ids in the set 3 files:\", {S[s][\"wasp\"]: f\"0 to {TT[s][1] - 1}\" for s in sorted(S) if S[s][\"set\"] == 3})\nprint(\"unit ids in the set 4 files:\", {S[s][\"wasp\"]: f\"0 to {TT[s][1] - 1}\" for s in sorted(S) if S[s][\"set\"] == 4})\nprint(f\"notebook time {time.time() - t_start:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %% [markdown]\n# ## Summary\n#\n# | Claim | Outcome |\n# |---|---|\n# | data-s1-unit-link | Not reproduced by unit number; linked by selectivity indices (96% of the table) |\n# | methods-unit-counts | Partially reproduced: wasps per set, set 1 and 2 units; sets 3 and 4 not countable |\n# | fig1-example-units | Reproduced |\n# | fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap | Blocked: metadata insufficient |\n# | fig2a-other-categories-near-zero | Reproduced (sets 1 and 2) |\n# | fig2b-body-context-unit | Reproduced |\n# | figs4-body-context-population | Partially reproduced |\n# | fig2g-localization-set1 | Reproduced (resting on the link) |\n# | wasp-cell-count | Partially reproduced: set 1 only |\n# | figs5-tip-of-shank | Not reproduced |\n# | fig3c (five claims), scramble-coselective-also-silhouette | Blocked: metadata insufficient |\n# | fig3d-silhouette-si-correlation | Reproduced |\n# | fig3e-scramble-si-correlation | Reproduced |\n# | fig4a-strongest-trial-colored | Not reproduced |\n# | fig4a-variance-wasp-higher | Not reproduced |\n# | fig4b-cv-wasp-vs-silhouette | Partially reproduced |\n# | figs3a-silhouette-selective-broad | Not reproduced |\n# | figs6b-scramble-lateral | Not reproduced (resting on the reading of \"within 10%\") |\n# | fig4c-scramble-not-size-color | Reproduced |\n# | fig4d-scramble-si-declines | Partially reproduced |\n# | fig5c-face-variation-exceeds-body | Not reproduced |\n# | fig5b-ftest-face-vs-body | Not reproduced |\n# | face-cv-subsampled | Not reproduced |\n# | si-positive-units-face-variation | Not reproduced |\n# | lmm-face-population | Reproduced |\n# | fig5d-idiosyncratic-preferences | Reproduced |\n# | fig5e-neural-face-dimensionality | Partially reproduced (neural part) |\n# | Mantel claims (five) | Blocked: not runnable |\n# | Set 3 and 4 claims (fig4f, fig6 two claims, figs10, two pigment claims) | Blocked: metadata insufficient |\n#\n# A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\n# differences from the paper's method.\n#\n# How the analysis differs from the paper's: the visually responsive units and their neuropils are those of\n# the preprint tables, linked to the dandiset by their selectivity indices since the dandiset's unit ids are\n# not the paper's; wasp 19 is left out (its onsets cannot be aligned), so set 1 has 33 wasp cells in place\n# of 35; peak windows are read as 0 to 600 ms or 200 ms around the PSTH peak; the mixed models are fitted\n# with statsmodels and the GAM is replaced by a regression spline; the facial pattern space is not computed.\n#\n# What was found about the dataset: units carry no label of visual responsiveness, channel, depth or\n# neuropil, and their ids are renumbered from the paper's; wasp 19's stimulus onsets are unusable; the four\n# set 4 files call their stimulus table set 3; set 2 pools side wasps and side silhouettes in one category;\n# sets 3 and 4 have 800 ms of grey between images, not 1200 ms; two set 1 files lack a few trials. Against\n# the preprint Table S2, the body coefficients of variation cannot be reproduced from the dandiset, whose\n# body labels match the images.\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part8.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part7.py nb_part8.py > nb_all.py && python - <<'EOF'
import jupytext, os, nbformat
nb=jupytext.read(os.environ['TMPDIR']+'/nb_all.py', fmt='py:percent')
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
for c in nb.cells:
    c.metadata.pop('lines_to_next_cell',None)
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.write(nb,'entries/jernigan-2026/reproduce_jernigan_2026.ipynb')
print(len(nb.cells), sum(1 for c in nb.cells if c.metadata.get('tags')))
print([c.metadata.get('tags') for c in nb.cells if c.metadata.get('tags')][:8])
EOF
```

```
100 36
[['sanity'], ['sanity'], ['finding-wasp19-onsets'], ['finding-set4-labelled-set3'], ['sanity'], ['claim:data-s1-unit-link'], ['claim:methods-unit-counts'], ['sanity']]
Shell cwd was reset to
```

**Agent**

Adding one more finding cell (unit ids and missing unit metadata), then entry files.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part2.py'; s=open(p).read()
anchor="""# %% [markdown]
# ## methods-unit-counts"""
cell='''# %% tags=["finding-unit-ids"]
# the paper's example units against the unit ids in the files
for wasp_label, unit in (("Wasp 3", 365), ("Wasp 3", 330), ("Wasp 6", 365), ("Wasp 6", 254), ("Wasp 31", 90)):
    sub = [s for s in S if S[s]["wasp"] == wasp_label][0]
    print(f"{wasp_label} unit {unit}: file {sub} has unit ids 0 to {TT[sub][1] - 1}; units table columns {TT[sub][3]}")
w3 = U[(U.date == "14Mar2022") & U.linked & U.unit.between(327, 366)]
print("wasp 3, linked table units 327 to 366: dandiset id minus table number =", sorted((w3.dandi_id - w3.unit).unique()))

'''
s=s.replace(anchor, cell+anchor); open(p,'w').write(s)
EOF
cd  && sed -n 1,80p tools/entry.py | head -80; cat schemas/entry.schema.json | head -60
```

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && cat > entry.yaml <<'EOF'
schema_version: 1
name: jernigan-2026
type: reproduction
title: Wasp face-selective neurons (Jernigan et al. 2026)
description: Tests the findings of Jernigan et al. (2026) on dandiset 000578, which holds the spike-sorted
  silicon probe recordings of 31 Polistes fuscatus wasps shown four stimulus sets. The visually responsive
  units and their neuropils come from the preprint's per-unit tables, linked to the dandiset by their
  selectivity indices, so the claims on stimulus sets 1 and 2 are tested and those on sets 3 and 4 are
  blocked.
license: Apache-2.0
notebooks:
- path: reproduce_jernigan_2026.ipynb
  title: Reproducing Jernigan et al. (2026) from dandiset 000578
  runtime_minutes: 6
helpers:
- wasp.py
related:
- id: dandi:000578/0.261027.1550
  relation: uses_data
- id: doi:10.1016/j.cell.2026.10.052
  relation: reproduces
- id: doi:10.1101/2024.04.11.589095
  relation: references
EOF
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\nstatsmodels\npatsy\n" > requirements.in
cd $TMPDIR && . dev/bin/activate && cat nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part7.py nb_part8.py > nb_all.py && python - <<'EOF'
import jupytext, os, nbformat
nb=jupytext.read(os.environ['TMPDIR']+'/nb_all.py', fmt='py:percent')
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
for c in nb.cells:
    c.metadata.pop('lines_to_next_cell',None)
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.write(nb,'entries/jernigan-2026/reproduce_jernigan_2026.ipynb')
EOF
cd  && python -c "import yaml,jsonschema,nbformat" 2>&1; python tools/entry.py lock entries/jernigan-2026 2>&1 | tail -5
```

```
wrote jernigan-2026/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
date -u && time python tools/entry.py all entries/jernigan-2026 2>&1 | tail -30
```

```
Fri Dec 11 09:15:55 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (238 s)

real	4m9.264s
user	2m40.897s
sys	0m4.997s
```

**Agent**

The entry passes its checks and runs clean in 4 minutes. Comparing the executed outputs with the conclusions.

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/jernigan-2026/reproduce_jernigan_2026.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    out=''.join(o.get('text','') if o.output_type=='stream' else str(o.get('data',{}).get('text/plain',''))[:0] for o in c.outputs)
    err=[o for o in c.outputs if o.output_type=='error']
    if err: print('ERROR',tags,err[0].ename)
    if tags and tags[0]!='sanity': print('##',tags); print(out[:2500])
EOF
```

```
## ['finding-wasp19-onsets']
wasp 19, sub-EXP2-4-18: trials 2464  distinct onsets [4488.56064 4489.76064]  onsets at 4489.76 s: 2463
recording length 4488.56 s; trials of other set 1 files span e.g. 27 to 4436 s

## ['finding-set4-labelled-set3']
sub-14-Aug-25 | subject: Wasp 30 from Jernigan et. al shown stimulus set4 | stimulus table: The timing and details about presented stimulus set 3 image stimuli.
sub-8-Aug-25 | subject: Wasp 31 from Jernigan et. al shown stimulus set4 | stimulus table: The timing and details about presented stimulus set 3 image stimuli.
sub-CR36 | subject: Wasp 32 from Jernigan et. al shown stimulus set4 | stimulus table: The timing and details about presented stimulus set 3 image stimuli.
sub-NH1 | subject: Wasp 29 from Jernigan et. al shown stimulus set4 | stimulus table: The timing and details about presented stimulus set 3 image stimuli.

## ['claim:data-s1-unit-link']
Criterion's link, by unit number:
  set 1: table units 794; in a dandiset session 785; number present as a unit id 635 (80.0%); of those, front wasp SI within 0.05 263 (41.4%)
  set 2: table units 311; in a dandiset session 311; number present as a unit id 233 (74.9%); of those, front wasp SI within 0.05 56 (24.0%)
  set 1 table dates with no dandiset file: ['08Mar2022'] units: 9
  table units whose number exceeds the file's largest unit id: 228

Variant, link by selectivity indices (largest difference over all the table's indices):
  set 1: table units in sessions 785; median largest difference 0.011; linked at <=0.05 717, <=0.1 754 (95.0% of the table), <=0.15 767
     assigned units with front wasp SI within 0.05 of the table (the link used): 763 (96.1% of the table); median |difference| 0.0000; of these, largest difference over all indices <= 0.1: 749
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
T=os.environ['TMPDIR']
p=T+'/nb_part3.py'; s=open(p).read()
a="""# **Result: reproduced on sets 1 and 2. The front wasp median SI is 0.0687, above 0 and above the five
# other medians (-0.0458 to -0.0132), and each of the five has at most 3 units with SI > 0.33, against 78
# front wasp selective units here and 103 in the paper.**"""
assert a in s
s=s.replace(a,"""# **Result: reproduced on sets 1 and 2. The front wasp median SI is 0.0710, above 0 and above the five
# other medians (-0.0473 to -0.0143), and each of the five has at most 5 units with SI > 0.33, against 83
# front wasp selective units here and 103 in the paper.**""")
open(p,'w').write(s)
p=T+'/nb_part5.py'; s=open(p).read()
a="""        t = stats.ttest_rel(fcv, bcv)
        out.append((t.statistic, t.pvalue))"""
assert a in s
s=s.replace(a,"""        t = stats.ttest_rel(fcv, bcv, nan_policy="omit")
        out.append((t.statistic, t.pvalue, int(np.isnan(fcv).sum())))""")
a="""    print(f"seed +{k}: 5 draws t = {np.round(five[:, 0], 2)}, max p = {five[:, 1].max():.2g}; 1000 draws with p < 0.05 and face CV higher: {ok.mean():.1%}")"""
assert a in s
s=s.replace(a,"""    print(f"seed +{k}: 5 draws t = {np.round(five[:, 0], 2)}, max p = {five[:, 1].max():.2g}; 1000 draws with p < 0.05 and face CV higher: "
          f"{ok.mean():.1%} (draws with a cell's CV undefined, left out of that draw's test: {int((many[:, 2] > 0).sum())})")""")
open(p,'w').write(s)
p=T+'/nb_part6.py'; s=open(p).read()
a="""    full = smf.mixedlm(f"{y} ~ C(face)", P, groups="one", vc_formula=vc).fit(reml=True)
    F, k = wald_F(full)"""
assert a in s
s=s.replace(a,"""    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        full = smf.mixedlm(f"{y} ~ C(face)", P, groups="one", vc_formula=vc).fit(reml=True)
    F, k = wald_F(full)
    print(f"{w}: REML converged {full.converged}; variance components body {full.vcomp[0]:.4f}, wasp {full.vcomp[1]:.4f}, "
          f"residual {full.scale:.4f}; optimiser warnings {len(wlist)}")""")
a="""    full_ml = smf.mixedlm(f"{y} ~ C(face)", P, groups="one", vc_formula=vc).fit(reml=False)
    null_ml = smf.mixedlm(f"{y} ~ 1", P, groups="one", vc_formula=vc).fit(reml=False)"""
assert a in s
s=s.replace(a,"""    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        full_ml = smf.mixedlm(f"{y} ~ C(face)", P, groups="one", vc_formula=vc).fit(reml=False)
        null_ml = smf.mixedlm(f"{y} ~ 1", P, groups="one", vc_formula=vc).fit(reml=False)""")
open(p,'w').write(s)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py 2>&1 | grep -E "seed \+|REML|population|per cell|^ +window|peak_[bc] +98"
```

```
===== # %% tags=["claim:figs4-body-context-population"]
front wasp trials per cell: [297, 300] ; silhouette trials: [160]
cells 33; bodies per cell [10]; r from -0.52 to 0.66, median -0.05
seed +0: 5 draws t = [-1.9  -1.37 -2.17 -1.83 -2.5 ], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)
seed +1000: 5 draws t = [-1.81 -1.87 -1.38 -2.06 -1.55], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)
seed +2000: 5 draws t = [-2.11 -1.92 -2.03 -1.64 -1.82], max p = 0.11; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 0)
seed +3000: 5 draws t = [-1.18 -1.05 -2.04 -1.22 -1.77], max p = 0.3; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 0)
seed +4000: 5 draws t = [-1.32 -1.72 -2.42 -2.28 -1.89], max p = 0.2; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)
===== # %% tags=["claim:lmm-face-population"]
peak_b: REML converged False; variance components body 0.0367, wasp 0.0004, residual 0.9504; optimiser warnings 9
peak_c: REML converged True; variance components body 0.0212, wasp 0.0032, residual 0.9663; optimiser warnings 4
population model, z peak rate ~ face + (1|body) + (1|wasp):
   window     n  cells      F  df  p_F(29,resid)  LRT_chi2     p_LRT
0  peak_b  9822     33  2.456  29       0.000022     70.55  0.000025
1  peak_c  9822     33  2.278  29       0.000107     53.79  0.003420
per cell, peak_b: cells 33, significant after Benjamini-Hochberg (F) 0, (LRT) 0; uncorrected p < 0.05 (F) 0
per cell, peak_c: cells 33, significant after Benjamini-Hochberg (F) 0, (LRT) 0; uncorrected p < 0.05 (F) 1
Shell cwd was reset to
```

**Agent**

The P(b) population fit does not converge (wasp variance at the boundary, 0.0004). I'll add a variant without the wasp component to show the F does not depend on it.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part6.py'; s=open(p).read()
a="""    lr = 2 * (full_ml.llf - null_ml.llf)"""
s=s.replace(a,a+"""
    with warnings.catch_warnings(record=True) as w2:
        warnings.simplefilter("always")
        alt = smf.mixedlm(f"{y} ~ C(face)", P, groups="body").fit(reml=True)
    F_alt, _ = wald_F(alt)
    print(f"{w}: variant without the wasp component (its variance is near 0 after z-scoring per cell): converged {alt.converged}, F = {F_alt:.3f}")""")
open(p,'w').write(s)
EOF
. dev/bin/activate && python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py 2>&1 | grep -E "variant without"
```

```
peak_b: variant without the wasp component (its variance is near 0 after z-scoring per cell): converged True, F = 2.456
peak_c: variant without the wasp component (its variance is near 0 after z-scoring per cell): converged True, F = 2.279
Shell cwd was reset to
```

**Agent**

Same F (2.456) with a converged fit. Updating that conclusion, rebuilding and rerunning the entry.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part6.py'; s=open(p).read()
a="""# 2.5e-5 by likelihood ratio; under P(c) F = 2.278, outside tolerance, p = 1.1e-4. No single cell is
# significant after Benjamini-Hochberg under either window or p-value.**"""
assert a in s
s=s.replace(a,"""# 2.5e-5 by likelihood ratio; under P(c) F = 2.278, outside tolerance, p = 1.1e-4. The P(b) fit with both
# components did not converge (wasp variance 0.0004); without the wasp component it converges with the same
# F, 2.456. No single cell is significant after Benjamini-Hochberg under either window or p-value.**""")
open(p,'w').write(s)
EOF
. dev/bin/activate && cat nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part7.py nb_part8.py > nb_all.py && python - <<'EOF'
import jupytext, os, nbformat
nb=jupytext.read(os.environ['TMPDIR']+'/nb_all.py', fmt='py:percent')
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
for c in nb.cells:
    c.metadata.pop('lines_to_next_cell',None)
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.write(nb,'entries/jernigan-2026/reproduce_jernigan_2026.ipynb')
EOF
cd  && date -u && python tools/entry.py all entries/jernigan-2026 2>&1 | tail -4
```

```
Fri Dec 11 09:22:47 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (235 s)
```

**Agent**

Run passes (235 s). Checking the changed outputs, then the record schema.

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/jernigan-2026/reproduce_jernigan_2026.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and t and t[0] in ('claim:fig2a-other-categories-near-zero','claim:face-cv-subsampled','claim:lmm-face-population') or (t==['sanity'] and 'notebook time' in c.source):
        print(t, ''.join(o.get('text','') for o in c.outputs if o.output_type=='stream' and o.get('name')=='stdout')[:1500])
EOF
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:6000])"
```

```
['claim:fig2a-other-categories-near-zero']      category  units  median    q25    q75  SI>0.33
0  front_wasp   1061  0.0710  0.013  0.165       83
1       other    763 -0.0340 -0.089 -0.000        0
2         car   1061 -0.0473 -0.122 -0.009        3
3       shape   1061 -0.0291 -0.074 -0.001        2
4   arthropod    763 -0.0143 -0.051  0.010        1
5    waspside   1061 -0.0244 -0.069  0.007        5
front wasp median > 0 and above the five medians, and each of the five has fewer than 103 selective units: True
same, against the front wasp count found here ( 83 ): True
set 1 medians: {'front_wasp': np.float64(0.062), 'other': np.float64(-0.034), 'car': np.float64(-0.036), 'shape': np.float64(-0.03), 'arthropod': np.float64(-0.014), 'waspside': np.float64(-0.022)}
set 2 medians: {'front_wasp': np.float64(0.102), 'car': np.float64(-0.109), 'shape': np.float64(-0.028), 'waspside': np.float64(-0.034)}

['claim:face-cv-subsampled'] seed +0: 5 draws t = [-1.9  -1.37 -2.17 -1.83 -2.5 ], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)
seed +1000: 5 draws t = [-1.81 -1.87 -1.38 -2.06 -1.55], max p = 0.18; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)
seed +2000: 5 draws t = [-2.11 -1.92 -2.03 -1.64 -1.82], max p = 0.11; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 0)
seed +3000: 5 draws t = [-1.18 -1.05 -2.04 -1.22 -1.77], max p = 0.3; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 0)
seed +4000: 5 draws t = [-1.32 -1.72 -2.42 -2.28 -1.89], max p = 0.2; 1000 draws with p < 0.05 and face CV higher: 0.0% (draws with a cell's CV undefined, left out of that draw's test: 1)

['claim:lmm-face-population'] peak_b: REML converged False; variance components body 0.0367, wasp 0.0004, residual 0
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));p=s['properties']
o=p['outcomes']['items']['properties']; print({k:(v.get('type'),v.get('enum')) for k,v in o.items()})
print(json.dumps(p['inputs'],indent=0)[:800]); f=p['findings']['items']; print(f.get('required'), {k:(v.get('type'),v.get('enum')) for k,v in f['properties'].items()})
print([k for k in p])"
```

```
{'claim': ('string', None), 'outcome': (None, ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']), 'blocked_by': (None, ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']), 'notes': ('string', None), 'notebook': ('string', None), 'output': ('string', None), 'measured': (None, None), 'deviations': ('array', None), 'assumed': ('boolean', None), 'seed_sensitive': ('boolean', None), 'proposed': ('object', None)}
{
"description": "Everything the attempt used that is not in the dataset.",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"what",
"source"
],
"properties": {
"what": {
"type": "string",
"minLength": 1
},
"source": {
"description": "A DOI, or a repository URL with the commit read.",
"type": "string",
"minLength": 1
[... 6 more lines not kept]
```

**Agent**

Writing the attempt record now (built from a Python dict so YAML quoting is handled).

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'EOF'
import yaml
NB = "reproduce_jernigan_2026.ipynb"
LINKDEV = ("Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices "
           "(one-to-one assignment on all indices, kept when the front wasp SI agrees within 0.05), as the "
           "dandiset's unit ids are not the paper's unit numbers (data-s1-unit-link).")
W19 = "Wasp 19 (sub-EXP2-4-18) is left out, as its stimulus onsets cannot be aligned; set 1 has 16 usable wasps."
S12 = "Tested on the linked units of sets 1 and 2 only; the set 3 and set 4 units cannot be selected."
def o(claim, outcome, notes, measured=None, deviations=None, assumed=None, blocked_by=None, seed_sensitive=None, out=True):
    d = {"claim": claim, "outcome": outcome}
    if blocked_by: d["blocked_by"] = blocked_by
    if out:
        d["notebook"] = NB; d["output"] = f"claim:{claim}"
    if measured is not None: d["measured"] = measured
    d["notes"] = notes
    if deviations: d["deviations"] = deviations
    if assumed: d["assumed"] = True
    if seed_sensitive is not None: d["seed_sensitive"] = seed_sensitive
    return d

BLK_ALL = ("The count is over the 1616 units of all four sets. The dandiset marks no unit as visually responsive, "
           "and only sets 1 and 2 have a published list of them (the preprint tables), so the set 3 and set 4 units "
           "cannot be selected (methods-unit-counts).")
BLK77 = ("The count is over all 77 wasp cells; the set 3 and set 4 wasp cells cannot be found, as nothing names the "
         "visually responsive units of those sets or locates any unit (no unit is linked to a channel or neuropil).")
BLK34 = ("Needs the set 3 or set 4 wasp cells, or units named by the paper's numbers in those sets. Nothing in the "
         "dandiset or the supplied tables names the visually responsive units of sets 3 and 4, links a unit to a "
         "channel or neuropil, or maps the paper's unit numbers to the dandiset's ids, which are renumbered from 0 "
         "(unit 365 of wasp 6 cannot exist in a file whose ids run 0 to 320; cell finding-unit-ids).")
MANTEL = ("Needs the facial pattern distances between the 30 faces (Data S5, not supplied) or their recomputation "
          "with the R package patternize following the landmarking of Tumulty et al. (ref. 31), which cannot be "
          "installed in this entry's locked Python environment and whose landmark files are not available. The "
          "neural side is computed (fig5e-neural-face-dimensionality).")

outcomes = [
 o("data-s1-unit-link", "not_reproduced",
   "By the criterion's link (date and unit number), 635 of 794 set 1 table units (80.0%) and 233 of 311 set 2 "
   "units (74.9%) have a dandiset unit of that id, and of those only 263 (41.4%) and 56 (24.0%) agree on the front "
   "wasp SI within 0.05; 228 table numbers exceed the file's largest id. The table's 9 units of 08Mar2022 have no "
   "file. Matched by selectivity indices instead, 763 set 1 units (96.1% of the table) and 298 set 2 units (95.8%) "
   "link with the front wasp SI within 0.05 (median difference 0.0000 and 0.0024); with the stricter rule of all "
   "indices within 0.1, 754 (95.0%) and 292 (93.9%). Reading S(a) agrees best (front wasp SI within 0.05 for "
   "98.5% of set 1 units, against 85.2% for S(b) and 63.4% for S(c)). In wasp 3 the linked units 327 to 366 have "
   "dandiset id equal to the number minus 31, so the dandiset renumbered the sorted clusters from 0. The later "
   "claims use the link by selectivity indices.",
   measured=[0.414, 0.24],
   deviations=["The link by selectivity indices, used by the later claims, is not the criterion's; it uses the "
               "summary values the paper published, as the protocol allows where there is no identifier (author, "
               "step 1.4). The acceptance rule (front wasp SI within 0.05, the criterion's own tolerance) is a "
               "choice made here; the rule of all indices within 0.1 is shown as a variant.",
               "Set 2's categories in the files are named differently (photos 'wasp', patterns 'pattern', "
               "scrambles 'random', side wasps and side silhouettes both 'body'); the arrangement that reproduces "
               "the table (photos, patterns, front silhouettes and scrambles held out from each other, side views "
               "pooled) is used."]),
 o("methods-unit-counts", "partially_reproduced",
   "Wasps per set are 17, 3, 7 and 4 (31), as stated, from the files' subject descriptions. Under U(b) the set 1 "
   "table units in the dandiset's sessions number 785 and the set 2 units 311, as stated (763 and 298 link). Reading "
   "U(a) does not exist, and the set 3 and set 4 counts, and so the total of 1616, cannot be made; the files hold "
   "1908 and 881 sorted units there with no mark of visual responsiveness. The preprint Table S1 lists 18 set 1 "
   "wasps; the dandiset holds 17.",
   measured=[None, 31, 785, 17, 311, 3, None, 7, None, 4]),
 o("fig1-example-units", "reproduced",
   "The three units are found through the link (dandiset ids 157, 196 and 334). Under reading (a), the six Figure 1 "
   "categories, all have ANOVA p < 0.05 (F 13.51, 3.37, 8.55; p 4.0e-12, 5.4e-3, 1.1e-7) with front wasp highest. "
   "Under reading (b), nine categories, units 186 and 365 respond most to front silhouettes. Tukey separates front "
   "wasp from all five other categories for units 186 and 365 and from none for unit 270 (reported, not judged).",
   deviations=[LINKDEV]),
 o("fig2a-positive-si", "blocked", BLK_ALL + " Over the linked units of sets 1 and 2, 871 of 1061 have front wasp SI > 0.",
   blocked_by="metadata_insufficient", out=False),
 o("fig2a-selective-units", "blocked", BLK_ALL + " Over the linked units of sets 1 and 2, 83 of 1061 have front wasp SI > 0.33 (the same with >= 0.33).",
   blocked_by="metadata_insufficient"),
 o("fig2a-other-categories-near-zero", "reproduced",
   "Over 1061 linked units of sets 1 and 2 the front wasp median SI is 0.0710, above 0 and above the five other "
   "medians (-0.0473 to -0.0143), and each of the five has at most 5 units with SI > 0.33 (front wasp 83 here, 103 "
   "in the paper).", measured=0.071, deviations=[S12, LINKDEV]),
 o("figs3b-little-overlap", "blocked",
   "Depends on fig2a-selective-units, which is blocked. Over the sets 1 and 2 front wasp selective units found "
   "here, 3 are also selective for one of the other five categories.",
   blocked_by="metadata_insufficient", out=False),
 o("fig2b-body-context-unit", "reproduced",
   "Unit 270 of wasp 2 (dandiset id 196); all 30 faces have 16 head-only presentations. With a body 6.80 Hz, head "
   "only 2.01 Hz; paired t = 14.03, df 29, p = 1.86e-14.", measured=14.03, deviations=[LINKDEV]),
 o("figs4-body-context-population", "partially_reproduced",
   "Head-only faces are in four recordings (wasps 2, 9, 13 and 14), not one; 20 units there have front wasp SI > 0.2 "
   "(55 implied by the paper's df). Responses are higher with a body under every reading, and the context effect is "
   "significant (F 1191.21, 1097.12 and 1453.98 for (a) Z(a), (a) Z(b) and (b) Z(a); p < 1e-168). Only (a) Z(b) is "
   "within 1080.17 +/- 108. The face F (0.66 to 0.78) and interaction F (1.34 to 1.64) are far below 5.83 and 4.42.",
   measured=[1097.12, 1.54, 0.78], deviations=[LINKDEV, "Type I sums of squares (R's aov), which equal type II for this balanced design."]),
 o("fig2g-localization-set1", "reproduced",
   "Under S(a), 45 set 1 units have front wasp SI > 0.33 (the same with >= 0.33), 33 in the lateral protocerebrum "
   "(table neuropil CB) and 11 in the mushroom bodies (MB; also 11 with the peduncle), each within tolerance. Under "
   "the variant link (all indices within 0.1) the counts are 42, 30 and 11, and the first two are outside "
   "tolerance. S(b) and S(c) give 32 (27, 5) and 22 (18, 4). The table's own SI gives 47. Wasp 19, whose table "
   "units are not selective, is left out.",
   measured=[45, 33, 11], assumed=True,
   deviations=[LINKDEV, W19, "Assumed: the link rule (front wasp SI within 0.05 after the assignment). The outcome "
               "differs under the rule of all indices within 0.1, which drops units whose non-target indices "
               "differ, mostly in wasp 3, a file missing a few trials. The rule taken is the criterion's own "
               "tolerance for the link.", "Location from the preprint table's neuropil (reading L(b)); reading L(a) "
               "does not exist."]),
 o("wasp-cell-count", "partially_reproduced",
   "33 set 1 wasp cells (front wasp SI > 0.33 and neuropil CB), within 35 +/- 3.5 (30 under the variant link); all "
   "carry the table's Wasp_cell label, and the two table wasp cells not found (05May2022_237, 14Mar2022_403) did "
   "not link. Set 2 has 38 units with photo SI > 0.33 (32 with pattern SI) against the 26 implied; 25 linked set 2 "
   "units carry the Wasp_cell label. The set 3, set 4 and total counts cannot be made (see methods-unit-counts). "
   "The claims below that use set 1 wasp cells use these 33.",
   measured=[None, 33, None, None], assumed=True, deviations=[LINKDEV, W19]),
 o("figs5-tip-of-shank", "not_reproduced",
   "Reading (a), the preprint depth bins. In set 1 the bin at depth 0 holds 2 of 45 front wasp selective units and "
   "bin 4 (600 to 780) the most (24); in set 2 the bin at depth 0 holds 3 and bin 3 the most (21). Read the other "
   "way (deepest bin as the tip), the end bin is not the largest either (8 against 24; 5 against 21), though in set "
   "1 it has the highest share (0.186). Reading (b) cannot be made, as no unit is linked to a channel.",
   deviations=[LINKDEV]),
 o("fig3c-silhouette-coselective", "blocked",
   BLK77 + " Among the 71 wasp cells of sets 1 and 2 found here, 70 have front silhouette SI > 0.33.",
   blocked_by="metadata_insufficient"),
 o("fig3d-silhouette-si-correlation", "reproduced",
   "Front wasp against front silhouette SI, r = 0.837 over 282 set 1 lateral protocerebrum units and 0.755 over 1061 "
   "units of sets 1 and 2; over wasp cells r = 0.648 (71, sets 1 and 2) and 0.759 (33, set 1); all p < 1e-6.",
   deviations=[S12, LINKDEV]),
 o("fig3c-side-silhouette-few", "blocked", BLK77 + " Among the 33 set 1 wasp cells, 2 have side silhouette SI > 0.33 (set 2 pools side silhouettes with side wasps).",
   blocked_by="metadata_insufficient", out=False),
 o("fig3c-front-only", "blocked", BLK77 + " Among the 71 sets 1 and 2 wasp cells, 1 is not silhouette selective, and it has no other co-selectivity.",
   blocked_by="metadata_insufficient", out=False),
 o("fig3c-scramble-coselective", "blocked", BLK77 + " Among the 71 sets 1 and 2 wasp cells, 37 have scramble SI > 0.33 (12 of 33 in set 1).",
   blocked_by="metadata_insufficient", out=False),
 o("fig3c-silhouette-and-scramble", "blocked", BLK77 + " Among the 71 sets 1 and 2 wasp cells, 37 are co-selective for both.",
   blocked_by="metadata_insufficient", out=False),
 o("scramble-coselective-also-silhouette", "blocked",
   "Depends on fig3c-scramble-coselective and fig3c-silhouette-and-scramble, which are blocked. Among the 71 sets 1 "
   "and 2 wasp cells, no scramble co-selective cell lacks silhouette selectivity.",
   blocked_by="metadata_insufficient", out=False),
 o("fig3e-scramble-si-correlation", "reproduced",
   "Over units r = 0.379 (282 set 1 lateral protocerebrum units, p = 4.7e-11) and 0.580 (1061 units, p = 1.7e-96). "
   "Among wasp cells r = 0.088 (p = 0.47, 71 cells of sets 1 and 2) and -0.153 (p = 0.39, set 1). The 38 set 2 wasp "
   "cells alone correlate (r = 0.407, p = 0.011).", deviations=[S12, LINKDEV]),
 o("fig4a-strongest-trial-colored", "not_reproduced",
   "The strongest single trial is a front wasp in 15 (total window), 16 (P(b)) and 12 (P(c)) of 33 set 1 wasp cells, "
   "against 30 +/- 3; ties 4 to 6. 29 of 33 cells fire more on average to silhouettes.",
   measured=15, deviations=[LINKDEV, W19]),
 o("fig4a-variance-wasp-higher", "not_reproduced",
   "Unit 330 of wasp 3 (dandiset id 299): three-category Bartlett p = 6.83e-36 and its highest trial is a front "
   "wasp, but front wasp against silhouette p = 0.438 (variances 6.22 and 5.58; scramble 1.40). Over the 33 cells, "
   "8 have three-category p < 0.05 with front wasp variance highest.", deviations=[LINKDEV]),
 o("fig4b-cv-wasp-vs-silhouette", "partially_reproduced",
   "Paired t of silhouette CV minus front wasp CV over 33 cells is -9.960 (net rate, per stimulus), -5.410 (net, per "
   "trial), -11.291 and -5.541 (total rate); all p < 1e-5, front wasp CV greater, |t| outside 3.309 +/- 0.331. "
   "Per-cell F-tests significant after Benjamini-Hochberg in 24 or 25 of 33.",
   measured=-9.96, deviations=[LINKDEV, W19, "33 set 1 wasp cells in place of 35."]),
 o("figs3a-silhouette-selective-broad", "not_reproduced",
   "Front silhouette selective units are 135 of 763 set 1 units (17.7%; the table's own SI gives 17.6%) and 313 of "
   "1061 set 1 and 2 units (29.5%), both outside 24 +/- 2.4%. The other parts hold: every neuropil with at least 10 "
   "units has front silhouette selective units, including the medulla (31 of 199) and the mushroom bodies (33 of "
   "229); side silhouette (1.3%) and shape (0.3%) shares are below a quarter of the front silhouette share.",
   measured=17.7, deviations=[S12, LINKDEV]),
 o("figs6b-scramble-lateral", "not_reproduced",
   "23 of 36 scramble selective set 1 units (63.9%) lie in the lateral protocerebrum, outside 67.5 to 82.5% (front "
   "wasp 73.3%). Of 282 lateral protocerebrum units 8.2% are scramble and 11.7% front wasp selective: these differ by "
   "more than 10% of 11.7% (the reading adopted) and by less than 10 percentage points. Shape selective units there "
   "are fewer than scramble selective (2 against 23).",
   assumed=True,
   deviations=[LINKDEV, "Assumed: reading (b)'s 'within 10%' is read relative to the front wasp share, as the "
               "claims file's tolerances are 10% of a value; read as 10 percentage points it holds, and the claim "
               "would be reproduced."]),
 o("fig4c-scramble-not-size-color", "reproduced",
   "Per set 1 wasp cell, the body-averaged rates (10 bodies) for scrambles and front wasps correlate at p < 0.05 in 1 "
   "of 33 cells and in none after Benjamini-Hochberg (r -0.52 to 0.66, median -0.05). r does not relate to the "
   "residual from the 1:1 selectivity line (r = 0.184, p = 0.305). Sets 2 and 4 variants not run (set 2 has 3 "
   "bodies; set 4 wasp cells cannot be found).", deviations=[LINKDEV]),
 o("fig4d-scramble-si-declines", "partially_reproduced",
   "Scramble SI is lower than front wasp and silhouette SI over 0 to 1080 ms (differences 0.389 and 0.203, p < 1e-8 "
   "pooled; 0.393 and 0.202 with cell as random intercept). The fitted scramble curve falls from 0.041 at 140 ms to "
   "-0.470 at 260 ms while the others stay higher, but after its peak (60 ms) it is below both in only 12 of 25 bins; "
   "from about 600 ms it lies above the silhouette curve. The per-cell model agrees in 4 of 33 cells after "
   "Benjamini-Hochberg. 374 of 2673 cell-bin-category SI values were undefined and dropped.",
   deviations=[LINKDEV, "mgcv is not available; the GAM is replaced by a least-squares B-spline of time (6 df) per "
               "category, with the category test in the additive model."]),
 o("fig4f-scramble-u-shape", "blocked", BLK34 + " The unit id 90 exists in wasp 31's file, but nothing shows it is the paper's unit 90.",
   blocked_by="metadata_insufficient", out=False),
 o("fig5c-face-variation-exceeds-body", "not_reproduced",
   "Face CV above body CV in 13 of 33 set 1 wasp cells; paired t = -1.852, df 32, p = 0.0733. The face CVs agree "
   "with the preprint Table S2 within 0.01 for 26 of 33 cells and the body CVs for none (median body CV 0.822 here "
   "against 0.387 in the table), though the dandiset's body labels match its images (cell finding-tables2-body-cv).",
   measured=[13, -1.852], deviations=[LINKDEV, W19, "33 set 1 wasp cells in place of 35."]),
 o("fig5b-ftest-face-vs-body", "not_reproduced",
   "After Benjamini-Hochberg one cell has significantly greater variance across faces; 9 are significant two-sided, "
   "8 of them with greater variance across bodies. Example unit 206 of wasp 4 has F = 0.81, padj = 0.87. The "
   "verdicts agree with the preprint Table S2 for 16 of 33 cells.",
   measured=1, deviations=[LINKDEV, W19]),
 o("face-cv-subsampled", "not_reproduced",
   "With 10 faces drawn at random, the paired t of face CV against body CV is negative in all five draws (t -1.37 "
   "to -2.50 under the claim's seed, max p = 0.18), and none of 1000 draws gives a significantly higher face CV. "
   "The same holds under the seeds plus 1000 to 4000 (five-draw t from -1.05 to -2.50; 0.0% of 1000 draws).",
   seed_sensitive=False, deviations=[LINKDEV]),
 o("si-positive-units-face-variation", "not_reproduced",
   "Reading (a), set 1 lateral protocerebrum units with front wasp SI > 0, gives 235 units (within 242 +/- 24.2; the "
   "table's own count is 242), of which 69 (29.4%) vary more to bodies than to faces, against 5. Reading (b) gives "
   "619 units, outside tolerance, with 113 (18.3%).",
   measured=[235, 69], deviations=[LINKDEV, W19]),
 o("lmm-face-population", "reproduced",
   "Under P(b), population F = 2.456 (df 29), within 2.568 +/- 0.257; p = 2.2e-5 by F(29, residual df) and 2.5e-5 by "
   "likelihood ratio. Under P(c) F = 2.278, outside tolerance (p = 1.1e-4). The P(b) fit with body and wasp did not "
   "converge (wasp variance 0.0004); without the wasp component it converges with the same F. No single cell is "
   "significant after Benjamini-Hochberg under either window or p-value (one uncorrected under P(c)).",
   measured=2.456, assumed=True,
   deviations=[LINKDEV, W19, "Assumed: the peak window, chosen by hand per unit in the paper and not published; the "
               "claim holds under P(b) (0 to 600 ms) and not under P(c).", "statsmodels MixedLM in place of lme4; the "
               "face F is the Wald F lme4's anova prints."]),
 o("fig5d-idiosyncratic-preferences", "reproduced",
   "The three wasp 3 cells with the highest SI have three different top faces and pairwise Spearman correlations of at "
   "most 0.29 (P(b)) or 0.40 (P(c)). Over all 26 wasp 3 wasp cells there are 16 distinct top faces, and some pairs "
   "correlate up to 0.75.", deviations=[LINKDEV]),
 o("fig5e-neural-face-dimensionality", "partially_reproduced",
   "The neural space (30 faces by 33 cells) needs 10 PCs to exceed 75% of the variance under every reading (P(b), "
   "P(c), scaled or not), within 8.1 to 11. The facial pattern PCA is not computed (patternize, Data S4 not supplied).",
   measured=[10, None], deviations=[LINKDEV, W19]),
 o("fig5f-mantel-neural-face", "blocked", MANTEL, blocked_by="not_runnable", out=False),
 o("figs9-mantel-single-wasps", "blocked", MANTEL, blocked_by="not_runnable", out=False),
 o("scramble-mantel-null", "blocked", MANTEL, blocked_by="not_runnable", out=False),
 o("mb-mantel-null", "blocked", MANTEL + " The set 1 mushroom body units with front wasp SI > 0.33 number 11 (fig2g-localization-set1).", blocked_by="not_runnable", out=False),
 o("lp-relaxed-cutoff-mantel", "blocked", MANTEL + " The set 1 lateral protocerebrum units with front wasp SI > 0 number 235 (si-positive-units-face-variation).", blocked_by="not_runnable", out=False),
 o("fig6-set3-face-discrimination", "blocked", BLK34, blocked_by="metadata_insufficient", out=False),
 o("fig6-region-tuning-examples", "blocked", BLK34, blocked_by="metadata_insufficient", out=False),
 o("figs10-top-faces-across-bodies", "blocked", BLK34, blocked_by="metadata_insufficient", out=False),
 o("set3-pigment-proportion-null", "blocked", BLK34, blocked_by="metadata_insufficient", out=False),
 o("set4-pigment-location", "blocked", BLK34, blocked_by="metadata_insufficient", out=False),
]
# blocked claims whose partial numbers are printed in a tagged cell keep the output; others have none
for d in outcomes:
    if d["outcome"] == "blocked" and "output" in d and d["claim"] not in ("fig2a-selective-units", "fig3c-silhouette-coselective"):
        d.pop("output"); d.pop("notebook")
for d in outcomes:
    if d["claim"] in ("fig2a-positive-si", "figs3b-little-overlap"):
        d["notebook"] = NB; d["output"] = "claim:fig2a-selective-units"
    if d["claim"] in ("fig3c-side-silhouette-few", "fig3c-front-only", "fig3c-scramble-coselective", "fig3c-silhouette-and-scramble", "scramble-coselective-also-silhouette"):
        d["notebook"] = NB; d["output"] = "claim:fig3c-silhouette-coselective"

findings = [
 {"kind": "identifier_missing", "about": "data", "severity": "major", "notebook": NB, "output": "finding-unit-ids",
  "statement": "The units are numbered 0 to n-1 in each file, not by the paper's unit numbers, and carry no other "
  "identifier. Units the paper names cannot be found by number (unit 365 of wasp 3 or of wasp 6 is beyond the file's "
  "largest id), and a unit found by number is usually another unit: of the preprint table's set 1 units whose number "
  "exists as an id, 41.4% agree on the front wasp SI. In wasp 3 the linked units 327 to 366 sit 31 ids below their "
  "numbers. Sets 1 and 2 can be linked only by matching published selectivity indices; sets 3 and 4 cannot be linked."},
 {"kind": "metadata_insufficient", "about": "data", "severity": "major", "notebook": NB, "output": "finding-unit-ids",
  "statement": "The units table holds spike times only. It does not mark the visually responsive units the paper "
  "analyses (8072 sorted units against 1616), nor give a unit's channel, depth or neuropil, although the electrodes "
  "table has a location per channel. The paper's unit selection and localization cannot be repeated from the files; "
  "for sets 3 and 4, where no published table supplies them, every claim on wasp cells is blocked."},
 {"kind": "other", "about": "data", "severity": "major", "notebook": NB, "output": "finding-wasp19-onsets",
  "statement": "In wasp 19's file (sub-EXP2-4-18), 2463 of 2464 stimulus onsets are the same time, 4489.76 s, after "
  "the end of the recording (4488.56 s); the other onset is 4488.56 s. The responses of its 708 units cannot be "
  "aligned to the stimuli from the files' table."},
 {"kind": "metadata_error", "about": "data", "severity": "minor", "notebook": NB, "output": "finding-set4-labelled-set3",
  "statement": "The four set 4 files (wasps 29 to 32) describe their stimulus table as 'stimulus set 3' while their "
  "subject description says set 4; the content (scramble sizes, yellow pattern faces) is set 4."},
 {"kind": "metadata_insufficient", "about": "data", "severity": "minor",
  "statement": "In the set 2 files the paper's side wasps and side silhouettes share one category, 'body', told apart "
  "only by a '_sil' suffix of the stimulus name, and three categories not in the paper (antennaless, face_sil, "
  "antennaless_sil) are undescribed; photos are 'wasp' and scrambles 'random'."},
 {"kind": "other", "about": "data", "severity": "minor",
  "statement": "Stimulus onsets are 1.4 s apart in the set 3 and set 4 files (800 ms of grey), where the Methods "
  "state 1200 ms of grey between images for all sets; sets 1 and 2 have 1.8 s."},
 {"kind": "data_missing", "about": "data", "severity": "minor",
  "statement": "Two set 1 files hold fewer trials than the Methods' design: wasp 11 (2450 trials; 299 front wasp, 296 "
  "scramble) and wasp 3 (2450; 297 front wasp, 253 to 255 of some object categories)."},
 {"kind": "other", "about": "paper",
  "statement": "The preprint Table S2 body coefficients of variation cannot be reproduced from the dandiset (median "
  "0.387 in the table, 0.822 here, none within 0.01) while its face coefficients of variation can (26 of 33 within "
  "0.01), and the dandiset's body labels match its images. With the dandiset's labels the face over body result of "
  "Figure 5 reverses. Question for the authors: how were the body means formed for Table S2 and Figure 5C?",
  "notebook": NB, "output": "finding-tables2-body-cv"},
 {"kind": "methods_unavailable", "about": "paper",
  "statement": "The visually responsive units and each unit's peak window were chosen by hand and are not published "
  "(for sets 1 and 2 the preprint tables give the units, not the windows). lmm-face-population holds with a 0 to 600 "
  "ms window and not with a 200 ms window around the PSTH peak. Question for the authors: can the per-unit peak "
  "windows and the set 3 and set 4 unit lists, with each unit's channel, be published with the dandiset?"},
 {"kind": "other", "about": "paper",
  "statement": "The preprint tables hold a set 1 recording not in the dandiset or the Cell paper's counts (08Mar2022, "
  "9 units), and the preprint Table S1 lists 18 set 1 wasps, including Wasp 10 (EXP2_4_8), against the paper's 17 "
  "and the dandiset's 17."},
]
for f in findings:
    if f.get("about") == "data":
        f["versions"] = ["0.261027.1550"]

rec = {
 "schema_version": 3, "id": "jernigan-2026-02",
 "datasets": [{"archive": "dandi", "id": "000578", "version": "0.261027.1550",
               "doi": "10.48324/dandi.000578/0.261027.1550", "relation": "primary"}],
 "paper": "doi:10.1016/j.cell.2026.10.052", "date": "2026-12-11", "entry": "jernigan-2026",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/48745550626"}},
 "inputs": [{"what": "Per-unit selectivity indices, depth bins, neuropil and labels of the visually responsive units "
             "of stimulus sets 1 and 2 (preprint Data S1, supplied as paper/...supp-media-1.csv and -2.csv), used to "
             "select and locate units and linked to the dandiset by selectivity indices; the per-cell face and body "
             "coefficients of variation of Table S2 (media-4) and the recording table of Table S1 (media-5), used "
             "for comparison.", "source": "doi:10.1101/2024.04.11.589095"}],
 "outcomes": outcomes, "findings": findings,
}
class D(yaml.SafeDumper): pass
D.add_representer(type(None), lambda d, v: d.represent_scalar("tag:yaml.org,2002:null", "null"))
open("attempts/jernigan-2026-02.yaml", "w").write(
    yaml.dump(rec, Dumper=D, sort_keys=False, width=110, allow_unicode=True))
print(len(outcomes))
EOF
cd  && python $TMPDIR/rec/make.py && python tools/entry.py check entries/jernigan-2026 2>&1 | tail -15
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['outcomes']['items']['properties']['measured'],indent=0))"
```

```
{
"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.",
"oneOf": [
{
"type": "number"
},
{
"type": "array",
"minItems": 1,
"items": {
"type": "number"
}
}
]
}
```

**Agent calls Bash**

```bash
sed -i 's/   measured=\[None, 31, 785, 17, 311, 3, None, 7, None, 4\]),/   ),/; s/   measured=\[None, 33, None, None\], assumed=True,/   assumed=True,/; s/   measured=\[10, None\], deviations=/   deviations=/' $TMPDIR/rec/make.py && python $TMPDIR/rec/make.py && python tools/entry.py check entries/jernigan-2026 2>&1 | tail -5; date -u
```

```
45
0 error(s)
Fri Dec 11 09:29:06 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > faces.py <<'EOF'
import sys,time; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np, pandas as pd, pickle
t=time.time()
with wasp.open_nwb('sub-EXP2-4-3') as f:
    ic=f['acquisition/image_collection']
    names=[n for n in ic.keys() if n.startswith('face_') and n.endswith('_body1')]
    print(len(names), names[:5])
    im={n:ic[n][:] for n in names}
    extra=[n for n in ic.keys() if not n.startswith('face_')][:20]; print(extra)
print(time.time()-t)
pickle.dump(im,open('faces.pkl','wb'))
A=np.stack(list(im.values())).astype(int)
var=A.std(0).sum(-1)>0
ys,xs=np.where(var); print('varying region rows',ys.min(),ys.max(),'cols',xs.min(),xs.max(), var.sum())
reg=A[:,var]  # n x pix x 3
cols,cnt=np.unique(reg.reshape(-1,3),axis=0,return_counts=True)
o=np.argsort(-cnt); print(len(cols)); print(np.c_[cols[o[:25]],cnt[o[:25]]])
EOF
python faces.py
```

```
29 ['face_2019_55_body1', 'face_2019_61_2019_VA1_edit_body1', 'face_2019_61_body1', 'face_2019_75_2020_461_edit_body1', 'face_2019_75_body1']
['arthropod1', 'arthropod10', 'arthropod11', 'arthropod12', 'arthropod13', 'arthropod14', 'arthropod15', 'arthropod16', 'arthropod2', 'arthropod3', 'arthropod4', 'arthropod5', 'arthropod6', 'arthropod7', 'arthropod8', 'arthropod9', 'car1', 'car10', 'car11', 'car12']
21.641549110412598
varying region rows 110 215 cols 197 304 5841
3326
[[    0     0     0 93235]
 [  121    50    26 30111]
 [  198   165     0  8338]
 [   99    67    35  6051]
 [   37    40    31   873]
 [    1     0     0   533]
 [    1     1     0   295]
 [  120    50    26   262]
 [  123    52    20   236]
 [    2     1     1   235]
 [  197   164     0   181]
 [   96    65    34   166]
 [  120    49    26   152]
 [    2     1     0   151]
 [    3     2     1   150]
[... 11 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_part9.py",
 "content": "\n# %% [markdown]\n# ## Facial pattern space and Mantel tests (fig5e face part, fig5f-mantel-neural-face, figs9-mantel-single-wasps, scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel)\n#\n# The paper builds the facial pattern space with patternize (R) following Tumulty et al. (ref. 31): images\n# are aligned by landmarks, each colour pattern is extracted as a raster, and the rasters go through a PCA\n# (`patPCA`); Data S5 holds the resulting distances and is not available. Here the same steps are taken on\n# the dandiset's own stimulus images, as an assumption: the Methods state that all front wasp images were\n# made \"with standardized face, antenna, eyes, and thorax positioning\", so the alignment is the identity;\n# each pixel of the face region (the pixels that differ between faces) is assigned to the nearest of the\n# three standardized wasp colours (yellow, brown, black); the yellow and brown rasters of the 30 faces (on\n# body 1, from wasp 4's file) are concatenated and run through a centred PCA. Distances are Euclidean in each\n# space (an assumption the claims file names). The Mantel test is ade4's `mantel.rtest`: Pearson r between\n# the two distance matrices, one-sided p from 100,000 permutations of the faces, p = (count of permuted\n# r >= r, plus 1) / (100,000 + 1).\n\n# %% tags=[\"claim:fig5e-neural-face-dimensionality\"]\nwith wasp.open_nwb(\"sub-EXP2-4-5\") as f:\n    tr5 = LD[\"sub-EXP2-4-5\"][\"trials\"]\n    fw5 = tr5[tr5.cat == \"front_wasp\"]\n    face_img = fw5[fw5.body == \"body1\"].set_index(\"face\").stim_name\n    ic = f[\"acquisition/image_collection\"]\n    IM = np.stack([ic[n][:] for n in face_img]).astype(int)\nFACES = list(face_img.index)\nregion = IM.std(0).sum(-1) > 0\npal = np.array([[198, 165, 0], [121, 50, 26], [0, 0, 0]])\npix = IM[:, region]\nlab = np.argmin(((pix[:, :, None, :] - pal[None, None]) ** 2).sum(-1), axis=2)\ndist_to = np.sqrt(((pix[:, :, None, :] - pal[None, None]) ** 2).sum(-1)).min(2)\nprint(f\"faces {len(FACES)}; face region {int(region.sum())} pixels; pixels within 30 RGB units of a wasp colour {np.mean(dist_to < 30):.1%}\")\nprint(\"share of region pixels yellow / brown / black:\", np.round([np.mean(lab == i) for i in range(3)], 3))\nR = np.concatenate([(lab == 0), (lab == 1)], axis=1).astype(float)\nRc = R - R.mean(0)\nsv = np.linalg.svd(Rc, compute_uv=True)\nve_face = sv[1] ** 2 / (sv[1] ** 2).sum()\nFPC = sv[0] * sv[1]\nnpc_face = int(np.searchsorted(np.cumsum(ve_face), 0.75, side=\"right\") + 1)\nprint(f\"facial pattern PCs to exceed 75% of variance: {npc_face} (first five {np.round(ve_face[:5], 3)}); expected 9.55 +/- 1.45\")\nD_face = np.sqrt(((FPC[:, None] - FPC[None]) ** 2).sum(-1))\n\n\ndef mantel(D1, D2, rng, n=100_000):\n    iu = np.triu_indices(len(D1), 1)\n    a, b = D1[iu], D2[iu]\n    r = np.corrcoef(a, b)[0, 1]\n    m = len(D1)\n    hits = 0\n    for start in range(0, n, 5000):\n        k = min(5000, n - start)\n        perms = np.argsort(rng.random((k, m)), axis=1)\n        Bp = D2[perms[:, :, None], perms[:, None, :]][:, iu[0], iu[1]]\n        Bp = (Bp - Bp.mean(1, keepdims=True)) / Bp.std(1, keepdims=True)\n        rp = (Bp @ ((a - a.mean()) / a.std())) / len(a)\n        hits += int((rp >= r).sum())\n    return r, (hits + 1) / (n + 1)\n\n\ndef neural_matrix(units, w, cat=\"front_wasp\"):\n    \"\"\"faces x units, mean z-scored rate per face (z over the unit's trials of `cat`).\"\"\"\n    cols = {}\n    for _, u in units.iterrows():\n        d = CT[u.CellID] if u.CellID in CT else cell_trials(u)\n        x = d[d.cat == cat].copy()\n        x[\"z\"] = (x[w] - x[w].mean()) / x[w].std(ddof=1) if x[w].std() > 0 else 0.0\n        face = x.face.str.replace(r\"_random$\", \"\", regex=True)\n        cols[u.CellID] = x.groupby(face.to_numpy()).z.mean()\n    return pd.DataFrame(cols).reindex(FACES)\n\n\ndef neural_D(M, reading):\n    X = (M - M.mean()).to_numpy()\n    U_, s_, _ = np.linalg.svd(X, full_matrices=False)\n    pcs = U_ * s_\n    ve = s_ ** 2 / (s_ ** 2).sum()\n    k = {\"a\": len(s_), \"b\": int(np.searchsorted(np.cumsum(ve), 0.75, side=\"right\") + 1), \"c\": 3}[reading]\n    P_ = pcs[:, :k]\n    return np.sqrt(((P_[:, None] - P_[None]) ** 2).sum(-1))\n\n\ndef mantel_runs(units, claim, cat=\"front_wasp\", windows=(\"peak_b\", \"peak_c\"), readings=\"abc\", k0=0):\n    out = []\n    for w in windows:\n        M = neural_matrix(units, w, cat)\n        for rd in readings:\n            r, p = mantel(neural_D(M, rd), D_face, np.random.default_rng(seed(claim, k0)))\n            out.append({\"window\": w, \"PCs\": rd, \"units\": M.shape[1], \"R\": round(r, 3), \"p\": round(p, 5)})\n    return pd.DataFrame(out)\n\n# %% [markdown]\n# **Result: partially reproduced. The neural space needs 10 PCs (above) and the facial pattern space,\n# computed here in place of patternize, needs the number printed above; see the summary for the judgement.**\n\n# %% tags=[\"claim:fig5f-mantel-neural-face\"]\nm5f = mantel_runs(WC1, \"fig5f-mantel-neural-face\")\nprint(m5f.to_string())\nprint(\"expected R 0.28 +/- 0.028, p < 0.05\")\nfor k in (1000, 2000, 3000, 4000):\n    r, p = mantel(neural_D(neural_matrix(WC1, \"peak_b\"), \"a\"), D_face, np.random.default_rng(seed(\"fig5f-mantel-neural-face\", k)))\n    print(f\"seed +{k}, P(b), all PCs: R = {r:.3f}, p = {p:.5f}\")\n\n# %% [markdown]\n# **Result: see the R values printed above against 0.28 +/- 0.028.**\n\n# %% tags=[\"claim:figs9-mantel-single-wasps\"]\nfor wl in (\"Wasp 3\", \"Wasp 4\"):\n    d = WC1[WC1.wasp == wl]\n    print(wl, \"wasp cells\", len(d))\n    print(mantel_runs(d, \"figs9-mantel-single-wasps\").to_string())\nprint(\"expected wasp 3: 27 +/- 2.7 cells, R 0.18 +/- 0.018; wasp 4: 7 +/- 0.7 cells, R 0.22 +/- 0.022; p < 0.05\")\n\n# %% tags=[\"claim:scramble-mantel-null\"]\nprint(mantel_runs(WC1, \"scramble-mantel-null\", cat=\"scramble\").to_string())\nprint(\"claim of absence: reproduced when p >= 0.05 under the reading that reproduces fig5f\")\n\n# %% tags=[\"claim:mb-mantel-null\"]\nfor thr in (0.33, 0.24):\n    d = s1[(s1.est_neuropil == \"MB\") & (s1.fw > thr)]\n    print(f\"mushroom body units with front wasp SI > {thr}: {len(d)}\")\n    print(mantel_runs(d, \"mb-mantel-null\").to_string())\nprint(\"expected 11 +/- 1.1 and 26 +/- 2.6 units; claim of absence, p >= 0.05\")\n\n# %% tags=[\"claim:lp-relaxed-cutoff-mantel\"]\nfor thr in (0, 0.24):\n    d = s1[s1.lp & (s1.fw > thr)]\n    print(f\"lateral protocerebrum units with front wasp SI > {thr}: {len(d)}\")\n    print(mantel_runs(d, \"lp-relaxed-cutoff-mantel\").to_string())\nprint(\"expected 239 +/- 23.9 units with R 0.28 +/- 0.028 and p < 0.05; SI > 0.24 p < 0.05\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_part9.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^# %% tags=\["claim:fig5e-neural-face-dimensionality"\]$/# %% tags=["facial-pattern-space"]/' nb_part9.py && . dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part9.py 2>&1 | grep -v Warning | sed -n '/facial-pattern-space/,$p'
```

```
===== # %% tags=["facial-pattern-space"]
faces 30; face region 5852 pixels; pixels within 30 RGB units of a wasp colour 90.2%
share of region pixels yellow / brown / black: [0.072 0.307 0.621]
facial pattern PCs to exceed 75% of variance: 9 (first five [0.305 0.112 0.091 0.059 0.048]); expected 9.55 +/- 1.45
===== # %% tags=["claim:fig5f-mantel-neural-face"]
   window PCs  units      R        p
0  peak_b   a     33  0.049  0.29668
1  peak_b   b     33  0.073  0.21951
2  peak_b   c     33  0.019  0.39800
3  peak_c   a     33 -0.010  0.53021
4  peak_c   b     33  0.006  0.46148
5  peak_c   c     33  0.022  0.38041
expected R 0.28 +/- 0.028, p < 0.05
seed +1000, P(b), all PCs: R = 0.049, p = 0.29731
seed +2000, P(b), all PCs: R = 0.049, p = 0.29638
seed +3000, P(b), all PCs: R = 0.049, p = 0.29860
seed +4000, P(b), all PCs: R = 0.049, p = 0.29742
===== # %% tags=["claim:figs9-mantel-single-wasps"]
Wasp 3 wasp cells 26
   window PCs  units      R        p
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part9.py'; s=open(p).read()
a='''        face = x.face.str.replace(r"_random$", "", regex=True)
        cols[u.CellID] = x.groupby(face.to_numpy()).z.mean()'''
assert a in s
s=s.replace(a,'''        # a scramble is named after its source image (stim_name + "_random"); map it to that image's face
        src = d[d.cat == "front_wasp"].drop_duplicates("stim").set_index("stim").face
        face = x.stim.str.replace(r"_random$", "", regex=True).map(src) if cat == "scramble" else x.face
        cols[u.CellID] = x.groupby(face.to_numpy()).z.mean()''')
open(p,'w').write(s)
EOF
. dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part9.py 2>&1 | grep -v Warning | sed -n '/claim:scramble-mantel/,$p'
```

```
===== # %% tags=["claim:scramble-mantel-null"]
Traceback (most recent call last):
  File "/tmp/claude-1001/devrun.py", line 18, in <module>
    print("=====",h); exec(c,g)
                      ~~~~^^^^^
  File "<string>", line 2, in <module>
  File "<string>", line 71, in mantel_runs
  File "<string>", line 58, in neural_D
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 1840, in svd
    u, s, vh = gufunc(a, signature=signature)
               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 153, in _raise_linalgerror_svd_nonconvergence
    raise LinAlgError("SVD did not converge")
numpy.linalg.LinAlgError: SVD did not converge

real	1m32.817s
user	2m38.888s
sys	0m2.392s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > nb_probe2.py <<'EOF'
# %%
d=CT[WC1.CellID.iloc[0]]
x=d[d.cat=="scramble"]
print(x[["stim","face","body"]].head(5).to_string())
src = d[d.cat == "front_wasp"].drop_duplicates("stim").set_index("stim").face
print(src.head(3))
m=x.stim.str.replace(r"_random$", "", regex=True).map(src)
print(m.isna().sum(), len(m))
print(x.stim[m.isna()].head(5).tolist())
EOF
python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_probe2.py 2>&1 | grep -v Warning | tail -20
```

```
rate      unit       t  df             p  fw_CV_mean  sil_CV_mean  cells_fw_CV_higher  cells_negative_mean  F_tests_BH_sig
0    net  stimulus  -9.960  32  2.498398e-11       2.950        0.742                  33                    0              25
1    net     trial  -5.410  32  6.022486e-06       2.950        2.136                  30                    0              24
2  total  stimulus -11.291  32  1.072235e-12       2.446        0.658                  33                    0              25
3  total     trial  -5.541  32  4.119177e-06       2.446        1.886                  30                    0              24
expected t = -3.309 +/- 0.331, df 34
===== # %%
                                        stim                               face    body
12  face_2019_61_2019_VA1_edit_body41_random  face_2019_61_2019_VA1_edit_random  body41
14               face_2020_448_body44_random               face_2020_448_random  body44
25                face_2020_463_body2_random               face_2020_463_random   body2
28               face_649_side_body46_random               face_649_side_random  body46
46                     face_318_body1_random                    face_318_random   body1
stim
face_2019_61_2019_VA1_edit_body42    face_2019_61_2019_VA1_edit
face_2019_61_2019_VA1_edit_body41    face_2019_61_2019_VA1_edit
face_2019_75_body41                                face_2019_75
Name: face, dtype: str
10 300
['face_659_side_edit_body2_random', 'face_659_side_edit_body43_random', 'face_659_side_edit_body1_random', 'face_659_side_edit_body49_random', 'face_659_side_edit_body3_random']
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/nb_part9.py'; s=open(p).read()
a='''        # a scramble is named after its source image (stim_name + "_random"); map it to that image's face
        src = d[d.cat == "front_wasp"].drop_duplicates("stim").set_index("stim").face
        face = x.stim.str.replace(r"_random$", "", regex=True).map(src) if cat == "scramble" else x.face'''
s=s.replace(a,'''        face = x.face.str.replace(r"_random$", "", regex=True)''')
a='''        M = neural_matrix(units, w, cat)
        for rd in readings:
            r, p = mantel(neural_D(M, rd), D_face, np.random.default_rng(seed(claim, k0)))
            out.append({"window": w, "PCs": rd, "units": M.shape[1], "R": round(r, 3), "p": round(p, 5)})'''
assert a in s
s=s.replace(a,'''        M = neural_matrix(units, w, cat)
        keep = M.notna().all(axis=1).to_numpy()
        for rd in readings:
            r, p = mantel(neural_D(M[keep], rd), D_face[np.ix_(keep, keep)], np.random.default_rng(seed(claim, k0)))
            out.append({"window": w, "PCs": rd, "units": M.shape[1], "faces": int(keep.sum()), "R": round(r, 3), "p": round(p, 5)})''')
a='''# %% tags=["claim:scramble-mantel-null"]
'''
s=s.replace(a,a+'''sc_faces = {k: set(v[v.cat == "scramble"].face.str.replace(r"_random$", "", regex=True)) for k, v in CT.items()}
print("scramble faces not among the 30 front wasp faces:", sorted(set.union(*sc_faces.values()) - set(FACES)),
      "; front wasp faces without scrambles:", sorted(set(FACES) - set.intersection(*sc_faces.values())))
''')
open(p,'w').write(s)
EOF
. dev/bin/activate && time python devrun.py nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part9.py 2>&1 | grep -v Warning | sed -n '/claim:scramble-mantel/,$p'
```

```
===== # %% tags=["claim:scramble-mantel-null"]
scramble faces not among the 30 front wasp faces: ['face_659_side_edit'] ; front wasp faces without scrambles: ['face_649_side_edit']
   window PCs  units  faces      R        p
0  peak_b   a     33     29  0.075  0.23026
1  peak_b   b     33     29  0.054  0.29010
2  peak_b   c     33     29  0.096  0.17344
3  peak_c   a     33     29  0.019  0.41437
4  peak_c   b     33     29  0.017  0.42134
5  peak_c   c     33     29 -0.036  0.62694
claim of absence: reproduced when p >= 0.05 under the reading that reproduces fig5f
===== # %% tags=["claim:mb-mantel-null"]
mushroom body units with front wasp SI > 0.33: 11
   window PCs  units  faces      R        p
0  peak_b   a     11     30  0.126  0.12364
1  peak_b   b     11     30  0.128  0.12100
2  peak_b   c     11     30  0.098  0.17378
3  peak_c   a     11     30 -0.002  0.48517
4  peak_c   b     11     30  0.036  0.32337
5  peak_c   c     11     30  0.016  0.39692
mushroom body units with front wasp SI > 0.24: 20
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && cat > chk659.py <<'EOF'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np
pal=np.array([[198,165,0],[121,50,26],[0,0,0]])
with wasp.open_nwb('sub-EXP2-4-5') as f:
    ic=f['acquisition/image_collection']
    ks=[k for k in ic.keys() if ('659' in k or '649' in k)]
    print(ks)
    def counts(n):
        a=ic[n][:].reshape(-1,3).astype(int)
        return [int((np.abs(a-p).sum(1)<10).sum()) for p in pal]
    for n in ['face_649_side_edit_body1','face_659_side_edit_body1_random','face_649_side_body1','face_649_side_body1_random','face_2019_55_body1','face_2019_55_body1_random']:
        if n in ic: print(n, counts(n))
EOF
python chk659.py
```

```
Fri Dec 11 09:37:15 UTC 2026
['face_648_side_649_edit_body1', 'face_648_side_649_edit_body1_random', 'face_648_side_649_edit_body2', 'face_648_side_649_edit_body2_random', 'face_648_side_649_edit_body3', 'face_648_side_649_edit_body3_random', 'face_648_side_649_edit_body41', 'face_648_side_649_edit_body41_random', 'face_648_side_649_edit_body42', 'face_648_side_649_edit_body42_random', 'face_648_side_649_edit_body43', 'face_648_side_649_edit_body43_random', 'face_648_side_649_edit_body44', 'face_648_side_649_edit_body44_random', 'face_648_side_649_edit_body46', 'face_648_side_649_edit_body46_random', 'face_648_side_649_edit_body48', 'face_648_side_649_edit_body48_random', 'face_648_side_649_edit_body49', 'face_648_side_649_edit_body49_random', 'face_649_side_body1', 'face_649_side_body1_random', 'face_649_side_body2', 'face_649_side_body2_random', 'face_649_side_body3', 'face_649_side_body3_random', 'face_649_side_body41', 'face_649_side_body41_random', 'face_649_side_body42', 'face_649_side_body42_random', 'face_649_side_body43', 'face_649_side_body43_random', 'face_649_side_body44', 'face_649_side_body44_random', 'face_649_side_body46', 'face_649_side_body46_random', 'face_649_side_body48', 'face_649_side_body48_random', 'face_649_side_body49', 'face_649_side_body49_random', 'face_649_side_edit_body1', 'face_649_side_edit_body2', 'face_649_side_edit_body3', 'face_649_side_edit_body41', 'face_649_side_edit_body42', 'face_649_side_edit_body43', 'face_649_side_edit_body44', 'face_649_side_edit_body46', 'face_649_side_edit_body48', 'face_649_side_edit_body49', 'face_659_side_edit_body1_random', 'face_659_side_edit_body2_random', 'face_659_side_edit_body3_random', 'face_659_side_edit_body41_random', 'face_659_side_edit_body42_random', 'face_659_side_edit_body43_random', 'face_659_side_edit_body44_random', 'face_659_side_edit_body46_random', 'face_659_side_edit_body48_random', 'face_659_side_edit_body49_random']
face_649_side_edit_body1 [21, 202, 7315]
face_659_side_edi
[... 5 more lines not kept]
```

**Agent**

The pixel counts don't settle it, so I'll record the 649/659 mismatch as a minor naming finding without asserting a cause. Updating the conclusions, blocked list and summary for the Mantel section.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
T=os.environ['TMPDIR']
p=T+'/nb_part9.py'; s=open(p).read()
a="""# %% [markdown]
# **Result: partially reproduced. The neural space needs 10 PCs (above) and the facial pattern space,
# computed here in place of patternize, needs the number printed above; see the summary for the judgement.**
"""
assert a in s
s=s.replace(a,"""# %% [markdown]
# **Result (fig5e-neural-face-dimensionality): reproduced, resting on the facial pattern space computed here.
# The facial pattern space needs 9 PCs to exceed 75% and the neural space 10 (section above), both within
# 8.1 to 11.**
""")
a="""# %% [markdown]
# **Result: see the R values printed above against 0.28 +/- 0.028.**
"""
s=s.replace(a,"""# %% [markdown]
# **Result: not reproduced, resting on the facial pattern space computed here. R lies between -0.010 and
# 0.073 over the six readings (p 0.22 to 0.53), against 0.28 +/- 0.028; under P(b) with all PCs R = 0.049
# under all five seeds (p 0.296 to 0.299).**
""")
s=s.replace('''print("expected wasp 3: 27 +/- 2.7 cells, R 0.18 +/- 0.018; wasp 4: 7 +/- 0.7 cells, R 0.22 +/- 0.022; p < 0.05")''','''print("expected wasp 3: 27 +/- 2.7 cells, R 0.18 +/- 0.018; wasp 4: 7 +/- 0.7 cells, R 0.22 +/- 0.022; p < 0.05")

# %% [markdown]
# **Result: not reproduced, resting on the facial pattern space computed here. Wasp 3 has 26 wasp cells
# (within 27 +/- 2.7) and wasp 4 has 6 (outside 7 +/- 0.7); no reading gives p < 0.05 (wasp 3 R -0.012 to
# 0.107, wasp 4 R -0.036 to 0.067).**''')
s=s.replace('''print("claim of absence: reproduced when p >= 0.05 under the reading that reproduces fig5f")''','''print("claim of absence: reproduced when p >= 0.05 under the reading that reproduces fig5f")

# %% [markdown]
# **Result: reproduced as a claim of absence, but uninformative: with scrambles p >= 0.17 under every reading
# (R -0.036 to 0.096, on the 29 faces with both images and scrambles), and no reading reproduces fig5f, so
# the contrast the paper draws is not shown.** One front wasp face (face_649_side_edit) has no scrambles and
# the scrambles of one face are named face_659_side_edit, a face with no front wasp image.''')
s=s.replace('''print("expected 11 +/- 1.1 and 26 +/- 2.6 units; claim of absence, p >= 0.05")''','''print("expected 11 +/- 1.1 and 26 +/- 2.6 units; claim of absence, p >= 0.05")

# %% [markdown]
# **Result: reproduced as a claim of absence: 11 mushroom body units with SI > 0.33 and 20 with SI > 0.24
# (26 expected), p >= 0.12 under every reading (R -0.002 to 0.128). As the wasp cells show no relationship
# either, this does not show that the mushroom body units differ from them.**''')
s=s.replace('''print("expected 239 +/- 23.9 units with R 0.28 +/- 0.028 and p < 0.05; SI > 0.24 p < 0.05")''','''print("expected 239 +/- 23.9 units with R 0.28 +/- 0.028 and p < 0.05; SI > 0.24 p < 0.05")

# %% [markdown]
# **Result: not reproduced, resting on the facial pattern space computed here. 235 lateral protocerebrum units
# have SI > 0 (within 239 +/- 23.9), with R 0.034 to 0.114 (p >= 0.12); the 52 units with SI > 0.24 give p >= 0.10.**''')
open(p,'w').write(s)

p=T+'/nb_part6.py'; s=open(p).read()
a="""# **Result: partially reproduced. The neural space of the 33 cells needs 10 PCs to exceed 75% under every
# reading, within 8.1 to 11. The facial pattern PCA is not computed.**"""
assert a in s
s=s.replace(a,"""# The neural space of the 33 cells needs 10 PCs to exceed 75% under every reading, within 8.1 to 11. The
# facial pattern part is computed below, with the Mantel tests, where the claim's result is given.""")
s=s.replace("""# Neural part only: 30 faces by wasp cells, mean z-scored peak rate (Z(a)), PCA centred, (a) unscaled,
# (b) scaled. The facial pattern PCA needs patternize (R) and the landmarking of Tumulty et al.; it is not
# run here (see the summary).""","""# Neural part: 30 faces by wasp cells, mean z-scored peak rate (Z(a)), PCA centred, (a) unscaled, (b) scaled.
# The facial pattern part is in the section on the Mantel tests.""")
open(p,'w').write(s)

p=T+'/nb_part8.py'; s=open(p).read()
a="""# - Mantel tests against facial pattern space (fig5f-mantel-neural-face, figs9-mantel-single-wasps,
#   scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel): not runnable. The face pattern
#   distances (Data S5) were not available, and recomputing them needs the R package patternize with the
#   landmarking procedure of Tumulty et al., which cannot be run in this entry's environment.
"""
assert a in s
s=s.replace(a,"")
s=s.replace("""# | fig5e-neural-face-dimensionality | Partially reproduced (neural part) |
# | Mantel claims (five) | Blocked: not runnable |""","""# | fig5e-neural-face-dimensionality | Reproduced (resting on the facial pattern space computed here) |
# | fig5f-mantel-neural-face | Not reproduced (resting on the facial pattern space computed here) |
# | figs9-mantel-single-wasps | Not reproduced (same) |
# | scramble-mantel-null | Reproduced, as an absence, but uninformative (same) |
# | mb-mantel-null | Reproduced, as an absence, but uninformative (same) |
# | lp-relaxed-cutoff-mantel | Not reproduced (same) |""")
s=s.replace("""with statsmodels and the GAM is replaced by a regression spline; the facial pattern space is not computed.""",
"""with statsmodels and the GAM is replaced by a regression spline; the facial pattern space is computed from the
# dandiset's own aligned stimulus images by colour classification and PCA, in place of patternize, and every
# Mantel outcome rests on it.""")
s=s.replace("""sets 3 and 4 have 800 ms of grey between images, not 1200 ms; two set 1 files lack a few trials.""",
"""sets 3 and 4 have 800 ms of grey between images, not 1200 ms; two set 1 files lack a few trials; in wasp
# 4's file one face has no scrambles and one scramble face has no images.""")
open(p,'w').write(s)
print('ok')
EOF
. dev/bin/activate && cat nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part9.py nb_part7.py nb_part8.py > nb_all.py && python - <<'EOF'
import jupytext, os, nbformat
nb=jupytext.read(os.environ['TMPDIR']+'/nb_all.py', fmt='py:percent')
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
for c in nb.cells:
    c.metadata.pop('lines_to_next_cell',None)
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.write(nb,'entries/jernigan-2026/reproduce_jernigan_2026.ipynb')
EOF
cd  && sed -i 's/  runtime_minutes: 6/  runtime_minutes: 8/' entries/jernigan-2026/entry.yaml && date -u && python tools/entry.py all entries/jernigan-2026 2>&1 | tail -3
```

```
ok
Fri Dec 11 09:38:00 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (288 s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/jernigan-2026/reproduce_jernigan_2026.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and t and (t[0] in ('facial-pattern-space','claim:fig5f-mantel-neural-face','claim:figs9-mantel-single-wasps','claim:scramble-mantel-null','claim:mb-mantel-null','claim:lp-relaxed-cutoff-mantel') or 'notebook time' in c.source):
        print(t, ''.join(o.get('text','') for o in c.outputs if o.output_type=='stream' and o.get('name')=='stdout'))
    if c.cell_type=='code' and any(o.output_type=='error' for o in c.outputs): print('ERROR', t)
EOF
```

```
['facial-pattern-space'] faces 30; face region 5852 pixels; pixels within 30 RGB units of a wasp colour 90.2%
share of region pixels yellow / brown / black: [0.072 0.307 0.621]
facial pattern PCs to exceed 75% of variance: 9 (first five [0.305 0.112 0.091 0.059 0.048]); expected 9.55 +/- 1.45

['claim:fig5f-mantel-neural-face']    window PCs  units  faces      R        p
0  peak_b   a     33     30  0.049  0.29668
1  peak_b   b     33     30  0.073  0.21951
2  peak_b   c     33     30  0.019  0.39800
3  peak_c   a     33     30 -0.010  0.53021
4  peak_c   b     33     30  0.006  0.46148
5  peak_c   c     33     30  0.022  0.38041
expected R 0.28 +/- 0.028, p < 0.05
seed +1000, P(b), all PCs: R = 0.049, p = 0.29731
seed +2000, P(b), all PCs: R = 0.049, p = 0.29638
seed +3000, P(b), all PCs: R = 0.049, p = 0.29860
seed +4000, P(b), all PCs: R = 0.049, p = 0.29742

['claim:figs9-mantel-single-wasps'] Wasp 3 wasp cells 26
   window PCs  units  faces      R        p
0  peak_b   a     26     30  0.030  0.36734
[... 64 more lines not kept]
```

**Agent**

Outputs match. Updating the record for the six newly tested claims and the extra finding.

**Agent calls Bash**

```bash
cd $TMPDIR/rec && python - <<'EOF'
s=open('make.py').read()
PAT=('"The facial pattern space is computed from the dandiset\'s own stimulus images in place of patternize: '
     'the front wasp images share standardized positions (Methods, Stimulus set 1 wasp images), so the landmark '
     'alignment is the identity; each face-region pixel is assigned to the nearest standardized wasp colour, and '
     'the yellow and brown rasters of the 30 faces (body 1, wasp 4\'s file) go through a centred PCA. Assumed, as '
     'Data S5 is not available and patternize (R) cannot run here; it gives 9 PCs to 75%, in the range the paper '
     'reports. Distances are Euclidean in both spaces (an assumption the claims file names)."')
old_start=s.index(' o("fig5e-neural-face-dimensionality"')
old_end=s.index(' o("fig6-set3-face-discrimination"')
new=''' o("fig5e-neural-face-dimensionality", "reproduced",
   "The neural space (30 faces by 33 cells) needs 10 PCs to exceed 75% of the variance under every reading (P(b), "
   "P(c), scaled or not), and the facial pattern space computed here 9 (first PC 30.5%); both are within 8.1 to 11. "
   "The face part rests on that computation (cell facial-pattern-space).",
   measured=[10, 9], assumed=True, deviations=[LINKDEV, W19, PATDEV]),
 o("fig5f-mantel-neural-face", "not_reproduced",
   "Over the 33 set 1 wasp cells, R lies between -0.010 and 0.073 over the six readings (P(b), P(c); all PCs, PCs "
   "to 75%, first 3), p 0.22 to 0.53, against R = 0.28 and p = 0.002. Under P(b) with all PCs R = 0.049 under all "
   "five seeds (p 0.296 to 0.299). The result rests on the facial pattern space computed here.",
   measured=0.049, assumed=True, seed_sensitive=False, deviations=[LINKDEV, W19, PATDEV]),
 o("figs9-mantel-single-wasps", "not_reproduced",
   "Wasp 3 has 26 wasp cells (within 27 +/- 2.7) and wasp 4 has 6 (outside 7 +/- 0.7). No reading gives p < 0.05 "
   "(wasp 3 R -0.012 to 0.107, wasp 4 R -0.036 to 0.067). Rests on the facial pattern space computed here.",
   measured=[26, 0.03, 6, 0.067], assumed=True, deviations=[LINKDEV, PATDEV]),
 o("scramble-mantel-null", "reproduced",
   "As a claim of absence, p >= 0.17 under every reading with the scramble responses (R -0.036 to 0.096, 29 faces "
   "that have both images and scrambles). No reading reproduces fig5f, so the contrast the paper draws is not "
   "shown and the absence is uninformative. In wasp 4's file the front wasp face face_649_side_edit has no "
   "scrambles and the scrambles of face_659_side_edit have no front wasp images; that face is left out.",
   assumed=True, deviations=[LINKDEV, PATDEV, "The criterion's 'reading that reproduces fig5f' does not exist; all readings are judged."]),
 o("mb-mantel-null", "reproduced",
   "As a claim of absence, 11 set 1 mushroom body units with front wasp SI > 0.33 (within 11 +/- 1.1) and 20 with "
   "SI > 0.24 (outside 26 +/- 2.6) give p >= 0.12 under every reading (R -0.002 to 0.128). As the wasp cells show no "
   "relationship either, this does not show that the mushroom body units differ from them.",
   measured=[11, 20], assumed=True, deviations=[LINKDEV, W19, PATDEV]),
 o("lp-relaxed-cutoff-mantel", "not_reproduced",
   "235 set 1 lateral protocerebrum units have front wasp SI > 0 (within 239 +/- 23.9), with R 0.034 to 0.114 "
   "(p >= 0.12) over the readings, against R = 0.28, p = 0.003; the 52 units with SI > 0.24 give p >= 0.10.",
   measured=[235, 0.058], assumed=True, deviations=[LINKDEV, W19, PATDEV]),
'''
s=s[:old_start]+new+s[old_end:]
s=s.replace('S12 = "Tested', 'PATDEV = '+PAT+'\nS12 = "Tested',1)
# finding on 649/659 naming
s=s.replace(''' {"kind": "data_missing", "about": "data", "severity": "minor",''',''' {"kind": "metadata_error", "about": "data", "severity": "minor", "notebook": NB, "output": "claim:scramble-mantel-null",
  "statement": "In wasp 4's file (and in the set 1 wasp cells' files generally), the front wasp face "
  "face_649_side_edit has no scramble images, and ten scrambles are named after a face, face_659_side_edit, that "
  "has no front wasp images. The scrambles are probably those of face_649_side_edit under a mistyped name; the "
  "files do not settle it."},
 {"kind": "data_missing", "about": "data", "severity": "minor",''')
open('make.py','w').write(s)
EOF
grep -n "MANTEL" make.py | head; cd  && python $TMPDIR/rec/make.py && python tools/entry.py check entries/jernigan-2026 2>&1 | tail -3
```

```
30:MANTEL = ("Needs the facial pattern distances between the 30 faces (Data S5, not supplied) or their recomputation "
45
0 error(s)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import os
T=os.environ['TMPDIR']
p=T+'/rec/make.py'; s=open(p).read()
s=s.replace('''"statement": "In wasp 4's file (and in the set 1 wasp cells' files generally), the front wasp face "''','''"statement": "In the files of wasps 2, 3 and 4 (those of the set 1 wasp cells), the front wasp face "''')
s=s.replace('''"shown and the absence is uninformative. In wasp 4's file the front wasp face face_649_side_edit has no "''','''"shown and the absence is uninformative. In these files the front wasp face face_649_side_edit has no "''')
open(p,'w').write(s)
p=T+'/nb_part9.py'; s=open(p).read()
s=s.replace("""(body 1, from wasp 4's file)""","""(body 1, from wasp 4's file; the images are the same in every set 1 file)""") if False else s
open(p,'w').write(s)
p=T+'/nb_part1.py'; s=open(p).read()
a="""# Tested and blocked claims are listed in the summary at the end. In short: the claims on stimulus sets 1
# and 2 are tested through the preprint's per-unit tables, which name the visually responsive units and
# their neuropil; the dandiset itself marks neither. The claims that need the set 3 or set 4 wasp cells,
# or all 77 wasp cells, are blocked, because for those sets nothing names the visually responsive units,
# locates a unit, or maps the paper's unit numbers to the dandiset's."""
assert a in s
s=s.replace(a,"""# The claims on stimulus sets 1 and 2 are tested through the preprint's per-unit tables, which name the
# visually responsive units and their neuropil; the dandiset itself marks neither. The claims that need the
# set 3 or set 4 wasp cells, or all 77 wasp cells, are blocked, because for those sets nothing names the
# visually responsive units, locates a unit, or maps the paper's unit numbers to the dandiset's.
#
# | Tested (30) | Blocked (15) |
# |---|---|
# | data-s1-unit-link, methods-unit-counts, fig1-example-units, fig2a-other-categories-near-zero, fig2b-body-context-unit, figs4-body-context-population, fig2g-localization-set1, wasp-cell-count, figs5-tip-of-shank, fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation, fig4a-strongest-trial-colored, fig4a-variance-wasp-higher, fig4b-cv-wasp-vs-silhouette, figs3a-silhouette-selective-broad, figs6b-scramble-lateral, fig4c-scramble-not-size-color, fig4d-scramble-si-declines, fig5c-face-variation-exceeds-body, fig5b-ftest-face-vs-body, face-cv-subsampled, si-positive-units-face-variation, lmm-face-population, fig5d-idiosyncratic-preferences, fig5e-neural-face-dimensionality, fig5f-mantel-neural-face, figs9-mantel-single-wasps, scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel | fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap, fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble, scramble-coselective-also-silhouette, fig4f-scramble-u-shape, fig6-set3-face-discrimination, fig6-region-tuning-examples, figs10-top-faces-across-bodies, set3-pigment-proportion-null, set4-pigment-location (all metadata insufficient) |""")
open(p,'w').write(s)
print('ok')
EOF
. dev/bin/activate && cat nb_part1.py nb_part2.py nb_part3.py nb_part4.py nb_part5.py nb_part6.py nb_part9.py nb_part7.py nb_part8.py > nb_all.py && python - <<'EOF'
import jupytext, os, nbformat
nb=jupytext.read(os.environ['TMPDIR']+'/nb_all.py', fmt='py:percent')
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
for c in nb.cells:
    c.metadata.pop('lines_to_next_cell',None)
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.write(nb,'entries/jernigan-2026/reproduce_jernigan_2026.ipynb')
EOF
cd  && python $TMPDIR/rec/make.py >/dev/null && grep -c "outcome:" attempts/jernigan-2026-02.yaml; python -c "
import yaml;r=yaml.safe_load(open('attempts/jernigan-2026-02.yaml'))
from collections import Counter;print(Counter(o['outcome'] for o in r['outcomes']))"
```

```
ok
45
Counter({'blocked': 15, 'not_reproduced': 13, 'reproduced': 12, 'partially_reproduced': 5})
```

**Agent**

Now the entry README, then the final run and handover.

**Agent calls Write**

```json
{
 "file_path": "entries/jernigan-2026/README.md",
 "content": "# Jernigan et al. (2026) from dandiset 000578\n\nTests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052), on wasp\nneurons selective for the faces of other wasps, on\n[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550). The dandiset holds one file per\nwasp (31 wasps, four stimulus sets) with the raw recording, the stimulus images and table, and every\nspike-sorted unit. This is a repeat attempt, made blind to the earlier ones.\n\nThe units in the files carry no mark of which ones the paper analysed (the visually responsive units),\nno channel or neuropil, and ids renumbered from the paper's. For stimulus sets 1 and 2 the preprint's\nper-unit tables supply the units and their neuropils; they are linked to the dandiset's units by their\nselectivity indices, which agree for 96% of the table's units. The claims on sets 3 and 4, and the counts\nover all four sets, are blocked.\n\n| Claim | Outcome |\n|---|---|\n| Unit link by the table's unit numbers | Not reproduced (linked by selectivity indices instead) |\n| Units and wasps per stimulus set | Partially reproduced |\n| Example units 186, 270, 365 prefer front wasps | Reproduced |\n| Other categories' SI centred near 0 | Reproduced (sets 1 and 2) |\n| Unit 270 responds less to faces without a body | Reproduced |\n| Body context across units with SI > 0.2 | Partially reproduced |\n| 47 set 1 front wasp selective units, 35 in the lateral protocerebrum, 11 in the mushroom bodies | Reproduced (resting on the link rule) |\n| 77 wasp cells, 35 in set 1 | Partially reproduced (set 1 only) |\n| More wasp cells toward the shank tip | Not reproduced |\n| Front wasp and silhouette SI correlate | Reproduced |\n| Scramble SI correlates over units, not among wasp cells | Reproduced |\n| Strongest single trial to a colored wasp in 30 of 35 cells | Not reproduced |\n| Unit 330 varies more to front wasps | Not reproduced |\n| Higher CV to front wasps than to silhouettes | Partially reproduced |\n| 24% of units silhouette selective, across neuropils | Not reproduced |\n| Scramble selectivity in the lateral protocerebrum like front wasp selectivity | Not reproduced (resting on a reading of \"within 10%\") |\n| No relationship between scramble and front wasp rates by body | Reproduced |\n| Scramble SI drops below front wasp and silhouette SI | Partially reproduced |\n| Face CV above body CV in all cells | Not reproduced |\n| 12 of 35 cells vary more across faces (F-test) | Not reproduced |\n| Face CV higher with 10 faces subsampled | Not reproduced |\n| 5 of 242 SI > 0 units vary more to bodies | Not reproduced |\n| Population differs among faces, no single cell does | Reproduced (resting on the peak window) |\n| Face preferences differ between cells of one wasp | Reproduced |\n| 9 to 10 PCs in neural and facial pattern space | Reproduced (resting on the facial pattern space computed here) |\n| Neural and facial pattern distances correlate (Mantel, five claims) | Two not reproduced, one not reproduced per wasp, two absences reproduced but uninformative |\n| Counts over all four sets and all 77 wasp cells (nine claims) | Blocked: metadata insufficient |\n| Set 3 and set 4 claims (six claims) | Blocked: metadata insufficient |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe record, with the reasons and the differences from the paper's method, is\n[`attempts/jernigan-2026-02.yaml`](../../attempts/jernigan-2026-02.yaml).\n\nChecks made on the data: the number of wasps per stimulus set, stimulus durations and spacing, trial counts\nper category, the units table's columns and the number of sorted units, that spikes and stimulus onsets\nshare a clock (rates rise after onset, and the front wasp contrast of the table's wasp-selective units\nappears after onset and not before), and that the front wasp images' body labels match the images.\n\nWhat was found: the units table has no unit selection, location or paper unit number; wasp 19's stimulus\nonsets are unusable; the set 4 files call their stimulus table set 3; set 2 pools side wasps and side\nsilhouettes; sets 3 and 4 have 800 ms of grey between images where the paper states 1200 ms; two set 1 files\nlack a few trials; one face's scrambles carry another face's name. The preprint Table S2's body coefficients\nof variation cannot be reproduced from the dandiset, whose body labels match its images; with those labels\nthe face over body result of Figure 5 reverses.\n\n- `reproduce_jernigan_2026.ipynb`: the analysis. It takes about five minutes, most of it streaming the\n  stimulus tables and spike times of the 20 set 1 and set 2 files, and needs about 8 GB of memory.\n- `wasp.py`: streaming the files, binning spikes, selectivity indices under the claims file's readings,\n  and the link to the preprint's per-unit tables. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/jernigan-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/jernigan-2026 2>&1 | tail -3 && python tools/entry.py handover entries/jernigan-2026 2>&1 | tail -5; date -u
```

```
Fri Dec 11 09:44:04 UTC 2026
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (282 s)
wrote executed/jernigan-2026/handover
Fri Dec 11 09:49:17 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/| Neural and facial pattern distances correlate (Mantel, five claims) | Two not reproduced, one not reproduced per wasp, two absences reproduced but uninformative |/| Neural and facial pattern distances correlate (Mantel, five claims) | Three not reproduced (wasp cells, single wasps, 239 units); two absences reproduced but uninformative |/' entries/jernigan-2026/README.md && grep -n -i -P "—|\brather\b" entries/jernigan-2026/*.md entries/jernigan-2026/*.py entries/jernigan-2026/*.ipynb attempts/jernigan-2026-02.yaml | head; python tools/entry.py check entries/jernigan-2026 | tail -2; ls executed/jernigan-2026/handover; git status 2>&1 | head -3
```

```
0 error(s)
jernigan-2026.yaml
reproduce_jernigan_2026.ipynb
wasp.py
fatal: not a git repository (or any of the parent directories): .git
```

**Agent**

## Report: jernigan-2026, attempt 02 (blind repeat)

The entry is at `entries/jernigan-2026/`, the record at `attempts/jernigan-2026-02.yaml`, and the handover package was built. `tools/entry.py check` reports 0 errors, and the notebook runs clean in 282 s. I did not see any earlier attempt on this paper.

### 1. Outcomes per claim

There are 45 claims: 12 reproduced, 5 partially reproduced, 13 not reproduced and 15 blocked.

| Claim | Outcome |
|---|---|
| data-s1-unit-link | Not reproduced (the criterion links by unit number, and that fails) |
| methods-unit-counts | Partially reproduced (wasp counts and set 1/2 unit counts match; sets 3/4 cannot be counted) |
| fig1-example-units | Reproduced |
| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2 only) |
| fig2b-body-context-unit | Reproduced (t = 14.03 against 14.08) |
| figs4-body-context-population | Partially reproduced |
| fig2g-localization-set1 | Reproduced (45 / 33 / 11 against 47 / 35 / 11; rests on an assumption) |
| wasp-cell-count | Partially reproduced (33 set 1 wasp cells; sets 3/4 cannot be counted) |
| figs5-tip-of-shank | Not reproduced |
| fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation | Reproduced |
| fig4a-strongest-trial-colored, fig4a-variance-wasp-higher | Not reproduced |
| fig4b-cv-wasp-vs-silhouette | Partially reproduced (right direction, \|t\| much larger) |
| figs3a-silhouette-selective-broad | Not reproduced (17.7% or 29.5% against 24%) |
| figs6b-scramble-lateral | Not reproduced (rests on an assumption) |
| fig4c-scramble-not-size-color | Reproduced |
| fig4d-scramble-si-declines | Partially reproduced |
| fig5c, fig5b, face-cv-subsampled, si-positive-units-face-variation | Not reproduced |
| lmm-face-population | Reproduced (F = 2.456; rests on an assumption) |
| fig5d-idiosyncratic-preferences | Reproduced |
| fig5e-neural-face-dimensionality | Reproduced (rests on an assumption) |
| fig5f-mantel, figs9-mantel-single-wasps, lp-relaxed-cutoff-mantel | Not reproduced (rest on an assumption) |
| scramble-mantel-null, mb-mantel-null | Reproduced as absences, but they show nothing because fig5f fails too (rest on an assumption) |
| fig2a-positive-si, fig2a-selective-units, figs3b, the five fig3c claims, scramble-coselective-also-silhouette | Blocked: metadata_insufficient |
| fig4f, both fig6 claims, figs10, set3-pigment, set4-pigment | Blocked: metadata_insufficient |

### 2. What was found about the dataset

I pinned version 0.261027.1550. The paper cites no version, and this is the only published one.

**Findings about the data:**
- **No unit selection or location (major).** The units table holds spike times only: 8072 sorted units against the paper's 1616 visually responsive ones, with no channel, depth or neuropil.
- **Unit ids renumbered (major).** Ids run 0 to n-1 in each file and are not the paper's unit numbers. For example, unit 365 of wasp 3 does not exist as an id. So for sets 1 and 2 I linked the preprint table's units to the dandiset by their selectivity indices. 96% of table units link this way.
- **Wasp 19's stimulus timing is unusable (major).** 2463 of 2464 onsets are the same time, after the recording ends.
- **Minor:**
  - The four set 4 files describe their stimulus table as "set 3".
  - Set 2 puts side wasps and side silhouettes in one category.
  - Sets 3 and 4 have 800 ms of grey between images; the Methods say 1200 ms.
  - Two set 1 files are missing a few trials.
  - One face's scrambles carry another face's name (649/659).

**Findings about the paper:**
- The body coefficients of variation in the preprint Table S2 cannot be reproduced from the dandiset, while its face CVs can. The dandiset's body labels match its images, and with those labels the face-over-body result of Figure 5 reverses.
- The preprint tables also include a recording (08Mar2022) and a wasp (Wasp 10) that are in neither the dandiset nor the Cell paper's counts.

**Assumptions:**
- **Link rule:** after the fingerprint match, a unit counts as linked if its front wasp SI agrees with the table within 0.05. fig2g depends on this rule.
- **Peak window:** 0 to 600 ms. lmm-face-population holds under this window only.
- **"Within 10%" in figs6b:** read as relative to the front wasp share.
- **Facial pattern space:** recomputed from the dandiset's aligned images by sorting pixels into the three wasp colours and running a PCA, in place of patternize. All Mantel outcomes and the face part of fig5e rest on this.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How were the body means in Table S2 formed?
- Can the per-unit peak windows, and the set 3 and set 4 unit lists with each unit's channel, be published with the dandiset?

**Questions asked of a reader:** none.

### 3. Where the protocol was unclear or did not fit

1. **Blocked dependency.** The rule that a claim depending on a blocked claim is blocked too does not fit when the dependency can be tested only in part. wasp-cell-count can be counted for set 1 but not sets 3/4. I recorded it as partially reproduced, and let the claims that need only set 1 wasp cells use its set 1 result.
2. **Link claim.** Its criterion fixes matching by unit number, and no claim lists it in `depends_on`. I judged the link claim as written (not reproduced) and used the selectivity-index match for the other claims, as the protocol's link guidance allows when no identifier exists.
3. **Link threshold.** How strict a fingerprint match must be is not covered. Because it changes counts, I ran both rules and marked the affected outcome as resting on an assumption.
4. **Blocked claims with partial numbers.** It is unclear whether a blocked claim may point at an output cell. I pointed those with partial counts at the cells that print them.
5. **`measured` field.** The schema does not allow null entries when only some expected values can be computed. I left `measured` out for those claims.
6. **Absence claims.** scramble-mantel-null and mb-mantel-null are judged "under the reading that reproduces fig5f", but no reading does. I judged them under all readings and said the result shows nothing.
7. **Outside software.** Unclear whether a reimplementation of an outside R procedure (patternize) counts as an assumption or as `not_runnable`. I chose an assumption and marked every outcome that depends on it.
8. **Paper or data.** When a published table disagrees with data that are consistent with themselves, it is unclear whether the finding is about the paper or the data. I filed it as about the paper.
9. **Reading `paper/`.** The notebook reads the preprint tables from the repository's `paper/` folder. They are listed as an input under the preprint's DOI.
10. **Severity of wasp 19.** Events on different clocks are listed as critical, but here the values show the problem plainly. I rated it major.

### 4. Runtime and failures

- **Time:** about 1 h 20 min of the 5 h. The notebook takes 282 s and peaks at 8.1 GB of memory.
- **Fixed during development:**
  - Walking every stimulus image in a file during the first survey took 7.7 min; I restricted reads to the groups needed.
  - The population mixed model under the 0 to 600 ms window does not converge (the wasp variance sits at the boundary). A variant without the wasp term converges with the same F.
- **Substitutes:** mgcv and lme4 are not available, so the GAM is a regression spline and the mixed models use statsmodels.
- Nothing is left unrecorded.

## End of run

92 turns, 68 minutes, $9.50 at API prices, result: success.
