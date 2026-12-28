# millman-2020 · author · run 48650154319

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries attempts claims paper tools; wc -l docs/protocol.md README.md docs/design.md
```

```
Thu Dec 10 21:29:27 UTC 2026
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
[... 1299 more lines not kept]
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
cat claims/millman-2020.yaml; cat papers/datasets/millman-2020.yaml; ls questions | grep millman; ls papers/author-notes 2>/dev/null | grep millman
```

```
<persisted-output>
Output too large (46.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/bi752rqe5.txt

Preview (first 2KB):
# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
# were read.
#
# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
# claim takes an expected value from them.
#
# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/millman-2020.yaml"
}
```

```
1	# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
2	# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
5	# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
6	# were read.
7	#
8	# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
9	# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
10	# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
11	# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
12	# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
13	# claim takes an expected value from them.
14	#
15	# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
16	# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
17	# license"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),
18	# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and
19	# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, "updated to python 3.7"), adds
20	# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -80; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat papers/datasets/millman-2020.yaml; ls questions | grep -i millman; ls docs/archives; cat schemas/* | head -5; ls schemas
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
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; cat docs/archives/dandi.md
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
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s https://api.dandiarchive.org/api/dandisets/000039/ | head -c 1500; echo; curl -s "https://api.dandiarchive.org/api/dandisets/000039/versions/" | python3 -m json.tool | head -60; curl -sI https://github.com/AllenInstitute/Contrast_Analysis | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s "https://api.dandiarchive.org/api/dandisets/000039/versions/0.230223.1216/assets/?page_size=200" > assets.json && python3 -c "
import json;d=json.load(open('assets.json'));print(d['count'])
for a in d['results'][:200]: print(a['path'],a['size']//1e6)
" | head -110; git clone -q https://github.com/AllenInstitute/Contrast_Analysis.git ca && cd ca && git log --oneline | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ca && ls -la; head -5 targeted_manifest.csv; wc -l targeted_manifest.csv duplicate_rois.csv; head -5 duplicate_rois.csv; grep -n -i "dandi\|000039\|zenodo\|figshare\|github" paper/*.txt | head; python3 -c "import pynwb,h5py,remfile,sklearn,statsmodels;print(pynwb.__version__)"; which uv
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pynwb h5py remfile numpy pandas scipy scikit-learn statsmodels matplotlib jupyter nbconvert ipykernel 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"; curl -s "https://api.dandiarchive.org/api/dandisets/000039/versions/0.210902.2328/assets/?page_size=200" > assets_old.json; python - <<'E'
import json
a={x['path']:(x['blob'] if 'blob' in x else x.get('asset_id'),x['size']) for x in json.load(open('assets.json'))['results']}
b={x['path']:(x['blob'] if 'blob' in x else x.get('asset_id'),x['size']) for x in json.load(open('assets_old.json'))['results']}
print(set(a)==set(b), sum(a[k][1]==b[k][1] for k in a), list(json.load(open('assets.json'))['results'][0].keys()))
print(sum(a[k][0]==b[k][0] for k in a))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL "https://api.dandiarchive.org/api/dandisets/000039/versions/0.210902.2328/assets/?page_size=200" > assets_old.json; head -c 300 assets_old.json; . dev/bin/activate; python - <<'E'
import json
A=json.load(open('assets.json'))['results'];B=json.load(open('assets_old.json'))['results']
print(A[0])
a={x['path']:x for x in A}; b={x['path']:x for x in B}
print(set(a)==set(b), sum(a[k]['size']==b[k]['size'] for k in a), sum(a[k]['asset_id']==b[k]['asset_id'] for k in a))
E
```

Result: the fetched text is not kept.

**Agent**

Setting up: the dandiset has two published versions (0.210902.2328 and 0.230223.1216), 100 NWB files, 22.6 GB. Now opening one file to list its contents.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; python - <<'E'
import json,remfile,h5py,pynwb,time
A=json.load(open('assets.json'))['results']
x=[a for a in A if a['path'].endswith('770235078_behavior+ophys.nwb')][0]
url=f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
t=time.time()
f=h5py.File(remfile.File(url),'r')
io=pynwb.NWBHDF5IO(file=f,load_namespaces=True);n=io.read()
print(n)
print(n.subject); print(n.session_description, n.experiment_description if hasattr(n,'experiment_description') else '')
print(n.lab_meta_data if hasattr(n,'lab_meta_data') else '')
for k,v in n.processing.items():
  print('MOD',k)
  for kk,vv in v.data_interfaces.items(): print('  ',kk,type(vv).__name__)
print(n.acquisition.keys(), n.stimulus.keys(), n.intervals.keys() if n.intervals else None)
def walk(g,p=''):
  for k in g:
    o=g[k]
    if isinstance(o,h5py.Dataset): print(p+'/'+k,o.shape,o.dtype, dict((a,str(o.attrs[a])[:60]) for a in o.attrs if a not in ('namespace','object_id','neurodata_type')))
    else: walk(o,p+'/'+k)
walk(f)
print(time.time()-t)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/remfile/RemFile.py", line 104, in __init__
    self.length = _get_content_length(
                  ~~~~~~~~~~~~~~~~~~~^
        _get_url_str(self._url), verbose=verbose, timeout=timeout
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/remfile/RemFile.py", line 402, in _get_content_length
    raise e
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/remfile/RemFile.py", line 392, in _get_content_length
    raise Exception(message)
Exception: Error getting file length: 503 Service Unavailable
```

**Agent calls Bash**

```bash
cd $TMPDIR && for i in 1 2 3; do curl -s -o /dev/null -w "%{http_code}\n" https://api.dandiarchive.org/api/dandisets/000039/; sleep 2; done; python3 -c "
import json;A=json.load(open('assets.json'))['results'];print(A[0])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sI https://dandiarchive.s3.amazonaws.com/blobs/d65/56a/d6556ad0-7d15-4e5c-a356-19faaee8429f | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; python - <<'E' 2>&1 | grep -v Warning
import json,remfile,h5py,pynwb,time
A=json.load(open('assets.json'))['results']
x=[a for a in A if a['path'].endswith('770235078_behavior+ophys.nwb')][0]
b=x['blob'];url=f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"
t=time.time()
f=h5py.File(remfile.File(url),'r')
def walk(g,p=''):
  for k in g:
    o=g[k]
    if isinstance(o,h5py.Dataset): print(p+'/'+k,o.shape,o.dtype, dict((a,str(o.attrs[a])[:80]) for a in o.attrs if a not in ('namespace','object_id','neurodata_type')), (o[()] if o.shape==() else ''))
    else: walk(o,p+'/'+k)
walk(f)
print(time.time()-t)
E
```

```
<persisted-output>
Output too large (142.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b1nrntzzr.txt

Preview (first 2KB):
/file_create_date (1,) object {} 
/general/optophysiology/imaging_plane_1/description () object {} b'imaging_plane_1'
/general/optophysiology/imaging_plane_1/excitation_lambda () float64 {} 910.0
/general/optophysiology/imaging_plane_1/imaging_rate () float64 {} 30.0
/general/optophysiology/imaging_plane_1/indicator () object {} b'GCaMP6f'
/general/optophysiology/imaging_plane_1/location () object {} b'area: VISal,depth: 275'
/general/optophysiology/imaging_plane_1/optical_channel/description () object {} b'description'
/general/optophysiology/imaging_plane_1/optical_channel/emission_lambda () float64 {} 480.0
/general/optophysiology/imaging_plane_1/reference_frame () object {} b'Intrinsic imaging home'
/general/session_id () object {} b'770235078'
/general/subject/age () object {} b'16W'
/general/subject/description () object {} b'20181030_414205_Contrast'
/general/subject/genotype () object {} b'Sst-IRES-Cre/wt;Ai148(TIT2L-GC6f-ICL-tTA2)/wt'
/general/subject/sex () object {} b'F'
/general/subject/species () object {} b'Mus musculus'
/general/subject/subject_id () object {} b'760696809'
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b1nrntzzr.txt; grep -v "image_mask\|/pixel_mask" $F | cut -c1-250 | awk 'length<250' | grep -v "^/processing/.*/[0-9]" | head -80; wc -l $F
```

```
/file_create_date (1,) object {} 
/general/optophysiology/imaging_plane_1/description () object {} b'imaging_plane_1'
/general/optophysiology/imaging_plane_1/excitation_lambda () float64 {} 910.0
/general/optophysiology/imaging_plane_1/imaging_rate () float64 {} 30.0
/general/optophysiology/imaging_plane_1/indicator () object {} b'GCaMP6f'
/general/optophysiology/imaging_plane_1/location () object {} b'area: VISal,depth: 275'
/general/optophysiology/imaging_plane_1/optical_channel/description () object {} b'description'
/general/optophysiology/imaging_plane_1/optical_channel/emission_lambda () float64 {} 480.0
/general/optophysiology/imaging_plane_1/reference_frame () object {} b'Intrinsic imaging home'
/general/session_id () object {} b'770235078'
/general/subject/age () object {} b'16W'
/general/subject/description () object {} b'20181030_414205_Contrast'
/general/subject/genotype () object {} b'Sst-IRES-Cre/wt;Ai148(TIT2L-GC6f-ICL-tTA2)/wt'
/general/subject/sex () object {} b'F'
/general/subject/species () object {} b'Mus musculus'
/general/subject/subject_id () object {} b'760696809'
/identifier () object {} b'770650288'
/intervals/epochs/contrast (1176,) float64 {'description': 'no description'} 
/intervals/epochs/direction (1176,) float64 {'description': 'no description'} 
/intervals/epochs/id (1176,) int64 {} 
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; sed -n 1,400p paper/10.7554-elife.55130.txt | grep -n "" | awk -F: '$1>=1' | cut -c1-2000 | sed -n '1,80p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## " paper/10.7554-elife.55130.txt | sed -n '1,200p' | awk -F: '$1>80' | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '245,316p' paper/10.7554-elife.55130.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/ca && cat contrast_utils.py | head -330
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  9 16:44:52 2019

@author: dan
"""

import os, sys
import numpy as np
import pandas as pd
import h5py

import simplejson

def center_of_mass_for_list(response_list):
    
    center_of_mass = []
    for i,condition_responses in enumerate(response_list):
        peak_dir, peak_con = get_peak_conditions(condition_responses)
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; python - <<'E' 2>&1 | grep -v Warn
import json,remfile,h5py,numpy as np
A=json.load(open('assets.json'))['results']
x=[a for a in A if a['path'].endswith('770235078_behavior+ophys.nwb')][0]
b=x['blob'];url=f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"
f=h5py.File(remfile.File(url),'r')
ep=f['intervals/epochs']
st=ep['start_time'][:];sp=ep['stop_time'][:]
print(st[:10],sp[:10]); print(np.unique(sp-st,return_counts=True))
print(np.unique(ep['contrast'][:],return_counts=True)); print(np.unique(ep['direction'][:],return_counts=True))
print(np.unique(ep['spatial_frequency'][:]),np.unique(ep['temporal_frequency'][:]))
print(ep['tags'][:5], ep['timeseries'][:3])
ts=f['processing/stimulus/timestamps/data'][:5],f['processing/stimulus/timestamps/timestamps'][:5]; print(ts)
p='processing/brain_observatory_pipeline/'
t=f[p+'Fluorescence/DfOverF/timestamps'][:]; print(t[:5],t[-1],np.diff(t)[:3])
for k in ['l0_events/dff_events','l0_events/true_false_events']:
  d=f[p+k+'/data'][:]; print(k,d.shape,(d>0).mean(0),np.unique(d[:,0])[:10],d.max(0))
d1=f[p+'l0_events/dff_events/data'][:];d2=f[p+'l0_events/true_false_events/data'][:]
print('same?',np.allclose(d1,d2), np.corrcoef(d1[:,0],d2[:,0])[0,1])
r=f[p+'RunningBehavior/running_speed/data'][:];print(np.nanmin(r),np.nanmax(r),np.isnan(r).sum())
print(f['units/cell_id'][:],f['processing/brain_observatory_pipeline/Fluorescence/DfOverF/rois'][:])
print(list(f['processing/brain_observatory_pipeline/ImageSegmentation/PlaneSegmentation'].keys()))
print(list(f['units'].keys()))
E
```

```
[ 435.  526.  616.  707.  797.  888.  978. 1069. 1159. 1250.] [ 495.  586.  676.  767.  857.  948. 1038. 1129. 1219. 1310.]
(array([59., 60., 61., 77.]), array([ 115, 1057,    3,    1]))
(array([0.05, 0.1 , 0.2 , 0.4 , 0.6 , 0.8 ,  nan]), array([192, 192, 192, 192, 192, 192,  24]))
(array([  0.,  45.,  90., 135., 180., 225., 270., 315.,  nan]), array([144, 144, 144, 144, 144, 144, 144, 144,  24]))
[0.04  nan] [ 1. nan]
[b'stimulus_epoch' b'stimulus_epoch' b'stimulus_epoch' b'stimulus_epoch'
 b'stimulus_epoch'] [(0, 1, <HDF5 object reference>) (1, 1, <HDF5 object reference>)
 (2, 1, <HDF5 object reference>)]
(array([435., 526., 616., 707., 797.]), array([435., 526., 616., 707., 797.]))
[6.6344  6.66757 6.70074 6.73391 6.76709] 3560.13848 [0.03317 0.03317 0.03317]
l0_events/dff_events (107115, 3) [0.49633571 0.52023526 0.49608365] [-0.36523678 -0.34844891 -0.34513101 -0.34474229 -0.33227894 -0.32933986
 -0.32750774 -0.32213715 -0.32096118 -0.32058254] [1.51398588 3.20018156 0.4414118 ]
l0_events/true_false_events (107115, 3) [0.00523736 0.00588153 0.00397703] [0.         0.13305692 0.13353023 0.13408667 0.13440075 0.13460448
 0.13464095 0.13472208 0.13480541 0.13493902] [0.82143093 1.38472235 0.28799545]
same? False 0.21000854685549367
-13.136587472137546 8.567009379591697 299
[770687116 770687128 770687137] [0 1 2]
['id', 'image_mask', 'imaging_plane', 'neuropil_r', 'reference_images']
['cell_id', 'id', 'pos_x', 'pos_y']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; cat > survey.py <<'E'
import json,remfile,h5py,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
A=json.load(open('assets.json'))['results']
def one(a):
    b=a['blob'];url=f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"
    f=h5py.File(remfile.File(url),'r')
    p='processing/brain_observatory_pipeline/'
    g=lambda k: f[k][()].decode() if isinstance(f[k][()],bytes) else f[k][()]
    ev=f[p+'l0_events/true_false_events/data']
    ep=f['intervals/epochs/start_time']
    c=f['intervals/epochs/contrast'][:]
    return dict(path=a['path'],subject=g('general/subject/subject_id'),session=g('general/session_id'),identifier=g('identifier'),
      genotype=g('general/subject/genotype'),location=g('general/optophysiology/imaging_plane_1/location'),
      n_cells=ev.shape[1],n_frames=ev.shape[0],chunks=str(ev.chunks),comp=str(ev.compression),n_epochs=ep.shape[0],n_blank=int(np.isnan(c).sum()),
      start=g('session_start_time'),n_ts=f[p+'Fluorescence/DfOverF/timestamps'].shape[0],desc=g('general/subject/description'),age=g('general/subject/age'))
with ThreadPoolExecutor(8) as ex: rows=list(ex.map(one,A))
df=pd.DataFrame(rows);df.to_csv('survey.csv',index=False)
pd.set_option('display.width',250);pd.set_option('display.max_rows',200);pd.set_option('display.max_colwidth',60)
print(df.drop(columns=['path']).sort_values(['genotype','location']).to_string())
E
time python survey.py 2>&1 | grep -v Warn
```

```
subject    session identifier                                                 genotype                location  n_cells  n_frames chunks  comp  n_epochs  n_blank                             start    n_ts                                            desc    age
24  765991985  788605284  789326862  Cux2-CreERT2/wt;Camk2a-CreERT2/wt;Ai93(TITL-GCaMP6f)/wt  area: VISal,depth: 175       35    106875   None  None      1176       24  2018-11-30T16:23:54.093000-08:00  106875                  20181130_422019_TargetContrast  P109D
30  765991985  789682189  790132721  Cux2-CreERT2/wt;Camk2a-CreERT2/wt;Ai93(TITL-GCaMP6f)/wt   area: VISp,depth: 175       87    106884   None  None      1176       24  2018-12-03T16:20:14.077000-08:00  106884                   20181203_422019_TargetCotrast  P109D
29  765991985  791120861  791444592  Cux2-CreERT2/wt;Camk2a-CreERT2/wt;Ai93(TITL-GCaMP6f)/wt  area: VISrl,depth: 175       54    106874   None  None      1176       24  2018-12-06T16:22:21.237000-08:00  106874                  20181206_422019_TargetContrast  P109D
11  772622312  806050255  806437512      Cux2-CreERT2/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP6f)/wt  area: VISal,depth: 175      198    107113   None  None      1176       24  2019-01-09T19:18:34.521000-08:00  107113                        20190109_423242_contrast  P130D
32  699590236  712155740  712178881      Cux2-CreERT2/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP6f)/wt  area: VISal,depth: 175       97     65459   None  None       720       29  2018-06-20T23:40:21.501000-07:00   65459    20180620_390319_VISal_175um_2P2_VCTEContrast  P136D
43  769316535  802473591  802618625      Cux2-CreERT2/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP6f)/wt  area: VISal,depth: 175       24    107121   None  None      1176       24  2019-01-02T22:20:48.193000-08:00  107121        20190102_422893_VISal_175um_2P2_Contrast  P132D
75  746926904  764555173  764969257      Cux2-CreERT2/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP6f)/wt  area: VISal,depth: 175       51    107134   None  None   
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; python - <<'E'
import pandas as pd
m=pd.read_csv('ca/targeted_manifest.csv'); s=pd.read_csv('survey.csv')
print(m.genotype_name.value_counts()); print(m.ophys_session_id.duplicated().sum())
mp=m[m.targeted_structure=='VISp']
print(mp.groupby('genotype_name').agg(n=('ophys_session_id','nunique'),mice=('specimen_id','nunique')))
s['area']=s.location.str.extract(r'area: (\w+)');s['depth']=s.location.str.extract(r'depth: (\d+)').astype(int)
j=m.merge(s,left_on='ophys_session_id',right_on='session',how='outer',indicator=True)
print(j._merge.value_counts())
print(j[j._merge!='both'][['ophys_session_id','session','genotype_name','targeted_structure','area']])
jb=j[j._merge=='both']
print('exp id match',(jb.ophys_experiment_id==jb.identifier).mean(), 'specimen',(jb.specimen_id==jb.subject).mean(),'area',(jb.targeted_structure==jb.area).mean(),'depth',(jb.imaging_depth==jb.depth).mean())
print(jb[(jb.targeted_structure!=jb.area)|(jb.imaging_depth!=jb.depth)][['ophys_session_id','genotype_name','targeted_structure','area','imaging_depth','depth','desc']])
d=pd.read_csv('ca/duplicate_rois.csv');print(d.groupby('session_ID').is_duplicate.agg(['size','sum']))
E
```

```
genotype_name
Cux2-CreERT2       35
Sst-IRES-Cre       33
Rorb-IRES2-Cre     16
Vip-IRES-Cre        6
Ntsr1-Cre_GN220     6
Rbp4-Cre_KL100      4
Camk2a-CreERT2      3
Name: count, dtype: int64
3
                 n  mice
genotype_name           
Camk2a-CreERT2   1     1
Cux2-CreERT2     8     5
Ntsr1-Cre_GN220  6     4
Rbp4-Cre_KL100   4     3
Rorb-IRES2-Cre   4     3
Sst-IRES-Cre     8     5
Vip-IRES-Cre     6     3
_merge
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate; python - <<'E'
import pandas as pd
pd.set_option('display.width',250)
m=pd.read_csv('ca/targeted_manifest.csv')
print(m[m.ophys_session_id.duplicated(keep=False)][['ophys_session_id','genotype_name','targeted_structure','imaging_depth','ophys_experiment_id','specimen_id']])
print(m[(m.targeted_structure=='VISp')&(m.genotype_name.str.startswith('Cux2'))][['ophys_session_id','specimen_id','imaging_depth','date_of_acquisition']])
print(m[(m.genotype_name.str.startswith('Camk2a'))][['ophys_session_id','specimen_id','targeted_structure','date_of_acquisition']])
E
```

```
ophys_session_id   genotype_name  ...  ophys_experiment_id  specimen_id
77          788605284  Camk2a-CreERT2  ...            789326862    765991985
78          788605284    Cux2-CreERT2  ...            789326862    765991985
90          789682189  Camk2a-CreERT2  ...            790132721    765991985
91          789682189    Cux2-CreERT2  ...            790132721    765991985
101         791120861  Camk2a-CreERT2  ...            791444592    765991985
102         791120861    Cux2-CreERT2  ...            791444592    765991985

[6 rows x 6 columns]
    ophys_session_id  specimen_id  imaging_depth  date_of_acquisition
33         728188287    710318403            175  2018-08-01 15:11:39
38         724712005    699590236            175  2018-07-25 20:21:47
39         727153911    699590236            175  2018-07-30 21:01:37
51         763196272    745634050            175  2018-10-12 19:56:58
53         762656639    745634050            175  2018-10-11 20:10:34
72         791869626    769316535            175  2018-12-07 22:55:34
91         789682189    765991985            175  2018-12-03 16:02:36
97         790636906    769316535            175  2018-12-05 02:40:58
     ophys_session_id  specimen_id targeted_structure  date_of_acquisition
77          788605284    765991985              VISal  2018-11-30 16:12:32
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/ca && cat chisq_categorical.py | sed -n 1,200p | grep -v "^\s*#" | grep -v "^\s*$" | head -150
```

```
Thu Dec 10 21:43:06 UTC 2026
"""
Created on Wed Jun  5 15:52:22 2019
@author: dan
"""
import numpy as np
def chisq_from_stim_table(stim_table,
                          columns,
                          mean_sweep_events,
                          num_shuffles=1000,
                          verbose=False):
    sweep_categories = stim_table_to_categories(stim_table,columns,verbose=verbose)
    p_vals = compute_chi_shuffle(mean_sweep_events,sweep_categories,num_shuffles=num_shuffles)
    return p_vals
def compute_chi_shuffle(mean_sweep_events,
                        sweep_categories,
                        num_shuffles=1000):
    (num_sweeps,num_cells) = np.shape(mean_sweep_events) 
    assert len(sweep_categories) == num_sweeps
    sweep_categories_dummy = make_category_dummy(sweep_categories)
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && sed -n 1,400p contrast_metrics.py | grep -v "^\s*$"
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  9 16:54:03 2019
@author: dan
"""
import os
import numpy as np
from contrast_utils import grating_params, load_sweep_table, load_mean_sweep_events, get_peak_conditions
import chisq_categorical as chi
def compute_error_curve(pooled_responses,use_CI=False):
    (num_cells,num_conditions) = np.shape(pooled_responses)
    means = np.nanmean(pooled_responses,axis=0)
    errors = np.zeros((2,num_conditions))
    if use_CI:
        CI_LB, CI_UB = compute_CI(pooled_responses,allow_nans=True)
        errors[0] = means - CI_LB
        errors[1] = CI_UB - means
    else:
        SEMs = np.nanstd(pooled_responses,axis=0) / np.sqrt(np.sum(np.isfinite(pooled_responses),axis=0))
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -v "^\s*$" contrast_decoder.py | sed -n 1,200p; grep -v "^\s*$" contrast_model_selection.py | sed -n 1,330p
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 16 21:50:28 2020
@author: danielm
"""
import os
import numpy as np
from matplotlib import pyplot as plt
from sklearn.svm import SVC
from sklearn import model_selection
from contrast_utils import shorthand, grating_params, dataset_params, get_sessions, get_cre_colors, load_sweep_table, load_mean_sweep_running
def decode_direction_from_running(df,savepath,save_format='svg'):
    directions,contrasts = grating_params()
    running_dict = {}
    areas, cres = dataset_params()
    for area in ['VISp']:
        for cre in cres:
            celltype = shorthand(area)+ ' ' + shorthand(cre)
            session_IDs = get_sessions(df,area,cre)
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "def \|MIN\|>= *3\|num_sig\|sig_cells\|p_vals\|< *0.01\|SIG\|blank\|cres\[" contrast_running.py | head -80
```

```
19:def plot_from_curve_dict(curve_dict,pass_type,area,cre,num_sessions,savepath):
36:    contrast_labels = ['blank','5','10','20','40','60','80']
39:    direction_labels = ['blank ','-135','-90','-45','0','45','90','135','180']
40:    pref_labels = ['blank ','-135','-90','-45','0','45','90','135','180']
44:    inset_direction_labels = ['blank','-90','0','90','180']
46:    inset_pref_labels = ['blank','-90','0','90','180']
135:def plot_pooled_mat(pooled_mat,area,cre,pass_str,savepath):
165:    cbar.set_label('Event magnitude per second (%), blank subtracted', 
171:def make_errorbars_plot_running(run_responses,
297:def plot_peak_response_distribution(run_aligned_pooled_low,
318:    resp_dict = add_group_to_dict(resp_dict,run_aligned_pooled_low,BLANK_IDX,'run blank')
319:    resp_dict = add_group_to_dict(resp_dict,stat_aligned_pooled_low,BLANK_IDX,'stat blank') 
340:                  ('run blank',''),
341:                  ('stat blank',''),
351:    colors = ['#9f9f9f']#blanks
374:            if group.find('blank')!=-1:
387:            resp_df['cre'][curr_cell] = 'blank'
416:def plot_quartiles(ax,dist,x_pos,width=0.4):
431:def get_quartile(frac,dist):
438:def add_group_to_dict(resp_dict,responses,condition_idx,group_name) :
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "def plot_tuning_split_by_run_state" -A 90 contrast_running.py | head -120; sed -n 440,510p contrast_running.py
```

```
return resp_dict                             

def populate_curve_dict(curve_dict,responses,blank,cell_idx,curve_str,peak_dir):
    
    contrast_responses = select_peak_direction(responses,peak_dir)
    aligned_responses = align_to_prefDir(responses,peak_dir)
    
    curve_dict = add_to_curve_dict(curve_dict,'conXdir',curve_str,'',responses,blank,cell_idx)
    curve_dict = add_to_curve_dict(curve_dict,'contrast',curve_str,'',contrast_responses,blank,cell_idx)
    curve_dict = add_to_curve_dict(curve_dict,'direction',curve_str,'low',responses,blank,cell_idx)
    curve_dict = add_to_curve_dict(curve_dict,'aligned',curve_str,'low',aligned_responses,blank,cell_idx)
    curve_dict = add_to_curve_dict(curve_dict,'direction',curve_str,'high',responses,blank,cell_idx)
    curve_dict = add_to_curve_dict(curve_dict,'aligned',curve_str,'high',aligned_responses,blank,cell_idx)
    
    return curve_dict
    
def add_to_curve_dict(curve_dict,
                      curve_type,
                      curve_str,
                      contrast_regime,
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "run_state\|def \|is_run\|peak_dir\|sig\|num_cells\b" contrast_running.py | sed -n 1,60p; grep -n "def plot_tuning_split_by_run_state" contrast_*.py
```

```
16:from contrast_utils import shorthand, grating_params, get_cre_colors, select_peak_direction, align_to_prefDir
19:def plot_from_curve_dict(curve_dict,pass_type,area,cre,num_sessions,savepath):
135:def plot_pooled_mat(pooled_mat,area,cre,pass_str,savepath):
171:def make_errorbars_plot_running(run_responses,
205:    (num_cells,num_conditions) = np.shape(run_responses)
284:        ax.text(x_values[4],0.9*max_y,'n = '+str(num_cells)+' ('+str(num_sessions)+')',fontsize=11,horizontalalignment='center')
297:def plot_peak_response_distribution(run_aligned_pooled_low,
323:    for run_state in ['run','stat']:
326:            if run_state=='run' and contrast==0.05:
328:            elif run_state=='run' and contrast==0.8:
330:            elif run_state=='stat' and contrast==0.05:
336:                group_name = run_state + ' ' + str(direction) + ' ' + str(int(100*contrast)) + '%'
344:    for run_state in ['run','stat']:
347:                plot_order.append((run_state + ' ' + str(direction) + ' ' + str(int(100*contrast)) + '%',''))
366:            num_cells = len(resp_mag)
367:            resp_df['Response to Preferred Direction'][curr_cell:(curr_cell+num_cells)] = resp_mag
368:            resp_df['cre'][curr_cell:(curr_cell+num_cells)] = cre_name
369:            resp_df['cell_type'][curr_cell:(curr_cell+num_cells)] = group
370:            curr_cell += num_cells
416:def plot_quartiles(ax,dist,x_pos,width=0.4):
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && sed -n 845,960p contrast_analysis.py; grep -n "def dataset_params" -A 8 contrast_utils.py; grep -n "def grating_params" -A 6 contrast_utils.py
```

```
def plot_tuning_split_by_run_state(df,savepath):
    
    running_threshold = 1.0# cm/s
    directions,contrasts = grating_params()
    
    MIN_SESSIONS = 3
    MIN_CELLS = 3#per session
    
    areas, cres = dataset_params()
    for area in areas:
        for cre in cres[:4]:
    
            session_IDs = get_sessions(df,area,cre)
            num_sessions = len(session_IDs)
            
            if num_sessions >= MIN_SESSIONS:
            
                curve_dict = {}
                num_sessions_included = 0
                for i_session,session_ID in enumerate(session_IDs):
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "def \|np.arange\|linspace\|range(\|dt\b\|dt =\|T =\|num_steps\|__main__" SSN_flexible_size.py | head -90
```

```
12:def white_board():
24:def run_main_condition(savepath,save_format='svg'):
34:    input_strengths = np.linspace(0., Max_input,N_input_steps+1)
71:def VIP_SST_scale(W,net,savepath,steps_per_input=10):
75:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
77:    VIP_SST_scale = np.round(np.linspace(0.0,1.5,num=16),decimals=3)
117:                                   np.round(np.linspace(0.0,1.0,6),1),
123:                                   y_tick_vals = np.arange(0,100,20),
129:                                   np.round(np.linspace(0.0,1.0,6),1),
135:                                   y_tick_vals = np.arange(0,100,20),
141:                                   np.round(np.linspace(0.0,1.0,6),1),
147:                                   y_tick_vals = np.arange(0,100,20),
153:                                   np.round(np.linspace(0.0,1.0,6),1),
159:                                   y_tick_vals = np.arange(0,100,20),
169:                                np.round(np.linspace(0.0,1.0,6),1),
175:                                y_tick_vals = np.arange(0,100,20),
178:def PV_SST_ratio(W,net,savepath,steps_per_input=100):
182:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
184:    PV_SST_ratio = np.round(np.linspace(0.0,1.0,num=21),decimals=3)
248:                                   np.round(np.linspace(0.0,1.0,6),1),
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && git rev-parse HEAD; sed -n 24,70p SSN_flexible_size.py; sed -n 546,600p SSN_flexible_size.py; sed -n 719,750p SSN_flexible_size.py
```

```
2994d41e793a06b293a0e8fcecd6722ad2fd3585
def run_main_condition(savepath,save_format='svg'):
    
    W = get_W()
    
    net = init_net()
    stim_oris = [0,30,60,90,-60,-30]

    Max_input = 80.0
    steps_per_input_strength = 10
    N_input_steps = int(steps_per_input_strength*Max_input)
    input_strengths = np.linspace(0., Max_input,N_input_steps+1)
    
    rates,currents = single_run(net,
                            W,
                            input_strengths,
                            stimulus_oris=stim_oris)
    
    plot_connection_distributions(net,W,savepath,save_format=save_format)
    
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/millman-2020 && ls -la entries/millman-2020; cat entries/fouke-2025/README.md | head -40; python3 tools/entry.py --help 2>&1 | head -20
```

```
total 24
drwxr-xr-x   2 runner runner  4096 Dec 10 21:44 .
drwxr-xr-x 399 runner runner 20480 Dec 10 21:44 ..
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
[... 37 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/millman-2020/millman.py",
 "content": "\"\"\"Loading and measures for Millman et al. (2020), eLife 9:e55130, on DANDI:000039.\n\nEach NWB file of the dandiset is streamed from the archive's S3 store at the pinned version\n(VERSION). Nothing is written to disk.\n\nWhere parameters come from:\n- The trial response is the mean of the cell's L0 event series over the frames of the trial,\n  from the epoch's start frame to its stop frame (claims file, shared method; paper, Results\n  paragraph 2, \"mean event magnitude per second\"; code 2994d41 load_mean_sweep_events). The\n  code reads `l0_events/true_false_events`, which holds the event magnitudes despite its name;\n  `dff_events` holds a dense signal with negative values (see the notebook's finding cells).\n- The epoch table's start_time and stop_time are frame indices into the imaging series, as the\n  code uses them (load_mean_sweep_events takes int(Start) as a frame), although the table says\n  seconds.\n- Running trials: mean running speed over the trial frames >= 1 cm/s (Methods, Stimulus tuning\n  conditioned on locomotion behavior).\n- Responsiveness: the chi-square test of the Methods (Statistical test for responsiveness), with\n  O the mean response per condition and E the grand mean per presentation, p against shuffles\n  drawn with replacement across all presentations, p < 0.01; the code's variant sums responses\n  per condition with E scaled to the trial count and uses 1000 shuffles (chisq_categorical.py).\n  The Methods' 200,000 shuffles are run in two stages (a standard choice that cannot change the\n  outcome beyond a negligible probability): 10,000 shuffles for every cell, then 200,000 for\n  each cell whose 10,000-shuffle p is not clearly on one side of 0.01 (its 99.99% binomial\n  interval contains 0.01).\n- Duplicate ROIs: dropped as the code's duplicate_rois.csv flags them (Methods, Two-photon\n  imaging: \"only data from the first imaging session for each cell was analyzed\").\n- Suppression by contrast: code contrast_metrics.py test_SbC and compute_blank_subtracted_NLL\n  (200,000 bootstrap draws); the legend's reading tests the mean over all directions at 80%.\n- Preferred direction at a contrast with ties split equally (code\n  calc_pref_direction_dist_by_contrast); null bound for the vector sum as in code 2994d41\n  uniform_direction_vector_sum, and the c7ddda1 95th percentile as a variant.\n- Model selection: code 2994d41 contrast_model_selection.py, ported as it is (slope 10, bounds,\n  starting values, bootstrapped likelihood with 1000 shuffles per contrast, AIC with k = 3, 3, 4).\n- Running split: code contrast_metrics.py condition_response_running (at least four running and\n  four stationary trials per condition) and contrast_analysis.py plot_tuning_split_by_run_state\n  (at least three responsive cells per session, three sessions per line).\n\"\"\"\n\nimport json\nimport time\nimport urllib.request\nimport io\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nfrom scipy.optimize import least_squares\nfrom scipy.stats import beta\n\nDANDISET = \"000039\"\nVERSION = \"0.230223.1216\"\nAPI = \"https://api.dandiarchive.org/api\"\nS3 = \"https://dandiarchive.s3.amazonaws.com/blobs\"\n\nCODE_COMMIT = \"2994d41e793a06b293a0e8fcecd6722ad2fd3585\"\nCODE_RAW = f\"https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/{CODE_COMMIT}\"\n\nDIRECTIONS = np.arange(0, 360, 45)\nCONTRASTS = np.array([0.05, 0.1, 0.2, 0.4, 0.6, 0.8])\nLINES = [\"Vip\", \"Sst\", \"Cux2\", \"Rorb\", \"Rbp4\", \"Ntsr1\"]\nCRE = {\"Vip\": \"Vip-IRES-Cre\", \"Sst\": \"Sst-IRES-Cre\", \"Cux2\": \"Cux2-CreERT2\",\n       \"Rorb\": \"Rorb-IRES2-Cre\", \"Rbp4\": \"Rbp4-Cre_KL100\", \"Ntsr1\": \"Ntsr1-Cre_GN220\"}\nPIPE = \"processing/brain_observatory_pipeline/\"\nRUN_THRESHOLD = 1.0  # cm/s, Methods\nSIG = 0.01  # Methods, chi-square p threshold\nLAGS = (-90, -60, -30, 0, 15, 30, 60, 90)  # frames, for the clock check (a standard choice)\n\n\ndef _get(url, tries=8):\n    for i in range(tries):\n        try:\n            with urllib.request.urlopen(url, timeout=120) as r:\n                return r.read()\n        except Exception as e:  # the archive's API is sometimes unavailable for a while\n            if i == tries - 1:\n                raise\n            time.sleep(15 * (i + 1))\n\n\ndef list_assets(version=VERSION):\n    \"\"\"Asset list of the pinned version, with each file's S3 address.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200\"\n    rows = []\n    while url:\n        d = json.loads(_get(url))\n        rows += d[\"results\"]\n        url = d[\"next\"]\n    df = pd.DataFrame(rows)\n    df[\"url\"] = [f\"{S3}/{b[:3]}/{b[3:6]}/{b}\" for b in df[\"blob\"]]\n    return df[[\"path\", \"asset_id\", \"blob\", \"size\", \"url\"]]\n\n\ndef code_table(name):\n    \"\"\"A CSV of the paper's code repository, at commit CODE_COMMIT.\"\"\"\n    return pd.read_csv(io.BytesIO(_get(f\"{CODE_RAW}/{name}\")))\n\n\ndef _str(f, key):\n    v = f[key][()]\n    return v.decode() if isinstance(v, bytes) else v\n\n\ndef read_metadata(url):\n    \"\"\"Session metadata and array shapes, without reading the data.\"\"\"\n    with h5py.File(remfile.File(url), \"r\") as f:\n        loc = _str(f, \"general/optophysiology/imaging_plane_1/location\")\n        area, depth = [s.split(\":\")[1].strip() for s in loc.split(\",\")]\n        ev = f[PIPE + \"l0_events/true_false_events/data\"]\n        return dict(session=int(_str(f, \"general/session_id\")),\n                    experiment=int(_str(f, \"identifier\")),\n                    subject=int(_str(f, \"general/subject/subject_id\")),\n                    genotype=_str(f, \"general/subject/genotype\"),\n                    description=_str(f, \"general/subject/description\"),\n                    area=area, depth=int(depth), n_frames=ev.shape[0], n_cells=ev.shape[1],\n                    n_trials=f[\"intervals/epochs/start_time\"].shape[0])\n\n\ndef line_of(genotype):\n    for k, v in CRE.items():\n        if genotype.startswith(v):\n            return k\n    return None\n\n\ndef _trial_means(x, start, stop):\n    \"\"\"Mean of x (frames x cells, or frames) over each trial's frames [start, stop).\"\"\"\n    c = np.concatenate([np.zeros((1,) + x.shape[1:]), np.nancumsum(x, axis=0)], axis=0)\n    n = np.concatenate([[0], np.cumsum(np.isfinite(x if x.ndim == 1 else x[:, 0]))])\n    return (c[stop] - c[start]) / np.maximum(n[stop] - n[start], 1).reshape((-1,) + (1,) * (x.ndim - 1))\n\n\ndef load_session(url, dff_window=False, duplicate=None):\n    \"\"\"Trial table, trial responses (trials x cells), trial running speed, cell ids.\n\n    dff_window: also return dF/F from 30 frames before to 90 after each trial's onset (code\n    2994d41 fluorescence_suppression). duplicate: boolean mask of the code's duplicate ROIs.\n    \"\"\"\n    with h5py.File(remfile.File(url), \"r\") as f:\n        ep = f[\"intervals/epochs\"]\n        trials = pd.DataFrame({\"start\": ep[\"start_time\"][:], \"stop\": ep[\"stop_time\"][:],\n                               \"contrast\": ep[\"contrast\"][:], \"direction\": ep[\"direction\"][:]})\n        trials[\"blank\"] = trials[\"contrast\"].isna()\n        ev = f[PIPE + \"l0_events/true_false_events/data\"][:]\n        run = f[PIPE + \"RunningBehavior/running_speed/data\"][:]\n        ts = f[PIPE + \"Fluorescence/DfOverF/timestamps\"][:]\n        cell_id = f[\"units/cell_id\"][:]\n        dff = f[PIPE + \"Fluorescence/DfOverF/data\"][:] if dff_window else None\n    start = trials[\"start\"].astype(int).values\n    stop = trials[\"stop\"].astype(int).values\n    out = dict(trials=trials, cell_id=cell_id, n_frames=ev.shape[0], frame_rate=1 / np.median(np.diff(ts)))\n    keep = np.ones(ev.shape[1], bool) if duplicate is None else ~np.asarray(duplicate, bool)\n    ev = ev[:, keep]\n    out[\"cell_id\"] = cell_id[keep]\n    out[\"n_duplicates\"] = int((~keep).sum())\n    out[\"mse\"] = _trial_means(ev, start, stop)\n    out[\"running\"] = _trial_means(run, start, stop)\n    out[\"run_nan_frac\"] = float(np.isnan(run).mean())\n    out[\"run_range\"] = (float(np.nanmin(run)), float(np.nanmax(run)))\n    out[\"event_range\"] = (float(ev.min()), float(ev.max()), float((ev > 0).mean()))\n    # the same response measured with the trial windows shifted in time (clock check)\n    lagged = {}\n    for lag in LAGS:\n        s, e = start + lag, stop + lag\n        ok = (s >= 0) & (e <= ev.shape[0])\n        m = np.full((len(start), ev.shape[1]), np.nan)\n        m[ok] = _trial_means(ev, s[ok], e[ok])\n        lagged[lag] = m\n    out[\"lagged\"] = lagged\n    if dff_window:\n        dff = dff[:, keep]\n        idx = start[:, None] + np.arange(-30, 90)[None, :]\n        idx = np.clip(idx, 0, dff.shape[0] - 1)\n        out[\"dff_sweeps\"] = dff[idx]  # trials x 120 frames x cells\n    return out\n\n\n# --- condition responses -------------------------------------------------------------------\n\n\ndef condition_index(trials):\n    \"\"\"Condition of each trial: direction index * 6 + contrast index, 48 for blank.\"\"\"\n    d = np.searchsorted(DIRECTIONS, trials[\"direction\"].fillna(0).values)\n    c = np.searchsorted(np.round(CONTRASTS, 3), np.round(trials[\"contrast\"].fillna(0.05).values, 3))\n    k = d * 6 + c\n    k[trials[\"blank\"].values] = 48\n    return k\n\n\ndef condition_responses(mse, trials):\n    \"\"\"Mean response per condition (cells x 8 x 6) and blank mean (cells).\"\"\"\n    k = condition_index(trials)\n    out = np.zeros((mse.shape[1], 49))\n    for i in range(49):\n        out[:, i] = mse[k == i].mean(axis=0)\n    return out[:, :48].reshape(-1, 8, 6), out[:, 48]\n\n\ndef peak_conditions(cr, rng):\n    \"\"\"Peak direction and contrast index per cell; ties broken at random (code get_peak_conditions).\"\"\"\n    pd_, pc = np.zeros(len(cr), int), np.zeros(len(cr), int)\n    for n in range(len(cr)):\n        w = np.argwhere(cr[n] == np.nanmax(cr[n]))\n        j = 0 if len(w) == 1 else rng.integers(len(w))\n        pd_[n], pc[n] = w[j]\n    return pd_, pc\n\n\n# --- responsiveness ------------------------------------------------------------------------\n\n\ndef _chi(sums, counts, grand, mean_form):\n    if mean_form:  # Methods: O_i mean per condition, E grand mean per presentation\n        O = sums / counts\n        E = grand\n    else:  # code: O_i sum per condition, E_i = count * grand mean\n        O = sums\n        E = counts * grand\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        return np.nansum((E - O) ** 2 / E, axis=-1)\n\n\ndef chisq_pvalues(mse, trials, rng, n_shuffles=1000, mean_form=True, cells=None, batch=50):\n    \"\"\"p of the chi-square statistic against shuffles drawn with replacement across all trials.\"\"\"\n    k = condition_index(trials)\n    T = len(k)\n    onehot = np.zeros((T, 49), np.float32)\n    onehot[np.arange(T), k] = 1\n    counts = onehot.sum(0)\n    X = mse if cells is None else mse[:, cells]\n    X32 = X.astype(np.float32)\n    obs = _chi((X32.T @ onehot), counts, X32.mean(0)[:, None], mean_form)\n    exceed = np.zeros(X.shape[1])\n    done = 0\n    while done < n_shuffles:\n        b = min(batch, n_shuffles - done)\n        idx = rng.integers(T, size=(b, T))\n        R = X32[idx]  # b x T x C\n        sums = np.einsum(\"btc,tk->bck\", R, onehot)\n        grand = R.mean(axis=1)[:, :, None]\n        chi = _chi(sums, counts, grand, mean_form)\n        exceed += (chi > obs[None, :]).sum(0)\n        done += b\n    return exceed / n_shuffles\n\n\ndef chisq_methods(mse, trials, rng, first=10000, full=200000, conf=0.9999):\n    \"\"\"The Methods' test (mean form, 200,000 shuffles), run in two stages (see module docstring).\"\"\"\n    p = chisq_pvalues(mse, trials, rng, n_shuffles=first, mean_form=True)\n    e = np.round(p * first)\n    a = (1 - conf) / 2\n    lo = np.where(e > 0, beta.ppf(a, e, first - e + 1), 0.0)\n    hi = np.where(e < first, beta.ppf(1 - a, e + 1, first - e), 1.0)\n    ambiguous = np.where((lo <= SIG) & (hi >= SIG))[0]\n    if len(ambiguous):\n        p[ambiguous] = chisq_pvalues(mse, trials, rng, n_shuffles=full, mean_form=True,\n                                     cells=ambiguous, batch=20)\n    return p, len(ambiguous)\n\n\n# --- suppression by contrast ---------------------------------------------------------------\n\n\ndef blank_subtracted_percentiles(mse, trials, rng, conditions, n_shuffles=200000, batch=4000):\n    \"\"\"Percentile of each condition's blank-subtracted mean within its bootstrapped null.\n\n    The null draws, with replacement from all of the cell's trials, as many trials as the\n    condition has and as many as the blank has, and takes the difference of their means (code\n    compute_blank_subtracted_NLL). conditions: list of boolean trial masks. Returns cells x\n    len(conditions) fractions of null values below the observed difference.\n    \"\"\"\n    T, C = mse.shape\n    blank = trials[\"blank\"].values\n    nb = int(blank.sum())\n    X = mse.astype(np.float32)\n    obs = np.stack([X[m].mean(0) - X[blank].mean(0) for m in conditions], axis=1)\n    below = np.zeros((C, len(conditions)))\n    sizes = [int(m.sum()) for m in conditions]\n    done = 0\n    while done < n_shuffles:\n        b = min(batch, n_shuffles - done)\n        bnull = X[rng.integers(T, size=(b, nb))].mean(1)  # b x C\n        cache = {}\n        for j, n in enumerate(sizes):\n            if n not in cache:\n                cache[n] = X[rng.integers(T, size=(b, n))].mean(1) - bnull\n            below[:, j] += (cache[n] < obs[None, :, j]).sum(0)\n        done += b\n    return below / n_shuffles\n\n\n# --- direction preference ------------------------------------------------------------------\n\n\ndef pref_direction_counts(cr_at_contrast):\n    \"\"\"Count of cells preferring each direction, ties split equally (code\n    calc_pref_direction_dist_by_contrast).\"\"\"\n    counts = np.zeros(8)\n    for row in cr_at_contrast:\n        w = np.where(row == row.max())[0]\n        counts[w] += 1.0 / len(w)\n    return counts\n\n\ndef vector_sum(counts):\n    \"\"\"Direction (degrees, -180 to 180) and length of the mean unit vector of preferred directions.\"\"\"\n    th = np.deg2rad(DIRECTIONS)\n    n = counts.sum()\n    x, y = (counts * np.cos(th)).sum() / n, (counts * np.sin(th)).sum() / n\n    return np.rad2deg(np.arctan2(y, x)), np.hypot(x, y)\n\n\ndef null_bound(n_cells, rng, familywise=True):\n    \"\"\"Upper bound of the vector sum of n cells with directions uniform over the eight.\n\n    familywise: code 2994d41 (one-tailed, per-contrast alpha 1 - 0.95^(1/6), int(100/alpha)\n    draws). Otherwise code c7ddda1: the 95th percentile of 1000 draws.\n    \"\"\"\n    if familywise:\n        a = 1 - 0.95 ** (1 / 6)\n        n = int(100 / a)\n        ub = int(n * (1 - a))\n    else:\n        n, ub = 1000, 950\n    d = np.deg2rad(DIRECTIONS[rng.integers(8, size=(n, n_cells))])\n    m = np.hypot(np.cos(d).mean(1), np.sin(d).mean(1))\n    return np.sort(m)[ub]\n\n\ndef selectivity(cr, pdir, pcon):\n    \"\"\"gOSI (two readings) and DSI at each cell's peak contrast (Methods; code calc_OSI, calc_DSI).\"\"\"\n    th = np.deg2rad(DIRECTIONS)\n    R = cr[np.arange(len(cr)), :, pcon]  # cells x 8\n    s = R.sum(1)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        g2 = np.abs((R * np.exp(2j * th)).sum(1)) / s\n        g1 = np.abs((R * np.exp(1j * th)).sum(1)) / s\n        pref = R[np.arange(len(R)), pdir]\n        null = R[np.arange(len(R)), (pdir + 4) % 8]\n        dsi = (pref - null) / (pref + null)\n    return g2, g1, dsi\n\n\n# --- contrast response model selection (code contrast_model_selection.py) -------------------\n\n\ndef _sigmoid(x, bias, slope=10.0):\n    return 1.0 / (1.0 + np.exp(-slope * (x - bias)))\n\n\ndef high_pass(lc, c50, base, height):\n    return base + height * _sigmoid(lc, np.log(c50))\n\n\ndef low_pass(lc, c50, base, height):\n    return base + height * (1.0 - _sigmoid(lc, np.log(c50)))\n\n\ndef band_pass(lc, rise_c50, bandwidth, base, height):\n    return base + height * _sigmoid(lc, np.log(rise_c50)) * (1.0 - _sigmoid(lc, np.log(rise_c50) + bandwidth))\n\n\nMODELS = {\"LP\": (low_pass, 3), \"HP\": (high_pass, 3), \"BP\": (band_pass, 4)}\n\n\ndef _bootstrap_loglik(contrasts_used, sweep_c, obs, pred, rng, n=1000):\n    ll = 0.0\n    pop_var = np.var(obs)\n    for i, c in enumerate(contrasts_used):\n        sample = obs[sweep_c == c]\n        sh = obs[rng.integers(len(obs), size=(len(sample), n))]\n        s_chi = np.sum((sample - pred[i]) ** 2) / pop_var\n        h_chi = np.sum((sh - pred[i]) ** 2, axis=0) / pop_var\n        p = np.mean(h_chi > s_chi)\n        p = 1.0 / n if p == 0 else (1 - 1.0 / n if p == 1 else p)\n        ll += np.log(p)\n    return ll\n\n\ndef fit_contrast_models(resp, sweep_c, contrasts_used, rng):\n    \"\"\"AIC of the LP, HP and BP models for one cell (code select_over_initial_conditions).\"\"\"\n    lo_h, hi_h = np.mean(resp), np.max(resp)\n    if hi_h <= lo_h:\n        return {m: np.nan for m in MODELS}\n    scale = max(0.005, np.std(resp[int(len(resp) / 5):int(4 * len(resp) / 5)]))\n    out = {}\n    lc = np.log(sweep_c)\n    for name, (fn, k) in MODELS.items():\n        if name == \"BP\":\n            guess = [10.0, np.log(2.0), 0.0, (lo_h + hi_h) / 2]\n            bounds = ([8.0, np.log(2.0), 0.0, lo_h], [50.0, np.log(8.0), lo_h, hi_h])\n        else:\n            guess = [10.0, 0.0, (lo_h + hi_h) / 2]\n            bounds = ([8.0, 0.0, lo_h], [50.0, lo_h, hi_h])\n        best = np.inf\n        for c50 in np.exp(np.linspace(np.log(8.0), np.log(50.0), 5))[1:]:\n            guess[0] = c50\n            res = least_squares(lambda p: fn(lc, *p) - resp, guess, bounds=bounds, loss=\"linear\", f_scale=scale)\n            pred = fn(np.log(np.asarray(contrasts_used, float)), *res.x)\n            aic = 2.0 * (k - _bootstrap_loglik(contrasts_used, sweep_c, resp, pred, rng))\n            best = min(best, aic)\n        out[name] = best\n    return out\n\n\n# --- running split (code condition_response_running) --------------------------------------\n\n\ndef run_split(mse, trials, is_run, min_trials=4):\n    \"\"\"Condition and blank means in running and stationary trials; NaN where a condition has\n    fewer than four trials of either state.\"\"\"\n    k = condition_index(trials)\n    C = mse.shape[1]\n    run = np.full((C, 49), np.nan)\n    stat = np.full((C, 49), np.nan)\n    for i in range(49):\n        r, s = (k == i) & is_run, (k == i) & ~is_run\n        if r.sum() >= min_trials and s.sum() >= min_trials:\n            run[:, i] = mse[r].mean(0)\n            stat[:, i] = mse[s].mean(0)\n    return run[:, :48].reshape(C, 8, 6), stat[:, :48].reshape(C, 8, 6), run[:, 48], stat[:, 48]\n"
}
```

```
File created successfully at: entries/millman-2020/millman.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > devload.py <<'E'
import sys,time,pickle,resource
sys.path.insert(0,'entries/millman-2020')
import millman as M, pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
t=time.time()
assets=M.list_assets(); print('assets',len(assets),time.time()-t)
meta=pd.DataFrame([M.read_metadata(u) for u in assets.url[:2]]);print(meta)
s=pd.read_csv('survey.csv')
s['session']=s.session.astype(int)
assets['session']=assets.path.str.extract(r'ses-(\d+)').astype(int)
s=s.merge(assets[['session','url']],on='session')
s['line']=[M.line_of(g) for g in s.genotype]; s['area']=s.location.str.extract(r'area: (\w+)')
sel=s[(s.area=='VISp')&s.line.notna()]
print(len(sel))
dup=M.code_table('duplicate_rois.csv')
def one(r):
    d=dup[dup.session_ID==r.session].sort_values('cell_idx')
    return r.session, M.load_session(r.url, dff_window=(r.line=='Vip'), duplicate=d.is_duplicate.values.astype(bool) if len(d) else None)
with ThreadPoolExecutor(4) as ex: data=dict(ex.map(one,[r for _,r in sel.iterrows()]))
print('load',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump((sel,data),open('dev.pkl','wb'))
E
time python devload.py 2>&1 | grep -v Warn
```

```
assets 100 0.29427313804626465
     session  experiment    subject  ...  n_frames  n_cells  n_trials
0  698273664   698758406  673647168  ...     65616       15       720
1  792319003   792789816  760940732  ...    107118        7      1176

[2 rows x 10 columns]
37
load 82.5020661354065 1.230524 GB

real	1m24.620s
user	0m16.081s
sys	0m5.539s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import sys,time,pickle
sys.path.insert(0,'entries/millman-2020')
import millman as M, numpy as np
sel,data=pickle.load(open('dev.pkl','rb'))
d=data[692796041]  # Rorb 223 cells
rng=np.random.default_rng(0)
t=time.time(); p=M.chisq_pvalues(d['mse'],d['trials'],rng,n_shuffles=1000); print('1000 mean',time.time()-t,(p<0.01).mean())
t=time.time(); p2=M.chisq_pvalues(d['mse'],d['trials'],rng,n_shuffles=1000,mean_form=False); print('1000 sum',time.time()-t,(p2<0.01).mean())
t=time.time(); p3,na=M.chisq_methods(d['mse'],d['trials'],rng); print('methods',time.time()-t,(p3<0.01).mean(),na)
k=M.condition_index(d['trials']); print(np.bincount(k))
E
```

```
1000 mean 4.4103076457977295 0.6367713004484304
1000 sum 4.3839757442474365 0.6278026905829597
methods 80.46446371078491 0.6278026905829597 8
[15 15 14 13 14 15 13 15 15 15 14 14 14 15 13 14 14 15 15 14 15 15 15 14
 15 13 15 15 14 14 14 15 15 15 14 13 15 15 14 14 14 15 14 14 14 15 15 15
 29]
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/millman-2020/millman.py",
 "old_string": "        sums = np.einsum(\"btc,tk->bck\", R, onehot)",
 "new_string": "        sums = (R.transpose(0, 2, 1).reshape(-1, T) @ onehot).reshape(b, -1, 49)"
}
```

```
The file entries/millman-2020/millman.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import sys,time,pickle
sys.path.insert(0,'entries/millman-2020')
import millman as M, numpy as np
sel,data=pickle.load(open('dev.pkl','rb'))
d=data[692796041]
rng=np.random.default_rng(0)
for b in [50,200]:
  t=time.time(); p=M.chisq_pvalues(d['mse'],d['trials'],rng,n_shuffles=2000,batch=b); print(b,time.time()-t,(p<0.01).mean())
E
```

```
50 0.9617428779602051 0.6322869955156951
200 1.2330996990203857 0.6278026905829597
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/build.py <<'E'
"""Build a notebook from a source file with '# %% [markdown]' and '# %% tags=a,b' markers."""
import sys, re, nbformat
src = open(sys.argv[1]).read()
cells = []
for block in re.split(r'^# %%', src, flags=re.M)[1:]:
    head, _, body = block.partition('\n')
    head = head.strip()
    tags = []
    m = re.search(r'tags=(\S+)', head)
    if m: tags = m.group(1).split(',')
    body = body.strip('\n')
    if head.startswith('[markdown]'):
        text = '\n'.join(l[2:] if l.startswith('# ') else l.lstrip('#') for l in body.split('\n'))
        c = nbformat.v4.new_markdown_cell(text)
    else:
        c = nbformat.v4.new_code_cell(body)
    if tags: c.metadata['tags'] = tags
    cells.append(c)
nb = nbformat.v4.new_notebook(cells=cells)
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
nbformat.write(nb, sys.argv[2])
E
cat > $TMPDIR/nb/devrun.py <<'E'
"""Run the notebook source as a script, with the load cell replaced by the dev pickle. Usage: devrun.py src [first_cell_marker]"""
import sys, re, pickle, time
src = open(sys.argv[1]).read()
blocks = re.split(r'^# %%', src, flags=re.M)[1:]
start = sys.argv[2] if len(sys.argv) > 2 else None
skip_to = sys.argv[3] if len(sys.argv) > 3 else None
g = {}
import os
state = os.environ.get('STATE')
if state and os.path.exists(state):
    g.update(pickle.load(open(state, 'rb')))
active = start is None
for b in blocks:
    head, _, body = b.partition('\n')
    if head.strip().startswith('[markdown]'): continue
    if start and start in head: active = True
    if not active: continue
    if 'tags=load' in head:
        exec("import pickle\nsel_all, data = pickle.load(open('/tmp/claude-1001/dev.pkl','rb'))", g); 
        continue
    t = time.time()
    exec(body, g)
    print(f'--- [{head.strip()}] {time.time()-t:.1f}s', flush=True)
if state:
    keep = {k: v for k, v in g.items() if not k.startswith('__') and not callable(v) and type(v).__name__ != 'module'}
    try: pickle.dump(keep, open(state, 'wb'))
    except Exception as e: print('state not saved', e)
E
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb/src.py",
 "content": "# %% [markdown]\n# # Reproducing Millman et al. (2020) from dandiset 000039\n#\n# Paper: Millman, Ocker, Caldejon, ... Buice & de Vries (2020), \"VIP interneurons in mouse primary\n# visual cortex selectively enhance responses to weak but specific stimuli\", eLife 9:e55130,\n# doi:10.7554/elife.55130. The claims file (`claims/millman-2020.yaml`) was written from the version\n# of record (Europe PMC full text, PMC7591255) and the paper's code, github.com/AllenInstitute/Contrast_Analysis.\n#\n# Dataset: DANDI:000039, version 0.230223.1216, streamed from the archive. The paper cites the\n# dandiset without a version. Two versions are published, 0.210902.2328 and 0.230223.1216; both\n# hold the same 100 files (same paths and sizes, compared in the data check below), so the most recent\n# published version is pinned, as the protocol asks when the paper cites none.\n#\n# Outside inputs (`with_labels`): the code's `targeted_manifest.csv` (sessions, Cre line, area,\n# depth) and `duplicate_rois.csv` (ROIs imaged in an earlier session), read from the paper's\n# repository at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585. The model claims (Figure 5) run the\n# paper's `SSN_flexible_size.py` at the same commit, in the notebook `ssn_model.ipynb`.\n#\n# Claims tested here and where:\n#\n# | Claim | Here |\n# |---|---|\n# | manifest-sessions | tested (link) |\n# | fig2a-majority-responsive | tested |\n# | fig2b-vip-low-contrast-front-to-back | tested |\n# | fig2c-vip-greatest-bias | tested |\n# | fig2s1a-vip-bias-consistent | tested |\n# | fig2s1b-running-not-direction-selective | tested |\n# | fig2d-vip-suppressed-by-contrast | tested |\n# | fig2s2-vip-fluorescence-suppression | tested |\n# | fig2e-vip-low-sst-high | tested |\n# | fig2e-pyramidal-layer-progression | tested |\n# | fig2e-layer4-both-preferences | tested |\n# | fig2c-l23-bias-low-contrast | tested |\n# | fig2-sst-weak-selectivity | tested |\n# | fig2-pyramidal-selective-tile-directions | tested |\n# | fig2-transition-near-20-percent | tested |\n# | fig3-running-increases-activity | tested |\n# | fig3-vip-running-front-to-back | tested |\n# | fig3-sst-running-high-contrast | tested |\n# | fig3-cux2-low-over-high | tested |\n# | fig3-rorb-comparable-across-contrast | tested |\n# | fig3-low-contrast-enhancement-specific | tested |\n# | fig4-glm-sparse-weights, fig4b, fig4c, fig4d | see the attempt record |\n# | fig5c, fig5d, fig5e, fig5g, fig5i, fig5jl (model) | `ssn_model.ipynb` |\n\n# %%\nimport time, zlib, resource\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nfrom concurrent.futures import ThreadPoolExecutor\nfrom scipy.stats import wilcoxon\nfrom sklearn.svm import SVC\nfrom sklearn.model_selection import cross_val_score, StratifiedKFold\nimport millman as M\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\npd.set_option(\"display.max_rows\", 200)\nT0 = time.time()\nPAPER = \"millman-2020\"\n\n\ndef seed(claim, k=0):\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode()) + k\n\n\nSEED_OFFSETS = [0, 1000, 2000, 3000, 4000]\n\n# %% [markdown]\n# ## Data check\n#\n# Every file's metadata is read (no data), then the sessions the paper's code analyses are\n# streamed: the VISp sessions of the six Cre lines.\n\n# %% tags=meta\nassets = M.list_assets()\nold = M.list_assets(\"0.210902.2328\")\ncmp = assets.merge(old, on=\"path\", suffixes=(\"\", \"_old\"))\nprint(\"files in\", M.VERSION, len(assets), \"| in 0.210902.2328\", len(old),\n      \"| same path\", len(cmp), \"| same blob\", int((cmp.blob == cmp.blob_old).sum()),\n      \"| same size\", int((cmp[\"size\"] == cmp.size_old).sum()))\nwith ThreadPoolExecutor(8) as ex:\n    meta = pd.DataFrame(list(ex.map(M.read_metadata, assets.url)))\nmeta[\"url\"] = assets.url.values\nmeta[\"path\"] = assets.path.values\nmeta[\"line\"] = [M.line_of(g) for g in meta.genotype]\nprint(meta.groupby([\"genotype\", \"area\"]).size().unstack(fill_value=0))\n\n# %% tags=sanity\nmanifest = M.code_table(\"targeted_manifest.csv\").drop(columns=\"Unnamed: 0\")\nqc = manifest.drop_duplicates(subset=\"ophys_session_id\")  # code get_analysis_QCd keeps the first row\ndup = M.code_table(\"duplicate_rois.csv\")\nprint(\"manifest rows\", len(manifest), \"| sessions\", manifest.ophys_session_id.nunique(),\n      \"| after the code's de-duplication\", len(qc))\nj = qc.merge(meta, left_on=\"ophys_session_id\", right_on=\"session\", how=\"outer\", indicator=True)\nprint(j._merge.value_counts().to_dict())\nboth = j[j._merge == \"both\"]\nprint(\"experiment id equal:\", (both.ophys_experiment_id == both.experiment).all(),\n      \"| mouse equal:\", (both.specimen_id == both.subject).all(),\n      \"| depth equal:\", (both.imaging_depth == both.depth).mean(),\n      \"| area equal:\", (both.targeted_structure == both.area).mean())\nprint(meta[[\"n_trials\", \"n_frames\"]].value_counts().sort_index())\n\n# %% tags=finding-area-mismatch\n# Session 795892214: the file's imaging plane says VISp; the code's manifest and the file's own\n# subject description say VISpm.\nx = both[both.targeted_structure != both.area]\nprint(x[[\"ophys_session_id\", \"genotype_name\", \"targeted_structure\", \"area\", \"description\"]].to_string())\n\n# %% tags=finding-genotype-two-rows\n# The manifest lists three sessions of mouse 765991985 twice, as Cux2-CreERT2 and as\n# Camk2a-CreERT2; the file's genotype holds both drivers. The code keeps the first row\n# (Camk2a-CreERT2), so its Cux2 selection leaves these sessions out.\nx = manifest[manifest.ophys_session_id.duplicated(keep=False)]\nprint(x[[\"ophys_session_id\", \"genotype_name\", \"targeted_structure\"]].to_string())\nprint(meta[meta.subject == 765991985][[\"session\", \"genotype\", \"area\"]].to_string())\n\n# %%\n# The analysed sessions: VISp sessions of the six lines in the code's de-duplicated manifest\n# (code get_sessions).\nqc_p = qc[qc.targeted_structure == \"VISp\"]\nanalysed = []\nfor line in M.LINES:\n    ids = qc_p[qc_p.genotype_name == M.CRE[line]].ophys_session_id.astype(int)\n    analysed += [(line, s) for s in sorted(ids)]\nsel = pd.DataFrame(analysed, columns=[\"line\", \"session\"]).merge(\n    meta.drop(columns=\"line\"), on=\"session\")\nprint(sel.groupby(\"line\").agg(sessions=(\"session\", \"size\"), mice=(\"subject\", \"nunique\"),\n                              cells_in_files=(\"n_cells\", \"sum\"), depths=(\"depth\", lambda d: sorted(set(d)))))\n\n# %% tags=load\nt = time.time()\n\n\ndef _load(r):\n    d = dup[dup.session_ID == r.session].sort_values(\"cell_idx\")\n    mask = d.is_duplicate.values.astype(bool) if len(d) else None\n    return r.session, M.load_session(r.url, dff_window=(r.line == \"Vip\"), duplicate=mask)\n\n\nwith ThreadPoolExecutor(4) as ex:\n    data = dict(ex.map(_load, [r for _, r in sel.iterrows()]))\nprint(f\"loaded {len(data)} sessions in {time.time() - t:.0f} s; peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n\n# %% tags=sanity\nrows = []\nfor _, r in sel.iterrows():\n    d = data[r.session]\n    tr = d[\"trials\"]\n    k = M.condition_index(tr)\n    cnt = np.bincount(k, minlength=49)\n    rows.append(dict(line=r.line, session=r.session, mouse=r.subject, depth=r.depth, cells=len(d[\"cell_id\"]),\n                     dup_dropped=d[\"n_duplicates\"], trials=len(tr), blanks=int(tr.blank.sum()),\n                     per_condition=f\"{cnt[:48].min()}-{cnt[:48].max()}\", frames=d[\"n_frames\"],\n                     frame_rate=round(d[\"frame_rate\"], 2), trial_frames=f\"{int((tr.stop - tr.start).min())}-{int((tr.stop - tr.start).max())}\",\n                     last_stop=int(tr.stop.max()), run_cm_s=f\"{d['run_range'][0]:.1f} to {d['run_range'][1]:.1f}\",\n                     run_nan=round(d[\"run_nan_frac\"], 4), events_max=round(d[\"event_range\"][1], 3),\n                     frac_frames_event=round(d[\"event_range\"][2], 4)))\nS = pd.DataFrame(rows)\nprint(S.to_string())\nprint(\"\\ncells after dropping duplicates, by line:\", S.groupby(\"line\").cells.sum().to_dict())\nprint(\"directions:\", sorted(set(np.concatenate([data[s][\"trials\"].direction.dropna().unique() for s in data]))),\n      \"| contrasts:\", sorted(set(np.concatenate([data[s][\"trials\"].contrast.dropna().unique() for s in data]))))\n\n# %% tags=finding-epoch-units\n# The epoch table says its start and stop times are in seconds; they are frame indices of the\n# imaging series (2 s trials span 60 frames; the last stop is close to the number of frames).\ns0 = sel.session.iloc[0]\nimport h5py, remfile\nwith h5py.File(remfile.File(sel.url.iloc[0]), \"r\") as f:\n    ep = f[\"intervals/epochs\"]\n    print(\"start_time description:\", ep[\"start_time\"].attrs[\"description\"])\n    st, sp = ep[\"start_time\"][:5], ep[\"stop_time\"][:5]\n    ts = f[M.PIPE + \"Fluorescence/DfOverF/timestamps\"]\n    print(\"first start/stop:\", st, sp, \"| imaging timestamps (s):\", ts[0], \"to\", ts[-1], \"| frames:\", ts.shape[0])\n\n# %% tags=finding-event-series\n# Two event series: true_false_events holds sparse non-negative event magnitudes (the series the\n# code uses); dff_events is dense and has negative values. Both are labelled 'lumens'.\nwith h5py.File(remfile.File(sel.url.iloc[0]), \"r\") as f:\n    a = f[M.PIPE + \"l0_events/true_false_events/data\"][:, :3]\n    b = f[M.PIPE + \"l0_events/dff_events/data\"][:, :3]\n    c = f[M.PIPE + \"Fluorescence/DfOverF/data\"][:, :3]\n    print(\"unit:\", f[M.PIPE + \"l0_events/true_false_events/data\"].attrs[\"unit\"],\n          f[M.PIPE + \"l0_events/dff_events/data\"].attrs[\"unit\"], f[M.PIPE + \"Fluorescence/DfOverF/data\"].attrs[\"unit\"])\nfor name, x in [(\"true_false_events\", a), (\"dff_events\", b), (\"DfOverF\", c)]:\n    print(f\"{name}: min {x.min():.3f} max {x.max():.3f} fraction non-zero {(x != 0).mean():.3f}\")\nprint(\"corr(dff_events, DfOverF), first cell:\", round(np.corrcoef(b[:, 0], c[:, 0])[0, 1], 3))\n\n# %% [markdown]\n# ### Clock check\n#\n# The events, running speed and trial table share the frame index. To show that the trial table\n# is aligned with the responses, the responsiveness statistic (variance of condition means\n# relative to the trial-to-trial variance, an F ratio over the 49 conditions) is computed with the\n# trial windows shifted by whole numbers of frames. A response locked to the stimulus gives the\n# largest contrast between conditions at a shift near zero or a few frames later (calcium\n# delay), and much less at shifts of a trial or more (90 frames is one trial period).\n\n# %% tags=sanity\nfrom scipy.stats import f_oneway\nclock = []\nfor _, r in sel.iterrows():\n    d = data[r.session]\n    k = M.condition_index(d[\"trials\"])\n    row = dict(line=r.line, session=r.session)\n    for lag, m in d[\"lagged\"].items():\n        ok = np.isfinite(m[:, 0])\n        Fs = []\n        for c in range(m.shape[1]):\n            groups = [m[ok & (k == i), c] for i in range(49)]\n            with np.errstate(all=\"ignore\"):\n                Fs.append(f_oneway(*groups).statistic)\n        row[lag] = np.nanmedian(Fs)\n    clock.append(row)\nclock = pd.DataFrame(clock)\nprint(clock.round(2).to_string())\nbest = clock[list(M.LAGS)].idxmax(axis=1)\nprint(\"shift (frames) with the largest median F, count of sessions:\", best.value_counts().to_dict())\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb/src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state1.pkl timeout 900 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py 2>&1 | grep -v Warn
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/devrun.py", line 22, in <module>
    exec(body, g)
    ~~~~^^^^^^^^^
  File "<string>", line 9, in <module>
ModuleNotFoundError: No module named 'millman'
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state1.pkl PYTHONPATH=. timeout 900 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py 2>&1 | grep -v Warn
```

```
--- [] 1.5s
files in 0.230223.1216 100 | in 0.210902.2328 100 | same path 100 | same blob 100 | same size 100
area                                                VISal  VISam  VISl  VISp  VISpm  VISrl
genotype                                                                                  
Cux2-CreERT2/wt;Camk2a-CreERT2/wt;Ai93(TITL-GCa...      1      0     0     1      0      1
Cux2-CreERT2/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP6f...      5      6     6     8      5      2
Ntsr1-Cre_GN220/wt;Ai148(TIT2L-GC6f-ICL-tTA2)/wt        0      0     0     6      0      0
Rbp4-Cre_KL100/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP...      0      0     0     4      0      0
Rorb-IRES2-Cre/wt;Camk2a-tTA/wt;Ai93(TITL-GCaMP...      4      0     4     4      4      0
Sst-IRES-Cre/wt;Ai148(TIT2L-GC6f-ICL-tTA2)/wt           9      0     8     8      8      0
Vip-IRES-Cre/wt;Ai148(TIT2L-GC6f-ICL-tTA2)/wt           0      0     0     6      0      0
--- [tags=meta] 118.9s
manifest rows 103 | sessions 100 | after the code's de-duplication 100
{'both': 100, 'left_only': 0, 'right_only': 0}
experiment id equal: True | mouse equal: True | depth equal: 1.0 | area equal: 0.99
n_trials  n_frames
720       65448       1
          65449       1
          65450       2
          65451       2
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('devrun.py').read()
s=s.replace("""    try: pickle.dump(keep, open(state, 'wb'))
    except Exception as e: print('state not saved', e)""","""    ok = {}
    for k, v in keep.items():
        try: pickle.dumps(v); ok[k] = v
        except Exception: pass
    pickle.dump(ok, open(state, 'wb'))""")
open('devrun.py','w').write(s)
E
date -u
```

```
Thu Dec 10 21:52:46 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/src.py <<'E'

# %% [markdown]
# ## manifest-sessions (link)
#
# > The dandiset holds the VISp sessions the paper's code analyses, by Cre line Vip 6 sessions from
# > 3 mice, Sst 8 from 5, Cux2 7 from 4, Rorb 4 from 3, Rbp4 4 from 3 and Ntsr1 6 from 4, as listed in
# > the code's targeted_manifest.csv.
#
# Matched by ophys session id, as the code's get_nwb_path matches file names; the genotype and depth
# of each matched file are compared with the manifest's.

# %% tags=claim:manifest-sessions
want = qc_p[qc_p.genotype_name.isin(M.CRE.values())]
m = want.merge(meta, left_on="ophys_session_id", right_on="session", how="left")
m["found"] = m.session.notna()
m["genotype_ok"] = [isinstance(g, str) and g.startswith(c) for g, c in zip(m.genotype, m.genotype_name)]
m["depth_ok"] = m.imaging_depth == m.depth
m["area_ok"] = m.targeted_structure == m.area
summary = m.groupby("genotype_name").agg(sessions=("ophys_session_id", "size"), found=("found", "sum"),
                                          genotype_ok=("genotype_ok", "sum"), depth_ok=("depth_ok", "sum"),
                                          area_ok=("area_ok", "sum"), mice_manifest=("specimen_id", "nunique"),
                                          mice_files=("subject", "nunique"))
print(summary)
print(f"matched with genotype and depth: {int((m.found & m.genotype_ok & m.depth_ok).sum())} of {len(m)}")
# sessions a selection by the files' own metadata would add
by_files = meta[(meta.area == "VISp") & meta.line.notna()]
extra = by_files[~by_files.session.isin(want.ophys_session_id)]
print("VISp sessions of the six lines by the files' metadata:", len(by_files), "| not in the code's selection:")
print(extra[["session", "subject", "genotype", "area", "description"]].to_string())

# %% [markdown]
# ## Responsiveness (used by most claims)
#
# The Methods' chi-square test (O1, main reading: mean response per condition, 200,000 shuffles, run
# in two stages as the helper describes) and the code's (sum per condition, 1000 shuffles). The
# claim's generator is that of fig2a-majority-responsive; the four other seeds are run for that
# claim's fractions.

# %%
t = time.time()
resp = {}  # session -> dict of p values
for i, (_, r) in enumerate(sel.iterrows()):
    d = data[r.session]
    rng = np.random.default_rng(seed("fig2a-majority-responsive") + i)
    pm, n_amb = M.chisq_methods(d["mse"], d["trials"], rng)
    pc = M.chisq_pvalues(d["mse"], d["trials"], rng, n_shuffles=1000, mean_form=False)
    resp[r.session] = dict(methods=pm, code=pc, ambiguous=n_amb)
print(f"chi-square done in {time.time() - t:.0f} s; cells run to 200,000 shuffles:",
      sum(v["ambiguous"] for v in resp.values()))

cells = []  # one row per cell
for _, r in sel.iterrows():
    d = data[r.session]
    cr, bl = M.condition_responses(d["mse"], d["trials"])
    for c in range(len(d["cell_id"])):
        cells.append(dict(line=r.line, session=r.session, mouse=r.subject, depth=r.depth, cell=c,
                          p_methods=resp[r.session]["methods"][c], p_code=resp[r.session]["code"][c]))
cells = pd.DataFrame(cells)
cells["resp_m"] = cells.p_methods < M.SIG
cells["resp_c"] = cells.p_code < M.SIG
cells["sst250"] = cells.session == 788395529
print("cells:", len(cells), "| responsive (Methods):", int(cells.resp_m.sum()), "| (code):", int(cells.resp_c.sum()),
      "| both agree on", round((cells.resp_m == cells.resp_c).mean(), 3))
CR = {s: M.condition_responses(data[s]["mse"], data[s]["trials"]) for s in data}

# %% [markdown]
# ## fig2a-majority-responsive
#
# > The majority of imaged neurons are responsive to the grating set, by the bootstrapped
# > chi-square test at p < 0.01.

# %% tags=claim:fig2a-majority-responsive
def fractions(df, col):
    out = {"pooled": df[col].mean()}
    out.update(df.groupby("line")[col].mean().to_dict())
    return out


tab = pd.DataFrame({"Methods (O1 main)": fractions(cells, "resp_m"), "code (O1 variant)": fractions(cells, "resp_c"),
                    "Methods, no Sst 250 um": fractions(cells[~cells.sst250], "resp_m"),
                    "n cells": {**{"pooled": len(cells)}, **cells.groupby("line").size().to_dict()}})
print(tab.round(3).to_string())
print("\nby mouse (Methods):")
print(cells.groupby(["line", "mouse"]).resp_m.agg(["mean", "size"]).round(3).to_string())
# the four other seeds, for the pooled fraction (Methods' test)
seed_frac = {}
for off in SEED_OFFSETS:
    if off == 0:
        seed_frac[off] = cells.resp_m.mean()
        continue
    ps = []
    for i, (_, r) in enumerate(sel.iterrows()):
        d = data[r.session]
        rng = np.random.default_rng(seed("fig2a-majority-responsive") + off + i)
        ps.append(M.chisq_methods(d["mse"], d["trials"], rng)[0])
    seed_frac[off] = (np.concatenate(ps) < M.SIG).mean()
print("\npooled fraction under the five seeds:", {k: round(v, 4) for k, v in seed_frac.items()})
lines_over = (tab.loc[M.LINES, "Methods (O1 main)"] > 0.5).sum()
print(f"pooled fraction {tab.loc['pooled', 'Methods (O1 main)']:.3f}; lines above 0.5: {lines_over} of 6")
E
. $TMPDIR/dev/bin/activate && cd entries/millman-2020 && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py 2>&1 | grep -v Warn | tail -80
```

```
12    Sst  791556785  0.91  0.98  8.16  18.66  16.62  14.94  1.22  0.99
13    Sst  792319003  1.00  1.08  5.29  13.90  13.76  12.29  1.79  1.05
14   Cux2  724712005  0.98  0.99  1.29   2.49   2.77   2.41  1.29  1.01
15   Cux2  727153911  0.97  0.99  1.31   2.46   2.38   1.99  1.22  1.08
16   Cux2  728188287  0.97  0.99  1.12   2.16   2.30   1.96  1.21  0.98
17   Cux2  762656639  1.01  0.99  1.22   2.74   2.82   2.29  1.20  1.04
18   Cux2  763196272  0.94  1.02  1.39   2.91   2.68   1.87  1.11  0.95
19   Cux2  790636906  0.98  0.98  1.60   3.02   3.16   2.72  1.25  1.01
20   Cux2  791869626  1.00  1.01  1.54   3.65   3.77   2.55  1.26  1.02
21   Rorb  692130296  0.99  0.93  1.68   3.59   3.06   2.58  1.13  0.96
22   Rorb  692796041  0.95  0.97  1.45   2.54   2.50   2.16  1.12  0.97
23   Rorb  693913351  0.95  0.97  1.80   3.68   3.52   2.74  1.12  1.02
24   Rorb  695414843  0.97  0.97  1.39   2.88   2.99   2.37  1.12  0.98
25   Rbp4  682746585  0.96  0.96  1.27   2.01   2.00   1.74  1.11  0.97
26   Rbp4  692496401  0.96  0.93  1.09   1.61   1.57   1.81  1.30  1.11
27   Rbp4  750551095  1.01  0.97  1.33   2.36   2.39   1.95  1.06  1.02
28   Rbp4  750900420  0.98  1.10  1.89   2.96   2.99   2.01  1.15  1.04
29  Ntsr1  686569087  0.98  0.95  1.18   1.21   1.34   1.26  1.09  1.03
30  Ntsr1  696250333  0.98  0.92  1.34   3.77   3.73   3.10  1.14  0.97
31  Ntsr1  698273667  1.00  0.95  1.16   2.05   2.31   2.18  1.21  1.10
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/nb && python3 - <<'E'
s=open('src.py').read()
old="""    ps = []
    for i, (_, r) in enumerate(sel.iterrows()):
        d = data[r.session]
        rng = np.random.default_rng(seed("fig2a-majority-responsive") + off + i)
        ps.append(M.chisq_methods(d["mse"], d["trials"], rng)[0])
    seed_frac[off] = (np.concatenate(ps) < M.SIG).mean()"""
new="""    # cells far from the threshold under the claim's seed cannot change side; the cells with
    # 0.002 < p < 0.05 are run again with 200,000 shuffles under each other seed
    ps = []
    for i, (_, r) in enumerate(sel.iterrows()):
        d = data[r.session]
        p = resp[r.session]["methods"].copy()
        near = np.where((p > 0.002) & (p < 0.05))[0]
        if len(near):
            rng = np.random.default_rng(seed("fig2a-majority-responsive") + off + i)
            p[near] = M.chisq_pvalues(d["mse"], d["trials"], rng, n_shuffles=200000, cells=near, batch=20)
        ps.append(p)
    seed_frac[off] = (np.concatenate(ps) < M.SIG).mean()"""
assert old in s; s=s.replace(old,new); open('src.py','w').write(s)
E
```

```
Thu Dec 10 22:12:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/src.py <<'E'

# %% [markdown] part3
# ## fig2b-vip-low-contrast-front-to-back
#
# > Virtually all responsive VIP neurons respond only at low contrast (below 20%) to front-to-back
# > motion (0 degrees) or an adjacent direction.

# %% tags=claim:fig2b-vip-low-contrast-front-to-back
def line_cells(line, col="resp_m", sst250=True):
    """Responsive cells of a line: list of (session, cell index) and the stacked condition responses."""
    df = cells[(cells.line == line) & cells[col]]
    if not sst250:
        df = df[~df.sst250]
    cr = np.stack([CR[s][0][c] for s, c in zip(df.session, df.cell)]) if len(df) else np.zeros((0, 8, 6))
    bl = np.array([CR[s][1][c] for s, c in zip(df.session, df.cell)])
    return df, cr, bl


def fig2b_fraction(col, rng):
    df, cr, _ = line_cells("Vip", col)
    pdir, pcon = M.peak_conditions(cr, rng)
    ok = np.isin(pcon, [0, 1]) & np.isin(M.DIRECTIONS[pdir], [0, 45, 315])
    return ok.mean(), len(df), pdir, pcon


out = {}
for off in SEED_OFFSETS:
    for col in ["resp_m", "resp_c"]:
        out[(off, col)] = fig2b_fraction(col, np.random.default_rng(seed("fig2b-vip-low-contrast-front-to-back") + off))
f, n, pdir, pcon = out[(0, "resp_m")]
print(f"responsive Vip cells (Methods): {n}; peak at 5-10% and 0/45/315 deg: {f:.3f}")
print("code's test:", round(out[(0, 'resp_c')][0], 3), "of", out[(0, 'resp_c')][1])
print("five seeds (Methods):", [round(out[(o, 'resp_m')][0], 3) for o in SEED_OFFSETS])
print("peak contrast (%) counts:", dict(zip(*np.unique(M.CONTRASTS[pcon] * 100, return_counts=True))))
print("peak direction counts:", dict(zip(*np.unique(M.DIRECTIONS[pdir], return_counts=True))))
df_v, cr_v, _ = line_cells("Vip")
df_v = df_v.assign(ok=np.isin(pcon, [0, 1]) & np.isin(M.DIRECTIONS[pdir], [0, 45, 315]))
print("by mouse:", df_v.groupby("mouse").ok.agg(["mean", "size"]).round(3).to_dict("index"))
# variant: Figure 2b significance, percentile of each blank-subtracted condition mean
t = time.time()
rng = np.random.default_rng(seed("fig2b-vip-low-contrast-front-to-back", 1))
n_none, n_tot = 0, 0
for s in df_v.session.unique():
    d = data[s]
    k = M.condition_index(d["trials"])
    pct = M.blank_subtracted_percentiles(d["mse"], d["trials"], rng, [k == i for i in range(48)])
    idx = df_v[df_v.session == s].cell.values
    hi = pct[idx].reshape(len(idx), 8, 6)[:, :, 2:]  # contrasts 20 to 80%
    n_none += int((hi.max(axis=(1, 2)) <= 0.99).sum())
    n_tot += len(idx)
print(f"variant: responsive Vip cells with no condition at 20% or more above the 99th percentile: "
      f"{n_none} of {n_tot} ({n_none / n_tot:.3f}); {time.time() - t:.0f} s")

# %% [markdown]
# ## fig2c-vip-greatest-bias and fig2c-l23-bias-low-contrast
#
# Vector sums of the preferred directions of responsive cells, per line and contrast (ties split
# equally), with the null bound of code 2994d41 (O4) and the c7ddda1 variant.

# %%
def vector_table(col="resp_m", sst250=True):
    rows = []
    for line in M.LINES:
        df, cr, _ = line_cells(line, col, sst250)
        for ci, c in enumerate(M.CONTRASTS):
            ang, r = M.vector_sum(M.pref_direction_counts(cr[:, :, ci]))
            rows.append(dict(line=line, contrast=int(c * 100), n=len(df), angle=ang, r=r))
    return pd.DataFrame(rows)


VT = {(col, s250): vector_table(col, s250) for col in ["resp_m", "resp_c"] for s250 in [True, False]}
vt = VT[("resp_m", True)]
print(vt.pivot(index="line", columns="contrast", values="r").loc[M.LINES].round(3))
print(vt.pivot(index="line", columns="contrast", values="angle").loc[M.LINES].round(1))

# %% tags=claim:fig2c-vip-greatest-bias
def bias_readings(vt):
    piv = vt.pivot(index="line", columns="contrast", values="r")
    ang = vt.pivot(index="line", columns="contrast", values="angle")
    res = {}
    for name, col in [("a 5%", 5), ("b 10%", 10)]:
        top = piv[col].idxmax()
        res[name] = (top, piv[col]["Vip"], ang[col]["Vip"], top == "Vip" and abs(ang[col]["Vip"]) <= 22.5)
    best_c = piv.idxmax(axis=1)
    mx = piv.max(axis=1)
    top = mx.idxmax()
    a = ang.loc["Vip", best_c["Vip"]]
    res["c max over contrasts"] = (top, mx["Vip"], a, top == "Vip" and abs(a) <= 22.5)
    return pd.DataFrame(res, index=["largest line", "Vip r", "Vip angle", "holds"]).T


for key, v in VT.items():
    print(key)
    print(bias_readings(v).to_string())
print("largest r per line over contrasts:", vt.groupby("line").r.max().round(3).to_dict())

# %% tags=claim:fig2c-l23-bias-low-contrast
def l23_test(vt, rng, familywise=True):
    rows = []
    for line in ["Cux2", "Rorb", "Rbp4", "Ntsr1", "Vip", "Sst"]:
        n = int(vt[vt.line == line].n.iloc[0])
        bound = M.null_bound(n, rng, familywise)
        for _, r in vt[vt.line == line].iterrows():
            rows.append(dict(line=line, contrast=r.contrast, n=n, r=r.r, angle=r.angle, bound=bound, exceeds=r.r > bound))
    return pd.DataFrame(rows)


def l23_outcome(t):
    c = t[t.line == "Cux2"].set_index("contrast")
    low = [(c.loc[x, "exceeds"] and abs(c.loc[x, "angle"]) <= 22.5) for x in [5, 10]]
    high_clear = not c.loc[[20, 40, 60, 80], "exceeds"].any()
    deep = t[t.line.isin(["Rorb", "Rbp4", "Ntsr1"])]
    n_deep = int(deep.exceeds.sum())
    return dict(cux2_5=low[0], cux2_10=low[1], cux2_high_clear=high_clear, deep_exceed=n_deep)


L23 = {}
for off in SEED_OFFSETS:
    rng = np.random.default_rng(seed("fig2c-l23-bias-low-contrast") + off)
    L23[off] = l23_test(vt, rng)
t23 = L23[0]
print(t23.pivot(index="line", columns="contrast", values="exceeds").to_string())
print("bounds:", t23.groupby("line").bound.first().round(3).to_dict())
print("Cux2:", t23[t23.line == "Cux2"][["contrast", "r", "angle", "bound"]].round(3).to_string(index=False))
print("deeper lines exceeding:", t23[t23.line.isin(["Rorb", "Rbp4", "Ntsr1"]) & t23.exceeds][["line", "contrast", "r", "angle", "bound"]].round(3).to_string(index=False))
print("outcome parts per seed:", {o: l23_outcome(L23[o]) for o in SEED_OFFSETS})
rng = np.random.default_rng(seed("fig2c-l23-bias-low-contrast", 1))
tv = l23_test(vt, rng, familywise=False)
print("c7ddda1 bound (95th percentile):", l23_outcome(tv), tv.groupby("line").bound.first().round(3).to_dict())
for key in [("resp_c", True)]:
    print("code's responsive cells:", l23_outcome(l23_test(VT[key], np.random.default_rng(seed("fig2c-l23-bias-low-contrast")))))

# %% [markdown]
# ## fig2s1a-vip-bias-consistent
#
# > The front-to-back direction of the VIP bias is consistent across all Vip mice, in each of the 6
# > sessions from 3 mice.

# %% tags=claim:fig2s1a-vip-bias-consistent
res = []
for off in SEED_OFFSETS:
    rng = np.random.default_rng(seed("fig2s1a-vip-bias-consistent") + off)
    for s in sel[sel.line == "Vip"].session:
        df = cells[(cells.session == s) & cells.resp_m]
        cr = CR[s][0][df.cell.values]
        pdir, _ = M.peak_conditions(cr, rng)
        ang, r = M.vector_sum(np.bincount(pdir, minlength=8).astype(float))
        res.append(dict(seed=off, session=s, mouse=df.mouse.iloc[0] if len(df) else None, n=len(df), angle=ang, r=r))
res = pd.DataFrame(res)
r0 = res[res.seed == 0]
print(r0.round(3).to_string(index=False))
print("Vip sessions:", sel[sel.line == "Vip"].session.nunique(), "| mice:", sel[sel.line == "Vip"].subject.nunique())
print("sessions within 45 deg of 0:", int((r0.angle.abs() <= 45).sum()), "of", len(r0))
print("per seed:", res.groupby("seed").apply(lambda x: int((x.angle.abs() <= 45).sum())).to_dict())

# %% [markdown]
# ## fig2s1b-running-not-direction-selective
#
# > The VIP direction bias does not come from direction-selective running, as the grating direction
# > cannot be decoded from the mouse's running speed.

# %% tags=claim:fig2s1b-running-not-direction-selective
def decode(x, y, rng, clf, n_sub=20):
    ok = np.isfinite(x)
    x, y = x[ok], y[ok]
    scores = []
    for _ in range(n_sub):
        m = min(np.bincount(y, minlength=8))
        idx = np.concatenate([rng.permutation(np.where(y == c)[0])[:m] for c in range(8)])
        cv = StratifiedKFold(3)
        scores.append(cross_val_score(clf, x[idx, None], y[idx], cv=cv).mean())
    return np.mean(scores)


dec = []
t = time.time()
for off in SEED_OFFSETS:
    rng = np.random.default_rng(seed("fig2s1b-running-not-direction-selective") + off)
    for _, r in sel.iterrows():
        if off and r.line != "Vip":
            continue
        d = data[r.session]
        tr = d["trials"]
        y = (tr.direction.fillna(0).values // 45).astype(int)
        g = ~tr.blank.values
        lowc = g & (tr.contrast.values < 0.2)
        row = dict(seed=off, line=r.line, session=r.session)
        row["a_linear_all"] = decode(d["running"][g], y[g], rng, SVC(kernel="linear"))
        row["b_linear_low"] = decode(d["running"][lowc], y[lowc], rng, SVC(kernel="linear"))
        row["code_rbf_low"] = decode(d["running"][lowc], y[lowc], rng, SVC())
        row["running_trials"] = float((d["running"][g] >= M.RUN_THRESHOLD).mean())
        dec.append(row)
dec = pd.DataFrame(dec)
print(f"{time.time() - t:.0f} s")
d0 = dec[dec.seed == 0]
print(d0[d0.line == "Vip"].round(3).to_string(index=False))
print("mean per line:")
print(d0.groupby("line")[["a_linear_all", "b_linear_low", "code_rbf_low"]].mean().loc[M.LINES].round(3))
print("Vip mean per seed:")
print(dec[dec.line == "Vip"].groupby("seed")[["a_linear_all", "b_linear_low", "code_rbf_low"]].mean().round(4))
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part3 2>&1 | grep -v Warn | tail -120
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('devrun.py').read()
s=s.replace("""    if head.strip().startswith('[markdown]'): continue
    if start and start in head: active = True""","""    if start and start in head: active = True
    if head.strip().startswith('[markdown]'): continue""")
open('devrun.py','w').write(s)
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part3 2>&1 | grep -v Warn | tail -120
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/devrun.py", line 22, in <module>
    exec(body, g)
    ~~~~^^^^^^^^^
  File "<string>", line 21, in <module>
NameError: name 'np' is not defined. Did you mean: 'sp'?
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('devrun.py').read()
s=s.replace("""active = start is None
for b in blocks:""","""active = start is None
first = [b for b in blocks if not b.partition('\\n')[0].strip().startswith('[markdown]')][0]
if start: exec(first.partition('\\n')[2], g)
for b in blocks:""")
open('devrun.py','w').write(s)
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part3 2>&1 | grep -v Warn | tail -120
```

```
responsive Vip cells (Methods): 34; peak at 5-10% and 0/45/315 deg: 0.706
code's test: 0.667 of 36
five seeds (Methods): [np.float64(0.706), np.float64(0.706), np.float64(0.706), np.float64(0.706), np.float64(0.706)]
peak contrast (%) counts: {np.float64(5.0): np.int64(22), np.float64(10.0): np.int64(9), np.float64(20.0): np.int64(1), np.float64(40.0): np.int64(1), np.float64(80.0): np.int64(1)}
peak direction counts: {np.int64(0): np.int64(13), np.int64(135): np.int64(1), np.int64(180): np.int64(2), np.int64(225): np.int64(3), np.int64(270): np.int64(1), np.int64(315): np.int64(14)}
by mouse: {669165768: {'mean': 0.875, 'size': 8}, 673647168: {'mean': 0.6, 'size': 15}, 678530120: {'mean': 0.727, 'size': 11}}
variant: responsive Vip cells with no condition at 20% or more above the 99th percentile: 30 of 34 (0.882); 5 s
--- [tags=claim:fig2b-vip-low-contrast-front-to-back] 5.1s
contrast     5      10     20     40     60     80
line                                              
Vip       0.583  0.528  0.238  0.285  0.059  0.263
Sst       0.130  0.093  0.271  0.255  0.317  0.365
Cux2      0.222  0.210  0.018  0.078  0.040  0.099
Rorb      0.088  0.030  0.054  0.087  0.034  0.056
Rbp4      0.073  0.089  0.261  0.185  0.162  0.118
Ntsr1     0.016  0.104  0.117  0.083  0.098  0.100
contrast     5     10     20     40     60     80
line                                             
Vip       -26.3 -42.7   27.3   52.7  -76.6   19.6
Sst        24.7   5.7   36.3   40.4   56.4   48.9
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/ca && grep -n "def fluorescence_suppression" -A 60 contrast_single_cell_trace_figures.py contrast_analysis.py | grep -v "plt\.\|ax\." | head -60; grep -n "def model_by_cre_CI_plot" -A 80 contrast_analysis.py | grep -v "plt\.\|ax\.\|ax[0-9]" | head -90
```

```
Thu Dec 10 22:15:25 UTC 2026
contrast_analysis.py:198:def fluorescence_suppression(df,savepath):
contrast_analysis.py-199-    
contrast_analysis.py-200-    directions,contrasts = grating_params()
contrast_analysis.py-201-    session_IDs = get_sessions(df,'VISp','Vip-IRES-Cre')
contrast_analysis.py-202-    low_contrast = np.zeros((63,120))
contrast_analysis.py-203-    high_contrast = np.zeros((63,120))
contrast_analysis.py-204-    curr = 0
contrast_analysis.py-205-    for session_ID in session_IDs:
contrast_analysis.py-206-        
contrast_analysis.py-207-        stim_table = load_sweep_table(savepath,session_ID)
contrast_analysis.py-208-        dff = load_dff_traces(savepath,session_ID)
contrast_analysis.py-209-        num_cells = np.shape(dff)[0]
contrast_analysis.py-210-        
contrast_analysis.py-211-        for nc in range(num_cells):
contrast_analysis.py-212-            
contrast_analysis.py-213-            low_contrast[curr] = get_mean_condition_dff(stim_table,dff[nc],0,0.05)
contrast_analysis.py-214-            high_contrast[curr] = get_mean_condition_dff(stim_table,dff[nc],0,0.8)
contrast_analysis.py-215-            curr+=1
contrast_analysis.py-216-            
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "def resample_fraction\|def resample_sessions\|def resample_CI\|def get_mean_condition_dff" -A 25 contrast_analysis.py | head -110; sed -n 1160,1200p contrast_analysis.py | grep -v "plt\.\|ax\."
```

```
265:def get_mean_condition_dff(stim_table,
266-                           cell_dff,
267-                           direction,
268-                           contrast,
269-                           pre_frames=30,
270-                           stim_frames=60,
271-                           post_frames=30):
272-    
273-    is_direction = stim_table['Ori'].values == direction
274-    is_contrast = stim_table['Contrast'].values == contrast
275-    is_condition = is_direction & is_contrast
276-    condition_sweeps = np.argwhere(is_condition)[:,0]
277-    
278-    num_frames = pre_frames+stim_frames+post_frames
279-    sweep_dff = np.zeros((num_frames,len(condition_sweeps)))
280-    for i_sweep,sweep in enumerate(condition_sweeps):
281-        start_frame = int(stim_table['Start'][sweep])
282-        end_frame = start_frame+stim_frames
283-        sweep_dff[:,i_sweep] = cell_dff[(start_frame-pre_frames):(end_frame+post_frames)]
284-        
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && sed -n 1266,1272p contrast_analysis.py; grep -n "def bootstrap_differences" -A 20 contrast_analysis.py
```

```
sess = int(shuffled_sessions[i_session,i_shuffle])
            shuf = np.random.choice(num_shuffles)
            shuffle_fractions[i_session,i_shuffle] = shuffle_pass[sess,shuf]
    
    return shuffle_fractions.mean(axis=0)
                
def resample_fraction(num_pass,total,num_shuffles):
1203:def bootstrap_differences(all_shuffle_HP):
1204-    
1205-    num_cre = len(all_shuffle_HP)
1206-    pairwise_pvals = np.ones((num_cre,num_cre))
1207-    
1208-    for i_cre in range(num_cre):
1209-        for j_cre in range(num_cre):
1210-            if i_cre < j_cre:
1211-                pval = pairwise_diff(all_shuffle_HP[i_cre],all_shuffle_HP[j_cre])
1212-                pairwise_pvals[i_cre,j_cre] = pval
1213-                pairwise_pvals[j_cre,i_cre] = pval
1214-    
1215-    return pairwise_pvals
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/src.py <<'E'

# %% [markdown] part4
# ## fig2d-vip-suppressed-by-contrast
#
# > High contrast gratings significantly suppress the activity of a substantial fraction of VIP
# > neurons, while such suppression by contrast is rare in the other Cre lines.
#
# All cells. Code reading (test_SbC): the percentile of the blank-subtracted mean at 80% contrast in
# each direction, within 200,000 bootstrap draws; the cell is suppressed when the largest of the
# eight is below 0.05 (suppressed in every direction). Legend reading: the mean over all directions
# at 80% against the blank mean, one bootstrapped test per cell, suppressed below 0.05.

# %% tags=claim:fig2d-vip-suppressed-by-contrast
def sbc_percentiles(rng, sessions=None):
    out = {}
    for _, r in sel.iterrows():
        if sessions is not None and r.session not in sessions:
            continue
        d = data[r.session]
        tr = d["trials"]
        c80 = np.isclose(tr.contrast.values, 0.8)
        masks = [c80 & (tr.direction.values == a) for a in M.DIRECTIONS] + [c80]
        out[r.session] = M.blank_subtracted_percentiles(d["mse"], tr, rng, masks)
    return out


t = time.time()
SBC = sbc_percentiles(np.random.default_rng(seed("fig2d-vip-suppressed-by-contrast")))
print(f"{time.time() - t:.0f} s")
cells["sbc_code"] = np.concatenate([SBC[s][:, :8].max(1) for s in sel.session]) < 0.05
cells["sbc_legend"] = np.concatenate([SBC[s][:, 8] for s in sel.session]) < 0.05
tab = cells.groupby("line")[["sbc_code", "sbc_legend"]].mean().loc[M.LINES]
tab["n"] = cells.groupby("line").size()
print(tab.round(3).to_string())
print("Sst without the 250 um session:", cells[(cells.line == "Sst") & ~cells.sst250][["sbc_code", "sbc_legend"]].mean().round(3).to_dict())
print("Vip by mouse:", cells[cells.line == "Vip"].groupby("mouse")[["sbc_code", "sbc_legend"]].mean().round(3).to_dict("index"))


def sbc_holds(col, t):
    v = t.loc["Vip", col]
    others = t.drop("Vip")[col]
    return bool(v == t[col].max() and (v >= 2 * others).all() and (others <= 0.10).all())


print("criterion holds, code reading:", sbc_holds("sbc_code", tab), "| legend reading:", sbc_holds("sbc_legend", tab))
# other seeds: cells whose percentile lies within 0.02 of 0.05 are drawn again
near = {s: np.where((np.abs(SBC[s][:, :8].max(1) - 0.05) < 0.02) | (np.abs(SBC[s][:, 8] - 0.05) < 0.02))[0] for s in SBC}
print("cells near the threshold:", sum(len(v) for v in near.values()))
for off in SEED_OFFSETS[1:]:
    rng = np.random.default_rng(seed("fig2d-vip-suppressed-by-contrast") + off)
    pc = {s: SBC[s].copy() for s in SBC}
    redo = sbc_percentiles(rng, sessions={s for s in near if len(near[s])})
    for s, v in redo.items():
        pc[s][near[s]] = v[near[s]]
    cc = pd.DataFrame({"line": cells.line, "code": np.concatenate([pc[s][:, :8].max(1) for s in sel.session]) < 0.05,
                       "legend": np.concatenate([pc[s][:, 8] for s in sel.session]) < 0.05}).groupby("line").mean()
    print(off, cc.loc[M.LINES].round(3).T.to_dict("split")["data"], sbc_holds("code", cc), sbc_holds("legend", cc))

# %% [markdown]
# ## fig2s2-vip-fluorescence-suppression
#
# > Averaged over all 63 VIP neurons, dF/F rises during low contrast gratings and falls below baseline
# > during high contrast gratings.

# %% tags=claim:fig2s2-vip-fluorescence-suppression
rng = np.random.default_rng(seed("fig2s2-vip-fluorescence-suppression"))
traces = {k: [] for k in ["a5", "a80", "b5", "b80"]}
for s in sel[sel.line == "Vip"].session:
    d = data[s]
    tr = d["trials"]
    sw = d["dff_sweeps"]  # trials x 120 x cells
    pdir, _ = M.peak_conditions(CR[s][0], rng)
    for c in range(sw.shape[2]):
        for key, dirn, con in [("a5", M.DIRECTIONS[pdir[c]], 0.05), ("a80", M.DIRECTIONS[pdir[c]], 0.8), ("b5", 0, 0.05), ("b80", 0, 0.8)]:
            m = (tr.direction.values == dirn) & np.isclose(tr.contrast.values, con)
            traces[key].append(sw[m, :, c].mean(0))
traces = {k: np.array(v) for k, v in traces.items()}
n = len(traces["a5"])
print("Vip cells:", n)
for k, v in traces.items():
    resp = v[:, 30:90].mean(1) - v[:, :30].mean(1)
    print(f"{k}: response mean {resp.mean():.4f}, SE {resp.std(ddof=1) / np.sqrt(n):.4f}, cells above 0: {(resp > 0).sum()}")
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
tt = np.arange(-30, 90) / 30
for a, (k1, k2) in zip(ax, [("a5", "b5"), ("a80", "b80")]):
    for k in (k1, k2):
        mu, se = traces[k].mean(0), traces[k].std(0, ddof=1) / np.sqrt(n)
        a.plot(tt, mu, label=k)
        a.fill_between(tt, mu - se, mu + se, alpha=0.3)
    a.axvspan(0, 2, color="0.9")
    a.legend()
ax[0].set_ylabel("dF/F")
plt.show()
print("range of plotted means:", round(min(v.mean(0).min() for v in traces.values()), 4), "to", round(max(v.mean(0).max() for v in traces.values()), 4))

# %% [markdown]
# ## Contrast response model selection (fig2e claims)
#
# Responsive cells; trial responses at the cell's peak direction (peak over all conditions, as code
# LP_HP_model_selection); readings (a) all six contrasts (Methods) and (b) without 60% (code).

# %%
def model_selection(rng, lines=M.LINES, col="resp_m"):
    rows = []
    for line in lines:
        df = cells[(cells.line == line) & cells[col]]
        for s in df.session.unique():
            d = data[s]
            tr = d["trials"]
            pdir, _ = M.peak_conditions(CR[s][0], rng)
            for c in df[df.session == s].cell.values:
                row = dict(line=line, session=s, mouse=df[df.session == s].mouse.iloc[0], cell=c)
                for reading, cons in [("a", [5, 10, 20, 40, 60, 80]), ("b", [5, 10, 20, 40, 80])]:
                    m = (tr.direction.values == M.DIRECTIONS[pdir[c]]) & np.isin(np.round(tr.contrast.values * 100), cons)
                    aic = M.fit_contrast_models(d["mse"][m, c], np.round(tr.contrast.values[m] * 100), cons, rng)
                    best = min(aic, key=lambda k: aic[k]) if np.isfinite(list(aic.values())).all() else "none"
                    row[reading] = best
                rows.append(row)
    return pd.DataFrame(rows)


t = time.time()
MS = model_selection(np.random.default_rng(seed("fig2e-vip-low-sst-high")))
print(f"{time.time() - t:.0f} s; cells fitted:", len(MS))
for reading in ["a", "b"]:
    ct = pd.crosstab(MS.line, MS[reading], normalize="index").reindex(M.LINES)
    ct["n"] = MS.groupby("line").size()
    print(f"reading ({reading}):")
    print(ct.round(3).to_string())

# %% [markdown]
# ## fig2e-vip-low-sst-high
#
# > By model selection among rising, falling and band-pass sigmoid contrast response functions,
# > nearly all responsive VIP neurons are low contrast preferring and nearly all responsive SST
# > neurons are high contrast preferring.

# %% tags=claim:fig2e-vip-low-sst-high
def vs_fracs(ms):
    out = {}
    for reading in ["a", "b"]:
        v = (ms[ms.line == "Vip"][reading] == "LP").mean()
        s = (ms[ms.line == "Sst"][reading] == "HP").mean()
        s_no250 = (ms[(ms.line == "Sst") & (ms.session != 788395529)][reading] == "HP").mean()
        out[reading] = dict(vip_LP=round(v, 3), sst_HP=round(s, 3), sst_HP_no250=round(s_no250, 3))
    return out


print("claim seed:", vs_fracs(MS))
for off in SEED_OFFSETS[1:]:
    ms = model_selection(np.random.default_rng(seed("fig2e-vip-low-sst-high") + off), lines=["Vip", "Sst"])
    print(off, vs_fracs(ms))
print("Vip LP by mouse (a):", MS[MS.line == "Vip"].groupby("mouse").a.apply(lambda x: round((x == "LP").mean(), 3)).to_dict())
print("Sst HP by mouse (a):", MS[MS.line == "Sst"].groupby("mouse").a.apply(lambda x: round((x == "HP").mean(), 3)).to_dict())
ms_c = model_selection(np.random.default_rng(seed("fig2e-vip-low-sst-high", 1)), lines=["Vip", "Sst"], col="resp_c")
print("code's responsive cells:", vs_fracs(ms_c))

# %% [markdown]
# ## fig2e-pyramidal-layer-progression
#
# > Contrast preference of pyramidal neurons varies with layer, from a mixture of low and high
# > contrast preferring neurons in layer 2/3 to almost exclusively high contrast preferring neurons in
# > layers 5 and 6.

# %% tags=claim:fig2e-pyramidal-layer-progression
def hier_boot(ms, line, reading, rng, n=10000):
    """Code model_by_cre_CI_plot: per-session resampled fractions, then mice and sessions."""
    df = ms[ms.line == line]
    sess = df.session.unique()
    mice = np.array([df[df.session == s].mouse.iloc[0] for s in sess])
    shuf = np.zeros((len(sess), n))
    for i, s in enumerate(sess):
        x = (df[df.session == s][reading] == "HP").values
        shuf[i] = (rng.integers(len(x), size=(len(x), n)) < x.sum()).mean(0) if len(x) else np.nan
    um = np.unique(mice)
    pick_m = rng.integers(len(um), size=(len(sess), n))
    out = np.zeros((len(sess), n))
    for im, mo in enumerate(um):
        ms_idx = np.where(mice == mo)[0]
        pick_s = ms_idx[rng.integers(len(ms_idx), size=(len(sess), n))]
        out = np.where(pick_m == im, pick_s, out)
    out = out.astype(int)
    return shuf[out, rng.integers(n, size=(len(sess), n))].mean(0)


def pairwise_p(a, b):
    p = (a - b < 0).mean()
    return min(p, 1 - p)


PYR = ["Cux2", "Rorb", "Rbp4", "Ntsr1"]
res = {}
for off in SEED_OFFSETS:
    rng = np.random.default_rng(seed("fig2e-pyramidal-layer-progression") + off)
    for reading in ["a", "b"]:
        frac = {l: (MS[MS.line == l][reading] == "HP").mean() for l in PYR}
        boots = {l: hier_boot(MS, l, reading, rng) for l in PYR}
        p_rbp4 = pairwise_p(boots["Cux2"], boots["Rbp4"])
        p_ntsr1 = pairwise_p(boots["Cux2"], boots["Ntsr1"])
        holds = (min(frac, key=frac.get) == "Cux2" and 0.2 <= frac["Cux2"] <= 0.8 and frac["Rbp4"] >= 0.9
                 and frac["Ntsr1"] >= 0.9 and p_rbp4 < 0.05 and p_ntsr1 < 0.05)
        res[(off, reading)] = dict(**{f"HP {l}": round(frac[l], 3) for l in PYR}, p_cux2_rbp4=p_rbp4, p_cux2_ntsr1=p_ntsr1, holds=holds)
print(pd.DataFrame(res).T.to_string())
# median contrast centre of mass at the peak direction (Figure 2f)
rng = np.random.default_rng(seed("fig2e-pyramidal-layer-progression", 1))
com = {}
for line in M.LINES:
    df, cr, _ = line_cells(line)
    pdir, _ = M.peak_conditions(cr, rng)
    R = np.clip(cr[np.arange(len(cr)), pdir, :], 0, None)
    com[line] = np.median(np.exp((R * np.log(M.CONTRASTS * 100)).sum(1) / R.sum(1)))
print("median contrast centre of mass (%):", {k: round(v, 1) for k, v in com.items()})
print("HP fraction per session (a):", MS[MS.line.isin(PYR)].groupby(["line", "session"]).a.apply(lambda x: round((x == "HP").mean(), 2)).to_dict())

# %% [markdown]
# ## fig2e-layer4-both-preferences
#
# > Layer 4 (Rorb) holds substantial populations of both high and low contrast preferring pyramidal
# > neurons.

# %% tags=claim:fig2e-layer4-both-preferences
for reading in ["a", "b"]:
    x = MS[MS.line == "Rorb"][reading]
    print(f"reading ({reading}): n {len(x)}, LP {(x == 'LP').mean():.3f}, HP {(x == 'HP').mean():.3f}, BP {(x == 'BP').mean():.3f}")
print("by mouse (a):", MS[MS.line == "Rorb"].groupby("mouse").a.apply(lambda x: (round((x == "LP").mean(), 3), round((x == "HP").mean(), 3))).to_dict())

# %% [markdown]
# ## fig2-sst-weak-selectivity and fig2-pyramidal-selective-tile-directions
#
# gOSI (two readings: 2 theta, as the code, and theta, as the flattened Methods) and DSI at each
# responsive cell's peak contrast.

# %%
rng = np.random.default_rng(seed("fig2-sst-weak-selectivity"))
SELV = {}
for line in M.LINES:
    for s250 in [True, False]:
        df, cr, _ = line_cells(line, sst250=s250)
        pdir, pcon = M.peak_conditions(cr, rng)
        g2, g1, dsi = M.selectivity(cr, pdir, pcon)
        SELV[(line, s250)] = dict(n=len(df), gOSI_2theta=np.nanmedian(g2), gOSI_theta=np.nanmedian(g1), DSI=np.nanmedian(dsi),
                                  pdir=pdir, nan=int(np.isnan(dsi).sum()))
selt = pd.DataFrame({l: {k: v for k, v in SELV[(l, True)].items() if k != "pdir"} for l in M.LINES}).T
print(selt.to_string())

# %% tags=claim:fig2-sst-weak-selectivity
for s250 in [True, False]:
    sst = SELV[("Sst", s250)]
    below = {k: all(sst[k] < SELV[(p, True)][k] for p in PYR) for k in ["gOSI_2theta", "gOSI_theta", "DSI"]}
    print(f"Sst with 250 um session {s250}: medians gOSI(2theta) {sst['gOSI_2theta']:.3f}, gOSI(theta) {sst['gOSI_theta']:.3f}, DSI {sst['DSI']:.3f}; below all four pyramidal lines: {below}")
print("Sst vector sum at 60% and 80% against the bound:")
print(t23[(t23.line == "Sst") & t23.contrast.isin([60, 80])][["contrast", "n", "r", "angle", "bound", "exceeds"]].round(3).to_string(index=False))
vt_no = VT[("resp_m", False)]
nb = M.null_bound(int(vt_no[vt_no.line == "Sst"].n.iloc[0]), np.random.default_rng(seed("fig2-sst-weak-selectivity", 1)))
print("without the 250 um session:", vt_no[(vt_no.line == "Sst") & vt_no.contrast.isin([60, 80])][["contrast", "n", "r", "angle"]].round(3).to_string(index=False), "bound", round(nb, 3))
print("Sst high contrast preferring (fig2e):", vs_fracs(MS))

# %% tags=claim:fig2-pyramidal-selective-tile-directions
for k in ["gOSI_2theta", "gOSI_theta", "DSI"]:
    print(k, {p: round(SELV[(p, True)][k], 3) for p in PYR}, "| Vip", round(SELV[("Vip", True)][k], 3), "| Sst", round(SELV[("Sst", True)][k], 3),
          "| every pyramidal line above both:", all(SELV[(p, True)][k] > max(SELV[("Vip", True)][k], SELV[("Sst", True)][k]) for p in PYR))
for p in PYR:
    fr = np.bincount(SELV[(p, True)]["pdir"], minlength=8) / SELV[(p, True)]["n"]
    print(p, "fraction per peak direction:", dict(zip(M.DIRECTIONS.tolist(), fr.round(3))), "| all >= 2%:", bool((fr >= 0.02).all()))

# %% [markdown]
# ## fig2-transition-near-20-percent
#
# > Response magnitudes change in concert near 20% contrast across all Cre lines and layers.

# %% tags=claim:fig2-transition-near-20-percent
rng = np.random.default_rng(seed("fig2-transition-near-20-percent"))
steps = ["5-10", "10-20", "20-40", "40-60", "60-80"]
rows = {}
for line in M.LINES:
    df, cr, bl = line_cells(line)
    pdir, _ = M.peak_conditions(cr, rng)
    curve = (cr[np.arange(len(cr)), pdir, :] - bl[:, None]).mean(0)
    dif = np.diff(curve)
    rows[line] = dict(**{f"{int(c * 100)}%": v for c, v in zip(M.CONTRASTS, curve)}, largest=steps[int(np.argmax(np.abs(dif)))],
                      **{f"d {s}": v for s, v in zip(steps, dif)})
tr_t = pd.DataFrame(rows).T
print(tr_t.to_string())
n_near = tr_t.largest.isin(["10-20", "20-40"]).sum()
print("lines whose largest change is 10-20 or 20-40:", n_near, "of 6")
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 2400 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part4 2>&1 | grep -v Warn | tail -150
```

```
105 s
       sbc_code  sbc_legend    n
line                            
Vip       0.190       0.397   63
Sst       0.015       0.015   66
Cux2      0.098       0.160  338
Rorb      0.042       0.078  640
Rbp4      0.033       0.154   91
Ntsr1     0.027       0.084  297
Sst without the 250 um session: {'sbc_code': 0.019, 'sbc_legend': 0.019}
Vip by mouse: {669165768: {'sbc_code': 0.105, 'sbc_legend': 0.263}, 673647168: {'sbc_code': 0.318, 'sbc_legend': 0.545}, 678530120: {'sbc_code': 0.136, 'sbc_legend': 0.364}}
criterion holds, code reading: False | legend reading: False
cells near the threshold: 79
1000 [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.078, 0.154, 0.084]] False False
2000 [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.078, 0.154, 0.084]] False False
3000 [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.078, 0.154, 0.084]] False False
4000 [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.078, 0.154, 0.084]] False False
--- [tags=claim:fig2d-vip-suppressed-by-contrast] 438.8s
Vip cells: 63
a5: response mean 0.1488, SE 0.0243, cells above 0: 61
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('src.py').read()
old="""    redo = sbc_percentiles(rng, sessions={s for s in near if len(near[s])})
    for s, v in redo.items():
        pc[s][near[s]] = v[near[s]]"""
new="""    for s in near:
        if len(near[s]):
            d = data[s]
            tr = d["trials"]
            c80 = np.isclose(tr.contrast.values, 0.8)
            masks = [c80 & (tr.direction.values == a) for a in M.DIRECTIONS] + [c80]
            pc[s][near[s]] = M.blank_subtracted_percentiles(d["mse"][:, near[s]], tr, rng, masks)"""
assert old in s; s=s.replace(old,new); open('src.py','w').write(s)
E
cat >> $TMPDIR/nb/src.py <<'E'

# %% [markdown] part5
# ## Running and stationary trials (Figure 3 claims)
#
# Vip, Sst, Cux2 and Rorb (code cres[:4]). Running trials have a mean speed of at least 1 cm/s. A
# condition (and the blank) enters for a session only with at least four running and four
# stationary trials; sessions need at least three responsive cells and a line at least three
# sessions (Methods; code plot_tuning_split_by_run_state). Responses are blank-subtracted within run
# state. Cells: responsive cells (O5, main) or all cells of the included sessions (variant).

# %%
F3_LINES = ["Vip", "Sst", "Cux2", "Rorb"]
rng = np.random.default_rng(seed("fig3-running-increases-activity"))
F3 = {}
for line in F3_LINES:
    for sst250 in ([True, False] if line == "Sst" else [True]):
        for col in ["resp_m", "all"]:
            runs, stats, peak, ses_used = [], [], [], 0
            for s in sel[sel.line == line].session:
                if not sst250 and s == 788395529:
                    continue
                d = data[s]
                is_run = d["running"] >= M.RUN_THRESHOLD
                r, st, rb, sb = M.run_split(d["mse"], d["trials"], is_run)
                c_resp = cells[(cells.session == s) & cells.resp_m].cell.values
                if len(c_resp) < 3:
                    continue
                idx = c_resp if col == "resp_m" else np.arange(d["mse"].shape[1])
                pdir, _ = M.peak_conditions(CR[s][0], rng)
                runs.append(r[idx] - rb[idx, None, None])
                stats.append(st[idx] - sb[idx, None, None])
                peak.append(pdir[idx])
                ses_used += 1
            F3[(line, sst250, col)] = dict(run=np.concatenate(runs), stat=np.concatenate(stats), pdir=np.concatenate(peak), sessions=ses_used)
for k, v in F3.items():
    print(k, "cells", len(v["run"]), "sessions", v["sessions"], "| conditions without enough trials (of 48):",
          int(np.isnan(v["run"][:, :, :].reshape(len(v["run"]), -1)).all(0).sum()))
for s in sel[sel.line.isin(F3_LINES)].session:
    d = data[s]
    print(s, sel.set_index("session").line[s], "running trials:", round(float((d["running"] >= 1).mean()), 3))


def pop_maps(v):
    n = np.isfinite(v["run"]).sum(0)
    with np.errstate(all="ignore"):
        return (np.nanmean(v["run"], 0), np.nanmean(v["stat"], 0),
                np.nanstd(v["run"], 0) / np.sqrt(n), np.nanstd(v["stat"], 0) / np.sqrt(n))


def peak_curves(v):
    i = np.arange(len(v["run"]))
    return v["run"][i, v["pdir"], :], v["stat"][i, v["pdir"], :]

# %% [markdown]
# ## fig3-running-increases-activity
#
# > VIP, SST, layer 2/3 and layer 4 pyramidal neurons have higher activity during grating
# > presentations when the mouse is running than when it is stationary.

# %% tags=claim:fig3-running-increases-activity
rows = []
for (line, s250, col), v in F3.items():
    with np.errstate(all="ignore"):
        a_run, a_stat = np.nanmean(v["run"]), np.nanmean(v["stat"])
        pr, ps = peak_curves(v)
        b_run, b_stat = np.nanmean(np.nanmean(pr, 1)), np.nanmean(np.nanmean(ps, 1))
        per_cell = np.nanmean((v["run"] - v["stat"]).reshape(len(v["run"]), -1), 1)
    ok = np.isfinite(per_cell)
    w = wilcoxon(per_cell[ok]) if ok.sum() > 0 else None
    rows.append(dict(line=line, sst250=s250, cells=col, n=len(v["run"]), a_run=a_run, a_stat=a_stat, b_run=b_run, b_stat=b_stat,
                     cells_run_higher=f"{int((per_cell[ok] > 0).sum())}/{int(ok.sum())}", wilcoxon_p=w.pvalue if w else np.nan))
f3t = pd.DataFrame(rows)
print(f3t.to_string())
main = f3t[(f3t.cells == "resp_m") & f3t.sst250]
print("lines with running above stationary, reading (a):", int((main.a_run > main.a_stat).sum()), "| reading (b):", int((main.b_run > main.b_stat).sum()))

# %% [markdown]
# ## fig3-vip-running-front-to-back
#
# > During running the VIP population response is tuned to low contrast front-to-back motion like
# > single VIP neurons, while in stationary mice the VIP population responds only weakly to low
# > contrast front-to-back motion and not to other gratings.

# %% tags=claim:fig3-vip-running-front-to-back
for col in ["resp_m", "all"]:
    mr, ms_, er, es = pop_maps(F3[("Vip", True, col)])
    i, j = np.unravel_index(np.nanargmax(mr), mr.shape)
    print(f"cells {col}: running map peak at {M.DIRECTIONS[i]} deg, {int(M.CONTRASTS[j] * 100)}%: running {mr[i, j]:.4f}, stationary {ms_[i, j]:.4f} (SE {es[i, j]:.4f})")
    other = np.ones_like(ms_, bool)
    other[i, j] = False
    exceed = other & (ms_ > 2 * es)
    print("  other stationary conditions above 2 SE:", int(np.nansum(exceed)), [(int(M.DIRECTIONS[a]), int(M.CONTRASTS[b] * 100), round(ms_[a, b], 4), round(es[a, b], 4)) for a, b in zip(*np.where(exceed))])
    print("  running map (rows direction, columns contrast):")
    print(pd.DataFrame(mr, index=M.DIRECTIONS, columns=(M.CONTRASTS * 100).astype(int)).round(4).to_string())
    print("  stationary map:")
    print(pd.DataFrame(ms_, index=M.DIRECTIONS, columns=(M.CONTRASTS * 100).astype(int)).round(4).to_string())

# %% [markdown]
# ## fig3-sst-running-high-contrast
#
# > Running increases the SST population response to high contrast gratings; that response is
# > largest to front-to-back motion but strong to the other directions as well.

# %% tags=claim:fig3-sst-running-high-contrast
for s250 in [True, False]:
    mr, ms_, er, es = pop_maps(F3[("Sst", s250, "resp_m")])
    hr, hs = mr[:, 4:].mean(1), ms_[:, 4:].mean(1)
    print(f"with 250 um session {s250}: high contrast running mean over directions {hr.mean():.4f}, stationary {hs.mean():.4f}")
    print("  running 60-80% tuning by direction:", dict(zip(M.DIRECTIONS.tolist(), hr.round(4))), "| peak", M.DIRECTIONS[np.argmax(hr)],
          "| min/peak", round(hr.min() / hr.max(), 3))

# %% [markdown]
# ## fig3-cux2-low-over-high and fig3-rorb-comparable-across-contrast

# %%
def low_high(v):
    mr, ms_, _, _ = pop_maps(v)
    pr, ps = peak_curves(v)
    with np.errstate(all="ignore"):
        out = {"a": dict(low_run=np.nanmean(mr[:, :2]), high_run=np.nanmean(mr[:, 4:]), low_stat=np.nanmean(ms_[:, :2]), high_stat=np.nanmean(ms_[:, 4:])),
               "b": dict(low_run=np.nanmean(np.nanmean(pr, 0)[:2]), high_run=np.nanmean(np.nanmean(pr, 0)[4:]),
                         low_stat=np.nanmean(np.nanmean(ps, 0)[:2]), high_stat=np.nanmean(np.nanmean(ps, 0)[4:]))}
    return out, np.nanmean(mr[:, :2], 1)


LH = {line: low_high(F3[(line, True, "resp_m")]) for line in F3_LINES}

# %% tags=claim:fig3-cux2-low-over-high
out, low_dir = LH["Cux2"]
for r_, v in out.items():
    print(f"reading ({r_}):", {k: round(x, 4) for k, x in v.items()}, "| low > high running:", v["low_run"] > v["high_run"], "stationary:", v["low_stat"] > v["high_stat"])
print("low contrast running response by direction:", dict(zip(M.DIRECTIONS.tolist(), low_dir.round(4))), "| all above 0:", bool((low_dir > 0).all()))
o2, ld2 = low_high(F3[("Cux2", True, "all")])
print("all cells of the included sessions:", {r_: {k: round(x, 4) for k, x in v.items()} for r_, v in o2.items()}, "| low by direction all > 0:", bool((ld2 > 0).all()))

# %% tags=claim:fig3-rorb-comparable-across-contrast
out, _ = LH["Rorb"]
for r_, v in out.items():
    ratio_run = v["low_run"] / v["high_run"]
    ratio_stat = v["low_stat"] / v["high_stat"]
    enh = (v["low_run"] - v["low_stat"]) / (v["high_run"] - v["high_stat"])
    ok = all(0.67 <= x <= 1.5 for x in [ratio_run, ratio_stat, enh])
    print(f"reading ({r_}): low/high running {ratio_run:.3f}, stationary {ratio_stat:.3f}, enhancement low/high {enh:.3f}; all within 0.67-1.5: {ok}")
    print("   ", {k: round(x, 4) for k, x in v.items()})
mr, ms_, _, _ = pop_maps(F3[("Rorb", True, "resp_m")])
print("Rorb conditions left out (no 4 running and 4 stationary trials in any session):", int(np.isnan(mr).sum()))

# %% [markdown]
# ## fig3-low-contrast-enhancement-specific
#
# > Locomotion enhances responses to low contrast gratings substantially, and this enhancement is
# > specific to layer 2/3 pyramidal neurons and VIP neurons.

# %% tags=claim:fig3-low-contrast-enhancement-specific
enh = {}
for line in F3_LINES:
    v = LH[line][0]["b"]
    enh[line] = dict(diff=v["low_run"] - v["low_stat"], ratio=v["low_run"] / v["low_stat"], low_run=v["low_run"], low_stat=v["low_stat"])
et = pd.DataFrame(enh).T
print(et.round(4).to_string())
for m in ["diff", "ratio"]:
    ok = all(et.loc[a, m] > et.loc[b, m] for a in ["Cux2", "Vip"] for b in ["Sst", "Rorb"])
    print(f"reading {m}: Cux2 and Vip each above Sst and Rorb: {ok}")
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 2400 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part3 2>&1 | grep -v Warn | sed -n '/part4\|claim:fig2c-l23/,$p' | grep -v "^ *seed\|^    0 6" | tail -150
```

```
Ntsr1  132.0     0.730704    0.455066  0.612579  0.0
--- [] 0.0s
Sst with 250 um session True: medians gOSI(2theta) 0.381, gOSI(theta) 0.215, DSI 0.360; below all four pyramidal lines: {'gOSI_2theta': True, 'gOSI_theta': True, 'DSI': True}
Sst with 250 um session False: medians gOSI(2theta) 0.381, gOSI(theta) 0.234, DSI 0.379; below all four pyramidal lines: {'gOSI_2theta': True, 'gOSI_theta': True, 'DSI': True}
Sst vector sum at 60% and 80% against the bound:
 contrast  n     r  angle  bound  exceeds
       60 63 0.317 56.390  0.272     True
       80 63 0.365 48.949  0.272     True
without the 250 um session:  contrast  n     r  angle
       60 53 0.392 42.238
       80 53 0.458 51.814 bound 0.296
Sst high contrast preferring (fig2e): {'a': {'vip_LP': np.float64(0.941), 'sst_HP': np.float64(0.968), 'sst_HP_no250': np.float64(0.981)}, 'b': {'vip_LP': np.float64(0.941), 'sst_HP': np.float64(0.952), 'sst_HP_no250': np.float64(0.981)}}
--- [tags=claim:fig2-sst-weak-selectivity] 0.0s
gOSI_2theta {'Cux2': np.float64(0.515), 'Rorb': np.float64(0.739), 'Rbp4': np.float64(0.585), 'Ntsr1': np.float64(0.731)} | Vip 0.359 | Sst 0.381 | every pyramidal line above both: True
gOSI_theta {'Cux2': np.float64(0.341), 'Rorb': np.float64(0.625), 'Rbp4': np.float64(0.303), 'Ntsr1': np.float64(0.455)} | Vip 0.311 | Sst 0.215 | every pyramidal line above both: False
DSI {'Cux2': np.float64(0.535), 'Rorb': np.float64(0.822), 'Rbp4': np.float64(0.468), 'Ntsr1': np.float64(0.613)} | Vip 0.494 | Sst 0.36 | every pyramidal line above both: False
Cux2 fraction per peak direction: {0: np.float64(0.186), 45: np.float64(0.156), 90: np.float64(0.152), 135: np.float64(0.069), 180: np.float64(0.139), 225: np.float64(0.087), 270: np.float64(0.095), 315: np.float64(0.117)} | all >= 2%: True
Rorb fraction per peak direction: {0: np.float64(0.145), 45: np.float64(0.132), 90: np.float64(0.129), 135: np.float64(0.114), 180: np.float64(0.163), 225: np.float64(0.074), 270: np.float64(0.125), 315: np.float6
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/ca && grep -v "^\s*#\|^\s*$\|plt\.\|ax\." contrast_GLM.py | head -260
```

```
Thu Dec 10 22:35:28 UTC 2026
"""
Created on Tue Apr 14 19:43:27 2020
@author: dan
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from contrast_utils import get_cre_colors, center_direction_zero, shorthand, get_sessions, grating_params, load_mean_sweep_events, load_mean_sweep_running, load_sweep_table 
from contrast_metrics import chi_square_all_conditions
from contrast_running import plot_pooled_mat
def model_GLM(df,savepath):
    for area in ['VISp']:
        for cre in ['Vip-IRES-Cre','Sst-IRES-Cre','Cux2-CreERT2']:
            session_IDs = get_sessions(df,area,cre)
            savename = shorthand(area)+'_'+shorthand(cre)
            if len(session_IDs) > 0:
                lamb = K_session_cross_validation(session_IDs,savename,savepath)
                print(shorthand(cre)+ ' lambda used: ' + str(lamb))
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "def K_session_cross_validation" contrast_GLM.py; sed -n "$(grep -n 'def K_session_cross_validation' contrast_GLM.py | cut -d: -f1),\$p" contrast_GLM.py | grep -v "^\s*#\|^\s*$\|plt\.\|ax\."
```

```
397:def K_session_cross_validation(session_IDs,
def K_session_cross_validation(session_IDs,
                               savename,
                               savepath,
                               LAMBDA_SAMPLES=20):
    if os.path.isfile(savepath+savename+'_validation_performance.npy'):
        validation_performance = np.load(savepath+savename+'_validation_performance.npy')
        lambdas = np.load(savepath+savename+'_validation_lambdas.npy')
    else:
        lambdas = 10.0 ** np.linspace(-6.0,6.0,num=LAMBDA_SAMPLES)
        validation_performance = Kfold_CV(session_IDs,lambdas,savepath)
        np.save(savepath+savename+'_validation_lambdas.npy',lambdas)
        np.save(savepath+savename+'_validation_performance.npy',validation_performance)
    Kfold_performance = validation_performance.mean(axis=1)      
    if os.path.isfile(savepath+savename+'_validation_performance_fine.npy'):
        validation_performance_fine = np.load(savepath+savename+'_validation_performance_fine.npy')
        lambdas_fine = np.load(savepath+savename+'_validation_lambdas_fine.npy')
    else:
        lambda_min_idx = np.argmin(Kfold_performance)
        lambda_lb = lambdas[lambda_min_idx-1]
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/src.py <<'E'

# %% [markdown] part6
# ## Figure 4: Poisson GLMs with an L1 penalty
#
# As code 2994d41 contrast_GLM.py: responsive cells of each session; the response of each condition
# and run state (at least four trials of that state, condition_y_separate) is the mean over the
# cells' condition means, pooled over the line's sessions, times 3000. The penalty is chosen by
# leave-one-session-out cross-validation over 10^-6 to 10^6 (20 values), then 20 values between the
# neighbours of the best; the final model is refitted on the selected terms (refit=True), and its 95%
# intervals come from that refit. Readings: design (main) the paper's 126 terms and a constant,
# (variant) the code's 128 columns with a blank-by-running term; response (b) the code's condition
# means, (a) the per-trial population response of the Methods (mean over the session's responsive
# cells of each trial's response, times 3000); a term is non-zero when (a) its weight is not zero or
# (b) its 95% interval excludes plus or minus 0.01 (code plot_param_CI).

# %%
import statsmodels.api as sm
import warnings

GLM_LINES = ["Vip", "Sst", "Cux2"]


def term_names(with_blank_run):
    names = ["blank"] + [f"dir{a}" for a in M.DIRECTIONS] + [f"con{int(c * 100)}" for c in M.CONTRASTS]
    names += [f"dir{a}xcon{int(c * 100)}" for a in M.DIRECTIONS for c in M.CONTRASTS]
    if with_blank_run:
        names += ["blankxrun"]
    names += [f"dir{a}xrun" for a in M.DIRECTIONS] + [f"con{int(c * 100)}xrun" for c in M.CONTRASTS]
    names += [f"dir{a}xcon{int(c * 100)}xrun" for a in M.DIRECTIONS for c in M.CONTRASTS] + ["run", "const"]
    return names


def design_row(direction, contrast, run, with_blank_run):
    v = [contrast is None] + [direction == a for a in M.DIRECTIONS] + [contrast == c for c in M.CONTRASTS]
    v += [direction == a and contrast == c for a in M.DIRECTIONS for c in M.CONTRASTS]
    if with_blank_run:
        v += [contrast is None and run]
    v += [direction == a and run for a in M.DIRECTIONS] + [contrast == c and run for c in M.CONTRASTS]
    v += [direction == a and contrast == c and run for a in M.DIRECTIONS for c in M.CONTRASTS] + [run, True]
    return np.array(v, float)


def session_y(s, per_trial):
    d = data[s]
    tr = d["trials"]
    idx = cells[(cells.session == s) & cells.resp_m].cell.values
    x = d["mse"][:, idx]
    is_run = d["running"] >= M.RUN_THRESHOLD
    conds = [(None, None)] + [(a, c) for a in M.DIRECTIONS for c in M.CONTRASTS]
    rows = []
    for run in [False, True]:
        for a, c in conds:
            m = (tr.blank.values if c is None else (tr.direction.values == a) & np.isclose(tr.contrast.values, c if c is not None else -1)) & (is_run == run)
            if per_trial:
                for t_ in np.where(m)[0]:
                    rows.append((a, None if c is None else round(c, 2), run, x[t_].mean() if x.shape[1] else np.nan))
            else:
                rows.append((a, None if c is None else round(c, 2), run, x[m].mean(0) if m.sum() >= 4 else np.full(x.shape[1], np.nan)))
    return rows


def pooled_Xy(sessions, per_trial, with_blank_run):
    if per_trial:
        rows = [r for s in sessions for r in session_y(s, True)]
        X = np.array([design_row(a, c, run, with_blank_run) for a, c, run, _ in rows])
        y = np.array([r[3] for r in rows]) * 3000
    else:
        per = [session_y(s, False) for s in sessions]
        X = np.array([design_row(a, c, run, with_blank_run) for a, c, run, _ in per[0]])
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            y = np.nanmean(np.concatenate([np.array([r[3] for r in p]) for p in per], axis=1), axis=1) * 3000
    ok = np.isfinite(y)
    return X[ok], y[ok]


def fit(X, y, lam, refit=False):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return sm.GLM(y, X, family=sm.families.Poisson()).fit_regularized(method="elastic_net", alpha=lam, maxiter=200, L1_wt=1.0, refit=refit)


def cv_lambda(sessions, per_trial, with_blank_run):
    folds = [(pooled_Xy([s for s in sessions if s != t_], per_trial, with_blank_run), pooled_Xy([t_], per_trial, with_blank_run)) for t_ in sessions]

    def perf(lams):
        out = np.zeros((len(lams), len(folds)))
        for i, lam in enumerate(lams):
            for j, ((Xtr, ytr), (Xte, yte)) in enumerate(folds):
                r = fit(Xtr, ytr, lam)
                out[i, j] = np.mean((yte - np.exp(Xte @ r.params)) ** 2)
        return out

    lams = 10.0 ** np.linspace(-6, 6, 20)
    p = perf(lams).mean(1)
    i = int(np.argmin(p))
    fine = np.linspace(lams[max(i - 1, 0)], lams[min(i + 2, len(lams) - 1)], 20)
    allp = np.concatenate([p, perf(fine).mean(1)])
    alll = np.concatenate([lams, fine])
    return alll[int(np.argmin(allp))]


GLM = {}
t = time.time()
for line in GLM_LINES:
    sessions = list(sel[sel.line == line].session)
    for per_trial in [False, True]:
        for wbr in [False, True]:
            t1 = time.time()
            lam = cv_lambda(sessions, per_trial, wbr)
            X, y = pooled_Xy(sessions, per_trial, wbr)
            res = fit(X, y, lam, refit=True)
            params = np.asarray(res.params)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                ci = np.asarray(res.conf_int(alpha=0.05))
            GLM[(line, per_trial, wbr)] = dict(lam=lam, params=params, ci=ci, names=term_names(wbr), rows=len(y))
            print(line, "per-trial" if per_trial else "condition means", "128 columns" if wbr else "127 columns",
                  f"rows {len(y)}, lambda {lam:.3g}, {time.time() - t1:.0f} s", flush=True)
print(f"GLMs done in {time.time() - t:.0f} s")
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import time, pickle, re, numpy as np, warnings
src=open('/tmp/claude-1001/nb/src.py').read()
blocks=re.split(r'^# %%', src, flags=re.M)[1:]
g=pickle.load(open('/tmp/claude-1001/state2.pkl','rb'))
first=[b for b in blocks if not b.partition('\n')[0].strip().startswith('[markdown]')][0]
exec(first.partition('\n')[2],g)
# GLM cell: exec defs only, time one CV fit
body=[b for b in blocks if 'GLM_LINES = ' in b][0].partition('\n')[2]
defs=body.split('GLM = {}')[0]
exec(defs,g)
sessions=list(g['sel'][g['sel'].line=='Vip'].session)
t=time.time(); X,y=g['pooled_Xy'](sessions,False,False); print(X.shape,y.shape,time.time()-t)
t=time.time(); r=g['fit'](X,y,1e-3); print('fit cond',time.time()-t,(r.params!=0).sum())
t=time.time(); X2,y2=g['pooled_Xy'](sessions,True,False); print(X2.shape,time.time()-t)
t=time.time(); r=g['fit'](X2,y2,1e-3); print('fit trial',time.time()-t,(r.params!=0).sum())
E
```

```
(98, 127) (98,) 0.06256675720214844
fit cond 4.7824342250823975 93
(4320, 127) 0.258955717086792
fit trial 22.59029722213745 101
```

**Agent calls Bash**

```bash
cat >> entries/millman-2020/millman.py <<'E'


# --- Poisson GLM with an L1 penalty --------------------------------------------------------


def poisson_l1(X, y, alpha, maxit=20000, tol=1e-9):
    """Minimise mean(exp(Xw) - y Xw) + alpha * sum|w| (statsmodels' elastic_net objective with
    L1_wt=1 and a scalar alpha, every column penalised, as code contrast_GLM.py calls it) by
    accelerated proximal gradient with backtracking. A faster solver of the same objective; the
    notebook compares its selected terms with statsmodels' at the chosen penalty."""
    n, p = X.shape
    def f(w):
        eta = np.clip(X @ w, -50, 50)
        return np.mean(np.exp(eta) - y * eta)
    w = np.zeros(p)
    z = w.copy()
    t, L = 1.0, 1.0
    for _ in range(maxit):
        eta = np.clip(X @ z, -50, 50)
        g = X.T @ (np.exp(eta) - y) / n
        fz = f(z)
        while True:
            u = z - g / L
            wn = np.sign(u) * np.maximum(np.abs(u) - alpha / L, 0)
            dlt = wn - z
            if f(wn) <= fz + g @ dlt + 0.5 * L * dlt @ dlt + 1e-12:
                break
            L *= 2
        tn = (1 + np.sqrt(1 + 4 * t * t)) / 2
        z = wn + ((t - 1) / tn) * (wn - w)
        if np.linalg.norm(wn - w) < tol * max(1.0, np.linalg.norm(w)):
            w = wn
            break
        w, t = wn, tn
        L *= 0.9
    return w
E
. $TMPDIR/dev/bin/activate && cd entries/millman-2020 && python - <<'E' 2>&1 | grep -v Warn
import time, pickle, re, numpy as np, warnings, importlib
src=open('/tmp/claude-1001/nb/src.py').read()
blocks=re.split(r'^# %%', src, flags=re.M)[1:]
g=pickle.load(open('/tmp/claude-1001/state2.pkl','rb'))
first=[b for b in blocks if not b.partition('\n')[0].strip().startswith('[markdown]')][0]
exec(first.partition('\n')[2],g)
body=[b for b in blocks if 'GLM_LINES = ' in b][0].partition('\n')[2]
exec(body.split('GLM = {}')[0],g)
M=g['M']
sessions=list(g['sel'][g['sel'].line=='Vip'].session)
X,y=g['pooled_Xy'](sessions,False,False)
for lam in [1e-3,1e-2,1e-1]:
  t=time.time(); w=M.poisson_l1(X,y,lam); t1=time.time()-t
  r=g['fit'](X,y,lam); 
  obj=lambda w: np.mean(np.exp(X@w)-y*(X@w))+lam*np.abs(w).sum()
  print(lam,'fista',round(t1,2),(w!=0).sum(),obj(w),'| sm',(r.params!=0).sum(),obj(np.asarray(r.params)))
X2,y2=g['pooled_Xy'](sessions,True,False)
t=time.time(); w=M.poisson_l1(X2,y2,1e-2); print('trial',time.time()-t,(w!=0).sum())
E
```

```
Exit code 1
/bin/bash: line 1: entries/millman-2020/millman.py: No such file or directory
/bin/bash: line 39: cd: entries/millman-2020: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat >> entries/millman-2020/millman.py <<'E'


# --- Poisson GLM with an L1 penalty --------------------------------------------------------


def poisson_l1(X, y, alpha, maxit=20000, tol=1e-9):
    """Minimise mean(exp(Xw) - y Xw) + alpha * sum|w| (statsmodels' elastic_net objective with
    L1_wt=1 and a scalar alpha, every column penalised, as code contrast_GLM.py calls it) by
    accelerated proximal gradient with backtracking. A faster solver of the same objective; the
    notebook compares its selected terms with statsmodels' at the chosen penalty."""
    n, p = X.shape
    def f(w):
        eta = np.clip(X @ w, -50, 50)
        return np.mean(np.exp(eta) - y * eta)
    w = np.zeros(p)
    z = w.copy()
    t, L = 1.0, 1.0
    for _ in range(maxit):
        eta = np.clip(X @ z, -50, 50)
        g = X.T @ (np.exp(eta) - y) / n
        fz = f(z)
        while True:
            u = z - g / L
            wn = np.sign(u) * np.maximum(np.abs(u) - alpha / L, 0)
            dlt = wn - z
            if f(wn) <= fz + g @ dlt + 0.5 * L * dlt @ dlt + 1e-12:
                break
            L *= 2
        tn = (1 + np.sqrt(1 + 4 * t * t)) / 2
        z = wn + ((t - 1) / tn) * (wn - w)
        if np.linalg.norm(wn - w) < tol * max(1.0, np.linalg.norm(w)):
            w = wn
            break
        w, t = wn, tn
        L *= 0.9
    return w
E
. $TMPDIR/dev/bin/activate && cd entries/millman-2020 && python - <<'E' 2>&1 | grep -v Warn
import time, pickle, re, numpy as np, warnings, importlib
src=open('/tmp/claude-1001/nb/src.py').read()
blocks=re.split(r'^# %%', src, flags=re.M)[1:]
g=pickle.load(open('/tmp/claude-1001/state2.pkl','rb'))
first=[b for b in blocks if not b.partition('\n')[0].strip().startswith('[markdown]')][0]
exec(first.partition('\n')[2],g)
body=[b for b in blocks if 'GLM_LINES = ' in b][0].partition('\n')[2]
exec(body.split('GLM = {}')[0],g)
M=g['M']
sessions=list(g['sel'][g['sel'].line=='Vip'].session)
X,y=g['pooled_Xy'](sessions,False,False)
for lam in [1e-3,1e-2,1e-1]:
  t=time.time(); w=M.poisson_l1(X,y,lam); t1=time.time()-t
  r=g['fit'](X,y,lam); 
  obj=lambda w: np.mean(np.exp(X@w)-y*(X@w))+lam*np.abs(w).sum()
  print(lam,'fista',round(t1,2),(w!=0).sum(),obj(w),'| sm',(r.params!=0).sum(),obj(np.asarray(r.params)))
X2,y2=g['pooled_Xy'](sessions,True,False)
t=time.time(); w=M.poisson_l1(X2,y2,1e-2); print('trial',time.time()-t,(w!=0).sum())
E
```

```
0.001 fista 1.15 97 -29.005806207906783 | sm 93 -28.98396088327753
0.01 fista 1.15 74 -28.72442378279335 | sm 60 -28.55948268459569
0.1 fista 0.17 27 -27.20405859760825 | sm 23 -26.764951478286235
trial 12.255412578582764 77
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import time, pickle, re, numpy as np
src=open('/tmp/claude-1001/nb/src.py').read()
blocks=re.split(r'^# %%', src, flags=re.M)[1:]
g=pickle.load(open('/tmp/claude-1001/state2.pkl','rb'))
first=[b for b in blocks if not b.partition('\n')[0].strip().startswith('[markdown]')][0]
exec(first.partition('\n')[2],g)
body=[b for b in blocks if 'GLM_LINES = ' in b][0].partition('\n')[2]
exec(body.split('GLM = {}')[0],g)
M=g['M']
sessions=list(g['sel'][g['sel'].line=='Vip'].session)
X,y=g['pooled_Xy'](sessions,False,False)
X2,y2=g['pooled_Xy'](sessions,True,False)
for tol in [1e-6,1e-7]:
  for lam in [1e-4,1e-2,1e-1,1]:
    t=time.time(); w=M.poisson_l1(X,y,lam,tol=tol); t1=time.time()-t
    t=time.time(); w2=M.poisson_l1(X2,y2,lam,tol=tol); t2=time.time()-t
    print(tol,lam,round(t1,2),(w!=0).sum(),round(t2,2),(w2!=0).sum())
E
```

```
1e-06 0.0001 0.76 107 8.14 107
1e-06 0.01 0.37 74 2.43 77
1e-06 0.1 0.09 27 0.43 28
1e-06 1 0.01 5 0.05 4
1e-07 0.0001 1.18 107 12.36 107
1e-07 0.01 0.72 74 5.53 77
1e-07 0.1 0.12 27 0.61 28
1e-07 1 0.02 5 0.08 4
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('millman.py').read()
s=s.replace("def poisson_l1(X, y, alpha, maxit=20000, tol=1e-9):","def poisson_l1(X, y, alpha, maxit=20000, tol=1e-6, w0=None):")
s=s.replace("""    w = np.zeros(p)
    z = w.copy()
    t, L = 1.0, 1.0""","""    w = np.zeros(p) if w0 is None else w0.copy()
    z = w.copy()
    t, L = 1.0, 1.0""")
s=s.replace("""    accelerated proximal gradient with backtracking. A faster solver of the same objective; the
    notebook compares its selected terms with statsmodels' at the chosen penalty.\"\"\"""","""    accelerated proximal gradient with backtracking, stopping when a step changes the weights by
    less than tol relative to their norm (a standard choice). w0: warm start. A faster solver of
    the same objective; the notebook compares its selected terms with statsmodels' at the chosen
    penalty.\"\"\"""")
open('millman.py','w').write(s)
s=open('/tmp/claude-1001/nb/src.py').read()
old=s[s.index("def cv_lambda("):s.index("GLM = {}")]
new='''def cv_lambda(sessions, per_trial, with_blank_run):
    """Leave-one-session-out choice of the penalty, as code K_session_cross_validation (MSE of the
    held-out session); each fold's path is solved from the largest penalty down, warm-started."""
    folds = [(pooled_Xy([s for s in sessions if s != t_], per_trial, with_blank_run), pooled_Xy([t_], per_trial, with_blank_run)) for t_ in sessions]

    def perf(lams):
        out = np.zeros((len(lams), len(folds)))
        order = np.argsort(lams)[::-1]
        for j, ((Xtr, ytr), (Xte, yte)) in enumerate(folds):
            w = None
            for i in order:
                w = M.poisson_l1(Xtr, ytr, lams[i], w0=w)
                out[i, j] = np.mean((yte - np.exp(np.clip(Xte @ w, -50, 50))) ** 2)
        return out

    lams = 10.0 ** np.linspace(-6, 6, 20)
    p = perf(lams).mean(1)
    i = int(np.argmin(p))
    fine = np.linspace(lams[max(i - 1, 0)], lams[min(i + 2, len(lams) - 1)], 20)
    allp = np.concatenate([p, perf(fine).mean(1)])
    alll = np.concatenate([lams, fine])
    return alll[int(np.argmin(allp))]


'''
s=s.replace(old,new)
old2=s[s.index("GLM = {}"):]
new2='''GLM = {}
t = time.time()
for line in GLM_LINES:
    sessions = list(sel[sel.line == line].session)
    for per_trial, wbr in [(False, False), (False, True), (True, False)]:
        t1 = time.time()
        lam = cv_lambda(sessions, per_trial, wbr)
        X, y = pooled_Xy(sessions, per_trial, wbr)
        w = M.poisson_l1(X, y, lam, tol=1e-8)
        nz = np.where(w != 0)[0]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            ref = sm.GLM(y, X[:, nz], family=sm.families.Poisson()).fit()  # refit=True
            ci = np.full((X.shape[1], 2), 0.0)
            ci[nz] = np.asarray(ref.conf_int(alpha=0.05))
            params = np.zeros(X.shape[1])
            params[nz] = np.asarray(ref.params)
            sm_w = np.asarray(fit(X, y, lam).params) if not per_trial else None  # statsmodels at the same penalty
        GLM[(line, per_trial, wbr)] = dict(lam=lam, w=w, params=params, ci=ci, names=term_names(wbr), rows=len(y), sm_w=sm_w)
        print(line, "per-trial" if per_trial else "condition means", "128 columns" if wbr else "127 columns",
              f"rows {len(y)}, lambda {lam:.3g}, non-zero {len(nz)}", "" if sm_w is None else f"(statsmodels {int((sm_w != 0).sum())})",
              f"{time.time() - t1:.0f} s", flush=True)
print(f"GLMs done in {time.time() - t:.0f} s")
'''
s=s.replace(old2,new2)
open('/tmp/claude-1001/nb/src.py','w').write(s)
E
. $TMPDIR/dev/bin/activate && STATE=$TMPDIR/state2.pkl PYTHONPATH=. timeout 3000 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part6 2>&1 | grep -v Warn | tail -20
```

```
Vip condition means 127 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 19 s
Vip condition means 128 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 18 s
Vip per-trial 127 columns rows 4320, lambda 0.241, non-zero 19  136 s
Sst condition means 127 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 27 s
Sst condition means 128 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 26 s
Sst per-trial 127 columns rows 8952, lambda 0.113, non-zero 16  284 s
Cux2 condition means 127 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 9 s
Cux2 condition means 128 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 8 s
Cux2 per-trial 127 columns rows 8232, lambda 0.113, non-zero 11  125 s
GLMs done in 651 s
--- [] 651.2s
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/nb/src.py <<'E'

# %%
def term_sets(g):
    """Non-zero terms (constant left out) under each reading: weights of the converged solver,
    weights of statsmodels at the same penalty (as the code fits, maxiter 200), and terms whose
    refitted 95% interval excludes plus or minus 0.01."""
    names = np.array(g["names"])
    keep = names != "const"
    out = {"a weight": dict(zip(names[keep], g["w"][keep]))}
    if g["sm_w"] is not None:
        out["a statsmodels"] = dict(zip(names[keep], g["sm_w"][keep]))
    sig = (g["ci"][:, 0] > 0.01) | (g["ci"][:, 1] < -0.01)
    out["b interval"] = dict(zip(names[keep], np.where(sig, g["params"], 0)[keep]))
    return {k: {n: w for n, w in v.items() if w != 0} for k, v in out.items()}


TS = {key: term_sets(g) for key, g in GLM.items()}


def describe(ts):
    names = sorted(ts, key=lambda n: -abs(ts[n]))
    return ", ".join(f"{n} {ts[n]:+.2f}" for n in names)

# %% [markdown]
# ## fig4-glm-sparse-weights
#
# > Poisson GLMs with an L1 penalty of the VIP, SST and layer 2/3 pyramidal population responses
# > keep relatively few non-zero terms (12 to 15 of 126), confirming effects of running, direction and
# > contrast with limited interactions.

# %% tags=claim:fig4-glm-sparse-weights
rows = []
for (line, per_trial, wbr), sets in TS.items():
    for reading, ts in sets.items():
        n_int = sum("x" in n for n in ts)
        rows.append(dict(line=line, response="per-trial" if per_trial else "condition means", columns=128 if wbr else 127,
                         nonzero=reading, n=len(ts), interactions=n_int, in_range=10.8 <= len(ts) <= 16.5, few_interactions=n_int < len(ts) / 2))
gt = pd.DataFrame(rows)
print(gt.to_string())
combo = gt.groupby(["response", "columns", "nonzero"]).apply(lambda x: bool((x.in_range & x.few_interactions).all() and len(x) == 3))
print("\ncombinations where all three lines hold:")
print(combo.to_string())
for key, sets in TS.items():
    print(key, "a weight:", describe(sets["a weight"]))

# %% [markdown]
# ## fig4b-vip-glm-terms, fig4c-sst-glm-terms, fig4d-cux2-glm-terms

# %% tags=claim:fig4b-vip-glm-terms
VIP_GROUPS = {"blank": ["blank"], "con 5-20": ["con5", "con10", "con20"], "run": ["run"], "dir0": ["dir0"], "dir180": ["dir180"],
              "dir0xrun": ["dir0xrun"], "dir45xrun": ["dir45xrun"],
              "dir+-45 x con 5-20": [f"dir{a}xcon{c}" for a in (45, 315) for c in (5, 10, 20)]}


def group_check(ts, groups):
    hit = {g: [n for n in members if n in ts] for g, members in groups.items()}
    named = [n for v in hit.values() for n in v]
    top = sorted(ts, key=lambda n: -abs(ts[n]))[:len(named)]
    return hit, set(top) == set(named) and len(named) > 0


for key in [k for k in TS if k[0] == "Vip"]:
    for reading, ts in TS[key].items():
        hit, largest = group_check(ts, VIP_GROUPS)
        n_groups = sum(bool(v) for v in hit.values())
        print(key, reading, f"groups with a non-zero term {n_groups} of 8, named terms are the largest: {largest}")
        print("   ", {g: v for g, v in hit.items()})
        print("    all:", describe(ts))

# %% tags=claim:fig4c-sst-glm-terms
SST_GROUPS = {"con 40-80": ["con40", "con60", "con80"], "dir0": ["dir0"], "dirxrun": [f"dir{a}xrun" for a in M.DIRECTIONS]}
for key in [k for k in TS if k[0] == "Sst"]:
    for reading, ts in TS[key].items():
        hit, largest = group_check(ts, SST_GROUPS)
        ok = [len(hit["con 40-80"]) >= 1, len(hit["dir0"]) == 1, len(hit["dirxrun"]) >= 6]
        print(key, reading, f"high contrast {ok[0]}, dir0 {ok[1]}, >= 6 running by direction {ok[2]} ({len(hit['dirxrun'])}), named terms are the largest: {largest}")
        print("    all:", describe(ts))
print("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")

# %% tags=claim:fig4d-cux2-glm-terms
for key in [k for k in TS if k[0] == "Cux2"]:
    for reading, ts in TS[key].items():
        named = {"run": ["run"], "con 5-20": ["con5", "con10", "con20"], "dir": [f"dir{a}" for a in M.DIRECTIONS]}
        hit, _ = group_check(ts, named)
        others = [n for n in ts if not any(n in v for v in named.values())]
        bad = [n for n in others if "x" in n or n in ("con40", "con60", "con80")]
        ok = bool(hit["run"]) and len(hit["con 5-20"]) >= 1 and len(hit["dir"]) >= 6
        print(key, reading, f"run {bool(hit['run'])}, low contrast {len(hit['con 5-20'])}, directions {len(hit['dir'])}; other non-zero terms {others}; interaction or high contrast among them: {bad}; named part holds: {ok}")
        print("    all:", describe(ts))
E
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import sys,pickle,re
sys.argv=['x']
# run only the post-GLM cells using GLM from a quick rerun is costly; instead rerun GLM part from state2 (11 min) is too slow -> use devrun from part6 but save state
E
STATE=$TMPDIR/state6.pkl; cp $TMPDIR/state2.pkl $STATE; . $TMPDIR/dev/bin/activate && STATE=$STATE PYTHONPATH=. timeout 3000 python $TMPDIR/nb/devrun.py $TMPDIR/nb/src.py part6 2>&1 | grep -v Warn | tail -60
```

```
('Vip', False, False) a weight groups with a non-zero term 8 of 8, named terms are the largest: False
    {'blank': ['blank'], 'con 5-20': ['con5', 'con10', 'con20'], 'run': ['run'], 'dir0': ['dir0'], 'dir180': ['dir180'], 'dir0xrun': ['dir0xrun'], 'dir45xrun': ['dir45xrun'], 'dir+-45 x con 5-20': ['dir45xcon20', 'dir315xcon5', 'dir315xcon10']}
    all: con5 +1.04, run +0.99, blank +0.94, con80 -0.66, con10 +0.64, dir315xcon5 +0.61, con60 -0.59, dir0 +0.39, dir270 -0.37, dir0xrun +0.36, dir90xcon5xrun -0.34, dir45xcon20 +0.33, con20xrun +0.29, dir180xcon5 +0.29, con40 -0.25, dir315xcon10 +0.23, con20 +0.20, dir180 +0.18, dir45xrun +0.18, dir135 -0.14, con5xrun +0.12, dir315xcon5xrun +0.10, dir180xcon20 +0.03
('Vip', False, False) a statsmodels groups with a non-zero term 7 of 8, named terms are the largest: True
    {'blank': ['blank'], 'con 5-20': ['con5', 'con10', 'con20'], 'run': ['run'], 'dir0': ['dir0'], 'dir180': ['dir180'], 'dir0xrun': ['dir0xrun'], 'dir45xrun': [], 'dir+-45 x con 5-20': ['dir45xcon20', 'dir315xcon5']}
    all: con5 +1.65, blank +1.54, con10 +1.15, run +1.08, con20 +0.72, dir315xcon5 +0.68, dir0 +0.51, dir45xcon20 +0.40, dir180 +0.40, dir0xrun +0.33, dir90xcon5xrun -0.26, con20xrun +0.25, dir45 +0.19, dir315 +0.08
('Vip', False, False) b interval groups with a non-zero term 7 of 8, named terms are the largest: False
    {'blank': ['blank'], 'con 5-20': ['con5', 'con10'], 'run': ['run'], 'dir0': ['dir0'], 'dir180': [], 'dir0xrun': ['dir0xrun'], 'dir45xrun': ['dir45xrun'], 'dir+-45 x con 5-20': ['dir45xcon20', 'dir315xcon5', 'dir315xcon10']}
    all: blank +1.31, con5 +1.04, dir90xcon5xrun -0.98, run +0.93, con80 -0.78, con10 +0.71, con60 -0.69, dir45xcon20 +0.65, dir315xcon5 +0.65, dir180xcon20 +0.61, dir180xcon5 +0.60, dir315xcon10 +0.54, dir0 +0.46, dir0xrun +0.44, dir270 -0.44, con20xrun +0.38, con40 -0.30, dir45xrun +0.28
('Vip', False, True) a weight groups with a non-zero term 8 of 8, named terms are the largest: False
    {'blank': ['bl
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import pickle, pandas as pd
pd.set_option('display.width',200)
g=pickle.load(open('/tmp/claude-1001/state6.pkl','rb'))
print(g['gt'].to_string()); print(g['combo'])
E
date -u
```

```
line         response  columns        nonzero   n  interactions  in_range  few_interactions
0    Vip  condition means      127       a weight  23            11     False              True
1    Vip  condition means      127  a statsmodels  14             5      True              True
2    Vip  condition means      127     b interval  18             9     False             False
3    Vip  condition means      128       a weight  23            11     False              True
4    Vip  condition means      128  a statsmodels  14             5      True              True
5    Vip  condition means      128     b interval  18             9     False             False
6    Vip        per-trial      127       a weight  18             5     False              True
7    Vip        per-trial      127     b interval  18             5     False              True
8    Sst  condition means      127       a weight  22            12     False             False
9    Sst  condition means      127  a statsmodels  16            12      True             False
10   Sst  condition means      127     b interval   8             1     False              True
11   Sst  condition means      128       a weight  22            12     False             False
12   Sst  condition means      128  a statsmodels  16            12      True             False
13   Sst  condition means      128     b interval   8             1     False              True
14   Sst        per-trial      127       a weight  15             5      True              True
15   Sst        per-trial      127     b interval  14             4      True              True
16  Cux2  condition means      127       a weight  10             2     False              True
17  Cux2  condition means      127  a statsmodels   6             0     False              True
18  Cux2  condition means      127     b interval   5             0     False              True
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && sed -n 71,116p SSN_flexible_size.py; sed -n 178,240p SSN_flexible_size.py; sed -n 496,546p SSN_flexible_size.py; sed -n 600,720p SSN_flexible_size.py; sed -n 751,800p SSN_flexible_size.py; sed -n 957,1023p SSN_flexible_size.py
```

```
def VIP_SST_scale(W,net,savepath,steps_per_input=10):
    
    Max_input = 80.0
    N_input_steps= int(steps_per_input*Max_input)
    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
    
    VIP_SST_scale = np.round(np.linspace(0.0,1.5,num=16),decimals=3)
    
    if os.path.isfile(savepath+'VIP_SST_scale_pyr_rates.npy'):
        pyr_rates_mat = np.load(savepath+'VIP_SST_scale_pyr_rates.npy')
        pv_rates_mat = np.load(savepath+'VIP_SST_scale_pv_rates.npy')
        sst_rates_mat = np.load(savepath+'VIP_SST_scale_sst_rates.npy')
        vip_rates_mat = np.load(savepath+'VIP_SST_scale_vip_rates.npy')
        
    else:
    
        pyr_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        pv_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        sst_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        vip_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca && grep -n "stabil\|gain" SSN_flexible_size.py | head -40; sed -n 116,178p SSN_flexible_size.py | grep -v "^\s*$"
```

```
49:        plot_gain(rates[i_stim],
163:    gain_diff = pyr_rates_mat - pyr_rates_mat[:,0].reshape(len(input_strengths),1)
166:    plot_gain_matrix(gain_diff[:,:vip_scale_equals_1_idx],
294:    gain_diff = pyr_rates_mat - pyr_rates_mat_noVIP
296:    plot_gain_matrix(gain_diff[:,:-1],
308:def plot_stability_matrix(stability,
320:    stability = stability - 1.0
342:    im = ax.imshow(stability,
359:    cbar.ax.set_ylabel('E-E stability',rotation=270,fontsize=label_fontsize,labelpad=15.0)
363:        plt.savefig(savepath+'stability_'+savename+'.svg',format='svg')
365:        plt.savefig(savepath+'stability_'+savename+'.png',dpi=300)
438:def plot_gain_matrix(rates,
462:    gain = np.zeros(np.shape(rates))
464:    gain[1:] = (rates[1:] - rates[:-1]) / (delta_input.reshape(rates.shape[0]-1,1))
470:    im = ax.imshow(100*gain,
473:              vmin=-30,#-np.max(np.abs(gain)),
474:              vmax=30,#np.max(np.abs(gain)),
486:    cbar.ax.set_ylabel(r'$\Delta$'+'Pyr gain with VIP (%)',rotation=270,fontsize=label_fontsize,labelpad=15.0)
490:        plt.savefig(savepath+savename+'_'+celltype+'_gain.svg',format='svg')
492:        plt.savefig(savepath+savename+'_'+celltype+'_gain.png')
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E' 2>&1 | tail -20
import numpy as np, time, types, urllib.request
np.float=float; np.int=int
src=urllib.request.urlopen("https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/2994d41e793a06b293a0e8fcecd6722ad2fd3585/SSN_flexible_size.py").read().decode()
mod=types.ModuleType('ssn'); 
import builtins, io, contextlib
exec(compile(src,'SSN_flexible_size.py','exec'),mod.__dict__)
W=mod.get_W(); net=mod.init_net()
inp=np.linspace(0,80,801)
t=time.time()
with contextlib.redirect_stdout(io.StringIO()):
  rates,cur=mod.single_run(net,W,inp[:101],stimulus_oris=[0])
print('101 inputs',time.time()-t)
P,PV,S,V=mod.extract_rates(rates[0]); print(P[::10].round(3)); print(V[::10].round(3))
t=time.time()
with contextlib.redirect_stdout(io.StringIO()):
  rates,cur=mod.single_run(net,W,inp,stimulus_oris=[0])
print('801 inputs',time.time()-t)
P,PV,S,V=mod.extract_rates(rates[0]); print('vip peak at',inp[np.argmax(V)], 'sst peak', inp[np.argmax(S)])
E
```

```
101 inputs 6.04546594619751
[0.071 0.267 0.534 0.818 1.109 1.402 1.686 1.969 2.242 2.498 2.698]
[ 4.467  5.254  6.248  7.224  8.163  9.046  9.824 10.519 11.086 11.448
 11.12 ]
801 inputs 28.395926237106323
vip peak at 9.5 sst peak 80.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 85,104p paper/10.7554-elife.55130.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "entries/millman-2020/ssn.py",
 "content": "\"\"\"Runs of the paper's stabilized supralinear network (SSN) model, Figure 5.\n\nThe model is the paper's own code, SSN_flexible_size.py of github.com/AllenInstitute/Contrast_Analysis\nat commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 (claims file, `where`), fetched at that commit and\nrun unchanged, with two shims: `np.float` and `np.int`, removed from NumPy since the code was\nwritten, are set to the builtins they aliased. Its printing is silenced.\n\nWhere parameters come from:\n- Inputs 0 to 80 a.u. in steps of 0.1, stimulus directions 0, 30, 60, 90, -60, -30, get_W and\n  init_net defaults: code run_main_condition. VIP-to-SST scales 0 to 1.5 in 16 steps: code\n  VIP_SST_scale. PV/(PV+SST) ratios 0 to 1 in 21 steps: code PV_SST_ratio, which steps the input by\n  0.01; here by 0.1, as run_main_condition and VIP_SST_scale do (a choice for run time; the ratio\n  grid, which locates the bifurcation, is the code's).\n- E-E stability. The code at this commit plots a stability matrix but holds no function that\n  computes it. It is computed here from the Methods (Stabilized supralinear network model): for a\n  spatially homogeneous perturbation (n = 0) the E-E element of the linear response matrix is\n  g_E W_EE G_EE(0), with g_E = 2 k I the gain of the rectified quadratic at the steady-state input I\n  of the 0-degree pyramidal cell, W_EE the code's W[0, 0], and G_EE(0) the summed connection\n  profile, which the code normalises to the same value for every cell (normed_sum in\n  get_connection_matrix); E-E stability is that element minus 1 (an assumption on how the flattened\n  formula of the Methods reads, stated in the notebook).\n- A run diverges when a rate is not finite or above 1e6 (a standard choice).\n\"\"\"\n\nimport contextlib\nimport io\nimport types\nimport urllib.request\n\nimport numpy as np\n\nCOMMIT = \"2994d41e793a06b293a0e8fcecd6722ad2fd3585\"\nURL = f\"https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/{COMMIT}/SSN_flexible_size.py\"\nINPUTS = np.linspace(0.0, 80.0, 801)\n_MOD = None\n\n\ndef code():\n    \"\"\"The paper's module, fetched once per process.\"\"\"\n    global _MOD\n    if _MOD is None:\n        np.float = float\n        np.int = int\n        src = urllib.request.urlopen(URL, timeout=120).read().decode()\n        mod = types.ModuleType(\"SSN_flexible_size\")\n        exec(compile(src, \"SSN_flexible_size.py\", \"exec\"), mod.__dict__)\n        _MOD = mod\n    return _MOD\n\n\ndef normed_sum():\n    \"\"\"The summed connection profile every row is normalised to (code get_connection_matrix).\"\"\"\n    d = np.arange(180).astype(float)\n    d = np.where(d > 90, 180 - d, d)\n    return (np.exp(-.5 * d ** 2 / 30.0 ** 2) / 30. * 30.).sum()\n\n\ndef run(vip_scale=1.0, pv_ratio=None, ori=0, inputs=INPUTS):\n    \"\"\"Steady-state rates and currents of the 0-degree cell of each type over the inputs.\n\n    Returns dict with rates (inputs x 4: Pyr, PV, Sst, Vip), pyramidal currents (inputs x 5:\n    external, from Pyr, PV, Sst, Vip), total pyramidal input, E-E stability, and divergence flags.\n    \"\"\"\n    m = code()\n    W = m.get_W(vip_scale=vip_scale)\n    if pv_ratio is not None:  # code PV_SST_ratio\n        s = W[0, 1] + W[0, 2]\n        W[0, 1] = pv_ratio * s\n        W[0, 2] = (1.0 - pv_ratio) * s\n    net = m.init_net()\n    with contextlib.redirect_stdout(io.StringIO()) as out, np.errstate(all=\"ignore\"):\n        rates, currents = m.single_run(net, W, inputs, stimulus_oris=[ori])\n    r = np.array(m.extract_rates(rates[0])).T\n    pc, _, _, _ = m.extract_currents(currents[0])\n    total = pc.sum(axis=1)\n    k = 0.04\n    stability = W[0, 0] * normed_sum() * 2 * k * np.clip(total, 0, None) - 1.0\n    diverged = ~np.isfinite(r).all(axis=1) | (np.nan_to_num(r, nan=np.inf) > 1e6).any(axis=1)\n    not_steady = out.getvalue().count(\"Did not reach steady state\")\n    pop = np.array(m.extract_population_rates(rates[0])).T\n    return dict(vip_scale=vip_scale, pv_ratio=pv_ratio, ori=ori, rates=r, pop_rates=pop, pyr_currents=pc,\n                total=total, stability=stability, diverged=diverged, not_steady=not_steady,\n                w_vip_sst=W[2, 3] * normed_sum(), W=W)\n\n\ndef run_kw(kw):\n    return run(**kw)\n"
}
```

```
File created successfully at: entries/millman-2020/ssn.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb/ssn_src.py",
 "content": "# %% [markdown]\n# # Millman et al. (2020), Figure 5: the stabilized supralinear network model\n#\n# Paper: Millman et al. (2020), eLife 9:e55130, doi:10.7554/elife.55130. These claims are simulations\n# and use no recorded data (`data: elsewhere`). The model is the paper's `SSN_flexible_size.py` at\n# commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 of github.com/AllenInstitute/Contrast_Analysis,\n# fetched at that commit by `ssn.py` and run unchanged (see its docstring for the two NumPy shims and\n# where each parameter comes from). The archived commit the paper cites, c7ddda1, holds only an\n# earlier `run_model` with inputs 0 to 40 (claims file).\n#\n# | Claim | Here |\n# |---|---|\n# | fig5c-model-reproduces-tuning | tested |\n# | fig5d-vip-sst-ablation-gain | tested |\n# | fig5e-pv-weak-sst-strong-inhibition | tested |\n# | fig5g-isn-transition-and-critical-weight | tested; the E-E stability is computed from the Methods (assumption) |\n# | fig5i-gain-enhancement-low-input | tested |\n# | fig5jl-pv-sst-ratio-robust | tested |\n\n# %%\nimport time\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nfrom concurrent.futures import ProcessPoolExecutor\nimport ssn\n\npd.set_option(\"display.width\", 200)\nT0 = time.time()\nX = ssn.INPUTS\nSCALES = np.round(np.linspace(0.0, 1.5, num=16), 3)  # code VIP_SST_scale\nRATIOS = np.round(np.linspace(0.0, 1.0, num=21), 3)  # code PV_SST_ratio\nORIS = [0, 30, 60, 90, -60, -30]  # code run_main_condition\njobs = ([dict(vip_scale=1.0, ori=o) for o in ORIS[1:]] + [dict(vip_scale=s) for s in SCALES]\n        + [dict(pv_ratio=r) for r in RATIOS])\nwith ProcessPoolExecutor(3) as ex:\n    out = list(ex.map(ssn.run_kw, jobs))\nORI = {0: next(o for o in out if o[\"vip_scale\"] == 1.0 and o[\"ori\"] == 0 and o[\"pv_ratio\"] is None)}\nORI.update({o[\"ori\"]: o for o in out[:5]})\nSC = {o[\"vip_scale\"]: o for o in out[5:5 + len(SCALES)]}\nRA = {o[\"pv_ratio\"]: o for o in out[5 + len(SCALES):]}\nprint(f\"{len(out)} runs in {time.time() - T0:.0f} s; runs with inputs that did not reach a steady state:\",\n      {f\"scale {o['vip_scale']}, ratio {o['pv_ratio']}, ori {o['ori']}\": o[\"not_steady\"] for o in out if o[\"not_steady\"]})\nprint(\"effective VIP-to-SST weight at scale 1 (W[2,3] times the summed profile):\", round(SC[1.0][\"w_vip_sst\"], 3))\nprint(\"default PV/(PV+SST) ratio:\", ORI[0][\"W\"][0, 1] / (ORI[0][\"W\"][0, 1] + ORI[0][\"W\"][0, 2]))\n\n# %% tags=sanity\nmain = ORI[0]\nr = main[\"rates\"]\nprint(\"rates of the 0-degree cells at inputs 0, 10, 20, 40, 80 (Pyr, PV, Sst, Vip):\")\nprint(pd.DataFrame(r[[0, 100, 200, 400, 800]], index=X[[0, 100, 200, 400, 800]], columns=[\"Pyr\", \"PV\", \"Sst\", \"Vip\"]).round(3))\nfig, ax = plt.subplots(1, 3, figsize=(12, 3))\nfor i, n in enumerate([\"Pyr\", \"PV\", \"Sst\", \"Vip\"]):\n    ax[0].plot(X, r[:, i], label=n)\n    ax[1].plot(X, SC[0.0][\"rates\"][:, i], label=n)\nax[0].set_title(\"rates, VIP-to-SST at scale 1\")\nax[1].set_title(\"rates, VIP-to-SST removed\")\nax[2].plot(X, main[\"stability\"])\nax[2].axhline(0, color=\"k\")\nax[2].set_title(\"E-E stability, scale 1\")\nax[0].legend()\nplt.show()\nprint(\"plotted ranges: rates\", round(float(np.nanmin(r)), 3), \"to\", round(float(np.nanmax(r)), 3),\n      \"| stability\", round(float(main[\"stability\"].min()), 3), \"to\", round(float(main[\"stability\"].max()), 3))\n\n# %% [markdown]\n# ## fig5c-model-reproduces-tuning\n#\n# > The stabilized supralinear network with VIP, SST and PV populations qualitatively reproduces the\n# > population tuning of VIP, SST and layer 2/3 pyramidal neurons; model VIP neurons are suppressed at\n# > high external input for all directions and most active at low input for 0 degrees.\n\n# %% tags=claim:fig5c-model-reproduces-tuning\nrows = []\nfor o in ORIS:\n    v = ORI[o][\"rates\"][:, 3]\n    rows.append(dict(direction=o, vip_at_0=v[0], vip_at_80=v[-1], suppressed=v[-1] < v[0], vip_max=v.max(),\n                     input_of_max=X[np.argmax(v)], sst_peak_input=X[np.argmax(ORI[o][\"rates\"][:, 2])]))\nt5c = pd.DataFrame(rows)\nprint(t5c.round(3).to_string(index=False))\nbest_dir = t5c.loc[t5c.vip_max.idxmax(), \"direction\"]\nprint(\"VIP below its zero-input rate at the largest input for every direction:\", bool(t5c.suppressed.all()))\nprint(\"direction of the largest VIP rate:\", best_dir, \"| at input\", t5c.loc[t5c.direction == 0, \"input_of_max\"].item(),\n      \"below the SST peak input\", t5c.loc[t5c.direction == 0, \"sst_peak_input\"].item())\npop = pd.DataFrame({o: ORI[o][\"pop_rates\"][[50, 100, 200, 800]].ravel() for o in ORIS},\n                   index=pd.MultiIndex.from_product([[5, 10, 20, 80], [\"Pyr\", \"PV\", \"Sst\", \"Vip\"]], names=[\"input\", \"type\"]))\nprint(\"population mean rates by stimulus direction (shown, not scored):\")\nprint(pop.round(3).to_string())\n\n# %% [markdown]\n# ## fig5d-vip-sst-ablation-gain\n#\n# > In the model, VIP neurons are most active at an external input near 10 a.u., where pyramidal and PV\n# > gain is highest, and removing the VIP to SST connection greatly reduces the gain and activity of\n# > VIP, pyramidal and PV populations at low input.\n\n# %% tags=claim:fig5d-vip-sst-ablation-gain\nr1, r0 = ORI[0][\"rates\"], SC[0.0][\"rates\"]\nvip_peak = X[np.argmax(r1[:, 3])]\ngain = np.gradient(r1, X, axis=0)\ngain0 = np.gradient(r0, X, axis=0)\ng_pyr, g_pv = X[np.argmax(gain[:, 0])], X[np.argmax(gain[:, 1])]\ni = int(np.argmax(r1[:, 3]))\nprint(f\"VIP peak input {vip_peak:.1f} (expected 10 +- 1); largest gain: Pyr at {g_pyr:.1f}, PV at {g_pv:.1f}\")\nprint(f\"at input {vip_peak:.1f}: with / without VIP-to-SST: Pyr {r1[i, 0]:.3f} / {r0[i, 0]:.3f}, PV {r1[i, 1]:.3f} / {r0[i, 1]:.3f}, \"\n      f\"VIP {r1[i, 3]:.3f} / {r0[i, 3]:.3f}, SST {r1[i, 2]:.3f} / {r0[i, 2]:.3f}\")\nprint(f\"gain at that input with / without: Pyr {gain[i, 0]:.4f} / {gain0[i, 0]:.4f}, PV {gain[i, 1]:.4f} / {gain0[i, 1]:.4f}\")\nlo = X <= 20\nprint(\"largest gain over inputs 0 to 20: Pyr at\", X[lo][np.argmax(gain[lo, 0])], \"PV at\", X[lo][np.argmax(gain[lo, 1])])\n\n# %% [markdown]\n# ## fig5e-pv-weak-sst-strong-inhibition\n#\n# > In the model, PV inhibition onto pyramidal neurons dominates at weak external input and SST\n# > inhibition at strong input, and most added external excitation above 15 a.u. is offset by recruited\n# > inhibition.\n\n# %% tags=claim:fig5e-pv-weak-sst-strong-inhibition\npc = ORI[0][\"pyr_currents\"]  # external, Pyr, PV, Sst, Vip\nfor x in [0.1, 0.5, 1.0, 5.0, 15.0, 40.0, 80.0]:\n    j = int(np.argmin(np.abs(X - x)))\n    print(f\"input {x:5.1f}: external {pc[j, 0]:.3f}, from Pyr {pc[j, 1]:.3f}, PV {pc[j, 2]:.3f}, SST {pc[j, 3]:.3f}, VIP {pc[j, 4]:.3f}\")\ncross = X[1:][np.argmax(np.abs(pc[1:, 3]) > np.abs(pc[1:, 2]))]\nprint(\"first input where |SST| exceeds |PV|:\", cross)\nj15, j80 = int(np.argmin(np.abs(X - 15))), len(X) - 1\nd_inh = -(pc[j80, 2:].sum() - pc[j15, 2:].sum())\nd_ext = pc[j80, 0] - pc[j15, 0]\nprint(f\"from 15 to 80: added external {d_ext:.3f}, added inhibition {d_inh:.3f}, ratio {d_inh / d_ext:.3f}\")\nprint(\"PV above SST at the lowest non-zero input:\", abs(pc[1, 2]) > abs(pc[1, 3]), \"| SST above PV at 80:\", abs(pc[-1, 3]) > abs(pc[-1, 2]))\n\n# %% [markdown]\n# ## fig5g-isn-transition-and-critical-weight\n#\n# > The model moves from a non-inhibition-stabilized to an inhibition-stabilized regime near an external\n# > input of 50 a.u. while the VIP to SST weight is below a critical value (about -0.6); above it the\n# > network is highly unstable even at low input.\n#\n# E-E stability as in `ssn.py` (from the Methods; the code computes none). The critical scale is the\n# first scale at which rates diverge, or E-E stability is positive at every input above 20.\n\n# %% tags=claim:fig5g-isn-transition-and-critical-weight\nrows = []\nfor s in SCALES:\n    o = SC[s]\n    st = o[\"stability\"]\n    pos = np.where(st > 0)[0]\n    first_pos = X[pos[0]] if len(pos) else np.nan\n    above20 = bool((st[X > 20] > 0).all() | o[\"diverged\"][X > 20].any())\n    rows.append(dict(scale=s, w_vip_sst=o[\"w_vip_sst\"], diverged_from=X[np.argmax(o[\"diverged\"])] if o[\"diverged\"].any() else np.nan,\n                     not_steady=o[\"not_steady\"], stability_at_0=st[0], first_positive_input=first_pos, unstable_above_20=above20,\n                     vip_peak_input=X[np.nanargmax(np.where(o[\"diverged\"], np.nan, o[\"rates\"][:, 3]))] if not o[\"diverged\"].all() else np.nan))\nt5g = pd.DataFrame(rows)\nprint(t5g.round(3).to_string(index=False))\ncrit = t5g[t5g.unstable_above_20].scale.min()\nprint(\"critical scale:\", crit, \"| effective weight\", round(SC[crit][\"w_vip_sst\"], 3) if np.isfinite(crit) else None,\n      \"| last stable scale:\", t5g[t5g.scale < crit].scale.max())\nbelow = t5g[t5g.scale < crit]\nprint(\"transition input below critical: from\", below.first_positive_input.min(), \"to\", below.first_positive_input.max(),\n      \"| at scale 1:\", t5g[t5g.scale == 1.0].first_positive_input.item())\n\n# %% [markdown]\n# ## fig5i-gain-enhancement-low-input\n#\n# > The VIP to SST connection raises pyramidal gain only at weak external input, and the gain increase\n# > grows with the VIP to SST weight up to the critical value.\n\n# %% tags=claim:fig5i-gain-enhancement-low-input\ng0 = np.gradient(SC[0.0][\"rates\"][:, 0], X)\nrows = []\nfor s in SCALES[1:]:\n    if not s < crit:\n        continue\n    o = SC[s]\n    gd = np.gradient(o[\"rates\"][:, 0], X) - g0\n    rows.append(dict(scale=s, peak_gain_diff=gd.max(), input_of_peak=X[np.argmax(gd)], vip_peak_input=X[np.argmax(o[\"rates\"][:, 3])],\n                     gain_diff_at_60_80=gd[X >= 60].mean()))\nt5i = pd.DataFrame(rows)\nt5i[\"within_10\"] = (t5i.input_of_peak - t5i.vip_peak_input).abs() <= 10\nprint(t5i.round(4).to_string(index=False))\nprint(\"peak gain difference increases at every step:\", bool((np.diff(t5i.peak_gain_diff) > 0).all()),\n      \"| peak within 10 a.u. of the VIP peak at every scale:\", bool(t5i.within_10.all()))\n\n# %% [markdown]\n# ## fig5jl-pv-sst-ratio-robust\n#\n# > Stability, rates and gain effects of the model stay similar over a wide range of the relative PV\n# > weight onto pyramidal neurons, until a bifurcation near W_PV/(W_PV+W_SST) = 0.8 and instability near\n# > 0.95.\n#\n# The transition input per ratio, the pyramidal rate at a few inputs and divergence. A discontinuous\n# change is read as a change in the transition input of more than 10 a.u., or in the pyramidal rate at\n# input 20 or 80 by more than a factor of two, between adjacent ratios (an operational reading of the\n# criterion's \"changes discontinuously\", stated as an assumption).\n\n# %% tags=claim:fig5jl-pv-sst-ratio-robust\nrows = []\nfor q in RATIOS:\n    o = RA[q]\n    st = o[\"stability\"]\n    pos = np.where((st > 0) & ~o[\"diverged\"])[0]\n    rows.append(dict(ratio=q, transition_input=X[pos[0]] if len(pos) else np.nan, diverged=bool(o[\"diverged\"].any()),\n                     diverged_from=X[np.argmax(o[\"diverged\"])] if o[\"diverged\"].any() else np.nan, not_steady=o[\"not_steady\"],\n                     pyr_at_10=o[\"rates\"][100, 0], pyr_at_20=o[\"rates\"][200, 0], pyr_at_80=o[\"rates\"][800, 0], vip_peak_input=X[np.nanargmax(np.where(o[\"diverged\"], np.nan, o[\"rates\"][:, 3]))] if not o[\"diverged\"].all() else np.nan))\nt5j = pd.DataFrame(rows)\nprint(t5j.round(3).to_string(index=False))\njump = (t5j.transition_input.diff().abs() > 10) | (np.abs(np.log(t5j.pyr_at_20 / t5j.pyr_at_20.shift())) > np.log(2)) | (np.abs(np.log(t5j.pyr_at_80 / t5j.pyr_at_80.shift())) > np.log(2))\nbif = t5j.ratio[jump].min()\ninst = t5j.ratio[t5j.diverged].min()\nprint(\"bifurcation (first discontinuous change):\", bif, \"| instability (first divergence):\", inst)\npre = t5j[t5j.ratio < bif]\nprint(\"transition input decreases with the ratio below the bifurcation:\", bool((np.diff(pre.transition_input.dropna()) <= 0).all()),\n      pre.transition_input.tolist())\nprint(f\"run time {time.time() - T0:.0f} s\")\n\n# %% [markdown]\n# ## Summary\n#\n# The outcomes are given in the attempt record, `attempts/millman-2020-02.yaml`.\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb/ssn_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/ssn_src.py 2>&1 | grep -v Warn | tail -150; date -u
```

```
42 runs in 1092 s; runs with inputs that did not reach a steady state: {}
effective VIP-to-SST weight at scale 1 (W[2,3] times the summed profile): -0.61
default PV/(PV+SST) ratio: 0.5
--- [] 1092.8s
rates of the 0-degree cells at inputs 0, 10, 20, 40, 80 (Pyr, PV, Sst, Vip):
         Pyr     PV     Sst     Vip
0.0    0.071  0.240   0.009   4.467
10.0   2.698  2.342   1.114  11.120
20.0   3.469  2.290   5.209   1.363
40.0   6.173  3.673  12.056   0.000
80.0  11.209  6.052  26.500   0.000
plotted ranges: rates 0.0 to 26.5 | stability -0.704 to 2.707
--- [tags=sanity] 0.0s
 direction  vip_at_0  vip_at_80  suppressed  vip_max  input_of_max  sst_peak_input
         0     4.467        0.0        True   11.507           9.5            80.0
        30     4.467        0.0        True    5.750           4.3            80.0
        60     4.467        0.0        True    4.476           0.2            80.0
        90     4.467        0.0        True    4.468           0.1            80.0
       -60     4.467        0.0        True    4.476           0.2            80.0
       -30     4.467        0.0        True    5.750           4.3            80.0
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('ssn_src.py').read()
s=s.replace("""import time
import numpy as np""","""import os
os.environ["OMP_NUM_THREADS"] = "1"  # many small matrix products in four processes
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time
import numpy as np""")
s=s.replace("with ProcessPoolExecutor(3) as ex:","with ProcessPoolExecutor(4) as ex:")
# fig5g rewrite
a=s.index("# %% [markdown]\n# ## fig5g-isn")
b=s.index("# %% [markdown]\n# ## fig5i")
new5g='''# %% [markdown]
# ## fig5g-isn-transition-and-critical-weight
#
# > The model moves from a non-inhibition-stabilized to an inhibition-stabilized regime near an external
# > input of 50 a.u. while the VIP to SST weight is below a critical value (about -0.6); above it the
# > network is highly unstable even at low input.
#
# The code computes no E-E stability, and the Methods' formula for the Fourier transform of the
# connection profile is garbled in the text. E-E stability is g_E W_EE G_EE(0) - 1 with g_E = 2 k I at
# the 0-degree pyramidal cell's steady-state input I; the readings of G_EE(0) are the code's summed
# profile (30 sqrt(2 pi), which the code normalises every row to), 30 / sqrt(2 pi) and 30 / (2 pi).
# The rate regime of Figure 5h is read from the rates: the critical scale is the first at which rates
# diverge or the VIP rate is largest at the top input (rates rise without bound with input, the
# regime the legend describes above the critical value).

# %% tags=claim:fig5g-isn-transition-and-critical-weight
G0 = {"summed profile 30*sqrt(2pi)": ssn.normed_sum(), "30/sqrt(2pi)": 30 / np.sqrt(2 * np.pi), "30/(2pi)": 30 / (2 * np.pi)}
W00 = ORI[0]["W"][0, 0]
rows = []
for s in SCALES:
    o = SC[s]
    I = np.clip(o["total"], 0, None)
    row = dict(scale=s, w_vip_sst=o["w_vip_sst"], diverged=bool(o["diverged"].any()), vip_peak_input=X[np.argmax(o["rates"][:, 3])],
               pyr_at_20=o["rates"][200, 0], sst_at_80=o["rates"][800, 2], vip_at_80=o["rates"][800, 3])
    for name, g in G0.items():
        st = W00 * g * 2 * 0.04 * I - 1
        pos = np.where(st > 0)[0]
        row[f"ISN from ({name})"] = X[pos[0]] if len(pos) else np.nan
    rows.append(row)
t5g = pd.DataFrame(rows)
print(t5g.round(3).to_string(index=False))
crit = t5g[t5g.diverged | (t5g.vip_peak_input == X[-1])].scale.min()
print("critical scale (rate regime):", crit, "| effective weight", round(SC[crit]["w_vip_sst"], 3),
      "| last scale below it:", round(SC[t5g[t5g.scale < crit].scale.max()]["w_vip_sst"], 3))
print("E-E stability crossing input at scale 1, by reading:", t5g[t5g.scale == 1.0][[c for c in t5g if c.startswith("ISN")]].to_dict("records"))
need = 13.5
print("for a crossing near 52.5 a.u. the coefficient W_EE * G(0) * 2k would have to be about",
      round(1 / np.clip(ORI[0]["total"], 0, None)[int(np.argmin(np.abs(X - 52.5)))], 4), "per unit input; it is",
      {k: round(W00 * g * 2 * 0.04, 4) for k, g in G0.items()})

'''
s=s[:a]+new5g+s[b:]
# fig5jl transition uses first reading
s=s.replace("""    st = o["stability"]
    pos = np.where((st > 0) & ~o["diverged"])[0]
    rows.append(dict(ratio=q, transition_input=X[pos[0]] if len(pos) else np.nan,""","""    rows.append(dict(ratio=q, **{f"ISN from ({name})": (lambda p: X[p[0]] if len(p) else np.nan)(np.where((W00 * g * 2 * 0.04 * np.clip(o["total"], 0, None) - 1 > 0) & ~o["diverged"])[0]) for name, g in G0.items()},""")
s=s.replace("""jump = (t5j.transition_input.diff().abs() > 10) | (np.abs""","""jump = (np.abs""")
s=s.replace("""print("bifurcation (first discontinuous change):", bif, "| instability (first divergence):", inst)
pre = t5j[t5j.ratio < bif]
print("transition input decreases with the ratio below the bifurcation:", bool((np.diff(pre.transition_input.dropna()) <= 0).all()),
      pre.transition_input.tolist())""","""print("bifurcation (first discontinuous change of the rates):", bif, "| instability (first divergence):", inst)
pre = t5j[t5j.ratio < bif] if np.isfinite(bif) else t5j
for name in G0:
    c = f"ISN from ({name})"
    tj = t5j[c].diff().abs()
    print(name, "| first ratio where the transition input jumps by more than 10:", t5j.ratio[tj > 10].min(),
          "| decreasing below the bifurcation:", bool((np.diff(pre[c].dropna()) <= 0).all()))""")
s=s.replace("""The transition input per ratio, the pyramidal rate at a few inputs and divergence. A discontinuous
# change is read as a change in the transition input of more than 10 a.u., or in the pyramidal rate at
# input 20 or 80 by more than a factor of two, between adjacent ratios (an operational reading of the
# criterion's "changes discontinuously", stated as an assumption).""","""The transition input per ratio (under each reading of the E-E stability, as for fig5g), the
# pyramidal rate at a few inputs and divergence. A discontinuous change of the rate profile is read as
# a change of the pyramidal rate at input 20 or 80 by more than a factor of two between adjacent ratios,
# and of the transition input as a jump of more than 10 a.u. (an operational reading of the
# criterion's "changes discontinuously", stated as an assumption).""")
open('ssn_src.py','w').write(s)
E
grep -n "crit" $TMPDIR/nb/ssn_src.py | head
```

```
16:# | fig5g-isn-transition-and-critical-weight | tested; the E-E stability is computed from the Methods (assumption) |
135:# ## fig5g-isn-transition-and-critical-weight
138:# > input of 50 a.u. while the VIP to SST weight is below a critical value (about -0.6); above it the
145:# The rate regime of Figure 5h is read from the rates: the critical scale is the first at which rates
147:# regime the legend describes above the critical value).
149:# %% tags=claim:fig5g-isn-transition-and-critical-weight
165:crit = t5g[t5g.diverged | (t5g.vip_peak_input == X[-1])].scale.min()
166:print("critical scale (rate regime):", crit, "| effective weight", round(SC[crit]["w_vip_sst"], 3),
167:      "| last scale below it:", round(SC[t5g[t5g.scale < crit].scale.max()]["w_vip_sst"], 3))
178:# > grows with the VIP to SST weight up to the critical value.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('ssn_src.py').read()
s=s.replace("need = 13.5\n","")
s=s.replace("X = ssn.INPUTS\n","X = ssn.INPUTS\n\n\ndef at(x):\n    return int(np.argmin(np.abs(X - x)))\n\n\n")
s=s.replace("r[[0, 100, 200, 400, 800]], index=X[[0, 100, 200, 400, 800]]","r[[at(0), at(10), at(20), at(40), at(80)]], index=X[[at(0), at(10), at(20), at(40), at(80)]]")
s=s.replace('ORI[o]["pop_rates"][[50, 100, 200, 800]]','ORI[o]["pop_rates"][[at(5), at(10), at(20), at(80)]]')
s=s.replace('o["rates"][200, 0], sst_at_80=o["rates"][800, 2], vip_at_80=o["rates"][800, 3]','o["rates"][at(20), 0], sst_at_80=o["rates"][at(80), 2], vip_at_80=o["rates"][at(80), 3]')
s=s.replace('pyr_at_10=o["rates"][100, 0], pyr_at_20=o["rates"][200, 0], pyr_at_80=o["rates"][800, 0]','pyr_at_10=o["rates"][at(10), 0], pyr_at_20=o["rates"][at(20), 0], pyr_at_80=o["rates"][at(80), 0]')
assert '[800' not in s and '[200' not in s, [l for l in s.split('\n') if '[800' in l or '[200' in l]
s=s.replace("| fig5g-isn-transition-and-critical-weight | tested; the E-E stability is computed from the Methods (assumption) |","| fig5g-isn-transition-and-critical-weight | run; the E-E stability is not computed by the code and its formula is open (see the record) |")
open('ssn_src.py','w').write(s)
d=s.replace("X = ssn.INPUTS\n","X = np.linspace(0, 80, 161)\n").replace("jobs = ([dict(vip_scale=1.0, ori=o) for o in ORIS[1:]] + [dict(vip_scale=s) for s in SCALES]\n        + [dict(pv_ratio=r) for r in RATIOS])","jobs = ([dict(vip_scale=1.0, ori=o, inputs=X) for o in ORIS[1:]] + [dict(vip_scale=s, inputs=X) for s in SCALES]\n        + [dict(pv_ratio=r, inputs=X) for r in RATIOS])")
assert 'inputs=X' in d
open('ssn_dev.py','w').write(d)
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && PYTHONPATH=. timeout 1800 python $TMPDIR/nb/devrun.py $TMPDIR/nb/ssn_dev.py 2>&1 | grep -v Warn | sed -n '/fig5d\|tags=claim:fig5c/,$p' | tail -90; date -u
```

```
--- [tags=claim:fig5c-model-reproduces-tuning] 0.0s
VIP peak input 11.0 (expected 10 +- 1); largest gain: Pyr at 4.0, PV at 5.5
at input 11.0: with / without VIP-to-SST: Pyr 2.959 / 1.842, PV 2.607 / 1.268, VIP 11.904 / 3.142, SST 1.258 / 2.712
gain at that input with / without: Pyr 0.0072 / 0.1671, PV -0.1652 / 0.1012
largest gain over inputs 0 to 20: Pyr at 4.0 PV at 5.5
--- [tags=claim:fig5d-vip-sst-ablation-gain] 0.0s
input   0.1: external 2.000, from Pyr 0.198, PV -0.833, SST -0.030, VIP 0.000
input   0.5: external 2.747, from Pyr 0.340, PV -1.057, SST -0.054, VIP 0.000
input   1.0: external 3.495, from Pyr 0.512, PV -1.332, SST -0.090, VIP 0.000
input   5.0: external 9.474, from Pyr 1.940, PV -4.474, SST -1.071, VIP 0.000
input  15.0: external 24.423, from Pyr 3.292, PV -7.983, SST -11.105, VIP 0.000
input  40.0: external 61.795, from Pyr 5.153, PV -12.820, SST -41.895, VIP 0.000
input  80.0: external 121.591, from Pyr 8.021, PV -21.084, SST -92.007, VIP 0.000
first input where |SST| exceeds |PV|: 13.0
from 15 to 80: added external 97.167, added inhibition 94.004, ratio 0.967
PV above SST at the lowest non-zero input: True | SST above PV at 80: True
--- [tags=claim:fig5e-pv-weak-sst-strong-inhibition] 0.0s
 scale  w_vip_sst  diverged  vip_peak_input  pyr_at_20  sst_at_80  vip_at_80  ISN from (summed profile 30*sqrt(2pi))  ISN from (30/sqrt(2pi))  ISN from (30/(2pi))
   0.0     -0.000     False             4.0      3.282     26.526      0.000                                     5.5                      NaN                  NaN
   0.1     -0.061     False             4.0      3.295     26.526      0.000                                     5.0                      NaN                  NaN
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('src.py').read()
R={
"claim:manifest-sessions":"""**Result: reproduced.** All 35 VISp sessions of the six lines in the code's de-duplicated manifest are in the dandiset, with the manifest's experiment id, mouse, genotype and depth; the mice per line are Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3 and Ntsr1 4, as the claim states. Two more VISp files with a Cux2 genotype are not in the code's selection: 789682189, which the manifest also lists as Camk2a-CreERT2 (the row the code keeps), and 795892214, which the file labels VISp and the manifest and the file's own subject description label VISpm.""",
"claim:fig2a-majority-responsive":"""**Result: reproduced.** By the Methods' test 0.645 of 1495 cells are responsive (0.644 to 0.646 over the five seeds; the code's test 0.647), and five of the six lines are above 0.5 (Ntsr1 0.444, Vip 0.540).""",
"claim:fig2b-vip-low-contrast-front-to-back":"""**Result: not reproduced.** Of 34 responsive Vip cells, 24 (0.706) have their peak at 5 or 10% contrast and at 0, 45 or 315 degrees, below the 0.75 bound for a partial outcome (code's test 0.667 of 36; the same under all five seeds). The contrast part holds for 31 of 34 (22 at 5%, 9 at 10%); 7 cells peak at 135 to 270 degrees. In the Figure 2b variant, 30 of 34 (0.882) have no condition at 20% or more above the 99th percentile.""",
"claim:fig2c-vip-greatest-bias":"""**Result: partially reproduced.** Vip has the largest vector sum of the six lines under every reading (0.583 at 5%, 0.528 at 10%; the next is Sst at 0.365 at 80% and Cux2 at 0.222 at 5%), but its direction is -26.3 degrees at 5% and -42.7 degrees at 10%, between 0 and 315 degrees and outside the criterion's 22.5 degrees of 0. The same holds with the code's test and without the Sst 250 um session.""",
"claim:fig2c-l23-bias-low-contrast":"""**Result: partially reproduced.** The Cux2 vector sum exceeds the null bound (0.142) at 5% (0.222, 6.8 degrees) and at 10% (0.210, 24.9 degrees, just outside 22.5 degrees of 0), and not at 20 to 80% (at most 0.099); the Rorb, Rbp4 and Ntsr1 sums exceed their bounds at no contrast. The Cux2 bias thus holds at 5% only, the criterion's partial case; the same under all five seeds and with the code's test. With the c7ddda1 bound the deeper lines exceed it at 3 line and contrast pairs.""",
"claim:fig2s1a-vip-bias-consistent":"""**Result: not reproduced.** The dandiset holds 6 Vip sessions from 3 mice, as stated, but only 3 of the 6 session vector sums lie within 45 degrees of 0 (-30.4, 0.0 and -21.9 degrees); the others are at -47.2 and -63.4 degrees, and one session with 2 responsive cells has a sum of length 0. The same under all five seeds.""",
"claim:fig2s1b-running-not-direction-selective":"""**Result: reproduced.** Decoding the direction from running speed gives a mean over the six Vip sessions of 0.124 with all grating trials and 0.125 below 20% contrast (chance 0.125; 0.123 to 0.126 over five seeds), and 0.129 with the code's RBF classifier; the other lines' means lie between 0.114 and 0.133.""",
"claim:fig2d-vip-suppressed-by-contrast":"""**Result: partially reproduced.** Vip has the largest fraction of cells suppressed by contrast under both readings (code 0.190, legend 0.397, of 63), but the criterion's other parts fail: under the code's reading the Vip fraction is 1.94 times the Cux2 fraction (0.098), short of twice, and under the legend's reading Cux2 (0.160) and Rbp4 (0.154) exceed 10%. Sst is 0.015 under both. The fractions are the same under the five seeds except the Vip legend fraction (0.381 or 0.397).""",
"claim:fig2s2-vip-fluorescence-suppression":"""**Result: reproduced.** Over all 63 Vip cells, at each cell's peak direction the dF/F response is +0.149 (SE 0.024) at 5% and -0.042 (SE 0.012) at 80%; at 0 degrees (the code's reading) +0.080 (SE 0.015) and -0.033 (SE 0.010). The count of Vip cells after the code's duplicate removal is 63, as the legend states.""",
"claim:fig2e-vip-low-sst-high":"""**Result: reproduced.** With all six contrasts, 0.941 of 34 responsive Vip cells are best fit by the falling sigmoid and 0.968 of 63 responsive Sst cells by the rising one (without 60%: 0.941 and 0.952); over five seeds Vip 0.941 and Sst 0.952 to 0.968, and 0.962 to 0.981 without the 250 um session.""",
"claim:fig2e-pyramidal-layer-progression":"""**Result: partially reproduced.** The fraction of high contrast preferring cells rises with depth (Cux2 0.433, Rorb 0.629, Rbp4 0.714, Ntsr1 0.811 with six contrasts), Cux2 is the lowest and lies between 0.2 and 0.8, and it is below Rbp4 (bootstrap p 0.0051 to 0.0070 over seeds) and Ntsr1 (p < 0.0001). But Rbp4 and Ntsr1 are below the 0.9 the criterion sets for "almost exclusively" (0.696 and 0.833 without 60%).""",
"claim:fig2e-layer4-both-preferences":"""**Result: reproduced.** Of 448 responsive Rorb cells, 0.290 are low and 0.629 high contrast preferring (without 60%: 0.310 and 0.614), both above 0.2.""",
"claim:fig2-sst-weak-selectivity":"""**Result: partially reproduced.** The Sst medians (gOSI 0.381 with 2 theta and 0.215 with theta, DSI 0.360) are below those of all four pyramidal lines, and Sst cells are high contrast preferring (0.968), but the Sst vector sum exceeds the null bound at 60% (0.317 against 0.272) and 80% (0.365), and also without the 250 um session (0.392 and 0.458 against 0.296), so "varied direction preference" does not hold as the criterion reads it.""",
"claim:fig2-pyramidal-selective-tile-directions":"""**Result: partially reproduced.** With the code's gOSI (2 theta) every pyramidal median (0.515 to 0.739) exceeds those of Vip (0.359) and Sst (0.381), and in every pyramidal line each of the eight directions is the peak of at least 3.6% of cells. But the Rbp4 median DSI (0.468) is below that of Vip (0.494), so the DSI part fails for one of four lines (with theta, the Rbp4 gOSI 0.303 is also below Vip's 0.311).""",
"claim:fig2-transition-near-20-percent":"""**Result: reproduced.** The largest change between adjacent contrasts falls at 10-20% or 20-40% in 5 of 6 lines (Sst, Cux2, Rbp4 and Ntsr1 at 20-40, Rorb at 10-20); for Vip it is at 5-10%.""",
"claim:fig3-running-increases-activity":"""**Result: reproduced.** On the Figure 3c curves at each cell's peak direction (reading b), the running mean exceeds the stationary mean in all four lines (Vip 0.00059 against -0.00102, Sst 0.0189 against 0.0055, Cux2 0.0067 against 0.0024, Rorb 0.0090 against 0.0048). Over all conditions (reading a) it does in three, not in Vip (-0.0061 against -0.0021), whose population is more suppressed at high contrast when running. Per cell, running is higher in 47 of 49 Sst, 109 of 148 Cux2 and 205 of 308 Rorb cells (Wilcoxon p < 1e-6) and in 10 of 18 Vip cells (p = 0.42).""",
"claim:fig3-vip-running-front-to-back":"""**Result: reproduced.** The running population map peaks at 0 degrees and 5% (0.0103); the stationary value there is 0.0020, above zero and below the running value, and no other stationary condition exceeds zero by more than two standard errors.""",
"claim:fig3-sst-running-high-contrast":"""**Result: partially reproduced.** Running raises the Sst response at 60 to 80% (0.0181 against 0.0045 averaged over directions), and the running tuning peaks at 0 degrees (0.0268), but the weakest direction (180 degrees, 0.0125) is 0.468 of the peak, just under the half the criterion requires. Without the 250 um session the peak moves to 45 degrees (0.0271 against 0.0268 at 0).""",
"claim:fig3-cux2-low-over-high":"""**Result: reproduced.** Under both readings the low contrast response exceeds the high contrast response running (a: 0.0027 against -0.0004; b: 0.0113 against 0.0034) and stationary (a: 0.0003 against -0.0008; b: 0.0035 against 0.0013), and the low contrast running response is above zero at all eight directions (0.0011 to 0.0039).""",
"claim:fig3-rorb-comparable-across-contrast":"""**Result: not reproduced.** Under reading (a) the low to high ratio is 2.196 running and the running enhancement ratio is -0.517; under reading (b) the low to high ratios are 0.998 running and 0.706 stationary, within 0.67 to 1.5, but the running enhancement is 1.802 times larger at low than at high contrast. Neither reading meets all three bounds.""",
"claim:fig3-low-contrast-enhancement-specific":"""**Result: reproduced.** The low contrast running enhancement on the peak-direction curves is Vip 0.0111 and Cux2 0.0078 against Sst 0.0007 and Rorb 0.0033 (difference), and Vip 5.13 and Cux2 3.25 against Sst 2.81 and Rorb 1.93 (ratio): under both readings Cux2 and Vip each exceed Sst and Rorb.""",
"claim:fig4-glm-sparse-weights":"""**Result: partially reproduced.** The models are sparse (5 to 23 non-zero terms of 126 across lines and readings) and most keep fewer than half of their terms as interactions, but no combination of readings puts all three lines in 10.8 to 16.5: Cux2 has 5 to 10 non-zero terms under every reading, Vip 14 and Sst 16 only with statsmodels' weights (where 12 of the 16 Sst terms are interactions), and 18 to 23 and 15 to 22 with the converged solver.""",
"claim:fig4b-vip-glm-terms":"""**Result: partially reproduced.** With statsmodels' weights (as the code fits) 7 of the 8 named groups have a non-zero term (no running by direction at 45 degrees) and these are the largest weights; with the converged solver all 8 groups are non-zero but negative high contrast terms (80% -0.66, 60% -0.59) rank among the largest. No combination has all 8 groups and only them at the top; at least six of eight groups hold in every combination.""",
"claim:fig4c-sst-glm-terms":"""**Result: partially reproduced.** With statsmodels' weights all three groups hold (40, 60 and 80% contrast, direction 0, and all 8 running by direction terms), but running by contrast terms (40% +0.67) outweigh the direction 0 term (+0.35). With the converged solver and with the interval reading only 0 to 3 running by direction terms are non-zero.""",
"claim:fig4d-cux2-glm-terms":"""**Result: not reproduced.** Under every reading the running term and the 5 to 20% contrast terms are non-zero, but only 1 to 3 of the 8 direction terms are (0 and 180 degrees, and 270 with the converged solver), short of six.""",
}
for tag,text in R.items():
    marker=f"# %% tags={tag}\n"
    i=s.index(marker)
    j=s.find("\n# %%",i+len(marker))
    if j==-1: j=len(s)
    md="\n\n# %% [markdown]\n"+"\n".join("# "+l for l in text.split("\n"))
    s=s[:j]+md+s[j:]
s=s.replace("| fig4-glm-sparse-weights, fig4b, fig4c, fig4d | see the attempt record |","| fig4-glm-sparse-weights | tested |\n# | fig4b-vip-glm-terms | tested |\n# | fig4c-sst-glm-terms | tested |\n# | fig4d-cux2-glm-terms | tested |")
s+='''

# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | manifest-sessions (link) | reproduced |
# | fig2a-majority-responsive | reproduced |
# | fig2b-vip-low-contrast-front-to-back | not reproduced |
# | fig2c-vip-greatest-bias | partially reproduced |
# | fig2s1a-vip-bias-consistent | not reproduced |
# | fig2s1b-running-not-direction-selective | reproduced |
# | fig2d-vip-suppressed-by-contrast | partially reproduced |
# | fig2s2-vip-fluorescence-suppression | reproduced |
# | fig2e-vip-low-sst-high | reproduced |
# | fig2e-pyramidal-layer-progression | partially reproduced |
# | fig2e-layer4-both-preferences | reproduced |
# | fig2c-l23-bias-low-contrast | partially reproduced |
# | fig2-sst-weak-selectivity | partially reproduced |
# | fig2-pyramidal-selective-tile-directions | partially reproduced |
# | fig2-transition-near-20-percent | reproduced |
# | fig3-running-increases-activity | reproduced |
# | fig3-vip-running-front-to-back | reproduced |
# | fig3-sst-running-high-contrast | partially reproduced |
# | fig3-cux2-low-over-high | reproduced |
# | fig3-rorb-comparable-across-contrast | not reproduced |
# | fig3-low-contrast-enhancement-specific | reproduced |
# | fig4-glm-sparse-weights | partially reproduced |
# | fig4b-vip-glm-terms | partially reproduced |
# | fig4c-sst-glm-terms | partially reproduced |
# | fig4d-cux2-glm-terms | not reproduced |
# | Figure 5 model claims | see `ssn_model.ipynb` and the record |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's: the responsiveness test is run as the Methods give it
# (mean form, 200,000 shuffles, in two stages) with the code's form as a variant; the GLM penalty is
# chosen with a converged solver of statsmodels' objective, and statsmodels' own fit at that penalty
# is shown beside it; many claims rest on thresholds the claims file fixed for words the paper does
# not quantify. Sessions and cells follow the code's manifest and duplicate list.
#
# What was found about the dataset: the epoch table's start and stop times are frame indices, not
# seconds as described; the event series named `true_false_events` holds the event magnitudes and
# `dff_events` a dense dF/F-like signal, with no description and units of lumens; session 795892214
# is labelled VISp in its file and VISpm in the manifest and its own description; the files do not
# mark the ROIs imaged in an earlier session, which the paper leaves out (the code's duplicate list
# removes 21 such cells from 4 sessions).
'''
open('src.py','w').write(s)
E
grep -c "Result:" $TMPDIR/nb/src.py; date -u
```

```
25
Thu Dec 10 23:27:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && STATE=$TMPDIR/ssn_state.pkl PYTHONPATH=. timeout 2400 python $TMPDIR/nb/devrun.py $TMPDIR/nb/ssn_src.py 2>&1 | grep -v Warn | grep -v "^input\|^ *0\.\|^ *1\.\|^ratio\|^ scale" | tail -60; date -u
```

```
default PV/(PV+SST) ratio: 0.5
--- [] 952.6s
rates of the 0-degree cells at inputs 0, 10, 20, 40, 80 (Pyr, PV, Sst, Vip):
         Pyr     PV     Sst     Vip
10.0   2.698  2.342   1.114  11.120
20.0   3.469  2.290   5.209   1.363
40.0   6.173  3.673  12.056   0.000
80.0  11.209  6.052  26.500   0.000
plotted ranges: rates 0.0 to 26.5 | stability -0.704 to 2.707
--- [tags=sanity] 0.0s
 direction  vip_at_0  vip_at_80  suppressed  vip_max  input_of_max  sst_peak_input
         0     4.467        0.0        True   11.507           9.5            80.0
        30     4.467        0.0        True    5.750           4.3            80.0
        60     4.467        0.0        True    4.476           0.2            80.0
        90     4.467        0.0        True    4.468           0.1            80.0
       -60     4.467        0.0        True    4.476           0.2            80.0
       -30     4.467        0.0        True    5.750           4.3            80.0
VIP below its zero-input rate at the largest input for every direction: True
direction of the largest VIP rate: 0 | at input 9.5 below the SST peak input 80.0
population mean rates by stimulus direction (shown, not scored):
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E'
import pickle,pandas as pd
pd.set_option('display.width',250)
g=pickle.load(open('/tmp/claude-1001/ssn_state.pkl','rb'))
print(g['t5i'].round(4).to_string()); print(g['t5j'].round(3).to_string()); print(g['t5g'].round(3).to_string())
E
```

```
scale  peak_gain_diff  input_of_peak  vip_peak_input  gain_diff_at_60_80  within_10
0    0.1          0.0368            0.9             3.9                 0.0       True
1    0.2          0.2697            0.7             4.2                 0.0       True
2    0.3          0.2981            0.7             4.4                 0.0       True
3    0.4          0.3274            0.7             4.7                 0.0       True
4    0.5          0.3677            0.7             5.1                 0.0       True
5    0.6          0.4342            0.7             5.5                 0.0       True
6    0.7          0.4162            0.6             6.0                 0.0       True
7    0.8          0.4010            0.5             6.6                 0.0       True
8    0.9          0.3801            0.4             7.6                 0.0       True
9    1.0          0.2188            0.7             9.5                 0.0       True
    ratio  ISN from (summed profile 30*sqrt(2pi))  ISN from (30/sqrt(2pi))  ISN from (30/(2pi))  diverged  diverged_from  not_steady  pyr_at_10  pyr_at_20  pyr_at_80  vip_peak_input
0    0.00                                     2.0                      NaN                  NaN     False            NaN           0      2.711      3.369      8.937             6.7
1    0.05                                     2.1                      NaN                  NaN     False            NaN           0      2.715      3.370      9.047             6.8
2    0.10                                     2.2                      NaN                  NaN     False            NaN           0      2.720      3.371      9.171             7.0
3    0.15                                     2.2                      NaN                  NaN     False            NaN           0      2.725      3.373      9.310             7.2
4    0.20                                     2.3                      NaN                  NaN     False            NaN           0    
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'E'
s=open('ssn_src.py').read()
R={
"claim:fig5c-model-reproduces-tuning":"""**Result: reproduced.** For all six stimulus directions the model VIP rate at input 80 (0.0) is below its rate at input 0 (4.467), and the largest VIP rate (11.507) is at 0 degrees, at input 9.5, below the input of the SST peak (80). The match of the SST and pyramidal population tuning to Figure 3 is shown and not scored, as the criterion says.""",
"claim:fig5d-vip-sst-ablation-gain":"""**Result: partially reproduced.** Model VIP neurons are most active at input 9.5 (within 10 +- 1), and removing the VIP-to-SST weight lowers the rates there (Pyr 2.615 to 1.594, PV 2.305 to 1.101, VIP 11.507 to 3.351) and the gains (Pyr 0.225 to 0.170, PV 0.167 to 0.103). But the pyramidal and PV gains are largest at inputs 5.6 and 5.7, not within 1 a.u. of the VIP peak as the criterion requires.""",
"claim:fig5e-pv-weak-sst-strong-inhibition":"""**Result: reproduced.** Onto the 0-degree pyramidal cell the PV current exceeds the SST current at the lowest inputs (-0.874 against -0.034 at 0.1) and the SST current dominates from input 13 (-91.9 against -21.0 at 80); from 15 to 80 the added inhibition (93.97) is 0.967 of the added external input (97.17).""",
"claim:fig5g-isn-transition-and-critical-weight":"""**Result: blocked (methods underspecified).** The code at 2994d41 computes no E-E stability, and the Methods' formula is garbled in the text. Under the reading closest to the Methods and the code's normalisation (summed connection profile) the 0-degree pyramidal cell turns ISN at inputs 2.8 to 5.1 for every scale, not near 50; under the two other readings it never does below input 80 at any scale. The rate regime does change between scales 1.0 and 1.1 (effective VIP-to-SST weight -0.610 and -0.672): from 1.1 the VIP rate rises to 293 at input 80 and SST falls to 0, as the legend describes above the critical value; no run diverges.""",
"claim:fig5i-gain-enhancement-low-input":"""**Result: partially reproduced.** At every scale below the critical one (0.1 to 1.0) the pyramidal gain increase over the network without VIP-to-SST is largest at weak input (0.4 to 0.9 a.u., within 10 a.u. of the VIP peak at 3.9 to 9.5) and zero at 60 to 80. But the peak gain increase does not grow at every step: it rises from 0.037 to 0.434 at scale 0.6 and then falls to 0.219 at scale 1.0.""",
"claim:fig5jl-pv-sst-ratio-robust":"""**Result: partially reproduced.** Rates first diverge at W_PV/(W_PV+W_SST) = 1.0 (from input 22), within the tolerance of 0.95. No discontinuous change appears before it by the stated rule (the pyramidal rate at input 20 grows by at most a factor of 1.45 between adjacent ratios, though it rises from 5.0 at 0.8 to 12.4 at 0.95), so no bifurcation near 0.8 is found; and under the summed-profile reading the ISN transition input rises with the ratio (2.0 to 4.8), where the paper says it falls.""",
}
for tag,text in R.items():
    marker=f"# %% tags={tag}\n"
    i=s.index(marker); j=s.find("\n# %%",i+len(marker))
    md="\n\n# %% [markdown]\n"+"\n".join("# "+l for l in text.split("\n"))
    s=s[:j]+md+s[j:]
s=s.replace("""# ## Summary
#
# The outcomes are given in the attempt record, `attempts/millman-2020-02.yaml`.""","""# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | fig5c-model-reproduces-tuning | reproduced |
# | fig5d-vip-sst-ablation-gain | partially reproduced |
# | fig5e-pv-weak-sst-strong-inhibition | reproduced |
# | fig5g-isn-transition-and-critical-weight | blocked: methods underspecified |
# | fig5i-gain-enhancement-low-input | partially reproduced |
# | fig5jl-pv-sst-ratio-robust | partially reproduced (rests on an assumption) |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# The model is the paper's code, run unchanged. The differences: E-E stability, which the code does
# not compute, is computed under three readings of the Methods; PV_SST_ratio is run with input steps
# of 0.1 in place of the code's 0.01; the critical scale and the bifurcation are read from the rates by
# rules stated above.""")
open('ssn_src.py','w').write(s)
E
cd entries/millman-2020 && . $TMPDIR/dev/bin/activate && python $TMPDIR/nb/build.py $TMPDIR/nb/src.py reproduce_millman_2020.ipynb && python $TMPDIR/nb/build.py $TMPDIR/nb/ssn_src.py ssn_model.ipynb && ls -la; python3 -c "import sys; print(sys.version)"; grep -n "python" ../fouke-2025/entry.yaml; cat ../../schemas/entry.schema.json | head -80
```

```
total 176
drwxr-xr-x   4 runner runner  4096 Dec 10 23:43 .
drwxr-xr-x 399 runner runner 20480 Dec 10 21:44 ..
drwxr-xr-x   3 runner runner  4096 Dec 10 21:50 .claude
drwxr-xr-x   2 runner runner  4096 Dec 10 23:04 __pycache__
-rw-r--r--   1 runner runner 19563 Dec 10 22:38 millman.py
-rw-r--r--   1 runner runner 94077 Dec 10 23:43 reproduce_millman_2020.ipynb
-rw-r--r--   1 runner runner  4119 Dec 10 23:03 ssn.py
-rw-r--r--   1 runner runner 21109 Dec 10 23:43 ssn_model.ipynb
3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "name", "type", "title", "description", "license", "notebooks", "related"],
  "properties": {
    "schema_version": {"const": 1},
    "name": {
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
find .claude | head; rm -rf __pycache__
```

```
.claude
.claude/.cc-writes
```

**Agent calls Bash**

```bash
ls -la .claude/.cc-writes; rmdir .claude/.cc-writes .claude 2>&1; ls -a
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit entries/millman-2020/.claude/.cc-writes which is a sensitive file.
```

**Agent calls Bash**

```bash
cd  && cat > entries/millman-2020/entry.yaml <<'E'
schema_version: 1
name: millman-2020
type: reproduction
title: VIP interneurons and contrast tuning in mouse V1 (Millman et al. 2020)
description: Tests the findings of Millman et al. (2020) on dandiset 000039, which holds the
  two-photon imaging (events, dF/F and running speed) of the Allen Institute's contrast tuning
  experiments in six Cre lines. It tests responsiveness, the direction bias and contrast preference
  of VIP, SST and pyramidal populations, suppression by contrast, the effect of running, and the
  Poisson GLMs of Figure 4 on the files, and runs the paper's network model for Figure 5.
license: Apache-2.0
notebooks:
- path: reproduce_millman_2020.ipynb
  title: Reproducing Millman et al. (2020) from dandiset 000039
  runtime_minutes: 30
- path: ssn_model.ipynb
  title: The stabilized supralinear network model of Figure 5
  runtime_minutes: 16
helpers:
- millman.py
- ssn.py
related:
- id: dandi:000039/0.230223.1216
  relation: uses_data
- id: doi:10.7554/elife.55130
  relation: reproduces
E
cat > entries/millman-2020/requirements.in <<'E'
h5py
matplotlib
nbformat
numpy
pandas
remfile
scikit-learn
scipy
statsmodels
E
cat > entries/millman-2020/README.md <<'E'
# Millman et al. (2020) from dandiset 000039

Tests the findings of [Millman et al. (2020)](https://doi.org/10.7554/elife.55130), "VIP interneurons
in mouse primary visual cortex selectively enhance responses to weak but specific stimuli", on
[DANDI:000039](https://dandiarchive.org/dandiset/000039/0.230223.1216), the Allen Institute's
two-photon imaging of contrast tuning in Vip, Sst, Cux2, Rorb, Rbp4 and Ntsr1 mice. The paper's
VISp sessions are all in the dandiset; the analysis follows the paper's code for the session list
and for the cells imaged twice.

| Claim | Outcome |
|---|---|
| The dandiset holds the sessions of the paper's code | Reproduced |
| Most neurons are responsive | Reproduced |
| Virtually all VIP neurons respond only at low contrast to front-to-back motion | Not reproduced |
| VIP neurons have the greatest direction bias, front-to-back | Partially reproduced |
| The VIP bias is consistent across sessions and mice | Not reproduced |
| Running does not carry the grating direction | Reproduced |
| High contrast suppresses many VIP neurons, rarely others | Partially reproduced |
| VIP dF/F rises at low and falls at high contrast | Reproduced |
| VIP neurons prefer low contrast, SST neurons high | Reproduced |
| Contrast preference shifts to high with depth | Partially reproduced |
| Layer 4 holds both low and high contrast preferring neurons | Reproduced |
| Layer 2/3 bias at 5% and 10% contrast only; none in deeper layers | Partially reproduced |
| SST neurons are weakly selective with varied preferences | Partially reproduced |
| Pyramidal neurons are selective and tile the directions | Partially reproduced |
| Responses change in concert near 20% contrast | Reproduced |
| Running increases activity in VIP, SST, L2/3 and L4 | Reproduced |
| Running VIP population tuned to low contrast front-to-back motion | Reproduced |
| Running raises SST high contrast responses, broadly tuned | Partially reproduced |
| L2/3 population responds more at low than high contrast | Reproduced |
| L4 population comparable across contrasts | Not reproduced |
| Low contrast running enhancement specific to VIP and L2/3 | Reproduced |
| GLMs keep 12 to 15 of 126 terms | Partially reproduced |
| VIP, SST GLM terms | Partially reproduced |
| L2/3 GLM terms: running, low contrast, all directions | Not reproduced |
| Model: VIP suppressed at high input, peak at 0 degrees | Reproduced |
| Model: VIP-to-SST ablation reduces low-input gain | Partially reproduced |
| Model: PV inhibition at weak, SST at strong input | Reproduced |
| Model: ISN transition near 50 and critical VIP-to-SST weight | Blocked: methods underspecified |
| Model: gain increase at weak input, growing with the weight | Partially reproduced |
| Model: robust to the PV/SST weight ratio until 0.8 and 0.95 | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the two published versions hold the same files; every session of the
code's manifest is in the dandiset with the same experiment id, mouse, genotype and depth; trial
counts, frame rate, contrasts and directions are as the Methods describe; the trial windows line
up with the responses (the contrast between conditions peaks with the windows shifted by 0 to 30
frames and falls to chance a trial away); the VIP cell count after the code's duplicate list is 63,
as the paper states.

What was found: the epoch table's times are frame indices although it says seconds; the event
series are named against their content and carry no description; one Cux2 session is labelled
VISp in its file and VISpm in the paper's manifest and in its own description; the files do not
mark the cells imaged in an earlier session.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/millman-2020-02.yaml`](../../attempts/millman-2020-02.yaml).

- `reproduce_millman_2020.ipynb`: the data claims, Figures 2 to 4. About 30 minutes, most of it
  the bootstrap tests and the GLM cross-validation.
- `ssn_model.ipynb`: the paper's network model of Figure 5, run from its code. About 16 minutes.
- `millman.py`: loading the files and the measures (responsiveness, suppression by contrast,
  vector sums, model selection, run split, the L1 Poisson solver).
- `ssn.py`: fetching and running the paper's model code.
E
grep -n "nbformat" entries/fouke-2025/requirements.in; python3 tools/entry.py lock entries/millman-2020 2>&1 | tail -5; date -u
```

```
wrote millman-2020/requirements.lock.txt (Python 3.13, with hashes)
Thu Dec 10 23:44:09 UTC 2026
```

**Agent calls Bash**

```bash
sed -i '/^nbformat$/d' entries/millman-2020/requirements.in && python3 tools/entry.py lock entries/millman-2020 2>&1 | tail -2 && python3 tools/entry.py check entries/millman-2020 2>&1 | tail -30
```

```
wrote millman-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; timeout 6900 python3 tools/entry.py all entries/millman-2020 2>&1 | tail -30; date -u
```

```
Thu Dec 10 23:44:27 UTC 2026
Installed kernelspec registry-millman-2020 in executed/millman-2020/.venv/share/jupyter/kernels/registry-millman-2020
0 error(s)
pass  reproduce_millman_2020.ipynb  (3231 s)
pass  ssn_model.ipynb  (956 s)
Fri Dec 11 00:54:24 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/millman-2020/; python3 - <<'E'
import json
nb=json.load(open('executed/millman-2020/reproduce_millman_2020.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c.get('metadata',{}).get('tags',[])
    txt=''.join(''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
    if any(t.startswith('claim:') for t in tags) or 'GLMs done' in txt or 'chi-square done' in txt:
        print('=====',tags); print(txt[:2500])
E
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b2zwoc6tw.txt

Preview (first 2KB):
reproduce_millman_2020.ipynb
result.json
ssn_model.ipynb
===== ['claim:manifest-sessions']
                 sessions  found  genotype_ok  depth_ok  area_ok  mice_manifest  mice_files
genotype_name                                                                              
Cux2-CreERT2            7      7            7         7        7              4           4
Ntsr1-Cre_GN220         6      6            6         6        6              4           4
Rbp4-Cre_KL100          4      4            4         4        4              3           3
Rorb-IRES2-Cre          4      4            4         4        4              3           3
Sst-IRES-Cre            8      8            8         8        8              5           5
Vip-IRES-Cre            6      6            6         6        6              3           3
matched with genotype and depth: 35 of 35
VISp sessions of the six lines by the files' metadata: 37 | not in the code's selection:
      session    subject                                                 genotype  area                               description
30  789682189  765991985  Cux2-CreERT2/wt;Camk2a-CreERT2/wt;Ai93(TITL-GCaMP6f)/wt  VISp             20181203_422019_TargetCotrast
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b2zwoc6tw.txt",
 "offset": 30,
 "limit": 170
}
```

```
30	Sst                 0.955              0.955                   0.981       66
31	Vip                 0.540              0.571                   0.540       63
32	
33	by mouse (Methods):
34	                  mean  size
35	line  mouse                 
36	Cux2  699590236  0.648   128
37	      710318403  0.658    38
38	      745634050  0.683    82
39	      769316535  0.744    90
40	Ntsr1 666788991  0.423    26
41	      673728456  0.577    52
42	      678653760  0.508    59
43	      754469470  0.381   160
44	Rbp4  661968859  0.519    27
45	      673580710  0.364    11
46	      726138104  0.717    53
47	Rorb  666839638  0.628   223
48	      671540231  0.746   276
49	      675881553  0.723   141
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b2zwoc6tw.txt",
 "offset": 200,
 "limit": 90
}
```

```
200	2000 a   0.433   0.629   0.714    0.811       0.007          0.0  False
201	     b   0.463   0.614   0.696    0.833      0.0122          0.0  False
202	3000 a   0.433   0.629   0.714    0.811      0.0051          0.0  False
203	     b   0.463   0.614   0.696    0.833      0.0144          0.0  False
204	4000 a   0.433   0.629   0.714    0.811      0.0054          0.0  False
205	     b   0.463   0.614   0.696    0.833      0.0133          0.0  False
206	median contrast centre of mass (%): {'Vip': np.float64(8.8), 'Sst': np.float64(59.0), 'Cux2': np.float64(19.3), 'Rorb': np.float64(30.3), 'Rbp4': np.float64(41.5), 'Ntsr1': np.float64(43.8)}
207	HP fraction per session (a): {('Cux2', 724712005): 0.48, ('Cux2', 727153911): 0.39, ('Cux2', 728188287): 0.36, ('Cux2', 762656639): 0.48, ('Cux2', 763196272): 0.48, ('Cux2', 790636906): 0.48, ('Cux2', 791869626): 0.42, ('Ntsr1', 686569087): 0.64, ('Ntsr1', 696250333): 0.89, ('Ntsr1', 698273667): 0.75, ('Ntsr1', 701070416): 0.9, ('Ntsr1', 769811903): 0.79, ('Ntsr1', 770236738): 0.79, ('Rbp4', 682746585): 0.57, ('Rbp4', 692496401): 0.75, ('Rbp4', 750551095): 0.8, ('Rbp4', 750900420): 0.69, ('Rorb', 692130296): 0.63, ('Rorb', 692796041): 0.68, ('Rorb', 693913351): 0.65, ('Rorb', 695414843): 0.52}
208	
209	===== ['claim:fig2e-layer4-both-preferences']
210	reading (a): n 448, LP 0.290, HP 0.629, BP 0.080
211	reading (b): n 448, LP 0.310, HP 0.614, BP 0.076
212	by mouse (a): {666839638: (np.float64(0.243), np.float64(0.679)), 671540231: (np.float64(0.325), np.float64(0.587)), 675881553: (np.float64(0.284), np.float64(0.647))}
213	
214	===== ['claim:fig2-sst-weak-selectivity']
215	Sst with 250 um session True: medians gOSI(2theta) 0.381, gOSI(theta) 0.215, DSI 0.360; below all four pyramidal lines: {'gOSI_2theta': True, 'gOSI_theta': True, 'DSI': True}
216	Sst with 250 um session False: medians gOSI(2theta) 0.381, gOSI(theta) 0.234, DSI 0.379; below all four pyramidal lines: {'gOSI_2theta': True, 'gOSI_theta': True, 'DSI': True}
2
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "non-zero\|GLMs done\|named terms are the largest\|named part holds" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cb6977d-0b05-456f-8e89-45b4489f31b5/tool-results/b2zwoc6tw.txt | cut -c1-220 | head -40; python3 - <<'E'
import json
nb=json.load(open('executed/millman-2020/ssn_model.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    txt=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    for l in txt.split('\n'):
        if any(k in l for k in ['VIP peak input','critical scale','peak gain difference','bifurcation','ratio 0.967','runs in','at input 9.5']): print(l[:250])
E
```

```
340:Vip condition means 127 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 19 s
341:Vip condition means 128 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 19 s
342:Vip per-trial 127 columns rows 4320, lambda 0.241, non-zero 19  139 s
343:Sst condition means 127 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 29 s
344:Sst condition means 128 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 27 s
345:Sst per-trial 127 columns rows 8952, lambda 0.113, non-zero 16  253 s
346:Cux2 condition means 127 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 10 s
347:Cux2 condition means 128 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 9 s
348:Cux2 per-trial 127 columns rows 8232, lambda 0.113, non-zero 11  104 s
349:GLMs done in 608 s
382:('Vip', False, False) a weight groups with a non-zero term 8 of 8, named terms are the largest: False
385:('Vip', False, False) a statsmodels groups with a non-zero term 7 of 8, named terms are the largest: True
388:('Vip', False, False) b interval groups with a non-zero term 7 of 8, named terms are the largest: False
391:('Vip', False, True) a weight groups with a non-zero term 8 of 8, named terms are the largest: False
395:('Sst', False, False) a weight high contrast True, dir0 True, >= 6 running by direction False (3), named terms are the largest: False
397:('Sst', False, False) a statsmodels high contrast True, dir0 True, >= 6 running by direction True (8), named terms are the largest: False
399:('Sst', False, False) b interval high contrast True, dir0 True, >= 6 running by direction False (0), named terms are the largest: False
401:('Sst', False, True) a weight high contrast True, dir0 True, >= 6 running by direction False (3), named terms are the largest: False
403:('Sst', False, True) a statsmodels high contrast True, dir0 True, >= 6 running by direction True (8), named terms are the largest: False
405:('Sst', False, True) b interval high contrast True, dir0 True, >
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
old="but no combination of readings puts all three lines in 10.8 to 16.5: Cux2 has 5 to 10 non-zero terms under every reading, Vip 14 and Sst 16 only with statsmodels' weights (where 12 of the 16 Sst terms are interactions), and 18 to 23 and 15 to 22 with the converged solver."
new="but no combination of readings puts all three lines in 10.8 to 16.5: Cux2 has 5 to 10 non-zero terms under every reading. Vip is in range only with statsmodels' weights (14), and Sst with statsmodels' weights (16, 12 of them interactions) and with the per-trial response (15 and 14); otherwise Vip has 18 to 23 and Sst 8 to 22."
for p in ['entries/millman-2020/reproduce_millman_2020.ipynb','executed/millman-2020/reproduce_millman_2020.ipynb']:
    nb=json.load(open(p)); n=0
    for c in nb['cells']:
        if c['cell_type']=='markdown':
            src=''.join(c['source']) if isinstance(c['source'],list) else c['source']
            if old in src:
                c['source']=src.replace(old,new); n+=1
    json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n'); print(p,n)
E
sed -i "s/  runtime_minutes: 30/  runtime_minutes: 54/" entries/millman-2020/entry.yaml; sed -i "s/About 30 minutes, most of it/About 54 minutes, most of it/" entries/millman-2020/README.md; sed -i "s/old=\"\"/&/" /dev/null; python3 - <<'E'
s=open('/tmp/claude-1001/nb/src.py').read()
s=s.replace("but no combination of readings puts all three lines in 10.8 to 16.5: Cux2 has 5 to 10 non-zero terms under every reading, Vip 14 and Sst 16 only with statsmodels' weights (where 12 of the 16 Sst terms are interactions), and 18 to 23 and 15 to 22 with the converged solver.","x")
E
cat executed/millman-2020/result.json | head -30; date -u
```

```
entries/millman-2020/reproduce_millman_2020.ipynb 1
executed/millman-2020/reproduce_millman_2020.ipynb 1
sed: couldn't edit /dev/null: not a regular file
{
 "entry": "millman-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_millman_2020.ipynb",
   "ok": true,
   "seconds": 3231,
   "error": null
  },
  {
   "notebook": "ssn_model.ipynb",
   "ok": true,
   "seconds": 956,
   "error": null
  }
 ]
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -60; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(list(s['properties'].keys()));print(s.get('required'))
o=s['\$defs'] if '\$defs' in s else s.get('definitions',{});print(list(o.keys()))
"
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['outcomes'],indent=0)[:2500]); print(json.dumps(s['properties']['findings'],indent=0)[:2500]); print(json.dumps(s['properties']['provenance'],indent=0)[:1500])"
```

```
{
"description": "One per claim attempted.",
"type": "array",
"minItems": 1,
"items": {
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
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import pickle, pandas as pd, numpy as np, h5py, remfile, json
A=json.load(open('assets.json'))['results']
url={int(a['path'].split('ses-')[1].split('_')[0]):f"https://dandiarchive.s3.amazonaws.com/blobs/{a['blob'][:3]}/{a['blob'][3:6]}/{a['blob']}" for a in A}
d=pd.read_csv('ca/duplicate_rois.csv')
pairs={695640480:691862168,698783832:698273664,774835587:774223572,792319003:791556785}
for s,o in pairs.items():
    a=h5py.File(remfile.File(url[s]),'r')['units/cell_id'][:]; b=h5py.File(remfile.File(url[o]),'r')['units/cell_id'][:]
    dd=d[d.session_ID==s].sort_values('cell_idx').is_duplicate.values.astype(bool)
    print(s,o,'dups',dd.sum(),'shared ids',len(set(a)&set(b)),'dup ids shared',len(set(a[dd])&set(b)))
E
```

```
695640480 691862168 dups 9 shared ids 0 dup ids shared 0
698783832 698273664 dups 8 shared ids 0 dup ids shared 0
774835587 774223572 dups 2 shared ids 0 dup ids shared 0
792319003 791556785 dups 2 shared ids 0 dup ids shared 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
NB = "reproduce_millman_2020.ipynb"
SN = "ssn_model.ipynb"
V = ["0.210902.2328", "0.230223.1216"]
def o(claim, outcome, notes, nb=NB, **kw):
    d = dict(claim=claim, outcome=outcome)
    if outcome == "blocked":
        d["blocked_by"] = kw.pop("blocked_by")
    d["notebook"] = nb
    d["output"] = f"claim:{claim}"
    if "measured" in kw: d["measured"] = kw.pop("measured")
    d["notes"] = notes
    for k in ["deviations", "assumed", "seed_sensitive"]:
        if k in kw: d[k] = kw.pop(k)
    assert not kw, kw
    return d

READER = "The threshold is the claims file's, fixed by the reader for a word the paper does not quantify; the outcome rests on it."
outcomes = [
o("manifest-sessions", "reproduced",
  "Matched by ophys session id. All 35 VISp sessions of the six lines in the code's de-duplicated manifest are in the dandiset, with the manifest's experiment id, mouse, genotype and depth. Mice per line Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3, Ntsr1 4, and sessions 6, 8, 7, 4, 4, 6, as the claim states. All 100 files match a manifest session. By the files' own metadata there are 37 VISp sessions of these lines; the two more are 789682189 (genotype Cux2-CreERT2 and Camk2a-CreERT2; the manifest lists it under both and the code keeps the Camk2a-CreERT2 row) and 795892214 (VISp in the file, VISpm in the manifest and in the file's subject description).",
  deviations=["The manifest and duplicate list are read from the paper's repository at commit 2994d41, which postdates the paper by a month (claims file)."]),
o("fig2a-majority-responsive", "reproduced",
  "Methods' test (mean form, 200,000 shuffles in two stages; 53 cells needed the second stage) 0.645 of 1495 cells responsive, 0.644 to 0.646 over the five seeds; the code's test 0.647. Per line Vip 0.540, Sst 0.955, Cux2 0.683, Rorb 0.700, Rbp4 0.615, Ntsr1 0.444; five of six above 0.5. Without the Sst 250 um session 0.643 (Sst 0.981).",
  deviations=["The Methods' 200,000 shuffles are run in two stages: 10,000 for every cell, then 200,000 for each cell whose 10,000-shuffle p has a 99.99% binomial interval containing 0.01. For the four other seeds, only the cells with 0.002 < p < 0.05 under the claim's seed are drawn again (200,000 shuffles); cells far from the threshold are taken as they are.",
              "Trial response is the mean of the `true_false_events` series over the trial's frames, as code 2994d41 load_mean_sweep_events computes it; the series name does not say it holds event magnitudes."]),
o("fig2b-vip-low-contrast-front-to-back", "not_reproduced",
  "24 of 34 responsive Vip cells (0.706) peak at 5 or 10% and at 0, 45 or 315 degrees, below the 0.75 bound for partial; the same under all five seeds; code's test 0.667 of 36. Peak contrast 5% for 22, 10% for 9, 20, 40 and 80% for one each. Peak direction 0 for 13, 315 for 14, 225 for 3, 180 for 2, 135 and 270 for one each, 45 for none. By mouse 0.875 (8 cells), 0.600 (15), 0.727 (11). In the Figure 2b variant 30 of 34 (0.882) have no condition at 20% or more above the 99th percentile of the blank-subtracted bootstrap, so the low contrast part holds more often than the direction part.",
  deviations=[READER]),
o("fig2c-vip-greatest-bias", "partially_reproduced",
  "Vip has the largest vector sum under every reading: 0.583 at 5% and 0.528 at 10% (next: Sst 0.365 at 80%, Rbp4 0.261 at 20%, Cux2 0.222 at 5%). Its direction is -26.3 degrees at 5% and -42.7 at 10%, between 0 and 315 degrees, outside the 22.5 degrees of 0 the criterion sets, so the criterion is not met under any reading; the greatest-bias part holds and the direction part misses. Same with the code's test (0.551 at 5%) and without the Sst 250 um session.",
  deviations=["Direction 0 is taken from the NWB direction column as front-to-back, as the code does (claims file)."]),
o("fig2s1a-vip-bias-consistent", "not_reproduced", 
  "6 Vip sessions from 3 mice, as stated. Session vector sums of the peak directions of responsive cells: -30.4 (5 cells), 0.0 (3), -47.2 (9), length 0 (2 cells at opposite directions, angle undefined, printed 90), -21.9 (11), -63.4 (4) degrees. Three of six lie within 45 degrees of 0; the criterion needs all, or all but one for partial. The same under all five seeds. The sums that miss point between 0 and 315 degrees, as the pooled Vip bias does (fig2c-vip-greatest-bias).",
  measured=[6, 3], deviations=[READER]),
o("fig2s1b-running-not-direction-selective", "reproduced",
  "Mean over the six Vip sessions 0.124 with all grating trials (reading a) and 0.125 below 20% contrast (b), against chance 0.125; 0.123 to 0.125 and 0.124 to 0.126 over the five seeds. The code's RBF classifier 0.129. Other lines 0.114 to 0.133. Vip sessions run in 4% to 60% of trials.",
  deviations=["The linear classifier is scikit-learn's SVC with a linear kernel, three stratified folds without shuffling, on 20 class-balanced subsamples (the legend gives a linear classifier and three folds; the subsampling is code 2994d41's). Trials with no finite running speed are left out."]),
o("fig2d-vip-suppressed-by-contrast", "partially_reproduced",
  "Fractions of all cells suppressed by contrast, code reading (all eight directions at 80% below the 5th percentile of the blank-subtracted bootstrap) and legend reading (mean over directions at 80%): Vip 0.190 and 0.397 (63 cells), Sst 0.015 and 0.015, Cux2 0.098 and 0.160, Rorb 0.042 and 0.078, Rbp4 0.033 and 0.154, Ntsr1 0.027 and 0.084. Vip is the largest under both readings, but under the code's reading it is 1.94 times Cux2, short of twice, and under the legend's reading Cux2 and Rbp4 exceed 10%; so the criterion fails narrowly under one reading and clearly under the other, and the outcome is partial. Over the five seeds only the Vip legend fraction moves (0.381 or 0.397). By Vip mouse (code) 0.105, 0.318, 0.136.",
  deviations=["The legend's family-wise error of 0.05 is applied as one test per cell at 0.05, as the legend's test is a single comparison per cell; the code's reading requires every direction to be suppressed.", "For the four other seeds, only the 79 cells whose percentile lies within 0.02 of 0.05 are drawn again.", READER]),
o("fig2s2-vip-fluorescence-suppression", "reproduced",
  "63 Vip cells after the code's duplicate list (80 ROIs in the files). Response (mean dF/F over the 2 s minus the 1 s before onset): at each cell's peak direction +0.149 (SE 0.024) at 5% and -0.042 (SE 0.012) at 80%; at 0 degrees +0.080 (SE 0.015) and -0.033 (SE 0.010). Positive at 5% in 61 of 63 cells (reading a), negative at 80% in 58.",
  measured=63, deviations=["The baseline-subtracted mean and the one-standard-error rule are the claims file's, fixed by the reader; the legend shows traces only."]),
o("fig2e-vip-low-sst-high", "reproduced",
  "Six contrasts (Methods): 0.941 of 34 responsive Vip cells best fit by the falling sigmoid, 0.968 of 63 Sst cells by the rising one; without 60% (code) 0.941 and 0.952. Over the five seeds Vip 0.941 and Sst 0.952 to 0.968; without the 250 um session 0.962 to 0.981. Code's test 0.944 and 0.952. By mouse Vip 0.909 to 1.0, Sst 0.923 to 1.0.",
  deviations=["The fits are the code's (contrast_model_selection.py) ported to Python 3 with a seeded generator.", READER]),
o("fig2e-pyramidal-layer-progression", "partially_reproduced",
  "High contrast preferring fraction among responsive cells, six contrasts: Cux2 0.433 (231 cells), Rorb 0.629 (448), Rbp4 0.714 (56), Ntsr1 0.811 (132); without 60%: 0.463, 0.614, 0.696, 0.833. Cux2 is lowest and between 0.2 and 0.8, and below Rbp4 (hierarchical bootstrap p 0.0051 to 0.0070 over seeds; 0.012 to 0.014 without 60%) and Ntsr1 (p < 0.0001). Rbp4 and Ntsr1 are below the 0.9 the criterion sets for almost exclusively, so the progression holds and its end point does not. Median contrast centre of mass Vip 8.8, Cux2 19.3, Rorb 30.3, Rbp4 41.5, Ntsr1 43.8, Sst 59.0%. The paper's printed p-values could not be compared (claims file).",
  deviations=[READER]),
o("fig2e-layer4-both-preferences", "reproduced",
  "448 responsive Rorb cells: low 0.290 and high 0.629 contrast preferring with six contrasts; 0.310 and 0.614 without 60%. By mouse low 0.243 to 0.325, high 0.587 to 0.679.",
  deviations=[READER]),
o("fig2c-l23-bias-low-contrast", "partially_reproduced",
  "Cux2 vector sums against the bound 0.142 (231 cells): 5% 0.222 at 6.8 degrees, 10% 0.210 at 24.9 degrees, 20 to 80% at most 0.099. The 10% sum exceeds the bound but points 2.4 degrees outside the criterion's 22.5, so the bias holds at 5% only, the criterion's partial case. Rorb, Rbp4 and Ntsr1 exceed their bounds (0.104, 0.290, 0.191) at no contrast. Same under all five seeds and with the code's test. With the c7ddda1 bound (95th percentile) the deeper lines exceed it at 3 line and contrast pairs.",
  deviations=[READER]),
o("fig2-sst-weak-selectivity", "partially_reproduced",
  "Sst medians gOSI 0.381 (2 theta) and 0.215 (theta), DSI 0.360, below all four pyramidal lines (gOSI 0.515 to 0.739 and 0.303 to 0.625; DSI 0.468 to 0.822); the same without the 250 um session. Sst is high contrast preferring (0.968). But the Sst vector sum exceeds the null bound at 60% (0.317, 56 degrees) and 80% (0.365, 49 degrees) against 0.272, and without the 250 um session (0.392 and 0.458 against 0.296), so the varied direction preference part fails as the criterion reads it.",
  deviations=[READER]),
o("fig2-pyramidal-selective-tile-directions", "partially_reproduced",
  "Median gOSI (2 theta): Cux2 0.515, Rorb 0.739, Rbp4 0.585, Ntsr1 0.731 against Vip 0.359 and Sst 0.381, all above. Median DSI: 0.535, 0.822, 0.468, 0.613 against Vip 0.494 and Sst 0.360; Rbp4 is below Vip. With gOSI (theta) Rbp4 0.303 is below Vip 0.311. Every direction is the peak of at least 3.6% of cells in each pyramidal line (smallest Rbp4 at 315 degrees). Three of four lines meet the selectivity part.",
  deviations=[READER]),
o("fig2-transition-near-20-percent", "reproduced",
  "Largest change of the mean blank-subtracted peak-direction response between adjacent contrasts: Sst, Cux2, Rbp4 and Ntsr1 at 20-40%, Rorb at 10-20%, Vip at 5-10%; 5 of 6 lines.",
  deviations=["The measure is the claims file's, fixed by the reader; the paper shows this only in its waterfall plots."]),
o("fig3-running-increases-activity", "reproduced",
  "Reading (b), the Figure 3c curves at each cell's peak direction averaged over contrasts, running against stationary: Vip 0.00059 against -0.00102, Sst 0.0189 against 0.0055, Cux2 0.0067 against 0.0024, Rorb 0.0090 against 0.0048; all four lines. Reading (a), the mean over all included conditions: three lines; Vip -0.0061 against -0.0021, as running deepens the suppression at high contrast. Per-cell running minus stationary over conditions: higher in 47 of 49 Sst, 109 of 148 Cux2, 205 of 308 Rorb cells (Wilcoxon p 1e-10, 1e-7, 2e-9) and 10 of 18 Vip cells (p 0.42); the other Vip cells have no blank with four trials of each state. Included: Vip 5 sessions (32 cells), Sst 8 (63), Cux2 7 (231), Rorb 4 (448); with all cells of those sessions the same signs.",
  deviations=["Responses are in event units per frame, not scaled to percent per second as the code plots them; the scale does not change a comparison."]),
o("fig3-vip-running-front-to-back", "reproduced",
  "Running map peak at 0 degrees and 5% (0.0103); stationary value there 0.0020 (SE 0.0017), above zero and below running; no other stationary condition exceeds zero by more than two standard errors. With all cells of the included sessions the running peak moves to 315 degrees and 5% (0.0077 against 0.0074 at 0 degrees).",
  deviations=["The two-standard-error bound is the claims file's, fixed by the reader."]),
o("fig3-sst-running-high-contrast", "partially_reproduced",
  "Running response at 60 to 80% averaged over directions 0.0181 against stationary 0.0045. Running 60 to 80% tuning peaks at 0 degrees (0.0268); the weakest direction, 180 degrees, is 0.0125, 0.468 of the peak, just below the half the criterion requires. Without the 250 um session the peak is at 45 degrees (0.0271 against 0.0268 at 0) and the minimum is 0.399 of it.",
  deviations=[READER]),
o("fig3-cux2-low-over-high", "reproduced",
  "Reading (a), direction tuning averaged over directions: low against high 0.0027 and -0.0004 running, 0.0003 and -0.0008 stationary. Reading (b), peak-direction curve: 0.0113 and 0.0034 running, 0.0035 and 0.0013 stationary. Low contrast running response by direction 0.0011 to 0.0039, all above zero. All cells of the included sessions give the same.",
  deviations=["The every-direction rule for broadly is the claims file's, fixed by the reader."]),
o("fig3-rorb-comparable-across-contrast", "not_reproduced",
  "Reading (a): low to high ratio 2.196 running and 1.113 stationary, running enhancement ratio -0.517. Reading (b): ratios 0.998 running and 0.706 stationary, within 0.67 to 1.5, but the running enhancement is 1.802 times larger at low than at high contrast (0.0033 against 0.0019). No reading meets all three bounds. Four Rorb conditions lack four running and four stationary trials and are left out.",
  deviations=[READER]),
o("fig3-low-contrast-enhancement-specific", "reproduced",
  "Low contrast (5 to 10%) running enhancement on the peak-direction curves, difference: Vip 0.0111, Cux2 0.0078, Rorb 0.0033, Sst 0.0007; ratio: Vip 5.13, Cux2 3.25, Sst 2.81, Rorb 1.93. Under both readings Cux2 and Vip each exceed Sst and Rorb.",
  deviations=["No test is run; the paper reports none."]),
o("fig4-glm-sparse-weights", "partially_reproduced",
  "Non-zero terms (constant left out) per line, response, design and reading of non-zero. Condition means, 127 columns: Vip 23 (converged solver), 14 (statsmodels at the same penalty), 18 (interval); Sst 22, 16, 8; Cux2 10, 6, 5. Per-trial response: Vip 18 and 18, Sst 15 and 14, Cux2 10 and 10. The 128-column design gives the same counts. No combination puts all three lines in 10.8 to 16.5, as Cux2 has 5 to 10 under every reading; Vip and Sst are in range with statsmodels' weights, and Sst with the per-trial response. Fewer than half of the terms are interactions in every model except Sst with statsmodels' weights (12 of 16) and Vip with the interval reading (9 of 18). The models are sparse and keep running, direction and contrast terms, so the statement holds in part. Measured is the median over the three lines under the first combination the criterion lists (per-trial response, weight not zero).",
  measured=15,
  deviations=["The penalty is chosen with an accelerated proximal gradient solver of statsmodels' objective (mean Poisson deviance term plus alpha times the summed absolute weights, every column penalised), converged to a relative step of 1e-6 (1e-8 for the final fit), because statsmodels' fit takes about 5 s per fit on 98 rows and the cross-validation needs about 300 fits per model. At the chosen penalty statsmodels' own fit (maxiter 200, as the code calls it) is shown beside it; it stops before convergence and keeps fewer terms.",
              "The final model is refitted without penalty on the selected terms to give the 95% intervals, as statsmodels' refit=True does.",
              "The per-trial reading uses only the 127-column design; the Sst model without the 250 um session (O2) is not fitted.",
              "The cost function of the Methods (squared error plus L1, by iteratively reweighted least squares) is not run; the Poisson likelihood of the code is (claims file, checks)."]),
o("fig4b-vip-glm-terms", "partially_reproduced",
  "With statsmodels' weights 7 of the 8 named groups have a non-zero term (none for running by direction at 45 degrees) and the named terms are the model's largest. With the converged solver all 8 groups have a non-zero term but negative high contrast terms (80% -0.66, 60% -0.59) and others rank among the largest. With the interval reading and with the per-trial response 7 of 8 groups (no direction 180, or no running by direction at 45). No combination meets the full criterion; at least six of eight groups hold in all.",
  deviations=["As fig4-glm-sparse-weights."]),
o("fig4c-sst-glm-terms", "partially_reproduced",
  "With statsmodels' weights all three groups have non-zero terms (40, 60 and 80% contrast; direction 0 at +0.35; all 8 running by direction terms, +0.68 to +1.24), but running by contrast terms (40% +0.67, 60% +0.54) outweigh the direction 0 term, so the named terms are not the largest. With the converged solver 2 or 3 of the 8 running by direction terms are non-zero and with the interval reading 0 or 2; there the contrast and direction 0 groups hold and the running term (+1.2) is among the largest.",
  deviations=["As fig4-glm-sparse-weights; the 250 um Sst session is included."]),
o("fig4d-cux2-glm-terms", "not_reproduced",
  "Under every reading the running term and the 5, 10 and 20% contrast terms are non-zero, but only 1 to 3 of the 8 direction terms are (0 and 180 degrees, and 270 with the converged solver), short of the six the criterion needs. With statsmodels' weights and the interval reading no other term is non-zero; with the converged solver con60, con5xrun and con10xrun are (and con80 with the per-trial response).",
  deviations=["As fig4-glm-sparse-weights."]),
o("fig5c-model-reproduces-tuning", "reproduced",
  "For each of the six stimulus directions the 0-degree VIP cell's rate at input 80 is 0.0, below its rate at input 0 (4.467). The largest VIP rate, 11.507, is at 0 degrees and input 9.5, below the input of the SST peak (80). The population tuning of the model's SST and pyramidal cells is printed by direction and input and is not scored.",
  nb=SN, deviations=["The code is run with np.float and np.int set to the builtins they aliased; nothing else is changed."]),
o("fig5d-vip-sst-ablation-gain", "partially_reproduced",
  "VIP peak at input 9.5. With and without the VIP-to-SST weight at that input: Pyr 2.615 and 1.594, PV 2.305 and 1.101, VIP 11.507 and 3.351; gains Pyr 0.225 and 0.170, PV 0.167 and 0.103. But the pyramidal and PV gains are largest at inputs 5.6 and 5.7, 3.8 to 3.9 a.u. below the VIP peak, outside the 1 a.u. window the criterion sets.",
  nb=SN, measured=9.5, deviations=["Gain is the numerical derivative of the 0-degree cell's rate over inputs in steps of 0.1."]),
o("fig5e-pv-weak-sst-strong-inhibition", "reproduced",
  "Currents onto the 0-degree pyramidal cell: at input 0.1 PV -0.874 and SST -0.034; SST exceeds PV in magnitude from input 13; at 80 PV -21.0 and SST -91.9. From 15 to 80 the external input rises by 97.17 and inhibition by 93.97, a ratio of 0.967.",
  nb=SN, deviations=["The half bound for most is the claims file's, fixed by the reader."]),
o("fig5g-isn-transition-and-critical-weight", "blocked",
  "The code at 2994d41 plots a stability matrix but holds no function that computes E-E stability, and the Methods' formula for G(x, n) is garbled in the text, so the computation cannot be repeated as the paper made it. Three readings of G_EE(0) were run, with E-E stability = W_EE G_EE(0) 2k I - 1 at the 0-degree pyramidal cell: the summed connection profile (30 sqrt(2 pi), the code's normalisation) gives a transition at inputs 2.8 to 5.1 at every scale; 30/sqrt(2 pi) and 30/(2 pi) give none below input 80. A transition near 52.5 would need a coefficient of about 0.072 per unit input, between the readings' 0.222 and 0.035. The rate regime changes between VIP-to-SST scales 1.0 and 1.1 (effective weights -0.610 and -0.672): from 1.1 the VIP rate at input 80 is 293 and SST is 0, as the legend describes above the critical value; no run diverges and every input reached a steady state. The critical weight thus lies between -0.61 and -0.67, consistent with about -0.6, but the ISN transition, which the claim rests on, could not be tested. The question is recorded for the paper's authors.",
  nb=SN, blocked_by="methods_underspecified"),
o("fig5i-gain-enhancement-low-input", "partially_reproduced",
  "For scales 0.1 to 1.0 (below the critical scale 1.1 found from the rates) the pyramidal gain increase over the network without the VIP-to-SST weight is largest at inputs 0.4 to 0.9, within 10 a.u. of the VIP peak (3.9 to 9.5), and zero at 60 to 80. The peak increase rises from 0.037 at scale 0.1 to 0.434 at 0.6 and then falls to 0.219 at 1.0, so it does not grow at every step.",
  nb=SN, assumed=True,
  deviations=["The critical scale is taken from the rates (the first scale at which rates diverge or the VIP rate is largest at the top input), because the E-E stability that defines it in fig5g could not be computed as the paper did (see fig5g). The assumption is that the regime change in the rates marks the critical value; it falls between scales 1.0 and 1.1, where the paper puts it (normalised to 1.0)."]),
o("fig5jl-pv-sst-ratio-robust", "partially_reproduced",
  "Rates first diverge at W_PV/(W_PV+W_SST) = 1.0 (from input 22.0), within the tolerance of 0.95. The pyramidal rate at input 20 is 3.37 to 3.75 from ratio 0 to 0.65 and then rises (5.02 at 0.8, 6.64 at 0.85, 8.55 at 0.9, 12.37 at 0.95), at most a factor 1.45 between adjacent ratios, so the stated rule finds no discontinuous change before 1.0 and no bifurcation near 0.8. Under the summed-profile reading of E-E stability the ISN transition input rises with the ratio (2.0 to 4.8), where the paper says it falls; under the two other readings there is no transition below input 80 except 68.2 at ratio 0.95.",
  nb=SN, measured=[1.0, 1.0], assumed=True,
  deviations=["The bifurcation is read as a change of the pyramidal rate at input 20 or 80 by more than a factor of two, or of the transition input by more than 10 a.u., between adjacent ratios; the claims file says only changes discontinuously. Measured gives this first change (1.0) and the first divergence (1.0).",
              "PV_SST_ratio is run with input steps of 0.1, as run_main_condition and VIP_SST_scale, in place of the code's 0.01; the 21 ratios are the code's.",
              "Only the runs with the VIP-to-SST connection are made; the code's second set without it serves the gain plot of Figure 5l."]),
]

findings = [
dict(kind="metadata_error", statement="The epoch table's start_time and stop_time are described as seconds, but they hold frame indices of the imaging series: a 2 s trial spans 60 units, and the last stop (65,348 in a 65,605-frame session) is close to the frame count, while the imaging timestamps run from 6.9 to 2,183 s. Read as seconds, every trial falls after the end of the recording.",
     severity="minor", notebook=NB, output="finding-epoch-units", versions=V),
dict(kind="metadata_insufficient", statement="The two event series have no description and are named against their content: `l0_events/true_false_events` holds sparse non-negative event magnitudes (non-zero in 0.6% of frames), the series the paper's code uses, and `l0_events/dff_events` holds a dense signal with negative values that correlates 0.905 with DfOverF. Both, and DfOverF, are in units of lumens.",
     severity="minor", notebook=NB, output="finding-event-series", versions=V),
dict(kind="metadata_error", statement="Session 795892214 (Cux2 mouse 769316535) is labelled area VISp in the file's imaging plane, but the paper's manifest lists it as VISpm and the file's own subject description reads 20181213_422893_VISpm_175um_2P2_Contrast. A selection of V1 sessions by the files' metadata takes it in; the paper's selection leaves it out.",
     severity="major", notebook=NB, output="finding-area-mismatch", versions=V),
dict(kind="other", about="data", statement="The files do not mark the ROIs imaged in an earlier session, which the paper analyses only once. The paper's code removes them with a list published only in its repository (duplicate_rois.csv): 21 ROIs in 4 sessions, 17 of the 80 Vip ROIs. Without it the Vip count is 80, where the paper states 63. The units table holds cell_id, pos_x and pos_y; a check made while preparing, not run in the notebook, found no cell_id shared between the duplicated ROIs and the earlier sessions of the same mice.",
     severity="major", notebook=NB, output="sanity", versions=V),
dict(kind="selection_undocumented", about="paper", statement="The dandiset holds three sessions (788605284, 789682189, 791120861) of mouse 765991985, whose genotype carries both Cux2-CreERT2 and Camk2a-CreERT2. The paper's manifest lists each session twice, under both drivers, and its code keeps the Camk2a-CreERT2 row, so the VISp session 789682189 is left out of the Cux2 analyses. The paper does not mention this line or the exclusion.",
     notebook=NB, output="finding-genotype-two-rows"),
dict(kind="methods_unavailable", statement="Question for the authors: how was the E-E stability of Figure 5g and 5j computed? The code at commit 2994d41 plots a stability matrix but holds no function that computes it, and the formula for the Fourier transform G(x, n) of the connection profile is garbled in the published text. Taking E-E stability as g_E W_EE G_EE(0) - 1 with g_E = 2kI and G_EE(0) the summed connection profile the code normalises to (30 sqrt(2 pi)) gives a transition at inputs of 3 to 5 a.u.; with 30/sqrt(2 pi) or 30/(2 pi) there is none below 80. A transition near 50 a.u. needs a coefficient between these. Which normalisation of G, and which gain, did the figure use?"),
dict(kind="code_mismatch", statement="The Methods describe the GLM cost as squared error plus an L1 penalty fitted by iteratively reweighted least squares; the code fits a Poisson likelihood with statsmodels' elastic net (L1 weight 1) with maxiter 200, at which the fit stops before convergence. At the cross-validated penalty statsmodels keeps 14, 16 and 6 terms for Vip, Sst and Cux2, and a converged solver of the same objective keeps 23, 22 and 10, so the number of non-zero terms the paper reports depends on the iteration limit."),
dict(kind="other", about="data", statement="Running speed holds isolated values far outside a plausible range in several sessions (minimum -880 cm/s in session 770236738, maximum 395 cm/s in session 727153911) and about 0.3% to 0.5% NaN frames. They are evident from the values; trial means at the 1 cm/s threshold are little affected.",
     severity="minor", notebook=NB, output="sanity", versions=V),
]

rec = dict(
 schema_version=3, id="millman-2020-02",
 datasets=[dict(archive="dandi", id="000039", version="0.230223.1216", doi="10.48324/dandi.000039/0.230223.1216", relation="primary")],
 paper="doi:10.7554/elife.55130", date="2026-12-10", entry="millman-2020",
 provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"),
     agent=dict(harness="Claude Code", model="claude-opus-5-5", protocol="pilot-20"),
     runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48650154319")),
 inputs=[
  dict(what="The sessions the paper's code analyses, with Cre line, area, depth and mouse (targeted_manifest.csv), and the ROIs imaged in an earlier session (duplicate_rois.csv), used as labels for the dandiset's sessions and cells.",
       source="https://github.com/AllenInstitute/Contrast_Analysis at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585"),
  dict(what="The paper's network model, SSN_flexible_size.py, run for the Figure 5 claims.",
       source="https://github.com/AllenInstitute/Contrast_Analysis at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585"),
 ],
 outcomes=outcomes, findings=findings)
yaml.safe_dump(rec, open("attempts/millman-2020-02.yaml", "w"), sort_keys=False, width=100, allow_unicode=True)
PYEOF
python3 $TMPDIR/rec/make.py && python3 tools/entry.py check entries/millman-2020 2>&1 | tail -20; date -u
```

```
0 error(s)
Fri Dec 11 00:57:15 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/rec/make.py'
s=open(p).read()
s=s.replace("Positive at 5% in 61 of 63 cells (reading a), negative at 80% in 58.","Above zero at 5% in 61 of 63 cells (reading a), and at 80% in 5.")
s=s.replace("Fewer than half of the terms are interactions in every model except Sst with statsmodels' weights (12 of 16) and Vip with the interval reading (9 of 18).","Fewer than half of the terms are interactions in every model except Sst with statsmodels' weights (12 of 16) and with the converged solver on condition means (12 of 22), and Vip with the interval reading (9 of 18).")
s=s.replace("""dict(kind="code_mismatch", statement="The Methods describe""","""dict(kind="methods_unavailable", statement="Question for the authors: how was the bifurcation near W_PV/(W_PV+W_SST) = 0.8 in Figure 5j to 5l identified? Running PV_SST_ratio of the published code, the pyramidal rate rises smoothly from ratio 0.65 (3.75 at input 20) to 0.95 (12.37) and the rates diverge first at ratio 1.0; no ratio shows a step change, so the attempt could not locate a bifurcation without a definition."),
dict(kind="code_mismatch", statement="The Methods describe""")
open(p,'w').write(s)
E
python3 $TMPDIR/rec/make.py && python3 tools/entry.py check entries/millman-2020 2>&1 | tail -3; grep -c "claim:" attempts/millman-2020-02.yaml; python3 -c "
import yaml;r=yaml.safe_load(open('attempts/millman-2020-02.yaml'));c=yaml.safe_load(open('claims/millman-2020.yaml'))
a=[o['claim'] for o in r['outcomes']];b=[x['id'] for x in c['claims']];print(len(a),len(b),set(b)-set(a),set(a)-set(b))
import collections;print(collections.Counter(o['outcome'] for o in r['outcomes']))"
```

```
0 error(s)
62
31 31 set() set()
Counter({'reproduced': 13, 'partially_reproduced': 13, 'not_reproduced': 4, 'blocked': 1})
```

**Agent calls Bash**

```bash
grep -n "—\|rather" attempts/millman-2020-02.yaml entries/millman-2020/README.md entries/millman-2020/*.py $TMPDIR/nb/src.py $TMPDIR/nb/ssn_src.py | head; grep -o "\*\*[^*]*\*\*" $TMPDIR/nb/src.py $TMPDIR/nb/ssn_src.py | grep -v "Result" | head; python3 tools/entry.py handover entries/millman-2020 2>&1 | tail -5; ls executed/millman-2020/handover/; date -u
```

```
/tmp/claude-1001/nb/src.py:**{"pooled": len(cells)}, **
wrote executed/millman-2020/handover
millman-2020.yaml
millman.py
reproduce_millman_2020.ipynb
ssn.py
ssn_model.ipynb
Fri Dec 11 00:58:09 UTC 2026
```

**Agent calls Bash**

```bash
grep -c "Result:" executed/millman-2020/handover/*.ipynb executed/millman-2020/*.ipynb; ls -a entries/millman-2020; git -C . status --short 2>/dev/null | head
```

```
executed/millman-2020/handover/reproduce_millman_2020.ipynb:0
executed/millman-2020/handover/ssn_model.ipynb:0
executed/millman-2020/reproduce_millman_2020.ipynb:25
executed/millman-2020/ssn_model.ipynb:6
.
..
.claude
README.md
__pycache__
entry.yaml
millman.py
reproduce_millman_2020.ipynb
requirements.in
requirements.lock.txt
ssn.py
ssn_model.ipynb
```

**Agent calls Bash**

```bash
rm -rf entries/millman-2020/__pycache__; python3 tools/entry.py check entries/millman-2020 2>&1 | tail -2
```

```
0 error(s)
```

**Agent**

I finished steps 1 to 6. The entry is at `entries/millman-2020/` and the record at `attempts/millman-2020-02.yaml`. `entry.py check` reports 0 errors, `all` ran both notebooks, and the handover is in `executed/millman-2020/handover/`. I did not look at any earlier attempt and did not come across one.

**1. Outcomes (31 claims: 13 reproduced, 13 partially reproduced, 4 not reproduced, 1 blocked)**

| Claim | Outcome |
|---|---|
| manifest-sessions (link) | reproduced |
| fig2a-majority-responsive | reproduced (0.645 of 1495 cells) |
| fig2b-vip-low-contrast-front-to-back | not reproduced (0.706, below the 0.75 bound for partial) |
| fig2c-vip-greatest-bias | partially (Vip has the largest bias, but it points to -26°, outside 22.5° of 0) |
| fig2s1a-vip-bias-consistent | not reproduced (3 of 6 sessions within 45°) |
| fig2s1b-running-not-direction-selective | reproduced |
| fig2d-vip-suppressed-by-contrast | partially (Vip is 1.94 times Cux2, the criterion asks for twice) |
| fig2s2-vip-fluorescence-suppression | reproduced (63 cells) |
| fig2e-vip-low-sst-high | reproduced (Vip 0.941 low-preferring, Sst 0.968 high-preferring) |
| fig2e-pyramidal-layer-progression | partially (Rbp4 0.714 and Ntsr1 0.811, below the 0.9 bound) |
| fig2e-layer4-both-preferences | reproduced |
| fig2c-l23-bias-low-contrast | partially (bias holds at 5% only) |
| fig2-sst-weak-selectivity | partially (Sst bias exceeds the null bound at 60 and 80%) |
| fig2-pyramidal-selective-tile-directions | partially (Rbp4 median DSI is below Vip's) |
| fig2-transition-near-20-percent | reproduced (5 of 6 lines) |
| fig3-running-increases-activity | reproduced |
| fig3-vip-running-front-to-back | reproduced |
| fig3-sst-running-high-contrast | partially (weakest direction is 0.468 of the peak, half required) |
| fig3-cux2-low-over-high | reproduced |
| fig3-rorb-comparable-across-contrast | not reproduced |
| fig3-low-contrast-enhancement-specific | reproduced |
| fig4-glm-sparse-weights | partially |
| fig4b-vip-glm-terms | partially |
| fig4c-sst-glm-terms | partially |
| fig4d-cux2-glm-terms | not reproduced (only 1 to 3 of 8 direction terms are non-zero) |
| fig5c, fig5e (model) | reproduced |
| fig5d, fig5i (model) | partially (fig5i rests on an assumption) |
| fig5g (model) | blocked: methods underspecified |
| fig5jl (model) | partially, rests on an assumption |

**2. The dataset, assumptions and questions**
- **Version:** I pinned 0.230223.1216. The paper cites no version, and both published versions hold identical blobs.
- **Sessions:** all 35 VISp sessions the paper's code analyses are present, with matching experiment id, mouse, genotype and depth. The trial windows are aligned with the responses.
- **Findings about the data:**
  - Epoch start and stop times are frame indices, though described as seconds (minor).
  - The two event series have no description and are named against their content: `true_false_events` holds the event magnitudes and `dff_events` holds a dense signal (minor).
  - Session 795892214 is labelled VISp in its file but VISpm in the code's manifest and in its own subject description (major).
  - Nothing in the files marks the cells imaged in an earlier session. The paper's count of 63 VIP cells needs the code's `duplicate_rois.csv`; without it the count is 80 (major). Part of this rests on a cell_id check I ran outside the notebook, and the record says so.
  - Running speed has artefact values down to -880 cm/s in some sessions (minor).
- **Findings about the paper:**
  - The Cux2;Camk2a-CreERT2 mouse is left out of the Cux2 analyses without mention.
  - The code's GLM fit stops before convergence (statsmodels, maxiter 200), and the number of non-zero terms depends on that.
- **Assumptions:**
  - For fig5i, the critical VIP-to-SST weight is read from the change in the rates, between scale 1.0 and 1.1.
  - For fig5jl, a "discontinuous change" is read as a factor-of-2 step in the pyramidal rate between adjacent ratios.
- **Questions for the authors (recorded as findings):**
  - How was the E-E stability of Figure 5g computed? The code does not compute it and the published formula is garbled.
  - How was the bifurcation near 0.8 in Figure 5j to 5l identified?
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. A finding cell can't be added after the full run without running everything again. For the duplicate-ROI finding I pointed to the `sanity` cell and stated the cell_id check as not run in the notebook, with no numbers from it.
2. A claim with a range as its expected value (fig4) needs one measured number, but the result is one count per line. I recorded the median of the three lines under the first reading and said so in the notes.
3. Running five seeds on the 200,000-shuffle tests was too slow. For the four extra seeds I redrew only the cells near the threshold, and recorded this as a deviation.
4. After the run I corrected one conclusion sentence (fig4) in both the notebook and its executed copy, and changed `runtime_minutes` from 30 to 54. Both changed after the run, so the next `run` will re-execute the entry.
5. The harness left an empty `entries/millman-2020/.claude/.cc-writes` directory. Removing it needed an approval this session can't give, so it is still there.

**4. Runtime and failures**
- `reproduce_millman_2020.ipynb` took 54 min, close to the 60-minute limit. Most of it is the bootstrap tests and the GLM cross-validation.
- `ssn_model.ipynb` took 16 min.
- I could not use statsmodels' solver for the GLM cross-validation (about 5 s per fit, some 300 fits per model). I used a converged solver of the same objective and show statsmodels' fit at the chosen penalty beside it.
- The DANDI API returned 503 for a while, so files are streamed from S3 by blob id and the helper retries API calls.
- Nothing else failed.

## End of run

95 turns, 209 minutes, $13.00 at API prices, result: success.
