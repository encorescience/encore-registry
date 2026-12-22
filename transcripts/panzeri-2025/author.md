# panzeri-2025 · author · run 49064841595

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives tools
```

```
<persisted-output>
Output too large (73.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bdtbgnc2t.txt

Preview (first 2KB):
Sun Dec 13 04:16:58 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bdtbgnc2t.txt"
}
```

```
1	Sun Dec 13 04:16:58 UTC 2026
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
[... 1012 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 docs docs/archives tools; cat claims/panzeri-2025.yaml; cat papers/datasets/panzeri-2025.yaml; ls entries | grep -i panz; ls questions | grep panz; ls papers/author-notes | grep panz
```

```
<persisted-output>
Output too large (75.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bdjbrat7f.txt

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
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/panzeri-2025.yaml
```

```
<persisted-output>
Output too large (73.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/b7e0fkwo4.txt

Preview (first 2KB):
# Claims for Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025),
# "Contralesional activity reflects compensation, while brainstem detour pathways support skilled
# motor recovery after stroke", tested on dandiset 001635.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-13, protocol pilot-20 as stated in docs/protocol.md (Reader).
#
# Text read: the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted November 26, 2025), full
# text from the bioRxiv HTML (paper/10.1101-2025.11.24.690099.txt: Results, figure legends,
# Discussion, Methods), and the supplement (supp-media-1.pdf: Tables S1 and S2, Figures S1 to S5
# legends). The equations of the Methods (hemodynamic correction, dF/F, the R model formula) are
# images missing from the text; the PDF of the main text is not under paper/. Table S1 labels its
# rows by panel letters shifted by one from the figures (its "1E (middle)" is the reward rate of
# Figure 1F, its "1F" rows are the grasp features of Figure 1H, its "S1F (right)" is Figure S1D);
# the rows are matched to panels here by their order and content.
#
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/b7e0fkwo4.txt"
}
```

```
1	# Claims for Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025),
2	# "Contralesional activity reflects compensation, while brainstem detour pathways support skilled
3	# motor recovery after stroke", tested on dandiset 001635.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-13, protocol pilot-20 as stated in docs/protocol.md (Reader).
7	#
8	# Text read: the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted November 26, 2025), full
9	# text from the bioRxiv HTML (paper/10.1101-2025.11.24.690099.txt: Results, figure legends,
10	# Discussion, Methods), and the supplement (supp-media-1.pdf: Tables S1 and S2, Figures S1 to S5
11	# legends). The equations of the Methods (hemodynamic correction, dF/F, the R model formula) are
12	# images missing from the text; the PDF of the main text is not under paper/. Table S1 labels its
13	# rows by panel letters shifted by one from the figures (its "1E (middle)" is the reward rate of
14	# Figure 1F, its "1F" rows are the grasp features of Figure 1H, its "S1F (right)" is Figure S1D);
15	# the rows are matched to panels here by their order and content.
16	#
17	# Code read: https://github.com/Wahl-lab/Panzeri_ContralesionalStroke at commit
18	# 1b598239495f3696f8d0725e50c3c82e24610eb0 (DataJoint schema for preprocessing, ridge regression
19	# in util/regression/SVDRidgeCV.py and schema/mpanze_glm, and figure notebooks F1_SF1, F2_SF4,
20	# F3_F4_SF6_SF7, SF5 (matched movements, Figure S3 of the paper), figure_5 (brainstem heatmaps)).
[... 849 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/b7e0fkwo4.txt",
 "offset": 870,
 "limit": 440
}
```

```
870	    support limb (Contralesional M1, late; Rehab - Sham: 0.075%, 95%CI [0.035,0.116], p=0.013;
871	    linear mixed models, Figure 4B)
872	  statistics:
873	  - about: late contralesional M1 contrast labelled Rehab - Sham in the text
874	    test: linear mixed model, contrasts on estimated marginal means
875	    p: 0.013
876	    corrected: Benjamini-Hochberg
877	    ci:
878	      level: 0.95
879	      low: 0.035
880	      high: 0.116
881	      unit: '% dF/F'
882	  expected:
883	    quantity: late support-limb predicted response contrast, contralesional M1
884	    value: 0.075
885	    tolerance: 0.041
886	    unit: '% dF/F'
887	  criterion: Support-limb partitioned predictions (M5) treated as in M4. The contrast has two
888	    readings, (a) Rehab - Sham as printed, (b) Rehab - Stroke, as Table S1 lists "(MOp_L) Late,
889	    Stroke vs. Stroke + training" at p = 0.013 and no Sham against Rehab row for MOp_L.
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 3000 entries/fouke-2025/omr.py
```

```
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
  `10.48324/dandi.<id>/<version>`. The draft can change. Pin the version the
  paper cites, or the latest published one. For a draft, record its
  modification time under `dataset: modified` in the attempt.
- **Reading.** List the assets and read metadata with the DANDI REST API
  (`https://api.dandiarchive.org/api/dandisets/<id>/versions/<version>/` and its
  `assets/` endpoint). Read NWB files by streaming them: open each asset's S3
  URL with `remfile` and `h5py`, and read it with `pynwb`. Do not download files
  to disk.
- **In an entry.** The entry names the dataset as `dandi:<id>/<version>` under
  `related`. The helper module keeps the version in one constant.
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
[... 115 more lines not kept]
```

**Agent**

Now the dataset.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001635/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001635/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001635/versions/0.251111.1144/" > meta.json; python -c "
import json;m=json.load(open('meta.json'))
for k in ['description','assetsSummary','relatedResource','keywords','citation']: print(k, json.dumps(m.get(k),indent=0)[:2500])
"; curl -s "https://api.dandiarchive.org/api/dandisets/001635/versions/0.251111.1144/assets/?page_size=200" > assets.json; python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for r in a['results'][:200]: print(r['path'], r['size']//1e6)
" | head -200
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env 2>&1 | tail -1; source env/bin/activate && uv pip install -q pynwb remfile h5py dandi numpy pandas scipy statsmodels matplotlib 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > open1.py <<'EOF'
import json, h5py, remfile, sys
a=json.load(open('assets.json'))['results']
path=sys.argv[1]
r=[x for x in a if x['path']==path][0]
url=f"https://api.dandiarchive.org/api/assets/{r['asset_id']}/download/"
import requests
u=requests.head(url,allow_redirects=True).url
f=h5py.File(remfile.File(u),'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset):
        v=''
        if obj.size<20: 
            try: v=obj[()]
            except: pass
        print(name,obj.shape,obj.dtype,dict((k,str(v2)[:80]) for k,v2 in obj.attrs.items() if k in('unit','conversion','rate','description','neurodata_type')),str(v)[:200])
    else:
        print(name+'/',dict((k,str(v2)[:150]) for k,v2 in obj.attrs.items() if k in('neurodata_type','description','colnames')))
f.visititems(show)
EOF
python open1.py sub-M042/sub-M042_ses-20230301T155902_behavior+ophys.nwb
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bbthm5rxv.txt

Preview (first 2KB):
acquisition/ {}
analysis/ {}
file_create_date (1,) object {} [b'2025-11-11T11:04:15.517436+00:00']
general/ {}
general/devices/ {}
general/devices/Microscope/ {'description': 'Custom widefield imaging setup with tandem-lens macroscope and sCMOS camera', 'neurodata_type': 'Device'}
general/experiment_description () object {} b'Chronic widefield calcium imaging of dorsal cortex during a reach-to-grasp joystick task, before and after large ischemic strokes. Behavioral parameters recorded are keypoint tracking of both foreli
general/experimenter (1,) object {} [b'Panzeri, Matteo']
general/institution () object {} b'Brain Research Institute, University of Zurich, Switzerland'
general/keywords (6,) object {} [b'widefield calcium imaging' b'motor behavior' b'stroke' b'ischemia'
 b'cortex' b'chronic recording']
general/lab () object {} b'Junior Group Wahl, Helmchen Lab'
general/optophysiology/ {}
general/optophysiology/Dorsal Cortex/ {'neurodata_type': 'ImagingPlane'}
general/optophysiology/Dorsal Cortex/GCaMP6f/ {'neurodata_type': 'OpticalChannel'}
general/optophysiology/Dorsal Cortex/GCaMP6f/description () object {} b'Hemodynamics-corrected GCaMP6f fluorescence signal'
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^processing/behavior/.*/data \|^general/optophysiology" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bbthm5rxv.txt | cut -c1-400 | awk '!seen[substr($0,1,60)]++' | head -150
```

```
acquisition/ {}
analysis/ {}
file_create_date (1,) object {} [b'2025-11-11T11:04:15.517436+00:00']
general/ {}
general/devices/ {}
general/devices/Microscope/ {'description': 'Custom widefield imaging setup with tandem-lens macroscope and sCMOS camera', 'neurodata_type': 'Device'}
general/experiment_description () object {} b'Chronic widefield calcium imaging of dorsal cortex during a reach-to-grasp joystick task, before and after large ischemic strokes. Behavioral parameters recorded are keypoint tracking of both foreli
general/experimenter (1,) object {} [b'Panzeri, Matteo']
general/institution () object {} b'Brain Research Institute, University of Zurich, Switzerland'
general/keywords (6,) object {} [b'widefield calcium imaging' b'motor behavior' b'stroke' b'ischemia'
 b'cortex' b'chronic recording']
general/lab () object {} b'Junior Group Wahl, Helmchen Lab'
general/subject/ {'neurodata_type': 'Subject'}
general/subject/age () object {} b'P126D'
general/subject/description () object {} b'Mouse M042, 126 days old, experimental group: Stroke'
general/subject/genotype () object {} b'C57BL/6J-Tg(Thy1-GCaMP6f)GP5.17Dkim/J +/-'
general/subject/sex () object {} b'M'
general/subject/species () object {} b'Mus musculus'
general/subject/subject_id () object {} b'M042'
identifier () object {} b'986defda-c801-42e2-a6e4-2c18f9c64ff7'
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bbthm5rxv.txt; grep "^processing/ophys\|^acquisition\|^analysis\|^stimulus\|^general/[a-z_]* \|lab_meta\|^general/surg\|^session\|^timestamps" $F | grep -v "starting_time" | cut -c1-300; grep -c "ophys/.*/data" $F; grep "experiment_description\|session_description\|surgery\|notes\|pharmac\|protocol\|related" $F | cut -c1-1500
```

```
acquisition/ {}
analysis/ {}
general/ {}
general/experiment_description () object {} b'Chronic widefield calcium imaging of dorsal cortex during a reach-to-grasp joystick task, before and after large ischemic strokes. Behavioral parameters recorded are keypoint tracking of both foreli
general/experimenter (1,) object {} [b'Panzeri, Matteo']
general/institution () object {} b'Brain Research Institute, University of Zurich, Switzerland'
general/keywords (6,) object {} [b'widefield calcium imaging' b'motor behavior' b'stroke' b'ischemia'
general/lab () object {} b'Junior Group Wahl, Helmchen Lab'
processing/ophys/ {'description': 'Preprocessed and segmented widefield imaging data', 'neurodata_type': 'ProcessingModule'}
processing/ophys/MOp_contralesional/ {'description': 'Hemodynamics-corrected dFF signal of ROI MOp_contralesional', 'neurodata_type': 'TimeSeries'}
processing/ophys/MOp_contralesional/data (16784,) float32 {'conversion': '1.0', 'unit': 'dF/F'} 
processing/ophys/MOp_ipsilesional/ {'description': 'Hemodynamics-corrected dFF signal of ROI MOp_ipsilesional', 'neurodata_type': 'TimeSeries'}
processing/ophys/MOp_ipsilesional/data (16784,) float32 {'conversion': '1.0', 'unit': 'dF/F'} 
processing/ophys/MOs-lateral_contralesional/ {'description': 'Hemodynamics-corrected dFF signal of ROI MOs-lateral_contralesional', 'neurodata_type': 'TimeSeries'}
processing/ophys/MOs-lateral_contralesional/data (16784,) float32 {'conversion': '1.0', 'unit': 'dF/F'} 
processing/ophys/MOs-lateral_ipsilesional/ {'description': 'Hemodynamics-corrected dFF signal of ROI MOs-lateral_ipsilesional', 'neurodata_type': 'TimeSeries'}
processing/ophys/MOs-lateral_ipsilesional/data (16784,) float32 {'conversion': '1.0', 'unit': 'dF/F'} 
processing/ophys/MOs-medial_contralesional/ {'description': 'Hemodynamics-corrected dFF signal of ROI MOs-medial_contralesional', 'neurodata_type': 'TimeSeries'}
processing/ophys/MOs-medial_contralesional/data (16784,) float32 {'conversion': '1.0', 'unit': '
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bbthm5rxv.txt; grep "^processing/behavior/.*/data \|timestamps " $F | cut -c1-250; which R Rscript; date -u
```

```
processing/behavior/SupportLimbDeepLabCut/1_knuckle/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/1_mid/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/1_tip/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/2_knuckle/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/2_mid/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/2_tip/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/3_knuckle/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/3_mid/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/3_tip/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/4_knuckle/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/4_mid/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/4_tip/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/elbow/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbDeepLabCut/wrist/data (125949, 3) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbFeatures/distance/data (125949,) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbFeatures/distance_x/data (125949,) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbFeatures/distance_y/data (125949,) float32 {'conversion': '1.0', 'unit': 'pixels'} 
processing/behavior/SupportLimbFeatures/finge
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > survey.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, pandas as pd, hashlib, ast, time
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def one(r):
    url=f"https://api.dandiarchive.org/api/assets/{r['asset_id']}/download/"
    for k in range(3):
        try:
            f=h5py.File(remfile.File(url),'r'); break
        except Exception as e: time.sleep(2)
    d=dict(path=r['path'])
    d['subj_desc']=f['general/subject/description'][()].decode()
    d['age']=f['general/subject/age'][()].decode()
    d['sex']=f['general/subject/sex'][()].decode()
    d['sess']=f['session_description'][()].decode()
    d['start']=f['session_start_time'][()].decode()
    t=f['intervals/trials']
    d['ntr']=len(t['id']); d['nsucc']=int(t['successful'][:].sum()); d['nauto']=int(t['autoreward'][:].sum())
    d['tr_start0']=t['start_time'][0]; d['tr_stop_last']=t['stop_time'][-1]
    ep=f['processing/behavior/TaskLimbEpochs']
    cls=ep['epoch_class'][:].astype(str)
    for c in np.unique(cls): d['ep_'+c]=int((cls==c).sum())
    d['n_sup']=len(f['processing/behavior/SupportLimbEpochs/id'])
    o=f['processing/ophys']
    d['rois']=len(o.keys())
    m=o['MOp_contralesional']
    d['ophys_n']=m['data'].shape[0]; d['ophys_rate']=m['starting_time'].attrs['rate']; d['ophys_t0']=m['starting_time'][()]
    x=m['data'][:2000]; d['hash']=hashlib.md5(x.tobytes()).hexdigest()[:10]; d['mop_mean']=float(np.mean(x)); d['mop_std']=float(np.std(x))
    b=f['processing/behavior/TaskLimbFeatures/limb_rotation']
    d['beh_n']=b['data'].shape[0]; d['beh_rate']=b['starting_time'].attrs['rate']
    d['beh_hash']=hashlib.md5(b['data'][:3000].tobytes()).hexdigest()[:10]
    d['sup_n']=f['processing/behavior/SupportLimbFeatures/limb_rotation/data'].shape[0]
    return d
t0=time.time()
with ThreadPoolExecutor(8) as ex: rows=list(ex.map(one,a))
df=pd.DataFrame(rows); df.to_pickle('survey.pkl'); print(time.time()-t0)
EOF
python survey.py
```

```
929.7489259243011
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import pandas as pd, ast
pd.set_option('display.width',250); pd.set_option('display.max_rows',200); pd.set_option('display.max_columns',40)
df=pd.read_pickle('survey.pkl')
s=df.sess.apply(ast.literal_eval)
df['subj']=df.path.str[4:8]; df['group']=df.subj_desc.str.split('group: ').str[1]
df['date']=s.str['date']; df['phase']=s.str['phase']; df['day']=s.str['days relative to stroke surgery']
df['fdate']=df.path.str.extract(r'ses-(\d{8})')[0]
df=df.sort_values(['subj','day'])
print(df.drop(columns=['path','subj_desc','sess']).to_string())
print(df.groupby('group').subj.nunique()); print(df.phase.value_counts()); print(df.day.value_counts().sort_index())
print(df.hash.duplicated().sum(), df.beh_hash.duplicated().sum())
"
```

```
<persisted-output>
Output too large (52.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bqds5swt0.txt

Preview (first 2KB):
       age sex                             start  ntr  nsucc  nauto  tr_start0  tr_stop_last  ep_excluded  ep_miss  ep_other  ep_rewarded  n_sup  rois  ophys_n  ophys_rate  ophys_t0        hash  mop_mean   mop_std   beh_n    beh_rate    beh_hash   sup_n  subj              group        date              phase  day     fdate
0    P126D   M  2023-03-01T15:59:02.993524+00:00  100     89      1        0.0       839.625           33      156       141           89    336    28    16784   19.997236    0.3675  2055e41a66  0.000403  0.008027  125950  150.006253  33946b82e0  125949  M042             Stroke  2023-02-26         Pre-stroke   -3  20230301
1    P127D   M  2023-03-01T16:00:23.705726+00:00  100     94      0        0.0       780.405           54      187       154           94    397    28    15600   19.997218    0.3670  24b9a2287c  0.000562  0.007134  117064  150.002883  476b6d3a2c  117065  M042             Stroke  2023-02-27         Pre-stroke   -2  20230301
2    P128D   M  2023-02-28T08:54:32.219667+00:00  100    100      0        0.0       737.143           60      203       122          100    292    28    14735   19.997937    0.3765  2c90bad291  0.000612  0.007655  110581  150.011599  27c5c6b923  110581  M042             Stroke  2023-02-28         Pre-stroke   -1  20230228
5    P132D   M  2023-03-16T15:06:32.306118+00:00  100     55      4        0.0       983.605          104      327       243           55    655    28    19663   19.997264    0.3765  94052b41f6  0.001365  0.006841  147545  150.003304  e5c20c505e  147545  M042             Stroke  2023-03-04  Early post-stroke    3  20230316
3    P136D   M  2023-03-16T15:09:07.891327+00:00  100     75      4        0.0       844.115          104      151       162           75    
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import pandas as pd, ast
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
df=pd.read_pickle('survey.pkl')
s=df.sess.apply(ast.literal_eval)
df['subj']=df.path.str[4:8]; df['group']=df.subj_desc.str.split('group: ').str[1]
df['date']=s.str['date']; df['phase']=s.str['phase']; df['day']=s.str['days relative to stroke surgery']
df['fdate']=df.path.str.extract(r'ses-(\d{8})')[0]
df['dur']=df.ophys_n/20
df=df.sort_values(['subj','day'])
df.to_pickle('survey2.pkl')
print(df[['subj','group','date','fdate','phase','day','ntr','nsucc','nauto','ep_rewarded','ep_miss','ep_other','ep_excluded','n_sup','ophys_n','ophys_t0','tr_stop_last','beh_n','sup_n','mop_mean']].to_string())
print(df.groupby('group').subj.nunique()); print(df.phase.value_counts()); print(df.day.value_counts().sort_index())
print('dup',df.hash.duplicated().sum(), df.beh_hash.duplicated().sum())
print('date==fdate', (df.date.str.replace('-','')==df.fdate).sum())
print(df.ophys_rate.describe(), df.beh_rate.describe(), df.rois.unique(), df.ntr.unique())
"
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bkc5gpfaf.txt

Preview (first 2KB):
     subj              group        date     fdate              phase  day  ntr  nsucc  nauto  ep_rewarded  ep_miss  ep_other  ep_excluded  n_sup  ophys_n  ophys_t0  tr_stop_last   beh_n   sup_n  mop_mean
0    M042             Stroke  2023-02-26  20230301         Pre-stroke   -3  100     89      1           89      156       141           33    336    16784    0.3675       839.625  125950  125949  0.000403
1    M042             Stroke  2023-02-27  20230301         Pre-stroke   -2  100     94      0           94      187       154           54    397    15600    0.3670       780.405  117064  117065  0.000562
2    M042             Stroke  2023-02-28  20230228         Pre-stroke   -1  100    100      0          100      203       122           60    292    14735    0.3765       737.143  110581  110581  0.000612
5    M042             Stroke  2023-03-04  20230316  Early post-stroke    3  100     55      4           55      327       243          104    655    19663    0.3765       983.605  147545  147545  0.001365
3    M042             Stroke  2023-03-08  20230316  Early post-stroke    7  100     75      4           75      151       162          104    515    16874    0.3665       844.115  126622  126622  0.001658
7    M042             Stroke  2023-03-15  20230316   Late post-stroke   14  100     82      2           82      205       148          155    569    16603    0.3655       830.549  124587  124587  0.000953
4    M045             Stroke  2023-05-16  20230516         Pre-stroke   -3  100     88      1           88      222       107           68    237    17048    0.3655       852.840  127931  127931  0.000583
6    M045             Stroke  2023-05-17  20230517         Pre-stroke   -2  100     86      1           86      333        85 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bkc5gpfaf.txt; awk '{print $2,$3,$4,$5,$6,$8,$9,$10,$11,$12,$17,$20}' $F | head -170; tail -40 $F
```

```
group date fdate phase day nsucc nauto ep_rewarded ep_miss ep_other tr_stop_last mop_mean
M042 Stroke 2023-02-26 20230301 Pre-stroke 100 89 1 89 156 0.3675 125949
M042 Stroke 2023-02-27 20230301 Pre-stroke 100 94 0 94 187 0.3670 117065
M042 Stroke 2023-02-28 20230228 Pre-stroke 100 100 0 100 203 0.3765 110581
M042 Stroke 2023-03-04 20230316 Early 3 100 55 4 55 19663 147545
M042 Stroke 2023-03-08 20230316 Early 7 100 75 4 75 16874 126622
M042 Stroke 2023-03-15 20230316 Late 14 100 82 2 82 16603 124587
M045 Stroke 2023-05-16 20230516 Pre-stroke 100 88 1 88 222 0.3655 127931
M045 Stroke 2023-05-17 20230517 Pre-stroke 100 86 1 86 333 0.3735 127633
M045 Stroke 2023-05-18 20230518 Pre-stroke 100 95 0 95 220 0.3735 117523
M045 Stroke 2023-05-22 20230522 Early 3 100 5 6 5 23034 172822
M045 Stroke 2023-05-26 20230526 Early 7 100 30 6 30 21317 159945
M045 Stroke 2023-06-02 20230602 Late 14 100 25 12 25 21408 160629
M045 Stroke 2023-06-09 20230609 Late 21 100 49 6 49 19983 149941
M045 Stroke 2023-06-16 20230616 Late 28 100 72 3 72 17981 134928
M052 Sham 2023-05-13 20230513 Pre-stroke 100 100 0 100 306 0.3665 112635
M052 Sham 2023-05-15 20230515 Pre-stroke 100 99 0 99 276 0.3740 108651
M052 Sham 2023-05-22 20230522 Early 3 100 98 0 98 14504 108843
M052 Sham 2023-05-26 20230526 Early 7 100 99 0 99 14166 106310
M052 Sham 2023-06-02 20230602 Late 14 100 100 0 100 14301 107321
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n -i "Methods\b\|^#\|Analysis of motor behavior\|Ridge Regression\|Data management\|Matched movements\|widefield\b.*analysis\|Experimental timeline" paper/10.1101-2025.11.24.690099.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 168,
 "limit": 100
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && source env/bin/activate && cat > t1.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, time
a=json.load(open('assets.json'))['results']
r=a[0]
t=time.time()
u=requests.head(f"https://api.dandiarchive.org/api/assets/{r['asset_id']}/download/",allow_redirects=True).url
f=h5py.File(remfile.File(u),'r'); print('open',time.time()-t)
o=f['processing/ophys']
X=np.stack([o[k]['data'][:] for k in sorted(o.keys())]); print('ophys',time.time()-t, X.shape)
for lim in ['TaskLimbFeatures','SupportLimbFeatures']:
    for k in ['distance','velocity','limb_rotation','hand_aperture','finger_bend']:
        f[f'processing/behavior/{lim}/{k}/data'][:]
print('feat',time.time()-t)
tr={k:f['intervals/trials'][k][:] for k in f['intervals/trials'].keys()}
print('done',time.time()-t)
EOF
python t1.py
```

```
Sun Dec 13 04:34:51 UTC 2026
open 12.438294410705566
ophys 13.925662994384766 (28, 16784)
feat 16.320752382278442
done 16.439114093780518
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import json,requests,time,h5py,remfile
a=json.load(open('assets.json'))['results'];r=a[1]
t=time.time();m=requests.get(f\"https://api.dandiarchive.org/api/dandisets/001635/versions/0.251111.1144/assets/{r['asset_id']}/\").json();print(time.time()-t)
u=[c for c in m['contentUrl'] if 's3' in c][0];print(u)
t=time.time();f=h5py.File(remfile.File(u),'r');print('open',time.time()-t)
t=time.time();u2=requests.head(f\"https://api.dandiarchive.org/api/assets/{r['asset_id']}/download/\",allow_redirects=True).url;print('head',time.time()-t)
"
```

```
0.28269314765930176
https://dandiarchive.s3.amazonaws.com/blobs/10f/c52/10fc52e0-849f-4393-80b2-6cc83866a168
open 0.8723354339599609
head 0.4940364360809326
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/panzeri-2025; date -u
```

```
Sun Dec 13 04:35:43 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/panzeri-2025/stroke.py",
 "content": "\"\"\"Loading and measures for the widefield and grasping data of dandiset 001635.\n\nPanzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025), bioRxiv,\ndoi:10.1101/2025.11.24.690099. The claims file is claims/panzeri-2025.yaml; its header defines\nthe shared methods M1 to M6 cited below.\n\nEach NWB file holds one session of one mouse: the trial table (100 trials, cue, reward and\nsuccess), segmented task-limb movements (`TaskLimbEpochs`, classed rewarded, miss, other and\nexcluded) and support-limb movements (`SupportLimbEpochs`), the limb features at 150 Hz\n(distance to the joystick, velocity, limb rotation, hand aperture and finger bend, in degrees for\nthe angles), and the hemodynamics-corrected dF/F of 28 Allen ROIs at 20 Hz, already named\nipsilesional and contralesional. Files are streamed from the archive at the pinned version;\nnothing is written to disk. Only what the analyses use is kept: the ROI traces, the event times,\nand per rewarded grasp the feature summaries and the -50 to 300 ms feature windows.\n\nWhere the parameters come from:\n\n- Grasp features (M1): rotation range is max minus min of limb rotation from onset to offset,\n  aperture and bend are means from onset to offset (Figure 1H legend). The dataset holds the\n  features as time series, so the angles are not recomputed from keypoints.\n- Accuracy and reward rate (M2): accuracy is rewarded over rewarded plus missed grasps, in %\n  (Methods, Analysis of motor behavior). Reward rate (a) is the task performance in % (rewarded\n  trials of 100) over the session duration in s, the duration being the end of the last trial\n  (Methods); (b) is the number of rewarded grasps over the end time of the last trial (code\n  reading in the claims file).\n- Responses (M4): the mean of the 20 frames from the onset frame of a rewarded grasp, in % dF/F,\n  keeping grasps whose -5 to +5 s window lies in the recording; the onset frame is the first\n  imaging frame at or after the onset, a standard choice. Each response has the median of the\n  mouse's pre-stroke responses in the same ROI subtracted.\n- Mixed models (M3, M4): statsmodels MixedLM, random intercept per mouse and, where the claims\n  file nests day in mouse, a variance component per day; estimated marginal means of each group\n  within each phase from the fixed effects, and Wald (z) tests and 95% intervals of their\n  differences. lme4 and emmeans are R packages that a Python entry cannot use; emmeans gives\n  Kenward-Roger or asymptotic degrees of freedom, and with 21 mice and thousands of grasps the\n  z test is the asymptotic one the claims file names for M4 (an assumption for M3).\n- Ridge model (M5): lags -60 to +60 frames for the task and support limbs and 0 to +60 for cue\n  and reward, five contiguous folds, alphas logspace(-3, 7, 50) chosen by variance-weighted\n  cross-validated R2, an intercept, cross-validated predictions, partitioned predictions as the\n  design columns of a variable times their coefficients (claims file, M5). The target is the 28\n  ROI traces of the dataset in place of the 100 SVD components, which the dataset does not hold\n  (a deviation forced by the data). Cue is `t_cue`; reward is `t_servo_out` of successful\n  trials, which the file describes as the reward time in successful trials.\n- Matched grasps (claims file, figs3-matched-grasps; Methods, Matched movements analysis): five\n  features from -50 to 300 ms (frames -7 to +45 at 150 Hz, 53 frames), a per-mouse template\n  from the pre-stroke grasps, the shape-based distance (SBD) of Paparrizos & Gravano, and a\n  threshold at the median SBD of the mouse's pre-stroke grasps. How the five features are\n  scaled before the SBD is not given; the paper cites k-Shape, which z-normalizes each series,\n  and that is reading (a); reading (b) uses the raw features.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport ast\nimport time\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET_ID = \"001635\"\nDANDISET_VERSION = \"0.251111.1144\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nFEATURES = [\"distance\", \"velocity\", \"limb_rotation\", \"hand_aperture\", \"finger_bend\"]\nGROUPS = [\"Sham\", \"Stroke\", \"Rehab\"]\nGROUP_NAME = {\"Sham\": \"Sham\", \"Stroke\": \"Stroke\", \"Stroke + training\": \"Rehab\"}\nPHASE_NAME = {\"Pre-stroke\": \"pre\", \"Early post-stroke\": \"early\", \"Late post-stroke\": \"late\"}\nCONTRASTS = [(\"Stroke\", \"Sham\"), (\"Rehab\", \"Sham\"), (\"Rehab\", \"Stroke\")]\n\nRESPONSE_FRAMES = 20        # M4: 1 s at 20 Hz from the onset frame\nEDGE_S = 5.0                # M4: keep grasps whose -5 to +5 s window is inside the recording\nMATCH_PRE, MATCH_POST = 7, 45   # Methods: -50 to 300 ms, 53 frames at 150 Hz\nLIMB_LAGS = np.arange(-60, 61)  # M5: -3 to +3 s in frames\nTASK_LAGS = np.arange(0, 61)    # M5: 0 to +3 s\nALPHAS = np.logspace(-3, 7, 50)\nN_FOLDS = 5\n\n\n# ---------------------------------------------------------------- loading\n\ndef list_assets():\n    \"\"\"Assets of the pinned version, with their S3 URLs.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=500\"\n    out = []\n    while url:\n        r = requests.get(url, timeout=60).json()\n        out += r[\"results\"]\n        url = r[\"next\"]\n    return out\n\n\ndef _s3_url(asset_id):\n    m = requests.get(f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/\"\n                     f\"{asset_id}/\", timeout=60).json()\n    return [u for u in m[\"contentUrl\"] if \"s3\" in u][0]\n\n\ndef _open(asset_id, tries=4):\n    for k in range(tries):\n        try:\n            return h5py.File(remfile.File(_s3_url(asset_id)), \"r\")\n        except Exception:\n            if k == tries - 1:\n                raise\n            time.sleep(3 * (k + 1))\n\n\ndef _table(g, cols):\n    return pd.DataFrame({c: (g[c][:].astype(str) if g[c].dtype.kind == \"O\" else g[c][:])\n                         for c in cols})\n\n\ndef _windows(feat, onset_idx):\n    \"\"\"(n, 5, 53) feature windows around each onset; NaN where outside the recording.\"\"\"\n    n = feat.shape[1]\n    out = np.full((len(onset_idx), feat.shape[0], MATCH_PRE + MATCH_POST + 1), np.nan, np.float32)\n    for j, k in enumerate(onset_idx):\n        a, b = k - MATCH_PRE, k + MATCH_POST + 1\n        if a >= 0 and b <= n:\n            out[j] = feat[:, a:b]\n    return out\n\n\ndef _summaries(feat, rate, on, off):\n    \"\"\"Rotation range, mean aperture and mean bend from onset to offset (Figure 1H legend).\"\"\"\n    rows = []\n    for a, b in zip(on, off):\n        i, j = int(round(a * rate)), int(round(b * rate)) + 1\n        rot, ap, bend = feat[2, i:j], feat[3, i:j], feat[4, i:j]\n        if j - i < 1 or np.all(np.isnan(rot)):\n            rows.append((np.nan, np.nan, np.nan))\n            continue\n        rows.append((np.nanmax(rot) - np.nanmin(rot), np.nanmean(ap), np.nanmean(bend)))\n    return np.array(rows, float).reshape(-1, 3)\n\n\ndef load_session(asset):\n    \"\"\"Read one session and reduce it to what the analyses use.\"\"\"\n    f = _open(asset[\"asset_id\"])\n    meta = ast.literal_eval(f[\"session_description\"][()].decode())\n    desc = f[\"general/subject/description\"][()].decode()\n    s = dict(path=asset[\"path\"], mouse=f[\"general/subject/subject_id\"][()].decode(),\n             group=GROUP_NAME[desc.split(\"experimental group: \")[1]],\n             phase=PHASE_NAME[meta[\"phase\"]], day=int(meta[\"days relative to stroke surgery\"]),\n             date=meta[\"date\"], start_time=f[\"session_start_time\"][()].decode())\n    tr = f[\"intervals/trials\"]\n    s[\"trials\"] = _table(tr, [\"start_time\", \"stop_time\", \"successful\", \"autoreward\", \"t_cue\",\n                              \"t_servo_in\", \"t_servo_out\"])\n    s[\"task_epochs\"] = _table(f[\"processing/behavior/TaskLimbEpochs\"],\n                              [\"start_time\", \"stop_time\", \"epoch_class\"])\n    s[\"support_epochs\"] = _table(f[\"processing/behavior/SupportLimbEpochs\"],\n                                 [\"start_time\", \"stop_time\"])\n    o = f[\"processing/ophys\"]\n    s[\"rois\"] = sorted(o.keys())\n    s[\"dff\"] = np.stack([o[k][\"data\"][:] for k in s[\"rois\"]]).astype(np.float32)\n    st = o[s[\"rois\"][0]][\"starting_time\"]\n    s[\"ophys_t0\"], s[\"ophys_rate\"] = float(st[()]), float(st.attrs[\"rate\"])\n    s[\"ophys_units\"] = o[s[\"rois\"][0]][\"data\"].attrs[\"unit\"]\n    feats = {}\n    for limb in [\"TaskLimb\", \"SupportLimb\"]:\n        g = f[f\"processing/behavior/{limb}Features\"]\n        feats[limb] = np.stack([g[k][\"data\"][:] for k in FEATURES]).astype(np.float32)\n        s[f\"{limb}_rate\"] = float(g[\"limb_rotation/starting_time\"].attrs[\"rate\"])\n        s[f\"{limb}_t0\"] = float(g[\"limb_rotation/starting_time\"][()])\n        s[f\"{limb}_n\"] = feats[limb].shape[1]\n        s[f\"{limb}_units\"] = {k: g[k][\"data\"].attrs[\"unit\"] for k in FEATURES}\n    f.close()\n    ep = s[\"task_epochs\"]\n    rew = ep[ep.epoch_class == \"rewarded\"]\n    on, off = rew.start_time.to_numpy(), rew.stop_time.to_numpy()\n    rate = s[\"TaskLimb_rate\"]\n    idx = np.round(on * rate).astype(int)\n    s[\"grasp_task\"] = _summaries(feats[\"TaskLimb\"], rate, on, off)\n    s[\"grasp_support\"] = _summaries(feats[\"SupportLimb\"], s[\"SupportLimb_rate\"], on, off)\n    s[\"win_task\"] = _windows(feats[\"TaskLimb\"], idx)\n    s[\"win_support\"] = _windows(feats[\"SupportLimb\"],\n                                np.round(on * s[\"SupportLimb_rate\"]).astype(int))\n    s[\"feature_ranges\"] = {limb: {k: (float(np.nanmin(feats[limb][i])),\n                                      float(np.nanmax(feats[limb][i])))\n                                  for i, k in enumerate(FEATURES)} for limb in feats}\n    return s\n\n\ndef load_all(assets=None, workers=8):\n    assets = assets if assets is not None else list_assets()\n    with ThreadPoolExecutor(workers) as ex:\n        sessions = list(ex.map(load_session, assets))\n    return sorted(sessions, key=lambda s: (s[\"mouse\"], s[\"day\"]))\n\n\n# ---------------------------------------------------------------- session measures\n\ndef session_table(sessions):\n    \"\"\"One row per session: M2 measures, support-limb movement rate, counts.\"\"\"\n    rows = []\n    for k, s in enumerate(sessions):\n        tr, ep = s[\"trials\"], s[\"task_epochs\"]\n        end = float(tr.stop_time.iloc[-1])\n        n_rew = int((ep.epoch_class == \"rewarded\").sum())\n        n_miss = int((ep.epoch_class == \"miss\").sum())\n        perf = 100.0 * tr.successful.mean()\n        rows.append(dict(sid=k, mouse=s[\"mouse\"], group=s[\"group\"], phase=s[\"phase\"],\n                         day=s[\"day\"], n_trials=len(tr), n_success=int(tr.successful.sum()),\n                         n_rewarded=n_rew, n_missed=n_miss,\n                         n_other=int((ep.epoch_class == \"other\").sum()),\n                         n_excluded=int((ep.epoch_class == \"excluded\").sum()),\n                         performance=perf, duration=end,\n                         reward_rate_a=perf / end, reward_rate_b=n_rew / end,\n                         accuracy=100.0 * n_rew / (n_rew + n_miss) if n_rew + n_miss else np.nan,\n                         support_rate=len(s[\"support_epochs\"]) / end))\n    return pd.DataFrame(rows)\n\n\ndef subtract_pre_median(df, cols, by=\"mouse\"):\n    \"\"\"Each value minus the median of the same mouse's pre-stroke values.\"\"\"\n    out = df.copy()\n    pre = df[df.phase == \"pre\"].groupby(by)[cols].median()\n    for c in cols:\n        out[c] = df[c] - df[by].map(pre[c])\n    return out\n\n\n# ---------------------------------------------------------------- grasp responses\n\ndef onset_frames(s, times):\n    t = s[\"ophys_t0\"] + np.arange(s[\"dff\"].shape[1]) / s[\"ophys_rate\"]\n    return np.searchsorted(t, times), t\n\n\ndef responses(s, traces, onsets):\n    \"\"\"Mean of the 20 frames from each onset frame, in %, and which grasps are kept (M4).\"\"\"\n    idx, t = onset_frames(s, onsets)\n    keep = (onsets - EDGE_S >= t[0]) & (onsets + EDGE_S <= t[-1])\n    r = np.full((len(onsets), traces.shape[0]), np.nan)\n    for j, k in enumerate(idx):\n        if keep[j]:\n            r[j] = traces[:, k:k + RESPONSE_FRAMES].mean(axis=1) * 100.0\n    return r, keep\n\n\ndef grasp_table(sessions, traces_key=\"dff\"):\n    \"\"\"One row per rewarded grasp: features of both limbs and the ROI responses.\"\"\"\n    rows = []\n    for k, s in enumerate(sessions):\n        ep = s[\"task_epochs\"]\n        rew = ep[ep.epoch_class == \"rewarded\"]\n        on = rew.start_time.to_numpy()\n        traces = s[traces_key] if isinstance(traces_key, str) else traces_key(s)\n        r, keep = responses(s, traces, on)\n        d = pd.DataFrame(r, columns=s[\"rois\"])\n        d[\"keep\"] = keep\n        d[[\"rot_range\", \"aperture\", \"bend\"]] = s[\"grasp_task\"]\n        d[[\"sup_rot_range\", \"sup_aperture\", \"sup_bend\"]] = s[\"grasp_support\"]\n        d[\"sid\"], d[\"mouse\"], d[\"group\"], d[\"phase\"], d[\"day\"] = (k, s[\"mouse\"], s[\"group\"],\n                                                                  s[\"phase\"], s[\"day\"])\n        d[\"gid\"] = np.arange(len(d))\n        rows.append(d)\n    return pd.concat(rows, ignore_index=True)\n\n\n# ---------------------------------------------------------------- mixed models\n\ndef lmm_contrasts(df, y, nested=True, interaction=True, phases=(\"early\", \"late\")):\n    \"\"\"Group contrasts within each phase from a linear mixed model (M3, M4).\n\n    `y ~ C(group) * C(phase)` (or `+` without interaction), random intercept per mouse and,\n    with `nested`, a variance component per day within mouse. Returns estimate, SE, z, p\n    (unadjusted) and the 95% interval of each contrast in CONTRASTS, within each phase.\n    \"\"\"\n    import statsmodels.formula.api as smf\n    from patsy import build_design_matrices\n\n    d = df.dropna(subset=[y]).copy()\n    d[\"group\"] = pd.Categorical(d.group, GROUPS)\n    d[\"phase\"] = pd.Categorical(d.phase, [p for p in [\"pre\", \"early\", \"late\"]\n                                          if p in set(d.phase)])\n    op = \"*\" if interaction else \"+\"\n    kw = dict(groups=\"mouse\", re_formula=\"1\")\n    if nested:\n        kw[\"vc_formula\"] = {\"day\": \"0 + C(day)\"}\n    m = smf.mixedlm(f\"{y} ~ C(group) {op} C(phase)\", d, **kw)\n    res = m.fit(reml=True, method=[\"lbfgs\", \"powell\"])\n    fe = res.fe_params\n    cov = res.cov_params().loc[fe.index, fe.index].to_numpy()\n    di = m.data.design_info if hasattr(m.data, \"design_info\") else m.data.orig_exog.design_info\n    out = []\n    for ph in phases:\n        cells = pd.DataFrame({\"group\": pd.Categorical(GROUPS, GROUPS),\n                              \"phase\": pd.Categorical([ph] * 3, d.phase.cat.categories)})\n        X = np.asarray(build_design_matrices([di], cells)[0])\n        for a, b in CONTRASTS:\n            L = X[GROUPS.index(a)] - X[GROUPS.index(b)]\n            est, se = float(L @ fe.to_numpy()), float(np.sqrt(L @ cov @ L))\n            z = est / se\n            from scipy.stats import norm\n            out.append(dict(phase=ph, contrast=f\"{a} - {b}\", estimate=est, se=se, z=z,\n                            p=2 * norm.sf(abs(z)), ci_low=est - 1.96 * se,\n                            ci_high=est + 1.96 * se))\n    r = pd.DataFrame(out)\n    r.attrs[\"converged\"] = bool(res.converged)\n    r.attrs[\"n\"] = len(d)\n    return r\n\n\ndef bonferroni_within_phase(r):\n    r = r.copy()\n    r[\"p_bonf\"] = np.minimum(1.0, r.p * 3)\n    return r\n\n\ndef bh(p):\n    from statsmodels.stats.multitest import multipletests\n    return multipletests(p, method=\"fdr_bh\")[1]\n\n\n# ---------------------------------------------------------------- ridge model\n\ndef _events(s, times, n, t0, rate):\n    idx = np.searchsorted(t0 + np.arange(n) / rate, np.asarray(times, float))\n    v = np.zeros(n, np.float32)\n    v[idx[(idx >= 0) & (idx < n)]] = 1\n    return v\n\n\ndef _lagged(v, lags):\n    n = len(v)\n    X = np.zeros((n, len(lags)), np.float32)\n    for j, L in enumerate(lags):\n        if L >= 0:\n            X[L:, j] = v[:n - L]\n        else:\n            X[:n + L, j] = v[-L:]\n    return X\n\n\ndef design(s):\n    \"\"\"Design matrix of M5 and the column slices of each variable.\"\"\"\n    n, t0, rate = s[\"dff\"].shape[1], s[\"ophys_t0\"], s[\"ophys_rate\"]\n    tr = s[\"trials\"]\n    ev = {\"task_limb\": s[\"task_epochs\"].start_time.to_numpy(),\n          \"support_limb\": s[\"support_epochs\"].start_time.to_numpy(),\n          \"cue\": tr.t_cue.to_numpy(),\n          \"reward\": tr.t_servo_out[tr.successful].to_numpy()}\n    blocks, slices, c = [], {}, 0\n    for name, lags in [(\"task_limb\", LIMB_LAGS), (\"support_limb\", LIMB_LAGS),\n                       (\"cue\", TASK_LAGS), (\"reward\", TASK_LAGS)]:\n        blocks.append(_lagged(_events(s, ev[name], n, t0, rate), lags))\n        slices[name] = slice(c, c + len(lags))\n        c += len(lags)\n    return np.hstack(blocks), slices\n\n\ndef ridge_cv(s):\n    \"\"\"Cross-validated ridge predictions of the ROI traces (M5).\n\n    Returns the full prediction, the partitioned predictions (task limb, support limb, task\n    variables = cue + reward), the chosen alpha and the cross-validated R2 per ROI.\n    \"\"\"\n    X, sl = design(s)\n    Y = s[\"dff\"].T.astype(np.float64)\n    n = len(Y)\n    folds = np.array_split(np.arange(n), N_FOLDS)\n    preds = np.zeros((len(ALPHAS), n, Y.shape[1]))\n    fits = []\n    for te in folds:\n        tr = np.setdiff1d(np.arange(n), te)\n        xm, ym = X[tr].mean(0), Y[tr].mean(0)\n        U, sv, Vt = np.linalg.svd(X[tr] - xm, full_matrices=False)\n        UtY = U.T @ (Y[tr] - ym)\n        fits.append((te, xm, ym, sv, Vt, UtY))\n        for a, al in enumerate(ALPHAS):\n            B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)\n            preds[a, te] = (X[te] - xm) @ B + ym\n    sst = ((Y - Y.mean(0)) ** 2).sum()\n    r2w = [1 - ((Y - p) ** 2).sum() / sst for p in preds]\n    best = int(np.argmax(r2w))\n    al = ALPHAS[best]\n    full = preds[best]\n    parts = {k: np.zeros_like(Y) for k in [\"task_limb\", \"support_limb\", \"task_vars\"]}\n    for te, xm, ym, sv, Vt, UtY in fits:\n        B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)\n        for k, cols in [(\"task_limb\", [sl[\"task_limb\"]]), (\"support_limb\", [sl[\"support_limb\"]]),\n                        (\"task_vars\", [sl[\"cue\"], sl[\"reward\"]])]:\n            for c in cols:\n                parts[k][te] += X[te][:, c] @ B[c]\n    r2 = 1 - ((Y - full) ** 2).sum(0) / ((Y - Y.mean(0)) ** 2).sum(0)\n    return dict(full=full.T.astype(np.float32),\n                **{k: v.T.astype(np.float32) for k, v in parts.items()},\n                alpha=float(al), r2w=float(r2w[best]), r2=r2)\n\n\n# ---------------------------------------------------------------- matched grasps\n\ndef _znorm(w):\n    m = np.nanmean(w, axis=-1, keepdims=True)\n    sd = np.nanstd(w, axis=-1, keepdims=True)\n    return (w - m) / np.where(sd > 0, sd, 1)\n\n\ndef sbd(x, y):\n    \"\"\"Shape-based distance of two multivariate series (channels, time): 1 - max NCC_c.\n\n    The cross-correlation is summed over channels and divided by the product of the norms of\n    the two whole series, as in the multivariate k-Shape (tslearn cdist_normalized_cc).\n    \"\"\"\n    n = x.shape[1]\n    cc = np.zeros(2 * n - 1)\n    for c in range(x.shape[0]):\n        cc += np.correlate(x[c], y[c], mode=\"full\")\n    den = np.linalg.norm(x) * np.linalg.norm(y)\n    return 1.0 - (cc.max() / den if den > 0 else 0.0)\n\n\ndef matched_mask(gt, windows, znorm=True):\n    \"\"\"Keep a grasp when its SBD to its mouse's pre-stroke template is below the mouse's median\n    pre-stroke SBD (Methods, Matched movements analysis). `windows` is (n, 5, 53) aligned with\n    `gt`. Grasps with missing samples in the window are not kept.\"\"\"\n    w = _znorm(windows) if znorm else windows.astype(float)\n    ok = ~np.isnan(w).any(axis=(1, 2))\n    dist = np.full(len(gt), np.nan)\n    keep = np.zeros(len(gt), bool)\n    for mouse, idx in gt.groupby(\"mouse\").indices.items():\n        pre = idx[(gt.phase.to_numpy()[idx] == \"pre\") & ok[idx]]\n        tmpl = w[pre].mean(axis=0)\n        for i in idx[ok[idx]]:\n            dist[i] = sbd(w[i], tmpl)\n        thr = np.median(dist[pre])\n        keep[idx] = dist[idx] < thr\n    return keep, dist\n"
}
```

```
File created successfully at: entries/panzeri-2025/stroke.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev_load.py <<'EOF'
import sys, time, pickle, resource
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
a=S.list_assets(); print(len(a))
n=int(sys.argv[1])
t=time.time()
ss=S.load_all(a[:n] if n else a, workers=12)
print('load',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump(ss,open(f'sess_{n}.pkl','wb'))
s=ss[0]; print(s['mouse'],s['group'],s['phase'],s['dff'].shape,s['grasp_task'][:3],s['win_task'].shape)
t=time.time(); r=S.ridge_cv(s); print('ridge',time.time()-t,r['alpha'],r['r2w'],r['r2'][:4])
EOF
python dev_load.py 3
```

```
163
load 14.94813346862793 0.166312 GB
M042 Stroke pre (28, 16784) [[84.66726685 31.43864441 -5.57297897]
 [97.90418243 29.59111595 -6.15965223]
 [43.87572479 27.75162125 -5.33947325]] (89, 5, 53)
ridge 2.6966166496276855 7.543120063354623 0.2880319188128123 [0.36645348 0.33538187 0.24035861 0.21975209]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python dev_load.py 0 2>&1 | tail -5; date -u
```

```
load 721.8075878620148 0.635744 GB
M042 Stroke pre (28, 16784) [[84.66726685 31.43864441 -5.57297897]
 [97.90418243 29.59111595 -6.15965223]
 [43.87572479 27.75162125 -5.33947325]] (89, 5, 53)
ridge 2.6796703338623047 7.543120063354623 0.2880319188128123 [0.36645348 0.33538187 0.24035861 0.21975209]
Sun Dec 13 04:49:19 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev1.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
import warnings; warnings.filterwarnings('ignore')
pd.set_option('display.width',200)
ss=pickle.load(open('sess_0.pkl','rb'))
st=S.session_table(ss)
print(st.groupby(['group','phase'])[['reward_rate_a','reward_rate_b','accuracy','performance','support_rate']].mean())
print((st.n_success-st.n_rewarded).describe())
for y in ['reward_rate_a','reward_rate_b','accuracy']:
    t=time.time(); r=S.bonferroni_within_phase(S.lmm_contrasts(st,y,nested=False)); print(y,time.time()-t); print(r.round(4))
gt=S.grasp_table(ss)
print(len(gt), gt.keep.sum(), gt.groupby('phase').size())
for y in ['rot_range','aperture','bend']:
    t=time.time(); r=S.bonferroni_within_phase(S.lmm_contrasts(gt,y,nested=True)); print(y,time.time()-t, r.attrs); print(r.round(4))
gt.to_pickle('gt.pkl'); st.to_pickle('st.pkl')
EOF
python dev1.py
```

```
Exit code 1
/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/base/model.py:589: SingularMatrixWarning: Random effects covariance is singular
  return -self.score(params, *args) / nobs
              reward_rate_a  reward_rate_b  ...  performance  support_rate
group  phase                                ...                           
Rehab  early       0.068270       0.068270  ...    63.142857      0.337664
       late        0.125515       0.125515  ...    93.666667      0.393266
       pre         0.122598       0.122598  ...    94.857143      0.350149
Sham   early       0.136736       0.136736  ...    98.700000      0.439695
       late        0.132849       0.132849  ...    98.000000      0.396367
       pre         0.136182       0.136182  ...    99.000000      0.405584
Stroke early       0.066392       0.066392  ...    57.611111      0.381409
       late        0.094287       0.094287  ...    79.250000      0.377191
       pre         0.124511       0.124511  ...    95.769231      0.374742

[9 rows x 5 columns]
count    163.0
mean       0.0
std        0.0
min        0.0
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/panzeri-2025 && python - <<'EOF'
p='stroke.py'; s=open(p).read()
s=s.replace('''    d = df.dropna(subset=[y]).copy()
''','''    d = df.dropna(subset=[y]).copy()
    scale = float(d[y].std())      # fit on a unit scale, for the optimizer; estimates rescaled
    d["_y"] = d[y] / scale
''')
s=s.replace('''    m = smf.mixedlm(f"{y} ~ C(group) {op} C(phase)", d, **kw)
    res = m.fit(reml=True, method=["lbfgs", "powell"])''','''    m = smf.mixedlm(f"_y ~ C(group) {op} C(phase)", d, **kw)
    res = None
    for method in ["lbfgs", "bfgs", "powell", "nm"]:
        try:
            res = m.fit(reml=True, method=method)
            if res.converged:
                break
        except (np.linalg.LinAlgError, ValueError):
            continue''')
s=s.replace('''            est, se = float(L @ fe.to_numpy()), float(np.sqrt(L @ cov @ L))''','''            est = scale * float(L @ fe.to_numpy())
            se = scale * float(np.sqrt(L @ cov @ L))''')
s=s.replace('''    r.attrs["n"] = len(d)''','''    r.attrs["n"] = len(d)
    r.attrs["method"] = method''')
open(p,'w').write(s)
EOF
cd $TMPDIR && source env/bin/activate && python dev1.py 2>&1 | grep -v Warn | grep -v "return -self"
```

```
reward_rate_a  reward_rate_b  ...  performance  support_rate
group  phase                                ...                           
Rehab  early       0.068270       0.068270  ...    63.142857      0.337664
       late        0.125515       0.125515  ...    93.666667      0.393266
       pre         0.122598       0.122598  ...    94.857143      0.350149
Sham   early       0.136736       0.136736  ...    98.700000      0.439695
       late        0.132849       0.132849  ...    98.000000      0.396367
       pre         0.136182       0.136182  ...    99.000000      0.405584
Stroke early       0.066392       0.066392  ...    57.611111      0.381409
       late        0.094287       0.094287  ...    79.250000      0.377191
       pre         0.124511       0.124511  ...    95.769231      0.374742

[9 rows x 5 columns]
count    163.0
mean       0.0
std        0.0
min        0.0
25%        0.0
50%        0.0
75%        0.0
[... 68 more lines not kept]
```

**Agent**

Figure 1 models match the paper closely (14115 grasps exactly; contrasts within a few thousandths). Now the widefield responses.

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev2.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
import warnings; warnings.filterwarnings('ignore')
pd.set_option('display.width',200); pd.set_option('display.max_columns',20)
ss=pickle.load(open('sess_0.pkl','rb'))
gt=pd.read_pickle('gt.pkl'); rois=ss[0]['rois']
g=gt[gt.keep].copy()
g=S.subtract_pre_median(g, rois)
post=g[g.phase!='pre']
print(len(g), len(post))
t=time.time(); res=[]
for r in rois:
    d=post.rename(columns={r:'y'})
    c=S.lmm_contrasts(d,'y',nested=True); c['roi']=r; c['conv']=c.attrs['converged']; res.append(c)
res=pd.concat(res); res['p_bh']=S.bh(res.p.to_numpy())
print(time.time()-t)
print(res[res.roi.str.startswith('MOp')].round(4).to_string())
print(res[(res.phase=='late')&(res.contrast=='Rehab - Stroke')].round(4).to_string())
print(res.conv.value_counts())
res.to_pickle('m4.pkl')
EOF
python dev2.py 2>&1 | grep -v Warn | grep -v "return -self"
```

```
rslt = super().fit(
  res = m.fit(reml=True, method=method)
  res = m.fit(reml=True, method=method)
  rslt = super().fit(
  res = m.fit(reml=True, method=method)
  res = m.fit(reml=True, method=method)
13883 8111
11.489646196365356
   phase        contrast  estimate      se       z       p  ci_low  ci_high                 roi  conv    p_bh
0  early   Stroke - Sham   -0.2114  0.0998 -2.1174  0.0342 -0.4070  -0.0157  MOp_contralesional  True  0.1027
1  early    Rehab - Sham   -0.3154  0.1036 -3.0442  0.0023 -0.5184  -0.1123  MOp_contralesional  True  0.0135
2  early  Rehab - Stroke   -0.1040  0.0908 -1.1449  0.2523 -0.2821   0.0741  MOp_contralesional  True  0.4369
3   late   Stroke - Sham   -0.1635  0.0916 -1.7858  0.0741 -0.3430   0.0160  MOp_contralesional  True  0.1661
4   late    Rehab - Sham    0.1960  0.0950  2.0625  0.0392  0.0097   0.3822  MOp_contralesional  True  0.1087
5   late  Rehab - Stroke    0.3595  0.0830  4.3326  0.0000  0.1969   0.5222  MOp_contralesional  True  0.0002
0  early   Stroke - Sham   -0.6123  0.1402 -4.3662  0.0000 -0.8872  -0.3374    MOp_ipsilesional  True  0.0002
1  early    Rehab - Sham   -0.7330  0.1467 -4.9970  0.0000 -1.0206  -0.4455    MOp_ipsilesional  True  0.0000
2  early  Rehab - Stroke   -0.1207  0.1270 -0.9508  0.3417 -0.3696   0.1282    MOp_ipsilesional  True  0.5325
3   late   Stroke - Sham   -0.4835  0.1370 -3.5305  0.0004 -0.7520  -0.2151    MOp_ipsilesional  True  0.0040
4   late    Rehab - Sham   -0.4389  0.1433 -3.0622  0.0022 -0.7198  -0.1580    MOp_ipsilesional  True  0.0135
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev3.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd, resource
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
ss=pickle.load(open('sess_0.pkl','rb'))
t=time.time(); out=[]
for s in ss:
    r=S.ridge_cv(s); out.append(r)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(out,open('ridge.pkl','wb'))
a=np.array([r['alpha'] for r in out]); print(pd.Series(a).describe())
print(pd.Series([r['r2w'] for r in out]).describe())
EOF
python dev3.py; date -u
```

```
448.79837107658386 2.159288
count    163.000000
mean       7.256147
std        9.553717
min        0.001000
25%        2.947052
50%        4.714866
75%        7.543120
max       79.060432
dtype: float64
count    152.000000
mean       0.322651
std        0.084775
min        0.059963
25%        0.263158
50%        0.319846
75%        0.385280
max        0.564808
dtype: float64
Sun Dec 13 04:57:35 UTC 2026
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import pickle,numpy as np
ss=pickle.load(open('sess_0.pkl','rb'))
for s in ss:
    n=np.isnan(s['dff']).sum(1)
    if n.any(): print(s['mouse'],s['group'],s['phase'],s['day'],s['dff'].shape, n.max(), (n>0).sum(), np.where(np.isnan(s['dff'][0]))[0][[0,-1]] if n[0] else '')
"
```

```
M042 Stroke early 3 (28, 19663) 19663 2 
M045 Stroke early 3 (28, 23034) 23034 1 
M052 Sham pre -6 (28, 15009) 15009 1 
M055 Stroke early 3 (28, 19350) 19350 1 
M058 Stroke early 3 (28, 15115) 15115 1 
M059 Stroke early 3 (28, 20745) 20745 1 
M064 Rehab early 3 (28, 20814) 20814 1 
M065 Rehab early 3 (28, 20498) 20498 1 
M080 Stroke early 3 (28, 21931) 21931 1 
M082 Stroke early 3 (28, 17311) 17311 2 
M084 Rehab early 3 (28, 19561) 19561 1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import pickle,numpy as np
ss=pickle.load(open('sess_0.pkl','rb'))
for s in ss:
    n=np.isnan(s['dff']).sum(1)
    if n.any(): print(s['mouse'],[s['rois'][i] for i in np.where(n)[0]], n[n>0], s['dff'].shape[1])
"; grep -n "Y = s\[\"dff\"\]" entries/panzeri-2025/stroke.py
```

```
M042 ['SSp-ll_ipsilesional', 'SSp-nosemouth_ipsilesional'] [19663 19663] 19663
M045 ['SSp-ll_ipsilesional'] [23034] 23034
M052 ['SSp-nosemouth_contralesional'] [15009] 15009
M055 ['SSp-ll_ipsilesional'] [19350] 19350
M058 ['SSp-ll_ipsilesional'] [15115] 15115
M059 ['SSp-ll_ipsilesional'] [20745] 20745
M064 ['SSp-ll_ipsilesional'] [20814] 20814
M065 ['SSp-ll_ipsilesional'] [20498] 20498
M080 ['SSp-ll_ipsilesional'] [21931] 21931
M082 ['SSp-ll_ipsilesional', 'SSp-ul_ipsilesional'] [17311 17311] 17311
M084 ['SSp-ll_ipsilesional'] [19561] 19561
374:    Y = s["dff"].T.astype(np.float64)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "entries/panzeri-2025/stroke.py",
 "offset": 366,
 "limit": 40
}
```

```
366	
367	def ridge_cv(s):
368	    """Cross-validated ridge predictions of the ROI traces (M5).
369	
370	    Returns the full prediction, the partitioned predictions (task limb, support limb, task
371	    variables = cue + reward), the chosen alpha and the cross-validated R2 per ROI.
372	    """
373	    X, sl = design(s)
374	    Y = s["dff"].T.astype(np.float64)
375	    n = len(Y)
376	    folds = np.array_split(np.arange(n), N_FOLDS)
377	    preds = np.zeros((len(ALPHAS), n, Y.shape[1]))
378	    fits = []
379	    for te in folds:
380	        tr = np.setdiff1d(np.arange(n), te)
381	        xm, ym = X[tr].mean(0), Y[tr].mean(0)
382	        U, sv, Vt = np.linalg.svd(X[tr] - xm, full_matrices=False)
383	        UtY = U.T @ (Y[tr] - ym)
384	        fits.append((te, xm, ym, sv, Vt, UtY))
385	        for a, al in enumerate(ALPHAS):
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/panzeri-2025 && python - <<'EOF'
p='stroke.py'; s=open(p).read()
old=s[s.index('def ridge_cv(s):'):]
new='''def ridge_cv(s):
    """Cross-validated ridge predictions of the ROI traces (M5).

    Returns the full prediction, the partitioned predictions (task limb, support limb, task
    variables = cue + reward), the chosen alpha and the cross-validated R2 per ROI. An ROI whose
    trace is all NaN in the session (the dataset has a few) is left out of the fit and its
    predictions are NaN.
    """
    X, sl = design(s)
    Yall = s["dff"].T.astype(np.float64)
    valid = ~np.isnan(Yall).any(axis=0)
    Y = Yall[:, valid]
    n = len(Y)
    folds = np.array_split(np.arange(n), N_FOLDS)
    preds = np.zeros((len(ALPHAS), n, Y.shape[1]))
    fits = []
    for te in folds:
        tr = np.setdiff1d(np.arange(n), te)
        xm, ym = X[tr].mean(0), Y[tr].mean(0)
        U, sv, Vt = np.linalg.svd(X[tr] - xm, full_matrices=False)
        UtY = U.T @ (Y[tr] - ym)
        fits.append((te, xm, ym, sv, Vt, UtY))
        for a, al in enumerate(ALPHAS):
            B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)
            preds[a, te] = (X[te] - xm) @ B + ym
    sst = ((Y - Y.mean(0)) ** 2).sum()
    r2w = [1 - ((Y - p) ** 2).sum() / sst for p in preds]
    best = int(np.argmax(r2w))
    al = ALPHAS[best]
    parts = {k: np.zeros_like(Y) for k in ["task_limb", "support_limb", "task_vars"]}
    for te, xm, ym, sv, Vt, UtY in fits:
        B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)
        for k, cols in [("task_limb", [sl["task_limb"]]), ("support_limb", [sl["support_limb"]]),
                        ("task_vars", [sl["cue"], sl["reward"]])]:
            for c in cols:
                parts[k][te] += X[te][:, c] @ B[c]
    out = dict(full=preds[best], **parts)
    for k, v in out.items():
        a = np.full(Yall.shape, np.nan, np.float32)
        a[:, valid] = v
        out[k] = a.T
    r2 = np.full(Yall.shape[1], np.nan)
    r2[valid] = 1 - ((Y - preds[best]) ** 2).sum(0) / ((Y - Y.mean(0)) ** 2).sum(0)
    return dict(out, alpha=float(al), r2w=float(r2w[best]), r2=r2)
'''
open(p,'w').write(s.replace(old,new))
EOF
grep -n "def sbd\|def matched_mask\|def _znorm" stroke.py | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat >> stroke.py <<'EOF'


# ---------------------------------------------------------------- matched grasps

def _znorm(w):
    m = np.nanmean(w, axis=-1, keepdims=True)
    sd = np.nanstd(w, axis=-1, keepdims=True)
    return (w - m) / np.where(sd > 0, sd, 1)


def sbd(x, y):
    """Shape-based distance of two multivariate series (channels, time): 1 - max NCC_c.

    The cross-correlation is summed over channels and divided by the product of the norms of
    the two whole series, as in the multivariate k-Shape (tslearn cdist_normalized_cc).
    """
    cc = np.zeros(2 * x.shape[1] - 1)
    for c in range(x.shape[0]):
        cc += np.correlate(x[c], y[c], mode="full")
    den = np.linalg.norm(x) * np.linalg.norm(y)
    return 1.0 - (cc.max() / den if den > 0 else 0.0)


def matched_mask(gt, windows, znorm=True):
    """Keep a grasp when its SBD to its mouse's pre-stroke template is below the mouse's median
    pre-stroke SBD (Methods, Matched movements analysis). `windows` is (n, 5, 53) aligned with
    `gt`. Grasps with missing samples in the window are not kept."""
    w = _znorm(windows) if znorm else windows.astype(float)
    ok = ~np.isnan(w).any(axis=(1, 2))
    dist = np.full(len(gt), np.nan)
    keep = np.zeros(len(gt), bool)
    phase = gt.phase.to_numpy()
    for mouse, idx in gt.groupby("mouse").indices.items():
        pre = idx[(phase[idx] == "pre") & ok[idx]]
        tmpl = w[pre].mean(axis=0)
        for i in idx[ok[idx]]:
            dist[i] = sbd(w[i], tmpl)
        keep[idx] = dist[idx] < np.median(dist[pre])
    return keep, dist
EOF
cd $TMPDIR && source env/bin/activate && sed -i 's/^ss=pickle.load/ss=pickle.load/' dev3.py && python dev3.py; date -u
```

```
426.8152141571045 2.194904
count    163.000000
mean       7.797882
std        9.618150
min        0.449843
25%        2.947052
50%        4.714866
75%        7.543120
max       79.060432
dtype: float64
count    163.000000
mean       0.318457
std        0.087125
min        0.059963
25%        0.256418
50%        0.317675
75%        0.383419
max        0.564808
dtype: float64
Sun Dec 13 05:05:13 UTC 2026
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev4.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
import warnings; warnings.filterwarnings('ignore')
from scipy.stats import spearmanr
pd.set_option('display.width',220); pd.set_option('display.max_columns',20)
ss=pickle.load(open('sess_0.pkl','rb')); rid=pickle.load(open('ridge.pkl','rb'))
for s,r in zip(ss,rid):
    for k in ['full','task_limb','support_limb','task_vars']: s['pred_'+k]=r[k]
rois=ss[0]['rois']
# fig3b
for k in ['task_limb','support_limb','task_vars']:
    gtk=S.grasp_table(ss,'pred_'+k); g=gtk[gtk.keep&(gtk.phase=='pre')]
    print(k, len(g), g[['MOp_ipsilesional','MOp_contralesional']].mean().round(4).to_dict())
r2=np.array([r['r2'] for r,s in zip(rid,ss) if s['phase']=='pre'])
print('R2 pre', dict(zip(rois,np.nanmean(r2,0).round(3))))
# M4 on predictions, MOp only + BH over all ROIs
for k in ['full','task_limb','support_limb','task_vars']:
    t=time.time()
    gtk=S.grasp_table(ss,'pred_'+k); g=S.subtract_pre_median(gtk[gtk.keep],rois); post=g[g.phase!='pre']
    res=[]
    for roi in rois:
        c=S.lmm_contrasts(post.rename(columns={roi:'y'}),'y'); c['roi']=roi; res.append(c)
    res=pd.concat(res); res['p_bh']=S.bh(res.p.to_numpy())
    print(k, time.time()-t, len(post))
    print(res[res.roi.str.startswith('MOp')&(res.phase=='late')].round(4).to_string())
    res.to_pickle(f'm5_{k}.pkl'); g.to_pickle(f'g5_{k}.pkl')
EOF
python dev4.py 2>&1 | grep -v "Warn\|return -self\|res = m.fit\|rslt = super"; date -u
```

```
task_limb 5772 {'MOp_ipsilesional': 0.3116, 'MOp_contralesional': 0.161}
support_limb 5772 {'MOp_ipsilesional': 0.0433, 'MOp_contralesional': 0.0916}
task_vars 5772 {'MOp_ipsilesional': -0.097, 'MOp_contralesional': -0.1913}
R2 pre {'MOp_contralesional': np.float64(0.344), 'MOp_ipsilesional': np.float64(0.384), 'MOs-lateral_contralesional': np.float64(0.258), 'MOs-lateral_ipsilesional': np.float64(0.348), 'MOs-medial_contralesional': np.float64(0.249), 'MOs-medial_ipsilesional': np.float64(0.302), 'RSP-anterior_contralesional': np.float64(0.308), 'RSP-anterior_ipsilesional': np.float64(0.313), 'RSP-posterior_contralesional': np.float64(0.246), 'RSP-posterior_ipsilesional': np.float64(0.235), 'SSp-bfd_contralesional': np.float64(0.265), 'SSp-bfd_ipsilesional': np.float64(0.269), 'SSp-ll_contralesional': np.float64(0.412), 'SSp-ll_ipsilesional': np.float64(0.395), 'SSp-nosemouth_contralesional': np.float64(0.264), 'SSp-nosemouth_ipsilesional': np.float64(0.327), 'SSp-tr_contralesional': np.float64(0.37), 'SSp-tr_ipsilesional': np.float64(0.378), 'SSp-ul_contralesional': np.float64(0.388), 'SSp-ul_ipsilesional': np.float64(0.372), 'VIS-medial_contralesional': np.float64(0.251), 'VIS-medial_ipsilesional': np.float64(0.244), 'VISa_contralesional': np.float64(0.338), 'VISa_ipsilesional': np.float64(0.342), 'VISp_contralesional': np.float64(0.158), 'VISp_ipsilesional': np.float64(0.153), 'VISrl_contralesional': np.float64(0.24), 'VISrl_ipsilesional': np.float64(0.227)}
full 8.724950313568115 8111
  phase        contrast  estimate      se       z       p  ci_low  ci_high                 roi    p_bh
3  late   Stroke - Sham   -0.1543  0.0829 -1.8612  0.0627 -0.3168   0.0082  MOp_contralesional  0.1368
4  late    Rehab - Sham    0.1921  0.0861  2.2307  0.0257  0.0233   0.3609  MOp_contralesional  0.0732
5  late  Rehab - Stroke    0.3464  0.0751  4.6131  0.0000  0.1992   0.4936  MOp_contralesional  0.0001
3  late   Stroke - Sham   -0.4408  0.1253 -3.5187  0.0004 -0.6864  -0.195
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev5.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
import warnings; warnings.filterwarnings('ignore')
from scipy.stats import spearmanr
pd.set_option('display.width',220); pd.set_option('display.max_columns',20)
st=pd.read_pickle('st.pkl'); gt=pd.read_pickle('gt.pkl')
rois=[c for c in gt.columns if 'lesional' in c]
# fig1i
feat=['rot_range','aperture','bend']
gr=S.subtract_pre_median(gt,feat)
sm=gr.groupby('sid')[feat].mean()
s2=S.subtract_pre_median(st,['reward_rate_a','reward_rate_b','performance','accuracy'])
d=s2.join(sm,on='sid')
for ph in ['early','late']:
    x=d[d.phase==ph]
    for rr in ['reward_rate_a','reward_rate_b']:
        print(ph,rr,len(x),[ (f, *np.round(spearmanr(x[f],x[rr],nan_policy='omit'),4)) for f in feat])
    # code variant: raw performance >5
    y=d.join(st.set_index('sid').performance.rename('perf_raw'),on='sid'); y=y[(y.phase==ph)&(y.perf_raw>5)]
    print(ph,'code var',len(y),[ (f, *np.round(spearmanr(y[f],y.perf_raw),4)) for f in feat])
# M6 with responses
g=S.subtract_pre_median(gt[gt.keep],rois)
resp=g.groupby('sid')[['MOp_contralesional','MOp_ipsilesional']].mean()
gr2=S.subtract_pre_median(gt,feat).groupby('sid')[feat].mean()
for beh,tab in [('raw',st),('rel',s2)]:
    dd=tab.join(resp,on='sid').join(gr2,on='sid')
    for ph in ['early','late']:
        x=dd[dd.phase==ph]
        for roi in ['MOp_contralesional','MOp_ipsilesional']:
            out=[(m,*np.round(spearmanr(x[roi],x[m],nan_policy='omit'),4)) for m in ['reward_rate_a','reward_rate_b','accuracy','bend']]
            print(beh,ph,roi,len(x),out)
# S1C/D
r=S.bonferroni_within_phase(S.lmm_contrasts(st,'support_rate',nested=False,interaction=False)); print('support rate'); print(r.round(4))
for y in ['sup_rot_range','sup_aperture','sup_bend']:
    r=S.bonferroni_within_phase(S.lmm_contrasts(gt,y)); print(y); print(r.round(4))
EOF
python dev5.py 2>&1 | grep -v "Warn\|return -self\|res = m.fit\|rslt = super"; date -u
```

```
early reward_rate_a 42 [('rot_range', np.float64(0.1931), np.float64(0.2205)), ('aperture', np.float64(-0.5469), np.float64(0.0002)), ('bend', np.float64(0.5699), np.float64(0.0001))]
early reward_rate_b 42 [('rot_range', np.float64(0.1931), np.float64(0.2205)), ('aperture', np.float64(-0.5469), np.float64(0.0002)), ('bend', np.float64(0.5699), np.float64(0.0001))]
early code var 39 [('rot_range', np.float64(0.4272), np.float64(0.0067)), ('aperture', np.float64(-0.4743), np.float64(0.0023)), ('bend', np.float64(0.4537), np.float64(0.0037))]
late reward_rate_a 60 [('rot_range', np.float64(0.3984), np.float64(0.0016)), ('aperture', np.float64(-0.1763), np.float64(0.1779)), ('bend', np.float64(0.0995), np.float64(0.4495))]
late reward_rate_b 60 [('rot_range', np.float64(0.3984), np.float64(0.0016)), ('aperture', np.float64(-0.1763), np.float64(0.1779)), ('bend', np.float64(0.0995), np.float64(0.4495))]
late code var 60 [('rot_range', np.float64(0.1065), np.float64(0.418)), ('aperture', np.float64(-0.3765), np.float64(0.003)), ('bend', np.float64(0.1815), np.float64(0.1652))]
raw early MOp_contralesional 42 [('reward_rate_a', np.float64(0.4291), np.float64(0.0051)), ('reward_rate_b', np.float64(0.4291), np.float64(0.0051)), ('accuracy', np.float64(0.1885), np.float64(0.2379)), ('bend', np.float64(0.0763), np.float64(0.6354))]
raw early MOp_ipsilesional 42 [('reward_rate_a', np.float64(0.4779), np.float64(0.0016)), ('reward_rate_b', np.float64(0.4779), np.float64(0.0016)), ('accuracy', np.float64(0.135), np.float64(0.4)), ('bend', np.float64(0.262), np.float64(0.0979))]
raw late MOp_contralesional 60 [('reward_rate_a', np.float64(0.4114), np.float64(0.0011)), ('reward_rate_b', np.float64(0.4114), np.float64(0.0011)), ('accuracy', np.float64(0.4118), np.float64(0.0011)), ('bend', np.float64(-0.4171), np.float64(0.0009))]
raw late MOp_ipsilesional 60 [('reward_rate_a', np.float64(0.3148), np.float64(0.0143)), ('reward_rate_b', np.float64(0.3148), np.float64(0.0143)), ('acc
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && cat > dev6.py <<'EOF'
import sys, time, pickle, numpy as np, pandas as pd
sys.path.insert(0,'entries/panzeri-2025')
import stroke as S
import warnings; warnings.filterwarnings('ignore')
from scipy.stats import spearmanr
st=pd.read_pickle('st.pkl'); gt=pd.read_pickle('gt.pkl')
s2=S.subtract_pre_median(st,['reward_rate_a','reward_rate_b','accuracy'])
for k in ['task_limb','support_limb','task_vars']:
    g=pd.read_pickle(f'g5_{k}.pkl'); resp=g.groupby('sid').MOp_contralesional.mean()
    for beh,tab in [('raw',st),('rel',s2)]:
        x=tab.join(resp,on='sid'); x=x[x.phase=='late']
        print(k,beh,len(x),[(m,*np.round(spearmanr(x.MOp_contralesional,x[m],nan_policy='omit'),4)) for m in ['reward_rate_a','accuracy']])
ss=pickle.load(open('sess_0.pkl','rb'))
wt=np.concatenate([s['win_task'] for s in ss]); ws=np.concatenate([s['win_support'] for s in ss])
print(wt.shape, len(gt))
rois=[c for c in gt.columns if 'lesional' in c]
for zn in [True,False]:
  for name,w in [('task',wt),('support',ws)]:
    t=time.time(); keep,dist=S.matched_mask(gt,w,znorm=zn)
    sub=gt[gt.keep&keep]; g=S.subtract_pre_median(sub,rois); post=g[g.phase!='pre']
    res=[]
    for roi in rois:
        c=S.lmm_contrasts(post.rename(columns={roi:'y'}),'y'); c['roi']=roi; res.append(c)
    res=pd.concat(res); res['p_bh']=S.bh(res.p.to_numpy())
    print(zn,name,time.time()-t,keep.sum(),(gt.keep&keep).sum(),len(post))
    print(res[(res.roi=='MOp_contralesional')&(res.phase=='late')].round(4).to_string())
EOF
python dev6.py 2>&1 | grep -v "Warn\|return -self\|res = m.fit\|rslt = super"; date -u
```

```
task_limb raw 60 [('reward_rate_a', np.float64(0.1305), np.float64(0.3202)), ('accuracy', np.float64(0.0875), np.float64(0.5062))]
task_limb rel 60 [('reward_rate_a', np.float64(0.0217), np.float64(0.8694)), ('accuracy', np.float64(0.1343), np.float64(0.3064))]
support_limb raw 60 [('reward_rate_a', np.float64(0.3244), np.float64(0.0115)), ('accuracy', np.float64(0.506), np.float64(0.0))]
support_limb rel 60 [('reward_rate_a', np.float64(0.397), np.float64(0.0017)), ('accuracy', np.float64(0.5425), np.float64(0.0))]
task_vars raw 60 [('reward_rate_a', np.float64(0.2672), np.float64(0.039)), ('accuracy', np.float64(0.2908), np.float64(0.0242))]
task_vars rel 60 [('reward_rate_a', np.float64(0.2215), np.float64(0.089)), ('accuracy', np.float64(0.2936), np.float64(0.0228))]
(14115, 5, 53) 14115
True task 7.144801616668701 5359 5268 2386
  phase        contrast  estimate      se       z       p  ci_low  ci_high                 roi    p_bh
3  late   Stroke - Sham   -0.2273  0.1036 -2.1933  0.0283 -0.4304  -0.0242  MOp_contralesional  0.0951
4  late    Rehab - Sham    0.1052  0.1079  0.9749  0.3296 -0.1063   0.3167  MOp_contralesional  0.4815
5  late  Rehab - Stroke    0.3325  0.0941  3.5344  0.0004  0.1481   0.5169  MOp_contralesional  0.0040
True support 8.239163875579834 5773 5663 2781
  phase        contrast  estimate      se       z       p  ci_low  ci_high                 roi    p_bh
3  late   Stroke - Sham   -0.1357  0.1128 -1.2023  0.2292 -0.3569   0.0855  MOp_contralesional  0.4279
4  late    Rehab - Sham    0.1831  0.1175  1.5585  0.1191 -0.0472   0.4134  MOp_contralesional  0.2695
5  late  Rehab - Stroke    0.3188  0.1025  3.1089  0.0019  0.1178   0.5198  MOp_contralesional  0.0175
False task 8.089049577713013 5775 5689 2802
  phase        contrast  estimate      se       z       p  ci_low  ci_high                 roi    p_bh
3  late   Stroke - Sham   -0.2168  0.1089 -1.9904  0.0465 -0.4302  -0.0033  MOp_contralesional  0.1422
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/panzeri-2025 && python - <<'EOF'
p='stroke.py'; s=open(p).read()
s=s.replace('''        for k, cols in [("task_limb", [sl["task_limb"]]), ("support_limb", [sl["support_limb"]]),
                        ("task_vars", [sl["cue"], sl["reward"]])]:
            for c in cols:
                parts[k][te] += X[te][:, c] @ B[c]''','''        for k, cols in PARTS.items():
            for c in cols:
                parts[k][te] += X[te][:, sl[c]] @ B[sl[c]]''')
s=s.replace('''    parts = {k: np.zeros_like(Y) for k in ["task_limb", "support_limb", "task_vars"]}''','''    parts = {k: np.zeros_like(Y) for k in PARTS}''')
s=s.replace('''N_FOLDS = 5
''','''N_FOLDS = 5
# partitioned predictions: "task variables" are cue plus reward (Figure 4 legend)
PARTS = {"task_limb": ["task_limb"], "support_limb": ["support_limb"], "cue": ["cue"],
         "reward": ["reward"], "task_vars": ["cue", "reward"]}
PREDICTIONS = ["full"] + list(PARTS)
''')
s+='''

def prediction_tables(sessions):
    """Fit M5 per session and return, per prediction, the grasp table of predicted responses
    (rows as in `grasp_table`), and a table of the alpha and cross-validated R2 per session.
    The full predictions are not kept, to save memory."""
    tabs, fits = {k: [] for k in PREDICTIONS}, []
    for sid, s in enumerate(sessions):
        r = ridge_cv(s)
        for k in PREDICTIONS:
            t = grasp_table([dict(s, pred=r[k])], "pred")
            t["sid"] = sid
            tabs[k].append(t)
        fits.append(dict(sid=sid, mouse=s["mouse"], group=s["group"], phase=s["phase"],
                         alpha=r["alpha"], r2w=r["r2w"], **dict(zip(s["rois"], r["r2"]))))
    return {k: pd.concat(v, ignore_index=True) for k, v in tabs.items()}, pd.DataFrame(fits)
'''
open(p,'w').write(s)
EOF
grep -n "task_vars\|PARTS" stroke.py; date -u
```

```
81:PARTS = {"task_limb": ["task_limb"], "support_limb": ["support_limb"], "cue": ["cue"],
82:         "reward": ["reward"], "task_vars": ["cue", "reward"]}
83:PREDICTIONS = ["full"] + list(PARTS)
400:    parts = {k: np.zeros_like(Y) for k in PARTS}
403:        for k, cols in PARTS.items():
Sun Dec 13 05:07:48 UTC 2026
```

**Agent calls Bash**

```bash
cd  && grep "^- id:" claims/panzeri-2025.yaml | awk '{print $3}' | tr '\n' ' '; grep -c "^- id:" claims/panzeri-2025.yaml; cat entries/fouke-2025/README.md | head -3; python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(nb['metadata']);print([c.get('metadata') for c in nb['cells']][:8])"; ls schemas; grep -n "python" entries/fouke-2025/entry.yaml
```

```
fig1d-lesion-size fig1f-early-reward-rate-drop fig1f-late-rehab-recovers fig1g-late-accuracy-rehab fig1h-rotation-rehab fig1h-aperture-deficit fig1h-finger-bend-deficit fig1i-early-feature-correlations fig1i-late-only-rotation figs1cd-support-limb-unchanged figs1ef-lesion-size-unrelated fig2d-ipsilesional-m1-early-decrease fig2d-ipsilesional-m1-late-decrease fig2d-contralesional-m1-late-rehab fig2e-rehab-sensorimotor-maps fig2f-contralesional-m1-reward-rate fig2f-contralesional-m1-finger-bend figs2ab-ipsilesional-m1-transient figs2c-lesion-volume-no-m1-effect figs3-matched-grasps fig3b-prestroke-model-contributions fig3d-unique-variance-localized figs4-full-model-contralesional-increase fig4a-task-limb-prediction-ipsilesional-reduced fig4a-task-limb-prediction-contralesional-unchanged fig4b-support-limb-prediction-contralesional fig4c-task-variables-not-significant fig4e-support-limb-prediction-correlations fig4d-task-limb-prediction-correlations fig4f-task-variable-prediction-correlations fig5b-transcallosal-fibers fig5c-transcallosal-outcome-correlation figs5-overall-density-unchanged fig5e-ipsilesional-ventral-sprouting fig5-contralesional-nuclei-not-increased fig5h-ipsilesional-mrn fig5o-ipsilesional-prnr fig5r-locomotion-nuclei fig5stu-ipsilesional-nuclei-outcome fig6bc-hemicord-no-difference fig6d-c2-stroke-sprouting fig6d-c8-rehab-sprouting fig6e-segment-sprouting-uncorrelated fig6gh-laminar-sprouting fig6i-no-boundary-sprouting 45
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
[{}, {}, {}, {'tags': ['sanity']}, {}, {'tags': ['sanity']}, {}, {'tags': ['sanity']}]
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > mknb.py <<'PYEOF'
import nbformat as nbf
cells=[]
def md(s, tags=None): 
    c=nbf.v4.new_markdown_cell(s.strip()); 
    if tags: c.metadata['tags']=tags
    cells.append(c)
def code(s, tags=None):
    c=nbf.v4.new_code_cell(s.strip())
    if tags: c.metadata['tags']=tags
    cells.append(c)

md(r'''
# Panzeri et al. (2025) on DANDI:001635

Paper: Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025),
"Contralesional activity reflects compensation, while brainstem detour pathways support skilled
motor recovery after stroke", bioRxiv, doi:10.1101/2025.11.24.690099. The claims file,
`claims/panzeri-2025.yaml`, was written from the bioRxiv preprint posted November 26, 2025, with
its supplement (Tables S1 and S2, Figures S1 to S5), and from the paper's code
(Wahl-lab/Panzeri_ContralesionalStroke at commit 1b59823).

Dataset: [DANDI:001635](https://dandiarchive.org/dandiset/001635/0.251111.1144), version
`0.251111.1144`, streamed from the archive. Why this version: the paper cites no version of the
dandiset, and `0.251111.1144` is the only published version (the draft has the same 163 assets
and size), so it is the most recent published one.

The dandiset holds the 163 imaging sessions of the 21 mice (one NWB file each): the trial table,
the segmented movements of both forelimbs, their DeepLabCut keypoints and features, and the
dF/F of 28 Allen ROIs, named ipsilesional and contralesional. It holds no MRI lesion volumes,
no tracing counts, and no pixel-wise or SVD imaging data.

| Claim | Tested here |
|---|---|
| fig1d-lesion-size, figs1ef-lesion-size-unrelated, figs2c-lesion-volume-no-m1-effect | Blocked: lesion volumes not in the dataset |
| fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab | Tested |
| fig1h-rotation-rehab, fig1h-aperture-deficit, fig1h-finger-bend-deficit | Tested |
| fig1i-early-feature-correlations, fig1i-late-only-rotation, figs1cd-support-limb-unchanged | Tested |
| fig2d-ipsilesional-m1-early-decrease, fig2d-ipsilesional-m1-late-decrease, fig2d-contralesional-m1-late-rehab, fig2e-rehab-sensorimotor-maps | Tested |
| fig2f-contralesional-m1-reward-rate, fig2f-contralesional-m1-finger-bend, figs2ab-ipsilesional-m1-transient, figs3-matched-grasps | Tested |
| fig3b-prestroke-model-contributions, figs4-full-model-contralesional-increase | Tested, ridge model on the ROI traces |
| fig3d-unique-variance-localized | Blocked: pixel maps and the auditory cortex not in the dataset |
| fig4a (two claims), fig4b, fig4c, fig4d, fig4e, fig4f | Tested, ridge model on the ROI traces |
| fig5b to fig6i (15 claims on tracing) | Blocked: tracing counts not in the dataset |
''')

code(r'''
import time, resource, warnings
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import matplotlib.pyplot as plt
import stroke as S

warnings.filterwarnings("ignore")      # statsmodels convergence chatter; convergence is reported
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)

t0 = time.time()
assets = S.list_assets()
sessions = S.load_all(assets, workers=8)
rois = sessions[0]["rois"]
print(f"{len(assets)} assets, {len(sessions)} sessions loaded in {time.time() - t0:.0f} s; "
      f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
''')

md('''
## Data check

Counts by group, mouse and phase; the units and ranges of every variable used; and the checks of
the description against the data.
''')
code(r'''
st = S.session_table(sessions)
print("mice per group:", st.groupby("group").mouse.nunique().to_dict())
print("sessions per phase:", st.phase.value_counts().to_dict(), "total", len(st))
print("sessions per post-stroke day:", st[st.phase != "pre"].day.value_counts().sort_index().to_dict())
print(st.pivot_table(index=["group", "mouse"], columns="phase", values="sid", aggfunc="count")
      .fillna(0).astype(int).T.to_string())
print("\ntrials per session:", st.n_trials.unique(), "; ROIs per session:",
      {len(s["rois"]) for s in sessions}, "; same ROI names in all:",
      all(s["rois"] == rois for s in sessions))
print("rewarded grasps equal successful trials in every session:",
      bool((st.n_rewarded == st.n_success).all()))
''', ['sanity'])
code(r'''
s0 = sessions[0]
print("dF/F unit:", {s["ophys_units"] for s in sessions})
print("feature units:", s0["TaskLimb_units"])
print("imaging rate (Hz): %.4f to %.4f; first frame time (s): %.3f to %.3f" % (
    min(s["ophys_rate"] for s in sessions), max(s["ophys_rate"] for s in sessions),
    min(s["ophys_t0"] for s in sessions), max(s["ophys_t0"] for s in sessions)))
print("feature rate (Hz): %.3f to %.3f" % (min(s["TaskLimb_rate"] for s in sessions),
                                          max(s["TaskLimb_rate"] for s in sessions)))
dff = np.concatenate([s["dff"][rois.index("MOp_ipsilesional")] for s in sessions])
print("dF/F of ipsilesional MOp over all sessions: 1st, 50th, 99th percentile %.4f, %.5f, %.4f"
      % tuple(np.nanpercentile(dff, [1, 50, 99])))
for limb in ["TaskLimb", "SupportLimb"]:
    lo = {k: min(s["feature_ranges"][limb][k][0] for s in sessions) for k in S.FEATURES}
    hi = {k: max(s["feature_ranges"][limb][k][1] for s in sessions) for k in S.FEATURES}
    print(limb, "feature ranges:", {k: (round(lo[k], 1), round(hi[k], 1)) for k in S.FEATURES})
print(st[["performance", "duration", "reward_rate_a", "reward_rate_b", "accuracy",
          "support_rate"]].describe().round(3).to_string())
''', ['sanity'])
md('''
The dF/F values are fractions (a median near 0 and a 99th percentile near 0.02), so they are
multiplied by 100 to give the paper's %. The angles are in degrees, as labelled. Reward rate
(a) and (b) are equal in every session, since rewarded grasps equal successful trials.

Duplicates: the first 2000 frames of every session's traces and the first 3000 samples of its
limb rotation are compared across sessions.
''')
code(r'''
import hashlib
h_dff = [hashlib.md5(s["dff"][:, :2000].tobytes()).hexdigest() for s in sessions]
h_beh = [hashlib.md5(s["win_task"].tobytes()).hexdigest() for s in sessions]
print("identical dF/F starts:", len(h_dff) - len(set(h_dff)),
      "; identical grasp feature windows:", len(h_beh) - len(set(h_beh)))
lens = pd.DataFrame([dict(mouse=s["mouse"], day=s["day"], n_frames=s["dff"].shape[1],
                          n_feat=s["TaskLimb_n"]) for s in sessions])
print("sessions sharing a mouse and a frame count:",
      int(lens.duplicated(["mouse", "n_frames"]).sum()))
''', ['sanity'])
md('''
Clocks. The imaging, the limb features, the movement epochs and the trial table are on one clock
if (1) the recordings end together, (2) reward follows the onset of the rewarded grasp by a short,
positive delay, and (3) the cortical response is locked to the grasp onsets: the mean dF/F of
ipsilesional MOp in the 1 s after the true onsets of pre-stroke rewarded grasps is compared with
that after the same onsets shifted by -4 to +4 s.
''')
code(r'''
end_img = np.array([s["ophys_t0"] + s["dff"].shape[1] / s["ophys_rate"] for s in sessions])
end_beh = np.array([s["TaskLimb_n"] / s["TaskLimb_rate"] for s in sessions])
end_tr = st.duration.to_numpy()
print("imaging end minus feature end (s): %.3f to %.3f" % ((end_img - end_beh).min(),
                                                          (end_img - end_beh).max()))
print("imaging end minus last trial end (s): %.3f to %.3f" % ((end_img - end_tr).min(),
                                                             (end_img - end_tr).max()))
lag = []
for s in sessions:
    ep = s["task_epochs"]
    on = np.sort(ep[ep.epoch_class == "rewarded"].start_time.to_numpy())
    rew = s["trials"].t_servo_out[s["trials"].successful].to_numpy()
    k = np.searchsorted(on, rew) - 1
    lag += list(rew[k >= 0] - on[k[k >= 0]])
lag = np.array(lag)
print("reward time minus the last rewarded-grasp onset before it (s): median %.3f, 5th %.3f, "
      "95th %.3f, n %d" % (np.median(lag), *np.percentile(lag, [5, 95]), len(lag)))
shifts = [-4, -2, -1, -0.5, 0, 0.5, 1, 2, 4]
mi = rois.index("MOp_ipsilesional")
out = {}
for sh in shifts:
    v = []
    for s in sessions:
        if s["phase"] != "pre":
            continue
        ep = s["task_epochs"]
        on = ep[ep.epoch_class == "rewarded"].start_time.to_numpy() + sh
        r, keep = S.responses(s, s["dff"][[mi]], on)
        v += list(r[keep, 0])
    out[sh] = np.mean(v)
print("mean 1-s response of ipsilesional MOp (%) by shift of the onsets (s):",
      {k: round(v, 3) for k, v in out.items()})
''', ['sanity'])
md('''
The recordings end within a frame of each other, reward follows the rewarded grasp onset by
a fraction of a second, and the response after the true onsets is larger than after onsets
shifted by a second or more, so the streams are consistent with one clock (the numbers above).
''')

md('''
### Findings about the data

Whole ROIs are NaN in some sessions, with no description saying why.
''')
code(r'''
for s in sessions:
    bad = [r for r, n in zip(s["rois"], np.isnan(s["dff"]).all(axis=1)) if n]
    if bad:
        print(s["mouse"], s["group"], s["phase"], "day", s["day"], bad)
''', ['finding-nan-rois'])
md('''
The session start time disagrees with the session date for five sessions of M042: three
sessions on different days carry start times on 2023-03-16, two on 2023-03-01.
''')
code(r'''
for s in sessions:
    if s["start_time"][:10] != s["date"]:
        print(s["path"], "| date in session_description:", s["date"], "| day", s["day"],
              "| session_start_time:", s["start_time"])
''', ['finding-session-start-time'])
md('''
The lesion volumes (MRI), the BDA tracing counts and the pixel-wise or SVD imaging data of the
paper are not in the files: each file holds only these groups.
''')
code(r'''
import h5py
f = S._open(assets[0]["asset_id"])
groups = []
f.visit(lambda n: groups.append(n) if isinstance(f[n], h5py.Group) and n.count("/") < 3 else None)
print(sorted(groups))
print("subject fields:", sorted(f["general/subject"].keys()))
f.close()
''', ['finding-missing-anatomy'])

# ---------- Figure 1
md('''
## Figure 1: behaviour

Session measures (M2) and the per-session model of M3: `y ~ group * phase + (1 | mouse)`,
pre-stroke sessions included, contrasts within phase, Bonferroni over the three contrasts of a
phase. The tests are z tests (see the helper); the intervals are unadjusted 95% intervals.
''')
code(r'''
def show(r, cols=("phase", "contrast", "estimate", "ci_low", "ci_high", "p")):
    extra = [c for c in ("p_bonf", "p_bh") if c in r]
    print(r[list(cols) + extra].round(4).to_string(index=False))

fig1 = {}
for y in ["reward_rate_a", "reward_rate_b", "accuracy"]:
    r = S.bonferroni_within_phase(S.lmm_contrasts(st, y, nested=False))
    fig1[y] = r
    print(f"\n{y}: n = {r.attrs['n']} sessions, converged {r.attrs['converged']}")
    show(r)
print("\nmeans by group and phase:")
print(st.groupby(["phase", "group"])[["reward_rate_a", "accuracy", "performance"]].mean()
      .round(4).to_string())
''')
md('''
### fig1f-early-reward-rate-drop

> In the early post-stroke phase both stroke groups had a comparable, significant drop in the
> rate of rewarded grasps relative to Sham (Stroke - Sham -0.070/s, Rehab - Sham -0.068/s), with
> no difference between them.
''')
code(r'''
for y in ["reward_rate_a", "reward_rate_b"]:
    r = fig1[y].set_index(["phase", "contrast"])
    e = r.loc["early"]
    exp = {"Stroke - Sham": (-0.070, 0.024), "Rehab - Sham": (-0.068, 0.025),
           "Rehab - Stroke": (0.002, 0.021)}
    for c, (v, tol) in exp.items():
        print(y, c, "estimate %.4f, Bonferroni p %.2g, within tolerance %s"
              % (e.loc[c, "estimate"], e.loc[c, "p_bonf"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig1f-early-reward-rate-drop'])
md('''
**Result: reproduced.** Under both readings (equal here), Stroke - Sham is -0.070/s and Rehab -
Sham -0.069/s, both with Bonferroni p below 0.001, and Rehab - Stroke is 0.002/s with p = 1;
all three are within tolerance.
''')
md('''
### fig1f-late-rehab-recovers

> In the late post-stroke phase only the Rehab group recovered its reward rate to Sham levels;
> Stroke stayed below Sham (-0.038/s) and Rehab was above Stroke (0.031/s).
''')
code(r'''
for y in ["reward_rate_a", "reward_rate_b"]:
    e = fig1[y].set_index(["phase", "contrast"]).loc["late"]
    exp = {"Stroke - Sham": (-0.038, 0.022), "Rehab - Sham": (-0.007, 0.023),
           "Rehab - Stroke": (0.031, 0.019)}
    for c, (v, tol) in exp.items():
        print(y, c, "estimate %.4f, Bonferroni p %.2g, within tolerance %s"
              % (e.loc[c, "estimate"], e.loc[c, "p_bonf"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig1f-late-rehab-recovers'])
md('''
**Result: reproduced.** Late, Stroke - Sham is -0.038/s (Bonferroni p below 0.001), Rehab - Sham
-0.007/s (p = 1) and Rehab - Stroke 0.031/s (p below 0.001), all within tolerance. Table S1's
p < 0.001 for the late Sham against Rehab contrast is not supported; the main text's p = 1 is.
''')
md('''
### fig1g-late-accuracy-rehab

> In the late post-stroke phase Rehab mice grasped more accurately than both Sham (9.85%) and
> Stroke (11.5%) mice.
''')
code(r'''
e = fig1["accuracy"].set_index(["phase", "contrast"]).loc["late"]
for c, (v, tol) in {"Rehab - Sham": (9.85, 6.55), "Rehab - Stroke": (11.5, 5.8)}.items():
    print(c, "estimate %.2f, Bonferroni p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bonf"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig1g-late-accuracy-rehab'])
md('''
**Result: reproduced.** Late, Rehab - Sham accuracy is 9.85% (Bonferroni p 0.0005) and Rehab -
Stroke 11.5% (p below 0.001), both within tolerance.
''')

md('''
### Grasp features (Figure 1H)

Per rewarded grasp (M1), the per-grasp model of M3: `y ~ group * phase + (1 | mouse / day)`,
pre-stroke grasps included, Bonferroni within phase.
''')
code(r'''
gt = S.grasp_table(sessions)
print("rewarded grasps:", len(gt), "; by phase:", gt.phase.value_counts().to_dict(),
      "; by group:", gt.group.value_counts().to_dict())
print("grasps with a missing feature:", int(gt[["rot_range", "aperture", "bend"]].isna().any(axis=1).sum()))
print(gt[["rot_range", "aperture", "bend"]].describe().round(2).to_string())
feat = {}
for y in ["rot_range", "aperture", "bend"]:
    r = S.bonferroni_within_phase(S.lmm_contrasts(gt, y, nested=True))
    feat[y] = r
    print(f"\n{y}: n = {r.attrs['n']} grasps, converged {r.attrs['converged']}")
    show(r)
''')
md('''
### fig1h-rotation-rehab

> Training had a positive effect only on proximally driven limb rotation, with a larger rotation
> range in Rehab than in Sham mice (11.9 degrees) in the late phase.
''')
code(r'''
e = feat["rot_range"].set_index(["phase", "contrast"]).loc[("late", "Rehab - Sham")]
print("late Rehab - Sham rotation range %.2f deg, Bonferroni p %.3g, within 11.9 +- 9.1: %s"
      % (e.estimate, e.p_bonf, abs(e.estimate - 11.9) <= 9.1))
''', ['claim:fig1h-rotation-rehab'])
md('''
**Result: reproduced.** The late Rehab - Sham rotation range is 11.8 degrees with Bonferroni p
0.005 (paper 11.9, p = 0.004).
''')
md('''
### fig1h-aperture-deficit

> A chronic distal deficit in hand aperture persisted in both stroke groups late after stroke
> (Stroke - Sham 7.27 degrees, Rehab - Sham 9.20 degrees).
''')
code(r'''
e = feat["aperture"].set_index(["phase", "contrast"]).loc["late"]
for c, (v, tol) in {"Stroke - Sham": (7.27, 4.95), "Rehab - Sham": (9.20, 5.2)}.items():
    print(c, "estimate %.2f, Bonferroni p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bonf"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig1h-aperture-deficit'])
md('''
**Result: reproduced.** Late, Stroke - Sham aperture is 7.23 degrees (Bonferroni p 0.001) and
Rehab - Sham 9.11 degrees (p below 0.001), both within tolerance.
''')
md('''
### fig1h-finger-bend-deficit

> Finger bending was decreased late after stroke (Stroke - Sham -5.97 degrees, and a second
> contrast of -9.26 degrees that the text labels Rehab - Stroke).
''')
code(r'''
e = feat["bend"].set_index(["phase", "contrast"]).loc["late"]
for c, (v, tol) in {"Stroke - Sham": (-5.97, 5.83), "Rehab - Stroke": (-9.26, 6.07),
                    "Rehab - Sham": (-9.26, 6.07)}.items():
    print(c, "estimate %.2f, Bonferroni p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bonf"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig1h-finger-bend-deficit'])
md('''
**Result: reproduced, under reading (b).** Late, Stroke - Sham finger bend is -5.98 degrees
(Bonferroni p 0.04). The second contrast holds as Rehab - Sham, -9.33 degrees (p below 0.001),
reading (b); as Rehab - Stroke, reading (a), it is -3.34 degrees and not significant.
''')

md('''
### fig1i-early-feature-correlations

> In the early phase, changes in rotation range, hand aperture and finger bend relative to
> pre-stroke each correlated with the rate of rewarded trials (Spearman r = 0.47, -0.47 and 0.50).

Per session, the mean over rewarded grasps of each feature minus the mouse's median pre-stroke
grasp value, against the session's reward rate minus the mouse's pre-stroke median (Figure 1I
legend). The code's variant, raw task performance in sessions above 5%, is shown and does not
decide.
''')
code(r'''
fe = ["rot_range", "aperture", "bend"]
gsess = S.subtract_pre_median(gt, fe).groupby("sid")[fe].mean()
st_rel = S.subtract_pre_median(st, ["reward_rate_a", "reward_rate_b", "performance", "accuracy"])
d1i = st_rel.join(gsess, on="sid").join(st.set_index("sid").performance.rename("perf_raw"), on="sid")
fig1i = {}
for ph in ["early", "late"]:
    x = d1i[d1i.phase == ph]
    for rr in ["reward_rate_a", "reward_rate_b"]:
        for f_ in fe:
            r, p = spearmanr(x[f_], x[rr], nan_policy="omit")
            fig1i[(ph, rr, f_)] = (r, p)
            print(f"{ph} {rr} {f_}: r = {r:.3f}, p = {p:.2g}, n = {x[f_].notna().sum()} sessions")
    y = x[x.perf_raw > 5]
    for f_ in fe:
        r, p = spearmanr(y[f_], y.perf_raw)
        print(f"{ph} code variant (raw performance > 5%) {f_}: r = {r:.3f}, p = {p:.2g}, n = {len(y)}")
print("sessions by group, early and late:",
      d1i[d1i.phase != "pre"].groupby(["phase", "group"]).size().to_dict())
''', ['claim:fig1i-early-feature-correlations'])
code(r'''
for f_, (v, tol) in {"rot_range": (0.47, 0.047), "aperture": (-0.47, 0.047), "bend": (0.50, 0.05)}.items():
    r, p = fig1i[("early", "reward_rate_a", f_)]
    print(f"early {f_}: sign {'ok' if np.sign(r) == np.sign(v) else 'wrong'}, p < 0.05 {p < 0.05}, "
          f"within tolerance {abs(r - v) <= tol}")
''', ['claim:fig1i-early-feature-correlations'])
md('''
**Result: partially reproduced.** Early, hand aperture (r = -0.55, p 0.0002) and finger bend
(r = 0.57, p 0.0001) correlate with the reward rate change with the reported signs, but both r
are out of tolerance, and rotation range does not correlate (r = 0.19, p 0.22). The two M2
readings are equal. The code's variant (raw performance) gives r = 0.43, -0.47 and 0.45, all
significant, but does not decide.
''')
md('''
### fig1i-late-only-rotation

> In the late phase only limb rotation range correlated with task performance (Spearman r =
> 0.40), suggesting mice performed the task despite chronic distal impairment.
''')
code(r'''
for f_ in fe:
    r, p = fig1i[("late", "reward_rate_a", f_)]
    print(f"late {f_}: r = {r:.3f}, p = {p:.2g}")
r, p = fig1i[("late", "reward_rate_a", "rot_range")]
print("rotation within 0.40 +- 0.04:", abs(r - 0.40) <= 0.04)
''', ['claim:fig1i-late-only-rotation'])
md('''
**Result: reproduced.** Late, rotation range correlates with the reward rate change (r = 0.40,
p 0.002), and neither aperture (r = -0.18, p 0.18) nor finger bend (r = 0.10, p 0.45) does.
''')

md('''
### figs1cd-support-limb-unchanged

> Support-limb fine motor features and movement rates showed no major changes across Sham,
> Stroke and Rehab over the experiment.

Movement rate as `y ~ phase + group + (1 | mouse)` (the Figure S1C cell of the code, no
interaction, so its contrasts are the same in every phase); support-limb features over each
rewarded task-limb grasp with the per-grasp model of M3.
''')
code(r'''
r = S.bonferroni_within_phase(S.lmm_contrasts(st, "support_rate", nested=False, interaction=False))
print("support-limb movement rate (/s): n =", r.attrs["n"]); show(r)
s1 = {"support_rate": r}
for y in ["sup_rot_range", "sup_aperture", "sup_bend"]:
    r = S.bonferroni_within_phase(S.lmm_contrasts(gt, y, nested=True))
    s1[y] = r
    print(f"\n{y}: n = {r.attrs['n']} grasps"); show(r)
sig = {k: int((v.p_bonf < 0.05).sum()) for k, v in s1.items()}
print("\nsignificant post-stroke contrasts:", sig)
''', ['claim:figs1cd-support-limb-unchanged'])
md('''
**Result: reproduced.** No post-stroke group contrast is significant for support-limb movement
rate, rotation range or hand aperture (all Bonferroni p at least 0.58). Finger bend has two
significant late contrasts, Stroke - Sham -11.2 degrees (p 0.006) and Rehab - Sham -9.1 degrees
(p 0.047), the two that Table S1 lists, with the same p-values.
''')

# ---------- Figure 2
md('''
## Figure 2: widefield responses

Responses as M4: mean of 20 frames from the onset frame of each rewarded grasp, in %, grasps
with a full -5 to +5 s window, minus the mouse's median pre-stroke response in the ROI. Per ROI,
`y ~ group * phase + (1 | mouse / day)` on early and late grasps, unadjusted contrasts, and
Benjamini-Hochberg over the 28 ROIs, 3 contrasts and 2 phases (168 tests).
''')
code(r'''
def roi_models(g, rois):
    g = S.subtract_pre_median(g, rois)
    post = g[g.phase != "pre"]
    res = []
    for roi in rois:
        c = S.lmm_contrasts(post.rename(columns={roi: "y"}), "y", nested=True)
        c["roi"], c["converged"], c["n"] = roi, c.attrs["converged"], c.attrs["n"]
        res.append(c)
    res = pd.concat(res, ignore_index=True)
    res["p_bh"] = S.bh(res.p.to_numpy())
    return res, g

gk = gt[gt.keep]
print("rewarded grasps with a full window:", len(gk), "of", len(gt), "; early and late:",
      int((gk.phase != "pre").sum()))
m4, g4 = roi_models(gk, rois)
print("models converged:", int(m4.drop_duplicates("roi").converged.sum()), "of", len(rois))
print("grasps per ROI model:", m4.n.min(), "to", m4.n.max())
show(m4[m4.roi.str.startswith("MOp")], ("roi", "phase", "contrast", "estimate", "ci_low", "ci_high", "p"))
''')
md('''
### fig2d-ipsilesional-m1-early-decrease

> In the early post-stroke phase, responses of ipsilesional M1 during rewarded grasps were lower
> than in Sham in both stroke groups (Stroke - Sham -0.611%, Rehab - Sham -0.732%).
''')
code(r'''
e = m4.set_index(["roi", "phase", "contrast"]).loc[("MOp_ipsilesional", "early")]
for c, (v, tol) in {"Stroke - Sham": (-0.611, 0.275), "Rehab - Sham": (-0.732, 0.288)}.items():
    print(c, "estimate %.3f, BH p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bh"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig2d-ipsilesional-m1-early-decrease'])
md('''
**Result: reproduced.** Early, ipsilesional MOp responses are lower than Sham by 0.612% in Stroke
and 0.733% in Rehab mice, both with BH p below 0.001 and within tolerance.
''')
md('''
### fig2d-ipsilesional-m1-late-decrease

> Ipsilesional M1 responses stayed lower in the late phase (Stroke - Sham -0.484%, and a second
> contrast of -0.441% that the text labels Rehab - Stroke).
''')
code(r'''
e = m4.set_index(["roi", "phase", "contrast"]).loc[("MOp_ipsilesional", "late")]
for c, (v, tol) in {"Stroke - Sham": (-0.484, 0.268), "Rehab - Stroke": (-0.441, 0.281),
                    "Rehab - Sham": (-0.441, 0.281)}.items():
    print(c, "estimate %.3f, BH p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bh"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig2d-ipsilesional-m1-late-decrease'])
md('''
**Result: reproduced, under reading (b).** Late, Stroke - Sham is -0.484% (BH p 0.004, paper
0.004), and Rehab - Sham -0.439% (BH p 0.013, the p Table S1 gives); as Rehab - Stroke, reading
(a), the contrast is 0.045% and not significant.
''')
md('''
### fig2d-contralesional-m1-late-rehab

> Late after stroke contralesional M1 responses increased, significantly only in Rehab mice
> (Rehab - Stroke 0.360%).
''')
code(r'''
e = m4.set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late")]
print(e[["estimate", "ci_low", "ci_high", "p", "p_bh"]].round(4).to_string())
print("Rehab - Stroke within 0.360 +- 0.165:", abs(e.loc["Rehab - Stroke", "estimate"] - 0.360) <= 0.165)
''', ['claim:fig2d-contralesional-m1-late-rehab'])
md('''
**Result: reproduced.** Late, the contralesional MOp contrast Rehab - Stroke is 0.360% (BH p
below 0.001), and Stroke - Sham (-0.16%, BH p 0.17) is not significant.
''')
md('''
### fig2e-rehab-sensorimotor-maps

> Rehab mice had enhanced responses in all contralesional sensorimotor and premotor areas
> compared with Sham or Stroke mice, particularly in the late phase.
''')
code(r'''
eight = ["MOp", "MOs-lateral", "MOs-medial", "SSp-ll", "SSp-ul", "SSp-nosemouth", "SSp-bfd", "SSp-tr"]
x = m4.set_index(["roi", "phase", "contrast"])
rows = []
for a in eight:
    for c in ["Rehab - Stroke", "Rehab - Sham"]:
        for ph in ["early", "late"]:
            e = x.loc[(f"{a}_contralesional", ph, c)]
            rows.append(dict(roi=a, contrast=c, phase=ph, estimate=e.estimate, p_bh=e.p_bh))
t2e = pd.DataFrame(rows)
print(t2e.pivot_table(index="roi", columns=["contrast", "phase"], values=["estimate", "p_bh"])
      .round(4).to_string())
late = t2e[(t2e.contrast == "Rehab - Stroke") & (t2e.phase == "late")]
n_ok = int(((late.estimate > 0) & (late.p_bh < 0.05)).sum())
print("late Rehab - Stroke positive at BH p < 0.05 in", n_ok, "of 8 contralesional ROIs")
print("late Rehab - Sham positive at BH p < 0.05 in",
      int(((t2e.contrast == "Rehab - Sham") & (t2e.phase == "late") & (t2e.estimate > 0) & (t2e.p_bh < 0.05)).sum()), "of 8")
''', ['claim:fig2e-rehab-sensorimotor-maps'])
code(r'''
fig, axes = plt.subplots(1, 2, figsize=(10, 6), sharey=True)
for ax, c in zip(axes, ["Rehab - Sham", "Rehab - Stroke"]):
    v = x.xs(("late", c), level=("phase", "contrast")).estimate.reindex(rois)
    ax.barh(range(len(rois)), v, color=["C0" if "contra" in r else "C1" for r in rois])
    ax.set_yticks(range(len(rois)), rois, fontsize=7)
    ax.set_title(f"late, {c}")
    ax.set_xlabel("response difference (% dF/F)")
plt.tight_layout(); plt.show()
v = x.xs("late", level="phase").estimate
print("plotted range: %.3f to %.3f %%; all points within the axes" % (v.min(), v.max()))
''', ['claim:fig2e-rehab-sensorimotor-maps'])
md('''
**Result: reproduced.** The late Rehab - Stroke contrast is positive with BH p < 0.05 in all
eight contralesional sensorimotor and premotor ROIs (the criterion asks for six). Against Sham,
the late Rehab contrasts are positive and significant in fewer ROIs (count above).
''')

md('''
### Session responses and behaviour (M6)

Per session, the mean over its rewarded grasps of the M4 response, against the session's
behaviour, raw (reading a) or minus the mouse's pre-stroke median (reading b), Spearman,
groups pooled, early and late separately.
''')
code(r'''
def m6_table(g, roi):
    resp = g.groupby("sid")[roi].mean().rename("resp")
    bend = S.subtract_pre_median(gt, ["bend"]).groupby("sid").bend.mean()
    out = []
    for beh, tab in [("raw", st), ("rel", st_rel)]:
        d = tab.join(resp, on="sid").join(bend, on="sid")
        for ph in ["early", "late"]:
            z = d[d.phase == ph]
            for m in ["reward_rate_a", "reward_rate_b", "accuracy", "bend"]:
                r, p = spearmanr(z.resp, z[m], nan_policy="omit")
                n = int((z.resp.notna() & z[m].notna()).sum())
                out.append(dict(behaviour=beh, phase=ph, measure=m, r=r, p=p, n=n))
    return pd.DataFrame(out)

m6c = m6_table(g4, "MOp_contralesional")
m6i = m6_table(g4, "MOp_ipsilesional")
print("contralesional MOp"); print(m6c.round(4).to_string(index=False))
''')
md('''
### fig2f-contralesional-m1-reward-rate

> Contralesional M1 activity changes correlated positively with the rate of rewarded grasps
> early (Spearman r = 0.341) and late (r = 0.374) after stroke.
''')
code(r'''
z = m6c[m6c.measure.isin(["reward_rate_a", "reward_rate_b"])].copy()
z["within"] = [abs(r - (0.341 if ph == "early" else 0.374)) <= (0.034 if ph == "early" else 0.037)
               for r, ph in zip(z.r, z.phase)]
print(z.round(4).to_string(index=False))
''', ['claim:fig2f-contralesional-m1-reward-rate'])
md('''
**Result: reproduced, under M6 reading (b).** With behaviour relative to pre-stroke, the
correlation is r = 0.334 early (p 0.03) and r = 0.372 late (p 0.004), both within tolerance. With
raw behaviour, reading (a), it is 0.43 and 0.41, significant but out of tolerance.
''')
md('''
### fig2f-contralesional-m1-finger-bend

> Contralesional M1 activity changes correlated negatively with finger bending in the late
> phase (Spearman r = -0.418).
''')
code(r'''
z = m6c[(m6c.measure == "bend") & (m6c.behaviour == "raw")]
print(z.round(4).to_string(index=False))
r = z[z.phase == "late"].r.iloc[0]
print("late within -0.418 +- 0.042:", abs(r + 0.418) <= 0.042)
''', ['claim:fig2f-contralesional-m1-finger-bend'])
md('''
**Result: reproduced.** Late, contralesional MOp responses correlate with finger bend relative to
pre-stroke at r = -0.417 (p 0.001).
''')
md('''
### figs2ab-ipsilesional-m1-transient

> Ipsilesional M1 activity was only transiently correlated with the success rate of rewarded
> grasps and was not related to fine motor features.
''')
code(r'''
print("ipsilesional MOp"); print(m6i.round(4).to_string(index=False))
for beh in ["raw", "rel"]:
    z = m6i[(m6i.behaviour == beh) & (m6i.measure == "reward_rate_a")]
    k = int(((z.p < 0.05) & (z.r > 0)).sum())
    print(f"{beh}: reward-rate correlation positive and significant in {k} of 2 phases")
zb = m6i[(m6i.behaviour == "raw") & (m6i.measure == "bend")]
print("finger bend p in both phases >= 0.05:", bool((zb.p >= 0.05).all()))
''', ['claim:figs2ab-ipsilesional-m1-transient'])
md('''
**Result: reproduced, under M6 reading (b).** With behaviour relative to pre-stroke, the
ipsilesional MOp response correlates with reward rate early (r = 0.41, p 0.008) and not late
(r = 0.14, p 0.29); finger bend is not related in either phase (p 0.10 and 0.89). With raw
behaviour, reading (a), it correlates in both phases.
''')

md('''
### figs3-matched-grasps

> The late contralesional activity increase in Rehab mice remained when only grasps similar to
> the pre-stroke template, or only grasps with similar support-limb movements, were included.

Matched grasps as the Methods give them (see the helper). The scaling of the five features before
the shape-based distance is not given: reading (a) z-normalizes each feature series (k-Shape,
which the paper cites), reading (b) uses raw values. The code's keypoint variant is not run, as
the claims file's main method is the five features. The M4 model on each subset, BH over its
168 tests.
''')
code(r'''
win_t = np.concatenate([s["win_task"] for s in sessions])
win_s = np.concatenate([s["win_support"] for s in sessions])
assert len(win_t) == len(gt)
s3 = []
for zn in [True, False]:
    for name, w in [("task limb", win_t), ("support limb", win_s)]:
        keep, dist = S.matched_mask(gt, w, znorm=zn)
        sub = gt[gt.keep & keep]
        res, _ = roi_models(sub, rois)
        e = res.set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late", "Rehab - Stroke")]
        s3.append(dict(reading="a (z-normalized)" if zn else "b (raw)", subset=name,
                       kept=int(keep.sum()), kept_full_window=len(sub),
                       kept_post=int((sub.phase != "pre").sum()),
                       estimate=e.estimate, p=e.p, p_bh=e.p_bh))
print(pd.DataFrame(s3).round(4).to_string(index=False))
print("paper: 6073 and 6411 grasps kept; Table S1 p = 0.001 and 0.005")
''', ['claim:figs3-matched-grasps'])
md('''
**Result: reproduced.** In both subsets and under both scalings, contralesional MOp has a positive
late Rehab - Stroke contrast (0.30 to 0.34%) with BH p at most 0.018. The kept-grasp counts
(table above) differ from the paper's 6073 and 6411.
''')

# ---------- ridge
md('''
## Figures 3, 4 and S4: ridge model

The model of M5 is fit per session with the 28 ROI traces as the target, in place of the 100 SVD
components, which the dataset does not hold. A ridge fit is linear in its target, so with one
penalty per session a fit to the components projected onto an ROI and a fit to the ROI trace
differ only through the penalty chosen and through the ROI averaging of the pixels; the penalty
here is chosen on the 28 ROIs. Predicted responses are then treated as in M4.
''')
code(r'''
t1 = time.time()
pred, fits = S.prediction_tables(sessions)
print(f"ridge models of {len(fits)} sessions in {time.time() - t1:.0f} s; peak memory "
      f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
print("alpha: median %.2f, range %.3g to %.3g; alphas at the edge of the grid: %d"
      % (fits.alpha.median(), fits.alpha.min(), fits.alpha.max(),
         int(fits.alpha.isin([S.ALPHAS[0], S.ALPHAS[-1]]).sum())))
print("variance-weighted cross-validated R2: median %.3f, range %.3f to %.3f"
      % (fits.r2w.median(), fits.r2w.min(), fits.r2w.max()))
''')
md('''
### fig3b-prestroke-model-contributions

> Before stroke the ridge model predicted grasp-aligned activity in both hemispheres; task-limb
> movements dominated ipsilesional M1, while both task- and support-limb movements contributed
> substantially to contralesional M1.
''')
code(r'''
pre_r2 = fits[fits.phase == "pre"]
for roi in ["MOp_ipsilesional", "MOp_contralesional"]:
    print(f"{roi}: cross-validated R2 of the full model over {len(pre_r2)} pre-stroke sessions, "
          f"mean {pre_r2[roi].mean():.3f} +- {pre_r2[roi].std():.3f}")
contrib = {}
for k in ["task_limb", "support_limb", "cue", "reward"]:
    t = pred[k]
    t = t[t.keep & (t.phase == "pre")]
    contrib[k] = t[["MOp_ipsilesional", "MOp_contralesional"]].mean()
contrib = pd.DataFrame(contrib)
print("pre-stroke rewarded grasps:", len(t), "; mean 1-s contribution (% dF/F):")
print(contrib.round(4).to_string())
ci, cc = contrib.loc["MOp_ipsilesional"], contrib.loc["MOp_contralesional"]
print("(a) task limb largest in ipsilesional MOp:", ci.idxmax() == "task_limb")
print("(b) contralesional support limb positive and >= 1/3 of task limb: %s (ratio %.2f)"
      % (cc.support_limb > 0 and cc.support_limb >= cc.task_limb / 3, cc.support_limb / cc.task_limb))
print("by group, contralesional support / task limb ratio:",
      {g: round(pred["support_limb"].query("keep and phase == 'pre' and group == @g").MOp_contralesional.mean()
                / pred["task_limb"].query("keep and phase == 'pre' and group == @g").MOp_contralesional.mean(), 2)
       for g in S.GROUPS})
''', ['claim:fig3b-prestroke-model-contributions'])
md('''
**Result: reproduced.** Over 5772 pre-stroke rewarded grasps (the paper's count), the task limb
is the largest of the four contributions in ipsilesional MOp, and in contralesional MOp the
support-limb contribution is positive and more than a third of the task-limb one; the full
model's cross-validated R2 is above zero in both ROIs (numbers above).
''')
code(r'''
m5 = {}
for k in ["full", "task_limb", "support_limb", "task_vars"]:
    m5[k], _ = roi_models(pred[k][pred[k].keep], rois)
    print(k, ": models converged", int(m5[k].drop_duplicates("roi").converged.sum()), "of", len(rois))
    show(m5[k][m5[k].roi.str.startswith("MOp") & (m5[k].phase == "late")],
         ("roi", "phase", "contrast", "estimate", "ci_low", "ci_high", "p"))
''')
md('''
### figs4-full-model-contralesional-increase

> The full ridge model predictions reproduce the late increase of contralesional activity in
> Rehab mice.
''')
code(r'''
e = m5["full"].set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late", "Rehab - Stroke")]
print("full-model prediction, contralesional MOp, late Rehab - Stroke: %.3f%%, BH p %.2g" % (e.estimate, e.p_bh))
''', ['claim:figs4-full-model-contralesional-increase'])
md('''
**Result: reproduced.** On the full-model predictions, the late Rehab - Stroke contrast of
contralesional MOp is 0.35% with BH p below 0.001.
''')
md('''
### fig4a-task-limb-prediction-ipsilesional-reduced

> Activity predicted by task-limb movements in ipsilesional M1 was reduced late after stroke in
> both stroke groups (Stroke - Sham -0.139%, Rehab - Sham -0.145%).
''')
code(r'''
e = m5["task_limb"].set_index(["roi", "phase", "contrast"]).loc[("MOp_ipsilesional", "late")]
for c, (v, tol) in {"Stroke - Sham": (-0.139, 0.098), "Rehab - Sham": (-0.145, 0.102)}.items():
    print(c, "estimate %.3f, BH p %.2g, within tolerance %s"
          % (e.loc[c, "estimate"], e.loc[c, "p_bh"], abs(e.loc[c, "estimate"] - v) <= tol))
''', ['claim:fig4a-task-limb-prediction-ipsilesional-reduced'])
md('''
**Result: reproduced.** The task-limb prediction of ipsilesional MOp is lower late in Stroke
(-0.21%) and Rehab (-0.22%) than in Sham, both with BH p below 0.005 and within tolerance
(paper -0.139% and -0.145%, p = 0.049).
''')
md('''
### fig4a-task-limb-prediction-contralesional-unchanged

> Activity predicted by task-limb movements was not significantly increased in contralesional M1
> late after stroke.
''')
code(r'''
e = m5["task_limb"].set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late")]
print(e[["estimate", "ci_low", "ci_high", "p", "p_bh"]].round(4).to_string())
print("any late contrast significant:", bool((e.p_bh < 0.05).any()))
''', ['claim:fig4a-task-limb-prediction-contralesional-unchanged'])
md('''
**Result: reproduced.** No late contrast of the task-limb prediction in contralesional MOp is
significant (estimates -0.03 to 0.01%, BH p 0.99).
''')
md('''
### fig4b-support-limb-prediction-contralesional

> The late increase in contralesional M1 activity, especially in Rehab mice, was explained mainly
> by support-limb movements (a contrast of 0.075% that the text labels Rehab - Sham).
''')
code(r'''
e = m5["support_limb"].set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late")]
print(e[["estimate", "ci_low", "ci_high", "p", "p_bh"]].round(4).to_string())
for c in ["Rehab - Sham", "Rehab - Stroke"]:
    print(c, "within 0.075 +- 0.041:", abs(e.loc[c, "estimate"] - 0.075) <= 0.041)
''', ['claim:fig4b-support-limb-prediction-contralesional'])
md('''
**Result: reproduced, under reading (a).** The late support-limb prediction of contralesional MOp
is 0.079% higher in Rehab than in Sham mice (BH p 0.03), within tolerance. Rehab - Stroke,
reading (b), is 0.099% (BH p 0.005), also within tolerance.
''')
md('''
### fig4c-task-variables-not-significant

> Activity predicted by task variables (cue and reward) in contralesional M1 increased late in
> Rehab mice, but not significantly (Rehab - Stroke 0.196%, p = 0.072).
''')
code(r'''
e = m5["task_vars"].set_index(["roi", "phase", "contrast"]).loc[("MOp_contralesional", "late", "Rehab - Stroke")]
print("late Rehab - Stroke: %.3f%% [%.3f, %.3f], p %.3g, BH p %.3g; within 0.196 +- 0.129: %s"
      % (e.estimate, e.ci_low, e.ci_high, e.p, e.p_bh, abs(e.estimate - 0.196) <= 0.129))
''', ['claim:fig4c-task-variables-not-significant'])
md('''
**Result: not reproduced.** The late Rehab - Stroke contrast of the cue plus reward prediction in
contralesional MOp is 0.26%, within tolerance, but significant after BH correction (p 0.03,
paper 0.072). The fit here is to ROI traces, not SVD components.
''')

md('''
### Predicted responses and behaviour (Figure 4D to F)

M6 on the predicted responses of contralesional MOp, late sessions, under both M6 readings
(reward rate readings a and b of M2 are equal here).
''')
code(r'''
m4def = {}
for k in ["support_limb", "task_limb", "task_vars"]:
    g = S.subtract_pre_median(pred[k][pred[k].keep], rois)
    resp = g.groupby("sid").MOp_contralesional.mean().rename("resp")
    rows = []
    for beh, tab in [("raw", st), ("rel", st_rel)]:
        d = tab.join(resp, on="sid")
        z = d[d.phase == "late"]
        for m in ["reward_rate_a", "accuracy"]:
            r, p = spearmanr(z.resp, z[m], nan_policy="omit")
            rows.append(dict(prediction=k, behaviour=beh, measure=m, r=r, p=p,
                             n=int((z.resp.notna() & z[m].notna()).sum())))
    m4def[k] = pd.DataFrame(rows)
    print(m4def[k].round(4).to_string(index=False))
''')
md('''
### fig4e-support-limb-prediction-correlations

> Support-limb-driven contralesional activity correlated with late reward rate (Spearman r =
> 0.360) and late accuracy (r = 0.561) across all groups.
''')
code(r'''
z = m4def["support_limb"].copy()
z["within"] = [abs(r - (0.360 if m == "reward_rate_a" else 0.561)) <= (0.036 if m == "reward_rate_a" else 0.056)
               for r, m in zip(z.r, z.measure)]
print(z.round(4).to_string(index=False))
''', ['claim:fig4e-support-limb-prediction-correlations'])
md('''
**Result: reproduced, under M6 reading (a).** With raw behaviour, the support-limb prediction
correlates with late reward rate (r = 0.324, p 0.01) and accuracy (r = 0.506, p below 0.001),
both within tolerance, by small margins. With behaviour relative to pre-stroke, reading (b), both
are significant, and the reward-rate r (0.397) is just out of tolerance.
''')
md('''
### fig4d-task-limb-prediction-correlations

> Task-limb-driven contralesional activity correlated only weakly with task performance (late
> reward rate r = -0.052, p = 0.695; late accuracy r = 0.264, p = 0.042).
''')
code(r'''
z = m4def["task_limb"].copy()
sup = m4def["support_limb"].set_index(["behaviour", "measure"]).r
z["within"] = [abs(r - (-0.052 if m == "reward_rate_a" else 0.264)) <= (0.1 if m == "reward_rate_a" else 0.026)
               for r, m in zip(z.r, z.measure)]
z["below_support"] = [r < sup[(b, m)] for r, b, m in zip(z.r, z.behaviour, z.measure)]
print(z.round(4).to_string(index=False))
''', ['claim:fig4d-task-limb-prediction-correlations'])
md('''
**Result: partially reproduced.** Under both readings the reward-rate correlation is not
significant (p 0.32 and 0.87) and the accuracy correlation is below the support-limb one, but the
accuracy r (0.09 and 0.13) is out of tolerance of 0.264; with relative behaviour the reward-rate r
(0.02) is within tolerance.
''')
md('''
### fig4f-task-variable-prediction-correlations

> Task-variable-driven contralesional activity correlated with performance about as weakly as
> task-limb-driven activity (late reward rate r = 0.202, p = 0.122; late accuracy r = 0.285, p =
> 0.027).
''')
code(r'''
z = m4def["task_vars"].copy()
z["within"] = [abs(r - (0.202 if m == "reward_rate_a" else 0.285)) <= (0.02 if m == "reward_rate_a" else 0.029)
               for r, m in zip(z.r, z.measure)]
z["below_support"] = [r < sup[(b, m)] for r, b, m in zip(z.r, z.behaviour, z.measure)]
print(z.round(4).to_string(index=False))
''', ['claim:fig4f-task-variable-prediction-correlations'])
md('''
**Result: reproduced, under M6 reading (b).** With behaviour relative to pre-stroke, the cue plus
reward prediction correlates with late reward rate at r = 0.22 (p 0.09, not significant) and
with accuracy at r = 0.29 (p 0.02), both within tolerance and below the support-limb ones. With
raw behaviour, reading (a), the reward-rate correlation is significant (p 0.04).
''')

md('''
## Summary

| Claim | Outcome |
|---|---|
| fig1f-early-reward-rate-drop | Reproduced |
| fig1f-late-rehab-recovers | Reproduced |
| fig1g-late-accuracy-rehab | Reproduced |
| fig1h-rotation-rehab | Reproduced |
| fig1h-aperture-deficit | Reproduced |
| fig1h-finger-bend-deficit | Reproduced (second contrast as Rehab - Sham) |
| fig1i-early-feature-correlations | Partially reproduced |
| fig1i-late-only-rotation | Reproduced |
| figs1cd-support-limb-unchanged | Reproduced |
| fig2d-ipsilesional-m1-early-decrease | Reproduced |
| fig2d-ipsilesional-m1-late-decrease | Reproduced (second contrast as Rehab - Sham) |
| fig2d-contralesional-m1-late-rehab | Reproduced |
| fig2e-rehab-sensorimotor-maps | Reproduced |
| fig2f-contralesional-m1-reward-rate | Reproduced |
| fig2f-contralesional-m1-finger-bend | Reproduced |
| figs2ab-ipsilesional-m1-transient | Reproduced |
| figs3-matched-grasps | Reproduced |
| fig3b-prestroke-model-contributions | Reproduced |
| figs4-full-model-contralesional-increase | Reproduced |
| fig4a-task-limb-prediction-ipsilesional-reduced | Reproduced |
| fig4a-task-limb-prediction-contralesional-unchanged | Reproduced |
| fig4b-support-limb-prediction-contralesional | Reproduced |
| fig4c-task-variables-not-significant | Not reproduced |
| fig4e-support-limb-prediction-correlations | Reproduced |
| fig4d-task-limb-prediction-correlations | Partially reproduced |
| fig4f-task-variable-prediction-correlations | Reproduced |
| fig1d, figs1ef, figs2c (lesion volume) | Blocked: data missing |
| fig3d-unique-variance-localized | Blocked: data missing |
| fig5b to fig6i (15 tracing claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's: the mixed models are fit with statsmodels and tested
with z tests in place of lme4 and emmeans; the ridge model is fit to the 28 ROI traces in place
of 100 SVD components; the matched-grasp distance is run with and without z-normalizing the
features, as the paper does not say which.

What was found about the dataset: it holds all 163 sessions and 21 mice of the paper, with the
paper's counts of rewarded grasps (14115, 5772 before stroke), and no duplicated recordings. It
holds no lesion volumes, tracing counts or pixel-wise imaging. Some ROI traces are entirely NaN
in 11 sessions, undocumented, and five sessions of mouse M042 carry a session start time that
disagrees with their session date.
''')

nb=nbf.v4.new_notebook(); nb.cells=cells
nb.metadata={'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
nbf.write(nb,'entries/panzeri-2025/reproduce_panzeri_2025.ipynb')
PYEOF
source env/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1|tail -1; python mknb.py && echo ok; date -u
```

```
ok
Sun Dec 13 05:10:31 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python - <<'EOF'
import nbformat, time
from nbclient import NotebookClient
nb=nbformat.read('entries/panzeri-2025/reproduce_panzeri_2025.ipynb',4)
c=nb.cells[1]
c.source=c.source.replace('sessions = S.load_all(assets, workers=8)','import pickle; sessions = pickle.load(open("/tmp/claude-1001/sess_0.pkl","rb"))')
t=time.time()
client=NotebookClient(nb,timeout=3600,kernel_name='python3',resources={'metadata':{'path':'entries/panzeri-2025'}})
try:
    client.execute()
finally:
    nbformat.write(nb,'test_exec.ipynb'); print(time.time()-t)
EOF
date -u
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
535.5109438896179
Sun Dec 13 05:19:32 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('test_exec.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+' '+o.evalue
        elif 'text/plain' in o.get('data',{}): out+=o['data']['text/plain'][:300]
    print(f'--- cell {i} {c.metadata.get("tags","")}'); print(out[:3500])
EOF
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bh6gs0o52.txt

Preview (first 2KB):
--- cell 1 
163 assets, 163 sessions loaded in 1 s; peak memory 0.54 GB

--- cell 3 ['sanity']
mice per group: {'Rehab': 7, 'Sham': 5, 'Stroke': 9}
sessions per phase: {'pre': 61, 'late': 60, 'early': 42} total 163
sessions per post-stroke day: {3: 21, 7: 21, 14: 21, 21: 20, 28: 19}
group Rehab                               Sham                     Stroke                                        
mouse  M063 M064 M065 M072 M076 M079 M084 M052 M054 M056 M060 M061   M042 M045 M053 M055 M058 M059 M068 M080 M082
phase                                                                                                            
early     2    2    2    2    2    2    2    2    2    2    2    2      2    2    2    2    2    2    2    2    2
late      3    3    3    3    3    3    3    3    3    3    3    3      1    3    3    3    3    3    2    3    3
pre       3    3    3    3    3    3    3    2    3    3    3    3      3    3    3    3    3    3    3    2    3

trials per session: [100] ; ROIs per session: {28} ; same ROI names in all: True
rewarded grasps equal successful trials in every session: True
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bh6gs0o52.txt | grep -v "^ *[0-9]* *\(early\|late\) .*_\(contra\|ipsi\)lesional" | head -300
```

```
min          1.000   684.834          0.001          0.001     0.170         0.084
25%         83.000   729.310          0.097          0.097    23.046         0.280
50%         94.000   771.181          0.122          0.122    27.796         0.370
75%         99.000   860.888          0.136          0.136    31.191         0.457
max        100.000  1159.740          0.146          0.146    52.910         0.696

--- cell 6 ['sanity']
identical dF/F starts: 0 ; identical grasp feature windows: 0
sessions sharing a mouse and a frame count: 0

--- cell 8 ['sanity']
imaging end minus feature end (s): -0.127 to 0.126
imaging end minus last trial end (s): -0.121 to 0.133
reward time minus the last rewarded-grasp onset before it (s): median 0.335, 5th 0.124, 95th 1.021, n 14115
mean 1-s response of ipsilesional MOp (%) by shift of the onsets (s): {-4: np.float64(0.04), -2: np.float64(0.365), -1: np.float64(0.381), -0.5: np.float64(0.491), 0: np.float64(0.47), 0.5: np.float64(0.228), 1: np.float64(-0.082), 2: np.float64(-0.27), 4: np.float64(0.2)}

--- cell 11 ['finding-nan-rois']
M042 Stroke early day 3 ['SSp-ll_ipsilesional', 'SSp-nosemouth_ipsilesional']
M045 Stroke early day 3 ['SSp-ll_ipsilesional']
M052 Sham pre day -6 ['SSp-nosemouth_contralesional']
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45d12671-e33f-46da-93fc-d2cf778a5c9b/tool-results/bh6gs0o52.txt; n=$(grep -n "^--- cell 64" $F | cut -d: -f1); tail -n +$n $F | grep -v "Warning\|rslt = super\|res = m.fit\|return -self"
```

```
--- cell 64 
contralesional MOp
behaviour phase       measure       r      p  n
      raw early reward_rate_a  0.4291 0.0051 41
      raw early reward_rate_b  0.4291 0.0051 41
      raw early      accuracy  0.1885 0.2379 41
      raw early          bend  0.0763 0.6354 41
      raw  late reward_rate_a  0.4114 0.0011 60
      raw  late reward_rate_b  0.4114 0.0011 60
      raw  late      accuracy  0.4118 0.0011 60
      raw  late          bend -0.4171 0.0009 60
      rel early reward_rate_a  0.3338 0.0329 41
      rel early reward_rate_b  0.3338 0.0329 41
      rel early      accuracy  0.3014 0.0555 41
      rel early          bend  0.0763 0.6354 41
      rel  late reward_rate_a  0.3715 0.0035 60
      rel  late reward_rate_b  0.3715 0.0035 60
      rel  late      accuracy  0.4656 0.0002 60
      rel  late          bend -0.4171 0.0009 60

[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python -c "
import nbformat
nb=nbformat.read('test_exec.ipynb',4)
c=nb.cells[75]; print(c.source[:200]); print([ (o.output_type, o.get('name'), (o.get('text') or str(o.get('data')))[-1500:]) for o in c.outputs])
"
```

```
win_t = np.concatenate([s["win_task"] for s in sessions])
win_s = np.concatenate([s["win_support"] for s in sessions])
assert len(win_t) == len(gt)
s3 = []
for zn in [True, False]:
    for name, w in 
[('stream', 'stderr', '/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2384: ConvergenceWarning: Maximum Likelihood optimization failed to converge. Check mle_retvals\n  rslt = super().fit(\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: MixedLM optimization failed, trying a different optimizer may help.\n  res = m.fit(reml=True, method=method)\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: Gradient optimization failed, |grad| = 20.494998\n  res = m.fit(reml=True, method=method)\n'), ('stream', 'stderr', '/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2384: ConvergenceWarning: Maximum Likelihood optimization failed to converge. Check mle_retvals\n  rslt = super().fit(\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: MixedLM optimization failed, trying a different optimizer may help.\n  res = m.fit(reml=True, method=method)\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: Gradient optimization failed, |grad| = 44.613901\n  res = m.fit(reml=True, method=method)\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: The Hessian matrix at the estimated parameter values is not positive definite.\n  res = m.fit(reml=True, method=method)\n'), ('stream', 'stderr', '/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2384: ConvergenceWarning: Maximum Likelihood optimization failed to converge. Check mle_retvals\n  rslt = super().fit(\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: MixedLM optimization failed, trying a different optimizer may help.\n  res = m.fit(reml=True, method=method)\nentries/panzeri-2025/stroke.py:294: ConvergenceWarning: Gradient optimization failed, |grad| = 34.640521\n  re
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/panzeri-2025 && python - <<'EOF'
p='stroke.py'; s=open(p).read()
s=s.replace('''    for method in ["lbfgs", "bfgs", "powell", "nm"]:
        try:
            res = m.fit(reml=True, method=method)''','''    for method in ["lbfgs", "bfgs", "powell", "nm"]:
        try:
            with warnings.catch_warnings():     # a failed optimizer falls through to the next
                warnings.simplefilter("ignore")
                res = m.fit(reml=True, method=method)''')
s=s.replace('import time\n','import time\nimport warnings\n',1)
open(p,'w').write(s)
EOF
grep -n "^import" stroke.py; cd ../..; sed -n 1,80p tools/entry.py | head -80; cat entries/fouke-2025/entry.yaml | grep -n python
```

```
53:import ast
54:import time
55:import warnings
58:import h5py
59:import numpy as np
60:import pandas as pd
61:import remfile
62:import requests
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

[... 69 more lines not kept]
```

**Agent**

Now the entry files.

**Agent calls Bash**

```bash
cd entries/panzeri-2025 && cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
pandas
patsy
remfile
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: panzeri-2025
type: reproduction
title: Contralesional activity and skilled motor recovery after stroke (Panzeri et al. 2025)
description: Tests the behavioural and widefield imaging findings of Panzeri, Thiem, Hoffmann,
  Schillinger, Barapatre, Musall, Helmchen and Wahl (2025) on dandiset 001635, which holds the
  163 imaging sessions of 21 mice before and after a photothrombotic stroke. It compares reward
  rate, accuracy and grasp features between Sham, Stroke and Rehab mice, the grasp-aligned
  responses of 28 cortical regions, their correlations with behaviour, and a ridge model of the
  responses on limb movements and task events. The MRI lesion volumes and the axonal tracing of
  Figures 5 and 6 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_panzeri_2025.ipynb
  title: Reproducing Panzeri et al. (2025) from dandiset 001635
  runtime_minutes: 25
helpers:
- stroke.py
related:
- id: dandi:001635/0.251111.1144
  relation: uses_data
- id: doi:10.1101/2025.11.24.690099
  relation: reproduces
EOF
cd ../.. && sed -i 's/import pickle; sessions = pickle.load.*//' /dev/null; python tools/entry.py lock entries/panzeri-2025 2>&1 | tail -3; python tools/entry.py check entries/panzeri-2025 2>&1 | tail -15; date -u
```

```
sed: couldn't edit /dev/null: not a regular file
wrote panzeri-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sun Dec 13 05:20:16 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's|Stroke - Sham is -0.070/s and Rehab -\nSham -0.069/s|X|' mknb.py && python - <<'EOF'
s=open('mknb.py').read()
s=s.replace("Rehab -\nSham -0.069/s, both","Rehab -\nSham -0.0685/s, both")
open('mknb.py','w').write(s)
EOF
grep -c "0.0685/s" mknb.py; source env/bin/activate && python mknb.py && cd  && time python tools/entry.py all entries/panzeri-2025 2>&1 | tail -15; date -u
```

```
1
Installed kernelspec registry-panzeri-2025 in executed/panzeri-2025/.venv/share/jupyter/kernels/registry-panzeri-2025
0 error(s)
pass  reproduce_panzeri_2025.ipynb  (1266 s)

real	21m17.551s
user	32m19.908s
sys	0m56.272s
Sun Dec 13 05:41:40 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/panzeri-2025/; cd $TMPDIR && source env/bin/activate && python - <<'EOF' > exec_out.txt
import nbformat,glob
f=[x for x in glob.glob('executed/panzeri-2025/*.ipynb')][0]
nb=nbformat.read(f,4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=f'[{o.name}]'+o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+' '+o.evalue
        elif 'text/plain' in o.get('data',{}): out+=o['data']['text/plain'][:200]
    print(f'--- cell {i} {c.metadata.get("tags","")}'); print(out)
EOF
grep -c stderr exec_out.txt; head -5 exec_out.txt; diff <(grep -v "loaded in\|peak memory\|ridge models of" exec_out.txt | grep -v "^\[stderr\]") <(python - <<'EOF'
import nbformat
nb=nbformat.read('/tmp/claude-1001/test_exec.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': out+='[stdout]'+o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+' '+o.evalue
        elif 'text/plain' in o.get('data',{}): out+=o['data']['text/plain'][:200]
    print(f'--- cell {i} {c.metadata.get("tags","")}'); print(out)
EOF
) | head -40
```

```
reproduce_panzeri_2025.ipynb
result.json
0
--- cell 1 
[stdout]163 assets, 163 sessions loaded in 723 s; peak memory 0.69 GB

--- cell 3 ['sanity']
[stdout]mice per group: {'Rehab': 7, 'Sham': 5, 'Stroke': 9}
1a2
> [stdout]163 assets, 163 sessions loaded in 1 s; peak memory 0.54 GB
79c80
< 
---
> [stdout]
376a378
> [stdout]ridge models of 163 sessions in 439 s; peak memory 1.35 GB
462c464
<  task_limb       rel      accuracy 0.1343 0.3064 60[stdout]
---
>  task_limb       rel      accuracy 0.1343 0.3064 60
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('mknb.py').read()
s=s.replace("Late, Stroke - Sham aperture is 7.23 degrees (Bonferroni p\n0.001)","Late, Stroke - Sham aperture is 7.23 degrees (Bonferroni p\n0.0014)")
s=s.replace("and Rehab - Sham -0.439% (BH p 0.013, the p Table S1 gives)","and Rehab - Sham -0.439% (BH p 0.014; Table S1 gives 0.013)")
s=s.replace('''print("\\nmeans by group and phase:")''','''print("\\nper mouse, mean by phase:")
print(st.pivot_table(index=["group", "mouse"], columns="phase",
                     values=["reward_rate_a", "accuracy"]).round(3).to_string())
print("\\nmeans by group and phase:")''')
s=s.replace('''show(m4[m4.roi.str.startswith("MOp")], ("roi", "phase", "contrast", "estimate", "ci_low", "ci_high", "p"))''','''show(m4[m4.roi.str.startswith("MOp")], ("roi", "phase", "contrast", "estimate", "ci_low", "ci_high", "p"))
print("\\nper mouse, mean M1 response relative to pre-stroke (%):")
print(g4[g4.phase != "pre"].pivot_table(index=["group", "mouse"], columns="phase",
      values=["MOp_ipsilesional", "MOp_contralesional"]).round(3).to_string())''')
assert s.count('per mouse')==2
open('mknb.py','w').write(s)
EOF
grep -c "0.0014)\|Table S1 gives 0.013" mknb.py
```

```
1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "aperture is 7.23" -A1 mknb.py; grep -n "Table S1 gives 0.013" mknb.py
```

```
338:**Result: reproduced.** Late, Stroke - Sham aperture is 7.23 degrees (Bonferroni p 0.001) and
339-Rehab - Sham 9.11 degrees (p below 0.001), both within tolerance.
514:0.004), and Rehab - Sham -0.439% (BH p 0.014; Table S1 gives 0.013); as Rehab - Stroke, reading
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i '338s/(Bonferroni p 0.001)/(Bonferroni p 0.0014)/' mknb.py && source env/bin/activate && python mknb.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

Full run passed in 21 min with numbers identical to the dev run. Now writing the attempt record; checking the format first.

**Agent calls Bash**

```bash
sed -n 1,200p attempts/fouke-2025-01.yaml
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties'],indent=0)[:6000])
print(s.get('required'))
"
```

```
{
"schema_version": {
"const": 3
},
"id": {
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"datasets": {
"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
"type": "array",
"minItems": 1,
"items": {
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
"archive",
"id",
"version",
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']['properties']; print(list(o.keys()))
f=s['properties'].get('findings'); print(json.dumps(f,indent=0)[:3000]); print([k for k in s['properties']])
"; grep -n "^findings\|^- about\|^  kind\|severity\|^  output\|^  notebook" attempts/fouke-2025-01.yaml | head -20
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "data availab\|dandi\|zenodo\|github.com\|deposited\|available" paper/10.1101-2025.11.24.690099.txt | cut -c1-400 | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('mknb.py').read()
old='''`0.251111.1144`, streamed from the archive. Why this version: the paper cites no version of the
dandiset, and `0.251111.1144` is the only published version (the draft has the same 163 assets
and size), so it is the most recent published one.'''
assert old in s
s=s.replace(old,'''`0.251111.1144`, streamed from the archive. Why this version: the paper's data availability
statement cites it (doi:10.48324/dandi.001635/0.251111.1144), and it is also the only published
version (the draft has the same 163 assets and size).''')
open('mknb.py','w').write(s)
EOF
source env/bin/activate && python mknb.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls attempts | grep -i panzeri; ls questions | head -3; ls papers/datasets | grep panz; cat papers/datasets/panzeri-2025.yaml 2>/dev/null
```

```
README.md
adams-2017.yaml
allen-2026.yaml
panzeri-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1101/2025.11.24.690099
title: Contralesional activity reflects compensation, while brainstem detour pathways support skilled
  motor recovery after stroke
datasets:
- archive: dandi
  id: '001635'
  relation: primary
```

**Agent calls Write**

```json
{
 "file_path": "attempts/panzeri-2025-01.yaml",
 "content": "schema_version: 3\nid: panzeri-2025-01\ndatasets:\n- archive: dandi\n  id: \"001635\"\n  version: 0.251111.1144\n  doi: 10.48324/dandi.001635/0.251111.1144\n  relation: primary\npaper: doi:10.1101/2025.11.24.690099\ndate: 2026-12-13\nentry: panzeri-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49064841595\noutcomes:\n- claim: fig1d-lesion-size\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The MRI lesion volumes are not in the dandiset (no file holds a lesion measure, and the\n    subject metadata have none), nor in the supplement under paper/ (Tables S1 and S2 and the\n    figure legends). The paper says source data are provided with it, but no source data file is\n    public with the preprint.\n- claim: fig1f-early-reward-rate-drop\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1f-early-reward-rate-drop\n  measured:\n  - -0.0703\n  - -0.0685\n  - 0.0019\n  notes: Over 163 sessions of 21 mice, early Stroke - Sham is -0.0703/s (Bonferroni p 2e-13),\n    Rehab - Sham -0.0685/s (p 1e-11) and Rehab - Stroke 0.0019/s (p = 1). The two M2 readings\n    are equal, as every session's rewarded grasps equal its successful trials.\n  deviations:\n  - The model is fit with statsmodels MixedLM (REML) and the contrasts are Wald z tests on the\n    fixed effects, in place of lme4 and emmeans, whose default for a model of 163 rows is\n    Kenward-Roger degrees of freedom; the intervals are unadjusted 95% intervals.\n  - Session duration is the end of the last trial, as the Methods (\"duration of the session in\n    seconds\") do not define it otherwise.\n- claim: fig1f-late-rehab-recovers\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1f-late-rehab-recovers\n  measured:\n  - -0.0383\n  - -0.0073\n  - 0.0310\n  notes: Late, Stroke - Sham is -0.0383/s (Bonferroni p 2e-05), Rehab - Sham -0.0073/s (p = 1),\n    Rehab - Stroke 0.0310/s (p 0.0002), with interval [0.016, 0.046]. The main text's p = 1 for\n    Rehab - Sham is supported; Table S1's p < 0.001 for that contrast is not.\n  deviations:\n  - As for fig1f-early-reward-rate-drop (statsmodels, z tests).\n- claim: fig1g-late-accuracy-rehab\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1g-late-accuracy-rehab\n  measured:\n  - 9.85\n  - 11.55\n  notes: Late, Rehab - Sham accuracy is 9.85% (Bonferroni p 0.0005) and Rehab - Stroke 11.55% (p\n    1.5e-06). Accuracy uses the dataset's epoch classes rewarded and miss.\n  deviations:\n  - As for fig1f-early-reward-rate-drop (statsmodels, z tests).\n- claim: fig1h-rotation-rehab\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1h-rotation-rehab\n  measured: 11.85\n  notes: Over 14115 rewarded grasps (the paper's count), late Rehab - Sham rotation range is 11.85\n    degrees, Bonferroni p 0.005 (paper 11.9, p = 0.004). The other late contrasts are not\n    significant (Stroke - Sham 7.14, p 0.15; Rehab - Stroke 4.71, p 0.46).\n  deviations:\n  - The features are the dataset's limb_rotation, hand_aperture and finger_bend series, not\n    recomputed from the keypoints.\n  - statsmodels MixedLM with a variance component per day within mouse in place of lme4's (1 |\n    mouse_id / d); asymptotic z tests, which emmeans also uses for a model of this size.\n- claim: fig1h-aperture-deficit\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1h-aperture-deficit\n  measured:\n  - 7.23\n  - 9.11\n  notes: Late, Stroke - Sham hand aperture is 7.23 degrees (Bonferroni p 0.0014) and Rehab - Sham\n    9.11 degrees (p 7e-05).\n  deviations:\n  - As for fig1h-rotation-rehab.\n- claim: fig1h-finger-bend-deficit\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1h-finger-bend-deficit\n  measured:\n  - -5.98\n  - -9.33\n  notes: Late, Stroke - Sham finger bend is -5.98 degrees (Bonferroni p 0.043; paper -5.97, p =\n    0.042). The second contrast matches under reading (b), Rehab - Sham -9.33 degrees (p 0.0007);\n    under reading (a), Rehab - Stroke, it is -3.34 degrees (p 0.39). The text's label Rehab -\n    Stroke is a mislabel of Rehab - Sham, as Table S1 implies.\n  deviations:\n  - As for fig1h-rotation-rehab. The criterion's two readings of the second contrast give\n    different results; reading (b) matches.\n- claim: fig1i-early-feature-correlations\n  outcome: partially_reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1i-early-feature-correlations\n  measured:\n  - 0.193\n  - -0.547\n  - 0.570\n  notes: Over 42 early sessions (the paper's 99 over both phases compares with 102 here), with\n    features and reward rate relative to the mouse's pre-stroke median, hand aperture (r = -0.547,\n    p 0.0002) and finger bend (r = 0.570, p 8e-05) correlate with the reported signs but out of\n    tolerance, and rotation range does not correlate (r = 0.193, p 0.22). The two M2 readings are\n    equal. The code's variant (raw task performance in sessions above 5%, 39 sessions) gives r =\n    0.427, -0.474 and 0.454, all p below 0.01, closer to the paper; it does not decide.\n  deviations:\n  - The features of a session are the mean of its rewarded grasps minus the mouse's median\n    pre-stroke grasp value, as the criterion gives it.\n- claim: fig1i-late-only-rotation\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig1i-late-only-rotation\n  measured: 0.398\n  notes: Over 60 late sessions, rotation range correlates with the reward rate change (r = 0.398,\n    p 0.002); aperture (r = -0.176, p 0.18) and finger bend (r = 0.099, p 0.45) do not. The code's\n    variant gives r = 0.106 for rotation (p 0.42) and -0.377 for aperture (p 0.003); it does not\n    decide. The claim it depends on is partially reproduced, not blocked.\n- claim: figs1cd-support-limb-unchanged\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:figs1cd-support-limb-unchanged\n  notes: No post-stroke group contrast is significant for support-limb movement rate (Bonferroni p\n    = 1 throughout), rotation range or hand aperture (smallest p 0.58). Finger bend has two\n    significant late contrasts, Stroke - Sham -11.15 degrees (p 0.0062) and Rehab - Sham -9.10\n    degrees (p 0.047), the same two Table S1 lists, with p = 0.006 and 0.047.\n  deviations:\n  - Movement rate counts the dataset's SupportLimbEpochs per session over the end of the last\n    trial. The rate model has no interaction, as the criterion gives it, so its contrasts are the\n    same in both phases.\n- claim: figs1ef-lesion-size-unrelated\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the lesion volumes, which are not public (see fig1d-lesion-size).\n- claim: fig2d-ipsilesional-m1-early-decrease\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2d-ipsilesional-m1-early-decrease\n  measured:\n  - -0.612\n  - -0.733\n  notes: Over 8111 early and late grasps with a full -5 to +5 s window (paper 8112), early Stroke\n    - Sham is -0.612% (BH p 0.0002) and Rehab - Sham -0.733% (BH p 2e-05), with intervals [-0.887,\n    -0.337] and [-1.021, -0.446] (paper [-0.885, -0.336] and [-1.02, -0.445]).\n  deviations:\n  - The ROI traces are the dataset's, already aligned and named ipsilesional and contralesional;\n    the alignment and mirroring were not repeated.\n  - statsmodels MixedLM and z tests, as for fig1h-rotation-rehab. BH over the 168 tests of 28 ROIs,\n    3 contrasts and 2 phases.\n  - The onset frame is the first imaging frame at or after the grasp onset, a standard choice.\n- claim: fig2d-ipsilesional-m1-late-decrease\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2d-ipsilesional-m1-late-decrease\n  measured:\n  - -0.484\n  - -0.439\n  notes: Late, Stroke - Sham is -0.484% (BH p 0.004, as the paper). The second contrast matches\n    as Rehab - Sham, reading (b), -0.439% (BH p 0.014, raw p 0.0022; Table S1 0.013); as Rehab -\n    Stroke, reading (a), it is +0.045% (BH p 0.80).\n  deviations:\n  - As for fig2d-ipsilesional-m1-early-decrease. The two readings give different results; reading\n    (b) matches.\n- claim: fig2d-contralesional-m1-late-rehab\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2d-contralesional-m1-late-rehab\n  measured: 0.3595\n  notes: Late, contralesional MOp Rehab - Stroke is 0.360% [0.197, 0.522] (BH p 0.0002; paper\n    0.360 [0.195, 0.523]); Stroke - Sham is -0.164% (BH p 0.17) and Rehab - Sham 0.196% (BH p\n    0.11), neither significant.\n  deviations:\n  - As for fig2d-ipsilesional-m1-early-decrease.\n- claim: fig2e-rehab-sensorimotor-maps\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2e-rehab-sensorimotor-maps\n  measured: 8\n  notes: The late Rehab - Stroke contrast is positive with BH p < 0.05 in all 8 contralesional\n    sensorimotor and premotor ROIs (0.119 to 0.514%, BH p 0.0004 to 0.049), where Table S1 lists\n    7 (all but MOs-medial; here MOs-medial has BH p 0.049). Late Rehab - Sham is positive and\n    significant in 3 of 8 (MOs-lateral, SSp-nosemouth, SSp-ul; Table S1 lists SSp-nosemouth and\n    SSp-ul). No early Rehab contrast is positive and significant. The group difference maps are\n    shown as ROI bar plots, as the dataset has no pixel maps.\n  deviations:\n  - As for fig2d-ipsilesional-m1-early-decrease. Maps are per ROI, not per pixel.\n- claim: fig2f-contralesional-m1-reward-rate\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2f-contralesional-m1-reward-rate\n  measured:\n  - 0.334\n  - 0.372\n  notes: Under M6 reading (b), behaviour relative to pre-stroke, r = 0.334 early (p 0.033, 41\n    sessions) and 0.372 late (p 0.0035, 60 sessions), both within tolerance (paper 0.341 and\n    0.374, n = 101 sessions). Under reading (a), raw behaviour, r = 0.429 and 0.411, significant\n    but out of tolerance. One early session has no rewarded grasp with a full window.\n- claim: fig2f-contralesional-m1-finger-bend\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig2f-contralesional-m1-finger-bend\n  measured: -0.417\n  notes: Late, r = -0.417, p 0.0009, 60 sessions (paper -0.418, p = 0.001). Early, r = 0.076, p\n    0.64.\n- claim: figs2ab-ipsilesional-m1-transient\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:figs2ab-ipsilesional-m1-transient\n  notes: Under M6 reading (b), the ipsilesional MOp response correlates with reward rate early (r\n    = 0.411, p 0.008) and not late (r = 0.138, p 0.29); under reading (a), in both phases (0.478, p\n    0.002; 0.315, p 0.014). Finger bend is not related in either phase (r = 0.262, p 0.098; r =\n    -0.018, p 0.89). The criterion allows either reading; the outcome rests on reading (b).\n- claim: figs2c-lesion-volume-no-m1-effect\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the lesion volumes, which are not public (see fig1d-lesion-size).\n- claim: figs3-matched-grasps\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:figs3-matched-grasps\n  notes: In both subsets contralesional MOp has a positive late Rehab - Stroke contrast with BH p\n    below 0.05 under both scalings of the features; z-normalized, 0.333% (BH p 0.004) for task-limb\n    matching and 0.319% (BH p 0.018) for support-limb matching; raw, 0.301% (0.015) and 0.339%\n    (0.004). Kept grasps are 5359 and 5773 (z-normalized) or 5775 and 6752 (raw), against the\n    paper's 6073 and 6411.\n  deviations:\n  - How the five features are scaled before the shape-based distance is not given; both\n    z-normalized (k-Shape, the method the paper cites) and raw features were run, and both give\n    the same outcome. The multivariate SBD sums the cross-correlation over features (as\n    multivariate k-Shape does). The code's keypoint variant was not run.\n  - Grasps whose -50 to 300 ms window has a missing sample are not kept.\n- claim: fig3b-prestroke-model-contributions\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig3b-prestroke-model-contributions\n  notes: Over 5772 pre-stroke rewarded grasps (the paper's count) of 61 sessions, the mean 1-s\n    contributions to ipsilesional MOp are task limb 0.312%, support limb 0.043%, cue 0.009% and\n    reward -0.106%; to contralesional MOp 0.161%, 0.092%, -0.041% and -0.150%, a support to task\n    ratio of 0.57. Cross-validated R2 of the full model is 0.384 +- 0.105 (ipsilesional) and 0.344\n    +- 0.097 (contralesional). The readings of \"dominant\" and \"substantially\" are the criterion's.\n  deviations:\n  - The ridge model's target is the 28 ROI traces of the dataset in place of the top 100 SVD\n    components, which the dataset does not hold; the penalty is chosen per session on the\n    variance-weighted R2 of the ROIs.\n  - Reward onsets are the trial table's t_servo_out of successful trials, which the file\n    describes as the reward time; task-limb onsets are all segmented task-limb movements,\n    excluded ones included.\n- claim: fig3d-unique-variance-localized\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The criterion needs pixel-wise unique explained variance maps and the auditory cortex\n    (AUD), which the dataset does not hold; it has only the dF/F of 28 ROIs, none of them\n    auditory. The task-limb and support-limb parts could be tried on the ROIs, but the cue part\n    could not, so the claim cannot be judged as written.\n- claim: figs4-full-model-contralesional-increase\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:figs4-full-model-contralesional-increase\n  measured: 0.346\n  notes: On the full-model predictions, late contralesional MOp Rehab - Stroke is 0.346% (BH p\n    7e-05).\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4a-task-limb-prediction-ipsilesional-reduced\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4a-task-limb-prediction-ipsilesional-reduced\n  measured:\n  - -0.211\n  - -0.218\n  notes: Late, the task-limb prediction of ipsilesional MOp is lower in Stroke (-0.211%, BH p\n    0.004) and Rehab (-0.218%, BH p 0.004) than in Sham, larger than the paper's -0.139 and -0.145%\n    (p = 0.049) but within tolerance.\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4a-task-limb-prediction-contralesional-unchanged\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4a-task-limb-prediction-contralesional-unchanged\n  measured:\n  - -0.032\n  - 0.007\n  notes: No late contrast of the task-limb prediction in contralesional MOp is significant\n    (Stroke - Sham -0.032%, Rehab - Sham -0.025%, Rehab - Stroke 0.007%, BH p 0.99 each).\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4b-support-limb-prediction-contralesional\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4b-support-limb-prediction-contralesional\n  measured: 0.079\n  notes: Late, the support-limb prediction of contralesional MOp is higher in Rehab than in Sham\n    by 0.079% (BH p 0.033), reading (a), and than in Stroke by 0.099% (BH p 0.005), reading (b);\n    both within tolerance. Stroke - Sham is -0.019% (BH p 0.66).\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4c-task-variables-not-significant\n  outcome: not_reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4c-task-variables-not-significant\n  measured: 0.255\n  notes: The late Rehab - Stroke contrast of the cue plus reward prediction in contralesional MOp\n    is 0.255% [0.097, 0.413], within tolerance of 0.196%, but significant (raw p 0.0015, BH p\n    0.032; paper p = 0.072). The paper's own interval [0.067, 0.325] also excludes zero. The fit\n    here is to ROI traces, not SVD components, which can change the predictions of a variable\n    whose kernel is shared over many pixels; the difference may come from that.\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4e-support-limb-prediction-correlations\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4e-support-limb-prediction-correlations\n  measured:\n  - 0.324\n  - 0.506\n  notes: Under M6 reading (a), raw behaviour, the support-limb prediction correlates with late\n    reward rate at r = 0.324 (p 0.012) and with late accuracy at r = 0.506 (p below 0.001), both\n    within tolerance by small margins (0.0356 of 0.036, 0.055 of 0.056). Under reading (b), r =\n    0.397 (p 0.002, just out of tolerance) and 0.543 (p below 0.001).\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4d-task-limb-prediction-correlations\n  outcome: partially_reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4d-task-limb-prediction-correlations\n  measured:\n  - 0.131\n  - 0.088\n  notes: The reward-rate correlation is not significant under both readings (raw r = 0.131, p 0.32;\n    relative r = 0.022, p 0.87), and the accuracy correlation is below the support-limb one under\n    both (raw 0.088 against 0.506; relative 0.134 against 0.543), but the accuracy r is out of\n    tolerance of 0.264 under both, and not significant (p 0.51 and 0.31, paper 0.042). The\n    measured values are reading (a), the first the criterion lists, as no reading matches fully.\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig4f-task-variable-prediction-correlations\n  outcome: reproduced\n  notebook: reproduce_panzeri_2025.ipynb\n  output: claim:fig4f-task-variable-prediction-correlations\n  measured:\n  - 0.222\n  - 0.294\n  notes: Under M6 reading (b), the cue plus reward prediction correlates with late reward rate at r\n    = 0.222 (p 0.089) and with accuracy at r = 0.294 (p 0.023), both within tolerance and below\n    the support-limb ones (0.397 and 0.543). Under reading (a), the reward-rate correlation is\n    significant (r = 0.267, p 0.039).\n  deviations:\n  - The ridge model is fit to ROI traces, as for fig3b-prestroke-model-contributions.\n- claim: fig5b-transcallosal-fibers\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The BDA tracing counts (corpus callosum, brainstem, basal ganglia, spinal cord) are not in\n    the dandiset, whose files hold only imaging and behaviour, nor in the supplement under paper/.\n    The paper's source data are not public with the preprint.\n- claim: fig5c-transcallosal-outcome-correlation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: figs5-overall-density-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig5e-ipsilesional-ventral-sprouting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts and coordinates (see fig5b-transcallosal-fibers).\n- claim: fig5-contralesional-nuclei-not-increased\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig5h-ipsilesional-mrn\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig5o-ipsilesional-prnr\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig5r-locomotion-nuclei\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig5stu-ipsilesional-nuclei-outcome\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the tracing counts (see fig5b-transcallosal-fibers); the day 28 behaviour is in the\n    dandiset.\n- claim: fig6bc-hemicord-no-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig6d-c2-stroke-sprouting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig6d-c8-rehab-sprouting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig6e-segment-sprouting-uncorrelated\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig6gh-laminar-sprouting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\n- claim: fig6i-no-boundary-sprouting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the spinal cord tracing counts (see fig5b-transcallosal-fibers).\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The paper says raw and processed data are on DANDI at this version, but the dandiset\n    holds only the per-ROI dF/F of 28 regions, the behaviour and the trial tables. The pixel-wise\n    imaging and its SVD components (Figures 2B, 2E maps, 3C, 3D and the ridge model's target), the\n    ex vivo MRI lesion volumes (Figures 1D, S1E-F, S2C) and all BDA tracing counts (Figures 5, 6\n    and S5) are not in it, so 19 of the paper's 45 claims cannot be tested and the ridge model has\n    to be fit to ROI traces.\n  notebook: reproduce_panzeri_2025.ipynb\n  output: finding-missing-anatomy\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: In 11 sessions one or two ROI traces are entirely NaN (mostly ipsilesional SSp-ll on\n    post-stroke day 3, and contralesional SSp-nosemouth in one pre-stroke Sham session of M052),\n    with no description saying why; presumably the region was masked out of the field of view.\n  notebook: reproduce_panzeri_2025.ipynb\n  output: finding-nan-rois\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: Five sessions of mouse M042 have a session_start_time (and file name) on a different\n    date from the date in their session_description (for example day -3, dated 2023-02-26, starts\n    2023-03-01, and days 3, 7 and 14 all start on 2023-03-16), so the start times of these\n    sessions are not the recording times.\n  notebook: reproduce_panzeri_2025.ipynb\n  output: finding-session-start-time\n- kind: paper_inconsistency\n  statement: The data support the main text and not Table S1 where they disagree, and show\n    mislabelled contrasts in the text. Table S1 gives p < 0.001 for the late Sham against Rehab\n    reward rate, the text p = 1 (here p = 1). The text's late \"Rehab - Stroke\" contrasts of finger\n    bend (-9.26 degrees) and ipsilesional M1 (-0.441%) are Rehab - Sham here (-9.33 and -0.439;\n    Rehab - Stroke is -3.34 and +0.045). The printed interval [0.012, 0.017] of the late Rehab -\n    Stroke reward rate excludes its estimate 0.031; here it is [0.016, 0.046].\n- kind: methods_unavailable\n  statement: Two method details are not in the text. The R model formulas and the dF/F equations\n    are images missing from the full text. The matched-movement analysis does not say whether the\n    five features are normalized before the shape-based distance; with and without z-normalization\n    the kept-grasp counts here (5359 and 5773, or 5775 and 6752) differ from the paper's 6073 and\n    6411, though the outcome is the same. Could the authors give the formulas and the scaling?\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u
```

```
Sun Dec 13 05:43:53 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/(0.119 to 0.514%, BH p 0.0004 to 0.049)/(0.119 to 0.514%, BH p 0.0002 to 0.049)/' attempts/panzeri-2025-01.yaml && grep -c "0.0002 to 0.049" attempts/panzeri-2025-01.yaml
cat > entries/panzeri-2025/README.md <<'EOF'
# Panzeri et al. (2025) from dandiset 001635

Tests the findings of [Panzeri et al. (2025)](https://doi.org/10.1101/2025.11.24.690099) that can
be tested on [DANDI:001635](https://dandiarchive.org/dandiset/001635/0.251111.1144), which holds
the 163 widefield imaging sessions of the 21 mice, with their grasping behaviour, before and after
a photothrombotic stroke. The MRI lesion volumes, the axonal tracing of Figures 5 and 6 and the
pixel-wise imaging are not in it.

| Claim | Outcome |
|---|---|
| Both stroke groups lose reward rate early (Figure 1F) | Reproduced |
| Only Rehab recovers reward rate late (Figure 1F) | Reproduced |
| Rehab grasps more accurately late (Figure 1G) | Reproduced |
| Training increases rotation range (Figure 1H) | Reproduced |
| Hand aperture deficit in both stroke groups (Figure 1H) | Reproduced |
| Finger bend deficit (Figure 1H) | Reproduced |
| Early fine motor changes correlate with reward rate (Figure 1I) | Partially reproduced |
| Late, only rotation correlates (Figure 1I) | Reproduced |
| Support limb unchanged (Figure S1C, D) | Reproduced |
| Ipsilesional M1 responses lower early (Figure 2D) | Reproduced |
| Ipsilesional M1 responses lower late (Figure 2D) | Reproduced |
| Contralesional M1 increase late in Rehab (Figure 2D) | Reproduced |
| Rehab increase in contralesional sensorimotor areas (Figure 2E) | Reproduced |
| Contralesional M1 correlates with reward rate (Figure 2F) | Reproduced |
| Contralesional M1 correlates negatively with finger bend (Figure 2F) | Reproduced |
| Ipsilesional M1 only transiently correlated (Figure S2A, B) | Reproduced |
| Increase holds for matched grasps (Figure S3) | Reproduced |
| Pre-stroke model contributions (Figure 3B) | Reproduced |
| Full model reproduces the increase (Figure S4) | Reproduced |
| Task-limb prediction lower in ipsilesional M1 (Figure 4A) | Reproduced |
| Task-limb prediction unchanged in contralesional M1 (Figure 4A) | Reproduced |
| Support-limb prediction explains the increase (Figure 4B) | Reproduced |
| Task-variable prediction not significantly increased (Figure 4C) | Not reproduced |
| Support-limb prediction correlates with performance (Figure 4E) | Reproduced |
| Task-limb prediction correlates weakly (Figure 4D) | Partially reproduced |
| Task-variable prediction correlates weakly (Figure 4F) | Reproduced |
| Lesion volume claims (Figures 1D, S1E-F, S2C; three claims) | Blocked: data missing |
| Unique explained variance maps (Figure 3D) | Blocked: data missing |
| Axonal tracing (Figures 5, 6, S5; 15 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The ridge model is fit to the dataset's 28 ROI traces in place of the 100 SVD components the paper
uses, which the dataset does not hold. The mixed models are fit with statsmodels in place of lme4
and emmeans. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/panzeri-2025-01.yaml`](../../attempts/panzeri-2025-01.yaml).

Checks made on the data: counts of mice, groups and sessions per phase and day against the paper
(21 mice, 163 sessions, 61 before stroke, 14115 rewarded grasps, 5772 before stroke), units and
ranges of the dF/F and the features, duplicated recordings (none), and the clocks of the imaging,
the features, the movement epochs and the trial table (the recordings end together, reward
follows the rewarded grasp by 0.1 to 1 s, and the cortical response is locked to the grasp onsets).

- `reproduce_panzeri_2025.ipynb`: the analysis. It takes about 21 minutes, 12 of them streaming
  the files and 7 fitting the ridge models.
- `stroke.py`: loading the files, the session and grasp measures, the mixed models, the ridge model
  and the matched-grasp selection. Other notebooks on this dandiset can import it.
EOF
python tools/entry.py check entries/panzeri-2025 2>&1 | tail -15
```

```
1
0 error(s)
```

**Agent calls Bash**

```bash
grep -n "[a-z0-9)]: [a-zA-Z0-9]" attempts/panzeri-2025-01.yaml | grep -v "^\s*[0-9]*:\s*-\? *[a-z_]*: " | head; grep -n "—\|rather\|\*\*" attempts/panzeri-2025-01.yaml entries/panzeri-2025/README.md entries/panzeri-2025/stroke.py | head; grep -c "—\| rather" $TMPDIR/mknb.py
```

```
entries/panzeri-2025/stroke.py:291:    m = smf.mixedlm(f"_y ~ C(group) {op} C(phase)", d, **kw)
entries/panzeri-2025/stroke.py:397:            B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)
entries/panzeri-2025/stroke.py:399:    sst = ((Y - Y.mean(0)) ** 2).sum()
entries/panzeri-2025/stroke.py:400:    r2w = [1 - ((Y - p) ** 2).sum() / sst for p in preds]
entries/panzeri-2025/stroke.py:405:        B = Vt.T @ ((sv / (sv ** 2 + al))[:, None] * UtY)
entries/panzeri-2025/stroke.py:409:    out = dict(full=preds[best], **parts)
entries/panzeri-2025/stroke.py:415:    r2[valid] = 1 - ((Y - preds[best]) ** 2).sum(0) / ((Y - Y.mean(0)) ** 2).sum(0)
entries/panzeri-2025/stroke.py:470:                         alpha=r["alpha"], r2w=r["r2w"], **dict(zip(s["rois"], r["r2"]))))
0
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/panzeri-2025 2>&1 | tail -4; date -u
```

```
Installed kernelspec registry-panzeri-2025 in executed/panzeri-2025/.venv/share/jupyter/kernels/registry-panzeri-2025
0 error(s)
pass  reproduce_panzeri_2025.ipynb  (1252 s)
Sun Dec 13 06:05:32 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && source env/bin/activate && python - <<'EOF' > exec_out2.txt
import nbformat
nb=nbformat.read('executed/panzeri-2025/reproduce_panzeri_2025.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''
    for o in c.outputs:
        if o.output_type=='stream': out+=f'[{o.name}]'+o.text
        elif o.output_type=='error': out+='ERROR '+o.ename+' '+o.evalue
        elif 'text/plain' in o.get('data',{}): out+=o['data']['text/plain'][:200]
    print(f'--- cell {i} {c.metadata.get("tags","")}'); print(out)
EOF
grep -c "ERROR\|stderr" exec_out2.txt; diff <(grep -v "loaded in\|ridge models of" exec_out.txt) <(grep -v "loaded in\|ridge models of" exec_out2.txt) | head -60
```

```
0
97a98,123
> per mouse, mean by phase:
>              accuracy                 reward_rate_a              
> phase           early    late     pre         early   late    pre
> group  mouse                                                     
> Rehab  M063    31.899  44.564  28.509         0.078  0.138  0.123
>        M064    22.884  38.922  28.051         0.058  0.131  0.136
>        M065    24.425  40.517  29.045         0.063  0.115  0.140
>        M072    22.086  27.767  29.383         0.081  0.118  0.113
>        M076    19.471  39.421  26.470         0.060  0.117  0.113
>        M079    20.831  29.379  28.428         0.061  0.114  0.113
>        M084    20.086  39.224  25.931         0.076  0.145  0.120
> Sham   M052    30.357  29.388  25.515         0.137  0.139  0.135
>        M054    21.629  26.928  24.705         0.139  0.133  0.134
>        M056    22.450  23.096  21.735         0.139  0.127  0.143
>        M060    31.936  31.722  29.864         0.138  0.141  0.140
>        M061    25.003  25.206  23.828         0.129  0.124  0.129
> Stroke M042    23.792  28.571  34.261         0.072  0.099  0.121
>        M045     3.913  18.112  26.357         0.016  0.051  0.109
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/panzeri-2025-01.yaml'; s=open(p).read()
old="""    0.11), neither significant.
"""
new="""    0.11), neither significant. Per mouse, the late response relative to pre-stroke is 0.28 to
    0.71% in 5 of 7 Rehab mice and -0.006 and 0.060% in the other two (M079, M063); in Stroke mice
    it is -0.098 to 0.164%.
"""
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
python tools/entry.py handover entries/panzeri-2025 2>&1 | tail -5; ls executed/panzeri-2025/handover/; python tools/entry.py check entries/panzeri-2025 2>&1 | tail -2; git status --short; date -u
```

```
wrote executed/panzeri-2025/handover
panzeri-2025.yaml
reproduce_panzeri_2025.ipynb
stroke.py
0 error(s)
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
?? attempts/panzeri-2025-01.yaml
?? entries/panzeri-2025/
?? scripts
Sun Dec 13 06:06:20 UTC 2026
```

**Agent calls Bash**

```bash
ls -la .bashrc .gitconfig .mcp.json .idea .vscode scripts 2>&1 | head -20; ls entries/panzeri-2025/
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 13 04:00 scripts
README.md
__pycache__
entry.yaml
reproduce_panzeri_2025.ipynb
requirements.in
requirements.lock.txt
stroke.py
```

**Agent calls Bash**

```bash
rm -rf entries/panzeri-2025/__pycache__; python tools/entry.py check entries/panzeri-2025 2>&1 | tail -1; date -u
```

```
0 error(s)
Sun Dec 13 06:06:34 UTC 2026
```

**Agent**

I've completed steps 1 to 6 of the Author section for panzeri-2025, ending with `tools/entry.py handover`. Of the 45 claims, 26 were tested and 19 are blocked because their data are not in the dandiset. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab | Reproduced (e.g. -0.0703, -0.0685, 0.0019 /s against -0.070, -0.068, 0.002) |
| fig1h-rotation-rehab, fig1h-aperture-deficit | Reproduced |
| fig1h-finger-bend-deficit | Reproduced, with the second contrast read as Rehab - Sham |
| fig1i-early-feature-correlations | Partially reproduced (rotation r = 0.19, not significant) |
| fig1i-late-only-rotation, figs1cd-support-limb-unchanged | Reproduced |
| fig2d-ipsilesional-m1-early-decrease, fig2d-contralesional-m1-late-rehab, fig2e-rehab-sensorimotor-maps (8 of 8 ROIs) | Reproduced |
| fig2d-ipsilesional-m1-late-decrease | Reproduced, with the second contrast read as Rehab - Sham |
| fig2f (both claims), figs2ab, figs3-matched-grasps | Reproduced (fig2f reward rate and figs2ab only with behaviour taken relative to pre-stroke) |
| fig3b, figs4, fig4a (both), fig4b, fig4e, fig4f | Reproduced (ridge model fit to ROI traces) |
| fig4c-task-variables-not-significant | Not reproduced (0.255%, BH p 0.032; the paper has p 0.072) |
| fig4d-task-limb-prediction-correlations | Partially reproduced |
| fig1d, figs1ef, figs2c (lesion volume) | Blocked, data_missing |
| fig3d-unique-variance-localized | Blocked, data_missing |
| fig5b to fig6i (15 tracing claims) | Blocked, data_missing |

## 2. Dataset, assumptions and questions

- **Version:** pinned `0.251111.1144`. The paper's data statement cites it, and it is the only published version.
- **Contents:** the files match the paper well: 21 mice, 163 sessions (61 before stroke) and 14115 rewarded grasps (5772 before stroke), the paper's counts. I found no duplicated recordings, and the imaging, behaviour and trial tables are consistent with one clock.
- **Findings recorded:**
  - **Major:** the paper says raw and processed data are on DANDI, but the pixel or SVD imaging, the MRI lesion volumes and all tracing counts are missing.
  - **Minor:** whole ROI traces are NaN in 11 sessions, with no description of why.
  - **Minor:** five M042 sessions have a `session_start_time` on a different date from their `session_description` date.
  - **About the paper:** Table S1 and the text disagree on one reward-rate p-value, and the data back the text. Two contrasts the text calls Rehab - Stroke are Rehab - Sham in the data.
- **Assumptions:** no outcome is marked `assumed`. Where the claims file gave two readings, the outcome says which one matched. The feature scaling before the matched-grasp distance is not in the paper, so I ran it with and without normalising; both give the same outcome.
- **Question for the paper's authors** (recorded as a `methods_unavailable` finding): please give the R model formulas, which are images missing from the text, and the feature scaling used for the matched-grasp distance.
- **Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. It does not say what to do when the paper's method needs R (lme4, emmeans) and the entry is Python only. I used statsmodels with z tests and recorded this as a deviation on each outcome.
2. It does not say whether a substitute that the data force on you is a deviation or an assumption. Here the SVD components are absent, so the ridge model is fit to the 28 ROI traces. I recorded it as a deviation, not `assumed`, and fig4c's notes say this may explain the difference.
3. It has no rule for a claim that can be tested only in part. For fig3d, two of the three parts could run on ROIs but the auditory-cortex part could not, so I blocked it.
4. For `measured`, it only covers the case where several readings match. When none matched (fig4d), I recorded the first reading listed.
5. The clock-check recipe (decoding with shifted labels) fits this kind of data poorly. I used the response after real grasp onsets against onsets shifted by up to 4 s, plus the reward-after-grasp delay and the recording end times.

## 4. Runtime and failures

- The notebook takes about 21 minutes in a clean environment: 12 minutes streaming the files and 7 fitting the ridge models, with peak memory around 1.4 GB. It ran twice and passed both times with identical numbers.
- `runtime_minutes` in `entry.yaml` says 25 (I set it before the final run); the actual time was 21.
- `date -u` did not keep up with real time: a step I timed at 930 s moved the clock by about a minute. The last reading was 06:06.
- During development the helper hit a singular-matrix error in the mixed model and NaN ROI traces broke the ridge fit; both are fixed in `stroke.py`.
- Nothing failed in the final runs.

Files are in `entries/panzeri-2025/` and `attempts/`:
- `entries/panzeri-2025/reproduce_panzeri_2025.ipynb`
- `entries/panzeri-2025/stroke.py`
- `attempts/panzeri-2025-01.yaml`

## End of run

69 turns, 110 minutes, $6.23 at API prices, result: success.
