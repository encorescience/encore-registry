# jones-2026 · verifier-1 · run 48506472366

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; find . -maxdepth 3 -type f | head -50
```

```
total 256
drwxr-xr-x 6 runner runner    4096 Dec 10 09:11 .
drwxr-xr-x 8 runner runner    4096 Dec 10 09:11 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 09:11 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 09:11 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .github
-rw-r--r-- 1 runner runner       0 Dec 10 09:11 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:38 .mcp.json
[... 60 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "jones-2026.yaml"
}
```

```
1	# Claims for Aery Jones, Lee, Coulter and Giocomo (2026), Nature Neuroscience,
2	# doi:10.1038/s41593-026-02232-0, "Entorhinal cortex represents task-relevant remote locations
3	# independently of CA1", on dandiset 001701.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access (PMC13107481, JATS as served by Europe PMC):
8	# main text, Fig. 1 to 5 legends, Methods, Extended Data Fig. 1 to 10 legends, Data and Code
9	# availability. No PDF was available, so no figure image was read. The supplement is not in the
10	# text: only the captions of Supplementary Tables 1 to 3 are. Missing are Supplementary Table 1
11	# (sessions and cells per mouse), Supplementary Table 2 (all post hoc pairwise comparisons, which
12	# the Fig. 3g to 3i, Fig. 5b to 5h, Extended Data Fig. 4e and 10f,g asterisks rest on) and
13	# Supplementary Table 3 (all comparisons against the decoder trained on shuffled spikes). The
14	# claims that rest on them (fig5dh-rewards-overrepresented, fig5-opposite-side-reward,
15	# shuffle-model-controls, and the post hoc parts of fig3fg-ventral-recruitment and
16	# fig5bc-location) carry no post hoc statistics and are judged from the omnibus tests and the
17	# Results text. The source data files are not under paper/.
18	#
19	# Code read: github.com/emilyasterjones/AeryJones_2025, commit dfbbde1 (2025-06-11), the link in
20	# Code availability. It holds the Yggdrasil package (position tracking and linearization,
[... 929 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "jones-2026.yaml",
 "offset": 950
}
```

```
950	    n: 12 mice
951	  - about: at the sample arm
952	    test: Friedman test
953	    statistic: F(3.8, 42.2) = 11.4
954	    p: 3.0e-6
955	    n: 12 mice
956	  - about: at the center arm
957	    test: Friedman test
958	    statistic: F(3.8, 42.2) = 11.6
959	    p: 2.0e-6
960	    n: 12 mice
961	  - about: at the choice arm
962	    test: Friedman test
963	    statistic: F(3.8, 42.2) = 9.5
964	    p: 1.9e-5
965	    n: 12 mice
966	  - about: at the choice reward
967	    test: Friedman test
968	    statistic: F(3.8, 42.2) = 18.9
969	    p: 8.3e-9
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_jones_2026.ipynb'))
print(len(nb['cells']))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print('='*20,i,c['cell_type'])
    print(src)
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
        elif o.get('output_type')=='error': print('--ERR--',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1126 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	63
2	==================== 0 markdown
3	# Reproducing Aery Jones, Lee, Coulter and Giocomo (2026) from dandiset 001701
4	
5	Paper: Aery Jones, E. A., Lee, I., Coulter, M. E. and Giocomo, L. M. (2026). Entorhinal cortex represents task-relevant remote locations independently of CA1. Nature Neuroscience, doi:10.1038/s41593-026-02232-0.
6	
7	Dataset: [DANDI:001701](https://dandiarchive.org/dandiset/001701/0.260120.0303), version 0.260120.0303, streamed from the archive. This is the version the paper's Data availability cites. The newest published version, 0.261202.2034, holds the same 218 assets with the same blobs (its release notes say only the metadata changed), so every problem found here is also in it.
8	
9	Claims: `claims/jones-2026.yaml`, written from the version of record (main text, legends, Methods, Extended Data legends) and the paper's code, github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1. Method details the claims file lacks are taken from the Methods or that code; each is cited where it is used, here or in `xmaze.py`.
10	
11	What the dataset holds, in short (shown below): 218 X-maze sessions of 12 mice with position, head direction, one or two LFP channels and sorted units. It holds no trial data, no open-field sessions, and in the 104 sessions with two probes every unit points at an electrode of probe 0, so MEC and CA1 units cannot be told apart. The MEC analyses therefore use the 114 single-probe sessions: the six MEC-only mice and Lamarr's days 8 to 19 (7 mice, against 12 in the paper).
12	
13	| Claim | Tested here |
14	|---|---|
15	| ed1b-quarter-immobile, ed1d-pause-at-rewards | tested, 12 mice |
16	| fig2bc, fig2fgh, fig2i, ed3bc, ed3d, ed3e, ed3ghi | tested, 7 mice |
17	| fig3b, fig3c, fig3de, ed4c, fig3fg, ed4de | tested, 7 mice |
18	| fig5bc, fig5dh, fig5-opposite-side-reward, ed8bc, ed8dg, shuffle-model-controls | tested, 7 mice |
19	| fig1gh-unit-yield | blocked: CA1 units cannot be identified (metadata insufficient); MEC counts sh
[... 573 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 593
}
```

```
593	            continue
594	        od = np.sort(o_.dur.values); oi = np.argsort(o_.dur.values)
595	        j = np.clip(np.searchsorted(od, r_.dur.values), 1, len(od) - 1) if len(od) > 1 else np.zeros(len(r_), int)
596	        if len(od) > 1:
597	            j = np.where(np.abs(od[j-1] - r_.dur.values) <= np.abs(od[j] - r_.dur.values), j - 1, j)
598	        out.append(r_); out.append(o_.iloc[oi[j]])
599	    return pd.concat(out)
600	for label, days in (("days 1-20", D20), ("days 1-10", D10)):
601	    s = matched(sub_all[sub_all.day.isin(days)])
602	    pm = s.groupby(["subject", "kind"])[["fr", "pct_active", "si", "dur"]].mean().unstack()
603	    for meas in ("fr", "pct_active", "si"):
604	        t = xm.paired_test(pm[(meas, "local")], pm[(meas, "nonlocal")])
605	        print(f"{label}, {meas}: local {pm[(meas,'local')].mean():.3f} against nonlocal {pm[(meas,'nonlocal')].mean():.3f}; "
606	              f"{t[0]} t = {t[1]:.2f}, p = {t[2]:.3g}, n = {t[3]}")
607	    print(f"   matched durations: local {pm[('dur','local')].mean()*1000:.0f} ms, nonlocal {pm[('dur','nonlocal')].mean()*1000:.0f} ms")
608	s = sub_all[sub_all.day.isin(D20)]
609	pm = s.groupby(["subject", "kind"])[["fr", "pct_active", "si"]].mean().unstack()
610	print("without duration matching (days 1-20):", {m: [round(pm[(m,'local')].mean(), 3), round(pm[(m,'nonlocal')].mean(), 3),
611	       round(xm.paired_test(pm[(m,'local')], pm[(m,'nonlocal')])[2], 4)] for m in ("fr", "pct_active", "si")})
612	--OUT--
[... 515 more lines not kept]
```

**Agent**

Notebook read. Now the helper module.

**Agent calls Read**

```json
{
 "file_path": "xmaze.py"
}
```

```
1	"""Loading and decoding for dandiset 001701 (Aery Jones, Lee, Coulter and Giocomo 2026).
2	
3	Where each parameter comes from is said beside it:
4	- "claims": the criterion in claims/jones-2026.yaml (which cites the paper or its code);
5	- "Methods, <section>": the paper's Methods, taken by the author (protocol, author step 1.6);
6	- "code": github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1, the paper's code;
7	- "assumption": a choice the paper does not make, stated in the attempt record;
8	- "standard": a choice that cannot change a result.
9	
10	The decoder is a re-implementation in numpy and numba of the state space model the code builds
11	with replay_trajectory_classification (Sequences/sequences.py build_model). The package itself
12	does not run with current numpy (its Environment.fit_place_grid writes to a read-only array) and
13	its dense transition matrix is too slow for 2-ms bins on four CPUs, so the same model is written
14	out here: see the deviations in the attempt record.
15	"""
16	from __future__ import annotations
17	
18	import numpy as np
19	import pandas as pd
20	import h5py
[... 910 more lines not kept]
```

**Agent**

Notebook and helper read. Next I'm checking the archive's metadata for the blocked claims and testing the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  python3 -c "import numpy, scipy, pandas, numba, h5py, remfile, requests; print('ok')" 2>&1; ls docs 2>&1; curl -s "https://api.dandiarchive.org/api/dandisets/001701/versions/" | python3 -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; ls node_modules; which python3 uv pip 2>&1; python3 --version; curl -s "https://api.dandiarchive.org/api/dandisets/001701/versions/0.260120.0303/assets/?page_size=3" | python3 -m json.tool | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001701/versions/0.260120.0303/assets/?page_size=400" > assets.json; python3 - <<'EOF'
import json,urllib.request,collections
a=json.load(open('assets.json'))['results']
print(len(a)); print(collections.Counter(x['path'].split('_ses-')[1].split('-g')[0].split('-')[1][:2] for x in a))
print([x['path'] for x in a if 'DY' not in x['path']])
for name in ['Curie-DY01','AppleBottom-DY01']:
    x=[x for x in a if name in x['path']][0]
    m=json.load(urllib.request.urlopen(f"https://api.dandiarchive.org/api/dandisets/001701/versions/0.260120.0303/assets/{x['asset_id']}/"))
    print(x['path']); print(json.dumps({k:m.get(k) for k in ['variableMeasured','measurementTechnique','wasGeneratedBy','approach']},indent=0)[:3000])
EOF
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
import json,urllib.request,collections
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def get(x):
    m=json.load(urllib.request.urlopen(f"https://api.dandiarchive.org/api/dandisets/001701/versions/0.260120.0303/assets/{x['asset_id']}/"))
    return tuple(sorted(v['value'] for v in m.get('variableMeasured',[]))), tuple(w.get('description') for w in m['wasGeneratedBy'] if w.get('schemaKey')=='Session')
with ThreadPoolExecutor(16) as ex: r=list(ex.map(get,a))
print(collections.Counter(x[0] for x in r)); print(collections.Counter(x[1] for x in r))
EOF
curl -s "https://api.dandiarchive.org/api/dandisets/001701/versions/0.261202.2034/" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('description','')[:3000]); print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q numpy scipy pandas h5py remfile numba requests 2>&1 | tail -3; python -c "import numpy,numba,h5py,remfile;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np
a=json.load(open('assets.json'))['results']
def op(name):
    x=[x for x in a if name in x['path']][0]
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(url),'r')
for name in ['Curie-DY01','AppleBottom-DY01']:
    f=op(name); print('==',name)
    print('top:',list(f.keys()))
    print('units cols:',list(f['units'].keys()), dict(f['units'].attrs).get('colnames'))
    print('electrodes cols:',list(f['general/extracellular_ephys/electrodes'].keys()))
    print('behavior:',list(f['processing/behavior'].keys()))
    for k in f['processing/behavior']: print('  ',k,list(f['processing/behavior'][k].keys()))
    print('general:',list(f['general'].keys()))
    E=f['general/extracellular_ephys/electrodes']
    for c in ['rel_x','rel_y','rel_z','x','y','z']:
        if c in E: v=E[c][:]; print(f'  {c}: {v.min()} .. {v.max()} n={len(v)}')
    print('groups:',list(f['general/extracellular_ephys'].keys()))
EOF
```

```
== Curie-DY01
top: ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
units cols: ['electrode_group', 'electrodes', 'electrodes_index', 'id', 'spike_times', 'spike_times_index'] ['spike_times' 'electrodes' 'electrode_group']
electrodes cols: ['filtering', 'group', 'group_name', 'id', 'label', 'location', 'reference', 'rel_x', 'rel_y', 'rel_z']
behavior: ['CompassDirection', 'Position']
   CompassDirection ['head direction']
   Position ['position']
general: ['devices', 'experiment_description', 'experimenter', 'extracellular_ephys', 'institution', 'lab', 'session_id', 'subject']
  rel_x: 0.0 .. 0.0 n=768
  rel_y: 0.0 .. 782.0 n=768
  rel_z: 0.0 .. 2865.0 n=768
groups: ['electrodes', 'probe_0', 'probe_1']
== AppleBottom-DY01
top: ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time', 'units']
units cols: ['electrode_group', 'electrodes', 'electrodes_index', 'id', 'spike_times', 'spike_times_index'] ['spike_times' 'electrodes' 'electrode_group']
electrodes cols: ['filtering', 'group', 'group_name', 'id', 'label', 'location', 'reference', 'rel_x', 'rel_y', 'rel_z']
behavior: ['CompassDirection', 'Position']
   CompassDirection ['head direction']
   Position ['position']
general: ['devices', 'experiment_description', 'experimenter', 'extracellular_ephys', 'institution', 'lab', 'session_id', 'subject']
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np, collections
a=json.load(open('assets.json'))['results']
def op(name):
    x=[x for x in a if name in x['path']][0]
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(url),'r')
f=op('Curie-DY01'); E=f['general/extracellular_ephys/electrodes']
ids=E['id'][:]; lab=E['label'][:].astype(str); g=E['group_name'][:].astype(str); rz=E['rel_z'][:]; ry=E['rel_y'][:]
print('ids monotonic 0..767:', np.array_equal(ids, np.arange(len(ids))))
print('labels sample:', lab[:3], lab[380:388])
el=f['units/electrodes'][:]; print('n units',len(el), 'electrodes_index last', f['units/electrodes_index'][-1])
print('unit electrode idx range', el.min(), el.max(), 'unique', len(np.unique(el)))
print('probe_0 rel_z range', rz[g=='probe_0'].min(), rz[g=='probe_0'].max(), 'probe_1', rz[g=='probe_1'].min(), rz[g=='probe_1'].max())
print('probe_1 loc by rel_z bands:', collections.Counter(zip(E['location'][:].astype(str)[g=='probe_1'], (rz[g=='probe_1']//500*500).astype(int))))
print('probe_0 loc by rel_z bands:', sorted(collections.Counter(zip(E['location'][:].astype(str)[g=='probe_0'], (rz[g=='probe_0']//500*500).astype(int))).items(), key=lambda x:x[0][1]))
f=op('AppleBottom-DY01'); E=f['general/extracellular_ephys/electrodes']
rz=E['rel_z'][:]; loc=E['location'][:].astype(str)
print('AppleBottom loc vs rel_z:', sorted(collections.Counter(zip(loc,(rz//400*400).astype(int))).items(), key=lambda x:x[0][1]))
el=f['units/electrodes'][:]; print('AppleBottom unit locs:', collections.Counter(loc[el]))
EOF
```

```
ids monotonic 0..767: True
labels sample: ['elec0' 'elec1' 'elec2'] ['elec380' 'elec381' 'elec382' 'elec383' 'elec0' 'elec1' 'elec2' 'elec3']
n units 341 electrodes_index last 341
unit electrode idx range 0 382 unique 199
probe_0 rel_z range 240.0 1665.0 probe_1 0.0 2865.0
probe_1 loc by rel_z bands: Counter({(np.str_('ENTm2'), np.int64(1500)): 68, (np.str_('ENTm2'), np.int64(0)): 68, (np.str_('ENTm2'), np.int64(500)): 66, (np.str_('ENTm2'), np.int64(1000)): 66, (np.str_('ENTm2'), np.int64(2000)): 66, (np.str_('ENTm2'), np.int64(2500)): 30, (np.str_('VISpl5'), np.int64(2500)): 20})
probe_0 loc by rel_z bands: [((np.str_('CA3'), np.int64(0)), 30), ((np.str_('DG-mo'), np.int64(0)), 4), ((np.str_('DG-sg'), np.int64(0)), 18), ((np.str_('DG-po'), np.int64(0)), 20), ((np.str_('DG-sg'), np.int64(500)), 16), ((np.str_('DG-mo'), np.int64(500)), 26), ((np.str_('CA1'), np.int64(500)), 58), ((np.str_('cing'), np.int64(1000)), 46), ((np.str_('alv'), np.int64(1000)), 12), ((np.str_('ccb'), np.int64(1000)), 32), ((np.str_('CA1'), np.int64(1000)), 72), ((np.str_('SSp-tr6b'), np.int64(1000)), 2), ((np.str_('cing'), np.int64(1500)), 10), ((np.str_('RSPd6b'), np.int64(1500)), 2), ((np.str_('RSPd6a'), np.int64(1500)), 14), ((np.str_('RSPagl6b'), np.int64(1500)), 2), ((np.str_('RSPagl6a'), np.int64(1500)), 20)]
AppleBottom loc vs rel_z: [((np.str_('Above brain'), np.int64(0)), 40), ((np.str_('Above brain'), np.int64(400)), 40), ((np.str_('Primary visual area'), np.int64(800)), 36), ((np.str_('Above brain'), np.int64(800)), 4), ((np.str_('Primary visual area'), np.int64(1200)), 40), ((np.str_('Posterolateral visual area'), np.int64(1600)), 24), ((np.str_('Primary visual area'), np.int64(1600)), 16), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(2000)), 12), ((np.str_('Parasubiculum'), np.int64(2000)), 24), ((np.str_('Posterolateral visual area'), np.int64(2000)), 4), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(2400)), 40), ((np.str_('Entorhinal area me
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np, collections
a=json.load(open('assets.json'))['results']
def op(name):
    x=[x for x in a if name in x['path']][0]
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(url),'r')
for name in ['Lamarr-DY08','StickPin-DY01','TopHat-DY01']:
    f=op(name); E=f['general/extracellular_ephys/electrodes']
    rz=E['rel_z'][:]; ry=E['rel_y'][:]; loc=E['location'][:].astype(str)
    print('==',name,'rel_y',ry.min(),ry.max(),'rel_z',rz.min(),rz.max())
    print(sorted(collections.Counter(zip(loc,(rz//400*400).astype(int))).items(), key=lambda x:x[0][1]))
    el=f['units/electrodes'][:]; print('unit locs:', collections.Counter(loc[el]))
    m=np.array([l.startswith(('Entorhinal area medial','ENTm')) for l in loc[el]])
    print('MEC unit rel_z range', rz[el][m].min(), rz[el][m].max(), 'shank (rel_y//250):', collections.Counter((ry[el][m]//250).astype(int)))
EOF
```

```
== Lamarr-DY08 rel_y 250.0 782.0 rel_z 360.0 2505.0
[((np.str_('ENTm3'), np.int64(0)), 6), ((np.str_('ENTm3'), np.int64(400)), 54), ((np.str_('ENTm3'), np.int64(800)), 52), ((np.str_('ENTm5'), np.int64(800)), 16), ((np.str_('ENTm5'), np.int64(1200)), 82), ((np.str_('ENTm3'), np.int64(1200)), 4), ((np.str_('ENTm5'), np.int64(1600)), 54), ((np.str_('ENTm3'), np.int64(2000)), 36), ((np.str_('VISpl5'), np.int64(2000)), 48), ((np.str_('VISpl5'), np.int64(2400)), 16), ((np.str_('VISpl4'), np.int64(2400)), 10), ((np.str_('VISpl2/3'), np.int64(2400)), 6)]
unit locs: Counter({np.str_('ENTm3'): 256, np.str_('ENTm5'): 193, np.str_('VISpl5'): 94, np.str_('VISpl4'): 20, np.str_('VISpl2/3'): 14})
MEC unit rel_z range 360.0 2235.0 shank (rel_y//250): Counter({np.int64(2): 404, np.int64(1): 29, np.int64(3): 16})
== StickPin-DY01 rel_y 11.0 59.0 rel_z 0.0 3820.0
[((np.str_('Above brain'), np.int64(0)), 40), ((np.str_('Above brain'), np.int64(400)), 40), ((np.str_('Primary visual area'), np.int64(800)), 40), ((np.str_('Posterolateral visual area'), np.int64(1200)), 28), ((np.str_('Primary visual area'), np.int64(1200)), 12), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(1600)), 22), ((np.str_('Posterolateral visual area'), np.int64(1600)), 18), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(2000)), 40), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(2400)), 40), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(2800)), 40), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(3200)), 40), ((np.str_('Entorhinal area medial part dorsal zone'), np.int64(3600)), 24)]
unit locs: Counter({np.str_('Entorhinal area medial part dorsal zone'): 125, np.str_('Primary visual area'): 32, np.str_('Posterolateral visual area'): 19, np.str_('Above brain'): 1})
MEC unit rel_z range 1780.0 3780.0 shank (rel_y//250): Counter({np.int64(0): 125})
== TopHat-DY01 rel_y 11.0 59.0 rel_z 0.0 3820.0
[((np.str_('Above brain'), np.int64(0)), 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && cp xmaze.py . && python - <<'EOF'
import numpy as np, xmaze as xm
# ideal X-maze: arms 50 cm (poke to junction), centre 30 cm
J1, J2 = np.array([0.,0.]), np.array([30.,0.])
a = 50/np.sqrt(2)
nodes = np.array([J1+[-a,-a], J1+[-a,a], J1, J2, J2+[a,-a], J2+[a,a]])
tr = xm.Track(nodes)
print('n bins', tr.n, 'max dist', tr.dist.max().round(1))
b0 = np.argmin(np.linalg.norm(tr.xy-nodes[0],axis=1)); b1=np.argmin(np.linalg.norm(tr.xy-nodes[1],axis=1)); b5=np.argmin(np.linalg.norm(tr.xy-nodes[5],axis=1))
print('poke0->poke1', tr.dist[b0,b1].round(1), 'poke0->poke5', tr.dist[b0,b5].round(1))
ct = xm.chance_table(tr)*100
print('chance at sample reward', ct[0].round(1), ' paper', (100*np.array([10,70,30,80,20])/210).round(1))
print('chance table\n', ct.round(1))
# linearize consistency
lin,pb = tr.linearize(tr.xy); print('linearize self-consistent:', np.mean(pb==np.arange(tr.n)))
# segment of position at a poke
print('seg at pokes', xm.segment_of_position(tr, nodes[[0,1,4,5]]), 'seg at centre', xm.segment_of_position(tr, np.array([[15.,0.]])))
# forward-backward vs brute force on small HMM
X = tr.n; T = 30
rng = np.random.default_rng(0)
ll = rng.normal(size=(T,X))*3
mp=np.empty(T,np.int32); st=np.empty(T,np.int8); hp=np.empty(T,np.float32); fr=np.empty(T,np.float32)
xm._forward_backward(ll, tr.rw.indptr, tr.rw.indices, tr.rw.data, 0.98, mp, st, hp, fr)
# brute force: full transition on (3X)
q=0.01; R=tr.rw.toarray(); U=np.full((X,X),1/X); I=np.eye(X)
blocks=[[0.98*R, q*U, q*I],[q*U,0.98*U,q*U],[q*R,q*U,0.98*I]]
M=np.block(blocks)  # from (s,i) to (s',j)
lk=np.exp(ll-ll.max(1,keepdims=True)); L=np.tile(lk,(1,3))
f=np.zeros((T,3*X)); p=np.full(3*X,1/(3*X))
for t in range(T):
    pred = p if t==0 else f[t-1]@M
    f[t]=pred*L[t]; f[t]/=f[t].sum(); 
p0=np.full(3*X,1/(3*X))
# redo matching helper's initialization: it uses prev=uniform then applies transition at t=0
f=np.zeros((T,3*X)); prev=p0
for t in range(T):
    pred=prev@M; f[t]=pred*L[t]; f[t]/=f[t].sum(); prev=f[t]
b=np.ones(3*X); post=np.zeros((T,3*X))
post[-1]=f[-1]
for t in range(T-2,-1,-1):
    b = M@(L[t+1]*b); b/=b.sum(); post[t]=f[t]*b; post[t]/=post[t].sum()
marg=post.reshape(T,3,X).sum(1); states=post.reshape(T,3,X).sum(2)
print('MAP agrees:', np.mean(marg.argmax(1)==mp), 'state agrees:', np.mean(states.argmax(1)==st), 'max |frag diff|', np.abs(states[:,1]-fr).max())
# immobility bouts
t=np.arange(0,10,0.002); sp=np.full(len(t),10.); sp[500:1000]=0; sp[1200:1500]=0; sp[3000:3200]=0
x=np.zeros(len(t)); y=np.zeros(len(t))
print('bouts', xm.immobility_bouts(t,sp,x,y))
# paired test
print(xm.paired_test([1,2,3,4,5],[0,1,2,3,5]))
EOF
```

```
n bins 115 max dist 128.0
poke0->poke1 98.0 poke0->poke5 128.0
chance at sample reward [ 4.9 31.4 14.7 39.2  9.8]  paper [ 4.8 33.3 14.3 38.1  9.5]
chance table
 [[ 4.9 31.4 14.7 39.2  9.8]
 [ 8.8 23.6 13.2 43.6 10.9]
 [11.5 37.7  1.6 37.7 11.5]
 [10.9 43.5 13.2 23.6  8.8]
 [ 9.8 39.2 14.7 31.4  4.9]]
linearize self-consistent: 1.0
seg at pokes [0 0 4 4] seg at centre [2]
MAP agrees: 1.0 state agrees: 1.0 max |frag diff| 2.9538743007151425e-08
bouts [[ 500 1500]
 [3000 3200]]
('paired t', 4.0, 0.016130089900092546, 5, 0.8)
Shell cwd was reset to
```

**Agent**

Decoder smoother matches a brute-force HMM exactly, and the chance table matches the paper's. Checking a few legends in the paper against the notebook's readings.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "Extended Data Fig. 1 |percent of time immobile|subsampled|matched|head direction variance|Extended Data Fig. 3 \||Extended Data Fig. 8 \|" 10.1038-s41593-026-02232-0.txt | cut -c1-900 | head -30
```

```
287:Extended Data Fig. 1 Chronically implanted Neuropixels recording yield and X-maze behavior. a , Average trials per minute each day on the match-to-sample (left, n=12 mice, 1 mouse excluded after day 6 due to probe failure) and nonmatch-to-sample (right, n=11 mice) versions of the X-maze. b , % time spent at each velocity bin. Mice spend a quarter of each maze session immobile (<2 cm/s). c , Representative heatmaps of average speed by maze location on a mouse’s first day on the maze, showing low speeds at rewarded locations (end of the arms) and high speeds elsewhere. d , % time spent immobile over days throughout the maze (left), within 10 cm of the ends of the arms (middle) and beyond 10 cm (right). e , Number of well-isolated units recorded each day per electrode site in MEC (top, n=12 mice) and CA1 (bottom, n=6 mice). Days omitted only if no recording was collected that day. f , R
303:Extended Data Fig. 3 Non-local coding is not poor decoding. a , 2D histogram of animal position vs MEC decoded position during movement summed across all time and normalized to occupancy in each position bin. b , Percent of time immobile spent decoding non-local positions. Each line is one mouse (n=12 mice), with heavy black line showing mean over animals. c , Same as a, for percent of immobility bouts with any non-local content. d , Proportion of immobility time classified as different movement dynamics (see Methods ). Times classified as fragmented (7.2% of all immobility) have a wide spread of the posterior probability 24 and thus were excluded from all analyses. e , Cumulative density of spatial spread of posterior probability distribution, corrected for number of locations decoded (two-sided paired t-test, t(11)=1.9, p=0.084). f , As in e, binned by percent of cells that were ac
305:Non-local coding is not poor decoding. a , 2D histogram of animal position vs MEC decoded position during movement summed across all time and normalized to occupancy in each position bin. b , Pe
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python - <<'EOF'
import json, h5py, remfile, requests, numpy as np
a=json.load(open('assets.json'))['results']
def op(name):
    x=[x for x in a if name in x['path']][0]
    url=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(url),'r')
for name in ['Curie-DY01','Lamarr-DY07','Lamarr-DY08']:
    f=op(name); el=f['units/electrodes'][:]; ids=f['units/id'][:]
    d=np.diff(el); print(name,'n',len(el),'unit ids sorted',np.all(np.diff(ids)>0),'ids',ids[:5],ids[-5:],'electrode order: drops >100:',np.where(d<-100)[0][:10], 'first 20', el[:20])
EOF
```

```
Curie-DY01 n 341 unit ids sorted True ids [0 1 2 3 4] [336 337 338 339 340] electrode order: drops >100: [ 40  48  61  81  84 163] first 20 [ 44  97  97  45  47 100 103 111 111 109 111 114 199 202 202 202 201 201
 201 199]
Lamarr-DY07 n 851 unit ids sorted True ids [0 1 2 3 4] [846 847 848 849 850] electrode order: drops >100: [ 67  71  73  85 113 195 305 535] first 20 [296 296 305 308 307 310 311 313 320 242 245 245 245 245 250 252 252 252
 257 257]
Lamarr-DY08 n 577 unit ids sorted True ids [0 1 2 3 4] [572 573 574 575 576] electrode order: drops >100: [ 64 276] first 20 [338 343 341 341 336 336 336 338 338 338 336 336 340 345 344 349 355 363
 359 368]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" jones-2026.yaml; grep "^- id:" jones-2026.yaml | sed 's/- id: //' | tr '\n' ' '
```

```
50
fig1bd-task-learning ed1b-quarter-immobile ed1d-pause-at-rewards fig1gh-unit-yield fig2bc-movement-local fig2fgh-nonlocal-prevalence fig2i-longer-bouts-nonlocal ed3bc-stable-over-days ed3d-fragmented-excluded ed3e-posterior-spread-similar ed3ghi-cell-activity-similar ed3jm-decoder-robust fig3b-local-cells-persist fig3c-decoded-cells-dominate fig3de-removal-reduces-nonlocal ed4c-recruited-fraction fig3fg-ventral-recruitment ed4de-field-size-not-larger fig3hi-cell-types-equal fig3j-reward-cells-less-recruited ed5b-swr-nonlocal ed5c-nonlocal-mostly-outside-swr ed6ab-mua-swr ed5d-fewer-swr-in-nonlocal-bouts ed5ef-mec-ca1-incoherent-in-swr ed6cf-overlap-bout-properties ed6gi-swr-with-nonlocal-properties ed6jn-mec-lfp fig4c-mec-ca1-same-position ed7b-mec-ca1-distance ed7cd-ca1-nonlocal-independent fig4e-fewer-cofiring-pairs fig4f-cofiring-pairs-differ fig4g-fewer-cospikes ed7fg-fast-gamma-decrease fig5bc-location ed8bc-not-vte fig5dh-rewards-overrepresented fig5-opposite-side-reward ed8dg-quality-reward-vs-not shuffle-model-controls fig5j-sample-reward-paired fig5l-choice-reward-paired ed9ab-paired-stable-days ed9cd-nonmatch-paired ed9e-center-pauses ed9fg-center-no-destination fig5m-more-nonlocal-after-correct fig5m-logistic-accuracy ed10-bayesian-replication
```

**Agent**

**Verification report: Aery Jones et al. 2026 (doi:10.1038/s41593-026-02232-0) on DANDI:001701 0.260120.0303, round 1**

The claims file holds 50 claims. The notebook tests 22 of them (21 fully, plus the MEC half of fig1gh) and treats 28 as blocked. All decoded analyses use 7 mice (the paper used 12): the six MEC-only mice, plus Lamarr's days 8 to 19.

What I checked directly on synthetic inputs:
- **Decoder smoother:** `_forward_backward` gives the same MAP bin and the same state on every bin as a brute-force three-state HMM, and its fragmented posterior differs by at most 3e-8.
- **Chance table:** `chance_table` on an ideal X-maze (arms 50 cm, centre 30 cm) gives 4.9/31.4/14.7/39.2/9.8%. The paper's values are 4.8/33.3/14.3/38.1/9.5%.
- **Track distances:** same-side poke to poke is 98 cm and opposite-side is 128 cm.
- **Other helpers:** `immobility_bouts` merges bouts correctly and `paired_test` behaves as intended.

Where a criterion gives no rule for partial reproduction, I use partially_reproduced when the claim's main direction holds and only some of the required parts pass.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1bd-task-learning | blocked (data_missing) | I confirmed this on the archive. In all 218 assets, the recorded variables are only CompassDirection, LFP, Position, Units and ElectricalSeries; there is no TimeIntervals. In the two files I opened, `processing/behavior` holds only Position and CompassDirection. Percent correct could only come from poke visits inferred from position, which the paper does not do. |
| ed1b-quarter-immobile | reproduced | 27.0% (days 1 to 10) and 25.9% (days 1 to 20); the target is 25 ± 2.5 (cell 19). |
| ed1d-pause-at-rewards | reproduced | 42.8% against 6.3%, t = 21.7, p = 2.2e-10; the ends are higher on 20 of 20 days (cell 21). |
| fig1gh-unit-yield | partially_reproduced | MEC: all 114 single-probe sessions have at least 24 units and 67 have at least 100 (cell 23). CA1 units cannot be identified (metadata_insufficient). |
| fig2bc-movement-local | partially_reproduced | Movement is more local than immobility in 6 of 7 mice; AppleBottom fails (32.9 against 31.7%). The pooled median is 4 cm. The modes are at 110–120 and 90–100 cm; the larger one is borderline against "within 15 cm of 130" (cell 25). |
| fig2fgh-nonlocal-prevalence | not_reproduced | No reading puts all three values within 10%. Days 1–20: duration 300 ms (+12%). Days 1–10: bouts 43.2% (−12%) (cell 27). |
| fig2i-longer-bouts-nonlocal | reproduced | 2.05 s against 0.77 s, t = 8.95, p = 1.1e-4, n = 7 (cell 29). |
| ed3bc-stable-over-days | partially_reproduced | The paper's repeated-measures test could not be computed (1–2 complete mice). The notebook's own mixed model finds days 1–10 stable (p = 0.59, 0.56) and days 1–20 bouts stable (p = 0.41), but days 1–20 time changes (p = 0.037) (cell 31). |
| ed3d-fragmented-excluded | reproduced | Mean of per-mouse values is 6.55% (days 1–20) and 6.51% (days 1–10), within 7.2 ± 0.72. The pooled values, 6.32 and 6.37%, fall just outside (cell 33). |
| ed3e-posterior-spread-similar | not_reproduced | 95% HPD is 22.8% local against 39.6% nonlocal, p = 1.2e-4 (cell 35). See problem 6. |
| ed3ghi-cell-activity-similar | partially_reproduced | Firing rate p = 0.60 and spatial information p = 0.35, but percent active p = 0.002. Duration matching is imperfect (cell 37, problem 5). |
| ed3jm-decoder-robust | blocked (other: not run) | The data support three of the four variants; only the open-field variant lacks data. |
| fig3b-local-cells-persist | partially_reproduced | Both tests p ≥ 0.05 (0.25, 0.079). Active-cell share is 15.8/14.7%, both within tolerance. Spike share for nonlocal bouts is 15.6%, outside 16.2–19.8 (cell 39). If "under either condition" means either one, this is reproduced. |
| fig3c-decoded-cells-dominate | reproduced | Active cells: 14.7 < 23.8 (p = 0.0099) and 23.8 > 3.3 (p = 3e-6). Spikes: 15.6 < 27.5 (p = 0.009). Stable over 5 field seeds (cell 41). |
| fig3de-removal-reduces-nonlocal | reproduced | Bouts 45.5 → 38.9% (p = 2.3e-4); time 21.5 → 16.2% (p = 0.0014) (cell 43). |
| ed4c-recruited-fraction | reproduced | 19.3%, within 21.7 ± 3.0; the 5 seeds give 19.3–19.5 (cell 45). |
| fig3fg-ventral-recruitment | not_reproduced (unreliable) | Mixed-model test p = 0.06 and Friedman p = 0.52/0.55 (cell 47). Lamarr's depth sign is reversed (problem 1), so this result cannot be relied on. |
| ed4de-field-size-not-larger | reproduced | Mixed-model test p = 0.40 (−1.5 cm); on log size p = 0.14 (cell 49). |
| fig3hi-cell-types-equal | blocked (data_missing) | Confirmed: all 218 sessions are "X Maze"; there are no open-field files. |
| fig3j-reward-cells-less-recruited | blocked (data_missing) | Needs rewarded and unrewarded trials; there is no trial table. |
| ed5b, ed6ab, ed5d, ed5ef, ed6cf, ed6gi, fig4c, ed7b, ed7cd, fig4e, fig4f, fig4g, ed7fg | blocked (metadata_insufficient) | Confirmed. In dual-probe files the units table has only `electrodes` and `electrode_group`, all pointing at probe_0. Unit order does not split into two probes (Curie day 1, Lamarr day 7). MEC units cannot be identified. |
| ed5c-nonlocal-mostly-outside-swr | blocked (metadata_insufficient), in part testable | The overlap needs MEC decoding. The second quantity, SWR time as a share of immobility (5.5 ± 0.9%), needs only CA1 LFP (76 CA1-labelled channels in dual-probe sessions) and speed. |
| ed6jn-mec-lfp | blocked (other: not run) | Testable: single-probe sessions carry MEC-labelled LFP channels (63 + 12). |
| fig5bc-location | reproduced | Choice reward has the longest bouts (p = 2.4e-7). Percent nonlocal is highest in the centre and every non-reward segment is above both reward segments (p = 5.3e-7) (cell 51). |
| ed8bc-not-vte | partially_reproduced | The ahead fraction holds: 79.8 against 29.6%, p = 6e-5. Head-direction variance differs, local 0.0027 against nonlocal 0.0014, p = 6.6e-5, while the paper reports p = 0.20 (cell 57, problem 8). |
| fig5dh-rewards-overrepresented | partially_reproduced | All omnibus tests p < 0.05. Reward shares are 59–64% against chance of 15–24%. Arm shares are below chance in 10 of 10 cases. The centre share is above 5% in 2 of 5 segments (5.02, 6.45%). The notebook's chance values match the paper's (cell 53). |
| fig5-opposite-side-reward | not_reproduced | Both differences go the right way, but neither is significant. Raw shares: Holm p = 0.24 and 0.066. Divided by chance: p = 1 (cell 55). |
| ed8dg-quality-reward-vs-not | partially_reproduced | Three of four p ≥ 0.05; spatial information p = 0.019 (cell 59). |
| shuffle-model-controls | partially_reproduced | Every share goes the right way. Reward shares are significant in 8 of 10 (sample reward at sample reward p = 0.054, choice reward at choice reward p = 0.071). Arms are lower in 7 of 10 and the centre is not different in 4 of 5 (cell 61). |
| fig5j, fig5l, ed9ab, ed9cd, ed9e, ed9fg, fig5m-more-nonlocal-after-correct, fig5m-logistic-accuracy | blocked (data_missing) | No trial outcome, sample arm or poke events in any asset (confirmed). |
| ed10-bayesian-replication | blocked (metadata_insufficient / data_missing) | The fig4c, fig5j and fig5l parts cannot be done. The fig2bc, fig3b, fig3c and fig5dh parts are testable with a naive Bayes decoder but were not run. |

### B. Problems

1. **[affects a conclusion] Lamarr's depths have the wrong sign in fig3fg** (cell 47). On Lamarr's NP2.0 probe, rel_z is measured from the tip: ENTm3/5 sits at 360–2235 µm and VISpl at 2000–2505 µm (day 8). On the NP1.0 mice, rel_z is measured from the top: "Above brain" is at 0–800 µm and MEC at 1600–3800 µm (AppleBottom, StickPin, TopHat). The notebook uses `depth = rel_z − border` for all mice. All 449 Lamarr cells therefore come out negative (Lamarr alone fills equal-width bin 0), and Lamarr's dorsal-ventral direction is flipped. Lamarr contributes 449 of the 1,065 first-day cells. The mixed model also did not converge (the Hessian is not positive definite).
2. **[affects a conclusion] A known frame-clock error is left uncorrected** (cell 17, `analyze_session`, threshold 0.25 frames/s). The fitted rate is 60.05 where 60 is stated in 61 sessions. For AppleBottom day 1, spatial information rises from 0.889 to 0.982 at 60.05. Over a 2,770-s session that 0.05 frames/s amounts to about 2.3 s of drift between position and spikes. This degrades fields and decoding. AppleBottom is the mouse that fails fig2bc (32.9% nonlocal during movement, median error 9.8 cm), and the drift may also move the fig2fgh values.
3. **[affects a conclusion] Movement decoding uses only part of the data** (cell 25, `movement_cv`). Only each mouse's first two MEC days are decoded (14 sessions), while the criterion pools all days. AppleBottom's early days have 36 MEC units. This subset decides the "every mouse" rule.
4. **[affects a conclusion] ed3bc's test is the author's own** (cell 31). The paper's rule (repeated-measures ANOVA or Friedman) could not be computed. The notebook substitutes a mixed-model test without stating it as an assumption, and that test decides the outcome (p = 0.037).
5. **[affects a conclusion] Duration matching is loose** (`matched`, cells 37 and 59). Nearest-duration matching with replacement still leaves local bouts at 596 ms against nonlocal at 529 ms. Percent active rises with bout length, so the one significant test in ed3ghi (p = 0.002) may come from the leftover mismatch. Matching quality is never checked per mouse.
6. **[affects a conclusion] The ed3e measure misses a correction in the legend** (claims misreading). The Extended Data Fig. 3e legend measures spread "corrected for number of locations decoded". The criterion, and so the notebook (cell 35), uses the raw 95% HPD fraction, which could explain the large nonlocal excess.
7. **[affects a conclusion] Two claims are marked blocked but are testable.** ed3jm and ed6jn were not run for lack of time, not missing data. The SWR share of immobility in ed5c and the non-CA1 parts of ed10 are also testable from the deposit.
8. **[affects a conclusion] Head-direction variance is biased** (`analyze_session`). `np.unwrap(np.nan_to_num(hd))` sets missing frames to 0 rad, which adds false jumps; the median missing fraction is 1.9%. The variance is also not duration-matched, and local sub-bouts are longer. Either could produce ed8bc's significant difference.
9. **[does not affect a conclusion] Cell 5 hard-codes an output.** It prints a fixed list for the behaviour module instead of reading it from the file. I confirmed the content on two files.
10. **[does not affect a conclusion] Track geometry is estimated from occupancy** (`estimate_nodes`). The estimated centre hallway is 20–31 cm against the paper's 30 cm. This shortens the opposite-side distance to 122 cm and shifts the fig2bc mode to the 110–120 bin.
11. **[does not affect a conclusion] Sample and choice sides are assumed, not checked.** The sample side is taken as low x (nodes 0 and 1) without a check in the data. The longest pauses fall on the assumed choice side (cell 51), which is consistent with it.
12. **[does not affect a conclusion] Smoothing crosses track edges** (`find_fields`). Smoothing and contiguous-run detection cross edge boundaries in bin order; for example, the junction end of edge 0 sits next to the poke end of edge 1.
13. **[does not affect a conclusion] Lower power.** n = 7 instead of 12 weakens the passes of the absence claims (ed4de, fig3b's tests, ed3ghi, ed8dg).

### C. What I could not check

- **Decoder implementation:** whether decoding each window from a uniform start with 1 s of context matches whole-session decoding with replay_trajectory_classification. Needed: one session decoded both ways, with the bin-level agreement of MAP and state.
- **Frame-clock effect:** how much problem 2 moves the results. Needed: spatial information at the stated and fitted rates for every session, and fig2bc/fig2fgh rerun at the fitted rate.
- **Depth inputs to fig3fg:** needed a per-mouse table of MEC-unit rel_z range, border value, probe type and the direction of rel_z.
- **Duration matching:** needed matched durations per mouse for ed3ghi and ed8dg.
- **Movement decoding on all days:** needed movement nonlocal fraction and median per mouse over all sessions, not just the first two days.
- **Units dropped by the MEC filter:** I checked 4 files by hand (AppleBottom, StickPin, TopHat day 1; Lamarr day 8). Needed: unit-location counts for all single-probe sessions.
- **ed3bc:** needed the paper's test run on the mice that have all days within a shared subset of days.

## End of run

20 turns, 7 minutes, $2.52 at API prices, result: success.
