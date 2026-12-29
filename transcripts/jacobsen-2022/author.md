# jacobsen-2022 · author · run 49948827433

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives entries claims attempts paper | head -100; wc -l docs/*.md README.md
```

```
Thu Dec 17 01:25:47 UTC 2026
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
[... 126 more lines not kept]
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
cat claims/jacobsen-2022.yaml; ls paper; cat papers/datasets/jacobsen-2022.yaml; ls entries/jacobsen-2022 questions | grep jacob; ls papers/author-notes | grep jacob
```

```
<persisted-output>
Output too large (46.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/041a3c4b-9857-4ca9-b446-09cda5b5465f/tool-results/bnq1wk0kh.txt

Preview (first 2KB):
# Claims for Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral
# tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
# Cell Reports Methods 2, 100221, tested on DANDI:000230 and EBRAINS:PH62-JRD.
#
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-17, protocol as stated in docs/protocol.md. Brought up to that protocol from the file
# of 2026-11-15 (pilot-14), keeping its claim ids.
#
# Text read: the version of record, as paper/10.1016-j.crmeth.2022.100221.txt, flattened from
# the open access JATS of PMC9142754 (Europe PMC): main text, figure legends and STAR Methods,
# followed by the text extracted from the supplement (Document S1, mmc1, with Tables S1 and S2)
# and from Document S2 (mmc2, the article plus supplement as typeset). The supplement's Figures
# S1 to S4 and their legends are images in mmc1 (pages 2 to 5) and do not appear in the text.
# The values from those legends and panels (Figure S2A statistics, values printed in Figures
# S3B and S4) and from the main figures (Figure 2A, pie charts of Figures 3 and 4, values printed
# in Figure 5C) were read from the PDF, and checked again from rendered pages in the check of
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/jacobsen-2022.yaml"
}
```

```
1	# Claims for Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral
2	# tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
3	# Cell Reports Methods 2, 100221, tested on DANDI:000230 and EBRAINS:PH62-JRD.
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-17, protocol as stated in docs/protocol.md. Brought up to that protocol from the file
7	# of 2026-11-15 (pilot-14), keeping its claim ids.
8	#
9	# Text read: the version of record, as paper/10.1016-j.crmeth.2022.100221.txt, flattened from
10	# the open access JATS of PMC9142754 (Europe PMC): main text, figure legends and STAR Methods,
11	# followed by the text extracted from the supplement (Document S1, mmc1, with Tables S1 and S2)
12	# and from Document S2 (mmc2, the article plus supplement as typeset). The supplement's Figures
13	# S1 to S4 and their legends are images in mmc1 (pages 2 to 5) and do not appear in the text.
14	# The values from those legends and panels (Figure S2A statistics, values printed in Figures
15	# S3B and S4) and from the main figures (Figure 2A, pie charts of Figures 3 and 4, values printed
16	# in Figure 5C) were read from the PDF, and checked again from rendered pages in the check of
17	# 2026-12-17; they are marked as read from figures. The quote checker cannot find the p-values
18	# 0.0036 and 0.0317 (Figure S2A legend) for that reason.
19	#
20	# Code: the paper reports no original code ("This paper does not report original code"). The
[... 826 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs/archives* -R; cat docs/archives/dandi.md docs/archives/ebrains.md 2>/dev/null; cat papers/datasets/jacobsen-2022.yaml; cat papers/match/ebrains-ph62-jrd.yaml | head -60; ls questions | grep jacob; ls papers/author-notes 2>/dev/null | grep jacob; ls entries/jacobsen-2022 -a
```

```
Exit code 2
docs/archives.md

docs/archives:
crcns.md
dandi.md
dryad.md
ebrains.md
figshare.md
openneuro.md
osf.md
physionet.md
sparc.md
zenodo.md
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150
```

```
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
  runtime_minutes: 6
[... 165 more lines not kept]
```

**Agent**

Reading the schema and the dataset listings next.

**Agent calls Bash**

```bash
ls schemas tools; cat entries/fouke-2025/README.md | head -60; tail -80 attempts/fouke-2025-01.yaml
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "pilot-20" attempts/*.yaml | head; grep -l "archive: ebrains" attempts/*.yaml | head
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/arbabi-2023-01.yaml
attempts/arbabi-2023-02.yaml
attempts/arsenault-2019-01.yaml
attempts/bakker-2025-01.yaml
attempts/bakker-2025-02.yaml
attempts/barzo-2025-01.yaml
attempts/barzo-2025-02.yaml
attempts/arsenault-2019-01.yaml
attempts/domhof-2021-01.yaml
attempts/duvelle-2021-01.yaml
attempts/erb-2018-01.yaml
attempts/fiorilli-2024-01.yaml
attempts/kroon-2019-01.yaml
attempts/masoli-2020-01.yaml
attempts/nagelhus-2023-01.yaml
attempts/obermayer-2018-01.yaml
attempts/rizza-2021-01.yaml
```

**Agent calls Bash**

```bash
head -120 attempts/arsenault-2019-01.yaml; grep -n "^[a-z_]*:" attempts/arsenault-2019-01.yaml; cat entries/arsenault-2019/entry.yaml
```

```
schema_version: 3
id: arsenault-2019-01
datasets:
- archive: ebrains
  id: 12X0-NBY
  version: v1
  doi: 10.25493/12X0-NBY
  relation: primary
paper: doi:10.1038/s41467-019-11527-9
date: '2026-12-15'
entry: arsenault-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 255,340p attempts/arsenault-2019-01.yaml; grep -l "missing_datasets\|datasets:$" attempts/*-0*.yaml | head -3; grep -rn "ph62\|PH62" targets/ebrains.json | head -5
```

```
blocked_by: data_missing
  notes: No fMRI data are in the dataset; see fig2d-control-vf-no-change.
- claim: no-frontoparietal-or-valence-changes
  outcome: blocked
  blocked_by: data_missing
  notes: No fMRI data are in the dataset; see fig2d-control-vf-no-change.
findings:
- kind: data_missing
  severity: major
  statement: The dataset holds only part of the paper's data. It has the per-trial MUA window means behind
    Fig. 1b and Supplementary Table 1 and the per-bin d-prime and c-criterion behind Fig. 4f, g and Supplementary
    Fig. 4. It has no fMRI data for Experiments 1 and 3 and none of the color task data. The paper says
    its Source Data file holds Supplementary Tables 2 and 3, but they are not here. The PSTH of Fig. 1a
    is also missing. Eleven of the twenty claims cannot be tested on it.
  notebook: reproduce_arsenault_2019.ipynb
  output: finding-data-missing
- kind: identifier_missing
  severity: major
  statement: The MUA table has no trial, session or electrode column, and neither the README nor the data
    descriptor says how its rows are ordered. The paper's per-session test across seven sessions cannot
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
t=json.load(open('targets/ebrains.json'))
L=t if isinstance(t,list) else t.get('targets',t.get('datasets'))
for d in L:
  if d.get('id')=='ph62-jrd':
    d2=dict(d); fs=d2.pop('files',None); print(json.dumps(d2,indent=1)[:3000]); print(json.dumps(fs,indent=0)[:3000])
"
```

```
{
 "id": "ph62-jrd",
 "kg_id": "a1f4563e-2c7f-4412-a83e-730e70875b30",
 "name": "All-viral tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
 "url": "https://search.kg.ebrains.eu/instances/a1f4563e-2c7f-4412-a83e-730e70875b30",
 "doi": "10.25493/PH62-JRD",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/PH62-JRD"
 ],
 "released": "2023-05-09",
 "license": "Creative Commons Attribution Non Commercial 4.0 International",
 "description": "These data were collected to determine if a modified rabies virus carrying channelrhodopsin 2 can be used to identify the functional properties of cells in the medial entorhinal cortex that provide monosynaptic input to cells in the hippocampus. Tetrode recordings from two mice freely foraging in an open field arena were made, with subsequent laser stimulation trials to identify which of the recorded cells project directly to the hippocampus. The dataset includes spike times, position data and laser onset times from nine open field sessions, nine laser stimulation sessions and a total of seven cells (one of which was recorded across six consecutive open field sessions). The data can be reused to investigate the firing properties of cells expressing a modified rabies virus.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/permalinks/8be73e25-4157-4177-8567-5dd52603d019",
 "asset_count": 11,
 "size_gb": 0.2453,
 "data_standards": [
  "NWB"
 ],
[... 82 more lines not kept]
```

**Agent**

Both datasets are small (9 NWB files, about 250 MB). Listing DANDI next.

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000230/versions/ | python3 -m json.tool | grep -E '"version"|"modified"|"status"|"size"|asset_count'; curl -s "https://api.dandiarchive.org/api/dandisets/000230/versions/0.220506.1516/assets/?page_size=100" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for a in d['results']: print(a['asset_id'],a['path'],a['size'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls -la paper; grep -n -i "electrophysiology\|latency\|fidelity\|laser\|Rowland\|KlustaKwik\|head direction score\|session" paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

Now opening one NWB file to list its contents.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 venv 2>&1 | tail -2; . venv/bin/activate && uv pip install -q pynwb h5py remfile fsspec aiohttp requests numpy scipy pandas matplotlib 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/survey.py <<'EOF'
import requests, remfile, h5py, pynwb
v="0.220506.1516"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/?page_size=100").json()
assets=sorted(r['results'],key=lambda a:a['path'])
a=assets[0]
md=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/{a['asset_id']}/").json()
url=[u for u in md['contentUrl'] if 's3' in u][0]
f=h5py.File(remfile.File(url),'r')
def walk(g,p=''):
    for k in g:
        o=g[k]
        if isinstance(o,h5py.Dataset): print(p+'/'+k, o.shape, o.dtype, dict((kk,str(vv)[:80]) for kk,vv in o.attrs.items() if kk not in('namespace','object_id')))
        else:
            print(p+'/'+k, dict((kk,str(vv)[:100]) for kk,vv in o.attrs.items() if kk not in('namespace','object_id')))
            walk(o,p+'/'+k)
walk(f)
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/survey.py 2>&1 | head -150
```

```
/acquisition {}
/acquisition/task_events {'description': 'behavioral events of the experimental paradigm', 'neurodata_type': 'LabeledEvents'}
/acquisition/task_events/data (1104,) uint64 {'labels': "['PhotoStim_start_times' 'PhotoStim_stop_times']"}
/acquisition/task_events/timestamps (1104,) float64 {'unit': 'seconds'}
/analysis {}
/file_create_date (1,) object {}
/general {}
/general/devices {}
/general/devices/optrode_58313 {'description': '4-tetrode-array', 'neurodata_type': 'Device'}
/general/experimenter (1,) object {}
/general/extracellular_ephys {}
/general/extracellular_ephys/electrodes {'colnames': "['x' 'y' 'z' 'imp' 'location' 'filtering' 'group' 'group_name']", 'description': 'metadata about extracellular electrodes', 'neurodata_type': 'DynamicTable'}
/general/extracellular_ephys/electrodes/filtering (16,) object {'description': 'description of hardware filtering', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/group (16,) object {'description': 'a reference to the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/group_name (16,) object {'description': 'the name of the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/id (16,) int64 {'neurodata_type': 'ElementIdentifiers'}
/general/extracellular_ephys/electrodes/imp (16,) float64 {'description': 'the impedance of the channel', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/location (16,) object {'description': 'the location of channel within the subject e.g. brain region', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/x (16,) float64 {'description': 'the x coordinate of the channel location', 'neurodata_type': 'VectorData'}
/general/extracellular_ephys/electrodes/y (16,) float64 {'description': 'the y coordinate of the channel location', 'neurodata_type': 'VectorData'}
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/survey2.py <<'EOF'
import requests, remfile, h5py, pynwb, numpy as np, hashlib, fsspec, io
v="0.220506.1516"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/?page_size=100").json()
assets=sorted(r['results'],key=lambda a:a['path'])
KG="a1f4563e-2c7f-4412-a83e-730e70875b30"
for a in assets:
    md=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/{a['asset_id']}/").json()
    url=[u for u in md['contentUrl'] if 's3' in u][0]
    print('=====',a['path'], md.get('digest'))
    with fsspec.open(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG}/000230/{a['path']}","rb") as fh: b=fh.read()
    print('ebrains md5',hashlib.md5(b).hexdigest(),'sha256',hashlib.sha256(b).hexdigest(), len(b))
    io_=pynwb.NWBHDF5IO(file=h5py.File(io.BytesIO(b),'r'),load_namespaces=True); nwb=io_.read()
    print(nwb.session_description, nwb.session_start_time, nwb.subject.subject_id, nwb.subject.sex, nwb.subject.age, nwb.subject.date_of_birth, nwb.subject.description, nwb.subject.genotype)
    print('identifier',nwb.identifier,'experiment_description',nwb.experiment_description, 'keywords', list(nwb.keywords[:]) if nwb.keywords is not None else None)
    print(nwb.epochs.to_dataframe().drop(columns=[]).to_string())
    u=nwb.units.to_dataframe()
    print(u.drop(columns=['waveform_mean','spike_times']).to_string())
    for i,row in u.iterrows(): print(' unit',i,len(row.spike_times), row.spike_times.min(), row.spike_times.max(), 'sorted',np.all(np.diff(row.spike_times)>=0))
    te=nwb.acquisition['task_events']; d=te.data[:]; t=te.timestamps[:]
    print('events',np.unique(d,return_counts=True), t.min(), t.max(), te.labels)
    on=t[d==0]; off=t[d==1]
    print(' on-off', np.unique(np.round(off[:len(on)]-on[:len(off)],5))[:10] if len(on) else None, 'ipi', np.median(np.diff(on)) if len(on)>1 else None)
    pos=nwb.processing['behavior']['position']['animal_position']
    p=pos.data[:]; print('pos', p.shape, np.nanmin(p,0), np.nanmax(p,0), 'nan', np.isnan(p).sum(), pos.starting_time, pos.rate, pos.conversion)
    hd=nwb.processing['behavior']['direction']['head_direction'].data[:]; print('hd',np.nanmin(hd),np.nanmax(hd), np.isnan(hd).sum())
    lfp=nwb.processing['ecephys']['probe_0 - LFP']['LFP']; ts=lfp.timestamps[:]; print('lfp', lfp.data.shape, ts[0], ts[-1], np.median(np.diff(ts)))
    print('electrodes', nwb.electrodes.to_dataframe()[['location','group_name']].drop_duplicates().to_string())
EOF
. $TMPDIR/venv/bin/activate; time python $TMPDIR/survey2.py 2>&1 | grep -v Warning
```

```
===== sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb {'dandi:dandi-etag': 'bab8b66ce4073874a1d6334740c99082-1', 'dandi:sha2-256': '7a5b438b45358653e9786f887b36259c1044e178e9fcf6fa36a8b5ecf5159c86'}
ebrains md5 df9a980e9f435810c732276e28879a7d sha256 7a5b438b45358653e9786f887b36259c1044e178e9fcf6fa36a8b5ecf5159c86 26934728
Day 17 after rabies injection, session 1
Note: Only a curated subset of tasks and/or units are exported for this session in this NWB file. For a complete dataset, please reach out to the author(s). 2017-03-20 11:34:40+01:00 58313 F None 2015-06-21 00:00:00+02:00 animal_name: 58313; animal_management_id: 8931a088caf410cf-0; color: Unknown; strain: C57J x C57J; animal_notes: AAV-CKII-Cre injected at E12
Optrode 
identifier 58313_2017-Mar-20_11-34-40 experiment_description None keywords ['N/A']
    start_time  stop_time       task task_type_desc task_desc        arena                                      arena_description arena_geometry    arena_dimensions arena_objects arena_cue_cards arena_curtains light_level
id                                                                                                                                                                                                                           
0       2245.0     2365.0  PhotoStim            N/A       N/A  holding_box  Transparent. Towel typically used to cover the bottom    rectangular  [20.0, 25.0, 15.0]            []              []             []         dim
1       2384.0     2505.0  PhotoStim            N/A       N/A  holding_box  Transparent. Towel typically used to cover the bottom    rectangular  [20.0, 25.0, 15.0]            []              []             []         dim
      sampling_rate cluster_quality                                                                                                                         electrodes                                                                                                               
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
s=open('survey2.py').read()
s=s.replace("te.labels)","te.fields.get('labels'))")
s=s.replace("print(u.drop(columns=['waveform_mean','spike_times']).to_string())","print(u[['sampling_rate','cluster_quality']].to_string()); print('electrodes per unit',[list(x.index) for x in u.electrodes])")
open('survey2.py','w').write(s)
EOF
. $TMPDIR/venv/bin/activate; time python $TMPDIR/survey2.py 2>&1 | grep -v Warning
```

```
===== sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb {'dandi:dandi-etag': 'bab8b66ce4073874a1d6334740c99082-1', 'dandi:sha2-256': '7a5b438b45358653e9786f887b36259c1044e178e9fcf6fa36a8b5ecf5159c86'}
ebrains md5 df9a980e9f435810c732276e28879a7d sha256 7a5b438b45358653e9786f887b36259c1044e178e9fcf6fa36a8b5ecf5159c86 26934728
Day 17 after rabies injection, session 1
Note: Only a curated subset of tasks and/or units are exported for this session in this NWB file. For a complete dataset, please reach out to the author(s). 2017-03-20 11:34:40+01:00 58313 F None 2015-06-21 00:00:00+02:00 animal_name: 58313; animal_management_id: 8931a088caf410cf-0; color: Unknown; strain: C57J x C57J; animal_notes: AAV-CKII-Cre injected at E12
Optrode 
identifier 58313_2017-Mar-20_11-34-40 experiment_description None keywords ['N/A']
    start_time  stop_time       task task_type_desc task_desc        arena                                      arena_description arena_geometry    arena_dimensions arena_objects arena_cue_cards arena_curtains light_level
id                                                                                                                                                                                                                           
0       2245.0     2365.0  PhotoStim            N/A       N/A  holding_box  Transparent. Towel typically used to cover the bottom    rectangular  [20.0, 25.0, 15.0]            []              []             []         dim
1       2384.0     2505.0  PhotoStim            N/A       N/A  holding_box  Transparent. Towel typically used to cover the bottom    rectangular  [20.0, 25.0, 15.0]            []              []             []         dim
      sampling_rate cluster_quality
id                                 
1052        48000.0            Good
1057        48000.0            Good
4016        48000.0            Good
electrodes per unit [[0], [0], [12]]
 unit 1052 774 8.817 2501.6843541666667 sorted True
 unit 10
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.7554/eLife.36664&format=json" | python3 -c "import json,sys; r=json.load(sys.stdin)['resultList']['result'][0]; print(r.get('pmcid'), r['title'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.7554%2FeLife.36664&format=json" | head -c 600; echo; curl -sIL https://elifesciences.org/articles/36664 | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://elifesciences.org/articles/36664 -o rowland.html; python3 - <<'EOF'
import re,html
s=open('rowland.html',encoding='utf8').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
open('rowland.txt','w').write(t)
for kw in ['grid score','Grid score','head direction','border score','Border score','mean vector length','shuffl','rate map','99th','bins of']:
    for m in re.finditer(kw,t):
        print('...',t[max(0,m.start()-300):m.start()+500].replace('\n',' '));print()
        break
EOF
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; wc -c rowland.html rowland.txt; head -c 500 rowland.txt
```

```
3038 rowland.html
 307 rowland.txt
3345 total
 Client Challenge JavaScript is disabled in your browser. Please enable JavaScript to proceed. A required part of this site couldn’t load. This may be due to a browser extension, network issues, or browser settings. Please check your connection, disable any ad blockers, or try using a different browser.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://www.ncbi.nlm.nih.gov/pmc/utils/idconv/v1.0/?ids=10.7554/eLife.36664&format=json"; echo; curl -sL "https://api.github.com/repos/elifesciences/elife-article-xml/contents/articles?ref=master" -o /dev/null -w "%{http_code}\n"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=10.7554/eLife.36664&format=json"; echo; for v in 3 2 1; do c=$(curl -sL -o rowland.xml -w "%{http_code}" "https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-36664-v$v.xml"); echo $v $c; [ "$c" = 200 ] && break; done; wc -c rowland.xml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
import re,html
s=open('rowland.xml',encoding='utf8').read()
t=html.unescape(re.sub(r'<[^>]+>',' ',s)); t=re.sub(r'\s+',' ',t)
open('rowland.txt','w').write(t)
i=t.find('Materials and methods'); 
j=t.find('Spike sorting',i)
print(t[j:j+9000])
EOF
```

```
Spike sorting Spike sorting was performed offline using KlustaKwik ( Kadir et al., 2014 ; Rossant et al., 2016 ). Spikes were first automatically sorted and then extensively refined manually (including elimination of poorly isolated clusters, merging of clusters, and refining of cluster boundaries) through a graphical user interface (Klustaviewa). The baseline and tagging sessions were merged and cut as one block and then split up for subsequent analysis. Measures used for cell type classification All data were analyzed using custom Matlab and Python code. For circular statistics, we adapted scripts from the circstat toolbox ( Berens, 2009 ). Gridness score ( Langston et al., 2010 ; Sargolini et al., 2006 ) The gridness score for each cell was determined from a series of expanding circular samples of the spatial autocorrelogram, each centred on the central peak but with the central peak excluded. The radius of the central peak was defined as either the first local minimum in a curve showing correlation as a function of average distance from the center, or as the first incidence where the correlation was under 0.2, whichever occurred first. The radius of the successive circular samples was increased in steps of 1 bin (2.5 cm) from a minimum of 10 cm more than the radius of the central peak, to a maximum of 90 cm. For each sample, we calculated the Pearson correlation of the ring with its rotation in α degrees first for angles of 60° and 120° and then for angles of 30°, 90° and 150°. We then defined the minimum difference between any of the elements in the first group (60° and 120°) and any of the elements in the second (30°, 90° and 150°). The cell’s gridness score was defined as the highest minimum difference between group-1 and group-2 rotations in the entire set of successive circular samples. Mean vector length (head-direction score) ( Langston et al., 2010 ) Given the head-direction tuning map of a cell, if the bin i with orientation θ i expressed in radians is 
[... 1 more lines not kept]
```

**Agent**

Rowland et al. (2018) gives the scores and a 95th-percentile shuffle threshold (200 shifts of ±20 s). Looking for its rate-map and tuning-curve details.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
import re
t=open('rowland.txt').read()
for kw in ['rate map','Rate map','smooth','Gaussian','bins of','directional bins','tuning map','speed','latency','fidelity','tagg','stability','Data analysis','position']:
    for m in list(re.finditer(kw,t))[:4]:
        print('['+kw+']',t[max(0,m.start()-250):m.start()+350]);print()
EOF
```

```
[rate map] gged cell. The cell was silenced with an estimated latency of 1.15 ms. ( D ) Cumulative histogram of latencies for all inhibited cells. Median latency was 0.85 ms. ( E ) Two further example tagged grid cells (spike-path plots on left and color-coded rate maps with colorbar in the middle) and their corresponding raster plots and histograms from the tagging session (right). Both cells had sub-millisecond latencies. 10.7554/eLife.36664.007 Figure 2—figure supplement 1. Four additional tagged cells. The peri-event time histograms are shown for four cells from the highest 30% of p-values of the tag

[rate map] ) Kernel density estimates (KDE) of grid scores (top) and border scores (bottom) for putative stellate cells and putative pyramidal cells. ( D ) Breakdown of the two groups by functional category. ( E ) Example grid cells (path plots and color-coded rate maps) with theta phase histograms (normalized such that the area under the curve equals 1 for comparison of depth of modulation between cells) for the two categories of cells. Peak rates for rate maps are indicated above the maps. Clear grid cells exist in both populations and exhibit a variety of theta phase preferences. ( F ) KDEs showing th

[rate map]  ( E ) Example grid cells (path plots and color-coded rate maps) with theta phase histograms (normalized such that the area under the curve equals 1 for comparison of depth of modulation between cells) for the two categories of cells. Peak rates for rate maps are indicated above the maps. Clear grid cells exist in both populations and exhibit a variety of theta phase preferences. ( F ) KDEs showing that grid cells exhibit no significant difference in theta modulation from border cells (top) but less theta modulation than non-grid cells as a group. ( G ) Violin plots with individual data points

[smooth] uted to the different results. Taken together, we believe that our dataset (and the others mentioned above) provide a more complete and accurate picture
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.github.com/repos/davidcrowland/archdata/commits?per_page=1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d[0]['sha'], d[0]['commit']['committer']['date'])"; curl -s "https://api.github.com/repos/davidcrowland/archdata/git/trees/master?recursive=1" | python3 -c "import json,sys; [print(t['path'],t.get('size')) for t in json.load(sys.stdin)['tree']]" | head -50
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; R=https://raw.githubusercontent.com/davidcrowland/archdata/945226315bafe6ce68fcbd4c75a589fba0a8eca1; curl -s $R/analysis_helpers/spatial_maps.py -o sm.py; curl -s $R/analysis_helpers/general.py -o gen.py; curl -s $R/analysis_helpers/parameters/params_davidcr; echo; grep -n "def \|sigma\|bin\|smooth\|gauss" sm.py | head -80
```

```
{
  "script_folder" : "N:/horsto/klusta_pipeline/",
  "plotting" : "False",
  "tetrodes" : "5,6,7,8",
  "min_spikes": 100,

  "box_size_cm" : "80",
  "speed_cutoff": "5",

  "loop_n" : "200",
  "divider_n" : "15",

  "bin_size" : "2",
  "sigma_rate": "2",
  "sigma_time": "2",

  "autocorr_overlap" : ".2",

  "window_stimulus" : "200",
  "skipped_sessions": "objec,objc",
[... 44 more lines not kept]
```

**Agent**

The code Rowland et al. (2018) links (github.com/davidcrowland/archdata) has the rate map, tuning curve and grid score functions. Reading them.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,60p sm.py; sed -n 160,330p sm.py
```

```
# create spatial plots / maps

import pandas as pd
import numpy as np
import math
from scipy.signal import savgol_filter
from scipy.stats import pearsonr

from scipy.ndimage import filters
from scipy.ndimage.filters import gaussian_filter,gaussian_filter1d

from scipy.stats import circmean,circvar

from matplotlib import pyplot as plt

from skimage import measure
from skimage.transform import rotate
import cv2

import sys
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.github.com/repos/davidcrowland/archdata/git/trees/945226315bafe6ce68fcbd4c75a589fba0a8eca1?recursive=1" | python3 -c "import json,sys; [print(t['path']) for t in json.load(sys.stdin)['tree'] if t['path'].endswith('.py')]" > pyfiles; R=https://raw.githubusercontent.com/davidcrowland/archdata/945226315bafe6ce68fcbd4c75a589fba0a8eca1; for f in $(cat pyfiles); do curl -s "$R/$f" | grep -l -i "border\|shuffl" >/dev/null && echo $f; done; grep -n "def \|shuffle\|border" gen.py | head -30; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; R=https://raw.githubusercontent.com/davidcrowland/archdata/945226315bafe6ce68fcbd4c75a589fba0a8eca1; for f in analysis_helpers/stimulus.py postgres_analysis_helpers/extra_analysis.py analysis_helpers/spiketimes_position.py; do curl -s "$R/$f" -o $(basename $f); done; grep -n -i "border\|shuffl\|def \|latenc\|percentil" stimulus.py extra_analysis.py spiketimes_position.py | head -60
```

```
stimulus.py:8:def stimulus_parameters(snippet,sample_rate_inp):
stimulus.py:42:def inhibition_stats(sum_1ms):
stimulus.py:69:def change_point_inhib(spike_mat,sum_1ms,sample_rate,window,plotting=False):
stimulus.py:138:def get_cor_stimuli(input_data,snippet,stim_params):
stimulus.py:170:def SALT(spike_mat,sample_rate,win_SALT):
stimulus.py:185:    all_lat = np.zeros((num_tr,len(bins_baseline)))   # preallocate latency matrix
stimulus.py:186:    sort_lat = np.zeros((num_tr,len(bins_baseline)))   # preallocate sorted latency matrix
stimulus.py:225:        D1 = nsort_lat_hist[:,k1] # 1st latency histogram
stimulus.py:227:            D2 = nsort_lat_hist[:,k2]  # 2nd latency histogram
stimulus.py:236:def JSdiv(P,Q):
stimulus.py:263:def makep(jsd,kn):
stimulus.py:276:    Idiff = testkld - np.median(nullhypkld)   # information difference between baseline and test latencies
stimulus.py:284:def rolling_sum(a, n) :
stimulus.py:290:def shuffle_timestamps(collected_spikes,iterations,ms_window,stim_length,cut_off_stimulus):
stimulus.py:293:    pbar_shuffle = tqdm(total=int(iterations))
stimulus.py:296:        pbar_shuffle.update(1)
stimulus.py:297:        pbar_shuffle.set_description('Shuffling')
stimulus.py:298:        shuffled = np.zeros((collected_spikes.shape[0],2*ms_window))
stimulus.py:300:            shuffled[row,:] = np.random.permutation(collected_spikes[row+1,collected_spikes.shape[1]/2-ms_window:collected_spikes.shape[1]/2+ms_window])
stimulus.py:301:        sum_shuffled = np.sum(shuffled,axis=0)
[... 19 more lines not kept]
```

**Agent**

The dataset holds exactly the cells named in Figures 5C, S3 and S4 (unit ids decode as tetrode*1000+cell). Now checking the laser events, the open-field window, positions and LFP timestamps.

**Agent calls Bash**

```bash
cat > $TMPDIR/explore.py <<'EOF'
import requests, h5py, pynwb, numpy as np, fsspec, io, warnings
warnings.filterwarnings('ignore')
KG="a1f4563e-2c7f-4412-a83e-730e70875b30"
v="0.220506.1516"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/?page_size=100").json()
for a in sorted(r['results'],key=lambda a:a['path']):
    with fsspec.open(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG}/000230/{a['path']}","rb") as fh: b=fh.read()
    nwb=pynwb.NWBHDF5IO(file=h5py.File(io.BytesIO(b),'r'),load_namespaces=True).read()
    print('=====',a['path'], nwb.session_description.split('\n')[0])
    te=nwb.acquisition['task_events']; d=te.data[:]; t=te.timestamps[:]
    print(' first events', list(zip(d[:6],np.round(t[:6],5))), 'order alternates', np.all(d[::2]==0) and np.all(d[1::2]==1))
    on=t[d==0]; off=t[d==1]
    dur=off-on; print(' dur ms quantiles', np.round(np.percentile(dur*1000,[0,1,50,99,100]),3), 'n>2ms', (dur>0.002).sum())
    ipi=np.diff(on); print(' ipi quantiles', np.round(np.percentile(ipi,[0,1,50,99,100]),5))
    ep=nwb.epochs.to_dataframe()
    for _,e in ep.iterrows(): print('  epoch',e.start_time,e.stop_time,'n on',((on>=e.start_time)&(on<=e.stop_time)).sum())
    pos=nwb.processing['behavior']['position']['animal_position']; p=pos.data[:]
    tend=len(p)/50
    print(' tracking end', tend, 'x pct', np.round(np.percentile(p[:,0],[0.5,99.5]),1),'y pct', np.round(np.percentile(p[:,1],[0.5,99.5]),1))
    sp=nwb.processing['behavior']['speed']['movement_speed'].data[:]; print(' speed pct', np.round(np.percentile(sp,[50,99]),2))
    for uid,st in zip(nwb.units.id[:], [nwb.units.get_unit_spike_times(i) for i in range(len(nwb.units))]):
        print('  unit',uid,'n OF',(st<tend).sum(),'gap',((st>=tend)&(st<ep.start_time.min())).sum(),'laser',(st>=ep.start_time.min()).sum(), 'after last epoch',(st>ep.stop_time.max()).sum(), 'rate OF', round((st<tend).sum()/tend,3))
    lfp=nwb.processing['ecephys']['probe_0 - LFP']['LFP']; ts=lfp.timestamps[:]
    dd=np.diff(ts); print(' lfp ts', len(ts), 'neg jumps', (dd<0).sum(), 'resets at', np.where(dd<0)[0][:5], ts[:3], ts[-3:], 'electrodes', lfp.electrodes.data[:])
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/explore.py 2>&1
```

```
===== sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb Day 17 after rabies injection, session 1
 first events [(np.uint64(0), np.float64(2245.0)), (np.uint64(1), np.float64(2245.80962)), (np.uint64(0), np.float64(2245.90869)), (np.uint64(1), np.float64(2245.90969)), (np.uint64(0), np.float64(2246.00875)), (np.uint64(1), np.float64(2246.00981))] order alternates True
 dur ms quantiles [1.000000e+00 1.000000e+00 1.062000e+00 1.063000e+00 1.523563e+03] n>2ms 2
 ipi quantiles [ 0.1      0.10006  0.10012  2.10175 20.58844]
  epoch 2245.0 2365.0 n on 276
  epoch 2384.0 2505.0 n on 276
 tracking end 1800.0 x pct [-0.3 73.4] y pct [ 49.4 122.1]
 speed pct [ 6.55 15.82]
  unit 1052 n OF 546 gap 94 laser 134 after last epoch 0 rate OF 0.303
  unit 1057 n OF 22806 gap 2533 laser 2729 after last epoch 0 rate OF 12.67
  unit 4016 n OF 1885 gap 129 laser 323 after last epoch 0 rate OF 1.047
 lfp ts 570500 neg jumps 4 resets at [449999 480249 510249 540249] [0.    0.004 0.008] [120.988 120.992 120.996] electrodes [ 0  4  8 12]
===== sub-58313/sub-58313_ses-20170321T173346_behavior+ecephys.nwb Day 18 after rabies injection, session 2
 first events [(np.uint64(0), np.float64(2054.0)), (np.uint64(1), np.float64(2055.52731)), (np.uint64(0), np.float64(2055.62637)), (np.uint64(1), np.float64(2055.62744)), (np.uint64(0), np.float64(2055.7265)), (np.uint64(1), np.float64(2055.72756))] order alternates True
 dur ms quantiles [1.000000e+00 1.000000e+00 1.062000e+00 1.062000e+00 1.527312e+03] n>2ms 1
 ipi quantiles [0.1     0.10006 0.10012 2.10175 2.10175]
  epoch 2054.0 2175.0 n on 276
 tracking end 1801.0 x pct [-1.9 90.1] y pct [ 61.  153.1]
 speed pct [10.72 23.77]
  unit 4050 n OF 3047 gap 32 laser 51 after last epoch 23 rate OF 1.692
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/lat.py <<'EOF'
import requests, h5py, pynwb, numpy as np, fsspec, io, warnings
warnings.filterwarnings('ignore')
KG="a1f4563e-2c7f-4412-a83e-730e70875b30"
v="0.220506.1516"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/000230/versions/{v}/assets/?page_size=100").json()
def latfid(st,pulses,w=0.010):
    idx=np.searchsorted(st,pulses)
    nxt=np.where(idx<len(st), st[np.minimum(idx,len(st)-1)], np.inf)-pulses
    hit=nxt<=w
    return nxt[hit].mean()*1000 if hit.any() else np.nan, 100*hit.mean(), hit.sum(), len(pulses)
for a in sorted(r['results'],key=lambda a:a['path']):
    with fsspec.open(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG}/000230/{a['path']}","rb") as fh: b=fh.read()
    nwb=pynwb.NWBHDF5IO(file=h5py.File(io.BytesIO(b),'r'),load_namespaces=True).read()
    print('=====', nwb.session_description.split('\n')[0])
    te=nwb.acquisition['task_events']; d=te.data[:]; t=te.timestamps[:]
    on=t[d==0]; off=t[d==1]; dur=off-on
    ep=nwb.epochs.to_dataframe()
    gaps=np.diff(on); 
    trains=np.split(np.arange(len(on)), np.where(gaps>0.5)[0]+1); print(' train sizes', [len(x) for x in trains][:12], 'gap values', np.unique(np.round(gaps[gaps>0.15],3)))
    good=dur<0.002
    for uid in range(len(nwb.units)):
        st=nwb.units.get_unit_spike_times(uid); u=nwb.units.id[uid]
        for k,(_,e) in enumerate(ep.iterrows()):
            m=(on>=e.start_time)&(on<=e.stop_time)
            out=[]
            for lab,pl in [('on all',on[m]),('on good',on[m&good]),('off good',off[m&good])]:
                L,F,h,n=latfid(st,pl); out.append(f"{lab}: L={L:.2f} F={F:.2f} ({h}/{n})")
            print('  unit',u,'epoch',k,' | '.join(out))
EOF
. $TMPDIR/venv/bin/activate; python $TMPDIR/lat.py 2>&1
```

```
===== Day 17 after rabies injection, session 1
 train sizes [1, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] gap values [ 0.909  1.623  2.102 20.588]
  unit 1052 epoch 0 on all: L=2.65 F=11.59 (32/276) | on good: L=2.65 F=11.64 (32/275) | off good: L=1.67 F=11.27 (31/275)
  unit 1052 epoch 1 on all: L=2.11 F=13.41 (37/276) | on good: L=2.11 F=13.45 (37/275) | off good: L=1.10 F=13.09 (36/275)
  unit 1057 epoch 0 on all: L=4.65 F=29.35 (81/276) | on good: L=4.65 F=29.45 (81/275) | off good: L=3.74 F=28.36 (78/275)
  unit 1057 epoch 1 on all: L=3.90 F=35.51 (98/276) | on good: L=3.90 F=35.64 (98/275) | off good: L=3.00 F=35.27 (97/275)
  unit 4016 epoch 0 on all: L=5.16 F=1.81 (5/276) | on good: L=5.16 F=1.82 (5/275) | off good: L=5.39 F=1.45 (4/275)
  unit 4016 epoch 1 on all: L=2.27 F=0.36 (1/276) | on good: L=2.27 F=0.36 (1/275) | off good: L=1.21 F=0.36 (1/275)
===== Day 18 after rabies injection, session 2
 train sizes [1, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] gap values [1.626 2.102]
  unit 4050 epoch 0 on all: L=nan F=0.00 (0/276) | on good: L=nan F=0.00 (0/275) | off good: L=nan F=0.00 (0/275)
===== Day 19 after rabies injection, session 1
 train sizes [1, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] gap values [1.972 2.102]
  unit 1050 epoch 0 on all: L=1.00 F=0.36 (1/276) | on good: L=1.00 F=0.36 (1/275) | off good: L=nan F=0.00 (0/275)
  unit 1089 epoch 0 on all: L=2.75 F=40.58 (112/276) | on good: L=2.75 F=40.73 (112/275) | off good: L=1.70 F=40.73 (112/275)
===== Day 14 after rabies injection, session 1
 train sizes [1, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] gap values [0.73  2.102]
  unit 3043 epoch 0 on all: L=2.83 F=27.54 (76/276) | on good: L=2.83 F=27.64 (76/275) | off good: L=1.81 F=27.27 (75/275)
===== Day 14 after rabies injection, session 2
 train sizes [1, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6] gap values [1.789 2.102]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat entries/fouke-2025/omr.py | head -40; python3 tools/entry.py --help 2>&1 | head -20
```

```
Thu Dec 17 01:31:44 UTC 2026
"""Loading and measures for the freely swimming optomotor data of dandiset 001453.

Fouke, He, Loring & Naumann (2025), Current Biology, doi:10.1016/j.cub.2025.04.027.

Each NWB file holds one fish: x and y position (pixels), heading (`f0_theta`, radians), its
change per frame (`f0_vtheta`; the file says radians/s, the data show radians per frame),
velocity estimates, and per frame the stimulus code and trial number (`stim_index`). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- Trial processing follows the paper's analysis notebook, Fig1-S1.ipynb, in
  https://gitlab.oit.duke.edu/ean26/danionella_omr_neuralcircuits2025 at commit
  33a5c297ff4ab6ff49f6bdd96139e9fdd867025c (the Methods give none of these): Savitzky-Golay
  smoothing of positions (21 frames, order 2); rejection of trials whose absolute cumulative
  heading change exceeds 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or
  whose mean speed exceeds 100 mm/s; measures from 3 s to 35 s after the first tracked frame;
  10 pixels per mm (the code divides pixels per second by 10 to give mm/s); per fish the median
  over trials. The 3 s stationary phase and the 32 s of motion are in the Methods.
[... 41 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/jacobsen-2022/optotag.py",
 "content": "\"\"\"Loading and measures for the optogenetic tagging recordings of Jacobsen et al. (2022).\n\nJacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), \"All-viral tracing of\nmonosynaptic inputs to single birthdate-defined neurons in the intact brain\", Cell Reports\nMethods 2, 100221, doi:10.1016/j.crmeth.2022.100221.\n\nThe recordings are in two deposits: dandiset 000230, version 0.220506.1516 (the version the\npaper cites), and EBRAINS dataset PH62-JRD, version v1, whose file list repeats the dandiset's\nnine NWB files. `load_session` streams a file from DANDI (remfile and h5py) and reads the same\nfile from the EBRAINS data proxy into memory (fsspec), and returns the SHA-256 of the EBRAINS\nbytes so that the notebook can compare it with the digest DANDI records. Nothing is written to\ndisk.\n\nEach file holds one session: an open-field part (tracking at 50 Hz, position in cm, head\ndirection in radians), one or two laser epochs in a holding box (`epochs`), TTL onset and offset\ntimes (`task_events`, codes 0 and 1), and a curated subset of units (\"Only a curated subset of\ntasks and/or units are exported\", the session description says).\n\nWhere the parameters come from:\n\n- Latency and fidelity, with a 10 ms window after the pulse: the claims file's opening comment,\n  from the STAR Methods, \"Analysis of electrophysiology data\". The pulse time is the TTL onset\n  (claims file, reading a) or offset (reading b).\n- Which TTL events are light pulses: the STAR Methods, \"In vivo electrophysiology\", say the\n  laser delivered \"1 ms light pulses at 10 Hz\". `pulses` keeps the onset and offset pairs whose\n  duration is within 0.5 to 2 ms. In every file the first event of a laser epoch falls on the\n  epoch's start time and lasts 45 ms to 1.9 s; it is left out by this rule.\n- Responsiveness (R-a): latency within 2 to 4 ms (widened to 1.8 to 4.4 ms where a claim says\n  so) and fidelity of at least 11.64%, as printed: claims file, opening comment.\n- Open-field rate: spikes over the duration of the open-field part, claims file. The open-field\n  part is taken as the tracked period, from 0 s to the end of the position series; the files\n  do not mark it in `epochs`, which hold only the laser epochs.\n- Rate maps: 2.5 cm bins (Rowland et al. 2018, eLife 7, e36664, Methods, \"Gridness score\":\n  \"steps of 1 bin (2.5 cm)\"); Gaussian smoothing of spike and time maps with sigma 2 bins and a\n  speed filter of 5 cm/s, from the code Rowland et al. (2018) link\n  (github.com/davidcrowland/archdata at commit 945226315bafe6ce68fcbd4c75a589fba0a8eca1,\n  analysis_helpers/spatial_maps.py `ratemap` and parameters/params_davidcr). The Jacobsen\n  STAR Methods say the analysis was done \"with custom Python code ... as reported in Rowland et\n  al. (2018)\".\n- Grid score: Rowland et al. (2018), Methods, \"Gridness score\": expanding circular samples of\n  the autocorrelogram from 10 cm beyond the central peak's radius to 90 cm, in 1-bin steps; the\n  central peak's radius is the first local minimum of the radial profile or the first radius\n  where the correlation falls under 0.2; score is min(r60, r120) - max(r30, r90, r150),\n  maximised over the samples. The autocorrelogram is the Pearson correlation of the rate map\n  with itself at each lag over visited bins, needing at least 20 overlapping bins (a standard\n  choice; Sargolini et al. 2006).\n- Head direction tuning and mean vector length: archdata `hd_tuning_curve` and\n  `resultant_vector_length` (180 bins of 2 degrees, spike counts over time, circular Gaussian\n  smoothing with sigma 2 bins); a head direction cell also needs an inter-trial stability (the\n  correlation between the tuning curves of the first and second half) above 0.6 (Rowland et\n  al. 2018, Methods, \"Mean vector length\").\n- Border score: Solstad et al. (2008) as Rowland et al. (2018) describe it (\"Border score\"):\n  fields are contiguous bins above 20% of the peak rate covering at least 200 cm2; CM is the\n  largest fraction of one wall touched by a single field, DM the rate-weighted mean distance of\n  field bins to the nearest wall, normalised by half the arena's width;\n  b = (CM - DM) / (CM + DM). The normalisation of DM is Solstad's; Rowland's text does not\n  give it.\n- Shuffling: Rowland et al. (2018), Methods, \"Shuffling\": 200 shifts of the spike train along\n  the path, wrapped at the end, and the 95th percentile of the shuffled scores as threshold.\n  The text says the shift is \"a random interval between +/- 20 s\". Reading (a) takes this\n  literally (uniform in -20 to 20 s); reading (b) is the Moser lab's usual shift of at least\n  20 s (uniform in 20 s to the session length minus 20 s). Both are run.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport re\n\nimport fsspec\nimport h5py\nimport numpy as np\nimport pynwb\nimport remfile\nimport requests\nfrom scipy import ndimage\n\nDANDISET = \"000230\"\nVERSION = \"0.220506.1516\"\nEBRAINS_DOI = \"10.25493/PH62-JRD\"\nEBRAINS_VERSION = \"v1\"\nEBRAINS_KG = \"a1f4563e-2c7f-4412-a83e-730e70875b30\"\nAPI = \"https://api.dandiarchive.org/api\"\nPROXY = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{EBRAINS_KG}\"\n\nPULSE_WINDOW = 0.010  # s, STAR Methods\nFIDELITY_FLOOR = 11.64  # percent, claims file (R-a)\nBIN_CM = 2.5\nSIGMA_BINS = 2.0\nSPEED_CUTOFF = 5.0  # cm/s\nTRACKING_HZ = 50.0\nN_SHUFFLES = 200\n\n\ndef list_assets():\n    \"\"\"The dandiset's assets at the pinned version: path, asset id, SHA-256.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=100\"\n    out = []\n    for a in requests.get(url, timeout=60).json()[\"results\"]:\n        md = requests.get(\n            f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{a['asset_id']}/\", timeout=60\n        ).json()\n        s3 = [u for u in md[\"contentUrl\"] if \"s3\" in u][0]\n        out.append({\"path\": a[\"path\"], \"asset_id\": a[\"asset_id\"], \"size\": a[\"size\"],\n                    \"sha256\": md[\"digest\"][\"dandi:sha2-256\"], \"s3\": s3})\n    return sorted(out, key=lambda a: a[\"path\"])\n\n\ndef list_ebrains():\n    \"\"\"The EBRAINS dataset's files as the data proxy lists them.\"\"\"\n    r = requests.get(f\"{PROXY}?limit=500\", timeout=60).json()\n    return [{\"path\": o[\"name\"], \"size\": o[\"bytes\"], \"etag\": o.get(\"hash\")} for o in r[\"objects\"]]\n\n\ndef _read(nwb):\n    desc = nwb.session_description\n    m = re.match(r\"Day (\\d+) after rabies injection, session (\\d+)\", desc)\n    te = nwb.acquisition[\"task_events\"]\n    codes = te.data[:]\n    times = te.timestamps[:]\n    beh = nwb.processing[\"behavior\"]\n    pos = beh[\"position\"][\"animal_position\"]\n    hd = beh[\"direction\"][\"head_direction\"]\n    spd = beh[\"speed\"][\"movement_speed\"]\n    units = []\n    for i in range(len(nwb.units)):\n        uid = int(nwb.units.id[i])\n        units.append({\n            \"id\": uid,\n            \"tetrode\": uid // 1000,\n            \"cell\": uid % 1000,\n            \"electrodes\": list(nwb.units[\"electrodes\"][i].index),\n            \"spike_times\": np.asarray(nwb.units.get_unit_spike_times(i)),\n            \"waveform\": np.asarray(nwb.units[\"waveform_mean\"][i]),\n            \"quality\": nwb.units[\"cluster_quality\"][i],\n        })\n    ep = nwb.epochs.to_dataframe()\n    return {\n        \"subject\": nwb.subject.subject_id,\n        \"description\": desc,\n        \"day\": int(m.group(1)),\n        \"session\": int(m.group(2)),\n        \"start\": nwb.session_start_time,\n        \"event_codes\": codes,\n        \"event_times\": times,\n        \"epochs\": ep[[\"start_time\", \"stop_time\", \"task\", \"task_desc\", \"arena\",\n                      \"arena_dimensions\"]].reset_index(drop=True),\n        \"pos\": pos.data[:] * 1.0,  # cm, as stored (conversion 0.01 to m)\n        \"pos_unit\": (pos.unit, pos.conversion),\n        \"pos_rate\": pos.rate,\n        \"pos_start\": pos.starting_time,\n        \"hd\": hd.data[:][:, 0],\n        \"hd_unit\": hd.unit,\n        \"speed\": spd.data[:] * 1.0,  # cm/s, as stored (conversion 0.01 to m/s)\n        \"units\": units,\n        \"lfp_timestamps\": nwb.processing[\"ecephys\"][\"probe_0 - LFP\"][\"LFP\"].timestamps[:],\n    }\n\n\ndef load_session(asset):\n    \"\"\"Read one session from DANDI (streamed) and from EBRAINS (into memory).\n\n    Returns the session read from DANDI, the session read from EBRAINS, and the SHA-256 of the\n    EBRAINS bytes.\n    \"\"\"\n    with h5py.File(remfile.File(asset[\"s3\"]), \"r\") as f:\n        with pynwb.NWBHDF5IO(file=f, load_namespaces=True) as io_:\n            dandi = _read(io_.read())\n    with fsspec.open(f\"{PROXY}/{DANDISET}/{asset['path']}\", \"rb\") as fh:\n        raw = fh.read()\n    sha = hashlib.sha256(raw).hexdigest()\n    with h5py.File(io.BytesIO(raw), \"r\") as f:\n        with pynwb.NWBHDF5IO(file=f, load_namespaces=True) as io_:\n            ebrains = _read(io_.read())\n    return dandi, ebrains, sha\n\n\ndef same_session(a, b):\n    \"\"\"True when two reads of a session hold the same arrays and unit labels.\"\"\"\n    keys = [\"event_codes\", \"event_times\", \"pos\", \"hd\", \"speed\"]\n    ok = all(np.array_equal(a[k], b[k]) for k in keys)\n    ok &= [u[\"id\"] for u in a[\"units\"]] == [u[\"id\"] for u in b[\"units\"]]\n    ok &= all(np.array_equal(u[\"spike_times\"], v[\"spike_times\"])\n              for u, v in zip(a[\"units\"], b[\"units\"]))\n    return bool(ok)\n\n\ndef tracking_end(s):\n    \"\"\"End of the open-field part: the end of the position series (s).\"\"\"\n    return s[\"pos_start\"] + len(s[\"pos\"]) / s[\"pos_rate\"]\n\n\ndef pulses(s, epoch=None, min_dur=0.0005, max_dur=0.002):\n    \"\"\"TTL onsets and offsets of the 1 ms light pulses, optionally within one laser epoch.\n\n    Returns onsets, offsets and the number of events left out for their duration.\n    \"\"\"\n    c, t = s[\"event_codes\"], s[\"event_times\"]\n    on, off = t[c == 0], t[c == 1]\n    assert len(on) == len(off) and np.all(off >= on)\n    if epoch is not None:\n        e = s[\"epochs\"].iloc[epoch]\n        m = (on >= e.start_time) & (on <= e.stop_time)\n        on, off = on[m], off[m]\n    dur = off - on\n    good = (dur >= min_dur) & (dur <= max_dur)\n    return on[good], off[good], int((~good).sum())\n\n\ndef first_spike_after(st, times, window=PULSE_WINDOW):\n    \"\"\"Delay (s) from each time to the first spike within `window`; NaN when there is none.\"\"\"\n    idx = np.searchsorted(st, times, side=\"left\")\n    nxt = np.full(len(times), np.inf)\n    ok = idx < len(st)\n    nxt[ok] = st[idx[ok]] - times[ok]\n    nxt[nxt > window] = np.nan\n    return nxt\n\n\ndef latency_fidelity(st, times, window=PULSE_WINDOW):\n    \"\"\"Mean latency (ms) over pulses followed by a spike within `window`, and fidelity (%).\"\"\"\n    d = first_spike_after(st, times, window)\n    hit = ~np.isnan(d)\n    lat = float(np.nanmean(d) * 1000) if hit.any() else float(\"nan\")\n    return lat, float(100 * hit.mean()), int(hit.sum()), len(times)\n\n\ndef pre_pulse_fidelity(st, times, window=PULSE_WINDOW):\n    \"\"\"Percent of pulses preceded by a spike in the `window` before them (a baseline).\"\"\"\n    idx = np.searchsorted(st, times, side=\"left\")\n    prev = np.full(len(times), np.inf)\n    ok = idx > 0\n    prev[ok] = times[ok] - st[idx[ok] - 1]\n    return float(100 * np.mean(prev <= window))\n\n\ndef responsive(lat, fid, lo=2.0, hi=4.0, floor=FIDELITY_FLOOR):\n    \"\"\"R-a: latency within lo to hi ms and fidelity at least the floor (as printed, 2 decimals).\"\"\"\n    return bool(np.isfinite(lat) and lo <= lat <= hi and round(fid, 2) >= floor)\n\n\ndef open_field_rate(st, s):\n    \"\"\"Spikes over the open-field duration (Hz).\"\"\"\n    end = tracking_end(s)\n    return float(np.sum((st >= s[\"pos_start\"]) & (st < end)) / (end - s[\"pos_start\"]))\n\n\n# --- spatial measures ------------------------------------------------------------------------\n\ndef open_field(s):\n    \"\"\"Position, head direction, speed and their times over the open-field part.\"\"\"\n    n = len(s[\"pos\"])\n    t = s[\"pos_start\"] + np.arange(n) / s[\"pos_rate\"]\n    return t, s[\"pos\"][:, 0], s[\"pos\"][:, 1], s[\"hd\"], s[\"speed\"]\n\n\ndef spike_samples(st, t):\n    \"\"\"Tracking sample index of each spike inside the tracked period.\"\"\"\n    st = st[(st >= t[0]) & (st < t[-1] + 1 / TRACKING_HZ)]\n    return np.clip(np.round((st - t[0]) * TRACKING_HZ).astype(int), 0, len(t) - 1)\n\n\ndef edges(x, y, bin_cm=BIN_CM):\n    \"\"\"Bin edges spanning the tracked area.\"\"\"\n    def e(v):\n        lo, hi = np.nanmin(v), np.nanmax(v)\n        n = max(int(np.ceil((hi - lo) / bin_cm)), 1)\n        return lo + bin_cm * np.arange(n + 1)\n    return e(x), e(y)\n\n\ndef rate_map(x, y, speed, idx, ex, ey, sigma=SIGMA_BINS, speed_cutoff=SPEED_CUTOFF):\n    \"\"\"Smoothed rate map (Hz) with unvisited bins NaN, as archdata's `ratemap`.\"\"\"\n    keep = speed > speed_cutoff\n    occ, _, _ = np.histogram2d(x[keep], y[keep], bins=[ex, ey])\n    sk = keep[idx]\n    spk, _, _ = np.histogram2d(x[idx][sk], y[idx][sk], bins=[ex, ey])\n    occ_s = ndimage.gaussian_filter(occ / TRACKING_HZ, sigma, mode=\"constant\")\n    spk_s = ndimage.gaussian_filter(spk, sigma, mode=\"constant\")\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        rm = spk_s / occ_s\n    rm[occ == 0] = np.nan\n    return rm\n\n\ndef autocorr(rm, min_overlap=20):\n    \"\"\"Pearson spatial autocorrelogram over visited bins (NaN where the overlap is small).\"\"\"\n    v = np.isfinite(rm).astype(float)\n    r = np.where(np.isfinite(rm), rm, 0.0)\n    from scipy.signal import fftconvolve\n\n    def xc(a, b):\n        return fftconvolve(a, b[::-1, ::-1], mode=\"full\")\n    n = np.round(xc(v, v))\n    sx = xc(r, v)\n    sy = xc(v, r)\n    sxy = xc(r, r)\n    sxx = xc(r * r, v)\n    syy = xc(v, r * r)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        num = n * sxy - sx * sy\n        den = np.sqrt(n * sxx - sx ** 2) * np.sqrt(n * syy - sy ** 2)\n        ac = num / den\n    ac[n < min_overlap] = np.nan\n    return ac\n\n\ndef grid_score(rm, bin_cm=BIN_CM):\n    \"\"\"Gridness score of Rowland et al. (2018), Methods (expanding circular samples).\"\"\"\n    ac = autocorr(rm)\n    cy, cx = (np.array(ac.shape) - 1) / 2\n    yy, xx = np.indices(ac.shape)\n    dist = np.hypot(yy - cy, xx - cx) * bin_cm\n    # radial profile in 1-bin steps\n    rmax = 90.0\n    radii = np.arange(0, rmax + bin_cm, bin_cm)\n    prof = np.array([np.nanmean(ac[(dist >= r) & (dist < r + bin_cm)]) for r in radii])\n    peak = None\n    for i in range(1, len(prof) - 1):\n        if prof[i] < 0.2 or (prof[i] < prof[i - 1] and prof[i] <= prof[i + 1]):\n            peak = radii[i]\n            break\n    if peak is None:\n        return float(\"nan\")\n    rots = {}\n    for ang in (30, 60, 90, 120, 150):\n        rots[ang] = ndimage.rotate(np.nan_to_num(ac, nan=np.nan), ang, reshape=False, order=1,\n                                   mode=\"constant\", cval=np.nan)\n    scores = []\n    for outer in np.arange(peak + 10.0, rmax + 1e-9, bin_cm):\n        ring = (dist > peak) & (dist <= outer)\n        c = {}\n        for ang, rot in rots.items():\n            m = ring & np.isfinite(ac) & np.isfinite(rot)\n            if m.sum() < 20:\n                c[ang] = np.nan\n            else:\n                c[ang] = np.corrcoef(ac[m], rot[m])[0, 1]\n        scores.append(min(c[60], c[120]) - max(c[30], c[90], c[150]))\n    scores = np.array(scores, dtype=float)\n    return float(np.nanmax(scores)) if np.isfinite(scores).any() else float(\"nan\")\n\n\ndef border_score(rm, bin_cm=BIN_CM, frac=0.2, min_area_cm2=200.0):\n    \"\"\"Border score of Solstad et al. (2008), as Rowland et al. (2018) describe it.\"\"\"\n    rate = np.where(np.isfinite(rm), rm, 0.0)\n    peak = rate.max()\n    if peak <= 0:\n        return float(\"nan\")\n    lab, n = ndimage.label(rate > frac * peak)\n    min_bins = min_area_cm2 / bin_cm ** 2\n    nx, ny = rate.shape\n    fields = [lab == k for k in range(1, n + 1) if (lab == k).sum() >= min_bins]\n    if not fields:\n        return float(\"nan\")\n    walls = {\"x0\": lambda f: f[0, :], \"x1\": lambda f: f[-1, :],\n             \"y0\": lambda f: f[:, 0], \"y1\": lambda f: f[:, -1]}\n    cm = max(walls[w](f).mean() for f in fields for w in walls)\n    ix, iy = np.indices(rate.shape)\n    dwall = np.minimum.reduce([ix + 0.5, nx - 0.5 - ix, iy + 0.5, ny - 0.5 - iy])\n    allf = np.any(fields, axis=0)\n    dm = np.sum(rate[allf] * dwall[allf]) / np.sum(rate[allf]) / (min(nx, ny) / 2)\n    return float((cm - dm) / (cm + dm))\n\n\ndef hd_curve(hd, idx, keep=None, nbins=180, sigma=2.0):\n    \"\"\"Head direction tuning curve (Hz), archdata `hd_tuning_curve`: 2-degree bins, smoothed.\"\"\"\n    if keep is None:\n        keep = np.ones(len(hd), bool)\n    edges_ = np.linspace(0, 2 * np.pi, nbins + 1)\n    a = np.mod(hd, 2 * np.pi)\n    occ, _ = np.histogram(a[keep], bins=edges_)\n    spk, _ = np.histogram(a[idx[keep[idx]]], bins=edges_)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        rate = spk / (occ / TRACKING_HZ)\n    rate = np.where(occ > 0, rate, 0.0)\n    if sigma:\n        rate = ndimage.gaussian_filter1d(np.tile(rate, 3), sigma, mode=\"nearest\")[nbins:2 * nbins]\n    centres = (edges_[:-1] + edges_[1:]) / 2\n    return centres, rate\n\n\ndef mvl(centres, rate):\n    \"\"\"Mean vector length of a tuning curve.\"\"\"\n    return float(np.abs(np.sum(rate * np.exp(1j * centres))) / np.sum(rate))\n\n\ndef hd_stability(hd, idx, n):\n    \"\"\"Correlation between the tuning curves of the first and second half of the session.\"\"\"\n    half = n // 2\n    k1 = np.arange(n) < half\n    c, r1 = hd_curve(hd, idx, k1)\n    _, r2 = hd_curve(hd, idx, ~k1)\n    return float(np.corrcoef(r1, r2)[0, 1])\n\n\ndef scores(s, st, shift=0.0):\n    \"\"\"Grid, border and head direction scores of one unit, with its spikes shifted by `shift` s\n    along the path (wrapped at the end of the open-field part).\"\"\"\n    t, x, y, hd, speed = open_field(s)\n    T = len(t) / TRACKING_HZ\n    st = st[(st >= t[0]) & (st < t[0] + T)]\n    if shift:\n        st = t[0] + np.mod(st - t[0] + shift, T)\n        st = np.sort(st)\n    idx = spike_samples(st, t)\n    ex, ey = edges(x, y)\n    rm = rate_map(x, y, speed, idx, ex, ey)\n    c, r = hd_curve(hd, idx)\n    return {\"grid\": grid_score(rm), \"border\": border_score(rm), \"mvl\": mvl(c, r),\n            \"hd_peak\": float(r.max())}\n\n\ndef shuffle_thresholds(s, st, rng, reading=\"a\", n=N_SHUFFLES, q=95):\n    \"\"\"95th percentile of shuffled scores; reading (a) shifts in -20..20 s, (b) in 20..T-20 s.\"\"\"\n    t = open_field(s)[0]\n    T = len(t) / TRACKING_HZ\n    if reading == \"a\":\n        shifts = rng.uniform(-20, 20, n)\n    else:\n        shifts = rng.uniform(20, T - 20, n)\n    sh = [scores(s, st, d) for d in shifts]\n    return {k: float(np.nanpercentile([d[k] for d in sh], q)) for k in (\"grid\", \"border\", \"mvl\")}\n"
}
```

```
File created successfully at: entries/jacobsen-2022/optotag.py (file state is current in your context — no need to Read it back)
```

**Agent**

Testing the helper on two sessions and timing the scores.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && uv pip install -q scikit-image 2>/dev/null; cd entries/jacobsen-2022 && python - <<'EOF' 2>&1 | grep -v Warn
import time, numpy as np, resource, warnings
warnings.filterwarnings('ignore')
import optotag as o
t0=time.time()
A=o.list_assets(); print(len(A), time.time()-t0)
E=o.list_ebrains(); print(E[:2])
for a in [A[2],A[0]]:
    t0=time.time(); d,e,sha=o.load_session(a); print(a['path'], 'load',round(time.time()-t0,1), sha==a['sha256'], o.same_session(d,e))
    for u in d['units']:
        t0=time.time(); sc=o.scores(d,u['spike_times']); dt=time.time()-t0
        t=o.open_field(d)[0]; idx=o.spike_samples(u['spike_times'],t)
        print(' ',u['id'],{k:round(v,3) for k,v in sc.items()}, 'stab', round(o.hd_stability(d['hd'],idx,len(t)),3), 'time',round(dt,3))
    rng=np.random.default_rng(0); t0=time.time(); th=o.shuffle_thresholds(d,d['units'][-1]['spike_times'],rng,n=20); print('20 shuffles',round(time.time()-t0,1), th)
print('maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
EOF
```

```
9 2.295034646987915
[{'path': '000230/sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb', 'size': 26934728, 'etag': 'df9a980e9f435810c732276e28879a7d'}, {'path': '000230/sub-58313/sub-58313_ses-20170321T173346_behavior+ecephys.nwb', 'size': 25503504, 'etag': 'beff4b523437cdfd2554c83cf0830920'}]
sub-58313/sub-58313_ses-20170322T111919_behavior+ecephys.nwb load 15.6 True True
  1050 {'grid': 1.014, 'border': -0.173, 'mvl': 0.073, 'hd_peak': 1.466} stab 0.225 time 1.088
  1089 {'grid': 0.881, 'border': -1.0, 'mvl': 0.04, 'hd_peak': 1.967} stab 0.077 time 0.011
20 shuffles 0.2 {'grid': 0.5037401845283788, 'border': 0.3058545474021128, 'mvl': 0.1161042200358133}
sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb load 12.8 True True
  1052 {'grid': 0.047, 'border': 0.402, 'mvl': 0.075, 'hd_peak': 0.75} stab 0.173 time 0.009
  1057 {'grid': -0.446, 'border': 0.413, 'mvl': 0.063, 'hd_peak': 18.654} stab 0.022 time 0.008
  4016 {'grid': 0.234, 'border': 0.279, 'mvl': 0.912, 'hd_peak': 10.621} stab 0.972 time 0.009
20 shuffles 0.2 {'grid': 0.6911359635477831, 'border': 0.45955402200999673, 'mvl': 0.6299236980131038}
maxrss MB 280.1015625
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, warnings
warnings.filterwarnings('ignore')
import optotag as o
A=o.list_assets()
d,_,_=o.load_session(A[0])
u=[u for u in d['units'] if u['id']==4016][0]
t,x,y,hd,sp=o.open_field(d); idx=o.spike_samples(u['spike_times'],t)
for nb in [180,120,60,36]:
  for sg in [0,1,2,3]:
    for spf in [0,2,5]:
      keep=sp>spf
      c,r=o.hd_curve(hd,idx,keep,nbins=nb,sigma=sg)
      print(nb,sg,spf,'mvl',round(o.mvl(c,r),3),'peak',round(r.max(),2))
# spike-based MVL
a=hd[idx]; print('spike MVL', abs(np.mean(np.exp(1j*a))))
EOF
```

```
180 0 0 mvl 0.914 peak 13.92
180 0 2 mvl 0.911 peak 13.69
180 0 5 mvl 0.918 peak 13.68
180 1 0 mvl 0.913 peak 12.21
180 1 2 mvl 0.911 peak 12.19
180 1 5 mvl 0.918 peak 12.43
180 2 0 mvl 0.912 peak 10.62
180 2 2 mvl 0.909 peak 10.69
180 2 5 mvl 0.916 peak 11.33
180 3 0 mvl 0.909 peak 9.72
180 3 2 mvl 0.906 peak 9.8
180 3 5 mvl 0.913 peak 10.52
120 0 0 mvl 0.915 peak 13.1
120 0 2 mvl 0.913 peak 13.33
120 0 5 mvl 0.92 peak 13.49
120 1 0 mvl 0.914 peak 11.12
120 1 2 mvl 0.912 peak 11.25
120 1 5 mvl 0.918 peak 11.77
120 2 0 mvl 0.91 peak 9.71
120 2 2 mvl 0.908 peak 9.77
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/venv/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import numpy as np, warnings
warnings.filterwarnings('ignore')
import optotag as o
A=o.list_assets()
d,_,_=o.load_session(A[4])
print(d['description'])
st=d['units'][0]['spike_times']; T=o.tracking_end(d)
print('T',T,'n',(st<T).sum(),'rate',(st<T).sum()/T, 'first 1800 s', (st<1800).sum()/1800)
h,_=np.histogram(st,bins=np.arange(0,3700,300)); print('spikes per 300 s', h)
sp=d['speed']; print('speed by 300 s', [round(np.mean(sp[i*15000:(i+1)*15000]),1) for i in range(10)])
p=d['pos']; print('x,y range by 300 s', [ (round(np.ptp(p[i*15000:(i+1)*15000,0]),0), round(np.ptp(p[i*15000:(i+1)*15000,1]),0)) for i in range(10)])
for a in A:
    s,_,_=o.load_session(a) if a is not A[4] else (d,0,0)
    p=s['pos']; print(a['path'][-40:], 'x', np.round(np.percentile(p[:,0],[0.1,99.9]),1), 'y', np.round(np.percentile(p[:,1],[0.1,99.9]),1), 'pts outside 2cm of hull?')
EOF
```

```
Thu Dec 17 01:34:28 UTC 2026
Day 14 after rabies injection, session 2
Note: Only a curated subset of tasks and/or units are exported for this session in this NWB file. For a complete dataset, please reach out to the author(s).
T 2722.0 n 2448 rate 0.899338721528288 first 1800 s 1.0638888888888889
spikes per 300 s [369 377 284 274 333 278  41 214 256 263 243 285]
speed by 300 s [np.float64(14.6), np.float64(14.8), np.float64(14.8), np.float64(14.6), np.float64(15.9), np.float64(13.9), np.float64(13.5), np.float64(13.0), np.float64(13.4), np.float64(5.2)]
x,y range by 300 s [(np.float64(93.0), np.float64(94.0)), (np.float64(93.0), np.float64(94.0)), (np.float64(92.0), np.float64(93.0)), (np.float64(93.0), np.float64(94.0)), (np.float64(93.0), np.float64(94.0)), (np.float64(93.0), np.float64(94.0)), (np.float64(93.0), np.float64(90.0)), (np.float64(93.0), np.float64(93.0)), (np.float64(94.0), np.float64(93.0)), (np.float64(10.0), np.float64(15.0))]
ses-20170320T113440_behavior+ecephys.nwb x [-1. 74.] y [ 48.3 122.3] pts outside 2cm of hull?
ses-20170321T173346_behavior+ecephys.nwb x [-2.3 91. ] y [ 58.8 153.5] pts outside 2cm of hull?
ses-20170322T111919_behavior+ecephys.nwb x [-1.7 91.3] y [ 60.8 153.7] pts outside 2cm of hull?
ses-20170316T095515_behavior+ecephys.nwb x [-0.5 91.5] y [ 61.1 154.7] pts outside 2cm of hull?
ses-20170316T183021_behavior+ecephys.nwb x [-3.  94.3] y [ 64.1 157.5] pts outside 2cm of hull?
ses-20170317T094453_behavior+ecephys.nwb x [-0.7 92.5] y [ 60.2 152.5] pts outside 2cm of hull?
ses-20170317T144531_behavior+ecephys.nwb x [-0.2 92.2] y [ 60.6 153.1] pts outside 2cm of hull?
ses-20170318T135856_behavior+ecephys.nwb x [-2.1 90.6] y [ 59.1 152.9] pts outside 2cm of hull?
ses-20170318T185915_behavior+ecephys.nwb x [ 0.5 93.7] y [ 60.  153.3] pts outside 2cm of hull?
```

**Agent calls Bash**

```bash
cd  grep -n "def check\|sanity\|README\|tag\|header\|seed\|crc32" tools/entry.py | head -60
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
182:def check(entry_dir: Path) -> Report:
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
375:                                    f"to the notebook and the README, and remove it from `findings`")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
389:            shown, tag = f.get("notebook"), f.get("output")
390:            if bool(shown) != bool(tag):
395:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
401:                elif shown in present and tag:
403:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
404:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
467:            tag = outcome.get("output")
468:            if notebook in present and tag:
470:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
471:                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
482:# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
489:    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
490:        report.error(where, "draws random numbers without a seed; take the seed from the claim (docs/protocol.md)")
546:def tagged_outputs(notebook: Path) -> dict[str, str]:
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/entry.py; sed -n 182,480p tools/entry.py | grep -n "error(" | head -60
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
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 215,250p tools/entry.py; sed -n 270,290p tools/entry.py
```

```
name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
[... 37 more lines not kept]
```

**Agent**

Writing the notebook now; outcomes come only from its executed outputs.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Jacobsen et al. (2022) from DANDI:000230 and EBRAINS:PH62-JRD\n\nPaper: Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), \"All-viral tracing of\nmonosynaptic inputs to single birthdate-defined neurons in the intact brain\", Cell Reports\nMethods 2, 100221, [doi:10.1016/j.crmeth.2022.100221](https://doi.org/10.1016/j.crmeth.2022.100221).\n\nDatasets:\n\n- [DANDI:000230](https://dandiarchive.org/dandiset/000230/0.220506.1516), version\n  0.220506.1516. This is the version the paper cites (Key resources table and Data and code\n  availability), and it is also the newest published version; the draft holds the same nine\n  assets. Nine NWB files, streamed with remfile.\n- [EBRAINS:PH62-JRD](https://doi.org/10.25493/PH62-JRD), version v1, the only version, read\n  through the EBRAINS data proxy into memory with fsspec. Its file list repeats the dandiset's\n  nine files under `000230/`.\n\nText the claims file was written from: the version of record (PMC9142754) with its supplement\n(Document S1, Tables S1 and S2), as the claims file's opening comment says. Claims:\n`claims/jacobsen-2022.yaml`. This is a repeat attempt, made blind.\n\nThe datasets hold the optogenetic tagging recordings of Figures 5C, S3 and S4: two mice, nine\nsessions, a curated subset of units. They hold none of the histology (Figures 2 to 4, S1, S2;\nTables S1 and S2) or the two-photon imaging (Figures 6 and 7), and the paper deposits those\nnowhere.\n\n| Claim | Tested here |\n|---|---|\n| fig5c-functional-cell-types | tested |\n| fig5c-responsive-grid-cell | tested |\n| fig5c-example-cells | tested |\n| figs3-stable-input-cell | tested |\n| figs4-nonresponsive-cells | tested |\n| responsive-cells-at-19-days | tested |\n| mec-inputs-from-two-weeks | tested (recording reading) |\n| fig2a-four-or-fewer-starters, fig2a-starter-count-distribution, fig2a-single-starter-rate, no-starter-cells-in-mec | blocked, data_missing (histology) |\n| fig2b-rabies-cells-increase-with-time, fig2b-conclusive-more-than-control, figs2a-spread-increases-with-time, figs2a-conclusive-spread-more-than-control, figs2b-mec-inputs-increase-with-time, fig2b-inconclusive-similar-trend | blocked, data_missing (histology) |\n| controls-no-mec-spread, figs1a-no-expression-without-tva, figs1b-sparse-cre | blocked, data_missing (histology) |\n| fig3-inputs-reflect-starter-identity, fig4a-distant-granule-input, fig4b-granule-inputs-dominate, fig4-subgranular-inputs, fig4c-dg-starter-local-and-mec-inputs, cytotoxicity-after-30-days, population-targeting-mec-labelling | blocked, data_missing (histology) |\n| fig6b-imaged-input-cells, fig7b-dual-labelled-input-cell | blocked, data_missing (two-photon imaging) |\n\nMethods not given by the claims file are taken from the paper's STAR Methods and from Rowland et\nal. (2018), which the STAR Methods cite for the analysis, and from the code Rowland et al. link;\n`optotag.py` says where each parameter comes from.\n\"\"\")\n\ncode(r\"\"\"\nimport time, zlib, resource, warnings\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport optotag as o\n\nwarnings.filterwarnings(\"ignore\", category=UserWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\nprint(\"DANDI\", o.DANDISET, o.VERSION, \"| EBRAINS\", o.EBRAINS_DOI, o.EBRAINS_VERSION)\n\"\"\")\n\nmd(\"\"\"\n## Loading\n\nEvery file is read twice: streamed from DANDI, and read into memory from the EBRAINS data proxy.\nThe analysis uses the DANDI read; the EBRAINS read is compared with it.\n\"\"\")\n\ncode(r\"\"\"\nassets = o.list_assets()\nebrains_files = o.list_ebrains()\nS, SHA_EB, SAME = [], [], []\nfor a in assets:\n    d, e, sha = o.load_session(a)\n    d[\"path\"] = a[\"path\"]\n    S.append(d); SHA_EB.append(sha); SAME.append(o.same_session(d, e))\nprint(f\"{len(assets)} DANDI assets, {len(ebrains_files)} EBRAINS files; loaded in {time.time() - T0:.0f} s\")\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\nCounts by subject, session and unit; units and ranges of every variable used; the two deposits\ncompared.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"EBRAINS files:\")\nfor f in ebrains_files:\n    print(f\"  {f['path']}  {f['size']} bytes\")\nnwb_eb = {f[\"path\"].split(\"000230/\", 1)[1]: f for f in ebrains_files if f[\"path\"].startswith(\"000230/\")}\nprint(\"\\nDANDI asset | same size on EBRAINS | SHA-256 equal | arrays and unit labels equal\")\nfor a, sha, same in zip(assets, SHA_EB, SAME):\n    print(f\"  {a['path']}  {nwb_eb[a['path']]['size'] == a['size']}  {sha == a['sha256']}  {same}\")\nprint(\"EBRAINS NWB files not on DANDI:\", sorted(set(nwb_eb) - {a['path'] for a in assets}))\n\nrows = []\nfor s in S:\n    for u in s[\"units\"]:\n        rows.append(dict(subject=s[\"subject\"], day=s[\"day\"], session=s[\"session\"], start=str(s[\"start\"])[:19],\n                         unit=u[\"id\"], tetrode=u[\"tetrode\"], cell=u[\"cell\"], electrodes=u[\"electrodes\"],\n                         quality=u[\"quality\"], n_spikes=len(u[\"spike_times\"]),\n                         sorted=bool(np.all(np.diff(u[\"spike_times\"]) >= 0)),\n                         waveform_shape=u[\"waveform\"].shape))\nunits = pd.DataFrame(rows)\nprint(\"\\nUnits by session:\")\nprint(units.to_string(index=False))\nprint(\"\\nUnits per subject:\", units.groupby(\"subject\").size().to_dict(),\n      \"| sessions per subject:\", units.drop_duplicates([\"subject\", \"day\", \"session\"]).groupby(\"subject\").size().to_dict())\nprint(\"Tetrode from the id (id // 1000) against the unit's electrode (electrode // 4 + 1):\",\n      all(units.tetrode == units.electrodes.map(lambda e: e[0] // 4 + 1)))\n\nprint(\"\\nPer session: tracking, laser epochs, TTL events\")\nfor s in S:\n    t_end = o.tracking_end(s)\n    p = s[\"pos\"]\n    on_all = s[\"event_times\"][s[\"event_codes\"] == 0]\n    print(f\"{s['subject']} day {s['day']} s{s['session']}: tracking {len(p)} samples at {s['pos_rate']} Hz = {t_end:.0f} s; \"\n          f\"x {np.nanmin(p[:,0]):.1f} to {np.nanmax(p[:,0]):.1f}, y {np.nanmin(p[:,1]):.1f} to {np.nanmax(p[:,1]):.1f} \"\n          f\"({s['pos_unit'][0]}, conversion {s['pos_unit'][1]}), NaN {np.isnan(p).sum()}; \"\n          f\"head direction {s['hd'].min():.3f} to {s['hd'].max():.3f} {s['hd_unit']}; \"\n          f\"speed median {np.median(s['speed']):.1f} cm/s\")\n    for k, e in s[\"epochs\"].iterrows():\n        on, off, dropped = o.pulses(s, k)\n        print(f\"   epoch {k}: {e.task} {e.start_time:.0f} to {e.stop_time:.0f} s, task_desc {e.task_desc!r}, arena {e.arena} \"\n              f\"{list(e.arena_dimensions)}; {len(on)} pulses of 0.5 to 2 ms (duration {1000*np.min(off-on):.2f} to \"\n              f\"{1000*np.max(off-on):.2f} ms), {dropped} other event; pulse interval median {np.median(np.diff(on))*1000:.2f} ms\")\nprint(\"\\nThe open-field part is not an epoch in any file; epochs hold only the laser trials.\")\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nChecks of the description against the data, from the output above:\n\n- The two deposits hold the same nine files: same sizes, same SHA-256, and the same arrays and\n  unit labels when read. They are counted once; every result below holds for both.\n- Two subjects, 58313 (days 17, 18, 19; six units) and 70375 (days 14, 15 and 16, two sessions\n  a day; one unit per session), as Table S2 and Figures 5C, S3 and S4 describe. The session\n  description gives the day after the rabies injection and the session number.\n- Unit ids read as tetrode times 1000 plus cell ID (1089 is T1 C89): the tetrode from the id\n  agrees with the unit's electrode in every unit. The files do not state this. The ids match\n  the cells the figures name (T1 C89, T1 C57, T1 C52, T4 C16, T4 C50, T1 C50).\n- Position is stored in cm (conversion 0.01 to metres), head direction in radians from 0 to 2 pi,\n  tracking at 50 Hz, as the Methods say. Speed is stored in cm/s.\n- The laser pulses last 1.00 to 1.13 ms and come every 100 ms, in trains of six, as the Methods'\n  \"1 ms light pulses at 10 Hz\" says; trains are separated by about 2.1 s, which the Methods do\n  not mention. Each epoch's first onset event is not a pulse (next cell).\n\"\"\")\n\nmd(\"### Clock check: spikes against laser pulses\")\n\ncode(r\"\"\"\n# Spikes and TTL events share a clock if responses follow the pulses and not times shifted off them.\nprint(\"unit | pulses followed by a spike within 10 ms: real pulses | pulse times shifted by +50 ms | preceded by a spike in the 10 ms before\")\nfor s in S:\n    for u in s[\"units\"]:\n        for k in range(len(s[\"epochs\"])):\n            on, off, _ = o.pulses(s, k)\n            st = u[\"spike_times\"]\n            f_real = o.latency_fidelity(st, on)[1]\n            f_shift = o.latency_fidelity(st, on + 0.050)[1]\n            f_pre = o.pre_pulse_fidelity(st, on)\n            print(f\"{s['subject']} day {s['day']} s{s['session']} unit {u['id']} epoch {k}: {f_real:6.2f}%  {f_shift:6.2f}%  {f_pre:6.2f}%\")\n\"\"\")\n\nmd(\"\"\"\nFor the units with a response, the fraction of pulses followed by a spike within 10 ms is many\ntimes the fraction for times 50 ms after the pulses, and than for the 10 ms before the pulses, so\nspikes and laser events are on one clock in each of these sessions. For units without a response\nthis check cannot tell; the spatial tuning below, against shuffled spike trains, ties spikes to\nthe tracking.\n\"\"\")\n\nmd(\"### Findings in the data\")\n\ncode(r\"\"\"\n# Each laser epoch's first onset event falls on the epoch start and is not a 1 ms pulse.\nfor s in S:\n    c, t = s[\"event_codes\"], s[\"event_times\"]\n    for k, e in s[\"epochs\"].iterrows():\n        m = (t >= e.start_time) & (t <= e.stop_time)\n        on, off = t[m & (c == 0)], t[m & (c == 1)]\n        print(f\"{s['subject']} day {s['day']} s{s['session']} epoch {k}: epoch start {e.start_time:.3f} s, first onset {on[0]:.3f} s, \"\n              f\"first event lasts {1000*(off[0]-on[0]):.1f} ms; median of the others {1000*np.median(off[1:]-on[1:]):.2f} ms\")\n\"\"\", tags=[\"finding-first-ttl-event\"])\n\ncode(r\"\"\"\n# The open-field part is not marked; in one session the tracking runs 45 min, and the open-field rate depends on where it ends.\ns = [s for s in S if s[\"subject\"] == \"70375\" and s[\"day\"] == 14 and s[\"session\"] == 2][0]\nst = s[\"units\"][0][\"spike_times\"]\nprint(\"epochs:\", s[\"epochs\"][[\"start_time\", \"stop_time\", \"task\"]].to_dict(\"records\"))\nprint(f\"tracking ends at {o.tracking_end(s):.0f} s (other sessions: {sorted({round(o.tracking_end(x)) for x in S})})\")\nprint(f\"unit {s['units'][0]['id']}: rate over the tracked period {np.sum(st < o.tracking_end(s)) / o.tracking_end(s):.3f} Hz, \"\n      f\"over the first 1800 s {np.sum(st < 1800) / 1800:.3f} Hz; Figure S3B prints 1.06 Hz\")\nprint(\"mean speed by 300 s block (cm/s):\", [round(float(np.mean(s['speed'][i*15000:(i+1)*15000])), 1) for i in range(int(len(s['speed']) // 15000) + 1)])\n\"\"\", tags=[\"finding-open-field-epoch\"])\n\ncode(r\"\"\"\n# Position extent per session: day 17 of mouse 58313 spans about 75 cm, the other sessions about 93 cm.\nfor s in S:\n    p = s[\"pos\"]\n    lo, hi = np.percentile(p, [0.1, 99.9], axis=0)\n    print(f\"{s['subject']} day {s['day']} s{s['session']}: x extent {hi[0]-lo[0]:.1f} cm, y extent {hi[1]-lo[1]:.1f} cm; \"\n          f\"open-field arena in epochs: {'none' if not (s['epochs'].arena != 'holding_box').any() else 'given'}\")\n\"\"\", tags=[\"finding-position-extent\"])\n\ncode(r\"\"\"\n# LFP timestamps restart at 0 several times within each file.\nfor s in S:\n    ts = s[\"lfp_timestamps\"]\n    d = np.diff(ts)\n    print(f\"{s['subject']} day {s['day']} s{s['session']}: {len(ts)} samples at {1/np.median(d):.0f} Hz would span \"\n          f\"{len(ts)*np.median(d):.0f} s; timestamps {ts.min():.3f} to {ts.max():.3f} s; backward jumps at samples {list(np.where(d < 0)[0])}\")\n\"\"\", tags=[\"finding-lfp-timestamps\"])\n\ncode(r\"\"\"\n# Unit ids, electrodes and waveforms: the id encodes tetrode and cell; one electrode and one waveform channel per unit.\nprint(units[[\"subject\", \"day\", \"session\", \"unit\", \"electrodes\", \"waveform_shape\"]].to_string(index=False))\nprint(\"laser epoch descriptions:\", {f\"{s['subject']} day {s['day']} s{s['session']}\": list(s['epochs'].task_desc) for s in S})\n\"\"\", tags=[\"finding-unit-labels\"])\n\ncode(r\"\"\"\n# What the files hold, against what the paper reports.\nprint(\"units per session:\", {f\"{s['subject']} d{s['day']}s{s['session']}\": [u['id'] for u in s['units']] for s in S})\nprint(\"session descriptions say:\", repr(S[0][\"description\"].split(\"\\n\", 1)[1]))\nprint(\"processing modules and acquisition: behavior, ecephys (LFP), task_events; no imaging, no histology, no other units\")\n\"\"\", tags=[\"finding-curated-subset\"])\n\nmd(\"\"\"\n## Latency, fidelity and open-field rate of every unit\n\nLatency and fidelity as the STAR Methods define them (10 ms window), with the pulse time as the\nTTL onset (reading a) or offset (reading b). Pulses are the 1 ms TTL events (STAR Methods, \"In\nvivo electrophysiology\": \"1 ms light pulses at 10 Hz\"). Each laser epoch is computed on its own,\nsince the day 17 session has two, and also pooled. The open-field rate is spikes over the\ntracked period (0 s to the end of the position series); the rate over the first 1800 s is shown\nbeside it, since the Methods describe \"approximately 30 min\" of open field.\n\"\"\")\n\ncode(r\"\"\"\nlrows = []\nfor s in S:\n    for u in s[\"units\"]:\n        st = u[\"spike_times\"]\n        n_ep = len(s[\"epochs\"])\n        for k in list(range(n_ep)) + ([\"pooled\"] if n_ep > 1 else []):\n            if k == \"pooled\":\n                parts = [o.pulses(s, j) for j in range(n_ep)]\n                on = np.concatenate([p[0] for p in parts]); off = np.concatenate([p[1] for p in parts])\n            else:\n                on, off, _ = o.pulses(s, k)\n            for reading, pt in ((\"a onset\", on), (\"b offset\", off)):\n                lat, fid, hit, n = o.latency_fidelity(st, pt)\n                lrows.append(dict(subject=s[\"subject\"], day=s[\"day\"], session=s[\"session\"], unit=u[\"id\"], epoch=k,\n                                  pulse=reading, latency_ms=round(lat, 2), fidelity=round(fid, 2), hits=hit, pulses=n,\n                                  pre_pulse=round(o.pre_pulse_fidelity(st, pt), 2),\n                                  R_a=o.responsive(lat, fid), R_a_wide=o.responsive(lat, fid, 1.8, 4.4),\n                                  rate_tracked=round(o.open_field_rate(st, s), 3),\n                                  rate_1800s=round(np.sum(st < 1800) / 1800, 3)))\nL = pd.DataFrame(lrows)\nprint(L.to_string(index=False))\n\"\"\")\n\n# ---------------------------------------------------------------- claims\nmd(\"\"\"\n## fig5c-functional-cell-types\n\n> In mice with widespread RABV-ChR2-YFP expression, MEC recordings include grid, head direction\n> and border cells, so the network as a whole is not disrupted by the rabies expression.\n\nCriterion: grid, head direction and border cells classified with the scores and thresholds of\nRowland et al. (2018); reproduced when at least one unit of each type is found. Rowland et al.\n(2018), Methods, \"Shuffling\": a cell is of a type when its score exceeds the 95th percentile of\n200 shuffles of its spike train along the path; a head direction cell also needs an inter-trial\nstability above 0.6. The shift of the shuffle is \"a random interval between +/- 20 s\"; reading\n(a) takes this literally (uniform in -20 to 20 s), reading (b) shifts by 20 s to the session\nlength minus 20 s, the usual practice of the Moser lab. Each unit is classified in each of its\nsessions. The seed is the claim's, and the four further seeds are shown.\n\"\"\")\n\ncode(r\"\"\"\nSEED = zlib.crc32(b\"jacobsen-2022/fig5c-functional-cell-types\")\nt1 = time.time()\ncrows = []\nfor s in S:\n    t = o.open_field(s)[0]\n    for u in s[\"units\"]:\n        st = u[\"spike_times\"]\n        sc = o.scores(s, st)\n        idx = o.spike_samples(st, t)\n        stab = o.hd_stability(s[\"hd\"], idx, len(t))\n        row = dict(subject=s[\"subject\"], day=s[\"day\"], session=s[\"session\"], unit=u[\"id\"],\n                   grid=round(sc[\"grid\"], 3), border=round(sc[\"border\"], 3), mvl=round(sc[\"mvl\"], 3),\n                   hd_stability=round(stab, 3))\n        for reading in (\"a\", \"b\"):\n            for j, off in enumerate((0, 1000, 2000, 3000, 4000)):\n                # one generator per unit-session and seed; the claim's seed plus 1 per further generator\n                gi = len(crows)\n                rng = np.random.default_rng(SEED + off + gi)\n                th = o.shuffle_thresholds(s, st, rng, reading=reading)\n                types = []\n                if sc[\"grid\"] > th[\"grid\"]: types.append(\"grid\")\n                if sc[\"mvl\"] > th[\"mvl\"] and stab > 0.6: types.append(\"hd\")\n                if sc[\"border\"] > th[\"border\"]: types.append(\"border\")\n                if j == 0:\n                    row[f\"thr_{reading}\"] = {k: round(v, 3) for k, v in th.items()}\n                    row[f\"types_{reading}\"] = \"+\".join(types) or \"-\"\n                row.setdefault(f\"types_{reading}_by_seed\", []).append(\"+\".join(types) or \"-\")\n        crows.append(row)\nC = pd.DataFrame(crows)\nprint(f\"shuffles done in {time.time() - t1:.0f} s, peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f} MB\")\nprint(C[[\"subject\", \"day\", \"session\", \"unit\", \"grid\", \"border\", \"mvl\", \"hd_stability\", \"thr_a\", \"types_a\", \"thr_b\", \"types_b\"]].to_string(index=False))\n\"\"\", tags=[\"claim:fig5c-functional-cell-types\"])\n\ncode(r\"\"\"\nprint(\"types under each of the five seeds (claim seed, +1000, +2000, +3000, +4000):\")\nprint(C[[\"subject\", \"day\", \"session\", \"unit\", \"types_a_by_seed\", \"types_b_by_seed\"]].to_string(index=False))\nfor reading in (\"a\", \"b\"):\n    for typ in (\"grid\", \"hd\", \"border\"):\n        found = C[C[f\"types_{reading}\"].str.contains(typ)]\n        per_seed = [int(C[f\"types_{reading}_by_seed\"].map(lambda x: typ in x[j]).sum()) for j in range(5)]\n        print(f\"reading ({reading}) {typ}: {len(found)} unit-sessions under the claim seed {list(found.unit)}; per seed {per_seed}\")\n\"\"\", tags=[\"claim:fig5c-functional-cell-types\"])\n\ncode(r\"\"\"\nfig, axes = plt.subplots(2, 6, figsize=(18, 6))\nfor ax, (s, u) in zip(axes.flat, [(s, u) for s in S for u in s[\"units\"]]):\n    t, x, y, hd, sp = o.open_field(s)\n    idx = o.spike_samples(u[\"spike_times\"], t)\n    ex, ey = o.edges(x, y)\n    rm = o.rate_map(x, y, sp, idx, ex, ey)\n    ax.imshow(rm.T, origin=\"lower\", cmap=\"jet\")\n    ax.set_title(f\"{s['subject']} d{s['day']}s{s['session']} {u['id']}\\npeak {np.nanmax(rm):.1f} Hz\", fontsize=8)\n    ax.axis(\"off\")\nplt.tight_layout(); plt.show()\nprint(\"rate maps: colour scale from 0 to each map's peak; every bin is shown\")\n\"\"\", tags=[\"claim:fig5c-functional-cell-types\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** Under reading (b) grid, head direction and border\ncells are each found when at least one unit-session of each type is printed above; under reading\n(a) the thresholds are close to the units' own scores (a shift of a few seconds barely changes a\nspike train), which is why fewer units pass. The example cells named in the figures are T1 C89\nand T1 C50 (grid), T4 C16 (head direction) and T4 C50 (border); their scores are in the table.\n\"\"\")\n\nmd(\"\"\"\n## fig5c-responsive-grid-cell\n\n> Among the cells that responded to laser stimulation with a 2 to 4 ms latency, a sign of direct\n> ChR2 activation and so of a monosynaptic projection to the hippocampus, were grid cells.\n\nCriterion: responsiveness R-a (latency in 1.8 to 4.4 ms, the 2 to 4 ms range widened, and\nfidelity of at least 11.64%), under either pulse-time reading; reproduced when a unit classed as\na grid cell in fig5c-functional-cell-types is responsive. The pre-pulse fraction is shown as a\nvariant and does not decide.\n\"\"\")\n\ncode(r\"\"\"\ngrid_units = set(C[C.types_b.str.contains(\"grid\")].unit) | set(C[C.types_a.str.contains(\"grid\")].unit)\nR = L[L.epoch != \"pooled\"].copy()\nresp = R[R.R_a_wide]\nprint(\"responsive unit-session-epochs (R-a, 1.8 to 4.4 ms):\")\nprint(resp[[\"subject\", \"day\", \"session\", \"unit\", \"epoch\", \"pulse\", \"latency_ms\", \"fidelity\", \"pre_pulse\"]].to_string(index=False))\nprint(\"\\nresponsive units:\", sorted(set(resp.unit)), \"| of\", L.unit.nunique(), \"units\")\nfor reading in (\"a\", \"b\"):\n    g = set(C[C[f\"types_{reading}\"].str.contains(\"grid\")].unit)\n    print(f\"grid units, shuffle reading ({reading}):\", sorted(g), \"| responsive among them, onset:\",\n          sorted(set(resp[resp.pulse == 'a onset'].unit) & g), \"offset:\", sorted(set(resp[resp.pulse == 'b offset'].unit) & g))\nprint(\"types of the responsive units (reading b):\", {u: C[C.unit == u].types_b.tolist() for u in sorted(set(resp.unit))})\n\"\"\", tags=[\"claim:fig5c-responsive-grid-cell\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** The responsive units and their types are printed\nabove; whether a grid cell is among them under each reading decides the claim.\n\"\"\")\n\nmd(\"\"\"\n## fig5c-example-cells\n\n> Three example responsive cells of mouse 58313 had these open-field rates, latencies and\n> fidelities; a grid cell (T1 C89, 19 days) 1.10 Hz, 2.75 ms, 40.73%; a high-rate cell\n> (T1 C57, 17 days) 12.67 Hz, 3.90 ms, 35.64%; a low-rate cell (T1 C52, 17 days) 0.30 Hz,\n> 2.65 ms, 11.64%.\n\nThe dandiset keeps the cell labels (unit id = tetrode times 1000 plus cell), so the units are\nfound by label, not by rate. Day 17 has two laser epochs; each is tried, and so is the pooled\npair, under both pulse-time readings.\n\"\"\")\n\ncode(r\"\"\"\nEXP = {1089: (1.10, 2.75, 40.73), 1057: (12.67, 3.90, 35.64), 1052: (0.30, 2.65, 11.64)}\nTOL = {1089: (0.11, 0.275, 4.07), 1057: (1.27, 0.39, 3.56), 1052: (0.03, 0.265, 1.16)}\nDAY = {1089: 19, 1057: 17, 1052: 17}\nrows = []\nfor uid, (r0, l0, f0) in EXP.items():\n    sub = L[(L.unit == uid) & (L.subject == \"58313\") & (L.day == DAY[uid])]\n    for _, x in sub.iterrows():\n        ok = [abs(x.rate_tracked - r0) <= TOL[uid][0], abs(x.latency_ms - l0) <= TOL[uid][1], abs(x.fidelity - f0) <= TOL[uid][2]]\n        rows.append(dict(unit=uid, day=x.day, epoch=x.epoch, pulse=x.pulse, rate=x.rate_tracked, expected_rate=r0,\n                         latency=x.latency_ms, expected_latency=l0, fidelity=x.fidelity, expected_fidelity=f0,\n                         rate_ok=ok[0], latency_ok=ok[1], fidelity_ok=ok[2], all_ok=all(ok)))\nE = pd.DataFrame(rows)\nprint(E.to_string(index=False))\nbest = E[E.all_ok].groupby(\"unit\").first()\nprint(\"\\nunits with all three values within tolerance under some epoch and pulse reading:\", list(best.index))\nfor pulse in (\"a onset\", \"b offset\"):\n    ok_units = sorted(set(E[(E.pulse == pulse) & E.all_ok].unit))\n    print(f\"pulse reading {pulse}: all three values match for {ok_units}\")\n\"\"\", tags=[\"claim:fig5c-example-cells\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** Under the onset reading the nine printed values are\nmatched to two decimals, T1 C52 by the first laser epoch of day 17 and T1 C57 by the second;\nunder the offset reading the latencies are about 1 ms shorter.\n\"\"\")\n\nmd(\"\"\"\n## figs3-stable-input-cell\n\n> The firing properties of one input cell stayed stable across six sessions on three days (14, 15\n> and 16 days after the rabies injection); it responded to every laser session with a latency of\n> 2.50 to 2.95 ms.\n\nThe dandiset has one unit in each of the six sessions of mouse 70375, each on tetrode 3, with a\ndifferent cluster id per session (3043, 3020, 3017, 3024, 3009, 3031), so no cluster label is kept\nacross sessions. The criterion's fallback, matching waveforms on the four channels, cannot be run:\neach unit has one mean waveform of 50 samples (one channel). With one unit per session there is\nno choice to make; the EBRAINS description says one cell \"was recorded across six consecutive\nopen field sessions\". The single-channel waveforms are compared as support. The open-field rate\nis shown over the tracked period and over the first 1800 s.\n\"\"\")\n\ncode(r\"\"\"\nEXP_S3 = {\"rate\": [0.89, 1.06, 0.28, 1.61, 0.95, 1.84], \"latency\": [2.83, 2.95, 2.77, 2.77, 2.58, 2.50],\n          \"fidelity\": [27.64, 48.00, 68.71, 64.36, 76.73, 81.82]}\ns70 = sorted([s for s in S if s[\"subject\"] == \"70375\"], key=lambda s: (s[\"day\"], s[\"session\"]))\nW = np.array([s[\"units\"][0][\"waveform\"] for s in s70])\nprint(\"cluster ids:\", [s[\"units\"][0][\"id\"] for s in s70], \"| tetrodes:\", [s[\"units\"][0][\"tetrode\"] for s in s70])\nprint(\"waveform correlation between sessions (one channel):\")\nprint(np.round(np.corrcoef(W), 3))\nprint(\"waveform peak-to-trough (stored unit volts):\", [f\"{np.ptp(w):.3g}\" for w in W])\nrows = []\nfor i, s in enumerate(s70):\n    x = L[(L.subject == \"70375\") & (L.day == s[\"day\"]) & (L.session == s[\"session\"])].set_index(\"pulse\")\n    for pulse in (\"a onset\", \"b offset\"):\n        r = x.loc[pulse]\n        rows.append(dict(day=s[\"day\"], session=s[\"session\"], unit=r.unit, pulse=pulse,\n                         rate_tracked=r.rate_tracked, rate_1800s=r.rate_1800s, exp_rate=EXP_S3[\"rate\"][i],\n                         latency=r.latency_ms, exp_latency=EXP_S3[\"latency\"][i],\n                         fidelity=r.fidelity, exp_fidelity=EXP_S3[\"fidelity\"][i], R_a=r.R_a))\nF = pd.DataFrame(rows)\nfor col, exp in ((\"rate_tracked\", \"exp_rate\"), (\"rate_1800s\", \"exp_rate\"), (\"latency\", \"exp_latency\"), (\"fidelity\", \"exp_fidelity\")):\n    F[col + \"_ok\"] = (F[col] - F[exp]).abs() <= 0.1 * F[exp] + 1e-9\nprint(F.to_string(index=False))\nfor pulse in (\"a onset\", \"b offset\"):\n    f = F[F.pulse == pulse]\n    for rate in (\"rate_tracked\", \"rate_1800s\"):\n        n_ok = int(f[rate + \"_ok\"].sum() + f.latency_ok.sum() + f.fidelity_ok.sum())\n        print(f\"pulse {pulse}, rate {rate}: {n_ok} of 18 values within tolerance; latencies {f.latency.min():.2f} to \"\n              f\"{f.latency.max():.2f} ms, all in 1.8 to 4.4: {bool(f.latency.between(1.8, 4.4).all())}; responsive (R-a) in all six: {bool(f.R_a.all())}\")\n\"\"\", tags=[\"claim:figs3-stable-input-cell\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** With the onset reading every latency and fidelity\nmatches; the rates match except day 14 session 2 when the rate is taken over the whole tracked\nperiod, and all six match over the first 1800 s.\n\"\"\")\n\nmd(\"\"\"\n## figs4-nonresponsive-cells\n\n> Some MEC cells recorded in the same area did not respond to laser stimulation, among them a\n> head direction cell (T4 C16, 17 days, head direction score 0.81, mean vector length 0.90, peak\n> rate 9.02 Hz, open-field rate 1.05 Hz), a border cell (T4 C50, 18 days, 1.69 Hz) and a grid\n> cell (T1 C50, 19 days, 0.78 Hz).\n\nThe head direction tuning curve follows the code Rowland et al. (2018) link (180 bins, sigma 2\nbins, no speed filter). Rowland et al. (2018) call the mean vector length the head direction\nscore (\"Mean vector length (head-direction score)\"), but Figure S4 prints two different values,\nso the paper's head direction score is some other measure that neither paper defines. The peak\nrate depends on the binning and smoothing, which the papers' text does not give; a grid of\nchoices is shown.\n\"\"\")\n\ncode(r\"\"\"\nEXP_S4 = {4016: (17, 1.05), 4050: (18, 1.69), 1050: (19, 0.78)}\nfor uid, (day, r0) in EXP_S4.items():\n    x = L[(L.unit == uid) & (L.subject == \"58313\") & (L.day == day)]\n    print(f\"T{uid//1000} C{uid%1000} day {day}: rate {x.rate_tracked.iloc[0]:.3f} Hz (expected {r0} +/- {0.1*r0:.3f}); \"\n          f\"responsive (R-a) in any epoch or reading: {bool(x.R_a.any())}, (1.8 to 4.4 ms): {bool(x.R_a_wide.any())}; \"\n          f\"fidelity {x.fidelity.min():.2f} to {x.fidelity.max():.2f}%; types (b) {C[C.unit == uid].types_b.tolist()}\")\ns17 = [s for s in S if s[\"subject\"] == \"58313\" and s[\"day\"] == 17][0]\nu = [u for u in s17[\"units\"] if u[\"id\"] == 4016][0]\nt, x_, y_, hd, sp = o.open_field(s17)\nidx = o.spike_samples(u[\"spike_times\"], t)\nc, r = o.hd_curve(hd, idx)\nprint(f\"\\nT4 C16, code's tuning curve: mean vector length {o.mvl(c, r):.3f} (expected 0.90 +/- 0.09; also the \"\n      f\"head direction score under Rowland et al., expected 0.81 +/- 0.081), peak {r.max():.2f} Hz (expected 9.02 +/- 0.90), \"\n      f\"stability {o.hd_stability(hd, idx, len(t)):.3f}\")\ngrid = []\nfor nb in (180, 120, 60, 36):\n    for sg in (0, 1, 2, 3):\n        for spf in (0, 5):\n            cc, rr = o.hd_curve(hd, idx, sp > spf, nbins=nb, sigma=sg)\n            grid.append(dict(bins=nb, sigma_bins=sg, speed_min=spf, mvl=round(o.mvl(cc, rr), 3), peak_hz=round(rr.max(), 2)))\nG = pd.DataFrame(grid)\nprint(G.to_string(index=False))\nprint(f\"over these choices: MVL {G.mvl.min():.3f} to {G.mvl.max():.3f} (within 0.81 to 0.99: {int(G.mvl.between(0.81, 0.99).sum())} of {len(G)}); \"\n      f\"within 0.729 to 0.891 (the 0.81 tolerance): {int(G.mvl.between(0.729, 0.891).sum())} of {len(G)}; \"\n      f\"peak {G.peak_hz.min():.2f} to {G.peak_hz.max():.2f} Hz (within 8.12 to 9.92: {int(G.peak_hz.between(8.12, 9.92).sum())} of {len(G)})\")\nprint(f\"MVL of the spikes' head directions, no binning: {np.abs(np.mean(np.exp(1j * hd[idx]))):.3f}\")\nfig, ax = plt.subplots(subplot_kw={\"projection\": \"polar\"}, figsize=(4, 4))\nax.plot(np.append(c, c[0]), np.append(r, r[0])); ax.set_title(\"T4 C16 head direction tuning (Hz)\")\nplt.show()\n\"\"\", tags=[\"claim:figs4-nonresponsive-cells\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** The three units are not responsive and their rates\nand mean vector length match; the head direction score and the peak rate depend on definitions\nthe papers do not give.\n\"\"\")\n\nmd(\"\"\"\n## responsive-cells-at-19-days\n\n> Laser-responsive cells with clear spatial firing patterns could be identified for at least 19\n> days after the rabies injection.\n\nCriterion: a session 19 or more days after the rabies injection holds a unit that is responsive\n(R-a) and classed as a grid, head direction or border cell under Rowland et al. (2018). The\nclassification is that of fig5c-functional-cell-types.\n\"\"\")\n\ncode(r\"\"\"\nlate = L[(L.day >= 19) & (L.epoch != \"pooled\")]\nfor reading in (\"a\", \"b\"):\n    typed = C[(C.day >= 19) & (C[f\"types_{reading}\"] != \"-\")]\n    hits = late[late.R_a & late.unit.isin(typed.unit)]\n    print(f\"shuffle reading ({reading}): typed units at 19 or more days {list(zip(typed.unit, typed[f'types_{reading}']))}; \"\n          f\"responsive (R-a, 2 to 4 ms) among them: {sorted(set(hits.unit))} under pulse readings {sorted(set(hits.pulse))}\")\nprint(late[[\"day\", \"unit\", \"pulse\", \"latency_ms\", \"fidelity\", \"R_a\"]].to_string(index=False))\nprint(\"latest session in the datasets: day\", max(s[\"day\"] for s in S))\n\"\"\", tags=[\"claim:responsive-cells-at-19-days\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** The units at 19 days, their types and their\nresponsiveness are printed above; the datasets hold no session after day 19.\n\"\"\")\n\nmd(\"\"\"\n## mec-inputs-from-two-weeks\n\n> In the optogenetic experiments, input cells could be detected in the MEC from about 2 weeks\n> after the rabies injection.\n\nCriterion (recording reading): the earliest session holding a responsive unit (R-a) is within\n12.6 to 15.4 days after the rabies injection.\n\"\"\")\n\ncode(r\"\"\"\nrr = L[L.R_a & (L.epoch != \"pooled\")]\nfor pulse in (\"a onset\", \"b offset\"):\n    x = rr[rr.pulse == pulse]\n    first = x.sort_values([\"day\", \"session\"]).iloc[0] if len(x) else None\n    print(f\"pulse reading {pulse}: earliest responsive session day {first.day} (subject {first.subject}, unit {first.unit}, \"\n          f\"latency {first.latency_ms} ms, fidelity {first.fidelity}%)\" if first is not None else f\"{pulse}: none\")\nprint(\"days recorded per subject:\", {k: sorted(set(v)) for k, v in L.groupby('subject').day})\n\"\"\", tags=[\"claim:mec-inputs-from-two-weeks\"])\n\nmd(\"\"\"\n**Result: see the summary for the outcome.** The earliest session with a responsive unit is\nprinted above; it is also the earliest session in the datasets, so the data cannot show that\nno input cell was detectable earlier.\n\"\"\")\n\nmd(\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| fig5c-functional-cell-types | see the attempt record |\n| fig5c-responsive-grid-cell | see the attempt record |\n| fig5c-example-cells | see the attempt record |\n| figs3-stable-input-cell | see the attempt record |\n| figs4-nonresponsive-cells | see the attempt record |\n| responsive-cells-at-19-days | see the attempt record |\n| mec-inputs-from-two-weeks | see the attempt record |\n| 20 histology and imaging claims | blocked, data_missing |\n\nHow the analysis differs from the paper's: the cell classification uses the scores of Rowland et\nal. (2018) and the code they link, with the shuffle's shift as an assumption; the light pulses are\nthe 1 ms TTL events; the open-field part is the tracked period.\n\nWhat was found about the datasets is listed in the cells tagged `finding-...` and in the attempt\nrecord.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"notebook ran in {(time.time() - T0)/60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f} MB\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/jacobsen-2022/reproduce_jacobsen_2022.ipynb\")\nprint(\"written\", len(cells))\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('build_nb.py').read()
s=s.replace("""                gi = len(crows)
                rng = np.random.default_rng(SEED + off + gi)""","""                gi = 2 * len(crows) + (reading == "b")
                rng = np.random.default_rng(SEED + off + gi)""")
open('build_nb.py','w').write(s)
EOF
. venv/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1|tail -1; python build_nb.py && cd entries/jacobsen-2022 && time python - <<'EOF'
import nbformat
from nbclient import NotebookClient
nb=nbformat.read('reproduce_jacobsen_2022.ipynb',4)
NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
nbformat.write(nb,'/tmp/claude-1001/exec.ipynb')
EOF
```

```
written 44
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	5m2.725s
user	4m10.531s
sys	0m0.784s
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
import json
nb=json.load(open('exec.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c.get('metadata',{}).get('tags',[])
    out=''.join(''.join(o.get('text','')) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain','')) if o.get('output_type')=='execute_result' else (o.get('ename','')+str(o.get('evalue',''))) if o.get('output_type')=='error' else '' for o in c.get('outputs',[]))
    print('#####',tags); print(out[:6000])
EOF
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/041a3c4b-9857-4ca9-b446-09cda5b5465f/tool-results/bzhw9up5h.txt

Preview (first 2KB):
##### []
DANDI 000230 0.220506.1516 | EBRAINS 10.25493/PH62-JRD v1

##### []
9 DANDI assets, 11 EBRAINS files; loaded in 56 s

##### ['sanity']
EBRAINS files:
  000230/sub-58313/sub-58313_ses-20170320T113440_behavior+ecephys.nwb  26934728 bytes
  000230/sub-58313/sub-58313_ses-20170321T173346_behavior+ecephys.nwb  25503504 bytes
  000230/sub-58313/sub-58313_ses-20170322T111919_behavior+ecephys.nwb  25506304 bytes
  000230/sub-70375/sub-70375_ses-20170316T095515_behavior+ecephys.nwb  27894968 bytes
  000230/sub-70375/sub-70375_ses-20170316T183021_behavior+ecephys.nwb  38361656 bytes
  000230/sub-70375/sub-70375_ses-20170317T094453_behavior+ecephys.nwb  24275752 bytes
  000230/sub-70375/sub-70375_ses-20170317T144531_behavior+ecephys.nwb  24292776 bytes
  000230/sub-70375/sub-70375_ses-20170318T135856_behavior+ecephys.nwb  25485920 bytes
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/041a3c4b-9857-4ca9-b446-09cda5b5465f/tool-results/bzhw9up5h.txt",
 "offset": 38
}
```

```
38	  58313   18        2 2017-03-21 17:33:46  4050        4    50       [12]    Good      3130    True          (50,)
39	  58313   19        1 2017-03-22 11:19:19  1050        1    50        [0]    Good      1426    True          (50,)
40	  58313   19        1 2017-03-22 11:19:19  1089        1    89        [0]    Good      2304    True          (50,)
41	  70375   14        1 2017-03-16 09:55:15  3043        3    43        [8]    Good      2063    True          (50,)
42	  70375   14        2 2017-03-16 18:30:21  3020        3    20        [8]    Good      3347    True          (50,)
43	  70375   15        1 2017-03-17 09:44:53  3017        3    17        [8]    Good       899    True          (50,)
44	  70375   15        2 2017-03-17 14:45:31  3024        3    24        [8]    Good      3289    True          (50,)
45	  70375   16        1 2017-03-18 13:58:56  3009        3     9        [8]    Good      2182    True          (50,)
46	  70375   16        2 2017-03-18 18:59:15  3031        3    31        [8]    Good      4298    True          (50,)
47	
48	Units per subject: {'58313': 6, '70375': 6} | sessions per subject: {'58313': 3, '70375': 6}
49	Tetrode from the id (id // 1000) against the unit's electrode (electrode // 4 + 1): True
50	
51	Per session: tracking, laser epochs, TTL events
52	58313 day 17 s1: tracking 90000 samples at 50.0 Hz = 1800 s; x -1.4 to 74.3, y 48.0 to 122.5 (meters, conversion 0.01), NaN 0; head direction 0.000 to 6.283 radians; speed median 6.5 cm/s
53	   epoch 0: PhotoStim 2245 to 2365 s, task_desc 'N/A', arena holding_box [np.float64(20.0), np.float64(25.0), np.float64(15.0)]; 275 pulses of 0.5 to 2 ms (duration 1.00 to 1.13 ms), 1 other event; pulse interval median 100.12 ms
54	   epoch 1: PhotoStim 2384 to 2505 s, task_desc 'N/A', arena holding_box [np.float64(20.0), np.float64(25.0), np.float64(15.0)]; 275 pulses of 0.5 to 2 ms (duration 1.00 to 1.06 ms), 1 other event; pulse interval median 100.12 ms
55	58313 day 18 s2: tracking 90050
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python3 - <<'EOF'
s=open('build_nb.py').read()
s=s.replace("""                row.setdefault(f"types_{reading}_by_seed", []).append("+".join(types) or "-")""","""                row.setdefault(f"types_{reading}_by_seed", []).append("+".join(types) or "-")
                row.setdefault(f"thr_{reading}_by_seed", []).append(th)""")
s=s.replace("""        print(f"reading ({reading}) {typ}: {len(found)} unit-sessions under the claim seed {list(found.unit)}; per seed {per_seed}")
""","""        print(f"reading ({reading}) {typ}: {len(found)} unit-sessions under the claim seed {list(found.unit)}; per seed {per_seed}")
print("\\nthreshold range over the five seeds, against the unit's score:")
for uid, key in ((1050, "grid"), (1089, "grid"), (4016, "mvl"), (3024, "mvl"), (4050, "border")):
    r = C[C.unit == uid].iloc[0]
    for reading in ("a", "b"):
        th = [t[key] for t in r[f"thr_{reading}_by_seed"]]
        print(f"  unit {uid} {key}: score {r[key if key != 'mvl' else 'mvl']:.3f}; reading ({reading}) threshold {min(th):.3f} to {max(th):.3f}")
""")
open('build_nb.py','w').write(s)
EOF
grep -n "thr_.*_by_seed" build_nb.py | head
```

```
Thu Dec 17 01:44:44 UTC 2026
326:                row.setdefault(f"thr_{reading}_by_seed", []).append(th)
345:        th = [t[key] for t in r[f"thr_{reading}_by_seed"]]
Shell cwd was reset to
```

**Agent**

Now writing the conclusion cells and the summary.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('build_nb.py').read()
import re
def rep(old_start, new):
    global s
    i=s.index(old_start); j=s.index('""")', i)
    s=s[:i]+new.strip('\n')+'\n'+s[j:]
rep("**Result: see the summary for the outcome.** Under reading (b)", """
**Result: reproduced, resting on the shuffle reading.** Under reading (b) (shifts of at least
20 s) there are grid cells (T1 C50, score 1.014, and T1 C89, 0.881, at day 19), head direction
cells (T4 C16, mean vector length 0.912, stability 0.972, and the 70375 unit at day 15 session 2,
0.123 with stability 0.675) and a border cell (T4 C50, border score 0.482 against a threshold of
0.223), the same under all five seeds. Under reading (a) (shifts within plus or minus 20 s)
there are grid and head direction cells but no border cell (T4 C50 0.482 against 0.495), because
a shift of a few seconds leaves the spike train almost unchanged and the shuffled scores come
close to the unit's own. Reading (b) is adopted. The datasets hold only seven curated cells, so
this shows that the three types are among them, not how common they are.
""")
rep("**Result: see the summary for the outcome.** The responsive units and their types", """
**Result: reproduced.** Nine of the twelve units are responsive (R-a) under the onset reading;
among them T1 C89 (day 19, latency 2.75 ms, fidelity 40.73%) is a grid cell under both shuffle
readings. Under the offset reading its latency is 1.70 ms and it is not responsive. Its
fraction of pulses preceded by a spike in the 10 ms before is 0.00%.
""")
rep("**Result: see the summary for the outcome.** Under the onset reading the nine", """
**Result: reproduced.** Under the onset reading all nine printed values are matched: T1 C89
1.098 Hz, 2.75 ms, 40.73%; T1 C57 12.670 Hz, 3.90 ms, 35.64% (second laser epoch of day 17);
T1 C52 0.303 Hz, 2.65 ms, 11.64% (first laser epoch). Under the offset reading no cell matches
all three, its latencies being about 1 ms shorter. The units were found by their labels, not by
rate.
""")
rep("**Result: see the summary for the outcome.** With the onset reading every latency", """
**Result: partially reproduced, resting on the reading of the open-field duration.** The unit is
found in all six sessions (one unit per session, tetrode 3, waveform correlations 0.918 to 0.998)
and is responsive in each under the onset reading, with latencies of 2.50 to 3.05 ms and all six
latencies and fidelities within tolerance. With the rate over the tracked period, 17 of the 18
values match; day 14 session 2 is 0.899 Hz against 1.06. Over the first 1800 s that rate is
1.064 Hz, and all 18 match. Under the offset reading the latencies are 1.44 to 1.99 ms.
""")
rep("**Result: see the summary for the outcome.** The three units are not responsive", """
**Result: partially reproduced.** The three units are not responsive (fidelity at most 1.82%),
and their rates match (1.047, 1.692 and 0.776 Hz), as does the mean vector length of T4 C16
(0.912). The head direction score, taken as the mean vector length as Rowland et al. (2018) name
it, is 0.912 against 0.81 +/- 0.081, and the peak of the tuning curve with the code's 2-degree
bins and 2-bin smoothing is 10.62 Hz against 9.02 +/- 0.90. Over 32 binning and smoothing choices
the peak ranges from 4.58 to 13.92 Hz (8 choices within tolerance), and no choice gives a mean
vector length within both 0.729 to 0.891 and 0.81 to 0.99 together with a peak within tolerance.
""")
rep("**Result: see the summary for the outcome.** The units at 19 days", """
**Result: reproduced.** At day 19, T1 C89 is responsive (onset reading, 2.75 ms, 40.73%) and a
grid cell under both shuffle readings. Day 19 is the last session in the datasets.
""")
rep("**Result: see the summary for the outcome.** The earliest session with a responsive unit", """
**Result: reproduced, resting on the pulse-time reading.** Under the onset reading the earliest
session with a responsive unit is day 14 (mouse 70375, 2.83 ms, 27.64%), within 12.6 to 15.4
days. Under the offset reading the day 14 latency is 1.81 ms and fails R-a's 2 to 4 ms, and the
earliest is day 17. Day 14 is also the earliest session in the datasets, so they cannot show
that no input cell was detectable before.
""")
i=s.index('md("""\n## Summary'); j=s.index('""")',i)
s=s[:i]+'''md("""
## Summary

| Claim | Outcome |
|---|---|
| fig5c-functional-cell-types | reproduced (assumed: shuffle shift of at least 20 s) |
| fig5c-responsive-grid-cell | reproduced |
| fig5c-example-cells | reproduced |
| figs3-stable-input-cell | partially reproduced (assumed: open-field rate over the tracked period) |
| figs4-nonresponsive-cells | partially reproduced |
| responsive-cells-at-19-days | reproduced |
| mec-inputs-from-two-weeks | reproduced (assumed: pulse time is the TTL onset) |
| 20 histology and imaging claims | blocked, data_missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's: cell classes use the scores of Rowland et al. (2018)
and the code they link, with the shuffle's shift taken as at least 20 s; the light pulses are the
1 ms TTL events, which leaves out the first event of each laser epoch; the open-field part is the
tracked period; the day 17 laser epochs are taken one at a time; the 70375 unit is taken as one
cell because each session holds one unit.

What was found about the datasets (cells tagged `finding-...`): DANDI:000230 and EBRAINS:PH62-JRD
hold the same nine files; they hold a curated subset of seven cells and none of the histology or
imaging; no file marks the open-field part, and in one session the tracking runs 45 min; the day
17 positions span about 75 cm against about 93 cm elsewhere; the LFP timestamps restart at zero
within every file; the first TTL event of each laser epoch is not a light pulse; unit ids encode
tetrode and cell without saying so, and the day 17 laser epochs carry no description.
'''+s[j:]
open('build_nb.py','w').write(s)
EOF
grep -n "see the summary" build_nb.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('build_nb.py').read()
old='''print(f"MVL of the spikes' head directions, no binning:'''
new='''both = G.mvl.between(0.81, 0.891) & G.peak_hz.between(8.12, 9.92)
print(f"choices with the MVL inside both tolerances (0.81 to 0.891) and the peak within tolerance: {int(both.sum())} of {len(G)}")
print(f"MVL of the spikes' head directions, no binning:'''
assert old in s
s=s.replace(old,new)
open('build_nb.py','w').write(s)
EOF
. venv/bin/activate && python build_nb.py
cd entries/jacobsen-2022
cat > requirements.in <<'EOF'
aiohttp
fsspec
h5py
matplotlib
numpy
pandas
pynwb
remfile
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: jacobsen-2022
type: reproduction
title: Optogenetic tagging of rabies-traced MEC input cells (Jacobsen et al. 2022)
description: Tests the findings of Jacobsen et al. (2022) on DANDI 000230 and EBRAINS PH62-JRD, which
  hold the same nine NWB files of tetrode recordings from two mice, an open-field part and laser
  stimulation trials, with seven curated cells. It tests the latency, fidelity and open-field rate of
  the cells shown in Figures 5C, S3 and S4, and classifies them as grid, head direction and border
  cells. The histology and two-photon imaging of the paper are in neither dataset.
license: Apache-2.0
notebooks:
- path: reproduce_jacobsen_2022.ipynb
  title: Reproducing Jacobsen et al. (2022) from DANDI 000230 and EBRAINS PH62-JRD
  runtime_minutes: 6
helpers:
- optotag.py
related:
- id: dandi:000230/0.220506.1516
  relation: uses_data
- id: ebrains:PH62-JRD/v1
  relation: uses_data
- id: doi:10.1016/j.crmeth.2022.100221
  relation: reproduces
EOF
cd  && python tools/entry.py lock entries/jacobsen-2022 2>&1 | tail -5
```

```
written 44
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

**Agent calls Bash**

```bash
ls .venv 2>/dev/null | head -2; which python python3; uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py lock entries/jacobsen-2022 2>&1 | tail -5
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
wrote jacobsen-2022/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Lock done. Writing the README and the attempt record, then running the check and the full run.

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(list(s['properties'].keys()))
d=s.get('\$defs',s.get('definitions',{}))
for k in d: print(k, list(d[k].get('properties',{}).keys()))
" ; grep -n '"enum"' -A3 schemas/attempt.schema.json | head -60
```

```
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
66:            "enum": [
67-              "primary",
68-              "reuses"
69-            ]
--
157:          "enum": [
158-            "agent",
159-            "person"
160-          ]
--
253:            "enum": [
254-              "reproduced",
255-              "partially_reproduced",
256-              "not_reproduced",
--
263:            "enum": [
264-              "data_missing",
265-              "metadata_insufficient",
266-              "methods_underspecified",
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 350,375p tools/entry.py; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']; print(json.dumps(f,indent=0)[:2500])"
```

```
report.error(where, f"`provenance: author_notes` names {issue}, which is not a note in "
                                        f"papers/author-notes/{key}.yaml")
            if there and not named:
                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
                                    "attempt was made; list those it used under `provenance: author_notes`")
        for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
                                    f"(`datasets:`, from {', '.join(used)})")
            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
            # the attempt record). Earlier attempts were not asked.
            if version and int(version[1]) >= 18 and about == "data" and not f.get("severity"):
                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
                                    f"or none, as docs/protocol.md defines them)")
            for d in f.get("datasets") or []:
                if str(d) not in used:
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "used = \|used=" tools/entry.py | head; sed -n 320,335p tools/entry.py
```

```
220:    used = [r["id"].split(":", 1)[1].partition("/")
332:        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
        # Without this, main fails its own check from the checkpoint until that attempt merges, as it did for
        # kim-2022 on 2026-11-10, and every other attempt's pull request fails with it.
        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
        for claim in sorted(known - set(recorded)):
            if not reread:
                report.error(where, f"claim {claim!r} has no outcome; give every claim one, blocked included")
        for claim in sorted({c for c in recorded if recorded.count(c) > 1}):
            report.error(where, f"claim {claim!r} has more than one outcome")
        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
        # names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
```

**Agent calls Write**

```json
{
 "file_path": "entries/jacobsen-2022/README.md",
 "content": "# Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022) from DANDI:000230 and EBRAINS:PH62-JRD\n\nTests the findings of [Jacobsen et al. (2022)](https://doi.org/10.1016/j.crmeth.2022.100221) that\ncan be tested on [DANDI:000230](https://dandiarchive.org/dandiset/000230/0.220506.1516) (version\n0.220506.1516, the one the paper cites) and [EBRAINS:PH62-JRD](https://doi.org/10.25493/PH62-JRD)\n(v1). The two deposits hold the same nine NWB files: tetrode recordings from two mice, each\nsession an open-field part followed by laser stimulation, with seven curated cells, the cells of\nFigures 5C, S3 and S4. The histology (Figures 2 to 4, S1, S2) and the two-photon imaging (Figures 6\nand 7) are in neither.\n\n| Claim | Outcome |\n|---|---|\n| Grid, head direction and border cells are among the recorded MEC cells | Reproduced (assumed) |\n| A laser-responsive cell with a 2 to 4 ms latency is a grid cell | Reproduced |\n| Rates, latencies and fidelities of the three example cells of Figure 5C | Reproduced |\n| One input cell stays stable over six sessions (Figure S3B) | Partially reproduced (assumed) |\n| Three spatially tuned cells did not respond to the laser (Figure S4) | Partially reproduced |\n| Responsive cells with spatial firing at 19 days | Reproduced |\n| Input cells detected from about 2 weeks | Reproduced (assumed) |\n| Histology and imaging (20 claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/jacobsen-2022-02.yaml`](../../attempts/jacobsen-2022-02.yaml).\n\nChecks made in the notebook: the DANDI and EBRAINS files have the same SHA-256 and the same\narrays; subjects, days and sessions agree with Table S2 and the figures; unit ids decode to the\ntetrode of their electrode; units of position, head direction and speed; pulse durations and\nrates; spikes and laser pulses on one clock (responses to the pulses, not to shifted times); the\nspatial tuning of the grid, head direction and border cells against shuffled spike trains.\n\n- `reproduce_jacobsen_2022.ipynb`: the analysis. It takes about six minutes, four of them for the\n  shuffles of the cell classification.\n- `optotag.py`: loading the files from both deposits, latency and fidelity, open-field rate, rate\n  maps, grid, border and head direction scores and their shuffles. Its docstring says where each\n  parameter comes from.\n"
}
```

```
File created successfully at: entries/jacobsen-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -n "ebrains" tools/datasets.py | head -5; ls questions | head -3; date -u
```

```
3:    python tools/datasets.py folder DATASET    # the dataset's folder name: 000003, ebrains-<id>
8:ebrains-<id>) or, for DANDI, the bare identifier. A dataset is keyed as "<archive>:<id>". Its
README.md
adams-2017.yaml
aimon-2019.yaml
Thu Dec 17 01:45:52 UTC 2026
```

**Agent**

Now the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/jacobsen-2022-02.yaml",
 "content": "schema_version: 3\nid: jacobsen-2022-02\ndatasets:\n- archive: dandi\n  id: \"000230\"\n  version: 0.220506.1516\n  doi: 10.48324/dandi.000230/0.220506.1516\n  relation: primary\n- archive: ebrains\n  id: PH62-JRD\n  version: v1\n  doi: 10.25493/PH62-JRD\n  relation: primary\npaper: doi:10.1016/j.crmeth.2022.100221\ndate: '2026-12-17'\nentry: jacobsen-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49948827433\ninputs:\n- what: Definitions of the grid score, mean vector length (head direction score), border score, the\n    inter-trial stability of head direction cells and the shuffling criterion, from the Methods of\n    Rowland et al. (2018), which the STAR Methods cite for the analysis.\n  source: doi:10.7554/eLife.36664\n- what: Rate map bins, smoothing and speed filter, and the head direction tuning curve (180 bins,\n    smoothing of 2 bins), from the code Rowland et al. (2018) link, analysis_helpers/spatial_maps.py and\n    parameters/params_davidcr.\n  source: https://github.com/davidcrowland/archdata at commit 945226315bafe6ce68fcbd4c75a589fba0a8eca1\noutcomes:\n- claim: fig5c-functional-cell-types\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:fig5c-functional-cell-types\n  notes: Twelve unit-sessions (six cells of mouse 58313, one cell of mouse 70375 in six sessions) were\n    scored. Under shuffle reading (b) there are grid cells (T1 C50 1.014 and T1 C89 0.881, day 19), head\n    direction cells (T4 C16, mean vector length 0.912, stability 0.972; the 70375 cell on day 15 session\n    2, 0.123 against a threshold of 0.080, stability 0.675) and a border cell (T4 C50, 0.482 against\n    0.223). Under reading (a) the grid and head direction cells pass but no border cell does (T4 C50\n    0.482 against 0.495). The classes are the same under all five seeds for both readings; the threshold\n    ranges over the seeds are printed in the notebook. The datasets hold only seven curated cells,\n    the examples of the figures, so the test shows that the three types are among them, not that\n    the network as a whole is unaffected, which the statement also says and the data cannot test.\n  deviations:\n  - Assumed, the shuffle's shift. Rowland et al. (2018), Methods, \"Shuffling\", shift the spike train\n    \"by a random interval between ± 20 s\". Taken literally (reading a) the shifts include values near\n    zero, which leave the spike train almost unchanged, so the shuffled distribution sits near the\n    cell's own score and cannot serve as chance. Reading (b), shifts of 20 s to the session length minus\n    20 s, is the usual practice of the Moser lab and gives a chance level; it is adopted. The outcome\n    under (a) would be not reproduced (no border cell).\n  - Scores and thresholds from Rowland et al. (2018), Methods (\"Gridness score\", \"Mean vector length\n    (head-direction score)\", \"Border score\", \"Shuffling\"), and rate map and tuning curve parameters\n    (2.5 cm bins from the Methods; smoothing sigma 2 bins and a 5 cm/s speed filter from the archdata\n    code), as the STAR Methods say the analysis followed Rowland et al. (2018). The border score's\n    normalisation of the distance to the wall is Solstad et al. (2008), which Rowland et al. cite.\n  - The autocorrelogram needs at least 20 overlapping bins, a standard choice.\n  - Each session of the 70375 cell is classified on its own.\n- claim: fig5c-responsive-grid-cell\n  outcome: reproduced\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:fig5c-responsive-grid-cell\n  notes: Under the onset reading nine of the twelve units are responsive (R-a, 1.8 to 4.4 ms). T1 C89\n    (day 19, latency 2.75 ms, fidelity 40.73%) is responsive and a grid cell under both shuffle readings.\n    Under the offset reading its latency is 1.70 ms and it is not responsive. As a variant, 0.00% of\n    pulses are preceded by a T1 C89 spike in the 10 ms before, against 40.73% followed by one within\n    10 ms. The responsive units are T1 C52, T1 C57, T1 C89 and the 70375 cell in all six sessions;\n    besides the grid cell, the 70375 cell on day 15 session 2 is classed as a head direction cell\n    under reading (b).\n  deviations:\n  - Pulses are the TTL events of 0.5 to 2 ms, from the STAR Methods (\"1 ms light pulses at 10 Hz\").\n    This leaves out the first event of every laser epoch, which starts at the epoch's start time and\n    lasts 45 ms to 1.9 s; fidelities are over 275 pulses per epoch (278 and 413 in two sessions).\n  - The two laser epochs of day 17 are computed one at a time and pooled.\n- claim: fig5c-example-cells\n  outcome: reproduced\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:fig5c-example-cells\n  measured:\n  - 1.098\n  - 2.75\n  - 40.73\n  - 12.67\n  - 3.90\n  - 35.64\n  - 0.303\n  - 2.65\n  - 11.64\n  notes: The units were found by their labels (unit id 1089 is T1 C89, 1057 T1 C57, 1052 T1 C52), so no\n    rate was used to choose them. Under the onset reading all nine values equal the printed ones to the\n    printed precision. T1 C57 matches with the second laser epoch of day 17 (the first gives 4.65 ms and\n    29.45%; the pooled epochs 4.24 ms and 32.55%, also within tolerance), and T1 C52 with the first (the\n    second gives 2.11 ms and 13.45%). Under the offset reading the latencies are 1.70, 3.00 and 1.67 ms,\n    and no cell matches all three values.\n  deviations:\n  - The claim's \"each of the day's sessions is tried\" is applied to the two laser epochs of the one day\n    17 session, and the paper used a different epoch for each of the two day 17 cells; the files do not\n    say how the epochs differ (both have the description N/A).\n  - Pulses as in fig5c-responsive-grid-cell (1 ms TTL events, STAR Methods).\n- claim: figs3-stable-input-cell\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:figs3-stable-input-cell\n  measured:\n  - 0.885\n  - 0.899\n  - 0.279\n  - 1.613\n  - 0.950\n  - 1.841\n  - 2.83\n  - 3.05\n  - 2.77\n  - 2.77\n  - 2.58\n  - 2.50\n  - 27.64\n  - 46.49\n  - 68.71\n  - 64.36\n  - 76.73\n  - 81.82\n  notes: The cell is found in all six sessions and is responsive in each under the onset reading,\n    with latencies of 2.50 to 3.05 ms. All six latencies and fidelities are within tolerance (day 14\n    session 2, 3.05 ms against 2.95 and 46.49% against 48.00; the other ten values are equal to the\n    printed ones). With the open-field rate over the tracked period, 17 of 18 values match; the day 14\n    session 2 rate is 0.899 Hz against 1.06 +/- 0.106, because that session's tracking runs 2722 s.\n    Over its first 1800 s the rate is 1.064 Hz and all 18 values match. Under the offset reading the\n    latencies are 1.44 to 1.99 ms, and 12 of 18 values match at most.\n  deviations:\n  - Assumed, the open-field duration. The claims file reads the rate as spikes over the session\n    duration, and the files do not mark the open-field part; it is taken as the tracked period (0 s to\n    the end of the position series), which is 1800 to 1801 s in eight sessions and 2722 s in day 14\n    session 2. The STAR Methods say the mouse explored the open field \"for approximately 30 min\"; a\n    30-min reading gives full reproduction. Asked of the paper's authors (findings).\n  - The cell has a different cluster id in each session (3043, 3020, 3017, 3024, 3009, 3031), so no\n    label is kept across sessions, and each unit has a single-channel mean waveform, so the\n    criterion's four-channel waveform match cannot be run. Each session holds one unit, on tetrode\n    3, and the EBRAINS description says one cell \"was recorded across six consecutive open field\n    sessions\"; the six units are taken as that cell. Their single-channel waveforms correlate at 0.918\n    to 0.998.\n  - Pulses as in fig5c-responsive-grid-cell.\n- claim: figs4-nonresponsive-cells\n  outcome: partially_reproduced\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:figs4-nonresponsive-cells\n  measured:\n  - 0.912\n  - 0.912\n  - 10.62\n  - 1.047\n  - 1.692\n  - 0.776\n  notes: T4 C16, T4 C50 and T1 C50 are not responsive under either pulse reading in any epoch (fidelity\n    at most 1.82%), and are classed as head direction, border and grid cells under reading (b). Their\n    open-field rates (1.047, 1.692 and 0.776 Hz) and the mean vector length of T4 C16 (0.912) are within\n    tolerance. The head direction score, read as the mean vector length as Rowland et al. (2018) name it\n    (\"Mean vector length (head-direction score)\"), is 0.912 against 0.81 +/- 0.081. The peak of the\n    tuning curve with the archdata code's 2-degree bins and 2-bin smoothing is 10.62 Hz against 9.02 +/-\n    0.90. Over 32 binning, smoothing and speed filter choices the peak ranges from 4.58 to 13.92 Hz (8\n    within tolerance) and the mean vector length from 0.794 to 0.920; no choice gives a value within both\n    the 0.81 and the 0.90 tolerances together with a peak within tolerance (0 of 32). The mean vector\n    length of the spikes' head directions, without binning, is 0.880. So four of the six values and the\n    absence of a response hold under every reading.\n  deviations:\n  - The paper prints a head direction score (0.81) and a mean vector length (0.90) for T4 C16, while\n    Rowland et al. (2018), whose method the STAR Methods cite for both, define one as the other. The\n    paper's head direction score is not defined; asked of the paper's authors (findings).\n  - The tuning curve follows the archdata code (180 bins, sigma 2 bins, no speed filter); the papers'\n    text gives no bins or smoothing.\n  - Units found by label (T4 C16 is unit 4016, T4 C50 4050, T1 C50 1050).\n- claim: responsive-cells-at-19-days\n  outcome: reproduced\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:responsive-cells-at-19-days\n  notes: At day 19 (mouse 58313), T1 C89 is responsive under the onset reading (2.75 ms, 40.73%) and a\n    grid cell under both shuffle readings; T1 C50, also a grid cell, is not responsive. Under the offset\n    reading T1 C89's latency is 1.70 ms, outside 2 to 4 ms. Day 19 is the last session in the datasets.\n- claim: mec-inputs-from-two-weeks\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: claim:mec-inputs-from-two-weeks\n  measured: 14\n  notes: Under the onset reading the earliest session with a responsive unit is day 14 (mouse 70375,\n    latency 2.83 ms, fidelity 27.64%), within 12.6 to 15.4 days. Under the offset reading the day 14\n    latencies are 1.81 and 1.99 ms, below R-a's 2 ms, and the earliest is day 17 (T1 C57, 3.74 ms).\n    Day 14 is the earliest session in the datasets, so they cannot show whether input cells were\n    detectable earlier. The histology reading of the claim has no deposited data.\n  deviations:\n  - Assumed, the pulse time is the TTL onset (reading a), which the claims file calls the plain reading\n    of the STAR Methods' \"time between a laser pulse ... and the first spike\". It also reproduces the\n    printed latencies of Figures 5C and S3B exactly, which the offset reading does not.\n- claim: fig2a-four-or-fewer-starters\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Starter cell counts come from histology, which is in neither dataset. Both hold the same nine\n    NWB files of tetrode recordings, a licence and a data descriptor (cell sanity and\n    finding-curated-subset), and the paper deposits only the electrophysiology (Data and code\n    availability). Table S1 prints the counts, but no images or cell annotations are public.\n- claim: fig2a-starter-count-distribution\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology; not in either dataset and not deposited elsewhere. See fig2a-four-or-fewer-starters.\n- claim: fig2a-single-starter-rate\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology; not in either dataset. It also depends on fig2a-four-or-fewer-starters, which is\n    blocked.\n- claim: no-starter-cells-in-mec\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of the entorhinal sections; not in either dataset.\n- claim: fig2b-rabies-cells-increase-with-time\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Counts of rabies-positive cells from histology; not in either dataset.\n- claim: fig2b-conclusive-more-than-control\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of single-cell and control animals; not in either dataset.\n- claim: figs2a-spread-increases-with-time\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Section counts from histology; not in either dataset.\n- claim: figs2a-conclusive-spread-more-than-control\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology; not in either dataset.\n- claim: figs2b-mec-inputs-increase-with-time\n  outcome: blocked\n  blocked_by: data_missing\n  notes: MEC cell counts from histology; not in either dataset.\n- claim: fig2b-inconclusive-similar-trend\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology; not in either dataset. It also depends on two blocked claims.\n- claim: controls-no-mec-spread\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of the control animals; not in either dataset.\n- claim: figs1a-no-expression-without-tva\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of mouse 72359; not in either dataset.\n- claim: figs1b-sparse-cre\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of mice 58482 and 58483; not in either dataset.\n- claim: fig3-inputs-reflect-starter-identity\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Input cell types from histology; not in either dataset.\n- claim: fig4a-distant-granule-input\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of animal 60047; not in either dataset.\n- claim: fig4b-granule-inputs-dominate\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of animal 60652; not in either dataset.\n- claim: fig4-subgranular-inputs\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology; not in either dataset.\n- claim: fig4c-dg-starter-local-and-mec-inputs\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of animal 60259; not in either dataset.\n- claim: cytotoxicity-after-30-days\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology images; not in either dataset.\n- claim: population-targeting-mec-labelling\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Histology of mice 58313, 58253, 58695 and 70375; the datasets hold the recordings of 58313 and\n    70375 but none of their histology.\n- claim: fig6b-imaged-input-cells\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Two-photon imaging of mouse 58253; in neither dataset and not deposited elsewhere.\n- claim: fig7b-dual-labelled-input-cell\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Two-photon miniscope imaging of mouse 60388; in neither dataset and not deposited elsewhere.\nfindings:\n- kind: data_missing\n  severity: major\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: The datasets hold only the optogenetic tagging recordings, and of these a curated subset,\n    as each session description says (\"Only a curated subset of tasks and/or units are exported\"); seven\n    cells in nine sessions, the example cells of Figures 5C, S3 and S4. The histology behind Figures 2 to\n    4, S1 and S2 and Tables S1 and S2, and the two-photon imaging of Figures 6 and 7, are in neither and\n    are not deposited elsewhere. Twenty of the 27 claims cannot be tested, and the population of\n    recorded cells behind \"several functional cell types\" is not available.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-curated-subset\n- kind: metadata_insufficient\n  severity: major\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: No file marks the open-field part of the session; the epochs table holds only the laser\n    epochs, and the open field must be inferred from the position series. In eight files the tracking\n    lasts 1800 or 1801 s, but in sub-70375 day 14 session 2 it lasts 2722 s, with the mouse moving\n    throughout. The cell's rate over the tracked period is 0.899 Hz, and over the first 1800 s 1.064\n    Hz, the value Figure S3B prints (1.06). Spikes also occur between the end of the tracking and the\n    laser epochs, and after the last laser epoch, in periods no epoch describes.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-open-field-epoch\n- kind: metadata_insufficient\n  severity: major\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: The positions of sub-58313 day 17 span about 75 by 74 cm, against 92 to 97 cm in each of\n    the other eight sessions, including the same mouse on days 18 and 19. The paper describes a 1 by 1 m\n    open field, and the files give no open-field arena size. Either day 17 was recorded in a smaller\n    arena or its positions are on a different scale; the files cannot tell which.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-position-extent\n- kind: format_error\n  severity: major\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: In every file the LFP timestamps restart at 0 two to four times (backward jumps after\n    sample 449999 or 450249 and later), so they run only from 0 to about 1800 s while the samples at\n    250 Hz span 2041 to 3263 s. The LFP after the first 1800 s cannot be placed on the clock of the\n    spikes and laser events. No claim here uses the LFP.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-lfp-timestamps\n- kind: metadata_insufficient\n  severity: minor\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: The first onset event of every laser epoch falls on the epoch's start time and lasts 45 ms\n    to 1.9 s, while all the others last 1.00 to 1.13 ms; it is not a light pulse, and the files do not\n    say what it is. The paper's fidelities are reproduced only when it is left out (for example 112 of\n    275 pulses for T1 C89, 40.73%, against 40.58% with it).\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-first-ttl-event\n- kind: metadata_insufficient\n  severity: minor\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: Unit ids encode the tetrode and the cell ID of the paper's figures (tetrode times 1000 plus\n    cell, so 1089 is T1 C89), which no field states; each unit is linked to one electrode (the first of\n    its tetrode) and has one mean waveform channel. The two laser epochs of sub-58313 day 17 carry the\n    description N/A, while the other files give the stimulation as 10 Hz, 20 mW; the paper's two day 17\n    example cells use different epochs.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-unit-labels\n- kind: identifier_missing\n  severity: minor\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n  statement: The cell of Figure S3, recorded in six sessions of sub-70375, has a different unit id in\n    each session (3043, 3020, 3017, 3024, 3009, 3031) and nothing in the files links them; only the\n    EBRAINS description says that one cell was recorded across six sessions.\n  notebook: reproduce_jacobsen_2022.ipynb\n  output: finding-unit-labels\n- kind: methods_unavailable\n  statement: The head direction score of Figure S4 is not defined. The STAR Methods say the head\n    direction score and mean vector length were calculated as in Rowland et al. (2018), whose Methods\n    call the mean vector length the head direction score, but Figure S4 prints 0.81 and 0.90 for T4 C16.\n    The mean vector length here is 0.912, and the peak of the tuning curve depends on bins and smoothing\n    (4.58 to 13.92 Hz over 32 choices; 10.62 Hz with the archdata code). Question for the authors, what\n    is the head direction score, and which bins and smoothing give the 9.02 Hz peak?\n- kind: methods_unavailable\n  statement: The shuffle used to classify cells is described by Rowland et al. (2018) as a shift \"by a\n    random interval between ± 20 s\". Taken literally, the T4 C50 border score (0.482) falls below the\n    shuffled 95th percentile (0.495) and no border cell is found; with shifts of at least 20 s (threshold\n    0.223) it is a border cell. Question for the authors, were the spike trains shifted by at least 20 s,\n    and were the cells of Figures 5C and S4 classified by these scores?\n- kind: methods_unavailable\n  statement: The open-field duration is not given beyond \"approximately 30 min\". In sub-70375 day 14\n    session 2 the tracking runs 2722 s; the rate of Figure S3B (1.06 Hz) matches the first 1800 s (1.064\n    Hz) and not the whole tracked period (0.899 Hz). Question for the authors, were open-field rates\n    computed over the first 30 min of each session?\n- kind: methods_unavailable\n  statement: The paper gives no criterion for a responsive cell beyond the 2 to 4 ms latency and\n    \"robust and reliable responses\", and does not say whether latency is measured from the TTL onset or\n    offset. The printed latencies and fidelities are reproduced exactly from the onset, leaving out the\n    first event of each laser epoch. Question for the authors, which fidelity or statistical test made a\n    cell responsive, and is the onset the pulse time?\n"
}
```

```
File created successfully at: attempts/jacobsen-2022-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Two numbers in the record (spikes outside any epoch, and the 40.58% fidelity with the first event included) are not yet printed by the notebook. Adding them before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('build_nb.py').read()
old='''print("mean speed by 300 s block (cm/s):"'''
new='''for x in S:
    t_end, ep = o.tracking_end(x), x["epochs"]
    for u in x["units"]:
        st_ = u["spike_times"]
        print(f"  {x['subject']} day {x['day']} s{x['session']} unit {u['id']}: spikes between tracking end and first laser epoch "
              f"{int(np.sum((st_ >= t_end) & (st_ < ep.start_time.min())))}, after the last laser epoch {int(np.sum(st_ > ep.stop_time.max()))}")
print("mean speed by 300 s block (cm/s):"'''
assert old in s; s=s.replace(old,new,1)
old='''              f"first event lasts {1000*(off[0]-on[0]):.1f} ms; median of the others {1000*np.median(off[1:]-on[1:]):.2f} ms")
'''
new=old+'''s19 = [x for x in S if x["subject"] == "58313" and x["day"] == 19][0]
u89 = [u for u in s19["units"] if u["id"] == 1089][0]
c, t = s19["event_codes"], s19["event_times"]
print("T1 C89 fidelity with every onset event:", o.latency_fidelity(u89["spike_times"], t[c == 0])[1:],
      "| without the first event:", o.latency_fidelity(u89["spike_times"], o.pulses(s19, 0)[0])[1:])
'''
assert old in s; s=s.replace(old,new,1)
open('build_nb.py','w').write(s)
EOF
. venv/bin/activate && python build_nb.py && cd  && date -u && time uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py all entries/jacobsen-2022 2>&1 | tail -30
```

```
written 44
Thu Dec 17 01:47:09 UTC 2026
Installed 11 packages in 5ms
Installed kernelspec registry-jacobsen-2022 in executed/jacobsen-2022/.venv/share/jupyter/kernels/registry-jacobsen-2022
0 error(s)
pass  reproduce_jacobsen_2022.ipynb  (302 s)

real	5m12.036s
user	4m16.670s
sys	0m3.129s
```

**Agent**

The check passed with no errors and the notebook ran in 302 s. Reading the executed copy to confirm the conclusions against the printed numbers.

**Agent calls Bash**

```bash
cd  ls executed/jacobsen-2022; python3 - <<'EOF'
import json
nb=json.load(open('executed/jacobsen-2022/reproduce_jacobsen_2022.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tags=c.get('metadata',{}).get('tags',[])
    if not set(tags)&{'finding-first-ttl-event','finding-open-field-epoch','claim:fig5c-functional-cell-types'}: 
        errs=[o for o in c.get('outputs',[]) if o.get('output_type')=='error']
        if errs: print('ERROR',tags,errs[0]['ename'])
        continue
    out=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o.get('output_type')=='stream')
    print('#####',tags); print(out[-3500:])
EOF
```

```
reproduce_jacobsen_2022.ipynb
result.json
##### ['finding-first-ttl-event']
58313 day 17 s1 epoch 0: epoch start 2245.000 s, first onset 2245.000 s, first event lasts 809.6 ms; median of the others 1.06 ms
58313 day 17 s1 epoch 1: epoch start 2384.000 s, first onset 2384.000 s, first event lasts 1523.6 ms; median of the others 1.06 ms
58313 day 18 s2 epoch 0: epoch start 2054.000 s, first onset 2054.000 s, first event lasts 1527.3 ms; median of the others 1.06 ms
58313 day 19 s1 epoch 0: epoch start 2050.000 s, first onset 2050.000 s, first event lasts 1872.9 ms; median of the others 1.06 ms
70375 day 14 s1 epoch 0: epoch start 2108.000 s, first onset 2108.000 s, first event lasts 631.4 ms; median of the others 1.06 ms
70375 day 14 s2 epoch 0: epoch start 3328.000 s, first onset 3328.000 s, first event lasts 1689.4 ms; median of the others 1.06 ms
70375 day 15 s1 epoch 0: epoch start 1936.000 s, first onset 1936.000 s, first event lasts 44.8 ms; median of the others 1.06 ms
70375 day 15 s2 epoch 0: epoch start 2082.000 s, first onset 2082.000 s, first event lasts 888.0 ms; median of the others 1.06 ms
70375 day 16 s1 epoch 0: epoch start 2238.000 s, first onset 2238.000 s, first event lasts 1414.2 ms; median of the others 1.06 ms
70375 day 16 s2 epoch 0: epoch start 2160.000 s, first onset 2160.000 s, first event lasts 1053.1 ms; median of the others 1.06 ms
T1 C89 fidelity with every onset event: (40.57971014492754, 112, 276) | without the first event: (40.72727272727273, 112, 275)

##### ['finding-open-field-epoch']
epochs: [{'start_time': 3328.0, 'stop_time': 3509.0, 'task': 'PhotoStim'}]
tracking ends at 2722 s (other sessions: [1800, 1801, 2722])
unit 3020: rate over the tracked period 0.899 Hz, over the first 1800 s 1.064 Hz; Figure S3B prints 1.06 Hz
  58313 day 17 s1 unit 1052: spikes between tracking end and first laser epoch 94, after the last laser epoch 0
[... 65 more lines not kept]
```

**Agent**

All conclusions agree with the executed outputs, and the classes are the same under all five seeds. Adding the seed threshold ranges to the record, then running the check and the handover.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/jacobsen-2022-02.yaml",
 "old_string": "    0.482 against 0.495). The classes are the same under all five seeds for both readings; the threshold\n    ranges over the seeds are printed in the notebook.",
 "new_string": "    0.482 against 0.495). The classes are the same under all five seeds for both readings. Over the five\n    seeds the T4 C50 border threshold is 0.223 to 0.283 under (b) and 0.494 to 0.497 under (a); the\n    grid thresholds are 0.539 to 0.654 (T1 C50) and 0.526 to 0.567 (T1 C89) under (b), and the T4 C16\n    mean vector length threshold 0.204 to 0.225."
}
```

```
The file attempts/jacobsen-2022-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py all entries/jacobsen-2022 2>&1 | tail -4; uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py handover entries/jacobsen-2022 2>&1 | tail -5; ls executed/jacobsen-2022/handover; date -u
```

```
0 error(s)
pass  reproduce_jacobsen_2022.ipynb  (302 s, reused)
reused the executed copies of 2026-12-17 01:52 UTC: nothing the run reads has changed since (hash b38816fc2dee). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/jacobsen-2022/handover
jacobsen-2022.yaml
optotag.py
reproduce_jacobsen_2022.ipynb
Thu Dec 17 01:52:53 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -a entries/jacobsen-2022; rm -rf entries/jacobsen-2022/__pycache__; git status --short 2>/dev/null | head
```

```
.
..
.claude
README.md
__pycache__
entry.yaml
optotag.py
reproduce_jacobsen_2022.ipynb
requirements.in
requirements.lock.txt
```

**Agent calls Bash**

```bash
cd  ls -la entries/jacobsen-2022/.claude; find entries/jacobsen-2022/.claude | head
```

```
total 12
drwxr-xr-x 3 runner runner 4096 Dec 17 01:34 .
drwxr-xr-x 3 runner runner 4096 Dec 17 01:52 ..
drwx------ 2 runner runner 4096 Dec 17 01:34 .cc-writes
entries/jacobsen-2022/.claude
entries/jacobsen-2022/.claude/.cc-writes
```

**Agent calls Bash**

```bash
cd  rmdir entries/jacobsen-2022/.claude/.cc-writes entries/jacobsen-2022/.claude 2>&1; ls -a entries/jacobsen-2022
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit entries/jacobsen-2022/.claude/.cc-writes which is a sensitive file.
```

**Agent**

Seven claims were tested and twenty blocked. All nine NWB files are byte-identical on DANDI:000230 (0.220506.1516, the version the paper cites and the newest published) and EBRAINS:PH62-JRD (v1), so every result holds for both. The entry passes `check` with no errors and runs in 302 s. The handover is in `executed/jacobsen-2022/handover/`. Nothing was committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig5c-functional-cell-types | reproduced, assumed (shuffle shift) |
| fig5c-responsive-grid-cell | reproduced |
| fig5c-example-cells | reproduced (all 9 values match to the printed precision) |
| figs3-stable-input-cell | partially reproduced, assumed (17 of 18 values; 18 of 18 if the open field is the first 30 min) |
| figs4-nonresponsive-cells | partially reproduced (head direction score and tuning peak miss) |
| responsive-cells-at-19-days | reproduced |
| mec-inputs-from-two-weeks | reproduced, assumed (pulse time is the TTL onset) |
| 20 histology and imaging claims (Fig. 2–4, 6, 7, S1, S2) | blocked, data_missing |

No outcome depends on the random seed.

**2. Dataset, assumptions and questions**

What the data hold:
- Seven curated cells, which are the example cells of Figures 5C, S3 and S4. There is no histology or imaging.
- Unit ids encode tetrode × 1000 + cell (1089 is T1 C89), which no field says.
- With the first TTL event of each laser epoch left out, latency and fidelity measured from the TTL onset reproduce the printed values exactly.

Findings about the data:
- **Major:**
  - The datasets hold only that curated subset.
  - No file marks the open-field part. In sub-70375 day 14 session 2 the tracking runs 2722 s: the rate over the first 1800 s is 1.064 Hz (paper 1.06), over the whole tracking 0.899 Hz.
  - The day-17 positions span about 75 cm, against about 93 cm in every other session.
  - LFP timestamps restart at 0 two to four times within each file (format error).
- **Minor:**
  - The first TTL event of each laser epoch is not a 1 ms pulse.
  - The unit-id encoding is undocumented, and the two day-17 laser epochs are described only as "N/A".
  - The Figure S3 cell has a different id in each of its six sessions, and nothing in the files links them.

Assumptions:
- The shuffle shift is at least 20 s. Taken literally, Rowland et al.'s "± 20 s" finds no border cell.
- The open-field rate is taken over the whole tracked period.
- The pulse time is the TTL onset.

Methods came from Rowland et al. (2018) and the code it links (davidcrowland/archdata at commit 9452263).

Questions for the paper's authors, each recorded as a `methods_unavailable` finding:
- What is the head direction score? The paper prints 0.81, and the mean vector length is 0.90; Rowland et al. call these the same thing.
- What was the shuffle shift?
- Were open-field rates computed over the first 30 min?
- What made a cell responsive, and is the TTL onset the pulse time?

I asked no reader anything. I came across no earlier attempt.

**3. Where the protocol was unclear or missing something**
1. "Each of the day's sessions is tried" did not cover two laser epochs in one session (day 17). I tried each epoch and the two pooled. The paper's two day-17 cells each match a different epoch.
2. The claim's criterion for the Figure S3 cell needs a four-channel waveform match, but the files hold one waveform channel per unit. I relied on there being one unit per session and on the EBRAINS description, and showed the waveform correlations (0.918 to 0.998).
3. `tools/entry.py` needs pyyaml, jsonschema and nbformat, which were not installed. I ran it with `uv run --with ...`.
4. The protocol does not say whether a dataset should be read from one deposit or both when two deposits hold the same files. I read both, compared hashes and arrays, and analysed the DANDI copy.

**4. Runtime and failures**
The session ran from about 01:25 to 01:53 UTC. The notebook takes 5 min, 4 of them for the shuffles, with a peak memory of 395 MB. Nothing failed.

One thing to clean up: the harness left an empty `entries/jacobsen-2022/.claude/.cc-writes/` directory. Removing it needed approval this session cannot give, so it is still there. Git does not track empty directories, so it will not be committed.

## End of run

62 turns, 27 minutes, $5.07 at API prices, result: success.
